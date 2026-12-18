#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
