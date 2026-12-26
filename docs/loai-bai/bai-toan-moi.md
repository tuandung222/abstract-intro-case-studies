# Bài toán mới

Đề tài thuộc loại này khi bạn chỉ ra một việc **chưa ai đặt thành bài toán**: đầu vào là gì, đầu ra là gì, thế nào là làm đúng. Phương pháp trong bài thường đơn giản, vì đóng góp chính là làm cho người khác thấy bài toán và có cách đo nó.

## Người đọc sẽ hỏi gì { #cau-hoi }

1. Việc này có **xảy ra thật** không, ai gặp?
2. Khác gì bài toán A đã có? *(bài toán A là bài gần nhất)*
3. Thế nào là **làm đúng**, đo ra sao?
4. Model hiện nay đã làm được chưa? Nếu làm được rồi thì cần gì bài này?

Câu 2 là câu khó nhất. Nhiều bài toán "mới" chỉ là bài toán cũ gọi tên khác. Bạn cần đưa ra một trường hợp mà lời giải của bài toán cũ **cho ra kết quả sai** ở bài toán mới.

## Bài thật viết thế nào { #bai-that }

**[Text Refinement](../papers/text-refinement.md)** trong repo này là một ví dụ đầy đủ. [Đoạn đầu](../papers/text-refinement.md#i1) đi từ tình huống (chữ được sinh ra dần dần), tới các loại lỗi hay gặp, rồi gọi việc sửa tất cả các lỗi đó bằng **một cái tên** và định nghĩa nó bằng đầu vào, đầu ra. Các hướng nghiên cứu chỉ sửa một loại lỗi được nhắc ở đoạn sau.

**[VQA](https://arxiv.org/abs/1505.00468)** (trả lời câu hỏi về hình ảnh). Câu đầu đặt tên bài toán. Câu thứ hai định nghĩa ngay: cho một tấm ảnh và một câu hỏi bằng ngôn ngữ thường, hãy trả lời. Tiếp đó bài nói vì sao nó khác với việc viết chú thích ảnh: câu hỏi nhắm vào từng chi tiết, nên cần hiểu ảnh kỹ hơn. Tiếp theo là cách đo: câu trả lời thường ngắn nên chấm tự động được. Cuối cùng là quy mô dữ liệu và phép so giữa model với con người. Bốn câu hỏi ở trên được trả lời gần như đúng thứ tự.

## Khung abstract { #khung }

| Câu | Khung |
|--:|---|
| 1 | *[Situation where the need appears].* |
| 2 | *We introduce [task]: given [input], [output].* |
| 3 | *Unlike [closest task], which assumes [x], this task requires [y].* |
| 4 | *To study it, we build [data], with [how correctness is judged].* |
| 5 | *Current models reach [a], against [b] for people.* |
| 6 | *They fail mostly when [case], which suggests [what is missing].* |

**Ví dụ điền: phát hiện câu trả lời hết hạn** (ví dụ giả định, số liệu chỉ để minh họa)

> <b class="so">1</b> A help page may give an answer that was correct when it was written and is wrong today. <b class="so">2</b> We introduce answer expiry detection: given a question, an old answer, and a recent document, decide whether the answer still holds. <b class="so">3</b> Unlike fact checking, which asks whether a claim is true, this task asks whether a claim that was once true has changed. <b class="so">4</b> To study it, we collect 1,200 pairs of old answers and recent documents from public help pages, each labelled by three people. <b class="so">5</b> The best model we test decides correctly in 64% of the cases, against 91% for people. <b class="so">6</b> Most errors occur when the document gives a new rule without mentioning the old one, so the model must notice the conflict by itself.

Bốn điều nên học từ ví dụ này:

- Câu 1 là một **tình huống**, ai cũng từng gặp. Chưa có thuật ngữ nào.
- Câu 2 có đủ đầu vào và đầu ra trong một câu.
- Câu 3 nói điểm khác bằng cách so **câu hỏi** của hai bài toán, không chê bài toán cũ.
- Câu 5 cho thấy bài toán vừa làm được (người đạt 91%) vừa chưa xong (model đạt 64%).

## Dàn ý introduction { #dan-y }

| Đoạn | Câu chủ đề mẫu |
|--:|---|
| 1 | *(kể tình huống)* *A user asks ... The page says ... Since then, ...* |
| 2 | *We call this problem [task].* (định nghĩa, một ví dụ đủ đầu vào và đầu ra) |
| 3 | *[Task] differs from [closest tasks] in what it asks.* |
| 4 | *We build [data] and define [measure].* |
| 5 | *Current models handle [part] but not [part].* |

Bài loại này rất nên có hình đầu tiên là một ví dụ: đầu vào, đầu ra đúng, và đầu ra sai của một model hiện nay.

## Bằng chứng tối thiểu { #bang-chung }

- [ ] Vài ví dụ thật cho thấy tình huống có xảy ra, nếu được thì đếm xem nó phổ biến tới đâu.
- [ ] Định nghĩa đủ rõ để hai người chấm giống nhau, kèm mức đồng thuận.
- [ ] Một bộ dữ liệu để đo, dù nhỏ.
- [ ] Thử cách giải của **bài toán gần nhất** lên bài toán mới, cho thấy nó chưa đủ.
- [ ] Mức của con người.

## Chỗ dễ bị hỏi lại { #hoi-lai }

| Câu viết | Người đọc hỏi | Viết rõ hơn |
|---|---|---|
| *We propose a new task* | sao không dùng bài toán A? | *Unlike A, which assumes ..., here ...* |
| *This task is important* | ai cần? | kể tình huống ở câu đầu |
| *Models perform poorly* | hay đề không rõ ràng? | đưa mức của con người và mức đồng thuận |
| *a novel and challenging task* | mới và khó ở đâu? | bỏ cả hai từ, nói lỗi hay gặp nhất |

## Tới lượt bạn { #toi-luot }

1. Kể tình huống trong hai câu, không dùng thuật ngữ.
2. Viết định nghĩa: *given ..., decide / produce ...*
3. Tìm bài toán gần nhất. Đưa ra một ví dụ mà lời giải của nó sai ở đây.
4. Nhờ hai người làm thử 20 mẫu. Họ có trả lời giống nhau không?

**Đạt khi:** một người chưa nghe về bài toán này đọc ba câu đầu rồi tự nghĩ ra được một ví dụ mới đúng kiểu.

Quay lại [bảng chọn loại bài](index.md), hoặc viết tiếp theo [các bước chung](../quy-trinh/abstract.md).
