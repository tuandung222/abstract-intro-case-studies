"""Thống kê cách viết abstract trong du-lieu.json. Các dấu hiệu đếm bằng mẫu chữ nên chỉ là ước lượng."""
import json
import re
from pathlib import Path
from statistics import median

DU_LIEU = json.load(open(Path(__file__).with_name("du-lieu.json"), encoding="utf-8"))
DE_XUAT = (r"\b(we|this paper|this work)\b[^.]{0,40}\b"
           r"(propose|present|introduce|develop|study|investigate|show|describe|design|build)")


def tach_cau(s):
    s = re.sub(r"\b(e\.g|i\.e|et al|vs|Fig|Eq|approx|resp|cf|w\.r\.t|No|Dr|St)\.", lambda m: m[0].replace(".", "·"), s)
    s = re.sub(r"(\d)\.(\d)", r"\1·\2", s)
    cau = re.split(r"(?<=[.?!])[\"”’)]?\s+(?=[A-Z0-9$\\(“\"'])", s)
    return [c for c in cau if len(c.split()) > 2]


def khoang(v):
    v = sorted(v)
    return f"{median(v):g} (80% nằm trong {v[int(.1 * (len(v) - 1))]}-{v[int(.9 * (len(v) - 1))]})"


def bao_cao(ten, nhom):
    chu, cau = [d["abstract"] for d in nhom], [tach_cau(d["abstract"]) for d in nhom]

    def ti_le(mau, vao=chu):
        return f"{100 * sum(bool(re.search(mau, x, re.I)) for x in vao) / len(vao):.0f}%"

    vi_tri = [next((i for i, c in enumerate(cs, 1) if re.search(DE_XUAT, c, re.I)), None) for cs in cau]
    co = [v for v in vi_tri if v]
    print(f"\n{ten}: {len(nhom)} abstract")
    print("  số từ:", khoang([len(x.split()) for x in chu]))
    print("  số câu:", khoang([len(c) for c in cau]))
    print("  số từ mỗi câu:", khoang([len(c.split()) for cs in cau for c in cs]))
    print("  có số đo (%, lần, điểm):", ti_le(r"\d+(\.\d+)?\s*(\\?%|\\times|×|x\b|percent|percentage|points?)", chu))
    print("  mở bằng We / This paper:", ti_le(r"^\W*(we|this paper|in this)\b", [c[0] for c in cau]))
    print("  câu đầu có recent, rapid, growing...:",
          ti_le(r"\b(recent|recently|rapid|rapidly|increasingly|growing)\b", [c[0] for c in cau]))
    print("  câu nói bài này làm gì: có ở", f"{100 * len(co) / len(nhom):.0f}%", "bài, thường là câu thứ", f"{median(co):g}")
    print("  có chữ novel:", ti_le(r"\bnovel\b"), "| extensive experiments:", ti_le(r"extensive (experiments|evaluation)"))
    print("  nhắc tới mã nguồn hoặc dữ liệu công bố:", ti_le(r"github|https?:|publicly available|open-source|release"))


for c in sorted({d["cat"] for d in DU_LIEU}):
    bao_cao(c, [d for d in DU_LIEU if d["cat"] == c])
bao_cao("Cả sáu ngành", DU_LIEU)
