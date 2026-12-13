# Reading Note R06: Sionna (Hoydis et al., 2022) và Sionna 2.0.1

- **Mã tài liệu:** R06
- **Người đọc:** Lê Đức Minh
- **Ngày đọc:** 28/11/2026

## 1. Vấn đề bài giải quyết
Nghiên cứu lớp vật lý 6G cần bộ mô phỏng liên kết nhanh, khả vi đầu-cuối và tích hợp được mạng nơ-ron, điều các công cụ hiện có còn thiếu. Bài giới thiệu Sionna, thư viện mã nguồn mở tăng tốc GPU cho mô phỏng liên kết.

## 2. Phương pháp (như bài trình bày)
- Bài (2022) mô tả Sionna trên TensorFlow/Keras: mỗi khối là một lớp Keras; thuật toán viết bằng phép tensor theo lô để chạy song song trên GPU.
- **Khả vi đầu-cuối:** gradient chảy qua kênh và các khối, nên có thể thay một khối (ví dụ Demapper) bằng mạng nơ-ron.
- **Tính năng:** FEC (5G LDPC, Polar...), kênh 3GPP TR 38.901, OFDM/MIMO. Ray tracing và CUDA tùy biến chỉ là hướng mở rộng dự kiến, không phải tính năng có sẵn.

## 3. Giả định về kênh và CSI
- **Bài:** kênh thống kê 3GPP hoặc CIR nạp từ dữ liệu; ước lượng LS tại pilot rồi nội suy.
- **Notebook:** CDL, CSI từ LS (`nn`) kèm phương sai lỗi; có hệ tham chiếu CSI hoàn hảo.

## 4. Baseline và thước đo
Bài giới thiệu thư viện, so sánh tính năng với MATLAB, QuaDRiGa, Vienna 5G, AFF3CT, không đo BLER. Dự án dùng Sionna làm chuẩn: unit test (mục 2.3, 4.4) đo độ lệch tương đối của khối tự viết.

## 5. Kết quả chính
Đóng góp là thư viện mã nguồn mở (giấy phép Apache-2.0), không phải số liệu hiệu năng.

## 6. Hạn chế (bài tự nêu và SV nhận thấy)
- **Bài nêu:** ray tracing và CUDA tùy biến chưa có; gắn với TensorFlow.
- **SV nhận thấy:** bản TensorFlow đã lỗi thời so với 2.0.1; notebook tự viết lại một số khối nên cần unit test để đối chiếu.

## 7. Điều dự án này dùng lại
- **Lưới OFDM:** `ResourceGrid` 14 ký hiệu $\times$ FFT 128, SCS $30\text{ kHz}$, 116 sóng mang hữu dụng (guard `[5, 6]`, DC null), không CP.
- **Pilot Kronecker:** chuỗi QPSK không chồng nhau cho từng stream, lặp ở ký hiệu 2 và 11 ($1\times 1$: 232 pilot/stream; $2\times 2$: 116, xen kẽ).
- **`normalize_channel=True`:** chuẩn hóa kênh, năng lượng trung bình mỗi RE bằng 1.
- **`LSChannelEstimator("nn")`:** $\hat{h} = y \cdot p^* / |p|^2$ tại pilot, phương sai lỗi $N_0 / |p|^2$, rồi nội suy lân cận gần nhất.
- **`LMMSEEqualizer` (mục 4.3):** $S = N_0 + \text{tổng phương sai lỗi kênh}$; $G = H^H(HH^H + S)^{-1}$; $\hat{x} = \text{diag}(GH)^{-1} G y$; $N_{0,\text{eff}} = 1 / \text{diag}(GH) - 1$.

## 8. Điều dự án này khác, và vì sao khác là có ý nghĩa
Notebook dùng Sionna 2.0.1 trên PyTorch, trong khi bài báo mô tả TensorFlow. Các khác biệt API chính:
- **(a)** Khối kế thừa `torch.nn.Module` (qua `Block`), không phải `tf.keras.layers.Layer`.
- **(b)** Các khối nằm dưới `sionna.phy`, ray tracing tách thành gói `sionna-rt`.
- **(c)** Precision, device, seed đặt qua `sionna.phy.config`.
- **(d)** `Block` hỗ trợ `torch.compile`.

**Ý nghĩa:** không thể dùng nguyên API trong bài báo mà phải cập nhật theo kiến trúc PyTorch của Sionna 2.0.1.

## 9. Câu hỏi cho Dr. Huynh
1. Ray tracing nay là gói `sionna-rt` riêng; dự án có cần nó hay chỉ giữ kênh CDL?
2. Nên dùng thẳng khối Sionna trong đường huấn luyện, hay giữ bản tự viết kèm unit test?

## 10. Câu trích dẫn sẵn dùng (kèm DOI đã mở kiểm)
> Sionna là thư viện mã nguồn mở tăng tốc GPU cho mô phỏng liên kết, khả vi đầu-cuối. (diễn giải)

J. Hoydis et al., *arXiv:2203.11854*, 22 Mar 2022 (v2: 20 Mar 2023). DOI: `10.48550/arXiv.2203.11854` (đã mở kiểm).