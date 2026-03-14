import time
import csv
import pandas as pd
import requests
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from local_to_controller import upload_csv_to_controller
from controller_connection import controller_details

# --- CONFIG ---
API_URL = "https://bigbangapi-staging-app.azurewebsites.net"
ALARM_CONFIG_ENDPOINT = "/api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId"
API_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzYzNDcxNzc4LCJuYmYiOjE3NjM0NzE3NzgsImV4cCI6MTc2MzU1ODQ3OCwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQXBuWktRR3ZxRjFMYkxTdnU0ekxmeGlTZTcyNVJWTUUyTWZsem1Ka2p3R09relB3RWZ0QzNLUnZISzVtOGVnYXFQeEoydVd3YUMvU1gxNTl4NVlNSVhRPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgwLjE1MS41Ny4zNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoibW9KRTlkYWRHVXFuVEprSXpENnVBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJ6ZGRYOGUtLVNUTkU3N2xtLWFHd1J6N2k0ZkpTZkJtODNNNExvSDItQzVBQmRYTnpiM1YwYUMxa2MyMXoifQ.WQKoypaMMorUGxp8vB8vu6d58VHuWUzyJaxbE4dJP5zE1gy8BjEh8mT4LIgQc_X4vfeDS3ba6UC8aAePmnzj2SwLDJP49RwOv9yWvflc7KAVi2IMAukBgRLEGMOo4-RnrBawHZTFDfJDmmZcDJ5FKENeF7jMFQHKq3b6sp7w0dftk3RHD1nGigjClwrAcLnjCESlBcAKcxKu43hMxU6vsm3ehn_EV138IPZWtQBao4LJn90IbnvVCo1xNBiIoivInQmuFNlw8GpLpXy85W2mDHY-opa7CKcrtn0yoWPhLbse4qtv5tV3og_io40zfMIEI-C8y2IKRVIv9j4vNGP5sw"
DEVICE_ID = 5437
CSV_INPUT = "data_files/AQ_simData.csv"
REMOTE_FILE = "/root/bigbang_sim/csv_files/AQ_simData.csv"
EXCEL_OUTPUT = "results.xlsx"

# --- MAPPINGS ---
tag_to_csv = {
    "corrosion_probe_1": "ph_steady",
    "corrosion_probe_2": "ec_sim",
    "orp": "orp_sim",
    "flowmeter": "flow_sim",
    "ph_probe": "ph_steady",
    "electrode_conductivity": "ec_sim"
}

criticality_lookup = {
    2: "Warning",
    3: "Critical",
    7: "High Critical"
}

# --- API CALL ---
def get_alarm_configurations(device_id: int):
    url = API_URL + ALARM_CONFIG_ENDPOINT
    headers = {"Authorization": f"Bearer {API_TOKEN}", "Content-Type": "application/json"}
    payload = {"deviceId": device_id, "pagination": {"page": 1, "pageSize": 200}}
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    return response.json().get("responseData", [])

# --- MAP THRESHOLDS ---
def map_thresholds(alarm_configs):
    thresholds = {}
    for alarm in alarm_configs:
        tag = alarm.get("telemetryTagName")
        name = alarm.get("alarmName", "").lower()
        value = alarm.get("thresholdLimit", {}).get("value")

        if tag not in thresholds:
            thresholds[tag] = {"HH": None, "H": None, "L": None, "LL": None}

        if "hh" in name:
            thresholds[tag]["HH"] = value
        elif "high limit" in name or "(h)" in name:
            thresholds[tag]["H"] = value
        elif "low limit" in name or "(l)" in name:
            thresholds[tag]["L"] = value
        elif "ll" in name:
            thresholds[tag]["LL"] = value

    return thresholds

# --- CLASSIFY ---
def classify_alarm_level(value, hh, h, l, ll):
    if value is None:
        return "Normal"
    if hh is not None and value >= hh:
        return "HH"
    elif h is not None and value >= h:
        return "H"
    elif ll is not None and value <= ll:
        return "LL"
    elif l is not None and value <= l:
        return "L"
    else:
        return "Normal"

def calculate_expected_state(level):
    return "Active" if level in ["HH", "H", "L", "LL"] else "Resolved"

# --- VALIDATION + EXCEL ---
def validate_and_export(csv_file, remote_file, device_id=DEVICE_ID, excel_file=EXCEL_OUTPUT):
    df = pd.read_csv(csv_file).dropna(how="all")
    print(f"Loaded {len(df)} rows from {csv_file}")
    alarm_configs = get_alarm_configurations(device_id)
    thresholds = map_thresholds(alarm_configs)

    upload_csv_to_controller(controller_details, csv_file, remote_file)

    wb = Workbook()
    ws = wb.active
    ws.title = "ACM"

    header = ["Row", "Tag", "Value", "HH", "H", "L", "LL", "Persistence", "OffDelay",
              "Alarm Level", "Expected State", "Actual Status", "Result", "Criticality"]
    ws.append(header)

    green_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
    red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")

    for i, row in df.iterrows():
        for tag, sim_col in tag_to_csv.items():
            if tag not in thresholds:
                continue

            value = row.get(sim_col)
            hh = thresholds[tag]["HH"]
            h = thresholds[tag]["H"]
            l = thresholds[tag]["L"]
            ll = thresholds[tag]["LL"]

            # persistence/offDelay from config (optional)
            config = next((a for a in alarm_configs if a.get("telemetryTagName") == tag), {})
            persistence = config.get("timeInStateTrigger", {}).get("value") or 0
            off_delay = config.get("alarmOffDelay", {}).get("value") or 0
            actual_status = config.get("status")
            criticality_id = config.get("criticalityTypeId")
            criticality = criticality_lookup.get(criticality_id, "Unknown")

            level = classify_alarm_level(value, hh, h, l, ll)
            expected = calculate_expected_state(level)
            result = "Pass" if str(expected).lower() == str(actual_status).lower() else "Fail"

            row_data = [i+1, tag, value, hh, h, l, ll, persistence, off_delay,
                        level, expected, actual_status, result, criticality]
            ws.append(row_data)

            # Apply color
            fill = green_fill if result == "Pass" else red_fill
            ws.cell(row=ws.max_row, column=13).fill = fill

    wb.save(excel_file)
    print(f"✅ Excel saved to {excel_file}")

# --- MAIN ---
if __name__ == "__main__":
    validate_and_export(CSV_INPUT, REMOTE_FILE)
