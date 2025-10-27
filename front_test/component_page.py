from components import inputs, selectors, toggle_button
from nicegui import ui

TIPO_TRANSACAO_CONFIG = {
    "expense": {"display_name": "Despesa", "color": "negative"},
    "transfer": {"display_name": "Transferência", "color": "primary"},
    "income": {"display_name": "Receita", "color": "positive"},
}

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

                toggle = toggle_button.color_toggle(TIPO_TRANSACAO_CONFIG, initial_value="expense")

                description_input = inputs.base_input(label="Descrição")

                with ui.row().classes("w-full no-wrap gap-4 flex-col sm:flex-row"):
                    amount_input = inputs.amount_input(label="Valor")

                    _date_input = inputs.date_input(label="Data")

                with ui.row().classes("w-full no-wrap gap-4 flex-col sm:flex-row"):

                    # Seletor de conta para despesa e receita
                    seletor_conta = selectors.selector("Conta", contas)

                    # Seletor de categoria para despesa ou receita
                    seletor_categoria_despesa = selectors.selector("Categoria", categorias_despesa)
                    seletor_categoria_receita = selectors.selector("Categoria", categorias_receita)
                    seletor_categoria_receita.set_visibility(False)

                    # Seletor de contas de entrada e saída para transferência
                    seletor_conta_saida = selectors.selector("Conta de saída", contas)
                    seletor_conta_saida.set_visibility(False)
                    seletor_conta_entrada = selectors.selector("Conta de entrada", contas)
                    seletor_conta_entrada.set_visibility(False)

                def atualizar_exibicao_categorias(e):
                    match e.value:
                        case "expense":
                            seletor_categoria_despesa.set_visibility(True)
                            seletor_categoria_receita.set_visibility(False)

                        case "income":
                            seletor_categoria_despesa.set_visibility(False)
                            seletor_categoria_receita.set_visibility(True)

                        case _:
                            seletor_categoria_despesa.set_visibility(False)
                            seletor_categoria_receita.set_visibility(False)

                def atualizar_exibicao_contas(e):
                    match e.value:
                        case "expense" | "income":
                            seletor_conta.set_visibility(True)
                            seletor_conta_entrada.set_visibility(False)
                            seletor_conta_saida.set_visibility(False)
                        case "transfer":
                            seletor_conta.set_visibility(False)
                            seletor_conta_entrada.set_visibility(True)
                            seletor_conta_saida.set_visibility(True)
                        case _:
                            seletor_conta.set_visibility(False)
                            seletor_conta_entrada.set_visibility(False)
                            seletor_conta_saida.set_visibility(False)

                # Executa as funções de atualização quando o toggle mudar de valor
                toggle.on_value_change(atualizar_exibicao_categorias)
                toggle.on_value_change(atualizar_exibicao_contas)

                ui.checkbox("Lançar mais uma transação após salvar")

                ui.separator()
                with ui.row().classes("w-full justify-end"):
                    ui.button("Cancelar", color="negative", on_click=modal.close)
                    ui.button("Salvar", color="positive", on_click=modal.close)

    modal.open()


@ui.page("/")
def test_transaction_page():
    ui.label("Testando a página com componentes importados de outros arquivos.").classes(
        "text-h3 mb-4"
    )

    ui.button("Abrir modal", on_click=test_transaction_modal, color="#6C3BAA").classes(
        "text-[#F1EFF4]"
    )


ui.run(reload=True)
