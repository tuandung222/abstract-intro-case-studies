# Áp dụng vào nơi mới

Đề tài thuộc loại này khi bạn lấy một cách làm **đã có** và đem sang nơi khác: một ngôn ngữ, một ngành, một loại dữ liệu. Rất nhiều đề tài của sinh viên thuộc loại này. Nó hoàn toàn đáng làm, nhưng hay bị viết dở vì chỉ nói *chưa ai làm cho tiếng Việt*.

## Người đọc sẽ hỏi gì { #cau-hoi }

1. Nơi mới **khác** nơi cũ ở điều gì?
2. Vì khác như vậy, cách cũ **hỏng** ở đâu?
3. Bạn đã **thay đổi** gì?
4. Người không làm về nơi này thì học được gì?

Câu 1 và 2 biến *chưa ai làm* thành một lý do thật sự. Nếu đem nguyên cách cũ sang mà chạy tốt ngay, đó cũng là một kết quả, nhưng khi ấy thông điệp phải là *cách này dùng được rộng hơn người ta tưởng*.

## Bài thật viết thế nào { #bai-that }

**[PhoBERT](https://arxiv.org/abs/2003.00744)** (model ngôn ngữ cho tiếng Việt). Abstract rất ngắn: nói ngay sản phẩm và phạm vi (model lớn, chỉ dành cho tiếng Việt, công khai đầu tiên thuộc loại này), rồi so với model đa ngôn ngữ tốt nhất lúc đó trên bốn loại việc, rồi công bố. Lý do nằm ở introduction: bài nêu những điểm cụ thể mà các model có trước chưa xử lý hợp với tiếng Việt, ví dụ một *từ* tiếng Việt có thể gồm nhiều tiếng cách nhau bởi dấu cách.

**[ViT](https://arxiv.org/abs/2010.11929)** (đem Transformer từ văn bản sang ảnh). Bài mở bằng sự tương phản: kiến trúc này đã là chuẩn ở ngành ngôn ngữ, còn ở ngành hình ảnh thì vẫn dùng hạn chế, thường phải đi kèm mạng tích chập. Bài cho thấy có thể dùng gần như nguyên bản, và nói luôn **điều kiện**: cần huấn luyện trước trên lượng dữ liệu lớn. Điều kiện đó làm khẳng định đáng tin hơn.

**[CheXNet](https://arxiv.org/abs/1711.05225)** (đem mạng nhận dạng ảnh sang X-quang ngực). Với ngành ứng dụng, mức để so không phải là một model khác mà là **người đang làm việc đó**: bài so với bốn bác sĩ. Hãy hỏi: ở nơi mới, người ta quen so với cái gì?

## Khung abstract { #khung }

| Câu | Khung |
|--:|---|
| 1 | *[Method] works well for [old setting].* |
| 2 | *[New setting] differs in [property], which breaks [assumption].* |
| 3 | *As a result, [method] [fails in a concrete way, with a number].* |
| 4 | *We adapt it by [change 1] and [change 2].* |
| 5 | *On [data], this raises [measure] from [a] to [b]; [change 1] alone reaches [x], and [change 2] alone reaches [y].* |
| 6 | *[Limit]. / The same change may help [other settings with the same property].* |

**Ví dụ điền: LawLink** (ví dụ giả định, số liệu chỉ để minh họa)

> <b class="so">1</b> Question answering systems often retrieve a few relevant passages and let a language model answer from them. <b class="so">2</b> This works when each passage can be understood alone, but Vietnamese legal documents constantly refer to other articles, and many articles are later replaced. <b class="so">3</b> A standard system therefore answers only 54% of 500 legal questions correctly, and many of its errors quote a rule that is incomplete or no longer valid. <b class="so">4</b> We present LawLink, which follows the references inside each retrieved article and checks whether the article has been replaced. <b class="so">5</b> LawLink answers 71% of the questions correctly; following references alone reaches 66%, and tracking replacements alone reaches 60%. <b class="so">6</b> The same steps may help with other documents that refer to one another, such as technical standards.

Bốn điều nên học từ ví dụ này:

- Câu 2 nêu **hai tính chất** của nơi mới. Đó là lý do bài tồn tại, không phải hai chữ *tiếng Việt*.
- Câu 3 cho thấy cách cũ sai thế nào, kèm con số.
- Câu 5 cho biết từng thay đổi **khi dùng riêng** đạt bao nhiêu. Đọc thêm [mục bên dưới](#cong-khong-khop) về cách viết câu này.
- Câu 6 trả lời câu hỏi thứ tư: ai làm về tiêu chuẩn kỹ thuật cũng học được. Dùng *may*, vì chưa thử.

## Khi hai phần cộng lại không khớp { #cong-khong-khop }

Trong ví dụ trên, dùng riêng thay đổi thứ nhất tăng 12 điểm (54 lên 66), dùng riêng thay đổi thứ hai tăng 6 điểm (54 lên 60). Cộng lại được 18, nhưng dùng cả hai chỉ tăng 17. Đo như vậy có sai không?

Không sai. Chuyện này rất thường gặp: có những câu hỏi mà thay đổi nào cũng sửa được, nên khi cộng lại, chúng bị tính hai lần. Vì vậy **đừng viết** *contributes 12 points and 6 points*. Có hai cách viết đúng:

| Bạn đã đo | Viết |
|---|---|
| chỉ thêm từng phần vào bản gốc | *[change 1] **alone** reaches 66%, [change 2] **alone** reaches 60%, and both together reach 71%* |
| bỏ từng phần khỏi bản đầy đủ | ***without** [change 1], the score drops to 60%; **without** [change 2], to 66%* |

Hai phép đo này trả lời hai câu hỏi khác nhau: *tự nó giúp được bao nhiêu?* và *thiếu nó thì mất bao nhiêu?* Với hai thay đổi, chúng cho cùng những con số, chỉ đổi cách nói. Từ ba thay đổi trở lên thì khác nhau, và phải ghi rõ mình đo kiểu nào.

**Thước đo càng thấp càng tốt** (tỉ lệ lỗi, độ trễ) thì viết *falls from 31% to 12%*. Đừng viết *improves by 19%*, vì không rõ là 19 điểm hay giảm 19% so với trước.

## Dàn ý introduction { #dan-y }

| Đoạn | Câu chủ đề mẫu |
|--:|---|
| 1 | *[Task] in [new setting] matters to [users].* |
| 2 | *[Method] solves this task in [old setting], because [assumption].* |
| 3 | *In [new setting], this assumption does not hold.* (có ví dụ và con số) |
| 4 | *We make two changes, one for each of these problems.* |
| 5 | *Together, they ... ; used alone, ...* (kèm giới hạn) |
| 6 | *(danh sách đóng góp)* |

Đoạn 2 cũng là chỗ kể công trình trước, gom theo **điều kiện mỗi cách cần**. Đoạn 3 là trung tâm của bài. Hãy viết đoạn này trước tiên.

Trang [Đề tài thứ hai](../quy-trinh/de-tai-hai.md) có một introduction viết trọn theo dàn ý này.

## Bằng chứng tối thiểu { #bang-chung }

- [ ] Chạy cách cũ **nguyên bản** ở nơi mới. Không có con số này thì không ai biết vì sao cần thay đổi.
- [ ] Bỏ từng thay đổi để biết mỗi cái góp bao nhiêu.
- [ ] So với cách người ở nơi đó đang dùng, kể cả cách làm bằng tay.
- [ ] Phân tích lỗi: loại lỗi do tính chất của nơi mới có giảm không?
- [ ] Người hiểu nơi đó (luật, y tế...) đã xem kết quả.

## Chỗ dễ bị hỏi lại { #hoi-lai }

| Câu viết | Người đọc hỏi | Viết rõ hơn |
|---|---|---|
| *No one has done this for Vietnamese* | thì có gì khác? | nêu tính chất làm cách cũ hỏng |
| *Vietnamese is a complex language* | phức tạp ở điểm nào? | *a word may consist of several syllables separated by spaces* |
| *We fine-tune X on our data* | chỉ vậy thôi à? | nói đã thay đổi gì và vì sao, hoặc chuyển bài sang loại [dữ liệu](du-lieu.md) |
| *can be applied to any domain* | đã thử chưa? | *may help other documents that ...* |

??? question "Thật ra mình chỉ đem cách cũ sang chạy, không thay đổi gì. Viết sao đây?"
    Có ba hướng. **Một**, nếu bạn phải làm dữ liệu mới, hãy viết thành [bài dữ liệu](du-lieu.md). **Hai**, nếu kết quả có điều bất ngờ (chạy tốt ngoài dự đoán, hoặc hỏng ở chỗ không ngờ), hãy viết thành [bài phân tích](thuc-nghiem.md). **Ba**, nếu cả hai đều không có, đề tài có lẽ cần thêm một bước nữa: xem lỗi, tìm nguyên nhân, và thử một thay đổi.

## Tới lượt bạn { #toi-luot }

1. Viết câu: *ở nơi mới, ... khác nơi cũ, nên cách cũ sẽ ...*
2. Tìm một ví dụ thật cho thấy cách cũ hỏng vì đúng lý do đó.
3. Kẻ bảng: mỗi điểm khác ứng với một thay đổi, mỗi thay đổi có một con số.
4. Điền sáu câu trong khung.

**Đạt khi:** xóa tên ngôn ngữ hoặc tên ngành khỏi abstract, người đọc vẫn hiểu vì sao bài cần thiết.

Quay lại [bảng chọn loại bài](index.md), hoặc viết tiếp theo [các bước chung](../quy-trinh/abstract.md).
