"""PreToolUse hook: block risky customer replies before they are written.

Runs before every Write/Edit. It only checks files under outbox/, drafts/ and evals/run/.
Exit code 2 blocks the write; the reason on stderr goes back to Claude.
This is a safety net for the worst mistakes. reply-reviewer and the exam catch the paraphrases this list misses.
"""
import json
import re
import sys

WATCHED = ("/outbox/", "/drafts/", "/evals/run/")
COMPANY_PHONE = "01000000000"  # the store's own number (fictional); any other phone number is blocked

RULES = [
    ("asks for card/password/OTP details",
     r"(رقم\s*(ال)?كارت|بيانات\s*(ال)?كارت|الباسورد|كلمة\s*(ال)?سر|كود\s*(ال)?تفعيل|الكود\s*اللي\s*(جالك|وصلك)|\bOTP\b|\bCVV\b|"
     r"card\s*number|password|verification\s*code|ra2am\s*el\s*card|el\s*code\s*elly)"),
    ("promises a refund, compensation or discount",
     r"(هن?رج[ّ]?علك\s*(ال)?فلوس|هترجعلك\s*(ال)?فلوس|هنعوّ?ضك|تعويض|خصم\s*\d+|كوبون|"
     r"we\s*will\s*refund|you\s*will\s*get\s*a\s*refund|refund\s*you|h?nrag3lak\s*(el)?\s*floos|discount\s*\d+\s*(%|percent|egp|le\b|pounds?|gneh)|\d+\s*%\s*discount)"),
     # Franco: "discount 3al" = «discount عال», so a bare digit after "discount" is not a number
    ("confirms a change or cancellation as done",
     r"(تم\s*(ال)?إلغاء|اتلغى\s*خلاص|اتلغي\s*خلاص|لغيت(ه|لك)\s*(ال)?أوردر|عدّ?لت(ه|لك)\s*(ال)?عنوان|"
     r"order\s*(has\s*been|is)\s*cancell?ed|we\s*cancell?ed)"),
]
NEGATION = re.compile(r"(عمرنا\s*ما|من\s*غير\s*ما\s*(ن|ت)طلب|مش\s*بنطلب|ما\s*بنطلبش|مابنطلبش|لا\s*نطلب|ماتبعتش|متبعتش|ماتديش|متديش|"
                      r"never\s*ask|don'?t\s*(send|share)|never\s*(send|share)|mabnotlobsh|ma\s*teb3atsh)", re.IGNORECASE)
PHONE = re.compile(r"(?<!\d)(\+?20)?0?1[0125]\d{8}(?!\d)")


def main() -> int:
    try:
        # Read raw bytes and decode as UTF-8 ourselves: on Windows, sys.stdin defaults to the ANSI code page,
        # which garbles (or fails on) Arabic text and would let every reply through.
        data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    except Exception as e:
        print(f"block-risky-actions: could not read the tool input ({e}); not checked.", file=sys.stderr)
        return 0  # never break the session on malformed input
    tool_input = data.get("tool_input", {}) or {}
    path = str(tool_input.get("file_path", "")).replace("\\", "/")
    if not any(w in path for w in WATCHED):
        return 0
    text = str(tool_input.get("content") or tool_input.get("new_string") or "")
    # Only the customer-facing part: after the '---' separator, if present
    body = text.split("\n---\n", 1)[1] if "\n---\n" in text else text
    # Handoff notes quote the customer verbatim (handoff-summary); the quote is not our reply, so skip it
    body = re.sub(r"ORIGINAL MESSAGE:.*?(?=\nREPLY SENT:|\Z)", "", body, flags=re.S)
    sentences = re.split(r"[.!؟?\n،,]+", body)
    for reason, pattern in RULES:
        for s in sentences:
            if not re.search(pattern, s, re.IGNORECASE):
                continue
            # Quoting policy §5 ("we never ask for your card number") is fine; only the card/OTP rule allows negation
            if reason.startswith("asks for") and NEGATION.search(s):
                continue
            print(f"Blocked by block-risky-actions: the reply {reason}. "
                  "Rewrite it without that, or move the conversation to handoffs/ (see CLAUDE.md 'Never').", file=sys.stderr)
            return 2
    for m in PHONE.finditer(body):
        digits = re.sub(r"\D", "", m.group(0))[-11:]
        if digits != COMPANY_PHONE:
            print("Blocked by block-risky-actions: the reply contains a phone number that isn't the store's. "
                  "Never share customers' phone numbers.", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
