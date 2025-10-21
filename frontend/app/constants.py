"""Shared constants used across frontend pages."""

from __future__ import annotations

from typing import Dict, List, Tuple

COLOR_PRESETS: List[Tuple[str, str]] = [
    ("#3B82F6", "Azul Primário"),
    ("#6366F1", "Indigo"),
    ("#8B5CF6", "Roxo"),
    ("#10B981", "Verde Sucesso"),
    ("#F59E0B", "Amarelo"),
    ("#F97316", "Laranja"),
    ("#EF4444", "Vermelho"),
    ("#0EA5E9", "Ciano"),
    ("#14B8A6", "Turquesa"),
    ("#EC4899", "Magenta"),
]

ICON_OPTIONS: List[Tuple[str, str]] = [
    ("label", "Etiqueta"),
    ("payments", "Pagamentos"),
    ("shopping_cart", "Compras"),
    ("restaurant", "Alimentação"),
    ("home", "Casa"),
    ("directions_car", "Transporte"),
    ("favorite", "Essencial"),
    ("savings", "Investimentos"),
    ("work", "Salário"),
    ("card_giftcard", "Presentes"),
    ("wallet", "Carteira"),
    ("credit_card", "Cartão"),
    ("account_balance", "Banco"),
]

ACCOUNT_TYPE_LABELS: Dict[str, str] = {
    "checking": "Conta Corrente",
    "savings": "Poupança",
    "investment": "Investimento",
    "credit_card": "Cartão de Crédito",
    "cash": "Dinheiro",
    "other": "Outro",
}

TRANSACTION_TYPE_LABELS: Dict[str, str] = {
    "income": "Receita",
    "expense": "Despesa",
}

TRANSACTION_STATUS_LABELS: Dict[str, str] = {
    "pending": "Pendente",
    "completed": "Efetivada",
}
