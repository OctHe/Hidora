# Rebuild hidora.toml if the script, the template, or any file in config/ changes ($(wildcard config/*) lists them for make).
hidora.toml: render_blueprint.py blueprint/base.toml $(wildcard config/*)
	python3 render_blueprint.py

.PHONY: clean
clean:
	rm -f hidora.toml
