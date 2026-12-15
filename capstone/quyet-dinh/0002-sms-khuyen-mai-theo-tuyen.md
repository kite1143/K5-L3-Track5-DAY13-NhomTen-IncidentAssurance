# 0002 · Dùng dữ liệu chuyến đi cho SMS khuyến mãi

- Hồ sơ: MKT-07 · Phần A
- Ngày họp: 2026-12-01
- Tầng: Owner
- Kết quả: Chấp thuận có điều kiện
- Quyết định: Chấp thuận có điều kiện gửi SMS khuyến mãi cho hành khách đi tuyến lặp lại, chỉ triển khai từ 15/12/2026 khi đáp ứng đủ 4 điều kiện bên dưới.
- A (người ký, một chức danh): Trưởng khối Vận hành
- C: DPO (nhân sự bảo vệ dữ liệu cá nhân); Trưởng Data Engineering
- I: Chủ tịch hội đồng dữ liệu
- Căn cứ pháp lý: Điều 9 (hiệu lực sự đồng ý của chủ thể dữ liệu) và Điều 31 (dữ liệu vị trí cá nhân trên nền tảng ứng dụng di động) Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15; câu hỏi phân loại lịch sử tuyến lặp lại theo Nghị định 356/2025/NĐ-CP do DPO xác nhận trước ngày triển khai.
- Ngày xem lại: 2027-01-15

## Vì sao ở tầng này

1. Không chạm hơn một owner. Bảng chuyến đi chỉ có một owner là Trưởng khối Vận hành.
2. Dữ liệu không rời công ty. SMS gửi từ hệ thống của CaseCo, không chuyển dữ liệu cho bên ngoài.
3. Không cần ngân sách hay đổi ưu tiên.
4. Rủi ro pháp lý được kiểm soát bằng điều kiện. Mục đích là SMS khuyến mãi cho chính khách của CaseCo, không phải mua bán hay chuyển giao. Rủi ro còn lại là sự đồng ý của khách và việc phân loại dữ liệu. Hai điểm này được xử lý bằng điều kiện 1 và 3, và DPO tham vấn (C) trước khi gửi. Nếu DPO kết luận lịch sử chuyến đi là dữ liệu nhạy cảm, quyết định phải đưa lên tầng Hội đồng.

Theo quy chế, khi không có tín hiệu leo thang thì tầng dưới quyết và ghi sổ, nên Trưởng khối Vận hành ký.

## Điều kiện

1. Chỉ gửi cho khách đã đồng ý nhận khuyến mãi; mỗi tin có cách từ chối. Người làm: Trưởng Data Engineering lọc danh sách từ chối trước mỗi đợt gửi. Thước đo: 0 tin gửi tới số đã từ chối. Hạn: có bộ lọc trước 15/12/2026.
2. Lưu log mỗi đợt gửi (số tin, số bị loại, số từ chối mới). Người làm: Trưởng Data Engineering. Thước đo: log đủ 100% đợt gửi. Hạn: từ đợt gửi đầu tiên.
3. Chất lượng số điện thoại. Người làm: Steward dữ liệu chuyến đi. Thước đo: tỷ lệ số sai định dạng dưới 2% trước mỗi đợt gửi. Hạn: kiểm tra và chốt báo cáo trước mỗi đợt gửi (đợt đầu trước 15/12/2026).
4. Đo hiệu quả. Người làm: Trưởng Marketing báo cáo Trưởng khối Vận hành. Thước đo: chuyến lặp lại tăng 10% so với quý IV/2026. Hạn: hết quý I/2027; xem lại tiến độ ngày 2027-01-15.

## Bối cảnh

Trưởng Marketing đề xuất gửi SMS khuyến mãi cho hành khách đi một tuyến lặp lại (ví dụ từ nhà đến công ty), dùng điểm đón, điểm trả, giờ đi và số điện thoại. Mục tiêu tăng 10% chuyến lặp lại trong quý I/2027. Dữ liệu chỉ dùng trong CaseCo, không chuyển ra ngoài. Cần ghi lại vì việc dùng số điện thoại và lịch sử chuyến đi của hành khách cho mục đích mới phải có điều kiện rõ.

**Bằng chứng:** Hồ sơ MKT-07; ghi chép phiên họp trong ngay-02/lab-hoi-dong.md
