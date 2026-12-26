# Nguồn và bản quyền

## Bốn paper được phân tích { #bon-paper }

| Gọi tắt | Tên đầy đủ | Tác giả | Nơi đăng | Bản dùng |
|---|---|---|---|---|
| **Streaming ITN** | Towards Efficient Simultaneous Inverse Text Normalization with Pretrained Text-to-Text Language Model and Read-Tag-Write Policy | Kiet Anh Hoang, Khanh Le, Bao Nguyen, Linh Pham, Dung Vo, Thai Tran, Mai Nguyen, Tri Nguyen, Vu Le | Interspeech 2026, Long Track | [2610.19492v1](https://arxiv.org/abs/2610.19492v1) |
| **Text Refinement** | Adaptive Synchronous Text Stream Refinement via Monotonic Latency-Aware Training | Khanh Le, Kiet Anh Hoang, Bao Nguyen, Duy Vo, Dung Vo, Thai Tran, Edward Nguyen, Danh Vo, Vu Le, Mai Nguyen, Khoa D. Doan | EACL 2027 | [2612.05245v1](https://arxiv.org/abs/2612.05245v1) |
| **ViP-VL** | ViP-VL: Vietnamese Self-supervised Speech Pretraining Model with Vector-Quantization Learning | Khanh Le, Kiet Anh Hoang, Bao Nguyen, Duy Vo, Dung Vo, Thai Tran, Linh Pham, Khoa D. Doan | Interspeech 2026 | [2606.10360v2](https://arxiv.org/abs/2606.10360v2) |
| **EDWARD-NMT** | EDWARD-NMT: Elastic Dimensions With Adaptive Routing and Dual-consistency for Neural Machine Translation | Edward Nguyen, Thai Tran, Kiet Anh Hoang, Duy Hoang, Duy Vo, Khanh Le, Vu Le | EMNLP 2026 (Findings) | [2610.32115v1](https://arxiv.org/abs/2610.32115v1) |

Nơi đăng lấy theo ghi chú của tác giả trên arXiv. Cả bốn bài dùng giấy phép [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Hai bài Interspeech có mục riêng ghi rằng công cụ AI được dùng để chỉnh sửa câu chữ, còn nội dung khoa học do tác giả làm.

## Quyền tác giả

| Nội dung | Thuộc về |
|---|---|
| Abstract trích nguyên văn | tác giả của từng paper. Phần tô vàng được thêm vào |
| Introduction hiện ra khi bấm nút | tác giả của từng paper, arXiv phục vụ trực tiếp |
| Lời phân tích, bảng, biểu đồ, bài tập | repo này, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Câu gợi ý viết lại, các ví dụ giả định | repo này. *LiveMinutes, LeafNote, GradeOnce, MeetVi, LawLink, RunDiff, HelmetCount* không có thật, số liệu chỉ để minh họa |
| Đề tài mẫu *TitleFirst* | repo này. Thí nghiệm có thật, mã nguồn ở thư mục `thi-nghiem/`, chưa được phản biện |

Phân tích ở đây là nhận định khi đọc, không phải ý kiến của các tác giả.

## Các paper khác được nhắc tới { #paper-khac }

Mục *Khung theo loại bài* và *Viết bài của bạn* có nhắc tới nhiều paper khác, ví dụ SQuAD, LoRA, CheckList. Repo **kể lại** abstract của các bài này bằng tiếng Việt và dẫn link tới bản gốc, không chép nguyên văn. Phần nhận xét dựa trên abstract, trừ khi có ghi khác. Công trình được trích trong bài mẫu có danh sách ở [Bản hoàn chỉnh](quy-trinh/ban-hoan-chinh.md#tham-khao).

## Dữ liệu của đề tài mẫu { #du-lieu }

Tên và abstract của 6 nghìn paper được lấy qua [API của arXiv](https://info.arxiv.org/help/api/index.html). Repo chỉ công bố mã nguồn và số liệu tổng hợp, không đăng lại các abstract đó. Chạy lại:

```bash
python3 thi-nghiem/lay_du_lieu.py
python3 thi-nghiem/chay.py
```

Khoảng ngày đăng được ghi cố định trong mã nguồn, nên chạy lại sẽ ra gần đúng các con số trong bài. Có thể lệch một chút nếu sau đó có paper bị rút hoặc đổi ngành.

Cảm ơn arXiv đã cho dùng dữ liệu mở. Repo này không do arXiv thực hiện hay bảo trợ.

## Cách đo

- Đếm từ theo khoảng trắng. Trích dẫn không tính. Mỗi công thức tính là một từ.
- Nhiệm vụ của từng câu trong [sơ đồ](so-sanh-introduction.md#so-do) được gán bằng tay, ghi trong `scripts/measure.py`.
- Repo chỉ lưu số đo, không lưu nội dung introduction.

```bash
pip install pymupdf
python3 scripts/measure.py
```

Lệnh này tải các bài từ arXiv, rồi ghi lại `data/metrics.json` và các biểu đồ.
