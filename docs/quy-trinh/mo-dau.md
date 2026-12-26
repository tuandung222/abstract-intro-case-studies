# Bước 7: Viết đoạn mở đầu

Đoạn đầu tiên có bốn việc: cho biết bài toán là gì, cho thấy nó bằng một ví dụ, nói vì sao đáng quan tâm, và để lại một điều khiến người đọc muốn đọc đoạn sau. Trang này chỉ cách làm từng việc, rồi viết đoạn mở đầu của TitleFirst qua ba bản nháp.

## Bắt đầu rộng tới đâu { #rong }

Đoạn mở đầu thường đi từ rộng tới hẹp. Lỗi hay gặp là bắt đầu **quá** rộng. Xem thử các mức có thể chọn cho TitleFirst:

| Mức | Câu đầu sẽ nói về | Nhận xét |
|---|---|---|
| 4 | trí tuệ nhân tạo đang phát triển nhanh | đúng với mọi bài, chưa liên quan gì |
| 3 | số lượng công bố khoa học ngày càng tăng | gần hơn, vẫn đứng đầu được hàng trăm bài khác |
| **2** | thư viện số xếp paper vào ngành để người đọc tìm | **vừa đủ:** một bước là tới bài toán |
| 1 | bộ phân loại Naive Bayes dùng tên bài | quá hẹp, người ngoài ngành chưa hiểu vì sao cần |

**Quy tắc:** bắt đầu ở mức chỉ rộng hơn bài toán của bạn **một bậc**. Từ câu đầu tới lúc người đọc biết bài toán là gì, đừng quá hai câu.

## Năm cách mở { #nam-cach }

Cùng một đề tài có thể mở theo nhiều cách. Đây là câu đầu của TitleFirst viết theo năm cách:

| Cách mở | Câu đầu | Hợp khi |
|---|---|---|
| **Việc người ta cần làm** | Digital libraries sort papers into research fields so that readers can find them. | bài toán gắn với một công việc có thật |
| **Định nghĩa** | Paper classification turns the text of a paper into a field label. | bài toán ít người biết, tên khó hiểu |
| **Con số** | In one week of December 2026, at least 1,000 new papers in computer vision appeared on arXiv. | quy mô chính là vấn đề |
| **Ví dụ** | A reader who sees the title “BorrowSanitizer” may not know which field the paper belongs to. | bài toán dễ hiểu nhất qua một trường hợp |
| **Câu hỏi** | How much of a paper do we need to read to know its field? | cả bài trả lời đúng một câu hỏi |

Không có cách nào tốt nhất. Cách an toàn cho người mới là cách đầu tiên, vì nó trả lời ngay *ai cần việc này*. Cách dùng ví dụ và câu hỏi dễ gây tò mò hơn, nhưng phải đi vào bài toán ngay ở câu sau.

## Nói vì sao quan trọng mà không sáo { #quan-trong }

Những câu như *plays a crucial role* hay *has attracted growing attention* chỉ **nói** rằng bài toán quan trọng, chưa cho thấy vì sao. Người đọc tin hơn khi thấy một trong ba thứ sau:

| Thứ cần đưa ra | Yếu | Mạnh hơn |
|---|---|---|
| **Hậu quả** khi làm sai | Classification errors are harmful. | A paper filed under the wrong field is missed by the people who follow that field. |
| **Quy mô** bằng số | A large number of papers are published. | Between 17 and 23 December 2026, arXiv received at least 1,000 new papers in computer vision alone. |
| **Người dùng** cụ thể | This is useful in many applications. | Editors use the field to choose reviewers. |

Cả ba thứ này đều cần **căn cứ**, không riêng con số. Con số thì trích nguồn hoặc tự đo, như con số arXiv ở trên. Câu về người dùng hoặc hậu quả thì tìm ở ba nơi: phần mở đầu của các paper cùng bài toán, báo cáo của ngành đó, hoặc hỏi thẳng một người đang làm công việc ấy. Ba câu *mạnh hơn* trong bảng chỉ để minh họa cách viết, khi dùng thật phải kèm nguồn. Đừng viết một con số chỉ vì *nghe hợp lý*.

## Chọn ví dụ { #vi-du }

Ví dụ tốt trong đoạn mở đầu có ba tính chất:

1. **Ngắn:** một dòng là hiểu.
2. **Đủ đầu vào và đầu ra.**
3. **Dùng lại được** ở đoạn sau, khi nói về hạn chế.

TitleFirst dùng tên bài thật *A Security Monitoring and Analysis Architecture for IoT* → *computer security*. Đoạn 2 nhắc lại ví dụ này để so với *BorrowSanitizer*. Hai tên đặt cạnh nhau cho thấy ngay vì sao không nên đọc mọi paper như nhau.

!!! note "Khi lấy ví dụ từ bài của người khác"
    Chọn trường hợp cho thấy đặc điểm của **bài toán**, đừng chọn để chê. Tên *BorrowSanitizer* ngắn vì đó là tên công cụ, hoàn toàn hợp lý. Câu văn cần nói đúng như vậy.

## Ba bản nháp { #ba-nhap }

**Bản 1**

> In recent years, the number of scientific publications has grown rapidly. Text classification is a fundamental task in natural language processing and has many applications. Among them, scientific paper classification plays an important role. Therefore, it is necessary to develop efficient methods for this task.

Đọc xong, bạn biết gì về đề tài? Gần như chưa biết gì. Xét từng câu:

- Câu 1 bắt đầu ở mức 3, và *grown rapidly* không có số.
- Câu 2 nhảy sang một chuyện khác, không nối với câu 1.
- Câu 3 nói *important role* mà không đưa ra lý do nào.
- Câu 4 dùng *Therefore*, nhưng ba câu trước không dẫn tới *efficient*. Vì sao cần hiệu quả thì chưa nói.

**Bản 2**

> Digital libraries sort papers into research fields so that readers can find them. The task turns the text of a paper into a field label. Between 17 and 23 December 2026, arXiv received at least 1,000 new papers in computer vision alone. Therefore, efficient classification is needed.

*Tốt hơn nhiều:* có người dùng, có đầu vào và đầu ra, có số. *Còn hai chỗ vướng:* chưa có ví dụ, và câu cuối vẫn chung chung. *Efficient* về mặt nào: nhanh, ít bộ nhớ, hay ít chữ?

**Bản 3**

> Digital libraries sort papers into research fields so that readers can find them. The task turns the text of a paper into a field label: a paper titled “A Security Monitoring and Analysis Architecture for IoT”, for example, belongs to computer security. The number of papers to sort is large. Between 17 and 23 December 2026, arXiv received at least 1,000 new papers in computer vision alone. Every extra word, whether read by a person or by a service that charges by the word, adds up over that many papers.

*Đạt.* Xem câu cuối kỹ hơn, vì nó làm nhiều việc cùng lúc:

- nó cho biết *hiệu quả* ở đây nghĩa là **ít chữ hơn**;
- nó nói ai chịu tốn: người đọc, hoặc người trả tiền cho một dịch vụ tính theo số chữ. Đây là câu trả lời cho [điểm yếu số 2](de-tai-mau.md#cho-yeu) của đề tài;
- nó dùng *that many papers* để nối với con số ở câu trước;
- nó để lại câu hỏi *vậy nên đọc bao nhiêu chữ?*, và đoạn 2 mở đầu bằng đúng câu hỏi ấy.

| Câu | Nhiệm vụ |
|--:|---|
| 1 | việc người ta cần làm |
| 2 | định nghĩa và ví dụ |
| 3, 4 | quy mô, có số |
| 5 | vì sao quy mô đó thành vấn đề, mở đường cho đoạn 2 |

??? note "Nghĩa tiếng Việt của bản 3"
    Các thư viện số xếp paper vào ngành nghiên cứu để người đọc tìm được chúng. Việc này biến chữ của một paper thành tên ngành: ví dụ, paper có tên "A Security Monitoring and Analysis Architecture for IoT" thuộc ngành bảo mật máy tính. Số paper cần xếp rất lớn. Từ 17 tới 23/12/2026, chỉ riêng ngành thị giác máy tính, arXiv đã nhận ít nhất 1 nghìn paper mới. Mỗi chữ phải đọc thêm, dù do người đọc hay do một dịch vụ tính tiền theo số chữ, đều cộng dồn lên qua chừng ấy paper.

## Với loại đề tài khác { #loai-khac }

| Loại bài | Đoạn mở đầu nên nhấn vào |
|---|---|
| tăng hiệu quả | ai đang phải trả chi phí đó, bao nhiêu |
| dữ liệu, benchmark | việc người ta muốn làm mà hiện không làm được |
| phân tích thực nghiệm | hiện tượng mọi người đã thấy, hoặc điều mọi người đang tin |
| bài toán mới | một tình huống thật, kể trong hai ba câu |
| áp dụng vào nơi mới | ai ở nơi mới cần việc này, và một ví dụ cho thấy ngay điểm khác. Phần cách cũ hỏng ra sao để dành cho đoạn sau |
| công cụ | một việc đang làm bằng tay, tốn bao lâu |

## Tới lượt bạn { #toi-luot }

1. Viết câu đầu ở bốn mức rộng hẹp. Chọn mức chỉ rộng hơn bài toán một bậc.
2. Viết câu đầu theo ba trong năm cách mở.
3. Tìm một ví dụ một dòng có đủ đầu vào và đầu ra.
4. Tìm một con số có nguồn, một hậu quả, hoặc một người dùng cụ thể.
5. Viết cả đoạn, 70 tới 110 từ. Kiểm tra câu cuối: nó để lại câu hỏi gì? Đoạn 2 có trả lời câu hỏi đó không?

**Đạt khi:** xóa đoạn này đi thì người đọc không hiểu đoạn 2. Nếu xóa đi vẫn hiểu bình thường, đoạn mở đầu đang nói những điều chung chung.

Tiếp theo: [bước 8, viết đoạn công trình trước](doan-cong-trinh.md).
