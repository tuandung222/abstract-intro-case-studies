# Paper là gì

Trang này dành cho người chưa đọc paper bao giờ. Nếu bạn đã đọc vài bài, có thể chuyển thẳng sang [Lập luận của một paper](lap-luan.md).

## Paper khác báo cáo đồ án ở đâu { #paper }

Paper (bài báo khoa học) là một bài viết báo cáo **một kết quả mới** cho những người làm cùng lĩnh vực. Điểm quan trọng nằm ở chữ *mới*: bài phải cho người đọc biết một điều mà trước đó chưa ai làm được, hoặc chưa ai biết chắc.

Bạn đã quen với báo cáo thí nghiệm hoặc báo cáo đồ án. Paper giống ở chỗ cũng có mô tả cách làm và kết quả, nhưng mục đích thì khác:

| | Báo cáo đồ án | Paper |
|---|---|---|
| Người đọc | thầy cô, người đã biết đề bài | người lạ, chưa biết bạn làm gì |
| Điều cần chứng minh | mình đã làm đúng yêu cầu | kết quả này mới và đáng tin |
| Đề bài | được giao | tự chọn, nên phải giải thích vì sao đáng làm |
| So sánh với người khác | có thể không cần | bắt buộc |

Hai dòng cuối giải thích vì sao phần mở đầu của paper khó viết. Người đọc không giao đề cho bạn. Bạn phải cho họ thấy bài toán có thật, các cách cũ chưa đủ, và cách của bạn giải quyết được.

## Một paper ra đời như thế nào { #quy-trinh }

1. **Nghiên cứu.** Nhóm tác giả tìm ra một cách làm mới và chạy thí nghiệm.
2. **Viết bài và nộp** cho một hội nghị hoặc tạp chí. Trong ngành AI, phần lớn bài được đăng ở hội nghị.
3. **Phản biện** (*peer review*). Hội nghị gửi bài cho vài người cùng ngành đọc và nhận xét. Những người này gọi là *reviewer*. Họ thường không được biết tác giả là ai.
4. **Kết quả.** Bài được nhận hoặc bị từ chối. Bài bị từ chối có thể sửa rồi nộp nơi khác.

Bốn paper trong repo này thuộc ba hội nghị:

| Tên | Lĩnh vực |
|---|---|
| **Interspeech** | xử lý tiếng nói |
| **EMNLP** | xử lý ngôn ngữ tự nhiên |
| **EACL** | xử lý ngôn ngữ tự nhiên, tổ chức ở khu vực châu Âu |

Bạn sẽ thấy chữ **Findings** đi sau tên EMNLP. Đó là tuyển tập dành cho các bài được đánh giá là làm tốt nhưng không nằm trong chương trình chính của hội nghị.

**arXiv** (đọc là "archive") là trang web nơi tác giả tự đăng bản thảo để mọi người đọc miễn phí. Bài trên arXiv có thể đã hoặc chưa qua phản biện. Repo này dùng bản trên arXiv vì ai cũng mở được.

## Các phần của một paper { #cac-phan }

Mỗi phần trả lời một câu hỏi của người đọc:

| Phần | Câu hỏi | Độ dài thường gặp |
|---|---|---|
| Title (tên bài) | Bài về cái gì? | một dòng |
| **Abstract** (tóm tắt) | Có nên đọc tiếp không? | 100-250 từ |
| **Introduction** (giới thiệu) | Vì sao bài này cần thiết? | khoảng một trang |
| Related Work | Người khác đã làm gì? | nửa trang tới một trang |
| Method | Làm như thế nào? | vài trang |
| Experiments, Results | Có bằng chứng không? | vài trang |
| Limitations | Còn thiếu gì? | một vài đoạn |
| Conclusion | Nhớ điều gì? | một đoạn |
| References | Dựa trên những bài nào? | một vài trang |
| Appendix (phụ lục) | Chi tiết để làm lại thí nghiệm? | tùy bài |

Không phải bài nào cũng có đủ. Hai bài Interspeech trong repo này không có mục Related Work riêng, nên introduction phải làm luôn việc đó. Hai introduction đó dành khoảng 30% số từ để kể công trình trước. Hai bài còn lại chỉ dành 4% và 7%.

## Abstract để làm gì { #abstract }

Abstract là đoạn tóm tắt ở đầu bài. Nó thường đứng **một mình**: trên trang arXiv, trên Google Scholar, trong danh sách bài của hội nghị. Rất nhiều người chỉ thấy tên bài và abstract rồi quyết định có mở bài ra hay không.

Vì vậy abstract phải tự đầy đủ. Người đọc chưa xem hình nào, bảng nào, vẫn phải trả lời được bốn câu:

1. Bài giải quyết việc gì?
2. Các cách trước đây thiếu gì?
3. Bài này làm gì khác?
4. Kết quả tốt đến đâu?

Một abstract thường dài khoảng 150 tới 260 từ, chừng 6 tới 12 câu. Con số này đếm trên [6 nghìn abstract gần đây](../quy-trinh/abstract.md#thuc-te) thuộc ngành khoa học máy tính.

Đây là chỗ khác với "mở bài" trong bài văn. Mở bài dẫn dắt rồi giữ lại kết luận tới cuối. Abstract thì nói luôn kết quả, dù người đọc mới ở trang đầu tiên.

## Introduction để làm gì { #introduction }

Introduction trình bày lại đúng lập luận của abstract, nhưng kỹ hơn và có giải thích. Ở abstract, bạn chỉ có chỗ để nói *cách cũ khó mở rộng*. Ở introduction, bạn phải nói *vì sao* nó khó mở rộng, và dẫn paper nào chứng minh điều đó.

| | Abstract | Introduction |
|---|---|---|
| Độ dài | 111-208 từ trong bốn bài ở đây | 374-857 từ |
| Mỗi ý | một câu | một đoạn |
| Trích dẫn paper khác | hầu như không | rất nhiều |
| Ví dụ minh họa | hiếm | nên có |
| Danh sách đóng góp | không | thường có, ở cuối |

Ví dụ thật từ bài [Streaming ITN](../papers/streaming-itn.md): việc nói rằng một nhóm phương pháp không chạy trực tiếp được chỉ chiếm **một câu** trong abstract (21 từ). Ở introduction, ý đó được chuẩn bị qua cả một đoạn bảy câu.

## Vài quy ước nên biết { #quy-uoc }

**Trích dẫn (*citation*).** Khi nhắc tới kết quả của người khác, tác giả ghi nguồn ngay trong câu. Có hai kiểu hay gặp: số trong ngoặc vuông như [3], hoặc tên và năm như (A et al., 2023), trong đó A là họ của tác giả đầu tiên. *Et al.* nghĩa là "và những người khác".

**Model và huấn luyện.** *Model* là chương trình học cách làm một việc từ rất nhiều ví dụ, thay vì được viết sẵn từng luật. Cho nó xem ví dụ để học gọi là *huấn luyện* (training). Dùng nó với dữ liệu mới gọi là *chạy* (inference). Cả bốn paper ở đây đều nói về model.

**Baseline.** Phương pháp có sẵn được đem ra so sánh. Nói "model đạt 84%" thì chưa biết cao hay thấp. Nói "model đạt 84%, baseline đạt 61%" thì biết.

**We.** Paper tiếng Anh dùng *we* kể cả khi chỉ có một tác giả.

**Viết tắt.** Lần đầu viết đầy đủ rồi để chữ viết tắt trong ngoặc: *Inverse Text Normalization (ITN)*. Từ đó về sau chỉ dùng *ITN*. Abstract và introduction được coi là hai phần riêng, nên mỗi phần giới thiệu lại từ đầu.

**To the best of our knowledge.** Nghĩa là "theo những gì nhóm tác giả biết". Cụm này đi trước các khẳng định kiểu *đây là bài đầu tiên làm việc X*, vì không ai đọc hết được mọi paper.

## Mở một paper trên arXiv { #mo-paper }

Thử với bài đầu tiên của repo: [arxiv.org/abs/2610.19492](https://arxiv.org/abs/2610.19492).

1. Trang mở ra có tên bài, tác giả và abstract. Đây là thứ đa số mọi người đọc.
2. Bên phải có hai nút: **PDF** để tải bản in, **HTML** để đọc ngay trên trình duyệt. Bản HTML dễ tra từ hơn.
3. Mã `2610.19492` cho biết bài được đăng tháng 10 năm 2026 (`26` là năm, `10` là tháng), và là bài thứ 19492 của tháng đó.
4. Chữ `v1`, `v2` là số phiên bản. Tác giả sửa bài thì phiên bản tăng lên.

## Vài hiểu lầm hay gặp { #hieu-lam }

??? question "Abstract phải viết đầu tiên, vì nó đứng đầu bài?"
    Nhiều người viết abstract **sau cùng**, hoặc viết nháp trước rồi sửa lại sau cùng. Khi đã có kết quả và introduction, bạn mới biết nên tóm tắt điều gì.

??? question "Viết khoa học thì phải dùng từ khó và câu dài?"
    Bốn bài ở đây có câu khó đọc, và đó thường là chỗ yếu của bài. Câu dễ hiểu nhất của bài Streaming ITN chỉ có 12 từ và chứa một ví dụ. Thuật ngữ thì cần, vì nó chính xác. Từ khó mà không phải thuật ngữ thì nên bỏ.

??? question "Introduction là kể lịch sử của lĩnh vực?"
    Introduction chỉ nhắc tới những công trình mà lập luận cần. Nếu bỏ một công trình ra mà lập luận vẫn nguyên vẹn, công trình đó nên nằm ở Related Work.

??? question "Phải nói phương pháp của mình tốt nhất về mọi mặt?"
    Không nên. Cả bốn bài đều có chỗ phương pháp mới thua phương pháp khác. Nói rõ thua ở đâu và vì sao thì các khẳng định còn lại mới đáng tin.

## Tiếp theo

Bạn đã biết abstract và introduction dùng để làm gì. Trang tiếp theo chỉ ra chúng gồm những ý nào: [Lập luận của một paper](lap-luan.md).
