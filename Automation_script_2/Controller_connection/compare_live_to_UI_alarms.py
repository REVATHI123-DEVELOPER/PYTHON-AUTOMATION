from datetime import datetime
import time
from active_clear_count import connect_to_controller, parse_message
from get_live_alarms import get_live_alarms

# Manual mappings for known alarms
# the names between the controller output names and then the tag names in the ui screen is 
# differnt so to map this according with the controllelr and ui script i am using this
NAME_MAP = {
    # tag in ui screen: tag in the controller
    "Copper Corrosion rate above HH limit": "envision_sensor_board_corrosion_probe_2_hh",
    "Copper Corrosion rate above High limit": "envision_sensor_board_corrosion_probe_2_h",
    "Copper Corrosion rate below Low limit": "envision_sensor_board_corrosion_probe_2_l",
    "Copper Corrosion rate below LL limit": "envision_sensor_board_corrosion_probe_2_ll",
    "Flurometer channel2 comm error": "envision_fluorometer_fluorometer_ch_2_comm",
    "Flurometer channel1 comm error": "envision_fluorometer_fluorometer_ch_1_comm",
    "Fluorometer Comm Error": "envision_fluorometer_comm"
}

# alarm triggername
# 
def auto_map(ui_alarm):
    """
    Automatically map UI alarm to controller key using suffix rules.
    Returns None if alarmTriggerParameter is missing.
    """
    base = ui_alarm.get("alarmTriggerParameter")
    # print(base)
    # there are high chances the alarm name in the payload is in capital letter okay
    # this needs to get converted intolower for more comparin accessibility
    name = ui_alarm.get("alarmName", "").lower()
    # print(name)

    if not base:
        return None


    #adding suffixes  here such that the naming convention between the alarm names and then alarm triger paramter should not cause any problem
    # and mapping this to the hh, ll,l nad ll alarms with controller output
    if "hh" in name or "hihi" in name:
        # or is an excptional case such that i will says that hh would be te the limit of an paramter
        # if i see the paramter with an hh then i am attach with the paramter
        # this is controller mapping with the parater-> alarmtrigger paramter+if hh is present in the payload
        # of alarm name then it will, combines the alarm trigger paramter+ hh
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

# same thig for each an evey alarm name there is limit is occipied for this is ll,hh,l,h this would cause
# an one paramter with the differnt hh, ll will bether by using the telemetery tag name i am combining in the output
# this alarms i am triggering with 5 seconds
# steps:
# Initialize dictionary
# Start timer
# Loop until timeout expires
# Check if channel has data
# Receive and decode raw data
# Split into lines
# Parse each line
# Parse each line
def collect_controller_snapshot(channel, timeout=5):
    """Collect controller alarms for a few seconds."""
    latest_state = {}
    # key:val -> which stores the state and then stores the alarms and then states
    start = time.time()

    while time.time() - start < timeout:
        # based on the time the data will take 
        if channel.recv_ready():
            # channel.recv_ready()-> this function will say if the connection of ss terminal is sensing the data or not
            # if it is sending -> 4096 bytses aresensing
            # but this are in raw so get that raw data in an decoding way i will use decode()
            # that would be casue an strip()
            output = channel.recv(4096).decode().strip()
            for line in output.splitlines():
                alarm = parse_message(line)
                if alarm:
                    latest_state[alarm["alarmName"]] = alarm["state"]
        else:
            time.sleep(0.5)  # wait briefly for data

    return latest_state

def compare_ui_controller(latest_state):
    ui_alarms = get_live_alarms() or {"responseData": []}
    ui_active_count = 0
    # ui alamrms is a dictuonary
    # by using the the get method i can access all the payload response data 
    # suppose -> ui_alarms.get (esponsedata-> that will have many data-> key and value pairs)
    # get-> by passing the key i can get the value-> key name is required to access the data 
    # values method in dictionary will returns  the alues in the dictionary - with tuple in na list inside
    for alarm in ui_alarms.get('responseData', []):
        if alarm.get("statusName") == 'Active':
            ui_active_count += 1
            
            
    controller_active_count = 0
    # latest_state-> dictionary-> paramter: value
    for status in latest_state.values():
        if status == 'Active':
            controller_active_count += 1
        
        
        
    # ui_active_count = sum(1 for a in ui_alarms.get("responseData", []) if a.get("statusName") == "Active")
    # controller_active_count = sum(1 for s in latest_state.values() if s == "Active")

    print("\n===== UI vs Controller Comparison =====")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"UI Active Alarms: {ui_active_count}")
    print(f"Controller Active Alarms: {controller_active_count}")

    matches = 0
    mismatches = 0

    for a in ui_alarms.get("responseData", []):
        ui_name = a.get("alarmName", "")
        ui_state = a.get("statusName", "Unknown")

        # First try manual NAME_MAP, else auto_map
        ctrl_name = NAME_MAP.get(ui_name)
        if not ctrl_name:
            # first we will chec with manual mapping
            # if the manual mapping not wors then we will g o for controller auto mappingwhich wi
            # which will get with mapping he key and valey s
            ctrl_name = auto_map(a)

        ctrl_state = latest_state.get(ctrl_name, "Not Found") if ctrl_name else "Not Found"

        is_match = (ui_state == ctrl_state)
        if is_match:
            matches += 1
        else:
            mismatches += 1

        print(f"- {ui_name} | UI={ui_state} | Controller={ctrl_state} | Match={is_match}")

    print(f"Total matches: {matches}")
    print(f"Total mismatches: {mismatches}")
    print("=======================================\n")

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

