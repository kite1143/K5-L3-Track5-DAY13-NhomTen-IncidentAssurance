# DPIA · FaceCheck và SafeScore · Phí Hoàng Nam (làm cá nhân)

> Mẫu cho Lab 6. Thay mọi "…" bằng nội dung thật. Các bảng chi tiết nằm trong `luong-du-lieu.csv`, `muc-dich.csv`, `rui-ro.csv`;
> ở đây chỉ viết phần máy không tính được. Chạy `python3 scripts/kiem_dpia.py` để soát.
>
> Thứ tự các mục bám nội dung báo cáo đánh giá tác động (Mẫu số 10; Nghị định 356/2025, Điều 19 khoản 3):
> thông tin các bên → mô tả mục đích, loại dữ liệu, hoạt động xử lý, sơ đồ luồng → đánh giá tuân thủ → rủi ro, hậu quả
> → biện pháp giảm thiểu → kết luận. Hồ sơ thật gửi cơ quan chuyên trách trong 60 ngày kể từ khi bắt đầu xử lý (Luật 91, Điều 21), kèm Mẫu 02a/02b, hợp đồng xử lý dữ liệu và
> các chính sách liên quan; lab chỉ làm phần báo cáo.

## 1 · Mô tả

- Tính năng làm gì, cho ai, từ khi nào: FaceCheck quét khuôn mặt tài xế đầu mỗi ca để chống cho mượn tài khoản (41 vụ trong quý 3/2026); SafeScore ghi GPS, tốc độ, gia tốc để chấm điểm an toàn hằng tuần, điểm quyết định mức ưu tiên xếp chuyến và xét thưởng, kỷ luật. Đặc tả bản 0.9, dự kiến áp dụng cho toàn bộ tài xế.
- Bên kiểm soát dữ liệu: CaseCo · Bên xử lý (nhà cung cấp): FaceCheck Pte. Ltd. (Singapore), nhà cung cấp đám mây sao lưu (Singapore); bên thứ ba: nhà cung cấp SDK phân tích.
- Số tài xế bị ảnh hưởng (ước lượng): chưa có trong đặc tả; giả định toàn bộ tài xế đang hoạt động, cần số thật từ Vận hành để biết có vượt ngưỡng phải lập hồ sơ hay không.

## 2 · Mục đích, loại dữ liệu và luồng

- Bảng mục đích ở `muc-dich.csv`, luồng ở `luong-du-lieu.csv`, sơ đồ máy sinh ở `ket-qua/dpia-tom-tat.md`.
- Dữ liệu cá nhân nhạy cảm trong luồng: `anh_khuon_mat` và `vector_khuon_mat` là sinh trắc học dùng để nhận diện; `anh_cccd` là ảnh giấy tờ tùy thân; `toa_do_gps` là vị trí qua dịch vụ định vị cho thấy nhà, nơi làm việc, thói quen; `danh_sach_ung_dung` là dữ liệu theo dõi hành vi trên không gian mạng. Lộ hay dùng sai có thể gây hại lâu dài vì khuôn mặt không đổi được.

## 3 · Cần thiết và cân xứng

- Quét mặt mỗi ca có cần không, hay mỗi tuần, hay chỉ khi có dấu hiệu bất thường? Không cần mỗi ca. Chốt một cách: chỉ quét khi đăng ký hoặc đổi thiết bị, hoặc khi có dấu hiệu bất thường (đăng nhập từ máy lạ, hai chuyến chồng giờ); không quét định kỳ hay ngẫu nhiên. Mức này ít xâm phạm hơn mà vẫn chặn được cho mượn tài khoản.
- Có cần gửi `anh_cccd` sang nhà cung cấp không, hay chỉ lần đầu? Chỉ cần một lần khi đăng ký để tạo mẫu so sánh; các lần sau so với mẫu đã lưu nên không gửi lại ảnh căn cước ra nước ngoài. Tốt hơn nữa là so khớp tại Việt Nam.
- GPS mỗi giây kể cả lúc không chở khách có cần không? Không. Điểm an toàn chỉ cần tốc độ và gia tốc khi đang chở khách; GPS chỉ cần mỗi vài giây, và chỉ trong chuyến.
- Những trường máy báo "thu thừa", nhóm xử lý thế nào: `danh_ba_dien_thoai` và `danh_sach_ung_dung` do SDK bên thứ ba bật mặc định, không mục đích nào cần: tắt cấu hình thu và yêu cầu nhà cung cấp xóa dữ liệu đã thu. `anh_cccd` giữ ở mức một lần đăng ký.
- Điều khoản "nhà cung cấp dùng ảnh để cải thiện mô hình": từ chối. Đây là mục đích khác không có cơ sở pháp lý và tài xế không được biết; đàm phán hợp đồng xử lý dữ liệu để FaceCheck chỉ xử lý theo chỉ dẫn của CaseCo và xóa ảnh trong 24 giờ.

## 4 · Chuyển ra nước ngoài

- Các chặng ra nước ngoài nhóm tìm được: A1 (ảnh khuôn mặt và ảnh CCCD tới API FaceCheck, Singapore); C1 (sao lưu hằng đêm kho tài xế sang đám mây Singapore; loại ảnh khuôn mặt và ảnh CCCD khỏi phạm vi sao lưu, chỉ sao lưu vector, GPS, điểm an toàn); C2 (SDK phân tích, nơi lưu chưa rõ nên coi là nước ngoài).
- Hồ sơ cần lập, gửi ai, hạn bao lâu: hồ sơ đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (Mẫu số 09, kèm Mẫu 01a/01b; Nghị định 356/2025, Điều 18), gửi cơ quan chuyên trách của Bộ Công an (A05) trong 60 ngày kể từ ngày đầu tiên chuyển (Luật 91, Điều 20). Phải lập cho cả ba chặng và hoàn thành trước khi bật tính năng; nếu hồ sơ chưa xong thì chưa bật.

## 5 · Quyền của tài xế

- Tài xế được biết những gì trước khi bật tính năng: mục đích từng loại dữ liệu, bên nhận và nơi xử lý (Singapore), thời hạn lưu, việc điểm an toàn ảnh hưởng ưu tiên xếp chuyến, thưởng và kỷ luật, cách khiếu nại và cách rút lại; thông báo riêng từng mục đích, không gộp.
- Tài xế khiếu nại điểm an toàn hoặc khóa tài khoản sai ở đâu, ai xem lại: nút khiếu nại trong app tài xế; Trưởng vận hành tài xế chỉ định người duyệt độc lập với người ra quyết định, trả lời trong 5 ngày làm việc, trong lúc chờ không khóa hoàn toàn.
- Thời hạn lưu ảnh, vector, GPS và việc khi hết hạn: ảnh khuôn mặt 24 giờ sau khi so khớp (và không nằm trong bản sao lưu); `anh_cccd` giữ trong hồ sơ tuyển dụng đến khi tài xế nghỉ việc rồi xóa trong 30 ngày, không sao lưu ra nước ngoài; vector đến khi tài xế nghỉ việc rồi xóa trong 30 ngày; GPS chi tiết 30 ngày, sau đó giữ điểm tổng hợp; bản sao lưu ra nước ngoài chỉ giữ tối đa 30 ngày theo vòng ghi đè nên dữ liệu đã xóa ở nguồn biến mất khỏi bản sao trong 30 ngày; hết hạn thì job xóa tự động, có log, và FaceCheck, đơn vị sao lưu cùng xóa.
- Tài xế rút đồng ý hoặc phản đối ở đâu, CaseCo phải phản hồi và thực hiện trong bao lâu (Nghị định 356, Điều 5), và việc phải báo tới FaceCheck: ở Cài đặt trong app hoặc gửi DPO; phản hồi trong 2 ngày làm việc, thực hiện trong 15 ngày, 20 ngày nếu FaceCheck và bên sao lưu phải cùng làm; CaseCo báo FaceCheck và nhà cung cấp đám mây để xóa bản sao của họ.
- Nếu ảnh, vector hoặc GPS bị lộ: báo tài xế trong 72 giờ kể từ khi phát hiện (Điều 29.1.a); thông báo cơ quan chuyên trách theo Mẫu 08 (tính chất vụ việc, loại và số lượng dữ liệu, đầu mối, hậu quả, biện pháp; Điều 28); lưu hồ sơ vi phạm ít nhất 5 năm sau khi khắc phục (Điều 29.1.c); FaceCheck phải báo CaseCo ngay khi phát hiện, hợp đồng ghi rõ hạn (đề xuất 24 giờ) để CaseCo kịp hạn 72 giờ.

## 6 · Kết luận

**Kết luận:** CHAP_NHAN_CO_DIEU_KIEN

<!-- Một trong: CHAP_NHAN · CHAP_NHAN_CO_DIEU_KIEN · DUNG -->

- Điều kiện kèm theo (nếu có): (1) hoàn thành và nộp hồ sơ chuyển ra nước ngoài cho FaceCheck, sao lưu và SDK trước khi bật; (2) ký hợp đồng xử lý dữ liệu cấm FaceCheck dùng ảnh để huấn luyện, ảnh xóa trong 24 giờ; (3) tắt SDK thu danh bạ và danh sách ứng dụng; (4) chỉ quét mặt khi đăng ký, đổi thiết bị hoặc có dấu hiệu bất thường, bỏ gửi lại ảnh CCCD; loại ảnh khỏi sao lưu, bản sao lưu ghi đè trong 30 ngày; (5) GPS chỉ khi chở khách; (6) không khóa tự động, có người duyệt và đường khiếu nại; (7) mục đích xếp ưu tiên và kỷ luật (P3, P4) chưa triển khai cho tới khi có quy chế thông báo trước cho tài xế; (8) đặt thời hạn lưu và job xóa; (9) kế hoạch xử lý vi phạm 72 giờ được diễn tập.
- Rủi ro còn lại cao nhất và vì sao chấp nhận được hoặc không: điểm 4 (chuyển ra nước ngoài và quyết định tự động). Chấp nhận được vì đã có hồ sơ, hợp đồng, khóa do CaseCo giữ và người duyệt; nếu không lập được hồ sơ hoặc FaceCheck không chịu điều khoản cấm huấn luyện thì chuyển kết luận thành DUNG.
- Người ký (owner nghiệp vụ): Trưởng vận hành tài xế · Nhân sự bảo vệ dữ liệu: Nhân sự bảo vệ dữ liệu cá nhân (DPO) của CaseCo · Ngày: 2026-12-07
