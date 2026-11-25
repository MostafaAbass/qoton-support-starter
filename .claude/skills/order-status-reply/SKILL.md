---
name: order-status-reply
description: Write the customer reply for an order_status message, using the order-lookup result. Use after classify-message returns order_status.
---

Input: the customer message, the classification, and the `order-lookup` result.

1. No ORDER_ID in the message → ask for the order number, or the name + last 4 digits of the phone. Nothing else.
2. FOUND: no → «ممكن تتأكد من رقم الأوردر؟ مش لاقيه عندي.». If it was already asked once in this conversation → handoff.
3. FOUND: ambiguous → ask for the phone's last 4 digits.
4. FOUND: yes → reply by STATUS (today is 2026-11-26):
   - preparing: being prepared; expected EXPECTED_DELIVERY.
   - shipped: shipped on SHIPPED_ON; expected EXPECTED_DELIVERY.
   - out_for_delivery: out with the courier; expected EXPECTED_DELIVERY; the courier calls before arriving.
   - delayed: apologise first; new expected date EXPECTED_DELIVERY. No excuses, no courier name.
   - delivered: delivered on DELIVERED_ON. Ask if they received it; if not → handoff.
   - cancelled: the order was cancelled. Any money question → handoff.
   - returned: the order was returned. Any refund question → refund_status → handoff.
5. Write the dates as the customer would say them: «بكرة 27 نوفمبر»، «يوم السبت 28 نوفمبر».
6. Max 3 short lines, in the customer's script. If the message also asks something AUTO (e.g. exchange), answer it in
   one extra line using `policy-checker`.
