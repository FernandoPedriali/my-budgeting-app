"""Transactions management page."""

import asyncio
from datetime import date
from typing import Any, Dict, List, Optional

from nicegui import ui

from frontend.app.components import primary_button, secondary_button, tertiary_button, surface_card
from frontend.app.constants import ACCOUNT_TYPE_LABELS, TRANSACTION_STATUS_LABELS, TRANSACTION_TYPE_LABELS
from frontend.app.layouts.base import create_layout
from frontend.app.services.api_client import api_client
from frontend.app.utils.formatters import format_currency_br, format_date, parse_decimal


def _extract_error_message(error: Exception) -> str:
    message = str(error)
    response = getattr(error, "response", None)
    if response is not None:
        try:
            payload = response.json()
            if isinstance(payload, dict):
                detail = payload.get("detail")
                if isinstance(detail, list) and detail:
                    return detail[0].get("msg", message)
                if detail:
                    return str(detail)
                return response.text
        except Exception:
            return message
    return message


def _parse_date(value: Optional[str]) -> Optional[date]:
    if not value:
        return None
    try:
        return date.fromisoformat(value[:10])
    except ValueError:
        return None


@ui.page("/transactions")
async def transactions_page() -> None:
    state: Dict[str, Any] = {
        "all": [],
        "filtered": [],
        "error": None,
        "filters": {
            "account": "all",
            "category": "all",
            "type": "all",
            "status": "all",
            "search": "",
            "date_from": None,
            "date_to": None,
        },
        "loading": False,
        "search_task": None,
    }
    list_ref: Dict[str, Optional[ui.column]] = {"value": None}
    summary_refs: Dict[str, Optional[ui.label]] = {
        "income": None,
        "expense": None,
        "balance": None,
        "count": None,
    }
    lookup: Dict[str, List[Dict[str, Any]]] = {"accounts": [], "categories": []}

    def account_label(account: Dict[str, Any]) -> str:
        label = account.get("name", "")
        account_type = ACCOUNT_TYPE_LABELS.get(account.get("type", ""), "")
        return f"{label} - {account_type}" if account_type else label

    def category_label(category: Dict[str, Any]) -> str:
        return category.get("name", "")

    def update_summary() -> None:
        total_income = 0.0
        total_expense = 0.0
        for transaction in state["filtered"]:
            amount = parse_decimal(transaction.get("amount", 0))
            if transaction.get("type") == "income":
                total_income += amount
            else:
                total_expense += amount
        balance = total_income - total_expense

        if summary_refs["income"]:
            summary_refs["income"].text = format_currency_br(total_income)
        if summary_refs["expense"]:
            summary_refs["expense"].text = format_currency_br(total_expense)
        if summary_refs["balance"]:
            summary_refs["balance"].text = format_currency_br(balance)
        if summary_refs["count"]:
            summary_refs["count"].text = f"{len(state['filtered'])} transações encontradas"

    def render_transactions() -> None:
        container = list_ref.get("value")
        if not container:
            return

        container.clear()

        if state["loading"]:
            with container:
                ui.spinner(size="lg").props("color=primary")
            return

        error_message = state.get("error")
        if error_message:
            with container:
                with ui.card().classes("surface-card p-6 rounded-2xl items-center text-center gap-3"):
                    ui.icon("error", size="3rem").classes("text-negative")
                    ui.label("Erro ao carregar transações").classes("text-lg font-semibold")
                    ui.label(error_message).classes("text-sm text-slate-500 dark:text-slate-400")
            return

        if not state["filtered"]:
            with container:
                with ui.card().classes("surface-card p-6 rounded-2xl items-center text-center gap-3"):
                    ui.icon("inbox", size="3rem").classes("text-slate-400")
                    ui.label("Nenhuma transação encontrada").classes("text-lg font-semibold")
                    ui.label("Crie transações ou ajuste os filtros.").classes(
                        "text-sm text-slate-500 dark:text-slate-400"
                    )
            return

        for transaction in state["filtered"]:
            amount = parse_decimal(transaction.get("amount", 0))
            tx_type = transaction.get("type")
            status = transaction.get("status")
            amount_label = format_currency_br(amount)
            date_label = format_date(_parse_date(transaction.get("transaction_date")))
            account_name = transaction.get("account", {}).get("name", "-")
            category_name = transaction.get("category", {}).get("name", "-")
            is_income = tx_type == "income"

            with container:
                with ui.card().classes("surface-card p-4 rounded-2xl w-full"):
                    with ui.row().classes("items-start justify-between w-full gap-3"):
                        with ui.column().classes("gap-2 flex-1"):
                            ui.label(transaction["description"]).classes("text-base font-semibold")
                            with ui.row().classes("gap-2 items-center text-sm text-slate-500 dark:text-slate-400"):
                                ui.icon("event", size="1rem")
                                ui.label(date_label or "-")
                            with ui.row().classes("gap-2 items-center text-sm text-slate-500 dark:text-slate-400"):
                                ui.icon("account_balance", size="1rem")
                                ui.label(account_name)
                            with ui.row().classes("gap-2 items-center text-sm text-slate-500 dark:text-slate-400"):
                                ui.icon("label", size="1rem")
                                ui.label(category_name)

                        with ui.column().classes("items-end gap-2 min-w-[160px]"):
                            ui.label(amount_label).classes(
                                f"text-lg font-semibold {'text-positive' if is_income else 'text-negative'}"
                            )
                            with ui.row().classes("gap-2"):
                                ui.badge(TRANSACTION_TYPE_LABELS.get(tx_type, tx_type)).props(
                                    f"color={'positive' if is_income else 'negative'}"
                                ).classes("text-xs")
                                ui.badge(TRANSACTION_STATUS_LABELS.get(status, status)).props(
                                    f"color={'positive' if status == 'completed' else 'warning'}"
                                ).classes("text-xs")

                            with ui.row().classes("gap-2"):
                                ui.button(
                                    icon="sync",
                                    on_click=lambda _, tx=transaction: asyncio.create_task(toggle_status(tx)),
                                ).props("flat round dense color=warning")
                                ui.button(
                                    icon="edit",
                                    on_click=lambda _, tx=transaction: open_transaction_modal(tx),
                                ).props("flat round dense color=primary")
                                ui.button(
                                    icon="delete",
                                    on_click=lambda _, tx=transaction: open_delete_dialog(tx),
                                ).props("flat round dense color=negative")

                    if transaction.get("notes"):
                        ui.label(transaction["notes"]).classes(
                            "text-sm text-slate-500 dark:text-slate-400 w-full mt-3"
                        )

        update_summary()

    def apply_filters() -> None:
        data = list(state["all"])
        filters = state["filters"]

        if filters["account"] != "all":
            account_id = int(filters["account"])
            data = [tx for tx in data if tx.get("account_id") == account_id]

        if filters["category"] != "all":
            category_id = int(filters["category"])
            data = [tx for tx in data if tx.get("category_id") == category_id]

        if filters["type"] != "all":
            data = [tx for tx in data if tx.get("type") == filters["type"]]

        if filters["status"] != "all":
            data = [tx for tx in data if tx.get("status") == filters["status"]]

        if filters["search"]:
            query = filters["search"]
            data = [
                tx
                for tx in data
                if query in tx.get("description", "").lower()
                or query in (tx.get("notes") or "").lower()
            ]

        start_date = _parse_date(filters["date_from"])
        end_date = _parse_date(filters["date_to"])

        if start_date:
            data = [
                tx
                for tx in data
                if _parse_date(tx.get("transaction_date")) and _parse_date(tx.get("transaction_date")) >= start_date
            ]
        if end_date:
            data = [
                tx
                for tx in data
                if _parse_date(tx.get("transaction_date")) and _parse_date(tx.get("transaction_date")) <= end_date
            ]

        state["filtered"] = data
        render_transactions()

    async def load_transactions(show_feedback: bool = False) -> None:
        state["loading"] = True
        state["error"] = None
        render_transactions()
        try:
            response = await api_client.get_transactions(limit=100)
            state["all"] = response.get("transactions", [])
            state["error"] = None
            apply_filters()
            if show_feedback:
                ui.notify("Transações atualizadas", color="positive")
        except Exception as exc:
            state["filtered"] = []
            state["error"] = _extract_error_message(exc)
            render_transactions()
        finally:
            state["loading"] = False
            if not state["error"]:
                render_transactions()

    async def load_supporting_data() -> None:
        accounts_task = api_client.get_accounts(limit=100, only_active=True)
        categories_task = api_client.get_categories(is_active=True, limit=100)
        accounts_resp, categories_resp = await asyncio.gather(
            accounts_task,
            categories_task,
            return_exceptions=True,
        )

        if isinstance(accounts_resp, Exception):
            lookup["accounts"] = []
        else:
            lookup["accounts"] = accounts_resp.get("accounts", [])

        if isinstance(categories_resp, Exception):
            lookup["categories"] = []
        else:
            lookup["categories"] = categories_resp.get("categories", [])

    def schedule_search(value: str) -> None:
        task = state.get("search_task")
        if isinstance(task, asyncio.Task):
            task.cancel()

        async def delayed_update() -> None:
            try:
                await asyncio.sleep(0.4)
                state["filters"]["search"] = (value or "").strip().lower()
                apply_filters()
            except asyncio.CancelledError:
                pass

        state["search_task"] = asyncio.create_task(delayed_update())

    def open_transaction_modal(transaction: Optional[Dict] = None) -> None:
        is_edit = transaction is not None
        dialog = ui.dialog()

        with dialog, ui.card().classes("surface-card p-6 rounded-2xl w-[520px] gap-4"):
            ui.label("Editar transação" if is_edit else "Nova transação").classes("text-xl font-semibold")

            description_input = ui.input(
                "Descrição *",
                value=(transaction or {}).get("description", ""),
            ).props("outlined dense clearable")

            amount_input = ui.input(
                "Valor *",
                value=f"{abs(parse_decimal(transaction.get('amount', 0))):.2f}" if transaction else "",
            ).props("outlined dense type=number step=0.01")

            with ui.row().classes("gap-2 w-full"):
                type_select = ui.select(
                    options=TRANSACTION_TYPE_LABELS,
                    value=(transaction or {}).get("type", "expense"),
                    label="Tipo *",
                ).props("outlined dense")

                status_select = ui.select(
                    options=TRANSACTION_STATUS_LABELS,
                    value=(transaction or {}).get("status", "pending"),
                    label="Status *",
                ).props("outlined dense")

            date_input = ui.date(
                value=(transaction or {}).get("transaction_date", date.today().isoformat()),
            ).props("label='Data *'")

            account_options = {str(acc["id"]): account_label(acc) for acc in lookup["accounts"]}
            category_options = {str(cat["id"]): category_label(cat) for cat in lookup["categories"]}

            account_select = ui.select(
                options=account_options,
                value=str((transaction or {}).get("account_id", "")) or None,
                label="Conta *",
            ).props("outlined dense use-input")

            category_select = ui.select(
                options=category_options,
                value=str((transaction or {}).get("category_id", "")) or None,
                label="Categoria *",
            ).props("outlined dense use-input")

            notes_input = ui.textarea(
                "Observações",
                value=(transaction or {}).get("notes", "") or "",
            ).props("outlined autogrow")

            async def submit() -> None:
                description = (description_input.value or "").strip()
                if not description:
                    ui.notify("A descrição é obrigatória.", color="negative")
                    description_input.props("error error-message=Informe a descrição")
                    return
                description_input.props(remove="error error-message")

                amount_value = parse_decimal(amount_input.value or "0")
                if amount_value == 0:
                    ui.notify("O valor não pode ser zero.", color="negative")
                    amount_input.props("error error-message=Informe um valor diferente de zero")
                    return
                amount_input.props(remove="error error-message")

                account_id = account_select.value
                category_id = category_select.value
                if not account_id or not category_id:
                    ui.notify("Selecione conta e categoria.", color="negative")
                    return

                payload = {
                    "description": description,
                    "amount": f"{abs(amount_value):.2f}",
                    "type": type_select.value or "expense",
                    "status": status_select.value or "pending",
                    "transaction_date": date_input.value,
                    "account_id": int(account_id),
                    "category_id": int(category_id),
                    "notes": (notes_input.value or "").strip() or None,
                }

                action_button.props("loading")
                try:
                    if is_edit:
                        await api_client.update_transaction(transaction["id"], payload)
                        ui.notify("Transação atualizada com sucesso!", color="positive")
                    else:
                        await api_client.create_transaction(payload)
                        ui.notify("Transação criada com sucesso!", color="positive")
                    dialog.close()
                    await load_transactions()
                except Exception as exc:
                    ui.notify(_extract_error_message(exc), color="negative")
                finally:
                    action_button.props(remove="loading")

            with ui.row().classes("justify-end gap-2 w-full mt-2"):
                secondary_button("Cancelar", on_click=dialog.close)
                action_button = primary_button("Salvar", icon="check", on_click=submit)

        dialog.open()

    def open_delete_dialog(transaction: Dict) -> None:
        dialog = ui.dialog()

        async def confirm_delete() -> None:
            delete_button.props("loading")
            try:
                await api_client.delete_transaction(transaction["id"])
                ui.notify("Transação excluída com sucesso!", color="positive")
                dialog.close()
                await load_transactions()
            except Exception as exc:
                ui.notify(_extract_error_message(exc), color="negative")
            finally:
                delete_button.props(remove="loading")

        with dialog, ui.card().classes("surface-card p-6 rounded-2xl w-[360px] gap-4"):
            ui.icon("warning", size="2.5rem").classes("text-negative")
            ui.label("Excluir transação").classes("text-xl font-semibold")
            ui.label(
                f"Confirma excluir a transação \"{transaction['description']}\"?"
            ).classes("text-sm text-slate-600 dark:text-slate-400")
            ui.label(
                "Transações efetivadas ajustarão o saldo da conta automaticamente."
            ).classes("text-xs text-slate-500 dark:text-slate-500")

            with ui.row().classes("justify-end gap-2 w-full mt-2"):
                secondary_button("Cancelar", on_click=dialog.close)
                delete_button = tertiary_button(
                    "Excluir",
                    icon="delete",
                    on_click=confirm_delete,
                ).props("color=negative")

        dialog.open()

    async def toggle_status(transaction: Dict) -> None:
        current_status = transaction.get("status", "pending")
        new_status = "completed" if current_status == "pending" else "pending"
        try:
            await api_client.change_transaction_status(transaction["id"], new_status)
            ui.notify("Status atualizado!", color="positive")
            await load_transactions()
        except Exception as exc:
            ui.notify(_extract_error_message(exc), color="negative")

    def handle_filter_change(key: str, value: Optional[str]) -> None:
        if key in {"account", "category", "type", "status"}:
            state["filters"][key] = value or "all"
        elif key in {"date_from", "date_to"}:
            state["filters"][key] = value
        apply_filters()

    def content() -> None:
        account_options = {"all": "Todas"}
        account_options.update({str(acc["id"]): account_label(acc) for acc in lookup["accounts"]})

        category_options = {"all": "Todas"}
        category_options.update({str(cat["id"]): category_label(cat) for cat in lookup["categories"]})

        with ui.column().classes("gap-4 w-full"):
            with ui.row().classes("w-full items-center justify-between"):
                ui.label("Acompanhe receitas, despesas e status das transações.").classes(
                    "text-slate-500 dark:text-slate-400"
                )
                with ui.row().classes("gap-2"):
                    tertiary_button(
                        "Atualizar lista",
                        icon="refresh",
                        on_click=lambda: asyncio.create_task(load_transactions(True)),
                    )
                    primary_button("Nova transação", icon="add", on_click=lambda: open_transaction_modal())

            with surface_card("Resumo financeiro"):
                with ui.row().classes("gap-4 flex-wrap mt-3"):
                    summary_refs["income"] = ui.label("R$ 0,00").classes("text-xl font-semibold text-positive")
                    summary_refs["expense"] = ui.label("R$ 0,00").classes("text-xl font-semibold text-negative")
                    summary_refs["balance"] = ui.label("R$ 0,00").classes("text-xl font-semibold text-primary")
                summary_refs["count"] = ui.label("0 transações").classes(
                    "text-sm text-slate-500 dark:text-slate-400 mt-2"
                )

            with surface_card("Filtros e busca"):
                with ui.row().classes("gap-4 flex-wrap items-end"):
                    account_select = ui.select(
                        options=account_options,
                        value=state["filters"]["account"],
                        label="Conta",
                    ).props("outlined dense clearable")
                    account_select.on_value_change(lambda e: handle_filter_change("account", e.value))

                    category_select = ui.select(
                        options=category_options,
                        value=state["filters"]["category"],
                        label="Categoria",
                    ).props("outlined dense clearable")
                    category_select.on_value_change(lambda e: handle_filter_change("category", e.value))

                    type_select = ui.select(
                        options={"all": "Todos"} | TRANSACTION_TYPE_LABELS,
                        value=state["filters"]["type"],
                        label="Tipo",
                    ).props("outlined dense clearable")
                    type_select.on_value_change(lambda e: handle_filter_change("type", e.value))

                    status_select = ui.select(
                        options={"all": "Todos"} | TRANSACTION_STATUS_LABELS,
                        value=state["filters"]["status"],
                        label="Status",
                    ).props("outlined dense clearable")
                    status_select.on_value_change(lambda e: handle_filter_change("status", e.value))

                    date_from = ui.date(value=state["filters"]["date_from"]).props("label='Data inicial' clearable")
                    date_from.on_value_change(lambda e: handle_filter_change("date_from", e.value))

                    date_to = ui.date(value=state["filters"]["date_to"]).props("label='Data final' clearable")
                    date_to.on_value_change(lambda e: handle_filter_change("date_to", e.value))

                    search_input = ui.input("Buscar descrição ou notas...").props(
                        "outlined dense clearable prepend-icon=search"
                    )
                    search_input.on_value_change(lambda e: schedule_search(e.value or ""))

            with surface_card("Transações"):
                transactions_container = ui.column().classes("gap-3 w-full")
                list_ref["value"] = transactions_container
                render_transactions()

    await load_supporting_data()

    create_layout(
        "Transações",
        active_route="/transactions",
        breadcrumb=["Dashboard", "Transações"],
        content=content,
    )

    await load_transactions()
