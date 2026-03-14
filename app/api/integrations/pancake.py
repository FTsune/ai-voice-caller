from typing import List

import httpx

from app.config.config import env


async def get_order(shop_id: str, order_id: str) -> dict:
    """Fetches order details from Pancake API."""

    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{env.PANCAKE_BASE_URL}/shops/{shop_id}/orders/{order_id}",
            params={"api_key": env.PANCAKE_API_KEY},
        )
        response.raise_for_status()
        return response.json()


async def get_orders(shop_id: str, status: int | None = None) -> List[dict]:
    """Fetch orders, optionally filtered by status."""

    params: dict[str, str | int] = {"api_key": env.PANCAKE_API_KEY}

    if status is not None:
        params["status"] = status

    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{env.PANCAKE_BASE_URL}/shops/{shop_id}/orders",
            params=params,
        )
        response.raise_for_status()
        return response.json().get("data", [])


def extract_recipient(order: dict) -> dict:
    """Pull the fields your system actually needs from a raw order."""
    shipping = order.get("order", {}).get("shipping_address", {})
    return {
        "name": order.get("bill_full_name"),
        "phone": order.get("bill_phone_number"),
        "address": shipping.get("full_address"),
        "status": order.get("order", {}).get("status"),
        "order_id": order.get("display_id"),
    }
