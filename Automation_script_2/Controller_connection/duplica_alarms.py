from datetime import datetime
import time
import csv
from collections import Counter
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

# Static list of Alarm IDs + Names
STATIC_ALARM_LIST = [
    ("AQ00001","Steel Corrosion High High"),
    ("AQ00004","Copper Corrosion High High"),
    ("AQ00005","Copper Corrosion High"),
    ("AQ00008","Electrode Conductivity High High"),
    ("AQ00009","Electrode Conductivity High"),
    ("AQ00010","Electrode Conductivity Low"),
    ("AQ00011","Conductivity value below LL limit"),
    ("AQ00013","Product Dosage High High"),
    ("AQ00014","Product Dosage High"),
    ("AQ00015","Product Dosage Low"),
    ("AQ00016","Product Dosage Low Low"),
    ("AQ00017","Polymer Dosage High High"),
    ("AQ00018","Polymer Dosage High"),
    ("AQ00019","Polymer Dosage Low"),
    ("AQ00020","Polymer Dosage Low Low"),
    ("AQ00021","ORP value above HH limit: High potential for yellow metal corrosion"),
    ("AQ00022","ORP value above High limit: potential for yellow metal corrosion"),
    ("AQ00023","ORP Low"),
    ("AQ00024","ORP Low Low"),
    ("AQ00026","pH High High"),
    ("AQ00027","pH High"),
    ("AQ00028","pH Low"),
    ("AQ00029","pH Low Low"),
    ("AQ00031","Relay 1 Timeout"),
    ("AQ00032","Relay 2 Timeout"),
    ("AQ00033","Relay 3 Timeout"),
    ("AQ00034","Relay 6 Timeout"),
    ("AQ00035","Relay 8 Timeout"),
    ("AQ00040","No data alarm"),
    ("AQ00041","No data alarm"),
    ("AQ00043","Analog Input 1 - Flow meter High High"),
    ("AQ00044","Analog Input 1 - Flow meter High"),
    ("AQ00045","Analog Input 1 - Flow meter Low"),
    ("AQ00046","Analog Input 1 - Flow meter Low Low"),
    ("AQ00047","Analog Input 2 - High High"),
    ("AQ00048","Analog Input 2 - High"),
    ("AQ00049","Analog Input 2 - Low"),
    ("AQ00050","Analog Input 2 - Low Low"),
    ("AQ00051","Analog Input 3 - High High"),
    ("AQ00052","Analog Input 3 - High"),
    ("AQ00053","Analog Input 3 - Low"),
    ("AQ00054","Analog Input 3 - Low Low"),
    ("AQ00055","Analog Input 4 - High High"),
    ("AQ00056","Analog Input 4 - High"),
    ("AQ00057","Analog Input 4 - Low"),
    ("AQ00058","Analog Input 4 - Low Low"),
    ("AQ00059","Turbidity High High"),
    ("AQ00060","Turbidity High"),
    ("AQ00061","Cell Fouling High High"),
    ("AQ00062","Cell Fouling High"),
    ("AQ00108","Flurometer channel1 comm error"),
    ("AQ00109","Flurometer channel2 comm error")
]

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
    ui_lookup = {}

    for a in ui_alarms.get('responseData', []):
        alarm_id = a.get("alarmId")
        ui_lookup[alarm_id] = a

    # Count occurrences of alarm IDs in payload
    # alarm_ids = [a.get("alarmId") for a in ui_alarms.get("responseData", []) if a]
    # alarm_counts = Counter(alarm_ids)
    
    # first to get the duplicate alarm ids i have to check each and evry alarm id in the payload
    # lets take an list 
    alarm_ids = []
    for a in ui_alarms.get('responseData', []):
        if a is not None:
            alarm_id =  a.get("alarmId")
            alarm_ids.append(alarm_id)
            
            
    alarm_counts = {}
    # in alarmids list i have taken all the response dtata alarms
    for alarm_id in alarm_ids:
        if alarm_id in alarm_counts:
            alarm_counts[alarm_id] += 1
        else:
            alarm_counts[alarm_id] = 1
            
# we can rint and check  how many times the alrms are present
    for alarm_id in alarm_counts:
        count = alarm_counts[alarm_id]
        print(f"Alarm ID {alarm_id} appears {count} times")
        
        
        
        
        
        
        
        
    ui_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    controller_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    matches = 0
    mismatches = 0
    results = []

    for alarm_id, alarm_name in STATIC_ALARM_LIST:
        ui_entry = ui_lookup.get(alarm_id)

        if ui_entry is not None and "statusName" in ui_entry:
            ui_state = ui_entry["statusName"]
        else:
            ui_state = "Clear"

        ctrl_name = NAME_MAP.get(alarm_name)
        if not ctrl_name:
            if ui_entry is not None:
                ctrl_name = auto_map(ui_entry)
            else:
                temp_alarm = {"alarmName": alarm_name, "alarmTriggerParameter": alarm_name}
                ctrl_name = auto_map(temp_alarm)

        if ctrl_name:
            ctrl_state = latest_state.get(ctrl_name, "Not Found")
        else:
            ctrl_state = "Not Found"

        # Normal Pass/Fail
        pass_fail = "Pass" if ui_state == ctrl_state else "Fail"

        # Duplicate check
        # in alarm_counts we are incementing the count of an alarm
        # if it find then i am incrementing to 0
        
        occurrences = alarm_counts.get(alarm_id, 0)
        # alarm_counts -> with an alarm_id and then the 0
        # if i have to count the no of alarms and then i have to give zero if that alarm id dont found in the paylaod
        # 
        if occurrences > 1:
            pass_fail = "Fail"

        if pass_fail == "Pass":
            matches += 1
        else:
            mismatches += 1

        results.append({
            "Alarm ID": alarm_id,
            "Alarm Name": alarm_name,
            "UI State": ui_state,
            "Controller State": ctrl_state,
            "Pass/Fail": pass_fail,
            # here occurances column has been added
            "Occurrences": occurrences, 
            "UI Timestamp": ui_timestamp,
            "Controller Timestamp": controller_timestamp
        })

    # Print table
    print("\n===== Alarm Comparison Table =====")
    print(f"{'Alarm ID':<10} | {'Alarm Name':<60} | {'UI State':<10} | {'Controller State':<15} | {'Pass/Fail':<6} | {'Occurrences':<11}")
    print("-" * 125)
    for r in results:
        print(f"{r['Alarm ID']:<10} | {r['Alarm Name']:<60} | {r['UI State']:<10} | {r['Controller State']:<15} | {r['Pass/Fail']:<6} | {r['Occurrences']:<11}")
    print("==================================")
    print(f"Total matches: {matches}")
    print(f"Total mismatches: {mismatches}")
    print("==================================\n")

    # Save to CSV
    if results:
        filename = f"alarm_comparison_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)
        print(f"CSV report saved as '{filename}'")

if __name__ == "__main__":
    ssh_client = connect_to_controller({
        "ip": "10.110.0.139",
        "port": 22,
        "username": "root",
        "password": "Bul@bAckumen30"
    })

    transport = ssh_client.get_transport()
    channel = transport.open_session()
    channel.exec_command("mosquitto_sub -t /tracestatus")

    latest_state = collect_controller_snapshot(channel, timeout=5)
    compare_ui_controller(latest_state)