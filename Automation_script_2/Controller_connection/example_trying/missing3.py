#!/usr/bin/env python3
"""
map_alarms_no_missing_column.py

Generates alarm -> controller-format mappings without a "Missing Parameters" column.
Behavior:
 - Uses IO-card `name` directly as runtime prefix (no alias table).
 - Prefers config alarmTriggerParameter -> controller dump outputs -> io_card candidates -> fuzzy matches.
 - Produces CSV with columns:
     Alarm ID, Alarm Name, alarmTriggerParameter, Controller Format, Source
"""

import os
import re
import sys
import json
import csv
import socket
import argparse
import requests
from datetime import datetime
from difflib import get_close_matches

# ---------------- CONFIG ----------------
API_BASE = "https://bigbangapi-staging-app.azurewebsites.net"
DEVICE_ID = 5218
API_TOKEN = "<YOUR_API_TOKEN_HERE>"

CONFIG_ENDPOINT = "/api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId"
IOCARD_ENDPOINT_TEMPLATE = "/api/v1/scc/iocardconfig/getioCardConfigMasterData/{device_id}/0"
PAGE_SIZE = 100
CACHE_DIR = "cache"
OUTPUT_DIR = "outputs"
OVERRIDES_DIR = "overrides"
CONTROLLER_DUMP_FILE = "controller_dump.txt"

# ---------------- PART -> TAGNAME MAPPING ----------------
PART_TO_TAGNAMES = {
    "ackumen sensor board": [
        "ph_probe","orp","corrosion_probe_1","corrosion_probe_2","rtd","rtd_corrosion",
        "rtd_toroidal","analog_in_1","analog_in_2","analog_in_3","analog_in_4",
        "analog_op_1","analog_op_2","electrode_conductivity","toroidal_conductivity",
        "counter_1","counter_2"
    ],
    "ackumen fluorometer": [
        "fluorometer_ch_1","fluorometer_ch_2","turbidity","cellfouling",
        "ch1_customratio","ch2_customratio","ch1_backgroundvalue","ch2_backgroundvalue",
        "fExtWaterTemperature"
    ],
    "ackumen relay board": ["relay1","relay2","relay3","relay4","relay5","relay6","relay7","relay8"],
    "sd1": ["main_board_temp","weight_sensor_adc"],
    "sd2": ["main_board_temp","weight_sensor_adc"],
    "sd3": ["main_board_temp","weight_sensor_adc"],
    "sd4": ["main_board_temp","weight_sensor_adc"],
    "sd5": ["main_board_temp","weight_sensor_adc"],
    "sd6": ["main_board_temp","weight_sensor_adc"],
    "standard i/o_91": ["ph_probe"],
    "standard i/o_92": ["orp"],
    "standard i/o_93": ["rtd","electrode_conductivity"],
    "standard i/o_95": ["relay1","relay2","relay3","relay4","relay5","relay6","contactor"],
    "standard i/o_96": [
        "counter_1","counter_2","analog_op_1","analog_op_2","analog_in_1","analog_in_2",
        "analog_in_3","analog_in_4","analog_op_3","analog_op_4","digital_in_3","digital_in_4"
    ],
    "oxisure": ["free_halogen","ph","cond","orp","temp"],
    "mild steel corrosion": ["corrosion_probe_1"],
    "cu corrosion": ["corrosion_probe_2"],
    "envision_sensor_board": [
        "ph_probe","orp","corrosion_probe_1","corrosion_probe_2","rtd","rtd_corrosion",
        "rtd_toroidal","analog_in_1","analog_in_2","analog_in_3","analog_in_4",
        "analog_op_1","analog_op_2","electrode_conductivity","toroidal_conductivity",
        "counter_1","counter_2"
    ],
    "envision_fluorometer": ["fluorometer_ch_1","fluorometer_ch_2","turbidity","cellfouling"],
    "envision_relay_board": ["relay1","relay2","relay3","relay4","relay5","relay6","relay7","relay8"],
    "std_io": [
        "ph_probe","orp","rtd","electrode_conductivity","relay1","relay2","relay3","relay4",
        "relay5","relay6","contactor","counter_1","counter_2","analog_op_1","analog_op_2",
        "analog_in_1","analog_in_2","analog_in_3","analog_in_4","analog_op_3","analog_op_4",
        "digital_in_3","digital_in_4"
    ],
}

# ---------------- STATIC ALARM LIST ----------------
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
    if not alarm_name:
        return ""
    n = alarm_name.lower()
    n = re.sub(r'[^a-z0-9\s]', ' ', n)
    if re.search(r'\b(hh|high[\s_-]*high|highhigh)\b', n):
        return "_hh"
    if re.search(r'\b(ll|low[\s_-]*low|lowlow)\b', n):
        return "_ll"
    if re.search(r'\b(h|high|high[\s_-]*limit|above\s+high)\b', n):
        return "_h"
    if re.search(r'\b(l|low|low[\s_-]*limit|below\s+low)\b', n):
        return "_l"
    if re.search(r'\b(timeout|time\s*out)\b', n):
        return "_to"
    if re.search(r'\b(comm|communication|error|sensor\s*error)\b', n):
        return "_comm"
    return ""

def join_prefix_tag(prefix: str, tag: str) -> str:
    if not prefix:
        return tag
    if not tag:
        return prefix
    p = prefix.strip().lower()
    t = tag.strip().lower()
    if t == p:
        return p
    if t.startswith(p + "_"):
        return t
    if re.match(rf'^{re.escape(p)}[_\d]', t):
        return t
    return f"{p}_{t}"

def ensure_hostname_resolves(hostname: str) -> bool:
    try:
        socket.gethostbyname(hostname)
        return True
    except Exception:
        return False

def parameter_code_to_alarmid(param_code: str) -> str:
    if not param_code:
        return None
    m = re.search(r'U[_\-]?AQ[_\-]?0*([0-9]+)', param_code, flags=re.I)
    if m:
        num = m.group(1).zfill(5)
        return f"AQ{num}"
    return None

def log_candidates(device_id, cand_map, path=None):
    lines = []
    for cand, info in cand_map.items():
        lines.append(f"{cand} | io={info['io']} | tag={info['tag']}")
    out = "\n".join(lines)
    if path:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(out)
    else:
        print("[candidates]\n" + (out[:4000] if out else ""))

# ---------------- CONTROLLER DUMP PARSER ----------------
def parse_controller_dump_tags(dump_text: str):
    tokens = set()
    prefixes = set()
    outputs_map = {}
    if not dump_text:
        return tokens, prefixes, outputs_map
    text = dump_text.replace('\r\n', '\n').replace('\r', '\n')
    for line in text.splitlines():
        m_out = re.search(r'([, ]([a-z0-9_]+(?:,[a-z0-9_]+)*))\s*$', line, flags=re.I)
        if m_out:
            raw = m_out.group(1)
            out_tokens = [t.strip().lower() for t in re.split(r'[,\s]+', raw) if t.strip()]
            m_name = re.search(r'^\s*([a-z0-9_]+(?:_[a-z0-9_]+)*)', line, flags=re.I)
            alarm_name = m_name.group(1).lower() if m_name else None
            if alarm_name:
                outputs_map.setdefault(alarm_name, []).extend(out_tokens)
            for t in out_tokens:
                tokens.add(t)
                if '_' in t:
                    prefixes.add(t.split('_', 1)[0])
    for m in re.finditer(r'\b([a-z0-9_]+)_(hh|h|ll|l|comm|to)\b', text, flags=re.I):
        tok = m.group(0).lower()
        tokens.add(tok)
        prefixes.add(m.group(1).lower())
    for m in re.finditer(r'\b([a-z0-9]+_[a-z0-9_]{2,})\b', text, flags=re.I):
        tok = m.group(1).lower()
        tokens.add(tok)
        if '_' in tok:
            prefixes.add(tok.split('_', 1)[0])
    for m in re.finditer(r'\b([a-z0-9_]{4,})\b', text, flags=re.I):
        tokens.add(m.group(1).lower())
    return tokens, prefixes, outputs_map

# ---------------- BUILD CANDIDATES & ENRICH ----------------
def build_candidates_from_iocard(iocard_json):
    part_map = {p.get("id"): (p.get("partNumberTag") or p.get("name") or "").strip().lower()
                for p in iocard_json.get("partNumbers", [])}
    candidates = []
    for c in iocard_json.get("sccioCardConfigs", []):
        io_name_raw = (c.get("name") or "").strip().lower()
        node_addr = str(c.get("nodeAddress") or "").strip()
        part_tag = part_map.get(c.get("partNumberId"), "")
        taglist = []
        if part_tag and part_tag in PART_TO_TAGNAMES:
            taglist = PART_TO_TAGNAMES[part_tag]
        elif io_name_raw and io_name_raw in PART_TO_TAGNAMES:
            taglist = PART_TO_TAGNAMES[io_name_raw]
        for t in taglist:
            tnorm = t.lower()
            candidates.append((join_prefix_tag(io_name_raw, tnorm), io_name_raw, tnorm))
            if node_addr:
                candidates.append((join_prefix_tag(f"{io_name_raw}{node_addr}", tnorm), io_name_raw, tnorm))
                candidates.append((join_prefix_tag(f"{io_name_raw}_{node_addr}", tnorm), io_name_raw, tnorm))
        for pconf in c.get("partNumberConfig", []) or []:
            tag_name = (pconf.get("tagName") or pconf.get("tagId") or "").strip().lower()
            friendly = (pconf.get("friendlyName") or "").strip().lower()
            if tag_name:
                candidates.append((join_prefix_tag(io_name_raw, tag_name), io_name_raw, tag_name))
                candidates.append((tag_name, "", tag_name))
            if friendly:
                norm_f = re.sub(r'[^a-z0-9_]', '', friendly.replace(" ", "_"))
                candidates.append((join_prefix_tag(io_name_raw, norm_f), io_name_raw, norm_f))
                candidates.append((norm_f, "", norm_f))
    cand_map = {}
    for cand, io, tag in candidates:
        if cand not in cand_map:
            cand_map[cand] = {"io": io, "tag": tag}
    return cand_map

def enrich_base_map(base_map, iocard_json, dump_tokens=None, dump_outputs_map=None, device_id=None):
    cand_map = build_candidates_from_iocard(iocard_json)
    if device_id:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        log_candidates(device_id, cand_map, path=os.path.join(OUTPUT_DIR, f"candidates_{device_id}.txt"))
    else:
        log_candidates(None, cand_map)
    for c in iocard_json.get("sccioCardConfigs", []):
        io_name_raw = (c.get("name") or "").strip().lower()
        for pconf in c.get("partNumberConfig", []) or []:
            param_code = (pconf.get("parameterType") or {}).get("parameterCode")
            aid = parameter_code_to_alarmid(param_code)
            tag_name = (pconf.get("tagName") or pconf.get("tagId") or "").strip().lower()
            if aid and tag_name:
                base_map.setdefault(aid, join_prefix_tag(io_name_raw, tag_name))
    for aid, name in STATIC_ALARM_LIST:
        if aid in base_map:
            continue
        norm = re.sub(r'[^a-z0-9_]', '', name.lower().replace(" ", "_"))
        if dump_outputs_map:
            found = False
            for alarm_name_in_dump, outs in dump_outputs_map.items():
                for t in outs:
                    if norm == t or t.endswith(f"_{norm}") or norm in t:
                        base_map.setdefault(aid, t)
                        found = True
                        break
                if found:
                    break
    return base_map, cand_map

# ---------------- API fetchers ----------------
def fetch_all_alarm_configurations(device_id: int, page_size: int = PAGE_SIZE) -> list:
    host = API_BASE.replace("https://", "").split("/")[0]
    if not ensure_hostname_resolves(host):
        raise RuntimeError(f"DNS resolution failed for {host}; ensure network access.")
    url = API_BASE + CONFIG_ENDPOINT
    headers = {"Authorization": f"Bearer {API_TOKEN}", "Content-Type": "application/json"}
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
        resp = requests.post(url, headers=headers, json=payload, timeout=20)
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

def fetch_iocard_master(device_id: int) -> dict:
    host = API_BASE.replace("https://", "").split("/")[0]
    if not ensure_hostname_resolves(host):
        raise RuntimeError(f"DNS resolution failed for {host}; ensure network access.")
    url = API_BASE + IOCARD_ENDPOINT_TEMPLATE.format(device_id=device_id)
    headers = {"Authorization": f"Bearer {API_TOKEN}", "Content-Type": "application/json"}
    resp = requests.get(url, headers=headers, timeout=20)
    resp.raise_for_status()
    return resp.json() or {}

# ---------------- I/O helpers ----------------
def ensure_dirs():
    os.makedirs(CACHE_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(OVERRIDES_DIR, exist_ok=True)

def load_cached_json(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None

def save_cached_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def load_overrides(device_id):
    path = os.path.join(OVERRIDES_DIR, f"overrides_{device_id}.json")
    return load_cached_json(path) or {}

def save_csv(device_id, rows):
    filename = os.path.join(OUTPUT_DIR, f"alarm_config_mapping_{device_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Alarm ID", "Alarm Name", "alarmTriggerParameter", "Controller Format", "Source"], quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(rows)
    print(f"[out] Saved mapping CSV: {filename}")

def build_controller_format(alarm_id: str, alarm_name: str, base_map: dict, leave_blank_if_missing: bool = True):
    suffix = get_suffix_from_name(alarm_name)
    base_tag = (base_map.get(alarm_id) or "").strip().lower()
    if base_tag:
        if suffix and not base_tag.endswith(suffix):
            return base_tag, base_tag + suffix
        return base_tag, base_tag
    if leave_blank_if_missing:
        return "", ""
    return "", ""

# ---------------- MAIN PROCESS ----------------
def process_device(device_id: int, controller_dump_file: str = None, dry_run: bool = False):
    ensure_dirs()
    print(f"[run] Processing device {device_id}")

    cfg_cache = os.path.join(CACHE_DIR, f"configs_{device_id}.json")
    iocard_cache = os.path.join(CACHE_DIR, f"iocard_{device_id}.json")

    configs = None
    try:
        configs = fetch_all_alarm_configurations(device_id)
        save_cached_json(cfg_cache, configs)
        print(f"[api] Fetched {len(configs)} alarm configuration records")
    except Exception as e:
        print(f"[warn] Failed to fetch alarm configs: {e}")
        configs = load_cached_json(cfg_cache) or []
        print(f"[cache] Loaded {len(configs)} cached config records")

    base_map = {r.get("alarmId"): (r.get("alarmTriggerParameter") or r.get("alarmTagName") or r.get("telemetryTagName") or "").lower() for r in configs if r.get("alarmId")}
    print(f"[map] Base tags from config: {len(base_map)}")

    iocard_json = None
    try:
        iocard_json = fetch_iocard_master(device_id)
        save_cached_json(iocard_cache, iocard_json)
        print(f"[api] Fetched IO card master data")
    except Exception as e:
        print(f"[warn] Failed to fetch IO card master: {e}")
        iocard_json = load_cached_json(iocard_cache) or {}
        print(f"[cache] Loaded IO card cache entries")

    dump_tokens = set()
    dump_prefixes = set()
    dump_outputs_map = {}
    if controller_dump_file and os.path.exists(controller_dump_file):
        with open(controller_dump_file, "r", encoding="utf-8") as f:
            dump_text = f.read()
        dump_tokens, dump_prefixes, dump_outputs_map = parse_controller_dump_tags(dump_text)
        print(f"[dump] Parsed {len(dump_tokens)} tokens and {len(dump_prefixes)} prefixes from controller dump")

    # prefer dump tokens over config tag-only values (if config tag has no underscore)
    for aid, cfg_tag in list(base_map.items()):
        if cfg_tag and "_" not in cfg_tag and dump_tokens:
            matches = [t for t in dump_tokens if t.endswith(f"_{cfg_tag}")]
            if matches:
                base_map[aid] = matches[0]

    base_map, cand_map = enrich_base_map(base_map, iocard_json, dump_tokens=dump_tokens, dump_outputs_map=dump_outputs_map, device_id=device_id)
    print(f"[map] Enriched base_map; total keys now: {len(base_map)}")

    overrides = load_overrides(device_id)
    if overrides:
        for aid, base in overrides.items():
            base_map[aid] = base
        print(f"[overrides] Applied {len(overrides)} overrides")

    config_alarm_ids = {r.get("alarmId") for r in configs if r.get("alarmId")}
    rows = []
    for aid, aname in STATIC_ALARM_LIST:
        base_tag, controller_format = build_controller_format(aid, aname, base_map, leave_blank_if_missing=True)
        if aid in overrides:
            source = "override"
        elif aid in config_alarm_ids:
            source = "config"
        elif base_tag:
            source = "iocard_or_fuzzy"
        else:
            source = "not_found"

        rows.append({
            "Alarm ID": aid,
            "Alarm Name": aname,
            "alarmTriggerParameter": base_tag,
            "Controller Format": controller_format,
            "Source": source
        })

    if dry_run:
        review_file = os.path.join(OUTPUT_DIR, f"review_{device_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(review_file, "w", encoding="utf-8") as f:
            json.dump(rows, f, indent=2)
        print(f"[out] Dry run saved to {review_file}")
    else:
        save_csv(device_id, rows)

    return rows

# ---------------- ENTRYPOINT ----------------
def main():
    parser = argparse.ArgumentParser(description="Generate controller-format tags using IO-card name directly as prefix (no alias) and no Missing Parameters column")
    parser.add_argument("--device", type=int, default=DEVICE_ID, help="device id (overrides hardcoded default)")
    parser.add_argument("--dry", action="store_true", help="dry run: produce review JSON instead of CSV")
    parser.add_argument("--dump", type=str, default=CONTROLLER_DUMP_FILE, help="controller dump file path (optional)")
    args = parser.parse_args()

    try:
        process_device(args.device, controller_dump_file=args.dump, dry_run=args.dry)
    except Exception as e:
        print(f"[error] Processing failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
