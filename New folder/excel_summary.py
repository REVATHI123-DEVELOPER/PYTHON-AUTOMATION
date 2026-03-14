import pandas as pd
import xlsxwriter

def generate_excel_summary(results_file="results.csv", output_file="ACM_Alarm_Validation.xlsx"):
    # Load the results CSV
    df = pd.read_csv(results_file, header=None, names=[
        "Row", "Tag", "Value", "Limit", "Persistence", "OffDelay", "Expected", "Actual"
    ])

    # Pivot to get one row per Tag with Pass/Fail per alarm state
    summary = {}
    for _, row in df.iterrows():
        tag = row["Tag"]
        expected = row["Expected"]
        actual = row["Actual"]
        status = "Pass" if expected == actual else "Fail"
        if tag not in summary:
            summary[tag] = {}
        summary[tag][expected] = status

    # Define all possible alarm states
    alarm_states = ["High High", "Low Low", "High Low", "Low High", "Active", "Resolved", "Normal"]

    # Prepare data for Excel
    excel_data = []
    for tag, states in summary.items():
        row = [tag]
        for state in alarm_states:
            row.append(states.get(state, ""))
        excel_data.append(row)

    # Create Excel file
    workbook = xlsxwriter.Workbook(output_file)
    worksheet = workbook.add_worksheet("ACM Results")

    # Formats
    header_format = workbook.add_format({'bold': True, 'bg_color': '#D9E1F2', 'border': 1})
    pass_format = workbook.add_format({'bg_color': '#C6EFCE', 'font_color': '#006100', 'border': 1})
    fail_format = workbook.add_format({'bg_color': '#FFC7CE', 'font_color': '#9C0006', 'border': 1})
    default_format = workbook.add_format({'border': 1})

    # Write headers
    headers = ["Parameter"] + alarm_states
    for col, header in enumerate(headers):
        worksheet.write(0, col, header, header_format)

    # Write data
    for row_idx, row in enumerate(excel_data, start=1):
        for col_idx, cell in enumerate(row):
            if cell == "Pass":
                fmt = pass_format
            elif cell == "Fail":
                fmt = fail_format
            else:
                fmt = default_format
            if pd.isna(cell) or cell in ["NaN", "nan", "inf", "INF"]:
                 worksheet.write(row_idx, col_idx, "", fmt)
            else:
                 worksheet.write(row_idx, col_idx, cell, fmt)

    worksheet.set_column(0, len(headers) - 1, 15)
    workbook.close()
    print(f"✅ Excel summary saved to: {output_file}")

# --- Run the script ---
if __name__ == "__main__":
    generate_excel_summary()
