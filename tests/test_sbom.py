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

FIXTURE = os.path.join(REPO_ROOT, "tests", "test_root_2")


if __name__ == "__main__":
    entries = sbom.build_sbom(FIXTURE)
    csv_path = sbom.write_csv(entries, FIXTURE)

    print(f"{len(entries)} entries (expected 214 until #15 and #16 are done, then 200)")
    print(f"Saved SBOM in CSV format to '{csv_path}'")
