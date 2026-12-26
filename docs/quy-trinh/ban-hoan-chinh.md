# Bản hoàn chỉnh

Abstract và introduction của *TitleFirst* sau mười một bước. Mọi con số đều lấy từ [thí nghiệm thật](de-tai-mau.md#ket-qua), mọi công trình được trích đều có thật. Đây là bài luyện viết, chưa được nộp hay phản biện ở đâu.

Nên đọc tab **Đọc liền** trước, đọc một mạch như đọc paper. Sau đó mở tab **Có chú thích** để xem từng câu làm việc gì.

## Abstract { #abstract }

=== "Đọc liền"

    > **TitleFirst: Classifying Papers by Reading Abstracts Only When Needed**
    >
    > Sorting papers into research fields means turning the text of a paper into a field label. Automatic classifiers usually make one choice for the whole collection: read only titles, which are short but often ambiguous, or read full abstracts, which are clearer but about twenty times longer. We observe that papers differ in how much they need the abstract: when a title classifier is confident, adding the abstract raises accuracy by only 1.4 points, but when it is unsure, the abstract adds 22.5 points. Based on this observation, we propose TitleFirst, which decides for each paper: it classifies the title first and reads the abstract only when the title classifier is unsure. On 6,000 arXiv papers from six computer science fields, TitleFirst reaches 79.6% accuracy, against 80.3% for reading every abstract and 68.1% for reading only titles, while using 46% fewer words than the former. Opening the same number of abstracts at random reaches only 74.4%, so it matters which abstracts are read. The saving depends on the data: across ten random splits, TitleFirst opens between 39% and 65% of the abstracts.

=== "Có chú thích"

    | Câu | Nhiệm vụ | Bắt đầu bằng |
    |--:|---|---|
    | 1 | bài toán: đầu vào, đầu ra | *Sorting papers into ...* |
    | 2 | khoảng trống: chọn một lần cho cả tập | *Automatic classifiers usually ...* |
    | 3 | quan sát, có hai con số | *We observe that ...* |
    | 4 | phương pháp, tả bằng hành động | *Based on this observation ...* |
    | 5 | kết quả chính, hai mức để so, cái lợi | *On 6,000 arXiv papers ...* |
    | 6 | loại trừ khả năng ăn may | *Opening the same number ...* |
    | 7 | giới hạn | *The saving depends on ...* |

    Quá trình viết từng câu: [bước 5](abstract.md#viet).

## Introduction { #introduction }

=== "Đọc liền"

    > Digital libraries sort papers into research fields so that readers can find them. The task turns the text of a paper into a field label: a paper titled “A Security Monitoring and Analysis Architecture for IoT”, for example, belongs to computer security. The number of papers to sort is large. Between 17 and 23 December 2026, arXiv received at least 1,000 new papers in computer vision alone. Every extra word, whether read by a person or by a service that charges by the word, adds up over that many papers.
    >
    > How much text should a classifier read to make this decision? Previous work gives two answers. One line of work reads only the title, which is short and easy to collect. With enough training data, titles can come close to the full text or even beat it (Galke et al., 2017; Mai et al., 2018). Another line reads the title together with the abstract, which gives the model more evidence (Cohan et al., 2020). Both make the choice once and apply it to every paper. This choice is convenient, but no single choice suits every paper. A title such as the one above needs no abstract, whereas “BorrowSanitizer”, the name of a software engineering tool, says little about its field to a reader who does not know the tool.
    >
    > Spending a different effort on each input is not a new idea. Early-exit networks and cascades handle easy inputs with little computation and use more layers or a larger model only for the rest (Teerapittayanon et al., 2016; Wang et al., 2022; Chen et al., 2023). These methods save computation, but every input is still read in full. Other models learn to skip words (Yu et al., 2017) or to stop reading once they have enough evidence (Liu et al., 2018), but they need a network trained specially for this purpose. In systematic reviews, people sometimes screen titles before abstracts, with mixed results: one study concluded that this may be more efficient (Mateen et al., 2013), while a randomized trial found it slower (Devane et al., 2014). It remains unclear when a title is enough, and how much accuracy is lost by trusting it.
    >
    > We find that a simple signal answers this question: the confidence of the title classifier. When it is confident, which happens for about half of the papers, adding the abstract raises accuracy by only 1.4 points. When it is unsure, the abstract adds 22.5 points. Reading an abstract is therefore worthwhile for one half of the papers and nearly redundant for the other. TitleFirst uses this difference directly. It classifies each paper from its title. If the confidence reaches a threshold, it stops; otherwise, it reads the abstract and classifies the paper again. The threshold is chosen on held-out papers as the lowest one that stays within one point of reading every abstract. TitleFirst needs no new architecture, only two ordinary classifiers, the first of which reports its confidence.
    >
    > We test TitleFirst on 6,000 recent arXiv papers from six computer science fields. It reaches 79.6% accuracy, only 0.7 points below reading every abstract and 11.5 points above reading titles alone, and it reads 46% fewer words than the former. Opening the same number of abstracts at random gains about 6 points over titles alone, so choosing by confidence adds about 5 more. The saving is not constant: across ten random splits, TitleFirst opens between 39% and 65% of the abstracts. Our classifiers simply count words, so we report the amount of text read rather than money or time.
    >
    > Our contributions are as follows:
    >
    > - **An observation.** The value of an abstract is concentrated in the papers whose titles leave a classifier unsure: 22.5 points of accuracy, against 1.4 for the rest.
    > - **A method.** We propose TitleFirst, which uses this confidence to decide, for each paper, whether its abstract is worth reading.
    > - **An evaluation.** On 6,000 arXiv papers, we compare TitleFirst with reading only titles, reading every abstract, and opening abstracts at random, and we report how much the saving varies.

=== "Có chú thích"

    **Đoạn 1, bài toán.** Người đọc biết việc cần làm, một ví dụ, và vì sao số chữ là vấn đề. Câu cuối để lại câu hỏi *vậy nên đọc bao nhiêu?*

    | Câu | Việc |
    |--:|---|
    | 1 | việc người ta cần làm |
    | 2 | định nghĩa, ví dụ sẽ dùng lại ở đoạn 2 |
    | 3, 4 | quy mô, có số |
    | 5 | vì sao quy mô thành vấn đề |

    **Đoạn 2, hai cách đọc và điều cả hai cùng bỏ sót.** Mở bằng câu hỏi mà đoạn 1 để lại.

    | Câu | Việc |
    |--:|---|
    | 1, 2 | câu hỏi, báo trước có hai câu trả lời |
    | 3, 4 | hướng chỉ đọc tên: lý do, bằng chứng nó tốt |
    | 5 | hướng đọc cả abstract: lý do |
    | 6 | điều cả hai cùng làm |
    | 7 | đánh giá điều đó |
    | 8 | cặp ví dụ chứng minh |

    **Đoạn 3, công trình gần nhất.** Thừa nhận ý tưởng không mới, rồi chỉ ra điểm khác của từng nhóm.

    | Câu | Việc |
    |--:|---|
    | 1 | thừa nhận |
    | 2, 3 | cascade: giống, rồi khác |
    | 4 | các cách đọc một phần chữ: giống, rồi khác |
    | 5 | người đọc tên trước: kết quả trái ngược |
    | 6 | hai điều chưa rõ |

    **Đoạn 4, ý tưởng và cách làm.** Trả lời đúng hai điều chưa rõ ở cuối đoạn 3.

    | Câu | Việc |
    |--:|---|
    | 1 | câu trả lời |
    | 2, 3 | bằng chứng |
    | 4 | rút ra điều nên làm |
    | 5 | tên phương pháp |
    | 6, 7 | các bước |
    | 8 | ngưỡng từ đâu ra |
    | 9 | điểm khác với các cách đọc một phần chữ |

    **Đoạn 5, kết quả.** Thêm ý nghĩa cho con số đã có ở abstract.

    | Câu | Việc |
    |--:|---|
    | 1 | dữ liệu |
    | 2 | kết quả chính, đã tính sẵn khoảng cách |
    | 3 | phần nào nhờ ý tưởng |
    | 4 | mức dao động |
    | 5 | điều không khẳng định |

    **Danh sách đóng góp.** Một phát hiện, một phương pháp, một đánh giá.

=== "Nghĩa tiếng Việt"

    **Đoạn 1.** Các thư viện số xếp paper vào ngành nghiên cứu để người đọc tìm được chúng. Việc này biến chữ của một paper thành tên ngành: ví dụ, paper có tên "A Security Monitoring and Analysis Architecture for IoT" thuộc ngành bảo mật máy tính. Số paper cần xếp rất lớn. Từ 17 tới 23/12/2026, chỉ riêng ngành thị giác máy tính, arXiv đã nhận ít nhất 1 nghìn paper mới. Mỗi chữ phải đọc thêm, dù do người đọc hay do một dịch vụ tính tiền theo số chữ, đều cộng dồn lên qua chừng ấy paper.

    **Đoạn 2.** Bộ phân loại nên đọc bao nhiêu chữ để ra quyết định? Các công trình trước có hai câu trả lời. Một hướng chỉ đọc tên bài, vì tên ngắn và dễ thu thập. Khi có đủ dữ liệu huấn luyện, dùng tên có thể gần bằng, thậm chí hơn dùng toàn văn. Hướng kia đọc tên cùng abstract, nhờ vậy model có nhiều căn cứ hơn. Cả hai đều chọn một lần rồi áp dụng cho mọi paper. Làm vậy thì tiện, nhưng không có lựa chọn nào hợp với mọi paper. Một cái tên như ở trên không cần abstract, còn "BorrowSanitizer", tên một công cụ công nghệ phần mềm, cho biết rất ít về ngành nếu người đọc chưa biết công cụ này.

    **Đoạn 3.** Dành công sức khác nhau cho từng đầu vào không phải ý tưởng mới. Các mạng thoát sớm và cascade xử lý đầu vào dễ bằng ít tính toán, chỉ dùng thêm tầng hoặc model lớn cho phần còn lại. Chúng tiết kiệm tính toán, nhưng mọi đầu vào vẫn được đọc hết. Một số model khác học cách bỏ qua chữ, hoặc dừng đọc khi đã đủ căn cứ, nhưng cần một mạng được huấn luyện riêng cho việc đó. Khi làm tổng quan hệ thống, người ta đôi khi đọc tên trước rồi mới đọc abstract, với kết quả trái ngược: một nghiên cứu kết luận cách này có thể hiệu quả hơn, còn một thử nghiệm ngẫu nhiên lại thấy nó chậm hơn. Vẫn chưa rõ khi nào thì tên là đủ, và tin vào tên thì mất bao nhiêu độ chính xác.

    **Đoạn 4.** Nhóm tác giả thấy một tín hiệu đơn giản trả lời được câu hỏi này: độ chắc chắn của model đọc tên. Khi nó chắc chắn, tức là với khoảng một nửa số paper, đọc thêm abstract chỉ tăng 1.4 điểm. Khi nó chưa chắc, abstract tăng thêm 22.5 điểm. Vì vậy, đọc abstract là đáng với một nửa số paper và gần như thừa với nửa còn lại. TitleFirst dùng thẳng sự khác biệt này. Nó phân loại từng paper bằng tên. Nếu độ chắc chắn đạt ngưỡng, nó dừng; nếu không, nó đọc abstract và phân loại lại. Ngưỡng được chọn trên phần dữ liệu để riêng, là ngưỡng thấp nhất mà kết quả không kém cách đọc hết quá một điểm. TitleFirst không cần kiến trúc mới, chỉ cần hai bộ phân loại thông thường, trong đó bộ thứ nhất cho biết độ chắc chắn của nó.

    **Đoạn 5.** TitleFirst được thử trên 6 nghìn paper arXiv gần đây thuộc sáu ngành khoa học máy tính. Nó đúng 79.6%, chỉ kém cách đọc hết 0.7 điểm và hơn cách chỉ đọc tên 11.5 điểm, trong khi đọc ít hơn 46% số chữ so với cách đọc hết. Mở ngẫu nhiên cùng số abstract tăng khoảng 6 điểm so với chỉ đọc tên, còn chọn theo độ chắc chắn thì tăng thêm khoảng 5 điểm nữa. Mức tiết kiệm không cố định: qua mười lần chia ngẫu nhiên, TitleFirst mở từ 39% tới 65% số abstract. Các bộ phân loại ở đây chỉ đếm từ, nên bài báo cáo lượng chữ phải đọc thay vì tiền hay thời gian.

    **Đóng góp.** Một quan sát: giá trị của abstract dồn vào những paper mà tên làm model phân vân, 22.5 điểm so với 1.4 điểm ở phần còn lại. Một phương pháp: TitleFirst dùng độ chắc chắn này để quyết định, với từng paper, có đáng đọc abstract không. Một đánh giá: trên 6 nghìn paper arXiv, so với chỉ đọc tên, đọc mọi abstract, và mở abstract ngẫu nhiên, kèm mức dao động của phần tiết kiệm.

## Đường đi của một ý { #duong-di }

Theo dõi ba ý từ đầu tới cuối bài để thấy chúng được nhắc lại mà không lặp nguyên văn:

| Ý | Abstract | Đoạn 1-3 | Đoạn 4 | Đoạn 5 |
|---|---|---|---|---|
| **số chữ phải đọc** | *about twenty times longer* | *Every extra word ... adds up* | *worthwhile ... nearly redundant* | *46% fewer words* |
| **chọn cho từng paper** | *decides for each paper* | *apply it to every paper* là điều bị phê bình | *It classifies each paper ... it stops; otherwise* | *choosing by confidence adds about 5 more* |
| **tên rõ, tên mơ hồ** | *short but often ambiguous* | cặp ví dụ *Security ...* và *BorrowSanitizer* | *confident, unsure* | |

## Điều còn thiếu nếu đây là bài nộp thật { #con-thieu }

Biết bài của mình còn yếu ở đâu cũng là một phần của việc viết:

- **Thử thêm một model mạnh hơn.** Nếu model ngôn ngữ lớn đoán ngành từ tên giỏi hơn nhiều, tỉ lệ abstract cần mở sẽ thay đổi.
- **Thử ngành ngoài khoa học máy tính.** Tên bài y khoa thường dài và cụ thể hơn, kết quả có thể khác.
- **Đo chi phí thật,** nếu muốn nói về tiền hoặc thời gian.
- **Tìm cách chọn ngưỡng ổn định hơn,** vì mức 39-65% dao động khá rộng.

## Tài liệu tham khảo { #tham-khao }

- Chen và cộng sự, 2023. [FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176). arXiv.
- Cohan và cộng sự, 2020. [SPECTER: Document-level Representation Learning using Citation-informed Transformers](https://arxiv.org/abs/2004.07180). ACL.
- Devane và cộng sự, 2014. [Citation screening in systematic reviews: two approaches, two authors and time taken](https://abstracts.cochrane.org/2014-hyderabad/citation-screening-systematic-reviews-two-approaches-two-authors-and-time-taken-swar). Cochrane Colloquium.
- Galke và cộng sự, 2017. [Using Titles vs. Full-text as Source for Automated Semantic Document Annotation](https://arxiv.org/abs/1705.05311). K-CAP.
- Liu và cộng sự, 2018. [JUMPER: Learning When to Make Classification Decisions in Reading](https://arxiv.org/abs/1807.02314). IJCAI.
- Mai và cộng sự, 2018. [Using Deep Learning for Title-Based Semantic Subject Indexing to Reach Competitive Performance to Full-Text](https://arxiv.org/abs/1801.06717). JCDL.
- Mateen và cộng sự, 2013. [Titles versus titles and abstracts for initial screening of articles for systematic reviews](https://pmc.ncbi.nlm.nih.gov/articles/PMC3604876/). Clinical Epidemiology.
- Teerapittayanon và cộng sự, 2016. [BranchyNet: Fast Inference via Early Exiting from Deep Neural Networks](https://arxiv.org/abs/1709.01686). ICPR. Bản arXiv đăng sau, năm 2017.
- Wang và cộng sự, 2022. [Wisdom of Committees: An Overlooked Approach To Faster and More Accurate Models](https://arxiv.org/abs/2012.01988). ICLR.
- Yu và cộng sự, 2017. [Learning to Skim Text](https://arxiv.org/abs/1704.06877). ACL.

Phần nhận xét về các bài này chủ yếu dựa trên abstract của chúng. Với bài của Cohan và bài của Liu có xem thêm phần phương pháp.

Tiếp theo: xem quy trình áp dụng cho [một đề tài khác hẳn](de-tai-hai.md), hoặc ghi công việc của bạn vào [Phiếu làm việc](phieu.md).
