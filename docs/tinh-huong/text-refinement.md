# Tình huống 2: Text Refinement

!!! note "Đây là tình huống giả tưởng"
    Các con số lấy từ paper [Text Refinement](https://arxiv.org/abs/2612.05245). Chuyện *bạn vừa chạy xong thí nghiệm*, các lựa chọn và các bản nháp là do repo này dựng lại từ bản đã đăng, để luyện cách nghĩ. Nhóm tác giả có thể đã đi theo thứ tự khác.

Câu chuyện này nối tiếp [tình huống 1](streaming-itn.md).

**Nên đọc trước:** [Text Refinement, đọc kỹ từng câu](../papers/text-refinement.md). Trang đó giải thích bài toán từ đầu. Các ký hiệu như A2 (câu 2 của abstract) hay I3 (đoạn 3 của introduction) ở đây cũng lấy từ đó.

## Trong tay bạn có gì { #trong-tay }

Bạn đã đăng bài Streaming ITN. Bây giờ bạn làm một model mới. Nó sửa chữ ngay trong lúc chữ còn đang được sinh ra, và sửa **nhiều loại lỗi cùng lúc**: số viết bằng chữ, thiếu dấu câu, sai chính tả, lỗi gõ, lỗi do máy nghe nhầm.

Sổ kết quả lần này là một bảng hai chiều. Chờ càng lâu thì càng ít sai, nên mỗi phương pháp phải đo ở nhiều độ trễ. Độ trễ tính bằng số token chậm hơn đầu vào.

| Cách làm | WER khi trễ khoảng 3 token | WER khi trễ khoảng 7 token |
|---|--:|--:|
| **Của bạn** | 6.12% | 5.01% |
| AlignAtt | 14.58% | 7.19% |
| Wait-k nhiều đường | 28.49% | 15.07% |
| Wait-info | 30.80% | 12.51% |
| MoE Wait-k | 33.34% | 21.04% |
| ITST | 38.49% | 13.60% |

Năm hàng dưới đều là phương pháp của ngành dịch đồng thời, huấn luyện lại trên dữ liệu của bạn. Bản đọc hết câu rồi mới sửa đạt 4.48%.

Ghi chú rời:

- So với hybrid (gán nhãn rồi áp luật viết tay), khi trễ 3 token: của bạn 5.48%, hybrid 11.09%. Riêng phép so này, cả hai được huấn luyện không có lỗi máy nghe nhầm, nên con số của bạn khác 6.12% ở bảng trên.
- Lưu lại phần đã tính thì xử lý được nhiều hơn 1.58 lần so với không lưu.
- Đổi sang một model nền khác, rồi thử tiếng Anh: cùng một kiểu đường cong.
- Trên chữ thật từ máy nhận dạng giọng nói: lỗi giảm từ 22.37% xuống 19.67%.
- Chưa so với *transducer*, một kiểu kiến trúc cũng chạy trực tiếp được.

<small>Nguồn: Bảng 1, 2, 5, mục 2 và 5.4 của paper. Các phương pháp không đo ở đúng cùng một độ trễ, nên bảng trên lấy điểm gần nhất: từ 2.58 tới 3.55 cho cột thứ nhất, từ 6.73 tới 7.84 cho cột thứ hai.</small>

!!! question "Thử trước khi đọc tiếp"
    Dành mười phút. (1) Bài này khác bài trước của bạn ở đâu? Viết một câu mà không dùng chữ *cải tiến*. (2) Trong bảng, con số nào khiến bạn ngạc nhiên nhất?

## Bài trước đã lấp mất khoảng trống { #bai-truoc }

Ở bài trước, khoảng trống là *chưa có model nào vừa tự học vừa chạy trực tiếp*. Bây giờ thì có rồi, do chính bạn làm. Khoảng trống đó hết dùng được.

Có hai cách kể bài mới:

| Cách kể | Nghe như |
|---|---|
| *Bài này cải tiến Streaming ITN: bỏ bộ gán nhãn, thêm hai cách huấn luyện, sửa thêm lỗi chính tả.* | phần hai của bài cũ. Người chưa đọc bài cũ không hiểu, người đã đọc thì hỏi *có đáng một bài riêng không?* |
| *Chữ sinh ra trực tiếp có nhiều loại lỗi chồng lên nhau. Trước giờ mỗi loại được sửa riêng.* | một bài toán lớn hơn, trong đó ITN chỉ là một phần |

Cách thứ hai cần có thật mới viết được: model của bạn đúng là sửa nhiều loại lỗi cùng lúc. Nếu bài mới chỉ hơn bài cũ vài phần trăm trên cùng một việc, đừng đặt ra bài toán mới cho sang. Người đọc nhận ra ngay.

Bản đã đăng chọn cách thứ hai và đặt hẳn một cái tên, *synchronous text stream refinement*. Bài cũ chỉ xuất hiện ở [cuối đoạn 3 của introduction](../papers/text-refinement.md#i3), trong một câu, giống như mọi công trình khác.

## Dừng lại ở con số lạ { #con-so-la }

Nhìn lại bảng. Khi trễ khoảng 3 token, bốn trong năm phương pháp sai từ 28% tới 38%, trong khi của bạn sai 6%.

Phản xạ đầu tiên là mừng: *hơn gần năm lần!* Hãy nghi ngờ trước đã. Các phương pháp này đều đã đăng ở hội nghị lớn và dịch rất tốt. Vì sao sang đây lại hỏng nặng như vậy? Chỉ có hai khả năng:

1. Bạn chạy họ chưa đúng. Phải kiểm tra trước, vì người đọc cũng sẽ nghĩ tới điều này đầu tiên. Paper trả lời ở phụ lục A.5: mỗi phương pháp dùng mã chính thức của tác giả, cùng cỡ model, cùng dữ liệu, cùng số vòng huấn luyện.
2. Bài toán của bạn có điều gì đó làm họ hỏng. Nếu đúng, **điều đó chính là phần hay nhất của paper**.

Muốn biết là gì, đừng nhìn thêm bảng nữa. Mở các câu sai ra đọc. Với câu *năm nghìn bốn trăm mười ba*, bạn sẽ thấy đại khái như sau:

> Đã nghe *năm nghìn bốn*. Tới lượt phải viết. Model viết *5,400*. Rồi nghe tiếp *trăm mười ba*. Muộn rồi.

Sáu từ vào, một con số ra. Quy tắc chờ cố định ngầm coi một từ vào ứng với một từ ra, nên hay viết quá sớm ở những chỗ như thế này. Nó phải đoán, và đoán thì dễ sai.

Tới đây bạn mới có một **giả thuyết**, chưa phải kết luận. Kiểm tra nó bằng chính cái bảng: nếu đúng, wait-k phải khá lên nhanh khi được chờ lâu hơn. Quả vậy, từ trễ 3 token lên 7 token, lỗi của nó giảm từ 28.49% xuống 15.07%. Còn ITST và Wait-info thì không chờ cố định, nên cần lời giải thích khác. Phụ lục A.7 của paper có phần đó: hai cách này, cùng với AlignAtt, được làm ra để canh chừng việc đảo thứ tự từ, mà ở đây không có đảo.

Bây giờ các con số trên 28% đã có lý do. Bạn đi từ *họ kém hơn* tới *họ được làm cho một bài toán có hình dạng khác*. Câu thứ hai vừa đúng hơn, vừa công bằng hơn với công trình của người khác.

<small>Ví dụ *5,413* lấy từ mục 3.1 của paper. Câu viết sai *5,400* là do repo này minh họa.</small>

## Tìm đặc điểm làm được hai việc { #dac-diem }

Viết ra những gì bạn vừa hiểu về bài toán, thành hai cột:

| So với dịch | Điều này gây chuyện gì |
|---|---|
| **Khó hơn:** một chữ ra có thể ứng với cả cụm nhiều chữ vào | chờ một số bước cố định thì viết quá sớm |
| **Dễ hơn:** luôn đi từ trái sang phải, không đảo thứ tự | không cần đoán phần sau của câu |

Dòng thứ nhất dùng để giải thích vì sao cách cũ hỏng. Còn dòng thứ hai?

Model dịch nhìn **mạnh** về phía chữ mới tới vì sợ thứ tự bị đảo. Ở đây không có đảo. Vậy khi model bắt đầu nhìn **yếu** đi vào chữ mới nhất, có thể hiểu là nó đã đủ thông tin và viết ra được. Đó là phương pháp của bạn: chờ tới khi sự chú ý vào chữ mới nhất giảm xuống.

Khi viết, bạn chỉ cần một câu có dạng *bài toán này dễ ở chỗ này, nhưng khó ở chỗ kia*. Nửa khó dẫn tới lời phê bình, nửa dễ dẫn tới lời giải. Trong bản đã đăng, đó là câu [I3.3](../papers/text-refinement.md#i3), 24 từ. Cả introduction xoay quanh nó.

!!! tip "Cách nghĩ dùng lại được"
    Có một kết quả tốt bất thường thì đừng viết ngay. Mở mười ví dụ mà cách cũ làm sai, tìm điểm chung. Điểm chung đó thường là câu quan trọng nhất của bài.

## Chọn con số để đưa lên abstract { #chon-so }

Bạn có cả một đường cong, còn abstract chỉ chứa được một hai con số. Các ứng viên:

| Con số | Điểm mạnh | Điểm yếu |
|---|---|---|
| 6.12% so với 14.58%, khi trễ khoảng 3 token | so với đối thủ mạnh nhất, ở chỗ khó nhất | phải giải thích *độ trễ tính bằng token* |
| 6.12% so với 38.49% | chênh lệch lớn | đó là đối thủ yếu nhất ở mức này, chọn nó là chọn cho đẹp |
| nhanh hơn 1.58 lần | dễ hiểu | so với chính mình khi tắt cache |
| lỗi giảm 12.1% (tương đối) trên chữ thật | gần với thực tế nhất | mức giảm khiêm tốn |

Bản đã đăng đưa hai con số cuối vào abstract, còn kết quả so với các đối thủ thì nói bằng lời: tốt hơn ở **mọi** độ trễ. Khẳng định *mọi độ trễ* khớp với Bảng 5. Con số 12.1% cũng là lựa chọn thẳng thắn: nó nhỏ, nhưng đo trên dữ liệu thật.

Phần có thể làm khác: người chỉ đọc abstract sẽ thấy 1.58× mà không biết so với gì, và không thấy con số mạnh nhất của bài. Nếu viết lại, có thể đổi 1.58× lấy dòng đầu tiên của bảng trên:

> At a lag of about three tokens, our model has a word error rate of 6.12%, against 14.58% for the strongest simultaneous baseline.

## Đoán trước ba điều nghi ngờ { #nghi-ngo }

Trong ghi chú có ba thí nghiệm phụ. Lúc mới chạy xong, chúng trông như ba việc lặt vặt. Hãy đặt chúng cạnh câu người đọc sẽ hỏi:

| Người đọc nghi ngờ | Thí nghiệm có sẵn |
|---|---|
| *Chắc chỉ đúng với model nền này.* | đổi model nền |
| *Chắc chỉ đúng với tiếng Việt.* | thử tiếng Anh |
| *Lỗi do bạn tự tạo ra nên dễ sửa.* | chữ thật từ máy nhận dạng |

Ba thí nghiệm trả lời ba nghi ngờ, nên gói gọn được trong một câu của abstract, câu [A7](../papers/text-refinement.md#a7). Nếu bạn chưa chạy thí nghiệm nào cho một nghi ngờ hiển nhiên, đây là lúc quay lại chạy.

Còn phép so chưa làm thì sao? Paper ghi thẳng ở mục Related Work rằng chưa so với transducer, kèm lý do. Nói ra trước thì đó là phạm vi của bài. Để người khác phát hiện thì đó là thiếu sót.

## Viết thử ba lần { #viet-thu }

**Lần 1: phần hai của bài cũ.**

> We extend our previous streaming ITN model. We remove the tagger, train with phrase-aligned masks and a latency penalty, and use a new rule to decide when to write. The model now also fixes spelling and typing errors. With caching, it runs 1.58 times faster.

Người chưa đọc bài cũ lạc ngay từ câu đầu. Người đã đọc thì thấy một danh sách thay đổi, không thấy lý do.

**Lần 2: có bài toán, có đối thủ, có số.**

> Text produced live, for example by a speech recognizer, contains many kinds of errors at once. Models built for simultaneous translation can process such text as it arrives, but they perform poorly here. At a lag of about three tokens, the best of them has a word error rate of 14.58%, against 6.12% for our model.

Rõ ràng và có sức nặng. Nhưng đọc tới *they perform poorly here*, người đọc hỏi *vì sao?* và không có câu trả lời. Họ sẽ tự trả lời: *chắc chạy chưa đúng*.

**Lần 3: thêm nguyên nhân.** Chèn vào giữa hai ý: các model đó sinh ra để xử lý việc đảo thứ tự từ, còn ở đây số chữ vào và ra lệch nhau nên lịch chờ cố định bị hụt. Bản đã đăng có đúng hai ý này ở [A3](../papers/text-refinement.md#a3) và [A4](../papers/text-refinement.md#a4):

??? quote "Đọc cả abstract"
    Incremental text streams from real-time applications such as streaming automatic speech recognition (ASR), translation, and live writing assistants frequently suffer from compounding corruptions, including formatting omissions, casing errors, and diverse typographical or acoustic noise. Prior streaming post-processing methods remain fragmented, relying on rule-based tagger-transducer cascades that scale poorly and cannot execute complex, multi-word structural rewrites. Meanwhile, simultaneous sequence generation models are optimized for cross-lingual reordering. When applied to monotonic intra-lingual refinement, their fixed positional schedules (e.g., wait-*k*) suffer from tokenization asymmetry, resulting in severe decoder misalignment and hallucinations. In this work, we present an end-to-end seq2seq framework for synchronous text stream refinement, introducing (1) adaptive phrase-aligned mixup training with stochastic cross-attention masking to mitigate misalignment hallucinations; (2) a forced latency penalty loss regularizing the decoder toward monotonic alignment; and (3) a dynamic emission policy leveraging weak cross-attention to newly arrived frontier tokens. Evaluated on Vietnamese, our model narrows the gap to offline quality while dominating all simultaneous generation baselines across all latency budgets, achieving 1.58× inference throughput via fully cached, batched execution. Additional experiments with an alternative backbone and an English benchmark confirm this robust quality-latency behavior, while evaluation on real ASR transcripts yields a 12.1% relative reduction in word error rate. Our code is available at https://github.com/khanld/text-stream-refinement

Để ý A3 chỉ có 10 từ và không chê gì. Nó nói các model kia được tối ưu cho việc khác. A4 mới nói hậu quả khi đem chúng sang đây. Tách làm hai câu thì người đọc nắm được *vì sao* trước khi nghe *hỏng thế nào*.

## Vì sao đọc thấy dễ, và chỗ nào chưa dễ { #de-doc }

| Đọc xong | Câu hỏi bật ra | Câu tiếp theo trả lời |
|---|---|---|
| A1: chữ trực tiếp có nhiều lỗi chồng nhau | *Đã ai sửa chưa?* | A2: có, nhưng rời rạc và dựa vào luật |
| A2 | *Vậy dùng model nào chạy trực tiếp được thì sao?* | A3: có loại đó, nhưng làm cho việc dịch |
| A3 | *Đem sang đây có được không?* | A4: không, vì số chữ vào và ra lệch nhau |
| A4 | *Vậy làm sao?* | A5: ba phần của phương pháp |
| A5 | *Tốt cỡ nào?* | A6, A7 |

Từ A1 tới A4, vừa nghĩ ra câu hỏi thì câu trả lời tới. Thứ tự của bốn câu này là phần nên học. Riêng từ ngữ thì A4 còn một chỗ vướng: *tokenization asymmetry* không được giải thích, người ngoài ngành phải đoán.

Từ A5 thì khác. Đó là một câu 54 từ, chứa ba tên kỹ thuật chưa giải thích. Câu hỏi *vậy làm sao?* được trả lời bằng tên gọi, nên người ngoài ngành phải đọc lại. Trang phân tích có [bản viết lại A5](../papers/text-refinement.md#goi-y) thành ba câu ngắn. So hai bản, bạn sẽ thấy cùng một nội dung có thể dễ hay khó tùy cách kể.

## Từ đó dựng introduction { #introduction }

| Đoạn | Tới từ | Việc |
|---|---|---|
| [1](../papers/text-refinement.md#i1) | chọn kể một bài toán lớn hơn | tả các loại lỗi trước, rồi mới đặt tên |
| [2](../papers/text-refinement.md#i2) | mỗi loại lỗi được sửa riêng | tóm công trình trước trong 56 từ |
| [3](../papers/text-refinement.md#i3) | con số lạ và nguyên nhân | đoạn quan trọng nhất: *dễ chỗ này, khó chỗ kia* |
| [4](../papers/text-refinement.md#i4) | nửa dễ của bài toán | lời giải, dùng lại đúng đặc điểm vừa nêu |
| [Đóng góp](../papers/text-refinement.md#dong-gop) | ba điều nghi ngờ | gạch thứ ba kể các thí nghiệm kiểm chứng |

Đặt tên cho bài toán ở **cuối** đoạn 1 cũng là một lựa chọn có lý do. Cái tên do bạn nghĩ ra, chưa ai biết. Nếu nó đứng ở câu đầu, người đọc phải mang theo một từ rỗng cho tới khi bạn giải thích.

## Làm với bài của bạn { #cua-ban }

1. Bài này có nối tiếp một bài cũ, của bạn hoặc của người khác không? Viết câu mở đầu sao cho người chưa đọc bài cũ vẫn hiểu.
2. Tìm con số bất thường nhất trong bảng. Đọc mười ví dụ đằng sau nó.
3. Hoàn thành câu: *Bài toán này giống ___ ở chỗ ___, nhưng ___.*
4. Liệt kê ba nghi ngờ dễ gặp nhất về kết quả của bạn. Nghi ngờ nào chưa có thí nghiệm trả lời?
5. Ghi ra phép so bạn chưa làm. Đặt nó ở đâu trong bài?

Tiếp theo: đọc [ViP-VL từng câu một](../papers/vip-vl.md), rồi làm [tình huống 3, khi thứ bạn có là một model để mọi người dùng](vip-vl.md).
