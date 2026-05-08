"""Decode blind preference labels using the response ID map.

After the evaluator fills in "C" or "D" in the labeling spreadsheet, run this
script to decode which experiment was preferred per row and produce summary
statistics.

Usage:
    python scripts/unblind_preferences.py \\
        --labeled results/Experiment3_gpt5_vs_exp2_human_labeling.xlsx \\
        --map results/Experiment3_response_id_map.json \\
        --output results/Experiment3_unblinded_preferences.xlsx
"""

import argparse
import json
from collections import Counter
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill


def unblind(labeled_path: Path, map_path: Path, output_path: Path) -> None:
    map_data = json.loads(map_path.read_text())
    metadata = map_data["metadata"]
    row_map: dict[int, dict] = {r["row_id"]: r for r in map_data["rows"]}

    wb_in = openpyxl.load_workbook(labeled_path)
    ws_in = wb_in["Labeling"]

    wb_out = openpyxl.Workbook()
    ws_out = wb_out.active
    ws_out.title = "Unblinded"

    header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)
    exp2_fill = PatternFill(start_color="DDEEFF", end_color="DDEEFF", fill_type="solid")
    exp3_fill = PatternFill(start_color="DFFFDF", end_color="DFFFDF", fill_type="solid")
    skipped_fill = PatternFill(start_color="FFEEEE", end_color="FFEEEE", fill_type="solid")

    headers = [
        "row_id",
        "user_input",
        "Response C",
        "Response D",
        "Preferred (C or D)",
        "Preferred Experiment",
        "Notes",
    ]
    for col_idx, h in enumerate(headers, 1):
        cell = ws_out.cell(1, col_idx, h)
        cell.fill = header_fill
        cell.font = header_font

    preference_counts: Counter = Counter()
    skipped = 0

    for row in ws_in.iter_rows(min_row=2, values_only=True):
        row_id, user_input, resp_c, resp_d, preferred = row[:5]
        if row_id is None:
            continue

        row_id = int(row_id)
        preferred = str(preferred or "").strip().upper()
        row_info = row_map.get(row_id, {})

        if preferred == "C":
            preferred_experiment = row_info.get("col_c_experiment", "")
            notes = ""
            preference_counts[preferred_experiment] += 1
        elif preferred == "D":
            preferred_experiment = row_info.get("col_d_experiment", "")
            notes = ""
            preference_counts[preferred_experiment] += 1
        else:
            preferred_experiment = ""
            notes = "No preference recorded" if not preferred else f"Unrecognised value: {preferred!r}"
            skipped += 1

        ws_out.append([row_id, user_input, resp_c, resp_d, preferred, preferred_experiment, notes])

        if preferred_experiment == "experiment2":
            ws_out.cell(ws_out.max_row, 6).fill = exp2_fill
        elif preferred_experiment == "experiment3":
            ws_out.cell(ws_out.max_row, 6).fill = exp3_fill
        elif notes:
            ws_out.cell(ws_out.max_row, 6).fill = skipped_fill

    # Summary sheet
    ws_sum = wb_out.create_sheet("Summary")
    total_labeled = sum(preference_counts.values())

    ws_sum.append(["Experiment 3 Preference Analysis"])
    ws_sum.cell(1, 1).font = Font(bold=True, size=14)
    ws_sum.append([])
    ws_sum.append(["Metadata"])
    ws_sum.cell(ws_sum.max_row, 1).font = Font(bold=True)
    ws_sum.append(["Experiment 2", metadata.get("experiment2_label", "experiment2")])
    ws_sum.append(["Experiment 3", metadata.get("experiment3_label", "experiment3")])
    ws_sum.append(["Eval ID", metadata.get("eval_id_experiment3", "")])
    ws_sum.append(["Map created at", metadata.get("created_at", "")])
    ws_sum.append([])
    ws_sum.append(["Results"])
    ws_sum.cell(ws_sum.max_row, 1).font = Font(bold=True)
    ws_sum.append(["Experiment", "Count", "Percentage"])
    for cell in ws_sum[ws_sum.max_row]:
        cell.font = Font(bold=True)

    for exp, count in sorted(preference_counts.items()):
        pct = f"{100 * count / total_labeled:.1f}%" if total_labeled else "0%"
        ws_sum.append([exp, count, pct])

    ws_sum.append([])
    ws_sum.append(["Total labeled", total_labeled])
    ws_sum.append(["Skipped / no preference", skipped])

    ws_sum.column_dimensions["A"].width = 30
    ws_sum.column_dimensions["B"].width = 12
    ws_sum.column_dimensions["C"].width = 14

    # Column widths for main sheet
    ws_out.column_dimensions["A"].width = 8
    ws_out.column_dimensions["B"].width = 40
    ws_out.column_dimensions["C"].width = 50
    ws_out.column_dimensions["D"].width = 50
    ws_out.column_dimensions["E"].width = 20
    ws_out.column_dimensions["F"].width = 22
    ws_out.column_dimensions["G"].width = 28

    for row in ws_out.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb_out.save(output_path)

    print(f"Unblinded results saved to {output_path}")
    print(f"\nSummary:")
    print(f"  Total labeled: {total_labeled}")
    print(f"  Skipped / no preference: {skipped}")
    for exp, count in sorted(preference_counts.items()):
        pct = f"{100 * count / total_labeled:.1f}%" if total_labeled else "0%"
        print(f"  {exp}: {count} ({pct})")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--labeled", required=True, help="Path to labeled xlsx (with C/D preferences filled in)")
    parser.add_argument("--map", required=True, help="Path to response ID map JSON")
    parser.add_argument(
        "--output",
        default="results/Experiment3_unblinded_preferences.xlsx",
        help="Output xlsx path",
    )
    args = parser.parse_args()

    unblind(Path(args.labeled), Path(args.map), Path(args.output))


if __name__ == "__main__":
    main()
