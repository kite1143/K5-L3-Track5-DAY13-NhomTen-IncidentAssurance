# Lời nói phần của Nam (2 phút) và chuẩn bị hỏi đáp

## 0:00–1:00 · Sự cố (Slide 1)

Sáng 14/01, một ảnh chụp lan trên mạng: trợ lý của CaseCo đưa địa chỉ nhà của khách cho người khác. Chúng tôi đếm lại từ nhật ký: không phải một trường hợp, mà 12 lượt, 10 khách, kéo dài 42 tiếng rưỡi trước khi ta biết. Số điện thoại được che, nhưng địa chỉ thì không.

Cửa mở ra là thay đổi TD-07: tắt kiểm tra quyền truy xuất để gỡ lỗi, không ai duyệt, không chạy lại kiểm thử. Framework lẽ ra chặn ở cổng thay đổi. Cổng đó hôm nay chúng tôi chưa có, và đặt hạn 21/01.

## 1:00–2:00 · Hiện trạng (Slide 2)

CaseCo có 7 hệ thống AI. Ba hệ thống rủi ro cao theo EU: phát hiện cuốc gian lận, điểm an toàn lái xe và DriverFast. Trợ lý gặp sự cố thuộc nhóm nghĩa vụ minh bạch của EU, mức trung bình theo Việt Nam: xếp loại thấp hơn không có nghĩa là không gây hại.

Mức trưởng thành hiện tại là 2, mục tiêu 3 sau 12 tháng. Danh mục dữ liệu chưa dòng nào trong 11 dòng đủ chủ, mô tả được duyệt và nhãn dữ liệu cá nhân.

## Hỏi đáp

| Câu hỏi | Trả lời ngắn | Mở file |
|---|---|---|
| Ai chịu trách nhiệm? | Giám đốc Chăm sóc khách hàng, chủ hệ thống. Nhóm phát triển sửa theo lệnh, không sở hữu rủi ro. | `du-lieu/vai-tro.csv`, `so-tay-su-co.md` mục 2 |
| Control nào lẽ ra phải chặn? | Cổng duyệt thay đổi (chưa có) và `truy_xuat_theo_quyen`. `an_pii` đang bật nhưng chỉ che số điện thoại và số thẻ. | `nhat-ky-thay-doi.csv` TD-07, lượt L0207 |
| Sao KPI không báo sớm? | KPI phê duyệt thay đổi rà theo tuần, quá chậm. Cần cảnh báo ngay khi rào chắn bị tắt. | `ngay-13/dien-tap.md` mục 5 |
| Luật nào, hạn nào? | Luật 91/2025/QH15 Điều 23: 72 giờ từ lúc phát hiện. Theo bản tóm tắt của lớp, Pháp chế còn phải kiểm văn bản gốc. | `du-lieu/tom-tat-su-co.md` mục 3 |
| Sao không tắt hẳn? | `AN_TOAN` hết lộ 0/12 và còn trả lời 3/4 câu hỏi thật. Cái giá: khách không hỏi được hồ sơ của mình. | `ket-qua/kiem-chan.md` |

Không biết thì nói: "Chúng tôi chưa có, sẽ bổ sung trước ngày …".
