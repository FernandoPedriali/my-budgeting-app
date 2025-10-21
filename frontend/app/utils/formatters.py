"""Formatting helpers for UI."""

from datetime import date, datetime
from typing import Optional, Union


def _to_float(value: Union[str, int, float]) -> float:
    """Best effort conversion to float handling BR formatting."""
    if isinstance(value, (int, float)):
        return float(value)

    cleaned = str(value).replace("R$", "").strip()

    # Handle thousand separators and decimal markers
    if "," in cleaned and "." in cleaned:
        # assume BR format: thousands with ".", decimals with ","
        cleaned = cleaned.replace(".", "").replace(",", ".")
    elif "," in cleaned:
        cleaned = cleaned.replace(",", ".")

    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def format_currency_br(value: Union[str, int, float]) -> str:
    """Format value as Brazilian Real currency."""
    number = _to_float(value)
    formatted = f"{number:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {formatted}"


def parse_decimal(value: Union[str, int, float]) -> float:
    """Convert a value (string or numeric) to float using BR formatting rules."""
    return _to_float(value)


def format_date(value: Optional[date | datetime]) -> str:
    """Format date to dd/MM/yyyy."""
    if value is None:
        return "-"
    if isinstance(value, datetime):
        value = value.date()
    return value.strftime("%d/%m/%Y")
