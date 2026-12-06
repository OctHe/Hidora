# Every file lives in config/: {{name}} in the template is replaced by config/<name>.
# Add a name here when you add a new {{name}} placeholder to blueprint/base.toml.
files = ("tmux.conf", "vimrc")

with open("blueprint/base.toml", encoding="utf-8") as f:
    blueprint = f.read()

for name in files:
    with open("config/" + name, encoding="utf-8") as f:
        blueprint = blueprint.replace("{{" + name + "}}", f.read())

with open("hidora.toml", "w", encoding="utf-8") as f:
    f.write(blueprint)
