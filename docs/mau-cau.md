# Mẫu câu và từ vựng

Các mẫu dưới đây được viết lại từ cấu trúc câu trong bốn paper, không phải câu trích. Cột bên phải cho biết nên xem câu nào để thấy cách dùng thật.

## Giới thiệu bài toán

| Mẫu | Xem |
|---|---|
| [Task] is vital for converting [input] into [output]. | ITN A1 |
| [Data] frequently suffers from [problem], including [A], [B], and [C]. | Refinement A1 |
| For example, it converts [input] to [output]. | ITN I1.4 |
| We define [this set of steps] as [name of the task]. | Refinement I1.4 |
| Managing [difficulty] is a core challenge in [field], as [reason]. | EDWARD I1.1 |

## Nói về công trình trước

| Mẫu | Xem |
|---|---|
| Methods in [field] fall into two groups: [A] and [B]. | ViP-VL I2.1 |
| [Method] unified both groups by [trait]. | ViP-VL I2.5 |
| [Method] simplified this by replacing [costly part] with [cheap part]. | ViP-VL I2.6 |
| Prior work handles [problems] in isolation. | Refinement I2.1 |
| A natural alternative is to use [method] for [our task]. | Refinement I3.1 |

## Nêu hạn chế

| Mẫu | Xem |
|---|---|
| [Methods] rely on [X], limiting [Y]. | ITN A2 |
| While [method] offers [strength], it cannot [need] due to [cause]. | ITN A3 |
| [Method] excels at [strength] but depends on [cost]. This dependence limits [goal]. | ITN I2.6-I2.7 |
| When applied to [our task], [component] suffers from [cause], resulting in [symptom]. | Refinement A4 |
| It remains unclear whether [gain] comes from [A] or [B]. | ViP-VL I3.5 |
| This leaves a gap: [field] lacks a [thing] that is both [A] and [B]. | ViP-VL I4.3 |
| Consequently, [who] lacks a unified way to [goal]. | EDWARD I2.6 |

## Nêu đặc điểm của bài toán

| Mẫu | Xem |
|---|---|
| Unlike [neighbouring task], [our task] only requires [simple thing]. | ITN I4.7 |
| [Our task] is different: it is [easy property] yet [hard property]. | Refinement I3.3 |
| We find that [condition] is crucial for [goal]. Based on this, we [design]. | ViP-VL I5.2-I5.3 |

## Đề xuất phương pháp

| Mẫu | Xem |
|---|---|
| To enable [goal], we introduce [part]. | ITN A5 |
| To overcome [problem], we apply [known technique] to [new place]. | EDWARD I3.2 |
| To eliminate [constraint], we replace [old part] with [new part]. | EDWARD I3.3 |
| Rather than [old behaviour], the model [new behaviour] once [condition]. | Refinement I4.5 |
| During training, we [A]. During inference, we [B]. | Refinement I4.4-I4.5 |

## Báo cáo kết quả

| Mẫu | Xem |
|---|---|
| [Result] is comparable to [upper bound] while outperforming [direct rival]. | ITN A6 |
| Our model narrows the gap to [upper bound] across all [settings]. | Refinement A6 |
| Pretrained on [amount], our model [result] on [number] tasks: [list]. | ViP-VL A3 |
| All variants come from a single [checkpoint], without retraining. | EDWARD A7 |
| ... yields a [number]% relative reduction in [metric]. | Refinement A7 |

## Từ nối và việc của chúng

| Từ | Dùng khi | Có trong |
|---|---|---|
| *While, Although, Despite* | ghi nhận ưu điểm rồi nêu hạn chế | cả bốn bài |
| *However* | quay sang hạn chế | cả bốn bài |
| *Nevertheless* | hạn chế vẫn còn dù đã có cải tiến | ViP-VL |
| *Conversely, In contrast* | chuyển sang nhóm đối lập | Refinement, ViP-VL |
| *Meanwhile* | chuyển sang nhóm thứ hai | Refinement |
| *Consequently* | rút ra hệ quả | cả bốn bài |
| *Rather than* | đối chiếu cách cũ và cách mới | Refinement, ITN |
| *Based on this insight* | từ phát hiện sang phương pháp | ViP-VL |

## Động từ theo mức độ

| Muốn nói | Động từ | Lưu ý |
|---|---|---|
| Thứ mình tạo ra | *propose, introduce, present* | *present* hợp với model, dữ liệu, công cụ |
| Dùng thứ có sẵn | *adapt, apply, build on, extend* | luôn kèm trích dẫn |
| Thay một phần | *replace, eliminate* | nêu rõ phần bị thay |
| Kết quả ngang nhau | *match, comparable to, approach* | *approach* nghĩa là vẫn còn kém |
| Kết quả tốt hơn | *outperform, improve on, reduce* | thêm số và mốc |
| Bằng chứng chưa chắc | *suggest, indicate* | dùng khi thí nghiệm còn hẹp |
| Bằng chứng mạnh | *show, demonstrate, confirm* | dùng khi có bảng hoặc hình trực tiếp |

## Cặp từ cho cách cũ và cách mới

| Cách cũ | Cách mới | Paper |
|---|---|---|
| *fixed* | *dynamic* | Refinement, EDWARD |
| *rigid* | *adaptive* | EDWARD |
| *entire* expert pool | *elastic* dimensions | EDWARD |
| *fragmented* | *unified, single* | Refinement |
| *strong* attention | *weak* attention | Refinement |
| *manual, expert-crafted* | học từ dữ liệu | ITN |

Chỉ dùng cặp trái nghĩa khi phương pháp thật sự đổi đúng thứ đó.
