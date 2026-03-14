import requests
import csv
from datetime import datetime
import re
import os
from difflib import SequenceMatcher

# API configuration
API_URL = 'https://bigbangapi-staging-app.azurewebsites.net/api/v1/alarm/createAllAlarmsViewByCriteria'

# Get API token from environment variable or use the provided one
API_TOKEN = os.getenv('ALARM_API_TOKEN', 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY0NzUzMTQzLCJuYmYiOjE3NjQ3NTMxNDMsImV4cCI6MTc2NDgzOTg0MywiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQVRYeXB2NnlDOVAweGU2VFR4bDR3NktMWXRMQUVhT25KSmpqcXREU0lsSTh5Unl4ZDRMMkxxbHFhWkQ3dzNVTHUzanN6N2ExQnBmNWJGSUVyblRiMHpnPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgwLjE1MS41Ny4zNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoid1BqR0c3YlhIay1LT3Z3cV91dHlBUSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJHWGtWc3U5N0pSdDI3bGNhRWZ5SGlSTmlfMENkZmhhYWpLOU5ndjlRNVZrQmRYTnpiM1YwYUMxa2MyMXoifQ.FWSIFMLs57hxCQYvwD9zNmhMFgT8guPec1_pzgWkhaCINtFvsMQHRCBjlg7Fs8i7kFw_U9AjJWhjqGhMrwKmlVd2QsQytiQJ6Wt56aQ83m1rZvWgECAnGIj00brYVCPqSgi9RP4xF8qXpkPedQB8zLJogxOC2pYP6da_l_YJODKFvLOW4E_TerdBQobiuBkDB_QkJ-K1-A4SVkdfFVv-qJ9ZixmlDJuYqMR8JHHXdRvS-IWe6LUOx7PI4ccdtYwUas6Ns6EwgQnNy15gzFOwx52xuaqUwfFqjYIO8eXcuLdU3YYbFaR4h6KX__EAVCuO6Fv00h6tT3upVwesHMyssQ')

# Static list of Alarm IDs + Names
STATIC_ALARM_LIST = [
    ("AQ00001", "Mild Steel Corrosion rate above HH limit"),
    ("AQ00002", "Mild Steel Corrosion rate above High limit"),
    ("AQ00003", "Mild Steel Corrosion Sensor Error"),
    ("AQ00004", "Copper Corrosion rate above HH limit"),
    ("AQ00005", "Copper Corrosion rate above High limit"),
    ("AQ00006", "Copper Corrosion Sensor Error"),
    ("AQ00007", "Emergency Stop Activated"),
    ("AQ00008", "Conductivity above HH limit: High potential for scaling"),
    ("AQ00009", "Conductivity above High limit: Potential for scaling issues"),
    ("AQ00010", "Conductivity below Low limit"),
    ("AQ00011", "Conductivity value below LL limit"),
    ("AQ00012", "Conductivity Sensor Error"),
    ("AQ00013", "Product value above HH limit"),
    ("AQ00014", "Product value above High limit"),
    ("AQ00015", "Product concentration below Low limit: Potential for performance issues"),
    ("AQ00016", "Product concentration below LL limit: High potential for performance issues"),
    ("AQ00017", "Polymer concentration above HH limit"),
    ("AQ00018", "Polymer value above High limit"),
    ("AQ00019", "Polymer concentration below Low limit: Potential for scaling issues"),
    ("AQ00020", "Polymer concentration below LL limit: High potential for scaling issues"),
    ("AQ00021", "ORP value above HH limit: High potential for yellow metal corrosion"),
    ("AQ00022", "ORP value above High limit: potential for yellow metal corrosion"),
    ("AQ00023", "ORP value below Low limit: potential for microbio issues"),
    ("AQ00024", "ORP value below LL limit: high potential for microbio issues"),
    ("AQ00025", "ORP Sensor Error"),
    ("AQ00026", "pH value above HH limit: high potential for scaling issues"),
    ("AQ00027", "pH value above High limit: potential for scaling issues"),
    ("AQ00028", "pH value below Low limit; Potential for corrosion issues"),
    ("AQ00029", "pH value below LL limit: High potential for corrosion issues"),
    ("AQ00030", "pH Sensor Error"),
    ("AQ00031", "Relay 1 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00032", "Relay 2 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00033", "Relay 3 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00034", "Relay 6 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00036", "Relay 8 Pump Timeout: Check pump/valve/inventory"),
    ("AQ00037", "Temperature read by corrosion sensor"),
    ("AQ00038", "Temperature read by corrosion sensor"),
    ("AQ00039", "Temperature read by corrosion sensor"),
    ("AQ00040", "Temperature read by corrosion sensor"),
    ("AQ00041", "No Data Alarm – System not communicating with Ackumen beyond configured time limit"),
    ("AQ00043", "Skid Flow HH"),
    ("AQ00044", "Flow rate through Skid above High limit"),
    ("AQ00045", "Flow rate through skid below Low limit"),
    ("AQ00046", "Insufficient sample flow to Ackumen skid"),
    ("AQ00059", "Turbidity value above HH limit"),
    ("AQ00060", "Turbidity value above High limit"),
    ("AQ00061", "Cell Fouling value above HH limit: Clean fluorometer cell"),
    ("AQ00062", "Cell Fouling value above High limit: Cleaning fluorometer cell recommended"),
    ("AQ00064", "Insufficient Sample Flow: System shut down"),
    ("AQ00065", "Fluorometer Comm Error"),
    ("AQ00066", "Sensor Board Comm Error"),
    ("AQ00067", "Relay Board Comm Error"),
    ("AQ00076", "System Interlock Activated: System shut down"),
    ("AQ00091", "Water Temperature"),
    ("AQ00092", "Water Temperature"),
    ("AQ00093", "Water Temperature"),
    ("AQ00094", "Water Temperature"),
    ("AQ00100", "Digital Counter 1 value above High limit"),
    ("AQ00101", "Digital Counter 1 value above HH limit"),
    ("AQ00102", "Digital Counter 2 value above High limit"),
    ("AQ00103", "Digital Counter 2 value above HH limit"),
    ("AQ00104", "Current value above HH Limit"),
    ("AQ00105", "Current value above High Limit"),
    ("AQ00106", "Current value above Low Limit"),
    ("AQ00107", "Current value above LL Limit"),
    ("AQ00108", "Flurometer channel1 comm error"),
    ("AQ00109", "Flurometer channel2 comm error"),
    ("AQ00132", "Relay 4 Timeout"),
    ("AQ00133", "Relay  5 Timeout"),
    ("AQ00135", "Relay 7 Timeout"),
    ("AQ00110", "Temperature read by toroidal conductivity probe"),
    ("AQ00111", "Temperature read by toroidal conductivity probe"),
    ("AQ00112", "Temperature read by toroidal conductivity probe"),
    ("AQ00113", "Temperature read by toroidal conductivity probe")
]

def get_suffix(alarm_name):
    """Determine the suffix based on alarm name content."""
    name_lower = alarm_name.lower()
    if "hh" in name_lower or "hihi" in name_lower:
        return "_hh"
    elif "high" in name_lower:
        return "_h"
    elif "ll" in name_lower or "lolo" in name_lower:
        return "_ll"
    elif "low" in name_lower:
        return "_l"
    elif "timeout" in name_lower:
        return "_to"
    elif "comm" in name_lower or "error" in name_lower:
        return "_comm"
    else:
        return ""

def normalize_alarm_name(alarm_name):
    """Normalize alarm name by removing limit indicators and common words."""
    # Remove limit indicators and common words
    limit_indicators = ['high', 'low', 'hh', 'll', 'limit', 'above', 'below', 'rate', 'value', 
                       'sensor', 'error', 'timeout', 'comm', 'pump', 'check', 'valve', 'inventory',
                       'dosage', 'potential', 'issues', 'scaling', 'corrosion', 'microbio', 
                       'yellow', 'metal', 'alarm', 'data', 'meter', 'flow', 'cell', 'fouling',
                       'mild', 'steel', 'copper', 'concentration', 'temperature', 'read', 'by',
                       'corrosion', 'probe', 'toroidal', 'conductivity', 'digital', 'counter',
                       'current', 'water', 'emergency', 'stop', 'activated', 'no', 'system',
                       'not', 'communicating', 'with', 'ackumen', 'beyond', 'configured', 'time',
                       'skid', 'through', 'insufficient', 'sample', 'to', 'shut', 'down',
                       'board', 'interlock', 'relay', 'fluorometer', 'channel1', 'channel2',
                       'clean', 'cleaning', 'recommended', 'for', 'performance']
    
    # Convert to lowercase and split into words
    words = alarm_name.lower().split()
    
    # Filter out limit indicators and common words
    filtered_words = [word for word in words if word not in limit_indicators]
    
    # Join the remaining words
    normalized = ' '.join(filtered_words)
    
    return normalized

def generate_controller_format(alarm_name):
    """Generate a controller format name from the alarm name."""
    # Remove special characters and convert to lowercase
    clean_name = re.sub(r'[^\w\s]', '', alarm_name.lower())
    
    # Remove common words and limit indicators
    words_to_remove = ['above', 'below', 'limit', 'rate', 'value', 'sensor', 'error', 'timeout', 'comm', 
                      'pump', 'check', 'valve', 'inventory', 'dosage', 'potential', 'issues', 'scaling', 
                      'microbio', 'yellow', 'metal', 'alarm', 'data', 'meter', 'cell', 'fouling', 
                      'concentration', 'read', 'by', 'probe', 'toroidal', 'digital', 'counter', 'current', 
                      'water', 'emergency', 'stop', 'activated', 'no', 'system', 'not', 'communicating', 
                      'with', 'ackumen', 'beyond', 'configured', 'time', 'skid', 'through', 'insufficient', 
                      'sample', 'to', 'shut', 'down', 'board', 'interlock', 'relay', 'fluorometer', 
                      'channel1', 'channel2', 'clean', 'cleaning', 'recommended', 'for', 'performance',
                      'hh', 'high', 'll', 'low', 'hihi', 'lolo']
    
    words = clean_name.split()
    filtered_words = [word for word in words if word not in words_to_remove]
    
    # Join with underscores and add suffix
    base_name = '_'.join(filtered_words)
    suffix = get_suffix(alarm_name)
    
    return base_name + suffix

def find_similar_alarm(alarm_name, live_alarms):
    """Find the most similar alarm in live data based on normalized name."""
    normalized_target = normalize_alarm_name(alarm_name)
    
    best_match = None
    best_score = 0
    
    for alarm in live_alarms:
        live_alarm_name = alarm.get('alarmName', '')
        normalized_live = normalize_alarm_name(live_alarm_name)
        
        # Calculate similarity score
        similarity = SequenceMatcher(None, normalized_target, normalized_live).ratio()
        
        if similarity > best_score and similarity > 0.3:  # Threshold for similarity
            best_score = similarity
            best_match = alarm
    
    return best_match

def get_live_alarms():
    """Fetch live alarms from the API."""
    url = API_URL
    headers = {
        'Authorization': f'Bearer {API_TOKEN}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        "statusFilter": [],
        "progressFilter": [],
        "criticalityFilter": [],
        "applicationsFilter": [1],
        "accountsFilter": [],
        "plantsFilter": [7619],
        "componentsFilter": [82415],
        "fromDate": "",
        "toDate": "",
        "uiView": None,
        "pagination": {"page": 1, "pageSize": 50}
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error fetching live alarms: {response.status_code}")
            print(response.text)
            return None
    except requests.exceptions.RequestException as e:
        print(f"Request exception: {e}")
        return None

def create_alarm_mapping():
    """Create mapping for all alarms in the static list using live data if available."""
    # Get live alarms from API
    live_data = get_live_alarms()
    
    # Create a dictionary mapping alarmId to alarmTriggerParameter from live data
    trigger_param_map = {}
    live_alarms_list = []
    
    if live_data and 'responseData' in live_data:
        live_alarms_list = live_data['responseData']
        for alarm in live_alarms_list:
            alarm_id = alarm.get('alarmId')
            trigger_param = alarm.get('alarmTriggerParameter')
            if alarm_id and trigger_param:
                trigger_param_map[alarm_id] = trigger_param
    
    # Generate mapping for all alarms in static list
    alarm_mappings = []
    for alarm_id, alarm_name in STATIC_ALARM_LIST:
        # Get trigger parameter from live data if available
        trigger_param = trigger_param_map.get(alarm_id)
        
        if trigger_param:
            # Use the trigger parameter as base and add suffix
            suffix = get_suffix(alarm_name)
            controller_format = trigger_param + suffix
            source = "Live Data"
        else:
            # Find a similar alarm in live data
            similar_alarm = find_similar_alarm(alarm_name, live_alarms_list)
            
            if similar_alarm:
                # Use the trigger parameter from the similar alarm
                similar_trigger_param = similar_alarm.get('alarmTriggerParameter')
                if similar_trigger_param:
                    suffix = get_suffix(alarm_name)
                    controller_format = similar_trigger_param + suffix
                    source = f"Similar to {similar_alarm.get('alarmId')}"
                else:
                    # Generate controller format from alarm name
                    controller_format = generate_controller_format(alarm_name)
                    source = "Generated from alarm name (similar alarm found but no trigger param)"
            else:
                # Generate controller format from alarm name
                controller_format = generate_controller_format(alarm_name)
                source = "Generated from alarm name (no similar alarm found)"
        
        alarm_mappings.append({
            "Alarm ID": alarm_id,
            "Alarm Name": alarm_name,
            "Controller Format": controller_format,
            "Trigger Parameter": trigger_param or "N/A",
            "Source": source
        })
    
    return alarm_mappings

def main():
    # Create alarm mappings
    alarm_mappings = create_alarm_mapping()
    
    # Print results
    print("\n===== Alarm to Controller Mapping =====")
    print(f"{'Alarm ID':<10} | {'Alarm Name':<60} | {'Controller Format':<50} | {'Trigger Parameter':<25} | {'Source':<15}")
    print("-" * 165)
    for mapping in alarm_mappings:
        print(f"{mapping['Alarm ID']:<10} | {mapping['Alarm Name']:<60} | {mapping['Controller Format']:<50} | {mapping['Trigger Parameter']:<25} | {mapping['Source']:<15}")
    
    # Save to CSV
    filename = f"alarm_controller_mapping_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Alarm ID", "Alarm Name", "Controller Format", "Trigger Parameter", "Source"])
        writer.writeheader()
        writer.writerows(alarm_mappings)
    print(f"\nMapping saved to {filename}")

if __name__ == "__main__":
    main()