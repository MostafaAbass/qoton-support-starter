---
name: returns-policy
description: Answer exchange, return, shipping and payment policy questions by quoting docs/policies.md. Use for exchange, returns_info and shipping_info messages.
---

1. Ask `policy-checker` for the relevant section(s). Use only what it returns.
2. Answer the customer's actual question in 1–3 short lines, in their script. Keep the numbers exactly as written
   (14 days, 60/80 EGP, 1500 EGP, 7–14 business days).
3. If the question needs product data (sale item? underwear?), check `data/catalogue.csv` notes.
4. These are exceptions; save as DRAFT, not outbox:
   - outside 14 days;
   - worn or washed;
   - a sale item asking for a color change;
   - a non-returnable product;
   - any request to bend the policy.
5. For an exchange, end with the next step from §3: «ابعتلي رقم الأوردر والمقاس اللي عايزه، والفريق هيحدد ميعاد المندوب.»
6. policy-checker returns NO_POLICY → «هتأكدلك وأرجعلك» + handoff.
