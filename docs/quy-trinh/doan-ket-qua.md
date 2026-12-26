# Bước 10: Viết kết quả và đóng góp

Phần cuối của introduction gồm ba thứ: đoạn kết quả, danh sách đóng góp, và thường có một hình ở trang đầu. Cả ba nói lại những điều abstract đã nói. Khó ở chỗ nói lại mà **không thừa**.

## Đoạn kết quả { #ket-qua }

Abstract đã có con số. Introduction thêm vào **ý nghĩa** của con số: nó lớn hay nhỏ, vì sao, và áp dụng tới đâu.

**Bản 1**

> Extensive experiments demonstrate the superiority of our method. TitleFirst achieves 79.6% accuracy.

*Vướng ở đâu:* câu đầu là lời khen, câu sau là con số đứng một mình. Người đọc biết ít hơn cả khi đọc abstract.

**Bản 2**

> We test TitleFirst on 6,000 recent arXiv papers from six computer science fields. It reaches 79.6% accuracy, against 80.3% for reading every abstract and 68.1% for reading only titles, while using 46% fewer words.

*Tốt hơn:* đủ dữ liệu, thước đo, mức so. *Còn vướng:* gần như chép lại câu 5 của abstract. Người đọc lướt qua.

**Bản 3**

> We test TitleFirst on 6,000 recent arXiv papers from six computer science fields. It reaches 79.6% accuracy, only 0.7 points below reading every abstract and 11.5 points above reading titles alone, and it reads 46% fewer words than the former. Opening the same number of abstracts at random gains about 6 points over titles alone, so choosing by confidence adds about 5 more. The saving is not constant: across ten random splits, TitleFirst opens between 39% and 65% of the abstracts. Our classifiers simply count words, so we report the amount of text read rather than money or time.

*Đạt.* So với abstract, đoạn này thêm bốn thứ:

| Thêm gì | Ở đâu |
|---|---|
| tính sẵn khoảng cách thay vì để người đọc tự trừ | *0.7 points below*, *11.5 points above* |
| so hai mức tăng để biết phần nào nhờ ý tưởng | *about 6 points*, *about 5 more* |
| nói mức dao động | *between 39% and 65%* |
| nói rõ điều **không** khẳng định, và lý do | *rather than money or time* |

Câu cuối trông như tự hạ thấp mình, nhưng nó chặn trước một câu hỏi. Người đọc sắp hỏi *model đếm từ thì đọc hết có tốn gì đâu?*, và câu trả lời đã nằm sẵn ở đó.

## Danh sách đóng góp { #dong-gop }

Mỗi gạch trả lời: **sau bài này, người khác có thêm điều gì để biết hoặc để dùng?**

| Loại | Người khác có thêm | Bắt đầu bằng |
|---|---|---|
| điều để biết | một phát hiện có số | *We show that ..., We find that ...* |
| cách để làm | một phương pháp | *We propose ..., We introduce ...* |
| thứ để dùng | dữ liệu, mã nguồn, công cụ | *We release ...* |
| cơ sở để tin | một đánh giá trả lời câu hỏi cụ thể | *We compare ... and show ...* |

**Bản đầu của TitleFirst**

> - We study scientific paper classification.
> - We propose TitleFirst, a novel method.
> - We conduct extensive experiments on arXiv papers.
> - We achieve good results.

Bốn gạch, và cả bốn đều chỉ kể **việc đã làm**. Thử hỏi từng gạch *nhờ vậy người khác biết thêm gì?* Không gạch nào trả lời được. Gạch 3 và 4 thật ra là một.

**Bản sửa**

> - **An observation.** The value of an abstract is concentrated in the papers whose titles leave a classifier unsure: 22.5 points of accuracy, against 1.4 for the rest.
> - **A method.** We propose TitleFirst, which uses this confidence to decide, for each paper, whether its abstract is worth reading.
> - **An evaluation.** On 6,000 arXiv papers, we compare TitleFirst with reading only titles, reading every abstract, and opening abstracts at random, and we report how much the saving varies.

Ba gạch, ba loại khác nhau, đúng thứ tự người đọc đã gặp trong bài: quan sát, phương pháp, bằng chứng.

**Bốn quy tắc:**

1. Hai tới bốn gạch. Năm gạch trở lên thường có gạch nói trùng.
2. Mỗi gạch chỉ tới một phần cụ thể của bài. Có thể ghi *(Section 4)*.
3. Không gạch nào khẳng định điều các đoạn trên chưa nhắc tới.
4. Không khoe công sức: *we spent*, *extensive*, *comprehensive*.

??? question "Có bắt buộc phải có danh sách này không?"
    Không. Nhiều bài viết thành đoạn văn, như [ViP-VL](../papers/vip-vl.md). Danh sách có ích khi đóng góp thuộc nhiều loại khác nhau, vì người đọc lướt sẽ tìm nó. Nếu bài chỉ có một đóng góp, một câu là đủ.

## Hình đầu tiên { #hinh }

Nhiều người lật xem hình trước khi đọc chữ. Hình ở trang đầu nên làm **một** trong ba việc:

| Loại hình | Cho thấy | Hợp với |
|---|---|---|
| **ví dụ** | một đầu vào, cách cũ sai ra sao, cách mới đúng ra sao | bài toán mới, bài toán khó hình dung |
| **ý tưởng** | các bước của phương pháp trên một đầu vào thật | phương pháp có nhiều bước |
| **kết quả chính** | một biểu đồ chứng minh câu thông điệp | tăng hiệu quả, phân tích thực nghiệm |

Lấy câu thông điệp ra và hỏi: *hình nào khiến người ta tin câu này nhanh nhất?* Với TitleFirst, các bước quá đơn giản, vẽ ra ba cái hộp cũng không giúp gì. Điều khó tin là *đọc một nửa mà gần như không mất gì*. Vì vậy nên vẽ kết quả:

--8<-- "hinh-titlefirst.html"

> **Figure 1.** Reading half of the abstracts is almost as good as reading all of them, if the right half is chosen. The solid line shows TitleFirst at different thresholds; the dashed line shows the expected accuracy when the same number of abstracts is opened at random. The large dot marks the threshold chosen on held-out papers.

??? note "Nghĩa tiếng Việt của chú thích"
    Đọc một nửa số abstract gần như tốt bằng đọc hết, nếu chọn đúng nửa cần đọc. Đường liền là TitleFirst ở các ngưỡng khác nhau. Đường đứt là độ chính xác kỳ vọng khi mở ngẫu nhiên cùng số abstract. Chấm lớn là ngưỡng được chọn trên phần dữ liệu để riêng.

**Viết chú thích hình (*caption*).** Câu đầu nói **điều cần thấy**, các câu sau nói cách đọc hình. So với chú thích hay gặp:

> **Yếu:** Figure 1. Accuracy of different methods.

Câu này chỉ gọi tên hai trục. Người đọc phải tự tìm xem hình muốn nói gì. Hãy viết sao cho người chỉ xem hình và chú thích cũng nhận được câu thông điệp.

**Kiểm tra hình:**

- [ ] Chữ trong hình đọc được khi in ra giấy.
- [ ] In trắng đen vẫn phân biệt được các đường, như nét liền và nét đứt ở trên.
- [ ] Tên gọi trong hình giống hệt tên trong bài.
- [ ] Trục không bắt đầu từ 0 thì phải thấy rõ. Hình trên bắt đầu từ 66%, và trục có ghi số.
- [ ] Bài có nhắc tới hình này ở đúng chỗ cần nó.

## Câu giới thiệu các phần còn lại { #lo-trinh }

> The rest of this paper is organized as follows. Section 2 reviews related work. Section 3 describes the method...

Bài hội nghị ngắn thường không cần câu này, vì tên các mục đã đủ rõ. Bài tạp chí dài thì hay có. Làm theo thói quen của nơi bạn nộp. Nếu thiếu chỗ, đây là thứ nên bỏ đầu tiên.

## Tới lượt bạn { #toi-luot }

1. Viết đoạn kết quả. Đối chiếu với abstract: đoạn này thêm được điều gì? Nếu không thêm gì, viết lại.
2. Viết danh sách đóng góp. Hỏi từng gạch: *người khác có thêm gì để biết hoặc để dùng?*
3. Chọn một loại hình cho trang đầu. Phác ra giấy trước khi mở phần mềm vẽ.
4. Viết chú thích hình, câu đầu là điều cần thấy.
5. Thêm một câu nói rõ điều bạn **không** khẳng định.

**Đạt khi:** người chỉ xem hình, chú thích và danh sách đóng góp vẫn nói được bài có gì mới.

Bản nháp introduction đã đủ các đoạn. Tiếp theo: [bước 11, sửa bài](sua-bai.md).
