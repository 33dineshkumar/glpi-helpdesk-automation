import os
import requests
from dotenv import load_dotenv

load_dotenv()

GLPI_API_URL = os.getenv("GLPI_API_URL")
GLPI_APP_TOKEN = os.getenv("GLPI_APP_TOKEN")
GLPI_USER_TOKEN = os.getenv("GLPI_USER_TOKEN")


def connect_glpi():
    if not all([GLPI_API_URL, GLPI_APP_TOKEN, GLPI_USER_TOKEN]):
        print("Missing GLPI configuration.")
        return None

    headers = {
        "App-Token": GLPI_APP_TOKEN,
        "Authorization": f"user_token {GLPI_USER_TOKEN}"
    }

    try:
        response = requests.get(
            f"{GLPI_API_URL.rstrip('/')}/initSession",
            headers=headers,
            timeout=30
        )
        response.raise_for_status()

        print("GLPI API connection successful.")
        return response.json().get("session_token")

    except requests.exceptions.RequestException as error:
        print(f"GLPI connection failed: {error}")
        return None


if __name__ == "__main__":
    connect_glpi()
