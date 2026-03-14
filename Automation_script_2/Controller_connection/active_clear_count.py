import paramiko
from datetime import datetime

# Controller credentials
controller_creds = {
    "ip": "10.110.0.139",
    "port": 22,
    "username": "root",
    "password": "Bul@bAckumen30"
}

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
    """
    raw = line.strip()
    if not raw:
        return None

    parts = raw.split()
    if len(parts) >= 2:
        return {"alarmName": parts[0], "state": parts[1]}

    split_items = raw.split(',')
    parts = []
    for p in split_items:
        cleaned = p.strip()
        if cleaned:
            parts.append(cleaned)

    if len(parts) >= 2:
        return {"alarmName": parts[0], "state": parts[1]}

    return None

def stream_mqtt(ssh):
    """Subscribe to telemetry and print snapshot of active/clear alarms."""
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
                    latest_state[alarm["alarmName"]] = alarm["state"]

            # Separate alarms by state
            active_alarms = []
            clear_alarms = []
            for name, state in latest_state.items():
                if state == 'Active':
                    active_alarms.append(name)
                elif state == 'Clear':
                    clear_alarms.append(name)

            # Print summary with timestamp
            print("\n===== Controller Alarm Status =====")
            print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Active Alarms Count: {len(active_alarms)}")
            print(f"Clear Alarms Count: {len(clear_alarms)}")

            if active_alarms:
                print("\n-- Active Alarms --")
                for alarm in active_alarms:
                    print(alarm)

            if clear_alarms:
                print("\n-- Clear Alarms --")
                for alarm in clear_alarms:
                    print(alarm)

            print("==================================\n")

if __name__ == "__main__":
    ssh_client = connect_to_controller(controller_creds)
    stream_mqtt(ssh_client)
