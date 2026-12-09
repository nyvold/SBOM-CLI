"""
Usage: python3 tests/test_sbom.py
"""
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO_ROOT)

import sbom

if __name__ == "__main__":
    sbom.main()
