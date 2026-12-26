# Tình huống 4: EDWARD-NMT

!!! note "Đây là tình huống giả tưởng"
    Các con số lấy từ paper [EDWARD-NMT](https://arxiv.org/abs/2610.32115). Chuyện *bạn vừa chạy xong thí nghiệm*, các lựa chọn và các bản nháp là do repo này dựng lại từ bản đã đăng, để luyện cách nghĩ. Nhóm tác giả có thể đã đi theo thứ tự khác.

**Nên đọc trước:** [EDWARD-NMT, đọc kỹ từng câu](../papers/edward-nmt.md). Trang đó giải thích bài toán từ đầu. Các ký hiệu như A2 (câu 2 của abstract) hay I3 (đoạn 3 của introduction) ở đây cũng lấy từ đó.

## Trong tay bạn có gì { #trong-tay }

Bạn làm một model dịch kiểu *Mixture-of-Experts* (MoE): bên trong có nhiều mạng con, mỗi chữ chỉ đi qua vài mạng. Điểm lạ là sau **một** lần huấn luyện, bạn cắt nó ra được bốn cỡ S, M, L, XL, giống bộ búp bê Nga lồng vào nhau.

**Bảng A. Dịch Đức-Anh trên năm lĩnh vực.** BLEU càng cao càng tốt. *Tổng* là số tham số phải nằm trong bộ nhớ. *Hoạt động* là số tham số trung bình thật sự được dùng cho mỗi chữ.

| Model | Tổng | Hoạt động | BLEU |
|---|--:|--:|--:|
| Transformer Base | 61M | 61M | 38.16 |
| Transformer Big | 210M | 210M | 40.13 |
| ST-MoE | 360M | 210M | 39.32 |
| GS-MoE | 360M | 260M | 38.72 |
| **Của bạn, S** | 74M | 57M | 38.65 |
| **Của bạn, M** | 105M | 72M | 39.56 |
| **Của bạn, L** | 168M | 102M | 40.28 |
| **Của bạn, XL** | 294M | 161M | 40.75 |

**Bảng B. Thử từng phần.** Cùng bộ dữ liệu với Bảng A. Mỗi hàng là một phép so riêng, chỉ so hai số trong cùng một ô, đừng so giữa các hàng.

| Phần thêm vào | XL | S |
|---|---|---|
| expert co giãn được, so với MoE thường | 40.35 → 40.96 | 38.24 → 38.34 |
| *dual-consistency*: lúc huấn luyện, bắt các cỡ khác nhau phải cho kết quả giống nhau | 40.72 → 40.75 | 38.16 → 38.65 |
| một expert dùng chung, có biết hướng dịch, so với không có | 39.75 → 40.74 | 38.13 → 38.72 |

Ghi chú rời:

- Mỗi chữ chỉ dùng trung bình 1.34 tới 1.70 trong bốn expert.
- Bản đầy đủ mọi thành phần có XL đạt 40.75, **thấp hơn** bản chỉ có expert co giãn (40.96).
- Đo trên máy cá nhân, từng câu một: bản S viết 104.9 token mỗi giây, Transformer Base 117.7. Bản S **chậm hơn**.
- Cắt nhỏ hơn mức đã huấn luyện thì chất lượng rơi hẳn, từ 38.65 xuống 33.65.
- Ba bộ dữ liệu khác cho xu hướng tương tự. Có một chỗ thua: dịch Việt-Anh, mBART (448M tham số) vẫn cao hơn bản XL.

<small>Nguồn: Bảng 2, 3, 5, 6, 7, 11, 14 của paper. Bảng 14 ghi riêng hai chiều dịch, số 33.65 là trung bình của hai chiều.</small>

!!! question "Thử trước khi đọc tiếp"
    Dành mười phút. (1) Phần nào trong Bảng B giúp bản XL tăng điểm nhiều nhất? Abstract đã đăng có nhắc nó không? Đoán xem vì sao. (2) Bài này khoe điều gì: dịch tốt hơn, nhỏ hơn, hay một thứ khác?

## Đừng khoe con số lớn nhất { #tin-chinh }

Ứng viên hiển nhiên là *XL hơn Transformer Big 0.62 BLEU, mà mỗi chữ dùng ít tham số hơn*. Đúng, và là kiểu câu có mặt trong rất nhiều paper dịch máy. Người đọc gật đầu rồi quên.

Hãy nhìn Bảng A theo cách khác. Che các cột số đi. Bốn dòng *của bạn* tới từ **một lần huấn luyện**, còn mỗi dòng ở trên là một model huấn luyện riêng. Đó là điều không hàng nào khác trong bảng có.

| Tin chính | Người đọc nghĩ |
|---|---|
| hơn 0.62 BLEU | *Lại thêm một model tốt hơn chút.* |
| dùng ít tham số hơn | *Ừ, nhiều bài làm được.* |
| huấn luyện một lần, có bốn model cho bốn loại máy | *Khoan, làm sao cắt ra mà không hỏng?* |

Lại là câu hỏi *làm cách nào*, giống [tình huống 1](streaming-itn.md#tin-chinh). Bản đã đăng gói tin này trong bốn chữ, *train once, deploy anywhere*, và đặt ở câu [A3](../papers/edward-nmt.md#a3), ngay sau tên model. Người không biết gì về MoE cũng hiểu.

## Đi ngược từ kết quả về vấn đề { #ve-van-de }

Bạn có một thứ co giãn được. Nó giải quyết phiền phức của ai?

Hãy hỏi: *nếu không co giãn được thì khổ ở đâu?* Thử nghĩ tới người muốn chạy model dịch trên điện thoại:

- MoE thường phải giữ **tất cả** expert trong bộ nhớ, dù mỗi lúc chỉ dùng vài cái. Trong Bảng A, ST-MoE và GS-MoE đều phải giữ 360M tham số. Bản S của bạn chỉ giữ 74M.
- Chữ dễ như *và* hay chữ khó như một thuật ngữ y khoa đều đi qua đúng *k* expert. Tốn như nhau.

Hai điều này có chung một gốc: mọi thứ đều **cố định từ lúc huấn luyện**. Vậy cả bài đứng trên một cặp đối lập, *cố định* với *co giãn*. Bản đã đăng cho cặp này hiện ra trong từng từ: ở câu vấn đề là *entire, statically fixed, rigid*, ở câu giải pháp là *elastic, adaptive, dynamically*.

!!! warning "Vấn đề phải có thật"
    Đi từ kết quả ngược về vấn đề là việc ai viết paper cũng làm. Nó chỉ sai khi vấn đề được dựng lên cho vừa với lời giải. Cách kiểm tra: có ai **trước bạn** từng than phiền về chuyện đó không? Introduction của bài này trích các công trình trước cho cả hai vấn đề.

## Mỗi phần phải trả lời một câu hỏi { #ghep-cap }

Bây giờ ghép từng phần của phương pháp với một lý do tồn tại:

| Phần | Trả lời cho |
|---|---|
| expert co giãn được | bộ nhớ |
| mỗi chữ tự chọn số expert | tính toán |
| dual-consistency | ? |
| expert dùng chung, biết hướng dịch | ? |

Hai phần sau không ứng với vấn đề nào đã nêu. Nên làm gì với chúng?

**Dual-consistency.** Xem Bảng B: nó gần như không giúp bản XL, nhưng kéo bản S lên gần nửa điểm. Vậy nó trả lời một câu hỏi mà chính lời giải thứ nhất sinh ra: *cắt nhỏ thì có hỏng không?* Nó có chỗ trong câu chuyện. Bản đã đăng đặt nó ở vị trí thứ ba, sau hai phần kia, đúng lúc người đọc bắt đầu lo điều đó.

**Expert dùng chung.** Trong Bảng B, đây là phần tăng điểm nhiều nhất cho bản XL, gần một điểm. Vậy mà abstract và introduction của bản đã đăng **không nhắc tới nó**. Phải tới mục 3.5 người đọc mới gặp.

Vì sao? So hai hàng cuối của Bảng B. Expert dùng chung nâng **mọi** cỡ: XL thêm 0.99, S thêm 0.59. Đó là một cải tiến chung cho việc dịch, đem gắn vào model không co giãn có lẽ cũng có ích. Dual-consistency thì gần như không đổi bản XL mà nâng các bản nhỏ (S thêm 0.49), đúng chỗ việc cắt nhỏ gây hại. Một phần làm model dịch tốt hơn, một phần làm cho việc *co giãn* dùng được. Repo này đoán đó là lý do chỉ phần sau được kể sớm.

Nếu đưa cả hai vào, câu ba phần thành bốn phần, và người đọc phải tự hỏi phần thứ tư liên quan gì tới *train once, deploy anywhere*.

Đây là lựa chọn khó nhất trong cả bốn tình huống, vì bạn phải bỏ ra ngoài thứ có con số đẹp nhất. Nó cũng có cái giá: người đọc kỹ sẽ hỏi vì sao một phần quan trọng như vậy không được nhắc sớm. Một cách dung hòa là nhắc nó bằng nửa câu trong introduction, nói rõ đó là phần hỗ trợ.

!!! tip "Cách nghĩ dùng lại được"
    Abstract kể **một** câu chuyện, không kể mọi việc bạn làm. Phần nào không trả lời câu hỏi nào trong câu chuyện thì để ở phần phương pháp, dù nó tăng điểm nhiều.

## Chọn chữ vừa với bằng chứng { #vua-bang-chung }

Trong ghi chú có mấy dòng không đẹp. Xem chúng quyết định câu chữ thế nào:

| Dòng trong sổ | Không được viết | Bản đã đăng viết |
|---|---|---|
| bản S chậm hơn Transformer Base khi chạy từng câu | *faster* | *improved parameter efficiency*: nói về số tham số, là thứ đã đo được |
| bản XL mỗi chữ dùng 161M, nhưng phải giữ 294M trong bộ nhớ, nhiều hơn Big (210M) | *fewer parameters* | *fewer active parameters* trong phần thí nghiệm, có chữ *active* |
| bản S nhỏ, bản Big to | *smaller models outperform dense Transformers* | *comparably sized*: so S với Base, cùng cỡ |
| có thành phần làm XL giảm nhẹ | *every component improves quality* | mục 5.2 gọi đó là đánh đổi: XL giảm nhẹ, bù lại tính ít hơn và các bản nhỏ tốt hơn |
| cắt quá nhỏ thì hỏng | *any size* | *a family of deployable sub-networks*: một số cỡ có sẵn |

Chỉ một từ như *parameter* đứng trước *efficiency* cũng có thể tới từ việc nhìn lại sổ. Bỏ nó đi, người đọc hiểu thành *nhanh hơn*, và câu đó không đúng trong mọi trường hợp.

## Viết thử ba lần { #viet-thu }

**Lần 1: kể hết các phần, khoe điểm.**

> We propose a new translation model with elastic experts, a sigmoid router, a direction-aware shared expert, and a consistency loss. On a multi-domain benchmark, our model scores 0.62 BLEU higher than Transformer Big. It also performs well on three other datasets.

Bốn cái tên, một con số nhỏ. Điều đặc biệt nhất, là một lần huấn luyện ra bốn cỡ, không có mặt.

**Lần 2: có vấn đề, có tin chính.**

> Mixture-of-Experts models translate well but are hard to run on small devices. We propose a model that is trained once and then cut into four sizes. The smallest size uses 57M parameters per token and still outperforms a dense Transformer that uses 61M.

Người ngoài ngành đọc hiểu, và nhớ được. (Đừng bỏ hai chữ *per token*: tổng số tham số của bản S là 74M, nhiều hơn 61M.) Người trong ngành còn hai câu hỏi: *khó chạy vì sao?* và *cắt thế nào mà không hỏng?*

**Lần 3: thêm hai nguyên nhân và ba phần giải.** Bản đã đăng dùng [A2](../papers/edward-nmt.md#a2) cho câu hỏi thứ nhất và [A4](../papers/edward-nmt.md#a4) cho câu hỏi thứ hai:

??? quote "Đọc cả abstract"
    Sparse Mixture-of-Experts (MoE) is a powerful paradigm for scaling Neural Machine Translation (NMT) and managing language heterogeneity. However, practical limitations hinder its deployment on resource-constrained devices: the entire expert pool must remain in memory, and the per-token compute budget is statically fixed during training by rigid top-k routing. We introduce EDWARD-NMT (Elastic Dimensions With Adaptive Routing and Dual-consistency for NMT), a novel MoE encoder-decoder architecture designed for a “train once, deploy anywhere” paradigm that exposes a family of deployable sub-networks at inference time. EDWARD-NMT integrates three key innovations: (i) Matryoshka-style elastic dimensions to flexibly reduce the memory footprint; (ii) an adaptive sigmoid router with a learned, task-conditioned threshold, allowing each token to dynamically determine its active expert count; and (iii) a dual-consistency objective to maximize the performance of the extracted sub-networks. Extensive experiments on PhoMT (En↔Vi), WMT-14 (En↔De), multilingual OPUS-16, and a multi-domain De↔En benchmark validate our approach. The full-capacity architecture matches or exceeds strong MoE baselines with improved parameter efficiency. Furthermore, the sub-networks seamlessly extracted from a single checkpoint consistently outperform comparably sized dense Transformers without any retraining.

So lần 2 với bản đã đăng, bạn sẽ thấy mỗi bản hơn một mặt. Bản đã đăng trả lời đủ câu hỏi của người trong ngành. Lần 2 có con số và dễ nhớ hơn. Bài viết cho hội nghị chuyên ngành thì theo bản đã đăng, rồi thêm một hai con số của lần 2 vào câu kết quả.

## Vì sao đọc thấy dễ { #de-doc }

Abstract này dài 179 từ, có câu 48 từ, đầy thuật ngữ. Nó vẫn theo được, nhờ một thứ mà ba bài kia không có rõ bằng: **thứ tự được giữ nguyên từ đầu tới cuối**.

| | Bộ nhớ | Tính toán | Bản nhỏ có hỏng không |
|---|---|---|---|
| Vấn đề ([A2](../papers/edward-nmt.md#a2)) | thứ nhất | thứ hai | |
| Lời giải ([A4](../papers/edward-nmt.md#a4)) | (i) | (ii) | (iii) |
| Introduction, [đoạn 2](../papers/edward-nmt.md#i2) | *First* | *Second* | |
| Introduction, [đoạn 3](../papers/edward-nmt.md#i3) | câu 2 | câu 3 | câu 4 |

Đọc xong A2, người đọc đã có sẵn hai ngăn trong đầu. Tới A4, (i) rơi vào ngăn một, (ii) rơi vào ngăn hai. Họ không cần hiểu *sigmoid router* là gì, vì vị trí đã cho biết nó dùng để giảm tính toán.

Muốn thấy rõ, thử tráo (i) và (ii) trong A4 rồi đọc lại từ A2. Không câu nào sai, nhưng bạn sẽ phải dừng để ghép lại. Mỗi lần dừng như vậy là một chút sức của người đọc, và người đọc mệt thì bỏ.

Có một mẹo nhỏ đi kèm: tên EDWARD ghép từ *Elastic Dimensions With Adaptive Routing and Dual-consistency*. Ba phần, đúng thứ tự (i), (ii), (iii). Nhớ tên là nhớ dàn ý.

## Từ đó dựng introduction { #introduction }

Introduction chỉ có 374 từ, ngắn nhất trong bốn bài. Khi các cặp đã ghép xong thì không còn gì phải giải thích dài:

| Đoạn | Tới từ | Việc |
|---|---|---|
| [1](../papers/edward-nmt.md#i1) | MoE tốt ở đâu | hai câu, vì người đọc trong ngành đã biết |
| [2](../papers/edward-nmt.md#i2) | hai điều cố định | vấn đề, cách người khác chữa, vì sao chưa đủ, lặp lại hai lần |
| [3](../papers/edward-nmt.md#i3) | bảng ghép cặp | ba lời giải, đúng thứ tự |
| [4](../papers/edward-nmt.md#i4) và đóng góp | tin chính | kết quả bản lớn, rồi bản nhỏ, đều từ một lần huấn luyện |

## Làm với bài của bạn { #cua-ban }

1. Che các cột số trong bảng kết quả. Hàng của bạn còn khác các hàng khác ở điều gì?
2. Kẻ bảng hai cột: từng phần của phương pháp, và câu hỏi nó trả lời. Phần nào để trống?
3. Với phần để trống: nó xử lý rủi ro do phần khác sinh ra, hay chỉ tăng điểm? Quyết định chỗ đặt nó.
4. Tìm một cặp từ đối nhau cho vấn đề và lời giải, như *fixed* và *elastic*.
5. Kiểm tra thứ tự: vấn đề, lời giải, kết quả có cùng xếp 1, 2, 3 không?

Quay lại [bốn tình huống đặt cạnh nhau](index.md#giong-nhau) để xem chúng có chung điều gì.
