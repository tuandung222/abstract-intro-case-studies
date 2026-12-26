# So sánh bốn abstract

Trang này trả lời một câu hỏi thực tế: khi ngồi viết abstract, bạn nên đặt gì trước, dành bao nhiêu chỗ cho mỗi phần, và viết câu kết quả ra sao. Câu trả lời lấy từ cách bốn paper đã làm.

Bảng dưới cho biết mỗi abstract và introduction dài bao nhiêu. Để ý cột *Câu dài nhất*: abstract của Streaming ITN không có câu nào quá 22 từ, ba bài kia đều có câu trên 45 từ.

--8<-- "so-do.md"

<small>Số từ của introduction tính cả danh sách đóng góp. Trích dẫn không tính là từ.</small>

## Mỗi câu làm việc gì { #vai-tro }

| Nhiệm vụ | Streaming ITN | Text Refinement | ViP-VL | EDWARD-NMT |
|---|:-:|:-:|:-:|:-:|
| Bài toán hoặc hướng nghiên cứu | A1 | A1 | | A1 |
| Cách đã có và hạn chế | A2, A3 | A2, A3, A4 | nửa đầu A2 | A2 |
| Đề xuất | A4 | nửa đầu A5 | A1 | A3 |
| Các phần của phương pháp | A5 | nửa sau A5 | nửa sau A2 | A4 |
| Kết quả | A6 | A6, A7 | A3 | A5, A6, A7 |
| Công bố mã, model | | A8 | A4 | |

**Cách đọc bảng.** Nhìn dọc từng cột, bạn thấy thứ tự của một abstract. Ba bài đi theo cùng một đường: **bài toán → hạn chế → đề xuất → phương pháp → kết quả**. Riêng ViP-VL đưa đề xuất lên câu đầu.

**Rút ra khi viết.** Hãy viết nháp mỗi hàng một câu, theo đúng thứ tự này. Bạn sẽ có một abstract khoảng sáu câu, đủ ý. Sau đó mới chỉnh câu chữ. Cách này dễ hơn nhiều so với việc cố viết hay ngay từ câu đầu.

## Dành bao nhiêu chỗ cho mỗi phần { #phan-bo }

| | Streaming ITN | Text Refinement | ViP-VL | EDWARD-NMT |
|---|--:|--:|--:|--:|
| Hạn chế của cách đã có | 36% | 26% | 9% | 17% |
| Đề xuất và phương pháp | 33% | 26% | 44% | 46% |
| Kết quả | 15% | 29% | 27% | 27% |

<small>Tính theo số từ. Phần còn lại là câu giới thiệu bài toán và câu công bố mã nguồn.</small>

Không có tỉ lệ nào đúng cho mọi bài. Tỉ lệ thay đổi theo việc người đọc **đã biết gì**:

- **Streaming ITN dành 36% cho hạn chế.** Ít người biết ITN, và bài phải giải thích cả hai nhóm phương pháp thì đề xuất mới có nghĩa.
- **EDWARD-NMT chỉ dành 17% cho hạn chế.** Người đọc của hội nghị này đã quen với MoE. Một câu hai ý là đủ. Phần dư dành cho phương pháp có ba thành phần.
- **ViP-VL dành 9% cho hạn chế.** Đây là bài công bố model, người đọc quan tâm tới model hơn là vấn đề.

**Rút ra khi viết.** Tự hỏi: *người đọc của mình đã thấy vấn đề này chưa?* Nếu chưa, thêm chỗ cho hạn chế. Nếu rồi, nói ngắn và dành chỗ cho phương pháp và kết quả.

## Hai cách mở đầu { #mo-dau }

=== "Mở bằng bài toán"

    Streaming ITN, Text Refinement, EDWARD-NMT.

    Hợp với bài đề xuất **phương pháp**. Người đọc cần thấy vấn đề trước thì mới thấy phương pháp có ích.

    > <b class="so">1</b> [Task] turns [input] into [output].
    >
    > <b class="so">2</b> Existing methods [do X], limiting [Y].
    >
    > <b class="so">3</b> We propose...

=== "Mở bằng sản phẩm"

    ViP-VL.

    Hợp với bài công bố **model, dữ liệu, công cụ**. Người đọc muốn biết ngay đây là gì, quy mô bao nhiêu, lấy ở đâu.

    > <b class="so">1</b> We present [NAME], a [type of thing] for [scope].
    >
    > <b class="so">2</b> [NAME] [main technical idea].
    >
    > <b class="so">3</b> Trained on [amount], it [result].
    >
    > <b class="so">4</b> We release [things] at [link].

Nếu chưa biết bài mình thuộc loại nào, hãy hỏi: *người ta sẽ dùng lại ý tưởng của mình, hay dùng lại thứ mình làm ra?* Ý tưởng thì mở bằng bài toán. Sản phẩm thì mở bằng sản phẩm.

## Câu ngay trước phần đề xuất { #truoc-de-xuat }

Chỗ chuyển từ *người khác đã làm gì* sang *bài này làm gì* là chỗ quan trọng nhất của abstract. Xem ba bài làm thế nào:

| Paper | Câu trước đó dừng ở | Câu đề xuất mở bằng |
|---|---|---|
| Streaming ITN | nguyên nhân: *global attention* | *In this paper, we propose* |
| Text Refinement | hậu quả: *hallucinations* | *In this work, we present* |
| EDWARD-NMT | nguyên nhân: *rigid top-k routing* | *We introduce* |

Câu trước luôn dừng ở một **nguyên nhân hoặc hậu quả cụ thể**. Câu đề xuất vì vậy trả lời đúng chỗ hỏng vừa nêu. Nếu câu trước dừng ở một nhận xét chung như *further research is needed*, không ai biết đề xuất đang sửa điều gì.

## Viết câu kết quả { #ket-qua }

| Paper | So với mức tham chiếu trên | So với đối thủ trực tiếp | Có số |
|---|---|---|:-:|
| Streaming ITN | *comparable to* bản không streaming | *outperforming* hybrid | không |
| Text Refinement | *narrows the gap to* bản offline | *dominating* các phương pháp cùng loại | có: 1.58×, 12.1% |
| ViP-VL | không nêu | *new state-of-the-art* | chỉ có quy mô dữ liệu |
| EDWARD-NMT | không nêu | *outperform* model cùng cỡ | không |

**Nên học:** hai bài đầu so với **hai** mức. *Comparable to* và *narrows the gap* thừa nhận phương pháp chưa vượt mức trên. Nhờ thừa nhận như vậy, phần *outperforming* đáng tin hơn.

**Nên làm khác:** ba trong bốn bài không có con số kết quả nào trong abstract, dù thân bài có số tốt. Xem [cách thêm số](diem-can-tranh.md#thieu-so).

## Độ dài câu { #do-dai }

Mỗi cột là một câu, con số là số từ.

=== "Streaming ITN"

    --8<-- "nhip-itn-abstract.html"

    Đều nhau, 18-22 từ. Dễ theo dõi nhất trong bốn bài.

=== "Text Refinement"

    --8<-- "nhip-refine-abstract.html"

    Câu 10 từ ở A3 nằm đúng chỗ chuyển ý. A5 dài 54 từ nhưng có đánh số.

=== "ViP-VL"

    --8<-- "nhip-vip-abstract.html"

    A2 dài 46 từ, không đánh số, có năm tên riêng. Khó đọc hơn A5 của Text Refinement dù ngắn hơn.

=== "EDWARD-NMT"

    --8<-- "nhip-edward-abstract.html"

    Dài dần tới A4, sau đó ngắn lại ở phần kết quả.

**Rút ra khi viết.** Người mới nên giữ câu khoảng 15-25 từ. Khi buộc phải viết dài, làm hai việc: đánh số các phần, và cho mỗi phần một cụm *để làm gì*.
