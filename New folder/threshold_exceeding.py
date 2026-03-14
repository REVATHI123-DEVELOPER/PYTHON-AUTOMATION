import time
import csv
import pandas as pd
import requests
from tabulate import tabulate
from local_to_controller import upload_csv_to_controller
from controller_connection import controller_details

# --- API Setup ---
API_URL = "https://bigbangapi-staging-app.azurewebsites.net"
ALARM_CONFIG_ENDPOINT = "/api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId"
API_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzYzMDMzNTYwLCJuYmYiOjE3NjMwMzM1NjAsImV4cCI6MTc2MzEyMDI2MCwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQUhuZ0NrTlNkSG5YQ3BENG5FQ3RZbmZBM1Iranp2N3RpdUlBZkdYdkNUNlY3c0d2ZXZwcktUTFh3VThSS0hXYUFxTmlNN2xYSE5EMmMwaDlwTGk0MGlnPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgyLjc4LjEwLjExNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiOEU0eGZzbXAzVXlrMzRHYTdQRU9BQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJ4TkVqOUFxMGhPakRhRXVHclA3Vi0wSXhMRXozMXAzMEU4LUI2dlptbnpFQmRYTnpiM1YwYUMxa2MyMXoifQ.DVm8aMW7DZhq2Iru1JvovsY3avkKbO6Lc4RQDETBvBJx8S5I6CIjeAnv_O5wsvRYY6ijEMMGeEWMM5__R8lCScJ6MPs8Wsbtv071pSHlkWR4atvg6WKI0pXW2MxLSaPvGISrKfDAk7X5gNOKlwQLHZY5afFbLoD-8onkyKM6njQ17WOd0PWtIQp8ehTklJQ9FJEkss0imkypUfqZpx1K1IUygOl95Ga8uFlL9ZkbDtioVxeJjEVwV9vZrsrH7s8KgAJZt7TKBsCdVuvJXlVP0gOfiaI9Ogv2u1q0djuZ4UqzPvgn4ZliQcwlkzOKVnDciANdAOiF44LefG-O--bOdw"  # Replace with your actual token

# --- API Call ---
def get_alarm_configurations(device_id: int):
    """Fetch alarm configurations for a given deviceId."""
    url = API_URL + ALARM_CONFIG_ENDPOINT
    headers = {"Authorization": f"Bearer {API_TOKEN}", "Content-Type": "application/json"}
    payload = {"deviceId": device_id, "pagination": {"page": 1, "pageSize": 50}}
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    return response.json().get("responseData", [])

# --- Alarm Logic ---
def check_alarm_state(value, limit, persistence, off_delay=0):
    """
    Evaluate alarm state based on threshold and time-in-state trigger.
    Returns: "Normal", "Active", or "Resolved"
    """
    if value is None or limit is None:
        return "Normal"

    if value > limit:
        print(f"Value {value} > limit {limit}, waiting {persistence} minutes...")
        time.sleep(int(persistence) * 60)
        return "Active" if value > limit else "Normal"
    else:
        if off_delay > 0:
            print(f" Value recovered, waiting {off_delay} minutes before resolving...")
            time.sleep(int(off_delay) * 60)
        return "Resolved"

# --- Validation Runner ---
def validate_and_log(csv_file, remote_file, device_id=5437, results_file="results.csv"):
    df = pd.read_csv(csv_file).dropna(how="all")
    print(f" Loaded {len(df)} valid rows from {csv_file}")

    alarm_configs = get_alarm_configurations(device_id)

    tag_to_csv = {
        "corrosion_probe_1": "ph_steady",
        "corrosion_probe_2": "ec_sim",
        "orp": "orp_sim",
        "flowmeter": "flow_sim",
        "ph_probe": "ph_steady",
        "electrode_conductivity": "ec_sim"
    }

    results_table = []

    for i, row in df.iterrows():
        upload_csv_to_controller(controller_details, csv_file, remote_file)

        for alarm in alarm_configs:
            tag = alarm.get("telemetryTagName")
            limit = alarm.get("thresholdLimit", {}).get("value")
            persistence = alarm.get("timeInStateTrigger", {}).get("value") or 0
            off_delay = alarm.get("alarmOffDelay", {}).get("value") or 0
            actual_status = alarm.get("status")

            csv_col = tag_to_csv.get(tag)
            probe_value = row.get(csv_col) if csv_col else None

            expected_state = check_alarm_state(probe_value, limit, persistence, off_delay)

            results_table.append([
                i+1,
                tag,
                probe_value,
                limit,
                persistence,
                off_delay,
                expected_state,
                actual_status
            ])

            with open(results_file, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([
                    i+1,
                    tag,
                    probe_value,
                    limit,
                    persistence,
                    off_delay,
                    expected_state,
                    actual_status
                ])

    headers = ["Row", "Tag", "Value", "Limit", "Persistence (min)", "OffDelay (min)", "Expected State", "Actual Status"]
    print(headers)
    print("\nAlarm Validation Results:\n")
    print(tabulate(results_table, headers=headers, tablefmt="grid"))

# --- Main ---
if __name__ == "__main__":
    local_file = "data_files/AQ_simData.csv"
    remote_file = "/root/bigbang_sim/csv_files/AQ_simData.csv"
    validate_and_log(local_file, remote_file, device_id=5437)
