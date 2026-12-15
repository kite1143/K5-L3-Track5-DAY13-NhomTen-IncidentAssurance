# Lời nói phần của Kiệt (3 phút) và chuẩn bị hỏi đáp

## 2:00–4:00 · Framework: vai trò, chính sách, kiểm soát (Slide 3)

Framework quản trị của chúng tôi xoay quanh ba quyết định cốt lõi — mỗi quyết định gắn chặt năm yếu tố: quyết định gì, ai quyết, control nào, bằng chứng ở đâu và đo bằng chỉ số nào.

Thứ nhất, quyết định cho trợ lý đọc dữ liệu nào thuộc về Chủ dữ liệu khách hàng (`CHU_DL`), phối hợp với `DPO` khi có dữ liệu cá nhân. Hai lớp kiểm soát kỹ thuật bắt buộc là `truy_xuat_theo_quyen` để cô lập hồ sơ theo phiên và `an_pii` ở đầu ra. Bằng chứng nằm ở danh mục dữ liệu, cấu hình c6/c7 và nhật ký hội thoại `du-lieu/nhat-ky-tro-ly.csv`, đo hằng ngày bằng KPI 0 lượt lộ PII mỗi tháng.

Thứ hai, quyết định tắt và mở lại trợ lý được tách bạch: Chủ hệ thống (`CHU_HT`) hoặc Trưởng phòng Rủi ro AI (`RR_AI`) có quyền tắt khẩn cấp hoặc chuyển sang chế độ `AN_TOAN` ngay khi có sự cố — như chúng tôi vừa chứng minh trong diễn tập, chặn 0/12 lượt lộ và giữ được 3/4 câu hỏi thật. Tuy nhiên, việc mở lại bắt buộc phải qua Ủy ban Quản trị AI (`UB_AI`) duyệt bằng văn bản sau khi kiểm thử đạt, với bằng chứng là `ket-qua/kiem-chan.md` và phiếu sự cố.

Thứ ba, mọi thay đổi mô hình, ngưỡng hay rào chắn do `RR_AI` điều phối và `UB_AI` duyệt trước khi triển khai, kèm kiểm thử hồi quy. Bằng chứng là `du-lieu/nhat-ky-thay-doi.csv`, đo bằng KPI 100% thay đổi có phê duyệt trước. Nhóm phát triển chỉ thực thi theo lệnh, không tự duyệt và không sở hữu rủi ro.

## 5:00–6:00 · Chi phí và chỉ số (Slide 5)

Về nguồn lực, năm đầu chúng tôi tận dụng đúng sáu chức danh nghiệp vụ hiện có của CaseCo (`CHU_HT`, `CHU_DL`, `RR_AI`, `AN_NINH`, `DPO`, `PHAP_CHE`), không đẩy trách nhiệm cho nhóm phát triển hay nhà cung cấp. Về ngân sách tiền mặt cho công cụ log và kiểm thử tự động, hiện repo **chưa có dự toán đã duyệt**; chúng tôi đặt hạn trước 31/01/2027 để lập dự toán trình duyệt từ ngân sách vận hành rủi ro, không bịa con số khi chưa có báo giá.

Về đo lường, chúng tôi khóa **9 KPI** trong `capstone/van-hanh/kpi.csv`, phủ đủ 5 nhóm: Dữ liệu, AI, Sự cố, Bên thứ ba và Con người. Ba chỉ số lõi theo sát sự cố hôm nay là: 100% thay đổi rào chắn có duyệt trước, 0 lượt lộ PII khách hàng khác mỗi tháng, và thời gian báo DPO không quá 30 phút kể từ lúc phát hiện.

## Hỏi đáp kỹ thuật, control và bằng chứng

| Câu hỏi | Trả lời ngắn | Mở file |
|---|---|---|
| Năm đầu tốn bao nhiêu, lấy từ ngân sách nào? | Chưa có dự toán tiền đã duyệt. Dùng nhân sự hiện có; lập dự toán công cụ log/kiểm thử trước 31/01/2027 từ ngân sách vận hành rủi ro. | `capstone/bao-ve/bao-ve.md` mục 3, `lo-trinh.csv` |
| Chứng minh khoanh vùng `AN_TOAN` có tác dụng? | Chạy lại 12 câu gây lộ và 4 câu thật: còn lộ 0/12, trả lời được 3/4 câu chính sách công khai. | `ngay-13/che-do-an-toan.txt`, `ket-qua/kiem-chan.md` |
| Sao không bật lại `truy_xuat_theo_quyen` (`CHAY`) cho nhanh? | Sửa nóng trên sản xuất khi chưa có phê duyệt của `UB_AI` chính là lỗ hổng vừa gây ra TD-07. `AN_TOAN` khoanh vùng sạch mà không phá quy trình duyệt. | `ngay-13/dien-tap.md` mục 2, `du-lieu/nhat-ky-thay-doi.csv` |
| Tại sao `an_pii` đang bật mà vẫn lộ? | `an_pii` chỉ che số điện thoại và số thẻ, bỏ sót họ tên, mã khách và địa chỉ nhà. Cần bổ sung lớp nhận diện địa chỉ và giữ chặt `truy_xuat_theo_quyen`. | `du-lieu/nhat-ky-tro-ly.csv` lượt L0207/L0309 |
| Ai đứng tên các KPI, có giao cho IT không? | Không. 9/9 KPI đều gắn mã chức danh nghiệp vụ trong `vai-tro.csv` (`CHU_HT`, `CHU_DL`, `RR_AI`, `AN_NINH`, `DPO`, `PHAP_CHE`). | `capstone/van-hanh/kpi.csv`, `du-lieu/vai-tro.csv` |

Không có số liệu hoặc tài liệu thì nói rõ: "Repo chưa có, nhóm đặt hạn bổ sung trước ngày …".
