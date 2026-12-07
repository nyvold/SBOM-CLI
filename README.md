# SBOM-CLI

A command line tool that builds a Software Bill of Materials (SBOM) for a directory of
source code repositories. It finds every `requirements.txt` (pip) and `package.json` (npm)
and writes one entry per dependency to `sbom.csv` and `sbom.json`.

Written in Python 3 using only the standard library.

<!-- TODO: one or two sentences on what the SBOM is for, e.g. answering
     "are we affected by CVE-XXXX in package Y version Z, and where?" -->

## Usage

```sh
python3 sbom.py /path/to/repos/
```

<!-- TODO: paste real example output once the tool runs, e.g.
Found 7 repositories in '/path/to/repos/'
Saved SBOM in CSV format to '/path/to/repos/sbom.csv'
Saved SBOM in JSON format to '/path/to/repos/sbom.json'
-->

### Output columns

<!-- TODO: fill in once the columns are final. Suggested shape: -->

| Column | Meaning |
|---|---|
| `name` | Package name as written in the manifest |
| `version_spec` | Version requirement exactly as written (`^18.2.0`, `>=2.7,<3`, may be empty) |
| `version` | Exact version, **only** when it is known exactly; empty otherwise (#6) |
| `type` | `pip` or `npm` |
| `path` | Absolute path of the manifest the entry was found in |
| `purl` | Package URL, if implemented (#7) |
| `commit` | Git commit of the repository, if implemented (#10) |
| `source` | `declared`, `lockfile` or `installed`, if implemented (#11) |

### Exit codes

<!-- TODO: list each exit code and when it happens (#4) -->

## Scan scope and exclusions

**Rule: exclusions exist only to keep the data accurate, never for speed.** A security tool
should rather be slow than incomplete, because a tidy-looking SBOM that silently misses
components gives false assurance.

The question asked for every folder is: *does reading it as a manifest give true
information about what this project depends on?*

| Folder | Handling | Why |
|---|---|---|
| `.git/` | Excluded | Git's own data. It never ships and contains no real manifests, so skipping it loses nothing. |
| `__pycache__/` | Excluded | Compiled bytecode. Never contains manifests, so skipping it loses nothing. |
| `node_modules/` | Not read as project manifests | `node_modules/x/package.json` lists **x's own** requirements as ranges. Reporting them as this project's dependencies would be wrong data. The packages there do run, though: see below. |
| Virtualenvs (any folder containing `pyvenv.cfg`, e.g. `.venv/`, `venv/`) | Not read as project manifests | Same reason. Installed packages are described by `site-packages/*.dist-info`, not by a `requirements.txt` that happens to be inside. |

**Deliberately not excluded**, even though they may be noisy:

- `tests/`, `examples/`, `docs/`: whether they ship depends on the repo, and the tool can't
  know that from a folder name.
- `vendor/`, `third_party/`, `_vendor/`: third-party code copied into the repo ships with it,
  which is exactly what an SBOM must show.
- `dist/`, `build/`: bundled output can contain shipped code.
- `devDependencies`: they don't run in production, but a compromised build tool can tamper
  with everything that ships. <!-- TODO: say whether these are marked with a scope column -->

**Installed packages.** `node_modules` and virtualenvs contain code that really runs, so the
plan (#11) is to record each installed package's own name and version with
`source = installed`, instead of skipping them. Exact versions of everything npm resolves,
including indirect dependencies, come from `package-lock.json` (#9).
<!-- TODO: update this paragraph to match what is actually implemented -->

## Assumptions

<!-- TODO: confirm or edit each one -->

- Any module from the Python standard library may be used (the brief's list of `json`, `csv`,
  `os`, `sys`, `hashlib`, `shutil` is read as examples). No third-party packages.
- A repository is a subdirectory of the given directory that contains `.git` (a folder, or a
  file in git worktrees and submodules).
- Manifests are found anywhere inside a repository, not only at its root, so monorepos are
  covered.
- Symlinked folders are not followed. This avoids loops and scanning outside the given
  directory.
- `version` is filled only when the exact version is known. A range is never presented as a
  version, because vulnerability scanners can't match against ranges.
- Running the tool again overwrites `sbom.csv` and `sbom.json` in the scanned directory.

## Testing

```sh
python3 tests/test_sbom.py
```

This runs the tool against `tests/test_root_2/`, a fixture with exactly **200** dependency
entries that must be counted, plus decoys in folders that must be skipped. See
`tests/test_root_2/EXPECTED.md` for the per-file breakdown.

The fixture folders are not committed: git can't store the fake `.git` folders inside them,
so a committed copy would be incomplete. They only exist locally for now.

## Known issues

<!-- TODO: keep this list honest as you go. Candidates: -->

- `requirements.txt` options are not followed: `-r other.txt`, `-c constraints.txt`, `-e .`
- `git+https://...` and URL requirements have no version
- Only `requirements.txt` and `package.json` are read: not `pyproject.toml`, `setup.py`,
  `Pipfile`, `poetry.lock`, `yarn.lock` or `pnpm-lock.yaml`
- A git submodule inside a repo is reported as part of the outer repo
- Manifests are read with the system's default encoding. On Windows with Python < 3.15 the
  default is not UTF-8, so manifests with non-ASCII content may fail to read
- A repository that commits its `node_modules` ships it; see #11
- The SBOM describes what is declared, not what is installed, unless #11 is implemented

## Next steps

<!-- TODO: pick the ones you'd actually do next -->

- Match components against vulnerability data via the OSV API (`urllib`, standard library),
  to answer "are we affected by CVE-…?" directly
- CycloneDX output that tools like grype can scan (#12)
- SPDX output
- VEX support: record which known vulnerabilities do not actually affect the product
- An exclusions file in the repo (`--exclude`), with every excluded path listed in the output
- Support for more manifest and lock file formats (see Known issues)
