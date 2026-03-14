from datetime import datetime
import time
import csv
from active_clear_count import connect_to_controller, parse_message
from get_live_alarms import get_live_alarms

# Manual mappings for known alarms
# this can be done like an manual mappings with an probe in the ui and the probe in the command prompt side
NAME_MAP = {
    # "input_paramter in ui":"ctrl_gving_value"
    "Copper Corrosion rate above HH limit": "envision_sensor_board_corrosion_probe_2_hh",
    "Copper Corrosion rate above High limit": "envision_sensor_board_corrosion_probe_2_h",
    "Copper Corrosion rate below Low limit": "envision_sensor_board_corrosion_probe_2_l",
    "Copper Corrosion rate below LL limit": "envision_sensor_board_corrosion_probe_2_ll",
    "Flurometer channel2 comm error": "envision_fluorometer_fluorometer_ch_2_comm",
    "Flurometer channel1 comm error": "envision_fluorometer_fluorometer_ch_1_comm",
    "Fluorometer Comm Error": "envision_fluorometer_comm"
}

# Static list of Alarm IDs + Names
# This is the static alarm list -> which have an alarm id's and the alarm names 
# this needs to be check in an very sequential mode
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

# this is the automapping there is an disrepency the in thae name that is being potratyed in thealarm trigger name nd then the alarm trigger paramter in the 
# controller side to ake it correctly format
#  we need to do the triggerparamter + command prompt name with HH, LL, L and H okay we have to trigger this paramters
def auto_map(ui_alarm):
    """Automatically map UI alarm to controller key using suffix rules."""
    # ui_alarm is something we are getting from the payloa of live larms
    # there we are getting the data of alarm trgger paramter and then the alarm name
    base = ui_alarm.get("alarmTriggerParameter")
    name = ui_alarm.get("alarmName", "").lower()


# if there is no base url we will return none
    if not base:
        return None

# isame code will follows ib the compare_live_to_ui alamrs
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
    # i am just taking out lal the alrms in the alamrs page which includes the alarm ids as well
    ui_alarms = get_live_alarms() or {"responseData": []}
    ui_lookup = {}
    
    
    # here i am taking out an loop to loop through each and every alarm id in an reponsedata
    # then i am extracting the alarm id
    # and storing all the alarm ids in an ui_lookup
    for a in ui_alarms.get('responseData', []):
        alarm_id = a.get("alarmId")
        ui_lookup[alarm_id] = a
    # ui_lookup = {a.get("alarmId"): a for a in ui_alarms.get("responseData", [])}

    ui_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    controller_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    # print(ui_lookup)

    matches = 0
    mismatches = 0
    results = []


# I have declared an static list, i ma looping thoigh each every alarmid, and then the alarm name in static alarm list
    for alarm_id, alarm_name in STATIC_ALARM_LIST:
        # print(alarm_id)
        # print(alarm_name)
        # # I am searching for the alarm in the  the payload that i have taken and stor ethe alarms in ui_entry
        # ui look up is an dictioanry where i am storig all the details
        ui_entry = ui_lookup.get(alarm_id)
        # print(ui_entry)
        
        # 
        # ui_state = ui_entry.get("statusName", "Clear") if ui_entry else "Clear"
        if ui_entry is not None:
            
            if "statusName" in ui_entry:
                ui_state=ui_entry["statusName"]
            else:
                ui_state = "Clear"
        else:
            ui_state = "Clear"
            
        # print(ui_entry)
        
#         ui_entry is a Python dictionary representing one alarm payload from the UI API.

# If the alarm ID doesn’t exist in the response, it prints as None.

# That’s why your output is a mix of dictionaries (for found alarms) and None (for missing alarms).
            

        ctrl_name = NAME_MAP.get(alarm_name)
        # first we will map the name of the paramter
        # after mapping the name of the parameter 
        # if the paramter not presnet then 
        # then go to the suffix logic 
        # because i am mapping the static alarm id with the alarm id in the static list
        # and also i need to mpa them in the conroller as well
        # there there is an nameing convention 
        # if not ctrl_name:
        #     ctrl_name = auto_map(ui_entry or {"alarmName": alarm_name, "alarmTriggerParameter": alarm_name})

        # ctrl_state = latest_state.get(ctrl_name, "Not Found") if ctrl_name else "Not Found"
        
        if ctrl_name is None or ctrl_name == "":
            if ui_entry is not None:
                ctrl_name = auto_map(ui_entry)
            else:
                # if the alarm name is present in the ui_entry dictionary it will take up the data
                # if the alarm name is not present then it will takeup the 
                # fallback dictionary where i am mapping the alarm name nad then the alarmtriggerparamterr
                temp_alarm = {
                    "alarmName":alarm_name,
                    "alarmTriggerParameter":alarm_name
                }
                # after taking out from the fallback dictinary 
                # i am inserting the data into auto_map
                ctrl_name =  auto_map(temp_alarm)
                
        # lets look for the ctrl state
        if ctrl_name is not None and ctrl_name!= "":
            # in latest state dictoanry holds the telemetry values of the command promplr
            # then the command prompt values-> with the ui_nma enad the staus 
            # will got recordsed on the command prompt
            # we are storing the control names and then the values mapping
            # there i will take up the ctrl name which is strored
            #if the cntrl name is found then i will map with the crl_name if it is not fond-> tjen thh econtrl state would be not found
            if ctrl_name in latest_state:
                #if suppose the control name is presnet with the telemetry value and then the status
                # this woul d get store in an onne ctl_name
                # and that would be marked afoung as well nor fun
                # if it is foung then i cn inect into the contrlsyaye
                # if the contl syate is ot found then i will inject as fpunf
                ctrl_state = latest_state[ctrl_name]
                # print(ctrl_state)
            else:
                ctrl_state = "Not Found"
        else:
            ctrl_state  = "Not Found"
                 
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



