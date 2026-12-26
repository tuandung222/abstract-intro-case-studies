# ViP-VL

[Paper trên arXiv](https://arxiv.org/abs/2606.10360) · Interspeech 2026 · abstract 4 câu, introduction 5 đoạn

Bài này khác loại với ba bài kia. Nó **công bố một model** để người khác dùng, thay vì đề xuất một phương pháp cho một bài toán cũ. Loại bài khác thì cách mở đầu và cách nêu khoảng trống cũng khác. Phần nên học nhất là [đoạn 4 của introduction](#i4), nơi khoảng trống được nêu trong đúng ba câu.

!!! tip "Bài này được dựng lên từ kết quả như thế nào?"
    Trang này phân tích các câu **đã viết**. Trang [tình huống](../tinh-huong/vip-vl.md) đi trước một bước: giả sử bạn chỉ có bảng kết quả, làm sao chọn được điều để nói và viết ra những câu này?

## Hiểu nhanh bài toán { #bai-toan }

Muốn máy hiểu tiếng nói, người ta thường cho model nghe rất nhiều âm thanh **chưa có ai ghi lời**, để nó tự học các đặc điểm chung của tiếng nói. Sau đó chỉ cần một ít dữ liệu có lời để dạy việc cụ thể. Cách học này gọi là *self-supervised learning* (SSL).

ViP-VL là một model như vậy cho tiếng Việt. Nó nén chuỗi âm thanh lại 8 lần theo thời gian để chạy nhanh. Nén mạnh thì dễ mất các âm rất ngắn, và bài tìm cách nén mà vẫn giữ chất lượng.

## Lập luận chính { #lap-luan }

Introduction có hai khoảng trống nối tiếp nhau:

| | Khoảng trống | Câu trả lời của bài |
|---|---|---|
| **Về kỹ thuật** (đoạn 2, 3) | Nén 8 lần thì nhanh nhưng mất chi tiết. Chưa ai rõ kết quả tốt nhờ thiết kế hay nhờ nhiều dữ liệu | Tìm ra điều kiện để nén 8 lần mà vẫn tốt |
| **Về tiếng Việt** (đoạn 4) | Có model nhưng chậm. Có model học từ rất nhiều dữ liệu nhưng không công bố | Model gọn, có công bố |

Khoảng trống thứ hai dễ hiểu với mọi người đọc. Khoảng trống thứ nhất cần kiến thức chuyên ngành. Bài đặt cái khó trước, cái dễ sau. Nếu bạn viết cho người đọc rộng hơn, thử đổi lại thứ tự này.

## Abstract { #abstract }

??? quote "Đọc cả abstract"
    We present ViP-VL, an efficient Vietnamese Self-supervised speech Pretraining model leveraging Vector-quantization Learning. To bridge the gap between high-resolution audio and efficient processing, ViP-VL incorporates Acoustic Stacking and Receptive Field Alignment to enable a synchronized 8x subsampling rate within the ChunkFormer architecture, while further enhancing representation robustness through a specialized Mask Selection Strategy during pretraining on the BEST-RQ framework. Pretrained on 17,000 hours of unlabeled Vietnamese speech, our model establishes new state-of-the-art results across four major downstream tasks: Automatic Speech Recognition, Speech Emotion Recognition, Dialect Classification, and Speaker Verification. To facilitate future research and the development of high-performance Vietnamese speech technologies, we publicly release our pretrained weights and implementation at github.com/khanld/chunkformer.

--8<-- "nhip-vip-abstract.html"

| Câu | Nhiệm vụ | So với bài ITN |
|---|---|---|
| A1 | nói model là gì | bài ITN mở bằng bài toán |
| A2 | phương pháp, kèm nửa câu về khó khăn | bài ITN dành hai câu cho hạn chế của cách cũ |
| A3 | dữ liệu và kết quả | tương tự |
| A4 | công bố | bài ITN không có |

**Vì sao thứ tự khác?** Người đọc một bài công bố model thường đang tìm model để dùng. Họ hỏi: đây là model gì, cho ngôn ngữ nào, tốt cỡ nào, tải ở đâu. Bốn câu trả lời đúng bốn câu hỏi đó. Với bài đề xuất phương pháp, người đọc hỏi *vì sao cần cách mới*, nên phải bắt đầu từ vấn đề.

<div class="cau" markdown>

**A1** Tên và loại model <small>13 từ</small>
{ .nhan #a1 }

> ==We present== ViP-VL, an ==efficient Vietnamese== Self-supervised speech Pretraining model leveraging Vector-quantization Learning.

**Câu này nói gì.** Giới thiệu ViP-VL, một model tiếng nói cho tiếng Việt, gọn nhẹ, học theo kiểu tự giám sát.

**Nhiệm vụ.** Nói ngay sản phẩm là gì.

**Viết như thế nào.** Chỉ 13 từ mà trả lời bốn câu hỏi:

| Câu hỏi | Trong câu |
|---|---|
| Tên gì? | *ViP-VL* |
| Loại gì? | *Self-supervised speech Pretraining model* |
| Cho ai, có gì hay? | *efficient Vietnamese* |
| Dựa trên kỹ thuật nào? | *Vector-quantization Learning* |

Hai tính từ **efficient** và **Vietnamese** được chọn có lý do. Introduction sẽ nêu hai điều còn thiếu: model đủ nhanh, và model tiếng Việt được công bố. Mỗi tính từ ứng với một điều.

*We present* hợp với một sản phẩm hoàn chỉnh: model, bộ dữ liệu, công cụ. *We propose* hợp với một ý tưởng hoặc phương pháp.

<span class="mau">Mẫu</span> We present [NAME], an [quality] [scope] [type of model] built on [technique].
{ .dongmau }

<span class="mau ap">Áp dụng</span> We present LiveMinutes, an efficient live note-taker for Vietnamese meetings built on a pretrained language model.
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Phương pháp <small>46 từ</small>
{ .nhan #a2 }

> ==To bridge the gap between== high-resolution audio and efficient processing, ViP-VL incorporates Acoustic Stacking and Receptive Field Alignment ==to enable== a synchronized 8x subsampling rate within the ChunkFormer architecture, ==while further== enhancing representation robustness through a specialized Mask Selection Strategy during pretraining on the BEST-RQ framework.

**Câu này nói gì.** Để vừa giữ được âm thanh chi tiết vừa xử lý nhanh, ViP-VL dùng hai kỹ thuật giúp nén 8 lần, và thêm một cách chọn phần âm thanh bị che khi huấn luyện.

**Nhiệm vụ.** Mô tả phương pháp.

**Chỗ tốt: cụm mở đầu.** *To bridge the gap between high-resolution audio and efficient processing* nêu hai mong muốn mâu thuẫn nhau: muốn chi tiết thì phải giữ nhiều dữ liệu, muốn nhanh thì phải bớt đi. Chỉ một cụm đã nói được vì sao bài toán khó. Khi bài toán của bạn có hai mục tiêu trái nhau, khuôn *To bridge the gap between A and B* rất tiện.

**Chỗ chưa tốt: phần còn lại.** Câu dài 46 từ và có **năm tên riêng**:

| Tên | Là gì | Của ai |
|---|---|---|
| *Acoustic Stacking* | ghép các khung âm thanh liền nhau | bài này điều chỉnh |
| *Receptive Field Alignment* | canh cho phần ghép khớp với phần model nhìn thấy | bài này |
| *ChunkFormer* | kiến trúc model | có sẵn từ bài khác |
| *Mask Selection Strategy* | cách chọn phần âm thanh để che | bài này |
| *BEST-RQ* | cách huấn luyện | có sẵn từ bài khác |

Câu gốc không cho biết tên nào là mới, tên nào là có sẵn. Đây là thông tin người đọc cần nhất ở câu phương pháp, vì họ muốn biết bài **đóng góp** gì.

So với A5 của [Text Refinement](text-refinement.md#a5): câu kia dài 54 từ nhưng có đánh số, và hai phần đầu nói rõ dùng để làm gì. Vì vậy nó dễ theo hơn dù dài hơn. Câu dài vẫn theo được nếu mỗi phần có ranh giới rõ.

Có [bản viết lại](#goi-y) ở dưới.

</div>

<div class="cau" markdown>

**A3** Quy mô và kết quả <small>30 từ</small>
{ .nhan #a3 }

> ==Pretrained on 17,000 hours== of unlabeled Vietnamese speech, our model establishes new state-of-the-art results across ==four major downstream tasks:== Automatic Speech Recognition, Speech Emotion Recognition, Dialect Classification, and Speaker Verification.

**Câu này nói gì.** Model học từ 17 nghìn giờ âm thanh tiếng Việt chưa ghi lời, và đạt kết quả tốt nhất từ trước tới nay trên bốn bài toán.

**Nhiệm vụ.** Nêu quy mô và kết quả.

**Viết như thế nào.** *Pretrained on 17,000 hours* là một cụm phân từ đặt ở đầu câu. Nhờ vậy quy mô dữ liệu được nói xong trong bốn từ, mệnh đề chính dành cho kết quả. Chủ ngữ ẩn của *Pretrained* phải trùng với chủ ngữ của mệnh đề chính, ở đây là *our model*. Viết *Pretrained on 17,000 hours, experiments show...* là sai, vì thí nghiệm không được huấn luyện.

Sau dấu hai chấm là tên bốn bài toán. Viết *four major downstream tasks* rồi dừng thì chưa rõ là bốn bài toán nào. Kể tên ra chỉ tốn thêm 11 từ và cho biết ngay phạm vi.

**Cần cẩn thận với *state-of-the-art*.** Cụm này nghĩa là "tốt nhất hiện nay". Đối chiếu với các bảng trong bài:

- **Nhận dạng giọng nói (Bảng 3):** tỉ lệ sai **trung bình** thấp nhất (13.76%), nhưng chỉ đứng đầu ở một trong năm tập kiểm tra.
- **Nhận diện người nói (Bảng 5):** đứng đầu theo thước đo EER (3.639%), đứng thứ hai theo minDCF (0.518 so với 0.504).

Vậy câu này đúng theo **một** thước đo cho mỗi bài toán. Số liệu có đủ trong thân bài, nhưng abstract không nói rõ. Cách viết chính xác hơn là gọi tên thước đo: *the lowest average word error rate*.

<span class="mau">Mẫu</span> Pretrained on [amount] of [data], our model achieves [result with metric] on [number] tasks: [task 1], [task 2], and [task 3].
{ .dongmau }

</div>

<div class="cau" markdown>

**A4** Công bố <small>22 từ</small>
{ .nhan #a4 }

> ==To facilitate== future research and the development of high-performance Vietnamese speech technologies, ==we publicly release== our pretrained weights and implementation at github.com/khanld/chunkformer.

**Câu này nói gì.** Nhóm tác giả công bố trọng số của model và mã nguồn.

**Nhiệm vụ.** Với loại bài này, việc công bố là một **đóng góp thật sự**. Đoạn 4 của introduction sẽ nói một model tiếng Việt học từ 70 nghìn giờ âm thanh không được công bố. A4 trả lời đúng điểm đó.

**Viết như thế nào.** Câu nêu mục đích trước (*To facilitate future research...*), hành động sau (*we publicly release*). Phần mục đích khá chung và dài 12 từ, có thể bỏ bớt. Phần quan trọng là nói **rõ công bố những gì**: *pretrained weights and implementation*. Nếu chỉ viết *we release our model* thì không rõ mã huấn luyện có được công bố hay không.

</div>

### Gợi ý viết lại A2 { #goi-y }

Do repo này viết, nội dung lấy từ mục 2 của paper:

> <b class="so">A2a</b> Compressing speech 8 times in time makes a model fast, but it can blur short sounds, and one compressed frame may mix hidden and visible input.
>
> <b class="so">A2b</b> ViP-VL fixes this by stacking input frames to match what each compressed frame covers, and by treating a compressed frame as hidden only when at least 80% of its input frames are hidden.
>
> <b class="so">A2c</b> It builds on two existing components, the BEST-RQ objective and the ChunkFormer encoder.

**Đổi gì.** Ba câu, mỗi câu một nhiệm vụ: khó khăn, cách giải, phần có sẵn. Ba tên kỹ thuật mới được thay bằng lời mô tả. Hai tên còn lại được nói rõ là **có sẵn** (*existing components*).

**Đổi lại.** Tổng số từ tăng từ 46 lên gần 70. Nếu bị giới hạn số từ, giữ A2a và A2b, chuyển A2c vào introduction.

## Introduction { #introduction }

--8<-- "nhip-vip-intro.html"

| Đoạn | Tiêu đề in đậm trong bài | Nhiệm vụ |
|---|---|---|
| [1](#i1) | (không có) | SSL là gì, vì sao hợp với tiếng Việt |
| [2](#i2) | *Speech SSL* | tóm tắt cả lĩnh vực, dừng ở phương pháp sẽ dùng |
| [3](#i3) | (không có) | đánh đổi giữa tốc độ và chi tiết |
| [4](#i4) | *Vietnamese Speech SSL* | khoảng trống cho tiếng Việt |
| [5](#i5) | *Contributions* | phát hiện, phương pháp, kết quả |

Bài không có mục Related Work, nên introduction làm luôn việc này. Tác giả đặt **tiêu đề in đậm ngay đầu đoạn** để chia 561 từ thành các phần dễ tìm. Cách này hợp với bài hội nghị ngắn, nơi không đủ chỗ cho tiêu đề riêng một dòng.

### Đoạn 1: Bối cảnh { #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2606.10360v2#S1.p1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I1.1</b> <span>SSL gần đây giúp xử lý tiếng nói tiến bộ nhiều. (11 từ)</span></li>
<li><b>I1.2</b> <span>Học từ dữ liệu chưa có nhãn, sau đó tinh chỉnh. (26 từ)</span></li>
<li><b>I1.3</b> <span>Cách này có lợi cho ngôn ngữ ít dữ liệu như tiếng Việt. (31 từ)</span></li>
</ul>

**Mạch của đoạn.** Ba câu đi từ rộng tới hẹp: kỹ thuật SSL đang tiến bộ → nó hoạt động ra sao → nó hợp với ngôn ngữ ít dữ liệu như tiếng Việt.

**1. Câu cuối trả lời "vì sao tiếng Việt?".** I1.3 nói SSL có ích khi dữ liệu có nhãn hiếm, và tiếng Việt thuộc trường hợp đó. Nhờ vậy việc chọn tiếng Việt có một lý do kỹ thuật.

**2. Chỗ còn chung chung.** Thử thay *Vietnamese* bằng *Thai* hay *Swahili*: cả đoạn vẫn đúng. Đó là dấu hiệu đoạn văn chưa nói gì riêng về bài toán của mình. Một con số sẽ sửa được: tiếng Việt có bao nhiêu giờ dữ liệu có nhãn, so với tiếng Anh?

Câu I1.1 thuộc kiểu mở bài *lĩnh vực X gần đây tiến bộ nhiều*. Kiểu này dễ viết nhất và cũng ít thông tin nhất. Nếu bị giới hạn số từ, đây là câu nên bỏ đầu tiên.

### Đoạn 2: Tóm tắt cả lĩnh vực trong một đoạn { #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2606.10360v2#S1.p2">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I2.1</b> <span>Có hai nhóm: contrastive và predictive. (11 từ)</span></li>
<li><b>I2.2</b> <span>Nhóm contrastive, đại diện là wav2vec 2.0. (24 từ)</span></li>
<li><b>I2.3</b> <span>Hai bản mở rộng của nhóm này. (19 từ)</span></li>
<li><b>I2.4</b> <span><em>In contrast,</em> nhóm predictive, mở đầu là HuBERT. (25 từ)</span></li>
<li><b>I2.5</b> <span>W2v-BERT kết hợp hai nhóm. (12 từ)</span></li>
<li><b>I2.6</b> <span>BEST-RQ làm gọn lại bằng cách bỏ bước phân cụm tốn kém. (16 từ)</span></li>
<li><b>I2.7</b> <span>Nhờ vậy, nó hợp với ngôn ngữ ít dữ liệu. (27 từ)</span></li>
<li><b>I2.8</b> <span><em>Nevertheless,</em> các bản cài đặt công khai không đạt kết quả như bài gốc. (26 từ)</span></li>
</ul>

**Mạch của đoạn.** Tác giả phải giới thiệu sáu phương pháp cho người chưa biết. Cách làm là đi theo hình phễu:

> cả lĩnh vực có hai nhóm → nhóm một → nhóm hai → một phương pháp gộp hai nhóm → một phương pháp rút gọn, và đây là phương pháp bài sẽ dùng

**1. Câu đầu cho biết có mấy nhóm.** I2.1 nói có hai nhóm và gọi tên cả hai. Các câu sau chỉ việc lần lượt nói về từng nhóm.

**2. Mỗi phương pháp một đặc điểm.** Bài không mô tả đầy đủ từng cái. Mỗi phương pháp chỉ được nhắc cùng **một** điểm khác biệt. Đây là mức vừa đủ cho introduction.

**3. Động từ cho biết các phương pháp liên quan với nhau ra sao.** So hai cách viết:

> **Danh sách:** W2v-BERT uses two losses. BEST-RQ uses random projection.
>
> **Có quan hệ:** W2v-BERT **unified** the two groups. BEST-RQ **simplified** the pipeline.

*Unified* (gộp lại) và *simplified* (rút gọn) kể được lĩnh vực đã đi từ đâu tới đâu. *Uses* thì không.

Một số động từ dùng được cho việc này: *extended* (mở rộng), *unified* (gộp), *simplified* (rút gọn), *replaced* (thay thế), *generalized* (tổng quát hóa).

**4. Kết đoạn bằng một khó khăn có thật.** Sau khi khen BEST-RQ, I2.8 nói rằng các bản cài đặt công khai không đạt kết quả như bài gốc. Ai từng chạy lại mã của người khác đều hiểu chuyện này. Nó cho bài một lý do thực tế để tìm hiểu lại phương pháp, và mở đường cho đoạn 3.

<span class="mau">Mẫu</span> [Field] falls into two groups: [A] and [B]. [Method 1] does [trait]. [Method 2] unified both by [trait]. [Method 3] simplified this with [trait]. Nevertheless, [practical problem].
{ .dongmau }

### Đoạn 3: Nhanh hơn thì mất gì, kể qua một con số { #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2606.10360v2#S1.p3">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I3.1</b> <span>SSL hiện nay tốn tính toán vì dùng khung 20ms. (26 từ)</span></li>
<li><b>I3.2</b> <span><em>While...</em> BEST-RQ dùng khung 40ms nhưng vẫn chưa đủ nhanh. (30 từ)</span></li>
<li><b>I3.3</b> <span>NEST nén 8 lần, thành khung 80ms, nên nhanh hơn nhiều. (22 từ)</span></li>
<li><b>I3.4</b> <span><em>However,</em> các công trình này ít kiểm chứng phương pháp mà dựa vào dữ liệu lớn. (17 từ)</span></li>
<li><b>I3.5</b> <span><em>Consequently,</em> không rõ kết quả tốt nhờ thiết kế hay nhờ dữ liệu. (15 từ)</span></li>
<li><b>I3.6</b> <span><em>While...</em> nén nhanh hơn, nhưng nén quá mức thì mất chi tiết âm thanh. (17 từ)</span></li>
<li><b>I3.7</b> <span>Khi đó model bỏ lỡ các âm ngắn và lỗi tăng lên. (25 từ)</span></li>
</ul>

**Mạch của đoạn.** Ba câu đầu nói các công trình trước đã nhanh dần lên. Hai câu giữa nêu một điều chưa ai làm rõ. Hai câu cuối nói nhanh hơn thì mất gì.

**1. Dùng một thước đo cho cả đoạn.** Tác giả không viết *A is fast, B is faster, C is the fastest*. Bài dùng độ dài khung âm thanh: **20ms → 40ms → 80ms**. Khung càng dài thì chuỗi càng ngắn và model càng nhanh. Không cần nhớ tên model vẫn thấy các công trình đang đi theo hướng nào.

Khi kể nhiều công trình, hãy tìm một con số mà công trình nào cũng có, rồi kể theo con số đó.

**2. Nói lợi ích trước, tác hại sau.** Nếu nén nhiều hơn thì nhanh hơn, sao không lên hẳn 160ms? I3.6 và I3.7 trả lời: nén quá mức thì mất các âm ngắn và lỗi tăng lên. Hai câu này cho thấy bài toán thật sự khó, vì không thể cứ kéo một phía mãi.

**3. Biến một lời phê bình thành câu hỏi nghiên cứu.** I3.4 nói các công trình kia dựa vào dữ liệu lớn mà ít kiểm chứng thiết kế. I3.5 đi tiếp: vậy *không rõ* kết quả tốt nhờ thiết kế hay nhờ dữ liệu. Câu hỏi đó trở thành việc bài sẽ làm: I5.1 nhận việc khảo sát, I5.2 nêu câu trả lời, mục 3.1 của paper đưa bằng chứng.

*It remains unclear whether A or B* là cách nêu khoảng trống rất hữu ích. Nó không nói ai sai, chỉ nói điều chưa ai biết.

**4. Một cụm có thể nhẹ hơn.** I3.4 dùng cụm *"brute force"* (chỉ dựa vào khối lượng lớn) khi nói về công trình của người khác. Bỏ cụm đó đi, ý phê bình vẫn đủ: họ chưa tách riêng ảnh hưởng của thiết kế và của dữ liệu. Tác giả của các bài đó có thể là reviewer của bạn.

<span class="mau">Mẫu</span> It remains unclear whether [improvement] comes from [factor A] or [factor B].
{ .dongmau }

### Đoạn 4: Khoảng trống trong ba câu { #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2606.10360v2#S1.p4">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I4.1</b> <span><em>While...</em> Model SSL tiếng Việt đầu tiên học từ 13 nghìn giờ âm thanh, nhưng chậm. (25 từ)</span></li>
<li><b>I4.2</b> <span>VietASR học từ 70 nghìn giờ, <em>nhưng</em> không công bố trọng số. (15 từ)</span></li>
<li><b>I4.3</b> <span><em>This leaves a critical gap:</em> chưa có model nào vừa nhẹ khi triển khai vừa công khai. (26 từ)</span></li>
</ul>

Đoạn này chỉ có 66 từ, và là đoạn dễ học theo nhất trong bốn bài. Mỗi câu một việc:

| Câu | Công trình | Điều đã làm được | Điều còn thiếu | Từ tương ứng ở I4.3 |
|---|---|---|---|---|
| I4.1 | model đầu tiên cho tiếng Việt | học từ 13 nghìn giờ | chạy chậm | *computationally optimized* |
| I4.2 | VietASR | học từ 70 nghìn giờ | không công bố trọng số | *publicly accessible* |
| I4.3 | chưa có ai | | cả hai | *both ... and ...* |

**1. Câu thứ ba cộng hai điều thiếu lại.** I4.1 thiếu tốc độ, I4.2 thiếu việc công bố. I4.3 nói lĩnh vực thiếu một model *vừa* nhanh *vừa* công khai. Mỗi vế của *both... and...* lấy từ đúng một câu phía trước. Câu kết luận không cần thêm thông tin nào ngoài hai câu trước.

**2. Hai con số chuẩn bị cho đoạn sau.** 13 nghìn giờ và 70 nghìn giờ cho biết các bài trước dùng bao nhiêu dữ liệu. Tới I5.4, khi bài nói mình dùng 17 nghìn giờ, đã có sẵn số để so: ít hơn VietASR khoảng bốn lần.

**3. Cụm *This leaves a critical gap:* báo thẳng.** Ở bài ITN, khoảng trống phải tự suy ra từ hai câu. Ở đây tác giả nói thẳng. Người mới viết nên theo cách này, vì không ai bỏ lỡ được.

**4. Một chỗ cần nói rõ hơn.** I4.2 viết VietASR không công bố trọng số, nhưng mục 3.2 của paper lại dùng một bản VietASR được công bố. Có lẽ I4.2 muốn nói tới trọng số của bản *pretrained*, còn bản được công bố là bản đã huấn luyện tiếp. Thêm một chữ *pretrained* là hết mâu thuẫn. Câu nêu khoảng trống là câu bị soi kỹ nhất, nên từng chữ phải chính xác.

<span class="mau">Mẫu</span> While [work 1] achieved [strength], it [shortfall 1]. [Work 2] showed [strength] but [shortfall 2]. This leaves a gap: [field] lacks a [thing] that is both [fix 1] and [fix 2].
{ .dongmau }

<span class="mau ap">Áp dụng</span> While trigger-based tools respond instantly, they miss new wordings. Offline summarizers catch these but only after the meeting. This leaves a gap: teams lack a note-taker that is both immediate and complete.
{ .dongmau }

### Đoạn 5: Phát hiện trước, phương pháp sau { #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2606.10360v2#S1.p5">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I5.1</b> <span>Khảo sát có hệ thống cách SSL hoạt động khi nén 8 lần. (17 từ)</span></li>
<li><b>I5.2</b> <span><em>We find that...</em> masking (che bớt đầu vào để model đoán lại) phải đồng bộ với mức nén của encoder. (19 từ)</span></li>
<li><b>I5.3</b> <span><em>Based on this insight...</em> sửa BEST-RQ bằng ba thay đổi. (29 từ)</span></li>
<li><b>I5.4</b> <span>Tên model, 17 nghìn giờ âm thanh, 78 triệu tham số. (23 từ)</span></li>
<li><b>I5.5</b> <span>State-of-the-art trên bốn bài toán. (27 từ)</span></li>
</ul>

**Mạch của đoạn.** Năm câu: khảo sát điều gì → tìm ra điều gì → từ đó làm gì → sản phẩm → kết quả. Bài không dùng gạch đầu dòng cho phần đóng góp. Một đoạn văn có thứ tự rõ vẫn làm được việc đó.

**1. Nêu phát hiện rồi mới nêu phương pháp.** I5.2 nói nhóm tác giả tìm ra rằng phần âm thanh bị che phải khớp với mức nén của model thì kết quả mới tốt. I5.3 bắt đầu bằng *Based on this insight* (dựa trên phát hiện này) rồi mới kể ba thay đổi.

Thử bỏ I5.2: ba thay đổi ở I5.3 trở thành ba thay đổi rời nhau, không rõ vì sao chọn đúng ba thứ đó. Có I5.2, cả ba đều phục vụ một nguyên tắc.

Đây cũng là điều abstract đang thiếu. A2 chỉ gợi ý bằng một chữ *synchronized*, không nói đó là phát hiện của bài. Nếu viết lại, nên đưa phát hiện này lên abstract.

**2. Con số có nghĩa nhờ có số để so.** 17 nghìn giờ ở I5.4 là nhiều hay ít? Đoạn 4 vừa cho hai con số khác để so.

**3. Chỗ lặp lại.** I5.5 gần như chép lại A3, vẫn không có số. Lặp lại ý chính là bình thường, nhưng mỗi lần nên thêm một thứ. Ở đây có thể thêm tỉ lệ sai trung bình 13.76%.

<span class="mau">Mẫu</span> We study [question] and find that [insight]. Based on this, we [change 1], [change 2], and [change 3].
{ .dongmau }

<span class="mau ap">Áp dụng</span> We study how decisions are made in 50 past meetings and find that most are confirmed by a second speaker. Based on this, we hold each proposal until someone agrees.
{ .dongmau }

## Điều nên học từ bài này { #rut-ra }

1. **Chọn cách mở theo loại bài.** Công bố model hoặc dữ liệu thì mở bằng sản phẩm. Đề xuất phương pháp thì mở bằng bài toán.
2. **Nêu khoảng trống trong ba câu:** công trình 1 thiếu A, công trình 2 thiếu B, chưa ai có cả A và B.
3. **Kể sự phát triển của lĩnh vực bằng một thước đo chung,** như 20ms, 40ms, 80ms.
4. **Nêu phát hiện trước phương pháp,** để phương pháp có lý do.
5. **Phân biệt phần mới với phần có sẵn** ngay trong câu mô tả phương pháp.

## Câu hỏi ôn tập { #on-tap }

??? question "Nếu bạn công bố một bộ dữ liệu, câu đầu abstract nên viết thế nào?"
    Mở bằng sản phẩm: *We present [tên], a [quy mô] dataset of [loại dữ liệu] for [việc gì].* Câu này cho biết đó là gì, lớn cỡ nào và dùng vào việc gì.

??? question "Vì sao đoạn 4 thuyết phục dù chỉ có ba câu?"
    Mỗi câu nêu một công trình với một điểm mạnh và một điểm thiếu. Câu thứ ba chỉ cộng hai điểm thiếu lại, không thêm gì mới. Kết luận vì vậy kiểm tra được ngay từ hai câu trước.

??? question "Câu A2 có năm tên riêng. Thiếu thông tin gì về năm tên đó?"
    Không biết tên nào là mới, tên nào có sẵn từ công trình khác. *ChunkFormer* và *BEST-RQ* là có sẵn, ba tên còn lại là phần của bài.
