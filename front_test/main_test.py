from nicegui import ui


def date_input(label: str):
    date = ui.input(label)
    with date:
        with ui.menu().props("no-parent-event") as menu:
            with ui.date().bind_value(date):
                with ui.row().classes("justify-end"):
                    ui.button("Fechar", on_click=menu.close).props("flat")
    with date.add_slot("append"):
        ui.icon("edit_calendar").on("click", menu.open).classes("cursor-pointer")
    return date


def seletor_conta(label: str):
    return ui.select(
        options=contas,
        label=label,
        with_input=True,  # Permite que o usuário digite para filtrar a lista
    ).classes("flex-1 w-full")


def seletor_categoria():
    return ui.select(
        options=categorias_despesa,
        label="Categoria",
        with_input=True,  # Permite que o usuário digite para filtrar a lista
    ).classes("flex-1 w-full")


categorias_despesa = {
    "alimentacao": "Alimentação",
    "transporte": "Transporte",
    "moradia": "Moradia",
    "saude": "Saúde",
    "lazer": "Lazer",
    "educacao": "Educação",
    "contas_servicos": "Contas e Serviços",
    "compras": "Compras",
    "impostos": "Impostos",
    "outros_despesa": "Outras Despesas",
}

categorias_receita = {
    "salario": "Salário",
    "rendimentos": "Rendimentos de Investimentos",
    "freelance": "Serviços (Freelance)",
    "reembolso": "Reembolso",
    "outros_receita": "Outras Receitas",
}

contas = {
    "conta_corrente_a": "Conta Corrente - Banco A",
    "conta_poupanca_a": "Conta Poupança - Banco A",
    "carteira_digital_b": "Carteira Digital - App B",
    "cartao_credito_c": "Cartão de Crédito - Banco C",
    "dinheiro": "Dinheiro em Espécie",
}


def test_transaction_modal():
    modal = ui.dialog()

    with modal:
        with ui.card().classes("w-full max-w-lg surface-card p-5 rounded-2xl items-center"):
            with ui.column():
                ui.label("Registrar Nova Transação").classes("text-h6")

                toggle = (
                    ui.toggle(["Despesa", "Transferência", "Receita"])
                    .props(f"stretch spread")
                    .classes("text-sm")
                )

                description_input = ui.input(label="Descrição").classes("w-full")

                with ui.row().classes("w-full no-wrap gap-4 flex-col sm:flex-row"):
                    value_input = ui.input(label="Valor").classes("flex-1")
                    value_input.props(
                        'prefix="R$" mask="#,##" fill-mask="0" reverse-fill-mask'
                    ).classes("flex-1 w-full")

                    _date_input = date_input(label="Data")
                    _date_input.classes("flex-1 w-full")

                with ui.row().classes("w-full no-wrap gap-4 flex-col sm:flex-row"):
                    _seletor_conta = seletor_conta("Conta")
                    _seletor_categoria = seletor_categoria()
                    seletor_conta_entrada = seletor_conta("Conta de Entrada")
                    seletor_conta_saida = seletor_conta("Conta de Saída")

                def atualizar_categorias(e):
                    _seletor_categoria.set_value(None)  # Limpa a seleção

                    if e.value == "Despesa":
                        _seletor_categoria.set_options(categorias_despesa)
                        _seletor_categoria.set_visibility(True)
                    elif e.value == "Receita":
                        _seletor_categoria.set_options(categorias_receita)
                        _seletor_categoria.set_visibility(True)
                    else:
                        # Esconde o campo "Categoria"
                        _seletor_categoria.set_visibility(False)

                def atualizar_contas(e):
                    match e.value:
                        case "Despesa" | "Receita":
                            _seletor_conta.set_value(None)

                            _seletor_conta.set_visibility(True)
                            seletor_conta_entrada.set_visibility(False)
                            seletor_conta_saida.set_visibility(False)
                        case "Transferência":
                            seletor_conta_entrada.set_value(None)
                            seletor_conta_saida.set_value(None)

                            _seletor_conta.set_visibility(False)
                            seletor_conta_entrada.set_visibility(True)
                            seletor_conta_saida.set_visibility(True)
                        case _:
                            _seletor_conta.set_visibility(False)
                            seletor_conta_entrada.set_visibility(False)
                            seletor_conta_saida.set_visibility(False)

                def change_toggle_color(e):
                    if e.value == "Despesa":
                        toggle.props("toggle-color=red-600")
                    elif e.value == "Receita":
                        toggle.props("toggle-color=green-600")
                    else:
                        toggle.props("toggle-color=blue-600")

                # 4. REGISTRA A LÓGICA no evento on_change do toggle
                toggle.on_value_change(atualizar_categorias)
                toggle.on_value_change(atualizar_contas)
                toggle.on_value_change(change_toggle_color)

                ui.checkbox("Lançar mais uma transação após salvar")

                ui.separator()
                with ui.row().classes("w-full justify-end"):
                    ui.button("Cancelar", color="negative", on_click=modal.close)
                    ui.button("Salvar", color="positive", on_click=modal.close)

    modal.open()
    _seletor_categoria.set_visibility(False)
    _seletor_conta.set_visibility(False)
    seletor_conta_saida.set_visibility(False)
    seletor_conta_entrada.set_visibility(False)


@ui.page("/")
def test_transaction_page():
    ui.label("This is a test transaction page.")

    ui.button("Abrir modal", on_click=test_transaction_modal)


ui.run(reload=True)
