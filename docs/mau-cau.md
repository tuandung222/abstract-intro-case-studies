# Mẫu câu và từ vựng

Trang này là nơi **tra cứu** khi đang viết. Các mẫu xếp theo việc của câu: bạn cần nêu hạn chế thì vào mục *Nêu hạn chế*. Không cần học thuộc.

**Cách dùng một mẫu:**

1. Tìm mục ứng với việc câu cần làm.
2. Thay phần trong ngoặc vuông bằng nội dung của bạn.
3. Đọc lại câu với câu trước và câu sau. Mẫu đúng ngữ pháp vẫn có thể sai chỗ.
4. Mở paper ở cột *Xem* để thấy mẫu được dùng thật ra sao.

Các mẫu được viết lại từ cấu trúc câu trong bốn paper, không phải câu trích. Cột *Điền thử* dùng *LiveMinutes*, công cụ ghi quyết định trong cuộc họp. **Tên và số liệu chỉ để minh họa.**

!!! note "Dùng mẫu câu có phải là đạo văn không?"
    Dùng lại **cấu trúc** như *While ..., it cannot ... because ...* là bình thường, vì đó là ngữ pháp chung. Chép lại **nội dung và cả câu** của người khác mà không trích dẫn mới là đạo văn. Nếu câu của bạn chỉ khác câu gốc vài từ mà vẫn nói cùng một ý, hãy viết lại bằng lời của mình và dẫn nguồn.

## Giới thiệu bài toán { #bai-toan }

| Mẫu | Điền thử | Xem |
|---|---|---|
| **[Task] turns [input] into [output].**<br>[Bài toán] biến [đầu vào] thành [đầu ra]. | Live note-taking turns an ongoing meeting into a list of decisions. | [ITN A1](papers/streaming-itn.md#a1) |
| **[Data] frequently suffers from [problem], including [A], [B], and [C].**<br>[Dữ liệu] thường bị [vấn đề], gồm [A], [B] và [C]. | Meeting notes frequently suffer from missing information, including owners, deadlines, and late changes. | [Refinement A1](papers/text-refinement.md#a1) |
| **For example, it converts [input] to [output].**<br>Ví dụ, nó đổi [đầu vào] thành [đầu ra]. | For example, it converts ten minutes of debate to “Launch moves to 3 March.” | [ITN I1.4](papers/streaming-itn.md#i1) |
| **We define [this set of steps] as [name].**<br>Bài gọi [nhóm việc này] là [tên]. | We define finding, confirming, and recording decisions as live note-taking. | [Refinement I1.4](papers/text-refinement.md#i1) |
| **Managing [difficulty] is a core challenge in [field], as [reason].**<br>Xử lý [khó khăn] là thách thức chính của [lĩnh vực], vì [lý do]. | Separating proposals from decisions is a core challenge in note-taking, as both are phrased alike. | [EDWARD I1.1](papers/edward-nmt.md#i1) |

**Chọn mẫu nào?** Bài toán ít người biết: mẫu 1, thêm mẫu 3 ngay sau. Bài toán chưa có tên: mẫu 2, rồi mẫu 4. Người đọc đã quen bài toán: mẫu 5, vào thẳng chỗ khó.

## Nói về công trình trước { #cong-trinh-truoc }

| Mẫu | Điền thử | Xem |
|---|---|---|
| **Methods in [field] fall into two groups: [A] and [B].**<br>Các phương pháp trong [lĩnh vực] chia thành hai nhóm: [A] và [B]. | Note-taking tools fall into two groups: trigger-based and offline. | [ViP-VL I2.1](papers/vip-vl.md#i2) |
| **[Method] unified both groups by [trait].**<br>[Phương pháp] gộp hai nhóm bằng cách [đặc điểm]. | Later tools unified both groups by running a summarizer on short chunks. | [ViP-VL I2.5](papers/vip-vl.md#i2) |
| **[Method] simplified this by replacing [costly part] with [cheap part].**<br>[Phương pháp] làm gọn hơn bằng cách thay [phần tốn kém] bằng [phần rẻ]. | Recent tools simplified this by replacing hand labels with meeting minutes. | [ViP-VL I2.6](papers/vip-vl.md#i2) |
| **Prior work handles [problems] in isolation.**<br>Các công trình trước xử lý [các vấn đề] tách rời nhau. | Prior work handles proposals and confirmations in isolation. | [Refinement I2.1](papers/text-refinement.md#i2) |
| **A natural alternative is to use [method] for [our task].**<br>Một hướng tự nhiên là dùng [phương pháp] cho [bài toán này]. | A natural alternative is to use an offline summarizer for live note-taking and run it every few minutes. | [Refinement I3.1](papers/text-refinement.md#i3) |

**Lưu ý.** Khi nhắc tới một công trình cụ thể, để tên tác giả làm chủ ngữ và kèm trích dẫn: *A et al. (2024) extended ...* Viết như vậy gọn hơn *In the paper of A et al. (2024), the authors extended ...* Khi nhắc tới cả nhóm, đặt trích dẫn ở cuối: *Most tools use trigger phrases (A et al., 2024; B et al., 2025).* A, B và năm ở đây là ví dụ, bạn thay bằng tên thật.

## Nêu hạn chế { #han-che }

| Mẫu | Điền thử | Xem |
|---|---|---|
| **[Methods] rely on [X], limiting [Y].**<br>[Các phương pháp] dựa vào [X], làm giảm [Y]. | Live tools rely on hand-written phrases, limiting the range of decisions they can catch. | [ITN A2](papers/streaming-itn.md#a2) |
| **While [method] offers [strength], it cannot [need] due to [cause].**<br>Tuy [phương pháp] có [điểm mạnh], nó không [điều cần] do [nguyên nhân]. | While summarizers offer high quality, they cannot run live due to their need for the full transcript. | [ITN A3](papers/streaming-itn.md#a3) |
| **[Method] excels at [strength] but depends on [cost]. This dependence limits [goal].**<br>[Phương pháp] rất tốt ở [điểm mạnh] nhưng phụ thuộc vào [cái giá]. Sự phụ thuộc này hạn chế [mục tiêu]. | Live tools excel at responding quickly but depend on hand-written phrases. This dependence limits their coverage. | [ITN I2.6-I2.7](papers/streaming-itn.md#i2) |
| **When applied to [our task], [component] suffers from [cause], resulting in [symptom].**<br>Khi dùng cho [bài toán này], [bộ phận] gặp [nguyên nhân], dẫn tới [biểu hiện]. | When applied to ongoing meetings, summarizers suffer from missing context, resulting in false decisions. | [Refinement A4](papers/text-refinement.md#a4) |
| **It remains unclear whether [gain] comes from [A] or [B].**<br>Vẫn chưa rõ [cải thiện] đến từ [A] hay [B]. | It remains unclear whether the gain comes from better audio or better models. | [ViP-VL I3.5](papers/vip-vl.md#i3) |
| **This leaves a gap: [field] lacks a [thing] that is both [A] and [B].**<br>Vậy còn một khoảng trống: [lĩnh vực] chưa có [thứ gì] vừa [A] vừa [B]. | This leaves a gap: teams lack a note-taker that is both immediate and complete. | [ViP-VL I4.3](papers/vip-vl.md#i4) |
| **Consequently, [who] lacks a unified way to [goal].**<br>Vì vậy, [ai] chưa có một cách chung để [mục tiêu]. | Consequently, teams lack a unified way to record decisions as they happen. | [EDWARD I2.6](papers/edward-nmt.md#i2) |

**Chọn mẫu nào?** Nói về **một** nhóm: mẫu 1 đến 4. Chốt lại sau khi đã nói xong **các** nhóm: mẫu 6 hoặc 7. Mẫu 5 dùng khi bài của bạn đi tìm hiểu nguyên nhân, chưa chắc đã đề xuất phương pháp mới.

## Nêu đặc điểm của bài toán { #dac-diem }

| Mẫu | Điền thử | Xem |
|---|---|---|
| **Unlike [neighbouring task], [our task] only requires [simple thing].**<br>Khác với [bài toán gần đó], [bài toán này] chỉ cần [điều đơn giản]. | Unlike article summarization, live note-taking only requires handling one decision at a time. | [ITN I4.7](papers/streaming-itn.md#i4) |
| **[Our task] is different: it is [easy property] yet [hard property].**<br>[Bài toán này] thì khác: nó [điều dễ] nhưng [điều khó]. | A meeting is different: decisions arrive one at a time, yet confirmation may come much later. | [Refinement I3.3](papers/text-refinement.md#i3) |
| **We find that [condition] is crucial for [goal]. Based on this, we [design].**<br>Bài tìm ra rằng [điều kiện] rất quan trọng cho [mục tiêu]. Từ đó, nhóm tác giả [thiết kế]. | We find that agreement from a second speaker is crucial for telling decisions from proposals. Based on this, we wait for it before writing. | [ViP-VL I5.2-I5.3](papers/vip-vl.md#i5) |

**Khác nhau ở đâu?** Mẫu 1 và 2 nói về điều **ai cũng kiểm tra được** khi nhìn vào bài toán. Mẫu 3 nói về điều **bạn tìm ra bằng thí nghiệm**, nên cần có bảng hoặc hình chứng minh.

## Đề xuất phương pháp { #phuong-phap }

| Mẫu | Điền thử | Xem |
|---|---|---|
| **To enable [goal], we introduce [part].**<br>Để có [mục tiêu], bài đưa ra [thành phần]. | To enable live output, we introduce a Listen–Confirm–Write policy. | [ITN A5](papers/streaming-itn.md#a5) |
| **To overcome [problem], we apply [known technique] to [new place].**<br>Để vượt qua [vấn đề], bài dùng [kỹ thuật có sẵn] cho [chỗ mới]. | To overcome the lack of labelled meetings, we apply automatic labelling to old meeting minutes. | [EDWARD I3.2](papers/edward-nmt.md#i3) |
| **To eliminate [constraint], we replace [old part] with [new part].**<br>Để bỏ [ràng buộc], bài thay [phần cũ] bằng [phần mới]. | To eliminate hand-written phrases, we replace them with a learned detector. | [EDWARD I3.3](papers/edward-nmt.md#i3) |
| **Rather than [old behaviour], the model [new behaviour] once [condition].**<br>Thay vì [cách cũ], model [cách mới] khi [điều kiện]. | Rather than summarizing at fixed intervals, the model writes a note once a second speaker agrees. | [Refinement I4.5](papers/text-refinement.md#i4) |
| **During training, we [A]. During inference, we [B].**<br>Khi huấn luyện, [A]. Khi chạy, [B]. | During training, we hide the end of each meeting. During inference, we process audio as it arrives. | [Refinement I4.4-I4.5](papers/text-refinement.md#i4) |

**Lưu ý ngữ pháp.** Sau cụm *To + động từ*, chủ ngữ nên là bên thực hiện việc đó: *we* hoặc tên phương pháp. *To enable live output, we introduce a policy* rõ hơn *To enable live output, a policy is introduced*. Xem [mục đích trước, kỹ thuật sau](nhap-mon/viet-cau.md#muc-dich).

## Báo cáo kết quả { #ket-qua }

| Mẫu | Điền thử | Xem |
|---|---|---|
| **On [data], [method] [result with number], against [number] for [baseline].**<br>Trên [dữ liệu], [phương pháp] đạt [con số], so với [con số] của [baseline]. | On 200 meetings, LiveMinutes finds 84% of decisions, against 61% for a trigger-based tool. | [ITN A6](papers/streaming-itn.md#a6) |
| **[Method] is comparable to [stronger reference] while outperforming [direct rival].**<br>[Phương pháp] gần ngang [mức tham chiếu mạnh hơn] và tốt hơn [đối thủ trực tiếp]. | LiveMinutes is comparable to an offline summarizer (84% vs. 88%) while outperforming a trigger-based tool (61%). | [ITN A6](papers/streaming-itn.md#a6) |
| **Our model narrows the gap to [stronger reference] across all [settings].**<br>Model này thu hẹp khoảng cách với [mức mạnh hơn] ở mọi [điều kiện]. | Our model narrows the gap to offline summarizers across all meeting lengths. | [Refinement A6](papers/text-refinement.md#a6) |
| **Trained on [amount], our model [result] on [number] tasks: [list].**<br>Được huấn luyện trên [lượng dữ liệu], model đạt [kết quả] ở [số] bài toán: [kể tên]. | Trained on 1,000 past meetings, our model improves on earlier tools in two tasks: finding decisions and naming their owners. | [ViP-VL A3](papers/vip-vl.md#a3) |
| **All variants come from a single [checkpoint], without retraining.**<br>Mọi phiên bản lấy từ một [checkpoint] duy nhất, không huấn luyện lại. | The phone and laptop versions come from a single model, without retraining. | [EDWARD A7](papers/edward-nmt.md#a7) |
| **... yields a [number]% relative reduction in [metric].**<br>... giảm tương đối [số]% về [thước đo]. | Waiting for confirmation yields a 40% relative reduction in false notes. | [Refinement A7](papers/text-refinement.md#a7) |

Mẫu đầu tiên không có trong bốn paper ở dạng này. Đó là [A6 của Streaming ITN](papers/streaming-itn.md#goi-y) sau khi thêm số. Nên dùng mẫu này trước, các mẫu còn lại để bổ sung.

Với mẫu cuối, hãy phân biệt [giảm tuyệt đối và giảm tương đối](thuat-ngu.md#tuong-doi).

## Từ nối và cách dùng { #tu-noi }

Từ nối cho người đọc biết câu sắp tới **quan hệ thế nào** với câu trước. Chọn sai từ thì quan hệ cũng sai theo.

| Từ | Dùng khi | Ví dụ | Có trong |
|---|---|---|---|
| *While, Although* + mệnh đề | công nhận ưu điểm rồi nêu hạn chế | *While they respond instantly, they miss new wordings.* | cả bốn bài |
| *Despite* + cụm danh từ | như trên, nhưng sau nó **không** có động từ chia | *Despite their speed, they miss new wordings.* | EDWARD |
| *However,* | câu mới ngược với câu trước | *They respond instantly. However, they miss new wordings.* | cả bốn bài |
| *Nevertheless,* | dù đã có cải tiến, vấn đề vẫn còn | *Recent tools cover more phrases. Nevertheless, they miss new ones.* | ViP-VL |
| *In contrast, Conversely,* | chuyển sang nhóm đối lập | *Live tools are fast. In contrast, summarizers must wait.* | Refinement, ViP-VL |
| *Meanwhile,* | chuyển sang một nhóm khác, chưa khen chê | *Meanwhile, summarizers are designed for finished text.* | Refinement |
| *Consequently,* | rút ra hệ quả từ câu trước | *They read the whole transcript. Consequently, they cannot run live.* | cả bốn bài |
| *Rather than* + V-ing | so cách cũ với cách mới | *Rather than rewriting the summary, it adds one line.* | Refinement, ITN |
| *Based on this insight,* | từ phát hiện sang phương pháp | *Based on this insight, we wait for a second speaker.* | ViP-VL |

**Dễ nhầm nhất:** dùng *Moreover* hoặc *Furthermore* cho mọi chỗ. Hai từ này chỉ báo *thêm một ý cùng chiều*. Nếu câu sau là hệ quả, phải dùng *Consequently*. Nếu câu sau trái chiều, phải dùng *However*.

## Động từ theo mức độ { #dong-tu }

| Muốn nói | Động từ | Lưu ý |
|---|---|---|
| Thứ mình tạo ra | *propose, introduce, present* | *propose* cho phương pháp; *present* hợp với model, dữ liệu, công cụ |
| Dùng thứ có sẵn | *adapt, apply, build on, extend* | luôn kèm trích dẫn; *adapt* nghĩa là có sửa, *apply* là dùng gần như nguyên trạng |
| Thay một phần | *replace, eliminate* | *eliminate* nghĩa là bỏ hẳn; nếu chỉ bớt đi thì dùng *reduce* |
| Kết quả ngang nhau | *match, be comparable to, approach* | *match* là bằng; *approach* nghĩa là vẫn còn kém |
| Kết quả tốt hơn | *outperform, improve on, reduce* | thêm số và mức để so |
| Bằng chứng chưa chắc | *suggest, indicate* | dùng khi thí nghiệm còn hẹp |
| Bằng chứng mạnh | *show, demonstrate, confirm* | dùng khi có bảng hoặc hình trực tiếp |
| Chắc chắn tuyệt đối | *prove, guarantee, ensure* | cần có chứng minh, hoặc một cơ chế khiến điều đó luôn đúng |

## Cặp từ cho cách cũ và cách mới { #cap-tu }

| Cách cũ | Cách mới | Gặp ở |
|---|---|---|
| *fixed* (cố định) | *dynamic* (thay đổi theo đầu vào) | Refinement, EDWARD |
| *rigid* (cứng) | *adaptive* (thích ứng) | EDWARD |
| *entire* (toàn bộ) | *elastic* (co giãn được) | EDWARD |
| *fragmented* (rời rạc) | *unified, single* (thống nhất, một) | Refinement |
| *manual, expert-crafted* (làm bằng tay) | *learned, data-driven* (học từ dữ liệu) | ITN |

Chỉ dùng một cặp khi phương pháp **thật sự** đổi đúng thứ đó. Viết *adaptive* thì phải có một thứ thay đổi theo đầu vào.

## Lỗi tiếng Anh hay gặp khi viết theo thói quen tiếng Việt { #loi-tieng-anh }

Mục này không lấy từ bốn paper. Đây là những lỗi dễ mắc khi nghĩ câu bằng tiếng Việt rồi chuyển sang tiếng Anh.

| Sai | Đúng | Vì sao |
|---|---|---|
| *Although it is fast, **but** it misses decisions.* | *Although it is fast, it misses decisions.* | *tuy ... nhưng* trong tiếng Anh chỉ cần một từ |
| *Because it is slow, **so** we ...* | *Because it is slow, we ...* | tương tự, *vì ... nên* chỉ cần một từ |
| *Despite **of** the cost ...* | *Despite the cost ...* | *despite* không đi với *of*; *in spite of* thì có |
| *Many **researches** show ...* | *Many studies show ...* | *research* không đếm được; *information, evidence, equipment* cũng vậy |
| *It outperforms **than** the baseline.* | *It outperforms the baseline.* | *outperform* đã có nghĩa *tốt hơn* |
| *This allows **to reduce** cost.* | *This allows us to reduce cost.* | *allow, enable* cần tân ngữ trước *to* |
| *It is fast, **however** it misses ...* | *It is fast; however, it misses ...* | *however* không nối được hai mệnh đề bằng dấu phẩy |
| *We **make** an experiment.* | *We run / conduct an experiment.* | cách kết hợp từ cố định |
| *The number of notes **are** ...* | *The number of notes is ...* | chủ ngữ là *number*, số ít |
| *Our method is **more better**.* | *Our method is better.* | *better* đã là so sánh hơn |
