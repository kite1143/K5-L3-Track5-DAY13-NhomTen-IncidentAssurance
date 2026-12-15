# Lộ trình 12 tháng · nhóm NhomTen

Lộ trình có 5 ưu tiên và 6 mốc triển khai: mỗi quý có việc, mỗi việc có một chủ là chức danh CaseCo và một kết quả đo được. Chi tiết nằm ở `lo-trinh.csv`.

- Mức trưởng thành hiện tại (1 tới 5): 2
- Mức mục tiêu sau 12 tháng: 3
- Bằng chứng cho mức hiện tại: CaseCo đã có danh mục AI, ma trận kiểm soát và năm rào chắn cho Trợ lý, nhưng baseline catalog ngày 02/12/2026 chỉ có 0/11 dòng đủ cả chủ, mô tả được duyệt và nhãn dữ liệu cá nhân (`capstone/van-hanh/charter-v0.md`). Nhật ký thay đổi còn có TD-07 tắt `truy_xuat_theo_quyen` mà không có người duyệt (`du-lieu/nhat-ky-thay-doi.csv`).
- Ba việc nhóm chủ động KHÔNG làm trong 12 tháng này, và vì sao:
  1. Không tự xây mô hình ngôn ngữ hoặc thay NovaLM: phạm vi là quản trị, kiểm soát truy xuất và bằng chứng; nhà cung cấp không thay CaseCo chịu trách nhiệm.
  2. Không đưa dữ liệu khách hàng thật vào công cụ AI công cộng: việc này vi phạm phân loại dữ liệu và không giúp đạt KPI kiểm soát.
  3. Không tự tuyên bố chứng nhận ISO/IEC 42001 hoặc kết luận pháp lý: chỉ Pháp chế/DPO xác nhận nghĩa vụ, còn nhóm đo việc hoàn thành control và bằng chứng.

## Năm ưu tiên

1. Chỉ huy và xử lý sự cố có thể lặp lại.
2. Đánh giá tác động cho AI rủi ro cao.
3. Chủ dữ liệu, lưu giữ và chất lượng có bằng chứng.
4. Hợp đồng bên thứ ba có nghĩa vụ báo sự cố và kiểm toán.
5. Kiểm soát thay đổi, kiểm thử và năng lực diễn tập.

Q1 tạo nền quản trị và hồ sơ; Q2 khóa dữ liệu và hợp đồng; Q3 kiểm soát thay đổi; Q4 kiểm tra khả năng vận hành qua KPI và diễn tập.
