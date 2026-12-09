# SBOM-CLI

A command line tool that builds a Software Bill of Materials (SBOM) for a directory of
source code repositories.

## Usage

```sh
python3 sbom.py /path/to/repos/
```
![alt text](image-1.png)

## Assumptions

- Any module from the Python standard library may be used (the brief's list of `json`, `csv`, `os`, `sys`, `hashlib`, `shutil` is read as examples). This includes argparse, sys, re.
- Manifests are found anywhere inside a repository, not only at its root, so monorepos are covered.
- The brief allows ignoring other folders; reading them was a deliberate choice.

## Known issues

- Manifests are read with the system's default encoding. On Windows with Python < 3.15 the default is not UTF-8, so manifests with non-ASCII content may fail to read.
- Markers, inline comments and --index-url lines.
- package-lock.json v1 (npm 6 and older) is not read.
- requirements.txt files inside virtualenvs are read as project manifests.
- An out-of-date lockfile gives the lockfile's versions.
  
## Next steps

- Match components against vulnerability data, "are we affected by CVE...".
- Use common SBOM formats like SPDX or CycloneDX.
