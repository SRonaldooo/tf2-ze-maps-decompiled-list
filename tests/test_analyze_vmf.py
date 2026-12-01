import json
import tempfile
import unittest
from pathlib import Path

from scripts.analyze_vmf import parse_vmf_text, summarize_map, write_outputs


ROOT = Path(__file__).parent
FIXTURE = ROOT / "fixtures" / "sample.vmf"


def read_fixture_text():
    # Represent Source VMF's ASCII ESC I/O separator in a normal text fixture.
    return FIXTURE.read_text(encoding="utf-8").replace(r"\x1b", "\x1b")


class VmfParserTests(unittest.TestCase):
    def test_preserves_repeated_outputs_and_nested_sections(self):
        root = parse_vmf_text(read_fixture_text())
        entities = [value for key, value in root if key == "entity"]
        self.assertEqual(len(entities), 7)
        logic_auto = entities[1]
        connections = [value for key, value in logic_auto if key == "connections"][0]
        self.assertEqual(len(connections), 2)

    def test_extracts_plugin_relevant_map_systems(self):
        with tempfile.TemporaryDirectory() as temp:
            vmf_root = Path(temp) / "vmf"
            vmf_root.mkdir()
            vmf = vmf_root / "ze_sample.vmf"
            vmf.write_text(read_fixture_text(), encoding="utf-8")
            analysis = summarize_map(vmf, vmf_root)
            self.assertEqual(analysis["stats"]["entity_count"], 7)
            self.assertEqual(len(analysis["systems"]["round_timers"]), 1)
            self.assertEqual(len(analysis["systems"]["team_filters"]), 1)
            self.assertEqual(len(analysis["systems"]["teleports"]), 1)
            self.assertEqual(len(analysis["systems"]["stage_logic"]), 1)
            self.assertEqual(len(analysis["systems"]["server_commands"]), 2)
            self.assertEqual(analysis["systems"]["timer_related_commands"], ["roundtime_new 1800"])

    def test_writes_text_json_report_and_catalog(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            vmf_root = base / "vmf"
            output_root = base / "out"
            vmf_root.mkdir()
            (vmf_root / "ze_sample.vmf").write_text(read_fixture_text(), encoding="utf-8")
            provenance = {"type": "bsp-decompiled", "decompiler": "BSPSource", "decompiler_version": "v1.4.8", "steam_app_id": 440, "bsp_sha256": "abc123", "bsp_size_bytes": 12345}
            items = write_outputs(vmf_root, output_root, [vmf_root / "ze_sample.vmf"], provenance)
            self.assertEqual(len(items), 1)
            self.assertTrue((output_root / "logic" / "ze_sample_logic.txt").is_file())
            data_path = output_root / "data" / "ze_sample.json"
            report_path = output_root / "reports" / "ze_sample.md"
            catalog_path = output_root / "catalog" / "index.json"
            self.assertTrue(report_path.is_file())
            data = json.loads(data_path.read_text(encoding="utf-8"))
            self.assertEqual(data["map_name"], "ze_sample")
            self.assertEqual(data["provenance"]["decompiler_version"], "v1.4.8")
            self.assertEqual(len(data["source_integrity"]["sha256"]), 64)
            self.assertGreater(data["source_integrity"]["size_bytes"], 0)
            catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
            self.assertEqual(catalog["schema_version"], 2)
            self.assertEqual(catalog["map_count"], 1)
            self.assertEqual(catalog["maps"][0]["source_sha256"], data["source_integrity"]["sha256"])


    def test_classifies_server_and_client_command_outputs(self):
        vmf_text = read_fixture_text() + """
entity
{
    "id" "8"
    "classname" "point_clientcommand"
    "targetname" "client_commands"
}
entity
{
    "id" "9"
    "classname" "logic_relay"
    "targetname" "client_relay"
    "connections"
    {
        "OnTrigger" "client_commands\x1bCommand\x1bsay client only\x1b0\x1b-1"
    }
}
"""
        with tempfile.TemporaryDirectory() as temp:
            vmf_root = Path(temp)
            vmf_path = vmf_root / "ze_commands.vmf"
            vmf_path.write_text(vmf_text, encoding="utf-8")
            analysis = summarize_map(vmf_path, vmf_root)
            systems = analysis["systems"]
            self.assertEqual(len(systems["server_commands"]), 2)
            self.assertEqual(len(systems["client_commands"]), 1)
            self.assertEqual(len(systems["unclassified_commands"]), 0)
            self.assertEqual(systems["client_commands"][0]["command"], "say client only")

if __name__ == "__main__":
    unittest.main()
