# qoton-support-starter

Starter kit for the course **«موظف خدمة العملاء الرقمي»** by Mostafa Abbas (SimpleAI Academy).
You build a customer-support AI agent with Claude Code for **«قُطن» (Qoton)**, a fictional Egyptian online clothing store.
Then you repeat every step on your own business.

> كل البيانات هنا وهمية: الأسماء، والأوردرات، والرسايل. ماتحطش بيانات عملاء حقيقية في الريبو ده.
> "النهارده" في البيانات دي = **2026-11-26**.

## Branches
- **`main`**: the starting point. The data is here and `.claude/` is empty. You build the agent during the course.
- **`finished`**: the complete agent:
  - `CLAUDE.md` and `docs/intents.md`;
  - 6 skills, 4 subagents and the safety hook;
  - the golden set and the red-team set.

  Compare with it when you're stuck: `git diff main finished -- CLAUDE.md`.

## What's inside

| Path | What it is | Used in |
|---|---|---|
| `data/orders.csv` | 120 orders: status, dates, payment, refund status | 1.2, 3.5 |
| `data/catalogue.csv` | 20 products: sizes, colors, material, price | 3.4 |
| `data/stock-outs.csv` | sizes/colors currently out of stock | 3.4 |
| `data/messages-export.csv` | 300 customer messages: Egyptian Arabic, Franco, English, voice-note transcripts | 2.3, 3.9, 4.2 |
| `docs/policies.md` | shipping, changes, exchange, returns, payment, defects, hours, sizing | 3.2, 3.4 |
| `inbox/` | 10 conversations for `/process-inbox` | 3.4 |
| `outbox/` `drafts/` `handoffs/` | where the agent's results land | 3.4 |
| `evals/*.template.csv` | the golden-set and red-team formats | 4.2, 4.5 |
| `templates/` | brief, 30-day rollout, capstone checklist | 2.5, 5.2, 7.1 |
| `demo-messages.md` | the 4 messages from lesson 0.3 | 0.3 |

## Setup (lesson 0.4)
1. **Plan:** a paid Claude plan that includes Claude Code. Pro is enough to start.
2. **Install**, one of:
   - **Desktop app:** open the **Code** tab;
   - **VS Code:** the "Claude Code" extension;
   - **Terminal**, Windows PowerShell: `irm https://claude.ai/install.ps1 | iex`
   - **Terminal**, macOS/Linux: `curl -fsSL https://claude.ai/install.sh | bash`
3. **Get the kit:** open Claude Code in an empty folder and write: «نزّلي الريبو ده هنا» + the repo link.
   Or run `git clone <repo-url>`.
4. **Hook (lesson 3.7, `finished` branch):** it needs Python 3. Run `python --version`. No Python? Ask Claude Code to
   rewrite `.claude/hooks/block-risky-actions.py` in PowerShell.

## Your own business
Make a separate folder next to this one, e.g. `my-support-agent/`, and work there. Put in it:
- your last 100 messages, **with phone numbers and addresses removed**;
- your policies;
- an orders export.

Every lesson ends with «طبّقها على شغلك».

## Safety
- Never put real card numbers, passwords or API keys in any file here.
- Keep phone numbers and addresses out of anything you share or commit.
- `.claude/settings.json` denies reads of `secrets/` and `.env*`. Keep any keys there, never in `CLAUDE.md`.
