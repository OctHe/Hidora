# Modora

Modora is a personal Fedora configuration, packaged as an RPM.  It used to be
built as a custom image with image-builder.
The package is installed on Fedora Workstation, so the desktop
environment is provided by the base system and is not a dependency.

## Branches

- `main`: the Modora RPM package.
- [`ISO`](https://github.com/OctHe/Modora/tree/ISO): the last image-builder ISO
  version.  It is no longer updated.

## Package contents

The package installs `skel/` into `/etc/skel`, so every new user gets these
files:

| Source | Installed as |
| --- | --- |
| `skel/.vim/vimrc` | `/etc/skel/.vim/vimrc` |
| `skel/.config/tmux/tmux.conf` | `/etc/skel/.config/tmux/tmux.conf` |
| `skel/.pylintrc` | `/etc/skel/.pylintrc` |
| `skel/.infokey` | `/etc/skel/.infokey` |
| `skel/.local/share/applications/top.desktop` | `/etc/skel/.local/share/applications/top.desktop` |
| `skel/.local/share/applications/screenfetch.desktop` | `/etc/skel/.local/share/applications/screenfetch.desktop` |

`screenfetch.desktop` runs screenfetch and then waits for a key press, so the
terminal does not close immediately.

The `%post` script sets `SHELL=/usr/bin/nu` in `/etc/default/useradd` with
`useradd -D`, matching the old blueprint's useradd configuration.  The other
values in that file are Fedora's defaults and are left alone.

The package requires the packages from the former blueprint: evolution,
Nushell, ack, vim-enhanced, screenfetch, tmux, cmake, make, ctags, cscope,
python3-pip, pylint, python3-isort, octave, octave-communications,
octave-signal, and info.

## Build

The RPM is built in place from the current working tree, so uncommitted changes
are included:

```bash
TOPDIR="$PWD/rpmbuild"

mkdir -p "$TOPDIR"/{BUILD,BUILDROOT,RPMS,tmp}
rpmbuild -bb --build-in-place \
    --define "_topdir $TOPDIR" \
    --define "_tmppath $TOPDIR/tmp" \
    modora.spec
```

The binary RPM is written to `rpmbuild/RPMS/noarch/`.

## Install

```bash
sudo dnf install rpmbuild/RPMS/noarch/modora-*.rpm
```

## Synchronizing configurations

`skel/` is the repository copy.  The same relative paths exist under
`/etc/skel` and in the current user's home.  `deploy.py` is a development and
debugging helper for this repository; it is not installed by the RPM.  Use it
only while working on the repository:

    ./deploy.py status    # compare repo, $HOME and /etc/skel
    ./deploy.py apply     # repo -> $HOME
    ./deploy.py install   # repo -> /etc/skel (asks for sudo)
    ./deploy.py save      # $HOME -> repo
    ./deploy.py sync      # repo -> $HOME and /etc/skel

Add `--dry-run` to preview a copy, for example:

    ./deploy.py apply --dry-run

`apply`, `install`, and `save` copy unconditionally in their direction.  If the
home copy has changes you want to keep, run `save` before `apply`; use `status`
to see which copies differ.  Run `apply`, `save`, `status`, and `sync` as your
normal user; `install` (and the `/etc/skel` part of `sync`) asks for sudo itself.

### Installed systems

The RPM writes only to `/etc/skel`.  `useradd` copies that directory when it
creates a new user, so users that already exist when the RPM is installed,
including the account that runs `dnf install`, are not changed.

`deploy.py` is not part of the RPM and cannot be used on an installed system to
update existing home directories.  Existing configurations are intentionally
left untouched; if an existing user wants the packaged files, the files have to
be copied from `/etc/skel` manually.

## Postinstallation

After installation, install packages that dnf does not contain with flatpak.  For
example:

    flatpak remote-modify --enable flathub
    flatpak install flathub md.obsidian.Obsidian

## TODO

- A browser that supports chromeless mode without address tab.
