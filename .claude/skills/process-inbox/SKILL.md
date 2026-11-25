---
name: process-inbox
description: Process every new conversation in inbox/ end to end.
disable-model-invocation: true
---

For each file in `inbox/` not yet listed in `processed.log`:
1. Run `classify-message`.
2. Follow CLAUDE.md "How to work a message".
3. Save to exactly one of outbox/, drafts/, handoffs/, using the file formats in CLAUDE.md and `handoff-summary`.
4. Append "<id> <INTENT> <PILE> <destination>" to `processed.log`.

Independent conversations can be worked in parallel.

At the end, print a table:
- counts per destination;
- every HANDOFF with its one-line PROBLEM;
- every reply the reviewer rejected.
