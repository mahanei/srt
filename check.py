import os, sys
from config import OPENROUTER_API_KEY, MODEL, SRT_FILE
from srt_parser import parse_srt, clean_text

if not OPENROUTER_API_KEY or "تاکنجی" in OPENROUTER_API_KEY:
    print("✘ OPENROUTER_API_KEY در .env ست نشده.")
    sys.exit(1)
print("✔ API key موجود است.")

if not os.path.exists(SRT_FILE):
    print(f"✘ {SRT_FILE} پیدا نشد.")
    sys.exit(1)

subs = parse_srt(SRT_FILE)
print(f"✔ SRT خوانده شد: {len(subs)} خط زیرنویس")

subs2 = clean_text(subs)
print(f"✔ پس از پاکسازی: {len(subs2)} خط مفید")
print("\nنمونه ۳ خط اول:")
for s in subs2[:3]:
    print("  •", s.text[:90])

from ai_engine import chat
try:
    r = chat([{"role":"user","content":"فقط بنویس: OK"}], max_tokens=10)
    print(f"\n✔ اتصال به {MODEL} برقرار است → پاسخ: {r}")
except Exception as e:
    print(f"\n✘ خطا در اتصال به OpenRouter: {e}")
    sys.exit(1)
