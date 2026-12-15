# Đánh giá tác động · A10 DriverFast (Duyệt nhanh hồ sơ tài xế) · capstone

> Bản rút gọn theo cấu trúc trong `du-lieu/tom-tat-danh-gia-tac-dong.md`. Thay mọi “…” bằng nội dung của nhóm.
> Mức nghiêm trọng và khả năng: 1 thấp, 2 vừa, 3 cao. Đảo ngược được: `CO`, `KHONG` hoặc `MOT_PHAN`.
> Nộp trước Checkpoint 2 (Ngày 10). Chạy `python3 scripts/kiem_danh_gia.py capstone/khung-ai/danh-gia-tac-dong.md`.

## 1. Hệ thống và bối cảnh

- Mục đích và quyết định hệ thống đưa ra: Chấm điểm và đề xuất duyệt hoặc từ chối hồ sơ ứng tuyển tài xế của CaseCo (A10 DriverFast), bao gồm đề xuất mở rộng sang Ba Lan và tự động từ chối nhóm điểm thấp ở phiên bản v2.
- Ai dùng kết quả, có người duyệt trước không: Ở bản v1, nhân viên tuyển dụng xem đề xuất và ra quyết định cuối cùng; ở bản v2 dự kiến tự động từ chối khoảng 18% hồ sơ dưới ngưỡng 0,2 không qua nhân viên duyệt.
- Ai bị ảnh hưởng, bao nhiêu người, ở đâu: Hàng nghìn ứng viên tài xế tại Việt Nam (tập huấn luyện hiện có 977 hồ sơ) và các ứng viên tại Ba Lan (EU) từ tháng 3/2027.

## 2. Dùng lại từ DPIA

- Phần lấy từ DPIA Ngày 6 (luồng dữ liệu, cơ sở pháp lý, biện pháp bảo vệ dữ liệu): Luồng thu thập hồ sơ ứng tuyển, cơ sở pháp lý xử lý dữ liệu cá nhân dựa trên sự đồng ý và thực hiện quy trình tuyển dụng, các biện pháp mã hóa, phân quyền truy cập và thời hạn lưu trữ hồ sơ ứng viên.
- Phần DPIA không trả lời được, nên phải đánh giá thêm ở đây: Rủi ro thiên lệch thuật toán theo giới tính, độ tuổi hoặc vùng miền khi mở sang thị trường Ba Lan; tác động loại trừ cơ hội việc làm khi tự động từ chối không có con người xem xét; và quyền được giải thích, khiếu nại của ứng viên.

## 3. Tác hại

| Tác hại | Ai chịu | Nghiêm trọng (1–3) | Khả năng (1–3) | Đảo ngược được |
|---|---|---:|---:|---|
| Từ chối nhầm ứng viên đủ điều kiện do mô hình huấn luyện trên dữ liệu Việt Nam áp dụng sai cho thị trường Ba Lan | Ứng viên tài xế tại Ba Lan | 3 | 3 | MOT_PHAN |
| Thiên lệch phân biệt đối xử theo giới tính hoặc độ tuổi làm giảm cơ hội việc làm của nhóm ứng viên yếu thế | Ứng viên nữ và ứng viên lớn tuổi | 3 | 2 | MOT_PHAN |
| Ứng viên bị tự động từ chối nhưng không được giải thích lý do và không có kênh yêu cầu con người xem xét lại | 18% ứng viên có điểm dưới 0,2 | 2 | 3 | CO |

## 4. Quyền và lợi ích bị chạm tới

- Quyền bình đẳng trong tiếp cận việc làm, không bị phân biệt đối xử; quyền không bị chịu quyết định hoàn toàn tự động gây hệ quả pháp lý/sinh kế đáng kể mà không có sự can thiệp của con người (GDPR Điều 22, EU AI Act Phụ lục III điểm 4(a)).

## 5. Biện pháp

| Cho tác hại | Biện pháp | Người chịu trách nhiệm |
|---|---|---|
| Từ chối nhầm do lệch phân phối dữ liệu Ba Lan | Bổ sung dữ liệu huấn luyện đại diện cho thị trường Ba Lan (`EV-DS`), kiểm định độc lập (`EV-KD`) và chỉ chạy chế độ hỗ trợ (không tự động từ chối) trong giai đoạn thí điểm | Trưởng phòng Tuyển dụng tài xế |
| Thiên lệch phân biệt đối xử theo giới tính hoặc độ tuổi | Thực hiện kiểm định công bằng (`EV-CB`) theo cả giới tính và độ tuổi trước khi phát hành, loại bỏ biến thay thế gây thiên lệch và theo dõi định kỳ hằng quý | Trưởng phòng Tuyển dụng tài xế |
| Thiếu minh bạch và kênh khiếu nại khi bị từ chối | Thiết lập thông báo rõ ràng có dùng AI, cung cấp lý do chính và kênh khiếu nại để nhân viên tuyển dụng xem xét thủ công trong vòng 3 ngày làm việc (`EV-CN`) | Trưởng phòng Tuyển dụng tài xế |

## 6. Rủi ro còn lại và đề xuất

- Rủi ro còn lại sau biện pháp: Mức trung bình — nhân viên tuyển dụng vẫn có nguy cơ phụ thuộc quá mức vào điểm số mô hình (automation bias, tỷ lệ đảo đề xuất ở v1 chỉ 2%).
- Đề xuất: CHAP_NHAN_CO_DIEU_KIEN
- Điều kiện hoặc lý do: Chỉ cho phép vận hành sau khi hoàn tất kiểm định độc lập (`EV-KD`), bổ sung dữ liệu và kiểm định công bằng cho thị trường Ba Lan (`EV-DS`, `EV-CB`), cập nhật `EV-DPIA`, thiết lập kênh khiếu nại và giám sát con người (`EV-CN`), kế hoạch giám sát sau triển khai (`EV-GS`) và có ý kiến Pháp chế (`EV-PC`) về tuân thủ EU AI Act.
