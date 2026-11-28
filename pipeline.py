import time
from srt_parser import parse_srt, clean_text, merge_into_chunks
from ai_engine import analyze, refine_chunk, build_outline, build_note
from config import SRT_FILE, OUTPUT_MD

def run():
    print("[1/6] خواندن SRT...")
    subs = parse_srt(SRT_FILE)
    print(f"    {len(subs)} زیرنویس خوانده شد.")

    print("[2/6] پاکسازی اولیه...")
    subs = clean_text(subs)
    print(f"    {len(subs)} زیرنویس مفید باقی ماند.")

    print("[3/6] تقسیم به chunk...")
    chunks = merge_into_chunks(subs)
    print(f"    {len(chunks)} chunk ساخته شد.")

    summaries, refined = [], []
    for i, ch in enumerate(chunks, 1):
        print(f"[4/6] تحلیل chunk {i}/{len(chunks)} ...")
        summaries.append(analyze(ch))
        time.sleep(0.4)
        print(f"[5/6] بازنویسی chunk {i}/{len(chunks)} ...")
        refined.append(refine_chunk(ch))
        time.sleep(0.4)

    print("[6/6] ساخت outline و جزوه نهایی ...")
    outline = build_outline(summaries)
    refined_text = "\n\n".join(refined)
    note = build_note(refined_text, outline)

    with open(OUTPUT_MD, "w", encoding="utf-8") as f:
        f.write(note)
    print(f"✔ جزوه ساخته شد: {OUTPUT_MD}")

if __name__ == "__main__":
    run()
