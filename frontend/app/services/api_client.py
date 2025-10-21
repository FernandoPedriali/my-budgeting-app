"""HTTP client for interacting with the backend API."""

from typing import Any, Dict, Optional

import httpx

from frontend.app.config import settings


class APIClient:
    """Simple async HTTP client wrapping backend requests."""

    def __init__(self) -> None:
        self.base_url = settings.backend_base_url
        self.timeout = 10.0

    async def _request(
        self,
        method: str,
        endpoint: str,
        *,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.request(method, url, params=params, json=json)
            response.raise_for_status()
            if response.content:
                return response.json()
            return {}

    async def get_categories(self, **filters: Any) -> Dict[str, Any]:
        return await self._request("GET", "/categories", params=filters)

    async def create_category(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return await self._request("POST", "/categories", json=payload)

    async def update_category(self, category_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
        return await self._request("PUT", f"/categories/{category_id}", json=payload)

    async def delete_category(self, category_id: int, *, permanent: bool = False) -> Dict[str, Any]:
        return await self._request(
            "DELETE", f"/categories/{category_id}", params={"permanent": permanent}
        )

    async def get_accounts(self, **filters: Any) -> Dict[str, Any]:
        return await self._request("GET", "/accounts", params=filters)

    async def create_account(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return await self._request("POST", "/accounts", json=payload)

    async def update_account(self, account_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
        return await self._request("PUT", f"/accounts/{account_id}", json=payload)

    async def delete_account(self, account_id: int, *, permanent: bool = False) -> Dict[str, Any]:
        return await self._request(
            "DELETE", f"/accounts/{account_id}", params={"permanent": permanent}
        )

    async def restore_account(self, account_id: int) -> Dict[str, Any]:
        return await self._request("PATCH", f"/accounts/{account_id}/restore")

    async def get_transactions(self, **filters: Any) -> Dict[str, Any]:
        return await self._request("GET", "/transactions", params=filters)

    async def create_transaction(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return await self._request("POST", "/transactions", json=payload)

    async def update_transaction(self, transaction_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
        return await self._request("PUT", f"/transactions/{transaction_id}", json=payload)

    async def delete_transaction(self, transaction_id: int) -> Dict[str, Any]:
        return await self._request("DELETE", f"/transactions/{transaction_id}")

    async def change_transaction_status(
        self, transaction_id: int, status: str
    ) -> Dict[str, Any]:
        return await self._request(
            "PATCH",
            f"/transactions/{transaction_id}/status",
            json={"status": status},
        )

    async def get_transaction_summary(self, **params: Any) -> Dict[str, Any]:
        return await self._request("GET", "/transactions/summary", params=params)


api_client = APIClient()
