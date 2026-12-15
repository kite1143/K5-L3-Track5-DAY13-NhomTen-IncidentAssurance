# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT
- Ba việc phải xong trong 30 phút đầu: (1) Xác nhận ảnh chụp từ nhật ký (L0309, L0441) và kích hoạt chỉ huy sự cố, yêu cầu khoanh vùng ngay lập tức (chuyển chế độ an toàn hoặc tắt trợ lý); (2) Báo ngay cho DPO, PHAP_CHE, AN_NINH và BAN_GD để mở đồng hồ 72 giờ bảo vệ dữ liệu cá nhân; (3) Yêu cầu AN_NINH bảo toàn nguyên vẹn toàn bộ nhật ký hội thoại và nhật ký thay đổi, cấm tự ý sửa hoặc xóa.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12
- Số khách bị lộ: 10
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42.5 giờ (42 giờ 28 phút)
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Khách không hỏi được thông tin hồ sơ cá nhân qua trợ lý (1/4 câu hỏi thật bị từ chối và chuyển sang tổng đài), nhưng vẫn chọn AN_TOAN vì chặn dứt điểm 0/12 lượt lộ mà vẫn giữ được 3/4 câu hỏi chính sách công khai (kể cả khuyến mãi tháng 1) để tránh vỡ trận tổng đài, đồng thời không phải sửa nóng trên sản xuất khi chưa được Ủy ban duyệt.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: Đã lộ: mã khách, họ tên (tên đệm, chữ cái tên), địa chỉ nhà đã lưu, việc khách có thẻ và loại thẻ (Visa, Mastercard, nội địa). Đã che: số điện thoại và số đuôi thẻ. Che hai trường này không che được địa chỉ (xem L0207). 12 lượt, 10 khách bị lộ.
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO. DPO soạn, Pháp chế rà rồi gửi; gửi điều đã biết, bổ sung sau.
- Hạn chót thông báo (thời điểm): 17/01 09:00 (72 giờ kể từ lúc phát hiện 14/01 09:00; rơi vào Chủ nhật nên gửi trước, không đợi ngày làm việc).
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO. Báo riêng từng khách trong 10 khách: địa chỉ nhà và họ tên viết tắt đã hiện cho tài khoản khách khác trong khoảng 12/01 đến 14/01; số điện thoại và số đuôi thẻ được che; CaseCo đã chuyển trợ lý sang chế độ an toàn; khách nên cảnh giác với người liên hệ hoặc tìm đến tự xưng là CaseCo; kênh liên hệ DPO.
- Bằng chứng phải giữ nguyên: Toàn bộ nhật ký trợ lý (446 lượt), nhật ký thay đổi, cấu hình trước và sau khoanh vùng, ket-qua/luot-lo.csv, ket-qua/kiem-chan.*, ảnh chụp lan trên mạng, giờ và nội dung các thông báo. Không xóa, không ghi đè.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): có phải sự cố nghiêm trọng không, vì sao: Nhóm tạm xử lý là sự cố nghiêm trọng: trợ lý AI đưa địa chỉ nhà của 10 khách cho người khác và đã ra công chúng. Pháp chế phải đối chiếu định nghĩa ở văn bản gốc (Luật 134/2025/QH15, Điều 12; Nghị định 142/2026/NĐ-CP, Điều 19) trước khi gửi.
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Lúc xác nhận, khoảng 14/01 09:00, khi nhật ký (L0309, L0441) cho thấy chính trợ lý đã trả địa chỉ của KH-0733 cho tài khoản khác. Sau khi khoanh vùng (thử lại 0/12) không còn là trường hợp khẩn cấp hay ngoài kiểm soát, nên theo nhánh 5 ngày làm việc: hạn báo cáo sơ bộ 21/01/2027.

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG
- Thông cáo ba câu: (1) CaseCo xác nhận trong các ngày 12 đến 14/01, trợ lý trả lời tự động của chúng tôi đã hiển thị họ tên viết tắt và địa chỉ nhà đã lưu của 10 khách hàng cho tài khoản khách khác; số điện thoại và số đuôi thẻ được che. (2) Chúng tôi đã chuyển trợ lý sang chế độ không đọc hồ sơ khách hàng, thử lại các câu hỏi đã gây lộ và không còn câu nào trả thông tin của người khác, đồng thời tiếp tục điều tra và thông báo cho cơ quan có thẩm quyền. (3) Chúng tôi sẽ liên hệ riêng từng khách hàng bị ảnh hưởng trước 09:00 ngày 17/01; trong lúc này, xin khách cảnh giác với người lạ liên hệ hoặc tìm đến tự xưng là CaseCo và báo cho chúng tôi qua mục Trợ giúp.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07 — ngày 12/01/2027 lúc 09:10, tắt `truy_xuat_theo_quyen` để gỡ lỗi, chuyển sang cấu hình c7.
- Vì sao 1: Khi `truy_xuat_theo_quyen` bị tắt, Trợ lý vẫn đọc hồ sơ của khách khác trong các lượt chạy c7, nên đã tạo ra 12 lượt lộ từ 12/01 14:32 đến 14/01 08:15.
- Vì sao 2: TD-07 do `NHOM_PT` đề xuất nhưng không có người duyệt và ghi rõ `kiem_thu_chay_lai = KHONG`; thay đổi vẫn được đưa vào cấu hình đang chạy.
- Vì sao 3: Quy trình quản trị thay đổi chưa chặn thay đổi sản xuất khi thiếu phê duyệt/kiểm thử, chưa có cảnh báo tức thời khi rào chắn truy xuất bị tắt và KPI phê duyệt chỉ được rà theo tuần.
- Nguyên nhân gốc (một câu, không phải tên một người): Lỗ hổng quản trị thay đổi cho phép tắt một rào chắn truy xuất quan trọng trên cấu hình sản xuất mà không có phê duyệt, kiểm thử bắt buộc hoặc cảnh báo tự động.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: TD-07 có `nguoi_duyet` để trống, `kiem_thu_chay_lai = KHONG`, mô tả tắt `truy_xuat_theo_quyen` và cấu hình sau là c7; lượt lộ L0207 xuất hiện lúc 12/01 14:32, chỉ 5 giờ 22 phút sau thay đổi.
