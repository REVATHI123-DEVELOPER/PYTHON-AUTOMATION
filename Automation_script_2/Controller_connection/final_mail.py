from datetime import datetime
import csv
import requests
from collections import defaultdict

# Import helpers from your project
from status_controller import get_controller_status
from get_live_alarms import get_live_alarms

# API details
API_URL = "https://budig-bb-pltapi-01-i.azurewebsites.net"
ENDPOINT = "/api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId"
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSIsImtpZCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY4MjM3NzE0LCJuYmYiOjE3NjgyMzc3MTQsImV4cCI6MTc2ODMyNDQxNCwiYWNyIjoiMSIsImFpbyI6IkFYUUFpLzhhQUFBQXJVY2hvTWpWcnhtTEZDMUd2Wm84TjlxNmdOcW1sR1lQYlJKNDIxYzFPQitRTWZvanNodE1JbmZMdFdFbWt0SVJ1Vkxid2dTdHNGUHArZlJCRzNqMnRoc3FyNUZBUXNEUzVXbzhVZHhlS0ZsZjc1eFJ4V1Q1aE1DdlFNRU1icTBlSkQrWjNOcENEdFJ6Nk9aYXphNUZ0Zz09IiwiYW1yIjpbInB3ZCIsInJzYSIsIm1mYSJdLCJhcHBpZCI6IjBkNWQ2ZDMzLTBhNzQtNDczYy05NzhlLWI0YmY4OTY3ZmM3YyIsImFwcGlkYWNyIjoiMCIsImRldmljZWlkIjoiMGM5ZWE0NGQtYmVkZi00M2Y2LWE1ZDctMjU2ZGU3ODBlZDVmIiwiZmFtaWx5X25hbWUiOiJCcnVuZ2kiLCJnaXZlbl9uYW1lIjoiUmV2YXRoaSIsImlwYWRkciI6IjE4MC4xNTEuNTcuMzQiLCJuYW1lIjoiUmV2YXRoaSBCcnVuZ2kiLCJvaWQiOiJhNTk2MGNjNi01NTk0LTQ5NmUtOWE5Ni1mYjVlNjRlNjVmYmEiLCJvbnByZW1fc2lkIjoiUy0xLTUtMjEtNzI1MzQ1NTQzLTIxMTE2ODc2NTUtNTE1OTY3ODk5LTExNzMyMSIsInJoIjoiMS5BVmNBbzItclhWdzY2RUtTdURLWU4wUGNEY0ZESlFVZTM1eERveFJUSWNyTWxNSGJBTWhYQUEuIiwic2NwIjoiQXBpX1Blcm1pc3Npb25zIENhbGVuZGFycy5SZWFkV3JpdGUgTWFpbGJveFNldHRpbmdzLlJlYWQgUGVvcGxlLlJlYWQuQWxsIFVzZXIuUmVhZCB1c2VyX2ltcGVyc29uYXRpb24iLCJzaWQiOiIwMDEyZjNhOS03NDE4LTVjMzQtNTk2NC1kNDdjN2E1ZTE0OTYiLCJzdWIiOiJUWkZNbXl2Wm9pNDhvMVRTd3hLb2xJLWNrXzk3N3lVTmZjei1GVjk5SW84IiwidGlkIjoiNWRhYjZmYTMtM2E1Yy00MmU4LTkyYjgtMzI5ODM3NDNkYzBkIiwidW5pcXVlX25hbWUiOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXBuIjoicmJydW5naUBidWNrbWFuLmNvbSIsInV0aSI6ImJ6WExBRE5ldGtDS3Z4ZDNXVm9BQUEiLCJ2ZXIiOiIxLjAiLCJ4bXNfZnRkIjoiUnVsTDY4MXdkOFFOUEc4ZlRJRmp2WklEcTE4WVN2ZG9KTmxsUHhpdEdkVUJkWE5sWVhOMExXUnpiWE0ifQ.fFWVofpZPbI1bsx5HE_fDbG56ZufekQXLzx4tVn9TF-4tusLwgvz0KIbDR0IE8Y5DCqu3bJyxNMI4Cl3sbgNaiXcQwuhrCcIMsBhMTGWK9Hd8AVCtDaiJi6Eqy8Ax-Db6_WTOpFTQ9TLhPduaL3wa4zAnfcmXALk1HmZtPFFrHJP4OY5IHBeWkHFi47WjOtgnWF8_aaFys9OR-iAvffJzEQVZxG6qt6K0nTk25ifqKE-sjwIOPCnpUBvNWPSrdUph1mroBH2o9Tz5CfNo32TTtW-CZeQzd6uL4zqA11qy9DDnIl1RYS18DouEX4oHgVwO1GuScB-ibmElKRrGc-XRA'

# ✅ Static Alarm List
STATIC_ALARM_LIST = [
    ("AQ00001", "Mild Steel Corrosion rate above HH limit"),
    ("AQ00002", "Mild Steel Corrosion rate above High limit"),
    ("AQ00003", "Mild Steel Corrosion Sensor Error"),
    ("AQ00004", "Copper Corrosion rate above HH limit"),
    ("AQ00005", "Copper Corrosion rate above High limit"),
    ("AQ00006", "Copper Corrosion Sensor Error"),
    ("AQ00007", "Emergency Stop Activated"),
    ("AQ00008", "Conductivity above HH limit: High potential for scaling"),
    ("AQ00009", "Conductivity above High limit: Potential for scaling issues"),
    ("AQ00010", "Conductivity below Low limit"),
    ("AQ00011", "Conductivity value below LL limit"),
    ("AQ00012", "Conductivity Sensor Error"),
    ("AQ00013", "Product value above HH limit"),
    ("AQ00014", "Product value above High limit"),
    ("AQ00015", "Product concentration below Low limit: Potential for performance issues"),
    ("AQ00016", "Product concentration below LL limit: High potential for performance issues"),
    ("AQ00017", "Polymer concentration above HH limit"),
    ("AQ00018", "Polymer value above High limit"),
    ("AQ00019", "Polymer concentration below Low limit: Potential for scaling issues"),
    ("AQ00020", "Polymer concentration below LL limit: High potential for scaling issues"),
    ("AQ00021", "ORP value above HH limit: High potential for yellow metal corrosion"),
    ("AQ00022", "ORP value above High limit: potential for yellow metal corrosion"),
    ("AQ00023", "ORP value below Low limit: potential for microbio issues"),
    ("AQ00024", "ORP value below LL limit: high potential for microbio issues"),
    ("AQ00025", "ORP Sensor Error"),
    ("AQ00026", "pH value above HH limit: high potential for scaling issues"),
    ("AQ00027", "pH value above High limit: potential for scaling issues"),
    ("AQ00028", "pH value below Low limit; Potential for corrosion issues"),
    ("AQ00029", "pH value below LL limit: High potential for corrosion issues"),
    ("AQ00030", "pH Sensor Error"),
    ("AQ00031", "Relay 1 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00032", "Relay 2 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00033", "Relay 3 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00034", "Relay 6 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00036", "Relay 8 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00037", "Temperature read by corrosion sensor"),
    ("AQ00038", "Temperature read by corrosion sensor"),
    ("AQ00039", "Temperature read by corrosion sensor"),
    ("AQ00040", "Temperature read by corrosion sensor"),
    ("AQ00041", "No Data Alarm – System not communicating with Ackumen beyond configured time limit"),
    ("AQ00043", "Skid Flow HH"),
    ("AQ00044", "Flow rate through Skid above High limit"),
    ("AQ00045", "Flow rate through skid below Low limit"),
    ("AQ00046", "Insufficient sample flow to Ackumen skid"),
    ("AQ00059", "Turbidity value above HH limit"),
    ("AQ00060", "Turbidity value above High limit"),
    ("AQ00061", "Cell Fouling value above HH limit: Clean fluorometer cell"),
    ("AQ00062", "Cell Fouling value above High limit: Cleaning fluorometer cell recommended"),
    ("AQ00064", "Insufficient Sample Flow: System shut down"),
    ("AQ00065", "Fluorometer Comm Error"),
    ("AQ00066", "Sensor Board Comm Error"),
    ("AQ00067", "Relay Board Comm Error"),
    ("AQ00076", "System Interlock Activated: System shut down"),
    ("AQ00091", "Water Temperature"),
    ("AQ00092", "Water Temperature"),
    ("AQ00093", "Water Temperature"),
    ("AQ00094", "Water Temperature"),
    ("AQ00100", "Digital Counter 1 value above High limit"),
    ("AQ00101", "Digital Counter 1 value above HH limit"),
    ("AQ00102", "Digital Counter 2 value above High limit"),
    ("AQ00103", "Digital Counter 2 value above HH limit"),
    ("AQ00104", "Current value above HH Limit"),
    ("AQ00105", "Current value above High Limit"),
    ("AQ00106", "Current value above Low Limit"),
    ("AQ00107", "Current value above LL Limit"),
    ("AQ00108", "Flurometer channel1 comm error"),
    ("AQ00109", "Flurometer channel2 comm error"),
    ("AQ00132", "Relay 4 Timeout"),
    ("AQ00133", "Relay 5 Timeout"),
    ("AQ00135", "Relay 7 Timeout"),
    ("AQ00110", "Temperature read by toroidal conductivity probe"),
    ("AQ00111", "Temperature read by toroidal conductivity probe"),
    ("AQ00112", "Temperature read by toroidal conductivity probe"),
    ("AQ00113", "Temperature read by toroidal conductivity probe"),
]

# ✅ Fetch alarm configuration payload
def get_alarm_configurations(device_id: int):
    url = API_URL + ENDPOINT
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "deviceId": device_id,
        "pagination": {"page": 1, "pageSize": 500}
    }
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    data = response.json()
    return data.get("responseData", [])

# ✅ Compare UI alarms vs Controller alarms
def compare_ui_controller(latest_state, device_id):
    ui_alarms, occurance_count = get_live_alarms()
    ui_lookup = {a.get("alarmId"): a for a in ui_alarms}
    config_payload = get_alarm_configurations(device_id)
    config_lookup = {c.get("alarmId"): c for c in config_payload}

    results = []
    matches = 0
    mismatches = 0

    ui_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    controller_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    valid_states_when_enabled = ["Active", "Clear", "OnMon", "OffMon"]

    for alarm_id, alarm_name in STATIC_ALARM_LIST:
        ui_entry = ui_lookup.get(alarm_id)
        ui_state = ui_entry.get("statusName") if ui_entry else "Clear"
        occ = occurance_count.get(alarm_id, 0)

        config_entry = config_lookup.get(alarm_id)
        instance_id = config_entry["id"] if config_entry else None
        alarm_config_state = "Enabled" if config_entry and config_entry.get("status") else "Disabled" if config_entry else "Not Found"

        ctrl_state = latest_state.get(instance_id, "Not Found") if instance_id else "Not Found"

        if alarm_config_state == 'Enabled':
            config_vs_controller = 'Pass' if ctrl_state in valid_states_when_enabled else 'Fail'
        elif alarm_config_state == 'Disabled':
            config_vs_controller = 'Pass' if ctrl_state == 'Not Found' else 'Fail'
        elif alarm_config_state == 'Not Found':
            config_vs_controller = 'Pass' if ctrl_state == 'Not Found' else 'Fail'
        else:
            config_vs_controller = 'Fail'

        if ui_state == ctrl_state:
            pass_fail = 'Pass'
        elif ui_state == 'Clear' and ctrl_state in ['Not Found', 'OnMon']:
            pass_fail = 'Pass'
        elif ui_state == 'Active' and ctrl_state == 'OffMon':
            pass_fail = 'Pass'
        else:
            pass_fail = 'Fail'

        if pass_fail == "Pass":
            matches += 1
        else:
            mismatches += 1

        results.append({
            "Alarm ID": alarm_id,
            "Alarm Name": alarm_name,
            "UI State": ui_state,
            "Controller State": ctrl_state,
            "Controller state vs UI status": pass_fail,
            "UI Timestamp": ui_timestamp,
            "Controller Timestamp": controller_timestamp,
            "Occurences": occ,
            "Alarm configuration state": alarm_config_state,
            "Config vs Controller": config_vs_controller
        })

 

    # ✅ Print table
    print("\n===== Alarm Comparison Table =====")
    print(f"{'Alarm ID':<10} | {'Alarm Name':<60} | {'UI State':<10} | {'Controller State':<15} | {'Controller state vs UI status':<6}")
    print("-" * 120)

    for r in results:
        print(f"{r['Alarm ID']:<10} | {r['Alarm Name']:<60} | {r['UI State']:<10} | {r['Controller State']:<15} | {r['Controller state vs UI status']:<6}")

    print("==================================")
    print(f"Total matches: {matches}")
    print(f"Total mismatches: {mismatches}")
    print("==================================\n")

    # ✅ Save CSV
    filename = f"alarm_comparison_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"CSV saved as {filename}")


# ✅ MAIN
if __name__ == "__main__":

    # ✅ Get correct controller snapshot from controller_status.py
    latest_state = get_controller_status()

    # ✅ Compare and generate report
    compare_ui_controller(latest_state, device_id=4165)
