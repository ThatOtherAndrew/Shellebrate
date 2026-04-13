from textual.widgets import Markdown

from shellebrate import Terminal93

# noinspection MarkdownUnresolvedFileReference
# language=Markdown
MESSAGE = """
# 🐚 Shellebrate!

TODO: write info here

— ⚝
"""


class WelcomeMarkdown(Markdown):
    app: Terminal93

    def __init__(self) -> None:
        super().__init__(MESSAGE)
