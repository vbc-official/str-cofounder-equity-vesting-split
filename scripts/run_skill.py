#!/usr/bin/env python3
"""Python runner and input validator for str-cofounder-equity-vesting-split."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "383",
  "slug": "str-cofounder-equity-vesting-split",
  "title": "Fair Co-Founder Equity Splits, 4-Year Vesting, and 1-Year Cliffs",
  "description": "Designs equitable co-founder equity splits, standard 4-year vesting schedules with 1-year cliffs, acceleration clauses, and IP assignment safeguards to prevent dead equity.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Co-Founder Profiles",
      "detail": "Each founder's full-time vs part-time status, role (CEO/CTO/etc.), and start date."
    },
    {
      "field": "Pre-Incorporation Contributions",
      "detail": "Verified cash invested, working prototypes, patents, or customer contracts brought in."
    },
    {
      "field": "Compensation & Risk",
      "detail": "Salary foregone, personal guarantees, and full-time transition timeline."
    },
    {
      "field": "Jurisdiction & Entity Type",
      "detail": "Legal entity structure (e.g., Delaware C-Corp) and local tax election rules."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Score Forward-Looking Contribution Factors",
      "actions": [
        "Weight key value drivers: full-time commitment, technical/product build ownership, GTM/fundraising leadership, and domain edge.",
        "Separate cash or IP contributed at Day 0 (treat as a separate note or small premium) from ongoing 4-year execution."
      ]
    },
    {
      "stepTitle": "Negotiate and Stress-Test the Split",
      "actions": [
        "Test near-equal splits vs clear leadership splits and ensure every founder feels fairly incentivized for a 7-10 year journey.",
        "Avoid tiny 'symbolic' founder stakes (< 10%) for core full-time co-founders that create resentment."
      ]
    },
    {
      "stepTitle": "Set Standard Vesting and Repurchase Terms",
      "actions": [
        "Apply a 4-year vesting schedule with a 1-year (25%) cliff and 1/48th monthly vesting thereafter.",
        "Include company repurchase rights at original cost for unvested shares upon voluntary or involuntary departure."
      ]
    },
    {
      "stepTitle": "Define Acceleration and Deadlock Protections",
      "actions": [
        "Specify double-trigger acceleration (acquisition + termination without cause) rather than single-trigger.",
        "Establish clear board tie-breaker or buy-sell mechanisms if two 50/50 founders deadlock."
      ]
    },
    {
      "stepTitle": "Execute Legal Filings and 83(b) Deadlines",
      "actions": [
        "Ensure IP assignment agreements (PIIA) transfer all prior project code/assets to the company at incorporation.",
        "Track the strict 30-day calendar deadline for 83(b) tax filings with proof of certified mailing."
      ]
    }
  ],
  "rules": [
    "Standard Vesting: 25% vests at Month 12 (1-year cliff); 1/48th (2.083%) vests monthly from Month 13 to Month 48.",
    "Double-Trigger Acceleration: Requires (1) Change of Control AND (2) Involuntary termination without cause or resignation for good reason.",
    "83(b) Election Window: Must be postmarked within 30 calendar days of stock grant date (non-extendable)."
  ],
  "pitfalls": [
    "Granting 100% vested shares at incorporation, leaving a departed co-founder holding 30-50% dead equity.",
    "Splitting 50/50 without a deadlock resolution mechanism or clear CEO decision authority.",
    "Missing the 30-day 83(b) filing deadline, creating ordinary income tax bills on paper gains at the next priced round."
  ],
  "checklist": [
    "Co-founder contribution scorecard and agreed equity split summary",
    "Vesting schedule, cliff, and double-trigger acceleration term summary",
    "IP assignment and founder stock restriction checklist for legal counsel",
    "30-day 83(b) election filing tracker with deadline alerts"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
