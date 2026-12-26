# Khung theo loại bài

Không có một khung nào hợp với mọi đề tài. Bài về dữ liệu mà viết theo khung của bài phương pháp thì câu nào cũng gượng. Mục này có khung abstract, dàn ý introduction, ví dụ điền sẵn và danh sách bằng chứng cần có cho từng loại.

Nên đọc [bước 1, tìm thông điệp](../quy-trinh/thong-diep.md) trước. Có câu thông điệp rồi thì chọn loại rất nhanh.

## Chọn loại { #chon }

Hỏi lần lượt từ trên xuống, dừng ở câu trả lời *đúng* đầu tiên.

| | Câu hỏi | Nếu đúng |
|--:|---|---|
| 1 | Bài của bạn đặt ra một việc trước đây chưa ai đo hay định nghĩa? | [Bài toán mới](bai-toan-moi.md) |
| 2 | Bỏ hết phương pháp đi, bộ dữ liệu hoặc bài kiểm tra của bạn vẫn đáng đăng? | [Bộ dữ liệu và benchmark](du-lieu.md) |
| 3 | Điều quý nhất là một hiểu biết, dùng model nào cũng đúng? | [Phân tích thực nghiệm](thuc-nghiem.md) |
| 4 | Người khác sẽ cài thứ bạn làm về dùng? | [Công cụ và phần mềm](cong-cu.md) |
| 5 | Cách làm đã có, bạn đem sang ngôn ngữ, ngành hoặc loại dữ liệu khác? | [Áp dụng vào nơi mới](noi-moi.md) |
| 6 | Cách cũ làm được rồi, bạn làm rẻ hơn, nhanh hơn? | [Làm cho rẻ hơn, nhanh hơn](hieu-qua.md) |
| 7 | Bạn có cách làm mới, giải được điều cách cũ không giải được? | [Phương pháp mới](../khung-viet.md) |

## Mỗi loại khác nhau ở đâu { #khac-nhau }

| Loại | Câu khoảng trống thường là | Con số quan trọng nhất | Hình đầu tiên nên là |
|---|---|---|---|
| Bài toán mới | chưa ai hỏi câu này | model đạt a, con người đạt b | một ví dụ đầu vào, đầu ra |
| Dữ liệu | muốn làm mà thiếu dữ liệu | model tốt nhất đạt bao nhiêu; hai người gán nhãn giống nhau bao nhiêu phần trăm | bảng so với các bộ khác |
| Thực nghiệm | mọi người tin X nhưng chưa ai kiểm tra kỹ | chênh lệch giữa hai điều kiện | biểu đồ của phát hiện chính |
| Công cụ | việc này đang làm bằng tay | thời gian, số lỗi tìm được | ảnh chụp công cụ |
| Nơi mới | cách cũ dựa vào điều không đúng ở đây | cách cũ nguyên bản so với bản đã sửa | ví dụ cách cũ hỏng |
| Hiệu quả | tốn mà phần lớn là thừa | chi phí từ a xuống b, chất lượng mất c | biểu đồ chi phí và chất lượng |
| Phương pháp | hai hướng cũ, mỗi hướng thiếu một điều | hơn cách tốt nhất bao nhiêu | ý tưởng chính của phương pháp |

## Dùng khung cùng với mười một bước { #dung-khung }

Khung ở mỗi trang thay cho bảy câu của TitleFirst ở [bước 5](../quy-trinh/abstract.md) và thay cho dàn ý ở [bước 6](../quy-trinh/dan-y.md). Các bước còn lại làm như bình thường. Ba điều chung cho mọi khung:

- **Câu giới hạn.** Khung nào chưa có thì thêm một câu ở cuối, lấy từ [bước 4](../quy-trinh/ket-qua.md#gioi-han).
- **Công trình gần nhất.** Dàn ý ở mỗi trang chỉ ghi những đoạn riêng của loại đó. Nếu cần một đoạn cho [công trình gần nhất](../quy-trinh/doan-cong-trinh.md#doan-3), đặt nó ngay trước đoạn nêu ý tưởng.
- **Danh sách đóng góp** luôn nằm cuối.

Muốn xem một đề tài không giống TitleFirst đi trọn quy trình, đọc [Đề tài thứ hai](../quy-trinh/de-tai-hai.md).

## Khi bài thuộc hai loại { #hai-loai }

Chuyện này rất thường gặp. Ba cặp hay đi cùng nhau:

| Cặp | Cách xếp |
|---|---|
| **phát hiện + phương pháp** | phát hiện làm câu *ý tưởng*, phương pháp làm câu tiếp theo. TitleFirst viết như vậy |
| **dữ liệu + phương pháp** | nếu dữ liệu đáng giá hơn, phương pháp chỉ đóng vai trò mức để so. Nếu phương pháp là chính, dữ liệu chỉ cần nửa câu |
| **bài toán mới + dữ liệu** | dùng khung bài toán mới, dữ liệu là câu thứ tư |

Đừng chia đều. Một bài nói hai điều dài bằng nhau thì người đọc thường không nhớ điều nào.

## Bài lý thuyết và bài tổng quan { #it-gap }

Hai loại này ít gặp ở đề tài đầu tay nên không có trang riêng. Điểm cần nhớ:

**Bài lý thuyết.** Thứ bạn để lại là một điều **chứng minh được**. Khung gần nhất là [phân tích thực nghiệm](thuc-nghiem.md), thay phát hiện bằng định lý. Trong abstract, nêu kết quả theo dạng *nếu [điều kiện] thì [kết luận]*, bằng lời, rồi nói nó giải thích được hiện tượng gì hoặc cho phép làm gì. Điều người đọc hay hỏi: điều kiện đó có xảy ra trong thực tế không?

**Bài tổng quan (*survey*).** Thứ bạn để lại là một **cách sắp xếp**. Câu khoảng trống nên là: các bài tổng quan trước dừng ở năm nào, hoặc sắp theo tiêu chí gì khiến khó thấy điều gì. Câu quan trọng nhất là tiêu chí phân nhóm của bạn và điều nó làm lộ ra, không phải số paper đã đọc.

## Thử chọn loại { #thu }

Bốn đề tài giả định dưới đây thuộc loại nào?

> **a.** Cho nhiều model dịch cùng một câu có và không có dấu tiếng Việt, thấy rằng bỏ dấu làm hỏng các câu ngắn nhiều hơn câu dài.
>
> **b.** Dùng model phát hiện vật thể có sẵn để đếm xe máy trong ảnh camera giao thông, sửa lại phần xử lý khi các xe che nhau.
>
> **c.** Thu thập 2 nghìn đoạn ghi âm bác sĩ đọc kết quả khám, gán nhãn thuật ngữ, thử ba model nhận dạng giọng nói.
>
> **d.** Giảm một nửa bộ nhớ khi chạy model trên điện thoại bằng cách chỉ nạp những phần đang dùng.

??? success "Lời giải"
    **a.** Thực nghiệm. Điều quý nhất là hiểu biết về ảnh hưởng của dấu, và nó không gắn với model nào.

    **b.** Áp dụng vào nơi mới. Tính chất khác biệt là xe che nhau dày đặc. Câu khoảng trống nên nói về điều này, không phải về việc chưa ai làm ở Việt Nam.

    **c.** Dữ liệu. Ba model chỉ để làm mốc. Cần chú ý sự đồng ý của người được ghi âm.

    **d.** Hiệu quả. Phải trả lời: có chậm đi không, chất lượng có đổi không.
