# Reading Note R01: Deep Learning for the Physical Layer (O'Shea & Hoydis, 2017)

- **Mã tài liệu:** R01
- **Người đọc:** Lê Đức Minh
- **Ngày đọc:** 28/11/2026

## 1. Vấn đề bài giải quyết
Hệ thống vô tuyến chia thành các khối riêng (mã hóa, điều chế, ước lượng, cân bằng) nên chưa chắc tối ưu đầu-cuối, nhất là khi kênh hoặc phần cứng khó mô hình hóa. Bài coi cả tuyến truyền (phát, kênh, thu) là một autoencoder và huấn luyện đồng thời bằng SGD.

## 2. Phương pháp
- **Autoencoder:** tin nhắn one-hot ($M = 2^k$), mạng phát, lớp chuẩn hóa, lớp nhiễu (kênh), mạng thu softmax (Bảng IV).
- **Mở rộng:** kênh can nhiễu 2 người dùng (trọng số loss động $\alpha_t$); RTN (ước lượng tham số + phép biến đổi khả vi); CNN trên mẫu I/Q thô để phân loại điều chế.

## 3. Giả định về kênh và CSI
Autoencoder cơ bản: AWGN, $y = x + n$, $\beta = (2R \cdot E_b/N_0)^{-1}$; can nhiễu: AWGN; RTN: Rayleigh 3 tap. Không có pilot hay ước lượng kênh; khi huấn luyện phải biết chính xác hàm truyền của kênh để lan truyền ngược (Mục IV-E). Mô hình $(7,4)$ huấn luyện ở $E_b/N_0 = 7\text{ dB}$.

## 4. Baseline và thước đo
- **Baseline:** Hamming $(7,4)$ giải mã cứng và MLD; BPSK không mã; QAM + time-sharing (TS); DBPSK + MLSE + Hamming; XGBoost 1000 cây và cây đơn.
- **Thước đo:** BLER theo $E_b/N_0\text{ [dB]}$; xác suất phân loại đúng theo $\text{SNR [dB]}$.

## 5. Kết quả chính (số, đơn vị, nguồn)
- $(7,4)$: BLER bằng Hamming $(7,4)$ + MLD (Hình 3a); $(8,8)$: tốt hơn BPSK không mã trên toàn dải $E_b/N_0$ (Hình 3b).
- Kênh can nhiễu: hơn TS khoảng $0,7\text{ dB}$ với $(4,4)$ và $1\text{ dB}$ với $(4,8)$ tại $\text{BLER} = 10^{-3}$ (Hình 6, Mục III-B).
- Phân loại điều chế (RML2016.10b): CNN hơn boosted tree khoảng $4\text{ dB}$ ở SNR thấp đến trung bình; cây đơn kém CNN khoảng $6\text{ dB}$ (Hình 11, Mục III-D).

## 6. Hạn chế (bài tự nêu và SV nhận thấy)
- **Bài nêu (Mục IV):** khó mở rộng khi $M$ lớn ($k = 100$ bit thì $M = 2^{100}$); cần kênh khả vi để lan truyền ngược; huấn luyện ở một SNR không chắc chạy tốt ở SNR khác; mạng số phức chưa được hỗ trợ.
- **SV nhận thấy (liên hệ LC-AE):** huấn luyện trên kênh mô phỏng (CDL), phụ thuộc dải $E_b/N_0$ khi huấn luyện; dự án đã tránh được giới hạn one-hot nhờ dùng BCE theo bit.

## 7. Điều dự án này dùng lại
Huấn luyện đầu-cuối bằng cross-entropy, lớp chuẩn hóa sau mạng phát. Về ràng buộc năng lượng: bài dùng $\|x\|^2 = n$ (Hình 3, 4a–b) hoặc công suất trung bình $\mathbb{E}|x_i|^2 \le 1$ (Hình 4c, 6). Notebook mục 2.1 dùng công suất trung bình: `normalize_points` đưa chòm sao về tâm 0 rồi chia cho căn năng lượng trung bình ($\mathbb{E}|x|^2 = 1$).

## 8. Điều dự án này khác, và vì sao khác là có ý nghĩa
Bài dùng one-hot, kênh đơn giản, khối ngắn; dự án dùng 6 bit/ký hiệu với BCE theo bit, LDPC 5G, kênh OFDM/CDL có ước lượng kênh, và ràng buộc cấu trúc chòm sao để giảm tham số (`Free-64`: 128; `SymGS-2D`: 32; `NUC-1D`: 4).
**Ý nghĩa:** giải quyết hạn chế mở rộng của bài và hạ độ phức tạp.

## 9. Câu hỏi cho Dr. Huynh
1. Dự án có cần nhận dạng kênh (system identification) để tới kênh thật, hay giữ phạm vi mô phỏng?
2. Mức tăng nên báo cáo tại $\text{BLER} = 10^{-2}$ (dự án) hay $10^{-3}$ (bài dùng ở Hình 6)?

## 10. Câu trích dẫn sẵn dùng (kèm DOI đã mở kiểm)
> Coi hệ thống truyền thông như một autoencoder cho phép tối ưu đồng thời máy phát và máy thu bằng SGD. (diễn giải)

T. O'Shea and J. Hoydis, *IEEE Trans. Cogn. Commun. Netw.*, vol. 3, no. 4, pp. 563–575, Dec. 2017. DOI: `10.1109/TCCN.2017.2758370` (đã mở kiểm).