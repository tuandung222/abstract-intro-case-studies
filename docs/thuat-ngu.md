# Tra thuật ngữ

Repo này dạy cách viết, nên bạn chỉ cần hiểu thuật ngữ ở mức **đủ để theo câu văn**. Không cần đọc trang này trước. Ở các trang khác, từ nào có gạch chấm bên dưới thì rê chuột vào để xem nghĩa.

## Thuật ngữ về viết paper

| Từ | Nghĩa |
|---|---|
| **abstract** | đoạn tóm tắt đầu bài, đứng riêng vẫn hiểu được |
| **introduction** | phần giới thiệu, giải thích vì sao bài này cần thiết |
| **research gap** (khoảng trống nghiên cứu) | điều chưa ai làm được mà bài này sẽ làm |
| **contribution** (đóng góp) | những điều mới mà bài mang lại |
| **baseline** | phương pháp có sẵn được đem ra so sánh |
| **upper bound** (mức tham chiếu trên) | kết quả của một cách làm trong điều kiện dễ hơn, dùng để biết mình còn cách mức tốt nhất bao xa |
| **state-of-the-art** | kết quả tốt nhất đã công bố tại thời điểm viết bài |
| **related work** | phần nói về các công trình liên quan |
| **reviewer** | người cùng ngành được hội nghị mời đọc và nhận xét bài |
| **topic sentence** (câu chủ đề) | câu đầu đoạn, nêu ý chính của đoạn |

## Thuật ngữ kỹ thuật gặp trong bốn bài

| Từ | Hiểu ngắn gọn | Gặp ở |
|---|---|---|
| **model** | chương trình học cách làm một việc từ nhiều ví dụ, thay vì được viết sẵn từng luật | cả bốn bài |
| **training, inference** | huấn luyện: cho model xem ví dụ để học. Chạy: dùng model với dữ liệu mới | cả bốn bài |
| **ASR** | nhận dạng giọng nói: âm thanh thành chữ | Streaming ITN, Text Refinement, ViP-VL |
| **ITN** | đổi chữ viết theo cách đọc thành chữ viết thông thường: *one point two dollars* → *$1.20* | Streaming ITN |
| **streaming** | xử lý ngay trong lúc đầu vào còn đang tới | Streaming ITN, Text Refinement |
| **offline** | chờ có đủ đầu vào rồi mới xử lý | Streaming ITN, Text Refinement |
| **latency** (độ trễ) | thời gian từ lúc có đầu vào tới lúc có kết quả | Streaming ITN, Text Refinement |
| **token** | mẩu chữ nhỏ mà model đọc và viết, có thể là một từ hoặc một phần của từ | Streaming ITN, Text Refinement, EDWARD-NMT |
| **end-to-end** | một model lo trọn từ đầu vào tới đầu ra, tự học từ dữ liệu | Streaming ITN, Text Refinement |
| **hybrid** | kết hợp model với luật do người viết | Streaming ITN, Text Refinement |
| **seq2seq, encoder-decoder** | model đọc một chuỗi rồi viết ra một chuỗi khác. Nửa đọc là encoder, nửa viết là decoder | Streaming ITN, Text Refinement, EDWARD-NMT |
| **attention** | cơ chế giúp model biết nên nhìn vào chỗ nào của đầu vào khi viết từng chữ | Streaming ITN, Text Refinement |
| **hallucination** | model viết ra nội dung trôi chảy nhưng sai so với đầu vào | Streaming ITN, Text Refinement |
| **simultaneous translation (SiMT)** | dịch đồng thời: dịch khi người nói chưa nói hết câu | Streaming ITN, Text Refinement |
| **wait-k** | quy tắc đơn giản của dịch đồng thời: luôn viết chậm hơn đầu vào *k* bước | Streaming ITN, Text Refinement |
| **pretrained** | đã được huấn luyện trước trên lượng dữ liệu lớn | cả bốn bài |
| **self-supervised learning (SSL)** | học từ dữ liệu không cần người gán đáp án | ViP-VL |
| **Mixture-of-Experts (MoE)** | model có nhiều mạng con, mỗi token chỉ dùng vài mạng | EDWARD-NMT |
| **WER** | tỉ lệ từ sai, càng **thấp** càng tốt. Sai 1 trong 5 từ là 20% | Streaming ITN, Text Refinement, ViP-VL |
| **BLEU** | điểm so bản dịch với bản dịch mẫu, càng **cao** càng tốt | EDWARD-NMT |

## Giảm tuyệt đối và giảm tương đối { #tuong-doi }

Mục này liên quan trực tiếp tới cách viết câu kết quả. Số thật từ bài Text Refinement: WER giảm từ 22.37% xuống 19.67%.

- **Tuyệt đối:** 22.37 − 19.67 = **2.70 điểm phần trăm**.
- **Tương đối:** 2.70 ÷ 22.37 = **12.1%**.

Hai con số nói về cùng một kết quả. Khi viết, phải ghi rõ là loại nào. *A 12.1% relative reduction* là rõ. *WER drops by 12.1%* thì mơ hồ, vì người đọc có thể tưởng WER còn khoảng 10%.
