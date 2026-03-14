import paramiko
controller_creds = {
    "ip": "10.64.3.126",
    "port": 2227,
    "username": "root",
    "password": "Bul@bAckumenCM21"

}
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
def stream_mqtt(ssh):
    print("\n Subscribing to /tracestatus...")
    transport = ssh.get_transport()
    channel = transport.open_session()
    channel.exec_command("mosquitto_sub -t /tracestatus")

    while True:
        if channel.recv_ready():
            output = channel.recv(1024).decode()
            print("Message:", output.strip())
if __name__ == "__main__":
    ssh_client = connect_to_controller(controller_creds)
    stream_mqtt(ssh_client)
