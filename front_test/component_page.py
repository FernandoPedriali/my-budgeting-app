from components import inputs, toggle_button
from nicegui import ui

TIPO_TRANSACAO_CONFIG = {
    "expense": {"display_name": "Despesa", "color": "negative"},
    "transfer": {"display_name": "Transferência", "color": "primary"},
    "income": {"display_name": "Receita", "color": "positive"},
}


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

                toggle = toggle_button.color_toggle(TIPO_TRANSACAO_CONFIG)

                description_input = inputs.base_input(label="Descrição")

                with ui.row().classes("w-full no-wrap gap-4 flex-col sm:flex-row"):
                    amount_input = inputs.amount_input(label="Valor")

                    _date_input = inputs.date_input(label="Data")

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

                # 4. REGISTRA A LÓGICA no evento on_change do toggle
                toggle.on_value_change(atualizar_categorias)
                toggle.on_value_change(atualizar_contas)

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
    ui.label("Testando a página com componentes importados de outros arquivos.").classes(
        "text-h3 mb-4"
    )

    ui.button("Abrir modal", on_click=test_transaction_modal, color="#6C3BAA").classes(
        "text-[#F1EFF4]"
    )


ui.run(reload=True)
