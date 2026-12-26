# Viết câu và đoạn dễ theo dõi

Có lập luận tốt rồi vẫn có thể viết ra một đoạn khó đọc. Trang này gom mười kỹ thuật viết câu và đoạn, có thể thấy trong bốn paper của repo. Mỗi kỹ thuật có: ý chính, ví dụ sai và sửa, rồi chỗ để xem trong paper thật.

Các ví dụ sai và sửa dùng *LiveMinutes*, công cụ ghi quyết định trong cuộc họp đã giới thiệu ở [trang trước](lap-luan.md#vi-du). **Tên và số liệu chỉ để minh họa.**

Ký hiệu **A3** là câu 3 của abstract, **I2.5** là câu 5 trong đoạn 2 của introduction.

## Viết một câu

### 1. Mỗi câu một nhiệm vụ { #mot-nhiem-vu }

Người đọc dừng lại để hiểu ở dấu chấm. Nếu một câu vừa giới thiệu phương pháp, vừa giải thích, vừa báo kết quả, họ phải giữ tất cả trong đầu tới cuối câu.

> **Khó đọc:** LiveMinutes, which uses a detector trained on past meetings to catch the decisions that trigger-based tools miss because they are worded in new ways, finds 84% of decisions while running live.
>
> **Dễ đọc hơn:** Trigger-based tools miss decisions worded in new ways. LiveMinutes catches them with a detector trained on past meetings. It finds 84% of decisions while running live.

Bản đầu nhét ba nhiệm vụ vào một câu: hạn chế của cách cũ, cách làm mới, kết quả. Bản sau tách ra, mỗi câu một việc, theo đúng thứ tự người đọc cần.

**Cách kiểm tra:** viết ra lề một từ cho nhiệm vụ của câu (*bài toán, hạn chế, đề xuất, kết quả*). Câu nào cần hai từ thì thử tách.

**Xem trong paper:** [abstract của Streaming ITN](../papers/streaming-itn.md#abstract) có sáu câu, mỗi câu 18-22 từ, mỗi câu một nhiệm vụ. Ngược lại, [A2 của ViP-VL](../papers/vip-vl.md#a2) dồn cả phương pháp vào một câu 46 từ.

### 2. Đặt điều quan trọng vào mệnh đề chính { #menh-de-chinh }

Câu có hai vế thường gồm một mệnh đề phụ (bắt đầu bằng *while, although, because*) và một mệnh đề chính. Người đọc coi mệnh đề chính là điều bạn muốn nói. Vì vậy, đảo hai vế sẽ đổi ý của câu:

> **Nghe như chê:** While trigger-based tools respond instantly, **they miss decisions worded in new ways**.
>
> **Nghe như khen:** While trigger-based tools miss decisions worded in new ways, **they respond instantly**.

Hai câu dùng cùng thông tin. Câu đầu làm người đọc chờ một công cụ không bỏ sót. Câu sau làm người đọc nghĩ công cụ này vẫn đáng dùng.

Khi nêu hạn chế của cách cũ, hãy để **ưu điểm ở vế phụ, hạn chế ở vế chính**.

**Xem trong paper:** [A3 của Streaming ITN](../papers/streaming-itn.md#a3).

### 3. Nói rõ nguyên nhân bằng đúng từ nối { #nguyen-nhan }

Tiếng Anh có nhiều cách nối nguyên nhân với kết quả. Chúng khác nhau về ngữ pháp:

| Cách nối | Theo sau là | Ví dụ |
|---|---|---|
| *because* | một mệnh đề (có chủ ngữ và động từ) | ... because **they read** the whole transcript |
| *due to* | một cụm danh từ | ... due to **the long transcript** |
| *, V-ing* | kết quả của cả ý phía trước | Rules are written by hand, **limiting** coverage |
| *resulting in* | một cụm danh từ, là hậu quả | ..., resulting in **missed decisions** |

> **Thiếu nguyên nhân:** Offline summarizers cannot run live.
>
> **Đủ:** Offline summarizers cannot run live because they read the whole transcript before writing.

Lỗi hay gặp là viết *due to they read...*. Sau *due to* phải là danh từ.

Cấu trúc *, V-ing* rất gọn nhưng dễ dùng sai. Chỉ dùng khi phần sau đúng là kết quả của phần trước, và khi người đọc tự hiểu được vì sao. Trong ví dụ ở bảng, chữ *by hand* đã giải thích vì sao độ bao phủ bị giới hạn.

**Xem trong paper:** [A2](../papers/streaming-itn.md#a2) dùng *limiting*, [A3](../papers/streaming-itn.md#a3) dùng *due to*, [A4 của Text Refinement](../papers/text-refinement.md#a4) dùng *resulting in*.

### 4. Nêu mục đích trước tên kỹ thuật { #muc-dich }

Tên kỹ thuật lạ không có nghĩa gì với người chưa biết nó. Nếu họ biết trước nó dùng để làm gì, họ có chỗ để gắn cái tên vào.

(*Head* là một bộ phận nhỏ trong model. Bạn không cần hiểu nó, chỉ cần thấy đây là một cái tên lạ.)

> **Khó đọc:** We use a two-threshold confirmation head to avoid writing notes too early.
>
> **Dễ đọc hơn:** To avoid writing notes too early, we use a two-threshold confirmation head.

**Lưu ý ngữ pháp:** sau cụm *To...*, chủ ngữ nên là bên thực hiện mục đích đó: *we*, hoặc tên phương pháp. *To avoid early notes, **we** use...* rõ hơn *To avoid early notes, **a head** is used...* Câu bị động như câu sau vẫn gặp trong paper, nhưng người đọc phải tự đoán ai làm việc đó.

**Xem trong paper:** [đoạn 3 của EDWARD-NMT](../papers/edward-nmt.md#i3), cả bốn câu đều nêu mục đích trước.

### 5. Các phần trong một danh sách phải cùng dạng { #song-song }

Khi liệt kê, mọi phần nên có cùng cấu trúc ngữ pháp. Người đọc hiểu cấu trúc ở phần đầu, các phần sau chỉ cần đọc nội dung.

> **Lệch:** LiveMinutes detects proposals, waiting for confirmation, and notes are written.
>
> **Cùng dạng:** LiveMinutes detects proposals, waits for confirmation, and writes notes.

Bản đầu trộn ba dạng: động từ chia, V-ing, và câu bị động. Bản sau dùng ba động từ chia giống nhau.

Khi mỗi phần dài, đánh số (i), (ii), (iii) để người đọc biết phần mới bắt đầu ở đâu.

**Xem trong paper:** [A5 của Text Refinement](../papers/text-refinement.md#a5) dài 54 từ mà vẫn theo được nhờ có đánh số.

### 6. Chọn từ đúng với mức độ chắc chắn { #muc-do }

Một khẳng định mạnh hơn bằng chứng là chỗ reviewer dễ phản đối nhất. Chọn động từ theo những gì bạn thật sự có:

| Bạn có | Dùng | Không nên dùng |
|---|---|---|
| kết quả trực tiếp, nhiều bộ dữ liệu | *show, demonstrate* | *prove* |
| thí nghiệm hẹp, một hai trường hợp | *suggest, indicate* | *ensure, guarantee* |
| gần bằng nhau | *comparable to, approach* | *outperform* |
| hơn rõ, có số | *outperform ... by 23 points* | *significantly better* (nếu không kiểm định thống kê) |

*Prove* chỉ dành cho chứng minh toán học. *Significantly* trong bài khoa học thường được hiểu là đã kiểm định thống kê.

**Xem trong paper:** [A6 của Streaming ITN](../papers/streaming-itn.md#a6) dùng *comparable to* với nhóm mạnh hơn và *outperforming* với nhóm yếu hơn.

## Nối các câu

### 7. Bắt đầu câu bằng điều người đọc vừa biết { #cu-moi }

Đây là kỹ thuật giúp đoạn văn liền mạch nhất. Mỗi câu nên bắt đầu bằng thông tin **đã có** ở câu trước, rồi mới đưa thông tin **mới** vào cuối câu.

> **Rời rạc:** Live tools watch for trigger phrases. Someone must write these phrases by hand. New wordings are missed by the tools.
>
> **Liền mạch:** Live tools watch for *trigger phrases*. *These phrases* are written by hand. *Hand-written lists* cannot cover every wording, so decisions are missed.

Trong bản sau, đầu mỗi câu nhắc lại cuối câu trước: *trigger phrases* → *These phrases ... by hand* → *Hand-written lists*. Mỗi câu đều mở bằng một điều vừa đọc.

**Xem trong paper:** [A2 và A3 của Streaming ITN](../papers/streaming-itn.md#a3). A2 kết bằng *scalability*, A3 mở đầu bằng chính từ đó.

**Cách kiểm tra:** gạch chân nửa đầu của từng câu. Nếu nửa đầu toàn thông tin chưa từng nhắc tới, đoạn văn đang bị nhảy ý.

### 8. Dùng *This* + danh từ { #this-danh-tu }

Chữ *This* đứng một mình có thể chỉ về bất cứ thứ gì trong câu trước. Thêm một danh từ là hết mơ hồ.

> **Mơ hồ:** Live tools depend on hand-written phrases and simple matching. **This** limits their coverage.
>
> **Rõ:** Live tools depend on hand-written phrases and simple matching. **This dependence** limits their coverage.

Ở bản đầu, *This* là cụm từ viết tay, là cách so khớp, hay là cả hai? Bản sau gói cả ý *depend on...* thành danh từ *dependence* rồi dùng làm chủ ngữ.

Các danh từ hay dùng: *This dependence, This mismatch, This gap, This assumption, This trade-off, This design*.

**Xem trong paper:** [I2.6 và I2.7 của Streaming ITN](../papers/streaming-itn.md#i2) làm đúng như vậy.

## Viết một đoạn

### 9. Câu đầu đoạn nói đoạn này về điều gì { #cau-chu-de }

Câu đầu gọi là **câu chủ đề** (*topic sentence*). Nó nêu nhận định, các câu sau chứng minh. Người đọc lướt chỉ đọc các câu này, nên chúng phải tự đủ nghĩa.

> **Yếu:** There are many note-taking tools.
>
> **Tốt:** Existing note-taking tools are either fast or complete, but not both.

Câu yếu không cho biết đoạn văn sẽ đi tới đâu. Câu tốt cho biết đoạn văn sẽ nói về hai nhóm công cụ. Các câu sau chỉ việc chứng minh.

**Xem trong paper:** [I2.1 của Text Refinement](../papers/text-refinement.md#i2) chỉ có 10 từ, nêu hai nhận xét, và cả đoạn sau đó chứng minh hai nhận xét này.

### 10. Cuối đoạn trước mở đường cho đoạn sau { #noi-doan }

Câu cuối của một đoạn nên để lại một vấn đề chưa giải quyết. Câu đầu đoạn sau nói tiếp vấn đề đó.

> *(cuối đoạn 2)* ... This dependence makes them miss any decision worded in a new way.
>
> *(đầu đoạn 3)* A natural alternative is a model that learns wordings from data.

Người đọc vừa thấy hạn chế *không bắt được cách nói mới* thì gặp ngay một hướng *học cách nói từ dữ liệu*. Họ không phải tự hỏi vì sao lại chuyển sang chuyện khác.

**Cách kiểm tra:** chép riêng câu đầu và câu cuối của mọi đoạn ra giấy. Đọc liền các câu đó mà vẫn hiểu lập luận là đạt.

**Xem trong paper:** bảng [Cách nối các đoạn](../so-sanh-introduction.md#noi-doan) có ví dụ từ cả bốn bài.

## Chọn thì của động từ { #thi }

Người mới viết có thể theo bảng này:

| Nói về | Thì | Ví dụ |
|---|---|---|
| bài toán, sự thật chung | hiện tại đơn | ITN **converts** ... |
| việc bài này làm | hiện tại đơn | We **propose** ... |
| kết quả thí nghiệm trong abstract | hiện tại đơn | Experiments **show** ... |
| việc một công trình trước đã làm | quá khứ đơn | [Tên công trình] **introduced** ... |
| cách một phương pháp có sẵn hoạt động | hiện tại đơn | The wait-k policy **waits** for ... |
| xu hướng gần đây | hiện tại hoàn thành | Recent work **has focused** on ... |

## Danh sách kiểm tra nhanh { #kiem-tra }

- Mỗi câu làm một nhiệm vụ.
- Hạn chế nằm ở mệnh đề chính, ưu điểm nằm ở mệnh đề phụ.
- Mỗi hạn chế có *because* hoặc *due to*.
- Sau *To...,* là bên thực hiện mục đích đó: *we* hoặc tên phương pháp.
- Chữ *This* ở đầu câu có danh từ theo sau, hoặc chỉ rõ cả câu trước, như *This leaves a gap*.
- Nửa đầu mỗi câu nhắc lại điều đã biết.
- Mỗi đoạn có câu chủ đề.

## Tiếp theo

Bây giờ bạn có thể đọc paper đầu tiên: [Streaming ITN](../papers/streaming-itn.md). Trang đó đi qua từng câu và chỉ ra các kỹ thuật ở trên trong một bài thật.
