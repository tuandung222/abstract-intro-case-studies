*[baseline]: phương pháp có sẵn được đem ra so sánh
*[baselines]: các phương pháp có sẵn được đem ra so sánh
*[streaming]: xử lý ngay trong lúc đầu vào còn đang tới
*[offline]: chờ có đủ đầu vào rồi mới xử lý
*[end-to-end]: một model lo trọn từ đầu vào tới đầu ra, tự học từ dữ liệu
*[hybrid]: kết hợp model với luật do người viết
*[seq2seq]: model đọc một chuỗi chữ rồi viết ra một chuỗi chữ khác
*[hallucination]: model viết ra nội dung trôi chảy nhưng sai so với đầu vào
*[SiMT]: dịch đồng thời, dịch khi người nói chưa nói hết câu
*[wait-k]: quy tắc luôn viết chậm hơn đầu vào k bước
*[ITN]: đổi chữ viết theo cách đọc thành chữ viết thông thường, ví dụ one point two dollars thành $1.20
*[ASR]: nhận dạng giọng nói, đổi âm thanh thành chữ
*[SSL]: self-supervised learning, học từ dữ liệu không cần người gán đáp án
*[MoE]: Mixture-of-Experts, model có nhiều mạng con, mỗi token chỉ dùng vài mạng
*[WER]: tỉ lệ từ sai, càng thấp càng tốt
*[BLEU]: điểm so bản dịch với bản dịch mẫu, càng cao càng tốt
*[pretrained]: đã được huấn luyện trước trên lượng dữ liệu lớn
*[decoder]: nửa viết ra kết quả của model
*[encoder]: nửa đọc đầu vào của model
*[attention]: cơ chế giúp model biết nên nhìn vào chỗ nào của đầu vào
*[token]: mẩu chữ nhỏ mà model đọc và viết, có thể là một từ hoặc một phần của từ
*[reviewer]: người cùng ngành được hội nghị mời đọc và nhận xét bài
*[monotonic]: đi một chiều từ trái sang phải, không đảo thứ tự
*[cross-attention]: bước model nhìn lại đầu vào mỗi khi viết một chữ
*[IOB]: cách đánh dấu chữ nào bắt đầu, nằm trong hoặc nằm ngoài một cụm
*[contrastive]: học bằng cách phân biệt đoạn đúng với đoạn sai
*[predictive]: học bằng cách đoán phần bị che
*[EER]: thước đo lỗi khi nhận diện người nói, càng thấp càng tốt
*[minDCF]: một thước đo lỗi khác khi nhận diện người nói, càng thấp càng tốt
*[Transformer]: kiểu model được dùng rất nhiều hiện nay cho văn bản và tiếng nói
*[checkpoint]: bản lưu của model sau khi huấn luyện
*[adapter]: phần nhỏ gắn thêm vào một model có sẵn
*[NAS]: Neural Architecture Search, để máy tự tìm cấu trúc model
*[FST]: finite-state transducer, một dạng luật biến đổi chữ do người viết
*[LLM]: large language model, model ngôn ngữ lớn
*[benchmark]: bộ đề chung để so các phương pháp với nhau
*[ablation]: bỏ từng phần của phương pháp rồi đo lại
*[cascade]: model nhỏ làm trước, chỉ gọi model lớn khi model nhỏ chưa chắc
*[cascades]: model nhỏ làm trước, chỉ gọi model lớn khi model nhỏ chưa chắc
*[Naive Bayes]: bộ phân loại đơn giản, đếm xem mỗi từ hay xuất hiện ở loại nào
*[held-out]: phần dữ liệu để riêng, không dùng để huấn luyện
*[seed]: con số khởi đầu cho phần ngẫu nhiên; đổi seed thì kết quả thay đổi một chút
