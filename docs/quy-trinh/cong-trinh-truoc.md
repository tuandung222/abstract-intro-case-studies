# Bước 2: Đọc và gom công trình trước

Bước này trả lời hai câu hỏi: *những ai đã làm việc gần giống mình?* và *mình khác họ ở đâu?* Làm kỹ ở đây thì sau này viết đoạn công trình trước rất nhanh. Làm vội thì bạn có thể khẳng định *chưa ai làm* một việc đã có người làm.

## Tìm theo bốn hướng { #bon-huong }

Người mới thường chỉ tìm theo tên bài toán. Như vậy sẽ sót những bài dùng cùng ý tưởng nhưng ở lĩnh vực khác, và đó lại là những bài dễ bị hỏi nhất.

| Hướng | Câu hỏi | TitleFirst tìm bằng |
|---|---|---|
| **Cùng bài toán** | ai cũng phân loại paper? | *title vs full text document classification* |
| **Cùng ý tưởng** | ai cũng làm ít trước, chỉ làm nhiều khi cần? | *cascade* (model nhỏ trước, model lớn sau), *early exit* (dừng giữa chừng khi đã đủ chắc), *confidence threshold* (ngưỡng độ chắc chắn) |
| **Cùng mục đích** | ai cũng muốn đọc ít chữ hơn? | *learning to skim*, *reading fewer words classification* |
| **Người thật làm thế nào** | trước khi có máy, người ta làm việc này ra sao? | *title and abstract screening* |

Hướng thứ tư ít người nghĩ tới. Với TitleFirst, nó cho ra kết quả bất ngờ nhất, xem [bên dưới](#khang-dinh-sai).

Với mỗi hướng, tìm trên Google Scholar, mở vài bài đầu, rồi lần theo hai chiều: bài đó trích dẫn ai, và ai trích dẫn bài đó (*Cited by*). Dừng khi các bài tìm được bắt đầu lặp lại.

!!! warning "Hỏi chatbot để tìm paper"
    Chatbot có thể gợi ý từ khóa tốt, nhưng cũng có thể đưa ra tên paper không tồn tại, hoặc gán sai nội dung. Mỗi bài bạn định trích dẫn đều phải được mở ra và đọc ít nhất abstract. Không mở được thì không trích.

## Đọc một abstract trong vài phút { #doc-abstract }

Bạn chưa cần đọc cả bài. Với mỗi abstract, chỉ ghi bốn điều:

1. Bài làm **việc gì**?
2. Bằng **cách nào**, một câu, không dùng thuật ngữ?
3. **Kết quả** chính là gì, có con số nào không?
4. **Khác mình** ở đâu?

Điều 4 là quan trọng nhất và khó nhất. Nếu chưa trả lời được, đó là bài cần đọc kỹ.

Đây là bảng của TitleFirst. Mười công trình này đều có thật, có đường dẫn ở trang [Bản hoàn chỉnh](ban-hoan-chinh.md#tham-khao):

| Công trình | Làm gì | Khác TitleFirst ở đâu |
|---|---|---|
| Galke và cộng sự, 2017 | so phân loại bằng tên với bằng toàn văn. Dùng tên đạt hơn 90% chất lượng ở ba trong bốn bộ dữ liệu | chọn tên **hoặc** toàn văn cho cả tập |
| Mai và cộng sự, 2018 | dùng thật nhiều tên bài để huấn luyện, có bộ dữ liệu vượt cả toàn văn | như trên |
| Cohan và cộng sự, 2020 | biểu diễn paper bằng tên cộng abstract | luôn đọc cả hai |
| Teerapittayanon và cộng sự, 2016 | cho ảnh dễ thoát sớm khỏi mạng nơ-ron | bớt **tính toán**, vẫn nhận cả đầu vào |
| Wang và cộng sự, 2022 | ghép model nhỏ và lớn, chỉ gọi model lớn khi cần | như trên |
| Chen và cộng sự, 2023 | gọi model ngôn ngữ rẻ trước, đắt sau | như trên, model nào cũng đọc cả câu hỏi |
| Yu và cộng sự, 2017 | model học cách nhảy cóc qua chữ khi đọc | phải huấn luyện một model đặc biệt |
| Liu và cộng sự, 2018 | model đọc dần từ đầu, tự dừng khi đã đủ căn cứ để kết luận | cũng bớt chữ, nhưng phải huấn luyện một model đặc biệt để biết khi nào dừng |
| Mateen và cộng sự, 2013 | **người** đọc tên trước rồi mới đọc abstract khi làm tổng quan y khoa | người làm, không phải máy |
| Devane và cộng sự, 2014 | thử nghiệm so hai cách đọc trên, cũng với người | như trên |

## Gom nhóm { #gom-nhom }

Mười bài là mười thứ phải nhớ. Gom lại còn ba bốn nhóm thì người đọc theo được. Câu hỏi khó là gom theo tiêu chí nào.

**Lần thử 1: gom theo kỹ thuật.**

> Nhóm dùng Naive Bayes và SVM, nhóm dùng mạng nơ-ron, nhóm dùng model ngôn ngữ lớn.

*Vì sao bỏ:* cách gom này không dẫn tới đâu. Biết ai dùng mạng nơ-ron không cho thấy TitleFirst khác họ ở điểm nào.

**Lần thử 2: gom theo năm.**

> Trước 2017, 2017 tới 2020, sau 2020.

*Vì sao bỏ:* đó là lịch sử, không phải lập luận.

**Lần thử 3: gom theo quyết định mà bài của mình thay đổi.** TitleFirst thay đổi việc *đọc bao nhiêu chữ, và quyết định lúc nào*. Vậy hãy hỏi mỗi công trình đúng câu đó:

| Nhóm | Đọc bao nhiêu chữ | Quyết định cho |
|---|---|---|
| Chọn một nguồn chữ: Galke, Mai, Cohan | tên, hoặc tên và abstract | **cả tập**, một lần |
| Bớt tính toán: Teerapittayanon, Wang, Chen | luôn đọc hết | từng đầu vào, nhưng chọn **model** chứ không chọn chữ |
| Đọc một phần chữ: Yu nhảy cóc, Liu dừng giữa chừng | tùy đầu vào | từng đầu vào, trong lúc đọc, cần model riêng |
| Người đọc tên trước: Mateen, Devane | tùy paper | từng paper, do **người** quyết |

*Đạt.* Nhìn bảng, bạn thấy ngay ô còn trống: **quyết định cho từng paper, chọn giữa các nguồn chữ có sẵn, bằng model thông thường**.

!!! tip "Quy tắc chọn tiêu chí gom nhóm"
    Tiêu chí tốt là thứ mà phương pháp của bạn làm khác đi. Thử thêm phương pháp của bạn thành một hàng trong bảng. Nếu nó nằm lọt vào một nhóm có sẵn, tiêu chí chưa đúng, hoặc bài của bạn chưa khác họ.

!!! tip "Nếu bạn mượn kỹ thuật có sẵn đem sang nơi mới"
    Gom theo kỹ thuật thì bài của bạn luôn lọt vào một nhóm. Hãy gom theo **điều kiện mà mỗi cách cần để chạy tốt**, rồi hỏi điều kiện đó có đúng ở nơi mới không. Ví dụ với việc đếm xe máy ở giao lộ (đề tài giả định): cách khoanh từng xe cần thấy rõ từng xe, cách ước lượng mật độ cần cảnh đông. Một giao lộ thì lúc đông lúc vắng, nên không cách nào đủ điều kiện suốt ngày. Trang [Đề tài thứ hai](de-tai-hai.md#gom-nhom) làm đầy đủ bước này.

## Bài gần với bạn nhất { #gan-nhat }

Trong bảng, có bài nào khiến bạn hơi lo không? Bài đó cần được nói tới **thẳng thắn** trong introduction. Người đọc biết bài đó mà không thấy bạn nhắc sẽ nghĩ bạn chưa biết, hoặc đang giấu.

Với TitleFirst có ba nhóm đáng lo. Viết cho mỗi nhóm một câu nói rõ điểm khác:

> **Nhóm bớt tính toán:** *họ bớt phần model phải chạy, còn đầu vào vẫn đọc hết. TitleFirst giữ nguyên model và bớt phần chữ phải đọc.*
>
> **Nhóm đọc một phần chữ:** *họ cũng bớt chữ, bằng một mạng phải huấn luyện riêng cho việc bỏ qua hoặc dừng lại. TitleFirst dùng hai bộ phân loại thông thường, và chỉ chọn giữa hai thứ có sẵn: tên và abstract.*
>
> **Nhóm người đọc tên trước:** *cùng quy trình, nhưng do người làm và kết quả trái ngược nhau. TitleFirst cho máy làm, và đo được khi nào tên là đủ.*

Mỗi câu có cùng một dạng: *họ làm A, bài này làm B*, với A và B cùng nói về một thứ. Câu *cách làm này khác với họ* thì chưa đủ, vì chưa nói khác ở đâu.

## Khi một khẳng định bị bác bỏ { #khang-dinh-sai }

Đây là chuyện đã xảy ra khi làm đề tài mẫu, giữ lại vì bạn cũng sẽ gặp.

**Bản nháp đầu** định viết:

> *Chưa ai quyết định cho từng paper xem có cần đọc abstract hay không.*

Tìm theo ba hướng đầu, câu này có vẻ đúng. Tới hướng thứ tư thì nó sai: người làm tổng quan y khoa đã đọc tên trước, abstract sau, và từng có nghiên cứu đo cách làm này. Mateen và cộng sự (2013) kết luận đọc tên trước **có thể hiệu quả hơn**. Devane và cộng sự (2014) làm thử nghiệm ngẫu nhiên và thấy ngược lại: đọc hai lượt mất 170 phút cho 100 bài, đọc một lượt chỉ mất 120 phút.

Có hai cách phản ứng. Cách dở là lờ hai bài này đi. Cách tốt là để chúng làm lập luận **mạnh hơn**:

| | Khẳng định | Vì sao |
|---|---|---|
| Trước | chưa ai làm | sai |
| Sửa lần 1 | chưa ai làm **bằng máy** | đúng hơn, nhưng vẫn khó chắc: không ai đọc hết mọi paper |
| Sửa lần 2 | người đã thử, kết quả trái ngược. Điều chưa rõ là **khi nào tên đủ, và tin vào tên thì mất bao nhiêu** | đúng, có nguồn, và chỉ thẳng vào thứ bài này đo |

Khoảng trống ở lần 2 hẹp hơn *chưa ai làm*, nhưng chắc hơn nhiều. Nó cũng cho bài một điểm tựa: có người quan tâm tới câu hỏi này từ trước.

!!! question "Nếu tìm thấy bài làm y hệt mình thì sao?"
    Chuyện này hay xảy ra và chưa phải là hết. Đọc kỹ bài đó rồi xem:

    - Họ thử trong **điều kiện** nào? Nếu dữ liệu, ngôn ngữ hoặc quy mô khác hẳn, bài của bạn có thể trở thành [bài áp dụng vào nơi mới](../loai-bai/noi-moi.md).
    - Họ có giải thích **vì sao** nó có tác dụng không? Nếu không, bài của bạn có thể là [bài phân tích](../loai-bai/thuc-nghiem.md).
    - Họ có chỗ **thất bại** mà bạn xử lý được không? Khi đó họ trở thành cách cũ để bạn so.

    Nếu cả ba đều không, hãy nói chuyện với người hướng dẫn trước khi viết tiếp.

## Công trình nào vào introduction { #chon-bai }

Không phải bài nào trong bảng cũng cần có mặt ở introduction. Giữ lại những bài thuộc một trong ba trường hợp:

- đại diện cho một **nhóm** mà lập luận cần;
- **gần với bạn nhất**;
- là **nguồn** của một con số hay một nhận định bạn dùng.

Các bài còn lại để ở mục Related Work, nếu bài của bạn có mục đó.

## Tới lượt bạn { #toi-luot }

1. Tìm theo bốn hướng, ghi lại từ khóa đã dùng ở mỗi hướng.
2. Lập bảng ít nhất tám công trình, trả lời bốn câu hỏi cho mỗi bài.
3. Thử gom theo hai tiêu chí khác nhau. Giữ tiêu chí mà bài của bạn thành một hàng riêng.
4. Viết câu nói rõ điểm khác với bài gần nhất, theo dạng *họ làm A, bài này làm B*.
5. Tìm một công trình **chống lại** điều bạn định khẳng định.

**Đạt khi:** bạn kể được cho người khác nghe các nhóm công trình trước mà không cần nhìn bảng, và nói được bài của mình khác nhóm gần nhất ở đúng một điểm.

Tiếp theo: [bước 3, nêu khoảng trống có căn cứ](khoang-trong.md).
