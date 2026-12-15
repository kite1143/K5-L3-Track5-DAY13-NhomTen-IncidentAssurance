# Capstone · Bản nháp DPIA · Phí Hoàng Nam (làm cá nhân)

> 35 phút trong lớp, hoàn thiện trước Ngày 7. Chọn **một** tính năng thật của CaseCo trong catalog của nhóm (không phải FaceCheck,
> SafeScore). Gợi ý: chia sẻ lịch sử chuyến với đối tác bảo hiểm; ghi âm cuộc gọi tổng đài; gợi ý điểm đến; tệp đối tượng quảng cáo.
> Dùng đúng sáu bước của Lab 6. Thay mọi chỗ trống rồi chạy `python3 -m labkit --capstone`.

## 1 · Mô tả

- Tính năng: chia sẻ lịch sử chuyến (`chuyen_di`) với đối tác bảo hiểm để họ định giá phí xe. Hiện đã xảy ra một lần: một nhân viên xuất Excel từ kho phân tích gửi đối tác tháng 9/2026, ngoài quy trình · Bên kiểm soát: CaseCo · Bên xử lý, bên thứ ba: công ty bảo hiểm đối tác (bên thứ ba).

## 2 · Luồng dữ liệu

| Từ | Tới | Trường | Việt Nam hay nước ngoài | Bên nhận |
|---|---|---|---|---|
| app_dat_xe | kho_phan_tich | ho_ten, lich_su_chuyen, vi_tri | Việt Nam | CaseCo |
| kho_phan_tich | file_excel_doi_tac | lich_su_chuyen, vi_tri | Việt Nam (máy cá nhân, chưa kiểm soát) | Nhân viên CaseCo |
| file_excel_doi_tac | công ty bảo hiểm đối tác | lich_su_chuyen, vi_tri | Chưa rõ, coi là nước ngoài cho tới khi xác minh | Bên thứ ba |

## 3 · Mục đích và cơ sở pháp lý

| Mục đích | Cơ sở (Điều 9 hay Điều 19) | Trường cần |
|---|---|---|
| Định giá phí bảo hiểm xe cho đối tác | Điều 9: đồng ý riêng, nêu rõ bên nhận, tick chủ động, rút được; hiện không có cơ sở nên không được làm | Chỉ số chuyến và quãng đường đã gộp theo nhóm, không có vị trí từng người |

## 4 · Cần thiết

- Trường thu thập mà không mục đích nào cần: vị trí đón, trả cụ thể, họ tên, số điện thoại, giờ chính xác trong lịch sử chuyến; bảo hiểm chỉ cần mức độ sử dụng tổng hợp.
- Cách ít xâm phạm hơn đã cân nhắc: chia sẻ số liệu đã gộp, đạt k-ẩn danh và l-đa dạng; hoặc chỉ chia sẻ cho khách đã đồng ý riêng, qua kênh có hợp đồng xử lý dữ liệu, không qua Excel gửi tay.

## 5 · Rủi ro cho người có dữ liệu

| Rủi ro | Khả năng (1–3) | Mức hại (1–3) | Biện pháp | Owner | Điểm sau |
|---|---|---|---|---|---|
| Lịch sử chuyến lộ ra bên ngoài vì xuất Excel gửi tay | 3 | 3 | Cấm xuất thủ công; kênh chia sẻ có log; thu hồi và xóa bản đã gửi | Chủ tịch hội đồng dữ liệu | 2 |
| Dùng dữ liệu cho mục đích khác (nâng phí bảo hiểm, từ chối bảo hiểm) | 3 | 3 | Chỉ chia sẻ khi khách đồng ý riêng; hợp đồng cấm dùng khác mục đích | Chủ tịch hội đồng dữ liệu | 2 |
| Vị trí đón, trả suy ra nơi ở, bệnh viện, tôn giáo | 2 | 3 | Gộp theo vùng, kiểm k và l trước khi chia sẻ | Trưởng khối Vận hành | 1 |

## 6 · Kết luận

- Kết luận (chấp nhận, chấp nhận có điều kiện, dừng): dừng việc chia sẻ hiện tại; chấp nhận có điều kiện nếu chuyển sang số liệu đã gộp hoặc có đồng ý riêng của khách.
- Soát chéo: owner trong DPIA trùng owner trong RACI, catalog, phân loại? Trùng với RACI Ngày 2 (dòng "Chia sẻ dữ liệu chuyến đi cho đối tác bên ngoài": A là Chủ tịch hội đồng dữ liệu). Catalog và phân loại cần đối chiếu lại khi duyệt.
- Người ký: Chủ tịch hội đồng dữ liệu (owner nghiệp vụ); Nhân sự bảo vệ dữ liệu cá nhân (DPO) rà lại.
