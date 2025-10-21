"""Base layout utilities."""

from typing import Callable, Iterable, Optional

from nicegui import ui

NAV_ITEMS = [
    {"label": "Dashboard", "icon": "space_dashboard", "route": "/"},
    {"label": "Transações", "icon": "receipt_long", "route": "/transactions"},
    {"label": "Contas", "icon": "account_balance", "route": "/accounts"},
    {"label": "Categorias", "icon": "label", "route": "/categories"},
    {"label": "Design System", "icon": "palette", "route": "/design-system"},
]


def _sidebar(active_route: str) -> None:
    """Render sidebar component."""

    with ui.column().classes(
        "w-64 h-screen bg-slate-100 dark:bg-slate-900 border-r "
        "border-slate-200/70 dark:border-slate-800/60"
    ):
        with ui.row().classes("items-center justify-between w-full p-4"):
            ui.icon("account_balance_wallet", size="2rem").classes("text-primary")
            ui.label("My Budget").classes("text-lg font-semibold")

        with ui.column().classes("gap-1 w-full px-2"):
            for item in NAV_ITEMS:
                is_active = item["route"] == active_route
                row_classes = "px-3 py-3 rounded-lg items-center gap-3 transition-colors"
                base_classes = (
                    " bg-primary text-white hover:bg-primary/90"
                    if is_active
                    else " text-slate-700 dark:text-slate-200 hover:bg-slate-200 dark:hover:bg-slate-800"
                )

                with ui.link(target=item["route"]).classes("w-full no-underline"):
                    with ui.row().classes(row_classes + base_classes):
                        ui.icon(item["icon"], size="1.4rem")
                        ui.label(item["label"]).classes("text-sm font-medium")


def _header(title: str, breadcrumb: Optional[Iterable[str]]) -> None:
    """Render header row."""
    with ui.row().classes(
        "w-full h-16 px-6 items-center justify-between border-b border-slate-200 "
        "dark:border-slate-800 bg-white dark:bg-slate-900"
    ):
        with ui.column().classes("gap-1"):
            if breadcrumb:
                with ui.row().classes("items-center gap-2 text-sm text-slate-500 dark:text-slate-400"):
                    for idx, crumb in enumerate(breadcrumb):
                        if idx:
                            ui.icon("chevron_right", size="1rem").classes("opacity-60")
                        ui.label(crumb)
            ui.label(title).classes("text-xl font-semibold")

        with ui.row().classes("items-center gap-3"):
            dark_mode = ui.dark_mode()
            ui.switch("Modo escuro").bind_value(dark_mode, "value").props("color=primary")


def create_layout(
    title: str,
    *,
    active_route: str,
    breadcrumb: Optional[Iterable[str]] = None,
    content: Optional[Callable[[], None]] = None,
) -> None:
    """Render base layout with sidebar, header and content."""
    with ui.row().classes("w-full h-screen m-0 p-0 gap-0 overflow-hidden"):
        _sidebar(active_route)
        with ui.column().classes("flex-1 h-screen overflow-hidden"):
            _header(title, breadcrumb)
            with ui.column().classes(
                "flex-1 overflow-auto px-6 py-6 gap-4 bg-slate-50 dark:bg-slate-950"
            ):
                if content:
                    content()
