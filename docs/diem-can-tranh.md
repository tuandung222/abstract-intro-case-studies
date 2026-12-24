# Điểm cần tránh

Bốn paper này viết tốt, nhưng vẫn có những chỗ không nên học theo. Mỗi mục dưới đây có ví dụ thật và cách sửa.

## 1. Abstract không có số { #thieu-so }

**Ở đâu:** Streaming ITN và EDWARD-NMT không có con số kết quả nào trong abstract, dù thân bài có số tốt.

**Vì sao nên sửa:** *comparable* và *outperform* không cho biết hơn kém bao nhiêu. Hơn 0.1 điểm và hơn gấp đôi đều viết được như vậy.

**Cách sửa:** chọn một con số quan trọng nhất và nêu đủ ba thứ: giá trị, đơn vị đo, mốc so sánh.

> **Trước:** ... outperforming hybrid methods.
>
> **Sau:** ... reaching 4.21% word error rate, about half that of a hybrid baseline (8.27%).

## 2. Con số không rõ mốc so sánh

**Ở đâu:** Text Refinement, A6. Con số 1.58× đứng ngay sau cụm nói về các baseline. Theo Bảng 1, đó là mức tăng so với chính model này khi tắt cache.

**Cách sửa:** thêm mốc vào ngay cạnh con số.

> **Trước:** ... achieving 1.58× inference throughput via fully cached, batched execution.
>
> **Sau:** ... and caching makes our model 1.58× faster than the same model without it.

## 3. Khẳng định mạnh hơn bằng chứng

| Ở đâu | Bài viết | Bằng chứng trong bài | Nên viết |
|---|---|---|---|
| Streaming ITN, I5.4 | *ensures* khả năng dùng cho ngôn ngữ khác | thử thêm tiếng Anh | *suggests*, hoặc nói thẳng đã thử tiếng Anh |
| ViP-VL, A3 và I5.5 | *state-of-the-art* trên bốn bài toán | nhận dạng giọng nói: tốt nhất về WER *trung bình*, nhưng chỉ dẫn đầu 1 trong 5 tập test; nhận diện người nói: tốt nhất về EER, thứ hai về minDCF | nêu rõ thước đo, ví dụ *best average WER* |
| ViP-VL, I4.2 | VietASR không công bố trọng số | mục 3.2 dùng một bản VietASR được công bố | nói rõ là trọng số của bản pretrained |

**Cách tự kiểm tra:** với mỗi câu khẳng định, tìm đúng bảng hoặc hình chứng minh nó. Nếu bảng chỉ đúng một phần, thu hẹp câu lại cho khớp.

## 4. Tên thành phần quá chung

**Ở đâu:** Streaming ITN, A5: *architectural adaptations*, *a specialized training strategy*, *inference optimizations*.

**Cách thử:** chép cụm từ đó sang một paper khác. Nếu vẫn đúng thì nó chưa nói gì về bài của bạn.

**Cách sửa:** bớt số thành phần, giải thích kỹ thành phần quan trọng nhất.

## 5. Quá nhiều thuật ngữ trong một câu

**Ở đâu:** ViP-VL, A2: 46 từ, năm tên riêng.

**Cách sửa:** mỗi câu tối đa hai tên mới. Tách phần có sẵn khỏi phần tự làm. Có [bản viết lại](papers/vip-vl.md#goi-y).

Câu dài không phải lúc nào cũng khó đọc. A5 của Text Refinement dài 54 từ nhưng dễ theo hơn nhờ có đánh số (1), (2), (3) và mỗi phần đều kèm tác dụng.

## 6. Nhắc lại mà không thêm thông tin

| Câu | Nhắc lại | Có thể thêm |
|---|---|---|
| ViP-VL, I5.5 | A3 | WER trung bình 13.76% |
| EDWARD-NMT, I4.1 | A5 | lý do chọn bốn bộ dữ liệu |
| Streaming ITN, I3.6 | I2.7 | chỉ cần một vế ngắn, vì hạn chế này vừa được nói |

Nhắc lại ý chính là cần thiết. Mỗi lần nhắc nên thêm một thứ: con số, lý do, hoặc phạm vi.

## 7. Câu thiếu mệnh đề chính

**Ở đâu:** Streaming ITN, gạch đóng góp thứ nhất. Một câu bắt đầu bằng *That together enable* đứng riêng sau dấu chấm.

**Cách sửa:** nối vào câu trước, hoặc đổi thành *Together, these changes enable...*

Lỗi này dễ sót khi cắt một câu dài thành hai. Đọc to từng câu là cách tìm ra nhanh nhất.

## 8. Từ khen

Những từ này xuất hiện trong abstract hoặc introduction của bốn bài: *novel, powerful, robust, highly, seamlessly, truly, rigorously, comprehensive, extensive*.

**Cách thử:** xóa từ đó đi. Nếu nghĩa không đổi thì nên bỏ.

> *We rigorously test the model on 50k held-out sentences* → *We test the model on 50k held-out sentences*

Giữ lại khi từ có nghĩa đo được. Ví dụ, *robust* đi kèm thí nghiệm trên dữ liệu nhiễu.

## 9. Lời nặng về công trình khác

**Ở đâu:** ViP-VL, I3.4 dùng *"brute force"* cho hướng dựa vào dữ liệu lớn.

**Cách sửa:** nêu điều họ chưa làm, bỏ phần đánh giá.

> Their gains are not separated into the effect of design and the effect of data.

So sánh với cách Streaming ITN nói về dịch đồng thời ở I4.5: công nhận nó hiệu quả cho việc của nó, rồi mới nói vì sao không hợp ở đây.
