# SBOM-CLI

A command line tool that builds a Software Bill of Materials (SBOM) for a directory of
source code repositories.

## Usage

```sh
python3 sbom.py /path/to/repos/
```
![alt text](image.png)
<!-- TODO: paste real example output once the tool runs, e.g.
Found 7 repositories in '/path/to/repos/'
Saved SBOM in CSV format to '/path/to/repos/sbom.csv'
Saved SBOM in JSON format to '/path/to/repos/sbom.json'
-->


## Assumptions

<!-- TODO: confirm or edit each one -->

- Any module from the Python standard library may be used (the brief's list of `json`, `csv`, `os`, `sys`, `hashlib`, `shutil` is read as examples). This includes argparse, sys, re.
- Manifests are found anywhere inside a repository, not only at its root, so monorepos are covered.
- Running the tool again overwrites `sbom.csv` and `sbom.json` in the scanned directory.

## Known issues

<!-- TODO: keep this list honest as you go. Candidates: -->

- `requirements.txt` options are not followed: `-r other.txt`, `-c constraints.txt`, `-e .`
- `git+https://...` and URL requirements have no version
- Only `requirements.txt` and `package.json` are read: not `pyproject.toml`, `setup.py`, `Pipfile`, `poetry.lock`, `yarn.lock` or `pnpm-lock.yaml`
- A git submodule inside a repo is reported as part of the outer repo
- Manifests are read with the system's default encoding. On Windows with Python < 3.15 the default is not UTF-8, so manifests with non-ASCII content may fail to read.

## Next steps

<!-- TODO: pick the ones you'd actually do next -->

- Match components against vulnerability data via the OSV API (`urllib`, standard library), to answer "are we affected by CVE-…?" directly.
- CycloneDX output that tools like grype can scan (#12)
- SPDX output
- VEX support: record which known vulnerabilities do not actually affect the product
- An exclusions file in the repo (`--exclude`), with every excluded path listed in the output
- Support for more manifest and lock file formats (see Known issues)
