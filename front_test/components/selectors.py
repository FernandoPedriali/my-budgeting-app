from nicegui import ui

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
