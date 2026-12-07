#!/usr/bin/env python3
"""Deploy the config files to $HOME or /etc/skel, or save them back.

    python3 scripts/deploy.py apply     config/ -> ~
    python3 scripts/deploy.py install   config/ -> /etc/skel   (asks for sudo)
    python3 scripts/deploy.py save      ~ -> config/
"""

import argparse
import os
import shutil
import sys
from pathlib import Path

# config/<name> <-> <path> under $HOME and under /etc/skel
files = {
    "tmux.conf": ".config/tmux/tmux.conf",
    "vimrc": ".vim/vimrc",
}

parser = argparse.ArgumentParser(
    prog="deploy.py",
    description=__doc__,
    formatter_class=argparse.RawDescriptionHelpFormatter,
)
parser.add_argument(
    "action",
    choices=("apply", "install", "save"),
    help="apply: config/ -> ~, install: config/ -> /etc/skel, save: ~ -> config/",
)
action = parser.parse_args().action

if action == "install" and os.geteuid() != 0:
    # /etc/skel belongs to root: re-run this script through sudo.
    os.execvp("sudo", ["sudo", sys.executable] + sys.argv)

for name, path in files.items():
    if action == "save":
        source = Path.home() / path
        target = Path("config") / name
    elif action == "install":
        source = Path("config") / name
        target = Path("/etc/skel") / path
    else:
        source = Path("config") / name
        target = Path.home() / path
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    print("copied", source, "->", target)
