# Bước 4: Từ bảng kết quả tới khẳng định

Bạn có một bảng số. Bạn cần vài câu văn. Giữa hai thứ đó là nơi dễ sai nhất khi viết paper: viết yếu hơn thứ mình có, hoặc viết mạnh hơn thứ mình có. Trang này chỉ cách đi từ con số tới câu chữ, và kiểm tra từng câu trước khi đưa vào abstract.

## Chọn con số cho ba vai trò { #ba-so }

Abstract chỉ có chỗ cho vài con số. Đừng chọn con số đẹp nhất, hãy chọn con số **trả lời câu thông điệp**:

| Vai trò | Trả lời câu hỏi | TitleFirst |
|---|---|---|
| **Kết quả chính** | được gì? | 79.6%, giảm 46% số chữ phải đọc |
| **Mức để so** | so với cái gì? | 80.3% (đọc hết), 68.1% (chỉ đọc tên) |
| **Lý do** | vì sao có được kết quả đó? | 1.4 điểm và 22.5 điểm |

Người mới thường có đủ hai dòng đầu và quên dòng thứ ba. Con số về lý do khiến người đọc tin rằng kết quả không phải ăn may.

## Tính cho đúng { #tinh }

Cùng một bảng có thể cho ra nhiều con số. Phải biết mình đang dùng loại nào.

**Hiệu của hai phần trăm gọi là điểm phần trăm.** 80.3% và 79.6% chênh nhau 0.7 *điểm phần trăm* (*percentage points*, viết gọn là *points*). Viết *0.7%* thì sai nghĩa.

**Mức giảm tương đối thì tính theo phần trăm của mức cũ.** Từ 215 xuống 116 từ là giảm 99 từ. Chia cho 215 được 46%. Viết *46% fewer words*.

**Số lần:** 215 chia 116 được 1.85. Viết *1.85 times as many papers for the same number of words* cũng đúng, nhưng khó hình dung hơn, nên ở đây dùng 46%.

**Làm tròn thống nhất.** Chọn một chữ số sau dấu chấm và giữ nguyên trong cả bài. Mười lần chạy cho kết quả dao động khoảng 1 điểm thì viết *79.55%* là chính xác giả.

**Tính trước, làm tròn sau.** Mở ngẫu nhiên đạt 74.44%, chỉ đọc tên đạt 68.08%, hiệu là 6.36, làm tròn thành 6.4. Nhưng người đọc chỉ thấy 74.4 và 68.1, tự trừ ra 6.3 và tưởng bạn tính sai. Gặp trường hợp này, viết *about 6 points* là gọn nhất.

**Thước đo càng thấp càng tốt** (tỉ lệ lỗi, độ trễ) thì viết rõ từ đâu tới đâu: *the error falls from 31% to 12%*. Câu *improves the error by 19%* có thể hiểu theo hai nghĩa.

??? question "Nên dùng mức giảm tuyệt đối hay tương đối?"
    Dùng loại giúp người đọc hiểu đúng, và ghi rõ là loại nào. Giảm lỗi từ 0.2% xuống 0.1% là *giảm 50%* nếu tính tương đối, nhưng chỉ là 0.1 điểm. Nếu chỉ viết *50% fewer errors*, người đọc sẽ hình dung một cải tiến lớn. Cho cả hai con số gốc thì không ai hiểu lầm: *errors fall from 0.2% to 0.1%*.

## Năm phép so nên có { #nam-phep-so }

Trước khi viết, kiểm tra xem bảng của bạn đã trả lời năm câu này chưa. Thiếu phép so nào thì người đọc sẽ hỏi đúng phép so đó.

| Phép so | Trả lời câu hỏi | TitleFirst |
|---|---|---|
| với cách **rẻ, đơn giản** | có đáng làm phức tạp hơn không? | chỉ đọc tên: 68.1% |
| với cách **tốt nhất hiện có** | còn cách mức tốt nhất bao xa? | đọc hết: 80.3% |
| với cách **đơn giản nhất ở cùng chi phí** | cái hay nằm ở ý tưởng, hay chỉ ở việc tốn thêm công? | mở abstract ngẫu nhiên, cùng số lượng: 74.4% |
| **bỏ từng phần** của phương pháp | phần nào tạo ra kết quả? | bỏ việc chọn theo độ chắc chắn thì chính là hàng ngẫu nhiên ở trên |
| **chia nhỏ** theo nhóm | thắng và thua ở đâu? | Bảng 2 và Bảng 4 |

Phép so thứ ba hay bị thiếu nhất. TitleFirst mở 51% số abstract. Dĩ nhiên là đúng hơn cách chỉ đọc tên, vì đọc nhiều hơn mà. Phải so với việc mở 51% **ngẫu nhiên** mới biết chọn theo độ chắc chắn có ích hay không.

Đề tài của bạn có thể không có gì để chọn ngẫu nhiên. Nguyên tắc chung là: **giữ nguyên chi phí, thay phần thông minh bằng cách đơn giản nhất.**

| Phần thông minh của bạn | Phép so cùng chi phí |
|---|---|
| chọn mẫu nào để xử lý kỹ | chọn ngẫu nhiên cùng số lượng |
| thêm một mạng con vào model | model cũ, tăng kích thước cho bằng số tham số |
| cách gán nhãn mới, rẻ hơn | cách gán nhãn cũ, trong cùng số giờ |
| thêm dữ liệu do máy sinh ra | chép lặp dữ liệu cũ cho đủ số lượng |
| gọi model ngôn ngữ nhiều lần rồi tổng hợp | gọi cùng số lần rồi lấy câu trả lời xuất hiện nhiều nhất |

**Không kịp chạy phép so này thì sao?** Đừng viết câu cần tới nó. Chưa so với cách gán nhãn cũ trong cùng số giờ thì chỉ viết được *our labels take a third of the time*, chưa viết được *our labels work better*. Rồi ghi phép so còn thiếu vào phần giới hạn.

## Mỗi câu một bằng chứng { #bang-khang-dinh }

Kẻ một bảng ba cột: câu định viết, bằng chứng, và quyết định. Đây là bảy câu trong bản nháp đầu của TitleFirst:

| Câu định viết | Bằng chứng | Quyết định |
|---|---|---|
| TitleFirst **matches** reading every abstract. | kém 0.7 điểm, thua ở 8 trong 10 lần chia | **Sửa:** *comes within one point of* |
| It is **twice as fast**. | chưa đo thời gian, chỉ đếm số chữ | **Bỏ.** Viết *reads 46% fewer words* |
| It **reduces cost** by 46%. | chi phí còn tùy loại model | **Sửa** như trên |
| Abstracts are **unnecessary** for confident papers. | abstract vẫn tăng 1.4 điểm ở nhóm này | **Sửa:** *add only 1.4 points* |
| The gain **comes from** choosing the right papers. | mở ngẫu nhiên đã tăng khoảng 6 điểm, chọn theo độ chắc chắn thì tăng 11.5 điểm | **Sửa:** *it matters which abstracts are read* |
| TitleFirst works for **scientific papers**. | mới thử sáu ngành thuộc khoa học máy tính | **Sửa:** *on six computer science fields* |
| TitleFirst is **robust**. | số abstract phải mở dao động từ 39% tới 65% | **Bỏ**, và nói thẳng mức dao động |

Bảy câu, không câu nào giữ nguyên được. Chuyện này bình thường: bản nháp đầu nào cũng nói hơi quá.

Hãy nhìn kỹ dòng thứ năm, vì lỗi này khó thấy nhất. Câu *the gain comes from choosing the right papers* nghe rất hợp lý. Nhưng tính thử: chỉ cần mở bừa một nửa số abstract, độ chính xác đã từ 68.1% lên 74.4%. Hơn một nửa mức tăng tới từ việc **đọc thêm chữ**, phần còn lại mới tới từ việc **chọn đúng bài**. Câu sửa lại chỉ khẳng định đúng phần chứng minh được.

!!! warning "Những từ phải dừng lại kiểm tra"
    *match, same, always, never, all, any, robust, general, significantly, optimal, solve, eliminate, ensure.* Mỗi lần gặp một trong các từ này trong bản nháp, tìm con số chứng minh. Không có thì đổi từ. Bảng chọn từ theo mức chắc chắn ở trang [Viết câu và đoạn](../nhap-mon/viet-cau.md#muc-do).

## Kết quả có dao động { #dao-dong }

Chạy lại với cách chia dữ liệu khác, con số sẽ khác. Phải biết nó khác bao nhiêu thì mới biết một chênh lệch có đáng nói không.

TitleFirst chạy mười lần. Mức chênh với cách đọc hết trong từng lần:

> −0.3, −0.6, −1.6, +0.1, −0.9, −0.6, −1.1, +0.2, −0.8, −1.5

Nhìn dãy này, bạn thấy hai điều. Trung bình kém 0.7 điểm. Và kém ở 8 trong 10 lần, nên đây là kém thật chứ không phải may rủi. Viết *matches* là sai, viết *slightly below* thì đúng.

Với hàng ngẫu nhiên thì khác: TitleFirst hơn ở cả 10 lần, ít nhất 3.9 điểm. Có thể viết chắc chắn là hơn.

**Quy tắc đơn giản cho người mới:** chạy ít nhất vài lần với cách chia hoặc hạt giống (*seed*) khác nhau. Nếu phương pháp của bạn lúc hơn lúc kém, đừng viết *outperforms*. Viết *performs similarly to*, rồi tìm điểm mạnh khác để nói. Muốn dùng từ *significantly* thì phải làm kiểm định thống kê.

??? question "Mỗi lần huấn luyện mất cả tuần, không chạy lại được thì sao?"
    Nói rõ là kết quả của một lần chạy. Có thể ước lượng dao động bằng cách lấy lại mẫu trên tập kiểm tra (*bootstrap*), cách này không cần huấn luyện lại. Và khi đó càng nên tránh khẳng định dựa vào những chênh lệch nhỏ.

## Khi kết quả không thắng hết { #khong-thang }

Rất ít đề tài thắng ở mọi cột. Dưới đây là bốn tình huống và cách viết cho mỗi tình huống. Mọi con số ngoài TitleFirst chỉ để minh họa.

**Kém một chút, bù lại được thứ khác.** Đưa cái được và cái mất vào **cùng một câu**.

> TitleFirst reads 46% fewer words and loses 0.7 points of accuracy.

Tách thành hai câu xa nhau thì người đọc tưởng bạn giấu cái mất.

**Được nhiều chỗ này, được ít chỗ kia.** Nói ranh giới nằm ở đâu, và vì sao.

> The method saves most when titles are long: titles of thirteen words or more need their abstracts only 44% of the time, against 72% for titles of at most seven words.

Biết ranh giới còn có ích hơn biết số trung bình, vì người dùng biết khi nào nên dùng.

**Hơn rất ít, nằm trong mức dao động.** Đừng lấy nó làm kết quả chính. Quay lại [bước 1](thong-diep.md#chia-nhom) xem có phát hiện nào khác mạnh hơn không: đơn giản hơn, cần ít dữ liệu hơn, giải thích được điều gì đó.

> The two models perform similarly (84.1% vs. 83.9%), but ours needs no labelled data.

**Kém hơn hẳn.** Nếu trước đó ai cũng tin cách này sẽ tốt, thì việc nó không tốt là một phát hiện. Bài trở thành [bài phân tích thực nghiệm](../loai-bai/thuc-nghiem.md), và câu chính là *vì sao*.

## Giới hạn nào nên nói ngay ở abstract { #gioi-han }

Không cần kể hết. Với mỗi giới hạn, hỏi: *không biết điều này thì người đọc có dùng sai kết quả không?* Có thì đưa vào. Nếu có nhiều hơn hai, giữ hai cái ảnh hưởng tới nhiều người nhất, phần còn lại để ở introduction. Giới hạn về phạm vi (ngành nào, ngôn ngữ nào) thường chỉ cần vài chữ ngay trong câu kết quả.

| Giới hạn của TitleFirst | Đưa vào abstract? |
|---|---|
| số abstract phải mở dao động 39-65% | **có.** Ai định dùng cần biết mức tiết kiệm không cố định |
| chỉ thử sáu ngành khoa học máy tính | **có**, nhưng chỉ cần nêu ngay trong câu kết quả |
| chỉ dùng model đếm từ đơn giản | để ở introduction |
| hay nhầm bảo mật với công nghệ phần mềm | để ở phần thí nghiệm |

## Tới lượt bạn { #toi-luot }

1. Chọn con số cho ba vai trò: kết quả chính, mức để so, lý do.
2. Kiểm tra năm phép so. Phép nào thiếu thì ghi vào danh sách việc cần làm.
3. Viết ra năm tới mười câu bạn *muốn* viết trong abstract, càng mạnh càng tốt.
4. Kẻ bảng ba cột và quyết định cho từng câu: giữ, sửa, hay bỏ.
5. Chọn một hoặc hai giới hạn để đưa vào abstract.

**Đạt khi:** mỗi câu còn lại trong bảng trỏ được tới một hàng, một cột cụ thể trong bảng kết quả.

Bốn bước chuẩn bị đã xong. Tiếp theo: [bước 5, viết abstract](abstract.md).
