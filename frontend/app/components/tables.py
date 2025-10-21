"""Data table helpers."""

from typing import Iterable, Sequence

from nicegui import ui


def simple_table(columns: Sequence[str], rows: Iterable[Sequence[str]]) -> ui.table:
    """Render a simple data table."""
    table = ui.table(columns=[{"name": c, "label": c, "field": c, "align": "left"} for c in columns], rows=[])
    table.props("flat square bordered")
    table.classes("rounded-xl")

    # Convert rows iterable to dictionaries expected by NiceGUI
    nice_rows = []
    for row in rows:
        nice_rows.append({col: value for col, value in zip(columns, row)})
    table.rows = nice_rows
    return table

