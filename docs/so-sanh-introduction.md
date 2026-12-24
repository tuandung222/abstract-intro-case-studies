# So sánh bốn introduction

## Sơ đồ vai trò của từng câu { #so-do }

--8<-- "ban-do-cau.html"

<small><span class="key key-B"></span> **B** bài toán &nbsp; <span class="key key-C"></span> **C** cách đã có &nbsp; <span class="key key-H"></span> **H** hạn chế, khoảng trống &nbsp; <span class="key key-G"></span> **G** lời giải &nbsp; <span class="key key-K"></span> **K** kết quả &nbsp; <span class="key key-D"></span> **D** danh sách đóng góp. Mỗi ô là một câu, ô càng rộng câu càng dài, khoảng hở lớn là chỗ sang đoạn mới. Rê chuột vào ô để xem câu nào.</small>

--8<-- "ti-le-vai-tro.md"

<small>Tính theo số từ. Vai trò của từng câu do repo này gán khi đọc. Một câu có thể làm hai việc, khi đó lấy việc của mệnh đề chính.</small>

**Cả bốn bài đi theo cùng một thứ tự:** bài toán, cách đã có và hạn chế, lời giải, kết quả hoặc đóng góp. Không bài nào nói về lời giải trước khi nói xong hạn chế.

**Hạn chế chiếm từ 21% đến 40% số từ.** Đây là phần được đầu tư nhiều. Ở ViP-VL nó là phần lớn nhất.

**Phần "cách đã có" phụ thuộc vào cấu trúc bài.** Hai bài Interspeech không có mục Related Work, nên phần này chiếm 33% và 28% introduction. Hai bài còn lại có mục riêng, nên chỉ cần 4% và 7%.

**Kết quả chiếm ít,** trừ EDWARD-NMT với 16%. Ở Text Refinement, kết quả chỉ có trong danh sách đóng góp.

## Câu mở đầu

| Paper | Câu đầu nói về | Kiểu |
|---|---|---|
| Streaming ITN | ITN đổi chữ dạng nói thành chữ viết | định nghĩa bài toán |
| Text Refinement | các ứng dụng sinh ra chữ theo thời gian thực | nơi vấn đề xảy ra |
| ViP-VL | SSL giúp xử lý tiếng nói tiến bộ | bối cảnh kỹ thuật |
| EDWARD-NMT | dữ liệu dịch máy trộn nhiều loại | khó khăn cốt lõi |

Kiểu thứ nhất hợp khi bài toán ít người biết. Kiểu thứ hai hợp khi vấn đề có nhiều ứng dụng. Kiểu thứ tư đi nhanh nhất. Kiểu thứ ba dễ viết nhất nhưng cũng dễ chung chung nhất.

## Cách nối các đoạn { #noi-doan }

Điểm này ít được để ý nhưng góp phần lớn vào cảm giác liền mạch. Câu cuối đoạn trước nêu một vấn đề, câu đầu đoạn sau nhặt nó lên:

| Paper | Cuối đoạn trước | Đầu đoạn sau |
|---|---|---|
| Streaming ITN, đoạn 3 sang 4 | seq2seq không streaming được (I3.7) | *To adapt...* cách làm cho seq2seq streaming (I4.1) |
| Text Refinement, đoạn 2 sang 3 | dựa vào luật thì bị giới hạn (I2.4) | *A natural alternative...* một hướng không cần luật (I3.1) |
| ViP-VL, đoạn 2 sang 3 | một trở ngại khi dùng BEST-RQ (I2.8) | *Another major barrier...* trở ngại tiếp theo (I3.1) |
| EDWARD-NMT, đoạn 2 sang 3 | chưa có cách điều chỉnh cả hai (I2.6) | *To address these gaps...* (I3.1) |

**Cách kiểm tra bài của bạn:** chép riêng câu đầu và câu cuối của từng đoạn ra một tờ giấy. Nếu đọc các câu đó liền nhau mà vẫn hiểu lập luận, các đoạn đã nối tốt.

## Chỗ đặt câu nêu khoảng trống

| Paper | Vị trí | Hình thức |
|---|---|---|
| Streaming ITN | cuối đoạn 3, thêm một khoảng trống khác ở cuối đoạn 4 | hai câu đối xứng, rồi *Consequently,* |
| Text Refinement | cuối đoạn 2 và giữa đoạn 3 | mỗi nhóm phương pháp một khoảng trống |
| ViP-VL | cuối đoạn 4 | *This leaves a critical gap:* |
| EDWARD-NMT | cuối đoạn 2 | *Consequently,* |

Vị trí thường gặp là cuối đoạn. Sau câu đó, đoạn mới bắt đầu bằng lời giải hoặc bước tiếp theo của lập luận.

Từ *Consequently* có mặt trong introduction của cả bốn bài, mỗi bài đúng một lần. Lần nào nó cũng đứng ở chỗ rút ra hệ quả từ những điều vừa nêu.

## Danh sách đóng góp

| Paper | Hình thức | Mở đầu mỗi gạch |
|---|---|---|
| Streaming ITN | 3 gạch, 116 từ | cụm danh từ, rồi dấu hai chấm |
| Text Refinement | 3 gạch, 173 từ | tên phương pháp in đậm, rồi *We introduce / We propose / We evaluate* |
| ViP-VL | không có gạch, một đoạn 115 từ | phát hiện, phương pháp, kết quả |
| EDWARD-NMT | 3 gạch, 71 từ | *We propose / We formulate / We demonstrate* |

- **EDWARD-NMT** gọn nhất: mỗi gạch một câu, mỗi động từ một loại đóng góp.
- **Text Refinement** giải thích đủ nhất: mỗi gạch có tên, cách làm, tác dụng.
- **ViP-VL** cho thấy không bắt buộc phải dùng gạch đầu dòng. Một đoạn đi từ phát hiện tới phương pháp vẫn rõ.

Cả ba bài có gạch đầu dòng đều dành hai gạch đầu cho phương pháp và gạch cuối cho thực nghiệm.

## Độ dài câu

=== "Streaming ITN"

    --8<-- "nhip-itn-intro.html"

=== "Text Refinement"

    --8<-- "nhip-refine-intro.html"

=== "ViP-VL"

    --8<-- "nhip-vip-intro.html"

=== "EDWARD-NMT"

    --8<-- "nhip-edward-intro.html"

Phần lớn các câu dài từ 13 đến 34 từ. Câu ngắn thường là câu chủ đề hoặc câu chuyển ý, ví dụ I2.1 và I2.3 của Text Refinement hay I4.5 của Streaming ITN.
