"""Run sbom.py against the local test fixture.

The fixture folders (tests/test_root, tests/test_root_2) are not committed.
See tests/test_root_2/EXPECTED.md for what the output should be.

Usage: python3 tests/test_sbom.py
"""
import os
import sys

# make sbom.py (one folder up) importable
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO_ROOT)

import sbom

if __name__ == "__main__":
    root_dir = sbom.cmd_line_parse()
    bom = sbom.build_sbom(root_dir.directory)
    csv_out_path = sbom.write_csv(bom, root_dir.directory)
    json_out_path = sbom.write_json(bom, root_dir.directory)

    print(f"Saved SBOM in CSV format to '{csv_out_path}'")
    print(f"Saved SBOM in JSON format to '{json_out_path}'")
