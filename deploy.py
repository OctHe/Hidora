#!/usr/bin/env python3
"""Synchronize config files between skel/ (repo), /etc/skel, and $HOME.

Each file under skel/ is mirrored at the same relative path in /etc/skel and in
the current user's home directory.  One side is the source and is copied over
the others:

    status   compare skel/, /etc/skel and $HOME
    apply    skel/ -> $HOME
    install  skel/ -> /etc/skel  (sudo)
    save     $HOME -> skel/
    sync     skel/ -> $HOME and /etc/skel

Use --dry-run to see what would be copied.
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve()
REPO = SCRIPT.parent
SKEL = REPO / "skel"
SYSTEM_SKEL = Path("/etc/skel")
HOME = Path.home()


def files():
    """Yield (relative path, file in skel/) for every repository config file."""
    for path in sorted(SKEL.rglob("*")):
        if path.is_file():
            yield path.relative_to(SKEL), path


def describe(path, repo_file):
    if not path.exists():
        return "missing"
    if path.is_file() and path.read_bytes() == repo_file.read_bytes():
        return "same"
    return "different"


def copy_file(source, target, dry_run):
    if dry_run:
        print(f"would copy {source} -> {target}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    print(f"copied {source} -> {target}")


def status():
    print(f"{'file':<46} {'$HOME':<12} {'/etc/skel':<12}")
    for relative, repo_file in files():
        home_file = HOME / relative
        system_file = SYSTEM_SKEL / relative
        print(
            f"{str(relative):<46} "
            f"{describe(home_file, repo_file):<12} "
            f"{describe(system_file, repo_file):<12}"
        )


def apply(dry_run):
    for relative, repo_file in files():
        copy_file(repo_file, HOME / relative, dry_run)


def save(dry_run):
    for relative, repo_file in files():
        home_file = HOME / relative
        if not home_file.exists():
            print(f"skipped {home_file} (missing)")
            continue
        copy_file(home_file, repo_file, dry_run)


def install_files(dry_run):
    if not dry_run and os.geteuid() != 0:
        # Only /etc/skel needs root; re-run just the install action through sudo.
        try:
            return subprocess.run(
                ["sudo", sys.executable, str(SCRIPT), "install"]
            ).returncode
        except FileNotFoundError:
            print("sudo not found; run install as root", file=sys.stderr)
            return 1

    for relative, repo_file in files():
        copy_file(repo_file, SYSTEM_SKEL / relative, dry_run)
    return 0


def main():
    parser = argparse.ArgumentParser(
        prog="deploy.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "action",
        choices=("status", "apply", "install", "save", "sync"),
        help="status: compare; apply: repo -> ~; install: repo -> /etc/skel; "
        "save: ~ -> repo; sync: repo -> ~ and /etc/skel",
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="print what would be copied"
    )
    args = parser.parse_args()

    # install may run as root (or re-exec itself through sudo); the other
    # actions must run as the user who owns the home directory.
    if args.action != "install" and os.geteuid() == 0:
        print(
            "run apply, save, sync and status as your normal user, not root",
            file=sys.stderr,
        )
        return 1

    if args.action == "status":
        status()
        return 0
    if args.action == "apply":
        apply(args.dry_run)
        return 0
    if args.action == "install":
        return install_files(args.dry_run)
    if args.action == "save":
        save(args.dry_run)
        return 0

    apply(args.dry_run)
    return install_files(args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
