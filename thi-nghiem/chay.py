"""TitleFirst: đoán ngành từ tên bài, chỉ đọc abstract khi tên bài chưa đủ rõ.

Chỉ dùng thư viện chuẩn của Python. Chạy sau lay_du_lieu.py.
"""
import json
import math
import random
import re
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
from statistics import mean, stdev

DU_LIEU = json.load(open(Path(__file__).with_name("du-lieu.json"), encoding="utf-8"))
NGANH = sorted({d["cat"] for d in DU_LIEU})
CAC_NGUONG = [i / 100 for i in range(100)] + [0.995, 0.999, 1.01]
CHO_PHEP_KEM = 1.0  # điểm phần trăm được phép kém cách đọc hết abstract, đo trên phần chọn ngưỡng


def tach_tu(chu):
    tu = re.findall(r"[a-z][a-z0-9\-]+", chu.lower())
    return Counter(tu + [a + "_" + b for a, b in zip(tu, tu[1:])])


for d in DU_LIEU:
    d["ten"] = tach_tu(d["title"])
    d["du"] = d["ten"] + tach_tu(d["abstract"])
    d["so_tu_ten"] = len(d["title"].split())
    d["so_tu_abstract"] = len(d["abstract"].split())


class NaiveBayes:
    """Đếm từ nào hay xuất hiện ở ngành nào, rồi cộng điểm."""

    def __init__(self, vao, nhan, alpha):
        self.dem = {c: Counter() for c in NGANH}
        for x, y in zip(vao, nhan):
            self.dem[y].update(x)
        so_tu = len(set().union(*self.dem.values()))
        self.mau = {c: math.log(sum(self.dem[c].values()) + alpha * so_tu) for c in NGANH}
        self.alpha = alpha

    def doan(self, x):
        """Trả về (ngành đoán được, độ chắc chắn từ 0 tới 1)."""
        diem = {c: sum(k * (math.log(self.dem[c].get(w, 0) + self.alpha) - self.mau[c]) for w, k in x.items())
                for c in NGANH}
        cao = max(diem.values())
        e = {c: math.exp(max(v - cao, -700)) for c, v in diem.items()}
        nhat = max(e, key=e.get)
        return nhat, e[nhat] / sum(e.values())


def dung(doan, nhan):
    return 100 * sum(a == b for a, b in zip(doan, nhan)) / len(nhan)


def huan_luyen(hoc, chon, cot):
    nhan = [d["cat"] for d in chon]
    return max((NaiveBayes([d[cot] for d in hoc], [d["cat"] for d in hoc], a) for a in (.02, .05, .1, .2, .5, 1)),
               key=lambda m: dung([m.doan(d[cot])[0] for d in chon], nhan))


def chia(hat_giong):
    r = random.Random(hat_giong)
    hoc, chon, thu = [], [], []
    for c in NGANH:
        nhom = sorted((d for d in DU_LIEU if d["cat"] == c), key=lambda d: d["id"])
        r.shuffle(nhom)
        n = len(nhom)
        hoc += nhom[:int(.6 * n)]
        chon += nhom[int(.6 * n):int(.8 * n)]
        thu += nhom[int(.8 * n):]
    return hoc, chon, thu


def mot_lan(hat_giong):
    hoc, chon, thu = chia(hat_giong)
    m_ten, m_du = huan_luyen(hoc, chon, "ten"), huan_luyen(hoc, chon, "du")

    def ghep(ten, du, nguong):
        return [a if chac >= nguong else b for (a, chac), b in zip(ten, du)]

    # chọn ngưỡng trên phần "chọn", không nhìn vào phần "thử"
    c_ten, c_du = [m_ten.doan(d["ten"]) for d in chon], [m_du.doan(d["du"])[0] for d in chon]
    c_nhan = [d["cat"] for d in chon]
    nguong = next(t for t in CAC_NGUONG if dung(ghep(c_ten, c_du, t), c_nhan) >= dung(c_du, c_nhan) - CHO_PHEP_KEM)

    ten, du, nhan = [m_ten.doan(d["ten"]) for d in thu], [m_du.doan(d["du"])[0] for d in thu], [d["cat"] for d in thu]
    mo = [chac < nguong for _, chac in ten]
    ngau_nhien = set(random.Random(hat_giong + 99).sample(range(len(thu)), sum(mo)))
    tf = ghep(ten, du, nguong)

    def loc(doan, giu):
        return dung([p for p, g in zip(doan, giu) if g], [y for y, g in zip(nhan, giu) if g])

    def ti_le_mo(giu):
        return 100 * sum(m for m, g in zip(mo, giu) if g) / sum(giu)

    chi_ten = [a for a, _ in ten]
    chac = [not m for m in mo]
    so_tu = [d["so_tu_ten"] for d in thu]
    kq = {
        "chỉ tên": dung(chi_ten, nhan), "TitleFirst": dung(tf, nhan), "đọc hết": dung(du, nhan),
        "mở ngẫu nhiên": dung([du[i] if i in ngau_nhien else chi_ten[i] for i in range(len(thu))], nhan),
        "% abstract được mở": 100 * sum(mo) / len(thu),
        "từ mỗi paper, chỉ tên": mean(so_tu),
        "từ mỗi paper, TitleFirst": mean(d["so_tu_ten"] + m * d["so_tu_abstract"] for d, m in zip(thu, mo)),
        "từ mỗi paper, đọc hết": mean(d["so_tu_ten"] + d["so_tu_abstract"] for d in thu),
        "tên rõ: chỉ tên": loc(chi_ten, chac), "tên rõ: đọc hết": loc(du, chac),
        "tên chưa rõ: chỉ tên": loc(chi_ten, mo), "tên chưa rõ: đọc hết": loc(du, mo),
        "% mở, tên tối đa 7 từ": ti_le_mo([n <= 7 for n in so_tu]),
        "% mở, tên từ 13 từ": ti_le_mo([n >= 13 for n in so_tu]),
    }
    for t in (.5, .6, .7, .8, .9, .95, .99):
        kq[f"ngưỡng {t}: đúng"] = dung(ghep(ten, du, t), nhan)
        kq[f"ngưỡng {t}: % mở"] = 100 * sum(c < t for _, c in ten) / len(thu)
    for c in NGANH:
        g = [y == c for y in nhan]
        kq[f"{c}: chỉ tên"], kq[f"{c}: TitleFirst"], kq[f"{c}: đọc hết"] = loc(chi_ten, g), loc(tf, g), loc(du, g)
        kq[f"{c}: % mở"] = ti_le_mo(g)
    return kq


if __name__ == "__main__":
    with Pool(5) as p:
        cac_lan = p.map(mot_lan, range(10))
    bang = {k: {"trung bình": round(mean(x := [r[k] for r in cac_lan]), 2), "độ lệch chuẩn": round(stdev(x), 2),
                "nhỏ nhất": round(min(x), 1), "lớn nhất": round(max(x), 1)} for k in cac_lan[0]}
    for k, v in bang.items():
        print(f"{k:32}", *(f"{a} {b:<7}" for a, b in v.items()))
    print("TitleFirst trừ đọc hết, từng lần:", [round(r["TitleFirst"] - r["đọc hết"], 1) for r in cac_lan])
    json.dump(bang, open(Path(__file__).with_name("ket-qua.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
