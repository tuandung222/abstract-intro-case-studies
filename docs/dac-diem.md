# Tám đặc điểm chung

Sau khi đọc từng paper, trang này đặt cả bốn cạnh nhau để tìm những cách viết **lặp lại**. Mỗi đặc điểm được chọn vì nó xuất hiện ở ít nhất ba bài và có thể tập theo được.

Mỗi mục đi theo cùng một trình tự: ý chính, bằng chứng trong paper, vì sao có ích, một ví dụ trước và sau khi sửa, các bước tự làm, và lỗi hay gặp. Các ví dụ dùng *LiveMinutes*, công cụ ghi quyết định trong cuộc họp đã giới thiệu ở [phần nhập môn](nhap-mon/lap-luan.md#vi-du). **Tên và số liệu chỉ để minh họa.**

| | Đặc điểm | Streaming ITN | Text Refinement | ViP-VL | EDWARD-NMT |
|--:|---|:-:|:-:|:-:|:-:|
| 1 | [Khoảng trống nằm giữa hai nhóm phương pháp](#khoang-trong) | ● | ● | ● | ● |
| 2 | [Nêu ưu điểm trước, hạn chế sau](#uu-diem-truoc) | ● | ◐ | ● | ● |
| 3 | [Nêu nguyên nhân của hạn chế](#nguyen-nhan) | ● | ● | ● | ◐ |
| 4 | [Thiết kế dựa vào đặc điểm của bài toán](#dac-diem-bai-toan) | ● | ● | ◐ | – |
| 5 | [Dùng lại từ khóa của vấn đề ở lời giải](#tu-khoa) | ● | ● | ◐ | ● |
| 6 | [Nêu mục đích trước, kỹ thuật sau](#muc-dich) | ◐ | ◐ | ◐ | ● |
| 7 | [Kết quả trả lời khoảng trống](#ket-qua) | ● | ● | ◐ | ● |
| 8 | [Tên gọi nói được nội dung](#ten-goi) | ● | ● | ◐ | ● |

<small>● thể hiện rõ, ◐ có nhưng ít hoặc chưa trọn, – không thấy. Đây là đánh giá khi đọc, không phải số đo.</small>

**Nên bắt đầu từ đâu?** Học mục **1** và **3** trước, vì thiếu hai mục này thì bài chưa có lập luận. Mục **4** khó hơn, nhưng giúp trả lời câu *vì sao lại làm như vậy?* Các mục còn lại giúp trình bày cho rõ.

## 1. Khoảng trống nằm giữa hai nhóm phương pháp { #khoang-trong }

**Ý chính.** Nêu khoảng trống bằng cách đặt hai nhóm phương pháp cạnh nhau, mỗi nhóm thiếu một điều. Đừng chỉ nói đề tài còn ít người làm.

**Trong paper:**

| Paper | Hướng thứ nhất | Hướng thứ hai | Ở câu |
|---|---|---|---|
| [Streaming ITN](papers/streaming-itn.md#i3) | hybrid: streaming được, khó mở rộng | end-to-end: dễ mở rộng, không streaming được | A2-A3, I3.6-I3.7 |
| [Text Refinement](papers/text-refinement.md#i3) | luật viết tay: khó mở rộng | dịch đồng thời: chữ viết ra bị lệch | A2-A4, I2.4 và I3.4 |
| [ViP-VL](papers/vip-vl.md#i4) | model tiếng Việt đầu tiên: chậm | VietASR: không công bố trọng số | I4.1-I4.3 |
| [EDWARD-NMT](papers/edward-nmt.md#i2) | adapter: vẫn cố định | NAS: nhiều bước phức tạp | I2.3, I2.5, I2.6 |

**Vì sao có ích.** Câu *few people have studied this* để lại một nghi ngờ: ít người làm vì khó, hay vì không cần? Khoảng trống giữa hai nhóm thì không. Nó cho thấy đã có người thử, thử theo hai hướng, và mỗi hướng còn vướng một chỗ. Nó cũng cho người đọc biết trước phương pháp mới cần có gì: cả hai điều kia cộng lại.

!!! example "Trước và sau"
    **Trước:** Live meeting notes remain underexplored.

    **Sau:** Trigger-based tools run live but miss decisions worded in ways that nobody listed in advance. Offline summarizers catch them but must wait for the full transcript.

    Câu trước chỉ nói *ít người làm*. Hai câu sau nói rõ có hai loại công cụ, mỗi loại được gì và thiếu gì. Từ đó suy ra được: cần một công cụ vừa chạy trực tiếp vừa hiểu cách nói mới.

**Cách tự làm:**

1. Liệt kê năm tới mười công trình hoặc công cụ đã có ([cách tìm](khung-viet.md#nam-cau-hoi)).
2. Với mỗi cái, ghi một câu: *nó hoạt động bằng cách nào?*
3. Gom những cái có cách hoạt động giống nhau thành hai nhóm.
4. Chọn hai tính chất mà bài toán của bạn cần. Kẻ bảng, điền có hoặc không.
5. Nếu không hàng nào có đủ hai chữ "có", bạn đã có khoảng trống.

**Lỗi hay gặp.** Chọn một tính chất chỉ để mình thắng, ví dụ *có dùng kỹ thuật X hay không*. Tính chất phải là thứ người dùng cần, như chạy nhanh, chạy trực tiếp, không cần dữ liệu có nhãn.

## 2. Nêu ưu điểm trước, hạn chế sau { #uu-diem-truoc }

**Ý chính.** Khi nói về công trình trước, ghép ưu và nhược vào một câu. Ưu điểm ở mệnh đề phụ, hạn chế ở mệnh đề chính.

**Trong paper:**

| Từ nối | Xuất hiện ở |
|---|---|
| *While...* | ITN I3.3, I3.7 · Refinement I3.5 · ViP-VL I3.2, I3.6, I4.1 · EDWARD I2.3 |
| *Although..., Despite...* | ITN I3.1 · EDWARD I2.1, I2.5 |
| *... but ...* | ITN I2.6 · ViP-VL I4.2 |
| *However, while effective...* | ITN I4.5 |

**Vì sao có ích.** Có hai lý do. Thứ nhất, lời khen cụ thể cho thấy bạn đã đọc và hiểu công trình đó, nên lời phê bình đáng tin hơn. Thứ hai, mệnh đề chính là phần được nhấn, nên hạn chế vẫn là điều được nhớ. Xem thêm [mệnh đề chính](nhap-mon/viet-cau.md#menh-de-chinh).

!!! example "Trước và sau"
    **Trước:** Trigger-based tools perform poorly.

    **Sau:** While trigger-based tools respond instantly, they miss decisions phrased in new ways.

    Câu trước chê chung chung, người làm ra công cụ đó sẽ phản đối ngay. Câu sau công nhận nó nhanh, rồi chỉ ra đúng một việc nó không làm được.

**Cách tự làm:** viết hai cột cho mỗi công trình, *làm tốt điều gì* và *thiếu điều gì*. Cột đầu để trống nghĩa là bạn chưa đọc kỹ công trình đó.

**Lỗi hay gặp.** Dùng *While* cho mọi câu. Introduction của Streaming ITN có sáu câu dùng *while*. Khi hai câu liền nhau có cùng cấu trúc, đổi một câu sang *but*, hoặc tách thành hai câu ngắn.

## 3. Nêu nguyên nhân của hạn chế { #nguyen-nhan }

**Ý chính.** Nói một phương pháp *kém* thì chưa đủ. Phải nói kém **vì bộ phận nào**.

**Trong paper:**

| Paper | Nguyên nhân | Hậu quả |
|---|---|---|
| Streaming ITN, I3.7 | model phải nhìn toàn câu | không xử lý từng phần được |
| Text Refinement, A4 và I3.3-I3.4 | lịch chờ cố định, số chữ hai bên không đều | viết lệch, sai nội dung |
| ViP-VL, I3.6-I3.7 | nén thời gian quá mức | mất âm ngắn, lỗi tăng |
| EDWARD-NMT, I2.4 | số expert cho mỗi chữ bị cố định | chữ dễ và chữ khó tốn như nhau |

**Vì sao có ích.** Nguyên nhân chỉ ra chỗ cần sửa. Đọc xong *lịch chờ cố định làm chữ viết ra bị lệch*, bạn đã đoán được lời giải sẽ là một lịch chờ thay đổi được. Hạn chế và lời giải nối với nhau qua chính nguyên nhân đó.

!!! example "Trước và sau"
    **Trước:** Offline summarizers cannot be used in live meetings.

    **Sau:** Offline summarizers cannot run live because they read the whole transcript before writing the first note.

    Câu trước chỉ là một khẳng định. Câu sau đưa lý do, nên kiểm tra được đúng hay sai. Nó cũng gợi luôn hướng giải: một model không cần đọc hết mới viết.

**Cách tự làm:** viết câu nêu hạn chế, rồi thêm chữ *because* và điền tiếp. Nếu phần điền vào chỉ lặp lại hạn chế bằng từ khác (*it is slow because it takes a long time*), bạn chưa tìm ra nguyên nhân. Hỏi *vì sao* thêm một lần nữa.

**Lỗi hay gặp.** Nhầm hậu quả với nguyên nhân. *Tools are bad because users miss decisions* là nói hậu quả. Nguyên nhân phải nằm **bên trong** phương pháp: cách nó được thiết kế, dữ liệu nó dùng, giả định nó đặt ra.

## 4. Thiết kế dựa vào đặc điểm của bài toán { #dac-diem-bai-toan }

**Ý chính.** Trước khi nói về phương pháp, chỉ ra một điều **đúng với bài toán này** mà các phương pháp khác chưa dùng tới. Sau đó suy ra thiết kế từ điều đó.

**Trong paper:**

| Paper | Đặc điểm | Thiết kế suy ra |
|---|---|---|
| Streaming ITN, I4.7 | chỉ vài cụm thay đổi, thứ tự từ giữ nguyên | chép phần không đổi, chỉ viết lại cụm cần đổi |
| Text Refinement, I3.3 | đi một chiều từ trái sang phải | viết ra ngay khi không còn cần chờ chữ mới |
| ViP-VL, I5.2 | phần bị che phải khớp với mức nén của model | ghép khung và chọn ngưỡng che theo mức nén |

Ở ViP-VL, đây là một phát hiện từ thí nghiệm, không phải đặc điểm có sẵn của bài toán. Cách dùng trong bài viết thì giống nhau: nêu phát hiện trước, rồi viết *Based on this insight*.

**Vì sao có ích.** Nó trả lời hai câu reviewer hay hỏi nhất: *vì sao lại làm như vậy?* và *sao không dùng luôn phương pháp của lĩnh vực bên cạnh?* Không có đặc điểm này, phương pháp trông như một tập hợp kỹ thuật được chọn ngẫu nhiên.

!!! example "Trước và sau"
    **Trước:** We propose a novel attention module for live notes.

    **Sau:** Unlike an article, a meeting settles one decision at a time, and later talk rarely reopens it. LiveMinutes therefore writes each note as soon as the decision is confirmed.

    Câu trước chỉ cho biết có một *module* mới. Bản sau có hai câu: câu đầu nêu đặc điểm, câu sau bắt đầu phần thiết kế bằng *therefore*. Nhờ câu đầu, việc *ghi ngay* có lý do.

**Cách tự làm:**

1. Chọn bài toán gần với bài toán của bạn nhất.
2. Hoàn thành câu: *Khác với bài toán kia, bài toán của mình...*
3. Hoàn thành câu: *Vì vậy mình có thể...*
4. Thử bỏ câu 2 đi. Nếu câu 3 vẫn hợp lý như cũ, đặc điểm bạn chọn chưa thật sự dẫn tới thiết kế. Tìm đặc điểm khác.

**Khi bài không có.** Introduction của EDWARD-NMT có nêu một đặc điểm của dịch máy: dữ liệu trộn nhiều ngôn ngữ và lĩnh vực (I1.1). Bài dùng nó để giải thích vì sao chọn MoE, nhưng không nối nó với ba phần của phương pháp. Bài vẫn rõ nhờ khuôn mỗi vấn đề một lời giải, nhưng người đọc có thể hỏi vì sao phương pháp này lại dành cho dịch máy.

## 5. Dùng lại từ khóa của vấn đề ở lời giải { #tu-khoa }

**Ý chính.** Vấn đề được gọi bằng từ nào thì lời giải dùng lại đúng từ đó, hoặc từ trái nghĩa của nó.

**Trong paper:**

| Paper | Ở phần vấn đề | Ở phần lời giải |
|---|---|---|
| Streaming ITN | *manual rules, IOB labeling* (I2.7, I3.6) | *eliminates the need for* hai thứ đó (I5.2) |
| Text Refinement | *misalignment, hallucinations* (A4) | *to mitigate misalignment hallucinations* (A5) |
| Text Refinement | *fixed* schedules, *strong* attention (A4, I3.2) | *dynamic* policy, *weak* attention (A5) |
| ViP-VL | *synchronization*, nêu ở phần phát hiện (I5.2) | *synchronized* subsampling (A2), sửa lỗi đồng bộ (I5.3) |
| EDWARD-NMT | *rigid, statically fixed* (A2) | *adaptive, dynamically* (A4) |

**Vì sao có ích.** Từ lặp lại cho người đọc biết lời giải nào ứng với vấn đề nào. Trong văn thường, lặp từ hay bị coi là vụng. Trong paper thì nên lặp: đổi *scalability* thành *flexibility* có thể làm người đọc tưởng bạn đang nói về một tính chất khác.

!!! example "Trước và sau"
    **Trước:** Existing tools use *fixed* trigger phrases. We present a *novel* and *powerful* detector.

    **Sau:** Existing tools use *fixed* trigger phrases. LiveMinutes *learns* its triggers from past meetings.

    Ở bản trước, vấn đề là *cố định* còn lời giải là *mới* và *mạnh*. Hai từ này không trả lời vấn đề. Ở bản sau, *triggers* xuất hiện ở cả hai câu, và *learns* trả lời đúng chữ *fixed*.

**Cách tự làm:** gạch chân danh từ và tính từ chính trong phần hạn chế. Tìm chúng trong phần phương pháp. Từ nào không xuất hiện lại thì hoặc bạn chưa giải quyết vấn đề đó, hoặc bạn đã đổi từ.

**Lỗi hay gặp.** Dùng cặp trái nghĩa cho hay trong khi phương pháp không thật sự thay đổi điều đó. Viết *dynamic* thì phương pháp phải có một thứ thay đổi theo đầu vào.

## 6. Nêu mục đích trước, kỹ thuật sau { #muc-dich }

**Ý chính.** Cho người đọc biết một kỹ thuật dùng để làm gì **trước khi** họ gặp tên của nó.

**Trong paper.** EDWARD-NMT làm đều nhất: cả bốn câu của [đoạn 3](papers/edward-nmt.md#i3) đều nêu mục đích trước. Streaming ITN dùng ở A5 và I4.1, Text Refinement ở I4.1 và I4.3, ViP-VL ở A2 và A4.

**Vì sao có ích.** Tên kỹ thuật lạ không gợi ra điều gì cho người mới. Biết trước mục đích, họ có thể đọc tiếp dù chưa hiểu chi tiết: *à, cái này để giảm bộ nhớ*.

!!! example "Trước và sau"
    **Trước:** We apply speaker-aware temporal pooling to handle meetings where people talk over each other.

    **Sau:** To handle meetings where people talk over each other, we process each speaker separately.

    Bản sau đổi hai thứ. Mục đích được đưa lên trước, và tên kỹ thuật *speaker-aware temporal pooling* được thay bằng hành động *process each speaker separately*. Khi hành động đủ rõ, có thể chưa cần tới cái tên.

**Lỗi hay gặp.** Câu nào cũng mở bằng *To...*. Đoạn văn sẽ đều đều. Chỗ hợp nhất là đoạn giới thiệu nhiều thành phần. Sau cụm *To...*, chủ ngữ nên là bên thực hiện mục đích đó, xem [lưu ý ngữ pháp](nhap-mon/viet-cau.md#muc-dich).

## 7. Kết quả trả lời khoảng trống { #ket-qua }

**Ý chính.** Câu kết quả phải trả lời đúng những gì phần vấn đề đã nêu, không phải báo cáo mọi thứ đo được.

**Trong paper:**

| Paper | Khoảng trống | Kết quả |
|---|---|---|
| Streaming ITN | hybrid khó mở rộng, end-to-end không streaming | hơn hybrid, ngang bản không streaming, đạt độ trễ (A6) |
| Text Refinement | dịch đồng thời dùng lịch chờ cố định nên bị lệch | hơn các phương pháp đó ở *mọi* mức độ trễ (A6) |
| EDWARD-NMT | model cố định một cỡ | nhiều cỡ từ một lần huấn luyện (A7) |
| ViP-VL | có model học từ nhiều dữ liệu nhưng không công bố | công bố trọng số (A4). Phần tốc độ thì A3 chưa nói |

**Vì sao có ích.** Nêu vấn đề nào ở đầu bài thì phần kết quả phải trả lời vấn đề đó. Nếu bài nói cách cũ *chậm* mà kết quả chỉ có *độ chính xác*, câu hỏi về tốc độ vẫn còn nguyên.

**So với hai mức.** Streaming ITN và Text Refinement đều đặt kết quả giữa một mức tham chiếu trên (model được đọc cả câu) và đối thủ trực tiếp. Cách này cho biết cả hai điều: phương pháp hơn cách cũ bao nhiêu, và còn cách mức tốt nhất bao xa.

!!! example "Trước và sau"
    **Trước:** Extensive experiments validate our approach.

    **Sau:** LiveMinutes finds 84% of decisions, against 61% for a trigger-based tool and 88% for an offline summarizer that reads the whole transcript.

    Bản trước không cho biết đo gì, so với ai, được bao nhiêu. Bản sau có đủ cả ba. Nó cũng thừa nhận 84% còn thấp hơn 88%, và nói lý do ngay trong câu: model kia được đọc cả bản ghi.

**Cách tự làm:** kẻ hai cột, trái là các hạn chế bạn đã nêu, phải là kết quả tương ứng. Hàng nào thiếu cột phải thì hoặc làm thêm thí nghiệm, hoặc bỏ hạn chế đó ra khỏi phần mở đầu.

## 8. Tên gọi nói được nội dung { #ten-goi }

**Ý chính.** Đặt tên phương pháp sao cho người chưa đọc bài cũng đoán được phần nào nó làm gì.

**Trong paper:**

| Loại tên | Ví dụ | Cho biết điều gì |
|---|---|---|
| theo chuỗi hành động | *Read–Tag–Write* | làm ba bước, theo thứ tự đó |
| cho bài toán | *synchronous text stream refinement* | gom nhiều lỗi thành một việc |
| theo cơ chế | *Weak-Attention Emission* | viết ra khi attention yếu |
| viết tắt theo thành phần | *EDWARD* | ba phần của phương pháp, đúng thứ tự |
| viết tắt theo loại model | *ViP-VL* | ngôn ngữ và kỹ thuật, chưa cho biết điểm mới |

**Vì sao có ích.** Tên phương pháp được nhắc đi nhắc lại trong cả bài. Nếu tên có nghĩa, mỗi lần nhắc là một lần nhắc lại ý tưởng. Nếu tên không có nghĩa, người đọc phải nhớ thêm một ký hiệu.

!!! example "Trước và sau"
    **Trước:** We propose an advanced decision-aware decoding strategy.

    **Sau:** We propose a Listen–Confirm–Write policy.

    *Advanced* là lời tự khen, *decision-aware* thì mơ hồ. *Listen–Confirm–Write* kể được ba bước: nghe, chờ xác nhận, rồi ghi.

**Cách tự làm:** viết một câu tả phương pháp bằng lời thường, gạch chân hai hoặc ba **động từ** chính, rồi ghép chúng thành tên.

**Lỗi hay gặp.** Ép các chữ cái thành một từ đẹp nhưng không liên quan tới nội dung. Viết tắt chỉ có ích khi mỗi chữ cái ứng với một phần thật.

## Lưu ý

- Bốn bài có chung một số tác giả, nên một cách viết lặp lại có thể chỉ là thói quen của nhóm này. Trước khi coi là quy tắc, hãy tìm nó trong vài bài của nhóm khác.
- Bốn bài là số lượng nhỏ. Bảng ở đầu trang cho biết điều gì *lặp lại*, chưa cho biết điều gì làm bài được nhận.
- Hai bài Interspeech ghi rõ có dùng công cụ AI để chỉnh sửa câu chữ. Vì vậy nên học cách lập luận và sắp xếp ý hơn là từng từ được chọn.
