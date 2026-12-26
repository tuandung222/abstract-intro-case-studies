# Text Refinement

[Paper trên arXiv](https://arxiv.org/abs/2612.05245) · EACL 2027 · abstract 8 câu, introduction 4 đoạn

Tên đầy đủ: *Adaptive Synchronous Text Stream Refinement via Monotonic Latency-Aware Training*.

Bài này nối tiếp [Streaming ITN](streaming-itn.md) và có chung nhiều tác giả. Nên đọc bài kia trước. Ở bài này nên chú ý hai điều: cách **đặt tên cho bài toán** và cách **dùng đặc điểm của bài toán để dẫn tới lời giải**.

!!! tip "Bài này được dựng lên từ kết quả như thế nào?"
    Trang này phân tích các câu **đã viết**. Trang [tình huống](../tinh-huong/text-refinement.md) đi trước một bước: giả sử bạn chỉ có bảng kết quả, làm sao chọn được điều để nói và viết ra những câu này?

## Hiểu nhanh bài toán { #bai-toan }

Chữ sinh ra theo thời gian thực, từ máy nhận dạng giọng nói hoặc từ người đang gõ, thường có nhiều lỗi cùng lúc: thiếu dấu câu, sai chính tả, số viết bằng chữ. Bài này làm một model sửa tất cả các lỗi đó ngay khi văn bản còn đang được sinh ra.

Muốn hiểu lập luận của bài, bạn cần nắm một chuyện. Có một quy tắc quen thuộc trong dịch đồng thời tên là **wait-k**: luôn viết chậm hơn đầu vào *k* từ. Với *k* = 3, model nghe 3 từ rồi bắt đầu viết từ đầu tiên. Quy tắc này ngầm coi một từ vào ứng với khoảng một từ ra.

Bây giờ thử với ví dụ lấy từ mục 3.1 của paper: *năm nghìn bốn trăm mười ba* phải viết thành *5,413*. Sáu từ vào, một con số ra. Sau 3 từ, model mới nghe *năm nghìn bốn* mà đã phải viết. Nó buộc phải đoán phần còn lại, và đoán thì dễ sai. Bài gọi chuyện một chữ ra ứng với nhiều chữ vào là *tokenization asymmetry*.

## Lập luận chính { #lap-luan }

| | Chạy streaming | Không bị giới hạn bởi luật viết tay | Đầu ra khớp với đầu vào |
|---|:-:|:-:|:-:|
| Gán nhãn + luật viết tay | có | **không** | bài không nêu là hạn chế |
| Model dịch đồng thời | có | có | **không** |
| Bài này | có | có | có |

So với bài ITN, bảng này thêm cột cuối. Nhóm thứ hai ở đây là model dịch đồng thời, khác với nhóm thứ hai của bài ITN. Các model này vốn đã **chạy streaming được**, nên không thể nêu hạn chế ở điểm đó. Tác giả chỉ ra một hạn chế khác, cụ thể hơn: chữ viết ra không khớp với chữ đã nghe.

Đây là bài học đầu tiên khi viết bài nối tiếp: khi đã có phương pháp mới, khoảng trống cũ không còn đúng nữa. Phải xem cách mới nhất còn hỏng ở đâu.

## Abstract { #abstract }

??? quote "Đọc cả abstract"
    Incremental text streams from real-time applications such as streaming automatic speech recognition (ASR), translation, and live writing assistants frequently suffer from compounding corruptions, including formatting omissions, casing errors, and diverse typographical or acoustic noise. Prior streaming post-processing methods remain fragmented, relying on rule-based tagger-transducer cascades that scale poorly and cannot execute complex, multi-word structural rewrites. Meanwhile, simultaneous sequence generation models are optimized for cross-lingual reordering. When applied to monotonic intra-lingual refinement, their fixed positional schedules (e.g., wait-*k*) suffer from tokenization asymmetry, resulting in severe decoder misalignment and hallucinations. In this work, we present an end-to-end seq2seq framework for synchronous text stream refinement, introducing (1) adaptive phrase-aligned mixup training with stochastic cross-attention masking to mitigate misalignment hallucinations; (2) a forced latency penalty loss regularizing the decoder toward monotonic alignment; and (3) a dynamic emission policy leveraging weak cross-attention to newly arrived frontier tokens. Evaluated on Vietnamese, our model narrows the gap to offline quality while dominating all simultaneous generation baselines across all latency budgets, achieving 1.58× inference throughput via fully cached, batched execution. Additional experiments with an alternative backbone and an English benchmark confirm this robust quality-latency behavior, while evaluation on real ASR transcripts yields a 12.1% relative reduction in word error rate. Our code is available at https://github.com/khanld/text-stream-refinement

--8<-- "nhip-refine-abstract.html"

| Câu | Nhiệm vụ |
|---|---|
| A1 | bài toán: lỗi gì, xảy ra ở đâu |
| A2 | nhóm thứ nhất và hạn chế |
| A3 | nhóm thứ hai: vốn được làm cho việc khác |
| A4 | nhóm thứ hai hỏng thế nào khi đem sang đây |
| A5 | đề xuất và ba phần của phương pháp |
| A6 | kết quả chính |
| A7 | kiểm chứng trong ba điều kiện khác |
| A8 | mã nguồn |

Abstract này dài 208 từ, bài ITN chỉ có 121 từ. Nhìn biểu đồ, bạn thấy nhịp không đều: có câu 6 từ, có câu 54 từ. Câu ngắn A3 đứng đúng chỗ chuyển ý, còn câu dài A5 là chỗ khó đọc nhất.

<div class="cau" markdown>

**A1** Vấn đề, kèm nơi xảy ra và loại lỗi <small>34 từ</small>
{ .nhan #a1 }

> Incremental text streams from real-time applications such as streaming automatic speech recognition (ASR), translation, and live writing assistants ==frequently suffer from compounding corruptions, including== formatting omissions, casing errors, and diverse typographical or acoustic noise.

**Câu này nói gì.** Chữ sinh ra từ các ứng dụng thời gian thực thường có nhiều lỗi chồng lên nhau: thiếu định dạng, sai viết hoa, lỗi gõ và lỗi do nghe nhầm.

**Nhiệm vụ.** Giới thiệu bài toán. Khác với A1 của bài ITN, câu này không định nghĩa một công việc. Nó mô tả một **vấn đề đang xảy ra**.

**Viết như thế nào.** Câu theo khuôn *[dữ liệu] suffers from [vấn đề], including [các loại]*. Hai danh sách trả lời hai câu hỏi:

- *Xảy ra ở đâu?* nhận dạng giọng nói, dịch, công cụ hỗ trợ viết.
- *Lỗi gồm những gì?* thiếu định dạng, sai viết hoa, lỗi gõ hoặc lỗi âm.

Từ quan trọng nhất là **compounding** (chồng lên nhau). Nếu chỉ viết *various errors* (nhiều loại lỗi), có thể hiểu là mỗi loại dùng một công cụ. *Compounding* nói rằng các lỗi đi cùng nhau, nên sửa từng loại riêng sẽ không đủ. Câu A2 dựa vào đúng ý này.

**Khi nào mở bài kiểu này.** Khi bài toán chưa có tên quen thuộc. Một vấn đề cụ thể dễ hiểu hơn một cái tên mới.

<span class="mau">Mẫu</span> [Data] from [applications] frequently suffers from [problem], including [type 1], [type 2], and [type 3].
{ .dongmau }

<span class="mau ap">Áp dụng</span> Notes taken during live meetings frequently suffer from missing decisions, including late changes, informal agreements, and decisions made by a single nod.
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Nhóm thứ nhất <small>21 từ</small>
{ .nhan #a2 }

> Prior streaming post-processing methods ==remain fragmented, relying on== rule-based tagger-transducer cascades that ==scale poorly and cannot== execute complex, multi-word structural rewrites.

**Câu này nói gì.** Các cách sửa lỗi trực tiếp trước đây bị phân mảnh. Chúng dựa vào chuỗi bước gán nhãn và luật viết tay, nên khó mở rộng và không viết lại được những cụm nhiều từ phức tạp.

**Nhiệm vụ.** Nêu nhóm phương pháp thứ nhất và hạn chế.

**Viết như thế nào.** Câu đi từ nhận xét chung tới bằng chứng: *remain fragmented* (nhận xét) → *relying on ... cascades* (vì sao) → *scale poorly and cannot execute...* (hai hậu quả).

Chữ *fragmented* (rời rạc) đối lại chữ *compounding* (chồng chất) ở A1. Lỗi thì dính vào nhau, cách sửa thì tách rời. Đặt hai từ cạnh nhau là thấy chỗ không ổn.

So với A2 của bài ITN, câu này cùng cấu trúc nhưng thêm một hạn chế thứ hai. *Cannot* là từ mạnh, nói về một việc hoàn toàn không làm được, khác với *scale poorly* là làm được nhưng kém.

</div>

<div class="cau" markdown>

**A3** Nhóm thứ hai được làm ra cho việc khác <small>10 từ</small>
{ .nhan #a3 }

> ==Meanwhile,== simultaneous sequence generation models are ==optimized for== cross-lingual reordering.

**Câu này nói gì.** Trong khi đó, các model sinh chữ đồng thời được tối ưu cho việc đảo thứ tự từ giữa hai ngôn ngữ.

**Nhiệm vụ.** Giới thiệu nhóm thứ hai. Câu chỉ có 10 từ và **chưa phê bình gì**.

**Viết như thế nào.** *Are optimized for* là cách nói công bằng: các model này tốt, chỉ là được làm ra cho việc khác. Câu này nêu đúng thế mạnh của chúng, chưa phê bình gì.

*Meanwhile* báo rằng bài đang chuyển sang nhóm khác. Từ này trung tính hơn *However*. *However* báo trước một điều trái ngược, còn ở đây chỉ là chuyển chủ đề.

</div>

<div class="cau" markdown>

**A4** Chuyện gì xảy ra khi dùng cho bài toán này <small>23 từ</small>
{ .nhan #a4 }

> ==When applied to== monotonic intra-lingual refinement, their fixed positional schedules (e.g., wait-*k*) ==suffer from== tokenization asymmetry, ==resulting in== severe decoder misalignment and hallucinations.

**Câu này nói gì.** Khi đem các model đó sửa văn bản trong cùng một ngôn ngữ, lịch chờ cố định của chúng không hợp, vì số chữ vào và ra không đều. Kết quả là chữ viết ra bị lệch và model viết sai nội dung.

**Nhiệm vụ.** Nêu hạn chế của nhóm thứ hai, với đủ nguyên nhân và hậu quả.

**Viết như thế nào.** Câu là một chuỗi nhân quả bốn bước:

> lịch chờ cố định → số chữ hai bên không đều → viết lệch → viết sai nội dung

Mỗi bước dùng một cụm nối: *When applied to* (điều kiện), *suffer from* (nguyên nhân), *resulting in* (hậu quả). So với câu *these models perform poorly on this task*, câu này cho biết chính xác hỏng ở đâu và vì sao.

**Vì sao tách A3 và A4 thành hai câu?** Gộp lại sẽ thành một câu hơn 30 từ, vừa giới thiệu vừa phê bình. Tách ra, A3 nói *họ giỏi việc gì*, A4 nói *đem sang đây thì sao*.

**Chỗ khó đọc.** *Tokenization asymmetry* không được giải thích trong abstract. Người ngoài ngành sẽ vướng ở đây. Có thể thay bằng lời thường: *because one output token may correspond to several input words*. Dài hơn vài từ nhưng ai cũng hiểu.

<span class="mau">Mẫu</span> [Methods] are optimized for [their task]. When applied to [our task], their [component] suffers from [cause], resulting in [symptom].
{ .dongmau }

<span class="mau ap">Áp dụng</span> Summarizers are optimized for finished text. When applied to an ongoing meeting, their output suffers from missing context, resulting in proposals reported as decisions.
{ .dongmau }

</div>

<div class="cau" markdown>

**A5** Đề xuất và ba phần <small>54 từ</small>
{ .nhan #a5 }

> In this work, we present an end-to-end seq2seq framework for synchronous text stream refinement, introducing ==(1)== adaptive phrase-aligned mixup training with stochastic cross-attention masking ==to mitigate misalignment hallucinations==; ==(2)== a forced latency penalty loss ==regularizing== the decoder ==toward monotonic alignment==; and ==(3)== a dynamic emission policy ==leveraging weak cross-attention== to newly arrived frontier tokens.

**Câu này nói gì.** Bài đưa ra một model end-to-end gồm ba phần: (1) cách huấn luyện căn theo từng cụm từ, (2) một hình phạt khi model nhìn quá xa về phía trước, và (3) một quy tắc quyết định lúc nào thì viết ra.

**Nhiệm vụ.** Nêu đề xuất và các phần của phương pháp trong cùng một câu.

**Viết như thế nào.** Câu dài 54 từ. Bình thường một câu như vậy rất khó đọc. Có hai thứ giúp nó còn theo được:

- **Đánh số (1), (2), (3).** Các số cho biết phần mới bắt đầu ở đâu.
- **Sau tên kỹ thuật là lời giải thích.** Phần (1) và (2) nói dùng để làm gì. Phần (3) nói dựa vào tín hiệu nào.

Ngoài ra, từ khóa của A4 được dùng lại, nên lời giải nào ứng với vấn đề nào đều rõ:

| Vấn đề ở A4 | Phần trả lời ở A5 |
|---|---|
| *misalignment, hallucinations* | (1) *to mitigate misalignment hallucinations* |
| *monotonic* refinement | (2) *toward monotonic alignment* |
| *fixed* positional schedules | (3) *dynamic* emission policy |

Cặp **fixed** và **dynamic** là ví dụ tốt về cách dùng từ trái nghĩa: vấn đề là *cố định*, lời giải là *linh hoạt*.

**Chỗ khó đọc.** Tên phần (1) ghép hai cụm danh từ dài: *adaptive phrase-aligned mixup training* và *stochastic cross-attention masking*. Tiếng Anh cho phép xếp nhiều tính từ và danh từ trước một danh từ, nhưng từ ba từ trở lên thì người đọc phải dừng lại xem từ nào bổ nghĩa cho từ nào. Cách sửa là đổi tên thành hành động, xem [gợi ý viết lại](#goi-y).

</div>

<div class="cau" markdown>

**A6** Kết quả chính <small>30 từ</small>
{ .nhan #a6 }

> Evaluated on Vietnamese, our model ==narrows the gap to offline quality while dominating== all simultaneous generation baselines ==across all latency budgets,== achieving 1.58× inference throughput via fully cached, batched execution.

**Câu này nói gì.** Trên dữ liệu tiếng Việt, model tới gần chất lượng của bản offline, hơn mọi phương pháp streaming cùng loại ở mọi mức độ trễ, và chạy nhanh hơn 1.58 lần nhờ lưu lại phần đã tính.

**Nhiệm vụ.** Nêu kết quả chính.

**Viết như thế nào.** Câu đặt kết quả vào giữa hai mức tham chiếu, giống bảng [bằng chứng](../nhap-mon/lap-luan.md#bang-chung) của LiveMinutes:

- **Mức trên:** bản offline, được đọc cả câu. Bài viết *narrows the gap to*, tức là tới gần hơn nhưng chưa bằng.
- **Mức dưới:** các phương pháp cùng loại. Bài viết *dominating*, tức là hơn hẳn.

Cụm **across all latency budgets** (ở mọi mức độ trễ) rất quan trọng. Với bài toán có đánh đổi giữa nhanh và đúng, nếu chỉ báo cáo một mức độ trễ, câu hỏi kế tiếp sẽ là các mức khác ra sao. Nói *ở mọi mức* trả lời luôn câu đó.

**Chỗ dễ hiểu nhầm.** 1.58 lần nhanh hơn **so với cái gì**? Con số đứng ngay sau cụm nói về các phương pháp khác, nên dễ hiểu là nhanh hơn họ. Bảng 1 của paper cho thấy đó là so với **chính model này** khi tắt phần lưu. Con số nào cũng nên ghi rõ là so với gì.

<span class="mau">Mẫu</span> Our model narrows the gap to [stronger reference] while outperforming [direct rivals] across all [settings].
{ .dongmau }

<span class="mau ap">Áp dụng</span> Our model narrows the gap to an offline summarizer while outperforming trigger-based tools across all meeting lengths.
{ .dongmau }

</div>

<div class="cau" markdown>

**A7** Kiểm chứng thêm <small>30 từ</small>
{ .nhan #a7 }

> ==Additional experiments== with an alternative backbone and an English benchmark ==confirm== this robust quality-latency behavior, while evaluation on ==real ASR transcripts== yields a ==12.1% relative== reduction in word error rate.

**Câu này nói gì.** Thử thêm với một model nền khác và với tiếng Anh cho kết quả tương tự. Trên bản ghi giọng nói thật, tỉ lệ từ sai giảm 12.1% (tương đối).

**Nhiệm vụ.** Trả lời ba nghi ngờ thường gặp về mọi kết quả thí nghiệm:

| Người đọc nghi ngờ | Phần trả lời |
|---|---|
| Chỉ đúng với một model? | *an alternative backbone* |
| Chỉ đúng với tiếng Việt? | *an English benchmark* |
| Chỉ đúng trên dữ liệu tự tạo? | *real ASR transcripts* |

**Viết như thế nào.** Để ý chữ **relative** đứng cạnh 12.1%. Tỉ lệ sai giảm từ 22.37% xuống 19.67%, tức 2.70 điểm. Lấy 2.70 chia cho 22.37 được 12.1%. Bài ghi rõ đây là mức giảm tương đối, nên không ai hiểu nhầm. Xem [tuyệt đối và tương đối](../thuat-ngu.md#tuong-doi).

**Dùng cho bài của bạn.** Trước khi viết phần kết quả, hãy tự hỏi ba câu trong bảng trên. Bạn trả lời được câu nào bằng thí nghiệm thì đưa vào abstract câu đó.

</div>

<div class="cau" markdown>

**A8** Mã nguồn <small>6 từ</small>
{ .nhan #a8 }

> Our code is available at https://github.com/khanld/text-stream-refinement

**Câu này nói gì.** Nơi lấy mã nguồn.

**Nhiệm vụ.** Cho biết ai cũng có thể tự kiểm tra và dùng lại. Câu chỉ có 6 từ, đứng cuối, không thêm lời quảng cáo. Nếu bài của bạn có công bố mã, viết đúng như vậy là đủ.

</div>

### Gợi ý viết lại A5 { #goi-y }

Do repo này viết, nội dung lấy từ mục 3.1, 3.3 và 3.4 của paper.

> <b class="so">A5a</b> We present an end-to-end model that learns to write each phrase only after its source words have arrived.
>
> <b class="so">A5b</b> During training, we align the model phrase by phrase and penalize it for looking ahead.
>
> <b class="so">A5c</b> At run time, it commits to a word once its attention to the newest input fades, a sign that it no longer needs to wait.

**Đổi gì.** Câu 54 từ thành ba câu ngắn. Tên kỹ thuật biến thành động từ: *align, penalize, commits*. Câu đầu nói ý tưởng chung, hai câu sau nói từng giai đoạn. Người đọc hiểu được model **làm gì**, dù chưa biết các tên gọi.

**Khi nào nên giữ tên kỹ thuật?** Khi đó là tên bạn muốn người khác dùng để gọi phương pháp của mình. Lúc ấy, đặt tên **sau** lời giải thích.

## Introduction { #introduction }

--8<-- "nhip-refine-intro.html"

| Đoạn | Nhiệm vụ |
|---|---|
| [1](#i1) | mô tả các loại lỗi, rồi đặt tên cho bài toán |
| [2](#i2) | nhóm phương pháp thứ nhất |
| [3](#i3) | nhóm phương pháp thứ hai và đặc điểm riêng của bài toán |
| [4](#i4) | cách giải |
| [Đóng góp](#dong-gop) | ba gạch đầu dòng |

Introduction dài 559 từ, ngắn hơn bài ITN khoảng một phần ba. Bài này có mục Related Work riêng, nên introduction chỉ giữ những công trình mà lập luận cần tới.

Bài chỉ có bản PDF trên arXiv, nên các nút bên dưới mở đúng trang PDF. Hãy mở ra và đọc song song với phần giảng.

### Đoạn 1: Đặt tên cho bài toán { #i1 }

[Mở trang 1 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=1)

<ul class="mach">
<li><b>I1.1</b> <span>Nhận dạng giọng nói, dịch đồng thời, phụ đề trực tiếp đều sinh ra chữ từng phần một. (29 từ)</span></li>
<li><b>I1.2</b> <span>Bốn nhóm lỗi, liệt kê sau dấu hai chấm. (36 từ)</span></li>
<li><b>I1.3</b> <span>Tiếng Việt còn thêm lỗi do giọng vùng miền, ví dụ <em>d↔gi</em>, <em>s↔x</em>. (26 từ)</span></li>
<li><b>I1.4</b> <span><em>We define...</em> Gọi việc sửa tất cả các lỗi này là <em>synchronous text stream refinement</em>. (18 từ)</span></li>
</ul>

**Mạch của đoạn.** Ba câu đầu mô tả, câu cuối đặt tên. Thứ tự là: chữ sinh ra từng phần (I1.1) → có bốn nhóm lỗi (I1.2) → tiếng Việt có thêm một loại nữa (I1.3) → gọi việc sửa tất cả là *synchronous text stream refinement* (I1.4).

**1. Vì sao phải đặt tên?** Mỗi loại lỗi vốn có một hướng nghiên cứu riêng: chuyển dạng viết, thêm dấu câu, sửa chính tả. Bài muốn nói về việc sửa tất cả cùng lúc. Khi I1.4 đặt một cái tên, hai chuyện xảy ra:

- Chỉ còn một khái niệm để nhớ thay vì một danh sách lỗi.
- Các phương pháp chỉ sửa một loại lỗi trở thành **chưa đủ**, dù bài chưa phê bình phương pháp nào.

Nói cách khác, tên gọi bao cả bốn nhóm lỗi, nên phương pháp chỉ sửa một nhóm sẽ không còn đủ.

**2. Đặt tên sau khi mô tả.** Nếu câu đầu tiên của bài là *We study synchronous text stream refinement*, bạn sẽ không hiểu gì. Ở đây tới câu thứ tư mới có tên, lúc bạn đã biết nó gồm những gì. Quy tắc chung: **khái niệm trước, tên gọi sau**.

**3. Ví dụ ngắn cho người không biết tiếng Việt.** I1.3 đưa hai cặp âm hay nhầm, *d↔gi* và *s↔x*. Rất ngắn, nhưng cho thấy lỗi có quy luật và gắn với phát âm vùng miền.

<span class="mau">Mẫu</span> These [inputs] show [problem]: [type 1], [type 2], and [type 3]. We define the task of [fixing all of them] as [name].
{ .dongmau }

**4. Chỗ chưa gọn.** I1.2 kể khoảng mười loại lỗi trong một câu 36 từ. Không ai nhớ hết. Bốn nhóm, mỗi nhóm một ví dụ, là vừa đủ cho introduction. Danh sách đầy đủ đã có trong phụ lục.

### Đoạn 2: Nhóm thứ nhất { #i2 }

[Mở trang 1 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=1)

<ul class="mach">
<li><b>I2.1</b> <span>Các công trình trước xử lý lỗi <em>tách rời</em> và <em>offline</em>. (10 từ, câu chủ đề)</span></li>
<li><b>I2.2</b> <span>Bốn loại model chuyên biệt đều cần có đủ cả câu. (17 từ)</span></li>
<li><b>I2.3</b> <span><em>Conversely,</em> hệ thống streaming thì dùng gán nhãn kết hợp luật. (10 từ)</span></li>
<li><b>I2.4</b> <span><em>However,</em> dựa vào luật làm giảm ba khả năng: mở rộng, viết lại cụm phức tạp, sửa lỗi nặng. (19 từ)</span></li>
</ul>

**Mạch của đoạn.** Đoạn chỉ có 56 từ và là mẫu rất tốt cho việc tóm tắt công trình trước khi bài có mục Related Work riêng.

**1. Câu chủ đề nêu nhận xét, các câu sau chứng minh.** I2.1 chỉ 10 từ nhưng có hai nhận xét: các công trình trước xử lý lỗi *in isolation* (tách rời) và *offline* (chờ đủ câu). Ba câu còn lại đi chứng minh:

| Câu | Chứng minh điều gì |
|---|---|
| I2.2 | bốn loại model, mỗi loại một việc (*tách rời*), đều cần cả câu (*offline*) |
| I2.3 | có ngoại lệ: một số hệ thống chạy streaming được |
| I2.4 | nhưng chúng dựa vào luật, nên có ba hạn chế khác |

**2. Xử lý ngoại lệ thay vì lờ đi.** I2.1 nói các công trình trước đều *offline*, nhưng thật ra đã có vài hệ thống streaming. I2.3 tự nêu ra bằng *Conversely*, rồi I2.4 giải thích vì sao vẫn chưa đủ. Chữ *largely* (phần lớn) ở I2.1 cũng chừa chỗ cho ngoại lệ này. Nếu I2.1 viết *all prior work*, câu I2.3 sẽ mâu thuẫn với nó.

**3. Gom bốn loại vào một câu.** I2.2 nhắc bốn hướng nghiên cứu trong 17 từ, mỗi hướng một cụm danh từ kèm trích dẫn. Khi các công trình có cùng một điểm yếu, bạn không cần mỗi công trình một câu.

### Đoạn 3: Từ đặc điểm của bài toán tới hạn chế { #i3 }

[Mở trang 1](https://arxiv.org/pdf/2612.05245v1#page=1) và [trang 2 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=2)

<ul class="mach">
<li><b>I3.1</b> <span><em>A natural alternative...</em> Lấy model dịch đồng thời (SiMT) dùng cho bài toán này. (15 từ)</span></li>
<li><b>I3.2</b> <span><em>However,</em> SiMT được tối ưu để đảo thứ tự từ, nên chú ý <em>mạnh</em> tới các token sắp tới. (18 từ)</span></li>
<li><b>I3.3</b> <span>Bài toán này <em>khác về bản chất</em>: đi một chiều từ trái sang phải, nhưng một token đầu ra có thể ứng với nhiều từ đầu vào. (24 từ)</span></li>
<li><b>I3.4</b> <span><em>Consequently,</em> chờ một số bước cố định sẽ làm chữ viết ra bị lệch và sai nội dung. (15 từ)</span></li>
<li><b>I3.5</b> <span><em>While...</em> Streaming ITN gần đây đạt kết quả tốt, nhưng chỉ giải ITN. (40 từ)</span></li>
</ul>

Đây là đoạn nên đọc kỹ nhất trong bài. Năm câu đi theo một mạch lý luận chặt:

| Câu | Việc | Từ báo hiệu |
|---|---|---|
| I3.1 | nêu một hướng có vẻ hợp lý | *A natural alternative* |
| I3.2 | nó được làm ra cho việc khác | *However* |
| I3.3 | bài toán của mình khác ở đâu | *fundamentally different* |
| I3.4 | vì vậy hướng kia hỏng ra sao | *Consequently* |
| I3.5 | bài gần nhất cũng chưa đủ | *While* |

**1. Tự nêu cách làm dễ nghĩ tới nhất.** *A natural alternative* (một hướng tự nhiên) công nhận dùng dịch đồng thời là ý hợp lý. Các câu sau mới giải thích vì sao đem dùng ở đây thì không ổn.

**2. Một câu nêu cả điều dễ và điều khó.** I3.3 có dạng *it is [điều dễ] yet [điều khó]*:

- **Dễ:** bài toán đi một chiều từ trái sang phải, không đảo thứ tự.
- **Khó:** một chữ ra có thể ứng với cả cụm nhiều chữ vào, như ví dụ *5,413* ở trên.

Hai nửa có hai việc khác nhau. Nửa **khó** giải thích vì sao cách cũ hỏng, ngay ở câu sau. Nửa **dễ** được để dành cho đoạn 4, làm cơ sở cho cách mới (I4.4 và I4.5). Một câu 24 từ phục vụ cả phần phê bình lẫn phần đề xuất.

**3. Rút kết luận từ câu trước.** I3.4 bắt đầu bằng *Consequently* (vì vậy). I3.3 vừa nói số chữ hai bên không đều, nên suy ra được việc chờ một số bước cố định sẽ gây lệch. Kết luận được rút ra từ câu trước, nên khó cãi hơn một câu chê trực tiếp.

**4. Nhấn một từ sẽ dùng lại ở phần sau.** Ở I3.2, bản gốc in nghiêng chữ *strong* khi nói các model kia chú ý **mạnh** tới chữ sắp tới. Tới phần đóng góp, phương pháp của bài dựa vào attention **yếu**. Cặp từ *strong* và *weak* cho thấy ý tưởng của bài đi ngược với cách quen thuộc.

**5. Nói về bài trước của chính nhóm.** I3.5 kể đầy đủ kết quả của bài Streaming ITN, rồi nói phạm vi của nó hẹp hơn. Giọng văn giống hệt khi nói về công trình của người khác: không khen thêm, không giấu hạn chế. Câu này dài 40 từ và nên tách làm hai.

<span class="mau">Mẫu</span> A natural alternative is [existing method]. However, it is optimized for [other task]. [Our task] is different: it is [easy property] yet [hard property]. Consequently, [method] [specific failure].
{ .dongmau }

<span class="mau ap">Áp dụng</span> A natural alternative is to run a summarizer every few minutes. However, summarizers are designed for finished text. A meeting is different: decisions arrive one at a time, yet the confirmation may come long after the proposal. Consequently, a summarizer called too early reports proposals as decisions.
{ .dongmau }

!!! tip "Khi viết đoạn này cho bài của bạn"
    1. Viết ra một câu bắt đầu bằng *Our task is different: it is ... yet ...*
    2. Kiểm tra nửa khó: nó có giải thích được vì sao cách cũ hỏng không?
    3. Kiểm tra nửa dễ: phương pháp của bạn có dùng tới nó không?
    4. Nếu một trong hai câu trả lời là không, hãy tìm đặc điểm khác.

### Đoạn 4: Cách giải { #i4 }

[Mở trang 2 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=2)

<ul class="mach">
<li><b>I4.1</b> <span><em>To overcome...</em> Đề xuất một framework end-to-end cho bài toán vừa đặt tên. (15 từ)</span></li>
<li><b>I4.2</b> <span><em>First,</em> thay các bước rời rạc bằng một model duy nhất. (17 từ, trả lời đoạn 2)</span></li>
<li><b>I4.3</b> <span><em>Second, to resolve...</em> đồng bộ việc sinh chữ với đầu vào. (20 từ, trả lời đoạn 3)</span></li>
<li><b>I4.4</b> <span><em>During training,</em> căn theo cụm từ và phạt việc nhìn trước. (22 từ)</span></li>
<li><b>I4.5</b> <span><em>During inference,</em> model không đoán trước tương lai, mà viết ra khi attention tới token mới nhất đã giảm. (29 từ)</span></li>
<li><b>I4.6</b> <span>Dẫn vào danh sách đóng góp. (6 từ)</span></li>
</ul>

**Mạch của đoạn.** Mỗi đoạn vấn đề ở trên có một câu trả lời ở đây:

| Vấn đề | Câu trả lời |
|---|---|
| đoạn 2: các bước rời rạc | I4.2: một model duy nhất |
| đoạn 3: viết lệch vì lịch chờ cố định | I4.3: điều chỉnh lúc viết theo đầu vào |

Thứ tự được giữ nguyên: vấn đề nào nêu trước thì trả lời trước.

**1. Giải thích bằng cách đối chiếu.** I4.5 có dạng *rather than [cách cũ], the model [cách mới]*. Câu này cho biết cùng lúc điều phương pháp **không** làm (đoán trước tương lai) và điều nó **làm** (viết ra khi đã hết chú ý tới chữ mới nhất). Với một ý tưởng lạ, nói nó khác cách quen thuộc ở đâu thường dễ hiểu hơn là mô tả từ đầu.

**2. Dùng lại đặc điểm đã nêu.** I4.5 mở đầu bằng việc nhắc lại rằng bài toán đi một chiều, tức nửa dễ của I3.3. Đặc điểm nêu ở đoạn 3 tới đây mới được dùng.

**3. Chỗ chưa rõ: hai cách chia trong một đoạn.** I4.2 và I4.3 chia theo *First, Second*. I4.4 và I4.5 lại chia theo *training, inference*. Dễ tưởng có bốn phần ngang hàng, trong khi hai câu sau chỉ giải thích chi tiết cho I4.3. Thêm *Concretely,* ở đầu I4.4 là đủ để báo rằng đây là phần chi tiết.

<span class="mau">Mẫu</span> Rather than [old behaviour], the model [new behaviour] once [condition].
{ .dongmau }

<span class="mau ap">Áp dụng</span> Rather than summarizing at fixed intervals, LiveMinutes writes a note once a second speaker agrees.
{ .dongmau }

### Đóng góp { #dong-gop }

[Mở trang 2 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=2)

<ul class="mach">
<li><b>1</b> <span><em>Monotonic Latency-Aware Training:</em> cách huấn luyện, gồm căn theo cụm từ và phạt nhìn trước. (48 từ)</span></li>
<li><b>2</b> <span><em>Dynamic Weak-Attention Emission Policy:</em> quy tắc viết ra khi attention yếu đi. (47 từ)</span></li>
<li><b>3</b> <span><em>Comprehensive Evaluation:</em> tiếng Việt, tiếng Anh, hai backbone, dữ liệu ASR thật. (78 từ)</span></li>
</ul>

**1. Hai gạch về phương pháp có đủ ba phần:** tên in đậm, làm gì, vì sao có ích. Phần thứ ba dễ bị quên. So hai cách viết:

> **Thiếu:** We introduce a confirmation detector.
>
> **Đủ:** **Confirmation detector:** we hold each proposal until a second speaker agrees, which cuts false notes by 40%.

**2. Gạch thứ nhất kết bằng ba động từ, mỗi động từ một tác dụng** (*removes, reduces, biases*). Các động từ cùng dạng nên dễ đọc, và mỗi tác dụng có thể kiểm chứng bằng một thí nghiệm.

**3. Chỗ chưa gọn.** Danh sách dài 173 từ, gần một phần ba introduction. Gạch thứ ba kể nhiều thí nghiệm và có thể rút còn một nửa. Danh sách đóng góp là chỗ người đọc lướt qua, nên mỗi gạch khoảng 25-40 từ là vừa.

## Điều nên học từ bài này { #rut-ra }

1. **Mô tả trước, đặt tên sau.** Khi bài toán chưa có tên, đặt tên cho nó là một phần của lập luận.
2. **Tìm một câu "dễ ở chỗ này, khó ở chỗ kia".** Nửa khó dùng để phê bình cách cũ, nửa dễ dùng để dẫn tới cách mới.
3. **Phê bình sự không phù hợp, không phê bình chất lượng.** *Optimized for* rồi mới *When applied to*.
4. **Dùng cặp từ trái nghĩa** cho cách cũ và cách mới: *fixed* và *dynamic*, *strong* và *weak*.
5. **Ghi rõ con số so với cái gì,** và ghi *relative* khi là mức giảm tương đối.

## Câu hỏi ôn tập { #on-tap }

??? question "Vì sao tên bài toán xuất hiện ở câu thứ tư mà không phải câu đầu?"
    Tên này do bài đặt ra nên chưa ai biết nó. Ba câu đầu mô tả các loại lỗi trước, để khi cái tên xuất hiện thì đã rõ nó chỉ điều gì.

??? question "Hai nửa của câu I3.3 được dùng ở đâu?"
    Nửa khó (một chữ ra ứng với nhiều chữ vào) dùng ngay ở I3.4 để giải thích vì sao lịch chờ cố định bị lệch. Nửa dễ (đi một chiều) dùng ở I4.5 để giải thích vì sao model không cần đoán trước tương lai.

??? question "Câu *achieving 1.58× inference throughput* thiếu thông tin gì? Thử sửa lại."
    Thiếu mức so sánh. Một cách sửa: *Caching makes our model 1.58× faster than the same model without it.*
