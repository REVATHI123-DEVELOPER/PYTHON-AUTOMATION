import pandas as pd
import csv

INPUT_CSV = r"C:\Users\rbrungi\OneDrive - Buckman\Recordings\IOT_ALARMS_AUTOMATION\Automation_script_2\Controller_connection\example_trying\mapping_controller_tags.csv"
OUTPUT_XLSX = "expanded_mapping.xlsx"

def expand_mapping(path):
    expanded_rows = []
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
                expanded_rows.append({
                    "IOCardName": io_name,
                    "TagName": tag,
                    "Suffix": suffix
                })
    return expanded_rows

def main():
    rows = expand_mapping(INPUT_CSV)
    df = pd.DataFrame(rows)
    df.to_excel(OUTPUT_XLSX, index=False)
    print(f"[out] Saved Excel: {OUTPUT_XLSX} (rows={len(rows)})")

if __name__ == "__main__":
    main()
