"""Lấy tên bài và abstract của 6 nghìn paper từ API công khai của arXiv, lưu vào du-lieu.json."""
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
NGANH = ["cs.CL", "cs.CV", "cs.LG", "cs.RO", "cs.CR", "cs.SE"]
MOI_NGANH = 1000


def goi_api(nganh, bat_dau, so_luong=500):
    tham_so = urllib.parse.urlencode({
        "search_query": f"cat:{nganh} AND submittedDate:[202609010000 TO 202612240000]",
        "start": bat_dau, "max_results": so_luong,
        "sortBy": "submittedDate", "sortOrder": "descending",
    })
    for _ in range(4):
        try:
            with urllib.request.urlopen("https://export.arxiv.org/api/query?" + tham_so, timeout=90) as r:
                bai = ET.fromstring(r.read()).findall("a:entry", NS)
            if bai:
                return bai
        except OSError as loi:
            print("thử lại:", nganh, bat_dau, loi)
        time.sleep(5)
    return []


tat_ca = {}
for nganh in NGANH:
    dem = 0
    for bat_dau in range(0, 4000, 500):
        trang = goi_api(nganh, bat_dau)
        for e in trang:
            ma = re.search(r"abs/(.+?)v\d+$", e.find("a:id", NS).text)[1]
            nganh_chinh = e.find("x:primary_category", NS).get("term")
            if nganh_chinh == nganh and ma not in tat_ca and dem < MOI_NGANH:
                tat_ca[ma] = {
                    "id": ma, "cat": nganh,
                    "title": " ".join(e.find("a:title", NS).text.split()),
                    "abstract": " ".join(e.find("a:summary", NS).text.split()),
                    "date": e.find("a:published", NS).text[:10],
                }
                dem += 1
        print(nganh, dem)
        time.sleep(3)  # arXiv đề nghị nghỉ 3 giây giữa hai lần gọi
        if dem >= MOI_NGANH or not trang:
            break

with open(Path(__file__).with_name("du-lieu.json"), "w", encoding="utf-8") as f:
    json.dump(list(tat_ca.values()), f, ensure_ascii=False)
print("đã lưu", len(tat_ca), "paper")
