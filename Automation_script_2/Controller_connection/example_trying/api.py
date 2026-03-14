import requests
import csv
import pandas as pd
import re
from get_live_alarms import get_live_alarms
from status_controller import get_controller_status
API_URL = "https://bigbangapi-staging-app.azurewebsites.net/api/v1/scc/iocardconfig/getioCardConfigMasterData/4970/0"
INPUT_CSV = r"C:\Users\rbrungi\OneDrive - Buckman\Recordings\IOT_ALARMS_AUTOMATION\Automation_script_2\Controller_connection\example_trying\mapping_controller_tags.csv"
OUTPUT_XLSX = "final_mapping_with_payload.xlsx"
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY1NDYwMTQyLCJuYmYiOjE3NjU0NjAxNDIsImV4cCI6MTc2NTU0Njg0MiwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQS9sb0Mza0tmN3hxejU2Mlg0U2ZVV3FXM1lXbVVsZ3g3Nk9nZ1kvTzR6bHB1SXNaQXV0dk40eUVkSVMzZTVQZFhJZlRZWmpjVS9qemNuZ0gyaVRub1pnPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgyLjc4LjEwLjExNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoieUVtV1RnLVM2RXFkUFpyTzBVdVRBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJ2bmZvaUk3cWVVYjZsLWVidXNZZlVqMWYwdzBLdGs0eWZfTkNzLUlCNU1FQmRYTjNaWE4wTXkxa2MyMXoifQ.VmDYm6CJJ3ItRqiDJYlmjZC-NbQ95V0Psp2IMwvE6ZCrs65s7_ENHiPRSIBTzA-O_5sxmZGrcCT0l80xY3PZwy_q9NIqB-FfFo2v07knLhTZH1frE3BtnYnDTRoBxTe6zrEkUIUxiZ9vqWG83abZZgoV-vHfkKz2suGjA1chm8X7Woir_9PaUzfMFEGHHy8aMkDBDFaghC5MQCtRatLNN8Zb8beKloYMgWAj544ywlbHTn1F2VHJGyaU2-SZgVo_EVbg6yIlRQhUwQL6WDj5QzLB1FDr7lQtYO8JJ6TBRLm_Sax755QQOEdFwX86CBIMLE75KHCt2ktgrB9n-nhK4w'
controller_status = get_controller_status()
# live_sata = get_live_alarms()

# active_alarm_names = set()
# for alarm in live_sata.get("responseData",  []):
#     if alarm.get("statusName") == "Active" and alarm.get("statusId") == 0:
#         active_alarm_names.add(alarm.get("alarmId"))

def normalize(text):
    return re.sub(r'[^a-z0-9]', '', str(text)).lower()

def expand_mapping(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        # csv.reader needs to iterate through each and very row
        # such that the file object  needs to build in an way that csvv.reader-> will be path 
        reader = csv.reader(f)
        # this will be the header -> header will get reading and then
        # the reader, and then none-> the header row will be
        #  the header row will get skipped
        header = next(reader, None)
        # the reader will readers the rows in atn ccsv file
        # create an loop such that it reades eery row in reader
        # if row -> that measn the row is existed
        # if there is no row -. that measn
        # if the row is not existed and then
        # at the same way lets tank there will be 2 to 3 rows
        # if the lenggth of the rows will be less than 2 that means columns 2
        # and then row-> en(row) -> continue --> we have to skip the row r else we have to either check i there are two rows are tehre
        # if there are 2 rows then make those will notbe nd then click on continue
        for row in reader:
            if not row or len(row) < 2:
                continue
            
            
            # -> iocard name, tagname
            # lets saty-> iocar[0], iocard[1]-> strip will be used to dleete the white space charaters, trailing colmman
            
            # 
            io_name = row[0].strip()
            tag = row[1].strip()
            suffixes_raw = row[2] if len(row) > 2 else ""
            # this is somethig i am takign from the excel sheet->ll,hh, l and h
            # thsi needs to be replacinf with the repalce with thetrailing  and then make that probe with the h, l and hh, ll
            # 
            suffixes = [s.strip() for s in suffixes_raw.replace('"','').split(",") if s.strip()]
            # i have to go through the suffix in suffxes
            # at the end i am going to append it with ioname, tag and siffis
            # h, ll, l nad h 
            # appending-> hh, ll, l and j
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
        # Just show the friendly name, not the "IOCardName → " part
        r["FriendlyMapSource"] = friendly if friendly else "Not mapped"
        
        # Create the combined tag only if friendly name is mapped (not "Not mapped")
        if friendly and friendly != "Not mapped":
            tagname = r["TagName"].lower()
            criticality = r['Criticality'].lower()
            friendly_lower = friendly.lower()
            r["CombinedTag"] = f"{friendly_lower}_{tagname}_{criticality}"
        else:
            r["CombinedTag"] = ""  # Leave blank for unmapped items
            
        tag = r["CombinedTag"]
        r["Controller_status"] = controller_status.get(tag, "")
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