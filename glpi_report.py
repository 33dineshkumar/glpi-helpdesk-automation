import os
import requests
import pandas as pd
from datetime import datetime
from glpi_client import connect_glpi, GLPI_API_URL, GLPI_APP_TOKEN


def generate_report():
    session_token = connect_glpi()

    if not session_token:
        return

    headers = {
        "App-Token": GLPI_APP_TOKEN,
        "Session-Token": session_token
    }

    base_url = GLPI_API_URL.rstrip("/")

    try:
        tickets = []
        start = 0
        page_size = 100

        while True:
            response = requests.get(
                f"{base_url}/Ticket",
                headers=headers,
                params={"range": f"{start}-{start + page_size - 1}"},
                timeout=30
            )

            if response.status_code == 416:
                break

            response.raise_for_status()
            batch = response.json()

            if not batch:
                break

            tickets.extend(batch)

            if len(batch) < page_size:
                break

            start += page_size

        if not tickets:
            print("No tickets found.")
            return

        df = pd.DataFrame(tickets)

        columns = ["id", "name", "status", "date", "date_mod"]
        df = df.reindex(columns=columns)

        df.columns = [
            "Ticket ID",
            "Subject",
            "Status",
            "Created Date",
            "Last Updated"
        ]

        report_dir = os.getenv("REPORT_DIRECTORY", "reports")
        os.makedirs(report_dir, exist_ok=True)

        filename = datetime.now().strftime(
            "GLPI_Report_%Y-%m-%d.xlsx"
        )

        report_path = os.path.join(report_dir, filename)

        df.to_excel(report_path, index=False)

        print(f"Report generated: {report_path}")
        return report_path

    except requests.exceptions.RequestException as error:
        print(f"Report generation failed: {error}")

    finally:
        try:
            requests.get(
                f"{base_url}/killSession",
                headers=headers,
                timeout=30
            ).raise_for_status()
        except requests.exceptions.RequestException:
            print("Unable to close GLPI session.")


if __name__ == "__main__":
    generate_report()
