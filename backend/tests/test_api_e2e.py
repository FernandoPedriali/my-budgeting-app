from __future__ import annotations

from datetime import date
from decimal import Decimal

import pytest


def create_category(client, name: str, type_: str = "income") -> dict:
    resp = client.post(
        "/api/v1/categories",
        json={"name": name, "type": type_, "description": f"{name} desc"},
    )
    assert resp.status_code == 201, resp.text
    return resp.json()


def create_account(client, name: str, type_: str = "checking", initial: Decimal = Decimal("0.00")) -> dict:
    resp = client.post(
        "/api/v1/accounts",
        json={
            "name": name,
            "type": type_,
            "initial_balance": str(initial),
            "description": f"{name} desc",
        },
    )
    assert resp.status_code == 201, resp.text
    return resp.json()


def create_transaction(
    client,
    description: str,
    amount: Decimal,
    type_: str,
    status: str,
    account_id: int,
    category_id: int,
    when: date,
) -> dict:
    payload = {
        "description": description,
        "amount": str(amount),
        "type": type_,
        "status": status,
        "transaction_date": when.isoformat(),
        "account_id": account_id,
        "category_id": category_id,
        "notes": None,
    }
    resp = client.post("/api/v1/transactions", json=payload)
    assert resp.status_code == 201, resp.text
    return resp.json()


def test_category_crud_and_validation(client):
    # Create
    cat = create_category(client, "Salario", "income")
    assert cat["name"] == "Salario"
    assert cat["type"] == "income"

    # List
    resp = client.get("/api/v1/categories")
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] == 1
    assert data["categories"][0]["name"] == "Salario"

    # Duplicate name should fail
    resp = client.post("/api/v1/categories", json={"name": "Salario", "type": "income"})
    assert resp.status_code == 400

    # Update
    resp = client.put(f"/api/v1/categories/{cat['id']}", json={"description": "Pagamento"})
    assert resp.status_code == 200
    assert resp.json()["description"] == "Pagamento"


def test_account_crud_and_balance(client):
    # Create
    acc = create_account(client, "Conta Corrente", "checking", Decimal("1000.00"))
    assert acc["current_balance"] == "1000.00"

    # List and total balance
    resp = client.get("/api/v1/accounts")
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] == 1
    assert data["total_balance"] == "1000.00"

    # Update
    resp = client.put(f"/api/v1/accounts/{acc['id']}", json={"description": "Principal"})
    assert resp.status_code == 200
    assert resp.json()["description"] == "Principal"


def test_transactions_and_balance_integration(client):
    # Setup account and categories
    acc = create_account(client, "Carteira", "cash", Decimal("100.00"))
    cat_income = create_category(client, "Bonus", "income")
    cat_expense = create_category(client, "Almoco", "expense")

    # Income completed +200 => balance 300
    t1 = create_transaction(
        client,
        description="Bonus",
        amount=Decimal("200.00"),
        type_="income",
        status="completed",
        account_id=acc["id"],
        category_id=cat_income["id"],
        when=date.today(),
    )
    resp = client.get(f"/api/v1/accounts/{acc['id']}/balance")
    assert resp.status_code == 200
    assert resp.json()["current_balance"] == "300.00"

    # Expense pending -50 => balance unchanged 300
    t2 = create_transaction(
        client,
        description="Almoco",
        amount=Decimal("50.00"),
        type_="expense",
        status="pending",
        account_id=acc["id"],
        category_id=cat_expense["id"],
        when=date.today(),
    )
    resp = client.get(f"/api/v1/accounts/{acc['id']}/balance")
    assert resp.status_code == 200
    assert resp.json()["current_balance"] == "300.00"

    # Change status to completed => balance 250
    resp = client.patch(
        f"/api/v1/transactions/{t2['id']}/status",
        json={"status": "completed"},
    )
    assert resp.status_code == 200
    resp = client.get(f"/api/v1/accounts/{acc['id']}/balance")
    assert resp.json()["current_balance"] == "250.00"

    # Summary/list
    resp = client.get("/api/v1/transactions")
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] == 2
    assert data["total_income"] == "200.00"
    assert data["total_expense"] == "50.00"
    assert data["balance"] == "150.00"

    # Cannot delete category in use
    resp = client.delete(f"/api/v1/categories/{cat_income['id']}")
    assert resp.status_code == 400


def test_account_soft_delete_and_restore(client):
    acc = create_account(client, "Poupanca", "savings", Decimal("10.00"))

    # Soft delete
    resp = client.delete(f"/api/v1/accounts/{acc['id']}")
    assert resp.status_code == 200

    # Not listed when only_active (default)
    resp = client.get("/api/v1/accounts")
    assert resp.status_code == 200
    assert len(resp.json()["accounts"]) == 0

    # Restore
    resp = client.patch(f"/api/v1/accounts/{acc['id']}/restore")
    assert resp.status_code == 200

    resp = client.get("/api/v1/accounts")
    assert resp.json()["total"] == 1



