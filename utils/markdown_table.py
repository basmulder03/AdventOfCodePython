"""
Markdown table formatting.
"""
from typing import Any, List, Sequence


def _clean(value: Any) -> str:
    """Keep a value from breaking out of its table cell."""
    return str(value).replace("\r", " ").replace("\n", " ").replace("|", "\\|")


def _pad(text: str, width: int, alignment: str) -> str:
    if alignment == "right":
        return text.rjust(width)
    if alignment == "center":
        return text.center(width)
    return text.ljust(width)


def _separator(width: int, alignment: str) -> str:
    # Spans the cell including the space on either side, so the pipes line up
    start = ":" if alignment in ("left", "center") else "-"
    end = ":" if alignment in ("right", "center") else "-"
    return start + "-" * width + end


def format_table(headers: Sequence[str], rows: Sequence[Sequence[Any]],
                 alignments: Sequence[str]) -> List[str]:
    """
    Format a markdown table that is aligned both when rendered and as plain text.

    Don't put emoji in headers or cells: their width differs per font, which
    shifts the columns in the plain text.

    Args:
        headers: Column titles
        rows: One sequence of cell values per row
        alignments: "left", "center" or "right" for each column

    Returns:
        The table as a list of lines
    """
    table = [[_clean(cell) for cell in row] for row in [headers, *rows]]
    widths = [max(3, *(len(row[i]) for row in table)) for i in range(len(headers))]

    lines = [
        "| " + " | ".join(map(_pad, row, widths, alignments)) + " |"
        for row in table
    ]
    lines.insert(1, "|" + "|".join(map(_separator, widths, alignments)) + "|")
    return lines
