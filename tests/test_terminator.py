# SPDX-FileCopyrightText: 2027 VectorFrost contributors
# SPDX-License-Identifier: GPL-3.0-or-later
"""Validate Terminator profiles and the layout tree without opening a terminal."""

from pathlib import Path

from configobj import ConfigObj, Section


def check_layouts(path, count):
    config = ConfigObj(
        str(path), interpolation=False, raise_errors=True, file_error=True
    )
    profiles = config["profiles"]
    layouts = config["layouts"]
    assert isinstance(profiles, Section) and "default" in profiles.sections
    assert isinstance(layouts, Section) and "default" in layouts.sections
    assert len(layouts) == count and not layouts.scalars, path
    for name in layouts.sections:
        layout = layouts[name]
        assert isinstance(layout, Section) and not layout.scalars, name
        windows = 0
        commands = []
        for key in layout.sections:
            node = layout[key]
            assert isinstance(node, Section)
            kind = node["type"]
            assert kind in {"Window", "Terminal", "HPaned", "VPaned"}, (name, key)
            if kind == "Window":
                assert not node["parent"], (name, key)
                windows += 1
                continue
            # Every pane must reach a window through valid, acyclic parent links.
            seen = {key}
            parent = node["parent"]
            while True:
                assert parent in layout.sections and parent not in seen, (
                    name,
                    key,
                    parent,
                )
                seen.add(parent)
                container = layout[parent]
                assert isinstance(container, Section)
                if container["type"] == "Window":
                    break
                assert container["type"] in {"HPaned", "VPaned"}, (name, parent)
                parent = container["parent"]
            if kind == "Terminal":
                assert node["profile"] in profiles.sections, (
                    name,
                    key,
                    node["profile"],
                )
                command = node["command"]
                assert isinstance(command, str) and command.strip(), (name, key)
                commands.append(command)
        assert windows == 1 and commands, name
        if count == 1:
            assert len(layout.sections) == 2, name
            assert commands == ["/bin/zsh -i"], name


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run the tests without Python optimization")
    check_layouts(Path(__file__).resolve().parents[1] / "src/config", 1)
