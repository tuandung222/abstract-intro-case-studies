# Tình huống 3: ViP-VL

!!! note "Đây là tình huống giả tưởng"
    Các con số lấy từ paper [ViP-VL](https://arxiv.org/abs/2606.10360). Chuyện *bạn vừa huấn luyện xong*, các lựa chọn và các bản nháp là do repo này dựng lại từ bản đã đăng, để luyện cách nghĩ. Nhóm tác giả có thể đã đi theo thứ tự khác.

**Nên đọc trước:** [ViP-VL, đọc kỹ từng câu](../papers/vip-vl.md). Trang đó giải thích bài toán từ đầu. Các ký hiệu như A2 (câu 2 của abstract) hay I3 (đoạn 3 của introduction) ở đây cũng lấy từ đó.

## Trong tay bạn có gì { #trong-tay }

Bạn vừa huấn luyện xong một model tiếng nói cho tiếng Việt. Nó nghe 17 nghìn giờ âm thanh **chưa ai ghi lời** để tự học, có 78 triệu tham số, và nén âm thanh 8 lần theo thời gian nên chạy nhanh. Bạn được phép công bố nó cho mọi người dùng.

**Thử trên nhận dạng giọng nói.** Tỉ lệ từ sai (WER) trên năm bộ kiểm tra, càng thấp càng tốt:

| Model | Tham số | VIMD | VLSP-T1 | VLSP-T2 | VIVOS | Giga. | Trung bình |
|---|--:|--:|--:|--:|--:|--:|--:|
| Wav2vec2-Large-Vi | 317M | 14.45 | 15.18 | 36.75 | 8.61 | 14.47 | 17.89 |
| PhoWhisper-Large | 1.55B | 12.74 | 13.75 | **26.68** | **4.67** | 12.60 | 14.09 |
| VietASR | 68M | **9.92** | 14.47 | 34.78 | 7.21 | **7.69** | 14.81 |
| **Của bạn** | 78M | 10.91 | **11.20** | 31.61 | 5.25 | 9.85 | **13.76** |

**Thử trên ba việc khác:**

| Việc | Của bạn | Tốt nhất trong các model khác |
|---|--:|--:|
| nhận ra cảm xúc (càng cao càng tốt) | 74.45% | 73.00% |
| nhận ra giọng của 63 tỉnh (càng cao càng tốt) | 57.17% | 54.91% |
| nhận ra người nói, thước đo EER (càng thấp càng tốt) | 3.639% | 3.679% |
| nhận ra người nói, thước đo minDCF (càng thấp càng tốt) | 0.518 | **0.504** |

**Và một thí nghiệm nhỏ làm lúc đầu.** Trước khi huấn luyện bản lớn, bạn thử trên tiếng Anh (LibriSpeech). Model nén 8 lần theo cách thông thường sai trung bình 11.9%. Sau khi sửa để phần âm thanh bị che khớp với phần mỗi khung nén nhìn thấy, lỗi còn 9.7%, bằng wav2vec 2.0, một model không nén mạnh như vậy.

<small>Nguồn: Bảng 1, 3, 4, 5 của paper. Bảng nhận dạng giọng nói ở đây lược bớt hai hàng *Base*. VietASR được tinh chỉnh với nhiều dữ liệu hơn hẳn, nên paper coi phép so với nó chỉ để tham khảo.</small>

!!! question "Thử trước khi đọc tiếp"
    Dành mười phút. (1) Từ cuốn sổ này viết được ít nhất **hai** paper khác nhau. Đó là hai paper nào? (2) Bạn có được viết *our model is the best Vietnamese speech model* không?

## Chọn một trong hai paper { #hai-paper }

Trong sổ có hai thứ đáng kể, và chúng thuộc hai loại bài khác nhau:

| | Paper về **phát hiện** | Paper về **sản phẩm** |
|---|---|---|
| Tin chính | nén mạnh làm model kém đi vì hai thứ bị lệch nhau; chỉnh cho khớp là hết | có một model tiếng Việt vừa nhẹ vừa công khai |
| Ai muốn đọc | người nghiên cứu cách huấn luyện | người cần một model để làm việc của họ |
| Bằng chứng chính | 11.9% xuống 9.7% trên tiếng Anh | bốn việc trên tiếng Việt |
| Câu đầu nói về | việc nén và cái giá của nó | tên model |
| Còn thiếu gì | phải thử thêm nhiều mức nén, nhiều kiến trúc | phải thật sự công bố model |

Cả hai đều viết được. Cách chọn là hỏi: *bằng chứng của mình dày ở bên nào?* Phần phát hiện có một bảng ba hàng. Phần sản phẩm có bốn việc, mỗi việc đều có bảng so sánh, và một model tải về được. Bản đã đăng chọn sản phẩm làm tin chính. Phát hiện lùi xuống làm **lý do** khiến sản phẩm tốt.

Nếu chọn bên kia, abstract sẽ mở đầu như thế này. Cùng cuốn sổ, một paper khác hẳn:

> Compressing speech in time makes self-supervised models faster, but often less accurate. With standard training, a model with 8× compression has an average word error rate of 11.9% on LibriSpeech. We find that the masked audio does not line up with what each compressed frame covers. After we align the two, the error rate falls to 9.7%.

Chọn loại bài xong thì nhiều câu hỏi khác tự hết. Bài sản phẩm mở bằng sản phẩm, vì người đọc đang đi tìm một model và muốn biết ngay đây có phải thứ mình cần không. Vì vậy [A1](../papers/vip-vl.md#a1) là *We present ViP-VL*, chứ không phải một câu về lĩnh vực.

## Được nói "tốt nhất" tới đâu { #tot-nhat }

Nhìn lại bảng nhận dạng giọng nói và đếm. Của bạn đứng đầu ở **một** trong năm bộ kiểm tra. Bốn bộ còn lại đứng nhì. Nhưng trung bình thì đứng đầu, vì PhoWhisper-Large và VietASR mỗi model mạnh chỗ này lại yếu chỗ kia.

| Câu định viết | Có đúng không |
|---|---|
| *the best Vietnamese speech model* | Không. Còn tùy bộ kiểm tra. |
| *outperforms all models on all test sets* | Sai. Thua ở bốn bộ. |
| *state-of-the-art on speech recognition* | Đúng nếu tính trung bình, nhưng phải nói ra là tính trung bình. |
| *the lowest average error, and first or second on every test set* | Đúng, và người đọc kiểm tra được. |

Câu cuối nói **ít hơn** mà lại thuyết phục hơn, vì *luôn nhất hoặc nhì* cho thấy model ổn định, là thứ người đi tìm model quan tâm.

Bản đã đăng viết *new state-of-the-art results across four major downstream tasks*. Đối chiếu với các bảng thì đúng theo một thước đo cho mỗi việc, và abstract không nói đó là thước đo nào. Đây là chỗ bạn có thể viết chặt hơn. Xem [phần bàn ở câu A3](../papers/vip-vl.md#a3).

Trong sổ còn một con số dễ bị bỏ quên: PhoWhisper-Large có 1.55 tỉ tham số, gấp khoảng 20 lần của bạn. Với một bài khoe model gọn nhẹ, có lẽ đây là con số đáng đưa lên abstract nhất:

> With 78M parameters, about 20 times fewer than PhoWhisper-Large, ViP-VL reaches a lower average word error rate (13.76% against 14.09%).

## Tìm khoảng trống từ chính sản phẩm { #khoang-trong }

Ở tình huống 1, khoảng trống tới từ việc so hai nhóm phương pháp. Với một sản phẩm thì làm ngược lại: liệt kê những điều sản phẩm của bạn **có**, rồi xem ai đang **thiếu**.

| Sản phẩm có | Model tiếng Việt trước đó | Thiếu? |
|---|---|---|
| học từ nhiều âm thanh | model đầu tiên: 13 nghìn giờ; VietASR: 70 nghìn giờ | không ai thiếu |
| nhẹ, chạy nhanh | model đầu tiên dùng kiến trúc chậm | **có**, một bên |
| công khai để người khác dùng tiếp | VietASR không công bố trọng số, theo introduction của paper | **có**, bên còn lại |

Dòng thứ nhất loại được một câu nói quá: bạn không phải là người học từ nhiều dữ liệu nhất. Hai dòng sau ghép lại thành khoảng trống: *chưa có model nào vừa nhẹ vừa công khai*.

Bản đã đăng viết đúng như vậy trong ba câu, [đoạn 4 của introduction](../papers/vip-vl.md#i4): bài thứ nhất thiếu tốc độ, bài thứ hai thiếu công khai, vậy còn thiếu một model có cả hai. Câu thứ ba không thêm thông tin nào mới, chỉ cộng hai câu trước lại. Vì vậy 66 từ là đủ.

Có một chỗ phải viết thật kỹ. Nếu VietASR không công bố, bạn lấy đâu ra số của nó trong bảng kết quả? Phần thí nghiệm của paper cho biết: bản tải về được là bản **đã tinh chỉnh** cho nhận dạng giọng nói. Vậy thứ chưa công bố có lẽ là bản mới chỉ tự học, tức bản *pretrained*, và đó mới là bản người khác cần để làm việc riêng của họ. Chỉ thêm một chữ *pretrained* vào câu là hai chỗ hết vênh nhau.

!!! warning "Làm ngược thì dễ tự lừa mình"
    Bắt đầu từ sản phẩm rồi đi tìm chỗ thiếu, bạn luôn tìm được *một* tổ hợp chưa ai có: *model tiếng Việt đầu tiên có 78 triệu tham số và nén 8 lần*. Hãy hỏi thêm: *có ai cần đúng tổ hợp đó không?* Nhẹ và công khai thì nhiều người cần. 78 triệu tham số thì không ai đi tìm.

## Đặt phát hiện vào chỗ nào { #phat-hien }

Còn thí nghiệm nhỏ lúc đầu. Có người sẽ bỏ nó vào phụ lục, vì nó làm trên tiếng Anh, chẳng liên quan tới tiếng Việt. Làm vậy thì phương pháp trở thành ba thay đổi kỹ thuật đứng cạnh nhau, không rõ vì sao chọn đúng ba thứ đó.

Hãy thử viết hai câu này liền nhau:

> Nén 8 lần chỉ tốt khi phần bị che khớp với phần mỗi khung nhìn thấy. **Vì vậy** ba thay đổi sau đây cùng làm một việc: giữ cho hai thứ khớp nhau.

Ba thay đổi bỗng có chung một lý do. Introduction của bản đã đăng đi đúng thứ tự này ở [đoạn 5](../papers/vip-vl.md#i5): khảo sát điều gì, tìm ra điều gì, *dựa trên đó* làm gì.

Phát hiện này còn trả lời một câu hỏi mở. Các model nén 8 lần trước đây được huấn luyện với rất nhiều dữ liệu, nên không rõ chúng tốt nhờ thiết kế hay nhờ dữ liệu. Thí nghiệm nhỏ của bạn chỉ dùng 960 giờ âm thanh. Ở mức đó mà lỗi vẫn giảm rõ, thì khó nói là nhờ nhiều dữ liệu. Đoạn 3 của introduction nêu câu hỏi, đoạn 5 trả lời.

## Kể cả một lĩnh vực mà không thành danh sách { #ke-linh-vuc }

Người đọc cần biết vài model trước đó mới hiểu bạn làm gì. Bạn có sáu cái tên và một đoạn văn. Cách dễ nhất là mỗi tên một câu, và cũng là cách khó đọc nhất.

Bản đã đăng dùng hai mẹo:

- **Đi theo hình phễu.** Cả lĩnh vực có hai nhóm, mỗi nhóm một đại diện, rồi dừng ở đúng phương pháp mà bài sẽ dùng làm nền.
- **Kể theo một con số.** Ở đoạn sau, các công trình được xếp theo độ dài khung âm thanh: 20ms, 40ms, 80ms. Không nhớ tên nào vẫn thấy mọi người đang đi về phía nào, và vì sao đi tiếp thì gặp khó.

Khi chuẩn bị, hãy tìm con số mà công trình nào cũng có. Nó thường là cột quen thuộc nhất trong bảng của bạn.

## Viết thử ba lần { #viet-thu }

**Lần 1: mở bằng lĩnh vực.**

> Self-supervised learning has become popular in speech processing. In this paper, we study self-supervised learning for Vietnamese. We train a model on 17,000 hours of audio and test it on four tasks. The results show that our model is effective.

Người đi tìm một model tiếng Việt phải đọc tới câu thứ ba mới biết ở đây có model. *Effective* thì không ai kiểm tra được.

**Lần 2: mở bằng sản phẩm, có số.**

> We present ViP-VL, a Vietnamese speech model with 78M parameters, trained on 17,000 hours of unlabeled audio. On five speech recognition test sets, it has the lowest average word error rate (13.76%). We release its weights and code.

Ba câu, đủ cho người cần dùng model. Còn thiếu: vì sao nén mạnh như vậy mà vẫn tốt? Không nói thì người đọc cho rằng nhờ may hoặc nhờ dữ liệu.

**Lần 3: thêm lý do.** Bản đã đăng có một câu cho phần này, câu A2:

??? quote "Đọc cả abstract"
    We present ViP-VL, an efficient Vietnamese Self-supervised speech Pretraining model leveraging Vector-quantization Learning. To bridge the gap between high-resolution audio and efficient processing, ViP-VL incorporates Acoustic Stacking and Receptive Field Alignment to enable a synchronized 8x subsampling rate within the ChunkFormer architecture, while further enhancing representation robustness through a specialized Mask Selection Strategy during pretraining on the BEST-RQ framework. Pretrained on 17,000 hours of unlabeled Vietnamese speech, our model establishes new state-of-the-art results across four major downstream tasks: Automatic Speech Recognition, Speech Emotion Recognition, Dialect Classification, and Speaker Verification. To facilitate future research and the development of high-performance Vietnamese speech technologies, we publicly release our pretrained weights and implementation at github.com/khanld/chunkformer.

A2 dài 46 từ và có năm tên kỹ thuật. Đây là câu khó đọc nhất của abstract, và là chỗ lần 3 chưa vượt được lần 2. Lý do đã có trong bài nhưng bị gói trong tên gọi. Trang phân tích có [bản viết lại A2](../papers/vip-vl.md#goi-y) kể lý do đó bằng lời thường.

## Vì sao đọc thấy dễ, và chỗ nào chưa dễ { #de-doc }

Người đọc bài này mang theo một bộ câu hỏi khác với hai bài trước. Họ đang cân nhắc *có nên dùng model này không*:

| Câu hỏi của người đi tìm model | Trả lời ở |
|---|---|
| Đây là gì, cho tiếng nào? | A1 |
| Có gì khác các model kia? | A2, nhưng phải biết sẵn các tên kỹ thuật |
| Học từ bao nhiêu dữ liệu, tốt ở những việc gì? | A3 |
| Tải ở đâu? | A4 |

Bốn câu, bốn câu hỏi, đúng thứ tự người ta hay hỏi. Đó là lý do abstract này ngắn mà đủ. A2 nằm đúng chỗ nhưng nói bằng tiếng của người trong nghề.

Bài học ở đây là **cấu trúc đúng cứu được một câu khó**. Dù không hiểu A2, người đọc vẫn biết nó đang nói về phương pháp, bỏ qua được, và đọc tiếp A3 không vấp.

## Từ đó dựng introduction { #introduction }

| Đoạn | Tới từ | Việc |
|---|---|---|
| [1](../papers/vip-vl.md#i1) | vì sao là tiếng Việt | ít dữ liệu có nhãn, nên hợp với cách tự học |
| [2](../papers/vip-vl.md#i2) | hình phễu | giới thiệu lĩnh vực, dừng ở phương pháp nền |
| [3](../papers/vip-vl.md#i3) | thí nghiệm nhỏ lúc đầu | nén nhanh hơn thì mất gì, điều gì chưa ai rõ |
| [4](../papers/vip-vl.md#i4) | bảng *sản phẩm có, ai thiếu* | khoảng trống trong ba câu |
| [5](../papers/vip-vl.md#i5) | phát hiện, rồi sản phẩm | trả lời đoạn 3 trước, đoạn 4 sau |

Bài có **hai** khoảng trống, một về kỹ thuật và một về tiếng Việt. Khi bài của bạn cũng như vậy, nhớ để đoạn cuối trả lời đủ cả hai, theo đúng thứ tự đã nêu.

## Làm với bài của bạn { #cua-ban }

1. Từ sổ kết quả của bạn, viết tên hai paper khác nhau có thể viết ra. Bằng chứng dày hơn ở bên nào?
2. Với mỗi chữ *best* hoặc *state-of-the-art*, ghi rõ: trên bộ nào, theo thước đo nào, trung bình hay từng bộ.
3. Nếu bài của bạn là một sản phẩm: kẻ bảng *sản phẩm có gì, ai đang thiếu*. Bỏ những dòng không ai cần.
4. Tìm một thí nghiệm nhỏ trong sổ giải thích được **vì sao** kết quả lớn tốt.
5. Tìm một con số mà mọi công trình trước đều có, rồi kể lại chúng theo con số đó.

Tiếp theo: đọc [EDWARD-NMT từng câu một](../papers/edward-nmt.md), rồi làm [tình huống 4, khi có quá nhiều thứ để khoe](edward-nmt.md).
