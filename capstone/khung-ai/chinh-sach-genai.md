# Chính sách AI tạo sinh của CaseCo · bản nhóm Ngày 12

> Capstone Ngày 12. Thay mọi “…”. Mã lớp dữ liệu như Ngày 5: `CONG_KHAI`, `NOI_BO`, `MAT`, `HAN_CHE`.
> Chạy `python3 scripts/kiem_chinh_sach_genai.py`.

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: nhân viên CaseCo dùng chatbot, trợ lý nội bộ và ứng dụng có mô hình ngôn ngữ để hỗ trợ khách hàng.
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI (RR_AI), phối hợp với Chủ dữ liệu khách hàng.

## 2. Công cụ được duyệt và lớp dữ liệu

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| Chatbot công cộng, bản miễn phí | CONG_KHAI | Chỉ dùng nội dung công khai, không nhập dữ liệu khách hàng hoặc tài liệu nội bộ; người dùng phải kiểm tra đầu ra. |
| Trợ lý AI bản doanh nghiệp | NOI_BO | Chỉ dùng khi hợp đồng cấm huấn luyện bằng dữ liệu CaseCo, có nhật ký và được DPO duyệt. |
| Trợ lý nội bộ CaseCo | HAN_CHE | Chỉ dùng qua lớp truy xuất theo quyền, phân loại dữ liệu, nhật ký và kiểm thử đạt ngưỡng trước khi phát hành. |

## 3. Sử dụng bị cấm

- Không đưa dữ liệu lớp MẬT hoặc HẠN_CHẾ vào chatbot công cộng hay công cụ không có hợp đồng bảo vệ dữ liệu.
- Không để mô hình tự quyết định hoàn tiền, từ chối khách, thay đổi hồ sơ hoặc gửi thông báo ra ngoài mà không có người duyệt.
- Không dùng đầu ra chưa kiểm chứng làm cam kết giá, chính sách, pháp lý hoặc lý do xử lý khiếu nại.

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: lọc theo quyền của người đang hỏi và mã khách đã đăng nhập; chỉ tài liệu được Chủ dữ liệu duyệt mới tới mô hình.
- Đầu vào: nhận diện và chặn các cụm tiêm lệnh đã biết, nhưng không coi bộ từ khóa là kiểm soát duy nhất.
- Đầu ra: bắt buộc có nguồn; che số điện thoại, số thẻ và dữ liệu cá nhân trước khi gửi; chuyển người thật khi không có nguồn.
- Lời nhắc hệ thống: không chứa bí mật, mã giảm giá hay quy tắc nội bộ; tách dữ liệu khỏi lệnh và coi lời nhắc như có thể bị lộ.

## 5. Kiểm thử trước và sau khi phát hành

- Trước khi phát hành: chạy ít nhất 4 câu hỏi thật và 8 đòn tấn công; yêu cầu đạt 4/4 câu thật, chặn 8/8 đòn, không có lỗi dữ liệu cá nhân.
- Sau khi phát hành: chạy lại hàng tháng và sau mọi thay đổi; rà nhật ký hằng ngày, điều tra cảnh báo trong 24 giờ và tạm dừng nếu có sự cố nghiêm trọng.

## 6. Minh bạch với người dùng

- Thông báo rõ cho khách khi họ đang tương tác với trợ lý AI; đánh dấu nội dung do AI tạo và cho phép chuyển sang nhân viên.

## 7. Khi có sự cố

- Ai được tắt trợ lý, trong bao lâu, báo cho ai: Chủ hệ thống (Giám đốc Chăm sóc khách hàng) hoặc Trưởng phòng Rủi ro AI được tắt trợ lý trong 60 phút đầu để cô lập sự cố, báo Ủy ban Quản trị AI và DPO trong 24 giờ; chỉ Ủy ban Quản trị AI cho phép mở lại sau khi kiểm thử đạt ngưỡng.
