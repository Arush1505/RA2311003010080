import json
import os
from typing import Any, Dict, List, Tuple
from logging_middleware.logger import Log
import httpx
from dotenv import load_dotenv
import os

BASE_URL = "http://20.207.122.201/evaluation-service"
DEPOTS_URL = "http://20.207.122.201/evaluation-service/depots"
VEHICLES_URL = "http://20.207.122.201/evaluation-service/vehicles" 


def build_headers() -> Dict[str, str]:


    load_dotenv()

    token = os.getenv("ACCESS_TOKEN")

    if not token:
        raise ValueError("ACCESS_TOKEN not set")

    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

async def fetch_depots_and_vehicles():
    headers = build_headers()

    try:
        async with httpx.AsyncClient(headers=headers) as client:
            depots_resp = await client.get(DEPOTS_URL)
            vehicles_resp = await client.get(VEHICLES_URL)

        Log("backend", "info", "service", "Fetched data from external APIs")

    except Exception as e:
        Log("backend", "error", "service", f"API fetch failed: {str(e)}")
        raise e

    depots = depots_resp.json().get("depots", [])
    vehicles = vehicles_resp.json().get("vehciles") or []

    return depots, vehicles