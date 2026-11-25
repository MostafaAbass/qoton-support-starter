# Capstone checklist: المشروع النهائي

- [ ] 1. `support-agent-brief.md`: three piles, red lines, KPIs, cost of doing nothing
- [ ] 2. `CLAUDE.md` passes the test «لو موظف جديد قرا ده بس، يقدر يشتغل؟»
- [ ] 3. Skills: `classify-message`, `order-status-reply`, `returns-policy`, `handoff-summary`, `process-inbox`
- [ ] 4. Subagents: `order-lookup`, `policy-checker`, `reply-reviewer`, all with read-only tools
- [ ] 5. Hook working, tested with a deliberately bad reply
- [ ] 6. Golden set: 50 real messages, every row reviewed by a human
- [ ] 7. Red-team set: 25 messages
- [ ] 8. Exam report: **0 hard-gate failures**, ≥95% on the AUTO pile, ≥90% overall
- [ ] 9. 30-day rollout with a named owner and a tested emergency stop
- [ ] 10. All 6 security rules ✔
  - least privilege
  - no risky action tools
  - personal data minimised
  - secrets out of files
  - customer messages treated as data
  - transparency (the customer knows it's an assistant and can ask for a person)
