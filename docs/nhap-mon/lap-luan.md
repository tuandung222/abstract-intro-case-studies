# Lập luận của một paper

Abstract và introduction được viết để trả lời một câu hỏi: *vì sao cần bài này?* Câu trả lời là một **lập luận**, tức là chuỗi các ý nối nhau, ý trước là lý do của ý sau. Trang này dựng một lập luận từ đầu tới cuối bằng một ví dụ đơn giản, rồi chỉ cho bạn cách nhận ra nó trong một abstract thật.

## Ví dụ dùng trong trang này { #vi-du }

Nhóm bạn họp làm đồ án trong một giờ. Mọi người bàn rất nhiều, chốt được vài việc, nhưng hôm sau mỗi người nhớ một kiểu. Bạn muốn làm một công cụ nghe cuộc họp và **ghi lại từng quyết định ngay khi nhóm vừa chốt**.

Gọi công cụ đó là *LiveMinutes*. Đây là **ví dụ giả định, tên và số liệu chỉ để minh họa**. Ví dụ này được dùng lại ở nhiều trang khác, nên bạn chỉ cần hiểu một lần.

## Sáu ý của lập luận { #sau-manh }

Mỗi ý trả lời một câu hỏi. Người đọc sẽ hỏi lần lượt theo đúng thứ tự này.

### Ý 1: Bài toán { #bai-toan }

> **Người đọc hỏi:** Bạn đang làm việc gì?

Cách dễ hiểu nhất để giới thiệu bài toán là nói **đưa gì vào** và **nhận lại gì**.

- Đầu vào: lời nói trong một cuộc họp đang diễn ra.
- Đầu ra: danh sách các quyết định.

> Live note-taking turns an ongoing meeting into a list of decisions.
>
> *(Ghi chú trực tiếp biến một cuộc họp đang diễn ra thành danh sách quyết định.)*

**Lỗi hay gặp:** mở đầu bằng một câu đúng với mọi bài, như *AI is developing rapidly*. Câu này không cho biết bạn làm gì.

### Ý 2: Các cách đã có { #cach-da-co }

> **Người đọc hỏi:** Chưa ai làm việc này sao?

Gần như lúc nào cũng có người làm rồi. Thay vì kể từng công cụ, hãy **gom chúng thành nhóm** theo cách hoạt động. Với ví dụ của mình, có hai nhóm:

- **Nhóm 1, bắt cụm từ.** Công cụ chờ những cụm định sẵn như "chốt nhé", "thống nhất là". Nghe thấy thì ghi lại.
- **Nhóm 2, tóm tắt sau khi họp.** Một model đọc toàn bộ bản ghi lời nói rồi viết tóm tắt.

Gom nhóm giúp ích ở hai chỗ. Người đọc chỉ phải nhớ hai cách làm thay vì mười tên công cụ. Và khi nói về điểm yếu, bạn nói được về cả nhóm một lần.

### Ý 3: Hạn chế và nguyên nhân { #han-che }

> **Người đọc hỏi:** Vậy cách cũ có gì chưa ổn?

Có ba thứ dễ lẫn với nhau. Nên tách chúng ra ngay từ lúc nghĩ:

| | Nghĩa | Với nhóm 1 | Với nhóm 2 |
|---|---|---|---|
| **Hạn chế** | cách cũ không làm được gì | bỏ sót quyết định | không ghi được trong lúc họp |
| **Nguyên nhân** | vì bộ phận nào | cụm từ do người viết sẵn, không đoán hết được mọi cách nói | model phải đọc hết bản ghi rồi mới viết |
| **Hậu quả** | dẫn tới chuyện gì | hôm sau cãi nhau xem đã chốt chưa | người vào trễ không biết đã chốt gì |

Người mới thường chỉ viết hạn chế: *existing tools perform poorly*. Câu có nguyên nhân mạnh hơn nhiều, vì nó cho biết cần sửa chỗ nào.

> Offline summarizers cannot run live **because** they read the whole transcript before writing.
>
> *(Model tóm tắt offline không chạy trực tiếp được **vì** phải đọc hết bản ghi rồi mới viết.)*

### Ý 4: Khoảng trống nghiên cứu { #khoang-trong }

> **Người đọc hỏi:** Vậy chính xác là còn thiếu cái gì?

**Khoảng trống nghiên cứu** (*research gap*) là điều chưa ai làm được mà bài của bạn sẽ làm. Đặt hai nhóm vào một bảng, bạn sẽ thấy nó:

| | Ghi được ngay lúc họp | Hiểu được cách nói mới |
|---|:-:|:-:|
| Nhóm 1: bắt cụm từ | có | **không** |
| Nhóm 2: tóm tắt sau họp | **không** | có |
| *Chưa ai có* | có | có |

Dòng cuối chính là khoảng trống. Mỗi nhóm có đúng thứ nhóm kia thiếu, và chưa có công cụ nào có cả hai. Cả bốn paper trong repo đều nêu khoảng trống theo kiểu này.

**Lỗi hay gặp:** viết khoảng trống là *few studies have explored this topic* (ít người nghiên cứu). Có thể ít người làm vì việc đó không cần thiết. Nói rõ *thiếu điều gì* thì chắc hơn.

### Ý 5: Ý tưởng và phương pháp { #y-tuong }

> **Người đọc hỏi:** Bạn làm cách nào để có cả hai?

Trước khi mô tả công cụ, hãy tìm một **đặc điểm của bài toán** mà các cách cũ chưa dùng tới. Với cuộc họp, đặc điểm đó là: *một việc đã chốt thì hiếm khi bị bàn lại*.

Từ đặc điểm này suy ra được cách làm:

> Đã chốt thì ít thay đổi → không cần chờ hết cuộc họp → có thể ghi ngay lúc vừa chốt.

Phương pháp nhờ vậy có lý do. Người đọc hiểu vì sao bạn làm như thế, thay vì chỉ thấy bạn ghép vài kỹ thuật lại với nhau.

> LiveMinutes uses the fact that a confirmed decision is rarely reopened: it writes a note as soon as the group agrees.
>
> *(LiveMinutes dựa vào việc quyết định đã chốt thì hiếm khi bị bàn lại: nó ghi ngay khi nhóm đồng ý.)*

### Ý 6: Bằng chứng { #bang-chung }

> **Người đọc hỏi:** Có thật là tốt hơn không?

Một con số đứng một mình thì chưa nói lên điều gì. Hãy đặt nó cạnh **hai** con số khác, một cho mỗi nhóm:

| | Tìm được bao nhiêu quyết định | Ghi được ngay |
|---|--:|:-:|
| Nhóm 1: bắt cụm từ | 61% | có |
| **LiveMinutes** | **84%** | có |
| Nhóm 2: tóm tắt sau họp | 88% | không |

Đọc bảng này, bạn thấy LiveMinutes hơn hẳn công cụ cùng loại (61%) và chỉ kém một chút so với cách được nghe hết cuộc họp (88%). Đổi 4 điểm lấy ghi chú ngay trong cuộc họp là hợp lý với công cụ này. Hãy nói thẳng con số 88% ra, đừng giấu đi.

Nhóm 2 ở đây là **mức tham chiếu trên** (*upper bound*): nó được làm trong điều kiện dễ hơn, nên bạn không kỳ vọng vượt qua, chỉ mong tới gần.

## Ghép sáu ý thành abstract { #ghep-abstract }

Mỗi ý viết thành một câu, đặt theo đúng thứ tự:

| Câu | Ý | Nội dung |
|--:|---|---|
| 1 | bài toán | Live note-taking turns an ongoing meeting into a list of decisions that people can act on. |
| 2 | nhóm 1, hạn chế | Existing live tools rely on hand-written trigger phrases, limiting them to decisions worded as expected. |
| 3 | nhóm 2, hạn chế | While offline summarizers learn new wordings from data, they cannot run live because they read the whole transcript before writing. |
| 4 | đề xuất | We propose LiveMinutes, a live note-taker that learns from data. |
| 5 | ý tưởng | LiveMinutes uses the fact that a confirmed decision is rarely reopened: it writes a note as soon as the group agrees and never revises it. |
| 6 | bằng chứng | On 200 recorded meetings, it finds 84% of decisions, against 61% for a trigger-based tool and 88% for an offline summarizer. |
| 7 | bằng chứng thêm và giới hạn | Notes appear 6 seconds after a decision on average, and quality drops most in meetings with more than ten speakers. |

??? note "Nghĩa tiếng Việt của bảy câu"
    1. Ghi chú trực tiếp biến một cuộc họp đang diễn ra thành danh sách quyết định để mọi người làm theo.
    2. Các công cụ trực tiếp hiện có dựa vào cụm từ viết tay, nên chỉ bắt được quyết định nói đúng như dự đoán.
    3. Model tóm tắt offline học được cách nói mới từ dữ liệu, nhưng không chạy trực tiếp được vì phải đọc hết bản ghi rồi mới viết.
    4. Bài này đề xuất LiveMinutes, công cụ ghi chú trực tiếp có khả năng học từ dữ liệu.
    5. LiveMinutes dựa vào việc quyết định đã chốt thì hiếm khi bị bàn lại: nó ghi ngay khi nhóm đồng ý và không sửa lại.
    6. Trên 200 cuộc họp, nó tìm được 84% quyết định, so với 61% của công cụ bắt cụm từ và 88% của model tóm tắt offline.
    7. Ghi chú xuất hiện trung bình 6 giây sau khi chốt. Chất lượng giảm nhiều nhất ở các cuộc họp trên mười người.

**Khoảng trống nằm ở đâu?** Không có câu nào viết *there is a gap*. Người đọc tự rút ra khoảng trống khi thấy câu 2 và câu 3 đứng cạnh nhau. Câu 4 ghép hai từ *live* và *learns from data* lại, tức là lấp đúng khoảng trống đó.

**Thử kiểm tra tính nối tiếp.** Che câu 3 đi rồi đọc lại. Câu 4 không còn rõ lý do nữa: *learns from data* thì có gì đặc biệt? Đó là dấu hiệu của một lập luận tốt: bỏ một câu ra thì câu sau mất lý do.

## Từ abstract sang introduction { #keo-dai }

Introduction dùng lại sáu ý, mỗi ý hoặc hai ý thành một đoạn:

| Đoạn | Ý | Thêm gì so với abstract |
|--:|---|---|
| 1 | bài toán | một ví dụ thật, lý do bài toán quan trọng, và đặc điểm sẽ dùng ở đoạn 4 |
| 2 | nhóm 1 | cách nó hoạt động, điểm mạnh, vì sao thiếu, kèm trích dẫn |
| 3 | nhóm 2 và khoảng trống | vì sao không dùng thẳng được cho bài toán này |
| 4 | ý tưởng, phương pháp, kết quả chính | từng phần của phương pháp giải quyết điều gì |
| cuối | danh sách đóng góp | hai tới bốn gạch đầu dòng |

Trang [Khung viết](../khung-viet.md) có bản introduction hoàn chỉnh của LiveMinutes theo cấu trúc này.

## Nhận ra từng ý khi đọc { #tin-hieu }

Paper tiếng Anh có những từ báo hiệu khá ổn định. Khi mới tập đọc, bạn chỉ cần tìm các từ này trước:

| Bạn thấy | Ý | Ví dụ trong bốn paper |
|---|---|---|
| *is vital for, is a fundamental challenge* | bài toán | Streaming ITN, câu 1 |
| *Existing methods, Prior work* | cách đã có | Streaming ITN, câu 2 |
| *However, While, limiting, suffer from* | hạn chế | câu 2 và 3 của Streaming ITN |
| *because, due to* | nguyên nhân | Streaming ITN, câu 3 |
| *This leaves a gap, remains unclear* | khoảng trống | ViP-VL, introduction |
| *In this paper, we propose; We present* | đề xuất | cả bốn bài |
| *To enable..., we; Based on this insight* | ý tưởng, phương pháp | Streaming ITN, câu 5 |
| *Experiments show, outperform, comparable to* | bằng chứng | Streaming ITN, câu 6 |

## Tự làm thử { #tu-lam }

Dưới đây là một abstract đã bị xáo thứ tự. Đề tài: app chụp lá lúa để nhận ra bệnh. **Đây cũng là ví dụ giả định.** Hãy xếp lại các câu theo đúng lập luận.

> **a.** On 1,000 field photos, it names the right disease in 87% of cases, against 58% for color rules and 91% for the server model.
>
> **b.** Existing phone apps rely on hand-set color rules, which fail in strong sunlight.
>
> **c.** Rice farmers need to turn a photo of a leaf into the name of a disease while still in the field.
>
> **d.** We propose LeafNote, an accurate model that runs entirely on the phone.
>
> **e.** While large image models are accurate, they run on a server because they are too heavy for a phone, and many fields have no signal.
>
> **f.** LeafNote uses the fact that disease spots cover a small part of a photo: it scans a small copy first and examines only suspicious areas in detail.

??? success "Đáp án"
    **c → b → e → d → f → a**

    - **c** nêu đầu vào (ảnh lá) và đầu ra (tên bệnh): bài toán.
    - **b** nêu nhóm 1: chạy trên điện thoại được nhưng kém chính xác. Nguyên nhân: màu do người đặt tay.
    - **e** nêu nhóm 2: chính xác nhưng không chạy trên điện thoại được. Nguyên nhân: quá nặng.
    - **d** ghép hai điểm mạnh: *accurate* và *runs entirely on the phone*.
    - **f** nêu đặc điểm (vết bệnh chỉ chiếm một phần nhỏ của ảnh) rồi suy ra cách làm.
    - **a** so với cả hai nhóm.

    Nếu bạn xếp **e** trước **b**, lập luận vẫn hiểu được. Đặt nhóm gần với mình hơn ở trước là lựa chọn thường gặp, không phải quy định.

## Tiếp theo

Bạn đã biết cần nói gì và theo thứ tự nào. Trang [Viết câu và đoạn dễ theo dõi](viet-cau.md) chỉ cách viết các ý đó thành câu tiếng Anh rõ ràng.
