# Cách viết abstract và introduction qua bốn paper

Repo này đọc từng câu trong abstract và introduction của bốn paper về tiếng nói và ngôn ngữ, để xem mỗi câu làm việc gì và vì sao nó đứng ở đó.

**Đọc bản web:** https://tuandung222.github.io/abstract-intro-case-studies/

## Bốn paper

| Paper | Nơi đăng | Điều đáng học nhất |
|---|---|---|
| [Streaming ITN](docs/papers/streaming-itn.md) | Interspeech 2026 | Đặt hai nhóm phương pháp cạnh nhau để lộ ra khoảng trống |
| [Text Refinement](docs/papers/text-refinement.md) | EACL 2027 | Lấy đặc điểm của bài toán làm cơ sở cho lời giải |
| [ViP-VL](docs/papers/vip-vl.md) | Interspeech 2026 | Nêu khoảng trống trong ba câu |
| [EDWARD-NMT](docs/papers/edward-nmt.md) | EMNLP 2026 Findings | Mỗi vấn đề có một lời giải, đúng thứ tự |

## Tổng hợp và luyện viết

| Trang | Nội dung |
|---|---|
| [Tám đặc điểm chung](docs/dac-diem.md) | Cách viết lặp lại qua bốn bài, có ví dụ trước và sau |
| [So sánh bốn abstract](docs/so-sanh-abstract.md) | Vai trò từng câu, phân bổ số từ, cách viết kết quả |
| [So sánh bốn introduction](docs/so-sanh-introduction.md) | Sơ đồ từng câu, cách nối đoạn, danh sách đóng góp |
| [Hai cách viết cùng một lập luận](docs/viet-lai.md) | Cùng một ý được viết lại gọn và chính xác hơn |
| [Điểm cần tránh](docs/diem-can-tranh.md) | Chín chỗ không nên học theo, kèm cách sửa |
| [Khung viết](docs/khung-viet.md) | Bốn bước, có khung và ví dụ |
| [Mẫu câu và từ vựng](docs/mau-cau.md) | Xếp theo việc của câu |
| [Bài tập](docs/bai-tap.md) | Năm bài, có gợi ý |

## Chạy trên máy

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

## Bản quyền

Phần phân tích: [CC BY 4.0](LICENSE). Bốn paper gốc thuộc về tác giả của từng bài, cũng theo CC BY 4.0. Danh sách tác giả: [Nguồn và bản quyền](docs/nguon.md).
