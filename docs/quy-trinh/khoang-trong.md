# Bước 3: Nêu khoảng trống có căn cứ

**Khoảng trống** là điều còn thiếu mà bài của bạn lấp vào. Trang [Lập luận của một paper](../nhap-mon/lap-luan.md#khoang-trong) đã giới thiệu kiểu quen thuộc nhất: hai nhóm phương pháp, mỗi nhóm thiếu một điều. Đề tài của bạn có thể không có dạng đó. Trang này đi qua sáu kiểu, cách chứng minh từng kiểu, và cách viết sao cho người đọc tin.

## Sáu kiểu khoảng trống { #sau-kieu }

| Kiểu | Người đọc cần tin điều gì | Bài thật |
|---|---|---|
| 1. [Phải đánh đổi](#danh-doi) | muốn điều A thì mất điều B | [Streaming ITN](../papers/streaming-itn.md#a2) |
| 2. [Giả định không còn đúng](#gia-dinh) | cách cũ dựa vào một điều không đúng ở đây | [Text Refinement](../papers/text-refinement.md#i3) |
| 3. [Chưa ai biết](#chua-biet) | có một câu hỏi quan trọng chưa được trả lời | [Lost in the Middle](https://arxiv.org/abs/2307.03172) |
| 4. [Đo chưa đúng thứ cần đo](#do-sai) | thước đo hiện nay che mất vấn đề | [CheckList](https://arxiv.org/abs/2005.04118) |
| 5. [Thiếu thứ để dùng](#thieu) | muốn làm mà không có dữ liệu, model, công cụ | [PhoBERT](https://arxiv.org/abs/2003.00744) |
| 6. [Quá tốn kém](#ton-kem) | làm được rồi nhưng ít người dùng nổi | [LoRA](https://arxiv.org/abs/2106.09685) |

Với mỗi kiểu dưới đây có: câu yếu hay gặp, câu mạnh, và **bằng chứng** cần có. Các ví dụ dùng [LiveMinutes và GradeOnce](../bai-tap.md#de-tai), hai đề tài giả định đã gặp ở các trang khác, hoặc TitleFirst.

### Kiểu 1: Phải đánh đổi { #danh-doi }

Hai nhóm phương pháp, mỗi nhóm được điều này thì mất điều kia.

> **Yếu:** Existing methods have different advantages and disadvantages.
>
> **Mạnh:** Titles are short but misplace about one paper in three, whereas adding abstracts is more accurate but takes about twenty times as many words.

**Bằng chứng cần có:** số liệu cho thấy cả hai nhóm đều thiếu thật. TitleFirst có Bảng 1: chỉ đọc tên đúng 68.1%, đọc hết dài gấp hơn 20 lần.

**Dễ sai:** nêu một sự đánh đổi đã có người giải quyết. Hãy kiểm tra: có công trình nào nằm ở giữa hai nhóm chưa?

### Kiểu 2: Giả định không còn đúng { #gia-dinh }

Cách cũ tốt ở nơi nó được làm ra, nhưng dựa vào một điều không đúng với bài toán của bạn.

> **Yếu:** Existing summarizers do not work well for meetings.
>
> **Mạnh:** Summarizers assume that the whole text is available before writing begins. In a live meeting, it never is.

**Bằng chứng cần có:** nói rõ được giả định đó là gì, và một ví dụ hoặc con số cho thấy nó sai ở đây.

**Dễ sai:** nói cách cũ *kém*, trong khi nó chỉ được làm cho việc khác. Viết công bằng: *designed for ..., where ...*

### Kiểu 3: Chưa ai biết { #chua-biet }

Không ai làm sai điều gì cả. Chỉ là có một câu hỏi chưa có câu trả lời.

> **Yếu:** Few studies have explored when abstracts are needed.
>
> **Mạnh:** Classifiers are usually compared by average accuracy, so it is unclear which papers actually need their abstracts.

**Bằng chứng cần có:** lý do câu trả lời **quan trọng**. *Ít người nghiên cứu* chưa phải là lý do, vì có thể việc đó không đáng nghiên cứu. Câu mạnh ở trên nói thêm *vì sao* chưa biết: vì xưa nay chỉ so bằng số trung bình.

**Dễ sai:** nêu một câu hỏi mà bài của bạn chỉ trả lời được một phần nhỏ. Thu hẹp câu hỏi cho vừa.

### Kiểu 4: Đo chưa đúng thứ cần đo { #do-sai }

Cách đánh giá hiện nay cho kết quả đẹp, nhưng không nói lên điều người dùng cần.

> **Yếu:** Current evaluation metrics are not good enough.
>
> **Mạnh:** Note-taking tools are scored on finished transcripts, so a tool that writes every note an hour late receives the same score as one that writes it at once.

**Bằng chứng cần có:** một trường hợp cụ thể mà thước đo cũ cho điểm như nhau, trong khi ai cũng thấy hai kết quả khác nhau.

### Kiểu 5: Thiếu thứ để dùng { #thieu }

> **Yếu:** Vietnamese is a low-resource language.
>
> **Mạnh:** Existing meeting datasets are either in English or without decision labels, so note-taking tools for Vietnamese cannot be tuned or even compared.

**Bằng chứng cần có:** những thứ gần nhất đã có, và thiếu ở chỗ nào. Câu mạnh còn cho biết **hậu quả** của việc thiếu: không chỉnh được, không so được.

### Kiểu 6: Quá tốn kém { #ton-kem }

> **Yếu:** Large language models are expensive.
>
> **Mạnh:** Asking a language model about every submission means 3,000 queries for 3,000 submissions, although most of them repeat the same few mistakes.

**Bằng chứng cần có:** con số chi phí, và dấu hiệu cho thấy phần lớn chi phí đó là **thừa**. Vế sau quan trọng hơn: tốn mà cần thì phải chịu, tốn mà thừa mới đáng sửa.

## TitleFirst chọn kiểu nào { #titlefirst }

Có thể viết khoảng trống của TitleFirst theo ba kiểu:

| Kiểu | Câu |
|---|---|
| 1, đánh đổi | đọc tên thì ngắn nhưng mơ hồ, đọc abstract thì rõ nhưng dài |
| 2, giả định | các cách cũ coi như **mọi paper cần đọc bằng nhau** |
| 3, chưa biết | chưa rõ khi nào tên bài là đủ |

Chọn kiểu nào? Lấy câu thông điệp ở bước 1 ra so: *abstract chỉ giúp ở những paper có tên chưa rõ, vì vậy chỉ đọc ở đó.* Câu này sửa đúng giả định ở kiểu 2. Vì vậy kiểu 2 làm khoảng trống chính. Kiểu 1 dùng để giới thiệu hai cách cũ. Kiểu 3 dùng khi nói tới các nghiên cứu cho người đọc tên trước.

**Lần thử 1**

> Few studies have combined titles and abstracts adaptively.

*Vì sao bỏ:* *few studies* để ngỏ câu hỏi *ít người làm vì không cần thì sao?* Hơn nữa, [bước 2](cong-trinh-truoc.md#khang-dinh-sai) đã cho thấy câu này dễ sai.

**Lần thử 2**

> Existing methods are inefficient because they read too many words.

*Tốt hơn:* có nguyên nhân. *Còn vướng:* cách chỉ đọc tên đâu có đọc nhiều chữ. Câu này chỉ đúng với một trong hai nhóm.

**Lần thử 3**

> Existing classifiers usually make one choice for the whole collection: read only titles, which are short but often ambiguous, or read full abstracts, which are clearer but about twenty times longer.

*Đạt.* Câu nêu đúng thứ cả hai nhóm cùng làm: **chọn một lần cho cả tập**. Vế sau dấu hai chấm cho thấy chọn bên nào cũng mất. Người đọc bắt đầu nghĩ: *sao không chọn riêng cho từng paper?* Đó chính là phương pháp.

!!! tip "Dấu hiệu của một khoảng trống tốt"
    Đọc xong khoảng trống, người đọc tự đoán được hướng giải trước khi bạn nói ra. Nếu họ không đoán được, khoảng trống còn mơ hồ. Nếu họ đoán ra hướng **khác** với bài của bạn, bạn đang nêu sai khoảng trống.

## Ba câu hỏi kiểm tra { #ba-cau }

| Câu hỏi | Kiểm tra bằng cách | TitleFirst |
|---|---|---|
| **Có thật không?** | có trích dẫn hoặc số đo | trích các bài chỉ dùng tên, các bài dùng cả abstract; Bảng 1 cho thấy hai cái mất |
| **Có quan trọng không?** | chỉ ra ai chịu thiệt | người phải đọc hoặc trả tiền theo số chữ |
| **Bài mình có lấp được không?** | tìm con số trả lời đúng khoảng trống | 79.6% với 116 từ mỗi paper, so với 80.3% và 215 từ khi đọc hết |

Câu thứ ba hay bị quên. Nếu khoảng trống nói *cách cũ chậm* mà kết quả chỉ có *độ chính xác*, bài chưa lấp khoảng trống mình nêu ra.

## Khoảng trống phải vừa với bài { #vua }

Người mới hay nêu khoảng trống lớn hơn nhiều so với thứ mình làm được.

> **Quá rộng:** Machines still cannot understand scientific papers.
>
> **Vừa:** Classifiers read the same amount of text for every paper, although many titles already settle the field.

Câu đầu làm người đọc chờ một model hiểu được khoa học. Đọc tới TitleFirst, họ thất vọng, dù TitleFirst làm đúng việc của nó. Câu sau hứa ít hơn và giữ được lời hứa.

**Cách thử:** đọc câu nêu khoảng trống, rồi đọc ngay câu kết quả chính. Hai câu có nói về cùng một thứ không? Nếu phải giải thích thêm mới nối được, hãy thu hẹp câu đầu.

## Chọn mức chắc chắn khi nói "chưa ai" { #muc-chac }

| Bạn biết gì | Viết |
|---|---|
| tìm kỹ theo bốn hướng, không thấy | *To the best of our knowledge, no previous work ...* |
| phần lớn các bài đã đọc đều vậy | *Most existing methods ...*, *usually* |
| vài bài tiêu biểu đều vậy | *Common approaches ...*, kèm trích dẫn |
| có người làm rồi, nhưng khác điều kiện | *Previous work studies this for ..., but not for ...* |

TitleFirst dùng *usually*, vì mười bài đã đọc chưa đủ để nói *all*. Chỉ một từ, nhưng nếu người đọc biết một ngoại lệ thì câu có *usually* vẫn đúng, câu có *all* thành sai.

## Luyện nhanh { #luyen }

Mỗi câu dưới đây thuộc kiểu nào, và thiếu gì?

> **a.** No one has applied Transformers to grading student code.
>
> **b.** Existing rice disease apps are inaccurate.
>
> **c.** Current benchmarks are not challenging.

??? success "Lời giải"
    **a.** Định viết kiểu 3 nhưng mới nói *chưa ai làm*. Thiếu lý do đáng làm: Transformer sửa được điều gì mà cách chấm hiện nay không làm được? Sửa theo kiểu 2:

    > Autograders compare outputs with stored answers, assuming that a failed test is explanation enough. For beginners, it is not.

    **b.** Định viết kiểu 1 nhưng thiếu nguyên nhân và thiếu nhóm thứ hai. Sửa:

    > Phone apps work offline but rely on fixed color thresholds that fail in strong sunlight, whereas accurate image models are too heavy for a phone.

    **c.** Kiểu 4 hoặc kiểu 5, nhưng *not challenging* chưa cho biết thiếu gì. Cần một bằng chứng, ví dụ model hiện nay đã đạt gần bằng con người trên bộ kiểm tra cũ mà vẫn sai những trường hợp nào ngoài thực tế.

## Tới lượt bạn { #toi-luot }

1. Viết khoảng trống của đề tài theo ít nhất hai kiểu trong sáu kiểu.
2. So với câu thông điệp ở bước 1. Giữ kiểu mà phương pháp của bạn trả lời thẳng nhất.
3. Viết ba lần, mỗi lần sửa một điểm yếu.
4. Ghi bên cạnh: bằng chứng nào cho thấy khoảng trống này có thật?

**Đạt khi:** đưa cho người khác đọc riêng câu khoảng trống, họ đoán được gần đúng hướng giải của bạn.

Tiếp theo: [bước 4, từ bảng kết quả tới khẳng định](ket-qua.md).
