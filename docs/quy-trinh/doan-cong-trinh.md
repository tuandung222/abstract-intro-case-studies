# Bước 8: Viết đoạn công trình trước

Đoạn này hay bị viết thành một danh sách: *A làm thế này, B làm thế kia, C làm thế nọ*. Danh sách không sai, nhưng người đọc phải tự tìm xem nó dẫn tới đâu. Việc của bạn là kể các công trình đó **theo lập luận của mình**: mỗi công trình được nhắc tới vì nó chứng minh một điều.

Nguyên liệu lấy từ [bảng gom nhóm ở bước 2](cong-trinh-truoc.md#gom-nhom).

## Ba mức viết { #ba-muc }

Cùng ba công trình, viết theo ba mức. Các trích dẫn đều có thật.

**Mức 1: liệt kê**

> Galke et al. (2017) compared titles and full texts for document annotation. Mai et al. (2018) used deep learning for title-based subject indexing. Cohan et al. (2020) proposed SPECTER, a method for scientific document representation.

Ba câu, ba chủ ngữ là ba nhóm tác giả. Đảo thứ tự ba câu cũng chẳng ảnh hưởng gì. Đọc xong, bạn nhớ được ai làm gì, nhưng không biết *thì sao*.

**Mức 2: gom nhóm**

> Some methods read only the title (Galke et al., 2017; Mai et al., 2018). Others read the title together with the abstract (Cohan et al., 2020).

Chủ ngữ đã đổi thành **cách làm**, tên tác giả lùi vào trong ngoặc. Người đọc thấy có hai hướng. Nhưng vẫn chưa biết hai hướng đó được gì, mất gì.

**Mức 3: gom nhóm và nêu nhận định**

> One line of work reads only the title, which is short and easy to collect. With enough training data, titles can come close to the full text or even beat it (Galke et al., 2017; Mai et al., 2018). Another line reads the title together with the abstract, which gives the model more evidence (Cohan et al., 2020). Both make the choice once and apply it to every paper.

*Đạt.* Mỗi hướng có lý do tồn tại: *short and easy to collect*, *more evidence*. Câu cuối nói điều **cả hai cùng làm**, và đó là điều bài này sẽ thay đổi. Câu này không có trong paper nào ở trên. Nó là nhận định của bạn sau khi đọc chúng, và là lý do đoạn văn tồn tại.

!!! tip "Tự kiểm tra mức của mình"
    Gạch chân chủ ngữ của từng câu. Toàn tên người: mức 1. Toàn tên cách làm: mức 2. Có một câu mà chủ ngữ là *both, all of these, these methods* và nêu một nhận xét: mức 3.

## Viết từng câu của đoạn 2 { #doan-2 }

Đoạn 2 của TitleFirst trả lời câu hỏi mà đoạn 1 để lại: *đọc bao nhiêu chữ?*

| Câu | Nhiệm vụ | Câu tiếng Anh |
|--:|---|---|
| 1 | nêu câu hỏi | How much text should a classifier read to make this decision? |
| 2 | báo trước có hai câu trả lời | Previous work gives two answers. |
| 3 | hướng thứ nhất và lý do | One line of work reads only the title, which is short and easy to collect. |
| 4 | nó tốt tới đâu, có nguồn | With enough training data, titles can come close to the full text or even beat it (Galke et al., 2017; Mai et al., 2018). |
| 5 | hướng thứ hai và lý do | Another line reads the title together with the abstract, which gives the model more evidence (Cohan et al., 2020). |
| 6 | điều cả hai cùng làm | Both make the choice once and apply it to every paper. |
| 7 | vì sao điều đó có vấn đề | This choice is convenient, but no single choice suits every paper. |
| 8 | ví dụ chứng minh | A title such as the one above needs no abstract, whereas “BorrowSanitizer”, the name of a software engineering tool, says little about its field to a reader who does not know the tool. |

Ba điều cần để ý:

**Câu 4 khen thật.** Đọc bảng ở bước 2, bạn thấy có công trình cho kết quả bằng tên **vượt** cả toàn văn. Điều này bất lợi cho TitleFirst: nếu tên là đủ thì cần gì abstract? Nhưng phải viết ra, vì người đọc biết bài đó sẽ hỏi. Câu 8 trả lời: có những tên đủ, có những tên không.

**Câu 6 và 7 tách nhau.** Câu 6 là sự thật, ai cũng kiểm tra được. Câu 7 là đánh giá của bạn. Để riêng ra, người đọc đồng ý với câu 6 trước rồi mới xét tới câu 7.

Bản nháp trước của câu 7 là *This choice is convenient but wasteful*. Câu đó gọn hơn nhưng sai một nửa: đọc hết thì phí, còn chỉ đọc tên thì **thiếu** chứ không phí. Khi viết một nhận xét chung cho hai nhóm, hãy thử lại nó với từng nhóm.

**Câu 8 dùng lại ví dụ của đoạn 1.** *The one above* chỉ về *A Security Monitoring...* Nhờ vậy chỉ cần thêm một ví dụ mới là đủ thành một cặp.

## Từ ba câu thành một đoạn đầy { #mo-rong }

Người mới thường viết được ba câu rồi hết ý: *nhóm này làm thế này, nhưng có hạn chế này.* Khi đó hãy hỏi thêm bốn câu dưới đây. Mỗi câu trả lời là một câu văn mới.

| Hỏi | Thêm vào | Ví dụ với LiveMinutes (giả định) |
|---|---|---|
| **Hoạt động thế nào?** | một câu tả cách làm | They compare each sentence with a list of phrases such as “we agreed to”. |
| **Vì sao người ta chọn cách đó?** | một câu khen có lý do | This keeps the delay below a second. |
| **Có bằng chứng không?** | trích dẫn, con số | On our recordings, they find 61% of the decisions. |
| **Hỏng cụ thể ra sao?** | một ví dụ | A sentence like “fine, let's go with the blue one” matches no phrase, so the decision is lost. |

Ghép lại thành một đoạn đầy đủ, mỗi câu một việc:

> Most live tools watch for trigger phrases. They compare each sentence with a list of phrases such as “we agreed to”, which keeps the delay below a second. The list, however, is written by hand and cannot cover every way of agreeing. A sentence like “fine, let's go with the blue one” matches no phrase, so the decision is lost. On our recordings, such tools find only 61% of the decisions.

So với [bản ba câu ở Khung viết](../khung-viet.md#doan-2), đoạn này không thêm ý mới nào. Nó giúp người đọc **hình dung được** ý đó.

## Nói về công trình gần nhất { #doan-3 }

Đoạn 3 của TitleFirst trả lời câu hỏi khó nhất: *cái này có khác gì cascade đâu?* (*Cascade*: xếp model nhỏ trước, model lớn sau, chỉ gọi model lớn khi model nhỏ chưa chắc.) Công thức cho mỗi nhóm gần mình: **họ làm gì, giống ở đâu, khác ở đâu.**

> Spending a different effort on each input is not a new idea. Early-exit networks and cascades handle easy inputs with little computation and use more layers or a larger model only for the rest (Teerapittayanon et al., 2016; Wang et al., 2022; Chen et al., 2023). These methods save computation, but every input is still read in full. Other models learn to skip words (Yu et al., 2017) or to stop reading once they have enough evidence (Liu et al., 2018), but they need a network trained specially for this purpose. In systematic reviews, people sometimes screen titles before abstracts, with mixed results: one study concluded that this may be more efficient (Mateen et al., 2013), while a randomized trial found it slower (Devane et al., 2014). It remains unclear when a title is enough, and how much accuracy is lost by trusting it.

| Phần | Giống | Khác |
|---|---|---|
| cascade | dễ thì làm ít, khó thì làm nhiều | bớt tính toán, không bớt chữ |
| đọc một phần chữ | bớt chữ, dừng khi đủ căn cứ | cần model huấn luyện riêng |
| người đọc tên trước | cùng quy trình | do người làm, kết quả trái ngược |

Câu đầu tiên thừa nhận thẳng: *is not a new idea*. Nhiều người sợ viết câu này. Nhưng nếu bạn không nói, người đọc sẽ tự nghĩ ra, và nghĩ thêm rằng bạn không biết. Nói trước, rồi chỉ ra điểm khác, thì bạn là người dẫn dắt cuộc so sánh.

Câu cuối là khoảng trống [kiểu 3](khoang-trong.md#chua-biet). Nó hỏi hai điều, và đoạn 4 sẽ trả lời đúng hai điều đó: *khi nào đủ* và *mất bao nhiêu*.

## Viết về người khác cho công bằng { #cong-bang }

| Nên tránh | Nên viết | Vì sao |
|---|---|---|
| *X et al. failed to consider ...* | *X et al. focus on ...; we consider ...* | họ không thất bại, họ làm việc khác |
| *These methods are inefficient.* | *These methods read every input in full.* | nêu sự thật, để người đọc tự đánh giá |
| *Unlike poor heuristics, our method ...* | *Hand-set thresholds work when lighting is constant, but ...* | nói rõ khi nào cách cũ vẫn tốt |

Trước khi gửi, thử đọc đoạn này như thể bạn là tác giả của một trong các bài được nhắc. Bạn có thấy bài của mình được tả đúng không?

## Quy tắc trích dẫn cần nhớ { #trich-dan }

- **Mọi nhận định về bài khác đều cần nguồn.** Trừ khi đó là điều ai trong ngành cũng biết.
- **Đặt trích dẫn ngay sau điều nó chứng minh,** không dồn hết về cuối câu dài.
- **Tên làm chủ ngữ** khi bạn nói về đúng một bài: *Galke et al. (2017) show that ...* **Tên trong ngoặc** khi bạn nói về cách làm: *titles alone can work well (Galke et al., 2017).*
- **Chỉ trích những gì bạn đã đọc.** Nếu biết bài A qua lời kể của bài B, hãy mở bài A ra.
- **Đúng năm và nơi đăng.** Một bài có trên arXiv trước rồi mới đăng ở hội nghị thì nên ghi bản hội nghị.

## Luyện nhanh { #luyen }

Đưa đoạn sau từ mức 1 lên mức 3. Đây là các công trình trong [bài tập GradeOnce](../bai-tap.md#gradeonce), tên tác giả thay bằng chữ cái, nội dung là giả định.

> A et al. (2021) built an autograder with test cases. B et al. (2022) added more test cases for edge cases. C et al. (2024) used a language model to write feedback for each submission. D et al. (2025) used a larger language model.

??? tip "Gợi ý"
    A và B giống nhau ở đâu? C và D giống nhau ở đâu? Rồi hỏi: **cả bốn** cùng coi mỗi bài nộp là gì?

??? success "Lời giải"
    > Autograders check each submission against test cases (A et al., 2021), and later systems add cases for unusual inputs (B et al., 2022). They answer at once but only report which test failed. Language models can explain why (C et al., 2024; D et al., 2025), at the price of one query per submission. Both approaches treat every submission as a separate problem, although most submissions to the same assignment repeat a few common mistakes.

    Câu cuối là nhận định: cả bốn công trình đều xử lý **từng bài nộp riêng lẻ**. Từ đó suy ra hướng giải: gom các bài sai giống nhau.

## Tới lượt bạn { #toi-luot }

1. Viết đoạn 2 ở mức 1, thật nhanh, chỉ để có đủ nguyên liệu.
2. Đổi chủ ngữ từ tên người sang tên cách làm.
3. Viết câu nhận định: *điều tất cả các cách này cùng làm là gì?*
4. Dùng bốn câu hỏi ở mục *Từ ba câu thành một đoạn đầy* để thêm chi tiết.
5. Viết đoạn 3 về công trình gần nhất, mỗi nhóm đủ ba phần: làm gì, giống, khác.

**Đạt khi:** che hết các trích dẫn trong ngoặc, đoạn văn vẫn là một lập luận đọc được.

Tiếp theo: [bước 9, viết đoạn ý tưởng](doan-y-tuong.md).
