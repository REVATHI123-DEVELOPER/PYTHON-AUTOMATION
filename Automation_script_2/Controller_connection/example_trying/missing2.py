import re
import csv
import requests
from datetime import datetime
from difflib import get_close_matches

# ---------------- CONFIG ----------------
API_BASE = "https://bigbangapi-staging-app.azurewebsites.net"
CONFIG_ENDPOINT = "/api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId"
IOCARD_ENDPOINT_TEMPLATE = "/api/v1/scc/iocardconfig/getioCardConfigMasterData/{device_id}/0"
DEVICE_ID = 3819
PAGE_SIZE = 100
CONTROLLER_DUMP_FILE = "controller_dump.txt"   
API_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY1MTg5MjIzLCJuYmYiOjE3NjUxODkyMjMsImV4cCI6MTc2NTI3NTkyMywiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQXBDQU02SUZTSVJYNTdWZGxPYzIyd1E5bzl2VTBWL1NBQjYxTm1Pc01VVXR5TDladVVGM0gyRWtJam5uNWUrWGp6Q1lRRlRWNmh0Z0IrL25LbXdyTVR3PT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMjQwNjo3NDAwOmM4Ojc5OWE6MzEyZDplMWVhOjc1NTU6OGJlYyIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiTF9PR3R0aHpVVTJpUzhMWXdrZ2lBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJZYjVCamg2STFCTnhMdnpqWE5sS0I0V1lGb0J6bU5ZMzJ6eFY0SXVSakljQmRYTjNaWE4wTXkxa2MyMXoifQ.awqbYjdaV7OGSQdFNydhrwM3cgOzjG6ThFtQRAoHIAnELQZ8Gww_4Zfr4ArwH19TRsdCFU6JHr3O9Yp5ZUNYuDohioYl97CisJphEvOIKH0kntdGmXKB-5pbGTuWMQ8Vg40ZGge34KRJsU42qtIg-FWh3rNG7OvERiS1lic6MO11Azn8w1bGXwm0n3h2t7ZP5uO8k8KZ3Fg2e95TpQGCwKhDrIyVDxvJdEPKiJmzVPg8WSUmE4keS-mGCHE1_diRnySn-To96G5LYbtm5HdcrruCIkEszJoZelXcSlv8wOhwtmBbFejx8mJuwDoBDVTHANnuk8VjHoluGsARBehAuw"            # replace or keep as in your environment

# ---------------- STATIC ALARM LIST (example) ----------------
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
    ("AQ00047", "Conductivity HH"),
    ("AQ00047", "Free Cl HH"),
    ("AQ00047", "pH HH"),
    ("AQ00047", "ORP HH"),
    ("AQ00047", "Flow HH"),
    ("AQ00048", "Conductivity H"),
    ("AQ00048", "Free Cl H"),
    ("AQ00048", "pH H"),
    ("AQ00048", "ORP H"),
    ("AQ00048", "Flow H"),
    ("AQ00049", "Conductivity L"),
    ("AQ00049", "Free Cl L"),
    ("AQ00049", "pH L"),
    ("AQ00049", "ORP L"),
    ("AQ00049", "Flow L"),
    ("AQ00050", "Conductivity LL"),
    ("AQ00050", "Free Cl LL"),
    ("AQ00050", "pH LL"),
    ("AQ00050", "ORP LL"),
    ("AQ00050", "Flow LL"),
    ("AQ00051", "Conductivity HH"),
    ("AQ00051", "Free Cl HH"),
    ("AQ00051", "pH HH"),
    ("AQ00051", "ORP HH"),
    ("AQ00051", "Flow HH"),
    ("AQ00052", "Conductivity H"),
    ("AQ00052", "Free Chlorine H"),
    ("AQ00052", "pH H"),
    ("AQ00052", "ORP H"),
    ("AQ00052", "Flow H"),
    ("AQ00053", "Conductivity L"),
    ("AQ00053", "Free Cl L"),
    ("AQ00053", "pH L"),
    ("AQ00053", "ORP L"),
    ("AQ00053", "Flow L"),
    ("AQ00054", "Conductivity LL"),
    ("AQ00054", "Free Cl LL"),
    ("AQ00054", "pH LL"),
    ("AQ00054", "ORP LL"),
    ("AQ00054", "Flow LL"),
    ("AQ00055", "Conductivity HH"),
    ("AQ00055", "Free Cl HH"),
    ("AQ00055", "pH HH"),
    ("AQ00055", "ORP HH"),
    ("AQ00055", "Flow HH"),
    ("AQ00056", "Conductivity H"),
    ("AQ00056", "Free Cl H"),
    ("AQ00056", "pH H"),
    ("AQ00056", "ORP H"),
    ("AQ00056", "Flow H"),
    ("AQ00057", "Conductivity L"),
    ("AQ00057", "Free Cl L"),
    ("AQ00057", "pH L"),
    ("AQ00057", "ORP L"),
    ("AQ00057", "Flow L"),
    ("AQ00058", "Conductivity LL"),
    ("AQ00058", "Free Cl LL"),
    ("AQ00058", "pH LL"),
    ("AQ00058", "ORP LL"),
    ("AQ00058", "Flow LL"),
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
    ("AQ00133", "Relay 5 Timeout"),
    ("AQ00135", "Relay 7 Timeout"),
    ("AQ00110", "Temperature read by toroidal conductivity probe"),
    ("AQ00111", "Temperature read by toroidal conductivity probe"),
    ("AQ00112", "Temperature read by toroidal conductivity probe"),
    ("AQ00113", "Temperature read by toroidal conductivity probe"),

]

# ---------------- HELPERS ----------------
def get_suffix_from_name(alarm_name: str) -> str:
    n = alarm_name.lower()
    if re.search(r'\b(high[\s_-]*high|hh|highhigh)\b', n):
        return "_hh"
    if re.search(r'\b(low[\s_-]*low|ll|lowlow)\b', n):
        return "_ll"
    if re.search(r'\b(high\s*limit|above\s+high|above\s+h\b|high\b)\b', n):
        return "_h"
    if re.search(r'\b(low\s*limit|below\s+low|below\s+l\b|low\b)\b', n):
        return "_l"
    if re.search(r'\b(timeout|time\s*out)\b', n):
        return "_to"
    if re.search(r'\b(comm|communication|error|sensor\s*error)\b', n):
        return "_comm"
    return ""

def fetch_all_alarm_configurations(token: str, device_id: int, page_size: int = PAGE_SIZE) -> list:
    url = API_BASE + CONFIG_ENDPOINT
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    all_records = []
    page_index = 0
    while True:
        payload = {
            "searchCriteria": "",
            "deviceId": str(device_id),
            "criticalityFilter": [],
            "alarmCategoryFilter": [],
            "alarmSourceFilter": [],
            "pageIndex": page_index,
            "pageSize": page_size,
            "applicationId": 1
        }
        resp = requests.post(url, headers=headers, json=payload, timeout=15)
        resp.raise_for_status()
        data = resp.json() or {}
        recs = data.get("responseData", [])
        if not recs:
            break
        all_records.extend(recs)
        total = data.get("totalRecords")
        if total is not None and len(all_records) >= total:
            break
        page_index += 1
    return all_records

def build_base_map_from_config(records: list) -> dict:
    base_map = {}
    for r in records:
        aid = r.get("alarmId")
        base = r.get("alarmTriggerParameter") or r.get("alarmTagName") or r.get("telemetryTagName")
        if aid and base:
            base_map[aid] = base.lower()
    return base_map

def fetch_iocard_parts(token: str, device_id: int) -> list:
    url = API_BASE + IOCARD_ENDPOINT_TEMPLATE.format(device_id=device_id)
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    resp = requests.get(url, headers=headers, timeout=15)
    resp.raise_for_status()
    data = resp.json() or {}
    parts = []
    for c in data.get("sccioCardConfigs", []):
        io_name = (c.get("name") or "").strip().lower()
        for p in c.get("partNumberConfig", []) or []:
            tag_name = (p.get("tagName") or p.get("tagId") or "").strip().lower()
            friendly = (p.get("friendlyName") or "").strip().lower()
            param_code = (p.get("parameterType") or {}).get("parameterCode")
            # canonical base tag: io_name + '_' + tag_name (if tag_name exists)
            base_tag = None
            if io_name and tag_name:
                base_tag = f"{io_name}_{tag_name}"
            elif io_name and friendly:
                # fallback to friendly name if tagName missing
                norm_friendly = re.sub(r'[^a-z0-9_]', '', friendly.replace(" ", "_"))
                base_tag = f"{io_name}_{norm_friendly}"
            parts.append({
                "io_name": io_name,
                "tag_name": tag_name,
                "friendly": friendly,
                "parameterCode": param_code,
                "base_tag": base_tag
            })
    return parts

def parameter_code_to_alarmid(param_code: str) -> str:
    if not param_code:
        return None
    m = re.search(r'U[_\-]?AQ[_\-]?0*([0-9]+)', param_code, flags=re.I)
    if m:
        num = m.group(1).zfill(5)
        return f"AQ{num}"
    return None

def parse_controller_dump_tags(dump_text: str) -> set:
    tags = set()
    if not dump_text:
        return tags
    for m in re.finditer(r'\b([a-z0-9_]+)_(hh|h|ll|l|comm|to)\b', dump_text, flags=re.I):
        tags.add(m.group(0).lower())
        tags.add(m.group(1).lower())
    for m in re.finditer(r'\b([a-z0-9_]{6,})\b', dump_text, flags=re.I):
        tags.add(m.group(1).lower())
    return tags

def enrich_base_map_with_iocard(base_map: dict, iocard_parts: list, static_list: list) -> dict:
    # 1) parameterCode exact mapping
    for p in iocard_parts:
        aid = parameter_code_to_alarmid(p.get("parameterCode"))
        if aid and p.get("base_tag"):
            base_map.setdefault(aid, p["base_tag"])

    # prepare candidate base tags and friendly tokens
    candidates = []
    for p in iocard_parts:
        if p.get("base_tag"):
            candidates.append(p["base_tag"])
        if p.get("friendly"):
            candidates.append(p["friendly"])
        if p.get("tag_name"):
            candidates.append(p["tag_name"])
    candidates = sorted({c for c in candidates if c})

    # 2) fuzzy/substring match for remaining static alarms
    for aid, name in static_list:
        if aid in base_map:
            continue
        norm = re.sub(r'[^a-z0-9_]', '', name.lower().replace(" ", "_"))
        # substring match first
        subs = [c for c in candidates if norm in c]
        if not subs:
            subs = get_close_matches(norm, candidates, n=2, cutoff=0.6)
        if subs:
            base_map.setdefault(aid, subs[0])
    return base_map

def enrich_base_map_with_dump(base_map: dict, dump_tags: set, static_list: list) -> dict:
    # fallback: try to match normalized static names to dump tokens
    dump_list = sorted(dump_tags)
    for aid, name in static_list:
        if aid in base_map:
            continue
        norm = re.sub(r'[^a-z0-9_]', '', name.lower().replace(" ", "_"))
        candidates = [t for t in dump_list if norm in t]
        if not candidates:
            candidates = get_close_matches(norm, dump_list, n=2, cutoff=0.6)
        if candidates:
            base_map.setdefault(aid, candidates[0])
    return base_map

def build_controller_format(alarm_id: str, alarm_name: str, base_map: dict, leave_blank_if_missing: bool = True):
    suffix = get_suffix_from_name(alarm_name)
    base_tag = base_map.get(alarm_id)
    if base_tag:
        return base_tag, base_tag + suffix
    if leave_blank_if_missing:
        return "", ""
    base_norm = re.sub(r'[^a-z0-9_]', '', alarm_name.lower().replace(" ", "_"))
    return "", base_norm + suffix

# ---------------- MAIN ----------------
def main():
    print("Fetching alarm configuration for device", DEVICE_ID)
    configs = fetch_all_alarm_configurations(API_TOKEN, DEVICE_ID)
    print(f"Fetched {len(configs)} configuration records")

    base_map = build_base_map_from_config(configs)
    print(f"Base tags found in config: {len(base_map)}")

    # enrich from IO card API
    try:
        iocard_parts = fetch_iocard_parts(API_TOKEN, DEVICE_ID)
        print(f"Fetched {len(iocard_parts)} IO card parts")
        base_map = enrich_base_map_with_iocard(base_map, iocard_parts, STATIC_ALARM_LIST)
        print("Enriched base_map with IO card data")
    except Exception as e:
        print("IO card enrichment failed:", str(e))

    # optional: controller dump fallback
    if CONTROLLER_DUMP_FILE:
        try:
            with open(CONTROLLER_DUMP_FILE, "r", encoding="utf-8") as f:
                dump_text = f.read()
            dump_tags = parse_controller_dump_tags(dump_text)
            base_map = enrich_base_map_with_dump(base_map, dump_tags, STATIC_ALARM_LIST)
            print(f"Enriched base_map with controller dump tokens ({len(dump_tags)} tokens)")
        except FileNotFoundError:
            print("Controller dump file not found; skipping dump enrichment")

    # build final rows
    rows = []
    for aid, aname in STATIC_ALARM_LIST:
        base_tag, controller_format = build_controller_format(aid, aname, base_map, leave_blank_if_missing=True)
        rows.append({
            "Alarm ID": aid,
            "Alarm Name": aname,
            "alarmTriggerParameter": base_tag or "",
            "Controller Format": controller_format or ""
        })

    # print table
    print("\n===== Mapping (AlarmId, Name, alarmTriggerParameter, Controller Format) =====")
    print(f"{'Alarm ID':<10} | {'Alarm Name':<70} | {'alarmTriggerParameter':<45} | {'Controller Format':<60}")
    print("-" * 190)
    for r in rows:
        print(f"{r['Alarm ID']:<10} | {r['Alarm Name']:<70} | {r['alarmTriggerParameter']:<45} | {r['Controller Format']:<60}")

    # save CSV
    filename = f"alarm_config_mapping_{DEVICE_ID}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Alarm ID", "Alarm Name", "alarmTriggerParameter", "Controller Format"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved mapping CSV: {filename}")

if __name__ == "__main__":
    main()
