# Từ kết quả tới bài viết

Paper đã đăng cho bạn thấy bản cuối cùng. Nó không cho thấy những câu bị bỏ, những con số bị để lại, và vì sao. Đọc nhiều paper hay mà vẫn không tự viết được, có thể là vì thiếu đúng phần này.

Bốn trang ở đây thử dựng lại phần đó. Mỗi trang đặt bạn vào một **tình huống giả tưởng**: bạn vừa chạy xong thí nghiệm, trên bàn chỉ có mấy bảng số và một trang ghi chú lộn xộn. Từ đó, làm sao viết ra được một abstract và introduction dễ đọc như bản đã đăng?

!!! note "Thật tới đâu, giả tới đâu"
    **Thật:** các con số và các câu abstract, lấy từ bốn paper.
    **Giả tưởng:** câu chuyện *bạn vừa làm ra kết quả này*, các bản nháp, và thứ tự suy nghĩ. Repo này dựng lại chúng bằng cách đối chiếu bảng kết quả với bản đã đăng. Chỉ nhóm tác giả mới biết họ thật sự đã nghĩ gì.

## Bốn tình huống { #bon-tinh-huong }

| Trong tay bạn có | Khó ở chỗ | Tình huống |
|---|---|---|
| một hệ thống chạy trực tiếp, sai ít bằng nửa cách đang dùng, nhưng vẫn kém cách đọc hết câu | hơn người này, thua người kia, vậy khoe gì? | [**1. Streaming ITN**](streaming-itn.md) |
| một model hơn hẳn mọi đối thủ, nhưng bài trước của chính bạn đã lấp mất khoảng trống | lấy lý do gì để viết thêm một bài? | [**2. Text Refinement**](text-refinement.md) |
| một model tiếng Việt tốt nhất tính trung bình, chỉ đứng đầu một trong năm bộ kiểm tra | được nói *tốt nhất* tới đâu? | [**3. ViP-VL**](vip-vl.md) |
| một model dịch cắt được thành bốn cỡ, có bốn thành phần, thành phần nào cũng muốn khoe | kể gì, bỏ gì? | [**4. EDWARD-NMT**](edward-nmt.md) |

**Cách học.** Với mỗi paper:

1. Đọc trang *Đọc kỹ từng câu* trước, để hiểu bài toán và biết bản đã đăng viết gì. Bắt đầu với [Streaming ITN](../papers/streaming-itn.md).
2. Gấp trang đó lại rồi mở tình huống. Trang mở đầu bằng cuốn sổ kết quả và một câu *Thử trước khi đọc tiếp*. Dừng ở đó mười phút và viết ra lựa chọn của bạn.
3. Đọc tiếp và so hai bên.

Ở bước 2, bạn đã biết bản đã đăng nói gì. Đừng cố nhớ lại câu chữ. Hãy tìm **lý do**: dòng nào trong sổ dẫn tới lựa chọn đó, dòng nào bị để lại, vì sao.

Làm lần lượt từ tình huống 1, trang được giảng kỹ nhất.

## Bảy câu hỏi dùng cho cả bốn bài { #cau-hoi }

Bốn bài khác nhau về kỹ thuật, nhưng đi qua cùng những câu hỏi. Đây cũng là danh sách bạn dùng được cho bài của mình:

| | Câu hỏi | Trả lời xong bạn có | Thường thành câu nào trong abstract |
|---|---|---|---|
| 1 | Kết quả nào khiến người đọc hỏi *làm cách nào?*, thay vì *rồi sao?* | tin chính | câu đề xuất |
| 2 | Người đọc đã biết việc này là gì chưa? Ví dụ ngắn nhất là gì? | chỗ bắt đầu | câu mở đầu |
| 3 | Người đọc sẽ bảo *sao không dùng cái đã có?* Cái đã có là những cái nào? | các nhóm để so | một hoặc hai câu về cách cũ |
| 4 | **Vì sao** những cái đó chưa được? Hỏi hai lần. | nguyên nhân | nằm trong chính các câu về cách cũ |
| 5 | Bài toán của mình có đặc điểm gì khiến cách cũ hỏng mà cách mới lại chạy tốt? | ý tưởng của phương pháp | câu nói phương pháp làm gì |
| 6 | Dòng nào trong sổ không đẹp? Nó cấm mình viết câu nào? | mức độ của từng khẳng định | câu kết quả, và câu giới hạn nếu có |
| 7 | Bỏ điều này đi thì tin chính có mất gì không? | thứ được giữ, thứ để lại phía sau | độ dài của cả abstract |

Để ý rằng **chưa câu nào nói về câu chữ**. Theo cách dựng lại này, phần lớn sự dễ đọc đã được quyết định trước khi viết câu đầu tiên.

## Thử với một đề tài khác hẳn { #thu }

Bốn bài đều về ngôn ngữ và tiếng nói, kết quả đều đẹp. Đề tài của bạn có thể khác, kết quả chỉ vừa phải. Bảy câu hỏi vẫn dùng được. Ví dụ dưới đây là đề tài và số liệu **tự đặt ra**: tìm chỗ trống trong bãi giữ xe máy bằng camera có sẵn.

> **Trong sổ:** model nhỏ chạy trên một máy tính bỏ túi, đúng 91% trên 2 nghìn ảnh ban ngày. Model lớn cần GPU, đúng 94%. Ban đêm model nhỏ chỉ còn 80%.

| | Trả lời |
|---|---|
| 1 | *Đúng 91%* thì người đọc hỏi *rồi sao?*, vì có model 94% rồi. *Kém model lớn 3 điểm mà không cần GPU* thì họ hỏi *làm cách nào?* Chọn câu sau. |
| 2 | Ai gửi xe cũng biết. Một câu là đủ. |
| 3 | Cảm biến gắn dưới đất, và model nhận diện cỡ lớn. |
| 4 | Cảm biến thì đắt, vì mỗi chỗ đậu phải gắn một cái. Model lớn cần GPU, vì mỗi giây lại xem lại toàn bộ ảnh. |
| 5 | Camera bãi xe **đứng yên**, nên từ giây này sang giây khác hầu như cả ảnh giữ nguyên. Vậy chỉ cần xem lại chỗ đậu nào vừa thay đổi. |
| 6 | Ban đêm còn 80%, nên không được viết *works at any time of day*. |
| 7 | Tên thư viện, số vòng huấn luyện, kiểu máy tính: bỏ. Con số ban đêm: giữ, vì người định dùng cần biết. |

> Finding a free space in a crowded motorbike lot takes time. Ground sensors are accurate, but every space needs its own sensor. Large vision models can use existing cameras, but they process the whole image every second and need a GPU. Because a parking camera does not move, most of the image stays the same. Our system therefore runs a small model only on the spaces that have just changed. On 2,000 daytime images, it reaches 91% accuracy without a GPU, compared with 94% for a large model. At night, its accuracy drops to 80%.

Kết quả vừa phải vẫn viết được bài rõ ràng, miễn là bạn nói đúng **được gì và đổi lấy gì**. Nếu trả lời câu 1 mãi mà tin nào cũng chỉ gợi ra *rồi sao?*, có thể vấn đề nằm ở kết quả, chưa phải ở câu chữ. Khi đó nên quay lại [bước 1](../quy-trinh/thong-diep.md) trước khi viết.

## Bốn bài giống nhau ở đâu { #giong-nhau }

!!! tip "Nên đọc phần này sau khi xong ít nhất một tình huống"

### Tin chính không phải là con số đẹp nhất { #tin-chinh }

| Bài | Con số dễ chọn nhầm | Vì sao chưa đủ | Tin chính của bản đã đăng |
|---|---|---|---|
| Streaming ITN | nhanh gấp 3.4 lần | so với chính mình | vừa chạy trực tiếp, vừa tự học từ dữ liệu |
| Text Refinement | sai ít hơn wait-k gần năm lần | người đọc nghi bạn chạy họ chưa đúng | cách cũ được làm cho việc khác, và lệch ở đâu |
| ViP-VL | sai trung bình 13.76% | hơn người đứng nhì có 0.33 điểm | một model tiếng Việt vừa nhẹ vừa công khai |
| EDWARD-NMT | hơn 0.62 BLEU | rất nhiều bài có câu giống vậy | huấn luyện một lần, có nhiều cỡ |

Con số cho biết **bao nhiêu**. Tin chính cho biết **có gì mới**.

### Nguyên nhân được viết ra, không chỉ thứ hạng { #nguyen-nhan }

Cả bốn bài đều đi thêm một bước sau câu *cách kia kém hơn*:

| Bài | Cách cũ chưa được | **Vì** |
|---|---|---|
| Streaming ITN | khó đem sang ngôn ngữ khác; không chạy trực tiếp được | luật viết tay; mỗi chữ viết ra phải nhìn lại cả câu |
| Text Refinement | viết quá sớm, sai nội dung | số chữ vào và ra lệch nhau, mà lịch chờ thì cố định |
| ViP-VL | nén mạnh thì kém đi | phần bị che không khớp với phần mỗi khung nhìn thấy |
| EDWARD-NMT | khó chạy trên máy yếu | bộ nhớ và lượng tính đều cố định từ lúc huấn luyện |

Nguyên nhân làm hai việc. Nó khiến lời phê bình công bằng, vì nói rõ cách cũ hợp với việc gì. Và nó cho người đọc đoán trước lời giải. Đoán được một nửa rồi thì phần kỹ thuật bớt lạ.

### Mỗi câu trả lời câu hỏi vừa bật ra { #chuoi-cau-hoi }

Ba bài phương pháp đi theo cùng một chuỗi:

> *Đây là việc gì?* → *Người ta đang làm thế nào?* → *Sao chưa được?* → *Vậy bạn làm gì?* → *Có tốt không?*

ViP-VL đi theo chuỗi khác, vì người đọc của nó khác: *đây là model gì* → *có gì hay* → *tốt ở đâu* → *tải ở đâu*.

Vậy không có thứ tự nào đúng cho mọi bài. Điều đúng cho mọi bài là **biết người đọc đang muốn hỏi gì**, rồi đặt câu trả lời ngay ở đó. Khi bạn đọc một abstract mà thấy trôi, thường là vì điều này. Khi thấy vướng, hãy tìm chỗ câu hỏi của bạn không được trả lời.

### Thứ đáng kể nhưng không lên abstract { #de-lai }

- Streaming ITN không nhắc wait-k trong abstract, dù đã chạy thí nghiệm và thắng rõ.
- Text Refinement không nhắc bài trước của chính nhóm trong abstract. Introduction kể bài đó trong một câu.
- ViP-VL để thí nghiệm tiếng Anh trong thân bài, dù đó là bằng chứng cho phát hiện của bài.
- EDWARD-NMT không nhắc trong abstract và introduction phần giúp bản lớn tăng điểm nhiều nhất.

Repo này đoán bốn lần để lại có chung một lý do: điều đó không phục vụ tin chính. Bỏ một thứ mình đã tốn công làm thì tiếc, nên nhiều bản nháp dài ra ở đúng chỗ này.

### Những chỗ khó đọc cũng có chung một nguyên nhân { #kho-doc }

Bốn bài không phải câu nào cũng dễ. Câu [A5 của Text Refinement](../papers/text-refinement.md#a5) dài 54 từ, câu [A2 của ViP-VL](../papers/vip-vl.md#a2) có năm tên kỹ thuật, câu [A5 của Streaming ITN](../papers/streaming-itn.md#a5) kể bốn phần mà ba phần nghe rất chung.

Cả ba đều là câu trả lời cho *làm cách nào?*, và đều trả lời bằng **tên gọi** thay vì **việc làm**. Đây là chỗ tác giả nào cũng dễ vấp: sau nhiều tháng, tên gọi đối với bạn đã có nghĩa, còn người đọc thì gặp nó lần đầu. Khi sửa bài, hãy soát câu này trước tiên.

## Khác gì với mười một bước { #muoi-mot-buoc }

Phần [Viết bài của bạn](../quy-trinh/index.md) chỉ cách làm từng bước cho đề tài của chính bạn. Bốn tình huống ở đây cho thấy những bước đó trên bài thật. Gặp khó ở bước nào thì xem tình huống tương ứng:

| Đang vướng ở | Xem |
|---|---|
| [bước 1](../quy-trinh/thong-diep.md): không biết chọn tin chính nào | tình huống [1](streaming-itn.md#tin-chinh) và [4](edward-nmt.md#tin-chinh) |
| [bước 3](../quy-trinh/khoang-trong.md): không biết khoảng trống ở đâu | [1](streaming-itn.md#so-voi-ai) nếu là phương pháp, [2](text-refinement.md#bai-truoc) nếu là bài nối tiếp, [3](vip-vl.md#khoang-trong) nếu là sản phẩm |
| [bước 4](../quy-trinh/ket-qua.md): sợ nói quá | [3](vip-vl.md#tot-nhat) và [4](edward-nmt.md#vua-bang-chung) |
| [bước 9](../quy-trinh/doan-y-tuong.md): phương pháp có quá nhiều phần | [4](edward-nmt.md#ghep-cap) |

## Điều phần này chưa trả lời được { #gioi-han }

- **Đây là suy luận ngược.** Một câu hay có thể tới từ kế hoạch, từ góp ý của đồng nghiệp, hoặc từ lần sửa thứ mười.
- **Dễ đọc là nhận xét của repo này,** chưa được kiểm chứng bằng khảo sát người đọc.
- **Bốn bài có chung một số tác giả và lĩnh vực.** Điều giống nhau ở đây có thể là thói quen của một nhóm. Hãy thử bảy câu hỏi trên với một bài bạn thích trong ngành của mình.
