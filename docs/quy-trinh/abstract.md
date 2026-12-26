# Bước 5: Viết abstract

Bốn bước trước đã cho bạn đủ nguyên liệu: câu thông điệp, khoảng trống, các con số, giới hạn. Bây giờ ghép chúng thành một đoạn khoảng bảy tới chín câu. Trang này đi qua từng câu, mỗi câu đều có vài cách viết để chọn, rồi viết abstract thật của TitleFirst từ ý tiếng Việt tới câu tiếng Anh cuối cùng.

## Abstract ngoài thực tế trông ra sao { #thuc-te }

Để khỏi đoán, repo đếm trên 6 nghìn abstract của [đề tài mẫu](de-tai-mau.md#thi-nghiem), đăng trên arXiv cuối năm 2026, thuộc sáu ngành khoa học máy tính:

| | Trung vị | 80% nằm trong khoảng |
|---|--:|--:|
| Số từ | 202 | 147-261 |
| Số câu | 9 | 6-12 |
| Số từ mỗi câu | 21 | 12-35 |

| Dấu hiệu | Tỉ lệ abstract |
|---|--:|
| có câu nói rõ *bài này làm gì* (*we propose, we study...*) | 78%, thường là **câu thứ 3** |
| có số đo kết quả (%, lần, điểm) | 52% |
| nhắc tới mã nguồn hoặc dữ liệu công bố | 22% |
| câu đầu có *recent, rapidly, growing...* | 10% |
| mở đầu luôn bằng *We* hoặc *This paper* | 5% |
| có chữ *novel* | 5% |

*Trung vị* là giá trị đứng giữa khi xếp từ nhỏ tới lớn: một nửa số abstract ngắn hơn 202 từ, một nửa dài hơn.

Đọc bảng này thế nào? Nó cho biết điều gì **thường gặp**, không cho biết điều gì **làm bài hay**. Các abstract này chưa chắc đã qua phản biện, và máy đếm theo mẫu chữ nên có sai số. Dùng nó để biết mình có đi quá xa thói quen chung hay không: abstract 400 từ là quá dài, phương pháp xuất hiện ở câu thứ 7 là quá muộn.

Trước khi viết, hãy xem yêu cầu của nơi bạn định nộp. Nhiều nơi giới hạn số từ.

## Bài của bạn dùng khung nào { #khung-nao }

TitleFirst là bài *tăng hiệu quả*, nên bảy câu ở trang này sắp theo loại đó. Nếu đề tài của bạn thuộc loại khác, giữ nguyên **cách làm** (viết thử, tìm chỗ vướng, viết lại) nhưng thay **danh sách câu** bằng khung của loại đó. Nguyên liệu từ bốn bước trước đi vào khung như sau:

| Loại bài | Câu thông điệp đi vào | Khoảng trống là | Con số *lý do* thường là |
|---|---|---|---|
| [Hiệu quả](../loai-bai/hieu-qua.md) | câu phương pháp | một phần công sức là thừa | chỗ nào thừa, thừa bao nhiêu |
| [Phương pháp mới](../khung-viet.md) | câu phương pháp | hai hướng cũ, mỗi hướng thiếu một điều | bỏ phần chính đi thì kém bao nhiêu |
| [Nơi mới](../loai-bai/noi-moi.md) | câu *cách cũ hỏng vì sao* | điều kiện của cách cũ không còn đúng | cách cũ sai bao nhiêu ở nơi mới |
| [Thực nghiệm](../loai-bai/thuc-nghiem.md) | câu phát hiện | điều mọi người tin mà chưa kiểm tra | chênh lệch giữa hai điều kiện |
| [Dữ liệu](../loai-bai/du-lieu.md) | câu *bộ dữ liệu cho thấy điều gì* | muốn làm mà thiếu dữ liệu | model sai nhiều nhất ở loại nào |
| [Bài toán mới](../loai-bai/bai-toan-moi.md) | câu định nghĩa | chưa ai hỏi câu này | model kém con người bao nhiêu |
| [Công cụ](../loai-bai/cong-cu.md) | câu *giúp ai làm được gì* | việc đang làm bằng tay | người dùng nhanh hơn bao nhiêu |

Trang [Đề tài thứ hai](de-tai-hai.md) làm trọn việc này cho một bài loại *nơi mới*.

## Chia chỗ cho từng phần { #chia-cho }

| Phần | 120 từ | 200 từ | Trả lời |
|---|--:|--:|---|
| Bài toán | 1 câu ngắn | 1 câu | bạn đang làm việc gì? |
| Khoảng trống | 1 câu | 1-2 câu | còn thiếu gì? |
| Ý tưởng | gộp vào câu sau | 1 câu | dựa vào điều gì? |
| Phương pháp | 1 câu | 1-2 câu | làm thế nào? |
| Kết quả | 1-2 câu | 2-3 câu | có thật là được không? |
| Phạm vi, giới hạn, công bố | bỏ hoặc nửa câu | 1 câu | dùng được tới đâu? |

Khoảng trống và kết quả là hai phần giữ tới cùng. Khi phải cắt, cắt ở phần bài toán và phần mô tả phương pháp trước.

## Các lựa chọn cho từng phần { #lua-chon }

### Câu mở đầu: bốn kiểu { #mo }

| Kiểu | Câu mẫu | Dùng khi | Bài thật |
|---|---|---|---|
| **Định nghĩa** bài toán | *[Task] means turning [input] into [output].* | bài toán ít người biết | [Streaming ITN](../papers/streaming-itn.md#a1) |
| **Nêu thẳng khó khăn** | *[Doing X] is slow because [reason].* | người đọc đã biết bài toán | [Speculative decoding](https://arxiv.org/abs/2211.17192) mở bằng việc model lớn chạy chậm, và vì sao |
| **Đưa ra sản phẩm** | *We present [NAME], a [thing] for [scope].* | bài công bố model, dữ liệu, công cụ | [PhoBERT](https://arxiv.org/abs/2003.00744), [SQuAD](https://arxiv.org/abs/1606.05250) |
| **Điều người ta tưởng là đúng** | *[Common belief]. However, ...* | bài cho thấy niềm tin đó chưa chắc | [bài về emergent abilities](https://arxiv.org/abs/2304.15004) |

Kiểu nên tránh là câu đúng với mọi bài: *In recent years, X has attracted much attention.* Chỉ 10% abstract trong thống kê ở trên có câu đầu dùng các từ kiểu *recent, growing*, nên bạn không cần mở bằng câu đó cho giống người khác.

### Câu khoảng trống { #trong }

Lấy từ [bước 3](khoang-trong.md). Trong abstract, khoảng trống chiếm một hoặc hai câu. Một câu là đủ khi hai nhóm tả được bằng hai vế ngắn cùng dạng, như câu 2 của TitleFirst ở dưới. Khi mỗi nhóm cần nói thêm nguyên nhân thì tách thành hai câu.

### Câu ý tưởng { #y-tuong }

Đây là câu nhiều abstract không có, và là câu làm người đọc hiểu **vì sao** phương pháp có tác dụng. Ba cách viết:

> *We observe that [property].* (một điều nhìn thấy trong dữ liệu)
>
> *[NAME] uses the fact that [property].* (một điều ai cũng công nhận)
>
> *Our key idea is to [action] instead of [usual action].* (một cách làm khác đi)

### Câu phương pháp { #pp }

Tả **hành động**, không kể tên bộ phận. Người đọc nên hình dung được phương pháp chạy ra sao trên một đầu vào.

> **Kể tên bộ phận:** TitleFirst consists of a title encoder, a confidence module, and an abstract encoder.
>
> **Tả hành động:** TitleFirst classifies every paper from its title and reads the abstract only when the title classifier is unsure.

### Câu kết quả { #kq }

Câu đầu chứa kết quả chính và mức để so. Câu thứ hai, nếu có, chứa lý do hoặc phép so phụ. Các mẫu có ở trang [Mẫu câu](../mau-cau.md#ket-qua).

### Câu cuối { #cuoi }

| Kiểu | Khi nào |
|---|---|
| giới hạn hoặc phạm vi | người đọc có thể dùng sai nếu không biết |
| công bố mã nguồn, dữ liệu | bạn thật sự công bố |
| ý nghĩa rộng hơn | có **một** hệ quả cụ thể. Tránh *opens new directions* |

## Viết abstract của TitleFirst { #viet }

Với mỗi câu: ghi ý bằng tiếng Việt, viết thử, tìm chỗ vướng, viết lại. Hãy che phần *Viết lại* và tự thử trước.

### Câu 1: bài toán { #c1 }

**Ý:** việc cần làm là đoán ngành của một paper từ chữ của nó.

> **Viết thử:** Scientific paper classification is a fundamental task in natural language processing.

**Vướng ở đâu:** *fundamental task* là lời khen. Đọc xong chưa biết đưa gì vào, nhận lại gì.

> **Viết lại:** Sorting papers into research fields means turning the text of a paper into a field label.

*Text* được chọn có chủ ý: câu sau sẽ hỏi *đọc bao nhiêu text?*

### Câu 2: khoảng trống { #c2 }

**Ý:** các cách cũ chọn một lần cho cả tập, và chọn bên nào cũng mất.

> **Viết thử:** Existing methods use titles or abstracts, but both have limitations.

**Vướng ở đâu:** *limitations* nào? Và chưa nói tới *chọn một lần cho cả tập*, tức là điều bài này sẽ thay đổi.

> **Viết lại:** Automatic classifiers usually make one choice for the whole collection: read only titles, which are short but often ambiguous, or read full abstracts, which are clearer but about twenty times longer.

Câu dài 31 từ, nhưng theo được nhờ hai vế cùng dạng: *read ..., which are ... but ...*. Con số *twenty times* thay cho *much longer*, vì đã đo được.

Chữ *Automatic* được thêm sau khi tìm thấy các nghiên cứu cho [người đọc tên trước](cong-trinh-truoc.md#khang-dinh-sai). Thiếu chữ này thì câu sai.

### Câu 3: ý tưởng { #c3 }

**Ý:** không phải paper nào cũng cần abstract như nhau, abstract chỉ giúp nhiều khi tên chưa rõ.

> **Viết thử:** We observe that many titles are clear, so abstracts are not always needed.

**Vướng ở đâu:** đúng, nhưng ai cũng đoán được. Thiếu điều bất ngờ: chênh lệch giữa hai nhóm **lớn tới đâu**.

> **Viết lại:** We observe that papers differ in how much they need the abstract: when a title classifier is confident, adding the abstract raises accuracy by only 1.4 points, but when it is unsure, the abstract adds 22.5 points.

*Papers differ* đi ngược lại *one choice for the whole collection* ở câu 2: nếu các paper khác nhau thì một lựa chọn chung khó mà hợp. Hai con số đặt cạnh nhau đã đủ rõ, không cần thêm *significantly*.

Câu này nói về **dữ liệu**, chưa nói tới cách làm. Bản nháp trước là *We observe that this choice can be made for each paper instead*. Câu đó thật ra là một ý tưởng được gọi nhầm là quan sát. Muốn kiểm tra, hãy hỏi: *điều này có đo được không?*

### Câu 4: phương pháp { #c4 }

**Ý:** đọc tên trước, chưa chắc thì mới đọc abstract.

> **Viết thử:** We propose TitleFirst, a novel confidence-aware cascaded classification framework.

**Vướng ở đâu:** bốn từ khó xếp liền nhau, không từ nào cho biết nó làm gì. *Novel* thì không đúng hẳn, vì ý tưởng dừng sớm đã có. Và ý *chọn riêng cho từng paper* chưa được nói ra.

> **Viết lại:** Based on this observation, we propose TitleFirst, which decides for each paper: it classifies the title first and reads the abstract only when the title classifier is unsure.

### Câu 5: kết quả chính { #c5 }

**Ý:** gần bằng cách đọc hết, hơn xa cách chỉ đọc tên, bớt được gần nửa số chữ.

> **Viết thử:** Experiments show that TitleFirst achieves 79.6% accuracy and reduces reading by 46%.

**Vướng ở đâu:** 79.6% là cao hay thấp? Giảm 46% so với cái gì? Thử trên dữ liệu nào?

> **Viết lại:** On 6,000 arXiv papers from six computer science fields, TitleFirst reaches 79.6% accuracy, against 80.3% for reading every abstract and 68.1% for reading only titles, while using 46% fewer words than the former.

*The former* chỉ về cách nêu trước, tức là *reading every abstract*. Thiếu ba chữ này, 46% không rõ so với cái gì.

### Câu 6: có phải ăn may không { #c6 }

**Ý:** mở bừa cùng số abstract thì kém hơn, nên việc chọn có ích.

> **Viết thử:** Random selection performs worse, proving the effectiveness of our confidence mechanism.

**Vướng ở đâu:** *proving* quá mạnh, *effectiveness* mơ hồ, và chưa có con số.

> **Viết lại:** Opening the same number of abstracts at random reaches only 74.4%, so it matters which abstracts are read.

Vế sau *so* chỉ khẳng định đúng thứ chứng minh được, xem [dòng thứ năm của bảng ở bước 4](ket-qua.md#bang-khang-dinh).

### Câu 7: giới hạn { #c7 }

**Ý:** mức tiết kiệm không cố định.

> **Viết thử:** However, our method has some limitations, which we leave for future work.

**Vướng ở đâu:** giới hạn nào? Câu này chỉ tốn chỗ.

> **Viết lại:** The saving depends on the data: across ten random splits, TitleFirst opens between 39% and 65% of the abstracts.

### Ghép lại { #ghep }

> <b class="so">1</b> Sorting papers into research fields means turning the text of a paper into a field label.
>
> <b class="so">2</b> Automatic classifiers usually make one choice for the whole collection: read only titles, which are short but often ambiguous, or read full abstracts, which are clearer but about twenty times longer.
>
> <b class="so">3</b> We observe that papers differ in how much they need the abstract: when a title classifier is confident, adding the abstract raises accuracy by only 1.4 points, but when it is unsure, the abstract adds 22.5 points.
>
> <b class="so">4</b> Based on this observation, we propose TitleFirst, which decides for each paper: it classifies the title first and reads the abstract only when the title classifier is unsure.
>
> <b class="so">5</b> On 6,000 arXiv papers from six computer science fields, TitleFirst reaches 79.6% accuracy, against 80.3% for reading every abstract and 68.1% for reading only titles, while using 46% fewer words than the former.
>
> <b class="so">6</b> Opening the same number of abstracts at random reaches only 74.4%, so it matters which abstracts are read.
>
> <b class="so">7</b> The saving depends on the data: across ten random splits, TitleFirst opens between 39% and 65% of the abstracts.

??? note "Nghĩa tiếng Việt"
    1. Xếp paper vào các ngành nghiên cứu nghĩa là biến chữ của một paper thành tên ngành.
    2. Các bộ phân loại tự động thường chọn một lần cho cả tập: chỉ đọc tên, ngắn nhưng hay mơ hồ, hoặc đọc hết abstract, rõ hơn nhưng dài gấp khoảng hai mươi lần.
    3. Nhóm tác giả nhận thấy các paper cần abstract ở mức rất khác nhau: khi model đọc tên đã chắc chắn, đọc thêm abstract chỉ tăng độ chính xác 1.4 điểm, nhưng khi nó chưa chắc, abstract tăng thêm 22.5 điểm.
    4. Từ nhận xét này, bài đề xuất TitleFirst, quyết định riêng cho từng paper: phân loại bằng tên trước, và chỉ đọc abstract khi model đọc tên chưa chắc.
    5. Trên 6 nghìn paper arXiv thuộc sáu ngành khoa học máy tính, TitleFirst đúng 79.6%, so với 80.3% khi đọc mọi abstract và 68.1% khi chỉ đọc tên, trong khi dùng ít hơn 46% số chữ so với cách đọc hết.
    6. Mở ngẫu nhiên cùng số abstract chỉ đạt 74.4%, nên việc chọn abstract nào để đọc là quan trọng.
    7. Mức tiết kiệm tùy vào dữ liệu: qua mười lần chia ngẫu nhiên, TitleFirst mở từ 39% tới 65% số abstract.

**Kiểm tra độ nối.** Mỗi câu nhắc lại một thứ của câu trước:

| Nối | Bằng từ |
|---|---|
| 1 → 2 | *text* → *titles, abstracts* |
| 2 → 3 | *one choice for the whole collection* → *papers differ* |
| 3 → 4 | *papers differ* → *decides for each paper*; *unsure* → *only when ... unsure* |
| 4 → 5 | *title, abstract* → *every abstract, only titles* |
| 5 → 6 | *79.6%* → *the same number ... at random reaches only 74.4%* |
| 5 → 7 | *46% fewer words* → *The saving* |

## Tự tìm chỗ vướng { #tim-cho-vuong }

Nhìn câu của người khác thì dễ thấy lỗi, nhìn câu của mình thì khó. Thay vì đọc lại và chờ xem có thấy gì không, hãy hỏi từng câu bảy câu hỏi cố định:

| Hỏi | Nếu có | Gặp ở |
|---|---|---|
| Câu này đặt vào abstract của đề tài khác có được không? | quá chung, thêm chi tiết của riêng bạn | câu 1 |
| Có từ nào hứa một điều mà không nói ra không? (*limitations, challenges, benefits*) | thay bằng chính điều đó | câu 2, câu 7 |
| Người đọc có đoán được câu này trước khi đọc không? | thiếu điều bất ngờ, thường là một con số | câu 3 |
| Có quá hai thuật ngữ chưa giải thích không? | tả hành động thay vì gọi tên | câu 4 |
| Có con số nào đứng một mình không? | thêm mức để so | câu 5 |
| Có từ nào mạnh hơn bằng chứng không? (*prove, always, significantly*) | tra [bảng khẳng định](ket-qua.md#bang-khang-dinh) | câu 6 |
| Có chỗ nào không chỉ ra được từ nối với câu trước không? | nhắc lại một từ của câu trước | mọi câu |

Vẫn không thấy gì thì để qua một đêm, hoặc đưa riêng câu đó cho một người khác và hỏi *bạn hiểu câu này nói gì?*

**Đếm con số.** Abstract có quá nhiều số thì người đọc không nhớ số nào. Mỗi câu nên có tối đa bốn con số kết quả, như câu 5 của TitleFirst. Vượt quá thì bỏ dần theo thứ tự: số của phép so phụ, số của trường hợp ít gặp, rồi tới số mô tả dữ liệu. Giữ lại kết quả chính, mức để so và con số cho biết lý do.

## Rút xuống 120 từ { #rut-gon }

Bản trên dài khoảng 180 từ. Nếu nơi nộp chỉ cho 120 từ thì bỏ gì? Đừng cắt đều mỗi câu một ít. Hãy bỏ trọn những phần người đọc **tự suy ra được**.

| Cắt | Vì sao cắt được |
|---|---|
| câu 1 | câu 2 đã đủ cho biết bài toán, nếu thêm vài chữ |
| *Based on this observation* | thứ tự hai câu đã cho thấy quan hệ |
| câu 7 | chuyển sang introduction, thêm *on average* vào câu kết quả để không nói quá |

> Automatic classifiers that sort papers into fields usually make one choice for the whole collection: read short but often ambiguous titles, or read clearer abstracts that are about twenty times longer. We observe that when a title classifier is confident, the abstract raises accuracy by only 1.4 points; when it is unsure, the abstract adds 22.5. TitleFirst therefore reads an abstract only when the title classifier is unsure. On 6,000 arXiv papers from six computer science fields, it reaches 79.6% accuracy, against 80.3% for reading every abstract and 68.1% for reading only titles, while using on average 46% fewer words than the former. Opening the same number of abstracts at random reaches only 74.4%.

## Đặt tên bài { #ten-bai }

Tên bài và abstract luôn đứng cạnh nhau, nên viết xong abstract là lúc hợp nhất để đặt tên. Tên nên cho biết ít nhất hai trong ba điều: *bài toán, cách làm, kết quả hoặc phát hiện*.

| Tên thử | Nhận xét |
|---|---|
| *A Novel Framework for Scientific Document Classification* | chỉ có bài toán, đứng được trên cả trăm bài khác |
| *TitleFirst: Confidence-Based Cascaded Text Classification* | có tên và kỹ thuật, nhưng người ngoài ngành không hiểu |
| *Read the Abstract Only When the Title Is Unclear* | nói luôn cách làm, đọc một lần là hiểu |
| ***TitleFirst: Classifying Papers by Reading Abstracts Only When Needed*** | có tên để người khác gọi, có bài toán, có cách làm |

Kết quả của chính đề tài này cũng cho một gợi ý: trong dữ liệu ở đây, tên tối đa 7 từ thường không đủ để đoán ngành (72% phải mở abstract), còn tên từ 13 từ trở lên thì ít hơn (44%). Tên quá ngắn dễ mơ hồ.

## Viết ý bằng tiếng Việt trước { #tieng-viet }

Nếu bạn khó viết thẳng tiếng Anh, làm theo ba bước:

1. Viết ý bằng tiếng Việt, mỗi câu **một** ý, không quá 20 chữ.
2. Chuyển từng câu thành một câu tiếng Anh ngắn, đúng ngữ pháp, chưa cần hay.
3. Ghép hai câu ngắn khi chúng có quan hệ rõ: *because, but, while, so*.

> **Bước 1:** Tên bài thì ngắn. Tên bài hay mơ hồ. Abstract thì rõ. Abstract dài gấp hai mươi lần.
>
> **Bước 2:** Titles are short. They are often ambiguous. Abstracts are clearer. They are twenty times longer.
>
> **Bước 3:** Titles are short but often ambiguous, whereas abstracts are clearer but about twenty times longer.

Dịch thẳng một câu tiếng Việt dài sang tiếng Anh thường cho ra câu rối. Các lỗi hay gặp có ở [bảng này](../mau-cau.md#loi-tieng-anh).

## Tới lượt bạn { #toi-luot }

1. Kẻ bảng: mỗi câu một dòng, cột ý tiếng Việt lấy từ bốn bước trước.
2. Với mỗi câu, viết thử, tìm chỗ vướng bằng [bảy câu hỏi](#tim-cho-vuong), rồi viết lại.
3. Ghép lại, kiểm tra độ nối bằng bảng như ở trên.
4. Đếm từ. Quá 250 từ thì cắt theo cách ở mục *Rút xuống 120 từ*.
5. Đặt ba tên bài, chọn một.

**Đạt khi:** một người ngoài nhóm đọc xong trả lời được bốn câu: bài làm việc gì, còn thiếu gì, bài làm gì khác, kết quả tốt đến đâu.

Tiếp theo: [bước 6, lập dàn ý introduction](dan-y.md).
