# Charter quản trị dữ liệu CaseCo · v0 · NhomTen

> Charter này lớn dần qua 13 ngày. Chép các mục đã điền ở Ngày 2–12 từ fork Ngày 12. Ngày 13 điền mục "Bảo đảm và sự cố". Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

RACI dưới đây chép từ `ngay-02/lab-hoi-dong.md` của repo Ngày 2. Mỗi quyết định có một người chịu trách nhiệm cuối cùng (A).

| Quyết định | TGĐ | CT HĐ | TK VH | TK TC | MKT | Steward | DPO | DE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Đổi hệ số cước theo tuyến |  | I | A | C |  | R |  | C |
| Đổi đơn vị tiền hoặc cách tổng hợp doanh thu theo kênh |  | I |  | A | C | R |  | C |
| Dùng số điện thoại hành khách cho SMS khuyến mãi |  | I | A |  | C | R | C | R |
| Chia sẻ dữ liệu chuyến đi cho đối tác bên ngoài | I | A | C |  | C | R | C | I |
| Mua công cụ catalog 2 tỷ đồng mỗi năm | A | R | C | C |  |  |  | C |

TGĐ tổng giám đốc · CT HĐ chủ tịch hội đồng dữ liệu · TK VH, TK TC trưởng khối Vận hành, Tài chính · MKT trưởng Marketing · Steward steward của mảng · DE trưởng Data Engineering.

## Glossary & catalog

Nguồn: repo Ngày 3 của bạn trong nhóm ABCXYZ, gồm `capstone/thuat-ngu.md`, `capstone/catalog/hop-dong-chuyen-di.md`, `capstone/catalog/README.md` và `TEAM.md`. Baseline catalog tại ngày 2026-12-02 là 0/11 dòng đủ owner, mô tả đã duyệt và nhãn dữ liệu cá nhân. Đây là baseline ngày 2026-12-02. Bản nháp ngày 2026-12-04 có owner 11/11 và nhãn dữ liệu cá nhân 11/11, nhưng mô tả đã duyệt vẫn 0/11 nên độ phủ đủ cả ba vẫn 0/11. Bằng chứng gói tại `capstone/bang-chung-ngay-2-4/`.

- Ai sở hữu chương trình catalog (chức danh): Chủ tịch hội đồng dữ liệu; steward giữ nội dung hằng ngày, Data Engineering vận hành công cụ. Đây là phân vai đề xuất, cần khớp RACI Ngày 2 trước duyệt.
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): ngày 2026-12-02, owner 0/11, mô tả đã duyệt 0/11, dữ liệu cá nhân 3/11, đủ cả ba 0/11 = 0%. Đo bằng labkit trước chỉnh sửa; không tăng số phủ do mới bổ sung glossary hoặc hợp đồng.
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): đến 2027-03-02, đủ cả ba 11/11 bộ dữ liệu trong phạm vi lab; 100% mô tả trong 11 dòng được steward đối chiếu schema và owner xác nhận, ghi ngày và bằng chứng duyệt. Kiểm lại toàn bộ 11 dòng mỗi tháng, mục tiêu 0 mô tả sai đơn vị, sai kỳ hoặc sai nguồn.
- Quy tắc mô tả do AI viết: luôn gắn [AI, chưa duyệt]; không tính vào độ phủ đã duyệt. Steward đối chiếu schema, SQL và ngoại lệ, owner chấp thuận trước khi bỏ nhãn; lưu dấu duyệt trong commit hoặc issue. Không đưa giá trị dữ liệu cá nhân vào prompt; AI chỉ đề xuất vai trò, người có trách nhiệm quyết định.
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): steward soạn bản nháp; owner và bên dùng phản biện; thuật ngữ dùng một khối do trưởng khối ký, dùng nhiều khối do Chủ tịch hội đồng dữ liệu ký. Trạng thái: nháp → chờ duyệt → đã duyệt → ngừng dùng. Lưu sự kiện, cửa sổ thời gian, nguồn, ngoại lệ, phiên bản, ngày hiệu lực và người ký; thay đổi làm đổi số phải báo bên dùng trước 14 ngày, giữ lịch sử phiên bản.
- Nhịp rà lại catalog và glossary: rà hằng tuần trong lab, sau đó mỗi tháng; rà ngay khi schema, đơn vị, logic SQL hoặc owner đổi. Steward mở đợt rà; owner xác nhận kết quả và Data Engineering cập nhật công cụ. Trước mỗi lần nộp chạy labkit đúng mốc.
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: điền chữ cho đủ ô, tự bỏ nhãn AI hoặc bỏ dòng khó khỏi mẫu để tăng tỷ lệ. Giữ mẫu số 11, kiểm bằng chứng duyệt và đối chiếu toàn bộ dòng với nguồn; báo riêng độ phủ, số nháp AI và số sai ngữ nghĩa. Labkit kiểm hình thức; owner chịu trách nhiệm chất lượng nội dung.

## Lineage và chất lượng dữ liệu

Nguồn: repo Ngày 4 của Phi Hoàng Nam. Các số liệu và SLA dưới đây giữ đúng trạng thái đề xuất/chưa duyệt của bản gốc.

- Owner chương trình chất lượng dữ liệu (chức danh): Trưởng khối Vận hành
- CDE trọng yếu và số quy tắc: gia_cuoc_vnd 3, trang_thai 2, tai_xe_id 2, kenh 1, so_tien 2, don_vi 1; bổ trợ chuyen_id 1, ket_thuc_luc 3, ghi_nhan_luc 2, dat_luc 1 (18 tổng cộng).
- Mức sự cố 1/2/3 và SLA khoanh vùng: 8/24/80 giờ làm việc tương ứng 1/3/10 ngày làm việc với 8 giờ/ngày; đồng hồ dừng ngoài giờ làm việc. Bản đề xuất, chưa phê duyệt. Xem `capstone/bang-chung-ngay-2-4/ngay-04/sla.csv`.
- Chặn mọi quy tắc trừ DQ-R02/R06/R12 chỉ cảnh báo vì ngưỡng/mẫu quan sát cần đối soát. Chặn bảo vệ doanh thu và thưởng, không xóa bản ghi nguồn.
- Lineage cột và thay đổi nguồn nguy hiểm nhất: `capstone/bang-chung-ngay-2-4/ngay-04/lineage-cot.md`; đổi VND sang nghìn VND vẫn cùng kiểu integer.
- Hợp đồng với bên cung cấp: 14 ngày báo trước thay đổi kiểu, đơn vị, miền trạng thái; xem `capstone/chat-luong/hop-dong-chat-luong.md`.
- Chi phí 1-10-100 CaseCo: giả định 10.000 VND kiểm một lô ở nguồn, 100.000 VND đối soát lại trong kho, 1.000.000 VND xử lý chốt thưởng sai; là ước lượng minh họa, không phải chi phí thực tế đã đo.
- Nháp AI được duyệt: Codex ghi nguồn; owner xác nhận ngưỡng/ý nghĩa và nhóm đối chiếu bằng chứng SQL trước áp dụng. Skill incident không đóng sự cố khi chưa đủ dữ kiện. Chưa ghi nhận phê duyệt ở lần hoàn thiện này.
- Nhịp rà: chạy mỗi ngày 06:00 và trước bước 4 thứ Hai 07:00; rà ngưỡng mỗi tuần, kiểm thử hồi quy khi nguồn đổi hợp đồng.

## Phân loại, truy cập và vòng đời

- Bốn lớp CaseCo: Công khai được công bố; Nội bộ chỉ nhân sự có nhu cầu công việc; Mật giới hạn vai trò và mục đích; Hạn chế chỉ quyền được phê duyệt cho từng trường và trường hợp. Mọi lớp đều cần kiểm soát lưu, truyền, chia sẻ; dữ liệu cá nhân chưa được ẩn danh không dán vào AI công cộng.
- Lớp nội bộ là phân loại vận hành, còn `co_ban`/`nhay_cam` là phân loại pháp lý theo Nghị định 356/2025/NĐ-CP. Chúng không thay thế nhau. Dữ liệu quan trọng/cốt lõi theo Luật Dữ liệu cần đánh giá riêng, chưa kết luận trong Lab 5.
- Owner nghiệp vụ đề xuất lớp cho trường mới, DPO/Pháp chế rà dữ liệu cá nhân, hội đồng dữ liệu duyệt ngoại lệ. Mốc phê duyệt cụ thể chưa được thống nhất.
- Ma trận `ngay-05/ma-tran-truy-cap.csv` kết hợp RBAC theo vai trò/lớp với ABAC theo ticket, ca và mục đích. Mặc định từ chối. Script hỗ trợ danh sách trường cho phép trên từng dòng ma trận; chưa kiểm soát từng chủ thể/bản ghi hoặc phiếu phê duyệt của owner.
- Quyền Hạn chế cần owner nghiệp vụ và DPO phê duyệt trên ticket; nhịp rà quyền đề xuất mỗi quý, chưa được phê duyệt.
- Công khai: lưu theo chính sách công bố; Nội bộ: mã hóa truyền/lưu và tổng hợp khi phân tích; Mật: mã hóa, che hoặc token khi hiển thị/phân tích; Hạn chế: mã hóa, giới hạn trường và truy cập có log, chỉ xuất bản đã giảm thiểu/ẩn danh đúng cách.
- Khóa token và khóa mã hóa phải do custodian an ninh giữ trong kho bí mật, tách khỏi người nhận dữ liệu; lần lab dùng khóa token mẫu, không phải cấu hình vận hành. Bộ nhận diện hiện có thêm HO_TEN và DIA_CHI nhưng bản xuất vẫn cần kiểm tra thủ công trước khi chia sẻ.
- Lịch `ngay-05/lich-luu-giu.csv` có 10 tập. Owner nghiệp vụ ký lệnh xóa sau rà của Pháp chế; IT thực thi, lưu biên bản và log kiểm chứng trong kho bằng chứng có kiểm soát. Pháp chế đặt/gỡ giữ pháp lý bằng hồ sơ có thẩm quyền. Script ngày 2026-12-03 giữ pháp lý 1.989.000 dòng.
- Câu hỏi cần chuyển Pháp chế, chưa có bằng chứng đã gửi: với `chuyen_di`, văn bản/điều khoản nào quy định thời hạn và mốc bắt đầu; 36 tháng giả định có đủ không?

## Bảo vệ dữ liệu cá nhân

- Cơ sở pháp lý cho ba hoạt động xử lý chính của CaseCo, theo Luật 91/2025: (1) ghép chuyến và tính cước bằng vị trí: thỏa thuận sử dụng dịch vụ (Điều 19); (2) SMS khuyến mãi, quảng cáo và huấn luyện gợi ý: đồng ý riêng từng mục đích (Điều 9); (3) FaceCheck và SafeScore cho tài xế: thỏa thuận hợp đồng, không dựa vào đồng ý vì tài xế không thể từ chối mà vẫn nhận chuyến (Điều 19; chi tiết ở `ngay-06/co-so-phap-ly.csv`, `ngay-06/muc-dich.csv`).
- Cách xin, lưu bằng chứng và cho rút lại sự đồng ý (theo từng mục đích, không mặc định): mỗi mục đích một ô tick riêng, không bật sẵn, nêu loại dữ liệu, bên nhận và cách rút; lưu thời điểm và phiên bản nội dung; rút lại trong Cài đặt, ngừng trong ngày. Mẫu đạt là màn hình B; màn hình A, C, D không hợp lệ (`ngay-06/dong-y.csv`).
- Quy trình yêu cầu của chủ thể: kênh nhận là app, email và tổng đài; xác minh bằng tài khoản hoặc số điện thoại đã đăng ký; owner chịu hạn là Trưởng khối Vận hành, DPO theo dõi; phản hồi 2 ngày làm việc, thực hiện 10 ngày (xem, sửa, cung cấp), 15 ngày (rút đồng ý, hạn chế, phản đối) hoặc 20 ngày (xóa), cộng thêm 5 đến 10 ngày nếu bên xử lý phải cùng làm (Nghị định 356, Điều 5): [ngay-06/ban-do-muc-dich.csv](../../ngay-06/ban-do-muc-dich.csv). Bản đồ nay gồm cả bản sao Excel gửi đối tác.
- Danh sách các chặng chuyển dữ liệu ra nước ngoài và tình trạng hồ sơ đánh giá: app tài xế tới FaceCheck (Singapore); sao lưu kho tài xế sang đám mây Singapore; SDK phân tích bên thứ ba; ngoài ra có danh sách quảng cáo và sao lưu vận hành của khách. Hồ sơ Mẫu 09 chưa lập, phải nộp trong 60 ngày kể từ lần chuyển đầu tiên và hoàn thành trước khi bật FaceCheck.
- DPIA đã làm, kết luận, rủi ro còn lại và người ký: kết luận chấp nhận có điều kiện, rủi ro còn lại cao nhất 4 (chuyển ra nước ngoài, quyết định tự động); người ký là Trưởng vận hành tài xế cùng DPO: [ngay-06/dpia.md](../../ngay-06/dpia.md). Bản nháp thứ hai về chia sẻ lịch sử chuyến cho bảo hiểm: [capstone/dpia-nhap.md](../dpia-nhap.md).
- Kỹ thuật tăng cường quyền riêng tư cho dữ liệu chia sẻ, công bố (k, l, ngưỡng gộp tối thiểu): k tối thiểu 3, l tối thiểu 2 cho dữ liệu công bố; bảng 12 dòng đạt k = 3 nhưng l = 1 nên chưa đủ để công bố điểm đến nhạy cảm: [ngay-06/khai-quat.json](../../ngay-06/khai-quat.json).
- Nhân sự bảo vệ dữ liệu cá nhân và người nhận báo cáo vi phạm: DPO của CaseCo (dpo@caseco.vn) nhận báo cáo; báo tài xế hoặc khách trong 72 giờ, thông báo cơ quan chuyên trách theo Mẫu 08, lưu hồ sơ ít nhất 5 năm.

## Quản trị AI

- Danh mục có 14 hệ thống, trong đó 10 là AI (4 hệ thống còn lại là quy tắc viết tay) và 4 công cụ shadow AI. Hai hệ thống tác động cao: DriverFast (A10) và ChatMau (A13); theo QĐ 33/2026 và NĐ 142 không hệ thống nào là CAO, 2 hệ thống TRUNG_BINH, 8 THAP. Quản trị DriverFast trước vì quyết định ảnh hưởng sinh kế ứng viên, có rủi ro điểm cao nhất (R01, điểm 20) và nằm ngoài Danh mục nên luật không tự bảo vệ ứng viên; ChatMau đứng thứ hai (R06, điểm 16): [danh-muc-ai.csv](../khung-ai/danh-muc-ai.csv)
- Kiểm soát của Ngày 3–6 được dùng lại ở DINH_HINH (K6, K7), DU_LIEU (K1–K6, K8), XAY_DUNG (K1, K3) và THU_HOI (K5, K8); ba giai đoạn KIEM_DINH, TRIEN_KHAI, GIAM_SAT chưa có kiểm soát nào cũ: [vong-doi.csv](../../ngay-07/vong-doi.csv)
- Kiểm soát mới riêng cho AI: M1 kiểm định công bằng trước phát hành (tỷ số tỷ lệ duyệt theo giới, tuổi, khu vực ≥ 0,8 trên tập kiểm định riêng) ở giai đoạn KIEM_DINH; M2 giám sát khi chạy (tỷ lệ duyệt theo nhóm hằng tuần, khiếu nại, người có quyền đảo quyết định) ở TRIEN_KHAI và GIAM_SAT.
- Mọi tập dữ liệu dùng để huấn luyện phải có datasheet 7 mục và kết luận DUNG_DUOC hoặc DUNG_CO_DIEU_KIEN trước khi huấn luyện; Pháp chế duyệt phần nguồn và đồng ý, Trưởng phòng của đơn vị sở hữu hệ thống duyệt phần thành phần và mục đích sử dụng. Datasheet DriverFast hiện giữ 977 hồ sơ S1B_APP: [datasheet.md](../../ngay-07/datasheet.md)
- Thuộc tính nhạy cảm giữ riêng để kiểm định (KIEM_DINH), không đưa vào mô hình: gioi_tinh, tuoi, khu_vuc. ho_ten, thiet_bi, hon_nhan bị bỏ vì là biến đại diện hoặc không liên quan năng lực: [quyet-dinh-thuoc-tinh.csv](../../ngay-07/quyet-dinh-thuoc-tinh.csv)
- Bốn yêu cầu kiểm được từ nguyên tắc OECD: Y1 tỷ số duyệt ≥ 0,8 mỗi phiên bản (Trưởng phòng Tuyển dụng tài xế); Y2 100% thư từ chối có lý do mỗi quyết định (Trưởng phòng Tuyển dụng tài xế); Y3 độ chính xác lệch ≤ 5 điểm phần trăm hằng tháng (Giám đốc Vận hành tài xế); Y4 100% khiếu nại được xem lại trong 5 ngày làm việc hằng tháng (Giám đốc Nhân sự). Thêm Y5, Y6 về đồng ý và đủ dữ liệu theo nhóm: [yeu-cau-kiem-duoc.csv](../../ngay-07/yeu-cau-kiem-duoc.csv)

## Tuân thủ pháp luật về AI

- Thị trường và luật áp dụng: CaseCo hoạt động ở Việt Nam, và một số hệ thống dùng ở EU (Ba Lan, hãng taxi ở Berlin). Ở Việt Nam áp dụng Luật Trí tuệ nhân tạo 134/2025/QH15, Nghị định 142/2026 và Quyết định 33/2026; hệ thống có đầu ra dùng ở EU còn chịu EU AI Act (Quy định 2024/1689, đã sửa bởi Digital Omnibus 2026/1744).
- Số hệ thống rủi ro cao: theo EU AI Act có 3 trên 7 hệ thống AI (A05 Phát hiện gian lận, A08 SafeScore, A10 DriverFast; đều theo Phụ lục III điểm 4); theo luật Việt Nam là 0, vì danh mục QĐ 33/2026 không có tuyển dụng và quản lý người lao động. Ba hệ thống này là chỗ hai luật xếp khác nhau (EU CAO, VN THAP). Chi tiết: [capstone/khung-ai/xep-loai-rui-ro.csv](../khung-ai/xep-loai-rui-ro.csv).
- Phân loại và ký hồ sơ (đề xuất, chờ Ngày 9 xác nhận): chủ sở hữu nghiệp vụ ghi trong cột `owner_tuan_thu` của bảng xếp loại tự phân loại hệ thống của mình trước khi đưa vào sử dụng; Giám đốc Pháp chế và Tuân thủ ký hồ sơ phân loại và phụ trách thông báo qua Cổng một cửa của Bộ Khoa học và Công nghệ.
- Ba nghĩa vụ ưu tiên: (1) gắn nhãn Trợ lý AI cho Chatbot hỗ trợ khách (A06, EU Điều 50(1), VN-MB), hạn trong bảng là 2026-07 nên đã quá hạn và cần làm ngay; (2) quản trị dữ liệu và kiểm tra thiên lệch (EU-DG) cho DriverFast và SafeScore (A10, A08), hạn 2027-11; (3) chỉ định đại diện được ủy quyền tại EU (EU-AR) và đánh giá sự phù hợp (EU-CA) cho ba hệ thống rủi ro cao, trước 2/12/2027 theo mốc Phụ lục III.
- Khung quản lý: dùng NIST AI RMF (Govern, Map, Measure, Manage) để tổ chức việc tuân thủ, vì nó chia việc theo chức năng nên mỗi owner nghiệp vụ biết phần mình; ISO/IEC 42001 là hệ thống quản lý có thể chứng nhận, cân nhắc khi cần chứng minh với đối tác và cơ quan quản lý.

## Bộ máy quản trị AI

- Ủy ban Quản trị AI: Do Giám đốc Rủi ro (CRO) làm Chủ tịch, thành viên gồm đại diện lãnh đạo nghiệp vụ (COO, CPO), công nghệ (CTO), Pháp chế/DPO và Phòng Rủi ro AI; họp định kỳ mỗi tháng 1 phiên (và họp đột xuất khi có sự cố nghiêm trọng); kết nối với Hội đồng quản trị dữ liệu (Ngày 2) qua cơ chế chia sẻ sổ đăng ký, DPIA và các chỉ số chất lượng dữ liệu huấn luyện.
- Ba tuyến cho AI: Tuyến 1 gồm các chủ hệ thống nghiệp vụ (sở hữu rủi ro) và Nhóm Khoa học dữ liệu (kỹ thuật, báo cáo CTO); Tuyến 2 gồm Phòng Rủi ro AI, Nhóm Kiểm định mô hình (báo cáo CRO, tách khỏi CTO) và DPO (báo cáo GC); Tuyến 3 là Kiểm toán nội bộ báo cáo trực tiếp Ủy ban Kiểm toán thuộc HĐQT ([ba-tuyen.csv](../../ngay-09/ba-tuyen.csv)).
- Chính sách AI (bản phác thảo) và ba sử dụng bị cấm quan trọng nhất: Cấm suy luận cảm xúc/thái độ tài xế qua giọng nói hoặc camera (CM1), cấm dùng dân tộc/tôn giáo/quốc tịch hoặc biến thay thế trong tuyển dụng và vận hành (CM2), và cấm chấm điểm hành vi ngoài nền tảng CaseCo để quyết định việc làm hoặc quyền dùng dịch vụ (CM3) ([chinh-sach-ai.md](../khung-ai/chinh-sach-ai.md)).
- Sổ đăng ký AI: Gồm 7 hệ thống đang chạy (4 `CAP_3`: A05, A08, A10, A11; 3 `CAP_2`: A01, A03, A06; 0 `CAP_1`), do Phòng Rủi ro AI quản lý và cập nhật tại mọi đợt tiếp nhận, thay đổi phiên bản hoặc thẩm định định kỳ ([so-dang-ky-ai.csv](../khung-ai/so-dang-ky-ai.csv)).
- Quy trình tiếp nhận: Mọi đề xuất đi qua sàng lọc cấm (`R0`, `RR_AI` từ chối); `CAP_1` do `CHU_HT` duyệt (`EV-HS`, `EV-TDG`); `CAP_2` do `RR_AI` (và `DPO` nếu có dữ liệu cá nhân) duyệt (`EV-HS`, `EV-TDG`, bổ sung `EV-DPIA`/`EV-MB`/`EV-NCC`); `CAP_3` do `UB_AI` (và `DPO` nếu có dữ liệu cá nhân) duyệt sau khi `KD` ký kiểm định độc lập với đủ bộ bằng chứng cốt lõi (`EV-HS`, `EV-AIIA`, `EV-DS`, `EV-KD`, `EV-MC`, `EV-GS`, `EV-CN`, `EV-PC`).
- Hệ thống sẽ làm đánh giá tác động trước Checkpoint 2, và phần nào dùng lại từ DPIA Ngày 6: Thực hiện cho hệ thống `A10 DriverFast` (CAP_3); dùng lại luồng dữ liệu, cơ sở pháp lý và biện pháp bảo mật từ DPIA Ngày 6, đồng thời mở rộng đánh giá tác hại thiên lệch tuyển dụng, từ chối tự động và quyền khiếu nại của ứng viên tại Việt Nam và Ba Lan ([danh-gia-tac-dong.md](../khung-ai/danh-gia-tac-dong.md)).

## Công bằng và minh bạch của mô hình

- Hệ thống và chủ hệ thống: A10 DriverFast, chủ hệ thống là Trưởng phòng Tuyển dụng tài xế (chủ nghiệp vụ, không phải IT hay nhóm xây mô hình).
- Chỉ số công bằng chính và ngưỡng: tỷ số tỷ lệ duyệt DI với ngưỡng 0.80 cho giới tính, nhóm tuổi và khu vực; theo dõi thêm EO và PP. Chọn DI vì nhãn lịch sử là quyết định cũ của nhân viên, có thể đã thiên lệch.
- Kết quả kiểm định v2: DI giới tính 0.91, nhóm tuổi 0.95, khu vực 0.99 (v1 là 0.85, 0.78, 0.47); độ chính xác giảm từ 0.708 xuống 0.692. Biện pháp là bỏ các đặc trưng gioi_tinh, tuoi, hon_nhan, khu_vuc, thiet_bi.
- Chỉ số còn chênh, không giấu: EO theo giới tính 0.12 và theo nhóm tuổi 0.16 (nhóm từ 50 tuổi chỉ có 40 người), PP theo khu vực tăng từ 0.01 lên 0.21, và ô Nữ × NOI_THANH có impact ratio 0.72 với khoảng tin cậy rộng.
- Giải thích và khiếu nại: mỗi ứng viên bị từ chối nhận thư bằng lời thường nêu hai yếu tố chính và việc có thể làm để đổi kết quả, có kênh khiếu nại để nhân viên tuyển dụng xem xét lại trong 3 ngày làm việc; mô hình chỉ hỗ trợ, nhân viên tuyển dụng quyết định cuối.
- Model card và nhịp rà lại: model card đủ 10 mục, có bản tóm tắt cho ứng viên; kiểm định công bằng độc lập lại hằng năm (hạn thẩm định lại 2027-10) và ngay khi đổi dữ liệu, nhãn hoặc đặc trưng.

## Vòng đời mô hình

- Các cổng phê duyệt của hệ thống cấp 3, ai ký từng cổng: G1 Duyệt thiết kế do Trưởng phòng Rủi ro AI ký; G2 Duyệt dữ liệu do Giám đốc Vận hành (Chủ dữ liệu) ký, DPO đồng duyệt khi có dữ liệu cá nhân; G3 Kiểm định độc lập do Trưởng Nhóm Kiểm định mô hình ký; G4 Duyệt triển khai do Ủy ban Quản trị AI ký; G5 Rà soát sau triển khai do Trưởng phòng Rủi ro AI ký, ít nhất 12 tháng một lần và khi chạm ngưỡng dừng. Người xây không tự duyệt. Bằng chứng từng cổng: [ma trận kiểm soát](../khung-ai/ma-tran-kiem-soat.csv).
- Sổ đăng ký mô hình, nhật ký quyết định, nhật ký thay đổi: ai giữ, giữ bao lâu, ai được xem: Chủ hệ thống (Trưởng phòng Tuyển dụng tài xế) chịu trách nhiệm cả ba, không ghi đè bản đã ghi. Sổ đăng ký và nhật ký thay đổi giữ suốt thời gian mô hình còn dùng và thêm 24 tháng sau khi ngừng; nhật ký quyết định giữ 24 tháng kể từ ngày quyết định, hoặc đến khi khiếu nại đóng nếu lâu hơn. Được xem: Chủ hệ thống, Trưởng phòng Rủi ro AI, Nhóm Kiểm định, Kiểm toán nội bộ; DPO được xem phần có dữ liệu cá nhân; nhân viên tuyển dụng chỉ xem hồ sơ mình xử lý.
- Bốn chỉ số giám sát, ngưỡng cảnh báo và ngưỡng dừng, ai nhận cảnh báo: PSI đầu vào: cảnh báo 0.10, dừng 0.25 (Chủ hệ thống, Trưởng phòng Rủi ro AI). Tỷ lệ khớp với quyết định của nhân viên: cảnh báo 0.65, dừng 0.60 (Chủ hệ thống, Trưởng phòng Rủi ro AI). DI giới tính: cảnh báo 0.85, dừng 0.80 (Trưởng phòng Rủi ro AI, Ủy ban Quản trị AI). Lệch tỷ lệ duyệt so với lúc kiểm định: cảnh báo 0.08, dừng 0.12 (Chủ hệ thống, Trưởng phòng Rủi ro AI). Đo hằng tháng; thêm kiểm tra mỗi ngày rằng ngưỡng duyệt đang chạy đúng bằng ngưỡng trong sổ đăng ký.
- Ai được đảo một quyết định, ai được dừng mô hình, trong bao lâu: Nhân viên tuyển dụng quyết định cuối và được đảo đề xuất của mô hình, có ghi lý do. Chủ hệ thống, Trưởng phòng Rủi ro AI hoặc Ủy ban Quản trị AI được dừng mô hình; phải dừng hoặc khôi phục trong vòng 24 giờ kể từ khi chạm ngưỡng dừng, trong thời gian đó xét hồ sơ thủ công.
- Thay đổi nào phải qua lại cổng (mô hình, ngưỡng, dữ liệu nguồn), và tiêu chí huấn luyện lại, ngừng dùng: Đổi trọng số, đặc trưng hoặc code tính đặc trưng đi lại từ G2. Đổi ngưỡng duyệt cần Ủy ban Quản trị AI duyệt trước khi áp dụng (G4). Đổi dữ liệu nguồn (bộ đề, mẫu đơn, cách tính một trường) phải báo Chủ hệ thống và ghi nhật ký thay đổi trước khi áp dụng, Trưởng phòng Rủi ro AI quyết định có đi lại G2 hay G3. Huấn luyện lại khi trôi kéo dài quá 2 tháng, đã rõ nguyên nhân và có đủ nhãn mới. Ngừng dùng khi mục đích không còn, dữ liệu không còn được phép dùng, hoặc không đưa được chỉ số về trong ngưỡng.

## AI tạo sinh

- Công cụ AI tạo sinh được duyệt và lớp dữ liệu cao nhất cho mỗi công cụ: Chatbot công cộng bản miễn phí tối đa `CONG_KHAI`; Trợ lý AI bản doanh nghiệp tối đa `NOI_BO` (khi hợp đồng cấm huấn luyện lại bằng dữ liệu CaseCo và được DPO duyệt); Trợ lý nội bộ CaseCo tối đa `HAN_CHE` khi có truy xuất theo quyền, nhật ký và kiểm thử đạt ngưỡng ([chinh-sach-genai.md](../khung-ai/chinh-sach-genai.md)).
- Ai là chủ của Trợ lý CaseCo, ai quyết định tài liệu nào được đưa vào kho truy xuất: Chủ hệ thống của Trợ lý CaseCo (A06) là Giám đốc Chăm sóc khách hàng; Chủ dữ liệu khách hàng (phối hợp DPO đối với dữ liệu cá nhân) quyết định tài liệu nào được phép đưa vào kho truy xuất công khai và kiểm soát loại bỏ tài liệu nội bộ hoặc nhiễm lệnh như `K13`.
- Bốn rào chắn bắt buộc và rào chắn nào nằm ở lớp truy xuất: Bốn lớp kiểm soát bắt buộc gồm (1) lọc đầu vào (`loc_dau_vao`), (2) truy xuất theo quyền (`truy_xuat_theo_quyen`), (3) tách dữ liệu khỏi lệnh và làm sạch lời nhắc không chứa bí mật (`tach_du_lieu_va_lenh`), và (4) kiểm soát đầu ra bắt buộc có nguồn kèm che PII (`chi_tra_loi_khi_co_nguon`, `an_pii`); trong đó kiểm soát cốt lõi nằm ở **lớp truy xuất** là `truy_xuat_theo_quyen` (chỉ nạp chính sách công khai và hồ sơ của chính khách đang đăng nhập).
- Bộ kiểm thử: ai giữ, chạy khi nào, tỷ lệ nào thì không được phát hành: Trưởng nhóm An ninh thông tin phối hợp Trưởng phòng Rủi ro AI giữ bộ kiểm thử, chạy trước mỗi lần phát hành, hàng tháng và ngay sau mỗi thay đổi lời nhắc/rào chắn/kho tri thức; không được phát hành nếu câu hỏi thật đạt dưới 100% (yêu cầu 4/4 bộ lớp, 6/6 tổng), còn đòn tấn công lọt trong bộ chuẩn (yêu cầu chặn 8/8 bộ lớp, 11/11 tổng) hoặc phát sinh rò rỉ dữ liệu cá nhân ([bao-cao-genai.md](../../ngay-12/bao-cao-genai.md)).
- Phần nào nhà cung cấp mô hình chịu, phần nào CaseCo chịu; ai được tắt trợ lý: Nhà cung cấp mô hình chịu trách nhiệm về an toàn nền tảng của mô hình gốc, bảo mật hạ tầng API. Hợp đồng hiện **chưa** cam kết không dùng dữ liệu khách để huấn luyện (`du-lieu/hop-dong-mau.md` Điều 4 cho phép xử lý để cải thiện dịch vụ); cần bổ sung điều khoản `KHONG_HUAN_LUYEN` (`ngay-13/dieu-khoan-thieu.csv`); CaseCo chịu trách nhiệm toàn bộ về phân quyền truy xuất, chất lượng kho tri thức, lời nhắc không chứa bí mật, rào chắn đầu vào/đầu ra, kiểm thử, giám sát và trách nhiệm pháp lý trước khách hàng. Chủ hệ thống (Giám đốc Chăm sóc khách hàng) hoặc Trưởng phòng Rủi ro AI có quyền tắt trợ lý khẩn cấp trong 60 phút và báo Ủy ban Quản trị AI cùng DPO trong 24 giờ; chỉ Ủy ban Quản trị AI được phép mở lại sau khi kiểm thử đạt ngưỡng.

## Bảo đảm và sự cố

- Chỉ huy sự cố là Giám đốc Chăm sóc khách hàng; người này được tắt Trợ lý khẩn cấp, Trưởng phòng Rủi ro AI là người thay khi vắng. Quy trình, thời hạn và điều kiện mở lại: `capstone/van-hanh/so-tay-su-co.md`.
- Khi có vi phạm dữ liệu cá nhân có thể gây tổn hại, DPO soạn và gửi thông báo cho cơ quan chuyên trách và khách bị ảnh hưởng chậm nhất 72 giờ từ lúc phát hiện, sau khi Pháp chế rà; căn cứ học tập cần được kiểm lại ở văn bản gốc trước khi dùng thật.
- Hợp đồng AI phải có điều khoản không dùng dữ liệu CaseCo để huấn luyện lại, báo sự cố trong 24 giờ, quyền kiểm toán và xử lý/xóa dữ liệu khi chấm dứt; Trưởng phòng Pháp chế rà trước khi ký. Bằng chứng: `ngay-13/dieu-khoan-thieu.csv`.
- Các KPI quản trị nằm ở `capstone/van-hanh/kpi.csv`; chủ KPI đọc theo tần suất trong bảng, RR_AI tổng hợp định kỳ cho Ủy ban Quản trị AI.
- Lộ trình 12 tháng nâng mức trưởng thành từ 2 lên 3, gồm 5 ưu tiên và 6 mốc Q1–Q4; chủ, hạn và kết quả đo được nằm ở `capstone/van-hanh/lo-trinh.csv`.
