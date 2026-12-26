# Streaming ITN

[Paper trên arXiv](https://arxiv.org/abs/2610.19492) · Interspeech 2026, Long Track · abstract 6 câu, introduction 5 đoạn

Nên đọc bài này trước. Trong bốn bài, đây là bài có lập luận đầy đủ và dễ theo nhất, nên trang này giảng kỹ hơn các trang khác.

!!! tip "Bài này được dựng lên từ kết quả như thế nào?"
    Trang này phân tích các câu **đã viết**. Trang [tình huống](../tinh-huong/streaming-itn.md) đi trước một bước: giả sử bạn chỉ có bảng kết quả, làm sao chọn được điều để nói và viết ra những câu này?

## Hiểu nhanh bài toán { #bai-toan }

Bạn chỉ cần hiểu đủ để theo được câu văn.

Máy nhận dạng giọng nói viết ra chữ đúng như cách đọc. Nghe *one point two dollars*, nó viết đúng bốn từ đó. Người đọc thì muốn thấy *$1.20*. Việc đổi từ dạng thứ nhất sang dạng thứ hai gọi là **Inverse Text Normalization (ITN)**.

**Streaming** nghĩa là phải đổi ngay trong lúc người ta còn đang nói, như phụ đề trực tiếp.

Có hai nhóm cách làm trước bài này:

- **Hybrid:** một model đánh dấu chỗ cần đổi, sau đó các luật do chuyên gia viết sẵn thực hiện việc đổi.
- **End-to-end:** một model tự học cách đổi từ rất nhiều ví dụ, không cần ai viết luật.

## Lập luận chính { #lap-luan }

Đây là thứ cần tìm đầu tiên khi đọc bất kỳ paper nào. Lập luận của bài này gói gọn trong một bảng:

| | Chạy streaming được | Không cần viết luật bằng tay |
|---|:-:|:-:|
| Hybrid | có | **không** |
| End-to-end | **không** | có |
| Bài này | có | có |

Đọc bảng theo từng hàng: nhóm hybrid có điều thứ nhất nhưng thiếu điều thứ hai. Nhóm end-to-end thì ngược lại. Chưa ai có cả hai, và bài này làm việc đó.

Bảng không có trong paper. Nó được dựng lại từ các câu bên dưới. Khi đọc tiếp, bạn sẽ thấy A2 là hàng thứ nhất, A3 là hàng thứ hai, A4 là hàng thứ ba.

!!! tip "Dùng cho bài của bạn"
    Trước khi viết câu nào, hãy thử kẻ một bảng như vậy. Hai cột là hai tính chất quan trọng nhất với bài toán của bạn. Mỗi hàng là một nhóm phương pháp. Nếu không kẻ được, bạn chưa nên bắt đầu viết: phần còn thiếu nằm ở ý tưởng, chưa phải ở câu chữ.

## Abstract { #abstract }

??? quote "Đọc cả abstract"
    Streaming Inverse Text Normalization (ITN) is vital for converting spoken-form outputs from streaming Automatic Speech Recognition into formatted written text. Existing streaming ITN methods rely on hybrid systems combining neural tagging with expert-crafted finite-state transducer rules, limiting scalability across domains and languages. While end-to-end models offer superior scalability by learning directly from data, standard encoder-decoder architectures are inherently non-streaming due to global attention. In this paper, we propose an efficient streaming end-to-end ITN system, adapting a pretrained text-to-text model to leverage its robust linguistic knowledge. To enable streaming, we introduce architectural adaptations, a specialized training strategy, a Read–Tag–Write decoding policy, and inference optimizations. Experiments on Vietnamese datasets show accuracy comparable to non-streaming baselines, outperforming hybrid methods while satisfying real-time latency requirements.

--8<-- "nhip-itn-abstract.html"

Mỗi cột ở biểu đồ trên là một câu, con số là số từ. Sáu câu dài gần bằng nhau, từ 18 đến 22 từ, và mỗi câu làm một nhiệm vụ:

| Câu | Nhiệm vụ | Người đọc biết thêm điều gì |
|---|---|---|
| A1 | giới thiệu bài toán | bài này đổi cái gì thành cái gì |
| A2 | nhóm phương pháp thứ nhất và hạn chế | cách đang dùng khó mở rộng |
| A3 | nhóm thứ hai và hạn chế | cách kia dễ mở rộng nhưng không streaming được |
| A4 | đề xuất | bài này có cả hai |
| A5 | các phần của phương pháp | làm bằng những gì |
| A6 | kết quả | có hiệu quả thật |

Ba câu đầu, tức một nửa abstract, chưa nói gì về phương pháp mới. Người mới viết thường làm ngược lại: vào câu đầu đã kể phương pháp của mình. Khi đó người đọc chưa biết phương pháp ấy giải quyết chuyện gì.

<div class="cau" markdown>

**A1** Định nghĩa bài toán <small>20 từ</small>
{ .nhan #a1 }

> Streaming Inverse Text Normalization (ITN) ==is vital for converting== spoken-form outputs from streaming Automatic Speech Recognition ==into== formatted written text.

**Câu này nói gì.** ITN streaming là bước cần thiết để đổi chữ dạng nói, do máy nhận dạng giọng nói sinh ra, thành văn bản viết có định dạng.

**Nhiệm vụ.** Giới thiệu bài toán cho người chưa biết ITN là gì.

**Viết như thế nào.** Câu dùng khuôn *converting X into Y*: đổi **đầu vào** thành **đầu ra**. Đây là cách định nghĩa dễ hiểu nhất, vì ai cũng hình dung được một việc khi biết đưa gì vào và nhận lại gì. Hãy so với một câu định nghĩa quen thuộc hơn:

> **Yếu:** Inverse Text Normalization is an important task in speech processing.

Câu này không sai, nhưng đọc xong vẫn chưa biết ITN làm gì. Nó chỉ nói ITN *quan trọng* và thuộc *lĩnh vực nào*. Câu của paper gộp cả hai: *is vital for* nói quan trọng, *converting ... into ...* nói làm gì.

Để ý thêm cách giới thiệu từ viết tắt: tên đầy đủ trước, chữ viết tắt trong ngoặc ngay sau. Từ câu A2 trở đi bài chỉ dùng *ITN*.

<span class="mau">Mẫu</span> [Task] is vital for converting [input] into [output].
{ .dongmau }

<span class="mau ap">Áp dụng</span> Live note-taking is vital for converting the discussion in an ongoing meeting into a list of decisions people can act on.
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Nhóm thứ nhất và điều còn thiếu <small>22 từ</small>
{ .nhan #a2 }

> Existing streaming ITN methods ==rely on== hybrid systems combining neural tagging with ==expert-crafted== finite-state transducer rules, ==limiting scalability== across domains and languages.

**Câu này nói gì.** Các phương pháp ITN streaming hiện có đều là hybrid: một mạng nơ-ron gán nhãn, rồi luật do chuyên gia viết (*finite-state transducer rules*). Vì vậy khó mở rộng sang lĩnh vực và ngôn ngữ khác.

**Nhiệm vụ.** Nêu nhóm phương pháp thứ nhất và điều nó thiếu.

**Viết như thế nào.** Câu có ba phần nối tiếp:

| Phần | Trong câu | Việc |
|---|---|---|
| ai | *Existing streaming ITN methods* | gom cả nhóm, không kể tên từng bài |
| làm thế nào | *rely on hybrid systems ... expert-crafted ... rules* | mô tả, đồng thời nêu luôn nguyên nhân |
| hậu quả | *, limiting scalability across domains and languages* | nêu hạn chế |

Từ cần để ý là **expert-crafted** (do chuyên gia viết). Abstract không có câu riêng nào giải thích vì sao luật lại khó mở rộng (introduction có, ở I2.7). Nguyên nhân nằm trong một tính từ. Đọc tới *expert-crafted*, bạn tự suy ra: phải có chuyên gia ngồi viết, nên mỗi ngôn ngữ mới lại phải viết từ đầu. Khi gặp *limiting scalability* ngay sau đó, bạn thấy hợp lý.

Thử bỏ từ đó đi:

> **Yếu hơn:** Existing streaming ITN methods use hybrid systems combining neural tagging with finite-state transducer rules, limiting scalability.

Vì sao dùng luật lại khó mở rộng? Câu không trả lời.

Động từ *rely on* (dựa vào) cũng được chọn có chủ ý. *Use* là trung tính. *Rely on* gợi ý rằng thiếu thứ đó thì không làm được, tức là một sự phụ thuộc.

**Ngữ pháp.** Cụm *, limiting ...* là V-ing nối với cả ý phía trước, nghĩa là "và điều đó làm hạn chế...". Cấu trúc này gọn, nhưng chỉ dùng khi quan hệ nhân quả đã rõ. Xem thêm [cách nối nguyên nhân](../nhap-mon/viet-cau.md#nguyen-nhan).

**Cần cẩn thận.** *Existing streaming ITN methods* nghĩa là **tất cả** các phương pháp hiện có. Chỉ viết như vậy khi bạn đã tìm kỹ. Nếu chưa chắc, dùng *Most existing methods*.

<span class="mau">Mẫu</span> Existing [methods] rely on [part that causes the problem], limiting [what we want].<br>Hoặc: ..., limiting them to [the narrow case they can handle].
{ .dongmau }

<span class="mau ap">Áp dụng</span> Existing live tools rely on hand-written trigger phrases, limiting them to decisions worded as expected.
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Nhóm thứ hai, đối xứng với nhóm thứ nhất <small>21 từ</small>
{ .nhan #a3 }

> ==While== end-to-end models offer superior ==scalability== by learning directly from data, standard encoder-decoder architectures are ==inherently non-streaming due to== global attention.

**Câu này nói gì.** Model end-to-end dễ mở rộng hơn vì học thẳng từ dữ liệu. Nhưng kiến trúc encoder-decoder thông thường không streaming được, vì nó phải nhìn toàn bộ câu.

**Nhiệm vụ.** Nêu nhóm thứ hai và điều nó thiếu. Đây là câu quan trọng nhất của abstract, vì tới đây khoảng trống mới hiện ra: chưa nhóm nào có đủ hai điều.

**Viết như thế nào.** Có bốn điểm nên học.

*Thứ nhất, từ khóa được lặp lại.* A2 kết thúc bằng hạn chế về **scalability**. A3 mở đầu bằng việc nhóm thứ hai có **scalability** tốt hơn. Dùng cùng một từ nghĩa là so hai nhóm trên cùng một tiêu chí. Nếu A3 đổi sang *are more flexible* cho đỡ lặp, mối liên hệ này sẽ mất.

*Thứ hai, ưu điểm ở vế phụ, hạn chế ở vế chính.* Câu có dạng *While [ưu điểm], [hạn chế]*. Người đọc coi vế chính là điều tác giả muốn nói. Đảo lại thì ý đổi hẳn:

> **Bị đổi nghĩa:** While standard encoder-decoder architectures are non-streaming, end-to-end models offer superior scalability.

Bản đảo nghe như đang khen nhóm này, và câu A4 sẽ mất lý do để xuất hiện.

*Thứ ba, có nguyên nhân.* Câu không dừng ở *are non-streaming*. Nó thêm *due to global attention*. Nguyên nhân cho biết cần sửa ở đâu. Sau *due to* là một cụm danh từ, đúng ngữ pháp.

*Thứ tư, hai từ nhỏ giới hạn phạm vi.* *Standard* nghĩa là "loại thông thường". *Inherently* nghĩa là "do bản chất thiết kế". Ghép lại, câu nói rằng bản thông thường không streaming được vì cách nó được thiết kế. Vậy nếu **sửa thiết kế** thì có thể được. Hai từ này mở sẵn đường cho phương pháp ở A5.

<span class="mau">Mẫu</span> While [group 2] offers [what group 1 lacks], it cannot [what group 1 can] because [clause] / due to [noun phrase].
{ .dongmau }

<span class="mau ap">Áp dụng</span> While offline summarizers learn new wordings from data, they cannot run live because they read the whole transcript first.
{ .dongmau }

</div>

<div class="cau" markdown>

**A4** Đề xuất <small>22 từ</small>
{ .nhan #a4 }

> In this paper, we propose an efficient ==streaming end-to-end== ITN system, ==adapting== a pretrained text-to-text model ==to leverage== its robust linguistic knowledge.

**Câu này nói gì.** Bài đề xuất một hệ thống ITN vừa streaming vừa end-to-end, bằng cách sửa một model có sẵn để tận dụng kiến thức ngôn ngữ nó đã học.

**Nhiệm vụ.** Nêu đề xuất. Sau ba câu nói về bài toán và công trình trước, đây là lần đầu bài nói về mình.

**Viết như thế nào.** Hai từ **streaming** và **end-to-end** đứng cạnh nhau. Từ thứ nhất là điểm mạnh của nhóm ở A2. Từ thứ hai là điểm mạnh của nhóm ở A3. A2 và A3 vừa cho thấy hai điều này chưa từng đi chung, nên chỉ cần đặt hai từ cạnh nhau là đã nói xong bài lấp khoảng trống nào. Bài không cần thêm một câu kiểu *our method has the advantages of both*.

Thử đọc A4 mà không đọc A2 và A3: *an efficient streaming end-to-end ITN system*. Nghe như một loạt tính từ bình thường. Câu đề xuất mạnh hay yếu phụ thuộc vào những câu đứng trước nó.

Nửa sau của câu trả lời hai câu hỏi tiếp theo: bắt đầu từ đâu (*adapting a pretrained text-to-text model*) và vì sao chọn cách đó (*to leverage its robust linguistic knowledge*).

**Cụm báo hiệu.** *In this paper, we propose* báo rằng phần nói về công trình trước đã hết. Khi đọc lướt một paper, bạn cũng nên tìm cụm này trước. Các bài khác dùng *In this work, we present* hoặc *We introduce*.

<span class="mau">Mẫu</span> In this paper, we propose a [quality of group 1], [quality of group 2] [type of system], adapting [starting point] to [benefit].
{ .dongmau }

<span class="mau ap">Áp dụng</span> We propose LiveMinutes, a live, data-driven note-taker, adapting a pretrained language model to follow a meeting as it happens.
{ .dongmau }

</div>

<div class="cau" markdown>

**A5** Các phần của phương pháp <small>18 từ</small>
{ .nhan #a5 }

> ==To enable streaming, we introduce== architectural adaptations, a specialized training strategy, a ==Read–Tag–Write== decoding policy, and inference optimizations.

**Câu này nói gì.** Để chạy streaming được, bài đưa ra bốn thứ: thay đổi kiến trúc, cách huấn luyện riêng, cách sinh chữ tên Read–Tag–Write, và các tối ưu khi chạy.

**Nhiệm vụ.** Liệt kê các phần của phương pháp.

**Viết như thế nào.** Phần tốt là đầu câu. *To enable streaming* nêu mục đích trước, và mục đích này nối thẳng với *non-streaming* ở A3. Bốn thứ kể sau đó đều phục vụ mục đích này.

Phần chưa tốt là danh sách. Trong bốn tên, chỉ **Read–Tag–Write** cho biết phương pháp làm gì: đọc, gán nhãn, rồi viết. Ba tên còn lại rất chung. Có một cách thử đơn giản: chép cụm từ sang một paper khác xem có còn đúng không.

| Cụm trong A5 | Chép sang paper nhận dạng ảnh | Trong bài này thật ra là |
|---|---|---|
| *architectural adaptations* | vẫn đúng | giới hạn phần model được nhìn về phía trước |
| *a specialized training strategy* | vẫn đúng | cắt ngắn câu huấn luyện để model quen với câu chưa nói hết |
| *Read–Tag–Write decoding policy* | không còn đúng | đọc vào, đánh dấu chỗ cần đổi, chỉ viết lại chỗ đó |
| *inference optimizations* | vẫn đúng | lưu lại phần đã tính để khỏi tính lại |

Cụm nào chép sang bài khác vẫn đúng thì chưa nói được gì về bài này. Cột bên phải cho thấy tác giả có ý tưởng cụ thể, nhưng abstract chưa nói ra. Xem [gợi ý viết lại](#goi-y) ở dưới.

<span class="mau">Mẫu</span> To enable [goal], we introduce [part with a clear name], which [what it does].
{ .dongmau }

<span class="mau ap">Áp dụng</span> To enable live output, we introduce a Listen–Confirm–Write policy, which holds each proposal until a second speaker agrees.
{ .dongmau }

</div>

<div class="cau" markdown>

**A6** Kết quả <small>18 từ</small>
{ .nhan #a6 }

> Experiments on Vietnamese datasets show accuracy ==comparable to non-streaming== baselines, ==outperforming hybrid== methods while satisfying ==real-time latency== requirements.

**Câu này nói gì.** Thí nghiệm trên dữ liệu tiếng Việt cho thấy độ chính xác ngang với model không streaming, cao hơn nhóm hybrid, và đáp ứng yêu cầu về độ trễ.

**Nhiệm vụ.** Đưa bằng chứng.

**Viết như thế nào.** Mỗi vế của câu trả lời một câu phía trên:

| Vế trong A6 | Trả lời cho | Vì sao cần |
|---|---|---|
| *comparable to non-streaming baselines* | A3: end-to-end không streaming được | chứng minh thêm streaming mà chất lượng không giảm nhiều |
| *outperforming hybrid methods* | A2: nhóm đang chạy streaming | chứng minh hơn cách đang dùng |
| *satisfying real-time latency requirements* | A5: *to enable streaming* | chứng minh đúng là chạy trực tiếp được |

Nhờ vậy, vấn đề nào nêu ra ở đầu abstract cũng có câu trả lời ở cuối.

Hai động từ được dùng đúng mức. Với nhóm **mạnh hơn** (không streaming, được đọc cả câu), bài chỉ nói *comparable*, nghĩa là gần ngang. Với nhóm **yếu hơn**, bài mới nói *outperforming*. Nếu nói *outperforming* cho cả hai thì sai, vì model không streaming tốt nhất vẫn hơn một chút.

**Chỗ thiếu.** Không có con số nào. *Comparable* là kém 0.1 điểm hay kém 5 điểm? *Outperforming* là hơn chút ít hay hơn gấp đôi? Thân bài có số rất tốt, nhưng người chỉ đọc abstract sẽ không biết.

<span class="mau">Mẫu</span> On [data], [method] reaches [number], against [number] for [direct rival] and [number] for [stronger reference].
{ .dongmau }

<span class="mau ap">Áp dụng</span> On 200 recorded meetings, LiveMinutes finds 84% of decisions, against 61% for a trigger-based tool and 88% for an offline summarizer.
{ .dongmau }

</div>

### Gợi ý viết lại A5 và A6 { #goi-y }

Hai câu dưới do repo này viết. Số lấy từ Bảng 1, mục 2.6 và mục 4.2 của paper.

> <b class="so">A5</b> To enable streaming, we introduce a Read–Tag–Write policy that copies unchanged words straight to the output and calls the decoder only for spans that need rewriting.
>
> <b class="so">A6</b> On 50k Vietnamese test sentences, the fully cached model reaches a word error rate of 4.21%, about half that of a hybrid baseline (8.27%) and close to that of the best non-streaming model (3.63%).

**A5 đổi gì.** Bản gốc kể bốn phần, mỗi phần một cái tên. Bản mới chỉ kể **một** phần, nhưng nói rõ nó làm gì: chữ nào không đổi thì chép thẳng, chữ nào cần đổi mới gọi model viết lại. Câu bớt ba cái tên chung chung và có thêm một ý tưởng cụ thể.

**A6 đổi gì.** Mỗi khẳng định có một con số, và mỗi con số có một con số khác để so. *Comparable* trở thành 4.21 so với 3.63. *Outperforming* trở thành 4.21 so với 8.27. Vì đây là tỉ lệ lỗi, số càng thấp càng tốt.

**Đổi lại.** A6 mới dài hơn bản gốc. Khi hội nghị giới hạn số từ, hãy giữ con số quan trọng nhất. Bài cũng có số về độ trễ, nhưng đo ở một cấu hình khác với tỉ lệ lỗi. Đặt hai số đó vào cùng một câu mà không ghi rõ sẽ gây hiểu nhầm, nên câu mẫu chỉ dùng tỉ lệ lỗi.

## Introduction { #introduction }

--8<-- "nhip-itn-intro.html"

| Đoạn | Nhiệm vụ | Ý trong lập luận |
|---|---|---|
| [1](#i1) | ITN là gì, vì sao cần | bài toán |
| [2](#i2) | hai nhóm phương pháp khi không cần streaming | cách đã có |
| [3](#i3) | các phương pháp streaming, vì sao chưa đủ | hạn chế và khoảng trống |
| [4](#i4) | vì sao không dùng luôn kỹ thuật của dịch đồng thời | trả lời trước một câu phản đối |
| [5](#i5) | đề xuất, kết quả, phạm vi | phương pháp và bằng chứng |
| [Đóng góp](#dong-gop) | ba gạch đầu dòng | tóm lại |

Introduction dài 857 từ, dài nhất trong bốn bài. Lý do: bài không có mục Related Work riêng, nên đoạn 2, 3, 4 phải làm luôn việc giới thiệu công trình trước.

**Cách đọc phần này.** Mỗi đoạn dưới đây có danh sách tóm tắt từng câu bằng tiếng Việt. Bấm **Mở bản gốc tại đây** để xem đoạn tiếng Anh từ arXiv, rồi đọc phần giảng bên dưới. Nên mở bản gốc ra: đọc phân tích mà không nhìn câu thật thì khó học được cách viết.

### Đoạn 1: Bài toán { #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.19492v1#S1.p1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I1.1</b> <span>Định nghĩa ITN theo đầu vào và đầu ra. (18 từ)</span></li>
<li><b>I1.2</b> <span><em>While...</em> Model nhận dạng học theo cách đọc để khớp với âm thanh, nên kết quả khó đọc và gây hại cho các bước sau như dịch máy. (31 từ)</span></li>
<li><b>I1.3</b> <span>ITN sửa ba thứ: dấu câu, viết hoa, và các cụm như số hay tên riêng. (17 từ)</span></li>
<li><b>I1.4</b> <span><em>For example...</em> <em>one point two dollars</em> thành <em>$1.20</em>. (12 từ)</span></li>
<li><b>I1.5</b> <span>Phần lớn chữ giữ nguyên, nhưng một số cụm thay đổi nhiều và phải dựa vào ngữ cảnh. (20 từ)</span></li>
<li><b>I1.6</b> <span>Vì vậy bài toán phụ thuộc ngữ cảnh. (18 từ)</span></li>
</ul>

**Mạch của đoạn.** Sáu câu đi theo sáu câu hỏi nối nhau:

| Câu | Câu hỏi | Câu trả lời |
|---|---|---|
| I1.1 | ITN là gì? | đổi dạng nói thành dạng viết |
| I1.2 | Sao máy không viết đúng ngay từ đầu? | vì cách huấn luyện buộc nó viết theo cách đọc |
| I1.3 | ITN sửa cụ thể những gì? | dấu câu, viết hoa, các cụm như số |
| I1.4 | Cho xem ví dụ? | *one point two dollars* → *$1.20* |
| I1.5 | Có khó không? | phần lớn chữ giữ nguyên, nhưng vài cụm phải dựa vào ngữ cảnh |
| I1.6 | Vậy cần gì? | model phải hiểu ngữ cảnh |

**1. Đặt ví dụ ngay sau định nghĩa.** I1.4 chỉ có 12 từ, ngắn nhất đoạn, nhưng là câu làm bài toán rõ nhất. Trước nó là định nghĩa trừu tượng, sau nó là phần bàn về độ khó. Nếu bỏ câu này, người ngoài ngành sẽ phải đoán *phrase-level transformations* ở I1.3 nghĩa là gì.

Một ví dụ tốt có cả **đầu vào** lẫn **đầu ra**. Câu *ITN handles numbers and currencies* mới có đầu vào, chưa nói số được đổi thành dạng nào.

**2. Giải thích vì sao vấn đề tồn tại.** Nhiều bài chỉ nói *kết quả của máy khó đọc*. I1.2 nói thêm lý do: khi huấn luyện, chữ phải khớp với âm thanh, nên máy học cách viết đúng như đọc. Vậy vấn đề không phải do máy kém. Máy nhận dạng có tốt tới đâu thì vấn đề này vẫn còn, nên cần một bước riêng để xử lý.

**3. Nhắc sớm điều sẽ dùng sau.** I1.5 nói phần lớn chữ được giữ nguyên. Lúc này nó chỉ giống một nhận xét phụ. Tới phương pháp, nó trở thành lý do của cả thiết kế: vì phần lớn chữ giữ nguyên nên chỉ cần chép lại, không cần gọi model viết.

Bạn cũng nên làm như vậy: đặc điểm nào phương pháp sẽ dựa vào thì nhắc tới ngay từ đoạn mô tả bài toán. Khi gặp lại, người đọc đã quen với nó.

!!! tip "Khi viết đoạn 1 của bạn"
    1. Câu đầu định nghĩa bài toán theo đầu vào và đầu ra.
    2. Có một ví dụ ngắn, đủ đầu vào và đầu ra.
    3. Có một câu giải thích vì sao vấn đề tồn tại.
    4. Câu cuối nêu đặc điểm mà phương pháp sẽ dùng tới.

### Đoạn 2: Hai nhóm phương pháp { #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.19492v1#S1.p2">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I2.1</b> <span>End-to-end tốt trên nhiều ngôn ngữ và lĩnh vực vì học thẳng từ dữ liệu. (32 từ)</span></li>
<li><b>I2.2</b> <span>Chúng thường dùng kiến trúc seq2seq. (15 từ)</span></li>
<li><b>I2.3</b> <span><em>However,</em> seq2seq dễ hallucination: câu trôi chảy mà sai nghĩa. (19 từ)</span></li>
<li><b>I2.4</b> <span><em>Additionally,</em> xử lý cả câu thì tốn tính toán và dễ sửa nhầm chữ đang đúng. (14 từ)</span></li>
<li><b>I2.5</b> <span>Hybrid <em>khắc phục các vấn đề này</em> nhờ thêm luật FST. (15 từ)</span></li>
<li><b>I2.6</b> <span>Hybrid giữ chữ gốc rất tốt <em>nhưng</em> phụ thuộc vào luật và nhãn IOB làm bằng tay. (22 từ)</span></li>
<li><b>I2.7</b> <span><em>This dependence</em> làm khó mở rộng. (21 từ)</span></li>
<li><b>I2.8</b> <span>Ngoài ra còn có model pretrained và các kỹ thuật dữ liệu. (25 từ)</span></li>
</ul>

**Mạch của đoạn.** Đoạn giới thiệu công trình trước dễ biến thành danh sách: *A làm việc này. B làm việc kia. C làm việc nọ.* Danh sách như vậy không cho biết các công trình liên quan với nhau ra sao.

Đoạn này tránh được bằng cách nối các nhóm theo quan hệ **vấn đề và cách khắc phục**:

> end-to-end tốt → nhưng dễ viết sai nghĩa → hybrid khắc phục được → nhưng phải viết luật bằng tay

Mỗi nhóm xuất hiện vì nhóm trước còn thiếu một điều. Từ nối ở đầu câu cho thấy điều đó: *However* (I2.3), *Additionally* (I2.4), rồi *Hybrid methods alleviate these problems* (I2.5).

**1. Khen trước, và khen cụ thể.** I2.1 nói end-to-end đạt kết quả tốt trên nhiều ngôn ngữ, kèm lý do là học thẳng từ dữ liệu. I2.6 nói hybrid giữ chữ gốc rất tốt. Khen cụ thể cho thấy tác giả hiểu công trình đó, nên lời phê bình ngay sau đáng tin hơn.

**2. Nối câu bằng *This* + danh từ.** Xem hai câu I2.6 và I2.7:

- I2.6 nói hybrid *depend on* (phụ thuộc vào) luật và nhãn làm bằng tay.
- I2.7 mở đầu bằng *This dependence* (sự phụ thuộc này).

Động từ *depend* biến thành danh từ *dependence*, gói lại cả ý của câu trước, rồi làm chủ ngữ của câu sau. Nguyên nhân của hạn chế vì vậy được gọi tên chính xác. Nếu I2.7 mở đầu bằng *This limits...*, chữ *This* có thể chỉ luật, chỉ nhãn, hoặc chỉ cả phương pháp.

<span class="mau">Mẫu</span> [Method] excels at [strength] but depends on [costly thing]. This dependence limits [goal].
{ .dongmau }

<span class="mau ap">Áp dụng</span> Live tools respond instantly but depend on hand-written phrases. This dependence limits them to decisions worded as expected.
{ .dongmau }

**3. Chỗ chưa tốt: câu cuối đoạn.** I2.7 đã kết đoạn gọn gàng ở hạn chế của hybrid. I2.8 lại thêm một nhóm nghiên cứu khác mà không nói nhóm này còn thiếu gì. Câu cuối đoạn là chỗ để chốt ý, và ở đây nó không giúp gì cho lập luận. Cách sửa: chuyển I2.8 lên ngay sau I2.2, nơi đang nói về các model học từ dữ liệu.

!!! tip "Khi viết đoạn về công trình trước"
    1. Gom các công trình thành hai hoặc ba nhóm.
    2. Với mỗi nhóm: cách làm, điểm mạnh, điểm thiếu, nguyên nhân.
    3. Nối nhóm sau với điểm thiếu của nhóm trước.
    4. Kết đoạn ở một hạn chế, để đoạn sau có chỗ bắt đầu.

### Đoạn 3: Khoảng trống nghiên cứu { #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.19492v1#S1.p3">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I3.1</b> <span><em>Despite...</em> ITN streaming ít được nghiên cứu dù cần cho nhận dạng giọng nói trực tiếp, họp, dịch lời nói. (36 từ)</span></li>
<li><b>I3.2</b> <span>Hệ thống trong công nghiệp thường nối nhiều bước nhỏ. (16 từ)</span></li>
<li><b>I3.3</b> <span><em>While...</em> cách này ổn định nhưng gặp khó với các cụm cần xử lý chung nhiều thứ. (22 từ)</span></li>
<li><b>I3.4</b> <span>Công trình mở đầu: hybrid streaming, gán nhãn rồi dùng luật. (30 từ)</span></li>
<li><b>I3.5</b> <span>Công trình tiếp theo: dùng model pretrained, độ trễ thấp, <em>trên một bộ dữ liệu nhỏ</em>. (34 từ)</span></li>
<li><b>I3.6</b> <span><em>However,</em> mọi phương pháp streaming hiện có đều là hybrid, nên khó mở rộng. (26 từ)</span></li>
<li><b>I3.7</b> <span><em>While...</em> seq2seq dễ mở rộng nhưng không streaming được, <em>vì</em> cross-attention phải nhìn toàn câu. (25 từ)</span></li>
</ul>

**Mạch của đoạn.** Đoạn 2 nói về ITN khi được đọc cả câu. Đoạn 3 thu hẹp lại: khi phải làm trực tiếp thì sao? Năm câu đầu nói về nhu cầu và những gì đã có, hai câu cuối nêu khoảng trống.

**1. Không dừng ở "ít người nghiên cứu".** I3.1 nói đề tài này còn *underexplored* (ít được nghiên cứu). Riêng lý do này khá yếu, vì ít người làm có thể là do không ai cần. Đoạn văn nói thêm hai điều:

- Ngay trong I3.1, bài kể ba nơi cần tới nó: nhận dạng giọng nói trực tiếp, ghi chép cuộc họp, dịch lời nói.
- Ở I3.6 và I3.7, bài chỉ ra vì sao các cách hiện có **chưa làm được**.

Vậy khoảng trống có đủ ba phần: cần thiết, đã có người thử, và chưa ai làm được vì lý do cụ thể.

**2. Nêu hạn chế ngay trong lúc mô tả.** I3.5 kể một công trình trước đạt độ trễ thấp và độ chính xác tốt. Cuối câu có thêm bốn chữ: *on a limited dataset* (trên một bộ dữ liệu nhỏ). Bài không phê bình thêm lời nào. Bốn chữ đó đủ cho thấy kết quả kia chưa chắc còn đúng ở quy mô lớn, và gạch đóng góp thứ ba sẽ nhắc tới bộ dữ liệu 5 triệu câu.

**3. Hai câu cuối là phần quan trọng nhất của introduction.** I3.6 và I3.7 chính là A2 và A3 được viết đầy đủ hơn:

| | Abstract | Introduction | Thêm gì |
|---|---|---|---|
| nhóm hybrid | A2 | I3.6 | nói rõ hai việc phải làm bằng tay: viết luật và gán nhãn |
| nhóm end-to-end | A3 | I3.7 | nói rõ bộ phận nào cần nhìn cả câu và vì sao điều đó cản trở streaming |

Cả hai câu đều có nguyên nhân: *due to* ở I3.6, *because* ở I3.7. Để ý ngữ pháp: sau *due to* là cụm danh từ, sau *because* là cả một mệnh đề.

**4. Dùng *exclusively* đúng chỗ.** I3.6 nói các phương pháp streaming hiện nay dựa **hoàn toàn** vào hybrid. Từ này làm khoảng trống rõ ràng: chưa có cái nào là end-to-end. Nó cũng là một khẳng định mạnh, chỉ cần một phản ví dụ là sai. Tác giả dùng được vì vừa kể các công trình đã có ở I3.4 và I3.5.

!!! tip "Khi viết đoạn khoảng trống"
    1. Nói vì sao bài toán cần thiết, bằng tên ứng dụng thật.
    2. Kể người ta đã thử những gì.
    3. Kết bằng một hoặc hai câu nêu điều chưa ai làm được, có *because* hoặc *due to*.

### Đoạn 4: Trả lời trước một câu phản đối { #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.19492v1#S1.p4">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I4.1</b> <span><em>To adapt...</em> Dịch đồng thời (SiMT) đã có nhiều kỹ thuật để model seq2seq chạy streaming. (23 từ)</span></li>
<li><b>I4.2</b> <span>Phần cốt lõi là read-write policy: khi nào đọc tiếp, khi nào viết ra. (29 từ)</span></li>
<li><b>I4.3</b> <span><em>For instance,</em> wait-k và monotonic attention. (27 từ)</span></li>
<li><b>I4.4</b> <span>Các cách khác: học ngưỡng, Hidden Markov Transformer, dùng LLM. (23 từ)</span></li>
<li><b>I4.5</b> <span><em>However,</em> dùng cho ITN thì thừa tính toán. (12 từ)</span></li>
<li><b>I4.6</b> <span>Khó khăn chính của SiMT là đảo thứ tự từ. (15 từ)</span></li>
<li><b>I4.7</b> <span><em>Unlike SiMT...</em> ITN chỉ đổi cục bộ và giữ nguyên thứ tự. (19 từ)</span></li>
<li><b>I4.8</b> <span><em>Because...</em> phần lớn chữ được giữ nguyên, nên cách chờ cố định có thể phản tác dụng. (21 từ)</span></li>
<li><b>I4.9</b> <span><em>Consequently,</em> chưa rõ các kỹ thuật SiMT phức tạp dùng cho ITN ra sao. (15 từ)</span></li>
</ul>

**Mạch của đoạn.** Sau đoạn 3, người trong ngành sẽ nghĩ ngay: *dịch đồng thời cũng phải vừa nghe vừa dịch, sao không lấy kỹ thuật bên đó dùng luôn?* Đoạn 4 tự nêu câu hỏi này ra rồi trả lời.

"Sao không dùng cách có sẵn?" là câu reviewer rất hay hỏi. Nếu bài đã trả lời sẵn, câu hỏi đó không còn là điểm trừ. Nếu bài im lặng, reviewer có thể cho rằng tác giả chưa nghĩ tới.

Đoạn văn chia làm hai nửa. Bốn câu đầu giới thiệu kỹ thuật dịch đồng thời. Câu I4.5 bắt đầu bằng *However* và quay sang giải thích vì sao không hợp.

**1. Không nói phương pháp kia kém.** I4.5 công nhận nó *hiệu quả cho dịch*, rồi mới nói dùng cho ITN thì thừa. Lời phê bình nhắm vào **sự không phù hợp**, không nhắm vào chất lượng. Đây là cách phê bình vừa lịch sự vừa khó phản bác.

**2. Lý do nằm ở bản chất bài toán.** Hai câu I4.6 và I4.7 đặt hai bài toán cạnh nhau:

| | Dịch đồng thời | ITN |
|---|---|---|
| Thứ tự từ | có thể đảo cả câu | giữ nguyên |
| Phần thay đổi | cả câu | vài cụm ngắn |

*The red car* sang tiếng Việt là *chiếc xe màu đỏ*: tính từ chuyển ra sau danh từ. Dịch phải chờ để biết thứ tự. ITN thì chỉ đổi *one point two dollars* thành *$1.20* tại chỗ, các từ khác đứng yên. Kỹ thuật được làm ra để xử lý việc đảo thứ tự sẽ không có ích ở đây.

**3. Đặc điểm đó dẫn thẳng tới phương pháp.** Nếu chỉ vài cụm cần đổi thì phần còn lại cứ chép nguyên. Đó chính là ý tưởng của Read–Tag–Write. Lời giải suy ra được từ đặc điểm vừa nêu, trước cả khi bài nói tên phương pháp.

<span class="mau">Mẫu</span> Unlike [neighbouring task], which needs [hard thing], [our task] only involves [simple thing]. We can therefore [design choice].
{ .dongmau }

<span class="mau ap">Áp dụng</span> Unlike article summarization, which needs the full text, live note-taking only involves one decision at a time. We can therefore write each note as soon as it is confirmed.
{ .dongmau }

**4. Chỗ có thể rút gọn.** I4.3 và I4.4 kể tên năm hướng trong dịch đồng thời, nhưng phần sau chỉ nói lại một hướng là *wait-k*, và chỉ nói gián tiếp (*fixed lags* ở I4.8). Bốn cái tên còn lại không cần cho phần sau. [Bài tiếp theo của nhóm](../viet-lai.md) trình bày cùng ý này bằng 72 từ thay vì 184 từ.

!!! tip "Khi viết đoạn này"
    1. Tự hỏi: người trong ngành sẽ đề nghị dùng cách có sẵn nào?
    2. Nêu cách đó ra, công nhận nó tốt cho việc của nó.
    3. Chỉ ra một khác biệt giữa bài toán kia và bài toán của bạn.
    4. Suy ra vì sao cách kia không hợp, và bạn sẽ làm gì khác.

### Đoạn 5: Đề xuất và phạm vi { #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.19492v1#S1.p5">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I5.1</b> <span>Model ITN đầu tiên vừa streaming vừa end-to-end, <em>theo hiểu biết của nhóm tác giả</em>. (17 từ)</span></li>
<li><b>I5.2</b> <span>Ngang baseline không streaming, hơn hybrid, không cần luật và nhãn làm bằng tay. (24 từ)</span></li>
<li><b>I5.3</b> <span>Thí nghiệm trên tiếng Việt, một ngôn ngữ khó cho ITN. (21 từ)</span></li>
<li><b>I5.4</b> <span>Phương pháp không dựa vào mẹo riêng cho tiếng Việt nên dùng được cho ngôn ngữ và kiến trúc khác. (23 từ)</span></li>
<li><b>I5.5</b> <span>Dẫn vào danh sách đóng góp. (4 từ)</span></li>
</ul>

**Mạch của đoạn.** Bốn đoạn trước đã chuẩn bị xong, nên đoạn này chỉ cần năm câu: đề xuất, kết quả, dữ liệu, phạm vi, câu dẫn.

**1. Khẳng định "đầu tiên" trong phạm vi hẹp.** I5.1 nói đây là model ITN đầu tiên **vừa streaming vừa end-to-end**. Bài không nói mình là hệ thống ITN streaming đầu tiên, vì đoạn 3 vừa kể hai hệ thống như vậy. Càng thêm điều kiện, khẳng định càng hẹp và càng dễ đúng.

Cụm *to the best of our knowledge* (theo những gì nhóm tác giả biết) là lớp bảo vệ thứ hai, vì không ai chắc mình đã đọc hết mọi bài.

**2. Kết quả viết bằng ba động từ, mỗi động từ một nhiệm vụ.** I5.2 dùng *achieves* (đạt ngang model không streaming), *outperforms* (hơn hybrid), *eliminates* (không cần luật và nhãn làm bằng tay). Động từ thứ ba nhắc lại đúng hai thứ bị nêu là hạn chế ở I2.6 và I3.6. Vấn đề nêu bằng từ nào thì được trả lời bằng chính từ đó.

**3. Trả lời trước câu hỏi về ngôn ngữ.** Người đọc quốc tế có thể hỏi: sao chỉ thử tiếng Việt? I5.3 nói tiếng Việt là trường hợp khó, nên thử ở đây là một phép kiểm tra nghiêm túc. I5.4 nói phương pháp không dùng mẹo nào riêng cho tiếng Việt. Một điểm dễ bị coi là hạn chế được trình bày như một lựa chọn có lý do.

**4. Một từ mạnh hơn bằng chứng.** I5.4 dùng *ensures* (bảo đảm) khi nói phương pháp dùng được cho ngôn ngữ khác. Bằng chứng trong bài là thử thêm một ngôn ngữ, tiếng Anh. Một ngôn ngữ thì đủ để nói *suggests* (gợi ý rằng), chưa đủ để nói *ensures*. Xem [cách chọn từ theo mức chắc chắn](../nhap-mon/viet-cau.md#muc-do).

### Đóng góp { #dong-gop }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.19492v1#S1.I1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b> <span>Công thức để model seq2seq pretrained chạy streaming: kiến trúc, hàm mục tiêu, tăng cường dữ liệu.</span></li>
<li><b>2</b> <span>Read–Tag–Write: (i) chữ không đổi thì cho qua ngay, (ii) chỉ sinh chữ khi một cụm đã đọc xong. Tăng tốc bằng cache và Copy–Paste.</span></li>
<li><b>3</b> <span>Đánh giá trên bộ dữ liệu tiếng Việt 5 triệu câu do nhóm tự xây dựng.</span></li>
</ul>

Cuối introduction thường có danh sách đóng góp (*contributions*): những điều mới mà bài mang lại. Reviewer hay quay lại danh sách này để kiểm tra xem bài có làm đúng những gì đã hứa không.

**1. Mỗi gạch mở bằng một cụm nói đủ ý.** Bài dùng dạng *[cụm danh từ]: [giải thích]*. Đọc lướt ba cụm đầu dòng là biết: một công thức để làm model streaming, một cách sinh chữ, một bộ đánh giá.

**2. Gạch thứ hai nói rõ cách hoạt động.** Nó tách thành (i) chữ không đổi thì cho qua ngay và (ii) chỉ viết lại khi một cụm đã đọc xong. Đây đúng là thông tin mà câu A5 còn thiếu. Khi viết xong introduction, bạn nên quay lại xem câu nào ở đây có thể đưa lên abstract.

**3. Một lỗi ngữ pháp nên tránh.** Gạch thứ nhất có một câu bắt đầu bằng *That together enable* đứng riêng sau dấu chấm. *That* ở đây là đại từ quan hệ, nó cần nối vào danh từ của câu trước. Đứng một mình thì câu không có mệnh đề chính. Hai cách sửa:

> We present techniques **that together enable** streaming ITN.
>
> We present three techniques. **Together, they enable** streaming ITN.

Lỗi này hay xuất hiện khi cắt một câu dài thành hai cho ngắn. Đọc to từng câu lên là cách dễ phát hiện nhất.

## Điều nên học từ bài này { #rut-ra }

1. **Kẻ bảng trước khi viết.** Hai nhóm phương pháp, hai tính chất. A2, A3, A4 là ba hàng của bảng viết thành câu.
2. **Nêu hạn chế thì nêu luôn nguyên nhân,** bằng *due to*, *because*, hoặc một tính từ như *expert-crafted*.
3. **Dùng lại từ khóa.** *Scalability* nối A2 với A3. *Streaming* nối A3, A4, A5.
4. **Tự hỏi "sao không dùng cái có sẵn?"** rồi trả lời bằng một khác biệt giữa hai bài toán.
5. **Mỗi vế của câu kết quả trả lời một vấn đề** đã nêu ở trên.

## Câu hỏi ôn tập { #on-tap }

Tự trả lời trước khi mở đáp án.

??? question "Vì sao từ *scalability* xuất hiện ở cả A2 và A3?"
    Để hai nhóm được so trên cùng một tiêu chí. Ở A2 nó là điểm yếu của nhóm hybrid. Ở A3 nó là điểm mạnh của nhóm end-to-end. Đổi sang từ đồng nghĩa thì mối liên hệ này khó thấy hơn.

??? question "Nếu bỏ hẳn đoạn 4 của introduction thì bài mất gì?"
    Lập luận về khoảng trống vẫn còn ở đoạn 3. Nhưng người đọc biết về dịch đồng thời sẽ hỏi vì sao không dùng luôn kỹ thuật đó, và bài không có câu trả lời. Ngoài ra, phương pháp mất một phần lý do: ý *thứ tự từ được giữ nguyên* chỉ có ở đoạn này.

??? question "Câu A6 dùng *comparable to* cho nhóm nào? Vì sao không dùng *outperforming*?"
    Cho nhóm không streaming. Nhóm này được đọc cả câu nên có lợi thế, và kết quả của nó vẫn tốt hơn một chút (3.63% so với 4.21% lỗi). Viết *outperforming* sẽ sai.
