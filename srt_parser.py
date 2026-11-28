import re
from dataclasses import dataclass
from typing import List

@dataclass
class Subtitle:
    index: int
    start: str
    end: str
    text: str

def parse_srt(path: str) -> List[Subtitle]:
    with open(path, "r", encoding="utf-8-sig", errors="ignore") as f:
        raw = f.read()

    raw = raw.replace("\r\n", "\n").replace("\r", "\n")
    blocks = re.split(r"\n\s*\n", raw.strip())
    subs: List[Subtitle] = []

    for block in blocks:
        lines = [l.strip() for l in block.split("\n") if l.strip()]
        if len(lines) < 2:
            continue
        time_line = next((l for l in lines if "-->" in l), None)
        if not time_line:
            continue
        try:
            idx = int(lines[0])
        except ValueError:
            idx = len(subs) + 1
        start, end = [t.strip() for t in time_line.split("-->")]
        text_lines = lines[lines.index(time_line) + 1:]
        text = " ".join(text_lines)
        if text:
            subs.append(Subtitle(idx, start, end, text))

    return subs

def clean_text(subs: List[Subtitle]) -> List[Subtitle]:
    filler = re.compile(
        r"\b(اِ?ه+|آه+|امم+|خب+|یعنی+|در واقع|ببینید|ببین|چیز|اوکی|بله دیگه)\b[،,.]?",
        re.IGNORECASE,
    )
    out = []
    for s in subs:
        t = s.text
        t = re.sub(r"\[.*?\]|\(.*?\)", "", t)      # حذف تگ‌های صوتی
        t = re.sub(r"<.*?>", "", t)                 # حذف تگ‌های html
        t = filler.sub("", t)
        t = re.sub(r"\s+", " ", t).strip(" ،,.")
        if len(t) < 3:
            continue
        out.append(Subtitle(s.index, s.start, s.end, t))
    return out

def merge_into_chunks(subs: List[Subtitle], max_chars: int = 6000) -> List[str]:
    chunks, buf, size = [], [], 0
    for s in subs:
        buf.append(s.text)
        size += len(s.text)
        if size >= max_chars:
            chunks.append(" ".join(buf))
            buf, size = [], 0
    if buf:
        chunks.append(" ".join(buf))
    return chunks
