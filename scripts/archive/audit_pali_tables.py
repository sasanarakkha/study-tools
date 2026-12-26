"""
Scan Pāli grammar tables in specified directories and report patterns and anomalies.
"""

import os
import re
from pathlib import Path
from tools.printer import printer as pr

# Directories to scan
DIRS = {
    "advanced": "docs/6-pali-class/advanced/",
    "suttas": "docs/6-pali-class/suttas/",
    "sbs": "docs/6-pali-class/sbs-per-analysis/"
}

REPORT_PATH = "audit_report.txt"

def is_table_line(line):
    return line.strip().startswith("|") and line.strip().endswith("|")

def get_column_count(line):
    return line.strip().count("|") - 1

def analyze_file(file_path, dir_type):
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    tables = []
    current_table = []
    in_table = False

    for i, line in enumerate(lines):
        if is_table_line(line):
            if not in_table:
                in_table = True
                current_table = []
            current_table.append((i + 1, line.strip()))
        else:
            if in_table:
                in_table = False
                tables.append(current_table)
                current_table = []
    
    if in_table:
        tables.append(current_table)

    file_results = {
        "path": file_path,
        "dir_type": dir_type,
        "table_count": len(tables),
        "anomalies": [],
        "tables_info": []
    }

    for table in tables:
        info = {
            "start_line": table[0][0],
            "end_line": table[-1][0],
            "row_count": len(table),
            "column_counts": [get_column_count(row[1]) for row in table],
            "has_divider": any("---" in row[1] for row in table),
            "translation_found": False,
            "sentence_found": False
        }

        unique_cols = set(info["column_counts"])
        if len(unique_cols) > 1:
            file_results["anomalies"].append(f"Inconsistent columns at lines {info['start_line']}-{info['end_line']}: {unique_cols}")

        # Check patterns
        if dir_type == "advanced":
            # Advanced often has section labels and empty rows
            pass 
        elif dir_type == "sbs" or dir_type == "suttas":
            # Check for bold translation in last row
            last_row = table[-1][1]
            if "**" in last_row:
                info["translation_found"] = True
        
        file_results["tables_info"].append(info)

    return file_results

def main():
    pr.tic()
    pr.yellow_title("Starting Pāli Table Audit")
    
    all_results = []
    
    for dir_label, dir_path in DIRS.items():
        pr.cyan_tmr(f"Scanning {dir_label}...")
        path = Path(dir_path)
        if not path.exists():
            pr.no(f"Directory not found: {dir_path}")
            continue
            
        files = list(path.glob("*.md"))
        pr.yes(len(files))
        
        for file in files:
            res = analyze_file(str(file), dir_label)
            all_results.append(res)

    # Write report
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("Pāli Table Audit Report\n")
        f.write("=======================\n\n")
        
        file_count_per_dir = {}
        total_tables = 0
        all_anomalies = []

        for res in all_results:
            d = res["dir_type"]
            file_count_per_dir[d] = file_count_per_dir.get(d, 0) + 1
            total_tables += res["table_count"]
            if res["anomalies"]:
                all_anomalies.append((res["path"], res["anomalies"]))

        f.write(f"Total files: {len(all_results)}\n")
        for d, count in file_count_per_dir.items():
            f.write(f"  {d}: {count}\n")
        f.write(f"Total tables: {total_tables}\n\n")

        if all_anomalies:
            f.write("Anomalies Found:\n")
            f.write("----------------\n")
            for path, anomalies in all_anomalies:
                f.write(f"File: {path}\n")
                for a in anomalies:
                    f.write(f"  - {a}\n")
                f.write("\n")
        else:
            f.write("No structural anomalies found.\n\n")

        f.write("Detailed File Info:\n")
        f.write("-------------------\n")
        for res in all_results:
            f.write(f"{res['path']} ({res['dir_type']}): {res['table_count']} tables\n")
            for i, info in enumerate(res["tables_info"]):
                f.write(f"  Table {i+1}: lines {info['start_line']}-{info['end_line']}, {info['row_count']} rows, cols: {set(info['column_counts'])}\n")

    pr.green(f"Audit report written to {REPORT_PATH}")
    pr.toc()

if __name__ == "__main__":
    main()
