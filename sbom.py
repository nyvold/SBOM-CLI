import argparse
import os 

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

def subdir_iter(root):
    for root, dirs, files in os.walk(root.directory):
        print(root)
        print(dirs)
        print(files)



if __name__ == "__main__":
    root_dir = cmd_line_parse()
    subdir_iter(root_dir)