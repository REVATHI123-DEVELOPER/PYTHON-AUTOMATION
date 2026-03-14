import requests
import csv
import pandas as pd
import re

API_URL = "https://bigbangapi-staging-app.azurewebsites.net/api/v1/scc/iocardconfig/getioCardConfigMasterData/4970/0"
API_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY1MzY3NzY4LCJuYmYiOjE3NjUzNjc3NjgsImV4cCI6MTc2NTQ1NDQ2OCwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQW5ncXRhQUNhY2RoRCtrbmpocyt2d0R3Vk4xelkyZmJRMTJIUVRPZDVVMEFMUTdMQmFOTmhNMHJ0QWRJeG11YWJzK1R1TkJxSXJMWVlBM2RoYi9uOW5nPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMjQwNjo3NDAwOmM4OjM3MDM6NjU5NDo3ZjlmOjJiNWQ6YzY5MiIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiYXBRZXFCVThBVWFRZy03RmFEcGVBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJSbmJ2UTI4cktpdFdPck81Q2FlcVltRWl4bkNSWUhndzAzcEltNGgtR3VNQmRYTmxZWE4wTFdSemJYTSJ9.m4rRsPHJyD9v89me24Q0khKdbNFmeDIEJ3DRQfy5Fxp21W7lSpm1fkvZMgXOKSWdkkYOVKnHaeJEPKsmXFF5hS5_tPsVXVmaU2_MozP2852twnMV3CVU7Hw4pN1weXPHmtvUQE5LbZe3pZiqIPrtkrMGsbOTRC3f6Xgrnwj_bPOuCGO8c4ANgbvK6ipyO6KR5Jg7oeTjPb902XyVVlDJtBZHme3dBOkDKnr6u_0N7W4XITLf4Oy5wU3BahzdfwRUL2hIjUI6X3tjAUkC3Cv4a2VGLJ8TLie6_2e1bIOK1JIeVXXchh9OlJDQTYm2ZAI99dAoe5oVdZ5XHPolaO0v8A"   # replace with your actual token
INPUT_CSV = r"C:\Users\rbrungi\OneDrive - Buckman\Recordings\IOT_ALARMS_AUTOMATION\Automation_script_2\Controller_connection\example_trying\mapping_controller_tags.csv"
OUTPUT_XLSX = "final_mapping_with_payload.xlsx"

def normalize(text):
    return re.sub(r'[^a-z0-9]', '', str(text).lower())

def expand_mapping(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for row in reader:
            if not row or len(row) < 2:
                continue
            io_name = row[0].strip()
            tag = row[1].strip()
            suffixes_raw = row[2] if len(row) > 2 else ""
            suffixes = [s.strip() for s in suffixes_raw.replace('"','').split(",") if s.strip()]
            for suffix in suffixes:
                rows.append({
                    "IOCardName": io_name,
                    "TagName": tag,
                    "Criticality": suffix
                })
    return rows

def fetch_payload():
    headers = {"Authorization": f"Bearer {API_TOKEN}"}
    resp = requests.get(API_URL, headers=headers, timeout=30)
    resp.raise_for_status()
    return resp.json()

def collect_friendly_names(data):
    mapping = {}
    
    # Create a mapping from partNumberId to partNumber details
    part_number_map = {}
    for part in data.get("partNumbers", []):
        part_id = part.get("id")
        descriptive_name = part.get("name", "").strip()
        part_number_map[part_id] = descriptive_name
    
    # Create a mapping from descriptive names to short names using sccioCardConfigs
    for io_card in data.get("sccioCardConfigs", []):
        part_number_id = io_card.get("partNumberId")
        short_name = io_card.get("name", "").strip()  # This is what we want: "flu", "GPIO1", etc.
        
        # Get the descriptive name using the partNumberId
        descriptive_name = part_number_map.get(part_number_id, "")
        
        if descriptive_name and short_name:
            # Map the normalized descriptive name to the short name
            mapping[normalize(descriptive_name)] = short_name
    
    return mapping

def merge(rows, friendly_map):
    for r in rows:
        key = normalize(r["IOCardName"])
        friendly = friendly_map.get(key, "")
        r["FriendlyName"] = friendly if friendly else "Not mapped"
        r["FriendlyMapSource"] = f"{r['IOCardName']} → {friendly}" if friendly else "Not mapped"
    return rows

def main():
    rows = expand_mapping(INPUT_CSV)
    payload = fetch_payload()
    friendly_map = collect_friendly_names(payload)

    print("Friendly name mapping from payload:")
    for key, friendly in friendly_map.items():
        print(f"{key} → {friendly}")

    merged = merge(rows, friendly_map)
    df = pd.DataFrame(merged)
    df.to_excel(OUTPUT_XLSX, index=False)
    print(f"[out] Excel saved: {OUTPUT_XLSX} with {len(merged)} rows")

if __name__ == "__main__":
    main()