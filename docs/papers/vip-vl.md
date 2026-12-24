# ViP-VL

[Paper trên arXiv](https://arxiv.org/abs/2606.10360) · Interspeech 2026 · abstract 4 câu, introduction 5 đoạn

**Bài toán.** Self-supervised learning (SSL) là cách cho model học từ âm thanh chưa có nhãn, rồi tinh chỉnh lại bằng một ít dữ liệu có nhãn. ViP-VL là một model như vậy cho tiếng Việt. Nó nén chuỗi âm thanh 8 lần theo thời gian để chạy nhanh, và tìm cách giữ chất lượng khi nén mạnh như thế.

**Loại bài khác hẳn ba bài kia.** Đây là bài công bố một model để cộng đồng dùng. Vì vậy abstract mở bằng tên model, không mở bằng bài toán.

## Lập luận chính { #lap-luan }

Introduction có hai khoảng trống nối tiếp nhau:

| | Khoảng trống | Lời đáp |
|---|---|---|
| **Kỹ thuật** (đoạn 2, 3) | Nén 8 lần thì nhanh nhưng mất chi tiết, và chưa rõ kết quả tốt nhờ thiết kế hay nhờ nhiều dữ liệu | Tìm ra điều kiện để nén 8 lần mà vẫn tốt |
| **Tiếng Việt** (đoạn 4) | Có model nhưng chậm, có model lớn nhưng không công bố | Model gọn, công bố trọng số |

## Abstract

??? quote "Đọc cả abstract"
    We present ViP-VL, an efficient Vietnamese Self-supervised speech Pretraining model leveraging Vector-quantization Learning. To bridge the gap between high-resolution audio and efficient processing, ViP-VL incorporates Acoustic Stacking and Receptive Field Alignment to enable a synchronized 8x subsampling rate within the ChunkFormer architecture, while further enhancing representation robustness through a specialized Mask Selection Strategy during pretraining on the BEST-RQ framework. Pretrained on 17,000 hours of unlabeled Vietnamese speech, our model establishes new state-of-the-art results across four major downstream tasks: Automatic Speech Recognition, Speech Emotion Recognition, Dialect Classification, and Speaker Verification. To facilitate future research and the development of high-performance Vietnamese speech technologies, we publicly release our pretrained weights and implementation at github.com/khanld/chunkformer.

--8<-- "nhip-vip-abstract.html"

<div class="cau" markdown>

**A1** Tên và loại model <small>13 từ</small>
{ .nhan #a1 }

> ==We present== ViP-VL, an ==efficient Vietnamese== Self-supervised speech Pretraining model leveraging Vector-quantization Learning.

Câu này trả lời ngay: tên gì, là loại gì, cho ngôn ngữ nào, dựa trên kỹ thuật nào. Hai tính từ *efficient* và *Vietnamese* chính là hai khoảng trống ở bảng trên.

Mở bằng *We present* hợp với bài công bố model, dữ liệu hoặc công cụ. Người đọc tới để biết thứ này là gì và có dùng được không.

<span class="mau">Mẫu</span> We present [NAME], an [quality] [scope] [type of model] built on [technique].
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Phương pháp <small>46 từ</small>
{ .nhan #a2 }

> ==To bridge the gap between== high-resolution audio and efficient processing, ViP-VL incorporates Acoustic Stacking and Receptive Field Alignment ==to enable== a synchronized 8x subsampling rate within the ChunkFormer architecture, ==while further== enhancing representation robustness through a specialized Mask Selection Strategy during pretraining on the BEST-RQ framework.

Cụm mở đầu rất tốt. Nó nêu hai mục tiêu mâu thuẫn nhau: giữ âm thanh chi tiết và xử lý nhanh.

Phần sau thì quá tải. Trong một câu có năm tên riêng: *Acoustic Stacking*, *Receptive Field Alignment*, *ChunkFormer*, *Mask Selection Strategy*, *BEST-RQ*. Chỉ hai trong số đó là tên của công trình trước, nhưng câu không cho biết là hai tên nào. Có [gợi ý viết lại](#goi-y) ở dưới.

</div>

<div class="cau" markdown>

**A3** Quy mô và kết quả <small>30 từ</small>
{ .nhan #a3 }

> ==Pretrained on 17,000 hours== of unlabeled Vietnamese speech, our model establishes new state-of-the-art results across ==four major downstream tasks:== Automatic Speech Recognition, Speech Emotion Recognition, Dialect Classification, and Speaker Verification.

*Pretrained on 17,000 hours* đưa quy mô lên đầu câu dưới dạng cụm phụ, nên câu không cần thêm một mệnh đề riêng. Dấu hai chấm mở ra tên bốn bài toán, cụ thể hơn nhiều so với *multiple tasks*.

**Cẩn thận với *state-of-the-art*.** Câu này đúng theo một thước đo cho mỗi bài toán, nhưng không đúng ở mọi thước đo:

- **Nhận dạng giọng nói (Bảng 3):** WER trung bình tốt nhất (13.76%), nhưng chỉ dẫn đầu ở một trong năm tập test.
- **Nhận diện người nói (Bảng 5):** EER tốt nhất (3.639%), nhưng minDCF đứng thứ hai (0.518, trong khi Wav2vec2-Large-Vi đạt 0.504).

Số liệu này có đủ trong thân bài, nhưng abstract không nhắc tới. Viết *best average WER* sẽ chính xác hơn.

<span class="mau">Mẫu</span> Pretrained on [amount] of [data], our model [result] on [number] tasks: [task 1], [task 2], and [task 3].
{ .dongmau }

</div>

<div class="cau" markdown>

**A4** Công bố <small>22 từ</small>
{ .nhan #a4 }

> ==To facilitate== future research and the development of high-performance Vietnamese speech technologies, ==we publicly release== our pretrained weights and implementation at github.com/khanld/chunkformer.

Với loại bài này, việc công bố là một đóng góp thật sự. Ở [đoạn 4](#i4), bài chỉ ra một model lớn không công bố trọng số. A4 đáp lại đúng điểm đó.

</div>

### Gợi ý viết lại A2 { #goi-y }

Do repo này viết, nội dung lấy từ mục 2 của paper:

> <b class="so">A2a</b> Compressing speech 8 times in time makes a model fast, but it can blur short sounds and desynchronize the masks from the encoder.
>
> <b class="so">A2b</b> ViP-VL fixes this by stacking input frames to match what each compressed frame covers, and by treating a compressed frame as masked only when at least 80% of its input frames are masked.
>
> <b class="so">A2c</b> It builds on two existing components, the BEST-RQ objective and the ChunkFormer encoder.

Ba câu thay cho một. Câu đầu nêu khó khăn, câu thứ hai nói cách giải bằng lời thường, câu cuối tách phần có sẵn ra khỏi phần mới. Tổng số từ tăng, đổi lại người ngoài ngành hẹp vẫn theo được.

## Introduction

--8<-- "nhip-vip-intro.html"

| Đoạn | Tiêu đề in đậm trong bài | Việc của đoạn |
|---|---|---|
| [1](#i1) | (không có) | SSL là gì và vì sao hợp với tiếng Việt |
| [2](#i2) | *Speech SSL* | Từ cả lĩnh vực thu hẹp về một phương pháp |
| [3](#i3) | (không có) | Đánh đổi giữa tốc độ và chi tiết |
| [4](#i4) | *Vietnamese Speech SSL* | Khoảng trống cho tiếng Việt |
| [5](#i5) | *Contributions* | Phát hiện, phương pháp, kết quả |

Bài không có mục Related Work, nên introduction làm luôn việc này. Tiêu đề in đậm ở đầu đoạn giúp chia một introduction 561 từ thành các phần dễ tìm. Bài cũng không dùng gạch đầu dòng cho phần đóng góp.

### Đoạn 1: Bối cảnh { #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2606.10360v2#S1.p1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I1.1</b> <span>SSL gần đây giúp xử lý tiếng nói tiến bộ nhiều. (11 từ)</span></li>
<li><b>I1.2</b> <span>Học từ dữ liệu chưa có nhãn, sau đó tinh chỉnh. (26 từ)</span></li>
<li><b>I1.3</b> <span>Cách này có lợi cho ngôn ngữ ít dữ liệu như tiếng Việt. (31 từ)</span></li>
</ul>

Đoạn đi từ kỹ thuật chung tới lý do chọn tiếng Việt trong ba câu. Thứ tự này gọn, nhưng nội dung khá chung: đổi *Vietnamese* thành tên một ngôn ngữ khác thì đoạn vẫn đúng. Một con số về lượng dữ liệu có nhãn của tiếng Việt sẽ làm đoạn này riêng hơn.

### Đoạn 2: Tổng quan các phương pháp { #i2 }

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

**Tóm tắt lĩnh vực theo hình phễu.** Câu đầu nêu hai nhóm. Các câu sau đi qua từng nhóm, tới chỗ hai nhóm gặp nhau, rồi dừng ở BEST-RQ là phương pháp bài sẽ dùng. Mỗi phương pháp chỉ được nhắc cùng **một** đặc điểm riêng.

**Động từ cho biết quan hệ giữa các công trình.** *Unified* nói W2v-BERT gộp hai nhóm. *Simplified* nói BEST-RQ rút gọn cách trước. Chỉ cần đọc động từ là thấy lĩnh vực đã đi như thế nào.

**Kết đoạn bằng một vấn đề cụ thể.** I2.8 nêu một khó khăn mà người làm nghề hay gặp: mã công khai chạy ra kết quả kém hơn bài báo. Đây là lý do thực tế để tìm hiểu lại phương pháp.

<span class="mau">Mẫu</span> [Field] falls into two groups: [A] and [B]. [Method 1] does [trait]. [Method 2] unifies both by [trait]. [Method 3] simplifies this with [trait]. Nevertheless, [practical problem].
{ .dongmau }

### Đoạn 3: Đánh đổi giữa tốc độ và chi tiết { #i3 }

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

**Một thước đo đi suốt ba câu.** Khung 20ms, 40ms, rồi 80ms. Người đọc không cần nhớ chi tiết từng model mà vẫn thấy xu hướng: khung càng dài thì càng nhanh. Cách này tốt hơn việc lần lượt gọi mỗi model là *faster*.

**Sau đó mới nói cái giá.** I3.6 và I3.7 cho thấy vì sao không thể cứ kéo dài khung mãi. Muốn nhanh thì mất chi tiết, nên mới cần một cách giải mới.

**I3.5 biến một phê bình thành câu hỏi nghiên cứu.** Câu hỏi đó là: nhờ thiết kế hay nhờ dữ liệu? I5.1 nhận việc khảo sát, I5.2 đưa ra câu trả lời, và mục 3.1 của paper đưa ra bằng chứng.

**Điểm cần cẩn thận:** I3.4 viết *"brute force"* khi nói về công trình khác. Ý phê bình đã đủ rõ nếu chỉ viết rằng họ chưa tách riêng ảnh hưởng của thiết kế và của dữ liệu.

### Đoạn 4: Khoảng trống nghiên cứu { #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2606.10360v2#S1.p4">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I4.1</b> <span><em>While...</em> Model SSL tiếng Việt đầu tiên học từ 13 nghìn giờ âm thanh, nhưng chậm. (25 từ)</span></li>
<li><b>I4.2</b> <span>VietASR học từ 70.000 giờ, <em>nhưng</em> không công bố trọng số. (15 từ)</span></li>
<li><b>I4.3</b> <span><em>This leaves a critical gap:</em> chưa có model nào vừa nhẹ khi triển khai vừa công khai. (26 từ)</span></li>
</ul>

Đoạn ngắn nhất và nên học thuộc nhất của bài.

| Câu | Điều đã có | Điều còn thiếu | Từ tương ứng ở I4.3 |
|---|---|---|---|
| I4.1 | model SSL cho tiếng Việt | tốc độ | *computationally optimized* |
| I4.2 | quy mô rất lớn | trọng số công khai | *publicly accessible* |

Mỗi câu nêu một công trình, một điểm mạnh, một điểm thiếu. Câu thứ ba cộng hai điểm thiếu lại bằng *both... and...*. Không có từ thừa.

**Một chỗ cần nói rõ hơn:** I4.2 viết rằng VietASR không công bố trọng số, nhưng mục 3.2 lại dùng một bản VietASR đã tinh chỉnh được công bố. Có lẽ I4.2 muốn nói tới trọng số của bản pretrained. Thêm một từ *pretrained* là hết mâu thuẫn. Câu nêu khoảng trống thường bị đọc kỹ nhất, nên từng từ ở đây phải chính xác.

<span class="mau">Mẫu</span> While [work 1] achieved [strength], it [shortfall 1]. [Work 2] showed [strength] but [shortfall 2]. This leaves a gap: [field] lacks a [thing] that is both [fix 1] and [fix 2].
{ .dongmau }

### Đoạn 5: Phát hiện và phương pháp { #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2606.10360v2#S1.p5">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I5.1</b> <span>Khảo sát có hệ thống cách SSL hoạt động khi nén 8 lần. (17 từ)</span></li>
<li><b>I5.2</b> <span><em>We find that...</em> masking (che bớt đầu vào để model đoán lại) phải đồng bộ với mức nén của encoder. (19 từ)</span></li>
<li><b>I5.3</b> <span><em>Based on this insight...</em> sửa BEST-RQ bằng ba thay đổi. (29 từ)</span></li>
<li><b>I5.4</b> <span>Tên model, 17.000 giờ âm thanh, 78 triệu tham số. (23 từ)</span></li>
<li><b>I5.5</b> <span>State-of-the-art trên bốn bài toán. (27 từ)</span></li>
</ul>

**Phương pháp có lý do.** I5.2 nêu điều nhóm tác giả tìm ra. I5.3 nói phương pháp dựa trên điều đó. Nếu bỏ I5.2, ba thay đổi ở I5.3 chỉ còn là ba mẹo ghép lại. Đây cũng là chỗ abstract nên học theo: A2 kể tên các mẹo nhưng không nói phát hiện này.

**Con số có mốc sẵn.** Ở I5.4, 17.000 giờ có ý nghĩa vì đoạn 4 vừa cho hai mốc là 13 nghìn và 70.000. Người đọc tự thấy model dùng ít dữ liệu hơn VietASR nhiều.

**Điểm yếu:** I5.5 gần như chép lại A3. Đây là chỗ tốt để thêm một con số, ví dụ WER trung bình 13.76%.

<span class="mau">Mẫu</span> We study [question] and find that [insight]. Based on this, we [change 1], [change 2], and [change 3].
{ .dongmau }

## Điều nên học từ bài này

1. Viết khoảng trống trong ba câu như đoạn 4.
2. Dùng một thước đo chung để kể sự phát triển của lĩnh vực: 20ms, 40ms, 80ms.
3. Nêu phát hiện trước, rồi mới nêu phương pháp.
4. Cho số của công trình trước để số của mình có mốc so sánh.
