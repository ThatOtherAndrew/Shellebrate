from pathlib import PurePath

from textual.widgets import MarkdownViewer

from shellebrate import Terminal93

# noinspection MarkdownUnresolvedFileReference
# language=Markdown
MESSAGE = """
# 🐚 Shellebrate!

> Build your own TUI app and earn prizes :D

## What's a TUI?

A **T**erminal **U**ser **I**nterface is an interface drawn using text characters, such that it can be rendered within
the graphical constraints of a standard terminal. It's what you're looking at **right now** - everything you see,
including the windows, icons, borders, and more, are just **plain text characters**.

Originally, TUIs were used as a friendlier alternative to CLIs (Command-Line Interfaces). However, they've lingered
around to this day and are still especially popular amongst developers. Well-known examples include
[htop](https://htop.dev/), [vim](https://www.vim.org/), and [ranger](https://github.com/ranger/ranger).

TUIs are very cool, and **you should make one!** :D

## What could I make?

You could:

- **Recreate a desktop utility**, like [Textual Paint](https://github.com/1j01/textual-paint)!
- **Make something pretty**, like [Asciiquarium](https://github.com/cmatsuoka/asciiquarium) or
  [cbonsai](https://gitlab.com/jallbrit/cbonsai)!
- **Build a game**, like [SSHTron](https://github.com/zachlatta/sshtron)!
- **Create a client**, like [WeeChat](https://weechat.org/) or [Discordo](https://github.com/ayn2op/discordo)!
- **Your own thing** - surprise me! :O

## Any prizes?

Yes! For **every 5 hours** you spend working on your TUI, you'll get **$20** in server credits to run your app on!

Oh, and if I think your project is particularly cool, I'll send you some
[tasty Guylian seashells](https://guylian.com/product/seashells/) as a treat :)

## How do I start?

The [Textual](https://textual.textualize.io/) Python framework is the easiest way to get started in my opinion. However,
if Python isn't your cup of tea, there are also alternatives such as
[Bubble Tea](https://github.com/charmbracelet/bubbletea) (Go), [Ink](https://github.com/vadimdemedes/ink) (ReactJS) and
[Ratatui](https://ratatui.rs/) (Rust).

If you want some help getting started, then check out the **⚡ Quickstart app** on the desktop!

---

— ⚝
"""


class WelcomeMarkdown(MarkdownViewer):
    app: Terminal93

    def __init__(self) -> None:
        super().__init__(MESSAGE)

    async def go(self, location: str | PurePath) -> None:
        self.app.notify(location, title='🔗 Opened in browser', timeout=4)
