# neo-ai-xfce

Shell, system and desktop settings for the **Neon Phosphor** XFCE setup: neon accents on a
violet-black terminal, with a boxed two-line bash prompt. Setting up a new machine? See
[Fresh install](#fresh-install).

The Ghostty theme itself (palette, CRT shader, title bar) lives in
[otisranson/ghostty](https://github.com/otisranson/ghostty/tree/feature/output-delay/extra/neon-phosphor).

## Files and where they go

| File | Install to | What it is |
| --- | --- | --- |
| `bashrc.template` | `~/.bashrc.neon-phosphor` | Boxed two-line prompt with git branch (❯ turns red on failure), the apt colour wrapper, and optional bun and Rust paths. Sourced from Ubuntu's stock `~/.bashrc` |
| `dircolors` | `~/.dircolors` | `ls` colours (Ubuntu's stock `~/.bashrc` loads this file) |
| `apt/99neon-phosphor-colors` | `/etc/apt/apt.conf.d/` | Package names: pale cyan for installs, hot pink for upgrades and removals; hot pink field names in `apt show` |
| `apt/apt-colorize` | `~/.local/bin/` | Filter the bashrc runs `apt` through, so the lists apt leaves uncoloured are pale cyan too (see below) |
| `conky/conky.conf` | `~/.config/conky/` | Desktop panel: hot pink clock, weather, CPU, memory, disk, network, load (see below) |
| `conky/weather.py` | `~/.config/conky/` | Current weather for conky, read from the XFCE weather plugin's cache (no network or API key) |
| `claude/neon-phosphor.json` | `~/.claude/themes/` | Claude Code theme: hot pink accents, cyan permissions, mint text on violet-black (see below) |
| `packages.txt` | — | Ubuntu packages the desktop uses (themes, font, conky, dock, weather plugin) |
| `xfce/xfconf/*.xml` | `~/.config/xfce4/xfconf/xfce-perchannel-xml/` | XFCE appearance, window manager, panel, desktop, keyboard shortcuts and notifications. The weather location is blank: set yours in the panel's weather plugin |
| `xfce/backdrops/*.png` | `/usr/share/xfce4/backdrops/` | The wallpaper (made with geometric-wallpapers) |
| `autostart/*.desktop` | `~/.config/autostart/` | Starts conky and Cairo-Dock at login, 5 s after the compositor |
| `cairo-dock/current_theme/` | `~/.config/cairo-dock/` | The dock: launchers, plug-ins and look. The weather plug-in's location code is blank |

## Prompt

```
┌─[user@host]─[~/path]─[branch*]─[hh:mm am]
└─❯
```

| Part | Colour |
| --- | --- |
| Frame | slate lavender `#8787af` |
| User | mint (ANSI bright green) |
| `@` and clock | near-white `#dadada` |
| Host | hot pink `#ff5faf` |
| Path | pale cyan `#aaebff` |
| Git branch | ANSI bright magenta |
| ❯ | hot pink `#ff5faf`, red after a failed command |

## Install

```sh
cp dircolors ~/.dircolors
install -Dm 644 bashrc.template ~/.bashrc.neon-phosphor
grep -qF '.bashrc.neon-phosphor' ~/.bashrc || echo '[ -f ~/.bashrc.neon-phosphor ] && . ~/.bashrc.neon-phosphor' >> ~/.bashrc
sudo install -m 644 apt/99neon-phosphor-colors /etc/apt/apt.conf.d/
install -Dm 755 apt/apt-colorize ~/.local/bin/apt-colorize
install -Dm 644 claude/neon-phosphor.json ~/.claude/themes/neon-phosphor.json
install -Dm 644 conky/conky.conf ~/.config/conky/conky.conf
install -Dm 755 conky/weather.py ~/.config/conky/weather.py
conky -d -c ~/.config/conky/conky.conf
```

Open a new shell afterwards. In Claude Code, pick **Neon Phosphor** with `/theme`.

`bashrc.template` is public, so keep tokens and keys out of it. Put anything secret in a
file of its own, such as `~/.bashrc.local` with `chmod 600`, and source that from `~/.bashrc`.

## Fresh install

On a new Xubuntu (or Ubuntu with XFCE added), from this folder:

1. **Packages:** `grep -v '^#' packages.txt | xargs sudo apt install -y`
2. **Shell, apt, conky and Claude theme:** the [Install](#install) commands above.
3. **Ghostty:** the steps in the
   [Neon Phosphor README](https://github.com/otisranson/ghostty/tree/feature/output-delay/extra/neon-phosphor).
4. **Wallpaper, autostart and dock:**
   ```sh
   sudo install -Dm 644 xfce/backdrops/*.png -t /usr/share/xfce4/backdrops/
   install -Dm 644 autostart/*.desktop -t ~/.config/autostart/
   mkdir -p ~/.config/cairo-dock && cp -r cairo-dock/current_theme ~/.config/cairo-dock/
   ```
5. **XFCE settings.** XFCE keeps these in memory while you're logged in and can write
   over copied files, so do this from a text console (Ctrl+Alt+F3) while logged out of
   the desktop:
   ```sh
   pkill xfconfd
   install -Dm 644 xfce/xfconf/*.xml -t ~/.config/xfce4/xfconf/xfce-perchannel-xml/
   ```
   Then log in to the desktop (Ctrl+Alt+F1 or F7).
6. **Cursors:** Material light cursors (`material_light_cursors` in `~/.icons`) are a
   third-party theme and aren't in this repo. Install them from their own project, or copy
   `~/.icons` from your backup.
7. **Weather:** set your location in the panel's weather plugin (right-click it →
   Properties). conky reads the same data.

## apt package lists

apt has colour settings only for the Installing, Upgrading, Removing and Downgrading
lists. It always prints Suggested, Recommended and auto-removable packages uncoloured.
To colour those too, the bashrc wraps `apt`, `apt-get` and `sudo apt …`:

- apt runs inside a pty (`script`), so progress bars, column width and prompts work as usual.
- Its output goes through `apt-colorize`, which colours the indented lines under each
  list header pale cyan. Upgrading and REMOVING lists keep apt's own colour (hot pink,
  from the apt file). The Summary counts are left alone.
- The Downgrading list gets pale cyan through an `-o` option on the command line.

| List | Colour |
| --- | --- |
| Installing, Installing dependencies, Downgrading, Suggested, Recommended, … | pale cyan `#aaebff` |
| Upgrading, REMOVING | hot pink `#ff69b4` |
| `apt show` field names and package name | hot pink `#ff69b4` |

The wrapper only acts when output goes to a terminal and `apt-colorize` is on your `PATH`.
Otherwise it runs apt untouched.

## Claude Code theme

`claude/neon-phosphor.json` builds on Claude Code's `dark-ansi` theme and overrides the
colours below. Anything it doesn't override comes from your terminal's ANSI palette.

The two marker colours only glow with the Neon Phosphor Ghostty shader. Keep them
in step with `SEL_KEY` and `OPT_KEY` in its `shaders/crt.glsl`, and use them for nothing else.

| Element | Colour |
| --- | --- |
| Claude accent, prompt border shimmer | hot pink `#ff2bd6` (shimmer `#ff7ae6`) |
| Selection | marker `#0c3a1a`: the Ghostty shader makes it see-through and pulses a green halo around it |
| Text | mint `#c4ffc4` |
| Secondary and inactive text | lavender grey `#c8c3e0` |
| Permission prompts | cyan `#00f0ff` |
| Suggestions and highlighted menu options | marker `#00eef8`, near-identical to cyan: the Ghostty shader pulses a cyan halo around it |
| Plan mode | pale cyan `#7af8ff` |
| Auto-accept | light pink `#ff7ae6` |
| Message backgrounds | deep violet `#1a1029` |
| Prompt border | dusk violet `#4a3b66` |
| Success / error / warning | hot pink `#ff5faf` / red `#ff2e63` / peach-orange `#ff9c5f` |

## Conky

`conky/conky.conf` sits top right on the desktop, on a translucent violet-black panel.

| Element | Colour |
| --- | --- |
| Clock digits | hot pink `#ff69b4` |
| AM/PM, memory and disk bars, "offline" | peach-orange `#ff9c5f` |
| Section headings, upload graph | magenta `#ff2bd6` |
| Values, logo, download graph | cyan `#00f0ff` |
| Text | mint `#c4ffc4` |
| Rules | dim violet `#4a3b66` |

The weather lines need the XFCE panel's Weather Update plugin, whose cache the script reads.
The network section watches `wlo1`; change it if your Wi-Fi interface has another name.

## Peach-orange accent

`#ff9c5f` replaces the old amber across the setup. Keep these in step when changing it:

| Where | Setting |
| --- | --- |
| Ghostty (`config.ghostty`) | `palette = 3` and `4` = `#ff9c5f`; bright `11` and `12` = `#ffbd94` |
| Conky (`conky/conky.conf`) | `color4 = 'ff9c5f'` (AM/PM, memory and disk bars, "offline") |
| Claude Code (`claude/neon-phosphor.json`) | `warning` |

Ghostty's ANSI blue slots use the accent too, so anything a program draws in blue shows peach.

## Notes

- The ANSI colours (user, branch, failure ❯, `ls`) come from your terminal's palette,
  so they look right with the Neon Phosphor Ghostty theme. The rest are fixed true-colour
  or 256-colour values.
- The apt file contains literal ESC bytes. Copy it as a file rather than pasting its text.
  Test it without installing anything: `apt install -s cowsay`.
- Tested on Ubuntu with apt 3.3.

## License

MIT. See [LICENSE](LICENSE).
