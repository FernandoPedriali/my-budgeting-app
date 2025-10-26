from nicegui import ui


def base_input(label: str):
    base_text_input = ui.input(label).props().classes("w-full")
    return base_text_input


def date_input(label: str):
    date = base_input(label)
    with date:
        with ui.menu().props("no-parent-event") as menu:
            with ui.date().bind_value(date):
                with ui.row().classes("justify-end"):
                    ui.button("Fechar", on_click=menu.close).props("flat")
    with date.add_slot("append"):
        ui.icon("edit_calendar").on("click", menu.open).classes("cursor-pointer")
    return date


def amount_input(label: str):
    value_input = base_input(label).props('prefix="R$" mask="#,##" fill-mask="0" reverse-fill-mask')
    return value_input
