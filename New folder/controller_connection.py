import paramiko

# Controller credentials
controller_details = {
    "ip": "10.110.0.124",
    "port": 22,
    "username": "root",
    "password": "Bul@bAckumenCM21"
}

def login_to_controller(details):
    try:
        # Create SSH client
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        # Connect to controller
        print(f"🔌 Connecting to {details['ip']}:{details['port']}...")
        ssh.connect(
            hostname=details["ip"],
            port=details["port"],
            username=details["username"],
            password=details["password"]
        )
        print("✅ Login successful!")

        # Step 1: List CSV files in the csv file sforlder
        # while we will use the commadsint the commadn propt i need to use the commadns in the script as well
        # so ineed to excecute the command trough the
        csv_dir = "/root/bigbang_sim/csv_files"
        stdin, stdout, stderr = ssh.exec_command(f"ls {csv_dir}")
        print("📁 CSV Files in Controller:")
        # 
        for line in stdout.readlines():
            print("  -", line.strip())

        # ✅ Step 2: Read a specific CSV file
        target_csv = "AQ_simData.csv"  # Change this to any file you want to read
        stdin, stdout, stderr = ssh.exec_command(f"cat {csv_dir}/{target_csv}")
        csv_content = stdout.read().decode()
        print(f"\n📄 Content of {target_csv}:\n{csv_content}")

        # Close connection
        ssh.close()

    except Exception as e:
        print("❌ Login failed:", str(e))

# Run the login function
login_to_controller(controller_details)
