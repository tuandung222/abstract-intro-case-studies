# Bước 11: Sửa bài

Bản nháp đầu tiên chỉ cần **viết cho xong**, chưa cần hay. Bài hay lên chủ yếu nhờ các lần sửa. Trang này chia việc sửa thành năm lượt, mỗi lượt tìm một loại lỗi, và làm mẫu trên TitleFirst.

Trang [Khung viết](../khung-viet.md#kiem-tra) có bản ngắn của các lượt sửa. Ở đây đi sâu hơn vào những việc khó tự làm: nhìn lại lập luận của chính mình, tự hỏi khó mình, và cắt bớt chữ.

## Lượt 1: Lập luận { #luot-1 }

Dùng [dàn ý ngược](dan-y.md#dan-y-nguoc) cho bài của chính bạn. Đọc từng đoạn đã viết, rồi ghi ra lề một câu: *đoạn này khẳng định điều gì?* Ghi điều đoạn văn **thật sự nói**, không phải điều bạn định nói.

Đặt các câu đó cạnh dàn ý ở bước 6 rồi so:

| Thấy gì | Nghĩa là | Sửa |
|---|---|---|
| không ghi được một câu | đoạn đang nói hai ba chuyện | tách đoạn |
| câu ghi ra khác dàn ý | lúc viết bạn đã trôi sang ý khác | quyết định ý nào đúng hơn, rồi sửa đoạn hoặc sửa dàn ý |
| hai đoạn ra cùng một câu | trùng ý | gộp lại |
| đọc liền các câu thấy nhảy | thiếu một bước lý luận | thêm một câu nối, hoặc thêm một đoạn |

Làm lượt này sau khi nghỉ ít nhất một đêm. Vừa viết xong mà đọc lại ngay, bạn sẽ thấy điều mình định viết chứ không thấy điều đã viết.

## Lượt 2: Bằng chứng { #luot-2 }

Mở [bảng khẳng định ở bước 4](ket-qua.md#bang-khang-dinh). Tô màu mọi câu khẳng định trong abstract và introduction, rồi dò từng câu xem nó có trong bảng chưa. Câu nào mới xuất hiện lúc viết thì thêm vào bảng và kiểm tra như thường.

Kiểm tra cả sự **nhất quán** của con số. Cùng một con số xuất hiện ở abstract, introduction, danh sách đóng góp, chú thích hình và bảng kết quả. Tìm từng con số bằng chức năng tìm kiếm và so. Sửa bảng ở phút cuối mà quên sửa abstract là lỗi rất hay gặp.

## Lượt 3: Tự phản biện { #luot-3 }

Đọc bài như một người chưa tin bạn. Ở mỗi câu, hỏi: *thật không? sao lại thế? thì sao?* Ghi lại mọi câu hỏi. Đây là những câu hỏi dành cho TitleFirst:

| Câu hỏi khó | Bài đã trả lời ở đâu |
|---|---|
| Khác gì cascade đã có? | đoạn 3: *save computation, but every input is still read in full* |
| Đọc nhiều chữ hơn thì dĩ nhiên đúng hơn, có gì hay? | hàng ngẫu nhiên: 74.4% |
| Model đếm từ thì đọc hết cũng có tốn gì đâu? | câu cuối đoạn 5: *we report the amount of text read rather than money or time* |
| Ngưỡng chọn thế nào, có nhìn trộm phần kiểm tra không? | đoạn 4: *chosen on held-out papers* |
| Dùng model mạnh hơn thì còn đúng không? | **chưa trả lời được** |
| Ngành ngoài khoa học máy tính thì sao? | **chưa trả lời được** |

Với câu chưa trả lời được, có ba lựa chọn: làm thêm thí nghiệm, thu hẹp khẳng định, hoặc ghi vào phần giới hạn. Không nên hy vọng là không ai hỏi.

TitleFirst chọn cách thứ hai và thứ ba: ghi rõ *six computer science fields*, *our classifiers simply count words*. Nếu đây là bài nộp thật, câu hỏi về model mạnh hơn đáng để làm thêm thí nghiệm, vì nó đụng thẳng vào giá trị của bài.

!!! tip "Chọn câu hỏi nào để trả lời trước"
    Trả lời câu hỏi mà nếu để ngỏ, người đọc sẽ **không tin thông điệp chính**. Các câu hỏi còn lại có thể để ở phần giới hạn.

## Lượt 4: Cắt bớt { #luot-4 }

Bản nháp nào cũng dài hơn mức cần thiết. Hãy đặt mục tiêu cắt khoảng một phần năm số chữ. Không cắt ý, chỉ cắt chữ.

Đoạn dưới đây được dựng để minh họa. Nó gom nhiều cụm dài hay gặp vào một chỗ, nên cắt được nhiều hơn mức thường thấy.

**Trước, 72 từ:**

> It is worth noting that there have been a number of previous studies which have investigated the possibility of making use of cascades in order to reduce the amount of computation that is required. However, it should be pointed out that in all of these existing approaches, the input is always read in its entirety, regardless of whether or not the input is actually easy or difficult for the model to process.

**Sau, 30 từ:**

> Early-exit networks and cascades handle easy inputs with little computation and use more layers or a larger model only for the rest. However, every input is still read in full.

Đã cắt những gì:

| Cụm dài | Thay bằng | Lý do |
|---|---|---|
| *It is worth noting that, it should be pointed out that* | bỏ | đã viết ra thì đương nhiên là đáng nói |
| *there have been a number of previous studies which have investigated* | nói thẳng họ làm gì | người đọc cần nội dung, không cần biết là *có nghiên cứu* |
| *in order to* | *to* | cùng nghĩa |
| *the amount of computation that is required* | *computation* | phần còn lại tự hiểu |
| *in its entirety* | *in full* | ngắn hơn, dễ hơn |
| *regardless of whether or not ... easy or difficult* | *every input* | *every* đã bao gồm cả hai |

Bản sau còn **rõ hơn** bản trước, vì nói được cascade làm gì. Cắt đúng thì không mất thông tin mà thường thêm được.

**Danh sách cụm nên tìm và cắt:** *it is important to note that, in terms of, a large number of (many), due to the fact that (because), has the ability to (can), in the case of, with respect to, as a matter of fact, the process of.*

## Lượt 5: Câu chữ { #luot-5 }

Tới lượt này mới lo tiếng Anh. Đọc **thành tiếng** từng câu. Chỗ nào phải hụt hơi hoặc đọc lại thì đánh dấu.

- [ ] Câu trên 35 từ: tách, hoặc bảo đảm các vế cùng dạng.
- [ ] *This, it, they* ở đầu câu: chỉ rõ một thứ.
- [ ] Một khái niệm chỉ có **một** tên trong cả bài. TitleFirst gọi *title classifier* từ đầu tới cuối, không lúc nào đổi thành *title model* hay *first-stage predictor*.
- [ ] Từ khen: *novel, powerful, extensive*. Xóa thử, nghĩa không đổi thì bỏ hẳn.
- [ ] Các lỗi trong bảng [Lỗi tiếng Anh hay gặp](../mau-cau.md#loi-tieng-anh).

## Dùng công cụ AI khi sửa { #ai }

Các công cụ này hữu ích nếu bạn giao đúng việc và tự kiểm tra lại.

| Nên nhờ | Không nên nhờ |
|---|---|
| tìm lỗi ngữ pháp, chỗ câu khó hiểu | viết trọn introduction từ vài gạch đầu dòng |
| đóng vai người đọc và đặt câu hỏi khó | quyết định bài có gì mới |
| nói lại đoạn văn bằng một câu, để xem nó có hiểu đúng ý bạn không | tìm và ghi trích dẫn mà bạn không mở ra đọc |

Ba điều cần kiểm tra sau mỗi lần nhờ sửa:

1. **Con số và tên còn đúng không.**
2. **Mức chắc chắn có bị đẩy lên không.** *Suggests* dễ bị đổi thành *demonstrates* cho hay.
3. **Có thêm từ khen không.** *Novel, seamless, comprehensive, crucial* là những từ hay được chèn vào.

Nhiều nơi có quy định riêng về việc dùng AI khi viết bài, một số yêu cầu ghi rõ. Hãy đọc quy định của nơi bạn nộp.

## Nhờ người khác đọc { #nho-doc }

Đừng hỏi *thấy ổn không?* Câu trả lời gần như luôn là *ổn*. Hãy hỏi những câu buộc người đọc phải nhớ lại:

1. Bài này nói điều gì? Nói một câu.
2. Vì sao các cách cũ chưa đủ?
3. Chỗ nào phải đọc lại hai lần?
4. Chỗ nào chưa tin?

Nên nhờ hai loại người: một người **cùng ngành** để bắt lỗi nội dung, một người **ngoài ngành** để bắt chỗ khó hiểu. Khi họ hiểu sai, đừng giải thích bằng miệng. Người đọc thật sẽ không có bạn ngồi cạnh. Ghi lại chỗ hiểu sai rồi sửa câu đó.

Khi gửi cho người hướng dẫn, kèm theo câu thông điệp và hai ba chỗ bạn còn phân vân. Góp ý bạn nhận được sẽ đi vào đúng chỗ cần hơn.

## Khi nào thì dừng { #dung }

Có thể gửi đi khi:

- [ ] người ngoài nhóm nói lại đúng câu thông điệp;
- [ ] mọi khẳng định trỏ được tới một bảng hoặc một trích dẫn;
- [ ] bạn biết ba câu hỏi khó nhất về bài và đã trả lời hoặc ghi vào giới hạn;
- [ ] hai lần đọc gần nhất chỉ còn đổi từ, không còn đổi ý.

Sửa mãi không tự làm bài hay hơn. Khi chỉ còn đổi qua đổi lại giữa hai từ cùng nghĩa thì nên dừng.

Xem kết quả cuối cùng: [bản hoàn chỉnh của TitleFirst](ban-hoan-chinh.md).
