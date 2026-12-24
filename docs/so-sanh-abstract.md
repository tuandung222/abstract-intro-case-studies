# So sánh bốn abstract

--8<-- "so-do.md"

<small>Số từ của introduction tính cả danh sách đóng góp. Trích dẫn không tính là từ.</small>

## Vai trò của từng câu

| Vai trò | Streaming ITN | Text Refinement | ViP-VL | EDWARD-NMT |
|---|:-:|:-:|:-:|:-:|
| Bài toán | A1 | A1 | | A1 |
| Cách đã có và hạn chế | A2, A3 | A2, A3, A4 | nửa đầu A2 | A2 |
| Đề xuất | A4 | nửa đầu A5 | A1 | A3 |
| Các phần của phương pháp | A5 | nửa sau A5 | nửa sau A2 | A4 |
| Kết quả | A6 | A6, A7 | A3 | A5, A6, A7 |
| Công bố mã, model | | A8 | A4 | |

Ba bài đi theo cùng một thứ tự: **bài toán, hạn chế, đề xuất, kết quả**. ViP-VL đưa đề xuất lên đầu.

## Phân bổ số từ

| | Streaming ITN | Text Refinement | ViP-VL | EDWARD-NMT |
|---|--:|--:|--:|--:|
| Hạn chế của cách đã có | 36% | 26% | 9% | 17% |
| Đề xuất và phương pháp | 33% | 26% | 44% | 46% |
| Kết quả | 15% | 29% | 27% | 27% |

<small>Phần còn lại là câu giới thiệu bài toán và câu công bố mã nguồn.</small>

- **Streaming ITN** dành nhiều chỗ nhất cho hạn chế. Bài này phải giải thích cả hai nhóm phương pháp trước khi đề xuất.
- **EDWARD-NMT** và **ViP-VL** dành nhiều chỗ nhất cho phương pháp, vì có nhiều thành phần cần kể.
- **Text Refinement** chia gần đều ba phần.

Không có tỉ lệ nào đúng cho mọi bài. Nếu người đọc chưa thấy vấn đề, hãy dành thêm từ cho hạn chế. Nếu vấn đề đã quen thuộc, hãy dành cho phương pháp và kết quả.

## Hai cách mở đầu

=== "Mở bằng bài toán"

    Streaming ITN, Text Refinement, EDWARD-NMT.

    Hợp với bài đề xuất **phương pháp**. Người đọc cần biết vấn đề trước thì mới thấy phương pháp có ích.

    > <b class="so">1</b> [Task] turns [input] into [output].
    >
    > <b class="so">2</b> Existing methods [do X], limiting [Y].
    >
    > <b class="so">3</b> We propose...

=== "Mở bằng sản phẩm"

    ViP-VL.

    Hợp với bài công bố **model, dữ liệu, công cụ**. Người đọc muốn biết thứ này là gì, quy mô bao nhiêu, lấy ở đâu.

    > <b class="so">1</b> We present [NAME], a [type of thing] for [scope].
    >
    > <b class="so">2</b> [NAME] [main technical idea].
    >
    > <b class="so">3</b> Trained on [amount], it [result].
    >
    > <b class="so">4</b> We release [things] at [link].

## Cách chuyển sang phần đề xuất

| Paper | Câu trước đó kết thúc bằng | Câu đề xuất mở bằng |
|---|---|---|
| Streaming ITN | nguyên nhân: *global attention* | *In this paper, we propose* |
| Text Refinement | hậu quả: *hallucinations* | *In this work, we present* |
| EDWARD-NMT | nguyên nhân: *rigid top-k routing* | *We introduce* |

Câu ngay trước phần đề xuất luôn dừng ở **nguyên nhân hoặc hậu quả cụ thể**. Người đọc vừa biết chỗ hỏng thì gặp lời giải.

## Cách viết câu kết quả

| Paper | So với mốc trên | So với mốc dưới | Có số |
|---|---|---|:-:|
| Streaming ITN | *comparable to* bản không streaming | *outperforming* hybrid | không |
| Text Refinement | *narrows the gap to* bản offline | *dominating* các baseline cùng loại | có: 1.58×, 12.1% |
| ViP-VL | không nêu | *new state-of-the-art* | chỉ có quy mô dữ liệu |
| EDWARD-NMT | không nêu | *outperform* model cùng cỡ | không |

Hai bài đầu dùng từ có mức độ rõ ràng hơn. *Comparable to* và *narrows the gap* cho biết phương pháp chưa vượt mốc trên. Nói rõ giới hạn như vậy làm phần *outperforming* đáng tin hơn.

Điểm yếu chung là thiếu số. Cả bốn bài đều có số tốt trong thân bài. Xem [cách thêm số](diem-can-tranh.md#thieu-so).

## Độ dài câu

=== "Streaming ITN"

    --8<-- "nhip-itn-abstract.html"

    Đều nhau, 18-22 từ. Dễ theo dõi nhất.

=== "Text Refinement"

    --8<-- "nhip-refine-abstract.html"

    Câu 10 từ ở A3 đánh dấu chỗ chuyển ý. A5 dài 54 từ, có đánh số.

=== "ViP-VL"

    --8<-- "nhip-vip-abstract.html"

    A2 dài 46 từ và không đánh số, nên khó đọc hơn A5 của Text Refinement dù ngắn hơn.

=== "EDWARD-NMT"

    --8<-- "nhip-edward-abstract.html"

    Dài dần tới A4, sau đó ngắn lại ở phần kết quả.

Qua bốn bài có thể thấy: câu dài vẫn dùng được khi có đánh số và mỗi phần có tác dụng đi kèm.
