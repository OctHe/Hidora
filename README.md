# Hidora

This is a custom fedora distribution with the help of image builder.

## Image Builder

Image builder is a command line tool, which is part of the tools in [osbuild](https://osbuild.org).

List all types

    image-builder list --filter distro:fedora-43

## Build Image

The blueprint file is generated from the template and predefined configuration files in 'config' directory.

Generate the blueprint file by running

    make hidora.toml

The image-builder will generate a minimal-installer by

    make image

which runs `image-builder build image-installer --distro fedora-43 --blueprint hidora.toml` as root. The image type and distro can be overridden with `IMAGE=` and `DISTRO=`.

## Deploy Configuration

The configuration files in 'config' are copied to the home directory by

    make apply

If they are edited in the home directory, copy them back to the repository by

    make save

To use them as the default files for new users, install them to /etc/skel by

    make install

which asks for sudo.


## Postinstallation

After installation, install packages that dnf does not contain with flatpak. for example:

    flatpak remote-modify --enable flathub
    flatpak install flathub md.obsidian.Obsidian

## TODO

- A browser that supports chromeless mode without address tab.


