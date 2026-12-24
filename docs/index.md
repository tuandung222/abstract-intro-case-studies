# Cách viết abstract và introduction qua bốn paper

Repo này đọc từng câu trong abstract và introduction của bốn paper về tiếng nói và ngôn ngữ, để trả lời hai câu hỏi: **mỗi câu làm việc gì**, và **vì sao nó đứng ở đó**.

| Paper | Nơi đăng | Bài toán | Điều đáng học nhất |
|---|---|---|---|
| [Streaming ITN](papers/streaming-itn.md) | Interspeech 2026 | đổi *one point two dollars* thành *$1.20* ngay khi đang nói | đặt hai nhóm phương pháp cạnh nhau để lộ ra khoảng trống |
| [Text Refinement](papers/text-refinement.md) | EACL 2027 | sửa lỗi văn bản ngay khi văn bản còn đang được sinh ra | lấy đặc điểm của bài toán làm cơ sở cho lời giải |
| [ViP-VL](papers/vip-vl.md) | Interspeech 2026 | model tiếng nói cho tiếng Việt | nêu khoảng trống trong ba câu |
| [EDWARD-NMT](papers/edward-nmt.md) | EMNLP 2026 Findings | model dịch cắt được thành nhiều cỡ | mỗi vấn đề có một lời giải, đúng thứ tự |

Các bài này có một số đồng tác giả chung, nên nhiều cách lập luận lặp lại từ bài này sang bài khác. Nhìn vào phần lặp lại sẽ dễ thấy cách viết hơn so với đọc một bài riêng lẻ.

## Cách lập luận chung

Phần lớn các bài đi theo năm bước:

1. Có hai nhóm phương pháp. Nhóm thứ nhất có điều A nhưng thiếu điều B.
2. Nhóm thứ hai có B nhưng thiếu A, **vì** một nguyên nhân cụ thể.
3. Bài toán có một đặc điểm riêng mà hai nhóm chưa dùng tới.
4. Phương pháp mới dựa vào đặc điểm đó để có cả A và B.
5. Kết quả được so với cả hai nhóm.

| Bước | Streaming ITN | Text Refinement | ViP-VL | EDWARD-NMT |
|--:|---|---|---|---|
| 1 | A2, I3.6 | A2, I2.4 | I4.1 | I2.3 |
| 2 | A3, I3.7 | A4, I3.4 | I4.2 | I2.5 |
| 3 | I4.7 | I3.3 | I5.2 | không có |
| 4 | A5, gạch 2 | A5, I4.5 | I5.3 | I3.2-I3.3 |
| 5 | A6, I5.2 | A6, gạch 3 | A3, chưa tách theo nhóm | I4.3, so với nhóm khác |

Streaming ITN và Text Refinement có đủ cả năm bước. Nên bắt đầu từ hai bài đó.

## Nên đọc theo thứ tự nào

| Bạn có | Đọc |
|---|---|
| 10 phút | [Lập luận chính của Streaming ITN](papers/streaming-itn.md#lap-luan), rồi [đoạn 3 của Text Refinement](papers/text-refinement.md#i3) |
| 30 phút | thêm [Tám đặc điểm chung](dac-diem.md) và [Hai cách viết cùng một lập luận](viet-lai.md) |
| Một buổi | cả bốn bài, sau đó làm [Bài tập](bai-tap.md) |
| Đang viết paper | [Khung viết](khung-viet.md), [Mẫu câu và từ vựng](mau-cau.md), [Điểm cần tránh](diem-can-tranh.md) |

## Ký hiệu

- **A3** là câu 3 của abstract. **I2.5** là câu 5, đoạn 2 của introduction.
- Biểu đồ độ dài câu: mỗi cột là một câu, số trên cột là số từ. <span class="key key-short"></span> ≤12 từ, <span class="key key-mid"></span> 13-34 từ, <span class="key key-long"></span> ≥35 từ.
- **Abstract được trích nguyên văn.** Chỗ ==tô vàng== là phần được đánh dấu thêm.
- **Introduction không được chép vào đây.** Mỗi câu có một dòng tóm tắt tiếng Việt. Nút **Mở bản gốc tại đây** hiện đoạn tương ứng từ arXiv.
- Các thuật ngữ quen thuộc như *baseline*, *decoder*, *attention*, *streaming*, *hallucination* được giữ nguyên tiếng Anh. *Hallucination* là khi model sinh ra nội dung trôi chảy nhưng sai so với đầu vào.

## Lưu ý khi đọc

- Các nhận xét về tác dụng của một cách viết là cách lý giải khi đọc, chưa được kiểm chứng bằng khảo sát.
- Bốn bài là số lượng nhỏ. Viết theo cấu trúc này không bảo đảm bài được nhận.
- Repo phân tích cách viết, không đánh giá chất lượng khoa học của các paper.

Tên đầy đủ, tác giả và giấy phép của từng bài: [Nguồn và bản quyền](nguon.md).
