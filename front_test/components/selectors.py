from nicegui import ui


def selector(label: str, options: dict):
    return ui.select(
        options=options,
        label=label,
        with_input=True,  # Permite que o usuário digite para filtrar a lista
    ).classes("flex-1 w-full")
