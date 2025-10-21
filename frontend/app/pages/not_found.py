"""Custom 404 page."""

from nicegui import ui


@ui.page("/404")
def not_found_page() -> None:
    """Render 404 page."""
    with ui.column().classes(
        "w-full h-screen items-center justify-center gap-4 bg-slate-50 dark:bg-slate-950"
    ):
        ui.icon("sentiment_dissatisfied", size="5rem").classes("text-warning")
        ui.label("404 - Página não encontrada").classes("text-2xl font-semibold")
        ui.label("A rota acessada não existe.").classes("text-slate-500 dark:text-slate-400")
        ui.button("Voltar ao Dashboard", on_click=lambda: ui.navigate.to("/")).props("color=primary")

