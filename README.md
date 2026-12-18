# Fair Co-Founder Equity Splits, 4-Year Vesting, and 1-Year Cliffs (Chia cổ phần đồng sáng lập công bằng, lịch Vesting 4 năm và Cliff 1 năm)

> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-cofounder-equity-vesting-split` | **License:** MIT

- **EN:** Designs equitable co-founder equity splits, standard 4-year vesting schedules with 1-year cliffs, acceleration clauses, and IP assignment safeguards to prevent dead equity.
- **VI:** **Chia cổ phần đồng sáng lập công bằng, lịch Vesting 4 năm và Cliff 1 năm** - Thiết kế tỷ lệ chia cổ phần đồng sáng lập hợp lý, lịch trao quyền vesting 4 năm kèm cliff 1 năm, điều khoản gia tốc và cam kết chuyển giao sở hữu trí tuệ để tránh cổ phần chết.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Fair Co-Founder Equity Splits, 4-Year Vesting, and 1-Year Cliffs** (**Chia cổ phần đồng sáng lập công bằng, lịch Vesting 4 năm và Cliff 1 năm**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Incorporating a startup with two or more co-founders and setting initial ownership percentages.
- Restructuring an unbalanced early split or adding a late co-founder before raising outside capital.
- Drafting vesting, repurchase, and leaver terms to protect the company if a founder departs early.

**Sample Prompts (EN / VI):**
- *"Use `str-cofounder-equity-vesting-split` to execute Fair Co-Founder Equity Splits, 4-Year Vesting, and 1-Year Cliffs for my current project."*
- *"Áp dụng skill `str-cofounder-equity-vesting-split` (Chia cổ phần đồng sáng lập công bằng, lịch Vesting 4 năm và Cliff 1 năm) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Fair Co-Founder Equity Splits, 4-Year Vesting, and 1-Year Cliffs."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Price future execution, role commitment, and opportunity cost far higher than the initial idea alone.
- Apply 4-year vesting with a 1-year cliff equally to all co-founders so nobody walks away with unvested equity.
- File IRS Section 83(b) elections within 30 days of restricted stock issuance (US) to avoid massive tax liabilities.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Co-Founder Profiles** | Each founder's full-time vs part-time status, role (CEO/CTO/etc.), and start date. |
| **Pre-Incorporation Contributions** | Verified cash invested, working prototypes, patents, or customer contracts brought in. |
| **Compensation & Risk** | Salary foregone, personal guarantees, and full-time transition timeline. |
| **Jurisdiction & Entity Type** | Legal entity structure (e.g., Delaware C-Corp) and local tax election rules. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Co-Founder Profiles": "<Each founder's full-time vs part-time status, ro>",
  "Pre-Incorporation Contributions": "<Verified cash invested, working prototypes, pate>",
  "Compensation & Risk": "<Salary foregone, personal guarantees, and full-t>",
  "Jurisdiction & Entity Type": "<Legal entity structure (e.g., Delaware C-Corp) a>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Score Forward-Looking Contribution Factors
  - Weight key value drivers: full-time commitment, technical/product build ownership, GTM/fundraising leadership, and domain edge.
  - Separate cash or IP contributed at Day 0 (treat as a separate note or small premium) from ongoing 4-year execution.

### Step 2: Negotiate and Stress-Test the Split
  - Test near-equal splits vs clear leadership splits and ensure every founder feels fairly incentivized for a 7-10 year journey.
  - Avoid tiny 'symbolic' founder stakes (< 10%) for core full-time co-founders that create resentment.

### Step 3: Set Standard Vesting and Repurchase Terms
  - Apply a 4-year vesting schedule with a 1-year (25%) cliff and 1/48th monthly vesting thereafter.
  - Include company repurchase rights at original cost for unvested shares upon voluntary or involuntary departure.

### Step 4: Define Acceleration and Deadlock Protections
  - Specify double-trigger acceleration (acquisition + termination without cause) rather than single-trigger.
  - Establish clear board tie-breaker or buy-sell mechanisms if two 50/50 founders deadlock.

### Step 5: Execute Legal Filings and 83(b) Deadlines
  - Ensure IP assignment agreements (PIIA) transfer all prior project code/assets to the company at incorporation.
  - Track the strict 30-day calendar deadline for 83(b) tax filings with proof of certified mailing.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Standard Vesting: 25% vests at Month 12 (1-year cliff); 1/48th (2.083%) vests monthly from Month 13 to Month 48.
- Double-Trigger Acceleration: Requires (1) Change of Control AND (2) Involuntary termination without cause or resignation for good reason.
- 83(b) Election Window: Must be postmarked within 30 calendar days of stock grant date (non-extendable).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Granting 100% vested shares at incorporation, leaving a departed co-founder holding 30-50% dead equity.
- [!] Splitting 50/50 without a deadlock resolution mechanism or clear CEO decision authority.
- [!] Missing the 30-day 83(b) filing deadline, creating ordinary income tax bills on paper gains at the next priced round.

### Verification Checklist
- [ ] Co-founder contribution scorecard and agreed equity split summary
- [ ] Vesting schedule, cliff, and double-trigger acceleration term summary
- [ ] IP assignment and founder stock restriction checklist for legal counsel
- [ ] 30-day 83(b) election filing tracker with deadline alerts

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/str-cofounder-equity-vesting-split.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\str-cofounder-equity-vesting-split` (Windows) or `~/.gemini/config/plugins/str-cofounder-equity-vesting-split` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/str-cofounder-equity-vesting-split/` into `.agents/skills/str-cofounder-equity-vesting-split` or `.claude/skills/str-cofounder-equity-vesting-split`.

### Repository Layout / Cấu trúc tệp
```text
str-cofounder-equity-vesting-split/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/str-cofounder-equity-vesting-split/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
