# Streaming ITN

[Paper trên arXiv](https://arxiv.org/abs/2610.19492) · Interspeech 2026, Long Track · abstract 6 câu, introduction 5 đoạn

**Bài toán.** Máy nhận dạng giọng nói cho ra chữ đúng như cách đọc, ví dụ *one point two dollars*. Inverse Text Normalization (ITN) đổi chuỗi đó thành *$1.20*. *Streaming* nghĩa là phải đổi ngay khi người ta còn đang nói, không chờ hết câu.

**Nên đọc bài này trước.** Trong bốn bài, đây là bài trình bày lập luận đầy đủ nhất, từ hai nhóm phương pháp đã có tới lý do cần phương pháp mới.

## Lập luận chính { #lap-luan }

Có hai nhóm cách làm. Mỗi nhóm có đúng thứ mà nhóm kia thiếu:

| | Chạy streaming được | Không cần viết luật bằng tay |
|---|:-:|:-:|
| Hybrid (mạng gán nhãn + luật FST) | có | **không** |
| End-to-end (encoder-decoder) | **không** | có |
| Bài này | có | có |

Cả abstract lẫn introduction đều đi theo bảng này. Bảng không có trong paper, nó được dựng lại từ các câu bên dưới. Nếu dựng được một bảng như vậy cho bài của mình, bạn đã có khoảng trống nghiên cứu rõ ràng.

## Abstract

??? quote "Đọc cả abstract"
    Streaming Inverse Text Normalization (ITN) is vital for converting spoken-form outputs from streaming Automatic Speech Recognition into formatted written text. Existing streaming ITN methods rely on hybrid systems combining neural tagging with expert-crafted finite-state transducer rules, limiting scalability across domains and languages. While end-to-end models offer superior scalability by learning directly from data, standard encoder-decoder architectures are inherently non-streaming due to global attention. In this paper, we propose an efficient streaming end-to-end ITN system, adapting a pretrained text-to-text model to leverage its robust linguistic knowledge. To enable streaming, we introduce architectural adaptations, a specialized training strategy, a Read–Tag–Write decoding policy, and inference optimizations. Experiments on Vietnamese datasets show accuracy comparable to non-streaming baselines, outperforming hybrid methods while satisfying real-time latency requirements.

--8<-- "nhip-itn-abstract.html"

Sáu câu dài gần bằng nhau, từ 18 đến 22 từ. Mỗi câu làm một việc, không câu nào phải gánh nhiều ý.

<div class="cau" markdown>

**A1** Định nghĩa bài toán <small>20 từ</small>
{ .nhan #a1 }

> Streaming Inverse Text Normalization (ITN) ==is vital for converting== spoken-form outputs from streaming Automatic Speech Recognition ==into== formatted written text.

Câu này vừa nói bài toán quan trọng, vừa định nghĩa nó. Định nghĩa được viết theo **đầu vào và đầu ra**: từ chữ dạng nói sang chữ viết có định dạng. Người chưa biết ITN là gì vẫn hiểu việc cần làm.

<span class="mau">Mẫu</span> [Task] is vital for converting [input] into [output].
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Nhóm thứ nhất và điều còn thiếu <small>22 từ</small>
{ .nhan #a2 }

> Existing streaming ITN methods ==rely on== hybrid systems combining neural tagging with ==expert-crafted== finite-state transducer rules, ==limiting scalability== across domains and languages.

Nửa đầu nói nhóm hybrid làm thế nào, nửa sau nói hậu quả. Nguyên nhân nằm sẵn trong từ *expert-crafted*: luật phải do chuyên gia viết, nên sang lĩnh vực hay ngôn ngữ khác lại phải viết tiếp. Vì vậy phần *limiting scalability* đọc lên thấy hợp lý mà không cần giải thích thêm.

<span class="mau">Mẫu</span> Existing [methods] rely on [component that causes the problem], limiting [what we want].
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Nhóm thứ hai, đối xứng với nhóm thứ nhất <small>21 từ</small>
{ .nhan #a3 }

> ==While== end-to-end models offer superior ==scalability== by learning directly from data, standard encoder-decoder architectures are ==inherently non-streaming due to== global attention.

Đây là câu quan trọng nhất của abstract. Từ *scalability* ở A2 xuất hiện lại, lần này như một ưu điểm. Vế sau đưa ra nhược điểm mới là không chạy streaming được, đúng thứ mà nhóm hybrid làm được.

Câu này còn nêu **nguyên nhân** bằng *due to global attention*. *Inherently* cho biết trở ngại nằm trong kiến trúc, nên chỉ tinh chỉnh thêm thì chưa đủ. Nhờ vậy, việc A5 nhắc tới thay đổi kiến trúc là điều đã được chuẩn bị trước.

<span class="mau">Mẫu</span> While [group 2] offers [what group 1 lacks], it cannot [what group 1 has] due to [cause].
{ .dongmau }

</div>

<div class="cau" markdown>

**A4** Đề xuất <small>22 từ</small>
{ .nhan #a4 }

> In this paper, we propose an efficient ==streaming end-to-end== ITN system, ==adapting== a pretrained text-to-text model ==to leverage== its robust linguistic knowledge.

Hai từ *streaming* và *end-to-end* đứng cạnh nhau. Từ đầu là điểm mạnh của nhóm hybrid ở A2, từ sau là điểm mạnh của nhóm ở A3. Chỉ hai từ đã nói xong bài này lấp khoảng trống nào.

Vế sau cho biết điểm xuất phát (một model có sẵn) và lý do chọn nó (kiến thức ngôn ngữ đã học).

</div>

<div class="cau" markdown>

**A5** Các phần của phương pháp <small>18 từ</small>
{ .nhan #a5 }

> ==To enable streaming, we introduce== architectural adaptations, a specialized training strategy, a ==Read–Tag–Write== decoding policy, and inference optimizations.

Mục đích đứng đầu câu và nối thẳng với trở ngại *non-streaming* ở A3.

Trong bốn phần được liệt kê, chỉ *Read–Tag–Write* cho biết phương pháp làm gì: đọc, gán nhãn, rồi viết. Ba phần còn lại có thể đặt vào bất kỳ paper nào. Đây là câu yếu nhất abstract, có [gợi ý viết lại](#goi-y) ở dưới.

</div>

<div class="cau" markdown>

**A6** Kết quả <small>18 từ</small>
{ .nhan #a6 }

> Experiments on Vietnamese datasets show accuracy ==comparable to non-streaming== baselines, ==outperforming hybrid== methods while satisfying ==real-time latency== requirements.

Mỗi vế trả lời một câu ở trên:

| Vế trong A6 | Trả lời cho |
|---|---|
| ngang với model không streaming | A3: nhóm end-to-end dễ mở rộng nhưng không streaming |
| hơn nhóm hybrid | A2: nhóm đang chạy streaming |
| đạt yêu cầu về độ trễ | A5: mục tiêu streaming |

Cách so sánh cũng có chừng mực: với nhóm mạnh hơn thì nói *comparable*, với nhóm yếu hơn mới nói *outperforming*. Điểm thiếu là không có con số nào.

<span class="mau">Mẫu</span> Experiments on [data] show [metric] comparable to [upper bound], outperforming [direct rival] while meeting [constraint].
{ .dongmau }

</div>

### Gợi ý viết lại A5 và A6 { #goi-y }

Hai câu dưới do repo này viết. Số lấy từ Bảng 1 và mục 4.2 của paper.

> <b class="so">A5</b> To enable streaming, a Read–Tag–Write policy copies unchanged words straight to the output and calls the decoder only for spans that need rewriting.
>
> <b class="so">A6</b> On 50k Vietnamese test sentences, the fully cached model reaches 4.21% word error rate, about half that of a hybrid baseline (8.27%) and close to the best non-streaming model (3.63%), with a 95th-percentile latency of 165.5 ms per chunk.

A5 mới bỏ bớt ba phần để giải thích kỹ một phần. Người đọc biết được ý tưởng thay vì biết số lượng thành phần. Khi viết thật, cần ghi thêm rằng WER là trung bình trên nhiều cỡ chunk, còn độ trễ được đo ở một cấu hình riêng.

## Introduction

--8<-- "nhip-itn-intro.html"

| Đoạn | Việc của đoạn |
|---|---|
| [1](#i1) | ITN là gì và vì sao cần ngữ cảnh |
| [2](#i2) | Hai nhóm phương pháp khi không cần streaming |
| [3](#i3) | Các phương pháp streaming và vì sao chưa đủ |
| [4](#i4) | Kỹ thuật mượn từ dịch đồng thời và vì sao không dùng thẳng được |
| [5](#i5) | Đề xuất, kết quả, phạm vi |
| [Đóng góp](#dong-gop) | Ba gạch đầu dòng |

Bài không có mục Related Work riêng, nên đoạn 2, 3, 4 làm luôn việc đó. Đây là lý do introduction dài 857 từ, dài nhất trong bốn bài.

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

**Ví dụ ngắn đặt ngay sau định nghĩa.** I1.4 là câu ngắn nhất đoạn nhưng làm rõ bài toán nhất. Nó có đủ hai đầu: chữ đi vào và chữ đi ra.

**Giải thích vì sao vấn đề tồn tại.** I1.2 cho biết chữ dạng nói không phải do máy làm sai. Đó là hệ quả của cách huấn luyện. Nhờ câu này, ITN hiện ra như một bước cần thiết.

**Hai câu cuối chuẩn bị cho phần sau.** I1.5 nói phần lớn chữ được giữ nguyên. Điều này trở thành cơ sở của phương pháp: chữ giữ nguyên thì chép thẳng, không cần gọi decoder. I1.6 nói bài toán cần ngữ cảnh, và mục 2.4 dùng lại ý này để giải thích vì sao model giữ toàn bộ lịch sử.

!!! tip "Rút ra"
    Đoạn mở đầu nên nhắc sớm đặc điểm mà phương pháp sẽ dựa vào. Khi đọc tới phương pháp, người đọc đã có sẵn thông tin đó.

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

**Nhóm sau trả lời điểm yếu của nhóm trước.** Đoạn này không liệt kê từng nhóm tách rời. Nó đi theo một chuỗi:

> end-to-end tốt → nhưng hallucination → hybrid sửa được → nhưng phải viết luật bằng tay

Mỗi phương pháp xuất hiện vì phương pháp trước còn thiếu điều gì đó, nên đoạn văn có hướng đi.

**Nối câu bằng *This* + danh từ.** I2.6 dùng động từ *depend*. I2.7 mở đầu bằng *This dependence*. Danh từ này gói lại cả ý của câu trước rồi dùng làm chủ ngữ mới. Nếu chỉ viết *This limits...*, người đọc phải đoán *this* là gì.

<span class="mau">Mẫu</span> [Method] excels at [strength] but depends on [costly thing]. This dependence limits [goal].
{ .dongmau }

**Điểm yếu: câu cuối đoạn.** I2.7 đã kết đoạn rất gọn. I2.8 thêm một nhóm nghiên cứu khác mà không nói nó còn thiếu gì, nên đoạn kết thúc lơ lửng. Đưa I2.8 lên sau I2.2 thì mạch văn sẽ chặt hơn.

### Đoạn 3: Khoảng trống nghiên cứu { #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.19492v1#S1.p3">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I3.1</b> <span><em>Despite...</em> ITN streaming ít được nghiên cứu dù cần cho phụ đề trực tiếp, họp, dịch nói. (36 từ)</span></li>
<li><b>I3.2</b> <span>Hệ thống trong công nghiệp thường nối nhiều bước nhỏ. (16 từ)</span></li>
<li><b>I3.3</b> <span><em>While...</em> cách này ổn định nhưng gặp khó với các cụm cần xử lý chung nhiều thứ. (22 từ)</span></li>
<li><b>I3.4</b> <span>Công trình mở đầu: hybrid streaming, gán nhãn rồi dùng luật. (30 từ)</span></li>
<li><b>I3.5</b> <span>Công trình tiếp theo: dùng model pretrained, độ trễ thấp, <em>trên một bộ dữ liệu nhỏ</em>. (34 từ)</span></li>
<li><b>I3.6</b> <span><em>However,</em> mọi phương pháp streaming hiện có đều là hybrid, nên khó mở rộng. (26 từ)</span></li>
<li><b>I3.7</b> <span><em>While...</em> seq2seq dễ mở rộng nhưng không streaming được, <em>vì</em> cross-attention phải nhìn toàn câu. (25 từ)</span></li>
</ul>

**Hai câu cuối là trung tâm của introduction.** I3.6 và I3.7 mở rộng A2 và A3, và chính là [bảng hai điều kiện](#lap-luan) ở đầu trang. Cả hai đều có nguyên nhân đi kèm: *due to* ở I3.6, *because* ở I3.7.

**Khoảng trống không dừng ở mức "ít người làm".** I3.1 nói đề tài *underexplored*. Riêng lý do này khá yếu, vì có thể ít người làm do không cần. Bài đi tiếp hai bước: nêu ứng dụng cần nó (I3.1), rồi nêu vì sao các cách hiện có chưa làm được (I3.6, I3.7).

**Nêu hạn chế ngay trong lúc mô tả.** I3.5 khen công trình trước đạt độ trễ thấp và độ chính xác tốt, rồi thêm ở cuối câu là *on a limited dataset*. Chỉ bốn từ là đủ cho thấy kết quả đó chưa chắc đúng ở quy mô lớn.

### Đoạn 4: Kỹ thuật từ dịch đồng thời { #i4 }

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

**Trả lời câu hỏi "sao không dùng cái có sẵn?".** Sau đoạn 3, người trong ngành sẽ nghĩ ngay tới dịch đồng thời, vì lĩnh vực đó đã giải bài toán streaming. Đoạn này tự nêu ra hướng đó rồi giải thích vì sao chưa phù hợp.

**Lý do nằm ở bản chất bài toán.** Bài không nói SiMT kém. I4.5 công nhận nó hiệu quả cho dịch. I4.7 chỉ ra hai bài toán khác nhau ở đâu:

| | Dịch đồng thời | ITN |
|---|---|---|
| Thứ tự từ | có thể đảo cả câu | giữ nguyên |
| Phạm vi thay đổi | toàn câu | một vài cụm ngắn |

**Đặc điểm đó dẫn thẳng tới phương pháp.** Nếu chỉ vài cụm cần đổi, model có thể chép các từ còn lại và chỉ gọi decoder cho các cụm đó. Đây chính là Read–Tag–Write. Mục 2.3 mở đầu bằng cách nhắc lại đúng sự khác biệt này.

<span class="mau">Mẫu</span> Unlike [neighbouring task], which needs [hard thing], [our task] only involves [simple thing]. We can therefore [design choice].
{ .dongmau }

**Điểm có thể rút gọn.** I4.3 và I4.4 kể tên năm hướng, nhưng lập luận phía sau chỉ cần wait-k. [Bài tiếp theo](../viet-lai.md) trình bày cùng lập luận này bằng 72 từ thay vì 184 từ.

### Đoạn 5: Đề xuất và phạm vi { #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.19492v1#S1.p5">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I5.1</b> <span>Model ITN đầu tiên vừa streaming vừa end-to-end, <em>theo hiểu biết của nhóm tác giả</em>. (17 từ)</span></li>
<li><b>I5.2</b> <span>Ngang baseline không streaming, hơn hybrid, không cần luật và nhãn làm bằng tay. (24 từ)</span></li>
<li><b>I5.3</b> <span>Thí nghiệm trên tiếng Việt, một ngôn ngữ khó cho ITN. (21 từ)</span></li>
<li><b>I5.4</b> <span>Phương pháp không dựa vào mẹo riêng cho tiếng Việt nên dùng được cho ngôn ngữ và kiến trúc khác. (23 từ)</span></li>
<li><b>I5.5</b> <span>Dẫn vào danh sách đóng góp. (4 từ)</span></li>
</ul>

**Tuyên bố "đầu tiên" có phạm vi hẹp.** Bài không nói mình là hệ thống ITN streaming đầu tiên, vì đoạn 3 vừa kể hai hệ thống như vậy. Nó chỉ nhận là hệ thống đầu tiên có *cả hai* tính chất. Đoạn 3 đã chuẩn bị sẵn cho câu này.

**Ba động từ, ba lời đáp.** I5.2 dùng *achieves*, *outperforms*, *eliminates*. Động từ cuối nhắc lại đúng hai thứ bị chê ở I2.6 là luật FST và nhãn IOB.

**Trả lời trước câu hỏi về ngôn ngữ.** Người đọc quốc tế có thể hỏi vì sao chỉ thử tiếng Việt. I5.3 biến lựa chọn này thành một phép thử khó. I5.4 nói phương pháp không bị bó trong tiếng Việt.

**Điểm cần cẩn thận:** I5.4 dùng *ensures* cho khả năng dùng ở ngôn ngữ khác. Bằng chứng trong bài là thêm tiếng Anh (mục 4.6). Kết quả đó đủ để viết *suggests*, chưa đủ cho *ensures*.

### Đóng góp { #dong-gop }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.19492v1#S1.I1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b> <span>Công thức để model seq2seq pretrained chạy streaming: kiến trúc, hàm mục tiêu, tăng cường dữ liệu.</span></li>
<li><b>2</b> <span>Read–Tag–Write: (i) chữ không đổi thì cho qua ngay, (ii) chỉ sinh chữ khi một cụm đã đọc xong. Tăng tốc bằng cache và Copy–Paste.</span></li>
<li><b>3</b> <span>Đánh giá trên bộ dữ liệu tiếng Việt 5 triệu câu do nhóm tự xây dựng.</span></li>
</ul>

**Mỗi gạch bắt đầu bằng một cụm danh từ**, sau dấu hai chấm mới giải thích. Đọc lướt ba cụm đầu dòng là biết bài đóng góp gì.

**Gạch thứ hai giải thích được cơ chế.** Hai ý (i) và (ii) đúng là thứ mà A5 còn thiếu.

**Lỗi nên tránh:** gạch thứ nhất có một câu bị cắt đôi. Vế bắt đầu bằng *That together enable* thiếu mệnh đề chính, lẽ ra phải nối vào câu trước bằng *that together enable* hoặc viết thành *Together, these enable*.

## Điều nên học từ bài này

1. Dựng bảng hai điều kiện trước khi viết. A2, A3, A4 là bảng đó viết thành câu.
2. Khi nêu hạn chế, nêu luôn nguyên nhân: *due to*, *because*.
3. Tự đặt câu hỏi "sao không dùng cái có sẵn?" và trả lời bằng đặc điểm của bài toán.
4. Để mỗi vế trong câu kết quả đáp lại một câu ở phần vấn đề.
