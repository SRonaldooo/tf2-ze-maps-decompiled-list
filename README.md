# TF2 Zombie Escape Map Research

A research repository for inspecting Team Fortress 2 Zombie Escape maps and identifying map-authored systems that matter to SourceMod plugins such as [Redline ZE](https://github.com/SRonaldooo/redline-ze).

The repository keeps **original/decompiled VMF inputs** separate from **generated analysis**:

| Path | Purpose |
|---|---|
| `vmf/` | VMF files that have been reviewed and intentionally added to the repository |
| `logic/` | Human-readable summaries of gameplay entities and entity I/O |
| `data/` | Structured JSON analysis for scripts, comparisons and future tooling |
| `reports/` | Per-map Markdown reports highlighting plugin compatibility signals |
| `catalog/index.json` | Machine-readable index of all analyzed maps |
| `scripts/analyze_vmf.py` | Standard-library VMF parser and analysis generator |
| `.github/workflows/` | Automated VMF analysis and on-demand BSP decompilation |

## What the analysis looks for

The extractor preserves entity properties and I/O connections for gameplay-relevant entities. Its JSON and catalog include a SHA-256 fingerprint of every analyzed VMF. BSP-decompiled analysis also records the BSP hash, BSPSource version and Steam App ID in provenance metadata, without storing the download URL. Command outputs are classified by their receiving entity: point_servercommand outputs are reported as server commands, point_clientcommand outputs are kept separate, and unresolved or other targets are flagged for review. It highlights:

- `team_round_timer`, `logic_timer` and map-issued `roundtime` commands;
- `point_servercommand` / `point_clientcommand` and their command outputs;
- `filter_*` entities, including team filters and negation settings;
- spawn entities and their `TeamNum` values;
- `trigger_teleport`, `trigger_push` and `trigger_hurt` entities;
- buttons, doors, breakables, relays, counters, cases and round-win logic;
- unresolved entity-output targets as **review hints**, not automatic proof of a broken map.

This is deliberately a compatibility aid, not an automatic plugin patcher. Static VMF data does not prove how a map behaves once loaded by the game. Test map-specific findings on a server before changing Redline ZE.

## Analyze VMFs already in the repository

Requirements: Python 3.10 or newer. The analyzer uses only the Python standard library.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/analyze_vmf.py --vmf-root vmf --output-root .
```

The script scans `vmf/` recursively and regenerates `logic/`, `data/`, `reports/` and `catalog/index.json`. Stale generated map files are removed when their source VMF has been removed or renamed.

The **Analyze VMF maps** GitHub Actions workflow performs the same test and generation steps when VMFs or the analyzer change. It commits generated outputs to `main` when there are changes.

## Decompile a BSP into a VMF

Yes. This repository uses **[BSPSource](https://github.com/ata4/bspsrc)**, an open-source Source-engine BSP decompiler. It reconstructs a VMF from a compiled `.bsp`; it does not recover the exact original Hammer project. Some editor-only entities are consumed by VBSP during compilation and cannot be perfectly restored. Source 2 and GoldSrc maps are not supported by BSPSource. See the [upstream limitations](https://github.com/ata4/bspsrc#limitations-and-known-bugs).

### On-demand GitHub workflow

1. Open the repository's **Actions** tab.
2. Select **Decompile BSP and analyze**.
3. Choose **Run workflow**.
4. Supply a direct HTTPS download URL for the `.bsp` file.
5. Enter a safe map name (letters, digits, `.`, `_` and `-`), and leave App ID at `440` for Team Fortress 2.
6. Optionally enable embedded-file extraction when you also need custom packed models/materials. It is not needed for entity and I/O analysis.
7. Download the `ze-map-bsp-analysis` artifact after the workflow succeeds.

The artifact contains the reconstructed VMF, readable logic summary, structured JSON, Markdown report, decompiler log and provenance.json. The manifest records the source BSP SHA-256, file size, BSPSource version and Steam App ID; it does not record the download URL. **The workflow does not commit the BSP or VMF to this repository.** Review the output, map author's permissions and attribution requirements before adding a VMF to `vmf/`.

The workflow downloads the pinned BSPSource `v1.4.8` Linux bundle and verifies its published SHA-256 before running it. The tool is downloaded at execution time; its binary is not vendored in this repository.

### Local decompilation

Download the appropriate BSPSource release from its [official releases page](https://github.com/ata4/bspsrc/releases). On Linux, the bundled `bspsrc.sh` launcher starts the CLI whenever command-line arguments are supplied. For TF2, use App ID `440`:

```bash
./bspsrc.sh --appid 440 -o /path/to/vmf/ze_map_name_d.vmf /path/to/ze_map_name.bsp
python3 scripts/analyze_vmf.py --input /path/to/vmf/ze_map_name_d.vmf --output-root ./analysis-output
```

Add `--unpack_embedded` to the BSPSource command if you also need assets packed inside the BSP. Keep the original BSP unchanged.

## Data and redistribution policy

A decompiled VMF is derived from a map author's compiled work. This repository does not claim ownership of map designs, entities, custom assets or other third-party content. Before committing or redistributing a VMF, BSP, extracted model, material, sound or other asset, check the map's licence and obtain any permission that is required. Keep author, map-version and source-download attribution with each contribution. Do not upload server-only or otherwise restricted map files.

The analysis scripts and workflows are separate from map assets. No licence for third-party map content is implied by this repository.

## Known limitations

- BSP decompilation is lossy; brush geometry, keyvalues and some entity information may differ from the original source.
- VBSP can permanently consume internal entities such as `func_instance`, `func_instance_parms`, `func_instance_origin`, `func_viscluster` and `info_no_dynamic_shadow`.
- Packed assets may need to be extracted separately to view a map correctly in Hammer; they are not needed for the text-based entity analysis.
- VMF entity I/O and target references are reported as found in the file. Runtime filters, game logic, plugins and map scripts can change the effective behaviour.
- Unmatched output targets are diagnostic hints. Some special target conventions and dynamically created entities may not appear as ordinary `targetname` values.

## Upstream tool

BSPSource: <https://github.com/ata4/bspsrc>  
Pinned release: `v1.4.8`  
The project uses BSPSource's published Linux release archive at workflow runtime rather than copying its binaries into this repository.
