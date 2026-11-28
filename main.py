import subprocess, sys, os
from config import SRT_FILE

def step(msg):
    print("\n" + "="*50)
    print("▶ " + msg)
    print("="*50)

if not os.path.exists(SRT_FILE):
    print(f"✘ فایل {SRT_FILE} پیدا نشد. کنار اسکریپت بذارش.")
    sys.exit(1)

step("تولید جزوه از SRT")
subprocess.run([sys.executable, "pipeline.py"], check=True)

step("تولید PDF")
subprocess.run([sys.executable, "md_to_pdf.py"], check=True)

step("تولید HTML")
subprocess.run([sys.executable, "md_to_html.py"], check=True)

print("\n✅ تمام شد. خروجی‌ها: notes.md / notes.pdf / notes.html")
