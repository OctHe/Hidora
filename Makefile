# Rebuild hidora.toml if the script, the template, or any file in config/ changes ($(wildcard config/*) lists them for make).
hidora.toml: render_blueprint.py blueprint/base.toml $(wildcard config/*)
	python3 render_blueprint.py

# Build the image from the blueprint. Override the defaults with IMAGE= and DISTRO=.
IMAGE ?= image-installer
DISTRO ?= fedora-43

.PHONY: image
image: hidora.toml
	sudo image-builder build $(IMAGE) --distro $(DISTRO) --blueprint hidora.toml

.PHONY: apply install save
apply:
	python3 scripts/deploy.py apply

install:
	python3 scripts/deploy.py install

save:
	python3 scripts/deploy.py save

.PHONY: clean
clean:
	rm -f hidora.toml
