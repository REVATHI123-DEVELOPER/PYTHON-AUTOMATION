import time
import csv
import pandas as pd
import requests
from local_to_controller import upload_csv_to_controller
from controller_connection import controller_details

# --- API Setup ---
API_URL = "https://bigbangapi-staging-app.azurewebsites.net"
ALARM_CONFIG_ENDPOINT = "/api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId"
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzYzNjMxMjYzLCJuYmYiOjE3NjM2MzEyNjMsImV4cCI6MTc2MzcxNzk2MywiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQUxsSnNrMzI1NzVVQmRIQ1lmdnVFYWg0eTJXOGJnZWhLQjNySGFXWlMyMk1Qc0NZRXlzMUUvZDlJbGM5WG81MThNV1Z1STNpR0RlRzFMMW1EN2pTeVNRPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgyLjc4LjEwLjExNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiVlVmLU1GNmVlVUc2Q3VWQ2ZFNHNBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJxWkhZQU5zSXR0ZE1yRHV1UGpSUVZQTEltNS1rcl9rVUdaeUw5YS1COG1RQmRYTmxZWE4wTFdSemJYTSJ9.SEtY4IFGt8SSBaDxt4QpFO90Wf_tNlGF-4zk-8uIJSBqgqeK7bKU_spTnL_UVb1aKlAkX-HuiHdHMaeC94cimKQ3smf0imK4thtcq53hh8-o3aKRrm0N62KaVu7PqwCAhoB7iilLhqbv3N-e_r59r75mWH65ajjRj0sHn-W_91s0PxCoSNnqognT-ohgB4sMTvrW5Jl0zD02L0JWC00G23eCt0bZIAXclYrIFlyFXKdhQxJlzYofjCX1lmElgwwpwBQoIU5-8PV3BDjU-h0dlIw0b88E8169LvrTFUl1UaWcLAL8AdxbO8sPY2viRe2Psv0hW0Zjme7T0Xsg5qKDSQ'
# --- API Call ---
# this block is completely taking the information from the url like telemetry tagname, thesholdlimit, timeinstatetriggerm and alarmoffdelay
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

    # Case 1: Value above threshold → wait persistence
    if value > limit:
        print(f"Value {value} > limit {limit}, waiting {persistence} minutes...")
        time.sleep(int(persistence) * 60)  # simulate persistence window
        if value > limit:
            return "Active"
        else:
            return "Normal"

    # Case 2: Value recovered → apply off-delay if any
    else:
        if off_delay > 0:
            print(f" Value recovered, waiting {off_delay} minutes before resolving...")
            time.sleep(int(off_delay) * 60)
        return "Resolved"

# --- Validation Runner ---
def validate_and_log(csv_file, remote_file, device_id=5437, results_file="results1.csv"):
    df = pd.read_csv(csv_file).dropna(how="all")
    print(f"Loaded {len(df)} valid rows from {csv_file}")

    alarm_configs = get_alarm_configurations(device_id)

    # Mapping between telemetry tags and CSV columns
    # tagging the tags of the row names to the column names
    tag_to_csv = {
        "corrosion_probe_1": "ph_steady",
        "corrosion_probe_2": "ec_sim",
        "orp": "orp_sim",
        "flowmeter": "flow_sim",
        "ph_probe": "ph_steady",
        "electrode_conductivity": "ec_sim"
    }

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
            print(f" Row {i+1} | Tag={tag} | Value={probe_value} | Limit={limit} | "
                  f"Persistence={persistence} min | OffDelay={off_delay} min | "
                  f"Expected={expected_state} | Actual={actual_status}")

# --- Main ---
if __name__ == "__main__":
    local_file = "data_files/AQ_simData.csv"
    remote_file = "/root/bigbang_sim/csv_files/AQ_simData.csv"
    validate_and_log(local_file, remote_file, device_id=5437)
