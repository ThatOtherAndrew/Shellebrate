from textual.app import ComposeResult
from textual.containers import VerticalScroll
from textual.widget import Widget
from textual.widgets import Markdown, TabbedContent

from shellebrate import Terminal93

# language=Markdown
TEMPLATE = """
# ⚡ Quickstart

## 1. Setup

Firstly, ensure you have Python installed from the [official website]. Then, create a **virtual environment**, activate
it, and install the `textual` and `textual-dev` packages:

```shell
python -m venv .venv
source .venv/bin/activate
pip install textual textual-dev
```

## 2. Creating an App

Next, let's create our Textual `App` class. Create the `main.py` file with the following content:

```python
import textual

...
```
"""

class Quickstart(Widget):
    app: Terminal93

    def compose(self) -> ComposeResult:
        with TabbedContent('Textual (Python)', 'Bubble Tea (Go)', 'Ink (ReactJS)', 'Ratatui (Rust)'):
            with VerticalScroll():
                yield Markdown(TEMPLATE)
            with VerticalScroll():
                yield Markdown('TODO')
            with VerticalScroll():
                yield Markdown('TODO')
            with VerticalScroll():
                yield Markdown('TODO')
