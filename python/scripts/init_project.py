# SPDX-License-Identifier: MIT
#!/usr/bin/env python3
"""Initialize a new project from the template."""

import os
import shutil
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: init_project.py <project_name>")
        sys.exit(1)

    name = sys.argv[1]
    if os.path.exists(name):
        print(f"Error: {name} already exists.")
        sys.exit(1)

    shutil.copytree(".", name, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
    print(f"✅ Project initialized in ./{name}")

if __name__ == "__main__":
    main()
