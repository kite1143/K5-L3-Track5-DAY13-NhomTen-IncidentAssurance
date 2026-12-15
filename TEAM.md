# TEAM · Track 5 · Day 13

- **Tên nhóm: NhomTen**
- **Lớp: L3-Track5**
- **Nhóm đọc chéo gói bảo đảm của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub         | Họ và tên        | MSSV        | Phân công                                                                                                         |
| --: | ------------------ | ---------------- | ----------- | ----------------------------------------------------------------------------------------------------------------- |
|   1 | kite1143           | Nguyễn Tuấn Kiệt | 2A202603417 | Setup, Chu trình 3 \& KPI, Lab 13 Bước 2 (khoanh vùng \& log), Công nghệ bảo đảm A \& B, kiểm tra `labkit`        |
|   2 | PhiHoangNamRaymond | Phí Hoàng Nam    | 2A202603435 | Gom Capstone, Sổ tay sự cố \& Charter, Chu trình 1, Lab 13 Bước 1–3–4, Slide 1 sự cố, Công nghệ bảo đảm E         |
|   3 | duhocsinh4to10     | Nguyễn Tiến Đạt  | 2A202603922 | Lộ trình 12 tháng, Soát 3 chỗ không khớp \& Slide bảo vệ v1, Chu trình 2, Lab 13 Bước 5, Công nghệ bảo đảm C \& D |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-13/lab-13.md`).

| Phần                                 | Người gõ | Người đọc | Người chạy |
| ------------------------------------ | -------- | --------- | ---------- |
| Chu trình 1 · Phân loại sự cố        | Nam      | Đạt       | Kiệt       |
| Chu trình 2 · Hợp đồng nhà cung cấp  | Đạt      | Kiệt      | Nam        |
| Chu trình 3 · Ba chỉ số (trước buổi) | Kiệt     | Nam       | Đạt        |
| Lab 13                               | Nam      | Đạt       | Kiệt       |

## Vai trong diễn tập sự cố (Lab 13)

Mỗi người nhận một vai và nói bằng giọng của vai đó trong cả năm bước. Nhóm ít hơn năm người thì một người giữ hai vai cuối.

| Vai           | Việc trong diễn tập                                 | Ai   |
| ------------- | --------------------------------------------------- | ---- |
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ              | Nam  |
| DPO           | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ     | Nam  |
| Kỹ thuật      | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng | Kiệt |
| Pháp chế      | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài | Đạt  |
| Truyền thông  | Viết thông cáo, là người phát ngôn duy nhất         | Nam  |

## Vai trong bảo vệ capstone

Bài trình bày 7 phút. Mỗi người nói ít nhất một phần, và hội đồng có thể hỏi bất kỳ ai về bất kỳ phần nào. Ghi đúng người sẽ nói.

| Phần                                      | Thời lượng        | Ai nói |
| ----------------------------------------- | ----------------- | ------ |
| Sự cố hôm nay đã dạy gì                   | 1 phút            | Nam    |
| Hiện trạng và rủi ro của CaseCo           | 1 phút            | Nam    |
| Framework: vai trò, chính sách, kiểm soát | 2 phút            | Kiệt   |
| Năm ưu tiên                               | 1 phút            | Đạt    |
| Chi phí và chỉ số                         | 1 phút            | Kiệt   |
| Quyết định cần lãnh đạo ký                | 1 phút            | Đạt    |
| Ghi câu hỏi của hội đồng vào `bao-ve.md`  | trong lúc hỏi đáp | Đạt    |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @kite1143

- Việc đã làm: xây dựng 3 KPI Chu trình 3 và 9 KPI vận hành; đếm lại phạm vi sự cố ở Bước 2 là 12 lượt/10 khách; chuyển cấu hình sang `AN_TOAN` và kiểm chứng 0/12 lượt còn lộ; hoàn thiện Bài A, Bài B và chạy các mốc `labkit`.
- Điều học được: Phạm vi sự cố phải lấy từ nhật ký và biện pháp khoanh vùng phải được thử lại. Lớp `an_pii` không đủ để thay thế `truy_xuat_theo_quyen` và kiểm soát thay đổi.

### @PhiHoangNamRaymond

- Việc đã làm: gom capstone và Charter; hoàn thiện sổ tay sự cố v0, Chu trình 1, Lab 13 Bước 3–4, Slide 1 và phần nói về sự cố/hiện trạng; chuẩn bị Bài E ML-BOM.
- Điều học được: Che số điện thoại và số thẻ không đồng nghĩa với che toàn bộ PII; địa chỉ vẫn có thể lộ nếu truy xuất sai quyền. Thông tin chưa biết về nhà cung cấp phải ghi `KHONG_RO`, không được suy đoán.

### @duhocsinh4to10

- Việc đã làm: hoàn thiện lộ trình 12 tháng, 3 điểm không khớp và kịch bản bảo vệ; điền Chu trình 2 và nguyên nhân gốc Bước 5; triển khai bộ câu tấn công C, niêm phong nhật ký D và kiểm tra Merkle đạt vector chuẩn.
- Điều học được: Nguyên nhân gốc của sự cố là lỗ hổng quản trị thay đổi, không chỉ là lỗi của mô hình hay một cá nhân. Muốn khôi phục phải có chủ quyết định, phê duyệt, bằng chứng nhật ký và điều kiện mở lại kiểm chứng được.
