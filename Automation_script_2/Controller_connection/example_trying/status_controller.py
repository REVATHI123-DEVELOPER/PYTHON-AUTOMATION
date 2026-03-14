import paramiko
from datetime import datetime
from collections import defaultdict
import time
# Controller credentials
controller_creds = {
    "ip": "10.110.0.139",
    "port": 22,
    "username": "root",
    "password": "Bul@bAckumen30"
}

# Define valid alarm states
VALID_ALARM_STATES = ['Active', 'Clear', 'OnMon', 'OffMon']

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
    Only recognizes valid alarm states.
    """
    raw = line.strip()
    if not raw:
        return None

    # Split the line into parts
    parts = raw.split()
    
    # if len(parts) >= 3:
    if len(parts) >= 3 and parts[2] in VALID_ALARM_STATES:
        telemetry_tag = parts[0]
        alarm_id = parts[1]
        state = parts[2]
        
        if state in VALID_ALARM_STATES:
            return {
                "telemetryTag":telemetry_tag,
                "alarmId":alarm_id,
                "state":state
            }
    return None
    
    # # Look for a valid state in the parts
    # for i in range(len(parts)):
    #     if parts[i] in VALID_ALARM_STATES:
    #         # Found a valid state, the previous part should be the alarm name
    #         if i > 0:
    #             return {"alarmName": parts[i-1], "state": parts[i]}
    
    # # If not found with space separation, try comma separation
    # split_items = raw.split(',')
    # parts = []
    # for p in split_items:
    #     cleaned = p.strip()
    #     if cleaned:
    #         parts.append(cleaned)
    
    # # Look for a valid state in the comma-separated parts
    # for i in range(len(parts)):
    #     if parts[i] in VALID_ALARM_STATES:
    #         # Found a valid state, the previous part should be the alarm name
    #         if i > 0:
    #             return {"alarmName": parts[i-1], "state": parts[i]}
    
    # return None
def get_controller_status():
    ssh = connect_to_controller(controller_creds)
    transport = ssh.get_transport()
    channel = transport.open_session()
    channel.exec_command("mosquitto_sub -t /tracestatus")
    
    latest_state = {}
    start = time.time()
    
    
    # here we are opening the connection open such that it can read the data form thecontroller open
    # time modue will be there
    # if the time of an controller is opened
    # then it will be opened
    while time.time() - start < 2:
        # we have to make sure the channel is ready 
        if channel.recv_ready():
            # the channel is gives stream of data that is not in hima readble format
            output = channel.recv(4096).decode().strip()
            # we have to split the every line in splitlines
            for line in output.splitlines():
                # after splitiitng we can pass this line into parse message
                alarm = parse_message(line)
                # if tehre is an alarm existse
                # then we have to go to append the telemetrytag and state
                # in dictioanry 
                if alarm:
                    try:
                        alarm_id = int(alarm["alarmId"])
                        latest_state[alarm_id] = alarm["state"]   # ✅ store by instance ID
                    except:
                        continue
        else:
            time.sleep(0.2)                    
                    
    # at the end we have to open the lateststae->such athta we have an telemetrt tag: tstae
    # dictiomary 
    return latest_state


def stream_mqtt(ssh):
    """Subscribe to telemetry and print snapshot of all alarm states."""
    print("\nSubscribing to /tracestatus...")
    transport = ssh.get_transport()
    channel = transport.open_session()
    channel.exec_command("mosquitto_sub -t /tracestatus")

    latest_state = {}

    while True:
        if channel.recv_ready():
            output = channel.recv(4096).decode().strip()
            for line in output.splitlines():
                alarm = parse_message(line)
                if alarm:
                    latest_state[alarm["telemetryTag"]] = alarm["state"]

            # Group alarms by state
            state_groups = defaultdict(list)
            for name, state in latest_state.items():
                # Only include valid alarm states
                if state in VALID_ALARM_STATES:
                    state_groups[state].append(name)

            # Print summary with timestamp
            print("\n===== Controller Alarm Status =====")
            print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            # Print counts for each state
            print("\n-- Alarm State Counts --")
            for state in VALID_ALARM_STATES:
                count = len(state_groups.get(state, []))
                print(f"{state}: {count} alarms")
            
            # Print details for each state group
            for state in VALID_ALARM_STATES:
                if state in state_groups:
                    print(f"\n-- {state} Alarms --")
                    for alarm in state_groups[state]:
                        print(alarm)

            print("==================================\n")
            
            


if __name__ == "__main__":
    status = get_controller_status()
    print(status)
    # ssh_client = connect_to_controller(controller_creds)
    # stream_mqtt(ssh_client)