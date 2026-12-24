# Text Refinement

[Paper trên arXiv](https://arxiv.org/abs/2612.05245) · EACL 2027 · abstract 8 câu, introduction 4 đoạn

Tên đầy đủ: *Adaptive Synchronous Text Stream Refinement via Monotonic Latency-Aware Training*.

**Bài toán.** Chữ sinh ra theo thời gian thực, từ máy nhận dạng giọng nói hoặc từ người đang gõ, thường có nhiều lỗi cùng lúc: thiếu dấu câu, sai chính tả, số viết bằng chữ. Bài này sửa các lỗi đó ngay khi văn bản còn đang được sinh ra.

**Quan hệ với bài trước.** Bài này nối tiếp [Streaming ITN](streaming-itn.md) và trích dẫn bài đó. Trang [Hai cách viết cùng một lập luận](../viet-lai.md) đặt hai introduction cạnh nhau.

## Lập luận chính { #lap-luan }

| | Chạy streaming | Không bị giới hạn bởi luật viết tay | Đầu ra căn đúng với đầu vào |
|---|:-:|:-:|:-:|
| Gán nhãn + luật viết tay | có | **không** | bài không nêu là hạn chế |
| Model dịch đồng thời | có | có | **không**, bị lệch |
| Bài này | có | có | có |

Điểm khác với bài ITN nằm ở cột cuối. Vấn đề của nhóm thứ hai được gọi tên cụ thể: decoder bị lệch so với đầu vào, và lệch thì sinh ra hallucination.

## Abstract

??? quote "Đọc cả abstract"
    Incremental text streams from real-time applications such as streaming automatic speech recognition (ASR), translation, and live writing assistants frequently suffer from compounding corruptions, including formatting omissions, casing errors, and diverse typographical or acoustic noise. Prior streaming post-processing methods remain fragmented, relying on rule-based tagger-transducer cascades that scale poorly and cannot execute complex, multi-word structural rewrites. Meanwhile, simultaneous sequence generation models are optimized for cross-lingual reordering. When applied to monotonic intra-lingual refinement, their fixed positional schedules (e.g., wait-*k*) suffer from tokenization asymmetry, resulting in severe decoder misalignment and hallucinations. In this work, we present an end-to-end seq2seq framework for synchronous text stream refinement, introducing (1) adaptive phrase-aligned mixup training with stochastic cross-attention masking to mitigate misalignment hallucinations; (2) a forced latency penalty loss regularizing the decoder toward monotonic alignment; and (3) a dynamic emission policy leveraging weak cross-attention to newly arrived frontier tokens. Evaluated on Vietnamese, our model narrows the gap to offline quality while dominating all simultaneous generation baselines across all latency budgets, achieving 1.58× inference throughput via fully cached, batched execution. Additional experiments with an alternative backbone and an English benchmark confirm this robust quality-latency behavior, while evaluation on real ASR transcripts yields a 12.1% relative reduction in word error rate. Our code is available at https://github.com/khanld/text-stream-refinement

--8<-- "nhip-refine-abstract.html"

Câu ngắn nhất về nội dung là A3 (10 từ), nằm ngay chỗ chuyển từ nhóm thứ nhất sang nhóm thứ hai. Câu dài nhất là A5 (54 từ), liệt kê ba phần của phương pháp.

<div class="cau" markdown>

**A1** Vấn đề, kèm nơi xảy ra và loại lỗi <small>34 từ</small>
{ .nhan #a1 }

> Incremental text streams from real-time applications such as streaming automatic speech recognition (ASR), translation, and live writing assistants ==frequently suffer from compounding corruptions, including== formatting omissions, casing errors, and diverse typographical or acoustic noise.

Câu mở đầu đi thẳng vào vấn đề. Nó có hai danh sách: chữ này đến từ đâu, và lỗi gồm những gì. *Compounding* cho biết các lỗi chồng lên nhau, nên xử lý riêng từng loại sẽ không đủ. A2 sẽ dùng điều này.

<span class="mau">Mẫu</span> [Data] from [applications] frequently suffers from [problem], including [type 1], [type 2], and [type 3].
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Nhóm thứ nhất <small>21 từ</small>
{ .nhan #a2 }

> Prior streaming post-processing methods ==remain fragmented, relying on== rule-based tagger-transducer cascades that ==scale poorly and cannot== execute complex, multi-word structural rewrites.

*Fragmented* trả lời *compounding* ở A1: lỗi chồng lên nhau mà cách sửa thì rời rạc. Sau đó là hai hạn chế cụ thể, khó mở rộng và không viết lại được cụm nhiều từ.

</div>

<div class="cau" markdown>

**A3** Nhóm thứ hai được làm ra cho việc khác <small>10 từ</small>
{ .nhan #a3 }

> ==Meanwhile,== simultaneous sequence generation models are ==optimized for== cross-lingual reordering.

Câu này chưa phê bình. Nó chỉ nói các model kia được làm ra để đảo thứ tự từ giữa hai ngôn ngữ. Cách nói *optimized for* công bằng: công cụ tốt, nhưng cho việc khác.

</div>

<div class="cau" markdown>

**A4** Chuyện gì xảy ra khi dùng cho bài toán này <small>23 từ</small>
{ .nhan #a4 }

> ==When applied to== monotonic intra-lingual refinement, their fixed positional schedules (e.g., wait-*k*) ==suffer from== tokenization asymmetry, ==resulting in== severe decoder misalignment and hallucinations.

Câu này là một chuỗi nhân quả đầy đủ:

> lịch chờ cố định → số token hai bên không đều → decoder lệch → hallucination

Tách A3 và A4 thành hai câu giúp mỗi câu chỉ mang một ý: A3 nói họ tối ưu cho gì, A4 nói vì sao không hợp. Gộp lại sẽ thành một câu hơn 30 từ.

*Tokenization asymmetry* là thuật ngữ khó nhất ở đây và abstract không giải thích. Introduction có nói rõ ở [I3.3](#i3): một token đầu ra có thể ứng với cả cụm nhiều từ đầu vào.

<span class="mau">Mẫu</span> [Methods] are optimized for [their task]. When applied to [our task], their [component] suffers from [cause], resulting in [symptom].
{ .dongmau }

</div>

<div class="cau" markdown>

**A5** Đề xuất và ba phần <small>54 từ</small>
{ .nhan #a5 }

> In this work, we present an end-to-end seq2seq framework for synchronous text stream refinement, introducing ==(1)== adaptive phrase-aligned mixup training with stochastic cross-attention masking ==to mitigate misalignment hallucinations==; ==(2)== a forced latency penalty loss ==regularizing== the decoder ==toward monotonic alignment==; and ==(3)== a dynamic emission policy ==leveraging weak cross-attention== to newly arrived frontier tokens.

Câu dài, nhưng được đánh số và mỗi phần đều có tác dụng đi kèm. Từ khóa của A4 được dùng lại:

| Vấn đề ở A4 | Phần đáp lại ở A5 |
|---|---|
| *misalignment*, *hallucinations* | (1) *mitigate misalignment hallucinations* |
| *monotonic* refinement | (2) *toward monotonic alignment* |
| *fixed* positional schedules | (3) *dynamic* emission policy |

Cặp *fixed* và *dynamic* cho thấy phần (3) thay đúng thứ bị chê.

Phần (3) là ý tưởng hay nhất của bài nhưng khó hiểu nếu chỉ đọc abstract. Người đọc chưa biết vì sao attention *yếu* lại có ích. Xem [I4.5](#i4).

</div>

<div class="cau" markdown>

**A6** Kết quả chính <small>30 từ</small>
{ .nhan #a6 }

> Evaluated on Vietnamese, our model ==narrows the gap to offline quality while dominating== all simultaneous generation baselines ==across all latency budgets,== achieving 1.58× inference throughput via fully cached, batched execution.

Kết quả được đặt giữa hai mốc: mốc trên là bản offline, mốc dưới là các baseline cùng loại. *Narrows the gap* thừa nhận model chưa bằng bản offline.

*Across all latency budgets* nói về cả dải cấu hình thay vì một điểm đẹp nhất. Với bài toán có đánh đổi giữa chất lượng và độ trễ, đây là cách nói thuyết phục hơn.

**Con số cần thêm mốc so sánh.** 1.58× đứng ngay sau *baselines*, nên dễ hiểu là nhanh hơn các baseline. Theo Bảng 1 của paper, đây là mức tăng so với *chính model này khi không dùng cache*.

</div>

<div class="cau" markdown>

**A7** Kiểm chứng thêm <small>30 từ</small>
{ .nhan #a7 }

> ==Additional experiments== with an alternative backbone and an English benchmark ==confirm== this robust quality-latency behavior, while evaluation on ==real ASR transcripts== yields a ==12.1% relative== reduction in word error rate.

Câu này trả lời ba nghi ngờ thường gặp: có phụ thuộc vào một model không, có chỉ đúng cho tiếng Việt không, có chạy được trên dữ liệu thật không.

Từ *relative* đứng cạnh 12.1% là chi tiết đáng học. Thân bài cho cả hai số: WER từ 22.37% xuống 19.67%, tức giảm 2.70 điểm. Nếu bỏ chữ *relative*, con số sẽ gây hiểu nhầm.

</div>

<div class="cau" markdown>

**A8** Mã nguồn <small>6 từ</small>
{ .nhan #a8 }

> Our code is available at https://github.com/khanld/text-stream-refinement

Một câu ngắn, đặt cuối, không thêm lời quảng cáo.

</div>

## Introduction

--8<-- "nhip-refine-intro.html"

| Đoạn | Việc của đoạn |
|---|---|
| [1](#i1) | Mô tả các loại lỗi, rồi đặt tên cho bài toán |
| [2](#i2) | Nhóm phương pháp thứ nhất |
| [3](#i3) | Nhóm phương pháp thứ hai và đặc điểm riêng của bài toán |
| [4](#i4) | Cách giải |
| [Đóng góp](#dong-gop) | Ba gạch đầu dòng |

Bài này chỉ có bản PDF trên arXiv, nên các nút bên dưới mở đúng trang PDF.

### Đoạn 1: Đặt tên cho bài toán { #i1 }

[Mở trang 1 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=1)

<ul class="mach">
<li><b>I1.1</b> <span>Nhận dạng giọng nói, dịch đồng thời, phụ đề trực tiếp đều sinh ra chữ từng phần một. (29 từ)</span></li>
<li><b>I1.2</b> <span>Bốn nhóm lỗi, liệt kê sau dấu hai chấm. (36 từ)</span></li>
<li><b>I1.3</b> <span>Tiếng Việt còn thêm lỗi do giọng vùng miền, ví dụ <em>d↔gi</em>, <em>s↔x</em>. (26 từ)</span></li>
<li><b>I1.4</b> <span><em>We define...</em> Gọi việc sửa tất cả các lỗi này là <em>synchronous text stream refinement</em>. (18 từ)</span></li>
</ul>

**Gom nhiều lỗi vào một tên.** Ba câu đầu kể nhiều loại lỗi rời nhau. I1.4 đặt cho chúng một tên chung. Từ lúc đó, các phương pháp chỉ sửa một loại lỗi hiện ra là chưa đủ, dù bài chưa phê bình phương pháp nào.

Việc đặt tên ở đây có tác dụng lập luận. Nó quyết định phạm vi mà các phương pháp trước sẽ được đem ra so.

**Ví dụ cụ thể cho người không biết tiếng Việt.** Hai cặp *d↔gi*, *s↔x* rất ngắn nhưng cho thấy lỗi có quy luật và gắn với phát âm.

<span class="mau">Mẫu</span> These [inputs] show [problem]: [type 1], [type 2], and [type 3]. We define the task of [fixing all of them] as [name].
{ .dongmau }

**Có thể gọn hơn:** I1.2 kể khoảng mười loại lỗi trong một câu. Bốn nhóm, mỗi nhóm một ví dụ, là đủ cho introduction. Danh sách đầy đủ đã có ở phụ lục.

### Đoạn 2: Nhóm thứ nhất { #i2 }

[Mở trang 1 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=1)

<ul class="mach">
<li><b>I2.1</b> <span>Các công trình trước xử lý lỗi <em>tách rời</em> và <em>offline</em>. (10 từ, câu chủ đề)</span></li>
<li><b>I2.2</b> <span>Bốn loại model chuyên biệt đều cần có đủ cả câu. (17 từ)</span></li>
<li><b>I2.3</b> <span><em>Conversely,</em> hệ thống streaming thì dùng gán nhãn kết hợp luật. (10 từ)</span></li>
<li><b>I2.4</b> <span><em>However,</em> dựa vào luật làm giảm ba khả năng: mở rộng, viết lại cụm phức tạp, sửa lỗi nặng. (19 từ)</span></li>
</ul>

**Câu chủ đề nêu hai lỗi, các câu sau chứng minh.** I2.1 chỉ có 10 từ nhưng chứa cả hai nhận xét. I2.2 làm bằng chứng cho cả hai: mỗi model một việc (*tách rời*), cần cả câu (*offline*). Sau đó I2.3 và I2.4 xử lý ngoại lệ là các hệ thống không offline.

Đoạn này dài 56 từ và đã đủ cho nhóm thứ nhất. Đây là mẫu tốt cho phần tóm tắt công trình trước khi bài có mục Related Work riêng.

### Đoạn 3: Đặc điểm riêng của bài toán { #i3 }

[Mở trang 1](https://arxiv.org/pdf/2612.05245v1#page=1) và [trang 2 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=2)

<ul class="mach">
<li><b>I3.1</b> <span><em>A natural alternative...</em> Lấy model dịch đồng thời (SiMT) dùng cho bài toán này. (15 từ)</span></li>
<li><b>I3.2</b> <span><em>However,</em> SiMT được tối ưu để đảo thứ tự từ, nên chú ý <em>mạnh</em> tới các token sắp tới. (18 từ)</span></li>
<li><b>I3.3</b> <span>Bài toán này <em>khác về bản chất</em>: đi một chiều từ trái sang phải, nhưng một token đầu ra có thể ứng với nhiều từ đầu vào. (24 từ)</span></li>
<li><b>I3.4</b> <span><em>Consequently,</em> chờ một số bước cố định sẽ làm decoder lệch và sinh hallucination. (15 từ)</span></li>
<li><b>I3.5</b> <span><em>While...</em> Streaming ITN gần đây đạt kết quả tốt, nhưng chỉ giải ITN. (40 từ)</span></li>
</ul>

Đoạn này đáng học nhất trong bài.

**Nói hộ câu hỏi của người đọc.** *A natural alternative* thừa nhận rằng ý tưởng dùng SiMT là hợp lý. Sau đó bài mới giải thích vì sao nó không ổn.

**Một câu nêu hai đặc điểm trái chiều.** I3.3 dùng dấu hai chấm và từ *yet*. Vế đầu là điều thuận lợi (một chiều), vế sau là điều khó (số token không đều). Hai đặc điểm có hai việc khác nhau:

- phần **không đều** giải thích vì sao cách cũ hỏng, ngay ở I3.4;
- phần **một chiều** mở đường cho cách mới, ở I4.5.

**Từ *strong* được cài trước.** Ở I3.2, bản gốc in nghiêng chữ *strong* khi nói về attention của SiMT. Tới phần đóng góp, phương pháp của bài dùng *weak* attention. Người đọc gặp hai từ này sẽ thấy ý tưởng của bài đi ngược với cách quen thuộc.

**Phân biệt với bài trước của chính nhóm.** I3.5 ghi nhận đầy đủ kết quả của Streaming ITN, rồi nói phạm vi của nó hẹp hơn. Cách viết giống hệt khi nói về công trình của người khác. Câu này dài 40 từ và có thể tách làm hai.

<span class="mau">Mẫu</span> A natural alternative is [existing method]. However, it is optimized for [other task]. [Our task] is different: it is [easy property] yet [hard property]. Consequently, [method] fails by [symptom].
{ .dongmau }

### Đoạn 4: Cách giải { #i4 }

[Mở trang 2 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=2)

<ul class="mach">
<li><b>I4.1</b> <span><em>To overcome...</em> Đề xuất một framework end-to-end cho bài toán vừa đặt tên. (15 từ)</span></li>
<li><b>I4.2</b> <span><em>First,</em> thay các bước rời rạc bằng một model duy nhất. (17 từ, đáp lại đoạn 2)</span></li>
<li><b>I4.3</b> <span><em>Second, to resolve...</em> đồng bộ việc sinh chữ với đầu vào. (20 từ, đáp lại đoạn 3)</span></li>
<li><b>I4.4</b> <span><em>During training,</em> căn theo cụm từ và phạt việc nhìn trước. (22 từ)</span></li>
<li><b>I4.5</b> <span><em>During inference,</em> model không đoán trước tương lai, mà viết ra khi attention tới token mới nhất đã giảm. (29 từ)</span></li>
<li><b>I4.6</b> <span>Dẫn vào danh sách đóng góp. (6 từ)</span></li>
</ul>

**Mỗi đoạn vấn đề có một câu trả lời.** I4.2 trả lời đoạn 2 (rời rạc), I4.3 trả lời đoạn 3 (bị lệch).

**I4.5 giải thích ý tưởng bằng cách đối chiếu.** Cấu trúc *rather than [cách cũ], the model [cách mới]* cho biết cả hai cùng lúc. Người đọc hiểu được cơ chế trước khi xem công thức: khi model không còn chú ý nhiều tới chữ vừa đến, nghĩa là nó đã có đủ thông tin để viết.

**Hai cách chia trong một đoạn.** I4.2 và I4.3 chia theo *First, Second*. I4.4 và I4.5 chia theo *training, inference*. Hai câu sau thật ra giải thích chi tiết cho I4.3. Một cụm nối như *Concretely* ở đầu I4.4 sẽ làm rõ điều này.

### Đóng góp { #dong-gop }

[Mở trang 2 của bản gốc](https://arxiv.org/pdf/2612.05245v1#page=2)

<ul class="mach">
<li><b>1</b> <span><em>Monotonic Latency-Aware Training:</em> cách huấn luyện, gồm căn theo cụm từ và phạt nhìn trước. (48 từ)</span></li>
<li><b>2</b> <span><em>Dynamic Weak-Attention Emission Policy:</em> quy tắc viết ra khi attention yếu đi. (47 từ)</span></li>
<li><b>3</b> <span><em>Comprehensive Evaluation:</em> tiếng Việt, tiếng Anh, hai backbone, dữ liệu ASR thật. (78 từ)</span></li>
</ul>

**Mỗi gạch có ba phần:** tên in đậm, làm gì, vì sao có ích. Gạch thứ nhất kết bằng một câu có ba động từ (*removes, reduces, biases*), mỗi động từ một tác dụng. Gạch thứ hai mở phần giải thích bằng *Since*, đưa đặc điểm của bài toán lên trước rồi mới nói thiết kế.

**Đổi lại, danh sách dài 173 từ,** bằng gần một phần ba introduction. Gạch thứ ba kể nhiều thí nghiệm và có thể rút còn một nửa.

## Điều nên học từ bài này

1. Đặt tên cho bài toán trước khi nói về các phương pháp đã có.
2. Tìm một câu nêu đặc điểm riêng của bài toán, theo dạng *dễ ở chỗ này nhưng khó ở chỗ kia*.
3. Dùng từ trái nghĩa cho cách cũ và cách mới: *fixed* với *dynamic*, *strong* với *weak*.
4. Ghi *relative* khi con số là mức giảm tương đối.
