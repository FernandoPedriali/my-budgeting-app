"""Design system catalog page."""

import asyncio
from typing import Dict, List

from nicegui import ui

from frontend.app.components import (
    metric_card,
    primary_button,
    secondary_button,
    simple_table,
    surface_card,
    tertiary_button,
)
from frontend.app.constants import COLOR_PRESETS, ICON_OPTIONS
from frontend.app.layouts.base import create_layout
from frontend.app.services.api_client import api_client
from frontend.app.theme.design_tokens import PALETTE, SPACING, TYPOGRAPHY
from frontend.app.utils.formatters import format_currency_br

ICON_PREVIEW_OPTIONS = dict(ICON_OPTIONS[:4])


@ui.page("/design-system")
async def design_system_page() -> None:
    """Interactive library showcasing components and API examples."""

    categories_task = asyncio.create_task(api_client.get_categories(is_active=True))
    accounts_task = asyncio.create_task(api_client.get_accounts(is_active=True))
    transactions_task = asyncio.create_task(api_client.get_transactions(limit=5))

    categories = (await categories_task).get("categories", [])
    accounts = (await accounts_task).get("accounts", [])
    transactions = (await transactions_task).get("transactions", [])

    def palette_section() -> None:
        with surface_card("Paleta de cores", subtitle="Tokens principais utilizados na UI"):
            with ui.row().classes("gap-4 flex-wrap"):
                for name, hex_color in PALETTE.items():
                    with ui.column().classes(
                        "items-center gap-2 p-4 rounded-xl bg-slate-100 dark:bg-slate-800"
                    ):
                        ui.element("div").style(
                            f"width:72px;height:72px;border-radius:16px;background:{hex_color};"
                        )
                        ui.label(name.title()).classes("text-sm font-medium")
                        ui.label(hex_color).classes("text-xs text-slate-500 dark:text-slate-400")

    def typography_section() -> None:
        with surface_card("Tipografia"):
            for token, classes in TYPOGRAPHY.items():
                ui.label(f"{token}: {classes}").classes(f"{classes} capitalize")

    def spacing_section() -> None:
        with surface_card("Escala de espaçamento"):
            with ui.row().classes("gap-4 flex-wrap"):
                for token, value in SPACING.items():
                    with ui.column().classes(
                        "items-center gap-2 p-4 rounded-xl bg-slate-100 dark:bg-slate-800"
                    ):
                        ui.element("div").style(
                            f"height:4px;width:{value}px;background:var(--q-primary);"
                        )
                        ui.label(token.upper()).classes("text-sm font-medium")
                        ui.label(f"{value}px").classes("text-xs text-slate-500")

    def buttons_section() -> None:
        with surface_card("Botões"):
            with ui.row().classes("gap-3 flex-wrap"):
                primary_button("Primário", icon="check")
                secondary_button("Secundário", icon="content_copy")
                tertiary_button("Fantasma", icon="more_horiz")

    def cards_section() -> None:
        with surface_card("Cards e métricas"):
            with ui.row().classes("gap-4 flex-wrap"):
                metric_card("Saldo total", "R$ 12.345,67", icon="account_balance")
                metric_card("Receitas", "R$ 8.123,00", icon="trending_up", trend="+12% em relação ao mês anterior")
                metric_card("Despesas", "R$ 5.678,00", icon="trending_down", trend="-5% em relação ao mês anterior")

    def form_controls_section() -> None:
        with surface_card("Form controls de categorias", subtitle="Prévia dos campos usados no modal"):
            ui.input("Nome *", value="Alimentação").props("outlined dense")
            ui.select(
                options={"expense": "Despesa", "income": "Receita"},
                value="expense",
                label="Tipo *",
            ).props("outlined dense")
            ui.textarea("Descrição", value="Despesas com alimentação do mês").props("outlined autogrow")

            ui.label("Cor *").classes("text-sm font-medium text-slate-600 dark:text-slate-300")
            with ui.row().classes("gap-2 flex-wrap"):
                for hex_value, label in COLOR_PRESETS:
                    chip = ui.button("").props("flat round dense").style(
                        f"background:{hex_value}; width:32px; height:32px;"
                    )
                    with chip:
                        ui.tooltip(f"{label} ({hex_value})")
            ui.color_input("Cor personalizada", value="#F97316")

            ui.label("Ícone *").classes("text-sm font-medium text-slate-600 dark:text-slate-300 mt-2")
            with ui.row().classes("gap-2 flex-wrap"):
                for icon_name, label in ICON_PREVIEW_OPTIONS.items():
                    btn = ui.button(icon=icon_name).props("flat round dense color=grey-5")
                    with btn:
                        ui.tooltip(label)

    def api_example_section(title: str, rows: List[Dict], columns: Dict[str, str]) -> None:
        data_rows = [[str(row.get(key, "")) for key in columns.keys()] for row in rows]
        with surface_card(title, subtitle="Exemplo real consultado do backend"):
            if not data_rows:
                ui.label("Nenhum dado retornado.").classes("text-sm text-slate-500")
            else:
                simple_table(list(columns.values()), data_rows)

    def format_transaction_row(row: Dict) -> Dict:
        amount = row.get("amount", 0)
        formatted_amount = format_currency_br(amount)
        mapped = {
            "description": row.get("description", "-"),
            "category": row.get("category", {}).get("name", "-"),
            "account": row.get("account", {}).get("name", "-"),
            "status": row.get("status", "-"),
            "amount": formatted_amount,
        }
        return mapped

    def content() -> None:
        ui.label("Catálogo do Design System").classes("text-2xl font-semibold")
        ui.label(
            "Use esta página para validar tokens, componentes e integrações com a API."
        ).classes("text-slate-500 dark:text-slate-400")

        palette_section()
        typography_section()
        spacing_section()
        buttons_section()
        cards_section()
        form_controls_section()

        api_example_section(
            "Categorias (GET /categories)",
            categories[:5],
            {"name": "Nome", "type": "Tipo", "description": "Descrição"},
        )
        api_example_section(
            "Contas (GET /accounts)",
            accounts[:5],
            {"name": "Nome", "type": "Tipo", "balance": "Saldo atual"},
        )
        formatted_transactions = [format_transaction_row(t) for t in transactions[:5]]
        api_example_section(
            "Transações (GET /transactions)",
            formatted_transactions,
            {
                "description": "Descrição",
                "category": "Categoria",
                "account": "Conta",
                "status": "Status",
                "amount": "Valor",
            },
        )

    create_layout(
        "Design System",
        active_route="/design-system",
        breadcrumb=["Dashboard", "Design System"],
        content=content,
    )

