# Báo cáo tái hiện S01 — P09 LC-AE

*Sinh tự động lúc 2026-12-06 11:48:01 bởi mục 13 của `P09_Autoencoder_Claude.ipynb`.*

## Tóm tắt

| Hạng mục DoD | Kết quả |
|---|---|
| Chạy sạch (đã dọn cache `Claude outputs/` trước khi chạy) | **ĐẠT** |
| 5 hệ AWGN lệch Eb/N0 ≤ 0.1 dB | **ĐẠT** (5/5) |
| 3 điểm OFDM so với `claude_summary.json` | đã so khớp, lệch tối đa 1.47 dB |
| Môi trường đúng `env.yml` (Python 3.11, Sionna 2.0.1) | **KHÁC** (xem mục 2) |

## 1. Xác nhận chạy sạch

* Yêu cầu xóa cache: **có**; thư mục: `/content/drive/MyDrive/p09c/Claude outputs`; chế độ: `backup`.
* Số file trong thư mục trước → sau khi dọn: **260 → 0** (lúc 2026-12-06 09:18:24).
* Bản cũ được giữ tại: `/content/drive/MyDrive/p09c/Claude outputs_backup_20261206_091824`.
* Kiểm tra sau khi chạy: số file weights/curves/stats **cũ hơn thời điểm dọn** = **0**.
* Bằng chứng: `logs/clean_run.json`, `logs/run_log.txt` (số lần ghi `notebook start`: 1).

## 2. Môi trường và phần cứng

| Thành phần | `env.yml` yêu cầu | Lần chạy này |
|---|---|---|
| Python | 3.11.x | 3.13.16 |
| Sionna | 2.0.1 | 2.0.1 |
| PyTorch | 2.14.1 | 2.14.1+cu130 |

| Phần cứng | Giá trị |
|---|---|
| GPU | Tesla T4 |
| CUDA | 13.0 |
| CPU | x86_64 |
| Số lõi vật lý | 1 |
| Số lõi logic | 2 |
| Hệ điều hành | Linux-6.6.159+-x86_64-with-glibc2.39 |

## 3. Thời gian chạy

| Hạng mục | Thời gian |
|---|---|
| Số phiên chạy (số lần ghi `notebook start`) | 1 |
| Khoảng từ phiên đầu đến phiên cuối (gồm cả thời gian nghỉ giữa các phiên) | 149.3 phút |
| Huấn luyện AWGN (LC-AE-2D + LC-AE-1D) | 0.6 phút |
| Huấn luyện OFDM (mọi mô hình, mọi cấu hình/kênh) | 60.9 phút |
| Mô phỏng BLER AWGN | 5.5 phút |
| Mô phỏng BLER OFDM | 72.9 phút |

## 4. So khớp 5 hệ AWGN (Eb/N0 [dB] tại BLER 1e-2, tiêu chí lệch ≤ 0.1 dB)

Mốc tham chiếu: số liệu lần chạy tham chiếu ghi trong mục 12.1 và 12.4 của notebook. Cột "Lần chạy này" đọc từ `claude_summary.json`.

| Hệ thống | Tham chiếu | Lần chạy này | Lệch [dB] | Kết quả | Đường P09 lưu sẵn |
|---|---:|---:|---:|:---:|---:|
| QAM + APP (baseline P09) | 6.49 | 6.491 | +0.001 | ĐẠT | 6.49 |
| AE-P09, conventional (weights gốc) | 6.09 | 6.103 | +0.013 | ĐẠT | 6.09 |
| AE-P09, RL (weights gốc) | 6.06 | 6.053 | -0.007 | ĐẠT | 6.06 |
| LC-AE-2D (đề xuất) | 6.07 | 6.058 | -0.012 | ĐẠT | — |
| LC-AE-1D (đề xuất) | 6.22 | 6.228 | +0.008 | ĐẠT | — |

Cột cuối chỉ có ý nghĩa với 3 hệ P09 gốc (đường BLER lưu trong `awgn_autoencoder_results`); hai hệ LC-AE không có đường P09.

## 5. So khớp 3 điểm OFDM (Eb/N0 [dB] tại BLER 1e-2, kênh CDL-C)

Mốc tham chiếu: số liệu lần chạy tham chiếu ghi trong mục 12.1 và 12.4 của notebook. DoD không đặt ngưỡng lệch cho OFDM, nên bảng chỉ nêu độ lệch; kèm kiểm tra kết luận định tính.

| Cấu hình | Kênh | Hệ thống | Tham chiếu | Lần chạy này | Lệch [dB] |
|---|---|---|---:|---:|---:|
| 1x1 | CDL-C | perfect | 8.26 | 7.88 | -0.38 |
| 1x1 | CDL-C | B0 | 11.60 | 11.32 | -0.28 |
| 1x1 | CDL-C | B1 | 10.95 | 11.12 | +0.17 |
| 1x1 | CDL-C | LC2D | 8.23 | 7.84 | -0.39 |
| 1x1 | CDL-C | LC1D | 8.23 | 7.83 | -0.40 |
| 1x2 | CDL-C | perfect | 4.28 | 4.27 | -0.01 |
| 1x2 | CDL-C | B0 | 7.39 | 7.42 | +0.03 |
| 1x2 | CDL-C | B1 | 6.32 | 6.33 | +0.01 |
| 1x2 | CDL-C | LC2D | 4.12 | 4.16 | +0.04 |
| 1x2 | CDL-C | LC1D | 4.15 | 4.14 | -0.01 |
| 2x2 | CDL-C | perfect | 18.20 | 18.45 | +0.25 |
| 2x2 | CDL-C | B0 | 21.31 | 22.76 | +1.45 |
| 2x2 | CDL-C | B1 | 20.91 | 22.38 | +1.47 |
| 2x2 | CDL-C | LC2D | 18.19 | 18.45 | +0.26 |
| 2x2 | CDL-C | LC1D | 18.22 | 18.48 | +0.26 |

* 1x1 CDL-C: thứ tự LC-AE-2D < B1 < B0 (cần ít Eb/N0 nhất → nhiều nhất) **giữ nguyên** trong lần chạy này.
* 1x2 CDL-C: thứ tự LC-AE-2D < B1 < B0 (cần ít Eb/N0 nhất → nhiều nhất) **giữ nguyên** trong lần chạy này.
* 2x2 CDL-C: thứ tự LC-AE-2D < B1 < B0 (cần ít Eb/N0 nhất → nhiều nhất) **giữ nguyên** trong lần chạy này.

## 6. File đối chiếu

* `claude_summary.json`: SHA-256 `cb03f8886152c40be0d73c07effab3eca5b28ba2400fdaddbaeba8f396df4731`, 91.4 KB, sửa lần cuối 2026-12-06 11:48:01.
* Thư mục kết quả: `/content/drive/MyDrive/p09c/Claude outputs`.
* Lệnh dựng lại: `conda env create -f env.yml` rồi `jupyter nbconvert --to notebook --execute --inplace P09_Autoencoder_Claude.ipynb`.

## 7. Unit test mục 4.4 (khớp pipeline Sionna)

Chạy lại lúc 2026-12-06 11:48:04 trên GPU/CPU của lần chạy này. Số trong bảng là độ lệch tương đối so với khối gốc của Sionna (càng nhỏ càng khớp).

Ngưỡng đạt: ĥ, phương sai lỗi, x̂, n_eff < 1e-4; LLR chuỗi B0 < 1e-3; LR-LMMSE chol↔eigen < 1e-3.

| Cấu hình | ĥ (LS-nn) | Phương sai lỗi | x̂ (LMMSE) | n_eff | LLR chuỗi B0 | LR ĥ chol↔eigen | LR lỗi chol↔eigen | Kết quả |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| 1x1 | 1.7e-07 | 0.0e+00 | 3.2e-07 | 2.7e-07 | 1.4e-05 | 2.3e-07 | 2.9e-11 | ĐẠT |
| 1x2 | 1.6e-07 | 0.0e+00 | 3.1e-07 | 2.9e-07 | 3.0e-05 | 1.6e-07 | 0.0e+00 | ĐẠT |
| 2x2 | 1.3e-07 | 0.0e+00 | 2.7e-05 | 1.7e-05 | 7.0e-05 | 3.1e-07 | 2.9e-11 | ĐẠT |

**Tổng: 3/3 cấu hình ĐẠT.**

Các bước kiểm tra không in số (đạt nếu không có lỗi): ánh xạ RE dữ liệu/pilot so với `ResourceGridMapper`, và paired seeds (hai hệ thống thấy cùng bit và cùng kênh).

Log gốc của test:

```text
[1x1] LS-nn h 1.7e-07 | err_var 0.0e+00 | LMMSE x_hat 3.2e-07 | no_eff 2.7e-07 | full B0 chain LLR 1.4e-05
[1x1] LR-LMMSE chol vs eigen: h 2.3e-07, err 2.9e-11 | NMSE @12 dB: LS -15.8 dB, LR -34.0 dB (predicted -34.5 dB)
[1x2] LS-nn h 1.6e-07 | err_var 0.0e+00 | LMMSE x_hat 3.1e-07 | no_eff 2.9e-07 | full B0 chain LLR 3.0e-05
[1x2] LR-LMMSE chol vs eigen: h 1.6e-07, err 0.0e+00 | NMSE @12 dB: LS -15.9 dB, LR -34.5 dB (predicted -34.9 dB)
[2x2] LS-nn h 1.3e-07 | err_var 0.0e+00 | LMMSE x_hat 2.7e-05 | no_eff 1.7e-05 | full B0 chain LLR 7.0e-05
[2x2] LR-LMMSE chol vs eigen: h 3.1e-07, err 2.9e-11 | NMSE @12 dB: LS -21.5 dB, LR -37.6 dB (predicted -37.8 dB)
```

## 8. Giao thức đánh giá và thay đổi so với bản thầy gửi

**Số tái hiện trong báo cáo này đến từ giao thức đã giảm ngân sách Monte-Carlo** so với bản gốc. Độ bất định thống kê của mỗi điểm BLER tỉ lệ khoảng 1/√(số lỗi khối), nên bản giảm có sai số lớn hơn: √(200/100) ≈ 1,4 lần ở OFDM và √(1000/300) ≈ 1,8 lần ở AWGN.

| Tham số | Bản thầy gửi | Notebook này |
|---|---:|---:|
| EVAL.target_err | 200 | 100 |
| EVAL.max_cw | 100,000 | 30,000 |
| AWGN_CFG.target_err | 1,000 | 300 |
| AWGN_CFG.max_cw | 128,000 | 50,000 |

Chế độ SMOKE đang bật: **không**.

| Mã đang chạy trong phiên này | Kết quả kiểm tra |
|---|---|
| `train_conventional` có bỏ bước NaN/Inf và cắt gradient ở norm 100 | **Không** |
| `channel_statistics` tính `eigh` trên CPU | **Có** |
| `LRLMMSEEstimator.freeze` tính `eigh` trên CPU | **Có** |

Danh sách từng ô đã thay đổi, lý do và người viết: xem `S01_bang_thay_doi_notebook.md`.

## 9. Chẩn đoán lệch ở 2x2 CDL-C (`perfect` và B0, không huấn luyện)

Nhánh gentle: **có** (bước lưới 1.0 dB). Số codeword tối đa mỗi điểm: lần chạy chính **20,000**, chạy lại **60,000**; `target_err`: 100 và 200. Cùng seed, cùng lưới Eb/N0.

| Hệ | Tham chiếu (thầy) | Lần chạy chính | Lệch | Chạy lại, EVAL gốc | Lệch |
|---|---:|---:|---:|---:|---:|
| perfect | 18.20 | 18.45 | +0.25 | 18.66 | +0.46 |
| B0 | 21.31 | 22.76 | +1.45 | 22.30 | +0.99 |

Hai điểm lưới kẹp BLER = 1e-2 (lỗi khối / số codeword):

| Hệ | Giao thức | Eb/N0 [dB] | Lỗi khối | Codeword | BLER |
|---|---|---:|---:|---:|---:|
| perfect | chính | 18.00 | 124 | 9,216 | 1.35e-02 |
| perfect | chính | 19.00 | 107 | 15,360 | 6.97e-03 |
| perfect | EVAL gốc | 18.00 | 215 | 15,360 | 1.40e-02 |
| perfect | EVAL gốc | 19.00 | 206 | 24,576 | 8.38e-03 |
| B0 | chính | 22.00 | 114 | 9,216 | 1.24e-02 |
| B0 | chính | 23.00 | 115 | 12,288 | 9.36e-03 |
| B0 | EVAL gốc | 22.00 | 200 | 18,432 | 1.09e-02 |
| B0 | EVAL gốc | 23.00 | 203 | 24,576 | 8.26e-03 |

**Nhận xét tự động (xét riêng từng hệ, theo chiều lệch so với số tham chiếu):**

* **perfect:** tăng ngân sách làm độ lệch **tăng** từ +0.25 lên +0.46 dB, nên ngân sách Monte-Carlo **không** giải thích được độ lệch của hệ này.
* **B0:** tăng ngân sách làm độ lệch giảm từ +1.45 xuống +0.99 dB, nên ngân sách Monte-Carlo giải thích được **một phần**; phần còn lại (+0.99 dB) **chưa giải thích được** bằng ngân sách.

### 9.1 Độ phân tán giữa các seed (mục 13.4)

Giao thức gốc: `target_err`=200, trần 60,000 codeword/điểm, nhánh gentle: có. Seed 0 là lần chạy lại ở mục 13.3; seed 1 trở đi là các seed khác. Cột "min lỗi@kẹp" là số lỗi khối nhỏ nhất trong hai điểm lưới kẹp BLER 1e-2. Bảng đầy đủ: `diag_2x2_CDL-C_seeds.csv`.

| Seed | perfect @1e-2 [dB] | B0 @1e-2 [dB] | B0 − perfect [dB] | perfect min lỗi@kẹp | B0 min lỗi@kẹp |
|---:|---:|---:|---:|---:|---:|
| 0 | 18.66 | 22.30 | 3.64 | 206 | 200 |
| 1 | 18.55 | 22.19 | 3.64 | 200 | 204 |
| 2 | 18.63 | 20.61 | 1.98 | 205 | 236 |
| 3 | 19.28 | 21.90 | 2.62 | 205 | 207 |
| 4 | 18.82 | 21.59 | 2.77 | 233 | 201 |
| 5 | 18.82 | 21.85 | 3.03 | 226 | 200 |
| 6 | 18.50 | 21.94 | 3.44 | 209 | 210 |
| 7 | 18.73 | 20.96 | 2.23 | 213 | 210 |
| 8 | 18.93 | 21.59 | 2.66 | 210 | 207 |
| 9 | 18.74 | 21.38 | 2.64 | 225 | 206 |
| 10 | 18.81 | 22.32 | 3.50 | 216 | 204 |

Thống kê qua 11 seed (gồm seed 0):

* **perfect:** tham chiếu 18.20 dB; trung bình 18.77 (lệch +0.57), độ lệch chuẩn 0.21, min 18.50, max 19.28; số seed có ngưỡng ≤ tham chiếu: 0/11.
  * Mọi seed đều cao hơn tham chiếu, nên độ lệch của `perfect` **ổn định** và dao động giữa các seed **không** giải thích được; nguyên nhân **chưa giải thích được**.
* **B0:** tham chiếu 21.31 dB; trung bình 21.69 (lệch +0.38), độ lệch chuẩn 0.54, min 20.61, max 22.32; số seed có ngưỡng ≤ tham chiếu: 2/11.
  * Tham chiếu nằm trong dải dao động giữa các seed, nên độ lệch của `B0` có thể do khác seed (kênh ngẫu nhiên).

**Giả thuyết chưa kiểm chứng:** khác biệt môi trường chạy. Lần chạy này: Python 3.13.16, PyTorch 2.14.1+cu130, GPU Tesla T4. Lần chạy tham chiếu: Windows, RTX A2000, i9-13900 (mục 12.2); `env.yml` yêu cầu Python 3.11. Em chưa chạy lại trên môi trường tham chiếu nên chưa biết đây có phải nguyên nhân hay không.
