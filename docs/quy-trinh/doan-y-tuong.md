# Bước 9: Viết đoạn ý tưởng

Tới đây người đọc đã biết còn thiếu điều gì. Đoạn này cho họ biết bạn nghĩ ra điều gì. Phần khó là chọn mức chi tiết: kể quá ít thì như lời quảng cáo, kể quá nhiều thì thành phần Method.

## Bốn tầng của một phương pháp { #bon-tang }

Mọi phương pháp đều có thể kể ở bốn tầng. Introduction chỉ cần ba tầng trên:

| Tầng | Câu hỏi | TitleFirst | Vào introduction? |
|---|---|---|:-:|
| **Quan sát** | điều gì đúng về bài toán? | abstract chỉ giúp nhiều khi model đọc tên chưa chắc | có |
| **Ý tưởng** | vì vậy nên làm gì? | chỉ đọc abstract ở những chỗ đó | có |
| **Cách làm** | các bước ra sao? | đoán bằng tên, so với ngưỡng, đọc thêm nếu cần | có, ngắn |
| **Chi tiết** | chạy lại thì cần biết gì? | Naive Bayes, từ đơn và cặp từ, cách xử lý từ chưa gặp bao giờ | không |

Người mới thường viết đoạn này bằng tầng thứ tư, vì đó là phần mình bỏ nhiều công nhất. Người đọc introduction thì cần tầng thứ nhất và thứ hai.

**Thứ tự nên là từ trên xuống.** Quan sát trước, vì nó là lý do. Có lý do rồi thì ý tưởng nghe tự nhiên. Đảo lại, đưa phương pháp trước rồi mới giải thích, người đọc phải tạm chấp nhận một thứ chưa hiểu vì sao.

## Quan sát đến từ đâu { #quan-sat }

Nhiều người nói: *mình không có quan sát nào, chỉ thử thì thấy tốt.* Thường là có, nhưng chưa được viết ra. Bốn cách để tìm:

1. **Hỏi ngược từ thiết kế.** *Mình đọc tên trước. Điều gì phải đúng thì việc này mới có ích?* Phải có nhiều paper mà tên đã đủ rõ.
2. **Chia nhỏ kết quả.** Chia dữ liệu thành hai nhóm và xem mức tăng ở từng nhóm. Bảng 2 của TitleFirst ra đời từ việc này.
3. **Nhìn trường hợp hỏng.** Vì sao cách cũ sai ở đúng những chỗ đó?
4. **Tưởng tượng điều ngược lại.** *Nếu tên bài lúc nào cũng mơ hồ thì sao?* Nếu khi đó phương pháp vô dụng, bạn đã tìm ra điều kiện để nó có ích.

Tìm ra rồi thì **đo**. Người đọc tin một quan sát có số hơn hẳn một quan sát chỉ nghe hợp lý.

??? question "Vẫn chưa giải thích được vì sao phương pháp có tác dụng?"
    Viết nó thành một phỏng đoán và nói rõ đó là phỏng đoán:

    > We hypothesize that the gain comes from ..., and test this by ...

    Rồi kiểm tra bằng một thí nghiệm nhỏ, ví dụ bỏ phần đó đi hoặc thay bằng ngẫu nhiên. Đừng viết phỏng đoán như thể đã chứng minh. Người đọc chấp nhận *chưa rõ vì sao*, nhưng khó chấp nhận một lời giải thích không có gì chống đỡ.

## Ba bản nháp { #ba-nhap }

**Bản 1**

> In this paper, we propose TitleFirst, a novel framework consisting of three modules: a title classification module, a confidence estimation module, and an abstract classification module. We use Multinomial Naive Bayes with unigrams and bigrams and additive smoothing. The threshold is tuned on the development set.

*Vướng ở đâu:* bắt đầu ngay ở tầng ba rồi rơi xuống tầng bốn. Đọc xong biết có ba *module*, nhưng không biết vì sao cần chúng, cũng không biết chúng phối hợp ra sao. Ba chữ *module* chỉ làm một quy trình đơn giản nghe phức tạp hơn.

**Bản 2**

> We observe that many titles already reveal the field of a paper. We therefore propose TitleFirst. It classifies each paper from its title. If the confidence is above a threshold, it stops. Otherwise, it reads the abstract and classifies the paper again.

*Tốt hơn nhiều:* có quan sát, có ý tưởng, có các bước dễ theo. *Còn vướng hai chỗ.* Quan sát chưa có số nên nghe như ai cũng biết. Và chưa trả lời câu hỏi thứ hai mà đoạn trước để lại: *tin vào tên thì mất bao nhiêu?*

**Bản 3**

> We find that a simple signal answers this question: the confidence of the title classifier. When it is confident, which happens for about half of the papers, adding the abstract raises accuracy by only 1.4 points. When it is unsure, the abstract adds 22.5 points. Reading an abstract is therefore worthwhile for one half of the papers and nearly redundant for the other. TitleFirst uses this difference directly. It classifies each paper from its title. If the confidence reaches a threshold, it stops; otherwise, it reads the abstract and classifies the paper again. The threshold is chosen on held-out papers as the lowest one that stays within one point of reading every abstract. TitleFirst needs no new architecture, only two ordinary classifiers, the first of which reports its confidence.

*Đạt.* Đối chiếu với bốn tầng:

| Câu | Tầng | Việc |
|--:|---|---|
| 1 | quan sát | trả lời thẳng câu hỏi cuối đoạn 3 |
| 2, 3 | quan sát | bằng chứng, hai con số đặt cạnh nhau |
| 4 | quan sát → ý tưởng | *therefore*: rút ra điều nên làm |
| 5 | ý tưởng | gọi tên phương pháp, nối vào *this difference* |
| 6, 7 | cách làm | ba bước, mỗi bước một động từ: *classifies, stops, reads* |
| 8 | cách làm | ngưỡng lấy ở đâu, vì ai cũng sẽ hỏi |
| 9 | so với đoạn 3 | trả lời *các cách đọc một phần chữ cần model riêng* |

Tên TitleFirst chỉ xuất hiện ở câu 5, khi người đọc đã hiểu vì sao cần nó.

## Cho một ví dụ chạy qua { #vi-du-chay }

Nếu phương pháp của bạn có từ ba bước trở lên, hãy đưa một đầu vào thật đi qua từng bước. Làm việc này trong hình đầu tiên, hoặc trong một hai câu:

> Given the title “BorrowSanitizer”, the title classifier is only 17% confident, so TitleFirst reads the abstract and assigns the paper to software engineering.

Người đọc hiểu cơ chế qua một trường hợp nhanh hơn qua một câu mô tả tổng quát. Ví dụ cũng buộc bạn kiểm tra xem mình có tả đúng phương pháp không.

## Khi phương pháp ghép từ những thứ có sẵn { #ghep-co-san }

Phần lớn đề tài đầu tay là như vậy, và TitleFirst cũng thế: Naive Bayes có sẵn, dừng theo độ chắc chắn cũng có sẵn. Có hai cách viết không nên dùng:

- **Phóng đại:** đặt tên mới cho kỹ thuật cũ để trông mới. Người trong ngành nhận ra ngay.
- **Tự hạ thấp:** *we simply combine existing techniques*. Nếu bạn nói bài không có gì, người đọc sẽ tin.

Cách nên dùng: nói rõ **mượn gì**, **thay đổi gì**, và **vì sao thay đổi đó quan trọng**.

| Phần | Câu |
|---|---|
| mượn | We borrow the idea of early exit from work on efficient networks. |
| thay đổi | Instead of deciding how much computation to spend, we decide how much text to read. |
| vì sao quan trọng | This matters when the cost lies in the text itself, as when people read it or a service charges by the word. |

Cái mới không nhất thiết là một kỹ thuật mới. Nó có thể là đem một ý tưởng đúng tới đúng chỗ, và cho thấy bằng số đo rằng nó hợp ở đó.

## Khi phương pháp có nhiều phần { #nhieu-phan }

Mỗi phần phải ứng với một vấn đề đã nêu ở các đoạn trước. Viết theo khuôn *để giải quyết X, làm Y*, đúng thứ tự các vấn đề đã xuất hiện. Đoạn 3 của [EDWARD-NMT](../papers/edward-nmt.md#i3) làm rất đều.

Kẻ bảng trước khi viết:

| Vấn đề đã nêu | Phần giải quyết | Con số chứng minh |
|---|---|---|
| ... | ... | ... |

- Hàng thiếu cột giữa: bạn nêu một vấn đề rồi bỏ đó. Xóa nó khỏi đoạn trước, hoặc nói rõ là không giải quyết.
- Hàng thiếu cột đầu: có một phần không ai biết để làm gì. Thêm lý do, hoặc để nó cho phần Method.
- Quá bốn hàng: gom lại. Người đọc khó nhớ quá ba bốn thứ trong một đoạn.
- Hai phần cùng chữa **một** nguyên nhân: tách nguyên nhân đó thành hai hậu quả, mỗi hậu quả ứng với một phần. Ví dụ, xe máy che nhau gây ra hai chuyện: khung của các xe chồng lên nhau nên bị bỏ bớt, và khi quá đông thì không còn tách được từng xe. Xem [đoạn 3 và 4 của đề tài thứ hai](de-tai-hai.md#introduction).

## Luyện nhanh { #luyen }

Đoạn sau thuộc đề tài [LeafNote](../bai-tap.md#leafnote) (giả định). Xác định mỗi câu ở tầng nào, rồi sắp lại.

> **a.** We use a small network with four convolution layers and an input size of 224 pixels. **b.** LeafNote scans a small copy of the photo and then zooms in on suspicious areas. **c.** In most photos, the disease spots cover less than a tenth of the leaf. **d.** Most of the photo therefore does not need to be examined in detail.

??? success "Lời giải"
    **a** là chi tiết, **b** là cách làm, **c** là quan sát, **d** là ý tưởng.

    Thứ tự: **c → d → b**, còn **a** chuyển sang phần Method.

    > In most photos, the disease spots cover less than a tenth of the leaf. Most of the photo therefore does not need to be examined in detail. LeafNote scans a small copy of the photo and then zooms in on suspicious areas.

## Tới lượt bạn { #toi-luot }

1. Viết bốn tầng của phương pháp, mỗi tầng một câu tiếng Việt.
2. Dùng một trong bốn cách để tìm quan sát. Đo nó bằng một con số.
3. Viết đoạn văn theo thứ tự quan sát → ý tưởng → cách làm. Để tên phương pháp xuất hiện sau quan sát.
4. Nếu dùng kỹ thuật có sẵn, viết ba câu: mượn gì, thay đổi gì, vì sao quan trọng.
5. Cho một đầu vào thật chạy qua từng bước.

**Đạt khi:** người đọc giải thích lại được **vì sao** phương pháp có tác dụng, không chỉ kể lại các bước.

Tiếp theo: [bước 10, viết kết quả và đóng góp](doan-ket-qua.md).
