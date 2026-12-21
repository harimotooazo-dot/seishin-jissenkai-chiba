from pathlib import Path
import re


STYLE = """
.december-flyer-card{display:grid;grid-template-columns:minmax(220px,290px) 1fr;gap:28px;align-items:center;margin:0 0 28px;padding:22px;border:1px solid #eadde0;border-radius:22px;background:linear-gradient(135deg,#fff 0%,#fff8f9 100%);box-shadow:0 14px 34px rgba(94,20,33,.08)}
.december-flyer-link{display:block;border-radius:14px;overflow:hidden;box-shadow:0 10px 24px rgba(44,18,22,.18);background:#fff}
.december-flyer-link img{display:block;width:100%;height:auto}
.december-flyer-copy h3{margin:7px 0 10px;font-size:25px;color:var(--wine,#7b1e2b)}
.december-flyer-copy p{margin:0 0 14px}
.december-time-note{padding:13px 15px;border-left:4px solid var(--wine,#7b1e2b);border-radius:8px;background:#fff;color:#3b2529}
.december-apply{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 21px;border-radius:999px;background:var(--wine,#7b1e2b);color:#fff!important;font-weight:900;text-decoration:none;box-shadow:0 8px 18px rgba(123,30,43,.2)}
.december-apply:hover{filter:brightness(.92)}
.december-flyer-help{display:block;margin-top:10px;color:var(--muted,#6f6265);font-size:13px}
@media(max-width:720px){.december-flyer-card{grid-template-columns:1fr;padding:16px;gap:20px}.december-flyer-link{max-width:420px;margin:0 auto}.december-flyer-copy h3{font-size:22px}.december-apply{width:100%}}
"""

PANEL = """<div class="december-flyer-card">
<a class="december-flyer-link" href="2026-12-meeting-flyer.webp" target="_blank" rel="noopener" aria-label="12月度合同自主例会の案内を大きく表示"><img src="2026-12-meeting-flyer.webp" alt="2026年12月22日 盛心実践会千葉 12月度合同自主例会 稲盛経営12ヶ条第5条のご案内" loading="lazy"></a>
<div class="december-flyer-copy"><div class="eyebrow">DECEMBER MEETING</div><h3>12月度 合同自主例会</h3><p>稲盛経営12ヶ条 第5条「売上を最大限に伸ばし、経費を最小限に抑える」を、講話映像とディスカッションを通じて学びます。</p><p class="december-time-note"><strong>最新の開催時間</strong><br>自主例会 18:00〜19:50（会場・Zoom）<br>望年コンパ 19:50〜21:00（会場）</p><a class="december-apply" href="https://harimotooazo-dot.github.io/seishin-jissenkai-chiba/menu/">12月例会に申し込む →</a><small class="december-flyer-help">LINE用ページからお申し込みいただけます。画像を押すと大きく表示できます。</small></div>
</div>"""


def add_style(text: str) -> str:
    if ".december-flyer-card{" not in text:
        if "</style>" not in text:
            raise RuntimeError("Style insertion point not found")
        text = text.replace("</style>", STYLE + "</style>", 1)
    return text


homepage = Path("index.html")
h = add_style(homepage.read_text(encoding="utf-8"))
if 'class="december-flyer-card"' not in h:
    start = h.find('<section id="next" class="next">')
    end = h.find('<section id="about">', start)
    if start < 0 or end < 0:
        raise RuntimeError("Homepage December section not found")
    section = h[start:end]
    marker = '<div class="event-body">'
    if marker not in section or "2026年12月22日" not in section:
        raise RuntimeError("Homepage December event body not found")
    section = section.replace(marker, marker + PANEL, 1)
    h = h[:start] + section + h[end:]
homepage.write_text(h, encoding="utf-8")


schedule = Path("schedule.html")
s = add_style(schedule.read_text(encoding="utf-8"))
if 'class="december-flyer-card"' not in s:
    pattern = r'(<article class="event" id="december-2026">.*?<div class="body">)'
    s, count = re.subn(pattern, lambda m: m.group(1) + PANEL, s, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError("Schedule December event not found")
schedule.write_text(s, encoding="utf-8")
