# So sánh bốn introduction

Introduction dài hơn abstract nhiều lần, nên khó nhìn ra cấu trúc nếu chỉ đọc từ đầu tới cuối. Trang này vẽ cấu trúc đó ra, rồi so từng phần: câu mở đầu, chỗ nối đoạn, chỗ đặt khoảng trống, danh sách đóng góp.

## Sơ đồ nhiệm vụ của từng câu { #so-do }

--8<-- "ban-do-cau.html"

<small><span class="key key-B"></span> **B** bài toán &nbsp; <span class="key key-C"></span> **C** cách đã có &nbsp; <span class="key key-H"></span> **H** hạn chế, khoảng trống &nbsp; <span class="key key-G"></span> **G** lời giải &nbsp; <span class="key key-K"></span> **K** kết quả &nbsp; <span class="key key-D"></span> **D** danh sách đóng góp</small>

**Cách đọc sơ đồ.** Mỗi hàng là một introduction, đọc từ trái sang phải. Mỗi ô là một câu, ô càng rộng thì câu càng dài. Khoảng hở lớn là chỗ sang đoạn mới. Rê chuột vào một ô để biết đó là câu nào.

Bảng dưới cộng số từ theo từng nhiệm vụ. Ví dụ, 33% ở hàng C nghĩa là một phần ba introduction của Streaming ITN dùng để kể các cách đã có.

--8<-- "ti-le-vai-tro.md"

<small>Tính theo số từ. Nhiệm vụ của từng câu do repo này gán khi đọc. Một câu có thể làm hai việc, khi đó lấy việc của mệnh đề chính.</small>

**Nhìn sơ đồ, bạn thấy gì?**

1. **Cả bốn bài đi theo cùng một thứ tự:** bài toán, cách đã có và hạn chế, lời giải, kết quả hoặc đóng góp. Không bài nào nói về lời giải (màu xanh) trước khi nói xong hạn chế (màu cam).
2. **Hạn chế chiếm 21% tới 40% số từ.** Người mới viết thường dành rất ít chỗ cho phần này và vội kể phương pháp. Bốn bài ở đây làm ngược lại: ở ViP-VL, hạn chế là phần dài nhất.
3. **Có hai cách sắp xếp công trình trước (C) và hạn chế (H).** Ở Streaming ITN và Text Refinement, hai màu xen kẽ nhau: kể một nhóm, nêu hạn chế của nhóm đó, rồi mới sang nhóm tiếp theo. ViP-VL kể gần hết một đoạn rồi mới nêu hạn chế ở câu cuối. Người mới viết nên chọn cách xen kẽ, vì mỗi hạn chế nằm ngay cạnh nhóm mà nó nói tới.
4. **Kết quả chiếm ít chỗ,** trừ EDWARD-NMT với 16%. Số liệu chi tiết để dành cho phần thí nghiệm.

**Vì sao phần "cách đã có" chênh nhau nhiều?** Hai bài Interspeech không có mục Related Work, nên introduction phải làm luôn việc đó (33% và 28%). Hai bài còn lại có mục riêng, nên chỉ cần 4% và 7%. Trước khi viết, hãy quyết định bài của bạn có mục Related Work hay không.

## Câu mở đầu { #mo-dau }

| Paper | Câu đầu nói về | Kiểu | Hợp khi |
|---|---|---|---|
| Streaming ITN | ITN đổi chữ dạng nói thành chữ viết | định nghĩa bài toán | bài toán ít người biết |
| Text Refinement | các ứng dụng sinh ra chữ theo thời gian thực | nơi vấn đề xảy ra | vấn đề có nhiều ứng dụng |
| ViP-VL | SSL giúp xử lý tiếng nói tiến bộ | bối cảnh kỹ thuật | kỹ thuật là trung tâm của bài |
| EDWARD-NMT | dữ liệu dịch máy trộn nhiều loại | khó khăn cốt lõi | người đọc đã biết bài toán |

Kiểu thứ ba dễ viết nhất nhưng cũng dễ chung chung nhất. *X has recently driven significant advances* đúng với gần như mọi kỹ thuật. Nếu bạn mở bài kiểu này, câu thứ hai phải nói ngay điều gì đó riêng.

## Cách nối các đoạn { #noi-doan }

Một introduction liền mạch thường nhờ kỹ thuật này: câu cuối đoạn trước để lại một vấn đề, câu đầu đoạn sau nói tiếp đúng vấn đề đó.

| Paper | Cuối đoạn trước | Đầu đoạn sau |
|---|---|---|
| Streaming ITN, đoạn 3 sang 4 | seq2seq không streaming được (I3.7) | *To adapt...* cách làm cho seq2seq streaming (I4.1) |
| Text Refinement, đoạn 2 sang 3 | dựa vào luật thì bị giới hạn (I2.4) | *A natural alternative...* một hướng không cần luật (I3.1) |
| ViP-VL, đoạn 2 sang 3 | một trở ngại khi dùng BEST-RQ (I2.8) | *Another major barrier...* trở ngại tiếp theo (I3.1) |
| EDWARD-NMT, đoạn 2 sang 3 | chưa có cách điều chỉnh cả hai (I2.6) | *To address these gaps...* (I3.1) |

Có ba cách nối trong bảng này:

- **Vấn đề → cách giải quyết:** ITN và EDWARD-NMT.
- **Vấn đề → hướng khác không có vấn đề đó:** Text Refinement.
- **Trở ngại → trở ngại nữa:** ViP-VL, bằng từ *Another*.

**Cách kiểm tra bài của bạn.** Chép riêng câu đầu và câu cuối của từng đoạn ra giấy. Đọc liền các câu đó. Nếu vẫn hiểu lập luận, các đoạn đã nối tốt. Nếu có chỗ bị nhảy, bạn biết ngay cần sửa giữa hai đoạn nào.

## Chỗ đặt câu nêu khoảng trống { #vi-tri }

| Paper | Vị trí | Hình thức |
|---|---|---|
| Streaming ITN | cuối đoạn 3, thêm một khoảng trống khác ở cuối đoạn 4 | hai câu đối xứng, rồi *Consequently,* |
| Text Refinement | cuối đoạn 2, giữa và cuối đoạn 3 | mỗi nhóm phương pháp một khoảng trống |
| ViP-VL | cuối đoạn 4 | *This leaves a critical gap:* |
| EDWARD-NMT | cuối đoạn 2 | *Consequently,* |

Vị trí thường gặp là **cuối đoạn**, ngay trước khi lời giải bắt đầu. Đặt ở giữa đoạn thì câu dễ bị các câu xung quanh che mất.

Từ *Consequently* có mặt trong introduction của cả bốn bài, mỗi bài đúng một lần. Nó thường đứng ở chỗ rút ra hệ quả từ những điều vừa nêu. Khi dùng từ này, hãy kiểm tra: hai, ba câu trước có thật sự dẫn tới câu này không? Nếu chỉ là hai ý đứng cạnh nhau, đừng dùng *Consequently*.

## Danh sách đóng góp { #dong-gop }

| Paper | Hình thức | Mở đầu mỗi gạch |
|---|---|---|
| Streaming ITN | 3 gạch, 116 từ | cụm danh từ, rồi dấu hai chấm |
| Text Refinement | 3 gạch, 173 từ | tên phương pháp in đậm, rồi *We introduce / We propose / We evaluate* |
| ViP-VL | không có gạch, một đoạn 115 từ | phát hiện, phương pháp, kết quả |
| EDWARD-NMT | 3 gạch, 71 từ | *We propose / We formulate / We demonstrate* |

- **EDWARD-NMT** gọn nhất: mỗi gạch một câu, mỗi động từ một loại đóng góp. Nên làm theo cách này khi mới viết.
- **Text Refinement** giải thích đủ nhất: hai gạch về phương pháp có tên, cách làm, tác dụng. Hợp khi phương pháp khó đoán qua tên.
- **ViP-VL** cho thấy không bắt buộc phải dùng gạch đầu dòng.

Cả ba bài có gạch đầu dòng đều dành hai gạch đầu cho phương pháp và gạch cuối cho thực nghiệm.

**Một đóng góp tốt trả lời được câu hỏi:** *sau bài này, người khác có thêm điều gì để dùng hoặc để biết?* *We conduct experiments* không phải là đóng góp. *We show that caching does not hurt accuracy* mới là đóng góp.

## Độ dài câu { #do-dai }

=== "Streaming ITN"

    --8<-- "nhip-itn-intro.html"

=== "Text Refinement"

    --8<-- "nhip-refine-intro.html"

=== "ViP-VL"

    --8<-- "nhip-vip-intro.html"

=== "EDWARD-NMT"

    --8<-- "nhip-edward-intro.html"

Phần lớn các câu dài từ 13 đến 34 từ. Câu ngắn thường là câu chủ đề hoặc câu chuyển ý, ví dụ I2.1 và I2.3 của Text Refinement hay I4.5 của Streaming ITN. Nếu bài của bạn toàn câu dài, thử viết ngắn lại hai loại câu này trước.
