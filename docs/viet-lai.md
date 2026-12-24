# Hai cách viết cùng một lập luận

[Streaming ITN](papers/streaming-itn.md) và [Text Refinement](papers/text-refinement.md) giải hai bài toán gần nhau và dùng chung một lập luận:

> Phương pháp dựa vào luật thì khó mở rộng. Phương pháp mượn từ dịch đồng thời thì không khớp với bài toán. Vì vậy cần một cách riêng.

Bài sau lên arXiv sau bài trước khoảng bảy tuần. Đặt hai bản cạnh nhau, có thể thấy cùng một ý được viết lại gọn và chính xác hơn như thế nào.

## Rút gọn { #gon-hon }

| Phần | Streaming ITN | Text Refinement |
|---|--:|--:|
| Nhược điểm của phương pháp dựa vào luật | I2.6, I2.7, I3.6: **69 từ** | I2.3, I2.4: **29 từ** |
| Vì sao không dùng thẳng dịch đồng thời | I4.1-I4.9: **184 từ** | I3.1-I3.4: **72 từ** |

Phần được cắt là danh sách. Bài trước kể tên năm hướng trong dịch đồng thời (I4.3, I4.4). Bài sau chỉ giữ wait-k, vì đó là cách được đem ra phê bình. Các phương pháp khác được điểm lại trong mục Related Work, với danh sách không trùng hẳn bài trước.

!!! tip "Rút ra"
    Trong introduction, chỉ nêu tên những phương pháp mà lập luận cần tới. Danh sách đầy đủ thuộc về Related Work. Nếu bài không có mục đó, hãy gom chúng vào một câu.

## Nêu đúng nguyên nhân { #nguyen-nhan }

Đây là thay đổi đáng học nhất.

| | Streaming ITN | Text Refinement |
|---|---|---|
| Bài toán khác ở chỗ | thay đổi cục bộ, giữ thứ tự từ (I4.7) | đi một chiều, **nhưng** một token đầu ra ứng với nhiều từ đầu vào (I3.3) |
| Vì vậy dịch đồng thời | thừa tính toán, *may be counterproductive* (I4.5, I4.8) | làm lệch decoder, gây hallucination (I3.4) |
| Mức chắc chắn | dè dặt | khẳng định, có trích dẫn |

Bài trước chỉ dự đoán rằng cách chờ cố định *có thể* phản tác dụng. Bài sau nói rõ nó hỏng ra sao.

Sự khác biệt này có nguồn gốc. Trong phần kết quả của Streaming ITN (mục 4.1.2), nhóm tác giả thử wait-k và giải thích vì sao nó kém: một token đầu ra có thể ứng với nhiều token đầu vào, nên dù đã chờ k bước, đầu vào vẫn chưa đủ. Nhận xét đó nằm sâu trong phần kết quả của bài trước, rồi trở thành **tiền đề trong introduction** của bài sau.

!!! tip "Rút ra"
    Đọc lại phần phân tích kết quả của bài cũ. Một câu giải thích vì sao baseline thất bại có thể là điểm bắt đầu cho bài tiếp theo.

## Đặt tên cho bài toán { #dat-ten }

Streaming ITN dùng tên có sẵn của bài toán. Text Refinement gom ITN với sai chính tả, lỗi nhận dạng giọng nói và lỗi gõ, rồi gọi chung là *synchronous text stream refinement* (I1.4).

Tên mới tạo ra một phạm vi rộng hơn. Nhờ đó bài sau có thể nói Streaming ITN tốt nhưng chỉ giải một phần (I3.5). Khi viết bài nối tiếp chính công trình của mình, đây là cách tách hai bài mà không phải chê bài cũ.

## Thêm số liệu vào kết quả { #co-so }

| | Streaming ITN | Text Refinement |
|---|---|---|
| Con số trong abstract | không có | 1.58×, 12.1% |
| Phạm vi | dữ liệu tiếng Việt | tiếng Việt, tiếng Anh, hai backbone, ASR thật |
| Danh sách đóng góp | nêu cách làm | nêu cách làm **và** vì sao có tác dụng |

Bài trước cũng đã thử tiếng Anh, backbone thứ hai và dữ liệu ASR, nhưng abstract không nhắc tới. Người chỉ đọc abstract sẽ không biết.

!!! tip "Rút ra"
    Trước khi nộp, liệt kê các thí nghiệm trả lời câu hỏi "có đúng trong trường hợp khác không?", rồi kiểm tra abstract đã nhắc tới chưa.

## Điểm mạnh của bài trước { #bai-truoc }

- **Ví dụ vào và ra.** Streaming ITN có *one point two dollars* thành *$1.20*. Introduction của Text Refinement chỉ kể tên các loại lỗi. Các câu mẫu trước và sau khi sửa nằm tận Bảng 3, trong phụ lục.
- **Câu trong abstract đều và ngắn hơn.** Câu dài nhất là 22 từ, so với 54 từ.
- **Hai câu nêu khoảng trống đối xứng nhau.** A2 và A3 của Streaming ITN tạo thành bảng hai điều kiện rất rõ.

## Lưu ý

Hai bài không do cùng một nhóm người viết hoàn toàn, và đăng ở hai hội nghị có yêu cầu về độ dài khác nhau. Một phần thay đổi có thể đến từ đó, không chỉ từ việc viết lại cho tốt hơn.
