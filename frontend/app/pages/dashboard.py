"""Dashboard landing page."""

from nicegui import ui

from frontend.app.components import metric_card, surface_card
from frontend.app.layouts.base import create_layout


@ui.page("/")
def dashboard_page() -> None:
    """Dashboard overview page."""

    def content() -> None:
        with ui.row().classes("gap-4 w-full flex-wrap"):
            metric_card("Saldo Total", "R$ 0,00", icon="savings", trend="Sem dados ainda")
            metric_card("Receitas do mês", "R$ 0,00", icon="trending_up")
            metric_card("Despesas do mês", "R$ 0,00", icon="trending_down")

        with surface_card("Próximos passos", subtitle="Os módulos serão liberados conforme as fases"):
            with ui.list().classes("w-full"):
                for icon, text in [
                    ("check_circle", "Fase G concluída: Backend disponível"),
                    ("task", "Fase I em andamento: Layout e navegação"),
                    ("pending_actions", "Fase J: Gestão de categorias"),
                ]:
                    with ui.item().classes("gap-3"):
                        ui.icon(icon).classes("text-primary")
                        ui.label(text)

    create_layout(
        "Dashboard",
        active_route="/",
        breadcrumb=["Dashboard"],
        content=content,
    )

