<!-- SPDX-FileCopyrightText: 2026-2027 VectorFrost contributors -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# VectorFrost Terminator

[![Version v1.0.0](https://img.shields.io/badge/version-v1.0.0-126E78)](https://github.com/obriante/VectorFrost-Terminator/tree/v1.0.0) [![Verification](https://github.com/obriante/VectorFrost-Terminator/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/obriante/VectorFrost-Terminator/actions/workflows/verify.yml) [![License GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-147D72)](LICENSE)

Use a dark Terminator palette and a single Zsh pane.

![The integrated monitoring layout in Terminator with btop above Zsh and Host Dials TUI. The standalone palette uses a single pane.](screenshots/terminator.png)

The integrated monitoring layout in Terminator with btop above Zsh and Host Dials TUI. The standalone palette uses a single pane. Captured in an Arch Linux VM running GNOME Classic 51.2 with the full VectorFrost profile.

## Install on Arch Linux

Use the [manual steps](#manual-installation) below with a regular account and the default home directory layout. For automated setup, use [VectorFrost Arch](https://github.com/obriante/VectorFrost-Arch). Both projects use the same paths. Choose one method per component.

### Prerequisites

Use an up-to-date Arch system and Git with SHA-256 repository support. `git clone` downloads the project and `cd` opens its directory. Skip those two steps if you already have the checkout open. Run `pacman` to install the required packages. The `--needed` flag skips up-to-date packages. Only package installation needs sudo.

```bash
git clone --branch v1.0.0 --single-branch https://github.com/obriante/VectorFrost-Terminator.git
cd VectorFrost-Terminator
sudo pacman -S --needed terminator zsh
```

Close Terminator before editing its configuration. Use Files or another terminal.

### Manual installation

From a clean checkout, work in the project root as your desktop user. Check the destinations below first. Stop if a target exists or its path contains a symbolic link. Existing parent directories such as `~/.config` are fine.

Create the destination directories with `mkdir -p`, then copy the listed sources. The `-R` flag includes subdirectories and `--no-clobber` preserves existing files. Run the commands from the project root. Press Ctrl+H in Files to see hidden destinations.

```bash
mkdir -p ~/.config/terminator
cp -R --no-clobber src/config ~/.config/terminator/
```

| Source | Destination |
|---|---|
| `src/config` | `~/.config/terminator/config` |

#### Manual verification

Record your previous settings and follow [Activate](#activate). Close Terminator before copying the file. Reopen it and check the dark palette and single Zsh pane. Close all windows before removing the configuration.

## Dependencies

The install command combines build and runtime requirements. Use the test packages when running checks locally.

| Role | Packages |
|---|---|
| Runtime | terminator, zsh |
| Build | None |
| Additional test packages | python, python-configobj |

### Optional integrations

- `adwaita-fonts` for preferred monospace font

## Activate

Start Terminator after installation. Close it before removal. The suite includes multi-pane layouts with the monitoring and full profiles.

## Keyboard shortcuts

The standalone palette preserves Terminator's own shortcuts. These optional bindings operate at an interactive Zsh prompt when the key sequences are available.

| Shortcut | Action | Provided by |
|---|---|---|
| F5 | Open lazygit or Yazi. | Zsh Flight Deck with the corresponding tools, or the productivity profile |
| F6 | Open Host Dials TUI on the network page. | Suite monitoring module |
| F7 | Open Host Dials TUI on the hardware overview. | Suite monitoring module |
| F8 | Launch btop with a layout chosen by terminal height. | Suite monitoring module |

The full profile includes both modules. F5–F7 require `TERMINATOR_UUID`. F8 also works in other terminals.

[All suite shortcuts by profile](https://github.com/obriante/VectorFrost-Arch#keyboard-shortcuts)

## Manual removal

Close the component and undo the changes described under [Activate](#activate). Restore any previous settings and remove any shortcuts you added. Review the Destination column under [Manual installation](#manual-installation). Move only the files or component directories you installed to the Trash. Keep later edits and shared parent directories. Leave system packages installed.

## Testing

From the project root, run these checks with the listed dependencies installed.

```bash
python3 -IB tests/test_terminator.py
```

GitHub Actions runs this test on the shipped profile. It checks the layout tree, profile references and single Zsh pane without launching Terminator. Follow the [manual verification steps](#manual-verification) to check the appearance.

## Author and license

[Orazio Briante](AUTHOR)

Copyright © 2026–2027 VectorFrost contributors.

Original VectorFrost Terminator material is available under the GNU General Public License, version 3 or any later version, without warranty. See [LICENSE](LICENSE) for the full terms. External applications, libraries, plugins and third-party elements visible in the screenshot retain their respective licenses.
