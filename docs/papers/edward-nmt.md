# EDWARD-NMT

[Paper trên arXiv](https://arxiv.org/abs/2610.32115) · EMNLP 2026 Findings · abstract 7 câu, introduction 4 đoạn

Tên đầy đủ: *Elastic Dimensions With Adaptive Routing and Dual-consistency for Neural Machine Translation*.

Introduction của bài này ngắn nhất trong bốn bài (374 từ) nhưng cấu trúc rõ nhất: **mỗi vấn đề có một lời giải, theo đúng thứ tự**. Đây là khuôn dễ làm theo nhất cho người mới viết.

Trang này chỉ nói về abstract và introduction. Bản phân tích cả bài có ở [một repo khác](https://tuandung222.github.io/emnlp-findings-writing-anatomy/).

!!! tip "Bài này được dựng lên từ kết quả như thế nào?"
    Trang này phân tích các câu **đã viết**. Trang [tình huống](../tinh-huong/edward-nmt.md) đi trước một bước: giả sử bạn chỉ có bảng kết quả, làm sao chọn được điều để nói và viết ra những câu này?

## Hiểu nhanh bài toán { #bai-toan }

*Mixture-of-Experts* (MoE) là kiểu model có nhiều mạng con, gọi là *expert*. Mỗi chữ đi vào chỉ được gửi tới vài expert. Giống một phòng khám có nhiều bác sĩ chuyên khoa: bệnh nhân chỉ gặp một hai người, không gặp tất cả.

Model kiểu này dịch tốt, nhưng khó chạy trên máy yếu vì hai lý do:

- Vẫn phải giữ **tất cả** expert trong bộ nhớ, dù mỗi lúc chỉ dùng vài cái.
- Chữ dễ hay khó đều được gửi tới cùng một số lượng expert.

Bài này làm một model huấn luyện một lần, sau đó cắt được thành nhiều cỡ cho các loại máy khác nhau.

## Lập luận chính { #lap-luan }

| | Vấn đề | Cách đã có và hạn chế | Lời giải |
|---|---|---|---|
| **Bộ nhớ** | phải giữ toàn bộ expert | adapter: nhẹ hơn nhưng vẫn cố định một cỡ | expert co giãn được kích thước |
| **Tính toán** | chữ nào cũng tốn như nhau | Neural Architecture Search (NAS): phải qua nhiều bước phức tạp | mỗi chữ tự quyết định cần bao nhiêu expert |
| **Chất lượng** | cắt nhỏ thì dễ dịch kém đi | | thêm một ràng buộc khi huấn luyện để bản nhỏ vẫn dịch tốt |

Đọc bảng theo hàng ngang, bạn thấy mỗi vấn đề đi thẳng tới một lời giải. Hàng thứ ba hơi khác: đây là rủi ro **do chính lời giải thứ nhất tạo ra**. Bài nêu ra và xử lý luôn. Khi phương pháp của bạn có tác dụng phụ, nói ra trước vẫn tốt hơn để reviewer tìm thấy.

## Abstract { #abstract }

??? quote "Đọc cả abstract"
    Sparse Mixture-of-Experts (MoE) is a powerful paradigm for scaling Neural Machine Translation (NMT) and managing language heterogeneity. However, practical limitations hinder its deployment on resource-constrained devices: the entire expert pool must remain in memory, and the per-token compute budget is statically fixed during training by rigid top-k routing. We introduce EDWARD-NMT (Elastic Dimensions With Adaptive Routing and Dual-consistency for NMT), a novel MoE encoder-decoder architecture designed for a “train once, deploy anywhere” paradigm that exposes a family of deployable sub-networks at inference time. EDWARD-NMT integrates three key innovations: (i) Matryoshka-style elastic dimensions to flexibly reduce the memory footprint; (ii) an adaptive sigmoid router with a learned, task-conditioned threshold, allowing each token to dynamically determine its active expert count; and (iii) a dual-consistency objective to maximize the performance of the extracted sub-networks. Extensive experiments on PhoMT (En↔Vi), WMT-14 (En↔De), multilingual OPUS-16, and a multi-domain De↔En benchmark validate our approach. The full-capacity architecture matches or exceeds strong MoE baselines with improved parameter efficiency. Furthermore, the sub-networks seamlessly extracted from a single checkpoint consistently outperform comparably sized dense Transformers without any retraining.

--8<-- "nhip-edward-abstract.html"

| Câu | Nhiệm vụ |
|---|---|
| A1 | hướng nghiên cứu và điểm mạnh của nó |
| A2 | hai vấn đề |
| A3 | tên và lợi ích của phương pháp |
| A4 | ba phần của phương pháp |
| A5 | phạm vi thí nghiệm |
| A6 | kết quả của bản lớn nhất |
| A7 | kết quả của các bản nhỏ |

Câu dài dần tới A4 (48 từ) rồi ngắn lại ở phần kết quả.

<div class="cau" markdown>

**A1** Giới thiệu hướng nghiên cứu <small>17 từ</small>
{ .nhan #a1 }

> Sparse Mixture-of-Experts (MoE) ==is a powerful paradigm for== scaling Neural Machine Translation (NMT) and managing language heterogeneity.

**Câu này nói gì.** MoE là một hướng mạnh để mở rộng model dịch máy và xử lý nhiều ngôn ngữ khác nhau.

**Nhiệm vụ.** Giới thiệu hướng nghiên cứu, kèm lời khen.

**Viết như thế nào.** Vì sao mở bài bằng lời khen một thứ mà mình sắp phê bình? Vì MoE phải đáng dùng thì việc sửa nó mới đáng làm. Nếu câu đầu nêu nhược điểm ngay, câu hỏi tự nhiên sẽ là: sao không dùng cái khác?

Lời khen cũng có nội dung: tốt cho việc *scaling* và cho việc *managing language heterogeneity*. Nó không dừng ở *MoE is popular*.

<span class="mau">Mẫu</span> [Approach] is a powerful paradigm for [benefit 1] and [benefit 2].
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Hai vấn đề trong một câu <small>31 từ</small>
{ .nhan #a2 }

> However, practical limitations hinder its deployment on resource-constrained devices<mark>:</mark> the ==entire== expert pool must remain in memory, and the per-token compute budget is ==statically fixed== during training by ==rigid== top-k routing.

**Câu này nói gì.** Nhưng khó đưa nó lên thiết bị yếu, vì phải giữ toàn bộ expert trong bộ nhớ, và lượng tính cho mỗi chữ bị cố định từ lúc huấn luyện.

**Nhiệm vụ.** Nêu hai vấn đề.

**Viết như thế nào.** **Dấu hai chấm** chia câu làm hai. Trước nó là nhận định chung: *khó triển khai trên thiết bị yếu*. Sau nó là hai lý do.

Ba từ **entire** (toàn bộ), **statically** (tĩnh), **rigid** (cứng) cùng gợi ra một ý: mọi thứ đang bị cố định. Câu A4 sẽ trả lời bằng ba từ đối lại. Khi viết phần vấn đề, bạn nên chọn từ sao cho lời giải có thể nói ngược lại được.

<span class="mau">Mẫu</span> However, [difficulty] hinders [use]: [limit 1], and [limit 2].
{ .dongmau }

<span class="mau ap">Áp dụng</span> However, two limits hinder its use in live meetings: the full transcript must be available, and the output is rewritten every time.
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Tên và lợi ích <small>35 từ</small>
{ .nhan #a3 }

> We introduce EDWARD-NMT (==E==lastic ==D==imensions ==W==ith ==A==daptive ==R==outing and ==D==ual-consistency for NMT), a novel MoE encoder-decoder architecture designed for a ==“train once, deploy anywhere”== paradigm that exposes a family of deployable sub-networks at inference time.

**Câu này nói gì.** Giới thiệu EDWARD-NMT, một kiến trúc huấn luyện một lần rồi dùng được ở nhiều nơi, vì có thể tách ra nhiều model con.

**Nhiệm vụ.** Nêu tên phương pháp và lợi ích chính.

**Viết như thế nào.** Có hai điểm.

*Tên viết tắt kể được nội dung.* *E* và *D* là *Elastic Dimensions*, *W* là *With*, *A* và *R* là *Adaptive Routing*, *D* cuối là *Dual-consistency*. Ba phần của phương pháp nằm sẵn trong tên, theo đúng thứ tự sẽ trình bày ở A4.

*Lợi ích nói bằng lời thường.* *Train once, deploy anywhere* (huấn luyện một lần, dùng mọi nơi) không có thuật ngữ nào. Người không hiểu *elastic dimensions* vẫn hiểu câu này. Trong một abstract nhiều thuật ngữ, nên có ít nhất một cụm như vậy.

**Chỗ chưa tốt.** Câu 35 từ, vừa giải thích tên viết tắt vừa nêu loại model vừa nêu lợi ích. Phần trong ngoặc nằm giữa tên phương pháp và lời giải thích, nên người đọc phải nhảy qua nó mới biết EDWARD-NMT là gì.

</div>

<div class="cau" markdown>

**A4** Ba phần của phương pháp <small>48 từ</small>
{ .nhan #a4 }

> EDWARD-NMT integrates three key innovations: ==(i)== Matryoshka-style ==elastic== dimensions ==to== flexibly reduce the memory footprint; ==(ii)== an ==adaptive== sigmoid router with a learned, task-conditioned threshold, ==allowing== each token to ==dynamically== determine its active expert count; and ==(iii)== a dual-consistency objective ==to== maximize the performance of the extracted sub-networks.

**Câu này nói gì.** Phương pháp có ba phần: (i) expert co giãn kích thước để giảm bộ nhớ, (ii) bộ chia cho phép mỗi chữ tự quyết định dùng bao nhiêu expert, (iii) một ràng buộc khi huấn luyện để các bản nhỏ vẫn tốt.

**Nhiệm vụ.** Mô tả phương pháp.

**Viết như thế nào.** Câu 48 từ nhưng theo được, nhờ mỗi phần có cùng cấu trúc: *[tên kỹ thuật] + [để làm gì]*.

| | Tên kỹ thuật | Để làm gì | Trả lời vấn đề nào ở A2 |
|---|---|---|---|
| (i) | *Matryoshka-style elastic dimensions* | *to flexibly reduce the memory footprint* | bộ nhớ |
| (ii) | *adaptive sigmoid router* | *allowing each token to dynamically determine...* | tính toán cố định |
| (iii) | *dual-consistency objective* | *to maximize the performance of...* | rủi ro do (i) tạo ra |

Ba từ đối lại với A2 xuất hiện đúng chỗ: **elastic** đối với *entire*, **adaptive** đối với *rigid*, **dynamically** đối với *statically*.

*Matryoshka* là tên búp bê Nga lồng vào nhau. Hình ảnh này gợi đúng ý: model nhỏ nằm gọn trong model lớn. Đây là tên có sẵn từ công trình trước, và là một ví dụ về tên gọi giúp hình dung được cơ chế.

<span class="mau">Mẫu</span> [NAME] combines three parts: (i) [part 1] to [fix problem 1]; (ii) [part 2] to [fix problem 2]; and (iii) [part 3] to [handle the side effect].
{ .dongmau }

<span class="mau ap">Áp dụng</span> LiveMinutes combines three parts: (i) a learned detector to catch new wordings; (ii) a short-memory reader to run live; and (iii) a confirmation rule to avoid false notes.
{ .dongmau }

</div>

<div class="cau" markdown>

**A5** Phạm vi thí nghiệm <small>17 từ</small>
{ .nhan #a5 }

> Extensive experiments on ==PhoMT (En↔Vi), WMT-14 (En↔De), multilingual OPUS-16, and a multi-domain De↔En benchmark== validate our approach.

**Câu này nói gì.** Thí nghiệm trên bốn bộ dữ liệu dịch máy.

**Nhiệm vụ.** Cho biết đã thử ở đâu.

**Viết như thế nào.** Phần có ích là tên bốn bộ dữ liệu. Người trong ngành nhìn tên là biết quy mô và ngôn ngữ.

Phần có thể bỏ là *Extensive experiments ... validate our approach*. *Extensive* là tự khen. *Validate our approach* không nói kết quả ra sao. Có thể gộp câu này vào A6: *On four benchmarks (PhoMT, WMT-14, ...), the full-capacity model matches...*

</div>

<div class="cau" markdown>

**A6** Kết quả của bản đầy đủ <small>13 từ</small>
{ .nhan #a6 }

> ==The full-capacity architecture== matches or exceeds strong MoE baselines with improved parameter efficiency.

**Câu này nói gì.** Bản đầy đủ bằng hoặc hơn các model MoE mạnh, và dùng tham số hiệu quả hơn.

**Nhiệm vụ.** Kết quả của bản lớn nhất.

**Viết như thế nào.** Chủ ngữ là *The full-capacity architecture*, không phải *Our method*. Nhờ vậy câu này rõ là chỉ nói về bản lớn. Các bản nhỏ có câu riêng ở A7. Khi phương pháp có nhiều phiên bản, hãy để chủ ngữ nói rõ đang nói về phiên bản nào.

*Matches or exceeds* (bằng hoặc hơn) thừa nhận rằng có chỗ chỉ bằng.

</div>

<div class="cau" markdown>

**A7** Kết quả của các bản nhỏ <small>18 từ</small>
{ .nhan #a7 }

> Furthermore, ==the sub-networks== seamlessly extracted from ==a single checkpoint== consistently outperform ==comparably sized== dense Transformers ==without any retraining==.

**Câu này nói gì.** Các bản nhỏ tách ra từ cùng một model vẫn tốt hơn model thường có kích thước tương đương, mà không phải huấn luyện lại.

**Nhiệm vụ.** Kết quả của các bản nhỏ. Đây là điểm chính của phương pháp nên được đặt ở cuối, chỗ dễ nhớ.

**Viết như thế nào.** Câu nhắc lại lời hứa *train once, deploy anywhere* ở A3 bằng từ cụ thể hơn:

| Lời hứa ở A3 | Bằng chứng ở A7 |
|---|---|
| *train once* | *a single checkpoint, without any retraining* |
| *deploy anywhere* | *sub-networks* ở nhiều kích thước |

*Comparably sized* (kích thước tương đương) làm phép so sánh trở nên công bằng. Model lớn thắng model nhỏ là chuyện bình thường. Thắng khi cùng kích thước mới đáng nói.

**Chỗ thiếu.** Như bài ITN, cả abstract không có con số nào.

</div>

### Gợi ý viết lại phần kết quả { #goi-y }

Do repo này viết. Số lấy từ mục 5.1 và Bảng 3 của paper, trên bộ dữ liệu dịch Đức-Anh nhiều lĩnh vực.

> <b class="so">A5-A6</b> On a five-domain German-English benchmark, the full model exceeds a dense Transformer by 0.62 BLEU while activating 161M parameters instead of 210M.
>
> <b class="so">A7</b> The smallest sub-network, taken from the same checkpoint without retraining, activates 57M parameters and still improves on the smaller Transformer by 0.49 BLEU.

**Đổi gì.** Ba câu thành hai. Mỗi kết quả có con số, tên thước đo và đối tượng so sánh. Bù lại, bản này chỉ nói về một trong bốn bộ dữ liệu. Nếu còn chỗ, thêm một câu cho biết ba bộ còn lại có cùng xu hướng hay không.

## Introduction { #introduction }

--8<-- "nhip-edward-intro.html"

| Đoạn | Nhiệm vụ | Số câu |
|---|---|--:|
| [1](#i1) | bài toán và hướng giải quen thuộc | 2 |
| [2](#i2) | hai hạn chế và khoảng trống | 6 |
| [3](#i3) | cách giải, đúng thứ tự của đoạn 2 | 4 |
| [4](#i4) | kết quả, rồi ba gạch đóng góp | 4 |

Phần nói về công trình trước nằm ở mục Related Work riêng, nên introduction rất gọn.

### Đoạn 1: Bài toán { #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I1.1</b> <span>Dịch máy khó vì dữ liệu trộn nhiều ngôn ngữ và lĩnh vực. (24 từ)</span></li>
<li><b>I1.2</b> <span>MoE xử lý được nhờ đưa mỗi token tới vài expert, mà lượng tính cho mỗi token vẫn vừa phải. (25 từ)</span></li>
</ul>

**Mạch của đoạn.** Hai câu là đủ. Câu đầu nêu khó khăn của dịch máy: dữ liệu trộn nhiều ngôn ngữ và lĩnh vực. Câu sau nêu hướng giải quen thuộc: MoE.

**1. Đi thẳng vào khó khăn.** Câu đầu không nói *machine translation is important*. Nó nói cái gì **khó** trong dịch máy. Ở hội nghị này ai cũng biết dịch máy là gì, nên không cần giới thiệu. Mức giới thiệu tùy thuộc vào người đọc: bài ITN phải định nghĩa vì ít người biết ITN, bài này thì không.

**2. Khen một điểm rồi xem lại chính điểm đó.** I1.2 khen MoE giữ lượng tính cho mỗi chữ ở mức vừa phải. Sang đoạn 2, I2.4 xem lại chính chuyện lượng tính: nó vừa phải, nhưng chữ dễ hay khó đều tốn như nhau. Đoạn 1 đặt sẵn khái niệm, đoạn 2 chỉ ra chỗ chưa ổn.

### Đoạn 2: Hai hạn chế { #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p2">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I2.1</b> <span><em>Despite...</em> MoE tốt nhưng khó triển khai trên thiết bị yếu. (10 từ)</span></li>
<li><b>I2.2</b> <span><em>First,</em> tốn bộ nhớ. (9 từ)</span></li>
<li><b>I2.3</b> <span><em>While...</em> adapter giảm được, nhưng model vẫn cố định. (12 từ)</span></li>
<li><b>I2.4</b> <span><em>Second,</em> token nào cũng tốn tính toán như nhau. (17 từ)</span></li>
<li><b>I2.5</b> <span><em>Although...</em> NAS làm được, nhưng nhiều bước phức tạp. (13 từ)</span></li>
<li><b>I2.6</b> <span><em>Consequently,</em> chưa có cách chung để điều chỉnh cả hai lúc chạy. (17 từ)</span></li>
</ul>

**Mạch của đoạn.** Chỉ cần đọc từ đầu tiên của mỗi câu là thấy cả lập luận:

> **Despite** (dù tốt) → **First** (vấn đề một) → **While** (cách chữa một, chưa đủ) → **Second** (vấn đề hai) → **Although** (cách chữa hai, chưa đủ) → **Consequently** (vậy còn thiếu gì)

Đây là khung rất dễ làm theo. Mỗi vấn đề có đúng hai câu: một câu nêu vấn đề, một câu nói người ta đã chữa thế nào và còn thiếu gì.

**1. Nêu vấn đề bằng câu ngắn.** I2.1 có 10 từ, I2.2 có 9 từ. Vấn đề ngắn gọn thì dễ nhớ. Phần giải thích để cho câu sau.

**2. Luôn nói người khác đã thử gì.** Sau mỗi vấn đề, bài kể một cách chữa đã có. Nếu chỉ nêu vấn đề thì không rõ đã có ai xử lý chưa. Hai câu I2.3 và I2.5 nói luôn điều đó, bằng khuôn *While/Although [cách chữa] [được gì], [còn thiếu gì]*.

**3. Câu cuối giải thích vì sao cần một bài mới.** Từng vấn đề đã có người xử lý một phần. I2.6 nói điều còn thiếu là một cách chung để điều chỉnh **cả hai** (bộ nhớ và tính toán) ngay lúc chạy. Khoảng trống nằm ở chữ *cả hai*, giống bảng hai cột của bài ITN.

<span class="mau">Mẫu</span> Despite [strength], [approach] faces [difficulty]. First, [problem 1]. While [fix A] helps, it still [shortfall]. Second, [problem 2]. Although [fix B] can [benefit], it requires [cost]. Consequently, we lack [one thing that solves both].
{ .dongmau }

<span class="mau ap">Áp dụng</span> Despite their quality, summarizers are hard to use in live meetings. First, they need the full transcript. While splitting it into chunks helps, decisions that span two chunks are lost. Second, they rewrite the whole summary each time. Although caching can reduce this cost, readers still see notes change. Consequently, we lack a note-taker that is both immediate and stable.
{ .dongmau }

### Đoạn 3: Cách giải { #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p3">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I3.1</b> <span><em>To address...</em> Giới thiệu phương pháp với hai kiểu thích ứng. (30 từ)</span></li>
<li><b>I3.2</b> <span><em>To overcome...</em> bộ nhớ: cắt được expert theo kích thước. (24 từ)</span></li>
<li><b>I3.3</b> <span><em>To eliminate...</em> tính toán: thay top-k bằng router sigmoid. (28 từ)</span></li>
<li><b>I3.4</b> <span><em>Finally, to ensure...</em> chất lượng: thêm loss dual-consistency. (28 từ)</span></li>
</ul>

**Mạch của đoạn.** Bốn câu, câu nào cũng mở bằng một cụm nêu mục đích:

| Câu | Mục đích (nêu trước) | Kỹ thuật (nêu sau) | Trả lời câu |
|---|---|---|---|
| I3.1 | *To address these gaps* | giới thiệu phương pháp | I2.6 |
| I3.2 | *To overcome memory bottlenecks* | expert co giãn | I2.2 |
| I3.3 | *To eliminate rigid compute constraints* | bộ chia thích ứng | I2.4 |
| I3.4 | *Finally, to ensure...* | ràng buộc dual-consistency | rủi ro do I3.2 tạo ra |

**1. Vì sao nêu mục đích trước?** Lấy I3.2 làm ví dụ. *Matryoshka representation learning* là một thuật ngữ lạ. Nhưng khi đọc tới nó, bạn đã biết nó dùng để giảm bộ nhớ. Bạn chưa hiểu cách làm, nhưng đã biết nó để làm gì, và như vậy đủ để đọc tiếp. Đảo lại, *We make the experts Matryoshka-style in order to save memory*, thì người đọc phải mang một cái tên lạ tới cuối câu mới biết lý do.

**2. Dùng lại từ khóa của đoạn 2.** *Bottlenecks* có ở I2.1 và I3.2. *Rigid* có ở I2.4 và I3.3. Nhờ vậy vấn đề và lời giải tự khớp với nhau, không cần thêm câu nối.

**3. Đừng để câu nào cũng mở giống nhau.** Bốn câu liền nhau mở bằng *To...* là vừa. Nếu có sáu, bảy câu như vậy, đoạn văn sẽ giống một danh sách và nên đổi thành gạch đầu dòng.

### Đoạn 4 và đóng góp { #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p4">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I4.1</b> <span>Bốn bộ dữ liệu, giống A5. (17 từ)</span></li>
<li><b>I4.2</b> <span>Bản đầy đủ hơn Transformer Big, các bản nhỏ vẫn tốt. (17 từ)</span></li>
<li><b>I4.3</b> <span>Bản lớn ngang các MoE gọn nhẹ, bản nhỏ nhất hơn Transformer Base, tất cả từ một checkpoint. (26 từ)</span></li>
<li><b>I4.4</b> <span>Dẫn vào danh sách đóng góp. (6 từ)</span></li>
</ul>

**1. Chỉ báo cáo bản lớn nhất và nhỏ nhất.** Model có bốn cỡ, nhưng I4.3 chỉ nói bản lớn nhất và bản nhỏ nhất, mỗi bản so với một nhóm phù hợp với nó. Hai bản này cho thấy khoảng làm việc của phương pháp. Bảng đầy đủ để dành cho phần kết quả.

**2. Ba gạch đóng góp dùng ba động từ khác nhau.** *We **propose*** cho kiến trúc, *We **formulate*** cho hàm mục tiêu, *We **demonstrate*** cho kết quả thí nghiệm. Mỗi động từ cho biết loại đóng góp. Mỗi gạch chỉ có một câu, cả danh sách 71 từ, gọn nhất trong bốn bài.

**3. Chỗ chưa tốt.** Đoạn này không có con số nào. I4.1 kể lại bốn bộ dữ liệu của A5 mà không thêm gì ngoài trích dẫn. Có thể thay bằng lý do chọn bốn bộ này: một bộ tiếng Việt, một bộ chuẩn của ngành, một bộ nhiều lĩnh vực, một bộ nhiều ngôn ngữ.

## Điều nên học từ bài này { #rut-ra }

1. **Mỗi vấn đề một lời giải, theo đúng thứ tự.** Kẻ bảng vấn đề và lời giải trước khi viết.
2. **Khung *Despite, First, While, Second, Although, Consequently*** dùng được cho gần như mọi đoạn nêu hạn chế.
3. **Nêu mục đích trước tên kỹ thuật.**
4. **Khen hướng nghiên cứu trước khi nêu vấn đề của nó.**
5. **Nói ra tác dụng phụ của chính phương pháp mình** và cách xử lý.

## Câu hỏi ôn tập { #on-tap }

??? question "Vì sao A1 khen MoE dù A2 sắp nêu vấn đề của nó?"
    Để cho thấy MoE đáng được sửa. Nếu MoE không có gì hay thì bỏ nó đi là xong, không cần bài này.

??? question "Phần thứ ba của phương pháp (dual-consistency) trả lời vấn đề nào ở A2?"
    Không trả lời vấn đề nào ở A2. Nó xử lý một rủi ro do phần thứ nhất tạo ra: khi cắt model nhỏ lại, chất lượng dịch có thể giảm.

??? question "Che hết nội dung đoạn 2, chỉ chừa từ đầu tiên của mỗi câu. Bạn có đoán được lập luận không?"
    Được. *Despite* báo một điểm mạnh kèm khó khăn. *First* và *Second* báo hai vấn đề. *While* và *Although* báo hai cách chữa chưa đủ. *Consequently* báo khoảng trống.
