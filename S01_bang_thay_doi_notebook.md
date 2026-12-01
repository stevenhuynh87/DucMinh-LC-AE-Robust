# Bảng thay đổi notebook `P09_Autoencoder_Claude_fixed.ipynb` so với bản gốc (S01)

> **BẢN NHÁP.** Cột "Vì sao" và "Ai viết" của các dòng em tự thay đổi để `[em điền]`. Em phải điền đúng sự thật, và ghi rõ nếu có dùng AI.
> Bản gốc để so sánh: `P09_Autoencoder_Claude_filegoc.ipynb` (64 ô). Bản hiện tại là bản cuối `[em điền: tên file bản nộp]`: 83 ô, **28 ô khác bản gốc** (số ô đếm từ 0 trong bản hiện tại).
> Bảng này lập bằng `diff_notebooks.py` rồi đối chiếu từng ô; chạy lại: `python diff_notebooks.py P09_Autoencoder_Claude_filegoc.ipynb <tên file bản cuối>`.
>
> **Cập nhật 2026-11-30.** So với bảng nháp trước (bản 83 ô, 27 ô khác): xóa 2 ô (ô 7 và ô 8 cũ), sửa ô mô tả 13.3 và ô code 13.3, thêm mục 13.4 (một ô markdown và một ô code), thêm một gạch đầu dòng vào mục 12.5. Vì xóa 2 ô đầu notebook nên **mọi số ô từ ô 9 cũ trở đi giảm 2** trong bảng này. Con số 28 được suy ra từ các thay đổi đó (27 − 2 + 3), chưa chạy lại `diff_notebooks.py` để xác nhận; cần chạy lại trước khi nộp.

## A. Thay đổi ảnh hưởng số liệu hoặc cách đo

| # | Ô | Thay đổi | Bản gốc | Bản hiện tại | Vì sao | Ai viết | Ảnh hưởng đến số liệu |
|---|---:|---|---|---|---|---|---|
| A1 | 10 | `EVAL.target_err` | 200 | 100 | Colab hết hạn mức GPU; giảm ngân sách Monte-Carlo để chạy kịp | Em đưa notebook cho Claude (AI của Anthropic) sửa | Có: mỗi điểm BLER OFDM có ít lỗi khối hơn, nhiễu hơn (sai số ≈ 1/√số lỗi, lớn hơn khoảng 1,4 lần). |
| A2 | 10 | `EVAL.max_cw` | 100 000 | 30 000 | Colab hết hạn mức GPU; giảm ngân sách Monte-Carlo để chạy kịp | Em đưa notebook cho Claude (AI của Anthropic) sửa | Có, cho các cấu hình không phải MIMO. |
| A3 | 10 | `EVAL.gentle_max_cw` | 60 000 | 20 000 | Colab hết hạn mức GPU; giảm ngân sách Monte-Carlo để chạy kịp | Em đưa notebook cho Claude (AI của Anthropic) sửa | **Có, và thầy chưa nêu.** 2x2 dùng nhánh "gentle", nên số codeword tối đa mỗi điểm giảm 3 lần; `max_cw` không áp dụng cho 2x2. Đã xử lý ở mục 13.3: chạy lại `perfect` và B0 với `gentle_max_cw = 60 000` (xem mục C). |
| A4 | 10 | `AWGN_CFG.target_err` | 1000 | 300 | Colab hết hạn mức GPU; giảm ngân sách Monte-Carlo để chạy kịp | Em đưa notebook cho Claude (AI của Anthropic) sửa | Có: sai số AWGN lớn hơn khoảng 1,8 lần. Thầy xác nhận 5/5 hệ AWGN vẫn lệch ≤ 0,013 dB. |
| A5 | 10 | `AWGN_CFG.max_cw` | 128 000 | 50 000 | Colab hết hạn mức GPU; giảm ngân sách Monte-Carlo để chạy kịp | Em đưa notebook cho Claude (AI của Anthropic) sửa | Có, như A4. |
| A6 | (ô 8 cũ) | `train_conventional` bản vá: bỏ bước NaN/Inf, cắt gradient ở norm 100 | không có | **đã xóa khỏi bản cuối** (hàm chỉ còn một định nghĩa, ở ô 21) | Bản vá chưa từng có hiệu lực vì ô định nghĩa gốc (ô 23 cũ, nay ô 21) chạy sau và ghi đè nó. Lý do xóa: `[em điền]` | Bản vá: theo trí nhớ của em, em đưa cho Claude sửa trong một cuộc trò chuyện khác (em chưa xác nhận lại). Việc xóa: `[em điền]` | **Không.** Ở lần chạy SMOKE trên bản còn ô này, ô 13.2 ghi kết quả kiểm tra "Không" (bản vá không chạy). Xóa ô này đưa `train_conventional` về đúng bản gốc. |
| A7 | 36 | `channel_statistics`: thêm `assert` NaN/Inf, `eigh` chạy trên CPU | `torch.linalg.eigh(Rf)` trên thiết bị đang dùng, không `assert` | `eigh(Rf.cpu())`, có `assert` | Báo lỗi sớm khi có NaN/Inf và tính `eigh` trên CPU (suy ra từ mã; em chưa xác nhận lại lý do) | Theo trí nhớ của em, em đưa cho Claude sửa trong một cuộc trò chuyện khác (em chưa xác nhận lại) | Chỉ đổi nơi tính; dự kiến khác ở mức sai số làm tròn. [em điền: đã đo hay chưa] |
| A8 | 30 | `LRLMMSEEstimator.freeze` bị thay bằng `_freeze_cpu` (`eigh` trên CPU, complex128, có `assert`) | `eigh` trên thiết bị đang dùng (ô 29) | trên CPU | Báo lỗi sớm khi có NaN/Inf và tính `eigh` trên CPU (suy ra từ mã; em chưa xác nhận lại lý do) | Theo trí nhớ của em, em đưa cho Claude sửa trong một cuộc trò chuyện khác (em chưa xác nhận lại) | Như A7. |
| A9 | 70 | Bảng 12.4 (AWGN) và nhận xét: cột BLER 1e-3, 1e-4 đổi số (ví dụ QAM 1e-3: 6,89 → 6,94; 1e-4: 7,37 → "> 7,5, không đo được"); nhận xét đổi ("huấn luyện 11 giây" → "khoảng 0,5 phút") | số bản gốc | số đã sửa | Cập nhật bảng và nhận xét theo lần chạy đã giảm ngân sách (suy ra từ nội dung; em chưa xác nhận lại lý do) | Theo trí nhớ của em, em đưa cho Claude sửa trong một cuộc trò chuyện khác (em chưa xác nhận lại) | Cột 1e-2 (mốc so khớp 6,49 / 6,09 / 6,06 / 6,07 / 6,22) **không đổi**. Mục 13 chỉ dùng cột 1e-2. |

## B. Thay đổi môi trường, Colab, ghi log (không đổi thuật toán)

| Ô | Bản gốc | Thay đổi | Vì sao | Ai viết | Ảnh hưởng đến số liệu |
|---:|---|---|---|---|---|
| 3 | không có | Bản đầu: `!pip install sionna==2.0.1`. Bản hiện tại: ô kiểm tra Python 3.11 và Sionna 2.0.1 | Khớp `env.yml` | Bản đầu: [em điền]. Bản hiện tại: Claude (AI) | Không |
| 4 | không có | `P09C_SMOKE`: bản đầu ghi đè `'0'`, bản hiện tại dùng `setdefault` | Cho phép bật SMOKE từ ngoài | Bản đầu: [em điền]. Bản hiện tại: Claude (AI) | Không |
| 5 | không có | Bản đầu: xóa thư mục `Claude outputs` cục bộ và mount Google Drive ở ô riêng. Bản hiện tại: gộp thành một ô xóa đúng thư mục trên Drive, ghi `clean_run.json` | Bản đầu xóa nhầm thư mục nên cache cũ trên Drive vẫn bị nạp | Bản đầu: [em điền]. Bản hiện tại: Claude (AI) | Không (đảm bảo chạy sạch) |
| 6 | không có | In thông tin GPU; bản hiện tại không lỗi khi máy không có GPU | Máy CPU bị lỗi | Bản đầu: [em điền]. Bản hiện tại: Claude (AI) | Không |
| 7 cũ | không có | `TRAIN_BATCH = 32`: **đã xóa khỏi bản cuối** | Trùng với `TRAIN_BATCH = 32` đã có trong ô 10 (khối `EVAL`, cùng giá trị), nên xóa không làm biến thiếu. Lý do xóa: `[em điền]` | Ô thêm: [em điền]. Việc xóa: [em điền] | Không |
| 7 (ô 9 cũ) | ô nhập thư viện | Thêm ghi bằng chứng xóa cache vào `run_log.txt` | Bằng chứng chạy sạch | Claude (AI) | Không |
| 25 (ô 27 cũ) | không có | Bảng so khớp AWGN với P09 gốc và bảng thời gian chạy (ghi `repro_tables.md`) | Đối chiếu P09 | [em điền] | Không (chỉ tính bảng) |

## C. Do Claude (AI) viết sau các nhận xét của thầy

Em đã dùng Claude (trợ lý AI của Anthropic) và em đã yêu cầu các thay đổi này, gồm các nhận xét của thầy về mục "Giải thích lệch ở 2x2 CDL-C" và mục "Môi trường một lệnh". **Không ô nào đổi thuật toán huấn luyện hay cách đo BLER.**

| Ô | Nội dung | Vì sao | Ảnh hưởng đến số liệu |
|---:|---|---|---|
| 0 | Ghi chú: hộp "Kết quả chính" là số tham chiếu | Tránh nhầm số tham chiếu với số lần chạy này | Không |
| 2 | Viết lại mục 1: một lệnh dựng môi trường, quy trình chạy sạch | Yêu cầu của thầy | Không |
| 8 | Kiểm tra đủ 3 file P09 gốc trước khi chạy | Báo lỗi sớm trên máy sạch | Không |
| 20 | Mục 3.1b: vì sao BCE là loss (nối BMD ↔ BCE) | Thầy sẽ hỏi ở buổi kiểm tra miệng | Không |
| 57, 58 | Benchmark không gọi lệnh CUDA khi máy không có GPU | Lỗi `Torch not compiled with CUDA enabled` trên máy CPU | Chỉ các số đo GPU (ghi là "—" trên máy CPU); trên GPU không đổi |
| 65 | Ghi chú nguồn số liệu mục 12 (nêu rõ 12.4 đã sửa) | Số mục 12 là số của lần chạy tham chiếu | Không |
| 71 | **Mục 12.5 (Hạn chế): thêm một gạch đầu dòng** về dao động ngưỡng BLER 1e-2 ở 2x2 CDL-C giữa 11 seed và phần lệch của `perfect` chưa giải thích được | Thầy chỉ ra độ lệch ở 2x2 CDL-C; cần ghi trung thực trong phần hạn chế | Không (chỉ văn bản; số trong gạch đầu dòng là số của lần chạy Colab ở mục 13.3 và 13.4) |
| 73, 74 | Mục 13: tự sinh `repro_report_S01.md` | Yêu cầu báo cáo tái hiện | Không |
| 75, 76 | 13.1: chạy lại unit test mục 4.4 và ghi kết quả | Yêu cầu của kế hoạch S01 | Không |
| 77, 78 | 13.2: ghi giao thức Monte-Carlo và phiên bản mã đang chạy | Thầy yêu cầu nêu thay đổi ảnh hưởng số liệu | Không |
| 79, 80 | 13.3: chạy lại `perfect` và B0 ở 2x2 CDL-C với `EVAL` gốc. **Đã sửa:** `EVAL_GOC` thêm `gentle_max_cw = 60 000` (có điều kiện `P09C_SMOKE`: ở SMOKE dùng `EVAL` thu nhỏ); ô mô tả viết lại cho khớp | Bản đầu của ô chỉ đặt `target_err = 200` và `max_cw = 100 000`; 2x2 CDL-C đi nhánh gentle nên trần thực tế vẫn là 20 000 (A3), tức "EVAL gốc" chưa phải gốc | Không (chỉ chẩn đoán) |
| 81, 82 | **13.4 (mới):** ô markdown mô tả và ô code chạy `perfect` và B0 ở 2x2 CDL-C với nhiều seed (10 seed ở chế độ thường, 1 seed ở SMOKE), ghi `diag_2x2_CDL-C_seeds.csv` | Thầy chỉ ra nguyên nhân nằm ở khâu đánh giá; cần biết độ lệch có nằm trong dao động giữa các seed hay không | Không (chỉ chẩn đoán) |

## D. Tuyên bố cho báo cáo

Số tái hiện trong `repro_report_S01.md` đến từ giao thức đã **giảm ngân sách Monte-Carlo** (A1 đến A5). Em có dùng Claude (AI) để viết các ô ở mục C và để viết lại các ô 3 đến 6 ở mục B. Các thay đổi A1 đến A5 do em đưa notebook cho Claude sửa vì Colab hết hạn mức GPU. Theo trí nhớ của em, A7 đến A9 cũng do em đưa cho Claude sửa trong một cuộc trò chuyện khác; em chưa xác nhận lại. Bản vá A6 đã bị xóa khỏi bản cuối; nó chưa từng có hiệu lực vì ô gốc định nghĩa lại `train_conventional` sau nó. [em điền: các ô còn lại ở mục B do ai viết, vì sao].

**Về độ lệch ở 2x2 CDL-C (mục 13.3 và 13.4).** Lần chạy lại đầu tiên ở ô 13.3 chưa dùng giao thức gốc, vì `gentle_max_cw` vẫn là 20 000 (kế thừa từ A3). Em đã sửa thành 60 000 và chạy lại; kết quả cùng độ phân tán qua 11 seed ghi ở mục 9 của `repro_report_S01.md` và mục 12.5 của notebook. Kết quả cho thấy độ lệch của `perfect` và B0 không đến từ huấn luyện; phần lớn độ lệch của B0 nằm trong dao động giữa các seed, còn `perfect` vẫn lệch ổn định khoảng +0,57 dB mà em chưa giải thích được.

**Về môi trường.** Em dựng `p09c` bằng `conda env create -f env.yml` và chạy SMOKE trong `p09c` (Windows, CPU). Phải đặt `KMP_DUPLICATE_LIB_OK=TRUE` mới chạy được vì lỗi OpenMP `OMP: Error #15`; đây là cách vượt lỗi không an toàn, nên em chỉ dùng cho bản SMOKE (xem mục 10 của `repro_report_S01.md`). Lần chạy SMOKE đó thực hiện trên bản notebook 84 ô, **trước khi** xóa ô 7 và ô 8 cũ, sửa ô mô tả 13.3, thêm ô markdown 13.4 và thêm gạch đầu dòng ở 12.5; các thay đổi này không đổi dòng code nào đang chạy, trừ việc xóa hai ô đã nêu. Bản nộp (83 ô) `[em điền: đã hay chưa chạy lại SMOKE trong p09c trên bản nộp]`.
