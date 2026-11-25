# 30-day rollout: <business>

Owner: <name>      Emergency stop: <how, who, tested on ___>

| Week | Mode | Intents | Exit criterion to move on |
|---|---|---|---|
| 1 | Shadow (agent writes, nobody sends) | all | daily diff reviewed; disagreements added to the golden set |
| 2–3 | Draft (human approves every send) | all | per intent: ≥95% sent unedited for 1 week |
| 4 | Auto for ONE intent | <e.g. order_status> | 0 hard-gate incidents; repeat contact not worse than baseline |
| 5+ | Auto, intent by intent | next intents | same criterion, one intent per week |

Every week (Sunday):
- exam report (`/socratic-exam all`);
- KPIs from the brief;
- review of the handoffs;
- +N rows added to the golden set.

Day-30 decision meeting: expand, fix, or stop. Numbers only.
