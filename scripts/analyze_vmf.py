#!/usr/bin/env python3
"""Extract gameplay-relevant information from Source Engine VMF files.

Uses only the Python standard library. The parser preserves duplicate KeyValues,
which matters for repeated entities and repeated I/O outputs in VMF files.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Iterator

SCHEMA_VERSION = 2
NUMBER_RE = re.compile(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?")
SAFE_NAME_RE = re.compile(r"[^A-Za-z0-9_.-]+")
ESC = "\x1b"

# Keep these even when they have no I/O connections: their properties are
# frequently useful when checking map compatibility in SourceMod plugins.
IMPORTANT_EXACT = {
    "func_button", "func_rot_button", "func_door", "func_breakable",
    "func_physbox", "func_movelinear", "func_tracktrain", "func_tanktrain",
    "func_ladder", "game_round_win", "game_text", "game_end",
    "point_servercommand", "point_clientcommand", "point_template",
    "point_teleport", "env_entity_maker", "team_round_timer",
    "team_control_point", "team_control_point_master", "tf_gamerules",
    "info_player_teamspawn", "info_player_start", "info_player_deathmatch",
    "info_player_counterterrorist", "info_player_terrorist",
}
IMPORTANT_PREFIXES = (
    "trigger_", "filter_", "logic_", "math_", "tf_logic_", "info_player_",
)
STAGE_CLASSES = {
    "math_counter", "math_counter_advanced", "logic_case", "logic_relay",
    "logic_branch", "logic_compare", "game_round_win", "team_control_point_master",
}


class VmfParseError(ValueError):
    """Raised when a VMF KeyValues document is malformed."""


def tokenize(text: str) -> Iterator[str]:
    """Tokenize VMF KeyValues syntax, including comments and escaped quotes."""
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch.isspace():
            i += 1
            continue
        if text.startswith("//", i):
            end = text.find("\n", i + 2)
            i = n if end < 0 else end + 1
            continue
        if ch in "{}":
            yield ch
            i += 1
            continue
        if ch == '"':
            i += 1
            chars: list[str] = []
            while i < n:
                ch = text[i]
                if ch == '"':
                    i += 1
                    break
                if ch == "\\" and i + 1 < n:
                    nxt = text[i + 1]
                    # Decode only KeyValues quote/backslash escapes. Preserve
                    # other backslashes verbatim because map values may use them.
                    if nxt in ('"', "\\"):
                        chars.append(nxt)
                        i += 2
                        continue
                    chars.append(ch)
                    i += 1
                    continue
                chars.append(ch)
                i += 1
            else:
                raise VmfParseError("Unterminated quoted string")
            yield "".join(chars)
            continue

        start = i
        while i < n and not text[i].isspace() and text[i] not in "{}":
            if text.startswith("//", i):
                break
            i += 1
        if start == i:
            end = text.find("\n", i + 2)
            i = n if end < 0 else end + 1
            continue
        yield text[start:i]


def parse_entries(tokens: Iterator[str], *, nested: bool = False) -> list[tuple[str, Any]]:
    """Parse a KeyValues object while preserving order and duplicate keys."""
    entries: list[tuple[str, Any]] = []
    while True:
        try:
            key = next(tokens)
        except StopIteration:
            if nested:
                raise VmfParseError("Unexpected end of file inside a section")
            return entries

        if key == "}":
            if not nested:
                raise VmfParseError("Unexpected closing brace")
            return entries
        if key == "{":
            raise VmfParseError("Unexpected opening brace where a key was expected")

        try:
            value = next(tokens)
        except StopIteration as exc:
            raise VmfParseError(f"Missing value for key {key!r}") from exc

        if value == "{":
            parsed_value = parse_entries(tokens, nested=True)
        elif value == "}":
            raise VmfParseError(f"Missing value for key {key!r}")
        else:
            parsed_value = value
        entries.append((key, parsed_value))


def parse_vmf_text(text: str) -> list[tuple[str, Any]]:
    return parse_entries(iter(tokenize(text)))


def direct_scalars(entries: list[tuple[str, Any]]) -> dict[str, str]:
    """Return direct scalar properties; nested sections are intentionally omitted."""
    result: dict[str, str] = {}
    for key, value in entries:
        if isinstance(value, str):
            result[key] = value
    return result


def all_values(entries: list[tuple[str, Any]], key: str) -> list[Any]:
    return [value for entry_key, value in entries if entry_key == key]


def parse_vector(value: str | None) -> list[float] | None:
    if not value:
        return None
    values = [float(item) for item in NUMBER_RE.findall(value)]
    if len(values) < 3:
        return None
    return values[:3]


def brush_bounds(entries: list[tuple[str, Any]]) -> tuple[list[float], list[float]] | None:
    points: list[tuple[float, float, float]] = []

    def visit(items: list[tuple[str, Any]]) -> None:
        for key, value in items:
            if isinstance(value, list):
                visit(value)
            elif key == "plane" and isinstance(value, str):
                nums = [float(item) for item in NUMBER_RE.findall(value)]
                if len(nums) >= 9:
                    points.extend((nums[i], nums[i + 1], nums[i + 2]) for i in range(0, 9, 3))

    visit(entries)
    if not points:
        return None
    mins = [min(point[i] for point in points) for i in range(3)]
    maxs = [max(point[i] for point in points) for i in range(3)]
    return mins, maxs


def parse_io_value(raw: str) -> dict[str, Any]:
    # Source VMFs commonly use ASCII ESC between connection fields. Some tools
    # export comma-separated values instead, so accept both representations.
    parts = raw.split(ESC) if ESC in raw else raw.split(",", 4)
    parts += [""] * (5 - len(parts))
    target, input_name, parameter, delay, max_fires = parts[:5]
    try:
        delay_value: float | str = float(delay) if delay else 0.0
    except ValueError:
        delay_value = delay
    try:
        max_fires_value: int | str = int(max_fires) if max_fires else -1
    except ValueError:
        max_fires_value = max_fires
    return {
        "target": target,
        "input": input_name,
        "parameter": parameter,
        "delay": delay_value,
        "max_fires": max_fires_value,
    }


def parse_entity(entries: list[tuple[str, Any]], index: int) -> dict[str, Any]:
    props = direct_scalars(entries)
    classname = props.get("classname", "unknown")
    connections: list[dict[str, Any]] = []
    for section in all_values(entries, "connections"):
        if not isinstance(section, list):
            continue
        for event, raw_value in section:
            if isinstance(raw_value, str):
                connection = parse_io_value(raw_value)
                connection["event"] = event
                connections.append(connection)

    origin = parse_vector(props.get("origin"))
    bounds = brush_bounds(entries)
    center = None
    if bounds:
        mins, maxs = bounds
        center = [(mins[i] + maxs[i]) / 2 for i in range(3)]

    entity: dict[str, Any] = {
        "index": index,
        "id": props.get("id") or props.get("hammerid"),
        "classname": classname,
        "targetname": props.get("targetname", ""),
        "properties": props,
        "connections": connections,
    }
    if origin is not None:
        entity["origin"] = origin
    if bounds:
        entity["brush_bounds"] = {"min": bounds[0], "max": bounds[1]}
        entity["brush_center"] = center
    elif origin is not None:
        entity["position"] = origin
    return entity


def is_relevant(entity: dict[str, Any]) -> bool:
    classname = entity["classname"].lower()
    return (
        classname in IMPORTANT_EXACT
        or classname.startswith(IMPORTANT_PREFIXES)
        or bool(entity["connections"])
    )


def map_id_for(path: Path, vmf_root: Path) -> str:
    relative = path.relative_to(vmf_root).with_suffix("")
    return SAFE_NAME_RE.sub("_", relative.as_posix().replace("/", "__"))


def summarize_map(
    path: Path,
    vmf_root: Path,
    provenance: dict[str, Any] | None = None,
) -> dict[str, Any]:
    source_bytes = path.read_bytes()
    source_sha256 = hashlib.sha256(source_bytes).hexdigest()
    text = source_bytes.decode("utf-8", errors="replace")
    root = parse_vmf_text(text)
    entity_sections = [value for key, value in root if key == "entity" and isinstance(value, list)]
    entities = [parse_entity(section, index) for index, section in enumerate(entity_sections, start=1)]
    relevant = [entity for entity in entities if is_relevant(entity)]

    class_counts = Counter(entity["classname"] for entity in entities)
    spawn_counts = Counter(
        f"{entity['classname']} TeamNum={entity['properties'].get('TeamNum', '?')}"
        for entity in entities if entity["classname"].startswith("info_player_")
    )

    by_class = lambda predicate: [e for e in relevant if predicate(e["classname"].lower())]
    timers = by_class(lambda name: name in {"team_round_timer", "logic_timer", "game_timer"})
    filters = by_class(lambda name: name.startswith("filter_"))
    teleports = by_class(lambda name: name in {"trigger_teleport", "point_teleport"})
    pushes = by_class(lambda name: name == "trigger_push")
    hurts = by_class(lambda name: name == "trigger_hurt")
    stage_logic = [e for e in relevant if e["classname"].lower() in STAGE_CLASSES]

    target_classes = {
        entity["targetname"]: entity["classname"].lower()
        for entity in entities if entity["targetname"]
    }
    command_outputs: list[dict[str, Any]] = []
    for entity in relevant:
        for connection in entity["connections"]:
            if connection["input"].lower() == "command":
                command_outputs.append({
                    "source": entity["targetname"] or entity["classname"],
                    "event": connection["event"],
                    "command": connection["parameter"],
                    "delay": connection["delay"],
                    "target": connection["target"],
                    "target_classname": target_classes.get(connection["target"], "unknown"),
                })

    server_commands = [
        item for item in command_outputs if item["target_classname"] == "point_servercommand"
    ]
    client_commands = [
        item for item in command_outputs if item["target_classname"] == "point_clientcommand"
    ]
    unclassified_commands = [
        item for item in command_outputs
        if item["target_classname"] not in {"point_servercommand", "point_clientcommand"}
    ]
    command_lines = [item["command"] for item in server_commands]
    timer_commands = [line for line in command_lines if "roundtime" in line.lower() or "timer" in line.lower()]
    stage_commands = [line for line in command_lines if "stage" in line.lower()]
    targetnames = {e["targetname"] for e in entities if e["targetname"]}
    unresolved_outputs = []
    for entity in relevant:
        for connection in entity["connections"]:
            target = connection["target"]
            if target and not target.startswith("!") and target not in targetnames:
                unresolved_outputs.append({
                    "source": entity["targetname"] or entity["classname"],
                    "event": connection["event"],
                    "target": target,
                    "input": connection["input"],
                })

    map_name = path.stem
    map_id = map_id_for(path, vmf_root)
    return {
        "schema_version": SCHEMA_VERSION,
        "map_id": map_id,
        "map_name": map_name,
        "source_file": path.relative_to(vmf_root).as_posix(),
        "source_integrity": {"size_bytes": len(source_bytes), "sha256": source_sha256},
        "provenance": provenance or {"type": "vmf"},
        "extraction": {
            "tool": "scripts/analyze_vmf.py",
            "parser": "Python standard-library KeyValues parser",
        },
        "stats": {
            "entity_count": len(entities),
            "relevant_entity_count": len(relevant),
            "connection_count": sum(len(entity["connections"]) for entity in entities),
            "class_counts": dict(sorted(class_counts.items())),
            "spawn_counts": dict(sorted(spawn_counts.items())),
        },
        "systems": {
            "round_timers": timers,
            "team_filters": filters,
            "teleports": teleports,
            "push_triggers": pushes,
            "hurt_triggers": hurts,
            "stage_logic": stage_logic,
            "command_outputs": command_outputs,
            "server_commands": server_commands,
            "client_commands": client_commands,
            "unclassified_commands": unclassified_commands,
            "timer_related_commands": timer_commands,
            "stage_related_commands": stage_commands,
        },
        "integrity_hints": {
            "unresolved_output_targets": unresolved_outputs,
            "unresolved_output_target_count": len(unresolved_outputs),
        },
        "entities": relevant,
        "warnings": [
            "VMF data describes map-authored entities; it does not prove their in-game runtime behavior.",
            "A BSP-decompiled VMF may omit editor-only entities consumed by VBSP.",
        ],
    }


def fmt_value(value: Any) -> str:
    if isinstance(value, float):
        return f"{value:g}"
    return str(value)


def render_logic(data: dict[str, Any]) -> str:
    stats = data["stats"]
    systems = data["systems"]
    lines = [
        f"=== ZE MAP LOGIC: {data['map_name']} ===",
        f"Source: {data['source_file']}",
        f"Entities: {stats['entity_count']} total; {stats['relevant_entity_count']} relevant; {stats['connection_count']} I/O connections",
        "SPAWNS: " + (", ".join(f"{key}: {value}" for key, value in stats["spawn_counts"].items()) or "none detected"),
        "",
        "ENTITY CLASS COUNTS:",
    ]
    for classname, count in sorted(stats["class_counts"].items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"  {classname}: {count}")
    lines.append("")

    sections = [
        ("ROUND TIMERS", systems["round_timers"]),
        ("TEAM FILTERS", systems["team_filters"]),
        ("TELEPORTS", systems["teleports"]),
        ("PUSH TRIGGERS", systems["push_triggers"]),
        ("HURT TRIGGERS", systems["hurt_triggers"]),
        ("STAGE / ROUND LOGIC", systems["stage_logic"]),
    ]
    selected_indexes = {entity["index"] for _, entities in sections for entity in entities}
    remaining = [entity for entity in data["entities"] if entity["index"] not in selected_indexes]
    sections.append(("OTHER RELEVANT GAMEPLAY ENTITIES", remaining))

    emitted: set[int] = set()
    for title, entities in sections:
        if not entities:
            continue
        lines.extend([f"[{title}]", ""])
        for entity in entities:
            identity = entity["index"]
            if identity in emitted:
                continue
            emitted.add(identity)
            label = f"[{entity['classname']}] id={entity.get('id') or '?'} name='{entity.get('targetname', '')}'"
            position = entity.get("brush_center") or entity.get("origin")
            if position:
                label += " position=(" + ",".join(fmt_value(v) for v in position) + ")"
            lines.append(label)
            props = entity["properties"]
            display_props = {k: v for k, v in props.items() if k not in {"id", "hammerid", "classname", "targetname", "origin"}}
            if display_props:
                pairs = ", ".join(f"{key}='{value}'" for key, value in display_props.items())
                lines.append("  props: " + pairs)
            for io in entity["connections"]:
                lines.append(
                    "  io: {event} -> {target} | {input} | {parameter} | {delay} | {max_fires}".format(
                        event=io["event"], target=io["target"], input=io["input"],
                        parameter=io["parameter"], delay=fmt_value(io["delay"]),
                        max_fires=fmt_value(io["max_fires"]),
                    )
                )
            lines.append("")

    lines.append("SERVER COMMAND OUTPUTS:")
    if systems["server_commands"]:
        for item in systems["server_commands"]:
            lines.append(f"  {item['source']} / {item['event']} (+{fmt_value(item['delay'])}s): {item['command']}")
    else:
        lines.append("  none detected")
    lines.extend([
        "",
        "INTEGRITY HINTS:",
        f"  Output targets not matched to a targetname: {data['integrity_hints']['unresolved_output_target_count']}",
        "  Treat unmatched targets as review hints; some Source special targets and map conventions are not represented as targetnames.",
        "",
    ])
    return "\n".join(lines)


def render_report(data: dict[str, Any]) -> str:
    stats = data["stats"]
    systems = data["systems"]
    lines = [
        f"# Map analysis: {data['map_name']}",
        "",
        f"Source VMF: {data['source_file']}  ",
        f"Entities: **{stats['entity_count']}** total; **{stats['relevant_entity_count']}** selected for gameplay analysis  ",
        f"Entity I/O connections: **{stats['connection_count']}**",
        "",
        "## Compatibility signals",
        "",
        "| System | Detected |",
        "|---|---:|",
        f"| Map round timers (team_round_timer / logic_timer) | {len(systems['round_timers'])} |",
        f"| Team filters | {len(systems['team_filters'])} |",
        f"| Teleport entities | {len(systems['teleports'])} |",
        f"| Push triggers | {len(systems['push_triggers'])} |",
        f"| Hurt triggers | {len(systems['hurt_triggers'])} |",
        f"| Stage / round logic entities | {len(systems['stage_logic'])} |",
        f"| Server-command outputs | {len(systems['server_commands'])} |",
        f"| Client-command outputs | {len(systems['client_commands'])} |",
        f"| Unclassified Command outputs | {len(systems['unclassified_commands'])} |",
        f"| Timer-related commands | {len(systems['timer_related_commands'])} |",
        "",
        "## Spawn entities",
        "",
    ]
    if stats["spawn_counts"]:
        lines.extend(f"- {key}: {count}" for key, count in stats["spawn_counts"].items())
    else:
        lines.append("No info_player_* entities detected.")

    lines.extend(["", "## Map-owned server commands", ""])
    if systems["server_commands"]:
        for item in systems["server_commands"]:
            lines.append(f"- {item['source']} / {item['event']} (+{fmt_value(item['delay'])}s): {item['command']}")
    else:
        lines.append("No Command outputs detected.")

    lines.extend(["", "## Client-command outputs", ""])
    if systems["client_commands"]:
        for item in systems["client_commands"]:
            lines.append(
                f"- {item['source']} / {item['event']} (+{fmt_value(item['delay'])}s): {item['command']}"
            )
    else:
        lines.append("No point_clientcommand outputs detected.")

    lines.extend(["", "## Unclassified Command outputs", ""])
    if systems["unclassified_commands"]:
        for item in systems["unclassified_commands"]:
            lines.append(
                f"- {item['source']} -> {item['target']} ({item['target_classname']}): {item['command']}"
            )
        lines.append("Review these outputs before treating them as server commands.")
    else:
        lines.append("No unclassified Command outputs detected.")

    lines.extend(["", "## Client-command outputs", ""])
    if systems["client_commands"]:
        for item in systems["client_commands"]:
            lines.append(
                f"- {item['source']} / {item['event']} (+{fmt_value(item['delay'])}s): {item['command']}"
            )
    else:
        lines.append("No point_clientcommand outputs detected.")

    lines.extend(["", "## Unclassified Command outputs", ""])
    if systems["unclassified_commands"]:
        for item in systems["unclassified_commands"]:
            lines.append(
                f"- {item['source']} -> {item['target']} ({item['target_classname']}): {item['command']}"
            )
        lines.append("Review these outputs before treating them as server commands.")
    else:
        lines.append("No unclassified Command outputs detected.")

    lines.extend(["", "## Timer-related commands", ""])
    if systems["timer_related_commands"]:
        lines.extend(f"- {command}" for command in systems["timer_related_commands"])
    else:
        lines.append("No timer-related command strings detected.")

    lines.extend(["", "## Stage logic", ""])
    if systems["stage_logic"] or systems["stage_related_commands"]:
        lines.append("Stage/round-control entities or stage-labelled commands are present. Inspect the structured JSON for full properties and I/O links.")
        lines.extend(f"- {command}" for command in systems["stage_related_commands"])
    else:
        lines.append("No obvious stage-control entities or stage-labelled commands detected.")

    lines.extend(["", "## Team filters", ""])
    if systems["team_filters"]:
        for entity in systems["team_filters"]:
            props = entity["properties"]
            lines.append(f"- {entity['targetname'] or entity['classname']}: TeamNum={props.get('TeamNum', '?')}, Negated={props.get('Negated', '?')}")
    else:
        lines.append("No filter entities detected.")

    lines.extend(["", "## Teleport / push / damage systems", ""])
    for label, entities in (("Teleports", systems["teleports"]), ("Push triggers", systems["push_triggers"]), ("Hurt triggers", systems["hurt_triggers"])):
        lines.append(f"**{label}** ({len(entities)})")
        if not entities:
            lines.append("- None detected")
        for entity in entities:
            props = entity["properties"]
            lines.append(
                f"- {entity['targetname'] or entity['classname']} — target={props.get('target', '')}, "
                f"filter={props.get('filtername', '')}, StartDisabled={props.get('StartDisabled', '?')}, "
                f"spawnflags={props.get('spawnflags', '?')}"
            )
        lines.append("")

    lines.extend(["## Entity class inventory", "", "| Classname | Count |", "|---|---:|"])
    for classname, count in sorted(stats["class_counts"].items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"| {classname} | {count} |")

    lines.extend([
        "", "## Interpretation notes", "",
        "- This is static VMF analysis, not proof of runtime behaviour.",
        "- A BSP-decompiled VMF is a reconstruction. VBSP may have consumed editor-only entities before compilation.",
        "- Unmatched output targets are review hints, not automatically confirmed map errors.",
        "- Confirm important mechanics in-game before changing plugin behaviour.",
        "",
    ])
    return "\n".join(lines)


def write_outputs(vmf_root: Path, output_root: Path, paths: Iterable[Path], provenance: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    logic_dir = output_root / "logic"
    data_dir = output_root / "data"
    reports_dir = output_root / "reports"
    for folder in (logic_dir, data_dir, reports_dir, output_root / "catalog"):
        folder.mkdir(parents=True, exist_ok=True)

    maps: list[dict[str, Any]] = []
    expected = {"logic": set(), "data": set(), "reports": set()}
    for path in sorted(paths):
        analysis = summarize_map(path, vmf_root, provenance)
        map_id = analysis["map_id"]
        logic_name = f"{map_id}_logic.txt"
        json_name = f"{map_id}.json"
        report_name = f"{map_id}.md"
        (logic_dir / logic_name).write_text(render_logic(analysis), encoding="utf-8", newline="\n")
        (data_dir / json_name).write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        (reports_dir / report_name).write_text(render_report(analysis), encoding="utf-8", newline="\n")
        expected["logic"].add(logic_name)
        expected["data"].add(json_name)
        expected["reports"].add(report_name)
        maps.append({
            "map_id": map_id,
            "map_name": analysis["map_name"],
            "source_file": analysis["source_file"],
            "entity_count": analysis["stats"]["entity_count"],
            "relevant_entity_count": analysis["stats"]["relevant_entity_count"],
            "connection_count": analysis["stats"]["connection_count"],
            "source_size_bytes": analysis["source_integrity"]["size_bytes"],
            "source_sha256": analysis["source_integrity"]["sha256"],
            "provenance": analysis["provenance"],
            "class_counts": analysis["stats"]["class_counts"],
            "server_command_count": len(analysis["systems"]["server_commands"]),
            "client_command_count": len(analysis["systems"]["client_commands"]),
            "unclassified_command_count": len(analysis["systems"]["unclassified_commands"]),
            "timer_count": len(analysis["systems"]["round_timers"]),
            "stage_logic_count": len(analysis["systems"]["stage_logic"]),
            "outputs": {
                "logic": f"logic/{logic_name}",
                "json": f"data/{json_name}",
                "report": f"reports/{report_name}",
            },
        })

    # Remove stale generated outputs so renames/deletions don't leave ghost data.
    patterns = {"logic": "*_logic.txt", "data": "*.json", "reports": "*.md"}
    for folder_name, pattern in patterns.items():
        folder = output_root / folder_name
        for existing in folder.glob(pattern):
            if existing.name not in expected[folder_name]:
                existing.unlink()

    catalog = {
        "schema_version": SCHEMA_VERSION,
        "generated_by": "scripts/analyze_vmf.py",
        "map_count": len(maps),
        "maps": maps,
    }
    (output_root / "catalog" / "index.json").write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    return maps


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vmf-root", type=Path, default=Path("vmf"), help="Root directory containing VMF files (recursive).")
    parser.add_argument("--output-root", type=Path, default=Path("."), help="Directory where logic/, data/, reports/ and catalog/ are written.")
    parser.add_argument("--input", type=Path, help="Analyze one VMF file instead of scanning --vmf-root.")
    parser.add_argument("--provenance", type=Path, help="Optional JSON provenance manifest.")
    args = parser.parse_args()
    provenance = json.loads(args.provenance.read_text(encoding="utf-8")) if args.provenance else None
    if provenance is not None and not isinstance(provenance, dict):
        parser.error("--provenance must contain a JSON object.")

    if args.input:
        one = args.input.resolve()
        if not one.is_file() or one.suffix.lower() != ".vmf":
            parser.error(f"--input must point to an existing .vmf file: {one}")
        root = one.parent
        paths = [one]
    else:
        root = args.vmf_root.resolve()
        if not root.is_dir():
            parser.error(f"VMF root directory does not exist: {root}")
        paths = sorted(path for path in root.rglob("*.vmf") if path.is_file())

    if not paths:
        print(f"No VMF files found under {root}", file=sys.stderr)
        return 1

    try:
        maps = write_outputs(root, args.output_root.resolve(), paths, provenance)
    except (OSError, UnicodeError, VmfParseError) as exc:
        print(f"VMF analysis failed: {exc}", file=sys.stderr)
        return 1

    for item in maps:
        print(
            f"{item['map_name']}: {item['entity_count']} entities, "
            f"{item['relevant_entity_count']} relevant, {item['connection_count']} I/O connections"
        )
    print(f"Analyzed {len(maps)} VMF file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
