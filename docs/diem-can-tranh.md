# Điểm cần tránh

Paper đã được nhận vẫn có những chỗ viết chưa tốt. Đọc được các chỗ đó giúp bạn tránh lặp lại. Trang này gom chín lỗi gặp trong bốn bài, mỗi lỗi có: chỗ xảy ra, vì sao là vấn đề, cách sửa, và cách tự kiểm tra bài của mình.

Các nhận xét ở đây chỉ nói về **cách viết**. Chúng không đánh giá nội dung khoa học của các paper.

## 1. Abstract không có số { #thieu-so }

**Ở đâu.** Abstract của Streaming ITN, ViP-VL và EDWARD-NMT không có con số kết quả nào, dù thân bài có số tốt. ViP-VL có nêu 17 nghìn giờ, nhưng đó là quy mô dữ liệu.

**Vì sao là vấn đề.** *Comparable* và *outperform* không cho biết hơn kém bao nhiêu. Hơn 0.1 điểm và hơn gấp đôi đều viết được bằng cùng một từ. Người chỉ đọc abstract sẽ không biết kết quả của bạn thuộc loại nào.

**Cách sửa.** Chọn **một** con số quan trọng nhất, rồi viết đủ ba thứ: giá trị, thước đo, mức để so.

> **Trước:** ... outperforming hybrid methods.
>
> **Sau:** ... reaching a word error rate of 4.21%, about half that of a hybrid baseline (8.27%).

Trong câu sau, *4.21%* là giá trị, *word error rate* là thước đo, *8.27%* là mức để so. Cụm *about half* tính sẵn phép so cho người đọc.

**Tự kiểm tra.** Khoanh mọi con số trong abstract. Không có con số nào về kết quả thì cần thêm.

## 2. Con số không rõ so với gì { #khong-moc }

**Ở đâu.** [A6 của Text Refinement](papers/text-refinement.md#a6). Con số 1.58× đứng ngay sau cụm nói về các phương pháp khác. Theo Bảng 1, đó là mức tăng so với chính model này khi tắt phần lưu.

**Vì sao là vấn đề.** Người đọc sẽ tự gán mức so sánh theo từ đứng gần nhất, và ở đây là gán sai.

> **Trước:** ... achieving 1.58× inference throughput via fully cached, batched execution.
>
> **Sau:** ... and caching makes our model 1.58× faster than the same model without it.

**Tự kiểm tra.** Sau mỗi con số, hỏi *so với cái gì?*. Câu trả lời phải nằm trong cùng câu đó.

## 3. Khẳng định mạnh hơn bằng chứng { #noi-qua }

| Ở đâu | Bài viết | Bằng chứng trong bài | Nên viết |
|---|---|---|---|
| Streaming ITN, I5.4 | *ensures* khả năng dùng cho ngôn ngữ khác | thử thêm tiếng Anh | *suggests*, hoặc nói thẳng đã thử tiếng Anh |
| ViP-VL, A3 và I5.5 | *state-of-the-art* trên bốn bài toán | nhận dạng giọng nói: tốt nhất về tỉ lệ sai *trung bình*, nhưng chỉ dẫn đầu 1 trong 5 tập kiểm tra; nhận diện người nói: tốt nhất về EER, thứ hai về minDCF | nêu rõ thước đo, ví dụ *the lowest average word error rate* |
| ViP-VL, I4.2 | VietASR không công bố trọng số | mục 3.2 dùng một bản VietASR được công bố | nói rõ là trọng số của bản pretrained |

**Vì sao là vấn đề.** Reviewer thường chọn câu mạnh nhất trong bài rồi đi tìm bảng chứng minh nó. Nếu bảng chỉ đúng một phần, họ sẽ nghi ngờ cả những câu khác.

**Tự kiểm tra.** Kẻ hai cột. Cột trái chép mọi câu khẳng định trong abstract và introduction. Cột phải ghi số bảng hoặc số hình chứng minh nó. Ô nào trống hoặc chỉ đúng một phần thì thu hẹp câu lại. Xem [bảng chọn từ theo mức chắc chắn](nhap-mon/viet-cau.md#muc-do).

## 4. Tên thành phần quá chung { #ten-chung }

**Ở đâu.** [A5 của Streaming ITN](papers/streaming-itn.md#a5): *architectural adaptations*, *a specialized training strategy*, *inference optimizations*.

**Vì sao là vấn đề.** Các cụm này đúng với hàng nghìn paper. Chúng cho biết bài có bốn phần, nhưng không cho biết phần nào làm gì.

**Cách sửa.** Bớt số thành phần, nói kỹ thành phần quan trọng nhất. Thay danh từ chung bằng động từ cụ thể:

> **Trước:** a specialized training strategy
>
> **Sau:** we cut training sentences at random points, so the model learns to handle unfinished sentences

**Tự kiểm tra.** Chép cụm từ đó sang một paper ở lĩnh vực khác. Nếu vẫn đúng, nó chưa nói gì về bài của bạn.

## 5. Quá nhiều thuật ngữ trong một câu { #thuat-ngu }

**Ở đâu.** [A2 của ViP-VL](papers/vip-vl.md#a2): 46 từ, năm tên riêng.

**Vì sao là vấn đề.** Gặp một tên lạ, người đọc phải tạm nhớ nó và chờ lời giải thích. Năm cái tên trong một câu là năm thứ phải nhớ cùng lúc.

**Cách sửa.** Mỗi câu tối đa hai tên mới. Tách phần có sẵn khỏi phần tự làm. Có [bản viết lại](papers/vip-vl.md#goi-y).

Câu dài không phải lúc nào cũng khó đọc. A5 của Text Refinement dài 54 từ nhưng dễ theo hơn, nhờ có đánh số (1), (2), (3) và có lời giải thích sau mỗi tên.

**Tự kiểm tra.** Gạch chân mọi tên viết hoa và mọi thuật ngữ trong một câu. Từ ba trở lên thì tách.

## 6. Nhắc lại mà không thêm thông tin { #lap-lai }

| Câu | Nhắc lại | Có thể thêm |
|---|---|---|
| ViP-VL, I5.5 | A3 | tỉ lệ sai trung bình 13.76% |
| EDWARD-NMT, I4.1 | A5 | lý do chọn bốn bộ dữ liệu |
| Streaming ITN, nửa sau của I3.6 | I2.7 | rút thành một vế ngắn, vì hạn chế này vừa được nói |

**Vì sao là vấn đề.** Ý chính của paper cần được nhắc lại vài lần, nên lặp lại không sai. Nhưng câu sau giống hệt câu trước thì chiếm chỗ mà không cho biết thêm gì.

**Cách sửa.** Mỗi lần nhắc thêm một thứ: con số, lý do, hoặc phạm vi. Abstract nói *tốt hơn*, introduction nói *tốt hơn bao nhiêu*, phần kết quả nói *tốt hơn ở đâu và vì sao*.

## 7. Câu thiếu mệnh đề chính { #thieu-menh-de }

**Ở đâu.** Streaming ITN, gạch đóng góp thứ nhất. Một câu bắt đầu bằng *That together enable* đứng riêng sau dấu chấm.

**Vì sao là vấn đề.** Đây là lỗi ngữ pháp. *That* ở đây nối với danh từ của câu trước, nên không thể đứng đầu một câu mới.

**Cách sửa.** Nối vào câu trước, hoặc đổi thành *Together, these changes enable...*

**Tự kiểm tra.** Mỗi câu phải có một chủ ngữ và một động từ chia. Các câu dễ sai là câu bắt đầu bằng *That, Which, Because, While*. Đọc to lên, câu nào nghe như chưa nói hết thì xem lại.

## 8. Từ khen { #tu-khen }

Những từ này xuất hiện trong abstract hoặc introduction của bốn bài: *novel, robust, highly, seamlessly, truly, rigorously, comprehensive, extensive*.

**Vì sao là vấn đề.** Phần lớn là lời đánh giá, không phải thông tin kiểm tra được. *Extensive experiments* không thuyết phục bằng *experiments on four benchmarks*.

**Cách thử.** Xóa từ đó đi. Nếu nghĩa không đổi thì nên bỏ.

> *We rigorously test the model on 50k held-out sentences* → *We test the model on 50k held-out sentences*

**Khi nào giữ.** Khi từ có nghĩa đo được. *Robust* dùng được nếu có thí nghiệm trên dữ liệu nhiễu. *Novel* dùng được một lần, ở chỗ chỉ ra điều gì mới.

## 9. Cách nhắc tới công trình khác { #loi-nang }

**Ở đâu.** ViP-VL, I3.4 dùng *"brute force"* (chỉ dựa vào khối lượng lớn) cho hướng dựa vào dữ liệu lớn.

**Vì sao là vấn đề.** Từ này hơi nặng và không thêm thông tin. Tác giả của các công trình đó cũng có thể là reviewer của bạn.

**Cách sửa.** Nêu điều họ chưa làm, bỏ phần đánh giá.

> These studies do not separate the effect of design from the effect of data.

So sánh với cách Streaming ITN nói về dịch đồng thời ở I4.5: công nhận nó hiệu quả cho việc của nó, rồi mới nói vì sao không hợp ở đây.

**Tự kiểm tra.** Tưởng tượng tác giả của công trình đó đang ngồi cạnh bạn. Bạn có đọc to câu này lên được không?

## Dùng trang này khi sửa bài { #danh-sach }

Đừng tìm cả chín lỗi trong một lượt đọc. Ghép chúng vào [bốn lượt sửa ở trang Khung viết](khung-viet.md#kiem-tra):

- **Lượt bằng chứng:** lỗi 1, 2, 3 và 8.
- **Lượt câu chữ:** lỗi 4, 5, 6, 7 và 9.
