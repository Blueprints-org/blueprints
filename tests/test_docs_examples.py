"""Run every executable code block in the documentation, so a broken example fails the test suite.

markdown-exec only logs a warning when a code block raises, and the docs build still succeeds, so these tests are
the only place where a broken example is caught.
"""

import re
import textwrap
from pathlib import Path
from typing import Any

import matplotlib as mpl
import matplotlib.pyplot as plt
import pytest

DOCS_DIR = Path(__file__).parents[1] / "docs"
EXEC_BLOCK = re.compile(
    r"^(?P<indent>[ \t]*)```python (?P<options>[^\n]*exec=\"on\"[^\n]*)\n(?P<code>.*?)^(?P=indent)```",
    re.MULTILINE | re.DOTALL,
)
SESSION = re.compile(r'session="([^"]+)"')
# Any fence that markdown-exec would execute, in whatever language, fence style or truthy value
ANY_EXEC_FENCE = re.compile(r"^[ \t]*(?:`{3,}|~{3,})[^\n]*\bexec=\"?(?P<value>[^\"\s]*)\"?[^\n]*$", re.MULTILINE)
SUPPORTED_EXEC_FENCE = re.compile(r"^[ \t]*```python [^\n]*exec=\"on\"")
DISABLED_EXEC_VALUES = {"off", "false", "no", "0"}


def _pages_with_code_blocks() -> list[Path]:
    return sorted(page for page in DOCS_DIR.rglob("*.md") if EXEC_BLOCK.search(page.read_text(encoding="utf-8")))


def test_every_executable_code_block_is_tested() -> None:
    """Test that every code block markdown-exec runs uses the form these tests recognise, so none is skipped silently."""
    unrecognised = []
    for page in sorted(DOCS_DIR.rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        for fence in ANY_EXEC_FENCE.finditer(text):
            if fence["value"].lower() in DISABLED_EXEC_VALUES or SUPPORTED_EXEC_FENCE.match(fence.group(0)):
                continue
            line = text.count("\n", 0, fence.start()) + 1
            unrecognised.append(f"{page.relative_to(DOCS_DIR).as_posix()}:{line}: {fence.group(0).strip()}")

    assert not unrecognised, (
        'These code blocks are executed by markdown-exec but not by these tests. Write them as ```python exec="on" '
        "or extend EXEC_BLOCK in this file:\n" + "\n".join(unrecognised)
    )


@pytest.mark.parametrize("page", _pages_with_code_blocks(), ids=lambda page: page.relative_to(DOCS_DIR).as_posix())
def test_code_blocks_run_without_errors(page: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that all code blocks on a page run, sharing variables between blocks of the same session."""
    monkeypatch.chdir(tmp_path)  # some examples write files, such as report.tex
    mpl.use("Agg")
    sessions: dict[str, dict[str, Any]] = {}

    for number, block in enumerate(EXEC_BLOCK.finditer(page.read_text(encoding="utf-8")), start=1):
        session = SESSION.search(block["options"])
        namespace = sessions.setdefault(session.group(1), {"__name__": "__main__"}) if session else {"__name__": "__main__"}
        code = compile(textwrap.dedent(block["code"]), f"{page.name}, code block {number}", "exec")
        exec(code, namespace)

    plt.close("all")
