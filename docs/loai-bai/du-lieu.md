# Bộ dữ liệu và benchmark

Đề tài thuộc loại này khi thứ chính bạn để lại cho người khác là **dữ liệu**, hoặc một **cách đo** (*benchmark*: bộ đề chung để so các phương pháp). Có thể kèm một phương pháp, nhưng bỏ phương pháp đi thì bài vẫn đứng được.

## Người đọc sẽ hỏi gì { #cau-hoi }

1. Vì sao dữ liệu đã có **không dùng được**?
2. Dữ liệu này lấy ở đâu, ai gán nhãn, nhãn có **đáng tin** không?
3. Nó cho thấy điều gì mà trước đây **không thấy được**?
4. Có được phép dùng không, có thông tin riêng tư không?

Người mới thường chỉ viết về kích thước: *bộ dữ liệu có 10 nghìn mẫu*. Kích thước chỉ trả lời một phần nhỏ. Câu 1 và câu 3 mới làm người ta muốn dùng dữ liệu của bạn.

## Bài thật viết thế nào { #bai-that }

**[SQuAD](https://arxiv.org/abs/1606.05250)** (đọc hiểu, trả lời câu hỏi). Abstract kể theo thứ tự: nó là gì và lớn bao nhiêu (hơn 100 nghìn câu hỏi), ai đặt câu hỏi, câu trả lời có dạng gì, bài phân tích dữ liệu ra sao, rồi tới ba con số: cách đơn giản đạt 20%, model tốt của nhóm tác giả đạt 51.0%, con người đạt 86.8%.

Ba con số ấy là phần nên học. Mức thấp cho thấy bài không dễ tới mức đoán bừa cũng được. Mức của con người cho thấy bài **làm được**. Khoảng cách giữa 51.0 và 86.8 là chỗ mời người khác tới làm tiếp.

**[SWE-bench](https://arxiv.org/abs/2310.06770)** (sửa lỗi phần mềm thật). Bài mở bằng một nhận xét về việc đánh giá: model phát triển nhanh hơn khả năng đo chúng. Tiếp theo là nguồn của dữ liệu: 2294 vấn đề lấy từ các dự án có thật, 12 kho mã nguồn Python. Rồi yêu cầu cụ thể, và kết quả: model tốt nhất lúc đó chỉ giải được 1.96%.

**[MMLU](https://arxiv.org/abs/2009.03300)** (57 môn, từ toán cơ bản tới luật). Bài dùng kết quả để nói lên một điều về model: không chỉ điểm thấp, mà điểm **lệch** giữa các môn. Một benchmark tốt cho biết model yếu *ở đâu*.

## Khung abstract { #khung }

| Câu | Khung |
|--:|---|
| 1 | *[Goal] requires data that [property].* |
| 2 | *Existing datasets are [limit 1] or [limit 2], so [consequence].* |
| 3 | *We present [NAME], a dataset of [size] [items] from [source], labelled with [labels].* |
| 4 | *Two annotators agree on [x]% of [labels]. / We check the labels by ...* |
| 5 | *The best current model reaches [a], against [b] for people.* |
| 6 | *Most errors come from [type], which existing datasets do not contain.* |
| 7 | *We release ...* |

**Ví dụ điền: MeetVi** (ví dụ giả định, số liệu chỉ để minh họa)

> <b class="so">1</b> Tools that note decisions during meetings must be tuned and tested on meetings where every decision is marked. <b class="so">2</b> Existing meeting datasets are either in English or without decision labels, so such tools cannot be tuned or compared for Vietnamese. <b class="so">3</b> We present MeetVi, a dataset of 500 recorded Vietnamese meetings in which 4,700 decisions are marked, each with the sentence that proposes it and the one that confirms it. <b class="so">4</b> Two annotators working separately agree on 86% of the decisions. <b class="so">5</b> Training on MeetVi raises the share of decisions found by an existing tool from 70% to 78%, while people find 93%. <b class="so">6</b> Most of the remaining errors are decisions expressed indirectly, such as agreeing by moving on to the next topic. <b class="so">7</b> We release the recordings, transcripts, and labels, with the consent of all participants.

Bốn điều nên học từ ví dụ này:

- Câu 2 nói **hậu quả**: thiếu dữ liệu thì không chỉnh được, cũng không so được.
- Câu 4 nói về độ tin cậy của nhãn. Đây là câu hay bị quên nhất.
- Câu 6 cho biết bài học rút ra từ dữ liệu, không chỉ điểm số.
- Câu 7 nói tới sự đồng ý của người tham gia, vì dữ liệu là lời nói của người thật.

## Dàn ý introduction { #dan-y }

| Đoạn | Câu chủ đề mẫu |
|--:|---|
| 1 | *[Task] matters because ..., and progress on it needs [kind of data].* |
| 2 | *Existing datasets were built for other purposes.* (bảng so sánh rất hợp ở đây) |
| 3 | *We build [NAME] from [source] in three steps.* |
| 4 | *Current models do well on [part] but fail on [part].* |
| 5 | *[NAME] makes it possible to [study / compare / train] ...* |

Nên có một bảng so sánh với các bộ dữ liệu gần nhất: ngôn ngữ, kích thước, loại nhãn, nguồn. Cột nào chỉ bộ của bạn có dấu tích, cột đó là lý do bộ này tồn tại.

## Bằng chứng tối thiểu { #bang-chung }

- [ ] Quy trình thu thập và gán nhãn, đủ để người khác làm lại.
- [ ] Mức đồng thuận giữa những người gán nhãn: cho hai người gán riêng cùng một phần dữ liệu, rồi xem họ trùng nhau bao nhiêu phần trăm.
- [ ] Ít nhất hai model làm mốc: một rất đơn giản, một thuộc loại tốt hiện nay.
- [ ] Mức của con người, nếu đo được.
- [ ] Phân tích lỗi: model sai ở loại nào.
- [ ] Kiểm tra trùng lặp giữa phần huấn luyện và phần kiểm tra.
- [ ] Giấy phép của nguồn, sự đồng ý, cách xử lý thông tin riêng tư.

## Chỗ dễ bị hỏi lại { #hoi-lai }

| Câu viết | Người đọc hỏi | Viết rõ hơn |
|---|---|---|
| *the first Vietnamese ... dataset* | bạn đã tìm kỹ chưa? | *To the best of our knowledge, the first ... with decision labels* |
| *large-scale* | lớn so với cái gì? | đưa con số và so với bộ gần nhất |
| *high-quality* | biết bằng cách nào? | mức đồng thuận, cách kiểm tra |
| *challenging* | khó vì đâu? | model đạt a, người đạt b, sai nhiều nhất ở c |

??? question "Bộ dữ liệu của mình nhỏ thì sao?"
    Nhỏ vẫn có ích khi mục đích là **kiểm tra**, không phải huấn luyện. Khi đó hãy nhấn vào chất lượng nhãn, độ đa dạng, và điều nó cho thấy. Đừng gọi nó là *large-scale*.

## Tới lượt bạn { #toi-luot }

1. Kẻ bảng so sánh với ba bộ dữ liệu gần nhất. Tìm cột chỉ bộ của bạn có.
2. Viết câu: *nhờ có bộ này, lần đầu tiên thấy được rằng ...*
3. Điền bảy câu trong khung.

**Đạt khi:** người đọc biết vì sao không dùng luôn bộ dữ liệu đã có.

Quay lại [bảng chọn loại bài](index.md), hoặc viết tiếp theo [các bước chung](../quy-trinh/abstract.md).
