# Bài tập

Tám bài tập: năm bài đầu luyện từng câu, ba bài sau viết trọn phần. Bạn **không cần có đề tài nghiên cứu riêng**: hai đề tài giả định đã được cho sẵn, kèm đủ thông tin và số liệu. Bài cuối dành cho đồ án của bạn.

**Cách làm.** Viết ra giấy hoặc ra file trước, sau đó mới mở lời giải. Lời giải chỉ là một cách viết đúng trong nhiều cách, nên đừng so từng chữ. Hãy so theo các câu hỏi ở mục *Tự chấm*.

| Bài | Luyện | Nên đọc trước |
|--:|---|---|
| [1](#bai-1) | tìm khoảng trống từ một đống thông tin | [Lập luận của một paper](nhap-mon/lap-luan.md) |
| [2](#bai-2) | sửa câu quá chung | [Viết câu và đoạn](nhap-mon/viet-cau.md) |
| [3](#bai-3) | tách câu dài, nhiều thuật ngữ | [ViP-VL, câu A2](papers/vip-vl.md#a2) |
| [4](#bai-4) | nêu khoảng trống trong ba câu | [ViP-VL, đoạn 4](papers/vip-vl.md#i4) |
| [5](#bai-5) | đi từ đặc điểm tới thiết kế | [Đặc điểm 4](dac-diem.md#dac-diem-bai-toan) |
| [6](#bai-6) | viết trọn một abstract | [Khung viết, bước 2](khung-viet.md#khung-abstract) |
| [7](#bai-7) | viết trọn một introduction | [Khung viết, bước 3](khung-viet.md#khung-introduction) |
| [8](#bai-8) | viết cho đồ án của bạn | cả trang Khung viết |

## Hai đề tài cho sẵn { #de-tai }

**Cả hai là ví dụ giả định. Tên và số liệu chỉ để minh họa.**

### Đề tài A: GradeOnce { #gradeonce }

Môn lập trình có hàng trăm sinh viên, mỗi tuần nộp hàng nghìn bài. Bạn muốn làm công cụ **đọc bài nộp và viết nhận xét chỉ ra lỗi sai**.

| Thông tin | Nội dung |
|---|---|
| Đầu vào, đầu ra | bài code của sinh viên → nhận xét nói rõ sai ở đâu |
| Cách 1: chấm bằng test case | có kết quả ngay, gần như không tốn tiền. Test case do giảng viên viết tay, chỉ báo test nào hỏng, không nói vì sao |
| Cách 2: gọi một model ngôn ngữ lớn (LLM) cho từng bài | giải thích được lỗi. Tốn tiền, vì mỗi bài nộp là một lần gọi riêng, dù nhiều bài sai giống nhau |
| Điều quan sát được | với cùng một đề, phần lớn bài nộp mắc chung một vài lỗi |
| Cách của bạn | gom các bài sai giống nhau thành nhóm, mỗi nhóm chỉ hỏi LLM một lần |
| Dữ liệu | 3 nghìn bài nộp của 40 đề, có nhận xét của trợ giảng để đối chiếu |
| Nhận xét khớp với trợ giảng | test case 62%, gọi LLM từng bài 90%, GradeOnce 88%. Với test case, tính là khớp khi test bị hỏng chỉ đúng lỗi mà trợ giảng nêu |
| Số lần gọi LLM | gọi từng bài: 3 nghìn lần. GradeOnce: 240 lần, tức khoảng 6 nhóm lỗi cho mỗi đề |
| Điểm yếu | lỗi hiếm, chỉ gặp ở một hai bài |

### Đề tài B: LeafNote { #leafnote }

Nông dân chụp lá lúa bằng điện thoại để biết cây bị bệnh gì. Abstract của đề tài này đã có ở [bài sắp xếp câu](nhap-mon/lap-luan.md#tu-lam).

| Thông tin | Nội dung |
|---|---|
| Đầu vào, đầu ra | ảnh chụp lá → tên bệnh, ví dụ lá có vết hình thoi → *rice blast* (đạo ôn) |
| Vì sao cần ngay tại ruộng | mỗi bệnh trị một cách, chẩn đoán trễ thì bệnh lan |
| Cách 1: app so màu | chạy trên điện thoại, không cần mạng. Ngưỡng màu do người đặt tay, nên sai khi nắng gắt làm màu lá nhạt đi |
| Cách 2: gửi ảnh lên model lớn ở máy chủ | chính xác, kể cả khi nắng gắt. Quá nặng để chạy trên điện thoại, mà nhiều ruộng không có sóng |
| Điều quan sát được | vết bệnh chỉ chiếm một phần nhỏ của ảnh |
| Cách của bạn | quét bản ảnh thu nhỏ trước, chỉ xem kỹ những chỗ đáng nghi |
| Dữ liệu | 1 nghìn ảnh chụp ngoài ruộng |
| Nhận đúng bệnh | app so màu 58%, model máy chủ 91%, LeafNote 87% |
| Thời gian | khoảng 0.4 giây cho mỗi ảnh trên điện thoại, không cần mạng |
| Điểm yếu | ảnh chụp thiếu sáng |

## Bài 1: Tìm khoảng trống { #bai-1 }

Dùng **đề tài A**.

1. Chọn hai tính chất quan trọng nhất đối với người dùng.
2. Kẻ bảng có/không cho cách 1, cách 2 và GradeOnce.
3. Với mỗi chữ *không*, ghi nguyên nhân bằng một câu tiếng Việt có chữ *vì*.

??? tip "Gợi ý"
    Đọc lại hàng *Cách 1* và *Cách 2*. Mỗi cách có một điều được khen và một điều bị chê. Điều bị chê ở cách này có phải là điều được khen ở cách kia không?

??? success "Lời giải"
    | | Chi phí thấp | Giải thích được lỗi |
    |---|:-:|:-:|
    | Test case | có | **không** |
    | Gọi LLM từng bài | **không** | có |
    | GradeOnce | có | có |

    - Test case không giải thích được lỗi **vì** nó chỉ so kết quả chạy với đáp án viết sẵn, không đọc code.
    - Gọi LLM từng bài tốn kém **vì** mỗi bài là một lần gọi riêng, dù nhiều bài sai giống nhau.

    Để ý nguyên nhân thứ hai: *nhiều bài sai giống nhau* chính là điều quan sát được mà phương pháp sẽ dùng. Khi tìm đúng nguyên nhân, lời giải thường ở ngay bên cạnh.

**Tự chấm.** Mỗi cách có đúng một *có* và một *không* chưa? Nguyên nhân có phải là một bộ phận hoặc một bước cụ thể không? Nếu bạn chọn *độ chính xác* làm tính chất, hãy xem lại: LLM từng bài 90% và GradeOnce 88% gần nhau, nên tính chất này không tách được hai cách.

## Bài 2: Sửa câu quá chung { #bai-2 }

Năm câu dưới đây đúng ngữ pháp nhưng yếu. Với mỗi câu: nói nó yếu ở đâu, rồi viết lại. Dùng số liệu ở phần đề tài.

> **a.** With the rapid development of AI, programming education is becoming more and more important.
>
> **b.** Existing autograders have many limitations.
>
> **c.** We propose a novel and powerful system for giving feedback.
>
> **d.** Extensive experiments demonstrate the effectiveness of GradeOnce.
>
> **e.** LeafNote reduces diagnosis time, which is important, and it also uses a small copy of the photo, and this makes it better.

??? success "Lời giải câu a"
    **Yếu ở đâu:** câu này đứng đầu được cả nghìn bài khác. Không cho biết bài toán là gì.

    > Programming courses need to turn each student submission into feedback that names the mistake.

    Câu mới nói đầu vào (*student submission*) và đầu ra (*feedback that names the mistake*).

??? success "Lời giải câu b"
    **Yếu ở đâu:** không nói hạn chế nào, cũng không nói vì sao.

    > Existing autograders rely on hand-written test cases, limiting feedback to which test failed rather than why.

    *Hand-written test cases* là nguyên nhân. *Which test failed rather than why* là hạn chế.

??? success "Lời giải câu c"
    **Yếu ở đâu:** *novel* và *powerful* là lời tự khen. Bỏ đi thì câu chỉ còn *a system for giving feedback*.

    > We propose GradeOnce, a low-cost feedback system that explains mistakes.

    *Low-cost* và *explains mistakes* là hai cột trong bảng ở bài 1.

??? success "Lời giải câu d"
    **Yếu ở đâu:** không có dữ liệu, thước đo, con số, đối tượng so sánh.

    > On 3,000 submissions, feedback from GradeOnce matches a teaching assistant's in 88% of cases, against 62% for test cases and 90% for one query per submission.

??? success "Lời giải câu e"
    **Yếu ở đâu:** ba ý nối bằng *and*, không rõ ý nào là nguyên nhân. *This* chỉ cái gì? *Better* là tốt hơn về mặt nào?

    > LeafNote scans a small copy of the photo first and examines only suspicious areas in detail. This two-step scan keeps diagnosis to about 0.4 seconds per photo on a phone.

    Câu đầu nói cách làm. Câu sau bắt đầu bằng *This two-step scan*, gói lại cả câu trước, rồi nêu kết quả đo được.

## Bài 3: Tách câu dài { #bai-3 }

[Câu A2 của ViP-VL](papers/vip-vl.md#a2) dài 46 từ và có năm tên riêng. Đọc phần giảng của câu đó trước, rồi tách thành hai hoặc ba câu theo các điều kiện:

- câu đầu chỉ nêu khó khăn;
- mỗi câu có tối đa hai tên riêng;
- người đọc biết phần nào có sẵn, phần nào do bài tự làm.

??? tip "Gợi ý"
    Trả lời ba câu bằng tiếng Việt trước: *Nén mạnh thì hỏng chuyện gì? Bài sửa bằng cách nào? Bài dùng lại những gì có sẵn?* Mỗi câu trả lời là một câu tiếng Anh.

??? success "Lời giải"
    Xem [gợi ý viết lại](papers/vip-vl.md#goi-y) ở trang ViP-VL. Bản đó có ba câu: khó khăn, cách sửa, phần có sẵn. Ba tên kỹ thuật mới đã được thay bằng lời mô tả.

**Tự chấm.** Đưa cho một bạn chưa đọc paper. Bạn ấy có nói lại được *vì sao nén mạnh lại khó* không?

## Bài 4: Khoảng trống trong ba câu { #bai-4 }

Dùng lại bảng ở bài 1. Viết đúng ba câu tiếng Anh theo khuôn của [ViP-VL, đoạn 4](papers/vip-vl.md#i4):

1. *While [cách 1] ..., it ...*
2. *[Cách 2] ... but ...*
3. *This leaves a gap: ... both ... and ...*

??? success "Lời giải"
    > While test cases give instant and nearly free results, they do not explain what went wrong. Asking a language model about every submission explains mistakes but costs one query each time. This leaves a gap: large courses lack feedback that is both cheap and explanatory.

    *Explanatory* lấy từ điều thiếu ở câu 1. *Cheap* lấy từ điều thiếu ở câu 2. Câu 3 không thêm ý mới.

**Tự chấm.** Trong câu 3, gạch chân hai tính từ sau *both* và *and*. Kéo một mũi tên từ mỗi tính từ về đúng câu nêu điều thiếu. Tính từ nào không có chỗ để kéo về thì bỏ hoặc đổi.

## Bài 5: Từ đặc điểm tới thiết kế { #bai-5 }

Bài này ngắn nhưng cần nghĩ kỹ, vì bạn phải nói rõ *vì sao* phương pháp có tác dụng.

Với **từng** đề tài A và B, viết hai câu tiếng Anh:

1. Câu nêu đặc điểm: *Most ...* hoặc *Unlike ..., ...*
2. Câu nêu thiết kế: *[Tên] therefore ...*

??? success "Lời giải đề tài A"
    > Unlike essays, most programming submissions to the same assignment share a few common mistakes. GradeOnce therefore groups submissions by mistake and asks the language model once per group.

??? success "Lời giải đề tài B"
    > In most photos of a diseased leaf, the spots cover only a small area. LeafNote therefore scans a small copy of the photo first and examines only suspicious areas in detail.

**Tự chấm.** Thử thay câu 1 bằng điều ngược lại, ví dụ *mỗi bài nộp sai một kiểu khác nhau*. Nếu câu 2 không còn hợp lý, bạn đã chọn đúng đặc điểm. Nếu câu 2 vẫn đứng vững, đặc điểm đó không liên quan tới thiết kế.

## Bài 6: Viết trọn một abstract { #bai-6 }

Viết abstract cho **đề tài A** theo [bảy câu của khung](khung-viet.md#khung-abstract). Khoảng 110 tới 150 từ. Bạn đã có sẵn nhiều câu từ bài 2, 4 và 5, nhưng cần chỉnh lại để chúng nối nhau.

??? tip "Gợi ý cho từng câu"
    | Câu | Lấy thông tin ở hàng nào |
    |--:|---|
    | 1 | đầu vào, đầu ra |
    | 2 | cách 1 |
    | 3 | cách 2, nhớ nêu *because* |
    | 4 | hai cột trong bảng ở bài 1 |
    | 5 | điều quan sát được, cách của bạn |
    | 6 | nhận xét khớp với trợ giảng |
    | 7 | số lần gọi LLM, điểm yếu |

??? success "Lời giải"
    > <b class="so">1</b> Programming courses need to turn each student submission into feedback that names the mistake.
    >
    > <b class="so">2</b> Existing autograders rely on hand-written test cases, limiting feedback to which test failed rather than why.
    >
    > <b class="so">3</b> While large language models can explain mistakes, using them in large courses is expensive because every submission needs its own query.
    >
    > <b class="so">4</b> We propose GradeOnce, a low-cost feedback system that explains mistakes.
    >
    > <b class="so">5</b> GradeOnce uses the fact that most submissions to the same assignment share a few common mistakes: it groups submissions by mistake and queries the model once per group.
    >
    > <b class="so">6</b> On 3,000 submissions, its feedback matches a teaching assistant's in 88% of cases, against 62% for test cases and 90% for one query per submission.
    >
    > <b class="so">7</b> It needs 240 queries instead of 3,000, and is least accurate on mistakes that appear in only one or two submissions.

??? note "Nghĩa tiếng Việt của lời giải"
    1. Các môn lập trình cần biến mỗi bài nộp của sinh viên thành nhận xét chỉ ra lỗi sai.
    2. Công cụ chấm tự động hiện có dựa vào test case viết tay, nên chỉ cho biết test nào hỏng mà không nói vì sao.
    3. Model ngôn ngữ lớn giải thích được lỗi, nhưng dùng cho lớp đông thì tốn kém vì mỗi bài nộp cần một lần gọi riêng.
    4. Bài này đề xuất GradeOnce, hệ thống nhận xét chi phí thấp có khả năng giải thích lỗi.
    5. GradeOnce dựa vào việc phần lớn bài nộp cho cùng một đề mắc chung vài lỗi: nó gom các bài sai giống nhau và chỉ hỏi model một lần cho mỗi nhóm.
    6. Trên 3 nghìn bài nộp, nhận xét của nó khớp với trợ giảng trong 88% trường hợp, so với 62% của test case và 90% khi hỏi riêng từng bài.
    7. Nó cần 240 lần gọi thay vì 3 nghìn, và kém chính xác nhất với những lỗi chỉ gặp ở một hai bài.

??? note "Vì sao viết như vậy"
    - **Câu 2 và 3 đối xứng.** Câu 2 thiếu *why* (vì sao). Câu 3 mở bằng *can explain mistakes*, đúng điều câu 2 thiếu.
    - **Câu 3 chuẩn bị cho câu 5.** *Every submission needs its own query* là vấn đề, *once per group* là lời giải. Từ *query* được dùng lại nên người đọc ghép được hai câu.
    - **Câu 4** ghép *low-cost* (điều câu 3 thiếu) với *explains mistakes* (điều câu 2 thiếu).
    - **Câu 6** thừa nhận 88% thấp hơn 90%. **Câu 7** cho biết đổi lại được gì: số lần gọi giảm từ 3 nghìn xuống 240. Nếu bỏ câu 7, người đọc sẽ hỏi sao không gọi LLM từng bài cho xong.

**Tự chấm.** Trả lời *có* hoặc *không*:

- [ ] Câu 1 có cả đầu vào lẫn đầu ra.
- [ ] Câu 2 và 3, mỗi câu một nguyên nhân.
- [ ] Câu 3 mở bằng đúng điều câu 2 thiếu.
- [ ] Câu 4 không có *novel, powerful, advanced*.
- [ ] Câu 5 có đặc điểm trước, cách làm sau.
- [ ] Câu 6 có dữ liệu, thước đo và hai con số để so.
- [ ] Có con số về chi phí, vì câu 3 đã chê cách cũ tốn kém.

## Bài 7: Viết trọn một introduction { #bai-7 }

Viết introduction cho **đề tài B** theo [bốn đoạn của khung](khung-viet.md#khung-introduction), cộng danh sách đóng góp. Khoảng 250 tới 350 từ. Chưa cần trích dẫn, hãy ghi *(cite)* ở chỗ cần dẫn nguồn.

Nên làm từng đoạn: viết xong đoạn 1 thì mở lời giải đoạn 1, so và sửa, rồi mới sang đoạn 2.

??? success "Lời giải đoạn 1: bài toán"
    > Identifying a rice disease means turning a photo of a leaf into the name of the disease. For example, a photo of a leaf with spindle-shaped spots becomes the label “rice blast.” Farmers need this answer in the field, because each disease is treated differently and a late diagnosis lets it spread. In most photos, the disease spots cover only a small area.

    - Câu 1 định nghĩa, câu 2 cho ví dụ có cả đầu vào lẫn đầu ra.
    - Câu 3 nói vì sao cần **ngay tại ruộng**. Ý này sẽ dùng ở đoạn 3, khi bàn tới việc mất sóng.
    - Câu 4 là đặc điểm, sẽ dùng ở đoạn 4.

??? success "Lời giải đoạn 2: nhóm thứ nhất"
    > Most phone apps compare leaf colors with fixed thresholds (cite). They run without a network but depend on thresholds that someone set by hand. This dependence makes them fail in strong sunlight, where even healthy leaves look pale.

    - *Depend on* ở câu 2 trở thành *This dependence* ở câu 3.
    - Điểm mạnh *run without a network* được nêu trước. Đoạn 3 sẽ cho thấy nhóm kia thiếu đúng điều này.

??? success "Lời giải đoạn 3: nhóm thứ hai và khoảng trống"
    > Large image models are accurate in any light but are too heavy for a phone (cite). A natural workaround is to send each photo to a server. However, servers are designed for users with a stable connection. A rice field is different: only a small part of each photo matters, yet everything must run on the phone because many fields have no signal. Consequently, an app that depends on a server gives no answer there.

    - Câu 1 nêu điểm mạnh và điểm thiếu của nhóm hai.
    - Câu 2 nêu cách chữa dễ nghĩ tới nhất: *gửi ảnh lên máy chủ là xong?*
    - Câu 3 nói cách đó hợp với nơi khác, không nói nó kém.
    - Câu 4 có dạng *điều dễ, yet điều khó*. Điều dễ (chỉ một phần nhỏ của ảnh là quan trọng) sẽ dùng ở đoạn 4. Điều khó (không có sóng) giải thích câu 5.
    - Câu 5 nêu một kiểu hỏng cụ thể: *gives no answer*.

??? success "Lời giải đoạn 4: lời giải và kết quả"
    > We propose LeafNote, which examines in detail only the parts of a photo that look suspicious. To stay reliable in sunlight, we learn what disease spots look like from labelled field photos instead of setting color thresholds. To run on a phone, we scan a small copy of the photo first and zoom in only where needed. Rather than processing the whole photo at full size, LeafNote spends its computation on a few small areas. On 1,000 field photos, it names the right disease in 87% of cases, against 58% for color-based apps and 91% for a server model. Each photo takes about 0.4 seconds on a phone.

    - Câu 2 trả lời đoạn 2 (nắng gắt, ngưỡng màu). Câu 3 trả lời đoạn 3 (phải chạy trên điện thoại). Đúng thứ tự.
    - Câu 5 có dữ liệu, thước đo và hai mức để so. Câu 6 có thời gian, vì đoạn 3 đã đòi phải chạy trên điện thoại.

??? success "Lời giải danh sách đóng góp"
    > - **Small copy first:** we locate suspicious areas on a small copy of the photo, which leaves only a few areas to process at full size.
    > - **A diagnosis model that needs no network:** we run every step on the phone, so farmers get an answer without a signal.
    > - **Evaluation on 1,000 field photos:** we compare with color-based apps and a server model, and show that accuracy drops in low light.

    Mỗi gạch có tên, cách làm, và ích lợi hoặc phát hiện chính.

??? note "Nghĩa tiếng Việt của bốn đoạn"
    **Đoạn 1.** Nhận ra bệnh lúa nghĩa là biến ảnh chụp lá thành tên bệnh. Ví dụ, ảnh chiếc lá có vết hình thoi được gán nhãn "đạo ôn". Nông dân cần câu trả lời ngay tại ruộng, vì mỗi bệnh trị một cách và chẩn đoán trễ thì bệnh lan. Trong phần lớn ảnh, vết bệnh chỉ chiếm một vùng nhỏ.

    **Đoạn 2.** Phần lớn app điện thoại so màu lá với các ngưỡng cố định. Chúng chạy không cần mạng nhưng phụ thuộc vào ngưỡng do người đặt tay. Sự phụ thuộc này làm chúng sai khi nắng gắt, lúc cả lá khỏe cũng trông nhạt màu.

    **Đoạn 3.** Các model ảnh lớn chính xác trong mọi điều kiện ánh sáng nhưng quá nặng với điện thoại. Cách chữa dễ nghĩ tới nhất là gửi từng ảnh lên máy chủ. Nhưng máy chủ được làm cho người dùng có kết nối ổn định. Ruộng lúa thì khác: chỉ một phần nhỏ của mỗi ảnh là quan trọng, nhưng mọi thứ phải chạy trên điện thoại vì nhiều ruộng không có sóng. Vì vậy, app phụ thuộc vào máy chủ sẽ không trả lời được ở đó.

    **Đoạn 4.** Bài này đề xuất LeafNote, chỉ xem kỹ những phần đáng nghi của ảnh. Để vẫn đúng khi nắng gắt, công cụ học hình dạng vết bệnh từ ảnh ngoài ruộng đã gán nhãn thay vì đặt ngưỡng màu. Để chạy được trên điện thoại, nó quét bản ảnh thu nhỏ trước và chỉ phóng to chỗ cần xem. Thay vì xử lý cả ảnh ở kích thước đầy đủ, LeafNote dồn việc tính toán vào vài vùng nhỏ. Trên 1 nghìn ảnh, nó gọi đúng tên bệnh trong 87% trường hợp, so với 58% của app so màu và 91% của model máy chủ. Mỗi ảnh mất khoảng 0.4 giây trên điện thoại.

**Tự chấm.**

- [ ] Đoạn 1 có ví dụ với cả đầu vào lẫn đầu ra.
- [ ] Hạn chế ở đoạn 2 và đoạn 3 đều có nguyên nhân.
- [ ] Mỗi hạn chế nối được tới một câu ở đoạn 4.
- [ ] Đặc điểm ở câu cuối đoạn 1 được dùng ở đoạn 4.
- [ ] Đọc riêng câu đầu và câu cuối mỗi đoạn vẫn hiểu bài làm gì.

## Bài 8: Đồ án của bạn { #bai-8 }

Chọn một đồ án môn học bạn đã làm. Không cần là nghiên cứu mới: một web app, một model phân loại ảnh, một công cụ nhỏ đều được.

1. Trả lời [năm câu hỏi](khung-viet.md#nam-cau-hoi) bằng tiếng Việt.
2. Viết abstract bảy câu.
3. Tự sửa theo [bốn lượt](khung-viet.md#kiem-tra).
4. Đưa cho một bạn khác nhóm đọc và hỏi ba câu: *bài này làm việc gì, cách cũ thiếu gì, cách mới khác ở đâu?*

Nếu đó là đề tài bạn định nộp thật, hãy làm theo [mười một bước ở mục Viết bài của bạn](quy-trinh/index.md). Phần đó đi chậm hơn và có [phiếu làm việc](quy-trinh/phieu.md) để điền.

??? tip "Nếu đồ án chưa có số liệu so sánh"
    Đồ án môn học thường chỉ có kết quả của chính mình. Hãy thử một phép so đơn giản: làm cùng việc đó bằng tay, bằng công cụ miễn phí, hoặc bằng cách đơn giản nhất bạn nghĩ ra (ví dụ luôn đoán loại phổ biến nhất). Một phép so nhỏ mà thật vẫn hơn câu *our system works well*. **Không tự nghĩ ra con số.** Chưa đo thì để trống.

??? tip "Nếu không tìm ra điểm khác với cách đã có"
    Đồ án làm lại một cách có sẵn là bình thường. Khi đó đừng viết *we propose*. Viết *We implement [cách có sẵn] for [bối cảnh cụ thể] and measure [điều gì]*. Câu này trung thực và vẫn có nội dung.

## Đọc một paper mới theo cách này { #doc-paper-moi }

Mỗi paper bạn đọc cho môn học cũng là một bài luyện viết. Cách làm:

1. Chép abstract ra, đánh số từng câu, ghi nhiệm vụ của mỗi câu bên cạnh: *bài toán, cách đã có, hạn chế, đề xuất, phương pháp, kết quả*.
2. Tìm câu nêu khoảng trống. Nó có nói nguyên nhân không?
3. Kẻ bảng hai cột có/không từ các câu đó.
4. Tìm từ khóa ở phần vấn đề, xem nó có xuất hiện lại ở phần lời giải không.
5. Với introduction, đọc câu đầu và câu cuối của mỗi đoạn trước, rồi mới đọc cả đoạn.
6. Chọn một câu bạn thấy rõ ràng, viết lại thành mẫu có chỗ trống, rồi điền nội dung của mình.
