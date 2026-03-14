import paramiko
import time

controller_creds = {
    "ip": "10.64.3.126",
    "port": 2225,
    "username": "root",
    "password": "Bul@bAckumenCM21"
}

VALID_ALARM_STATES = ["Active", "Clear", "OnMon", "OffMon"]


def connect_to_controller(creds):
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
    Extract telemetryTag, alarmId, and the FIRST valid state found anywhere.
    Works for ALL controller formats.
    """
    raw = line.strip()
    # normal telemetry data will get returns
    print(raw)
    if not raw:
        # here the raw data will get returns -> if the data 
        # is not raw then that data will get return
        return None

    parts = raw.split()
    # suppose lets say -? there will be lines of data 
    # this lines of data will get split
    # this will be get seperated as -> part 1-----------part10
    # this stream of lines of dtaa
    print(parts)

    # Find the first valid state anywhere in the line
    for i, p in enumerate(parts):
        if p in VALID_ALARM_STATES:
            if len(parts) >= 2:
                return {
                    "telemetryTag": parts[0],
                    "alarmId": parts[1],
                    "state": p
                }
    return None


def get_controller_status():
    ssh = connect_to_controller(controller_creds)
    transport = ssh.get_transport()
    channel = transport.open_session()

    # Subscribe to MQTT
    channel.exec_command("mosquitto_sub -t /tracestatus")

    latest_state = {}
    start = time.time()

    print("\nListening for controller telemetry...\n")

    # ✅ Listen for 15 seconds (controller publishes every 10–15 seconds)
    while time.time() - start < 15:

        if channel.recv_ready():
            output = channel.recv(4096).decode().strip()

            for line in output.splitlines():
                print("RAW:", line)   # ✅ Debug print

                alarm = parse_message(line)
                if alarm:
                    try:
                        instance_id = int(alarm["alarmId"])
                        latest_state[instance_id] = alarm["state"]
                    except:
                        continue
        else:
            time.sleep(0.2)

    print("\nFinal controller snapshot:", latest_state)
    return latest_state


if __name__ == "__main__":
    status = get_controller_status()
    print("\nReturned status:", status)
