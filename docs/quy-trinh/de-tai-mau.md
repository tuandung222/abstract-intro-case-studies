# Đề tài mẫu: TitleFirst

Mười một bước viết đều làm trên cùng một đề tài, tên là *TitleFirst*. **Thí nghiệm này có thật và số liệu là số đo thật.** Đoạn mã nằm trong thư mục [thi-nghiem](https://github.com/tuandung222/abstract-intro-case-studies/tree/main/thi-nghiem) của repo, chạy dưới một phút trên máy cá nhân.

Đề tài được giữ nhỏ để bạn hiểu trọn trong vài phút. Bạn không cần biết trước gì về phân loại văn bản.

!!! note "Đây là bài luyện viết, không phải paper đã công bố"
    Ý tưởng của TitleFirst không mới hẳn, và thí nghiệm còn nhỏ. Hai điều này cố ý được giữ lại, vì phần lớn đề tài đầu tay đều như vậy. Bạn sẽ thấy cách viết trung thực mà vẫn rõ giá trị của bài.

## Bài toán { #bai-toan }

Mỗi paper trên arXiv thuộc một ngành chính. Việc cần làm là **đọc chữ của paper rồi đoán ngành của nó**.

- Đầu vào: tên bài và abstract.
- Đầu ra: một trong sáu ngành: ngôn ngữ (`cs.CL`), hình ảnh (`cs.CV`), học máy (`cs.LG`), robot (`cs.RO`), bảo mật (`cs.CR`), công nghệ phần mềm (`cs.SE`).

## Hai cách có sẵn { #hai-cach }

- **Chỉ đọc tên bài.** Rất ngắn, trung bình 10 từ. Nhưng nhiều tên không nói rõ ngành.
- **Đọc cả tên và abstract.** Rõ hơn, nhưng dài trung bình 215 từ, gấp hơn 20 lần.

Thử tự đoán ngành của hai paper có thật sau đây, chỉ bằng tên:

> [A Security Monitoring and Analysis Architecture for IoT](https://arxiv.org/abs/2612.37590)
>
> [BorrowSanitizer](https://arxiv.org/abs/2612.19480)

Tên thứ nhất có chữ *Security*: bảo mật, không cần đọc thêm. Tên thứ hai là tên riêng của một công cụ. Ai chưa biết công cụ đó thì phải mở abstract mới biết bài thuộc công nghệ phần mềm.

## Ý tưởng { #y-tuong }

Bạn vừa làm đúng điều TitleFirst làm: **đọc tên trước, chỉ mở abstract khi tên chưa đủ rõ.**

Máy cần một cách để biết khi nào tên *chưa đủ rõ*. Khi đoán ngành, model cho kèm một con số từ 0 tới 1, gọi là **độ chắc chắn** (*confidence*). Với tên thứ nhất, con số này gần bằng 1. Với tên thứ hai, chỉ 0.17, tức là gần như đoán bừa giữa sáu ngành. TitleFirst đặt một **ngưỡng** (*threshold*):

- độ chắc chắn từ ngưỡng trở lên: lấy luôn kết quả, không đọc abstract;
- thấp hơn ngưỡng: đọc thêm abstract rồi đoán lại.

## Cách làm thí nghiệm { #thi-nghiem }

- **Dữ liệu:** 6 nghìn paper đăng trên arXiv từ 26/10 tới 23/12/2026, mỗi ngành 1 nghìn.
- **Chia ba phần:** 60% để model học, 20% để chọn ngưỡng, 20% để kiểm tra. Phần kiểm tra không được dùng khi chọn ngưỡng.
- **Model:** Naive Bayes, tức là đếm xem từ nào hay xuất hiện ở ngành nào. Đây là model đơn giản, dễ hiểu và chạy nhanh.
- **Chọn ngưỡng:** lấy ngưỡng thấp nhất mà kết quả trên phần chọn ngưỡng không kém cách đọc hết quá 1 điểm phần trăm.
- **Lặp mười lần,** mỗi lần chia dữ liệu một kiểu khác, rồi lấy trung bình. Làm vậy để biết kết quả có phụ thuộc vào may rủi khi chia hay không.

## Sổ ghi kết quả { #ket-qua }

Đây là thứ bạn thường có trong tay khi thí nghiệm vừa xong: nhiều bảng, nhiều con số, chưa rõ cái nào quan trọng. Bốn bước đầu của quy trình sẽ biến đống số này thành một lập luận.

**Bảng 1. Kết quả chính** (trung bình mười lần)

| Cách làm | Đoán đúng | Từ phải đọc mỗi paper | Abstract được mở |
|---|--:|--:|--:|
| Chỉ đọc tên | 68.1% | 10 | 0% |
| Mở abstract ngẫu nhiên, cùng số lượng với TitleFirst | 74.4% | 116 | 51% |
| **TitleFirst** | **79.6%** | **116** | **51%** |
| Đọc hết abstract | 80.3% | 215 | 100% |

**Bảng 2. Abstract giúp thêm bao nhiêu**

| Nhóm paper | Chỉ đọc tên | Đọc hết | Tăng thêm |
|---|--:|--:|--:|
| Model chắc chắn khi đọc tên | 85.3% | 86.7% | 1.4 điểm |
| Model chưa chắc khi đọc tên | 51.8% | 74.3% | 22.5 điểm |

**Bảng 3. Thay đổi ngưỡng**

| Ngưỡng | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 0.95 | 0.99 |
|---|--:|--:|--:|--:|--:|--:|--:|
| Abstract được mở | 9% | 18% | 26% | 34% | 45% | 54% | 68% |
| Đoán đúng | 71.7% | 74.0% | 76.0% | 77.6% | 79.1% | 80.0% | 80.3% |

**Bảng 4. Từng ngành**

| Ngành | Chỉ tên | TitleFirst | Đọc hết | Abstract được mở |
|---|--:|--:|--:|--:|
| Robot | 83.6% | 91.3% | 91.6% | 36% |
| Công nghệ phần mềm | 77.2% | 87.6% | 88.5% | 42% |
| Hình ảnh | 68.2% | 78.2% | 77.0% | 51% |
| Ngôn ngữ | 62.6% | 77.3% | 77.9% | 59% |
| Bảo mật | 63.1% | 73.9% | 76.2% | 55% |
| Học máy | 53.9% | 69.1% | 70.6% | 67% |

**Ghi chú rời**

- Mười lần chia cho kết quả khác nhau: có lần chỉ mở 39% abstract, có lần mở 65%.
- So với đọc hết, TitleFirst kém hơn ở 8 trong 10 lần. Lần kém nhất là 1.6 điểm.
- Tên ngắn khó đoán hơn. Tên tối đa 7 từ: 72% phải mở abstract. Tên từ 13 từ: 44%.
- Hay nhầm nhất: bảo mật với công nghệ phần mềm, học máy với ngôn ngữ.

## Những chỗ còn yếu { #cho-yeu }

Trước khi viết, hãy tự ghi ra những điều người khác có thể hỏi khó. Với TitleFirst có bốn điều:

1. **Ý tưởng dừng sớm khi đã đủ chắc không mới.** Đã có nhiều công trình làm việc tương tự với model lớn và model nhỏ.
2. **Bớt đọc chữ thì được lợi gì?** Với Naive Bayes, đọc 215 từ gần như không tốn gì. Việc này chỉ có ích khi phải trả tiền theo số chữ, hoặc khi người thật phải đọc.
3. **Số abstract phải mở dao động nhiều,** từ 39% tới 65%.
4. **Phạm vi hẹp:** một model đơn giản, sáu ngành gần nhau, chỉ paper tiếng Anh.

Đừng giấu danh sách này. Bước 1 dùng điều 2 để chọn cách nói về ý nghĩa, bước 2 xử lý điều 1, bước 4 xử lý điều 3 và 4.

## Tự chạy lại { #chay-lai }

```bash
cd thi-nghiem
python3 lay_du_lieu.py
python3 chay.py
```

Chỉ cần Python 3.9 trở lên, không cần cài thêm gì. Bước lấy dữ liệu mất vài phút, vì phải nghỉ giữa các lần gọi arXiv.

Tiếp theo: [bước 1, chốt điều bài muốn nói](thong-diep.md).
