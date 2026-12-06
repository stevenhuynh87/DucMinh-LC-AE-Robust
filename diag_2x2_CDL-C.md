## 9. Chẩn đoán lệch ở 2x2 CDL-C (`perfect` và B0, không huấn luyện)

Nhánh gentle: **có** (bước lưới 2.0 dB). Số codeword tối đa mỗi điểm: lần chạy chính **2,000**, chạy lại **2,000**; `target_err`: 20 và 20. Cùng seed, cùng lưới Eb/N0.

| Hệ | Tham chiếu (thầy) | Lần chạy chính | Lệch | Chạy lại, EVAL gốc | Lệch |
|---|---:|---:|---:|---:|---:|
| perfect | 18.20 | — | — | — | — |
| B0 | 21.31 | — | — | — | — |

Hai điểm lưới kẹp BLER = 1e-2 (lỗi khối / số codeword):

| Hệ | Giao thức | Eb/N0 [dB] | Lỗi khối | Codeword | BLER |
|---|---|---:|---:|---:|---:|
| perfect | chính | — | — | — | không có điểm cắt BLER 1e-2 (đường dừng ở 13.00 dB, BLER 3.91e-02) |
| perfect | EVAL gốc | — | — | — | không có điểm cắt BLER 1e-2 (đường dừng ở 13.00 dB, BLER 3.91e-02) |
| B0 | chính | — | — | — | không có điểm cắt BLER 1e-2 (đường dừng ở 17.00 dB, BLER 2.99e-02) |
| B0 | EVAL gốc | — | — | — | không có điểm cắt BLER 1e-2 (đường dừng ở 17.00 dB, BLER 2.99e-02) |
