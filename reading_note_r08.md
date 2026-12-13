# Reading Note R08: Bit-Interleaved Coded Modulation (Caire, Taricco & Biglieri, 1998)

- **Mã tài liệu:** R08
- **Người đọc:** Lê Đức Minh
- **Ngày đọc:** 28/11/2026

## 1. Vấn đề bài giải quyết
TCM tối ưu cho kênh AWGN, nhưng trên kênh fading Rayleigh độ tin cậy phụ thuộc diversity mức ký hiệu nên cần trellis rất dài. Bài xây khung lý thuyết cho BICM (mã nhị phân, đan xen bit, ánh xạ) và chỉ ra diversity bằng khoảng cách Hamming mức bit $d_2(C)$ của mã nhị phân.

## 2. Phương pháp
- **Phát:** mã nhị phân, đan xen bit lý tưởng, ánh xạ $\mu$ ($m$ bit/ký hiệu), kênh.
- **Thu:** metric từng bit (ML chính xác hoặc max-log), giải đan xen, giải mã Viterbi.
- **Mô hình tương đương:** $m$ kênh nhị phân song song, độc lập.
- **Phân tích:** dùng dung năng, cutoff rate và chặn xác suất lỗi (Bhattacharyya, expurgated).

## 3. Giả định về kênh và CSI
AWGN và fading Rayleigh; đan xen lý tưởng nên các bit mã thấy fading độc lập; bộ thu biết CSI hoàn hảo. Bài không xét ước lượng kênh và pilot.

## 4. Baseline và thước đo
- **Baseline:** TCM / điều chế mã hóa mức ký hiệu (CM).
- **Thước đo:** dung năng, cutoff rate $R_0\text{ [bit/chiều]}$, xác suất lỗi bit $P_b$ theo $E_b/N_0\text{ [dB]}$.

## 5. Kết quả chính
- $C_{\text{BICM}} \le C_{\text{CM}}$; tổn thất dung năng nhỏ trên AWGN.
- Trên Rayleigh, $R_0$ của BICM vượt CM khi $R_0 > 1\text{ bit/chiều}$.
- Gray labeling cho $N_{\min}(1) \le 1$ và tiệm cận tối ưu; set partitioning hoạt động kém.
- Rayleigh tiệm cận: độ dốc $P_b$ theo $E_b/N_0$ tỉ lệ với $d_2(C)$.

## 6. Hạn chế (bài tự nêu và SV nhận thấy)
- **Bài nêu:** BICM kém CM một chút về dung năng trên AWGN.
- **SV nhận thấy:** giả định đan xen lý tưởng và CSI hoàn hảo; nhãn Gray cố định, không tối ưu chòm sao; chưa xét ước lượng kênh.

## 7. Điều dự án này dùng lại
- Chuỗi BICM: demapper cho LLR từng bit, rồi bộ giải mã LDPC 5G; baseline QAM Gray + demapper APP.
- **Nối BMD với BCE:** đặt $q = \sigma(\text{LLR}) = P(b=1 \mid y)$; bộ giải mã LDPC coi các bit độc lập, đó chính là BMD.
- Loss $\text{BCE} = -\mathbb{E}[b \ln q + (1-b)\ln(1-q)]$ đo xác suất $q$ "tệ" cỡ nào so với bit thật.
- Tốc độ BMD mỗi bit $R = 1 - \text{BCE}/\ln 2\text{ [bit/bit]}$ (hàm `bmd_rate`, ô 3.1b), nên giảm BCE tương đương với tăng $R$.
- $m \cdot R \le I(X; Y)$; BCE đạt nhỏ nhất khi $q$ là xác suất hậu nghiệm đúng.
- **Ý nghĩa tối ưu hóa:** huấn luyện mạng bằng BCE theo từng bit giúp đồng bộ trực tiếp hàm mục tiêu với tốc độ khả đạt (BMD rate) của bộ giải mã LDPC phía sau.
- Đồng thời, cách tiếp cận này tránh được sự bùng nổ $2^m$ lớp đầu ra của cross-entropy mức ký hiệu khi bậc điều chế $m$ tăng cao, giúp quá trình tối ưu ổn định và dễ mở rộng.

## 8. Điều dự án này khác, và vì sao khác là có ý nghĩa
AE học chòm sao và demapper end-to-end bằng BCE, thay vì nhãn Gray cố định thiết kế theo $d_2$ và $d_h^2$; kênh là OFDM CDL có ước lượng kênh, không phải fading lý tưởng.
**Ý nghĩa:** kiểm tra xem học end-to-end có vượt được Gray trong cùng giao diện LLR từng bit mà BICM chuẩn hóa hay không.

## 9. Câu hỏi cho Dr. Huynh
1. Khi huấn luyện chòm sao bằng BCE, có nên ràng buộc nhãn kiểu Gray, hay để mạng tự học nhãn bit?
2. Ngoài tốc độ BMD, có cần báo cáo thêm cutoff rate để so với bài này không?

## 10. Câu trích dẫn sẵn dùng (kèm DOI đã mở kiểm)
> BICM tách mã hóa khỏi điều chế bằng bộ đan xen bit, nên diversity bằng khoảng cách Hamming mức bit của mã nhị phân. (diễn giải)

G. Caire, G. Taricco, and E. Biglieri, *IEEE Trans. Inf. Theory*, vol. 44, no. 3, pp. 927–946, May 1998. DOI: `10.1109/18.669123` (đã mở kiểm).