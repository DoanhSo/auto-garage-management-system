# Kế Hoạch Thiết Kế Bộ Slide Thuyết Trình Bài Tập Lớn AutoGarage

> **Mã plan**: `slide-thuyet-trinh-btl`
> **Chế độ**: `PLAN:`. Không sửa code ứng dụng, không sửa báo cáo.
> **Kế thừa từ**:
> - báo cáo cuối `C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.docx` (44 trang, bố cục 3 phần);
> - bộ hình đã đóng gói trong `BaoCao_ChuyenDe_AutoGarage.zip` (`plans/2026-12-dong-goi-bao-cao-zip.md`).

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Hiện trạng

- Báo cáo đã hoàn chỉnh theo 3 phần: Mục tiêu; Mô hình kiến trúc, tính năng, công nghệ; Kết quả đạt được.
- Báo cáo có 23 hình (7 Use Case, 8 ERD Chen, 4 sơ đồ hoạt động, 3 sơ đồ kiến trúc, 1 sơ đồ trạng thái), 31 bảng và logo trường.
- Mọi hình đã có sẵn, đặt tên theo số hình trong thư mục `Hinh/` của file zip.
- Chưa có bộ slide nào.

### 1.2. Mục tiêu

Thiết kế **một bộ slide chi tiết, có cấu trúc** để nhóm thuyết trình bài tập lớn môn Chuyên đề công nghệ thông tin trước giảng viên Hoàng Quốc Dũng:
- **Đi đúng mạch 3 phần của báo cáo**, mỗi slide một ý chính.
- Ít chữ, nhiều hình: dùng lại hình của báo cáo, chữ trên slide là ý chính; lời giải thích nằm trong ghi chú người nói.
- Thời lượng nói **khoảng 15 phút**, cộng 3–5 phút demo và phần hỏi đáp.
- Có slide dự phòng cho các câu hỏi thường gặp (ERD chi tiết, xử lý đồng thời, bảo mật).

### 1.3. Ngoài phạm vi

- Không dựng video dựng phim cầu kỳ. Bản dự phòng cho demo chỉ cần ảnh chụp màn hình theo kịch bản, hoặc một đoạn quay màn hình thô 2–3 phút (mục 8, đề xuất 3).
- Ảnh chụp giao diện chỉ làm khi người dùng đăng nhập ứng dụng để chụp (xem câu hỏi mở). Nếu không có ảnh, slide demo dùng sơ đồ các bước.
- Không thay đổi số liệu so với báo cáo.
- Không nhắc Docker, tên tệp, tên lớp trong code (cùng văn phong với báo cáo).

## 2. Tiêu Chí Chấp Nhận

- **AC-1 (cấu trúc)**:
  - Bộ slide gồm **20 slide chính** (18–20) và **6 slide dự phòng** đặt sau slide hỏi đáp.
  - Có bìa, 3 phần đúng tên như báo cáo, demo đặt **ngay sau Phần 2**, kết luận, cảm ơn và hỏi đáp.
  - Không có slide chuyển phần riêng. Mỗi slide có **thanh tiến trình "Phần 1 · Phần 2 · Demo · Phần 3"** ở đầu trang, phần đang trình bày được tô đậm.
- **AC-2 (nội dung khớp báo cáo)**: Mọi số liệu khớp báo cáo:
  - 11 mục tiêu (8 đạt, 3 đạt một phần);
  - 5 vai trò, 38 use case, 17 phân hệ, 196 dịch vụ REST, 35 bảng dữ liệu;
  - 644 + 206 ca kiểm thử đạt;
  - VAT 8%, VietQR MB Bank.
- **AC-3 (hình)**:
  - Có sơ đồ Use Case tổng quát, ERD Chen tổng quan, sơ đồ kiến trúc và sơ đồ trạng thái phiếu.
  - **Mỗi slide chính tối đa một hình lớn.** Hình phụ chuyển sang slide dự phòng.
  - ERD tổng quan có thêm một khung **phóng to cụm trung tâm** (phiếu sửa chữa – báo giá – hóa đơn) để đọc được trên máy chiếu.
  - Hình lấy từ thư mục `Hinh/` và ghi đúng số hình của báo cáo ở góc slide, ví dụ "Hình 2.12".
- **AC-4 (chữ trên slide)**:
  - Mỗi slide tối đa 6 gạch đầu dòng, mỗi dòng không quá 12 từ.
  - Cỡ chữ nội dung tối thiểu 20 pt, tiêu đề 32–40 pt.
  - _Kiểm chứng_: script đọc tệp slide, đếm số dòng, số từ mỗi dòng và cỡ chữ.
- **AC-5 (ghi chú và thời lượng)**:
  - Mỗi slide chính có ghi chú 2–5 câu, đúng ý báo cáo, kèm thời lượng.
  - Tổng thời lượng slide chính (không tính demo) **13–14 phút**: Phần 1 ≈ 2,8; Phần 2 ≈ 6,0; Phần 3 ≈ 3,2; mở đầu và kết thúc ≈ 1,1 phút. Demo 3–5 phút.
- **AC-6 (thiết kế)**:
  - Khổ 16:9, màu chính xanh Đại học Thủy lợi trên nền sáng.
  - **Đỏ chỉ dùng cho hạn chế và cảnh báo.** Nhãn "Mới" (chụp ảnh, VAT 8%, VietQR) dùng xanh lá.
  - Phông có sẵn trên Windows, hỗ trợ đầy đủ tiếng Việt (Segoe UI hoặc Arial), để trình chiếu đúng trên máy phòng học.
  - Đánh số slide; slide bìa có logo trường.
- **AC-7 (đầu ra)**: Có bản trình chiếu theo định dạng người dùng chọn (mục 6) và bản PDF để nộp kèm hoặc trình chiếu dự phòng.
  - _Kiểm chứng_: mở bộ slide, xem từng trang; đếm slide; tìm từ cấm (Docker, tên tệp `.md`).
- **AC-8 (demo có dự phòng)**:
  - Kịch bản demo 5 bước có sẵn dữ liệu và tài khoản cho từng vai trò.
  - Có bản dự phòng (ảnh chụp theo từng bước hoặc đoạn quay màn hình) dùng được khi demo trực tiếp lỗi.
- **AC-9 (hỏi đáp)**: Có slide dự phòng "Câu hỏi thường gặp" với ít nhất 5 câu hỏi kèm câu trả lời ngắn, nhất quán với báo cáo. Câu trả lời về VietQR phải nói rõ hệ thống chưa tự đối soát.

## 3. Danh Sách File

| File | Thay đổi |
|---|---|
| `C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.docx` | Chỉ đọc (nguồn nội dung và số liệu) |
| `C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.zip` → `Hinh/` | Chỉ đọc (nguồn hình) |
| `C:\Users\mrdoanh\Downloads\Slide_BTL_AutoGarage.pptx` (hoặc bản slide trực tuyến, xem mục 6) | **Tạo mới** |
| `C:\Users\mrdoanh\Downloads\Slide_BTL_AutoGarage.pdf` | **Tạo mới** (xuất từ bộ slide) |

## 4. Dàn Ý Chi Tiết Bộ Slide (20 slide chính, khoảng 13–14 phút nói + 3–5 phút demo)

> Áp dụng đề xuất ở mục 8 theo yêu cầu người dùng ngày 02/12/2026. Thanh tiến trình trên mỗi slide: **Phần 1 · Phần 2 · Demo · Phần 3**.

| # | Phần | Slide | Nội dung trên slide | Hình / bảng dùng | Thời lượng |
|---|---|---|---|---|---|
| 1 | Mở đầu | **Bìa** | Trường, khoa, môn học; tên đề tài; GVHD Hoàng Quốc Dũng; Nhóm 13 – 65CNTT; 4 thành viên (Nguyễn Quốc Doanh nhóm trưởng) | Logo trường | 0:20 |
| 2 | 1 | **Vấn đề của gara** | 5 vấn đề: trùng lịch; báo giá không minh bạch; lệch kho; khó đối soát công nợ; thiếu căn cứ bảo hành | Rút từ Bảng 1.1, mỗi vấn đề một biểu tượng | 0:45 |
| 3 | 1 | **Giải pháp AutoGarage** | Hai cột vấn đề ↔ tính năng: trùng lịch ↔ khóa khoang khi đặt; báo giá ↔ khách duyệt từng dòng; kho ↔ chứng từ, tồn không âm; công nợ ↔ thu nhiều lần, mã VietQR; bảo hành ↔ sổ bảo hành tự tạo | Sơ đồ nối hai cột | 0:45 |
| 4 | 1 | **Mục tiêu** | Một câu mục tiêu tổng quan; dải vòng đời xe (đặt lịch → … → bảo hành); 11 mục tiêu cụ thể gom 4 nhóm: vận hành xưởng (MT2–MT5), kho – tài chính (MT6–MT7), người dùng – bảo mật (MT1, MT8), quản trị – chất lượng (MT9–MT11) | Rút gọn Bảng 1.2; danh sách đủ 11 ở slide dự phòng P5 | 0:50 |
| 5 | 1 | **Phạm vi và người dùng** | Một chi nhánh, một kho; ngoài phạm vi (nhiều chi nhánh, hóa đơn điện tử, tự đối soát ngân hàng); 5 vai trò kèm biểu tượng | Bảng 1.3 rút gọn | 0:30 |
| 6 | 2 | **Quy trình nghiệp vụ** | 3 ý: tiếp nhận → báo giá → thi công → QC → hóa đơn → bàn giao; chỉ dòng được duyệt mới được làm; QC không đạt thì làm lại | Hình 2.1 | 0:40 |
| 7 | 2 | **Use Case tổng quát** | 5 tác nhân, 7 gói chức năng, 38 use case; lễ tân là tác nhân trung tâm | Hình 2.2 | 0:50 |
| 8 | 2 | **Đặc tả tiêu biểu: thu tiền có VietQR** | Luồng 5 bước dạng sơ đồ bước; một dòng hạn chế: lễ tân vẫn xác nhận tiền về, chưa tự đối soát | Rút từ Bảng 2.8 | 0:45 |
| 9 | 2 | **Kiến trúc và bảo mật** | Ba lớp + máy chủ định danh; 3 ý: mật khẩu chỉ ở máy chủ định danh, thu hồi phiên tức thì, phân quyền theo vai trò và theo dữ liệu | Hình 2.9 | 0:50 |
| 10 | 2 | **ERD tổng quan (Chen)** | Toàn sơ đồ, rồi khung phóng to cụm phiếu sửa chữa – báo giá – hóa đơn; 35 bảng, 17 thực thể chính | Hình 2.12 + khung phóng to | 1:00 |
| 11 | 2 | **Vòng đời phiếu sửa chữa** | 12 trạng thái; chốt dữ liệu theo giai đoạn; 3 điểm chặn: chưa xuất đủ phụ tùng, còn đồng hồ chạy, chưa thu đủ mức tối thiểu | Hình 2.23 | 0:45 |
| 12 | 2 | **Tính năng chính** | Lưới 6 nhóm: tài khoản, lịch hẹn – tiếp nhận, sửa chữa, kho, tài chính, quản trị; nhãn xanh lá "Mới" cho chụp ảnh, VAT 8%, VietQR | Rút từ Bảng 2.12 | 0:40 |
| 13 | 2 | **Công nghệ sử dụng** | 4 lớp: giao diện (React, TypeScript), máy chủ (Spring Boot, Java 21), dữ liệu – định danh (MySQL, Keycloak, PostgreSQL), kiểm thử (JUnit, Vitest) | Rút từ Bảng 2.14 | 0:30 |
| 14 | Demo | **Demo** | 5 bước: tiếp nhận xe có chụp ảnh → lập báo giá có VAT 8% → khách duyệt → lập hóa đơn → thu tiền bằng mã VietQR. Bản dự phòng: ảnh chụp từng bước hoặc đoạn quay màn hình | Ảnh chụp (nếu có), nếu không thì sơ đồ các bước | 3–5 phút |
| 15 | 3 | **Đối chiếu mục tiêu** | 8/11 đạt, 3/11 đạt một phần; lưới 11 ô màu (xanh: đạt, vàng: một phần) | Rút từ Bảng 3.1 | 0:45 |
| 16 | 3 | **Đã làm được** | Quy mô: 17 phân hệ, 196 dịch vụ, 35 bảng, khoảng 30 màn hình. 4 giải pháp dạng trước → sau: thu tiền đồng thời trùng mã → khóa đầu giao dịch; thuế nhập tay 0% → VAT 8% tự tính; thu tiền thủ công → mã VietQR; chỉ chọn tệp → chụp ảnh trực tiếp | Bảng 3.2, mục 3.2.3 | 1:00 |
| 17 | 3 | **Kiểm thử** | Thẻ chỉ số: 644/644 ca máy chủ, 206/206 ca giao diện, 38 kịch bản nghiệm thu | Thẻ số lớn | 0:30 |
| 18 | 3 | **Hạn chế và hướng phát triển** | Trái (đỏ): 4 hạn chế: chưa gửi email/SMS, chưa tự đối soát, một mức thuế, hạ tầng vận hành. Phải: lộ trình ngắn – trung – dài hạn | Bảng 3.4, 3.5 rút gọn | 1:00 |
| 19 | Kết thúc | **Kết luận** | 3 ý: số hóa trọn vòng đời xe; quy tắc nghiệp vụ bảo đảm ở máy chủ; bài học (khóa dữ liệu, tách định danh, kiểm thử trên CSDL thật) | — | 0:40 |
| 20 | Kết thúc | **Cảm ơn và hỏi đáp** | Lời cảm ơn thầy; "Xin mời thầy và các bạn đặt câu hỏi" | Logo | 0:10 |
| P1 | Dự phòng | **Use Case phân hệ** | Báo giá và thi công; QC, hóa đơn, thanh toán (mỗi hình một slide) | Hình 2.5, 2.7 | — |
| P2 | Dự phòng | **ERD chi tiết** | Báo giá – công việc; kho; hóa đơn – thanh toán | Hình 2.16, 2.17, 2.18 | — |
| P3 | Dự phòng | **Xử lý đồng thời** | Khóa bản ghi ở đầu giao dịch; khóa lạc quan; ràng buộc duy nhất; chống thao tác lặp; ví dụ hai lễ tân thu tiền cùng lúc | Sơ đồ 2 luồng | — |
| P4 | Dự phòng | **Đăng nhập và phân quyền** | Luồng đăng nhập; ma trận vai trò × màn hình | Hình 2.11, Bảng 2.13 | — |
| P5 | Dự phòng | **11 mục tiêu cụ thể** | Bảng đủ 11 mục tiêu và tiêu chí | Bảng 1.2 | — |
| P6 | Dự phòng | **Câu hỏi thường gặp** | Vì sao dùng Keycloak? Vì sao MySQL chứ không phải PostgreSQL? Thu tiền đồng thời xử lý ra sao? Mã QR có tự đối soát không? Chứng từ cũ thuế 10% xử lý thế nào? | — | — |

Tổng slide chính (không tính demo) ≈ 13,2 phút: mở đầu 0,3 · Phần 1: 2,8 · Phần 2: 6,0 · Phần 3: 3,2 · kết thúc 0,8 phút (cộng từ cột thời lượng).

## 5. Hợp Đồng Thiết Kế

- **Khổ và lưới**: 16:9, lề 0,6 inch. Tiêu đề trên cùng bên trái. Số hình của báo cáo ghi nhỏ ở góc dưới phải. Số slide ở chân trang.
- **Màu**: xanh Đại học Thủy lợi làm màu chính (tiêu đề, thanh tiến trình, thanh nhấn); **đỏ chỉ cho hạn chế và cảnh báo**; nhãn "Mới" màu xanh lá; nền trắng hoặc xám rất nhạt; chữ gần đen.
- **Chữ**: Segoe UI hoặc Arial (có sẵn trên Windows, đủ dấu tiếng Việt), nếu dùng phông khác thì nhúng vào tệp. Tiêu đề 36–40 pt đậm, nội dung 20–24 pt, chú thích 14 pt.
- **Thanh tiến trình**: dải mỏng đầu trang "Phần 1 · Phần 2 · Demo · Phần 3", phần hiện tại tô màu chính. Thay cho slide chuyển phần riêng.
- **Bố cục mẫu** (5 kiểu, dùng lặp lại):
  1. Bìa;
  2. Hình lớn kèm 2–3 ý bên cạnh (một hình mỗi slide);
  3. Lưới thẻ (vấn đề, mục tiêu, tính năng, chỉ số);
  4. Hai cột (vấn đề ↔ giải pháp; trước → sau; hạn chế ↔ hướng phát triển);
  5. Sơ đồ bước (luồng VietQR, kịch bản demo).
- **Hình**: giữ nguyên tỉ lệ, không kéo méo. Sơ đồ rộng (ERD, Use Case) chiếm tối đa diện tích. Hình nhiều chi tiết (ERD tổng quan) có thêm khung phóng to cụm trung tâm; ERD chi tiết và Use Case phân hệ để ở slide dự phòng.
- **Ghi chú người nói**: mỗi slide chính có 2–5 câu và thời lượng. Có thể ghi tên người trình bày nếu nhóm chia phần (mục 6).

## 6. Câu Hỏi Mở

1. **Định dạng bộ slide**:
   - (a) **PowerPoint `.pptx`**: trình chiếu được không cần mạng, nộp kèm được. _Đề xuất chọn._
   - (b) Bộ slide trực tuyến, chia sẻ bằng đường dẫn, tải về được dạng `.pptx` hoặc PDF.
2. **Thời lượng thuyết trình** thầy cho bao nhiêu phút? Plan đang tính khoảng 13–14 phút nói, cộng 3–5 phút demo.
3. **Chia người trình bày**: mỗi phần do ai nói? Có ghi tên lên thanh tiến trình hoặc ghi chú không? Hiện để trống.
4. **Ảnh chụp giao diện** cho bản dự phòng của demo (rất nên có): bạn đăng nhập ứng dụng trong trình duyệt của app để chụp 5 bước, hoặc tự quay màn hình.

## 7. Checklist Thực Thi

- [ ] **Step 0: Chuẩn bị demo**: dữ liệu mẫu, tài khoản từng vai trò, một hóa đơn còn nợ, điện thoại có ứng dụng ngân hàng; ảnh chụp từng bước hoặc đoạn quay dự phòng _(AC-8)_
- [x] **Step 1: Chốt định dạng và thời lượng** theo mục 6 _(AC-7)_
  - _02/12/2026_: người dùng chọn **PowerPoint .pptx**. Thời lượng giữ 13–14 phút + demo (chưa có con số của thầy). Chưa có ảnh chụp nên slide demo dùng sơ đồ các bước; Step 0 (chuẩn bị demo, ảnh dự phòng) chờ người dùng.
- [x] **Step 2: Dựng khung thiết kế**: 5 bố cục mẫu, thanh tiến trình, bảng màu, phông, chân trang _(AC-6)_
- [x] **Step 3: Slide 1–5** (bìa, Phần 1) kèm ghi chú người nói _(AC-1, AC-2, AC-4, AC-5)_
- [x] **Step 4: Slide 6–13** (Phần 2) kèm hình từ thư mục `Hinh/` và khung phóng to ERD _(AC-2, AC-3, AC-4, AC-5)_
- [x] **Step 5: Slide 14–20** (demo, Phần 3, kết luận, hỏi đáp) và 6 slide dự phòng P1–P6 _(AC-1, AC-2, AC-5, AC-8, AC-9)_
- [x] **Step 6: Kiểm tra** _(tất cả AC)_
  - Script đếm dòng, số từ, cỡ chữ.
  - Xem từng slide: chữ không tràn, hình không méo.
  - Đối chiếu số liệu với báo cáo; tìm từ cấm.
  - Cộng thời lượng ghi chú; xuất PDF.
- [ ] **Step 7: Tập dượt** (nhóm tự làm): chạy thử 2 lần có bấm giờ; trình chiếu trên một máy khác; mang kèm PDF _(AC-5, AC-6)_

- **Kết quả 02/12/2026**:
  - Đã tạo `Downloads/Slide_BTL_AutoGarage.pptx` và `.pdf`: 29 slide, gồm 20 slide chính và 9 slide dự phòng (P1 2 slide, P2 3 slide, P3, P4, P5, P6).
  - Kiểm tra cấu trúc tệp đạt; xuất PDF bằng PowerPoint; không có từ cấm; ghi chú người nói cộng 13,2 phút (không tính demo).
  - **Lệch so với AC-4**: chữ nội dung chính 18–24 pt; dòng phụ trong thẻ 16 pt; nhãn dải quy trình 14 pt; thanh tiến trình và chân trang 11 pt. Chưa đạt "tối thiểu 20 pt" cho mọi chữ.
  - **Lệch so với AC-1**: P1 và P2 tách thành nhiều slide, mỗi hình một slide.
  - **Chưa làm**: Step 0 (chuẩn bị demo, ảnh dự phòng) và Step 7 (tập dượt) chờ người dùng.

## 8. Rà Soát Plan (02/12/2026) và Đề Xuất Cải Thiện

> **Đã áp dụng** toàn bộ đề xuất vào mục 1.3, 2, 4, 5, 6, 7 theo yêu cầu người dùng ngày 02/12/2026. Mục này giữ lại làm hồ sơ rà soát.

### 8.1. Số liệu đo trên plan hiện tại

| Chỉ số | Giá trị | Nhận xét |
|---|---|---|
| Slide chính | 26 (cộng 4 dự phòng) | Nhiều so với 15 phút: trung bình 36 giây/slide, khó nói kịp |
| Tổng thời lượng ghi trong bảng | 15,6 phút, chưa tính demo | **Vượt** mục tiêu 15 phút đã đặt ở AC-5 |
| Phân bổ | Mở đầu 0,6 · Phần 1: 2,8 · **Phần 2: 8,1** · Phần 3: 3,3 · Kết thúc 0,8 phút | Phần 2 chiếm 52%; Phần 3 (kết quả, phần giảng viên chấm nhiều) chỉ 21% |
| Tỉ lệ khung các hình chính | Use Case 1,05–1,32; ERD tổng quan 1,33; kiến trúc 2,08; trạng thái phiếu 1,93 | Use Case và ERD gần vuông: trên slide 16:9 bị giới hạn theo chiều cao, chữ trong hình nhỏ |

### 8.2. Vấn đề phát hiện và đề xuất

| # | Mức | Vấn đề | Đề xuất |
|---|---|---|---|
| 1 | **Cao** | Quá thời lượng và quá nhiều slide (26 slide, 15,6 phút) | Giảm còn **18–20 slide chính**. Gộp slide 2 (nội dung) vào bìa hoặc bỏ; gộp 5 + 6 (mục tiêu tổng quan + cụ thể); gộp 13 + 14 (kiến trúc + bảo mật); bỏ slide 11 (2 Use Case phân hệ, chuyển sang dự phòng). Bỏ 3 slide chuyển phần riêng, thay bằng thanh tiến trình "Phần 1 / 2 / 3" trên tiêu đề |
| 2 | **Cao** | Phần 2 quá nặng, Phần 3 quá nhẹ | Cân lại về Phần 1 ≈ 2,5 · Phần 2 ≈ 6 · Phần 3 ≈ 5 phút. Phần 3 thêm "trước và sau" (ví dụ thuế 0% → VAT 8%; thu tiền thủ công → mã VietQR) để làm rõ kết quả |
| 3 | **Cao** | Demo nằm giữa Phần 3 (sau slide kiểm thử, trước hạn chế), cắt ngang mạch kết quả; demo trực tiếp có thể lỗi (mạng, đăng nhập, dữ liệu) mà plan không có phương án dự phòng | Chuyển demo ngay **sau Phần 2** (vừa giới thiệu tính năng thì cho xem). Bắt buộc có **bản dự phòng**: 4–5 ảnh chụp màn hình theo đúng kịch bản, hoặc quay sẵn video 2–3 phút. Thêm bước chuẩn bị demo: dữ liệu mẫu, tài khoản từng vai trò, một hóa đơn còn nợ để quét QR, điện thoại có ứng dụng ngân hàng |
| 4 | **Cao** | ERD Chen tổng quan đặt toàn khổ vẫn khó đọc trên máy chiếu (17 thực thể, chữ nhỏ) | Hiện ERD tổng quan, sau đó **phóng to một vùng**: phiếu sửa chữa – báo giá – hóa đơn. Có thể dùng hiệu ứng làm nổi bật từng cụm. Giữ ERD chi tiết ở slide dự phòng |
| 5 | Trung bình | Slide 11 đặt 2 sơ đồ Use Case cạnh nhau, slide 14 đặt 2 hình kiến trúc cùng lúc: mỗi hình chỉ còn khoảng nửa khổ, chữ quá nhỏ | Một slide một hình chính. Hình thứ hai chuyển sang dự phòng hoặc thay bằng 3 ý chữ |
| 6 | Trung bình | Lưới 11 mục tiêu ở slide 6 mâu thuẫn với AC-4 (tối đa 6 dòng) | Gom 11 mục tiêu thành **4 nhóm**: vận hành xưởng, kho – tài chính, người dùng – bảo mật, quản trị – chất lượng. Danh sách đủ 11 để ở ghi chú hoặc slide dự phòng |
| 7 | Trung bình | Chưa có slide trả lời câu hỏi "Vì sao cần hệ thống này", tức cầu nối từ vấn đề sang giải pháp | Thêm một slide **"Giải pháp AutoGarage"** ngay sau slide vấn đề: mỗi vấn đề ↔ một tính năng giải quyết (trùng lịch ↔ khóa khoang; báo giá ↔ duyệt từng dòng; kho ↔ chứng từ; công nợ ↔ VietQR; bảo hành ↔ sổ bảo hành) |
| 8 | Trung bình | Slide dự phòng chưa chuẩn bị câu trả lời cụ thể | Thêm slide hoặc ghi chú **"Câu hỏi thường gặp"** kèm câu trả lời ngắn: vì sao dùng Keycloak; vì sao chọn MySQL chứ không phải PostgreSQL; xử lý thu tiền đồng thời ra sao; mã QR có tự đối soát không (chưa, nói rõ hạn chế); chứng từ cũ thuế 10% xử lý thế nào |
| 9 | Trung bình | Máy ở phòng học có thể thiếu phông tiếng Việt, hoặc không có PowerPoint cùng phiên bản | Dùng phông có sẵn trên Windows (Arial, Segoe UI) hoặc nhúng phông vào tệp. Mang kèm **PDF** trên USB. Kiểm tra trình chiếu trên một máy khác trước buổi báo cáo |
| 10 | Trung bình | Checklist chưa có bước **tập dượt và bấm giờ** | Thêm bước tập thử 2 lần, chỉnh ghi chú theo thời gian thực tế; mỗi người biết rõ phần mình và câu chuyển tiếp |
| 11 | Thấp | Màu đỏ vừa dùng cho "mới" vừa dùng cho "cảnh báo", dễ gây hiểu nhầm | Đỏ chỉ dùng cho hạn chế hoặc cảnh báo; đánh dấu "mới" bằng nhãn xanh lá hoặc biểu tượng ngôi sao |
| 12 | Thấp | Chưa có slide giới thiệu nhóm và phân công | Nếu thầy chấm theo cá nhân thì nên có (người dùng đã chọn để trống phân công 3 thành viên). Tối thiểu ghi người trình bày từng phần trên thanh tiến trình |
| 13 | Thấp | AC-4 "≤ 12 từ mỗi dòng" khó kiểm chứng bằng mắt | Kiểm tra tự động bằng script đọc tệp slide: đếm số dòng và số từ, kiểm cỡ chữ ≥ 20 pt |
| 14 | Thấp | Slide 12 chỉ nêu ưu điểm của VietQR | Thêm một dòng trung thực: "Lễ tân vẫn xác nhận tiền về, chưa tự đối soát". Thầy thường hỏi điểm này |

### 8.3. Dàn ý đề xuất sau khi cải thiện (20 slide chính, khoảng 14–15 phút + demo)

| # | Slide | Phần | Thời lượng |
|---|---|---|---|
| 1 | Bìa (logo, đề tài, GVHD, nhóm) | Mở đầu | 0:20 |
| 2 | Vấn đề của gara khi quản lý thủ công | 1 | 0:45 |
| 3 | Giải pháp AutoGarage: vấn đề ↔ tính năng | 1 | 0:45 |
| 4 | Mục tiêu tổng quan + 4 nhóm mục tiêu cụ thể | 1 | 0:50 |
| 5 | Phạm vi và 5 vai trò người dùng | 1 | 0:30 |
| 6 | Quy trình nghiệp vụ (Hình 2.1) | 2 | 0:40 |
| 7 | Use Case tổng quát (Hình 2.2) | 2 | 0:50 |
| 8 | Đặc tả tiêu biểu: thu tiền có VietQR | 2 | 0:45 |
| 9 | Kiến trúc tổng thể và bảo mật (Hình 2.9 + 3 ý) | 2 | 0:50 |
| 10 | ERD Chen tổng quan, phóng to cụm trung tâm (Hình 2.12) | 2 | 1:00 |
| 11 | Vòng đời phiếu và điểm chặn (Hình 2.23) | 2 | 0:45 |
| 12 | Tính năng chính (6 nhóm, nhãn "mới") | 2 | 0:40 |
| 13 | Công nghệ sử dụng | 2 | 0:30 |
| 14 | **Demo** (bản dự phòng: ảnh chụp hoặc video) | Demo | 3–5 phút |
| 15 | Đối chiếu mục tiêu: 8 đạt, 3 đạt một phần | 3 | 0:45 |
| 16 | Đã làm được: quy mô và 4 giải pháp tiêu biểu (trước → sau) | 3 | 1:00 |
| 17 | Kiểm thử: 644/644, 206/206, 38 kịch bản | 3 | 0:30 |
| 18 | Hạn chế và hướng phát triển (2 cột) | 3 | 1:00 |
| 19 | Kết luận và bài học | Kết thúc | 0:40 |
| 20 | Cảm ơn và hỏi đáp | Kết thúc | 0:10 |
| P1–P6 | Dự phòng: Use Case phân hệ, ERD chi tiết, xử lý đồng thời, luồng đăng nhập và phân quyền, 11 mục tiêu đầy đủ, câu hỏi thường gặp | — | — |

Tổng slide chính (trừ demo) ≈ 13,6 phút: Phần 1 ≈ 2,8; Phần 2 ≈ 5,3; Phần 3 ≈ 3,3; mở đầu và kết thúc ≈ 1,2 phút. Phần còn dư để nói chậm và chuyển slide.

### 8.4. Bước bổ sung vào checklist (đã thêm vào mục 7)

- **Step 0: Chuẩn bị demo**: dữ liệu mẫu, tài khoản từng vai trò, hóa đơn còn nợ, điện thoại quét QR; chụp ảnh hoặc quay video dự phòng.
- **Step 7: Tập dượt**: chạy thử 2 lần có bấm giờ; trình chiếu trên máy khác; kiểm phông và bản PDF.

<!-- Mục 9 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
