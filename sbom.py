import argparse
import os 

MANIFESTS = ["requirements.txt", "package.json"]
SKIP_DIRS = [".git", "__pycache__", "node_modules"]
# 1: takes dir as input, recursivlt finds all requirements.txt and package.json
# 2: saves absolute path of entry
def cmd_line_parse():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "directory",
        help="a directory containing 1 or more subdirectories of source code repositories",
    )
    args = parser.parse_args()
    return args

def subdir_iter(directory):
    manifests = []
    for root, dirs, files in os.walk(directory):
        dirs[:] = [dir for dir in dirs if dir not in SKIP_DIRS]
        for name in files:
            if name in MANIFESTS:
                manifests.append(os.path.join(root, name))
    return manifests
def check_manifests(files):
    manifests = []
    for manifest in MANIFESTS:
        i = files.find(manifest)
        manifests.append(files[i])
    
    return manifests



if __name__ == "__main__":
    root_dir = cmd_line_parse()
    subdir_iter(root_dir.directory)