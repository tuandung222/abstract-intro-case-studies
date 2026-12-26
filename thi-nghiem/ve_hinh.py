"""Vẽ Hình 1 của đề tài mẫu từ ket-qua.json thành SVG, ghi vào snippets/hinh-titlefirst.html."""
import json
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
K = json.loads((GOC / "thi-nghiem/ket-qua.json").read_text())


def tb(ten):
    return K[ten]["trung bình"]


def lam_tron(so):
    """Làm tròn 1 chữ số, số 5 thì làm tròn lên. Định dạng :.1f của Python có lúc làm tròn 79.55 thành 79.5."""
    return f"{int(so * 10 + 0.5 + 1e-6) / 10:.1f}"


def x(phan_tram_mo):
    return 58 + phan_tram_mo * 4.5


def y(do_chinh_xac):
    return 290 - (do_chinh_xac - 66) * 16


nguong = ["0.5", "0.6", "0.7", "0.8", "0.9", "0.95", "0.99"]
diem = [(0, tb("chỉ tên"), "Chỉ đọc tên")]
diem += [(tb(f"ngưỡng {t}: % mở"), tb(f"ngưỡng {t}: đúng"), f"Ngưỡng {t}") for t in nguong]
diem += [(100, tb("đọc hết"), "Đọc hết abstract")]

s = ['<div class="rhythm hinh-co"><svg viewBox="0 0 560 352" width="560" role="img" aria-label="Độ chính xác theo số '
     'abstract được mở. Đường TitleFirst luôn nằm trên đường mở ngẫu nhiên và gần đạt mức đọc hết khi mới mở '
     'khoảng một nửa số abstract.">']
for v in range(66, 83, 4):
    s.append(f'<line class="s-axis" x1="58" x2="508" y1="{y(v):.0f}" y2="{y(v):.0f}"/>'
             f'<text class="r-label" x="50" y="{y(v) + 4:.0f}" text-anchor="end">{v}%</text>')
for v in range(0, 101, 25):
    s.append(f'<text class="r-label" x="{x(v):.0f}" y="310" text-anchor="middle">{v}%</text>')
s.append('<text class="r-label" x="283" y="334" text-anchor="middle">Share of abstracts read</text>'
         '<text class="r-label" x="58" y="16">Accuracy</text>')
s.append(f'<line class="h-ngau" x1="{x(0)}" y1="{y(diem[0][1]):.1f}" x2="{x(100)}" y2="{y(diem[-1][1]):.1f}"/>')
s.append('<polyline class="h-tf" points="' + " ".join(f"{x(a):.1f},{y(b):.1f}" for a, b, _ in diem) + '"/>')
for a, b, ten in diem:
    s.append(f'<circle class="h-cham" cx="{x(a):.1f}" cy="{y(b):.1f}" r="4.5">'
             f"<title>{ten}: mở {a:.0f}% abstract, đúng {lam_tron(b)}%</title></circle>")
a, b = tb("% abstract được mở"), tb("TitleFirst")
s.append(f'<circle class="h-chon" cx="{x(a):.1f}" cy="{y(b):.1f}" r="7">'
         f"<title>TitleFirst với ngưỡng đã chọn: mở {a:.0f}%, đúng {lam_tron(b)}%</title></circle>")
s.append(f'<text class="s-val" x="{x(a) - 6:.0f}" y="{y(b) - 16:.0f}" text-anchor="end">'
         "TitleFirst: 79.6%, half the abstracts</text>")
s.append(f'<text class="r-label" x="{x(56):.0f}" y="{y(73.3):.0f}">same number, opened at random</text>')
s.append(f'<text class="r-label" x="{x(0) + 12:.0f}" y="{y(67.2):.0f}">titles only: 68.1%</text>'
         f'<text class="r-label" x="{x(100) + 4:.0f}" y="{y(80.27) - 14:.0f}" text-anchor="end">'
         "every abstract: 80.3%</text>")
s.append("</svg></div>")
(GOC / "snippets/hinh-titlefirst.html").write_text("\n".join(s) + "\n")
