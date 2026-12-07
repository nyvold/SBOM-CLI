import argparse
import os 
import json

MANIFESTS = ["requirements.txt", "package.json"]
SKIP_DIRS = [".git", "__pycache__", "node_modules"]
JSON_DEP_FIELDS = ["dependencies", "devDependencies", "peerDependencies", "optionalDependencies"]

def cmd_line_parse():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "directory",
        help="a directory containing 1 or more subdirectories of source code repositories",
    )
    args = parser.parse_args()
    return args

def make_entries(path):
    # entry requires name, version, type (npm or pip), absolute path
    if path.endswith("package.json"):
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

        
    else:
        return [] # do requirements parsing
    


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