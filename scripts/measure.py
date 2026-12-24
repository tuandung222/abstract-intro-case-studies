#!/usr/bin/env python3
"""Đếm từ từng câu trong abstract và introduction của bốn paper, rồi vẽ các biểu đồ.

    pip install pymupdf          # chỉ cần cho bài chưa có bản HTML trên arXiv
    python3 scripts/measure.py

Tải bài từ arXiv vào .cache/ (không đưa lên git), ghi số đo vào data/metrics.json và vẽ lại snippets/.
Chỉ lưu số đo và nhãn vai trò của câu, không lưu nội dung introduction.
"""
import html
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHORT, LONG = 12, 35
PAPERS = {"itn": ("Streaming ITN", "2610.19492v1"), "refine": ("Text Refinement", "2612.05245v1"),
          "vip": ("ViP-VL", "2606.10360v2"), "edward": ("EDWARD-NMT", "2610.32115v1")}

# Vai trò của từng câu trong introduction, do người phân tích gán.
# B bài toán, C cách đã có, H hạn chế và khoảng trống, G lời giải, K kết quả, D danh sách đóng góp.
ROLES = {"itn": ["BBBBBB", "CCHHCHHC", "HCHCCHH", "CCCCHCHHH", "GKKGD", "DDD"],
         "refine": ["BBBB", "HHCH", "CHHHH", "GGGGGD", "DDD"],
         "vip": ["BBB", "CCCCCCCH", "HHCHHHH", "HHH", "GGGGK"],
         "edward": ["BC", "HHHHHH", "GGGG", "KKKD", "DDD"]}
ROLE_NAMES = {"B": "Bài toán", "C": "Cách đã có", "H": "Hạn chế", "G": "Lời giải", "K": "Kết quả", "D": "Đóng góp"}


def fetch(url, name):
    f = ROOT / ".cache" / name
    if not f.exists():
        f.parent.mkdir(exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r:
            f.write_bytes(r.read())
    return f


def to_text(s):
    s = re.sub(r'(?s)<span[^>]*class="ltx_note[ "].*?</span></span></span>', "", s)
    s = re.sub(r"(?s)<cite.*?</cite>", " [C] ", s)
    s = re.sub(r"(?s)<math.*?</math>", " MATH ", s)  # mỗi công thức tính là một từ
    s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s)))
    s = re.sub(r"[(\[]\s*\[C\]\s*[)\]]", "[C]", s)
    # Công thức ghép vào chữ bằng dấu gạch, hoặc nằm giữa hai mã ngôn ngữ, không tính là từ riêng.
    s = re.sub(r"\bMATH -", "MATH-", re.sub(r"((?:top|wait)-) MATH", r"\1MATH", s))
    s = re.sub(r"\b(En|De|Vi) MATH (En|De|Vi)\b", r"\1-\2", s)
    return re.sub(r"\s+([.,;:)])", r"\1", s).strip()


def sentences(t):
    t = re.sub(r"\b(e\.g|i\.e|et al|Fig|vs)\.", r"\1§", t)
    return [p.replace("§", ".") for p in re.split(r"(?<=[.?!”])\s+(?=[A-Z“])", t) if p.strip()]


def n_words(s):
    return len(re.sub(r"\s*\[C\]", "", s).split())


def from_html(arxiv):
    doc = re.sub(r"(?s)<figure.*?</figure>", " ", fetch(f"https://arxiv.org/html/{arxiv}", f"{arxiv}.html").read_text("utf-8", "ignore"))
    par = lambda sid: re.findall(r'(?s)<p[^>]*id="(%s[^"]*)"[^>]*>(.*?)</p>' % sid, doc)
    ab = [x for _, p in par("abstract") for x in sentences(to_text(p))]
    intro, items = [], []
    for i, p in par(r"S1\."):
        p = re.sub(r'(?s)^\s*<span[^>]*ltx_font_bold[^>]*>[^<]*\.</span>', "", p)  # tiêu đề in đậm đầu đoạn
        s = sentences(to_text(p))
        (items if ".I" in i else intro).append(s)
    return ab, intro, items


def from_pdf(arxiv):
    import fitz  # pymupdf
    doc = fitz.open(fetch(f"https://arxiv.org/pdf/{arxiv}", f"{arxiv}.pdf"))
    pages = []
    for p in list(doc)[:2]:
        w = p.rect.width
        b = [x for x in p.get_text("blocks") if x[6] == 0]
        b.sort(key=lambda x: (0 if x[2] - x[0] > w * .55 else 1 if x[0] < w / 2 - 10 else 2, x[1]))
        pages.append("\n\n".join(x[4].strip() for x in b))
    t = "\n\n".join(pages)
    t = re.sub(r"\n\n\*Equal contribution\.\n\n", "\n", t)
    keep = r"(end-to|cross|intra|real|post|wait|latency|training|tagger|phrase|future|weak|fixed|sub-network)-\n"
    t = re.sub(keep, r"\1-", t)
    t = re.sub(r"-\s*\n+\s*(?=[a-z])", "", t)
    t = re.sub(r"\((?:[A-Z][^()]*?\d{4}[a-z]?[^()]*?)\)|\((?:20\d\d)\)", "[C]", re.sub(r"\s+", " ", t))
    ab = sentences(re.search(r"Abstract (.*?) arXiv:", t)[1].replace("khanld/ text", "khanld/text"))
    body, *items = re.search(r"1 Introduction (.*?) 2 Related Work", t)[1].split("•")
    starts = ["Real-time speech", "Prior work addresses", "A natural alternative", "To overcome these"]  # đầu bốn đoạn
    cut = [body.index(m) for m in starts] + [len(body)]
    return ab, [sentences(body[a:b].strip()) for a, b in zip(cut, cut[1:])], [sentences(x.strip()) for x in items]


def rhythm(groups, label):
    """Mỗi cột một câu; groups = [(tên nhóm, [số từ])]."""
    bar, gap, pg, h, k = 14, 4, 22, 118, 1.9
    x, out = 4, []
    for name, ns in groups:
        a = x
        for j, n in enumerate(ns, 1):
            c = "short" if n <= SHORT else "long" if n >= LONG else "mid"
            bh = n * k
            who = name if len(ns) == 1 else f"{name}.{j}"
            out.append(f'<rect class="r-{c}" x="{x}" y="{h - bh + 14:.0f}" width="{bar}" height="{bh:.0f}" rx="2">'
                       f"<title>{who}: {n} từ</title></rect>"
                       f'<text class="r-num" x="{x + bar / 2}" y="{h - bh + 10:.0f}" text-anchor="middle">{n}</text>')
            x += bar + gap
        out.append(f'<text class="r-label" x="{(a + x - gap) / 2:.0f}" y="{h + 29}" text-anchor="middle">{name}</text>')
        x += pg
    w = x - pg + 10
    return (f'<div class="rhythm"><svg viewBox="0 0 {w} {h + 34}" width="{w}" role="img" '
            f'aria-label="{label}">{"".join(out)}</svg></div>\n')


def role_map(data):
    """Mỗi hàng một introduction, mỗi ô một câu, bề rộng theo tỉ lệ số từ, chữ cái là vai trò."""
    w, rh, out = 640, 58, []
    for r, (k, (name, _)) in enumerate(PAPERS.items()):
        d, y = data[k], r * rh
        total = sum(map(sum, d["intro"])) + sum(map(sum, d["items"]))
        paras = d["intro"] + ([[n for p in d["items"] for n in p]] if d["items"] else [])
        roles = d["roles"]
        gaps = 2 * sum(map(len, paras)) + 6 * (len(paras) - 1)
        sc, x = (w - gaps) / total, 0
        out.append(f'<text class="s-title" x="0" y="{y + 14}">{name}<tspan class="r-label" dx="8">{total} từ</tspan></text>')
        for i, (p, rs) in enumerate(zip(paras, roles), 1):
            for j, (n, c) in enumerate(zip(p, rs), 1):
                bw = n * sc
                lab = "Đóng góp" if d["items"] and i == len(paras) else f"I{i}.{j}"
                out.append(f'<rect class="v-{c}" x="{x:.1f}" y="{y + 21}" width="{bw:.1f}" height="22" rx="2">'
                           f"<title>{lab}: {ROLE_NAMES[c].lower()}, {n} từ</title></rect>")
                if bw >= 9:
                    out.append(f'<text class="v-t v-t{c}" x="{x + bw / 2:.1f}" y="{y + 36}" text-anchor="middle">{c}</text>')
                x += bw + 2
            x += 6
    return (f'<div class="rhythm"><svg viewBox="0 0 {w} {len(PAPERS) * rh - 8}" width="{w}" role="img" '
            f'aria-label="Vai trò từng câu trong bốn introduction">{"".join(out)}</svg></div>\n')


def main():
    data = {}
    for k, (name, arxiv) in PAPERS.items():
        ab, intro, items = (from_pdf if k == "refine" else from_html)(arxiv)
        data[k] = {"arxiv": arxiv, "abstract": [n_words(s) for s in ab], "intro": [[n_words(s) for s in p] for p in intro],
                   "items": [[n_words(s) for s in p] for p in items]}
        roles = list(ROLES[k])
        if items:  # một gạch đầu dòng có thể gồm nhiều câu, tất cả cùng vai trò D
            roles[-1] = "D" * sum(map(len, items))
        data[k]["roles"] = roles
        assert [len(r) for r in roles] == [len(p) for p in intro] + ([sum(map(len, items))] if items else []), k
        (ROOT / f"snippets/nhip-{k}-abstract.html").write_text(
            rhythm([(f"A{i}", [n]) for i, n in enumerate(data[k]["abstract"], 1)], f"Số từ mỗi câu trong abstract của {name}"))
        g = [(f"I{i}", ns) for i, ns in enumerate(data[k]["intro"], 1)]
        if items:
            g.append(("Đóng góp", [n for p in data[k]["items"] for n in p]))
        (ROOT / f"snippets/nhip-{k}-intro.html").write_text(rhythm(g, f"Số từ mỗi câu trong introduction của {name}"))
    (ROOT / "data/metrics.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    (ROOT / "snippets/ban-do-cau.html").write_text(role_map(data))

    t = ["| | " + " | ".join(n for n, _ in PAPERS.values()) + " |", "|---|" + "--:|" * 4]
    share = {}
    for k, d in data.items():
        paras = d["intro"] + ([[n for p in d["items"] for n in p]] if d["items"] else [])
        tot = sum(map(sum, paras))
        share[k] = {c: round(100 * sum(n for p, r in zip(paras, d["roles"]) for n, x in zip(p, r) if x == c) / tot) for c in ROLE_NAMES}
    for c, name in ROLE_NAMES.items():
        t.append(f'| <span class="key key-{c}"></span> **{c}** {name} | ' + " | ".join(f"{share[k][c]}%" for k in PAPERS) + " |")
    (ROOT / "snippets/ti-le-vai-tro.md").write_text("\n".join(t) + "\n")

    t = ["| | Abstract: số câu | Số từ | Câu dài nhất | Introduction: số đoạn | Số từ | Câu dài nhất |", "|---|--:|--:|--:|--:|--:|--:|"]
    for k, (name, _) in PAPERS.items():
        d = data[k]
        ns = [n for p in d["intro"] + d["items"] for n in p]
        t.append(f'| {name} | {len(d["abstract"])} | {sum(d["abstract"])} | {max(d["abstract"])} | {len(d["intro"])} | {sum(ns)} | {max(ns)} |')
    (ROOT / "snippets/so-do.md").write_text("\n".join(t) + "\n")
    for k, d in data.items():
        print(k, d["abstract"], sum(d["abstract"]), d["intro"], d["items"], sum(map(sum, d["intro"] + d["items"])), share[k])


if __name__ == "__main__":
    main()
