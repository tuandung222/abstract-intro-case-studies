# Bước 1: Chốt điều bài muốn nói

Người đọc xong một paper thường chỉ nhớ **một điều**. Nếu bạn không tự chọn điều đó, người đọc sẽ chọn giúp bạn, và có thể họ chọn sai. Bước này giúp bạn viết ra điều đó thành một câu, gọi là **câu thông điệp**. Abstract và introduction sau này chỉ làm một việc: khiến người đọc hiểu và tin câu ấy.

## Vì sao người mới hay bỏ qua bước này { #vi-sao }

Sau vài tháng làm đề tài, trong đầu bạn có rất nhiều thứ: model, dữ liệu, lỗi đã sửa, mười mấy bảng số. Hỏi *bài của bạn nói gì?*, câu trả lời dễ bật ra nhất là kể việc đã làm:

> Em xây dựng hệ thống phân loại paper gồm hai bước, dùng Naive Bayes, thử trên 6 nghìn bài.

Câu này đúng, nhưng nó trả lời *bạn đã làm gì*. Người đọc muốn biết *nhờ vậy ta biết thêm hoặc làm được thêm điều gì*. Hai câu hỏi khác nhau. Đồ án được chấm theo câu thứ nhất, paper được đọc vì câu thứ hai.

## Cách tìm câu thông điệp { #cach-tim }

### Việc 1: Liệt kê mọi điều đã tìm ra { #liet-ke }

Mở sổ kết quả. Mỗi dòng ghi một **phát hiện**, tức là một điều đúng mà trước khi làm thí nghiệm bạn chưa chắc. Đừng ghi việc đã làm. Với [sổ kết quả của TitleFirst](de-tai-mau.md#ket-qua):

1. Đọc hết abstract thì đúng 80.3%, chỉ đọc tên thì 68.1%.
2. TitleFirst đạt 79.6% mà bớt được gần nửa số chữ.
3. Khi model chắc chắn, đọc thêm abstract chỉ tăng 1.4 điểm. Khi chưa chắc, tăng 22.5 điểm.
4. Mở abstract ngẫu nhiên chỉ được 74.4%.
5. Tên ngắn khó đoán hơn tên dài.
6. Robot dễ đoán nhất, học máy khó nhất.
7. Bảo mật hay bị nhầm với công nghệ phần mềm.
8. Lượng abstract phải mở dao động nhiều giữa các lần chia.

### Việc 2: Chia ba nhóm { #chia-nhom }

Với mỗi phát hiện, hỏi: *nếu bỏ điều này, bài còn lý do để viết không?*

| Nhóm | Phát hiện | Lý do |
|---|---|---|
| **Chính** | 2, 3 | bỏ đi thì không còn bài |
| **Hỗ trợ** | 1, 4, 8 | giúp người đọc tin hoặc hiểu đúng phạm vi của 2 và 3 |
| **Để dành** | 5, 6, 7 | đúng và thú vị, nhưng bỏ ra khỏi phần mở đầu thì lập luận vẫn nguyên |

Nhóm *để dành* không bị vứt đi. Chúng nằm ở phần thí nghiệm. Việc khó nhất ở đây là chịu để dành, vì bạn đã tốn công tìm ra chúng.

### Việc 3: Viết thành một câu { #viet-cau }

Câu thông điệp tốt thường có bốn phần:

> Vì **[điều đúng về bài toán]**, nên **[cách làm]** thì được **[cái lợi]**, với cái giá là **[cái mất]**.

Hiếm khi viết đúng ngay. Đây là bốn lần thử của TitleFirst:

> **Lần 1.** Bài xây dựng hệ thống phân loại paper hai bước, dùng tên bài và abstract.

*Vì sao bỏ:* kể việc đã làm. Đọc xong chưa biết có gì hay.

> **Lần 2.** TitleFirst phân loại đúng 79.6% số paper.

*Vì sao bỏ:* con số đứng một mình. Cao hay thấp, và sao phải quan tâm?

> **Lần 3.** Đọc tên trước giúp giảm 46% số chữ phải đọc mà gần như không giảm độ chính xác.

*Tốt hơn nhiều:* đã có cái lợi và cái mất. *Còn thiếu:* chưa nói **vì sao** làm được. Người đọc sẽ nghi ngờ: bớt đọc một nửa mà không sao cả, có gì đó lạ.

> **Lần 4.** Abstract chỉ thật sự giúp ở những paper có tên chưa rõ. Vì vậy, chỉ đọc abstract của các paper đó thì giữ được gần hết độ chính xác mà bớt được gần nửa số chữ phải đọc.

*Đạt.* Câu đầu là điều đúng về bài toán (phát hiện 3). Câu sau là cách làm, cái lợi và cái mất (phát hiện 2). Người đọc hiểu vì sao cách này có tác dụng, nên tin con số hơn.

Từ lần 3 sang lần 4, con số không đổi. Cái được thêm vào là **lý do**. Nếu câu của bạn đang dừng ở lần 3, quay lại hỏi: *điều gì về dữ liệu hoặc người dùng khiến cách này có tác dụng?*

!!! tip "Kiểm tra bằng miệng"
    Đọc câu thông điệp cho một người bạn, đúng một lần. Mười phút sau nhờ bạn ấy nói lại. Phần bạn ấy nhớ được chính là bài của bạn trong đầu người đọc. Phần bị quên hoặc nói sai là chỗ cần viết lại.

## Cùng một kết quả, ba bài khác nhau { #ba-bai }

Từ cùng một sổ kết quả có thể viết ra những bài rất khác nhau, tùy thông điệp bạn chọn:

| Thông điệp | Bài nói về | Câu mở đầu sẽ nói về | Con số chính |
|---|---|---|---|
| Đọc abstract có chọn lọc thì tiết kiệm mà vẫn đúng | một **phương pháp** | việc phải đọc quá nhiều chữ | 79.6%, bớt được 46% số chữ |
| Giá trị của abstract dồn vào một nửa số paper | một **phát hiện** | điều chưa ai đo: khi nào cần abstract | 1.4 điểm và 22.5 điểm |
| Có một bộ 6 nghìn paper để thử cách đọc có chọn lọc | một **bộ dữ liệu** | việc thiếu dữ liệu để so sánh | 6 nghìn paper, sáu ngành |

Ba thông điệp này đều đúng với số liệu, nhưng **không thể coi cả ba quan trọng như nhau**. Bài nói ba điều quan trọng như nhau thì người đọc không nhớ điều nào.

TitleFirst chọn dòng thứ nhất, vì đó là thứ người khác dùng được ngay. Phát hiện ở dòng thứ hai trở thành lý do cho phương pháp. Dòng thứ ba bị bỏ, vì dữ liệu lấy từ arXiv ai cũng tự tải được. Bản viết theo dòng thứ hai có ở trang [Bài phân tích thực nghiệm](../loai-bai/thuc-nghiem.md#vi-du), để bạn so hai cách kể.

## Xác định loại đóng góp { #loai }

Thông điệp cho biết bài của bạn thuộc loại nào. Mỗi loại phải trả lời những câu hỏi khác nhau, nên cấu trúc cũng khác. Đọc bảng từ trên xuống, dừng ở dòng đầu tiên đúng với bạn:

| Nếu bỏ điều này thì không còn bài | Loại | Khung |
|---|---|---|
| một bài toán chưa ai đặt ra | bài toán mới | [Bài toán mới](../loai-bai/bai-toan-moi.md) |
| một bộ dữ liệu, một bài kiểm tra | dữ liệu, benchmark | [Dữ liệu](../loai-bai/du-lieu.md) |
| một điều ta chưa biết, nay biết | phân tích thực nghiệm | [Thực nghiệm](../loai-bai/thuc-nghiem.md) |
| một phần mềm người khác cài về dùng | công cụ | [Công cụ](../loai-bai/cong-cu.md) |
| cách có sẵn, đem sang ngôn ngữ hoặc lĩnh vực khác | áp dụng vào nơi mới | [Nơi mới](../loai-bai/noi-moi.md) |
| nhanh hơn, rẻ hơn, nhẹ hơn mà gần như không kém đi | tăng hiệu quả | [Hiệu quả](../loai-bai/hieu-qua.md) |
| cách làm mới, giải được điều cách cũ không giải được | phương pháp mới | [Khung viết](../khung-viet.md) |

Nhiều bài thuộc hai loại. Khi đó chọn loại gắn với **câu thông điệp** làm khung chính, loại kia chỉ góp thêm một hai câu. TitleFirst là bài *tăng hiệu quả*, dựa vào một *phát hiện*.

## Bốn câu hỏi về ý nghĩa đề tài { #y-nghia }

Người đọc sẽ hỏi *thế thì sao?* Trả lời được bốn câu dưới đây là bạn có nguyên liệu cho [đoạn mở đầu](mo-dau.md):

| Câu hỏi | TitleFirst trả lời |
|---|---|
| **Ai** đang vướng? | người điều hành thư viện số, công cụ gợi ý paper, người làm tổng quan tài liệu |
| Vướng **thế nào**, bao nhiêu? | riêng ngành hình ảnh có ít nhất 1 nghìn paper mới trong tuần 17-23/12/2026. Đọc hết abstract nghĩa là đọc khoảng 200 nghìn từ trong một tuần, cho một ngành |
| Giải được thì **đổi gì**? | cùng một ngân sách đọc, xử lý được gần gấp đôi số paper |
| Có trường hợp nào **không cần** không? | có. Nếu model rẻ như Naive Bayes thì đọc hết cũng được |

Câu thứ tư hay bị bỏ qua, nhưng nó giúp bạn không nói quá. TitleFirst sẽ viết *đọc ít chữ hơn* (đo được), không viết *rẻ hơn* hay *nhanh hơn* (chưa đo).

??? question "Đề tài của mình nhỏ, viết ý nghĩa ra nghe gượng"
    Đừng nối nó với một vấn đề thật lớn như *AI đang thay đổi thế giới*. Hãy tìm đúng một nhóm người và đúng một việc họ làm hằng tuần. *Trợ giảng phải viết cùng một lời nhận xét hàng chục lần* là lý do nhỏ nhưng thật, và thuyết phục hơn *giáo dục đang chuyển đổi số*.

    Nếu tìm mãi không ra nhóm người nào, có thể giá trị của bài nằm ở hiểu biết: nó cho thấy một niềm tin phổ biến là sai, hoặc giải thích được một điều lâu nay chỉ quan sát thấy. Đó cũng là ý nghĩa.

??? question "Không có người dùng cụ thể, chỉ hơn cách cũ vài điểm"
    Hỏi tiếp: hơn ở những trường hợp nào? Vài điểm trung bình có thể là rất nhiều điểm ở một nhóm khó. Với TitleFirst, abstract tăng 12.2 điểm tính chung, nhưng là 1.4 điểm ở nhóm này và 22.5 điểm ở nhóm kia. Con số chia theo nhóm thường cho thấy điều mà số trung bình không cho thấy.

## Tới lượt bạn { #toi-luot }

1. Ghi năm tới mười phát hiện từ sổ kết quả. Kiểm tra từng dòng: đây là điều *tìm ra* hay việc *đã làm*?
2. Chia ba nhóm: chính, hỗ trợ, để dành. Nhóm chính tối đa hai dòng.
3. Viết câu thông điệp ba lần, mỗi lần sửa một điểm: thêm mức để so, thêm lý do, thêm cái mất.
4. Chọn loại đóng góp trong bảng ở trên.
5. Trả lời bốn câu hỏi về ý nghĩa.

**Đạt khi:** câu thông điệp có đủ *vì sao có tác dụng*, *được gì*, *mất gì*, và một người ngoài nhóm nói lại được.

Muốn xem việc chọn tin chính trên bốn paper đã đăng, đọc [Từ kết quả tới bài viết](../tinh-huong/index.md#tin-chinh).

Tiếp theo: [bước 2, đọc và gom công trình trước](cong-trinh-truoc.md).
