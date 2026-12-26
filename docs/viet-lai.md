# Hai cách viết cùng một lập luận

Muốn biết sửa bài thì sửa những gì, cách tốt nhất là xem cùng một ý được viết hai lần. Hai paper [Streaming ITN](papers/streaming-itn.md) và [Text Refinement](papers/text-refinement.md) là một cặp như vậy. Chúng giải hai bài toán gần nhau, có nhiều tác giả chung, và dùng cùng một lập luận:

> Phương pháp dựa vào luật thì khó mở rộng. Phương pháp mượn từ dịch đồng thời thì không khớp với bài toán. Vì vậy cần một cách riêng.

Bài sau lên arXiv sau bài trước khoảng bảy tuần. Trang này đi qua bốn thay đổi, mỗi thay đổi có một bài học dùng được khi bạn sửa bản nháp của mình.

## Rút gọn { #gon-hon }

| Phần | Streaming ITN | Text Refinement |
|---|--:|--:|
| Nhược điểm của phương pháp dựa vào luật | I2.6, I2.7, I3.6: **69 từ** | I2.3, I2.4: **29 từ** |
| Vì sao không dùng thẳng dịch đồng thời | I4.1-I4.9: **184 từ** | I3.1-I3.4: **72 từ** |

**Bỏ đi những gì?** Phần lớn là danh sách. Bài trước kể tên năm hướng trong dịch đồng thời (I4.3, I4.4). Trong năm hướng, chỉ *wait-k* được nhắc lại ở phần sau, khi bài nói về cách chờ cố định. Bài sau chỉ giữ hướng này, các phương pháp khác được điểm lại ở mục Related Work.

Bài sau cũng không giải thích dịch đồng thời hoạt động ra sao trước khi phê bình. Nó đi thẳng: đây là một hướng tự nhiên, nhưng nó được làm cho việc khác.

**Giữ lại những gì?** Cả ba bước lý luận: hướng kia là gì, bài toán của mình khác ở đâu, vì vậy hướng kia hỏng ra sao. Rút gọn không làm mất bước nào.

!!! tip "Dùng cho bản nháp của bạn"
    Với mỗi công trình được nhắc tên trong introduction, thử xóa tên đó đi. Nếu câu sau vẫn hiểu được, chuyển công trình ấy sang Related Work. Nếu bài không có mục đó, gom các công trình tương tự vào một câu.

## Nêu đúng nguyên nhân { #nguyen-nhan }

Trong bốn thay đổi, thay đổi này ảnh hưởng tới lập luận nhiều nhất.

| | Streaming ITN | Text Refinement |
|---|---|---|
| Bài toán khác ở chỗ | thay đổi cục bộ, giữ thứ tự từ (I4.7) | đi một chiều, **nhưng** một chữ ra ứng với nhiều chữ vào (I3.3) |
| Vì vậy dịch đồng thời | thừa tính toán, *may be counterproductive* (I4.5, I4.8) | viết lệch, sai nội dung (I3.4) |
| Mức chắc chắn | dè dặt: *may be* | khẳng định, có trích dẫn |

Bài trước nói cách chờ cố định **có thể** phản tác dụng. Phản tác dụng thế nào thì bài chưa nói. Bài sau trả lời được: chữ viết ra bị lệch, vì số chữ hai bên không đều.

**Vì sao bài sau nói chắc hơn?** Vì nhóm tác giả đã có bằng chứng. Trong phần kết quả của Streaming ITN (mục 4.1.2), họ thử *wait-k* và giải thích vì sao nó kém: một chữ ra có thể ứng với nhiều chữ vào, nên dù đã chờ *k* bước, đầu vào vẫn chưa đủ. Nhận xét đó nằm sâu trong phần kết quả của bài trước. Ở bài sau, nó trở thành lý do chính trong introduction.

!!! tip "Dùng cho bản nháp của bạn"
    1. Tìm các câu có *may, might, could* trong phần nêu hạn chế. Bạn có thí nghiệm nào chứng minh không? Nếu có, viết chắc lại và dẫn bằng chứng.
    2. Đọc lại phần phân tích kết quả. Câu nào giải thích vì sao một phương pháp thất bại thường đáng được đưa lên introduction.

## Đặt tên cho bài toán { #dat-ten }

Streaming ITN dùng tên có sẵn của bài toán. Text Refinement gom ITN với sai chính tả, lỗi nhận dạng giọng nói và lỗi gõ, rồi gọi chung là *synchronous text stream refinement* (I1.4).

**Việc này giải quyết một tình huống khó:** viết bài tiếp theo thì nói gì về bài trước của chính nhóm mình? Nhờ phạm vi mới rộng hơn, introduction chỉ cần nói Streaming ITN đạt kết quả tốt, nhưng giải một phần của bài toán (I3.5). Phần so sánh kỹ thuật để dành cho mục Related Work.

!!! tip "Dùng cho bài của bạn"
    Khi làm tiếp một công trình, hỏi: *bài mới giải quyết thêm phần nào?* Rồi tìm một cái tên bao được cả phần cũ lẫn phần mới. Nhớ mô tả bài toán trước khi đặt tên.

## Thêm số liệu vào kết quả { #co-so }

| | Streaming ITN | Text Refinement |
|---|---|---|
| Con số trong abstract | không có | 1.58×, 12.1% |
| Phạm vi được nhắc trong abstract | dữ liệu tiếng Việt | tiếng Việt, tiếng Anh, hai model nền, bản ghi giọng nói thật |
| Danh sách đóng góp | một gạch nêu tác dụng | hai gạch nêu tác dụng, mỗi tác dụng gắn với một phần của phương pháp |

Bài trước thật ra cũng đã thử tiếng Anh, thử model nền thứ hai và thử trên kết quả nhận dạng giọng nói tổng hợp. Abstract không nhắc tới, nên người chỉ đọc abstract sẽ nghĩ bài chỉ thử tiếng Việt.

!!! tip "Dùng cho bản nháp của bạn"
    Liệt kê các thí nghiệm trả lời câu hỏi *có đúng trong trường hợp khác không?* Kiểm tra abstract đã nhắc tới chưa. Nếu chưa, thêm một câu như A7 của Text Refinement.

## Điểm mạnh của bài trước { #bai-truoc }

Bài sau không tốt hơn ở mọi mặt. Ba điều bài trước làm tốt hơn:

- **Có ví dụ vào và ra.** Streaming ITN có *one point two dollars* thành *$1.20*. Introduction của Text Refinement có ví dụ về lỗi (*d↔gi*, *s↔x*) nhưng không có câu nào cho thấy chữ trước và sau khi sửa. Các câu như vậy nằm ở Bảng 3, trong phụ lục.
- **Câu trong abstract ngắn và đều hơn.** Câu dài nhất là 22 từ, so với 54 từ.
- **Hai câu nêu khoảng trống đối xứng nhau.** Đọc A2 và A3 của Streaming ITN là thấy ngay bảng hai cột. Ở Text Refinement phải đọc ba câu và hiểu một thuật ngữ khó.

Nếu ghép điểm mạnh của cả hai, bạn sẽ có một introduction tốt hơn từng bài: ví dụ và sự đối xứng của bài trước, độ gọn và nguyên nhân cụ thể của bài sau. Trang [Khung viết](khung-viet.md) được dựng theo hướng đó.

## Lưu ý

Danh sách tác giả của hai bài không trùng hẳn nhau, và hai hội nghị có yêu cầu về độ dài khác nhau. Một phần thay đổi có thể đến từ đó, không chỉ từ việc sửa cho hay hơn.
