# Slide bảo vệ v1 · NhomTen

> Kịch bản slide khóa trước 12:00. 7 slide, tổng thời lượng 7 phút. Slide 1 được thiết kế để thay nhanh sau Lab 13 nếu số liệu diễn tập thay đổi.

## Slide 1 · 0:00–1:00 · Sự cố và bài học

**Trợ lý CaseCo đưa địa chỉ nhà của khách cho người khác: 12 lượt, 10 khách, 42,5 giờ mới phát hiện.**

- Điều mở ra: TD-07 (12/01 09:10) tắt `truy_xuat_theo_quyen`, không người duyệt, không chạy lại kiểm thử; lượt lộ đầu sau 5 giờ 22 phút.
- Lẽ ra bắt được: cổng thay đổi chặn TD-07 trước khi triển khai; KPI "0 lượt lộ/tháng" rà hằng ngày. **Cổng chưa có, hạn 21/01/2027.**
- Đã làm: chuyển `AN_TOAN`, thử lại 0/12 câu còn lộ; báo cơ quan và khách trước 17/01 09:00.

## Slide 2 · 1:00–2:00 · Hiện trạng và rủi ro

- 7 hệ thống AI trong sổ đăng ký; A05, A08, A10 là cấp 3 theo phân loại EU trong `xep-loai-rui-ro.csv`.
- Trợ lý CaseCo là A06, chủ hệ thống là Giám đốc Chăm sóc khách hàng.
- Baseline catalog: 0/11 dòng đủ chủ dữ liệu, mô tả được duyệt và nhãn dữ liệu cá nhân.
- Khoảng trống chính: quyền truy xuất, quản trị thay đổi và chứng minh bằng log.

## Slide 3 · 2:00–4:00 · Framework kiểm soát

| Quyết định | Ai quyết | Control | Bằng chứng | KPI |
|---|---|---|---|---|
| Cho trợ lý đọc dữ liệu nào | Chủ dữ liệu khách hàng + DPO khi có PII | `truy_xuat_theo_quyen`, `an_pii` | Catalog, cấu hình c6/c7, log hội thoại | 0 lượt lộ PII/tháng |
| Tắt và mở lại trợ lý | Chủ hệ thống/RR_AI tắt; UB_AI duyệt mở lại | Chế độ `AN_TOAN` hoặc `TAT`, kiểm thử 6/6 | Phiếu sự cố, kết quả thử lại, phê duyệt | Khoanh vùng <= 60 phút |
| Đổi mô hình, ngưỡng hoặc dữ liệu | RR_AI điều phối, UB_AI duyệt cấp phù hợp | Phê duyệt trước và kiểm thử hồi quy | Change log, model registry | 100% thay đổi có duyệt |

## Slide 4 · 4:00–5:00 · Năm ưu tiên trong 12 tháng

1. Q1: chỉ huy sự cố và AIIA cho 3 hệ thống cấp 3.
2. Q2: catalog đủ 11/11 và hợp đồng NovaLM có báo sự cố 24 giờ/quyền kiểm toán.
3. Q3: mọi thay đổi Trợ lý có duyệt trước, bộ chuẩn đạt 6/6.
4. Q4: diễn tập đạt ít nhất 95% nhân sự và khoanh vùng <= 60 phút.

Chủ và hạn chi tiết: `capstone/van-hanh/lo-trinh.csv`.

## Slide 5 · 5:00–6:00 · Nguồn lực và đo lường

- Nhân sự: CHU_HT, RR_AI, AN_NINH, DPO, PHAP_CHE và CHU_DL theo đúng vai trò; không giao trách nhiệm cho nhóm phát triển hay nhà cung cấp.
- Ngân sách: chưa có dự toán đã duyệt; lập dự toán công cụ log/kiểm thử trước 31/01/2027 từ ngân sách vận hành rủi ro.
- Đo lường: 8 KPI trong `capstone/van-hanh/kpi.csv`, gồm dữ liệu, AI, sự cố, bên thứ ba và con người.

## Slide 6 · 6:00–7:00 · Quyết định cần ký

**Chủ tịch Ủy ban Quản trị AI ký trước 31/01/2027:** phê duyệt lộ trình Q1–Q4 và cơ chế tắt khẩn cấp; chỉ mở lại sau khi kiểm thử đạt và có phê duyệt bằng văn bản.

- Giám đốc Chăm sóc khách hàng: chủ hệ thống và người tắt khẩn cấp.
- DPO + Pháp chế: đánh giá và rà thông báo.
- Ủy ban Quản trị AI: duyệt mở lại.

## Slide 7 · Phụ lục bằng chứng dùng khi hỏi đáp

- Vai trò: `du-lieu/vai-tro.csv`.
- Sự cố và thay đổi: `du-lieu/nhat-ky-thay-doi.csv`, `du-lieu/nhat-ky-tro-ly.csv`.
- Kiểm soát: `capstone/khung-ai/ma-tran-kiem-soat.csv`.
- Vận hành: `capstone/van-hanh/so-tay-su-co.md`, `kpi.csv`, `lo-trinh.csv`.
- Căn cứ học tập về 72 giờ: `du-lieu/tom-tat-su-co.md`; Pháp chế phải kiểm văn bản gốc trước khi dùng thật.

## Kịch bản điều phối tập dượt 7 phút

- Bấm giờ ở 0:00, 1:00, 2:00, 4:00, 5:00, 6:00 và dừng ở 7:00; Đạt giữ giờ và ghi câu hỏi.
- Nhóm đối tác hỏi ba câu chung: ai chịu trách nhiệm, năm đầu tốn bao nhiêu, nghĩa vụ pháp lý nào là ưu tiên.
- Mỗi thành viên trả lời ít nhất một câu bằng đường dẫn file; nếu chưa có số liệu thì nói rõ “chưa có” và hạn bổ sung.
