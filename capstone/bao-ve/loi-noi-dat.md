# Lời nói phần của Đạt · 2 phút và chuẩn bị hỏi đáp

## 4:00–5:00 · Năm ưu tiên và lộ trình 12 tháng (Slide 4)

Lộ trình của chúng tôi nâng mức trưởng thành từ 2 lên 3 trong 12 tháng. Đây không phải danh sách việc chung chung: có 5 ưu tiên, 6 mốc triển khai, mỗi mốc có đúng một chủ là chức danh CaseCo, hạn và KPI.

Trong Q1, `CHU_HT` chuẩn hóa sổ tay và cơ chế chỉ huy sự cố; `RR_AI` hoàn tất hồ sơ đánh giá tác động cho 3 hệ thống AI cấp 3. Trong Q2, `CHU_DL` hoàn thiện chủ sở hữu và lịch lưu giữ cho 11/11 bảng dữ liệu; `PHAP_CHE` bổ sung điều khoản báo sự cố 24 giờ và quyền kiểm toán cho hợp đồng NovaLM. Q3, `RR_AI` khóa cổng thay đổi và kiểm thử hồi quy. Q4, `AN_NINH` chứng minh thời gian khoanh vùng không quá 60 phút và năng lực diễn tập đạt ít nhất 95%.

Điểm quan trọng là lộ trình không giao trách nhiệm cho IT, nhóm phát triển hay nhà cung cấp. Các chủ, kết quả và KPI đều kiểm lại được trong `capstone/van-hanh/lo-trinh.csv` và `capstone/van-hanh/kpi.csv`.

## 6:00–7:00 · Quyết định cần lãnh đạo ký (Slide 6)

Quyết định chúng tôi xin ký hôm nay là: **Chủ tịch Ủy ban Quản trị AI phê duyệt lộ trình Q1–Q4 và ủy quyền cho Giám đốc Chăm sóc khách hàng tắt Trợ lý khẩn cấp; hoàn tất ký trước 31/01/2027 và rà soát lại trước 31/03/2027.**

Về hợp đồng, Trưởng phòng Pháp chế phải rà bốn điểm còn thiếu trước khi ký với NovaLM: không dùng dữ liệu CaseCo để huấn luyện, nơi lưu trữ và chuyển dữ liệu, quyền kiểm toán, và thông báo sự cố trong 24 giờ. Bằng chứng là `ngay-13/dieu-khoan-thieu.csv`; đây là điều kiện quản trị đề xuất, không phải khẳng định NovaLM đã chấp thuận.

Khi được hỏi ai được mở lại trợ lý, câu trả lời là Ủy ban Quản trị AI, sau khi kiểm thử đạt và có phê duyệt bằng văn bản. Khi chưa có dự toán hoặc văn bản pháp lý gốc, tôi sẽ nói rõ giới hạn và hạn bổ sung thay vì bịa số.

## Hỏi đáp về lộ trình và hợp đồng

| Câu hỏi | Trả lời ngắn | Mở file |
|---|---|---|
| Vì sao mục tiêu chỉ tăng từ mức 2 lên 3? | Baseline catalog ngày 02/12/2026 là 0/11 dòng đủ ba trường; một bậc trong 12 tháng có thể đo được và phù hợp bằng chứng hiện có. | `lo-trinh.md`, `charter-v0.md` |
| Vì sao có 6 mốc nhưng nói 5 ưu tiên? | Ưu tiên P5 gồm hai mốc: khóa thay đổi/kiểm thử ở Q3 và năng lực diễn tập/khoanh vùng ở Q4; CSV tách để mỗi việc có một kết quả đo được. | `lo-trinh.csv` |
| NovaLM đã đồng ý bốn điều khoản chưa? | Chưa có bằng chứng đã ký. Đây là các điều khoản CaseCo phải yêu cầu và Pháp chế phải rà trước khi ký. | `ngay-13/dieu-khoan-thieu.csv` |
| Ai chịu trách nhiệm nếu nhà cung cấp từ chối? | CaseCo vẫn chịu trách nhiệm trước khách hàng; Pháp chế và chủ hệ thống phải đánh giá rủi ro, đàm phán hoặc không đưa dịch vụ vào vận hành. | `du-lieu/tom-tat-su-co.md`, `so-tay-su-co.md` |
