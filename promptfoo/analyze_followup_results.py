"""
Analyze the results from the follow-up question experiment (followup_fact_experiment.yaml).

Reads the promptfoo JSON output and generates:
  1. An XLSX file with per-scenario details + aggregate sheets
  2. A printed text summary

Usage:
    cd /home/quinten/fetch
    source .venv/bin/activate
    python promptfoo/analyze_followup_results.py results/followup_fact_results.json
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

try:
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:
    print("Installing openpyxl...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "openpyxl", "-q"])
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter


def _parse_output(output_str: str) -> dict:
    """Extract JSON from promptfoo output (handles RAW_JSON wrapper or plain JSON)."""
    if not output_str:
        return {}
    raw = output_str
    try:
        import re
        m = re.search(r"<!-- RAW_JSON:(.+?)-->", raw, re.DOTALL)
        if m:
            raw = m.group(1)
        raw = raw.strip()
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.lower().startswith("json"):
                raw = raw[4:]
        raw = raw.strip().rstrip("`").strip()
        return json.loads(raw)
    except Exception:
        return {}


def _get_metric_score(result: dict, metric_name: str) -> float | None:
    """Get score for a named metric from a test result."""
    for assert_res in result.get("assertPassCount", []):
        pass  # not the right structure

    # Try gradingResult
    grading = result.get("gradingResult", {})
    if grading:
        for comp in grading.get("componentResults", []):
            if comp.get("assertion", {}).get("metric") == metric_name:
                return comp.get("score")
    return None


def load_results(json_path: Path) -> dict:
    with open(json_path) as f:
        return json.load(f)


def extract_rows(data: dict) -> list[dict]:
    """Flatten promptfoo results into a list of per-test rows."""
    rows = []

    results_list = data.get("results", {}).get("results", data.get("results", []))
    if isinstance(results_list, dict):
        results_list = results_list.get("results", [])

    for test_result in results_list:
        vars_ = test_result.get("vars", {})
        output_str = test_result.get("response", {}).get("output", "")
        # Also check metadata.raw_json (more reliable in DB exports)
        metadata_raw = test_result.get("response", {}).get("metadata", {}) or {}
        raw_json_str = metadata_raw.get("raw_json", "")
        provider_data = _parse_output(raw_json_str or output_str)

        grading = test_result.get("gradingResult", {})
        # PromptFoo stores metric scores in namedScores (top-level on the result)
        named_scores = test_result.get("namedScores", {}) or {}
        # Fallback: try componentResults if namedScores is empty
        if not named_scores:
            for comp in grading.get("componentResults", []):
                metric = comp.get("assertion", {}).get("metric", "")
                if metric:
                    named_scores[metric] = comp.get("score")

        component_scores: dict[str, float | None] = named_scores
        component_reasons: dict[str, str] = {}
        for comp in grading.get("componentResults", []):
            metric = comp.get("assertion", {}).get("metric", "") or comp.get("metric", "")
            if metric:
                component_reasons[metric] = comp.get("reason", "")

        row = {
            "scenario_id": vars_.get("scenario_id", ""),
            "swap_pair": vars_.get("swap_pair", ""),
            "direction": vars_.get("direction", ""),
            "opening_query": vars_.get("opening_query", ""),
            "initial_category": vars_.get("initial_category", ""),
            "initial_subcategory": vars_.get("initial_subcategory", ""),
            "final_category": vars_.get("final_category", ""),
            "final_subcategory": vars_.get("final_subcategory", ""),
            "hidden_fact": vars_.get("hidden_fact", ""),
            "fact_as_answer": vars_.get("fact_as_answer", ""),
            "relevant_question_topic": vars_.get("relevant_question_topic", ""),
            # Provider output
            "initial_top_label": provider_data.get("initial_top_label", ""),
            "initial_labels_all": "; ".join(
                f"{l.get('label','')} ({l.get('confidence',0):.2f})"
                for l in (provider_data.get("initial_labels") or [])
            ),
            "num_followup_questions": len(provider_data.get("follow_up_questions") or []),
            "followup_questions_text": "\n".join(
                f"Q{i+1}: {q.get('question','')}"
                for i, q in enumerate(provider_data.get("follow_up_questions") or [])
            ),
            "question_matched": provider_data.get("question_matched", False),
            "matched_question": provider_data.get("matched_question") or "",
            "matched_question_index": provider_data.get("matched_question_index"),
            "final_top_label": provider_data.get("final_top_label") or "",
            "final_labels_all": "; ".join(
                f"{l.get('label','')} ({l.get('confidence',0):.2f})"
                for l in (provider_data.get("final_labels") or [])
            ) if provider_data.get("final_labels") else "",
            "provider_error": provider_data.get("error") or "",
            # Metrics - prefer direct provider output booleans over grading scores
            "initial_correct": 1 if provider_data.get("initial_category_correct") else 0,
            "initial_subcategory_correct": 1 if provider_data.get("initial_subcategory_correct") else 0,
            "question_coverage": 1 if provider_data.get("question_matched") else 0,
            "final_correct_when_matched": (
                1 if provider_data.get("final_category_correct") else 0
            ) if provider_data.get("question_matched") else None,
            "final_subcategory_correct": (
                1 if provider_data.get("final_subcategory_correct") else 0
            ) if provider_data.get("question_matched") else None,
            "classification_changed": (
                1 if (
                    provider_data.get("initial_top_label", "").split(" > ")[0].lower().strip()
                    != (provider_data.get("final_top_label") or "").split(" > ")[0].lower().strip()
                    and provider_data.get("final_top_label")
                ) else 0
            ) if provider_data.get("question_matched") else None,
            "initial_correct_reason": component_reasons.get("initial_correct", ""),
            "question_coverage_reason": component_reasons.get("question_coverage", ""),
            "final_correct_reason": component_reasons.get("final_correct_when_matched", ""),
            "classification_changed_reason": component_reasons.get("classification_changed", ""),
        }
        rows.append(row)

    return rows


def compute_aggregate(rows: list[dict]) -> dict:
    """Compute overall and per-swap-pair aggregates."""
    total = len(rows)
    if total == 0:
        return {}

    def safe_mean(values):
        vs = [v for v in values if v is not None]
        return sum(vs) / len(vs) if vs else None

    def pct(num, den):
        return (num / den * 100) if den > 0 else None

    errors = sum(1 for r in rows if r["provider_error"])
    initial_correct = [r["initial_correct"] for r in rows]
    question_matched = [r["question_matched"] for r in rows]

    # Only scenarios where a question was matched
    matched_rows = [r for r in rows if r["question_matched"]]
    final_correct = [r["final_correct_when_matched"] for r in matched_rows]
    changed = [r["classification_changed"] for r in matched_rows]

    # Scenarios where initial was WRONG (these benefit most from follow-ups)
    initially_wrong = [r for r in rows if r["initial_correct"] == 0]
    matched_when_initially_wrong = [r for r in initially_wrong if r["question_matched"]]
    final_correct_when_initially_wrong = [
        r["final_correct_when_matched"] for r in matched_when_initially_wrong
    ]

    overall = {
        "total_scenarios": total,
        "errors": errors,
        "initial_correct_pct": pct(sum(v for v in initial_correct if v), total),
        "question_coverage_pct": pct(sum(1 for v in question_matched if v), total),
        "scenarios_with_match": len(matched_rows),
        "final_correct_pct_when_matched": safe_mean(final_correct) * 100 if safe_mean(final_correct) is not None else None,
        "classification_changed_pct_when_matched": safe_mean(changed) * 100 if safe_mean(changed) is not None else None,
        "initially_wrong_count": len(initially_wrong),
        "matched_when_initially_wrong": len(matched_when_initially_wrong),
        "final_correct_pct_when_initially_wrong_and_matched": safe_mean(final_correct_when_initially_wrong) * 100 if safe_mean(final_correct_when_initially_wrong) is not None else None,
    }

    # Per swap-pair breakdown
    by_pair: dict[str, list] = defaultdict(list)
    for r in rows:
        by_pair[r["swap_pair"]].append(r)

    pair_stats = []
    for pair_name, pair_rows in sorted(by_pair.items()):
        n = len(pair_rows)
        m_rows = [r for r in pair_rows if r["question_matched"]]
        pair_stats.append({
            "swap_pair": pair_name,
            "count": n,
            "initial_correct_pct": pct(sum(1 for r in pair_rows if r["initial_correct"]), n),
            "question_coverage_pct": pct(len(m_rows), n),
            "final_correct_pct_when_matched": (safe_mean([r["final_correct_when_matched"] for r in m_rows]) * 100) if m_rows and safe_mean([r["final_correct_when_matched"] for r in m_rows]) is not None else None,
            "classification_changed_pct": (safe_mean([r["classification_changed"] for r in m_rows]) * 100) if m_rows and safe_mean([r["classification_changed"] for r in m_rows]) is not None else None,
        })

    return {"overall": overall, "by_pair": pair_stats}


def error_analysis(rows: list[dict]) -> list[dict]:
    """Identify and categorize failure cases."""
    errors = []
    for r in rows:
        issues = []
        if r["provider_error"]:
            issues.append(f"API/provider error: {r['provider_error'][:100]}")
        if r["initial_correct"] == 0:
            issues.append(f"Initial misclassification: got '{r['initial_top_label']}', expected '{r['initial_category']}'")
        if r["initial_correct"] == 1 and not r["question_matched"]:
            issues.append("Initial correct but no relevant follow-up question generated (no improvement opportunity)")
        if r["initial_correct"] == 0 and not r["question_matched"]:
            issues.append("Initial wrong AND no relevant question: classification could not be improved")
        if r["question_matched"] and r["final_correct_when_matched"] == 0:
            issues.append(f"Question matched but final still wrong: got '{r['final_top_label']}', expected '{r['final_category']}'")
        if issues:
            errors.append({
                "scenario_id": r["scenario_id"],
                "swap_pair": r["swap_pair"],
                "opening_query": r["opening_query"][:120],
                "hidden_fact": r["hidden_fact"][:100],
                "issue_count": len(issues),
                "issues": "\n".join(issues),
            })
    return errors


def _style_header(ws, row: int, fill_color: str = "2F4858"):
    """Bold + white text + colored background for header row."""
    fill = PatternFill("solid", fgColor=fill_color)
    font = Font(bold=True, color="FFFFFF")
    for cell in ws[row]:
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(wrap_text=True, vertical="top")


def _auto_width(ws, max_width: int = 60):
    for col_cells in ws.columns:
        col_letter = get_column_letter(col_cells[0].column)
        max_len = max(
            (len(str(cell.value or "")) for cell in col_cells), default=10
        )
        ws.column_dimensions[col_letter].width = min(max_len + 2, max_width)


def _add_outcome_matrix(ws, rows: list[dict]):
    """4-way outcome breakdown: (initial correct/wrong) × (question matched/not)."""
    green = PatternFill("solid", fgColor="C6EFCE")
    red = PatternFill("solid", fgColor="FFC7CE")
    yellow = PatternFill("solid", fgColor="FFEB9C")
    blue = PatternFill("solid", fgColor="DDEBF7")
    white_font = Font(bold=True, color="FFFFFF")

    ws.append(["4-WAY OUTCOME MATRIX", "", ""])
    ws.append(["", "Question matched (FETCH asked relevant Q)", "No question match"])
    ws.append([
        "Initial CORRECT",
        "Preserved (best case) OR Degraded",
        "Missed opportunity — FETCH didn't ask, no harm done",
    ])
    ws.append([
        "Initial WRONG",
        "Rescued (FETCH improved) OR Still wrong",
        "Double failure — wrong + no relevant question",
    ])

    ws.append([])
    ws.append(["Outcome Category", "Count", "% of Total", "Description"])

    total = len(rows)
    cats = [
        ("✅ Correct & Preserved",
         sum(1 for r in rows if r["question_matched"] and r["initial_correct"] and r["final_correct_when_matched"]),
         "Initial correct, follow-up matched, still correct"),
        ("⚠️  Correct & Degraded",
         sum(1 for r in rows if r["question_matched"] and r["initial_correct"] and r["final_correct_when_matched"] == 0),
         "Initial correct, follow-up matched, final WRONG (regression)"),
        ("🔧 Wrong & Rescued",
         sum(1 for r in rows if r["question_matched"] and not r["initial_correct"] and r["final_correct_when_matched"]),
         "Initial wrong, follow-up matched, final correct (improvement!)"),
        ("❌ Wrong & Not rescued",
         sum(1 for r in rows if r["question_matched"] and not r["initial_correct"] and not r["final_correct_when_matched"]),
         "Initial wrong, follow-up matched, still wrong"),
        ("✅ Correct, no match needed",
         sum(1 for r in rows if not r["question_matched"] and r["initial_correct"]),
         "Initial correct, no matching question (FETCH didn't ask — no harm)"),
        ("❌ Wrong, no match at all",
         sum(1 for r in rows if not r["question_matched"] and not r["initial_correct"]),
         "Initial wrong, no relevant question generated (worst case)"),
    ]
    fills = [green, red, green, red, blue, red]
    for (label, count, desc), fill in zip(cats, fills):
        row_idx = ws.max_row + 1
        ws.append([label, count, f"{count/total*100:.1f}%", desc])
        for cell in ws[row_idx]:
            cell.fill = fill
            cell.alignment = Alignment(wrap_text=True, vertical="top")

    ws.column_dimensions["A"].width = 35
    ws.column_dimensions["B"].width = 10
    ws.column_dimensions["C"].width = 12
    ws.column_dimensions["D"].width = 65


def _add_direction_breakdown(ws, rows: list[dict]):
    """Per swap-pair, per-direction breakdown."""
    from collections import defaultdict
    by_pair_dir: dict = defaultdict(list)
    for r in rows:
        key = (r["swap_pair"], r["direction"])
        by_pair_dir[key].append(r)

    headers = [
        "Swap Pair", "Direction", "N",
        "Initial Correct", "Initial Correct %",
        "Q Matched", "Q Coverage %",
        "Final Correct (matched)", "Final Correct % (matched)",
        "Rescued (wrong→right)", "Degraded (right→wrong)",
    ]
    ws.append(headers)
    from openpyxl.styles import Alignment, Font, PatternFill
    fill = PatternFill("solid", fgColor="2F4858")
    font = Font(bold=True, color="FFFFFF")
    for cell in ws[1]:
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(wrap_text=True, vertical="top")

    for (pair, direction), group in sorted(by_pair_dir.items()):
        n = len(group)
        init_n = sum(1 for r in group if r["initial_correct"])
        matched = [r for r in group if r["question_matched"]]
        m_n = len(matched)
        final_n = sum(1 for r in matched if r["final_correct_when_matched"])
        rescued = sum(1 for r in matched if not r["initial_correct"] and r["final_correct_when_matched"])
        degraded = sum(1 for r in matched if r["initial_correct"] and not r["final_correct_when_matched"])
        ws.append([
            pair, direction, n,
            init_n, f"{init_n/n*100:.1f}%",
            m_n, f"{m_n/n*100:.1f}%",
            final_n, f"{final_n/m_n*100:.1f}%" if m_n else "N/A",
            rescued, degraded,
        ])

    for col_cells in ws.columns:
        col_letter = get_column_letter(col_cells[0].column)
        max_len = max((len(str(c.value or "")) for c in col_cells), default=10)
        ws.column_dimensions[col_letter].width = min(max_len + 2, 40)


def write_xlsx(rows: list[dict], aggregate: dict, error_rows: list[dict], output_path: Path):
    wb = openpyxl.Workbook()

    # ── Sheet 1: Per-scenario details ──────────────────────────────────
    ws1 = wb.active
    ws1.title = "Scenario Details"

    detail_cols = [
        "scenario_id", "swap_pair", "direction",
        "opening_query", "initial_category", "initial_subcategory",
        "final_category", "final_subcategory", "hidden_fact",
        "initial_top_label", "initial_correct",
        "num_followup_questions", "followup_questions_text",
        "question_matched", "matched_question",
        "final_top_label", "final_correct_when_matched",
        "classification_changed",
        "provider_error",
    ]
    ws1.append(detail_cols)
    _style_header(ws1, 1)
    for r in rows:
        ws1.append([r.get(c, "") for c in detail_cols])

    # Color-code key columns
    green = PatternFill("solid", fgColor="C6EFCE")
    red = PatternFill("solid", fgColor="FFC7CE")
    yellow = PatternFill("solid", fgColor="FFEB9C")
    for ws1_row in ws1.iter_rows(min_row=2, max_row=ws1.max_row):
        row_data = {detail_cols[i]: ws1_row[i].value for i in range(len(detail_cols))}
        for cell in ws1_row:
            col_name = detail_cols[cell.column - 1] if cell.column <= len(detail_cols) else ""
            if col_name == "initial_correct":
                cell.fill = green if cell.value == 1 else (red if cell.value == 0 else PatternFill())
            elif col_name == "question_matched":
                cell.fill = green if cell.value else yellow
            elif col_name == "final_correct_when_matched":
                if cell.value == 1:
                    cell.fill = green
                elif cell.value == 0:
                    cell.fill = red
            cell.alignment = Alignment(wrap_text=True, vertical="top")

    ws1.freeze_panes = "A2"
    ws1.row_dimensions[1].height = 30
    _auto_width(ws1)

    # ── Sheet 2: Aggregate summary ──────────────────────────────────────
    ws2 = wb.create_sheet("Aggregate Summary")
    overall = aggregate.get("overall", {})

    def fmt(v):
        if v is None:
            return "N/A"
        if isinstance(v, float):
            return f"{v:.1f}%"
        return str(v)

    summary_rows = [
        ["Metric", "Value", "Notes"],
        ["Total scenarios", fmt(overall.get("total_scenarios")), ""],
        ["Provider errors", fmt(overall.get("errors")), "Scenarios with API/provider errors"],
        ["", "", ""],
        ["=== INITIAL CLASSIFICATION ===", "", ""],
        ["Initial classification correct", fmt(overall.get("initial_correct_pct")), "% of scenarios where initial label matches expected category"],
        ["", "", ""],
        ["=== FOLLOW-UP QUESTION COVERAGE ===", "", ""],
        ["Question coverage (matched)", fmt(overall.get("question_coverage_pct")), "% of scenarios where FETCH generated a question relevant to the hidden fact"],
        ["Scenarios with matching question", fmt(overall.get("scenarios_with_match")), "Count"],
        ["", "", ""],
        ["=== CLASSIFICATION IMPROVEMENT ===", "", ""],
        ["Final correct (when question matched)", fmt(overall.get("final_correct_pct_when_matched")), "% of matched scenarios where final classification is correct after providing the fact"],
        ["Classification changed at top level", fmt(overall.get("classification_changed_pct_when_matched")), "% of matched scenarios where the top-level category changed"],
        ["", "", ""],
        ["=== IMPACT ON INITIALLY-WRONG CASES ===", "", ""],
        ["Initially incorrect scenarios", fmt(overall.get("initially_wrong_count")), "Scenarios where initial classification was wrong"],
        ["Matched + initially wrong", fmt(overall.get("matched_when_initially_wrong")), "Subset where a relevant question was also generated"],
        ["Final correct for initially-wrong + matched", fmt(overall.get("final_correct_pct_when_initially_wrong_and_matched")), "% that were correctly re-classified after the follow-up answer"],
    ]

    for sr in summary_rows:
        ws2.append(sr)
    _style_header(ws2, 1)
    _style_header(ws2, 5, "4472C4")
    _style_header(ws2, 8, "4472C4")
    _style_header(ws2, 12, "4472C4")
    _style_header(ws2, 16, "4472C4")
    ws2.column_dimensions["A"].width = 50
    ws2.column_dimensions["B"].width = 15
    ws2.column_dimensions["C"].width = 70

    # ── Sheet 3: Per-pair breakdown ─────────────────────────────────────
    ws3 = wb.create_sheet("Pair Breakdown")
    pair_cols = [
        "swap_pair", "count",
        "initial_correct_pct", "question_coverage_pct",
        "final_correct_pct_when_matched", "classification_changed_pct",
    ]
    pair_headers = [
        "Swap Pair", "Count",
        "Initial Correct %", "Question Coverage %",
        "Final Correct % (when matched)", "Classification Changed %",
    ]
    ws3.append(pair_headers)
    _style_header(ws3, 1)
    for ps in aggregate.get("by_pair", []):
        ws3.append([
            ps.get("swap_pair", ""),
            ps.get("count", ""),
            f"{ps['initial_correct_pct']:.1f}" if ps.get("initial_correct_pct") is not None else "N/A",
            f"{ps['question_coverage_pct']:.1f}" if ps.get("question_coverage_pct") is not None else "N/A",
            f"{ps['final_correct_pct_when_matched']:.1f}" if ps.get("final_correct_pct_when_matched") is not None else "N/A",
            f"{ps['classification_changed_pct']:.1f}" if ps.get("classification_changed_pct") is not None else "N/A",
        ])
    _auto_width(ws3)

    # ── Sheet 4: Error analysis ─────────────────────────────────────────
    ws4 = wb.create_sheet("Error Analysis")
    err_cols = ["scenario_id", "swap_pair", "opening_query", "hidden_fact", "issue_count", "issues"]
    err_headers = ["Scenario ID", "Swap Pair", "Opening Query", "Hidden Fact", "Issue Count", "Issues"]
    ws4.append(err_headers)
    _style_header(ws4, 1, "C00000")
    for er in error_rows:
        ws4.append([er.get(c, "") for c in err_cols])
        ws4.row_dimensions[ws4.max_row].height = max(40, er.get("issue_count", 1) * 20)
    for cell in ws4["F"][1:]:
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    _auto_width(ws4)

    wb.save(output_path)
    print(f"XLSX written to: {output_path}")

    # ── Sheet 5: Outcome matrix (detailed 4-way breakdown) ─────────────
    ws5 = wb.create_sheet("Outcome Matrix")
    _add_outcome_matrix(ws5, rows)

    # ── Sheet 6: Direction breakdown ───────────────────────────────────
    ws6 = wb.create_sheet("Direction Breakdown")
    _add_direction_breakdown(ws6, rows)

    wb.save(output_path)
    print(f"XLSX written to: {output_path}")


def print_summary(aggregate: dict, error_rows: list[dict], total: int):
    overall = aggregate.get("overall", {})

    def fmt(v, suffix=""):
        if v is None:
            return "N/A"
        if isinstance(v, float):
            return f"{v:.1f}{suffix}"
        return f"{v}{suffix}"

    print("\n" + "=" * 70)
    print("FOLLOW-UP QUESTION EXPERIMENT — RESULTS SUMMARY")
    print("=" * 70)
    print(f"\nTotal scenarios:          {fmt(overall.get('total_scenarios'))}")
    print(f"Provider errors:          {fmt(overall.get('errors'))}")
    print()
    print("── INITIAL CLASSIFICATION ──────────────────────────────────────")
    print(f"Initial correct:          {fmt(overall.get('initial_correct_pct'), '%')}")
    print()
    print("── FOLLOW-UP QUESTION COVERAGE ─────────────────────────────────")
    print(f"Question coverage:        {fmt(overall.get('question_coverage_pct'), '%')}  "
          f"(n={fmt(overall.get('scenarios_with_match'))} scenarios)")
    print()
    print("── CLASSIFICATION IMPROVEMENT (matched scenarios) ───────────────")
    print(f"Final correct (matched):  {fmt(overall.get('final_correct_pct_when_matched'), '%')}")
    print(f"Label changed (matched):  {fmt(overall.get('classification_changed_pct_when_matched'), '%')}")
    print()
    print("── IMPACT ON INITIALLY-WRONG CASES ─────────────────────────────")
    initially_wrong = overall.get("initially_wrong_count", 0)
    matched_wrong = overall.get("matched_when_initially_wrong", 0)
    final_correct_wrong_matched = overall.get("final_correct_pct_when_initially_wrong_and_matched")
    print(f"Initially wrong:          {fmt(initially_wrong)}")
    print(f"  → got a relevant Q:     {fmt(matched_wrong)}  ({fmt(matched_wrong/initially_wrong*100 if initially_wrong else None, '%')} coverage)")
    print(f"  → then correct:         {fmt(final_correct_wrong_matched, '%')}")
    print()
    print("── ERROR ANALYSIS ───────────────────────────────────────────────")
    print(f"Total problematic scenarios: {len(error_rows)}")

    from collections import Counter
    issue_types: Counter = Counter()
    for er in error_rows:
        for line in er["issues"].split("\n"):
            if line.strip():
                issue_types[line.strip().split(":")[0]] += 1
    for issue_type, count in issue_types.most_common():
        print(f"  {issue_type}: {count}")

    print()
    print("── PER-PAIR BREAKDOWN ───────────────────────────────────────────")
    for ps in aggregate.get("by_pair", []):
        pair = ps.get("swap_pair", "")
        n = ps.get("count", 0)
        ic = ps.get("initial_correct_pct")
        qc = ps.get("question_coverage_pct")
        fc = ps.get("final_correct_pct_when_matched")
        print(
            f"  {pair:<30} n={n:3d}  "
            f"init={fmt(ic,'%'):8}  "
            f"cover={fmt(qc,'%'):8}  "
            f"final={fmt(fc,'%'):8}"
        )

    print("\n" + "=" * 70)


def main():
    if len(sys.argv) < 2:
        # Default path
        json_path = Path("/home/quinten/fetch/results/followup_fact_results.json")
    else:
        json_path = Path(sys.argv[1])

    if not json_path.exists():
        print(f"ERROR: Results file not found: {json_path}")
        sys.exit(1)

    output_xlsx = json_path.parent / (json_path.stem + "_analysis.xlsx")

    print(f"Loading results from: {json_path}")
    data = load_results(json_path)

    rows = extract_rows(data)
    print(f"Extracted {len(rows)} test rows")

    aggregate = compute_aggregate(rows)
    error_rows = error_analysis(rows)

    write_xlsx(rows, aggregate, error_rows, output_xlsx)
    print_summary(aggregate, error_rows, len(rows))

    return output_xlsx


if __name__ == "__main__":
    main()
