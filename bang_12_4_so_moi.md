# Bảng 12.4 (AWGN): số đo của lần chạy Colab cuối

Trong notebook `P09_Autoencoder_Claude_(3).ipynb`, bảng 12.4 giữ đúng **số gốc của P09** (theo nhận xét của thầy). File này ghi **số của lần chạy Colab cuối** (log mục 3.2, kết thúc lúc 2026-12-06 09:24:48, GPU Tesla T4), đặt cạnh số gốc.

**Cách tính.** Từ các điểm BLER in ra ở mục 3.2 (lưới 0,5 dB), Eb/N0 tại mức BLER mục tiêu được nội suy tuyến tính theo log10(BLER) giữa hai điểm lưới chứa mức đó. Cách này cho lại đúng cột 10^-2 trong `repro_report_S01.md` (6,491; 6,103; 6,053; 6,058; 6,228), nên dùng cùng cách cho 10^-3 và 10^-4. Giao thức của lần chạy này là giao thức đã giảm ngân sách Monte-Carlo (`AWGN_CFG.target_err` = 300 và `max_cw` = 50 000, so với 1 000 và 128 000 ở bản gốc; xem A4 và A5 trong `S01_bang_thay_doi_notebook.md`).

## Eb/N0 [dB] tại BLER mục tiêu (số gốc → lần chạy cuối)

| Hệ thống | Tham số | 10^-2 | 10^-3 | 10^-4 |
|---|---:|---|---|---|
| QAM + APP (baseline P09) | 0 | 6,49 → 6,491 | 6,89 → 6,912 | 7,37 → > 7,5 (không đo được) |
| AE-P09 conventional (weights gốc) | 17 926 | 6,09 → 6,103 | 6,54 → 6,530 | 6,96 → 6,999 |
| AE-P09 RL (weights gốc) | 17 926 | 6,06 → 6,053 | 6,48 → 6,468 | 6,91 → 6,903 |
| **LC-AE-2D** | **34** | **6,07 → 6,058** | 6,48 → 6,424 | 6,87 → 6,890 |
| LC-AE-1D | 6 | 6,22 → 6,228 | 6,67 → 6,681 | 7,20 → 7,164 |

Ghi chú:
- **QAM ở 10^-4:** tại 7,5 dB BLER là 1,196e-4 (6 lỗi khối trên 50 176 codeword), còn tại 8,0 dB là 0 lỗi, nên không nội suy được. Chỉ biết Eb/N0 cần để đạt 10^-4 lớn hơn 7,5 dB.
- **Cột 10^-4 kém chắc chắn hơn:** ở các điểm quanh 10^-4 chỉ có khoảng 1 đến 11 lỗi khối (ví dụ AE-P09 conventional 5 lỗi ở 7,0 dB, LC-AE-2D 3 lỗi), nên sai số thống kê lớn hơn nhiều so với cột 10^-2 (khoảng 300 lỗi).
- **Cột 10^-2** lệch tối đa 0,013 dB so với số gốc, nằm trong tiêu chí 0,1 dB của mục 13.

## Số đã từng sửa trong ô 12.4 (không rõ nguồn)

Nội dung ô 12.4 trước khi khôi phục có các số khác với cả số gốc lẫn số của lần chạy cuối ở trên (ví dụ QAM ở 10^-3 là 6,94, trong khi lần chạy cuối cho 6,912). Em chưa xác nhận được các số này đến từ lần chạy nào, nên không dùng chúng làm số của lần chạy cuối. Nguyên văn ô đó được giữ lại bên dưới để đối chiếu.

### 12.4 AWGN (tái hiện P09)

| Hệ thống | Tham số | $10^{-2}$ | $10^{-3}$ | $10^{-4}$ |
|---|---:|---:|---:|---:|
| QAM + APP (baseline P09) | 0 | 6.49 | 6.94 | > 7.5 (không đo được) |
| AE-P09 conventional (weights gốc) | 17 926 | 6.09 | 6.54 | 7.05 |
| AE-P09 RL (weights gốc) | 17 926 | 6.06 | 6.49 | 6.90 |
| **LC-AE-2D** | **34** | **6.07** | **6.45** | **6.86** |
| LC-AE-1D | 6 | 6.22 | 6.66 | 7.18 |

* Đường BLER tái hiện khớp với đường P09 đã lưu tại BLER 1e-2 và 1e-3: lệch ≤ 0.045 dB trên QAM, AE-conv và AE-RL. Tại 1e-4 chưa đủ thống kê để kết luận, vì đường P09 chỉ có 1 lỗi trên 128 000 codeword ở 7.5 dB với AE-conv và AE-RL. Ngưỡng QAM tại 1e-4 không đo được vì đường tái hiện có 0 lỗi ở 8.0 dB.
* **LC-AE-2D bằng hoặc tốt hơn AE-P09** ở 1e-2 và 1e-3 (ở 1e-4 chênh lệch chưa đủ thống kê), trong khi chỉ có 34 tham số, huấn luyện khoảng 0.5 phút, và demapper tốn 2.3 kFLOP/symbol so với 35.6 kFLOP (÷15).
* LC-AE-1D tốt hơn QAM khoảng 0.27–0.28 dB (ở 1e-2 và 1e-3) nhưng kém AE-P09 khoảng 0.12–0.28 dB. Đây là cái giá của ràng buộc tích I/Q, và đúng như rủi ro đã nêu trong plan.
