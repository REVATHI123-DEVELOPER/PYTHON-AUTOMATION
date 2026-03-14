import requests

API_URL = "https://bigbangapi-staging-app.azurewebsites.net"
ENDPOINT_UPDATE = "/api/v1/alarmconfiguration/updateAllAlarmConfiguration"

# Replace with your valid token
API_TOKEN ="eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzYyODUwNTkwLCJuYmYiOjE3NjI4NTA1OTAsImV4cCI6MTc2MjkzNzI5MCwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQVVwR2dpKzZIVEs3RVNJQnNmMVMyWVEvcExKMHptT2Y4aThZeUoxbXpLOHVBR1U5QkpUb2wwOU80N29GWk1zYlhCOStSdkRFVlg3cGRBaXJXc3lDeUNnPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgyLjc4LjEwLjExNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoieGJ6ODNZWkx4a2k0X3FTWS1TZGJBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJXWFJwNC1Ia0Z4dmpsd1FCYnpDZ2RCaWZPTURnb0p5RzdwdXZLTzVhZ0tzQmRYTjNaWE4wTXkxa2MyMXoifQ.DrJ0npvlEHWLpQIHLFbL2fTwtXzDOaWxb6nfCbjicDRffeenJ0_2WacfcdM_23oasmBEXd4CaxYS_r9FgAwstO_LpPmSIzKiEYfG8mj5DIbK0IWUlfPrVzwjiH3sn42o-k2GtR9ezwQb58rjAHxWbzio-KUw8jc3YeodLwvko7J37wSy5kvEhX5B2nJLkFp1Mw4iBf6hLJKXto9ZG9yv-Pod7wHExe-ifeGpB5pYhysfGgMhLcVZ7DX4C6aw-osGB2uDspsZVoewfRONFv8Ln9rVNO7BGHEdI20pPIlEGchXHc1719zvdziB5eRzFK7uw06q9wUZRlXqOAy70MDwRA"

def update_alarm_thresholds_bulk(device_id, alarms):
    """
    Update thresholds for multiple alarms in one request (bulk update).
    """
    url = API_URL + ENDPOINT_UPDATE
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }

    # Correct payload structure: wrapper + deviceId + alarmConfigurations
    payload = {
        "updateAllAlarmConfigureRequest": {
            "deviceId": device_id,
            "alarmConfigurations": []
        }
    }

    for alarm in alarms:
        alarm_id = alarm.get("id")
        name = alarm.get("alarmName")

        print(f"\nPreparing update for Alarm {alarm_id} → {name}")

        if "Conductivity" in name:
            payload["updateAllAlarmConfigureRequest"]["alarmConfigurations"].append({
                "alarmId": alarm_id,
                "parameterCode": "Conductivity",
                "thresholdValue": 500,
                "criticalityType": "HH"
            })
        elif "pH" in name:
            payload["updateAllAlarmConfigureRequest"]["alarmConfigurations"].append({
                "alarmId": alarm_id,
                "parameterCode": "pH",
                "thresholdValue": 9.0,
                "criticalityType": "H"
            })
        elif "Corrosion" in name:
            payload["updateAllAlarmConfigureRequest"]["alarmConfigurations"].append({
                "alarmId": alarm_id,
                "parameterCode": "CorrosionRate",
                "thresholdValue": 15.0,
                "criticalityType": "HH"
            })
        else:
            payload["updateAllAlarmConfigureRequest"]["alarmConfigurations"].append({
                "alarmId": alarm_id,
                "parameterCode": "GenericParam",
                "thresholdValue": 1.0,
                "criticalityType": "Warning"
            })

    # Send bulk update request using PUT
    response = requests.put(url, headers=headers, json=payload)

    print("\n=== Bulk Update Response ===")
    print("Status Code:", response.status_code)
    print("Response:", response.text)

    try:
        return response.json()
    except Exception:
        return None


def validate_thresholds(alarms_after_update):
    """
    Print out updated thresholds for validation.
    """
    print("\n=== Threshold Validation Report ===")
    for alarm in alarms_after_update:
        print(f"Alarm ID: {alarm.get('id')}")
        print(f"Name: {alarm.get('alarmName')}")
        print(f"Parameter: {alarm.get('parameterCode')}")
        print(f"Threshold: {alarm.get('thresholdValue')}")
        print(f"Criticality: {alarm.get('criticalityType')}")
        print("-" * 40)


if __name__ == "__main__":
    # Example: alarms list would come from alarm_fetch.py
    alarms = [
        {"id": 401042, "alarmName": "Copper Corrosion rate above HH limit"},
        {"id": 357543, "alarmName": "Conductivity above High limit"},
        {"id": 357526, "alarmName": "pH value above High limit"}
    ]

    # Replace with the actual deviceId you used in alarm_fetch.py
    device_id = 5437  

    # Step 1: Bulk update thresholds
    update_response = update_alarm_thresholds_bulk(device_id, alarms)

    # Step 2: (Optional) Re-fetch alarms from API to validate updates
    validate_thresholds(alarms)
