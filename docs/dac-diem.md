# Tám đặc điểm chung

Trang này tổng hợp những cách viết lặp lại qua bốn paper. Mỗi mục gồm: bằng chứng trong bài, vì sao có ích, một ví dụ viết trước và sau khi sửa.

Các ví dụ dùng một phương pháp giả định tên là *LiveMinutes*, công cụ ghi lại quyết định trong cuộc họp ngay khi đang họp. **Tên và số liệu chỉ để minh họa.**

| | Đặc điểm | Streaming ITN | Text Refinement | ViP-VL | EDWARD-NMT |
|--:|---|:-:|:-:|:-:|:-:|
| 1 | [Khoảng trống nằm giữa hai nhóm phương pháp](#khoang-trong) | ● | ● | ● | ● |
| 2 | [Nêu ưu điểm trước, hạn chế sau](#uu-diem-truoc) | ● | ◐ | ● | ● |
| 3 | [Nêu nguyên nhân của hạn chế](#nguyen-nhan) | ● | ● | ● | ◐ |
| 4 | [Thiết kế dựa vào đặc điểm của bài toán](#dac-diem-bai-toan) | ● | ● | ◐ | – |
| 5 | [Dùng lại từ khóa của vấn đề ở lời giải](#tu-khoa) | ● | ● | ◐ | ● |
| 6 | [Nêu mục đích trước, kỹ thuật sau](#muc-dich) | ◐ | ◐ | ◐ | ● |
| 7 | [Kết quả đáp lại khoảng trống](#ket-qua) | ● | ● | ◐ | ● |
| 8 | [Tên gọi nói được nội dung](#ten-goi) | ● | ● | ◐ | ● |

<small>● thể hiện rõ, ◐ có nhưng ít hoặc chưa trọn, – không thấy. Đây là đánh giá khi đọc, không phải số đo.</small>

Nếu chỉ học ba điều, hãy chọn mục **1, 3 và 4**. Chúng quyết định lập luận của bài. Các mục còn lại giúp trình bày lập luận đó rõ hơn.

## 1. Khoảng trống nằm giữa hai nhóm phương pháp { #khoang-trong }

Cách yếu nhất để nêu khoảng trống là nói đề tài *ít được nghiên cứu*. Người đọc có thể hỏi lại: ít người làm vì khó, hay vì không cần?

Bốn bài đều nêu khoảng trống theo cách khác: có hai hướng đi, mỗi hướng thiếu một điều.

| Paper | Hướng thứ nhất | Hướng thứ hai | Câu nêu khoảng trống |
|---|---|---|---|
| [Streaming ITN](papers/streaming-itn.md#i3) | hybrid: streaming được, khó mở rộng | end-to-end: dễ mở rộng, không streaming được | A2-A3, I3.6-I3.7 |
| [Text Refinement](papers/text-refinement.md#i3) | luật viết tay: khó mở rộng | dịch đồng thời: đầu ra bị lệch so với đầu vào | A2-A4, I2.4 và I3.4 |
| [ViP-VL](papers/vip-vl.md#i4) | model tiếng Việt đầu tiên: chậm | VietASR: không công bố trọng số | I4.1-I4.3 |
| [EDWARD-NMT](papers/edward-nmt.md#i2) | adapter: vẫn cố định | Neural Architecture Search (NAS): phức tạp | I2.3, I2.5, I2.6 |

**Vì sao có ích.** Khoảng trống kiểu này kiểm chứng được và cho biết luôn phương pháp mới cần có gì: cả hai điều kia cộng lại.

!!! example "Trước và sau"
    **Trước:** Live meeting notes remain underexplored.

    **Sau:** Trigger-based tools run live but miss decisions that nobody phrased in advance. Offline summarizers catch them but must wait for the full transcript.

**Cách tự làm:** kẻ bảng hai cột cho hai tính chất bạn cần, mỗi hàng là một nhóm phương pháp. Nếu không hàng nào có đủ hai dấu "có", bạn đã có khoảng trống.

## 2. Nêu ưu điểm trước, hạn chế sau { #uu-diem-truoc }

Khi nói về công trình trước, các bài này thường ghép ưu và nhược vào một câu, ưu đứng trước:

| Từ nối | Xuất hiện ở |
|---|---|
| *While...* | ITN I3.3, I3.7 · Refinement I3.5 · ViP-VL I3.2, I3.6, I4.1 · EDWARD I2.3 |
| *Although..., Despite...* | EDWARD I2.1, I2.5 |
| *... but ...* | ITN I2.6 · ViP-VL I4.2 |
| *However, while effective...* | ITN I4.5 |

**Vì sao có ích.** Câu cho thấy bạn hiểu công trình đó và đang nói về một giới hạn cụ thể. Vế chính của câu, tức phần sau dấu phẩy, là hạn chế, nên điều cần nhấn vẫn nằm đúng chỗ.

!!! example "Trước và sau"
    **Trước:** Trigger-based tools perform poorly.

    **Sau:** While trigger-based tools respond instantly, they miss decisions phrased in new ways.

**Khi nào nên dừng:** introduction của Streaming ITN dùng *while* sáu lần. Khi hai câu liền nhau cùng cấu trúc, nên đổi một câu sang *but* hoặc tách làm hai.

## 3. Nêu nguyên nhân của hạn chế { #nguyen-nhan }

Nói một phương pháp *kém* thì chưa đủ. Các bài này thường đi tiếp một bước: kém **vì** bộ phận nào.

| Paper | Nguyên nhân | Hậu quả |
|---|---|---|
| Streaming ITN, I3.7 | cross-attention nhìn toàn câu | không xử lý từng phần được |
| Text Refinement, A4 và I3.3-I3.4 | lịch chờ cố định, số token hai bên không đều | decoder lệch, sinh hallucination |
| ViP-VL, I3.6-I3.7 | nén thời gian quá mức | mất âm ngắn, lỗi tăng |
| EDWARD-NMT, I2.4 | top-k cố định | token dễ và khó tốn như nhau |

**Vì sao có ích.** Nguyên nhân chỉ ra chỗ cần sửa. Đọc xong *lịch chờ cố định làm lệch decoder*, người đọc đã đoán được lời giải sẽ là một lịch chờ linh hoạt. Lời giải nhờ vậy có vẻ tự nhiên.

!!! example "Trước và sau"
    **Trước:** Offline summarizers cannot be used in live meetings.

    **Sau:** Offline summarizers cannot run live because they read the whole transcript before writing the first note.

**Cách tự làm:** viết câu nêu hạn chế, rồi thêm *because* và điền tiếp. Nếu không điền được, có lẽ bạn chưa hiểu rõ vấn đề mình đang giải.

## 4. Thiết kế dựa vào đặc điểm của bài toán { #dac-diem-bai-toan }

Đây là phần thuyết phục nhất ở hai bài streaming. Trước khi nói về phương pháp, bài chỉ ra một điều **đúng với bài toán này** mà các phương pháp khác chưa dùng tới.

| Paper | Đặc điểm | Thiết kế dựa vào đó |
|---|---|---|
| Streaming ITN, I4.7 | chỉ vài cụm thay đổi, thứ tự từ giữ nguyên | chép phần không đổi, chỉ gọi decoder cho cụm cần đổi |
| Text Refinement, I3.3 | đi một chiều từ trái sang phải | viết ra khi attention tới token mới nhất đã giảm |
| ViP-VL, I5.2 | masking phải đồng bộ với mức nén của encoder | ghép khung và chọn ngưỡng masking theo mức nén đó |

Ở ViP-VL, đây là phát hiện từ thí nghiệm, không phải đặc điểm có sẵn của bài toán, nhưng cách dùng giống nhau: nêu phát hiện trước, rồi viết *Based on this insight*.

**Vì sao có ích.** Nó trả lời câu hỏi mà người phản biện hay đặt: vì sao lại làm như vậy, và vì sao không dùng thẳng phương pháp của lĩnh vực bên cạnh.

!!! example "Trước và sau"
    **Trước:** We propose a novel attention module for live notes.

    **Sau:** Unlike an article, a meeting settles one decision at a time, and later talk rarely reopens it. LiveMinutes therefore writes each note as soon as the decision is confirmed.

**Khi không có:** abstract và introduction của EDWARD-NMT không nêu đặc điểm nào của dịch máy làm cơ sở cho thiết kế. Thân bài thì có dựa vào chiều dịch (mục 3.3 và 3.5). Nhắc sớm điều này sẽ cho thấy vì sao phương pháp hợp với dịch máy.

## 5. Dùng lại từ khóa của vấn đề ở lời giải { #tu-khoa }

Khi vấn đề được gọi bằng một từ, lời giải dùng lại chính từ đó hoặc từ trái nghĩa.

| Paper | Ở phần vấn đề | Ở phần lời giải |
|---|---|---|
| Streaming ITN | *manual rules, IOB labeling* (I2.7, I3.6) | *eliminates the need for* hai thứ đó (I5.2) |
| Text Refinement | *misalignment, hallucinations* (A4) | *to mitigate misalignment hallucinations* (A5) |
| Text Refinement | *fixed* schedules, *strong* attention (A4, I3.2) | *dynamic* policy, *weak* attention (A5) |
| ViP-VL | *synchronization* (I5.2) | *synchronized* subsampling (A2), sửa lỗi đồng bộ (I5.3) |
| EDWARD-NMT | *rigid, statically fixed* (A2) | *adaptive, dynamically* (A4) |

**Vì sao có ích.** Từ lặp lại cho biết lời giải nào ứng với vấn đề nào. Đổi sang từ đồng nghĩa để tránh lặp sẽ làm mất dấu nối này.

!!! example "Trước và sau"
    **Trước:** Existing tools use *fixed* trigger phrases. We present a *novel* and *powerful* detector.

    **Sau:** Existing tools use *fixed* trigger phrases. LiveMinutes *learns* its triggers from past meetings.

## 6. Nêu mục đích trước, kỹ thuật sau { #muc-dich }

Kỹ thuật lạ dễ hiểu hơn khi đã biết nó dùng để làm gì.

- EDWARD-NMT làm đều nhất: cả bốn câu của đoạn 3 đều nêu mục đích trước.
- Streaming ITN dùng ở A5 và I4.1, Text Refinement ở I4.1 và I4.3, ViP-VL ở A2 và A4.

!!! example "Trước và sau"
    **Trước:** We use a two-threshold confirmation head to avoid writing notes too early.

    **Sau:** To avoid writing notes too early, we wait until two speakers agree.

**Đừng lạm dụng.** Nếu câu nào cũng mở bằng *To...*, đoạn văn sẽ đều đều. Một đoạn giới thiệu nhiều thành phần như ở EDWARD-NMT là chỗ hợp nhất.

## 7. Kết quả đáp lại khoảng trống { #ket-qua }

Câu kết quả tốt trả lời đúng những gì phần vấn đề đã nêu.

| Paper | Khoảng trống | Kết quả |
|---|---|---|
| Streaming ITN | hybrid khó mở rộng, end-to-end không streaming | hơn hybrid, ngang bản không streaming, đạt độ trễ (A6) |
| Text Refinement | dịch đồng thời dùng lịch chờ cố định nên bị lệch | hơn các baseline đó ở *mọi* mức độ trễ (A6) |
| EDWARD-NMT | model cố định một cỡ | nhiều cỡ từ một checkpoint, không huấn luyện lại (A7) |
| ViP-VL | có model lớn nhưng không công bố | công bố trọng số (A4). Phần tốc độ thì A3 chưa nói |

**Dùng hai mốc.** Streaming ITN và Text Refinement đều đặt kết quả giữa một mốc trên (bản offline) và một mốc dưới (baseline cùng loại). Người đọc biết phương pháp đã đi được bao xa và còn cách bao nhiêu.

!!! example "Trước và sau"
    **Trước:** Extensive experiments validate our approach.

    **Sau:** LiveMinutes finds 84% of decisions, against 61% for a trigger-based tool and 88% for an offline summarizer that reads the whole transcript.

## 8. Tên gọi nói được nội dung { #ten-goi }

| Loại tên | Ví dụ | Cho biết điều gì |
|---|---|---|
| Tên theo chuỗi hành động | *Read–Tag–Write* | phương pháp làm ba bước, theo thứ tự đó |
| Tên cho bài toán | *synchronous text stream refinement* | gom nhiều lỗi thành một việc |
| Tên theo cơ chế | *Weak-Attention Emission* | viết ra khi attention yếu |
| Tên viết tắt theo thành phần | *EDWARD* | ba phần của phương pháp, đúng thứ tự |
| Tên viết tắt theo loại model | *ViP-VL* | ngôn ngữ và kỹ thuật, chưa cho biết điểm mới |

**Vì sao có ích.** Tên được nhắc lại nhiều nhất trong cả bài. Nếu tên mang thông tin, mỗi lần nhắc lại là một lần giải thích.

!!! example "Trước và sau"
    **Trước:** We propose an advanced decision-aware decoding strategy.

    **Sau:** We propose a Listen–Confirm–Write policy.

## Lưu ý

- Bốn bài có nhiều đồng tác giả khác nhau, nên các đặc điểm trên là của cả nhóm, không phải của một người.
- Bốn bài là số lượng nhỏ. Bảng này cho biết điều gì *lặp lại*, chưa cho biết điều gì làm bài được nhận.
- Hai bài Interspeech ghi rõ có dùng công cụ AI để chỉnh sửa câu chữ. Vì vậy, phần đáng học là cách lập luận và sắp xếp ý, hơn là từng từ được chọn.
