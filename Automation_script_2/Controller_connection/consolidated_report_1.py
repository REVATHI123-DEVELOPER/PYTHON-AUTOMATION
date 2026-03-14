from datetime import datetime
import time
import csv
from active_clear_count import connect_to_controller, parse_message
from get_live_alarms import get_live_alarms

# Manual mappings for known alarms
NAME_MAP = {
    "Copper Corrosion rate above HH limit": "envision_sensor_board_corrosion_probe_2_hh",
    "Copper Corrosion rate above High limit": "envision_sensor_board_corrosion_probe_2_h",
    "Copper Corrosion rate below Low limit": "envision_sensor_board_corrosion_probe_2_l",
    "Copper Corrosion rate below LL limit": "envision_sensor_board_corrosion_probe_2_ll",
    "Flurometer channel2 comm error": "envision_fluorometer_fluorometer_ch_2_comm",
    "Flurometer channel1 comm error": "envision_fluorometer_fluorometer_ch_1_comm",
    "Fluorometer Comm Error": "envision_fluorometer_comm"
}

def auto_map(ui_alarm):
    """Automatically map UI alarm to controller key using suffix rules."""
    base = ui_alarm.get("alarmTriggerParameter")
    name = ui_alarm.get("alarmName", "").lower()

    if not base:
        return None

    if "hh" in name or "hihi" in name:
        return base + "_hh"
    elif "high" in name:
        return base + "_h"
    elif "ll" in name or "lolo" in name:
        return base + "_ll"
    elif "low" in name:
        return base + "_l"
    elif "comm" in name:
        return base + "_comm"
    return base

def collect_controller_snapshot(channel, timeout=5):
    """Collect controller alarms for a few seconds."""
    latest_state = {}
    start = time.time()

    while time.time() - start < timeout:
        if channel.recv_ready():
            output = channel.recv(4096).decode().strip()
            for line in output.splitlines():
                alarm = parse_message(line)
                if alarm:
                    latest_state[alarm["alarmName"]] = alarm["state"]
        else:
            time.sleep(0.5)

    return latest_state

def compare_ui_controller(latest_state):
    ui_alarms = get_live_alarms() or {"responseData": []}
    ui_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    controller_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    # Count active alarms
    ui_active_count = sum(1 for a in ui_alarms.get("responseData", []) if a.get("statusName") == "Active")
    controller_active_count = sum(1 for s in latest_state.values() if s == "Active")

    # Print summary section
    print("\n===== UI vs Controller Comparison =====")
    print(f"Timestamp: {ui_timestamp}")
    print(f"UI Active Alarms: {ui_active_count}")
    print(f"Controller Active Alarms: {controller_active_count}")

    matches = 0
    mismatches = 0
    results = []

    for a in ui_alarms.get("responseData", []):
        ui_id = a.get("alarmId", "")
        ui_name = a.get("alarmName", "")
        ui_state = a.get("statusName", "Unknown")

        # Manual or auto mapping
        ctrl_name = NAME_MAP.get(ui_name)
        if not ctrl_name:
            ctrl_name = auto_map(a)

        # Controller state: Not Found if missing
        ctrl_state = latest_state.get(ctrl_name, "Not Found") if ctrl_name else "Not Found"

        # UI state: Clear if not found in payload
        if not ui_state:
            ui_state = "Clear"

        pass_fail = "Pass" if ui_state == ctrl_state else "Fail"
        if pass_fail == "Pass":
            matches += 1
        else:
            mismatches += 1

        results.append({
            "Alarm ID": ui_id,
            "Alarm Name": ui_name,
            "UI State": ui_state,
            "Controller State": ctrl_state,
            "Pass/Fail": pass_fail,
            "UI Timestamp": ui_timestamp,
            "Controller Timestamp": controller_timestamp
        })

    # Print table
    print("\n===== Alarm Comparison Table =====")
    print(f"{'Alarm ID':<10} | {'Alarm Name':<40} | {'UI State':<10} | {'Controller State':<15} | {'Pass/Fail':<6}")
    print("-" * 95)
    for r in results:
        print(f"{r['Alarm ID']:<10} | {r['Alarm Name']:<40} | {r['UI State']:<10} | {r['Controller State']:<15} | {r['Pass/Fail']:<6}")
    print("==================================")
    print(f"Total matches: {matches}")
    print(f"Total mismatches: {mismatches}")
    print("==================================\n")

    # Save to CSV
    if results:
        with open("alarm_comparison_report.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)

        print("CSV report saved as 'alarm_comparison_report.csv'")

if __name__ == "__main__":
    # Connect to controller
    ssh_client = connect_to_controller({
        "ip": "10.110.0.139",
        "port": 22,
        "username": "root",
        "password": "Bul@bAckumen30"
    })

    transport = ssh_client.get_transport()
    channel = transport.open_session()
    channel.exec_command("mosquitto_sub -t /tracestatus")

    # Collect telemetry for 5 seconds
    latest_state = collect_controller_snapshot(channel, timeout=5)

    # Compare with UI
    compare_ui_controller(latest_state)
