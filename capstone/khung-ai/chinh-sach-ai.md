# Chính sách AI của CaseCo · bản phác thảo

> Một đến hai trang. Thay mọi “…” bằng nội dung của nhóm, mỗi mục vài gạch đầu dòng. Khung và câu hỏi của từng mục: `du-lieu/khung-chinh-sach-ai.md`.
> Bắt đầu từ ba mục cấm nhóm viết ở chu trình 2. Chạy `python3 scripts/kiem_so_dang_ky.py`.

## 1. Mục đích và phạm vi

- Thiết lập quy tắc quản trị, phân cấp rủi ro, phê duyệt và giám sát vòng đời cho mọi hệ thống AI mà CaseCo tự xây dựng, mua ngoài hoặc tích hợp tại Việt Nam và EU.
- Áp dụng cho toàn bộ đơn vị nghiệp vụ (Tuyến 1), quản lý rủi ro/kiểm định/pháp chế (Tuyến 2), kiểm toán nội bộ (Tuyến 3) và nhà cung cấp AI bên thứ ba.

## 2. Nguyên tắc

- Tuyến 1 sở hữu rủi ro: chủ hệ thống luôn là lãnh đạo nghiệp vụ sử dụng kết quả, không phải IT hay nhóm xây mô hình.
- Tách nhiệm vụ và thách thức thực chất: người kiểm định độc lập không báo cáo cho người xây mô hình; chủ hệ thống không tự phê duyệt hệ thống cấp 2 và cấp 3.
- Minh bạch, công bằng và có giám sát của con người đối với mọi quyết định ảnh hưởng đến sinh kế, thu nhập hoặc quyền lợi của tài xế và khách hàng.

## 3. Vai trò

- **Tuyến 1:** Chủ hệ thống (Giám đốc Vận hành tài xế, Trưởng phòng Tuyển dụng tài xế, Giám đốc Chăm sóc khách hàng, Giám đốc Sản phẩm khách hàng) sở hữu rủi ro; Nhóm Khoa học dữ liệu xây dựng mô hình và tài liệu kỹ thuật dưới quyền CTO.
- **Tuyến 2:** Phòng Rủi ro AI (báo cáo CRO) soạn chính sách, giữ sổ đăng ký và thách thức đánh giá rủi ro; Nhóm Kiểm định mô hình (báo cáo CRO) kiểm định độc lập; DPO (báo cáo GC) duyệt DPIA và đồng phê duyệt khi có dữ liệu cá nhân.
- **Tuyến 3 & Quản trị:** Kiểm toán nội bộ đánh giá độc lập cả tuyến 1 và tuyến 2, báo cáo trực tiếp Ủy ban Kiểm toán thuộc HĐQT; Ủy ban Quản trị AI (CRO làm Chủ tịch) phê duyệt hệ thống cấp 3 và có quyền dừng hệ thống đang chạy.

## 4. Phân cấp rủi ro

- `CAM` (`R0`): Thuộc danh mục sử dụng bị cấm (`CM1`–`CM5`), từ chối ngay tại bước tiếp nhận.
- `CAP_3` (Cao): Khớp `R3a` (rủi ro cao theo EU AI Act hoặc Luật 134/2025), `R3b` (quyết định về việc làm, thu nhập, khóa tài khoản, quyền dùng dịch vụ) hoặc `R3c` (dữ liệu sinh trắc học).
- `CAP_2` (Trung bình): Không thuộc cấp 3 nhưng khớp `R2a` (dữ liệu cá nhân), `R2b` (tương tác hoặc hiển thị nội dung AI cho khách/tài xế) hoặc `R2c` (mô hình/dịch vụ bên thứ ba).
- `CAP_1` (Thấp): `R1` — không khớp bất kỳ quy tắc nào ở trên.

## 5. Phê duyệt và bằng chứng

- `CAP_3`: `UB_AI` phê duyệt sau khi `KD` ký báo cáo kiểm định độc lập (thêm `DPO` nếu có dữ liệu cá nhân); bằng chứng tối thiểu gồm `EV-HS`, `EV-AIIA`, `EV-DS`, `EV-KD`, `EV-MC`, `EV-GS`, `EV-CN`, `EV-PC` (thêm `EV-DPIA`, `EV-NCC` nếu áp dụng).
- `CAP_2`: `RR_AI` phê duyệt (thêm `DPO` nếu khớp `R2a`); bằng chứng tối thiểu gồm `EV-HS`, `EV-TDG` (thêm `EV-DPIA`, `EV-MB`, `EV-NCC` tùy quy tắc khớp).
- `CAP_1`: `CHU_HT` tự phê duyệt với `EV-HS` và `EV-TDG`. `CAM`: `RR_AI` ghi nhận từ chối với `EV-HS`.

## 6. Sử dụng bị cấm

- **Cấm 1 (CM1):** Không dùng giọng nói cuộc gọi tổng đài hay camera trong xe để suy luận cảm xúc, thái độ của tài xế/nhân viên nhằm thưởng, phạt hoặc kỷ luật (trừ phát hiện buồn ngủ vì an toàn đã được Ủy ban duyệt riêng). Kiểm bằng sàng lọc `EV-HS`, rà `EV-DS` và kiểm toán nhật ký triển khai.
- **Cấm 2 (CM2):** Không dùng dân tộc, tôn giáo, quốc tịch hoặc biến thay thế (quê quán, họ) trong DriverFast, SafeScore hay bất kỳ mô hình tuyển dụng, phân cuốc, khóa tài khoản nào. Kiểm bằng kiểm định `EV-DS` và `EV-CB`.
- **Cấm 3 (CM3):** Không thu thập và chấm điểm hành vi ngoài nền tảng CaseCo (mạng xã hội, danh bạ) để quyết định tuyển dụng tài xế hoặc khóa dịch vụ khách hàng. Kiểm qua duyệt `EV-DPIA`, sàng lọc tiếp nhận và rà soát hợp đồng `EV-NCC`.

## 7. Sổ đăng ký và tiếp nhận

- Mọi hệ thống AI mới hoặc thay đổi mục đích của hệ thống cũ đều phải nộp phiếu tiếp nhận (`EV-HS`) cho Phòng Rủi ro AI trước khi xây dựng hoặc mua ngoài.
- Phòng Rủi ro AI duy trì sổ đăng ký AI (`capstone/khung-ai/so-dang-ky-ai.csv`) ghi rõ chủ sở hữu, cấp rủi ro, người phê duyệt, trạng thái và hạn thẩm định lại; đối chiếu định kỳ với môi trường production để ngăn hệ thống ngoài sổ.

## 8. Giám sát, thẩm định lại, ngoại lệ

- Chu kỳ thẩm định lại: 12 tháng cho `CAP_3`, 24 tháng cho `CAP_2`, khi đổi mục đích cho `CAP_1`, và bắt buộc thẩm định lại ngay khi thay đổi phiên bản lớn hoặc mục đích sử dụng.
- Mọi chấp nhận rủi ro mức CAO hoặc ngoại lệ chính sách đều phải do Ủy ban Quản trị AI phê duyệt có thời hạn, nghiêm cấm chủ hệ thống tự chấp nhận rủi ro mức CAO trên hệ thống của mình.

## 9. Chủ sở hữu chính sách

- Chủ sở hữu chính sách: Trưởng phòng Rủi ro AI (Tuyến 2), trình Giám đốc Rủi ro (CRO) và Ủy ban Quản trị AI phê duyệt; rà soát định kỳ 12 tháng một lần hoặc khi có thay đổi pháp luật (Luật 134/2025, EU AI Act).
