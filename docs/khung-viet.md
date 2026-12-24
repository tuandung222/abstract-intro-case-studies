# Khung viết

Khung này rút ra từ cấu trúc chung của bốn paper, có sửa các điểm yếu ở trang [Điểm cần tránh](diem-can-tranh.md).

**Hợp với:** bài đề xuất phương pháp mới cho một bài toán đã có vài hướng giải.

**Không hợp với:** bài phân tích hiện tượng hoặc bài lý thuyết. Bài công bố model hay dữ liệu có [khung riêng](#khung-model) ở cuối trang.

Ví dụ dùng phương pháp giả định *LiveMinutes*, công cụ ghi lại quyết định trong cuộc họp ngay khi đang họp. **Tên và số liệu chỉ để minh họa.**

## Bước 1: Trả lời năm câu hỏi { #nam-cau-hoi }

Làm bước này trước khi viết câu nào. Nếu chưa trả lời được câu 3 hoặc câu 4, vấn đề nằm ở ý tưởng, chưa phải ở câu chữ.

| | Câu hỏi | Ví dụ LiveMinutes |
|--:|---|---|
| 1 | Hai nhóm phương pháp hiện có là gì? | công cụ bắt cụm từ định sẵn; model tóm tắt offline |
| 2 | Mỗi nhóm có gì và thiếu gì? | nhóm đầu chạy trực tiếp nhưng bỏ sót; nhóm sau đủ ý nhưng phải chờ họp xong |
| 3 | Thiếu **vì** bộ phận nào? | cụm từ viết tay; model phải đọc hết rồi mới viết |
| 4 | Bài toán có đặc điểm gì mà hai nhóm chưa dùng? | mỗi quyết định chốt xong thì hiếm khi bị bàn lại |
| 5 | Kết quả so với cả hai nhóm ra sao? | 84%, so với 61% và 88% |

Từ câu 1 và 2, kẻ bảng:

| | Chạy trực tiếp | Không bỏ sót cách nói mới |
|---|:-:|:-:|
| Bắt cụm từ định sẵn | có | không |
| Tóm tắt offline | không | có |
| LiveMinutes | có | có |

## Bước 2: Viết abstract { #khung-abstract }

=== "Khung"

    > <b class="so">1</b> [Task] ==turns== [input] ==into== [output].
    >
    > <b class="so">2</b> Existing [group 1] ==rely on== [part that causes the problem], ==limiting== [quality B].
    >
    > <b class="so">3</b> ==While== [group 2] [has quality B], it cannot [quality A] ==because== [cause].
    >
    > <b class="so">4</b> ==We propose== [NAME], a [quality A], [quality B] [type of thing].
    >
    > <b class="so">5</b> [NAME] ==uses the fact that== [property of the task]==:== it [main mechanism].
    >
    > <b class="so">6</b> ==On== [data], it [result with number], ==against== [group 1 number] ==and== [group 2 number].
    >
    > <b class="so">7</b> [Second result: another setting, cost, or limit].

=== "Ví dụ"

    > <b class="so">1</b> Live note-taking ==turns== an ongoing meeting ==into== a list of decisions that people can act on.
    >
    > <b class="so">2</b> Existing live tools ==rely on== hand-written trigger phrases, ==limiting== them to decisions worded as expected.
    >
    > <b class="so">3</b> ==While== offline summarizers learn such wording from data, they cannot run live ==because== they read the whole transcript before writing.
    >
    > <b class="so">4</b> ==We propose== LiveMinutes, a live note-taker that learns from data.
    >
    > <b class="so">5</b> LiveMinutes ==uses the fact that== a confirmed decision is rarely reopened==:== it writes a note as soon as the group agrees and never revises it.
    >
    > <b class="so">6</b> ==On== 200 recorded meetings, it finds 84% of decisions, ==against== 61% for a trigger-based tool ==and== 88% for an offline summarizer.
    >
    > <b class="so">7</b> Notes appear 6 seconds after a decision on average, and quality drops most in meetings with more than ten speakers.

| Câu | Học từ |
|---|---|
| 1 | Streaming ITN, A1: định nghĩa theo đầu vào và đầu ra |
| 2, 3 | Streaming ITN, A2 và A3: hai nhóm đối xứng |
| 4 | Streaming ITN, A4: hai tính từ đứng cạnh nhau |
| 5 | Text Refinement, I3.3 và I4.5: đặc điểm dẫn tới thiết kế |
| 6 | Text Refinement, A6: hai mốc so sánh, có thêm số |
| 7 | Text Refinement, A7: thử ở trường hợp khác. Phần giới hạn do repo này thêm vào |

## Bước 3: Viết introduction { #khung-introduction }

=== "Khung"

    > **Đoạn 1: bài toán**
    >
    > <b class="so">1</b> [Definition by input and output].
    >
    > <b class="so">2</b> ==For example,== [input] ==becomes== [output].
    >
    > <b class="so">3</b> [Why it matters, or what goes wrong without it].
    >
    > <b class="so">4</b> [Property of the task that the method will use later].

    > **Đoạn 2: nhóm thứ nhất**
    >
    > <b class="so">1</b> ==Most== [systems] [approach 1].
    >
    > <b class="so">2</b> They [strength] ==but depend on== [costly part].
    >
    > <b class="so">3</b> ==This dependence== [limits what].

    > **Đoạn 3: nhóm thứ hai và khoảng trống**
    >
    > <b class="so">1</b> ==A natural alternative is== [approach 2].
    >
    > <b class="so">2</b> ==However,== it is designed for [other setting], where [difference].
    >
    > <b class="so">3</b> [Our task] is different==:== it is [easy property] ==yet== [hard property].
    >
    > <b class="so">4</b> ==Consequently,== [approach 2] [specific failure].

    > **Đoạn 4: lời giải**
    >
    > <b class="so">1</b> ==We propose== [NAME], ==which== [one-sentence idea].
    >
    > <b class="so">2</b> ==To== [fix problem 1], ==we== [part 1].
    >
    > <b class="so">3</b> ==To== [fix problem 2], ==we== [part 2].
    >
    > <b class="so">4</b> ==Rather than== [old way], [NAME] [new way].
    >
    > <b class="so">5</b> ==On== [data], [result with number and baseline].

    > **Đóng góp**
    >
    > - **[Name of idea]:** [what it does], [why it helps].
    > - **[Name of method]:** [what it does], [why it helps].
    > - **[Evaluation]:** [data and settings], [main finding].

=== "Ví dụ"

    > **Đoạn 1: bài toán**
    >
    > <b class="so">1</b> Live note-taking turns the speech of an ongoing meeting into a list of decisions.
    >
    > <b class="so">2</b> ==For example,== ten minutes of debate about a launch date ==becomes== “Launch moves to 3 March.”
    >
    > <b class="so">3</b> Without such notes, people who join late reopen questions that were already settled.
    >
    > <b class="so">4</b> Most of what is said in a meeting never becomes a decision, and a decision, once confirmed, is rarely changed.

    > **Đoạn 2: nhóm thứ nhất**
    >
    > <b class="so">1</b> ==Most== live tools watch for trigger phrases such as “we agreed to”.
    >
    > <b class="so">2</b> They respond instantly ==but depend on== phrases that someone wrote by hand.
    >
    > <b class="so">3</b> ==This dependence== makes them miss any decision worded in a new way.

    > **Đoạn 3: nhóm thứ hai và khoảng trống**
    >
    > <b class="so">1</b> ==A natural alternative is== to run an offline summarizer every few minutes.
    >
    > <b class="so">2</b> ==However,== summarizers are designed for finished text, where every sentence is already available.
    >
    > <b class="so">3</b> A meeting is different==:== decisions arrive one at a time, ==yet== the sentence that confirms one may come long after the proposal.
    >
    > <b class="so">4</b> ==Consequently,== a summarizer called too early reports proposals as if they were decisions.

    > **Đoạn 4: lời giải**
    >
    > <b class="so">1</b> ==We propose== LiveMinutes, ==which== writes a note at the moment a proposal is confirmed.
    >
    > <b class="so">2</b> ==To== catch new wording, ==we== learn confirmation patterns from past meetings.
    >
    > <b class="so">3</b> ==To== avoid reporting mere proposals, ==we== hold each one until a second speaker agrees.
    >
    > <b class="so">4</b> ==Rather than== rewriting the whole summary, LiveMinutes adds one line per decision.
    >
    > <b class="so">5</b> ==On== 200 recorded meetings, it finds 84% of decisions, against 61% for trigger phrases.

    > **Đóng góp**
    >
    > - **Confirmation as the unit of output:** we write one note per confirmed decision, so earlier notes never need revision.
    > - **Listen–Confirm–Write policy:** we hold proposals until a second speaker agrees, which removes most false notes.
    > - **Evaluation on 200 meetings:** we compare with live and offline tools, and report where the method fails.

| Đoạn | Học từ |
|---|---|
| 1 | Streaming ITN, đoạn 1: định nghĩa, ví dụ, đặc điểm để dùng sau |
| 2 | Streaming ITN, I2.6 và I2.7: *depends on* rồi *This dependence* |
| 3 | Text Refinement, đoạn 3 |
| 4 | EDWARD-NMT, đoạn 3, và Text Refinement, I4.5 |
| Đóng góp | Text Refinement: tên, cách làm, tác dụng |

## Khung cho bài công bố model { #khung-model }

Dựa trên ViP-VL. Câu 2 và 3 lấy ý từ introduction (I4.1-I4.2 và I5.2), vì abstract của bài chưa nêu hai điều này.

> <b class="so">1</b> ==We present== [NAME], a [type of model] for [scope].
>
> <b class="so">2</b> Existing models are either [shortfall 1] or [shortfall 2].
>
> <b class="so">3</b> ==We find that== [insight], and design [NAME] around it.
>
> <b class="so">4</b> ==Trained on== [amount of data], it [result with number] on [tasks].
>
> <b class="so">5</b> ==We release== [weights, code, data] at [link].

## Bước 4: Kiểm tra lại { #kiem-tra }

- Mỗi hạn chế có một nguyên nhân cụ thể.
- Mỗi hạn chế có một lời giải, theo cùng thứ tự.
- Từ khóa ở phần vấn đề xuất hiện lại ở phần lời giải.
- Đặc điểm của bài toán được nêu trước khi nói tới thiết kế.
- Mỗi con số trong abstract có mốc so sánh.
- Mỗi khẳng định trỏ được tới một bảng hoặc hình.
- Chỉ đọc câu đầu và câu cuối của từng đoạn vẫn hiểu lập luận.
- Không có câu nào trên 40 từ mà không đánh số.
