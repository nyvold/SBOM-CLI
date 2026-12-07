# test_root_2: expected results

Run: `python3 sbom.py test_root_2`

**Expected total: 200 entries.** If you get **250**, the folder filtering is broken
(the 50 extra entries live in `node_modules/`, `.git/`, `.venv/`, `venv/`, `__pycache__/`).

## Counted (200)

| File | Entries | Notes |
|---|---:|---|
| `mender-gui/package.json` | 107 | copy of `test_root/package.json` (44 deps + 63 devDeps) |
| `cf-remote/requirements.txt` | 1 | copy of `test_root/requirements.txt` |
| `py-service/requirements.txt` | 20 | comments, blank lines, inline comment, extras, ranges, `~=`, `!=`, no version, env markers |
| `web-dashboard/package.json` | 25 | 15 deps + 10 devDeps |
| `monorepo/package.json` | 5 | devDependencies only, no `dependencies` key |
| `monorepo/packages/api/package.json` | 10 | 7 deps + 3 devDeps, includes `workspace:*` |
| `monorepo/packages/ui/package.json` | 8 | 6 deps + 2 devDeps, includes `workspace:*` |
| `monorepo/packages/types/package.json` | 0 | no dependency keys at all |
| `monorepo/services/worker/requirements.txt` | 12 | first line is `--index-url ...` (an option, not a dependency) |
| `data-pipeline/requirements.txt` | 12 | includes extras `smart-open[s3]` |
| `docs-site/` | 0 | git repo with no manifests: should warn, not crash |
| **Total** | **200** | 10 manifest files (9 with entries) |

## Decoys, must be skipped (50)

| File | Entries |
|---|---:|
| `mender-gui/node_modules/react/package.json` | 1 |
| `mender-gui/node_modules/@babel/core/package.json` | 15 |
| `mender-gui/node_modules/axios/node_modules/form-data/package.json` | 3 |
| `cf-remote/.git/package.json` | 3 |
| `py-service/.venv/lib/python3.12/site-packages/pip/_vendor/requirements.txt` | 8 |
| `py-service/__pycache__/requirements.txt` | 2 |
| `web-dashboard/node_modules/vite/package.json` | 9 |
| `monorepo/node_modules/lodash.merge/package.json` | 2 |
| `monorepo/packages/ui/node_modules/clsx/package.json` | 2 |
| `data-pipeline/venv/lib/python3.11/site-packages/airflow/requirements.txt` | 5 |
| **Total** | **50** |

## Git commits (for the optional commit column)

The `.git` folders are minimal fakes (HEAD + refs only, no objects), so `git log`
will fail on them; reading `.git/HEAD` directly works. Three layouts are covered:

| Repo | Layout | Expected commit |
|---|---|---|
| `mender-gui` | HEAD → refs/heads/main | `48ddf22f067956fe1c77777fd1f4d32594e3becd` |
| `cf-remote` | HEAD → refs/heads/main | `32b9d78a24a16a62cefa6fe60ab65baf82d0238e` |
| `py-service` | HEAD → refs/heads/main | `ade54dafd67024ee0b1ff77db808cb64d8364130` |
| `web-dashboard` | HEAD → packed-refs | `222f9828a522d6927ad81e0c33cb5a758370969a` |
| `monorepo` | HEAD → refs/heads/main | `46cec4dbb087a7b43490e8c82b6899fa32937bd9` |
| `data-pipeline` | detached HEAD (sha in HEAD) | `f5ec365dc4bc45c2675ca2a79862cbc494ba3ffe` |
| `docs-site` | HEAD → refs/heads/main | `293199f09f8c5eaaf40f68c34881d8a722fec789` |
