"""Build a blind randomized A/B labeling spreadsheet for human preference evaluation.

Compares:
  - Experiment 2 (gpt-5-nano model, January prompts) — loaded from the baseline xlsx
  - Experiment 3 (gpt-5 model, same January prompts) — loaded from the promptfoo eval DB

The only variable between the two experiments is model strength, making this a
fair apples-to-apples comparison.

Each row randomly assigns which experiment appears in column C vs column D.
A separate JSON map file records the true mapping for later unblinding.

Usage:
    python scripts/build_labeling_xlsx.py \\
        --eval-id eval-cpr-2026-05-01T20:01:43 \\
        [--baseline results/Baseline_Experiment_For_Human_Labeling.xlsx] \\
        [--db ~/.promptfoo/promptfoo.db] \\
        [--output results/Experiment3_gpt5_vs_nano_human_labeling.xlsx] \\
        [--map results/Experiment3_response_id_map.json]

The map file (--map) must be kept secret from the evaluator until labeling
is complete. It encodes which experiment is in each column per row.
"""

import argparse
import hashlib
import json
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

PROMPTFOO_DB = Path.home() / ".promptfoo" / "promptfoo.db"
BASELINE_XLSX = Path("results/Baseline_Experiment_For_Human_Labeling.xlsx")
SEED = 42


def strip_raw_json(text: str) -> str:
    return re.sub(r"<!-- RAW_JSON:.+?-->", "", text or "", flags=re.DOTALL).strip()


def extract_raw_json(text: str) -> dict | None:
    """Extract and parse the embedded RAW_JSON payload from model output, if present."""
    match = re.search(r"<!-- RAW_JSON:(.+?)-->", text or "", flags=re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1))
        except json.JSONDecodeError:
            return None
    return None


def extract_classification_summary(text: str) -> str:
    """Return a short classification line from the RAW_JSON, e.g. 'Wills & Trusts > Probate (3.53)'."""
    data = extract_raw_json(text)
    if not data:
        return ""
    labels = data.get("labels") or []
    if not labels:
        return ""
    top = labels[0]
    label = top.get("label", "")
    conf = top.get("confidence")
    if conf is not None:
        return f"[Classification: {label} ({conf:.2f})]"
    return f"[Classification: {label}]"


def build_response_cell(full_output: str) -> str:
    """Combine classification header + follow-up questions with inline classification.
    
    Format:
        [Classification: Wills & Trusts > Probate (3.53)]
        
        Follow-up Questions:
        Q1: Are you looking to... | Wills & Trusts > Probate
        Q2: Do you have... | Wills & Trusts > Probate
        
    Or if no follow-up questions:
        [Classification: Wills & Trusts > Probate (3.53)]
        
        (No follow-up questions) | Wills & Trusts > Probate
    """
    classification_header = extract_classification_summary(full_output)
    followup_with_classification = extract_followup_questions_with_classification(full_output)
    if classification_header:
        return f"{classification_header}\n\n{followup_with_classification}"
    return followup_with_classification


def extract_classification_label(text: str) -> str:
    """Extract just the category label from the classification summary, e.g. 'Wills & Trusts > Probate'."""
    data = extract_raw_json(text)
    if not data:
        return ""
    labels = data.get("labels") or []
    if not labels:
        return ""
    return labels[0].get("label", "")


def extract_followup_questions_with_classification(full_output: str) -> str:
    """Extract follow-up questions and append classification to each.
    
    Format for each question: "Q1: [question text] | [Classification: Category]"
    If no follow-up questions, shows: "(No follow-up questions) | [Classification: Category]"
    """
    text = strip_raw_json(full_output)
    classification_label = extract_classification_label(full_output)
    
    match = re.search(r"Follow-up Questions:(.*)", text, re.DOTALL)
    if match:
        questions_section = match.group(1).strip()
        # Split by Q1:, Q2:, etc. and add classification to each
        lines = []
        for line in questions_section.split('\n'):
            line = line.strip()
            if line and re.match(r'^Q\d+:', line):
                if classification_label:
                    lines.append(f"{line} | {classification_label}")
                else:
                    lines.append(line)
            elif line:
                lines.append(line)
        return "Follow-up Questions:\n" + "\n".join(lines)
    elif "(No follow-up questions)" in text:
        if classification_label:
            return f"(No follow-up questions) | {classification_label}"
        return "(No follow-up questions)"
    return text.strip()


def extract_followup_questions(full_output: str) -> str:
    """Extract only the follow-up questions section from model output (without classification inline)."""
    text = strip_raw_json(full_output)
    match = re.search(r"Follow-up Questions:(.*)", text, re.DOTALL)
    if match:
        return ("Follow-up Questions:" + match.group(1)).strip()
    elif "(No follow-up questions)" in text:
        return "(No follow-up questions)"
    return text.strip()


def make_response_id(seed: int, row_id: int, experiment: str) -> str:
    """Generate a deterministic, neutral 8-char hex ID for a response.

    The ID encodes no information about which experiment produced the response —
    it exists only to allow the unblind script to correlate labeled rows back to
    specific responses in the map file.
    """
    key = f"{seed}:{row_id}:{experiment}"
    return "R-" + hashlib.sha256(key.encode()).hexdigest()[:8].upper()


def exp2_in_col_c(row_id: int, seed: int) -> bool:
    """Return True if experiment2 should be placed in column C for this row."""
    h = int(hashlib.sha256(f"{seed}:assign:{row_id}".encode()).hexdigest(), 16)
    return (h % 2) == 0


def load_baseline_classifications(db_path: Path) -> dict[int, str]:
    """Load baseline classifications from the January 2026 eval (eval-zLQ-2026-01-19T17:49:00).
    
    Returns {row_id: "Category Label"} for all 416 rows.
    This allows us to show classification even when the baseline only stored question text.
    """
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(
            """
            SELECT test_idx, json_extract(response, '$.output') AS output
            FROM eval_results
            WHERE eval_id = 'eval-zLQ-2026-01-19T17:49:00'
            ORDER BY test_idx
            """,
        ).fetchall()
        result = {}
        for test_idx, output in rows:
            if output:
                # Extract the category from "Classification:\n  - Category (...)\n  - ..."
                match = re.search(r"Classification:\s*\n\s*-\s*(.+?)\s*\(", output)
                if match:
                    result[test_idx + 1] = match.group(1).strip()
        return result
    finally:
        conn.close()


def build_baseline_response_cell(full_output: str, classification_label: str = "") -> str:
    """Build response cell for baseline data (which may not have RAW_JSON).
    
    Falls back to provided classification_label if not found in output.
    """
    text = strip_raw_json(full_output)
    
    # Try to extract questions with inline classification if output has RAW_JSON
    if "RAW_JSON" in full_output:
        return build_response_cell(full_output)
    
    # For plain text, manually add classification to no-questions case
    if "(No follow-up questions)" in text:
        if classification_label:
            return f"(No follow-up questions) | {classification_label}"
        return "(No follow-up questions)"
    
    # If there are questions, append classification to each question line
    if "Follow-up Questions:" in text:
        lines = []
        for line in text.split('\n'):
            if re.match(r'^Q\d+:', line.strip()):
                if classification_label:
                    lines.append(f"{line.strip()} | {classification_label}")
                else:
                    lines.append(line)
            else:
                lines.append(line)
        return "\n".join(lines)
    
    return text.strip()


def load_baseline(path: Path, db_path: Path) -> dict[int, tuple[str, str]]:
    """Load baseline xlsx with classifications from DB.
    
    Returns {row_id: (user_input, experiment2_response_with_classification)}.
    
    The baseline sheet has columns: row_id | user_input | experiment2_questions
    (experiment2 = gpt-5-nano model, January prompts).
    Classifications are pulled from the baseline eval in the DB.
    """
    classifications = load_baseline_classifications(db_path)
    
    wb = openpyxl.load_workbook(path)
    ws = wb["baseline_vs_experiment2"]
    result: dict[int, tuple[str, str]] = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        row_id, user_input, exp2_q = row[:3]
        if row_id is not None:
            row_id_int = int(row_id)
            classification = classifications.get(row_id_int, "")
            cell_text = build_baseline_response_cell(exp2_q or "", classification)
            result[row_id_int] = (user_input or "", cell_text)
    return result


def load_gpt5_results(db_path: Path, eval_id: str) -> dict[int, str]:
    """Load gpt-5 eval results. Returns {row_id: response_with_classification}."""
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(
            """
            SELECT test_idx, json_extract(response, '$.output') AS output
            FROM eval_results
            WHERE eval_id = ?
            ORDER BY test_idx
            """,
            (eval_id,),
        ).fetchall()
        return {test_idx + 1: build_response_cell(output or "") for test_idx, output in rows}
    finally:
        conn.close()


def build_labeling_xlsx(
    baseline_path: Path,
    db_path: Path,
    eval_id: str,
    output_path: Path,
    map_path: Path,
) -> None:
    print(f"Loading baseline from {baseline_path}...")
    baseline = load_baseline(baseline_path, db_path)

    print(f"Loading gpt-5 results from {db_path} (eval: {eval_id})...")
    gpt5_results = load_gpt5_results(db_path, eval_id)

    print(f"Baseline rows: {len(baseline)}, GPT-5 results: {len(gpt5_results)}")

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Labeling"

    header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)
    pending_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")

    headers = ["row_id", "user_input", "Response C", "Response D", "Preferred (C or D)"]
    for col_idx, h in enumerate(headers, 1):
        cell = ws.cell(1, col_idx, h)
        cell.fill = header_fill
        cell.font = header_font

    map_rows = []
    missing_count = 0

    for row_id in sorted(baseline.keys()):
        user_input, exp2_q = baseline[row_id]
        gpt5_q = gpt5_results.get(row_id)

        exp2_id = make_response_id(SEED, row_id, "experiment2")
        gpt5_id = make_response_id(SEED, row_id, "experiment3")

        place_exp2_in_c = exp2_in_col_c(row_id, SEED)

        if gpt5_q is None:
            gpt5_q = "[PENDING — eval not yet complete for this row]"
            missing_count += 1

        if place_exp2_in_c:
            col_c_text, col_d_text = exp2_q, gpt5_q
            col_c_id, col_d_id = exp2_id, gpt5_id
            col_c_experiment, col_d_experiment = "experiment2", "experiment3"
        else:
            col_c_text, col_d_text = gpt5_q, exp2_q
            col_c_id, col_d_id = gpt5_id, exp2_id
            col_c_experiment, col_d_experiment = "experiment3", "experiment2"

        ws.append([row_id, user_input, col_c_text, col_d_text, ""])

        if "[PENDING" in col_c_text or "[PENDING" in col_d_text:
            for col_idx in [3, 4]:
                ws.cell(ws.max_row, col_idx).fill = pending_fill

        map_rows.append(
            {
                "row_id": row_id,
                "col_c_id": col_c_id,
                "col_c_experiment": col_c_experiment,
                "col_d_id": col_d_id,
                "col_d_experiment": col_d_experiment,
            }
        )

    ws.column_dimensions["A"].width = 8
    ws.column_dimensions["B"].width = 45
    ws.column_dimensions["C"].width = 55
    ws.column_dimensions["D"].width = 55
    ws.column_dimensions["E"].width = 22

    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    print(f"Labeling spreadsheet saved to {output_path}")
    if missing_count:
        print(f"  ⚠  {missing_count} rows are PENDING (eval not yet complete)")

    map_data = {
        "metadata": {
            "created_at": datetime.now(timezone.utc).isoformat(),
            "seed": SEED,
            "eval_id_experiment3": eval_id,
            "baseline_xlsx": str(baseline_path),
            "experiment2_label": "Experiment 2 (gpt-5-nano model, January prompts)",
            "experiment3_label": "Experiment 3 (gpt-5 model, same January prompts)",
            "description": (
                "Map for unblinding preference labels. "
                "DO NOT share with evaluator before labeling is complete."
            ),
        },
        "rows": map_rows,
    }
    map_path.parent.mkdir(parents=True, exist_ok=True)
    map_path.write_text(json.dumps(map_data, indent=2))
    print(f"Map file saved to {map_path}")
    print(f"\nTotal rows: {len(map_rows)} ({len(map_rows) - missing_count} complete, {missing_count} pending)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--baseline", default=str(BASELINE_XLSX), help="Path to baseline xlsx")
    parser.add_argument("--eval-id", required=True, help="Promptfoo eval ID for the gpt-5 experiment")
    parser.add_argument("--db", default=str(PROMPTFOO_DB), help="Path to promptfoo.db")
    parser.add_argument(
        "--output",
        default="results/Experiment3_gpt5_vs_nano_human_labeling.xlsx",
        help="Output labeling xlsx path",
    )
    parser.add_argument(
        "--map",
        default="results/Experiment3_response_id_map.json",
        help="Output map JSON path (keep secret from evaluator)",
    )
    args = parser.parse_args()

    build_labeling_xlsx(
        baseline_path=Path(args.baseline),
        db_path=Path(args.db),
        eval_id=args.eval_id,
        output_path=Path(args.output),
        map_path=Path(args.map),
    )


if __name__ == "__main__":
    main()
