# Phân tích thực nghiệm

Đề tài thuộc loại này khi thứ chính bạn tìm ra là một **hiểu biết**: điều gì xảy ra, khi nào, vì sao. Bài không nhất thiết đề xuất phương pháp nào. Một kết quả âm được kiểm tra cẩn thận (*cách ai cũng tin là tốt hóa ra không giúp gì ở đây*) cũng thuộc loại này.

## Người đọc sẽ hỏi gì { #cau-hoi }

1. Trước đây mọi người **tin** điều gì?
2. Bạn thấy điều gì **khác**?
3. Có thể do nguyên nhân khác không?
4. Vậy từ nay nên **làm gì khác đi**?

Thiếu câu 4, bài dễ bị xem là một tập bảng số. Thiếu câu 3, người đọc khó tin phát hiện của bạn.

## Bài thật viết thế nào { #bai-that }

**[Lost in the Middle](https://arxiv.org/abs/2307.03172)** (model ngôn ngữ dùng văn bản dài ra sao). Abstract đi theo thứ tự: model bây giờ nhận được đầu vào rất dài → nhưng chưa biết nhiều về việc chúng *dùng* đầu vào đó tốt tới đâu → bài kiểm tra trên hai loại việc → phát hiện: kết quả tốt nhất khi thông tin cần tìm nằm ở đầu hoặc cuối, kém đi rõ khi nằm ở giữa → ý nghĩa cho cách đánh giá các model sau này. Tên bài nói luôn phát hiện.

**[Rethinking the Role of Demonstrations](https://arxiv.org/abs/2202.12837)** (vì sao đưa vài ví dụ vào câu hỏi thì model làm tốt hơn). Người ta thường nghĩ nhãn đúng trong ví dụ là quan trọng. Bài thay nhãn đúng bằng nhãn ngẫu nhiên và thấy kết quả giảm rất ít, trên 12 model. Rồi bài đi tiếp một bước: vậy *cái gì* mới quan trọng? Phát hiện kèm câu trả lời thay thế thì mạnh hơn nhiều so với chỉ nói *điều cũ không đúng*.

**[Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/abs/2304.15004)** Bài đưa ra một **cách giải thích khác** cho một hiện tượng nhiều người đã thấy: có thể năng lực trông như xuất hiện đột ngột vì cách chọn thước đo. Bài không dừng ở lời giải thích: từ đó rút ra các dự đoán, rồi kiểm tra bằng ba cách khác nhau. Bác một niềm tin phổ biến thì cần nhiều bằng chứng hơn bình thường.

## Khung abstract { #khung }

| Câu | Khung |
|--:|---|
| 1 | *[Practice / belief] is common in [area].* |
| 2 | *It is unclear whether / when / why [question].* |
| 3 | *We study this question by [changing one thing] on [data, models].* |
| 4 | *We find that [main finding, with numbers].* |
| 5 | *This holds for [condition] but not for [condition].* |
| 6 | *A simpler explanation, [other cause], does not account for this, because ...* |
| 7 | *These results suggest that [what to do differently].* |

## Ví dụ điền từ dữ liệu thật { #vi-du }

Đây vẫn là dữ liệu của [TitleFirst](../quy-trinh/de-tai-mau.md), nhưng kể như một phát hiện. Không có phương pháp mới nào cả.

> **When Does an Abstract Help? Titles Often Suffice for Sorting Papers**
>
> <b class="so">1</b> Classifiers that sort papers into research fields are usually compared by their average accuracy. <b class="so">2</b> Such averages show that adding the abstract to the title helps, but not which papers it helps. <b class="so">3</b> We study this question on 6,000 arXiv papers from six computer science fields, using the same simple classifier with and without abstracts. <b class="so">4</b> On average, abstracts raise accuracy from 68.1% to 80.3%, but the gain is concentrated in one half of the papers: 22.5 points where the title classifier is unsure, against 1.4 points where it is confident. <b class="so">5</b> Short titles are unsure more often: 72% of titles with at most seven words, against 44% of those with thirteen words or more. <b class="so">6</b> These results suggest that studies of paper classification should report results separately for clear and ambiguous titles. <b class="so">7</b> We tested one classifier on one area of science, so the exact numbers may differ elsewhere.

So với [abstract của TitleFirst](../quy-trinh/ban-hoan-chinh.md#abstract):

| | TitleFirst (phương pháp) | Bản này (phát hiện) |
|---|---|---|
| Khoảng trống | các cách cũ chọn một lần cho cả tập | số trung bình che mất chi tiết |
| Câu quan trọng nhất | đọc abstract khi chưa chắc: 79.6% | mức tăng dồn vào một nửa số paper |
| Bảng chính | [Bảng 1](../quy-trinh/de-tai-mau.md#ket-qua): so các cách làm | Bảng 2: mức tăng theo từng nhóm |
| Lời khuyên | hãy dùng TitleFirst | hãy báo cáo riêng cho tên rõ và tên mơ hồ |

Cùng một bộ kết quả, đổi câu thông điệp thì đổi cả khoảng trống, con số được chọn và câu kết. Vì vậy [bước 1](../quy-trinh/thong-diep.md) phải đi trước mọi thứ.

??? question "Nên chọn kể kiểu nào?"
    Hỏi: *điều gì vẫn đúng khi người ta thay model của mình bằng model tốt hơn?* Phương pháp cụ thể có thể bị thay thế nhanh. Phát hiện về **bản chất dữ liệu** thường sống lâu hơn. Nếu phương pháp của bạn đơn giản còn phát hiện thì bất ngờ, hãy kể theo phát hiện.

## Dàn ý introduction { #dan-y }

| Đoạn | Câu chủ đề mẫu |
|--:|---|
| 1 | *[Practice] is widely used, and it is generally believed that ...* |
| 2 | *However, the evidence for this belief is [indirect / averaged / from one setting].* |
| 3 | *We ask [question], and answer it by changing only [one factor].* |
| 4 | *We find that ... (hai ba phát hiện, mỗi phát hiện một câu in đậm)* |
| 5 | *These findings change how one should [evaluate / choose / use] ...* |

Đoạn 3 của loại này rất quan trọng: người đọc phải thấy thí nghiệm **thật sự** trả lời câu hỏi. Chỉ thay đổi một thứ, giữ nguyên mọi thứ còn lại.

## Bằng chứng tối thiểu { #bang-chung }

- [ ] Nhiều hơn một điều kiện: vài model, vài bộ dữ liệu, hoặc vài cách chia.
- [ ] Mỗi lần chỉ đổi một yếu tố.
- [ ] Kiểm tra ít nhất một cách giải thích khác.
- [ ] Mức dao động, để biết chênh lệch là thật.
- [ ] Vài ví dụ cụ thể, không chỉ có số trung bình.

Bản ví dụ ở trên còn thiếu dòng đầu tiên: mới có một model. Muốn nộp thật thì cần thử thêm vài model nữa, và câu 7 đã nói thẳng điều này.

## Chỗ dễ bị hỏi lại { #hoi-lai }

| Câu viết | Người đọc hỏi | Viết rõ hơn |
|---|---|---|
| *X causes Y* | hay chỉ cùng xảy ra? | *Y is higher when X*, hoặc thêm thí nghiệm thay đổi X |
| *Previous belief is wrong* | sai ở mọi nơi à? | *does not hold when ...* |
| *We provide insights* | hiểu biết gì? | viết luôn hiểu biết đó |
| *surprisingly* | ai ngạc nhiên? | nói điều mọi người vẫn nghĩ, rồi nói kết quả |

## Tới lượt bạn { #toi-luot }

1. Viết hai câu: *trước đây mọi người nghĩ ...* và *thật ra ...*
2. Nghĩ ra một cách giải thích khác cho kết quả của bạn. Bạn có số liệu để loại nó không?
3. Viết câu lời khuyên: *vì vậy, từ nay nên ...*
4. Điền bảy câu trong khung.

**Đạt khi:** người đọc nhớ được một điều họ **chưa biết** trước khi đọc bài.

Quay lại [bảng chọn loại bài](index.md), hoặc viết tiếp theo [các bước chung](../quy-trinh/abstract.md).
