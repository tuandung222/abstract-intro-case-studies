# Làm cho rẻ hơn, nhanh hơn

Đề tài thuộc loại này khi cách cũ **đã làm được việc**, và bài của bạn làm được gần như vậy với ít công hơn: ít thời gian, ít bộ nhớ, ít dữ liệu có nhãn, ít tiền, hoặc ít chữ như [TitleFirst](../quy-trinh/de-tai-mau.md).

## Người đọc sẽ hỏi gì { #cau-hoi }

1. Đang tốn **bao nhiêu**, và ai chịu?
2. Phần tốn đó có **thừa** thật không?
3. Bớt được bao nhiêu, và **mất** gì?
4. Đo bằng gì: phép tính lý thuyết hay thời gian thật?

Câu 2 quyết định bài hay hay dở. Tốn mà cần thiết thì không bớt được. Bài phải chỉ ra vì sao một phần công sức là thừa.

## Bài thật viết thế nào { #bai-that }

**[LoRA](https://arxiv.org/abs/2106.09685)** (tinh chỉnh model ngôn ngữ lớn với ít tham số). Abstract đi như sau, kể lại bằng tiếng Việt:

| Bước | Nội dung |
|---|---|
| bối cảnh | model lớn thường được tinh chỉnh lại toàn bộ tham số cho từng việc |
| chỗ tốn | model càng lớn, việc này càng khó làm; bài nêu một model cụ thể có 175 tỉ tham số |
| cách làm | giữ nguyên tham số cũ, chỉ học thêm các ma trận nhỏ |
| cái lợi | số tham số phải học giảm 10 nghìn lần, bộ nhớ GPU giảm 3 lần |
| cái mất | chất lượng ngang hoặc hơn, và không làm chậm lúc chạy |

Để ý bước cuối: bài trả lời luôn hai câu nghi ngờ hay gặp nhất, *có kém đi không* và *có chậm đi ở chỗ khác không*.

**[Speculative decoding](https://arxiv.org/abs/2211.17192)** (sinh văn bản nhanh hơn). Câu đầu nói thẳng chỗ chậm: sinh K token phải chạy model K lần nối tiếp. Rồi bài nêu **hai nhận xét** làm chỗ dựa cho phương pháp, một trong đó là: bài toán khó thường có những bước con dễ, model nhỏ cũng đoán được. Kết quả là nhanh hơn 2 tới 3 lần với đầu ra giống hệt.

**[FlashAttention](https://arxiv.org/abs/2205.14135)** là ví dụ hay về việc chọn **thước đo**. Bài chỉ ra rằng nhiều cách tính gần đúng giảm được số phép tính nhưng chạy thật lại không nhanh hơn, vì bỏ qua việc đọc và ghi bộ nhớ. Khoảng trống ở đây là *người ta đang tối ưu nhầm thứ*.

## Khung abstract { #khung }

| Câu | Khung |
|--:|---|
| 1 | *[Task] requires [costly step], which costs [amount].* |
| 2 | *Existing methods reduce this cost by [way], but [what is lost].* |
| 3 | *We observe that much of this cost is unnecessary: [evidence].* |
| 4 | *We propose [NAME], which [does the costly step only when / replaces it with] ...* |
| 5 | *On [data], [NAME] reduces [cost] from [a] to [b], with [quality] of [x] against [y].* |
| 6 | *The remaining loss comes mostly from [case].* |

**Ví dụ điền: GradeOnce** (ví dụ giả định, cùng số liệu với [đề tài A ở trang Bài tập](../bai-tap.md#gradeonce))

> <b class="so">1</b> Explaining what is wrong with a student program usually takes one language model query per submission, so a course that receives 1,000 submissions a week pays for 1,000 queries a week. <b class="so">2</b> Test-based graders avoid this cost, but they report only which test failed, not why. <b class="so">3</b> We observe that most wrong submissions to an assignment repeat a few mistakes, so most of these queries ask the same question again. <b class="so">4</b> We propose GradeOnce, which groups submissions that fail in the same way and asks a language model to explain each group once. <b class="so">5</b> On 3,000 submissions to 40 assignments, GradeOnce needs 240 queries instead of 3,000, and 88% of its explanations agree with those of teaching assistants, against 90% when every submission is explained separately. <b class="so">6</b> The remaining gap comes mostly from rare mistakes that are placed in the wrong group.

Bốn điều nên học từ ví dụ này:

- Câu 1 tính sẵn con số cho **một khóa học**, đơn vị mà giáo viên hình dung được.
- Câu 3 vừa là quan sát vừa giải thích vì sao phần tốn là thừa.
- Câu 5 đặt cái được và cái mất cạnh nhau. Không viết *without loss of quality*, vì 88% kém 90%.
- Câu 6 nói mất ở đâu. Người dùng biết phải để ý lỗi hiếm.

## Dàn ý introduction { #dan-y }

| Đoạn | Câu chủ đề mẫu |
|--:|---|
| 1 | *[Task] is useful, but its cost grows with [quantity].* |
| 2 | *Current ways to reduce this cost give up [something].* |
| 3 | *Most of this cost is spent on [repeated / easy / unused] work.* |
| 4 | *[NAME] removes this work by ...* |
| 5 | *In practice, this reduces [cost] by [amount], at the price of [loss].* |

Đoạn 3 là đoạn riêng của loại này. Hãy cho nó một con số hoặc một hình chứng minh phần thừa.

## Bằng chứng tối thiểu { #bang-chung }

- [ ] So với cách đầy đủ, để biết **mất** bao nhiêu.
- [ ] So với cách rẻ nhất, để biết có đáng làm phức tạp hơn không.
- [ ] So ở **cùng chi phí**: cùng số phép tính, số chữ, hoặc số lần gọi. TitleFirst làm bằng cách mở ngẫu nhiên cùng số abstract.
- [ ] Đo đúng thứ mình nói. Nói *nhanh hơn* thì phải đo thời gian, ghi rõ máy và kích thước dữ liệu.
- [ ] Tính cả phần tốn thêm: thời gian gom nhóm, huấn luyện model phụ.
- [ ] Chi phí thay đổi ra sao khi dữ liệu lớn lên.

## Chỗ dễ bị hỏi lại { #hoi-lai }

| Câu viết | Người đọc hỏi | Viết rõ hơn |
|---|---|---|
| *10x faster* | so với cái gì, trên máy nào? | *10x faster than [method] on one [GPU]* |
| *without loss of accuracy* | có đo dao động không? | *within 0.3 points over five runs* |
| *reduces computation* | chạy thật có nhanh hơn không? | ghi thời gian thật, hoặc nói rõ chỉ tính số phép tính |
| *lightweight* | nhẹ là bao nhiêu? | *1.2 MB* |

## Tới lượt bạn { #toi-luot }

1. Tính chi phí cho một đơn vị người đọc hình dung được: một khóa học, một ngày, một nghìn ảnh.
2. Tìm bằng chứng cho thấy một phần chi phí đó là thừa.
3. Điền sáu câu trong khung. Kiểm tra câu 5 có cả cái được lẫn cái mất.

**Đạt khi:** người đọc tự quyết định được có nên đổi sang cách của bạn hay không.

Quay lại [bảng chọn loại bài](index.md), hoặc viết tiếp theo [các bước chung](../quy-trinh/abstract.md).
