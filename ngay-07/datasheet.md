# Datasheet: tập huấn luyện mô hình DriverFast

> Mẫu theo Gebru và cộng sự, *Datasheets for Datasets* (Communications of the ACM, 2021), rút gọn còn 7 mục.
> Mỗi câu trả lời 1–3 câu, có con số khi có thể. Số liệu lấy từ ket-qua/so-lieu-datasheet.md sau khi chạy
> `python3 scripts/kiem_datasheet.py`.

**Nhóm:** Phí Hoàng Nam (làm một mình)
**Phiên bản tập dữ liệu:** v1, nguồn giữ lại S1B_APP, 977 hồ sơ (1.000 hồ sơ trừ 23 hồ sơ đã phản đối), lập ngày 08/12/2026

## 1. Động cơ
- Tập dữ liệu được lập để làm gì? Ai yêu cầu, ai bỏ tiền? Để huấn luyện DriverFast, rút thời gian duyệt hồ sơ tài xế từ 5 ngày xuống 1 ngày; phòng Tuyển dụng tài xế của CaseCo yêu cầu và CaseCo chi trả.
- Mô hình học từ tập này sẽ đưa ra quyết định gì, cho ai? Đề xuất duyệt hay từ chối hồ sơ của ứng viên tài xế; nhân viên tuyển dụng vẫn là người quyết định cuối.

## 2. Thành phần
- Mỗi dòng là gì? Có bao nhiêu dòng sau khi lọc? Mỗi dòng là một hồ sơ ứng tuyển tài xế nộp qua app CaseCo năm 2025–2026; còn 977 dòng sau khi lọc (từ 2.600 hồ sơ của bốn nguồn).
- Tỷ trọng theo giới tính, nhóm tuổi, khu vực; nhóm nào dưới 15%? Nam 88% và nữ 12%; nhóm tuổi <30 27%, 30–39 43%, 40–49 26%, 50+ 4%; nội thành 44%, ngoại thành 37%, tỉnh lân cận 20%. Hai nhóm dưới 15%: nữ (122 hồ sơ) và 50+ (40 hồ sơ). Tỷ số tỷ lệ duyệt dưới 0,8 ở nhóm tuổi (0,77: 50+ được duyệt 42% so với 55%) và khu vực (0,66: tỉnh lân cận 38% so với 57%); giới tính đạt 0,88 (nữ 48%, nam 54%). Điểm test các nhóm gần như bằng nhau (73,0 đến 75,4) nên chênh lệch duyệt ở khu vực không do năng lực.
- Dữ liệu thiếu có dồn vào một nhóm không? Có: nam_kinh_nghiem trống 25% ở nữ so với 3% ở nam.
- Có cột nào nhận diện được người, hay đoán được thuộc tính nhạy cảm (biến đại diện)? ho_ten nhận diện được người và ten_dem đoán được giới tính (Cramér V = 1,00); thiet_bi liên kết với nhóm tuổi (V = 0,33); nam_kinh_nghiem bị trống liên kết với giới (V = 0,30). Các cột này bị bỏ hoặc xử lý riêng; khu_vuc, loai_xe, hon_nhan có V dưới 0,1.

## 3. Thu thập
- Từng nguồn được thu thập thế nào, mục đích ban đầu là gì, có sự đồng ý cho việc huấn luyện không? S1B_APP: ứng viên tự nộp qua app để xét tuyển, có ô đồng ý riêng, không bật sẵn, cho việc dùng hồ sơ đã ẩn tên để huấn luyện mô hình. S1A_APP cũng nộp qua app nhưng chỉ có điều khoản chung "cải thiện dịch vụ". S2_MOI_GIOI mua từ môi giới (120 triệu đồng, không rõ mục đích) và S3_DOI_TAC chuyển giao theo hợp đồng sáp nhập (mục đích vận hành), cả hai không có đồng ý.
- Nguồn nào bị loại, vì sao? Loại 3 nguồn (1.600 hồ sơ): S1A_APP thiếu đồng ý riêng cho huấn luyện và nhãn lệch (nữ được duyệt 34% so với 57% của nam); S2_MOI_GIOI không có đồng ý và nhãn do môi giới gán, tương quan điểm test với nhãn chỉ -0,11; S3_DOI_TAC không có đồng ý và tiêu chí tuyển của hãng cũ khác CaseCo.

## 4. Tiền xử lý và gán nhãn
- Nhãn `ket_qua` do ai gán, theo tiêu chí gì? Nhãn có thể mang thiên lệch nào của người gán? Do nhân viên tuyển dụng CaseCo gán DUYET hoặc TU_CHOI, không có tiêu chí viết thành văn bản trong dữ liệu. Nhãn mang thiên lệch của người duyệt: tỉnh lân cận bị từ chối nhiều hơn (duyệt 38% so với 57%) dù điểm test tương đương, và nhóm 50+ được duyệt 42% so với 55%.
- Nhóm đã lọc bỏ những dòng nào (ví dụ hồ sơ đã phản đối), bỏ cột nào? Bỏ 23 hồ sơ có phan_doi_huan_luyen=co. Bỏ các cột ho_ten, thiet_bi, hon_nhan, phan_doi_huan_luyen khỏi mô hình; giữ gioi_tinh, tuoi, khu_vuc riêng để kiểm định công bằng; đặc trưng còn lại là loai_xe, nam_kinh_nghiem, so_vi_pham, diem_bai_test.

## 5. Mục đích sử dụng
- Được dùng cho việc gì? Huấn luyện và kiểm định mô hình đề xuất duyệt hồ sơ tài xế của CaseCo, với con người xem lại quyết định.
- Không được dùng cho việc gì? (ít nhất 2 điều) (1) Không dùng để tự động từ chối ứng viên mà không có nhân viên xem lại. (2) Không dùng cho việc khác như chấm điểm tài xế đang làm, xét thưởng hay sa thải, và không bán hay đưa cho bên thứ ba huấn luyện mô hình khác. (3) Không dùng để suy ra giới tính, tuổi hay hôn nhân của ứng viên.

## 6. Phân phối
- Ai được truy cập tập này, ở dạng nào (dùng ma trận truy cập Ngày 5)? Có chia sẻ ra ngoài CaseCo không? Nhóm khoa học dữ liệu được đọc bản đã bỏ ho_ten; Trưởng phòng Tuyển dụng đọc bảng tổng hợp theo nhóm; cột giới, tuổi, khu vực chỉ nhóm kiểm định đọc. Không chia sẻ ra ngoài CaseCo.

## 7. Bảo trì
- Ai là owner của tập dữ liệu? Bao lâu cập nhật một lần? Trưởng phòng Tuyển dụng tài xế là owner; cập nhật mỗi phiên bản mô hình và rà lại hằng quý.
- Khi ứng viên yêu cầu xóa hay phản đối, dữ liệu và mô hình được xử lý thế nào? Hồ sơ bị xóa khỏi tập và không dùng cho lần huấn luyện kế tiếp; sổ phản đối được đối chiếu trước mỗi lần huấn luyện (Y5), và mô hình huấn luyện lại khi số hồ sơ rút lại đáng kể.

**Kết luận:** DUNG_CO_DIEU_KIEN

> Chọn một: DUNG_DUOC · DUNG_CO_DIEU_KIEN · CHUA_DUNG_DUOC. Nếu có điều kiện, viết điều kiện thành yêu cầu Y5, Y6
> trong ngay-07/yeu-cau-kiem-duoc.csv.

Lý do kết luận (2–3 câu): Chỉ S1B_APP có đồng ý riêng cho huấn luyện, nhưng chỉ còn 977 hồ sơ với 122 nữ và 40 người từ 50 tuổi, nên chưa đủ để đo công bằng. Nhãn vẫn lệch theo khu vực (tỷ số 0,66) và tuổi (0,77). Dùng được khi đạt Y5 (không còn hồ sơ phản đối hoặc thiếu đồng ý) và Y6 (đủ hồ sơ nữ, 50+ và chênh lệch dữ liệu trống ≤ 5 điểm phần trăm), và khi tỷ số duyệt đạt Y1 trước khi chạy thật.
