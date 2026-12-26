# Đề tài thứ hai

TitleFirst chỉ là một loại đề tài. Trang này đi lại toàn bộ quy trình với một đề tài khác hẳn: hình ảnh thay vì chữ, [áp dụng vào nơi mới](../loai-bai/noi-moi.md) thay vì tăng hiệu quả, và kết quả không đẹp ở mọi chỗ. Đọc trang này khi đề tài của bạn không giống TitleFirst và bạn chưa biết phải đổi những gì.

**HelmetCount là đề tài giả định, số liệu chỉ để minh họa.** Các công trình trước ghi bằng chữ cái (A et al., B et al.) cũng không có thật.

## Những gì đã có { #da-co }

Việc cần làm: đếm xe máy trong ảnh camera giao thông. Có sẵn một model phát hiện vật thể đã học trên ảnh thường. Đem ra giao lộ thì nó đếm sai nhiều. Nhóm làm đề tài sửa hai chỗ:

1. **Điểm chấm ở mũ bảo hiểm.** Cho model học thêm 800 ảnh, trong đó mỗi xe được đánh dấu bằng một điểm trên mũ thay vì một khung bao quanh cả xe.
2. **Đổi cách đếm khi đông.** Khi ít xe thì đếm từng xe. Khi đông thì ước lượng mật độ (bao nhiêu xe trên một vùng ảnh).

| Mức đếm sai trung bình, càng thấp càng tốt | |
|---|--:|
| Model có sẵn | 31% |
| Chỉ thêm (1) | 17% |
| Chỉ thêm (2) | 24% |
| **Cả hai: HelmetCount** | **12%** |

| Theo nhóm ảnh | Model có sẵn | HelmetCount |
|---|--:|--:|
| Ít xe (dưới 15) | 6% | 6% |
| Đông xe (trên 40) | 48% | 16% |
| Buổi tối | chưa đo riêng | 22% |

Các số khác: 1200 ảnh kiểm tra từ 6 giao lộ. Tốc độ 9 ảnh mỗi giây, model có sẵn 11 ảnh. Chấm một điểm mất 4 giây, vẽ một khung mất 11 giây. Chưa thử ở thành phố khác.

## Bước 1: Thông điệp { #thong-diep }

**Lần thử 1**

> Đề tài đếm xe máy bằng học sâu, sai số 12%.

*Vướng:* là việc đã làm kèm một con số. Không biết 12% là tốt hay dở, cũng không biết học được điều gì.

**Lần thử 2**

> HelmetCount giảm sai số từ 31% xuống 12% nhờ hai cải tiến.

*Tốt hơn, còn vướng:* chưa nói **vì sao** model có sẵn lại sai. Nhìn bảng thứ hai: ảnh ít xe nó sai 6%, ảnh đông nó sai 48%. Vấn đề không nằm ở *xe máy*, mà ở **đông**.

**Lần thử 3**

> Model có sẵn chỉ sai nhiều khi xe đông và che nhau. Vì vậy, nếu dạy nó nhìn mũ bảo hiểm (phần thường không bị che) và đổi cách đếm khi quá đông, thì sai số giảm từ 31% xuống 12%, với cái giá là chậm hơn một chút.

*Đạt.* Bỏ chữ *xe máy* đi, câu vẫn có ích cho người đếm người trong đám đông hay đếm trái cây trên cây.

**Loại bài.** Hỏi theo [bảng chọn loại](../loai-bai/index.md#chon): cách làm đã có, đem sang loại ảnh khác. Vậy là *áp dụng vào nơi mới*.

## Bước 2: Gom công trình trước { #gom-nhom }

**Lần thử 1, gom theo kỹ thuật:** nhóm khoanh từng vật thể, nhóm ước lượng mật độ. HelmetCount dùng **cả hai**, nên nằm lọt vào cả hai nhóm. Bảng này không cho thấy nó khác gì.

**Lần thử 2, gom theo điều kiện mỗi cách cần:**

| Nhóm | Cần điều kiện gì | Giao lộ có đủ không |
|---|---|---|
| Khoanh từng vật thể (A et al.; B et al.) | thấy được phần lớn mỗi vật | chỉ khi vắng |
| Ước lượng mật độ (C et al.) | cảnh đủ đông | chỉ khi đông |

*Đạt.* Cột cuối cho thấy ngay: **không cách nào dùng được suốt ngày**, vì cùng một giao lộ lúc đông lúc vắng.

## Bước 3: Khoảng trống { #khoang-trong }

Chọn [kiểu 2, giả định không còn đúng](khoang-trong.md#gia-dinh), vì cách cũ tốt ở nơi khác và hỏng ở đây.

> **Viết thử:** No previous work has counted motorbikes at Vietnamese junctions.

*Vướng:* có thể đúng, nhưng người đọc sẽ hỏi *thì sao, xe máy khác gì ô tô?*

> **Viết lại:** Detectors trained on ordinary photos assume that most of each vehicle is visible, but at a crowded junction motorbikes hide one another.

Câu này không nhắc tới Việt Nam. Người ở bất kỳ thành phố nào có giao lộ đông đều thấy nó nói về mình.

## Bước 4: Kiểm tra khẳng định { #khang-dinh }

| Câu định viết | Bằng chứng | Quyết định |
|---|---|---|
| The two changes contribute 14 and 7 points. | dùng riêng thì giảm 14 và 7, cộng là 21, mà cả hai chỉ giảm 19 | **Sửa:** nêu kết quả khi dùng riêng, xem [vì sao không khớp](../loai-bai/noi-moi.md#cong-khong-khop) |
| Helmet points work better than boxes. | chưa huấn luyện thử với khung trong cùng số giờ gán nhãn | **Bỏ.** Chỉ viết *take 4 seconds instead of 11* |
| Helmets are never hidden. | chưa đo | **Sửa:** *usually stays visible* |
| HelmetCount runs in real time. | 9 ảnh mỗi giây, chậm hơn bản cũ | **Bỏ**, nói thẳng tốc độ |
| It is accurate in all conditions. | buổi tối còn sai 22% | **Bỏ**, đưa buổi tối vào giới hạn |
| It improves counting in crowded images without harming the others. | 48% xuống 16%; ảnh ít xe vẫn 6% | **Giữ**, kèm số |

Ở dòng thứ hai, bảng cho thấy một thí nghiệm nên làm thêm: lấy số giờ đã dùng để chấm điểm, đem vẽ khung, rồi so hai model. Chưa làm thì chưa được nói.

## Bước 5: Abstract { #abstract }

Dùng [khung nơi mới](../loai-bai/noi-moi.md#khung), không dùng bảy câu của TitleFirst. Khác biệt lớn nhất là câu 2 và câu 3: thay vì so hai nhóm phương pháp, chúng nói **điều kiện nào hỏng** và **hỏng tới mức nào**.

| Câu | Nhiệm vụ | Viết thử | Vướng ở đâu |
|--:|---|---|---|
| 1 | bài toán | Traffic is a serious problem in big cities. | đặt vào đâu cũng được, chưa có đầu vào, đầu ra |
| 2 | điều kiện bị hỏng | Existing detectors are not suitable for motorbikes. | *not suitable* vì sao? |
| 3 | hỏng tới mức nào | Their accuracy is low. | thấp bao nhiêu, ở ảnh nào? |
| 4 | cách làm | We propose a point-supervised density-aware counting framework. | bốn thuật ngữ liền nhau |
| 5 | kết quả | HelmetCount achieves an error of 12%. | số đứng một mình |
| 6 | lợi ích phụ | Our labels are also better. | mạnh hơn bằng chứng |
| 7 | giới hạn | More experiments are needed. | thí nghiệm nào? |

Sau khi sửa:

> **HelmetCount: Counting Motorbikes When They Hide One Another**
>
> <b class="so">1</b> Counting the motorbikes in a traffic camera image helps a city decide how long each light should stay green. <b class="so">2</b> Detectors trained on ordinary photos can do this when most of each vehicle is visible, but at a crowded junction motorbikes hide one another. <b class="so">3</b> As a result, a detector that miscounts by only 6% in images with few motorbikes is wrong by 48% in crowded ones. <b class="so">4</b> We present HelmetCount, which adapts the detector in two ways: it learns from images where each motorbike is marked by one point on the rider's helmet, and it estimates density instead of counting single vehicles when the scene is crowded. <b class="so">5</b> On 1,200 images from six junctions, HelmetCount lowers the average error from 31% to 12%; the helmet points alone reach 17%, and the switch to density alone reaches 24%. <b class="so">6</b> A helmet point also takes 4 seconds to mark, against 11 for a box. <b class="so">7</b> The error is still 22% in the evening, and we have not tested other cities.

??? note "Nghĩa tiếng Việt"
    1. Đếm xe máy trong ảnh camera giao thông giúp thành phố quyết định đèn xanh nên kéo dài bao lâu.
    2. Các model phát hiện vật thể học từ ảnh thường làm được việc này khi thấy phần lớn mỗi chiếc xe, nhưng ở giao lộ đông, xe máy che khuất nhau.
    3. Vì vậy, một model chỉ đếm sai 6% ở ảnh ít xe lại sai tới 48% ở ảnh đông.
    4. Bài này giới thiệu HelmetCount, sửa model theo hai cách: cho nó học từ ảnh mà mỗi xe được đánh dấu bằng một điểm trên mũ bảo hiểm, và ước lượng mật độ thay vì đếm từng xe khi cảnh đông.
    5. Trên 1200 ảnh từ sáu giao lộ, HelmetCount giảm sai số trung bình từ 31% xuống 12%; chỉ dùng điểm trên mũ thì còn 17%, chỉ dùng cách đổi sang mật độ thì còn 24%.
    6. Chấm một điểm trên mũ cũng chỉ mất 4 giây, so với 11 giây để vẽ một khung.
    7. Sai số vẫn là 22% vào buổi tối, và phương pháp chưa được thử ở thành phố khác.

**So với abstract của TitleFirst:**

| | TitleFirst | HelmetCount |
|---|---|---|
| Trước phương pháp là | một **quan sát** về dữ liệu | một **kiểu hỏng** của cách cũ, có số |
| Câu kết quả so với | hai cách ở hai đầu | bản gốc, và từng thay đổi khi dùng riêng |
| Phép so ở cùng chi phí | mở abstract ngẫu nhiên | **còn thiếu:** vẽ khung trong cùng số giờ gán nhãn |
| Số giới hạn | một | hai, vì cả hai đều khiến người ta dùng sai |

Tốc độ chậm hơn (9 so với 11 ảnh mỗi giây) không vào abstract. Camera giao thông không cần đếm chín lần mỗi giây, nên thiếu thông tin này không ai dùng sai. Nó sẽ có mặt ở introduction.

## Bước 6: Dàn ý { #dan-y }

Theo dạng [*Nơi mới*](dan-y.md#nam-dang):

| Đoạn | Nhận định |
|--:|---|
| 1 | nơi cần đếm nhất cũng là nơi khó đếm nhất |
| 2 | mỗi cách đếm cần một điều kiện mà giao lộ chỉ có một phần thời gian |
| 3 | khi đông, model hỏng theo hai cách |
| 4 | mỗi cách hỏng có một thay đổi tương ứng |
| 5 | hai thay đổi giúp nhiều nhất ở ảnh đông, không làm hại ảnh vắng |

Chèn từ nối thử: nơi cần nhất cũng khó nhất, **vì** mỗi cách đếm cần một điều kiện mà ở đó lúc có lúc không. **Cụ thể**, khi đông thì hỏng theo hai cách. **Vì vậy** cần hai thay đổi, **và nhờ đó** sai số giảm nhiều nhất ở ảnh đông.

## Bước 7 tới 10: Introduction { #introduction }

=== "Đọc liền"

    > Traffic engineers count the vehicles waiting at a junction to decide how long each light should stay green (E et al., 2020). The task turns a camera image into a number: an image taken at a red light in the rush hour, for example, may contain 45 motorbikes. In such an image, the motorbikes stop so close together that many of them are partly hidden. The junctions that most need counting are therefore the hardest to count.
    >
    > How should partly hidden vehicles be counted? Existing methods fall into two groups, and each needs a condition that a junction meets only part of the time. Detectors find each vehicle and count the results (A et al., 2021; B et al., 2023). They also show where every vehicle is, but they need to see most of it, which is possible only when traffic is light. Density methods estimate how many objects an area contains without separating them (C et al., 2022). They were designed for dense crowds, and in a nearly empty scene a small error in density becomes a large error in the count. The same junction, however, can be empty at noon and full at five o'clock.
    >
    > At a crowded junction, a detector fails in two ways. First, the boxes around neighboring motorbikes overlap so much that the detector takes them for one vehicle and keeps a single box. Second, when the scene is dense enough, single motorbikes can no longer be told apart at all. On our images, a detector trained on ordinary photos miscounts by 6% when there are fewer than 15 motorbikes, but by 48% when there are more than 40.
    >
    > We present HelmetCount, which makes one change for each of these problems. To separate overlapping motorbikes, we mark each one by a single point on the rider's helmet, which usually stays visible, and train the detector further on 800 images marked in this way. A point takes 4 seconds to mark, against 11 for a box. When the scene is too dense to separate motorbikes, HelmetCount estimates density instead. A first rough count decides which of the two is used.
    >
    > We test HelmetCount on 1,200 images from six junctions. It lowers the average error from 31% to 12%. Used alone, the helmet points reach 17% and the switch to density reaches 24%, so the two changes partly fix the same mistakes. The improvement is largest in crowded images, where the error falls from 48% to 16%; in images with few motorbikes it stays at 6%. HelmetCount processes 9 images per second, against 11 for the original detector. Its error is still 22% in the evening, and we have not tested it in other cities or compared helmet points with boxes drawn in the same labeling time.
    >
    > Our contributions are as follows:
    >
    > - **A diagnosis.** We show that a detector trained on ordinary photos fails mainly when a junction is crowded: its error is 6% in light traffic and 48% in dense traffic.
    > - **Two adaptations.** We propose helmet points, which are quick to mark, and a switch to density estimation, which is used only when the scene is crowded.
    > - **An evaluation.** On 1,200 images from six junctions, we measure each change alone and both together, and report where errors remain.

=== "Từng đoạn làm gì"

    **Đoạn 1.** Người cần việc này, đầu vào, đầu ra, một ví dụ có số. Câu cuối là nhận định của đoạn. Câu về kỹ sư giao thông có trích dẫn, vì đó là điều người viết không tự biết được.

    **Đoạn 2.** Mở bằng câu hỏi như TitleFirst, nhưng tiêu chí gom nhóm khác: *mỗi cách cần điều kiện gì*. Mỗi nhóm có phần được (*also show where every vehicle is*) và điều kiện của nó. Câu cuối cho thấy vì sao không thể chọn một cách cho cả ngày.

    **Đoạn 3.** Đoạn riêng của loại *nơi mới*. Một nguyên nhân (đông) được tách thành **hai hậu quả**, đánh số *First, Second*. Nhờ vậy đoạn 4 có hai chỗ để gắn hai thay đổi. Câu cuối đưa số cho thấy vấn đề nằm ở lúc đông, không phải ở xe máy.

    **Đoạn 4.** Mỗi thay đổi bắt đầu bằng vấn đề nó giải quyết: *To separate overlapping motorbikes*, *When the scene is too dense*. Đúng thứ tự của đoạn 3. *Usually stays visible* giữ đúng mức chắc chắn đã chọn ở bước 4.

    **Đoạn 5.** Kết quả chung, từng phần, ảnh đông và ảnh vắng, rồi cái giá và ba điều chưa làm được. *So the two changes partly fix the same mistakes* giải thích trước vì sao hai con số không cộng khớp.

    **Đóng góp.** Gạch đầu là một chẩn đoán: người không làm về xe máy cũng dùng được.

=== "Nghĩa tiếng Việt"

    **Đoạn 1.** Kỹ sư giao thông đếm số xe đang chờ ở giao lộ để quyết định đèn xanh nên kéo dài bao lâu. Việc này biến một ảnh camera thành một con số: ví dụ, ảnh chụp lúc đèn đỏ giờ cao điểm có thể có 45 xe máy. Trong ảnh như vậy, xe dừng sát nhau tới mức nhiều xe bị che một phần. Vì vậy, những giao lộ cần đếm nhất cũng là những nơi khó đếm nhất.

    **Đoạn 2.** Nên đếm những xe bị che một phần thế nào? Các phương pháp đã có chia làm hai nhóm, mỗi nhóm cần một điều kiện mà giao lộ chỉ đáp ứng được một phần thời gian. Model phát hiện vật thể tìm từng xe rồi đếm. Chúng còn cho biết vị trí từng xe, nhưng phải thấy được phần lớn chiếc xe, điều chỉ có khi đường vắng. Các phương pháp mật độ ước lượng số vật trong một vùng mà không tách riêng từng vật. Chúng được làm cho đám đông dày, còn ở cảnh gần như trống, một sai lệch nhỏ về mật độ thành sai lệch lớn khi đếm. Trong khi đó, cùng một giao lộ có thể trống vào buổi trưa và kín xe lúc năm giờ.

    **Đoạn 3.** Ở giao lộ đông, model phát hiện vật thể hỏng theo hai cách. Thứ nhất, khung của các xe cạnh nhau chồng lên nhau nhiều tới mức model tưởng là một xe và chỉ giữ lại một khung. Thứ hai, khi quá đông, không còn tách được từng xe nữa. Trên bộ ảnh này, một model học từ ảnh thường đếm sai 6% khi có dưới 15 xe, nhưng sai 48% khi có trên 40 xe.

    **Đoạn 4.** Bài này giới thiệu HelmetCount, mỗi vấn đề có một thay đổi tương ứng. Để tách các xe chồng lên nhau, mỗi xe được đánh dấu bằng một điểm trên mũ bảo hiểm, phần thường vẫn nhìn thấy được, rồi model học thêm từ 800 ảnh đánh dấu như vậy. Chấm một điểm mất 4 giây, so với 11 giây vẽ một khung. Khi cảnh quá đông để tách từng xe, HelmetCount chuyển sang ước lượng mật độ. Một lần đếm sơ bộ quyết định dùng cách nào.

    **Đoạn 5.** HelmetCount được thử trên 1200 ảnh từ sáu giao lộ. Nó giảm sai số trung bình từ 31% xuống 12%. Dùng riêng, điểm trên mũ đạt 17% và cách chuyển sang mật độ đạt 24%, tức là hai thay đổi có sửa trùng một số lỗi. Mức cải thiện lớn nhất ở ảnh đông, nơi sai số giảm từ 48% xuống 16%; ở ảnh ít xe, sai số vẫn là 6%. HelmetCount xử lý 9 ảnh mỗi giây, so với 11 ảnh của model gốc. Sai số buổi tối vẫn là 22%, và phương pháp chưa được thử ở thành phố khác, cũng chưa được so với cách vẽ khung trong cùng thời gian gán nhãn.

    **Đóng góp.** Một chẩn đoán: model học từ ảnh thường hỏng chủ yếu khi giao lộ đông, sai 6% khi vắng và 48% khi đông. Hai thay đổi: điểm trên mũ, chấm nhanh; và cách chuyển sang ước lượng mật độ, chỉ dùng khi đông. Một đánh giá: trên 1200 ảnh từ sáu giao lộ, đo từng thay đổi riêng và cả hai cùng lúc, và cho biết còn sai ở đâu.

## Bước 11: Câu hỏi khó { #cau-hoi-kho }

| Câu hỏi | Trả lời |
|---|---|
| Có thật là do đông, hay do ảnh đông thường chụp lúc trời tối? | **chưa trả lời được.** Cần so ảnh đông và ảnh vắng chụp cùng giờ |
| Chấm mũ tốt hơn vẽ khung, hay chỉ vì có thêm 800 ảnh? | **chưa trả lời được**, đã ghi ở cuối đoạn 5 |
| Người không đội mũ thì sao? | nên thêm vào phần thí nghiệm |
| Vì sao không luôn dùng mật độ? | đoạn 2 đã trả lời |

Câu hỏi đầu tiên đụng thẳng vào thông điệp chính. Nếu đây là đề tài thật, nên trả lời nó **trước khi nộp**, vì chỉ cần chia lại số liệu đã có.

## Khi đổi sang đề tài của bạn { #doi-de-tai }

So hai đề tài mẫu, bạn thấy cái gì giữ nguyên và cái gì phải thay:

| Luôn giữ | Thay theo đề tài |
|---|---|
| thứ tự làm việc: thông điệp → công trình trước → khoảng trống → khẳng định → abstract → introduction | số câu và nhiệm vụ từng câu trong abstract |
| mỗi khẳng định trỏ tới một con số | những phép so cần có |
| nêu vấn đề nào thì giải quyết vấn đề đó, đúng thứ tự | tiêu chí gom nhóm công trình trước |
| nói rõ cái mất và giới hạn | số đoạn và nhận định của từng đoạn |
| viết thử, tìm chỗ vướng, viết lại | câu mở đầu |

Nếu đề tài của bạn thuộc loại khác nữa, hãy mở [khung của loại đó](../loai-bai/index.md) và làm như trang này: lấy danh sách câu trong khung, viết thử từng câu, rồi sửa.
