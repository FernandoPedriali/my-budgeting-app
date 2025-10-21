"""Card components."""

from typing import Any, Optional

from nicegui import ui


def surface_card(title: Optional[str] = None, *, subtitle: Optional[str] = None) -> ui.card:
    """Create a surface card with optional header."""
    card = ui.card().classes("surface-card elevated p-5 rounded-2xl")
    if title:
        with card:
            ui.label(title).classes("text-lg font-semibold")
            if subtitle:
                ui.label(subtitle).classes("text-sm text-slate-500 dark:text-slate-400")
    return card


def metric_card(
    title: str,
    value: str,
    *,
    icon: Optional[str] = None,
    trend: Optional[str] = None,
) -> ui.element:
    """Create a metric card for dashboards."""
    with surface_card() as card:
        with ui.row().classes("w-full items-start justify-between"):
            with ui.column().classes("gap-2"):
                ui.label(title).classes("text-sm text-slate-500 dark:text-slate-400")
                ui.label(value).classes("text-2xl font-semibold")
                if trend:
                    ui.label(trend).classes("text-xs text-slate-400 dark:text-slate-500")
            if icon:
                ui.icon(icon, size="2rem").classes("text-primary")
    return card

