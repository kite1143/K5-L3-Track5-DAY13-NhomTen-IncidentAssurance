# Bảo vệ capstone · nhóm NhomTen

> Bản v1 khóa cho phần trình bày 7 phút. Mục 4–5 được để lại cho ghi chép sau phiên bảo vệ.

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp (file và ngày) | Đã sửa thế nào, ở file nào |
|---:|---|---|
| 1 | Tóm tắt sự cố yêu cầu khoanh vùng mức 1 trong 30 phút, trong khi KPI vận hành dùng mốc xác nhận chặn hoàn toàn trong 60 phút; nếu coi hai mốc là một sẽ khó biết ai phải hành động trước. | Tách hai mốc trong `capstone/van-hanh/so-tay-su-co.md`: 30 phút đầu là mở sự cố, tắt/chuyển an toàn và báo DPO; KPI `Thời gian khoanh vùng sự cố mức 1` đo tới khi xác nhận hết rò rỉ, mục tiêu <= 60 phút. Cách tách này cũng được đưa vào mốc Q4 trong `capstone/van-hanh/lo-trinh.csv`. |
| 2 | `du-lieu/nhat-ky-thay-doi.csv` ghi TD-07 do `NHOM_PT` tắt `truy_xuat_theo_quyen` mà không có phê duyệt; nhưng `du-lieu/vai-tro.csv` nói nhóm phát triển chỉ sửa theo lệnh và không sở hữu rủi ro. | Quy định lại trong `capstone/van-hanh/so-tay-su-co.md` và lộ trình Q3: chỉ `CHU_HT` hoặc `RR_AI` được ra lệnh tắt, mọi thay đổi phải có phê duyệt trước; KPI phê duyệt thay đổi lấy chính nhật ký thay đổi làm bằng chứng. TD-07 được giữ nguyên làm bằng chứng sự cố, không sửa dữ liệu nguồn. |
| 3 | Charter còn để “Điền ở Ngày 13”, trong khi sổ tay và KPI đã quy định người chịu trách nhiệm, hạn 72 giờ và nguồn bằng chứng; người đọc không biết phần nào là chính sách đã thống nhất. | Dùng `capstone/bao-ve/slide-bao-ve-v1.md` làm mục lục bằng chứng và ghi rõ các file chuẩn trong phần “Bảo đảm và sự cố” của Charter: sổ tay sự cố, `ngay-13/kpi.csv`, `capstone/van-hanh/kpi.csv` và `lo-trinh.csv`. Các điểm còn phải xác nhận pháp lý được nêu là giới hạn, không trình bày như kết luận đã kiểm chứng. |

## 2. Kịch bản 7 phút

| Phần | Phút | Ai nói | Một câu chính |
|---|---:|---|---|
| Sự cố hôm nay đã dạy gì | 1 | Nam | Trợ lý làm lộ địa chỉ khách vì lớp truy xuất theo quyền bị tắt; phải khoanh vùng trước, truy nguyên sau. |
| Hiện trạng và rủi ro của CaseCo | 1 | Nam | CaseCo có 7 hệ thống AI trong sổ đăng ký, trong đó 3 hệ thống cấp 3 theo EU; baseline catalog còn 0/11 dòng đủ ba trường kiểm soát. |
| Framework: vai trò, chính sách, kiểm soát | 2 | Kiệt | Chủ hệ thống chịu trách nhiệm; DPO/Pháp chế xử lý nghĩa vụ; control có bằng chứng ở ma trận kiểm soát, nhật ký, AIIA và bộ kiểm thử. |
| Năm ưu tiên | 1 | Đạt | 5 ưu tiên được triển khai thành 6 mốc Q1–Q4, có chủ, hạn và KPI trong `lo-trinh.csv`. |
| Chi phí và chỉ số | 1 | Kiệt | Dùng nhân sự hiện có và ngân sách vận hành/rủi ro; theo dõi 8 KPI về dữ liệu, AI, sự cố, bên thứ ba và con người. |
| Quyết định cần lãnh đạo ký | 1 | Đạt | Hội đồng phê duyệt lộ trình 12 tháng, quyền tắt khẩn cấp và nguyên tắc không mở lại trước khi kiểm thử đạt. |

Lời nói chi tiết của Đạt: [`loi-noi-dat.md`](loi-noi-dat.md). Chuẩn bị phản biện và phiếu ghi câu hỏi: [`cau-hoi-phan-bien.md`](cau-hoi-phan-bien.md).

## 3. Slide và quyết định cần ký

- Slide: [`slide-bao-ve-v1.md`](slide-bao-ve-v1.md), gồm 7 slide, mỗi slide một ý và nằm trong giới hạn 8 slide.
- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay: **Chủ tịch Ủy ban Quản trị AI phê duyệt lộ trình Q1–Q4 và ủy quyền cho Giám đốc Chăm sóc khách hàng tắt Trợ lý khẩn cấp; hoàn tất ký trước 31/01/2027, rà soát lại trước 31/03/2027.**
- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:
  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: **Giám đốc Chăm sóc khách hàng là chủ hệ thống và chỉ huy sự cố; control lẽ ra phải chặn là `truy_xuat_theo_quyen`, cùng kiểm soát đầu ra `an_pii`. Bằng chứng: `du-lieu/vai-tro.csv`, `capstone/van-hanh/so-tay-su-co.md` và `du-lieu/nhat-ky-thay-doi.csv`.**
  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: **Repo chưa có dự toán tiền đã được phê duyệt. Nhóm xin dùng nhân sự hiện có trong Vận hành, Rủi ro AI, DPO và Pháp chế; trước 31/01/2027, Giám đốc Tài chính lập dự toán cho công cụ log/kiểm thử và đưa vào ngân sách vận hành rủi ro. Không bịa một con số khi chưa có báo giá.**
  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: **Tài liệu học tập nêu Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Điều 23 và mốc 72 giờ, cùng Nghị định 356/2025/NĐ-CP về nội dung thông báo; nhóm chỉ dùng đây là căn cứ trong bài, còn Pháp chế phải kiểm văn bản gốc trước khi gửi thật. Nguồn trong repo: `du-lieu/tom-tat-su-co.md` và sổ tay.**

## 4. Câu hỏi của hội đồng và câu trả lời

> Ghi trong lúc hỏi đáp, sửa lại sau buổi. Các dòng dưới đây là khung ghi chép, chưa phải kết quả của một phiên hỏi đáp đã diễn ra.

Biểu mẫu chi tiết và câu hỏi phản biện của Đạt: [`cau-hoi-phan-bien.md`](cau-hoi-phan-bien.md).

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | Chưa ghi; người ghi: Đạt | Chưa diễn ra | Cập nhật trước 23:59 cùng ngày, kèm file và số liệu đã dùng. |
| 2 | Chưa ghi; người ghi: Đạt | Chưa diễn ra | Cập nhật trước 23:59 cùng ngày, không suy đoán khi thiếu bằng chứng. |
| 3 | Chưa ghi; người ghi: Đạt | Chưa diễn ra | Cập nhật trước 23:59 cùng ngày, ghi rõ giới hạn và hạn bổ sung nếu có. |

## 5. Việc đã sửa sau bảo vệ

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| Chưa có góp ý trước phiên bảo vệ | Chưa áp dụng | Sẽ cập nhật sau khi nhận câu hỏi thực tế. |
| Chưa có góp ý trước phiên bảo vệ | Chưa áp dụng | Sẽ cập nhật sau khi nhận câu hỏi thực tế. |
| Chưa có góp ý trước phiên bảo vệ | Chưa áp dụng | Sẽ cập nhật sau khi nhận câu hỏi thực tế. |
