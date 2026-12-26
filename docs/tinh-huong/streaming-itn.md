# Tình huống 1: Streaming ITN

!!! note "Đây là tình huống giả tưởng"
    Các con số lấy từ paper [Streaming ITN](https://arxiv.org/abs/2610.19492). Chuyện *bạn vừa chạy xong thí nghiệm*, các lựa chọn và các bản nháp là do repo này dựng lại từ bản đã đăng, để luyện cách nghĩ. Nhóm tác giả có thể đã đi theo thứ tự khác.

**Nên đọc trước:** [Streaming ITN, đọc kỹ từng câu](../papers/streaming-itn.md). Trang đó giải thích bài toán từ đầu. Các ký hiệu như A2 (câu 2 của abstract) hay I3 (đoạn 3 của introduction) ở đây cũng lấy từ đó.

## Trong tay bạn có gì { #trong-tay }

Bạn làm phụ đề trực tiếp. Máy nghe *one point two dollars* rồi viết đúng bốn từ đó, còn người xem muốn thấy *$1.20*. Việc đổi này gọi là **ITN**. Bạn lấy một model có sẵn, vốn phải đọc hết câu mới viết, rồi sửa để nó đổi được ngay khi người ta còn đang nói.

Sau vài tháng, sổ của bạn có bảng này. WER là tỉ lệ từ sai, **càng thấp càng tốt**.

| Cách làm | Chạy trực tiếp | WER |
|---|:-:|--:|
| Đọc hết câu rồi mới viết, bản tốt nhất | không | 3.63% |
| **Của bạn**, bản đầu | có | 4.18% |
| **Của bạn**, bản đã tối ưu tốc độ | có | 4.21% |
| Wait-k: luôn viết chậm hơn vài từ | có | 6.99% |
| Hybrid: gán nhãn rồi áp luật viết tay | có | 8.27% |

Và một trang ghi chú lộn xộn:

- Mỗi lần nhận thêm 5 token, xử lý mất 206 ms. Tối ưu xong còn 60 ms. Năm token là khoảng 500 ms tiếng nói, nên như vậy là kịp. (Đo riêng, không cùng cấu hình với bảng trên.)
- Trên chữ do máy nhận dạng thật sinh ra: của bạn 10.74%, hybrid 13.67%, đọc hết câu 10.01%.
- Có lần huấn luyện bằng toàn câu đầy đủ, không cắt ngắn câu nào. Model hỏng hẳn, WER trên 100% (viết thừa quá nhiều từ thì tỉ lệ này vượt được 100%).
- Thử tiếng Anh: đọc hết câu 6.48%, chạy trực tiếp 8.17%.
- Tên nước ngoài hiếm vẫn hay sai, ví dụ *Madrid* thành *Marid*.

<small>Nguồn: Bảng 1, 2, 3 và mục 4.2, 4.5, 4.7 của paper.</small>

!!! question "Thử trước khi đọc tiếp"
    Dành mười phút, đừng mở lại abstract. Viết ra giấy: (1) một câu nói bài này có gì đáng đọc, (2) trong bảng có ba cách làm khác, bạn chọn cách nào để so trong abstract và vì sao, (3) dòng ghi chú nào bạn định bỏ. Sau đó so với phần dưới. Khác nhau không có nghĩa là bạn sai, miễn bạn nói được lý do.

## Chọn điều đáng kể nhất { #tin-chinh }

Bốn câu dưới đây đều đúng với cuốn sổ. Hãy đọc từng câu như một người chưa biết gì về đề tài, rồi để ý câu hỏi bật ra trong đầu:

| Câu định dùng làm tin chính | Người đọc hỏi tiếp |
|---|---|
| Hệ thống gồm bốn phần: sửa encoder, thêm bộ gán nhãn, cách sinh chữ mới, và cache. | *Rồi sao?* |
| Tối ưu giúp chạy nhanh gấp 3.4 lần. | *So với ai?* Với chính bản chưa tối ưu của bạn. |
| Sai chỉ bằng khoảng một nửa cách dùng luật. | *Hay. Nhưng model tự học đã có từ lâu, sao trước giờ không ai dùng?* |
| Model tự học vốn phải đọc hết câu. Bài này làm nó chạy trực tiếp được, và chỉ sai thêm 0.58 điểm. | *Làm cách nào?* |

Câu thứ tư thắng vì câu hỏi nó gợi ra. *Làm cách nào?* chính là thứ phần còn lại của paper trả lời. *Rồi sao?* thì phải viết lại từ đầu.

Câu thứ ba cũng rất tốt và nhiều người sẽ dừng ở đó. Nó còn thiếu một nửa câu chuyện: người đọc biết bạn hơn hybrid, nhưng chưa biết việc này **khó ở đâu**.

Bản đã đăng đi theo hướng thứ tư. Câu đề xuất trong abstract ([A4](../papers/streaming-itn.md#a4)) đặt hai chữ *streaming* và *end-to-end* cạnh nhau, và introduction nói đây là model ITN đầu tiên có cả hai.

!!! tip "Cách nghĩ dùng lại được"
    Với mỗi tin chính định dùng, đoán câu hỏi tiếp theo của người đọc. *Rồi sao?* thì bỏ. *So với ai?* thì thêm mức so. *Làm cách nào?* thì giữ.

## Chọn người để so { #so-voi-ai }

Bảng 1 trong paper có 13 hàng. Abstract không chứa nổi 13 cái tên. Vậy chọn hàng nào?

Đừng chọn theo điểm số. Hãy thử từng cách rồi xem lập luận có đứng vững không:

| Nếu abstract chỉ nhắc | Người đọc phản bác |
|---|---|
| hybrid | *Dùng model tự học đi, đã có rồi mà.* |
| model đọc hết câu | *Cần chạy trực tiếp thì đã có hybrid rồi.* |
| cả hai | Không còn chỗ lùi: mỗi cách thiếu đúng thứ cách kia có. |

Tức là hai đối thủ này **bù nhau**. Kẻ thành bảng thì thấy ngay chỗ trống:

| | Chạy trực tiếp | Tự học từ dữ liệu |
|---|:-:|:-:|
| Hybrid | có | không |
| Model đọc hết câu | không | có |
| Của bạn | có | có |

Còn wait-k? Nó cũng *có* ở cả hai cột, vì bản trong Bảng 1 là model tự học chạy trực tiếp. Bạn hơn nó ở tỉ lệ lỗi, không phải ở hai cột này, nên nó cần một câu trả lời riêng. Phần [Trả lời người trong ngành](#nguoi-trong-nganh) bên dưới sẽ lo chuyện đó.

Bảng ba hàng này là cái khung của cả abstract. Câu A2 là hàng một, A3 là hàng hai, A4 là hàng ba. Người đọc không cần nghe bạn nói *bài này quan trọng*. Họ tự thấy ô trống và tự muốn nó được lấp.

Các hàng còn lại vẫn nằm trong paper, ở phần thí nghiệm. Chúng trả lời câu hỏi của người đọc kỹ, chưa phải câu hỏi của người mới lướt qua.

## Hỏi vì sao họ thua { #vi-sao }

Bây giờ thử viết câu về hybrid. Trong sổ chỉ có con số 8.27%. Nếu viết *hybrid methods have higher error rates*, người đọc sẽ nghĩ: *vậy viết thêm luật là xong*. Con số cho biết **ai thua**, chưa cho biết **vì sao**.

Hãy hỏi tới khi ra một nguyên nhân mà cố gắng thêm cũng không hết:

| Nhóm | Điều thấy được | Vì sao? | Vì sao nữa? |
|---|---|---|---|
| Hybrid | sai 8.27%, khó đem sang ngôn ngữ khác | cụm nào chưa có luật thì không đổi được | luật do **chuyên gia viết tay**, nên mỗi ngôn ngữ lại viết từ đầu |
| Đọc hết câu | không chạy trực tiếp được | phải chờ câu kết thúc | mỗi lần viết một chữ, model **nhìn lại toàn bộ câu** |

Cột cuối là thứ nên đưa vào abstract, vì hai lý do.

**Nó gọn.** Bản đã đăng gói nguyên nhân thứ nhất trong một tính từ, *expert-crafted*, và nguyên nhân thứ hai trong cụm *due to global attention*. Mỗi cái tốn vài từ, mà người đọc hết hỏi vặn.

**Nó chỉ sẵn đường tới cách giải.** Nếu lỗi nằm ở việc nhìn lại toàn bộ câu, thì cách sửa là giới hạn phần được nhìn. Tới lúc bạn kể phương pháp, người đọc đã đoán được một nửa. Đọc một điều mình vừa đoán ra thì dễ hơn nhiều so với đọc một điều hoàn toàn lạ.

## Trả lời người trong ngành { #nguoi-trong-nganh }

Còn hàng wait-k, sai 6.99%. Đây là quy tắc của ngành dịch đồng thời, nơi máy cũng phải vừa nghe vừa viết. Người biết ngành đó sẽ hỏi ngay: *sao không lấy cách của họ?*

Bạn có ba lựa chọn:

1. **Lờ đi.** Người hỏi câu này thường chính là người chấm bài. Họ sẽ nghĩ bạn chưa biết.
2. **Đưa vào abstract.** Khi đó phải giải thích wait-k là gì và vì sao nó chưa ổn, trong khi người ngoài ngành còn chưa biết ITN là gì.
3. **Để dành cho introduction,** nơi người đọc đã chịu ngồi lại lâu hơn.

Bản đã đăng chọn cách thứ ba: abstract không có chữ nào về wait-k, còn introduction dành hẳn [đoạn 4](../papers/streaming-itn.md#i4) cho câu hỏi này.

Nhưng viết gì trong đoạn đó? Lại hỏi *vì sao*. Wait-k chờ đủ *k* từ rồi cứ nghe một từ là viết một từ. ITN không hợp với nhịp đều như vậy, vì hai lý do:

- Phần lớn chữ **không đổi gì cả**, chép thẳng ra là được. Chờ là thừa.
- Phần còn lại đổi theo **cụm**: nhiều chữ vào mới ra một con số. Chờ *k* từ có khi vẫn chưa đủ.

Một đặc điểm của bài toán vừa giải thích vì sao cách của ngành dịch không hợp, vừa gợi ra phương pháp: tìm các cụm cần đổi, chờ hết cụm rồi mới viết, còn lại chép thẳng.

Khi tìm được một đặc điểm như vậy, hãy cho nó xuất hiện **sớm**. Introduction nhắc chuyện phần lớn chữ giữ nguyên ngay ở [đoạn 1](../papers/streaming-itn.md#i1), khi người đọc còn chưa biết để làm gì. Tới lúc cần, họ đã quen với nó.

## Xử lý những dòng không đẹp { #khong-dep }

| Dòng trong sổ | Phản xạ đầu tiên | Bản đã đăng làm gì |
|---|---|---|
| vẫn kém cách đọc hết câu (4.21 so với 3.63) | viết *matches*, hy vọng không ai để ý | nói thẳng là *comparable*, tức gần ngang, ngay trong abstract |
| không cắt ngắn câu khi huấn luyện thì hỏng hẳn | coi như lần chạy lỗi, xóa đi | thành thí nghiệm ở mục 4.5, làm bằng chứng rằng cách huấn luyện mới là **cần thiết** |
| tên riêng hiếm vẫn sai | im lặng | nêu ở phần giới hạn, có ví dụ *Marid* |
| tiếng Anh sai thêm 1.69 điểm khi chạy trực tiếp | chỉ khoe *cũng chạy được với tiếng Anh* | đưa cả hai con số trong Bảng 3 |

Dòng thứ hai đáng học nhất. Một lần chạy hỏng, nếu hiểu vì sao hỏng, là bằng chứng tốt cho phần bạn đã thêm vào để sửa nó. Đừng xóa những lần chạy như vậy khỏi sổ.

## Cái gì vào abstract, cái gì để lại { #chon-loc }

Tới đây bạn đã có đủ thứ để viết, và phải bỏ bớt. Câu hỏi để lọc: *thiếu điều này thì tin chính có mất gì không?*

| Kết quả | Chỗ đặt | Lý do |
|---|---|---|
| gần bằng cách đọc hết câu | abstract, câu kết quả | trả lời nhóm thứ hai |
| hơn hybrid | abstract, câu kết quả | trả lời nhóm thứ nhất |
| đủ nhanh để chạy trực tiếp | abstract, câu kết quả | không có thì chữ *streaming* là lời hứa suông |
| hơn wait-k | thí nghiệm, còn lý do thì ở introduction | chỉ người trong ngành hỏi |
| nhanh gấp 3.4 lần nhờ tối ưu | thí nghiệm | so với chính mình |
| chữ thật từ máy nhận dạng, tiếng Anh | thí nghiệm | củng cố, không phải tin chính |

Ba dòng đầu chính là ba vế của câu [A6](../papers/streaming-itn.md#a6). Câu kết quả dễ viết khi bạn đã biết mỗi vế phải trả lời ai.

## Viết thử ba lần { #viet-thu }

**Lần 1: kể việc đã làm.** Đây là bản dễ viết ra nhất.

> We build a streaming ITN system from a pretrained model. The encoder uses a restricted attention mask, and a tagging layer finds the words to convert. We add caching to the encoder and the decoder. Our system has a word error rate of 4.21%. In a separate speed test, each input step takes 60 ms.

Câu nào cũng đúng, số liệu có đủ. Nhưng ITN là gì, vì sao cần hệ thống mới, 4.21% là cao hay thấp? Người đọc phải tự tìm. Bản này viết theo **thứ tự bạn làm việc**.

**Lần 2: có vấn đề, có đối thủ.**

> Live captions need spoken words such as “one point two dollars” turned into “$1.20” right away. Current live systems use rules written by experts, so each new language needs new rules. We propose a model that learns the conversion from data. Its word error rate is about half that of a rule-based system (4.21% against 8.27%).

Tốt hơn hẳn, và nộp ở nhiều nơi đã ổn. Còn một lỗ hổng: người đọc hỏi *model tự học có từ lâu rồi, bài này mới ở đâu?* Cái khó chưa được kể nên thành quả trông nhỏ hơn thật.

**Lần 3: thêm nhóm thứ hai.** Chỉ cần chèn một câu vào giữa: model tự học thì dễ mở rộng, nhưng phải đọc hết câu mới viết được. Bây giờ *streaming* và *end-to-end* đi chung mới thành chuyện đáng nói. Bản đã đăng có đúng bộ khung này:

??? quote "Đọc cả abstract"
    Streaming Inverse Text Normalization (ITN) is vital for converting spoken-form outputs from streaming Automatic Speech Recognition into formatted written text. Existing streaming ITN methods rely on hybrid systems combining neural tagging with expert-crafted finite-state transducer rules, limiting scalability across domains and languages. While end-to-end models offer superior scalability by learning directly from data, standard encoder-decoder architectures are inherently non-streaming due to global attention. In this paper, we propose an efficient streaming end-to-end ITN system, adapting a pretrained text-to-text model to leverage its robust linguistic knowledge. To enable streaming, we introduce architectural adaptations, a specialized training strategy, a Read–Tag–Write decoding policy, and inference optimizations. Experiments on Vietnamese datasets show accuracy comparable to non-streaming baselines, outperforming hybrid methods while satisfying real-time latency requirements.

| Câu | Tới từ lựa chọn nào ở trên |
|---|---|
| A1 | người đọc chưa biết ITN là gì |
| A2 | đối thủ thứ nhất, kèm nguyên nhân |
| A3 | đối thủ thứ hai, kèm nguyên nhân |
| A4 | tin chính: có cả hai |
| A5 | trả lời *làm cách nào?* |
| A6 | ba kết quả, mỗi kết quả trả lời một câu hỏi |

So với lần 2, bản đã đăng mất đi các con số. Nếu ghép cấu trúc của nó với con số của lần 2, abstract còn mạnh hơn. Trang phân tích có [bản viết lại](../papers/streaming-itn.md#goi-y) theo hướng đó.

## Vì sao đọc thấy dễ { #de-doc }

Abstract này toàn thuật ngữ, vậy mà đọc một lượt vẫn theo được. Thử theo dõi câu hỏi trong đầu người đọc sau mỗi câu:

| Đọc xong | Câu hỏi bật ra | Câu tiếp theo trả lời |
|---|---|---|
| A1 | *Hiện giờ người ta làm thế nào?* | A2: gán nhãn rồi dùng luật |
| A2 | *Viết luật cực vậy, sao không để máy tự học?* | A3: máy tự học được, nhưng phải đọc hết câu |
| A3 | *Vậy có cách nào được cả hai không?* | A4: có, đây |
| A4 | *Làm cách nào?* | A5: bốn thay đổi |
| A5 | *Có tốt không?* | A6: gần ngang nhóm này, hơn nhóm kia, đủ nhanh |

Câu nào cũng đứng **đúng chỗ người đọc cần nó**, nên họ không phải dừng lại hỏi *câu này liên quan gì*. Theo cách đọc của repo này, phần lớn sự dễ đọc của abstract tới từ thứ tự đó.

Đúng chỗ chưa có nghĩa là câu nào cũng rõ. A5 trả lời đúng câu hỏi *làm cách nào?*, nhưng trả lời bằng bốn tên gọi, nên người mới vẫn vướng ở đây.

Muốn thấy thứ tự quan trọng cỡ nào, hãy thử phá nó:

- **Đổi chỗ A2 và A3.** Abstract khen model tự học trước, rồi mới nói tới hybrid. Câu đề xuất đứng ngay sau nhược điểm của luật viết tay, nên người đọc tưởng bài chỉ thay luật bằng model tự học. Cái khó thật sự, là chạy trực tiếp, bị vùi ở giữa.
- **Bỏ cụm *due to global attention*.** Người đọc biết là không chạy trực tiếp được mà không biết vì sao, nên A5 thành danh sách bốn thứ không rõ để làm gì.
- **Đưa A5 lên đầu.** Bạn trở về lần viết thứ nhất.

## Từ đó dựng introduction { #introduction }

Introduction không cần ý mới. Nó lấy đúng các lựa chọn trên và cho mỗi cái thêm chỗ:

| Đoạn | Tới từ | Thêm gì so với abstract |
|---|---|---|
| [1](../papers/streaming-itn.md#i1) | người đọc chưa biết ITN | ví dụ *$1.20*; nhắc sớm rằng phần lớn chữ giữ nguyên |
| [2](../papers/streaming-itn.md#i2) | hai nhóm đối thủ | ưu và nhược của từng nhóm khi chưa cần chạy trực tiếp |
| [3](../papers/streaming-itn.md#i3) | bảng có ô trống | các hệ thống trực tiếp đã có, và nguyên nhân đầy đủ của từng hạn chế |
| [4](../papers/streaming-itn.md#i4) | hàng wait-k | câu trả lời cho người trong ngành |
| [5](../papers/streaming-itn.md#i5) và đóng góp | tin chính, kết quả | phạm vi, danh sách những gì mới |

Nếu bạn viết introduction mà không biết đoạn này để làm gì, thường là vì một lựa chọn ở trên chưa được chốt. Quay lại chốt nó, rồi viết tiếp.

## Làm với bài của bạn { #cua-ban }

1. Viết bốn tin chính khác nhau từ cùng một bảng kết quả. Ghi câu hỏi người đọc sẽ hỏi sau mỗi tin.
2. Tìm hai cách cũ **bù nhau**: cách này thiếu đúng thứ cách kia có. Không tìm được thì xem [ba tình huống còn lại](index.md#bon-tinh-huong), mỗi bài dựng khoảng trống theo một kiểu khác.
3. Với mỗi cách cũ, hỏi *vì sao* hai lần liền.
4. Tìm trong sổ một lần chạy hỏng mà bạn hiểu vì sao hỏng. Nó có chứng minh được phần nào của phương pháp không?
5. Viết câu hỏi vào giữa mỗi hai câu của abstract. Chỗ nào không viết được câu hỏi là chỗ người đọc sẽ khựng lại.

Tiếp theo: đọc [Text Refinement từng câu một](../papers/text-refinement.md), rồi làm [tình huống 2, khi bài trước của chính bạn đã lấp mất khoảng trống cũ](text-refinement.md).
