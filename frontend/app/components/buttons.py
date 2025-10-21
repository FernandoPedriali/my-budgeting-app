"""Button components built on top of NiceGUI."""

from typing import Callable, Optional

from nicegui import ui


def _button(
    label: str,
    *,
    icon: Optional[str] = None,
    on_click: Optional[Callable] = None,
    color: str = "primary",
    variant: str = "contained",
) -> ui.button:
    props = {
        "contained": "",
        "outline": "outline",
        "ghost": "flat",
    }.get(variant, "")

    button = ui.button(label, on_click=on_click, icon=icon).props(f"{props} color={color}")
    button.classes("text-sm font-medium px-4 py-2 rounded-lg")
    return button


def primary_button(label: str, *, icon: Optional[str] = None, on_click: Optional[Callable] = None) -> ui.button:
    """Primary call-to-action button."""
    return _button(label, icon=icon, on_click=on_click, color="primary", variant="contained")


def secondary_button(label: str, *, icon: Optional[str] = None, on_click: Optional[Callable] = None) -> ui.button:
    """Secondary button with outline style."""
    return _button(label, icon=icon, on_click=on_click, color="primary", variant="outline")


def tertiary_button(label: str, *, icon: Optional[str] = None, on_click: Optional[Callable] = None) -> ui.button:
    """Minimal ghost button."""
    return _button(label, icon=icon, on_click=on_click, color="primary", variant="ghost")

