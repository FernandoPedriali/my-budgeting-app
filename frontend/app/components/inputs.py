"""Input components."""

from typing import Callable, Optional

from nicegui import ui


def labeled_input(
    label: str,
    *,
    value: Optional[str] = None,
    placeholder: str = "",
    on_change: Optional[Callable] = None,
    password: bool = False,
) -> ui.input:
    """Standard labeled input."""
    field = ui.input(label=label, value=value, password=password).props("outlined dense")
    if placeholder:
        field.props(f"placeholder={placeholder}")
    if on_change:
        field.on("update:model-value", lambda e: on_change(e.value))
    return field


def search_input(placeholder: str, *, on_change: Optional[Callable] = None) -> ui.input:
    """Search input with icon."""
    field = ui.input(placeholder=placeholder).props("outlined dense clearable prepend-icon=search")
    if on_change:
        field.on("update:model-value", lambda e: on_change(e.value))
    return field
