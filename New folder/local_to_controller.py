import paramiko
from controller_connection import controller_details

def upload_csv_to_controller(details, local_file, remote_file):
    """Upload a CSV file to the controller via SFTP."""
    try:
        transport = paramiko.Transport((details["ip"], details["port"]))
        transport.connect(username=details["username"], password=details["password"])

        sftp = paramiko.SFTPClient.from_transport(transport)
        print(f"Uploading {local_file} → {remote_file}...")
        sftp.put(local_file, remote_file)
        print("Upload successful!")

        sftp.close()
        transport.close()
    except Exception as e:
        print("Upload failed:", str(e))


def verify_csv_on_controller(details, remote_file):
    """Read back the uploaded CSV file from the controller to confirm changes."""
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        print(f"🔌 Connecting to {details['ip']}:{details['port']} for verification...")
        ssh.connect(
            hostname=details["ip"],
            port=details["port"],
            username=details["username"],
            password=details["password"]
        )
        print("Login successful!")

        # Read the file content
        stdin, stdout, stderr = ssh.exec_command(f"head -20 {remote_file}")  # show first 20 lines
        content = stdout.read().decode()
        print(f"\nPreview of {remote_file}:\n{content}")

        ssh.close()
    except Exception as e:
        print("Verification failed:", str(e))


if __name__ == "__main__":
    local_file = "data_files/AQ_simData.csv"
    remote_file = "/root/bigbang_sim/csv_files/AQ_simData.csv"

    # Step 1: Upload file
    upload_csv_to_controller(controller_details, local_file, remote_file)

    # Step 2: Verify file content on controller
    verify_csv_on_controller(controller_details, remote_file)
