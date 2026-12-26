# Học viết abstract và introduction qua bốn paper

Dành cho sinh viên chưa từng viết paper. Repo đọc từng câu trong abstract và introduction của bốn paper thật: câu làm nhiệm vụ gì, viết bằng cách nào, và làm theo ra sao.

**Đọc bản web:** https://tuandung222.github.io/abstract-intro-case-studies/

## Nhập môn

| Trang | Nội dung |
|---|---|
| [Paper là gì](docs/nhap-mon/paper-la-gi.md) | Khác báo cáo đồ án ở đâu, ai đọc, gồm những phần nào |
| [Lập luận của một paper](docs/nhap-mon/lap-luan.md) | Sáu ý ghép thành một abstract, qua một ví dụ đơn giản |
| [Viết câu và đoạn dễ theo dõi](docs/nhap-mon/viet-cau.md) | Mười kỹ thuật, có câu trước và sau khi sửa |

## Bốn paper

| Paper | Nơi đăng | Học được gì về cách viết |
|---|---|---|
| [Streaming ITN](docs/papers/streaming-itn.md) | Interspeech 2026 | Đặt hai nhóm phương pháp cạnh nhau để người đọc thấy còn thiếu gì |
| [Text Refinement](docs/papers/text-refinement.md) | EACL 2027 | Đặt tên cho bài toán, lấy đặc điểm của bài toán làm lý do cho lời giải |
| [ViP-VL](docs/papers/vip-vl.md) | Interspeech 2026 | Nêu điều còn thiếu trong đúng ba câu |
| [EDWARD-NMT](docs/papers/edward-nmt.md) | EMNLP 2026 Findings | Mỗi vấn đề một lời giải, theo đúng thứ tự |

## Tổng hợp

| Trang | Nội dung |
|---|---|
| [Tám đặc điểm chung](docs/dac-diem.md) | Cách viết lặp lại qua bốn bài, có các bước tự làm |
| [So sánh bốn abstract](docs/so-sanh-abstract.md) | Mỗi câu làm việc gì, dành bao nhiêu chỗ cho mỗi phần |
| [So sánh bốn introduction](docs/so-sanh-introduction.md) | Sơ đồ từng câu, cách nối đoạn, danh sách đóng góp |
| [Hai cách viết cùng một lập luận](docs/viet-lai.md) | Cùng một ý được viết lại gọn và chính xác hơn |
| [Điểm cần tránh](docs/diem-can-tranh.md) | Chín lỗi, kèm cách sửa và cách tự kiểm tra |

## Luyện viết

| Trang | Nội dung |
|---|---|
| [Khung viết](docs/khung-viet.md) | Từ trang giấy trắng tới bản nháp, từng câu một |
| [Mẫu câu và từ vựng](docs/mau-cau.md) | Mẫu có nghĩa tiếng Việt và câu điền thử, lỗi tiếng Anh hay gặp |
| [Bài tập](docs/bai-tap.md) | Tám bài, có sẵn đề tài, số liệu và lời giải |
| [Tra thuật ngữ](docs/thuat-ngu.md) | Nghĩa ngắn gọn của các từ gặp trong bốn bài |

## Chạy trên máy

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

## Bản quyền

Phần phân tích: [CC BY 4.0](LICENSE). Bốn paper gốc thuộc về tác giả của từng bài, cũng theo CC BY 4.0. Danh sách tác giả: [Nguồn và bản quyền](docs/nguon.md).
