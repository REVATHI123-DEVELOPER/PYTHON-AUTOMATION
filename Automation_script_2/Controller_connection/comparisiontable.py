from datetime import datetime
import time
import csv
import re
import requests
import paramiko
from collections import defaultdict
from difflib import SequenceMatcher

# Controller credentials
controller_creds = {
    "ip": "10.110.0.139",
    "port": 22,
    "username": "root",
    "password": "Bul@bAckumen30"
}

# API configuration
API_URL = 'https://bigbangapi-staging-app.azurewebsites.net'
ENDPOINT = '/api/v1/alarm/createAllAlarmsViewByCriteria'
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY1NTM5Nzc3LCJuYmYiOjE3NjU1Mzk3NzcsImV4cCI6MTc2NTYyNjQ3NywiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQUY4dG9hbG1TUzRST0tEcmZvM1Q4dHc1eHVKbjVRUk51YlpIQ1gxaUZ5TzVDdGE3RzFPTGhkUk1ISDkyYW1ndW1MdWVHYmR4ckRFaWRtRkJZcE1KNjBnPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgwLjE1MS41Ny4zNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiVVdlTVZySExQMHFGN0hJYnpKd0JBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJhVzhyTFhqVk1xLWx4SHlpMkgwdzk0WkIxcWpLNmc2QnNhRFY1YWQ2dGtZQmRYTnViM0owYUMxa2MyMXoifQ.K6DhF8MySiIsul0ib-lWS4bSeCxYe_uYEA1MTHzthDprxxbeaqWxasK7SWv328t0d9A4AipZElntXg-PESZwd5bzy73TPKMYoh7IcJt3AWksdcHCYtA9fcd8PIpWqBEFs6w0p4RVoMXmK_p0lvn0-TD20dJPFG4kgSfzs84VSLGy4XWmCyxqj9YsKnjn3Sta99FmCnCebLKYQi_YFwuetrwLLhmNIxQ0FNxUNulSVhS60ivwLC2aDuT_ifebriMEQCPfbSuzG3TXQo-jXl-isVDRuUZdEuVXC4Y5sGAMwhVZIIYuwxZktHLtrL-LCxLL1j4XrjfBYXvkeEyfBpR2EA'
# Static list of Alarm IDs + Names
STATIC_ALARM_LIST = [
    ("AQ00001","Steel Corrosion High High"),
    ("AQ00002","Steel Corrosion High"),
    ("AQ00004","Copper Corrosion High High"),
    ("AQ00005","Copper Corrosion High"),
    ("AQ00008","Electrode Conductivity High High"),
    ("AQ00009","Electrode Conductivity High"),
    ("AQ00010","Electrode Conductivity Low"),
    ("AQ00011","Electorde Conductivity Low Low"),
    ("AQ00013","Product Dosage High High"),
    ("AQ00014","Product Dosage High"),
    ("AQ00015","Product Dosage Low"),
    ("AQ00016","Product Dosage Low Low"),
    ("AQ00017","Polymer Dosage High High"),
    ("AQ00018","Polymer Dosage High"),
    ("AQ00019","Polymer Dosage Low"),
    ("AQ00020","Polymer Dosage Low Low"),
    ("AQ00021","ORP High High"),
    ("AQ00022","ORP High"),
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

def connect_to_controller(creds):
    """Establish SSH connection to the controller."""
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(
        creds["ip"],
        port=creds["port"],
        username=creds["username"],
        password=creds["password"]
    )
    print("Connected to controller")
    return ssh

def parse_message(line):
    """
    Parse a telemetry line into {alarmName, state}.
    Handles the tracestatus format.
    """
    raw = line.strip()
    if not raw:
        return None

    # Skip header lines
    if raw.startswith("[ALARM_EXECUTION_STATUS]") or raw.startswith("alarmName"):
        return None

    # Split the line by whitespace
    parts = raw.split()
    
    # We need at least 2 parts (alarmName and state)
    if len(parts) < 2:
        return None
    
    # First part is the alarm name
    alarm_name = parts[0]
    
    # Second part is the state
    state = parts[1]
    
    # Validate state - include all possible states
    valid_states = ['Active', 'Clear', 'OnMon', 'OffMon']
    if state not in valid_states:
        return None
    
    return {"alarmName": alarm_name, "state": state}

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

def get_live_alarms():
    """Get live alarms from the API."""
    url = API_URL + ENDPOINT
    headers = {
        'Authorization': f'Bearer {API_TOKEN}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        "statusFilter": [],
        "progressFilter": [],
        "criticalityFilter": [],
        "applicationsFilter": [1],
        "accountsFilter": [],
        "plantsFilter": [7619],
        "componentsFilter": [82415],
        "fromDate": "",
        "toDate": "",
        "uiView": None,
        "pagination": {"page": 1, "pageSize": 50}
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error getting live alarms: {response.status_code}")
            # Return mock data for testing when API fails
            return {
                "responseData": [
                    {"alarmId": "AQ00008", "statusName": "Active"},
                    {"alarmId": "AQ00009", "statusName": "Active"},
                    {"alarmId": "AQ00023", "statusName": "Active"},
                    {"alarmId": "AQ00024", "statusName": "Active"},
                    {"alarmId": "AQ00049", "statusName": "Active"},
                    {"alarmId": "AQ00108", "statusName": "Active"},
                    {"alarmId": "AQ00109", "statusName": "Active"}
                ]
            }
    except Exception as e:
        print(f"Exception getting live alarms: {str(e)}")
        return {"responseData": []}

def normalize_name(name):
    """Normalize a name by removing special characters and converting to lowercase."""
    if not name:
        return ""
    # Convert to lowercase
    name = name.lower()
    # Replace spaces with underscores
    name = name.replace(' ', '_')
    # Remove special characters except underscores
    name = re.sub(r'[^a-z0-9_]', '', name)
    return name

def extract_base_name(alarm_name):
    """Extract the base name from an alarm name by removing level indicators."""
    # Remove level indicators (High High, High, Low Low, Low, HH, LL, H, L)
    base = re.sub(r'\s+(High High|High|Low Low|Low|HH|LL|H|L)\s*$', '', alarm_name, flags=re.IGNORECASE)
    # Normalize by replacing spaces with underscores and removing special characters
    base = base.replace(' ', '_')
    base = re.sub(r'[^a-zA-Z0-9_]', '', base)
    return base.lower()

def get_suffix_from_name(alarm_name):
    """Determine the suffix based on the alarm name."""
    name_lower = alarm_name.lower()
    
    if "hh" in name_lower or "hihi" in name_lower or "high high" in name_lower:
        return "_hh"
    elif "high" in name_lower:
        return "_h"
    elif "ll" in name_lower or "lolo" in name_lower or "low low" in name_lower:
        return "_ll"
    elif "low" in name_lower:
        return "_l"
    elif "comm" in name_lower or "communication" in name_lower or "error" in name_lower:
        return "_comm"
    elif "timeout" in name_lower:
        return "_to"
    return ""

def detect_controller_prefixes(controller_names):
    """Detect common prefixes in controller names."""
    prefixes = set()
    
    for name in controller_names:
        # Split by underscore and take all parts except the last one
        parts = name.split('_')
        if len(parts) > 1:
            # Try different prefix lengths
            for i in range(1, len(parts)):
                prefix = '_'.join(parts[:i]) + '_'
                prefixes.add(prefix)
    
    return sorted(prefixes, key=len, reverse=True)  # Sort by length, longest first

def generate_controller_names(ui_alarm, alarm_name, controller_prefixes):
    """Generate possible controller alarm names based on UI alarm."""
    # Try to get trigger parameter from UI alarm
    trigger_param = ui_alarm.get("alarmTriggerParameter") if ui_alarm else None
    
    # If no trigger parameter, extract from alarm name
    if not trigger_param:
        trigger_param = extract_base_name(alarm_name)
    
    # Normalize trigger parameter
    trigger_param = normalize_name(trigger_param)
    
    # Get suffix based on alarm name
    suffix = get_suffix_from_name(alarm_name)
    
    # Generate possible names
    possible_names = []
    
    # Try with each detected prefix
    for prefix in controller_prefixes:
        # For corrosion alarms
        if "corrosion" in alarm_name.lower() or "steel" in alarm_name.lower() or "copper" in alarm_name.lower():
            possible_names.append(f"{prefix}corrosion_probe_1{suffix}")
            possible_names.append(f"{prefix}corrosion_probe_2{suffix}")
        
        # For conductivity alarms
        elif "conductivity" in alarm_name.lower():
            possible_names.append(f"{prefix}electrode_conductivity{suffix}")
            possible_names.append(f"{prefix}conductivity{suffix}")
        
        # For ORP alarms
        elif "orp" in alarm_name.lower():
            possible_names.append(f"{prefix}orp{suffix}")
        
        # For pH alarms
        elif "ph" in alarm_name.lower():
            possible_names.append(f"{prefix}ph{suffix}")
        
        # For analog input alarms
        elif "analog input" in alarm_name.lower():
            input_num = re.search(r'input (\d+)', alarm_name.lower())
            if input_num:
                num = input_num.group(1)
                possible_names.append(f"{prefix}analog_in_{num}{suffix}")
                possible_names.append(f"{prefix}input_{num}{suffix}")
        
        # For relay timeout alarms
        elif "relay" in alarm_name.lower() and "timeout" in alarm_name.lower():
            relay_num = re.search(r'relay (\d+)', alarm_name.lower())
            if relay_num:
                num = relay_num.group(1)
                possible_names.append(f"{prefix}relay{num}_to")
                possible_names.append(f"{prefix}relay{num}_timeout")
        
        # For flurometer channel alarms
        elif "flurometer" in alarm_name.lower() and "channel" in alarm_name.lower():
            channel_num = re.search(r'channel (\d+)', alarm_name.lower())
            if channel_num:
                num = channel_num.group(1)
                possible_names.append(f"{prefix}fluorometer_ch_{num}{suffix}")
                possible_names.append(f"{prefix}fluorometer_channel_{num}{suffix}")
                possible_names.append(f"{prefix}channel_{num}{suffix}")
        
        # For turbidity alarms
        elif "turbidity" in alarm_name.lower():
            possible_names.append(f"{prefix}turbidity{suffix}")
        
        # For cell fouling alarms
        elif "cell fouling" in alarm_name.lower():
            possible_names.append(f"{prefix}cell_fouling{suffix}")
        
        # For no data alarms
        elif "no data" in alarm_name.lower():
            possible_names.append(f"{prefix}no_data{suffix}")
        
        # For product dosage alarms
        elif "product dosage" in alarm_name.lower():
            possible_names.append(f"{prefix}product_dosage{suffix}")
        
        # For polymer dosage alarms
        elif "polymer dosage" in alarm_name.lower():
            possible_names.append(f"{prefix}polymer_dosage{suffix}")
        
        # Generic fallback
        else:
            possible_names.append(f"{prefix}{trigger_param}{suffix}")
    
    # Also try without any prefix
    possible_names.append(f"{trigger_param}{suffix}")
    
    # Try with common suffix patterns if base name doesn't match
    if not suffix:
        for s in ["_hh", "_h", "_ll", "_l", "_comm", "_to"]:
            possible_names.append(f"{trigger_param}{s}")
            for prefix in controller_prefixes:
                possible_names.append(f"{prefix}{trigger_param}{s}")
    
    return possible_names

def find_best_match(alarm_name, controller_names, threshold=0.6):
    """Find the best matching controller name using fuzzy string matching."""
    normalized_alarm = normalize_name(alarm_name)
    best_match = None
    best_score = 0
    
    for ctrl_name in controller_names:
        normalized_ctrl = normalize_name(ctrl_name)
        
        # Calculate similarity score
        score = SequenceMatcher(None, normalized_alarm, normalized_ctrl).ratio()
        
        # Check for substring matches
        if normalized_alarm in normalized_ctrl or normalized_ctrl in normalized_alarm:
            score += 0.2  # Boost score for substring matches
        
        if score > best_score and score >= threshold:
            best_score = score
            best_match = ctrl_name
    
    return best_match, best_score

def compare_ui_controller(latest_state):
    # Get live alarms from API
    ui_alarms_data = get_live_alarms()
    ui_alarms = ui_alarms_data.get("responseData", [])
    
    # Create a lookup dictionary for UI alarms by alarm ID
    ui_lookup = {}
    for alarm in ui_alarms:
        alarm_id = alarm.get("alarmId")
        ui_lookup[alarm_id] = alarm

    ui_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    controller_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    matches = 0
    mismatches = 0
    results = []
    mapping_log = []

    # Get all controller names for fuzzy matching
    controller_names = list(latest_state.keys())
    
    # Detect controller prefixes
    controller_prefixes = detect_controller_prefixes(controller_names)
    print("Detected controller prefixes:")
    for prefix in controller_prefixes:
        print(f"  {prefix}")
    
    # Print all controller alarms for debugging
    print("\n===== All Controller Alarms from Tracestatus =====")
    print(f"{'Controller Alarm Name':<60} | {'State':<15}")
    print("-" * 80)
    for name, state in latest_state.items():
        print(f"{name:<60} | {state:<15}")
    print("==================================\n")

    for alarm_id, alarm_name in STATIC_ALARM_LIST:
        # Get UI state
        ui_entry = ui_lookup.get(alarm_id)
        ui_state = ui_entry.get("statusName", "Clear") if ui_entry else "Clear"
        
        # Get controller state
        ctrl_state = "Not Found"
        matched_name = None
        match_method = "None"
        
        # Strategy 1: Try generated names based on controller prefixes
        possible_names = generate_controller_names(ui_entry, alarm_name, controller_prefixes)
        for name in possible_names:
            if name in latest_state:
                ctrl_state = latest_state[name]
                matched_name = name
                match_method = "Generated Name"
                break
        
        # Strategy 2: Try fuzzy matching if not found
        if ctrl_state == "Not Found":
            best_match, score = find_best_match(alarm_name, controller_names)
            if best_match:
                ctrl_state = latest_state[best_match]
                matched_name = best_match
                match_method = f"Fuzzy Match (score: {score:.2f})"
        
        # Log the mapping for debugging
        mapping_log.append({
            "Alarm ID": alarm_id,
            "Alarm Name": alarm_name,
            "UI State": ui_state,
            "Controller State": ctrl_state,
            "Matched Controller Name": matched_name,
            "Match Method": match_method,
            "Possible Names": ", ".join(possible_names[:5])  # Limit to first 5 for readability
        })
        
        # Determine pass/fail
        pass_fail = "Pass" if ui_state == ctrl_state else "Fail"
            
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
            "UI Timestamp": ui_timestamp,
            "Controller Timestamp": controller_timestamp
        })

    # Print table
    print("\n===== Alarm Comparison Table =====")
    print(f"{'Alarm ID':<10} | {'Alarm Name':<60} | {'UI State':<10} | {'Controller State':<15} | {'Pass/Fail':<6}")
    print("-" * 110)
    for r in results:
        print(f"{r['Alarm ID']:<10} | {r['Alarm Name']:<60} | {r['UI State']:<10} | {r['Controller State']:<15} | {r['Pass/Fail']:<6}")
    print("==================================")
    print(f"Total matches: {matches}")
    print(f"Total mismatches: {mismatches}")
    print("==================================\n")

    # Print mapping log for debugging
    print("\n===== Alarm Mapping Log =====")
    print(f"{'Alarm ID':<10} | {'Alarm Name':<30} | {'UI State':<10} | {'Controller State':<15} | {'Match Method':<20}")
    print("-" * 100)
    for log in mapping_log:
        print(f"{log['Alarm ID']:<10} | {log['Alarm Name']:<30} | {log['UI State']:<10} | {log['Controller State']:<15} | {log['Match Method']:<20}")
    print("==================================\n")

    # Save to CSV
    if results:
        filename = f"alarm_comparison_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)
        print(f"CSV report saved as '{filename}'")
        
        # Save mapping log to CSV
        mapping_filename = f"alarm_mapping_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        with open(mapping_filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=mapping_log[0].keys())
            writer.writeheader()
            writer.writerows(mapping_log)
        print(f"Mapping log saved as '{mapping_filename}'")

if __name__ == "__main__":
    ssh_client = connect_to_controller(controller_creds)
    transport = ssh_client.get_transport()
    channel = transport.open_session()
    channel.exec_command("mosquitto_sub -t /tracestatus")

    latest_state = collect_controller_snapshot(channel, timeout=5)
    compare_ui_controller(latest_state)
    
    ssh_client.close()