# Công cụ và phần mềm

Đề tài thuộc loại này khi bạn làm ra thứ người khác **cài về dùng**: một thư viện, một phần mềm, một hệ thống. Nhiều hội nghị có mục riêng cho loại bài này, thường gọi là *demo* hoặc *system demonstrations*.

## Người đọc sẽ hỏi gì { #cau-hoi }

1. Việc này bây giờ đang được làm **bằng cách nào**, khổ ở đâu?
2. Dùng công cụ này thì **làm được gì** mà trước đây không làm được, hoặc làm rất lâu?
3. Đã có ai **dùng thật** chưa?
4. Lấy ở đâu, cần gì để chạy?

Lỗi hay gặp là liệt kê tính năng: *hệ thống hỗ trợ A, B, C, D*. Người đọc muốn biết **một việc** của họ dễ đi ra sao.

## Bài thật viết thế nào { #bai-that }

**[CheckList](https://arxiv.org/abs/2005.04118)** (kiểm tra model ngôn ngữ theo kiểu kiểm tra phần mềm). Abstract đi theo thứ tự: cách đánh giá quen thuộc (độ chính xác trên phần kiểm tra) thường cho cảm giác model tốt hơn thực tế → ý tưởng mượn từ ngành phần mềm → công cụ gồm những gì → **ba bằng chứng về người dùng**: tìm ra lỗi ở cả model thương mại lẫn model nghiên cứu; một nhóm làm sản phẩm tìm thêm được lỗi ở model đã kiểm tra kỹ; và trong một thử nghiệm với người dùng, người có công cụ viết được gấp đôi số bài kiểm tra, tìm được gần gấp ba số lỗi.

Phần đáng học là loại bằng chứng. Bài công cụ không chứng minh bằng độ chính xác, mà bằng việc **con người làm được nhiều hơn**.

## Khung abstract { #khung }

| Câu | Khung |
|--:|---|
| 1 | *[Users] often need to [job].* |
| 2 | *Today they do this by [manual way], which [cost or risk].* |
| 3 | *We present [NAME], a tool that [main action].* |
| 4 | *Given [input], [NAME] [step] and [step], so the user can [result].* |
| 5 | *In a study with [n] users, [NAME] reduced / increased [measure] from [a] to [b].* |
| 6 | *It requires [condition] and does not [limit].* |
| 7 | *[NAME] is available at [link] under [license].* |

**Ví dụ điền: RunDiff** (ví dụ giả định, số liệu chỉ để minh họa)

> <b class="so">1</b> When an AI agent fails at a task, its developer must find the step where the run went wrong. <b class="so">2</b> Today this means reading a log of hundreds of steps, although the same agent often succeeds on the same task in another run. <b class="so">3</b> We present RunDiff, a tool that compares a failed run with a successful one and shows where they first differ in a way that matters. <b class="so">4</b> Given the two logs, RunDiff aligns their steps, skips differences that lead to the same result, and highlights the first one that does not. <b class="so">5</b> In a study with 12 developers, the median time to find the wrong step fell from 15 to 6 minutes. <b class="so">6</b> RunDiff needs at least one successful run of the same task, so it cannot help with tasks the agent never solves. <b class="so">7</b> The tool is open source and works with plain text logs.

Bốn điều nên học từ ví dụ này:

- Câu 1 và 2 tả **công việc của người dùng**, chưa nhắc gì tới công cụ.
- Vế *although the same agent often succeeds* chính là quan sát làm nên ý tưởng.
- Câu 5 đo thời gian của con người.
- Câu 6 nói khi nào **không** dùng được. Người đọc tin công cụ hơn khi biết giới hạn của nó.

## Dàn ý introduction { #dan-y }

| Đoạn | Câu chủ đề mẫu |
|--:|---|
| 1 | *(kể một lần dùng thật)* *A developer runs an agent overnight and finds that ...* |
| 2 | *Existing tools show [x] but leave [y] to the user.* |
| 3 | *[NAME] does [y] by ...* (kèm ảnh chụp màn hình hoặc một đoạn lệnh ngắn) |
| 4 | *We designed [NAME] around [two or three principles].* |
| 5 | *In a study with [users], ...* |

Hình đầu tiên nên là ảnh chụp công cụ đang giải đúng tình huống của đoạn 1.

## Bằng chứng tối thiểu { #bang-chung }

- [ ] So với cách người ta đang làm, kể cả làm bằng tay.
- [ ] Ít nhất vài người dùng thật ngoài nhóm phát triển, và nói rõ họ là ai.
- [ ] Một trường hợp dùng đầy đủ từ đầu tới cuối.
- [ ] Đường dẫn chạy được, giấy phép, hướng dẫn cài đặt.
- [ ] Tốc độ và kích thước dữ liệu lớn nhất đã thử.

??? question "Không có điều kiện làm thử nghiệm với người dùng thì sao?"
    Có thể thay bằng: đếm số bước phải làm trước và sau; tự làm lại một nhiệm vụ đã công bố rồi so kết quả; dùng công cụ để tìm ra một điều mới trong dữ liệu công khai. Nhưng khi đó đừng viết *improves productivity*, vì chưa đo năng suất của ai cả.

## Chỗ dễ bị hỏi lại { #hoi-lai }

| Câu viết | Người đọc hỏi | Viết rõ hơn |
|---|---|---|
| *user-friendly* | ai nói vậy? | *new users finished the task in ... minutes* |
| *supports many features* | cái nào giúp được việc đang cần? | chọn một việc chính |
| *easy to extend* | thêm một phần mới mất bao nhiêu dòng? | *a new log format takes about 20 lines* |
| *state-of-the-art platform* | so bằng gì? | bỏ |

## Tới lượt bạn { #toi-luot }

1. Kể một lần chính bạn khổ sở vì chưa có công cụ này. Đó là đoạn 1.
2. Chọn **một** việc chính. Các tính năng khác để ở phần sau.
3. Tìm ba người ngoài nhóm dùng thử, bấm giờ, ghi lại chỗ họ kẹt.
4. Điền bảy câu trong khung.

**Đạt khi:** đọc xong abstract, người đọc biết ngay mình có thuộc nhóm nên dùng công cụ này không.

Quay lại [bảng chọn loại bài](index.md), hoặc viết tiếp theo [các bước chung](../quy-trinh/abstract.md).
