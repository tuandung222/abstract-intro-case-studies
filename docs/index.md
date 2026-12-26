# Học viết abstract và introduction qua bốn paper

Trang web này dành cho sinh viên **chưa từng viết paper**, hoặc mới bắt đầu làm nghiên cứu và chưa biết đặt bút từ đâu. Bạn không cần có đề tài riêng, cũng không cần giỏi AI. Chỉ cần đọc được tiếng Anh ở mức cơ bản.

**Abstract** là đoạn tóm tắt ở đầu paper. **Introduction** là phần giới thiệu ngay sau đó. Người đọc thường xem hai phần này trước, rồi mới quyết định có đọc tiếp hay không. Repo này lấy bốn paper thật, đọc từng câu, và trả lời ba câu hỏi:

1. Câu này **làm nhiệm vụ gì** trong bài?
2. Nó được viết **bằng cách nào**: thứ tự ý, ngữ pháp, từ được chọn?
3. Bạn **làm theo ra sao** khi viết bài của mình?

## Học xong bạn làm được gì { #hoc-xong }

- Nhìn một abstract và nói được mỗi câu đang làm gì.
- Kẻ được bảng cho thấy đề tài của bạn khác các cách làm trước ở đâu.
- Viết được một abstract khoảng bảy câu và một introduction bốn đoạn có lập luận rõ.
- Tự tìm ra chỗ yếu trong bản nháp của mình và biết cách sửa.

## Học theo thứ tự nào { #lo-trinh }

**Bước 1. Nhập môn.** Đọc theo thứ tự, kể cả khi bạn thấy tiêu đề có vẻ quen.

1. [Paper là gì](nhap-mon/paper-la-gi.md): paper khác báo cáo đồ án ở đâu, ai đọc, gồm những phần nào.
2. [Lập luận của một paper](nhap-mon/lap-luan.md): sáu ý ghép thành một abstract. **Trang này quan trọng nhất**, các trang sau đều dựa vào nó.
3. [Viết câu và đoạn dễ theo dõi](nhap-mon/viet-cau.md): mười kỹ thuật, có câu trước và sau khi sửa.

**Bước 2. Đọc một paper thật kỹ.** Bắt đầu với [Streaming ITN](papers/streaming-itn.md). Bài này có lập luận dễ theo nhất và được giảng kỹ nhất.

**Bước 3. Tập viết.** Mở [Khung viết](khung-viet.md), rồi làm [Bài tập](bai-tap.md) từ bài 1 tới bài 6. Đề tài và số liệu đã cho sẵn. Bài 3, 4 và 5 có dẫn tới một đoạn ở trang khác, bạn chỉ cần đọc đúng đoạn đó.

**Bước 4. Đọc tiếp ba paper còn lại.** Mỗi bài có một cách viết riêng đáng học, xem bảng bên dưới. Sau đó đọc phần Tổng hợp để thấy cách viết nào lặp lại.

!!! tip "Đang cần nộp bài gấp?"
    Đọc [Lập luận của một paper](nhap-mon/lap-luan.md), làm theo [Khung viết](khung-viet.md), rồi soát bằng [Điểm cần tránh](diem-can-tranh.md). Khi thiếu câu chữ thì tra [Mẫu câu và từ vựng](mau-cau.md).

## Bốn paper { #bon-paper }

| Paper | Làm việc gì | Học được gì về cách viết |
|---|---|---|
| [Streaming ITN](papers/streaming-itn.md)<br><small>Interspeech 2026</small> | đổi *one point two dollars* thành *$1.20* ngay khi người ta đang nói | đặt hai nhóm phương pháp cạnh nhau, để người đọc thấy còn thiếu gì |
| [Text Refinement](papers/text-refinement.md)<br><small>EACL 2027</small> | sửa lỗi văn bản trong lúc văn bản còn đang được sinh ra | đặt tên cho bài toán; lấy đặc điểm của bài toán làm lý do cho lời giải |
| [ViP-VL](papers/vip-vl.md)<br><small>Interspeech 2026</small> | công bố một model tiếng nói cho tiếng Việt | nêu điều còn thiếu trong đúng ba câu |
| [EDWARD-NMT](papers/edward-nmt.md)<br><small>EMNLP 2026 Findings</small> | model dịch cắt được thành nhiều cỡ | mỗi vấn đề một lời giải, theo đúng thứ tự |

Bốn bài có một số tác giả chung, nên nhiều cách lập luận lặp lại từ bài này sang bài khác. Nhờ vậy bạn dễ thấy cùng một cách viết được dùng cho những bài toán khác nhau.

**Không hiểu kỹ thuật thì sao?** Mỗi trang paper mở đầu bằng mục *Hiểu nhanh bài toán*, giải thích vừa đủ để theo câu văn. Từ nào có gạch chấm bên dưới thì rê chuột vào để xem nghĩa. Danh sách đầy đủ ở trang [Tra thuật ngữ](thuat-ngu.md).

## Cách đọc một trang phân tích { #cach-doc }

**Ký hiệu câu.** Chữ cái cho biết phần nào, con số cho biết câu nào:

- **A3** là câu thứ 3 của **a**bstract.
- **I2.5** là đoạn 2, câu 5 của **i**ntroduction.

**Với abstract,** câu gốc được trích nguyên văn, chỗ ==tô vàng== là phần cần chú ý. Bên dưới mỗi câu là ba mục đầu trong bảng. Câu nào nên làm theo thì có thêm hai mục cuối:

| Mục | Cho bạn biết |
|---|---|
| **Câu này nói gì** | ý của câu bằng tiếng Việt thông thường |
| **Nhiệm vụ** | câu này góp gì vào lập luận |
| **Viết như thế nào** | giải thích từng lựa chọn: thứ tự, ngữ pháp, từ ngữ |
| <span class="mau">Mẫu</span> | cấu trúc câu, có chỗ trống để bạn điền |
| <span class="mau ap">Áp dụng</span> | mẫu đó điền thử với một đề tài giả định |

**Với introduction,** repo không chép lại bản gốc. Mỗi câu có một dòng tóm tắt tiếng Việt, và nút **Mở bản gốc tại đây** hiện đoạn tương ứng từ arXiv. Nên bấm nút này và đọc song song.

**Biểu đồ độ dài câu.** Mỗi cột là một câu, số trên cột là số từ. <span class="key key-short"></span> câu ngắn, tới 12 từ. <span class="key key-mid"></span> câu vừa, 13-34 từ. <span class="key key-long"></span> câu dài, từ 35 từ. Nhìn biểu đồ, bạn biết ngay chỗ nào có thể khó đọc.

**Con số.** Phần tiếng Việt viết số thập phân bằng dấu chấm, giống trong paper: *13.76%*. Số hàng nghìn viết bằng chữ: *17 nghìn giờ*.

**Nên vừa đọc vừa làm:** với mỗi câu, tự trả lời *câu này để làm gì?* trước khi đọc phần giảng.

## Lưu ý { #luu-y }

- Khi trang này nói một cách viết có tác dụng gì, đó là nhận xét rút ra khi đọc. Nhận xét này chưa được kiểm chứng bằng khảo sát, và các tác giả paper có thể nghĩ khác.
- Viết theo cấu trúc này giúp bài rõ hơn. Nó không thay được ý tưởng và thí nghiệm, và không bảo đảm bài được nhận.
- Mỗi ngành, mỗi hội nghị có thói quen riêng. Bốn bài ở đây thuộc lĩnh vực tiếng nói và ngôn ngữ. Khi viết cho nơi khác, hãy đọc thêm vài bài đã đăng ở đó.
- *LiveMinutes, LeafNote, GradeOnce, MeetVi* là đề tài giả định, dùng để làm ví dụ.

Tên đầy đủ, tác giả và giấy phép của từng bài: [Nguồn và bản quyền](nguon.md).
