# Hidora

This is a custom fedora distribution with the help of image builder.

## Image Builder

Image builder is a command line tool, which is part of the tools in [osbuild](https://osbuild.org).

List all types

    image-builder list --filter distro:fedora-43

## Build

The blueprint file is generated from the template and predefined configuration files in 'config' directory.

Generate the blueprint file by running

    make hidora.toml

## Customization

The image-builder will generate a minimal-installer

    sudo image-builder build image-installer --distro fedora-43 --blueprint hidora.toml

## Postinstall

After installation, install packages that dnf does not contain with flatpak. for example:

    flatpak remote-modify --enable flathub
    flatpak install flathub md.obsidian.Obsidian

## TODO

- A browser that supports chromeless mode without address tab.


