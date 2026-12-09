import argparse
import os 
import json
import re
import csv
import sys

MANIFESTS = ["requirements.txt", "package.json", "package-lock.json"]
SKIP_DIRS = [".git", "__pycache__", "node_modules"]
JSON_DEP_FIELDS = ["dependencies", "devDependencies", "peerDependencies", "optionalDependencies"]


def cmd_line_parse():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "directory",
        help="a directory containing 1 or more subdirectories of source code repositories",
    )
    return parser.parse_args()


def parse_requirements(path):
    entries = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith("#") or line == "":
                continue
            name = re.split(r"[<>=!~]", line)[0].strip()
            version = line[len(name):].strip()

            entries.append({
                "name": name,
                "version": version,
                "type": "pip",
                "scope": "",
                "path": path
            })
    return entries


def parse_package(path):
    entries = []
    with open(path, "r") as f:
        manifest = json.load(f)
    for field in JSON_DEP_FIELDS:
        dependencies = manifest.get(field, {})
        for name, version in dependencies.items():
            entries.append({
                "name": name, 
                "version": version, 
                "type": "npm", 
                "scope": field,
                "path": path
            })
    return entries

def parse_packagelock(path):
    entries = []
    with open(path, "r") as f:
        lockfile = json.load(f)
    if "packages" not in lockfile:
        return parse_package(os.path.join(os.path.dirname(path), "package.json"))
    for key, info in lockfile["packages"].items():
            if "node_modules/" not in key:
                continue
            if info.get("link"):
                continue
            if info.get("dev"):
                scope = "devDependencies"
            elif info.get("optional"):
                scope = "optionalDependencies"
            else:
                scope = "dependencies"
            entries.append({
                "name": key.split("node_modules/")[-1], 
                "version": info.get("version", ""), 
                "type": "npm", 
                "scope": scope,
                "path": path
            })


def make_entries(path):
    if path.endswith("package-lock.json"):
        return parse_packagelock(path)
    elif path.endswith("package.json"):
        return parse_package(path)
    else:
        return parse_requirements(path)
    

def subdir_iter(directory):
    manifests = []
    for root, dirs, files in os.walk(directory):
        dirs[:] = sorted([dir for dir in dirs if dir not in SKIP_DIRS])
        for name in sorted(files):
            if name == "package.json" and "package-lock.json" in files:
                continue
            if name in MANIFESTS:
                manifests.append(os.path.join(root, name))
    return manifests


def build_sbom(directory):
    sbom = []
    for path in subdir_iter(directory):
        try:
            sbom.extend(make_entries(path))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
            print(f"warning: skipping '{path}': {e}", file=sys.stderr)
    return sbom


def write_csv(sbom, directory):
    path = os.path.join(directory, "sbom.csv")
    with open(path, "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["name", "version", "type", "scope", "path"]) # header

        for e in sbom: # e for entry
            writer.writerow([e["name"], e["version"], e["type"], e["scope"], e["path"]])
    return path
        

def write_json(sbom, directory):
    path = os.path.join(directory, "sbom.json")
    data = {
        "root": directory,
        "entries": sbom
    }
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
        
    return path


def count_repos(directory):
    if os.path.exists(os.path.join(directory, ".git")): 
        return 1
    count = 0
    for name in os.listdir(directory):
        if os.path.exists(os.path.join(directory, name, ".git")):
            count += 1
    return count


def error(message, code):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(code)


def main():
    root_dir = cmd_line_parse()
    directory = root_dir.directory

    if not os.path.exists(directory):
        error(f"'{directory}' does not exist", 1)
    if not os.path.isdir(directory):
        error(f"'{directory}' is not a directory", 1)

    directory = os.path.abspath(directory)
    repo_count = count_repos(directory)
    if repo_count == 0:
        print(f"warning: no git repositories found in '{directory}'", file=sys.stderr)
    print(f"Found {repo_count} repositories in '{directory}'")

    sbom = build_sbom(directory)
    
    csv_path = write_csv(sbom, directory)
    json_path = write_json(sbom, directory)

    print(f"Saved SBOM in CSV format to '{csv_path}'")
    print(f"Saved SBOM in JSON format to '{json_path}'")


if __name__ == "__main__":
    main()