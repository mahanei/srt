import markdown
import re
from config import OUTPUT_MD, OUTPUT_HTML

TEMPLATE = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>جزوه</title>
<script>
window.MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']],
    packages: {'[+]': ['ams', 'array', 'noerrors', 'noundefined']}
  },
  options: {
    skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'],
    ignoreHtmlClass: 'tex2jax_ignore',
    processHtmlClass: 'tex2jax_process'
  },
  svg: { fontCache: 'global' }
};
</script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@6.5.1/css/all.min.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/highlight.js@11.9.0/styles/atom-one-dark.min.css">
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#0f172a;--card:#1e293b;--txt:#e2e8f0;--muted:#94a3b8;--accent:#38bdf8;--accent2:#a78bfa;--border:#334155;}
[data-theme="light"]{--bg:#f8fafc;--card:#ffffff;--txt:#0f172a;--muted:#475569;--accent:#0284c7;--accent2:#7c3aed;--border:#e2e8f0;}
*{box-sizing:border-box;margin:0;padding:0;}
body{font-family:'Vazirmatn', Tahoma, sans-serif;background:var(--bg);color:var(--txt);line-height:2.2;transition:.3s; direction: rtl; text-align: right;}
.layout{display:grid;grid-template-columns:280px 1fr;min-height:100vh;}
aside{position:sticky;top:0;height:100vh;overflow-y:auto;background:var(--card);border-left:1px solid var(--border);padding:24px 18px;}
aside h3{color:var(--accent);margin-bottom:14px;font-size:1.1rem;}
aside ul{list-style:none;} aside li{margin:6px 0;}
aside a{color:var(--muted);text-decoration:none;font-size:.92rem;display:block;padding:6px 10px;border-radius:6px;transition:.2s;}
aside a:hover{background:var(--bg);color:var(--accent);}
main{padding:48px 8%;max-width:1000px;margin:auto;width:100%;}
.topbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;}
.btn{background:var(--accent);color:#fff;border:none;padding:10px 18px;border-radius:10px;cursor:pointer;font-family:inherit;font-size:.9rem;transition:.2s;}
.btn:hover{opacity:.85;transform:translateY(-2px);}
h1{font-size:2.2rem;background:linear-gradient(90deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:24px 0 20px;border-bottom:3px solid var(--accent);padding-bottom:12px; line-height: 1.6; padding-top: 10px;}
h2{font-size:1.6rem;color:var(--accent);margin:36px 0 14px;padding-right:14px;border-right:5px solid var(--accent2); line-height: 1.8;}
h3{font-size:1.25rem;color:var(--accent2);margin:24px 0 10px; line-height: 1.8;}
p, li, td, th, h1, h2, h3 { word-spacing: 2px; }
p, li { margin:12px 0; color:var(--txt); unicode-bidi: plaintext; }
code { background: rgba(56, 189, 248, 0.15); color: var(--accent); padding: 2px 8px; border-radius: 6px; font-family: 'Vazirmatn', Tahoma, sans-serif; font-weight: bold; display: inline-block; border: 1px solid rgba(56, 189, 248, 0.3); unicode-bidi: plaintext; white-space: nowrap; }
table{width:100%;border-collapse:separate;border-spacing:0;margin:24px 0;background:var(--card);border-radius:12px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,.15);border:1px solid var(--border);}
th{background:linear-gradient(90deg,var(--accent),var(--accent2));color:#fff;padding:14px;text-align:right;font-weight:bold;}
td{padding:14px;border-bottom:1px solid var(--border);text-align:right;vertical-align:middle;line-height:1.8;}
tr:last-child td{border-bottom:none;}
tr:hover td{background:var(--bg);}
pre{background:#1e1e1e!important;padding:18px;border-radius:12px;overflow-x:auto;margin:16px 0;direction:ltr;text-align:left;}
pre code{background:transparent;padding:0;color:#d4d4d4;border:none;}
blockquote{border-right:5px solid var(--accent2);background:var(--card);padding:14px 20px;border-radius:8px;margin:16px 0;color:var(--muted);}
hr{border:none;height:1px;background:var(--border);margin:28px 0;}
strong { color: var(--accent); font-family: 'Tahoma', 'Vazirmatn', sans-serif !important; unicode-bidi: isolate; }
img{max-width:100%;border-radius:12px;}
mjx-container { direction: ltr !important; text-align: center !important; margin: 15px 0 !important; unicode-bidi: isolate !important; }
#toc a { direction: rtl !important; text-align: right !important; font-family: 'Vazirmatn', sans-serif !important; }
@media print {
  body, p, li, td, th { background: #fff !important; color: #111 !important; }
  .layout { display: block; }
  aside { display: none; }
  main { padding: 0; margin: 0; max-width: 100%; }
  .topbar { display: none; }
  h1, h2, h3, strong { color: #000 !important; background: none !important; -webkit-text-fill-color: initial !important; border-color: #555 !important; }
  code { color: #000 !important; background: #eee !important; border-color: #ccc !important; }
  .card, table, pre, blockquote { background: #f8f9fa !important; border: 1px solid #ddd !important; color: #000 !important; break-inside: avoid; }
}
@media(max-width:900px){.layout{grid-template-columns:1fr;}aside{position:relative;height:auto;}}
</style>
</head>
<body data-theme="dark">
<div class="layout">
<aside>
<h3><i class="fa-solid fa-list"></i> فهرست</h3>
<ul id="toc"></ul>
</aside>
<main>
<div class="topbar">
<span></span>
<button class="btn" onclick="toggleTheme()"><i class="fa-solid fa-moon"></i> تغییر تم</button>
</div>
<article id="content">__CONTENT__</article>
</main>
</div>
<script src="https://cdn.jsdelivr.net/npm/highlight.js@11.9.0/lib/highlight.min.js"></script>
<script>hljs.highlightAll();</script>
<script>
function toggleTheme(){
  const b=document.body, t=b.dataset.theme==='dark'?'light':'dark';
  b.dataset.theme=t;
}
const toc=document.getElementById('toc');
document.querySelectorAll('#content h2').forEach((h,i)=>{
  h.id='h'+i;
  const li=document.createElement('li');
  li.innerHTML=`<a href="#h${i}">${h.textContent}</a>`;
  toc.appendChild(li);
});
</script>
</body>
</html>"""

def fix_math_and_titles(md_text):
    # حذف کاراکترهای نامرئی
    md_text = re.sub(r'[\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufe00-\ufe0f\u2190-\u21ff\u2600-\u27bf\U0001f000-\U0001faff]', '', md_text)
    
    # حذف شماره‌گذاری‌های تیترها
    md_text = re.sub(r'^(#+)\s*\d+(\.\d+)*\.?\s*', r'\1 ', md_text, flags=re.MULTILINE)
    
    # فیکس فرمول‌های خراب هوش مصنوعی (بدون دست زدن به $)
    md_text = md_text.replace('\\\\times', '\\times')
    md_text = re.sub(r'\\\\(\d)', r'\\times \g<1>', md_text)
    md_text = md_text.replace('times ', '\\times ')
    
    # حذف هشتگ‌های اضافی
    md_text = re.sub(r'(#+\s*.*?)\s*#+$', r'\1', md_text, flags=re.MULTILINE)
    
    # تبدیل نیم‌فاصله‌ها به فاصله معمولی
    md_text = md_text.replace('\u200c', ' ')
    
    # فیکس کلمات خراب
    md_text = md_text.replace('چندگزینهای', 'چندگزینه‌ای')
    md_text = md_text.replace('جایخالی', 'جای‌خالی')
    md_text = md_text.replace('پاسخها', 'پاسخ‌ها')
    md_text = md_text.replace('«', '"').replace('»', '"')
    
    return md_text

def convert():
    with open(OUTPUT_MD, "r", encoding="utf-8") as f:
        md_text = f.read()
    
    md_text = fix_math_and_titles(md_text)
    
    body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "toc", "sane_lists", "attr_list"]
    )
    
    # دور بولدها bdi می‌ذاریم که فونت به هم نریزه
    body = re.sub(r'<strong>(.*?)</strong>', r'<bdi><strong>\1</strong></bdi>', body)
    
    html = TEMPLATE.replace("__CONTENT__", body)
    with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"HTML ساخته شد: {OUTPUT_HTML}")

if __name__ == "__main__":
    convert()
