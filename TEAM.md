# TEAM · Track 5 · Day 13

- **Tên nhóm: NhomTen**
- **Lớp: L3-Track5**
- **Nhóm đọc chéo gói bảo đảm của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
| ---: | --- | --- | --- | --- |
| 1 | kite1143 | Nguyễn Tuấn Kiệt | 2A202603417 | Setup, Chu trình 3 \& KPI, Lab 13 Bước 2 (khoanh vùng \& log), Công nghệ bảo đảm A \& B, kiểm tra `labkit` |
| 2 | PhiHoangNamRaymond | Phí Hoàng Nam | 2A202603435 | Gom Capstone, Sổ tay sự cố \& Charter, Chu trình 1, Lab 13 Bước 1–3–4, Slide 1 sự cố, Công nghệ bảo đảm E |
| 3 | duhocsinh4to10 | Nguyễn Tiến Đạt | 2A202603922 | Lộ trình 12 tháng, Soát 3 chỗ không khớp \& Slide bảo vệ v1, Chu trình 2, Lab 13 Bước 5, Công nghệ bảo đảm C \& D |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-13/lab-13.md`).

| Phần | Người gõ | Người đọc | Người chạy |
| --- | --- | --- | --- |
| Chu trình 1 · Phân loại sự cố | Nam | Đạt | Kiệt |
| Chu trình 2 · Hợp đồng nhà cung cấp | Đạt | Kiệt | Nam |
| Chu trình 3 · Ba chỉ số (trước buổi) | Kiệt | Nam | Đạt |
| Lab 13 | Nam | Đạt | Kiệt |

## Vai trong diễn tập sự cố (Lab 13)

Mỗi người nhận một vai và nói bằng giọng của vai đó trong cả năm bước. Nhóm ít hơn năm người thì một người giữ hai vai cuối.

| Vai | Việc trong diễn tập | Ai |
| --- | --- | --- |
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ | Nam |
| DPO | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ | Nam |
| Kỹ thuật | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng | Kiệt |
| Pháp chế | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài | Đạt |
| Truyền thông | Viết thông cáo, là người phát ngôn duy nhất | Nam |

## Vai trong bảo vệ capstone

Bài trình bày 7 phút. Mỗi người nói ít nhất một phần, và hội đồng có thể hỏi bất kỳ ai về bất kỳ phần nào. Ghi đúng người sẽ nói.

| Phần | Thời lượng | Ai nói |
| --- | --- | --- |
| Sự cố hôm nay đã dạy gì | 1 phút | Nam |
| Hiện trạng và rủi ro của CaseCo | 1 phút | Nam |
| Framework: vai trò, chính sách, kiểm soát | 2 phút | Kiệt |
| Năm ưu tiên | 1 phút | Đạt |
| Chi phí và chỉ số | 1 phút | Kiệt |
| Quyết định cần lãnh đạo ký | 1 phút | Đạt |
| Ghi câu hỏi của hội đồng vào `bao-ve.md` | trong lúc hỏi đáp | Đạt |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @kite1143

- Việc đã làm: Thiết lập môi trường và kiểm tra `check_setup.py`; xây dựng 3 KPI Chu trình 3 (`ngay-13/kpi.csv`) và 9 KPI vận hành Capstone (`capstone/van-hanh/kpi.csv`); thực hiện Bước 2 diễn tập sự cố (đếm 12 lượt/10 khách từ nhật ký, chuyển chế độ `AN_TOAN` và xác minh 0/12 còn lộ); chuẩn bị lời nói phần Framework \& Chi phí/KPI (`loi-noi-kiet.md`); hoàn thiện Bài A (quét PII + 32 câu nhãn) và Bài B (kho che theo phiên `KhoPhien`) đạt 4/4 tự chấm, cùng kiểm tra các mốc `labkit`.
- Điều học được: Trong xử lý sự cố AI, luôn đếm phạm vi từ nhật ký và ưu tiên khoanh vùng có kiểm chứng (`AN_TOAN`) trước khi tìm nguyên nhân; rào chắn regex đầu ra (`an_pii`) dễ bỏ sót địa chỉ/họ tên nên không thể thay thế kiểm soát truy xuất theo quyền và quy trình phê duyệt thay đổi.

### @PhiHoangNamRaymond

- Việc đã làm: Gom capstone từ các ngày trước (`capstone/`, Charter); sổ tay sự cố v0 (`so-tay-su-co.md`); Chu trình 1 (`phan-loai-su-co.csv`); Lab 13 bước 3 và 4 (`dien-tap.md`); Slide 1 và lời nói phần Sự cố, Hiện trạng (`loi-noi-nam.md`); Bài E ML-BOM (`kiem_bom.py`, `novalm-mlbom.json`). Có dùng trợ lý AI (Claude Code) để soạn và chạy.
- Điều học được: Che số điện thoại và số thẻ không có nghĩa là không lộ: địa chỉ nhà vẫn hiện, nên phải chặn ngay ở lớp truy xuất theo quyền. Đi thuê mô hình thì điều không biết (phiên bản, dữ liệu dùng để làm gì) phải ghi `KHONG_RO` và đưa vào hợp đồng, không được viết như đã có cam kết.

### @Đạt

- Việc đã làm: hoàn thiện lộ trình 12 tháng, hồ sơ và kịch bản bảo vệ, Chu trình 2, nguyên nhân gốc Lab 13, bộ câu tấn công và niêm phong nhật ký.
- Điều học được: một sự cố không chỉ là lỗi mô hình; phải chứng minh được quyền quyết định, phê duyệt thay đổi, bằng chứng nhật ký và điều kiện mở lại.
