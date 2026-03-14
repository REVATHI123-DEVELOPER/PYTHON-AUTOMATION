import time
import csv
import pandas as pd
from local_to_controller import upload_csv_to_controller
from controller_connection import controller_details
# from alarm_fetcher import get_alarm_configurations  # replace with your actual API call

def fetch_alarms(device_id=5437):
    """Fetch alarms via API (replace with your actual API call)."""
    print(f"Fetching alarms for device {device_id}...")
    # Example dummy response (replace with real API response)
    return {"ph_alarm": True, "ec_alarm": False}

def validate_and_log(csv_file, remote_file, results_file="results.csv"):
    # Read telemetry CSV and drop empty rows
    df = pd.read_csv(csv_file).dropna(how="all")
    print(f" Loaded {len(df)} valid rows from {csv_file}")

    for i, row in df.iterrows():
        # Upload full file once (controller consumes row every 5 min)
        upload_csv_to_controller(controller_details, csv_file, remote_file)

        # Wait for controller to consume row
        print(f" Waiting 1 minute for row {i+1} to run...")
        time.sleep(0.3)  # use 300 for 5 minutes in production

        # Fetch alarms
        alarms = fetch_alarms()

        # Thresholds (example values, adjust as needed)
        ph_limit = 10
        ec_limit = 500

        # Compare telemetry vs thresholds safely
        ph_value = row.get("ph_steady", None)
        ec_value = row.get("ec_sim", None)

        expected_ph_alarm = ph_value is not None and ph_value > ph_limit
        expected_ec_alarm = ec_value is not None and ec_value > ec_limit

        # Log results
        with open(results_file, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                i+1,
                ph_value,
                ec_value,
                expected_ph_alarm,
                expected_ec_alarm,
                alarms
            ])
        print(f"Logged row {i+1}: ph={ph_value}, ec={ec_value}, alarms={alarms}")

if __name__ == "__main__":
    local_file = "data_files/AQ_simData.csv"
    remote_file = "/root/bigbang_sim/csv_files/AQ_simData.csv"
    validate_and_log(local_file, remote_file)


