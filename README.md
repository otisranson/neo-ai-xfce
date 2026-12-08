# neo-ai-xfce

Shell and system colours for the **Neon Phosphor** XFCE setup: neon accents on a
violet-black terminal, with a boxed two-line bash prompt.

The Ghostty theme itself (palette, CRT shader, title bar) lives in
[otisranson/ghostty](https://github.com/otisranson/ghostty/tree/feature/output-delay/extra/neon-phosphor).

## Files and where they go

| File | Install to | What it is |
| --- | --- | --- |
| `bashrc` | `~/.bashrc` | Boxed two-line prompt with git branch; ❯ turns red on failure |
| `dircolors` | `~/.dircolors` | `ls` colours (the bashrc loads this file) |
| `apt/99neon-phosphor-colors` | `/etc/apt/apt.conf.d/` | Pale cyan package names in `apt install` / `upgrade`, in place of ANSI green |
| `apt/apt-colorize` | `~/.local/bin/` | Filter the bashrc runs `apt` through, so every package list is pale cyan (see below) |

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
| Host and path | pale cyan `#aaebff` |
| Git branch | ANSI bright magenta |
| ❯ | hot pink `#ff5faf`, red after a failed command |

## Install

```sh
cp dircolors ~/.dircolors
cp bashrc ~/.bashrc     # or merge the "Boxed two-line prompt" section into yours
sudo install -m 644 apt/99neon-phosphor-colors /etc/apt/apt.conf.d/
install -Dm 755 apt/apt-colorize ~/.local/bin/apt-colorize
```

Open a new shell afterwards.

## apt package lists

apt has colour settings only for the Installing, Upgrading, Removing and Downgrading
lists. It always prints Suggested, Recommended and auto-removable packages uncoloured.
To make every list pale cyan, the bashrc wraps `apt`, `apt-get` and `sudo apt …`:

- apt runs inside a pty (`script`), so progress bars, column width and prompts work as usual.
- Its output goes through `apt-colorize`, which colours the indented lines under each
  list header. The Summary counts are left alone.
- The Removing and Downgrading lists get pale cyan through `-o` options on the command line.

The wrapper only acts when output goes to a terminal and `apt-colorize` is on your `PATH`.
Otherwise it runs apt untouched.

## Notes

- The ANSI colours (user, branch, failure ❯, `ls`) come from your terminal's palette,
  so they look right with the Neon Phosphor Ghostty theme. The rest are fixed true-colour
  or 256-colour values.
- The apt file contains literal ESC bytes. Copy it as a file rather than pasting its text.
  Test it without installing anything: `apt install -s cowsay`.
- Tested on Ubuntu with apt 3.3.

## License

MIT. See [LICENSE](LICENSE).
