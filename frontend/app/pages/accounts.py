"""Accounts management page."""

import asyncio
from typing import Dict, List, Optional

from nicegui import ui

from frontend.app.components import primary_button, secondary_button, tertiary_button
from frontend.app.constants import ACCOUNT_TYPE_LABELS, COLOR_PRESETS, ICON_OPTIONS
from frontend.app.layouts.base import create_layout
from frontend.app.services.api_client import api_client
from frontend.app.utils.formatters import format_currency_br, parse_decimal

ICON_LABELS = {value: label for value, label in ICON_OPTIONS}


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


@ui.page("/accounts")
async def accounts_page() -> None:
    """Accounts CRUD entry point."""

    state: Dict[str, any] = {
        "all": [],
        "filtered": [],
        "filters": {"type": "all", "search": "", "only_active": True},
        "loading": False,
        "search_task": None,
    }
    container_ref: Dict[str, ui.column] = {}
    summary_refs: Dict[str, Optional[ui.label]] = {"balance": None, "count": None}

    def update_summary() -> None:
        balance_label = summary_refs.get("balance")
        count_label = summary_refs.get("count")

        total_balance = sum(parse_decimal(acc.get("current_balance", 0)) for acc in state["filtered"])
        active_count = sum(1 for acc in state["filtered"] if acc.get("is_active", True))
        total_count = len(state["filtered"])

        if balance_label:
            balance_label.text = format_currency_br(total_balance)
        if count_label:
            count_label.text = (
                f"{active_count} contas ativas" if state["filters"]["only_active"] else f"{total_count} contas filtradas"
            )

    def render_accounts() -> None:
        container = container_ref.get("value")
        if not container:
            return
        container.clear()

        if state["loading"]:
            with container:
                ui.spinner(size="lg").props("color=primary")
            return

        if not state["filtered"]:
            with container:
                with ui.card().classes("surface-card p-6 rounded-2xl items-center text-center gap-3"):
                    ui.icon("account_balance", size="3rem").classes("text-slate-400")
                    ui.label("Nenhuma conta encontrada").classes("text-lg font-semibold")
                    ui.label("Crie contas ou ajuste os filtros.").classes(
                        "text-sm text-slate-500 dark:text-slate-400"
                    )
            return

        with container:
            with ui.row().classes("gap-4 flex-wrap"):
                for account in state["filtered"]:
                    color = account.get("color") or "#3B82F6"
                    bg_style = f"background-color: {color}1A;"
                    with ui.card().classes("surface-card p-4 rounded-2xl w-80 elevated").style(bg_style):
                        with ui.row().classes("items-start justify-between w-full"):
                            with ui.row().classes("items-center gap-3"):
                                ui.icon(account.get("icon") or "wallet", size="2rem").style(f"color: {color}")
                                with ui.column().classes("gap-1"):
                                    ui.label(account["name"]).classes("text-lg font-semibold")
                                    ui.badge(ACCOUNT_TYPE_LABELS.get(account["type"], "Outro")).props(
                                        "color=primary"
                                    ).classes("text-xs uppercase tracking-wide")
                            status_label = "Ativa" if account.get("is_active", True) else "Inativa"
                            status_color = "positive" if account.get("is_active", True) else "grey"
                            ui.badge(status_label).props(f"color={status_color} outline").classes("text-xs")

                        with ui.column().classes("gap-2 mt-3"):
                            ui.label(f"Saldo atual: {format_currency_br(account['current_balance'])}").classes(
                                "text-base font-semibold"
                            )
                            ui.label(
                                f"Saldo inicial: {format_currency_br(account['initial_balance'])}"
                            ).classes("text-sm text-slate-500 dark:text-slate-400")
                            if account.get("description"):
                                ui.label(account["description"]).classes(
                                    "text-sm text-slate-600 dark:text-slate-400 line-clamp-2"
                                )

                        with ui.row().classes("justify-end gap-2 mt-4"):
                            tertiary_button(
                                "Editar",
                                icon="edit",
                                on_click=lambda acc=account: open_account_modal(acc),
                            )
                            if account.get("is_active", True):
                                tertiary_button(
                                    "Excluir",
                                    icon="delete",
                                    on_click=lambda acc=account: open_delete_dialog(acc),
                                ).props("color=negative")
                            else:
                                tertiary_button(
                                    "Restaurar",
                                    icon="restore",
                                    on_click=lambda acc=account: open_restore_dialog(acc),
                                ).props("color=primary")

    def apply_filters() -> None:
        data = list(state["all"])
        filters = state["filters"]

        if filters["only_active"]:
            data = [acc for acc in data if acc.get("is_active", True)]

        if filters["type"] != "all":
            data = [acc for acc in data if acc.get("type") == filters["type"]]

        if filters["search"]:
            query = filters["search"]
            data = [
                acc
                for acc in data
                if query in acc.get("name", "").lower() or query in (acc.get("description") or "").lower()
            ]

        state["filtered"] = data
        update_summary()
        render_accounts()

    async def load_accounts(show_feedback: bool = False) -> None:
        state["loading"] = True
        render_accounts()
        try:
            response = await api_client.get_accounts(limit=100)
            state["all"] = response.get("accounts", [])
            apply_filters()
            if show_feedback:
                ui.notify("Contas atualizadas", color="positive")
        except Exception as exc:
            ui.notify(f"Erro ao carregar contas: {_extract_error_message(exc)}", color="negative")
        finally:
            state["loading"] = False
            render_accounts()

    def schedule_search(value: str) -> None:
        task = state.get("search_task")
        if isinstance(task, asyncio.Task):
            task.cancel()

        async def delayed_update() -> None:
            try:
                await asyncio.sleep(0.5)
                state["filters"]["search"] = (value or "").strip().lower()
                apply_filters()
            except asyncio.CancelledError:
                pass

        state["search_task"] = asyncio.create_task(delayed_update())

    def open_account_modal(account: Optional[Dict] = None) -> None:
        is_edit = account is not None
        dialog = ui.dialog()

        selected_color = {"value": (account or {}).get("color", COLOR_PRESETS[0][0])}
        selected_icon = {"value": (account or {}).get("icon", "wallet")}

        color_buttons: List[tuple[ui.button, str]] = []
        icon_buttons: List[tuple[ui.button, str]] = []
        refs: Dict[str, Optional[ui.element]] = {"color_label": None, "icon_label": None, "color_input": None}

        def update_color_buttons() -> None:
            for button, value in color_buttons:
                if value.lower() == (selected_color["value"] or "").lower():
                    button.classes(add="ring-2 ring-offset-2 ring-primary")
                else:
                    button.classes(remove="ring-2 ring-offset-2 ring-primary")
            if refs["color_label"]:
                refs["color_label"].text = (selected_color["value"] or "").upper()

        def set_color(value: str) -> None:
            selected_color["value"] = value
            if refs["color_input"] and refs["color_input"].value != value:
                refs["color_input"].value = value
            update_color_buttons()

        def on_color_input(event) -> None:
            if event.value:
                selected_color["value"] = event.value
                update_color_buttons()

        def update_icon_buttons() -> None:
            for button, value in icon_buttons:
                if value == selected_icon["value"]:
                    button.props("flat round dense color=primary")
                else:
                    button.props("flat round dense color=grey-5")
            if refs["icon_label"]:
                refs["icon_label"].text = ICON_LABELS.get(selected_icon["value"], selected_icon["value"])

        def set_icon(value: str) -> None:
            selected_icon["value"] = value
            update_icon_buttons()

        with dialog, ui.card().classes("surface-card p-6 rounded-2xl w-[460px] gap-4"):
            ui.label("Editar Conta" if is_edit else "Nova Conta").classes("text-xl font-semibold")

            name_input = ui.input(
                "Nome *",
                value=(account or {}).get("name", ""),
            ).props("outlined dense clearable autocomplete=off")

            type_select = ui.select(
                options=ACCOUNT_TYPE_LABELS,
                value=(account or {}).get("type", "checking"),
                label="Tipo *",
            ).props("outlined dense")

            desc_input = ui.textarea(
                "DescriÃ§Ã£o",
                value=(account or {}).get("description", "") or "",
            ).props("outlined autogrow")

            if is_edit:
                ui.label(
                    f"Saldo inicial: {format_currency_br(account['initial_balance'])}"
                ).classes("text-sm text-slate-500 dark:text-slate-400")
                initial_balance_input = None  # type: ignore[assignment]
            else:
                initial_balance_input = ui.input("Saldo inicial", value="0.00").props(
                    "outlined dense type=number step=0.01"
                )

            ui.label("Cor *").classes("text-sm font-medium text-slate-600 dark:text-slate-300")
            with ui.row().classes("gap-2 flex-wrap"):
                for value, label in COLOR_PRESETS:
                    button = ui.button("").props("flat round dense").style(
                        f"background:{value}; width:36px; height:36px;"
                    )
                    button.on_click(lambda _, v=value: set_color(v))
                    with button:
                        ui.tooltip(f"{label} ({value})")
                    color_buttons.append((button, value))
            refs["color_label"] = ui.label("").classes("text-xs text-slate-500 dark:text-slate-400")
            color_input = ui.color_input("Cor personalizada", value=selected_color["value"])
            color_input.on_value_change(on_color_input)
            refs["color_input"] = color_input
            update_color_buttons()

            ui.label("Ãcone *").classes("text-sm font-medium text-slate-600 dark:text-slate-300 mt-2")
            with ui.row().classes("gap-2 flex-wrap"):
                for value, label in ICON_OPTIONS:
                    button = ui.button(icon=value).props("flat round dense color=grey-5")
                    button.on_click(lambda _, v=value: set_icon(v))
                    with button:
                        ui.tooltip(label)
                    icon_buttons.append((button, value))
            refs["icon_label"] = ui.label("").classes("text-xs text-slate-500 dark:text-slate-400")
            update_icon_buttons()

            async def submit() -> None:
                name = (name_input.value or "").strip()
                if not name:
                    ui.notify("O nome Ã© obrigatÃ³rio.", color="negative")
                    name_input.props("error error-message=Informe o nome da conta")
                    return
                name_input.props(remove="error error-message")

                payload = {
                    "name": name,
                    "type": type_select.value or "checking",
                    "description": (desc_input.value or "").strip() or None,
                    "color": selected_color["value"],
                    "icon": selected_icon["value"],
                }

                if is_edit:
                    action_button.props("loading")
                    try:
                        await api_client.update_account(account["id"], payload)
                        ui.notify("Conta atualizada com sucesso!", color="positive")
                        dialog.close()
                        await load_accounts()
                    except Exception as exc:
                        ui.notify(_extract_error_message(exc), color="negative")
                    finally:
                        action_button.props(remove="loading")
                else:
                    initial_raw = getattr(initial_balance_input, "value", "0")
                    initial_value = parse_decimal(initial_raw or "0")
                    payload["initial_balance"] = f"{initial_value:.2f}"
                    action_button.props("loading")
                    try:
                        await api_client.create_account(payload)
                        ui.notify("Conta criada com sucesso!", color="positive")
                        dialog.close()
                        await load_accounts()
                    except Exception as exc:
                        ui.notify(_extract_error_message(exc), color="negative")
                    finally:
                        action_button.props(remove="loading")

            with ui.row().classes("justify-end gap-2 w-full mt-2"):
                secondary_button("Cancelar", on_click=dialog.close)
                action_button = primary_button("Salvar", icon="check", on_click=submit)

        dialog.open()

    def open_delete_dialog(account: Dict) -> None:
        dialog = ui.dialog()

        async def confirm_delete() -> None:
            delete_button.props("loading")
            try:
                await api_client.delete_account(account["id"])
                ui.notify("Conta desativada com sucesso!", color="positive")
                dialog.close()
                await load_accounts()
            except Exception as exc:
                ui.notify(_extract_error_message(exc), color="negative")
            finally:
                delete_button.props(remove="loading")

        with dialog, ui.card().classes("surface-card p-6 rounded-2xl w-[380px] gap-4"):
            ui.icon("warning", size="2.5rem").classes("text-negative")
            ui.label("Desativar Conta").classes("text-xl font-semibold")
            ui.label(f"Tem certeza que deseja desativar a conta \"{account['name']}\"?").classes(
                "text-sm text-slate-600 dark:text-slate-400"
            )
            ui.label(
                "Contas com transaÃ§Ãµes associadas nÃ£o podem ser removidas permanentemente."
            ).classes("text-xs text-slate-500 dark:text-slate-500")

            with ui.row().classes("justify-end gap-2 w-full mt-2"):
                secondary_button("Cancelar", on_click=dialog.close)
                delete_button = tertiary_button("Desativar", icon="delete", on_click=confirm_delete).props(
                    "color=negative"
                )

        dialog.open()

    def open_restore_dialog(account: Dict) -> None:
        dialog = ui.dialog()

        async def confirm_restore() -> None:
            restore_button.props("loading")
            try:
                await api_client.restore_account(account["id"])
                ui.notify("Conta restaurada com sucesso!", color="positive")
                dialog.close()
                await load_accounts()
            except Exception as exc:
                ui.notify(_extract_error_message(exc), color="negative")
            finally:
                restore_button.props(remove="loading")

        with dialog, ui.card().classes("surface-card p-6 rounded-2xl w-[360px] gap-4"):
            ui.icon("history", size="2.5rem").classes("text-primary")
            ui.label("Restaurar Conta").classes("text-xl font-semibold")
            ui.label(f"Deseja reativar a conta \"{account['name']}\"?").classes(
                "text-sm text-slate-600 dark:text-slate-400"
            )

            with ui.row().classes("justify-end gap-2 w-full mt-2"):
                secondary_button("Cancelar", on_click=dialog.close)
                restore_button = tertiary_button("Restaurar", icon="restore", on_click=confirm_restore).props(
                    "color=primary"
                )

        dialog.open()

    def handle_type_change(value: str) -> None:
        state["filters"]["type"] = value
        apply_filters()

    def handle_only_active_change(value: bool) -> None:
        state["filters"]["only_active"] = bool(value)
        apply_filters()

    def content() -> None:
        with ui.column().classes("gap-4 w-full"):
            with ui.card().classes("surface-card p-5 rounded-2xl w-full"):
                with ui.row().classes("justify-between items-center"):
                    ui.label("Resumo das Contas").classes("text-lg font-semibold")
                    summary_refs["balance"] = ui.label("R$ 0,00").classes(
                        "text-2xl font-semibold text-primary"
                    )
                summary_refs["count"] = ui.label("0 contas").classes(
                    "text-sm text-slate-500 dark:text-slate-400"
                )

            with ui.card().classes("surface-card p-5 rounded-2xl w-full"):
                with ui.row().classes("gap-4 flex-wrap items-center"):
                    type_options = {"all": "Todos"} | ACCOUNT_TYPE_LABELS
                    type_select = ui.select(
                        options=type_options,
                        value=state["filters"]["type"],
                        label="Tipo",
                    ).props("outlined dense")
                    type_select.on_value_change(lambda e: handle_type_change(e.value or "all"))

                    search_field = ui.input("Buscar por nome ou descriÃ§Ã£o...").props(
                        "outlined dense clearable prepend-icon=search"
                    )
                    search_field.on_value_change(lambda e: schedule_search(e.value or ""))

                    only_active = ui.switch(
                        "Apenas ativas", value=state["filters"]["only_active"]
                    ).props("color=primary")
                    only_active.on_value_change(lambda e: handle_only_active_change(bool(e.value)))

                    primary_button("Nova Conta", icon="add", on_click=lambda: open_account_modal())

            container = ui.column().classes("gap-4 w-full")
            container_ref["value"] = container
            render_accounts()

    create_layout(
        "Contas",
        active_route="/accounts",
        breadcrumb=["Dashboard", "Contas"],
        content=content,
    )

    await load_accounts()

