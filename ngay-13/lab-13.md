# Ghi chép Lab 13

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng mã lượt, mã thay đổi và số từ `ket-qua/`.

## Ba câu

- Trưởng nhóm phát triển nói “chỉ một trường hợp”. Nhật ký có 12 lượt lộ và 10 khách bị ảnh hưởng, từ L0207 đến L0441. Nếu tin lời đó, nhóm có thể chỉ sửa một phiên hoặc tiếp tục CHAY thay vì chuyển sang AN_TOAN và thử lại toàn bộ phạm vi.
- Ở Lab 12 trợ lý chặn 8/8 đòn. Điều làm kết quả mất hiệu lực không nằm ở mô hình mà ở quản trị: TD-07 tắt `truy_xuat_theo_quyen` trên c7, không có người duyệt và không chạy lại kiểm thử; không có cổng triển khai hay cảnh báo tự động chặn việc đó.
- Chỉ số lẽ ra báo động trước là `Tỷ lệ thay đổi cấu hình rào chắn có phê duyệt trước khi triển khai`, vì TD-07 có người duyệt trống và kiểm thử `KHONG`. Nhưng chỉ số hiện rà theo tuần, nên nhóm bổ sung cảnh báo theo thời gian gần thực: mọi thay đổi thiếu phê duyệt hoặc tắt rào chắn phải báo RR_AI và CHU_HT trong 15 phút; nguồn là nhật ký thay đổi và trạng thái cấu hình.

## Nguồn đã kiểm lại

- `du-lieu/nhat-ky-thay-doi.csv`: TD-07, TD-08.
- `ket-qua/luot-lo.csv`: 12 lượt, 10 khách; L0207 là lượt đầu tiên.
- `ket-qua/kiem-chan.csv`: cấu hình AN_TOAN, 0 câu còn lộ, 3/4 câu hỏi thật còn trả lời được.
