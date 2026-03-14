import time
import csv
import pandas as pd
import requests
from local_to_controller import upload_csv_to_controller
from controller_connection import controller_details

API_URL = "https://bigbangapi-staging-app.azurewebsites.net"
API_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzYyODY0MDI1LCJuYmYiOjE3NjI4NjQwMjUsImV4cCI6MTc2Mjk1MDcyNSwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQWQ3eWw3dFV2d3oxUW1mS0VRdlBibzlNZW9rUnJjNTFlWDUya0xBdmFUMCs2Z3VPRnN5N3hhYlZSdWo4cnZvd0F3c3NHb2hDMVlDYyt4V2twMWJSYjFnPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgwLjE1MS41Ny4zNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiRldMVWdpRTN3a3F5blVlN1dvZEpBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJKRGNOdEVwcGpkWlJZa25zRWpVclpOdWpyLWdKc21oTEJTeTVHcXRjT3dnQmRYTnViM0owYUMxa2MyMXoifQ.knhKM16n6e2VXHluxLHGFykQ5jpqo4Ibpjl_rJ4Nub8oxejAWcPHEcafdUYOiEu7hKbmlI7X1PO9g-c0dPN216SHCK3waTmy4YDFX2j9GL1DqBljIav1GrhFSSLhdbkPC-We3ZGk66ItQdR2XEkO0F_ZyexYhdV_qNvDZlG0b8RCWqJhDcbAX3ClUFFKvJsxxGbiA1S697OV8xBwn1B4boCWu8TJTa5GWGUH2S6Pi05cM7MK3Z_BH2M9XrUy1rOyg3OsahA1wI_iwKpgMPtC77VouotVB_ffBaAUMCmJ0NXip-0_gp3QNc7kh9IB2auBcmJTqcq845blOP6Ln_L0sA"
ALARM_CONFIG_ENDPOINT = "/api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId"

def get_alarm_configurations(device_id: int):
    url = API_URL + ALARM_CONFIG_ENDPOINT
    headers = {"Authorization": f"Bearer {API_TOKEN}", "Content-Type": "application/json"}
    payload = {"deviceId": device_id, "pagination": {"page": 1, "pageSize": 50}}
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    return response.json().get("responseData", [])

def validate_and_log(csv_file, remote_file, device_id=5437, results_file="results.csv"):
    df = pd.read_csv(csv_file).dropna(how="all")
    print(f"Loaded {len(df)} valid rows from {csv_file}")

    alarm_configs = get_alarm_configurations(device_id)

    for i, row in df.iterrows():
        upload_csv_to_controller(controller_details, csv_file, remote_file)

        print(f"waiting 5 minutes for row {i+1} to run...")
        time.sleep(0.2)

        # Loop through each alarm config
        for alarm in alarm_configs:
            tag = alarm.get("telemetryTagName")
            limit = alarm.get("thresholdLimit", {}).get("value")
            persistence = alarm.get("timeInStateTrigger", {}).get("value")
            actual_status = alarm.get("status")  # true/false

            # Map telemetryTagName to CSV column (adjust mapping!)
            if tag == "corrosion_probe_2":
                probe_value = row.get("ec_sim")
            elif tag == "corrosion_probe_1":
                probe_value = row.get("ph_steady")
            else:
                probe_value = None

            expected_alarm = probe_value is not None and limit is not None and probe_value > limit

            with open(results_file, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([
                    i+1,
                    tag,
                    probe_value,
                    limit,
                    persistence,
                    expected_alarm,
                    actual_status
                ])
            print(f"Row {i+1} | Tag={tag} | Value={probe_value} | Limit={limit} | "
                  f"Expected={expected_alarm} | Actual={actual_status}")

if __name__ == "__main__":
    local_file = "data_files/AQ_simData.csv"
    remote_file = "/root/bigbang_sim/csv_files/AQ_simData.csv"
    validate_and_log(local_file, remote_file, device_id=5437)
