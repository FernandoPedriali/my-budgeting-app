"""Categories management page."""

import asyncio
from typing import Dict, List, Optional, Union

from nicegui import ui

from frontend.app.components import primary_button, secondary_button, tertiary_button
from frontend.app.layouts.base import create_layout
from frontend.app.services.api_client import api_client
from frontend.app.constants import COLOR_PRESETS, ICON_OPTIONS, TRANSACTION_TYPE_LABELS

TYPE_LABELS = TRANSACTION_TYPE_LABELS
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


@ui.page("/categories")
async def categories_page() -> None:
    """Categories CRUD entry point."""

    state: Dict[str, Union[List[Dict], Dict[str, Union[str, bool]], bool, Optional[asyncio.Task]]] = {
        "all": [],
        "filtered": [],
        "filters": {"type": "all", "search": "", "only_active": True},
        "loading": False,
        "search_task": None,
    }
    container_ref: Dict[str, ui.column] = {}
    counter_ref: Dict[str, ui.label] = {}

    def update_counter() -> None:
        counter = counter_ref.get("value")
        if counter:
            count = len(state["filtered"])
            label = "1 categoria encontrada" if count == 1 else f"{count} categorias encontradas"
            counter.text = label

    def render_categories() -> None:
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
                with ui.card().classes(
                    "surface-card p-6 rounded-2xl items-center text-center gap-3"
                ):
                    ui.icon("inbox", size="3rem").classes("text-slate-400")
                    ui.label("Nenhuma categoria encontrada").classes("text-lg font-semibold")
                    ui.label("Crie categorias ou ajuste os filtros.").classes(
                        "text-sm text-slate-500 dark:text-slate-400"
                    )
            return

        with container:
            with ui.row().classes("gap-4 flex-wrap"):
                for category in state["filtered"]:
                    color = category.get("color") or "#94A3B8"
                    background = f"background-color: {color}1A;"
                    with ui.card().classes("surface-card p-4 rounded-2xl w-72 elevated").style(background):
                        with ui.row().classes("items-start justify-between w-full"):
                            with ui.row().classes("items-center gap-3"):
                                ui.icon(category.get("icon") or "label", size="2rem").style(
                                    f"color: {color}"
                                )
                                with ui.column().classes("gap-1"):
                                    ui.label(category["name"]).classes("text-base font-semibold")
                                    ui.badge(TYPE_LABELS.get(category["type"], "Outro")).props(
                                        "color=positive" if category["type"] == "income" else "color=negative"
                                    ).classes("text-xs uppercase tracking-wide")
                            status_label = "Ativa" if category.get("is_active", True) else "Inativa"
                            status_color = "positive" if category.get("is_active", True) else "grey"
                            ui.badge(status_label).props(f"color={status_color} outline").classes("text-xs")

                        if category.get("description"):
                            ui.label(category["description"]).classes(
                                "text-sm text-slate-600 dark:text-slate-400 mt-3 line-clamp-2"
                            )

                        with ui.row().classes("items-center justify-end gap-2 mt-4"):
                            tertiary_button(
                                "Editar",
                                icon="edit",
                                on_click=lambda c=category: open_category_modal(c),
                            )
                            tertiary_button(
                                "Excluir",
                                icon="delete",
                                on_click=lambda c=category: open_delete_dialog(c),
                            ).props("color=negative")

    def apply_filters() -> None:
        data = list(state["all"])
        filters = state["filters"]

        if filters["only_active"]:
            data = [c for c in data if c.get("is_active", True)]

        if filters["type"] != "all":
            data = [c for c in data if c.get("type") == filters["type"]]

        if filters["search"]:
            query = filters["search"]
            data = [
                c
                for c in data
                if query in c.get("name", "").lower() or query in (c.get("description") or "").lower()
            ]

        state["filtered"] = data
        update_counter()
        render_categories()

    async def load_categories(show_feedback: bool = False) -> None:
        state["loading"] = True
        render_categories()
        try:
            response = await api_client.get_categories()
            state["all"] = response.get("categories", [])
            apply_filters()
            if show_feedback:
                ui.notify("Categorias atualizadas", color="positive")
        except Exception as exc:
            ui.notify(f"Erro ao carregar categorias: {_extract_error_message(exc)}", color="negative")
        finally:
            state["loading"] = False
            render_categories()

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

    def open_category_modal(category: Optional[Dict] = None) -> None:
        is_edit = category is not None
        dialog = ui.dialog()

        selected_color = {"value": (category or {}).get("color", COLOR_PRESETS[0][0])}
        selected_icon = {"value": (category or {}).get("icon", ICON_OPTIONS[0][0])}

        color_buttons: List[tuple[ui.button, str]] = []
        icon_buttons: List[tuple[ui.button, str]] = []
        refs: Dict[str, Optional[ui.element]] = {"color_label": None, "icon_label": None, "color_input": None}

        def update_color_buttons() -> None:
            for button, value in color_buttons:
                if value.lower() == selected_color["value"].lower():
                    button.classes(add="ring-2 ring-offset-2 ring-primary")
                else:
                    button.classes(remove="ring-2 ring-offset-2 ring-primary")
            if refs["color_label"]:
                refs["color_label"].text = selected_color["value"].upper()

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
                refs["icon_label"].text = ICON_LABELS.get(
                    selected_icon["value"], selected_icon["value"]
                )

        def set_icon(value: str) -> None:
            selected_icon["value"] = value
            update_icon_buttons()

        with dialog, ui.card().classes("surface-card p-6 rounded-2xl w-[440px] gap-4"):
            ui.label("Editar Categoria" if is_edit else "Nova Categoria").classes(
                "text-xl font-semibold"
            )

            name_input = ui.input(
                "Nome *",
                value=(category or {}).get("name", ""),
            ).props("outlined dense clearable autocomplete=off")

            type_select = ui.select(
                options=TYPE_LABELS,
                value=(category or {}).get("type", "expense"),
                label="Tipo *",
            ).props("outlined dense")

            desc_input = ui.textarea(
                "Descrição",
                value=(category or {}).get("description", "") or "",
            ).props("outlined autogrow")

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

            ui.label("Ícone *").classes("text-sm font-medium text-slate-600 dark:text-slate-300 mt-2")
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
                    ui.notify("O nome é obrigatório.", color="negative")
                    name_input.props("error error-message=Informe o nome da categoria")
                    return
                name_input.props(remove="error error-message")

                payload = {
                    "name": name,
                    "type": type_select.value or "expense",
                    "description": (desc_input.value or "").strip() or None,
                    "color": selected_color["value"],
                    "icon": selected_icon["value"],
                }

                action_button.props("loading")
                try:
                    if is_edit:
                        await api_client.update_category(category["id"], payload)
                        ui.notify("Categoria atualizada com sucesso!", color="positive")
                    else:
                        await api_client.create_category(payload)
                        ui.notify("Categoria criada com sucesso!", color="positive")
                    dialog.close()
                    await load_categories()
                except Exception as exc:
                    ui.notify(_extract_error_message(exc), color="negative")
                finally:
                    action_button.props(remove="loading")

            with ui.row().classes("justify-end gap-2 w-full mt-2"):
                secondary_button("Cancelar", on_click=dialog.close)
                action_button = primary_button("Salvar", icon="check", on_click=submit)

        dialog.open()

    def open_delete_dialog(category: Dict) -> None:
        dialog = ui.dialog()

        async def confirm_delete() -> None:
            delete_button.props("loading")
            try:
                await api_client.delete_category(category["id"])
                ui.notify("Categoria desativada com sucesso!", color="positive")
                dialog.close()
                await load_categories()
            except Exception as exc:
                ui.notify(_extract_error_message(exc), color="negative")
            finally:
                delete_button.props(remove="loading")

        with dialog, ui.card().classes("surface-card p-6 rounded-2xl w-[380px] gap-4"):
            ui.icon("warning", size="2.5rem").classes("text-negative")
            ui.label("Deletar Categoria").classes("text-xl font-semibold")
            ui.label(
                f"Tem certeza que deseja deletar a categoria \"{category['name']}\"?"
            ).classes("text-sm text-slate-600 dark:text-slate-400")
            ui.label(
                "Esta categoria não poderá ser deletada caso existam transações associadas."
            ).classes("text-xs text-slate-500 dark:text-slate-500")

            with ui.row().classes("justify-end gap-2 w-full mt-2"):
                secondary_button("Cancelar", on_click=dialog.close)
                delete_button = tertiary_button(
                    "Deletar",
                    icon="delete",
                    on_click=confirm_delete,
                ).props("color=negative")

        dialog.open()

    def handle_type_change(value: str) -> None:
        state["filters"]["type"] = value
        apply_filters()

    def handle_only_active_change(value: bool) -> None:
        state["filters"]["only_active"] = bool(value)
        apply_filters()

    def content() -> None:
        with ui.row().classes("w-full items-center justify-between"):
            ui.label("Gerencie categorias de receitas e despesas.").classes(
                "text-slate-500 dark:text-slate-400"
            )
            primary_button("Nova Categoria", icon="add", on_click=lambda: open_category_modal())

        with ui.card().classes("surface-card p-5 rounded-2xl w-full"):
            with ui.row().classes("gap-4 flex-wrap w-full items-center"):
                toggle = ui.toggle(
                    {"all": "Todas", "income": "Receitas", "expense": "Despesas"},
                    value=state["filters"]["type"],
                )
                toggle.on_value_change(lambda e: handle_type_change(e.value))
                toggle.classes("text-sm")

                search_field = ui.input("Buscar por nome ou descrição...").props(
                    "outlined dense clearable prepend-icon=search"
                )
                search_field.on_value_change(lambda e: schedule_search(e.value or ""))

                only_active = ui.switch("Apenas ativas", value=True).props("color=primary")
                only_active.on_value_change(lambda e: handle_only_active_change(e.value))

                counter = ui.label("").classes("text-sm text-slate-500 dark:text-slate-400 ml-auto")
                counter_ref["value"] = counter

        container = ui.column().classes("gap-4 w-full")
        container_ref["value"] = container
        render_categories()

    create_layout(
        "Categorias",
        active_route="/categories",
        breadcrumb=["Dashboard", "Categorias"],
        content=content,
    )

    await load_categories()
