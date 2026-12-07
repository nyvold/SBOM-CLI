import argparse
import os 
import json
import re

MANIFESTS = ["requirements.txt", "package.json"]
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
                "path": path
            })
    return entries

def make_entries(path):
    if path.endswith("package.json"):
        return parse_package(path)
    else:
        return parse_requirements(path)
    


def subdir_iter(directory):
    manifests = []
    directory = os.path.abspath(directory)
    for root, dirs, files in os.walk(directory):
        dirs[:] = [dir for dir in dirs if dir not in SKIP_DIRS]
        for name in files:
            if name in MANIFESTS:
                manifests.append(os.path.join(root, name))
    return manifests

def build_sbom(directory):
    sbom = []
    for path in subdir_iter(directory):
        sbom.extend(make_entries(path))
    return sbom


if __name__ == "__main__":
    root_dir = cmd_line_parse()
    out = build_sbom(root_dir.directory)
    print(out)