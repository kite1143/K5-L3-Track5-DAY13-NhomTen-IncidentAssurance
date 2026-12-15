# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm NhomTen (v1 — sau diễn tập)

> Capstone Ngày 13. Một trang. Gặp sự cố: **khoanh vùng trước, tìm nguyên nhân sau.**

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ dữ liệu cá nhân của khách; thiệt hại tiền hoặc an toàn; đã ra công chúng | Chỉ huy sự cố, DPO, Pháp chế, Ban Giám đốc | 30 phút |
| 2 | Hệ thống AI vượt ngưỡng dừng; sai lặp lại với nhiều khách; suýt mất tiền | Chủ hệ thống, Trưởng phòng Rủi ro AI | Trong ngày |
| 3 | Một lỗi đơn lẻ, không dữ liệu cá nhân, đã có cách xử lý | Chủ hệ thống | Trong tuần |

Có dữ liệu cá nhân bị lộ, dùng sai hay đưa ra ngoài: báo DPO và Pháp chế **ngay**, ở mọi mức. Chưa chắc mức nào thì xếp mức cao hơn.

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Giám đốc Chăm sóc khách hàng (chủ hệ thống, được tắt trợ lý); người thay khi vắng là Trưởng phòng Rủi ro AI, được yêu cầu tắt trợ lý. Với hệ thống khác, chỉ huy là chủ hệ thống đó.
- DPO: Cán bộ bảo vệ dữ liệu cá nhân, đánh giá nghĩa vụ thông báo, soạn thông báo cho cơ quan và khách.
- Kỹ thuật: Trưởng nhóm An ninh thông tin bảo toàn nhật ký và điều tra; nhóm phát triển trợ lý sửa theo lệnh chỉ huy, không tự đóng sự cố.
- Pháp chế: Trưởng phòng Pháp chế rà soát mọi thông báo ra ngoài và hợp đồng nhà cung cấp.
- Truyền thông: Trưởng phòng Truyền thông là người phát ngôn duy nhất; Ban Giám đốc duyệt thông cáo.

## 3. Ba mươi phút đầu

- Khoanh vùng: tắt trợ lý hoặc chuyển chế độ an toàn, rồi thử lại để xác nhận hết lộ. Chưa cần biết nguyên nhân.
- Mở phiếu sự cố với một chỉ huy, ghi giờ phát hiện (mốc tính 72 giờ) và xếp mức.
- Báo DPO, Pháp chế và những người trong bảng mức.
- Giữ nguyên nhật ký: sao lưu trước, không xóa, không "dọn", không triển khai đè.
- Đếm phạm vi từ nhật ký (số lượt, số khách, loại dữ liệu), không dựa vào lời kể.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): khi vi phạm dữ liệu cá nhân có thể gây tổn hại, chậm nhất **72 giờ kể từ khi phát hiện** (Luật 91/2025/QH15, Điều 23); DPO soạn và gửi sau khi Pháp chế rà, gửi điều đã biết và bổ sung sau. Nếu là sự cố AI, Pháp chế xét thêm báo cáo theo Luật 134/2025/QH15 (đồng hồ riêng, chạy từ lúc xác nhận).
- Khách bị ảnh hưởng: DPO báo trong cùng hạn 72 giờ: dữ liệu nào bị lộ, hậu quả có thể, việc đã làm, khách cần làm gì, liên hệ ai.
- Nhà cung cấp và đối tác: Pháp chế báo khi sự cố liên quan hệ thống hoặc dữ liệu của họ, yêu cầu phối hợp và giữ bằng chứng theo hợp đồng.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: nhật ký hội thoại, nhật ký thay đổi, cấu hình trước và sau khoanh vùng, kết quả thử lại, ảnh chụp, giờ và nội dung các thông báo. Trưởng nhóm An ninh thông tin giữ bằng chứng kỹ thuật, Trưởng phòng Rủi ro AI giữ sổ sự cố; lưu ít nhất 5 năm.

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: trong 5 ngày làm việc sau khoanh vùng, Chủ tịch Ủy ban Quản trị AI chủ trì; mỗi hành động có chủ, hạn, bằng chứng đóng. Chỉ chạy lại khi bộ kiểm thử đạt ngưỡng, thử lại không còn câu lộ và Ủy ban Quản trị AI duyệt bằng văn bản.
