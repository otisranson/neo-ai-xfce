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
```

Open a new shell afterwards.

## Notes

- The ANSI colours (user, branch, failure ❯, `ls`) come from your terminal's palette,
  so they look right with the Neon Phosphor Ghostty theme. The rest are fixed true-colour
  or 256-colour values.
- The apt file contains literal ESC bytes. Copy it as a file rather than pasting its text.
  Test it without installing anything: `apt install -s cowsay`.
- Tested on Ubuntu with apt 3.3.

## License

MIT. See [LICENSE](LICENSE).
