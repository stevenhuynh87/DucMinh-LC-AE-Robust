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
