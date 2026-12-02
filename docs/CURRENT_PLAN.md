# Kế Hoạch Nâng Cấp Thiết Kế, Animation Và Cập Nhật Hình Ảnh Bộ Slide AutoGarage

> **Mã plan**: `slide-nang-cap-thiet-ke-va-cap-nhat-hinh`
> **Chế độ**: `PLAN:` (tuân thủ `AGENTS.md`; chỉ dựng/cập nhật slide và script sinh slide, không sửa code ứng dụng, không sửa file báo cáo/zip cũ).
> **Kế thừa từ**: `plans/2026-12-slide-thuyet-trinh-btl.md` (dàn ý 29 slide gốc), `plans/2026-12-fix-keycloak-flow-and-erd-layout.md` (3 sơ đồ mới nhất ngày 02/12/2026).

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Hiện trạng
Qua kiểm tra trực tiếp `C:\Users\mrdoanh\Downloads\Slide_BTL_AutoGarage.pptx` (29 slide: 20 chính + 9 dự phòng) và đối chiếu với `docs/bao-cao/img/` cùng `docs/bao-cao/BaoCao_TongKet_AutoGarage.md`:

- **Chưa có hiệu ứng chuyển cảnh & animation**: **0/29 slide** có `<p:transition>` và **0/29 slide** có `<p:timing>`.
- **3 hình ảnh bị CŨ / SAI kiến trúc hiện tại** (do bản v1 trích từ `BaoCao_ChuyenDe_AutoGarage.zip` đóng gói từ bản Word ngày 01/12/2026, trước đợt sửa ngày 02/12/2026):
  1. **Slide 9 (`Hình 2.9 – Kiến trúc tổng thể`)**: đang dùng bản cũ `1745×840` vẽ `Backend ⇄ Keycloak`, thay vì `docs/bao-cao/img/kien-truc.png` (`4389×2199`, OIDC trực tiếp + JWKS 1 chiều).
  2. **Slide 10 (`Hình 2.12 – ERD Chen tổng quan` + khung phóng to)**: đang dùng bản cũ `2046×1534` dày đặc/cắt đè và ảnh crop từ bản cũ, thay vì `docs/bao-cao/img/erd-chen-tong-quan.png` (`5483×3443`).
  3. **Slide 27 (`Dự phòng P4 – Hình 2.11 – Đăng nhập & kiểm tra quyền`)**: đang dùng bản cũ `1745×1056` vẽ sai `POST /auth/login → Backend → password grant → Keycloak`, thay vì `docs/bao-cao/img/h3-dang-nhap.png` (`4389×3399`, 2 pha OIDC + JWKS 1 chiều + cookie `HttpOnly, SameSite=Strict`).
- **4 hình bị giảm độ phân giải** so với ảnh gốc trong `docs/bao-cao/img/`:
  - Slide 11 (`h4-vong-doi-phieu.png`: gốc `2218×1148` vs bản trong slide `2046×1059`).
  - Slide 23 (`erd-chen-4.png`: gốc `2694×2901` vs bản trong slide `1900×2046`).
  - Slide 24 (`erd-chen-5.png`: gốc `3556×1639` vs bản trong slide `2046×943`).
  - Slide 25 (`erd-chen-6.png`: gốc `3573×2261` vs bản trong slide `2046×1295`).
- **Nội dung & ghi chú người nói chưa đồng bộ**:
  - Slide 9 (nội dung + ghi chú) chưa nhấn mạnh nguyên tắc tin cậy một chiều OIDC/JWKS.
  - Ghi chú Slide 27 vẫn mô tả sai *"máy chủ ứng dụng xin chuỗi xác thực từ Keycloak"*.
- **Thẩm mỹ & bố cục còn đơn điệu**: toàn bộ 29 slide nền trắng mặc định, font `Arial`, hộp phẳng ít phân cấp thị giác; nhiều dòng phụ nhỏ `14–16 pt`; Slide 14 (Demo) đang in cả ghi chú nội bộ ("Chuẩn bị trước buổi demo", "Phương án dự phòng / USB") lên mặt slide.
- Toàn bộ ảnh chụp màn hình trong `frontend/output/playwright/` đều từ `27/10/2026` (giao diện cũ trước đợt đại tu UI `02/12/2026`), không dùng đưa vào Slide 14.

### 1.2. Mục tiêu
- Giữ khung **29 slide** (20 slide chính + 9 slide dự phòng P1–P9), đại tu toàn diện thẩm mỹ theo phong cách **Lai học thuật hiện đại**:
  - Bìa (S01), Demo (S14), Kết (S20) dùng nền xanh đậm Thủy lợi `#0B2545` tạo điểm nhấn mạnh.
  - Các slide nội dung dùng nền sáng xám băng `#F8FAFC` + thẻ trắng có viền/bóng nhẹ, font `Segoe UI`.
- Gắn **chuyển cảnh mượt (Fade/Push)** cho 29/29 slide và **animation kết hợp thông minh**:
  - Tự chạy nối tiếp nhẹ (`0.8–1.2s`) trên đa số slide.
  - Chỉ dùng **On Click (2–4 nhịp gọn)** cho **5 slide cao trào** (`S03 Giải pháp`, `S08 VietQR 5 bước`, `S10 ERD phóng to cụm trung tâm`, `S16 Trước → Sau`, `S26 Xử lý đồng thời`).
- Cập nhật đủ **3 hình mới nhất + 4 hình gốc độ phân giải cao** từ `docs/bao-cao/img/`, đồng bộ chữ & ghi chú Slide 9, 10, 27.
- Đại tu bố cục trọng tâm:
  - Slide 14 bỏ ghi chú nội bộ ra speaker notes, thiết kế timeline 5 bước Demo nổi bật trên nền xanh đậm.
  - Slide 10 bố trí rõ cả ERD tổng quan lẫn khung phóng to cụm trung tâm sao cho xem trên PPTX hay xuất PDF đều không bị che khuất.
  - Nâng cỡ chữ nội dung đọc lên `≥ 18 pt` (ý chính `20–22 pt`).
- Lưu script dựng và kiểm tra slide gọn vào `AutoGarage/scripts/slides/`, sao lưu bản v1 trước khi ghi đè `Slide_BTL_AutoGarage.pptx` & `.pdf` ở `C:\Users\mrdoanh\Downloads\`.

### 1.3. Ngoài phạm vi
- Không sửa code backend/frontend (`src/`, `frontend/src/`).
- Không sửa `C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.docx`, `BaoCao_ChuyenDe_AutoGarage.zip` hay tài liệu báo cáo trong `docs/bao-cao/`.
- Không nhúng ảnh chụp màn hình cũ (`frontend/output/playwright/` ngày 27/10).
- Không thay đổi các số liệu đã khớp báo cáo (`8/11` mục tiêu, 5 vai trò, 38 UC, 17 phân hệ, 196 REST API, 35 bảng, `644/644` + `206/206` test, VAT 8%, VietQR MB Bank) và không dùng từ cấm (`Docker`, `container`, `localhost`, `.md`, tên class Java).

---

## 2. Tiêu Chí Chấp Nhận (Acceptance Criteria)

- **AC-1 (Hình ảnh mới nhất & độ phân giải cao)**: 3 hình `kien-truc.png` (S09), `erd-chen-tong-quan.png` + crop cụm trung tâm mới (S10), `h3-dang-nhap.png` (S27) và 4 hình độ phân giải cao `h4-vong-doi-phieu.png` (S11), `erd-chen-4/5/6.png` (S23–S25) trùng khớp bản mới nhất trong `docs/bao-cao/img/`. _Kiểm chứng_: `verify_slides.py` đối chiếu kích thước & SHA-256 / kiểm tra trực quan từng slide PDF kết xuất bằng `pymupdf`.
- **AC-2 (Nội dung & ghi chú đồng bộ kiến trúc mới)**: S09 (slide + ghi chú) và S27 (ghi chú) phản ánh đúng nguyên tắc OIDC tin cậy 1 chiều + JWKS + cookie `HttpOnly, SameSite=Strict`; 0 lần nhắc `POST /auth/login` hay `password grant`; 0 từ cấm; mọi số liệu khớp báo cáo; tổng thời lượng ghi chú 20 slide chính vẫn trong khoảng `13–14 phút` (không tính Demo 3–5 phút). _Kiểm chứng_: `verify_slides.py` quét text + speaker notes.
- **AC-3 (Hệ thống thị giác Lai học thuật hiện đại)**: 29 slide (20 chính + 9 dự phòng), khổ 16:9, font `Segoe UI`; S01/S14/S20 dùng nền xanh đậm `#0B2545` (logo TLU S01/S20 nằm trong thẻ trắng bo tròn tinh tế), các slide nội dung dùng nền `#F8FAFC` + thẻ trắng nổi; màu đỏ chỉ dùng cho hạn chế/cảnh báo/Trước, xanh lá cho Đạt/Mới/Sau; thanh tiến trình `Phần 1 · Phần 2 · Demo · Phần 3` đồng nhất trên các slide nội dung. _Kiểm chứng_: kiểm tra XML + đọc ảnh render từng slide từ PDF bằng `read_file`.
- **AC-4 (Đại tu bố cục & Cỡ chữ dễ đọc)**: Slide 14 là timeline 5 bước Demo trên nền xanh đậm (không còn hộp "Chuẩn bị trước buổi demo" hay "USB" trên mặt slide — chuyển vào speaker notes); Slide 10 hiển thị đồng thời toàn cảnh ERD mới có khung đánh dấu cụm trung tâm và ảnh phóng to sắc nét bên cạnh (không che khuất nhau trên PDF); cỡ chữ nội dung đọc `≥ 18 pt` (ý chính `20–22 pt`, chỉ header pill/footer/chú thích hình `11–13 pt`; ngoại lệ duy nhất bảng 11 dòng S28 `14–15 pt` để vừa 1 trang); 0 lỗi tràn/đè chữ. _Kiểm chứng_: `verify_slides.py` kiểm font size & rà ảnh render 29 trang PDF.
- **AC-5 (Chuyển cảnh & Animation chuẩn PowerPoint 16+)**: 29/29 slide có `<p:transition>` mượt (Fade/Push); đa số slide có auto-stagger `<p:timing>` (`withEffect`/`afterEffect`, tổng ~0.8–1.2s); đúng 5 slide cao trào (`S03`, `S08`, `S10`, `S16`, `S26`) có **On Click** (2–3 nhịp gọn/slide). Mở bằng Microsoft PowerPoint 16.0 **không báo lỗi repair/corrupt XML**. _Kiểm chứng_: `verify_slides.py` kiểm đếm `<p:transition>` & `<p:timing>` + mở & xuất PDF thành công bằng PowerPoint COM 16.0.
- **AC-6 (Sao lưu, xuất PDF & tái lập được)**: Sao lưu bản cũ sang `Slide_BTL_AutoGarage_v1.pptx/.pdf` (nếu chưa có), xuất mới `Slide_BTL_AutoGarage.pptx` và `Slide_BTL_AutoGarage.pdf` (29 trang, xuất từ PowerPoint COM 16.0) tại `C:\Users\mrdoanh\Downloads\`; script `AutoGarage/scripts/slides/build_slides.py` chạy tái lập sạch bằng 1 lệnh. _Kiểm chứng_: chạy lại `build_slides.py`, đối chiếu tồn tại & timestamp các file.
- **AC-7 (Không chạm phạm vi cấm)**: `git status --short` chỉ ghi nhận thay đổi trong `docs/` và `scripts/slides/`; `BaoCao_ChuyenDe_AutoGarage.docx` & `.zip` giữ nguyên dấu thời gian. _Kiểm chứng_: `git status` và kiểm timestamp file ở `Downloads/`.

---

## 3. Danh Sách File Mục Tiêu

| File | Vai trò / Vùng | Thay đổi |
|---|---|---|
| `docs/bao-cao/img/*.png` | Nguồn hình (`kien-truc.png`, `erd-chen-tong-quan.png`, `h3-dang-nhap.png`, `h4-vong-doi-phieu.png`, `erd-chen-4/5/6.png`, `hd-a2.png`, `uc-00-tong-quat.png`, `uc-03-bao-gia.png`, `uc-05-tai-chinh.png`) | Chỉ đọc |
| `C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.zip` | Nguồn logo `Hinh-0.00_Logo-Dai-hoc-Thuy-loi.jpg` (nếu không tách từ bản v1) | Chỉ đọc |
| `docs/bao-cao/BaoCao_TongKet_AutoGarage.md` | Nguồn đối chiếu số liệu & nội dung mới nhất | Chỉ đọc |
| `C:\Users\mrdoanh\Downloads\Slide_BTL_AutoGarage_v1.pptx`, `.pdf` | Bản sao lưu slide v1 trước khi ghi đè | **Tạo mới (sao lưu)** |
| `scripts/slides/ooxml_anim.py` | Helper tạo `<p:transition>`, `<p:timing>` chuẩn PowerPoint 16+ bằng `lxml` và helper style thẻ/bóng/badge | **Tạo mới** |
| `scripts/slides/build_slides.py` | Script dựng toàn bộ 29 slide + hình + ghi chú + animation/transition OOXML | **Tạo mới** |
| `scripts/slides/verify_slides.py` | Kiểm tra tự động (29 slide, 0 từ cấm, đối chiếu ảnh, font size, transition/animation, xuất PDF COM & render kiểm tra) | **Tạo mới** |
| `C:\Users\mrdoanh\Downloads\Slide_BTL_AutoGarage.pptx` | Bộ slide thuyết trình hoàn chỉnh | **Ghi đè mới** |
| `C:\Users\mrdoanh\Downloads\Slide_BTL_AutoGarage.pdf` | Bản PDF xuất từ PowerPoint COM 16.0 (29 trang) | **Ghi đè mới** |

---

## 4. Hợp Đồng Kỹ Thuật

### 4.1. Môi trường & thư viện
- Python 3.10 (`py`), cài `python-pptx` (`py -m pip install python-pptx`), kết hợp `Pillow 12.3.0`, `lxml 6.1.1`, `pymupdf 1.28.2` (đã có) và Microsoft PowerPoint 16.0 COM qua PowerShell để xuất PDF + xác thực XML không lỗi.

### 4.2. Bảng màu & Design Tokens (Lai học thuật hiện đại)
- **Hero Dark Navy** (S01, S14, S20): nền `#0B2545`, khối trang trí `#133C6D`, nhấn `#38BDF8`, chữ trắng `#FFFFFF`, phụ `#CBD5E1`.
- **Content Light**: nền `#F8FAFC`, thẻ `#FFFFFF`, viền `#E2E8F0`, bóng nhẹ (`outerShdw` blur 8pt, dist 2pt, alpha 8%).
- **Primary TLU Blue**: `#0F4C81`, phụ `#1D6FA5`, nền nhạt `#EBF4FF`.
- **Semantic**: Success/New `#15803D` (`#DCFCE7`), Danger/Warning/Before `#B91C1C` (`#FEE2E2`), Partial/Amber `#B45309` (`#FEF3C7`), Text `#0F172A`, Muted `#475569`.
- **Font**: `Segoe UI` toàn bộ 29 slide (Tiêu đề `30–34 pt Bold`, Bìa/Kết `38–44 pt Bold`, nội dung chính `20–22 pt`, nội dung thẻ/bảng phụ `18 pt`, chỉ pill tiến trình/footer/chú thích hình `11–13 pt`; ngoại lệ duy nhất bảng 11 dòng Slide 28 dự phòng cho phép `14–15 pt` để vừa 1 trang không tràn).

### 4.3. Bản đồ hình ảnh cập nhật (11 sơ đồ + 1 logo)
- **S01, S20**: Logo ĐH Thủy lợi đặt trong khung thẻ trắng bo tròn (`0.12"` padding, viền mờ + bóng nhẹ) trên nền `#0B2545`.
- **S06**: `docs/bao-cao/img/hd-a2.png` (`Hình 2.1`)
- **S07**: `docs/bao-cao/img/uc-00-tong-quat.png` (`Hình 2.2`)
- **S09**: `docs/bao-cao/img/kien-truc.png` (`Hình 2.9` — **MỚI 4389×2199**)
- **S10**: `docs/bao-cao/img/erd-chen-tong-quan.png` (`Hình 2.12` — **MỚI 5483×3443**) + ảnh crop tự động bằng Pillow vùng cụm trung tâm `PHIẾU SỬA CHỮA – BÁO GIÁ – HÓA ĐƠN – BẢO HÀNH` (tọa độ tỉ lệ `x: 0.24..0.77, y: 0.40..0.83`, tinh chỉnh để không cắt chữ/elip nào) + khung viền nét đứt nổi bật trên sơ đồ tổng quan.
- **S11**: `docs/bao-cao/img/h4-vong-doi-phieu.png` (`Hình 2.23` — **bản gốc nét 2218×1148**)
- **S21**: `docs/bao-cao/img/uc-03-bao-gia.png` (`Hình 2.5`)
- **S22**: `docs/bao-cao/img/uc-05-tai-chinh.png` (`Hình 2.7`)
- **S23**: `docs/bao-cao/img/erd-chen-4.png` (`Hình 2.16` — **bản gốc nét 2694×2901**)
- **S24**: `docs/bao-cao/img/erd-chen-5.png` (`Hình 2.17` — **bản gốc nét 3556×1639**)
- **S25**: `docs/bao-cao/img/erd-chen-6.png` (`Hình 2.18` — **bản gốc nét 3573×2261**)
- **S27**: `docs/bao-cao/img/h3-dang-nhap.png` (`Hình 2.11` — **MỚI 4389×3399**)

### 4.4. Bản đồ bố cục & cải tiến trọng điểm cho từng nhóm slide
- **S01 (Bìa Hero `#0B2545`)**: 2 cột bất đối xứng, tiêu đề lớn + dải nhấn cyan, danh sách 4 thành viên & GVHD trong thẻ bán trong suốt tinh tế, logo TLU bên phải trong thẻ trắng bo tròn.
- **S02–S05 (Phần 1)**: S02 lưới 5 thẻ vấn đề có badge số đỏ-cam & mũi tên hậu quả; S03 5 hàng ánh xạ `Vấn đề ↔ Giải pháp` có mũi tên nối; S04 dải vòng đời 8 bước + lưới 2×2 cho 4 nhóm mục tiêu; S05 trái 2 thẻ `Trong/Ngoài phạm vi`, phải 5 thẻ vai trò nổi bật `LT – Lễ tân`.
- **S06–S13 (Phần 2)**: S06/S07/S09/S11 khung sơ đồ trắng nổi chiếm 65–72% chiều ngang + cột ý chính ngắn gọn (S09 nêu rõ nguyên tắc tin cậy một chiều OIDC/JWKS); S08 timeline 5 bước VietQR ngang + 2 thẻ `Điều kiện` & `Hạn chế` phía dưới; S10 ERD tổng quan bên trái (~62%) có hộp highlight cụm trung tâm + bên phải thẻ phóng to cụm trung tâm + 3 ý chính; S12 lưới 3×2 thẻ tính năng có badge xanh lá `Mới`; S13 4 cột lớp công nghệ có header màu riêng.
- **S14 (Demo Hero `#0B2545`)**: bỏ hoàn toàn 2 hộp ghi chú nội bộ ("Chuẩn bị", "Phương án dự phòng/USB") sang speaker notes; hiển thị timeline 5 bước Demo lớn với số bước nổi bật, badge vai trò (`Lễ tân` / `Khách hàng`) và chip nhấn `Camera`, `VAT 8%`, `VietQR`.
- **S15–S18 (Phần 3)**: S15 trái thẻ KPI `8/11` + `3/11` kèm thanh tiến độ trực quan, phải lưới 11 ô `MT1–MT11` phân màu; S16 hàng trên 4 KPI lớn (`17`, `196`, `35`, `~30`), hàng dưới 4 cặp so sánh `Trước (đỏ nhạt) → Sau (xanh lá nhạt)`; S17 3 thẻ KPI kiểm thử lớn (`644/644`, `206/206`, `38`) + băng nền giải thích kiểm thử MySQL thật; S18 2 cột đối xứng `Hạn chế (đỏ)` vs `Lộ trình 3 chặng (xanh)`.
- **S19–S20 (Kết thúc)**: S19 3 cột kết luận đánh số `01/02/03` thoáng mạnh; S20 Cảm ơn & Hỏi đáp nền xanh đậm `#0B2545` đồng bộ bìa kèm logo TLU trong thẻ trắng.
- **S21–S29 (Dự phòng P1–P9)**: badge `Dự phòng · P1..P9`, ảnh gốc sắc nét; S26 sơ đồ 2 luồng đồng thời Lễ tân A & B + 4 lớp khóa; S27 Hình 2.11 mới + ghi chú người nói mới đúng 2 pha OIDC/JWKS; S28 bảng 11 mục tiêu gọn sắc nét; S29 lưới 2×3 cho 6 câu hỏi thường gặp.

### 4.5. Bản đồ Chuyển cảnh & Animation OOXML (`ooxml_anim.py`)
- **Chuyển cảnh**: `Push` từ phải sang trái (`0.55s`) tại các mốc chuyển phần (`S02`, `S06`, `S14`, `S15`, `S19`, `S20`); `Fade` (`0.45s`) cho các slide còn lại.
- **Auto-stagger** (`afterEffect`/`withEffect`, `350–450ms`, delay bậc thang `80–140ms`, tổng `≤ 1.2s`): áp dụng cho mọi slide không thuộc nhóm On-Click.
- **On-Click dẫn chuyện** (2–3 nhịp gọn/slide):
  1. `S03 (Giải pháp)`: 3 click (Cặp 1–2 → Cặp 3–4 → Cặp 5).
  2. `S08 (VietQR)`: 3 click (Bước 1–2 → Bước 3–5 → Điều kiện & Hạn chế).
  3. `S10 (ERD tổng quan)`: Vào slide thấy toàn cảnh ERD; Click 1 hiện khung highlight + thẻ phóng to cụm trung tâm; Click 2 hiện 3 ý chính.
  4. `S16 (Đã làm được)`: Vào slide thấy 4 KPI quy mô; Click 1 hiện 2 dòng Trước→Sau đầu; Click 2 hiện 2 dòng Trước→Sau cuối.
  5. `S26 (Xử lý đồng thời)`: Vào slide thấy 2 luồng Lễ tân A & B; Click 1 hiện khối khóa đầu giao dịch & kết quả `…-0001 / …-0002`; Click 2 hiện 4 cơ chế chống tranh chấp.
- **Lưu ý kỹ thuật OOXML**: Mỗi `spid` gắn animation phải lấy chính xác từ `shape.shape_id` sau khi thêm shape; thẻ `<p:timing>` và `<p:transition>` đặt đúng thứ tự schema OOXML (`<p:cSld>`, `<p:clrMapOvr>`, `<p:transition>`, `<p:timing>`, `<p:extLst>`) để PowerPoint 16.0 mở không báo lỗi repair.

---

## 5. Checklist Thực Thi

- [x] **Step 1: Chuẩn bị môi trường & sao lưu bản v1** — cài `python-pptx 1.0.2`, sao lưu `Slide_BTL_AutoGarage.pptx/.pdf` sang `_v1`, xác nhận đủ 11 ảnh nguồn trong `docs/bao-cao/img/` và logo trường trong zip _(AC-1, AC-6)_
- [x] **Step 2: Xây dựng helper Design System & OOXML Animation (`scripts/slides/ooxml_anim.py`)** — khung transition (Fade/Push), animation auto-stagger & On-Click đúng thứ tự schema OOXML, helper tạo thẻ bóng nhẹ/badge/progress pill _(AC-3, AC-5)_
- [x] **Step 3: Viết `scripts/slides/build_slides.py` cho Bìa + Phần 1 (S01–S05) và Phần 2 (S06–S13)** — tích hợp `kien-truc.png` mới (S09), `erd-chen-tong-quan.png` mới + crop cụm trung tâm (S10), `h4-vong-doi-phieu.png` nét cao (S11), cập nhật nội dung/ghi chú S09 _(AC-1, AC-2, AC-3, AC-4, AC-5)_
- [x] **Step 4: Hoàn thiện Demo, Phần 3, Kết thúc (S14–S20) và 9 slide dự phòng (S21–S29)** — đại tu Slide 14 nền xanh đậm (đưa nội dung chuẩn bị/dự phòng xuống speaker notes), tích hợp `h3-dang-nhap.png` mới + ghi chú mới (S27) và `erd-chen-4/5/6.png` nét cao (S23–S25), gắn On-Click cho 5 slide cao trào _(AC-1, AC-2, AC-3, AC-4, AC-5)_
- [x] **Step 5: Chạy sinh `.pptx`, xuất `.pdf` qua PowerPoint 16.0 COM và kiểm tra tự động (`scripts/slides/verify_slides.py`)** — PowerPoint 16.0 mở sạch & xuất PDF 29 trang thành công, 29/29 slide có `<p:transition>` và `<p:timing>`, đúng 5 slide On-Click (`S03, S08, S10, S16, S26`), font `Segoe UI`, 0 từ cấm, đối chiếu đủ ảnh mới độ phân giải cao _(AC-1..AC-7)_
- [x] **Step 6: Kiểm tra trực quan từng slide đã kết xuất từ PDF** — kết xuất 29 trang PDF bằng `pymupdf` và kiểm tra trực quan toàn bộ 29 slide; đã phát hiện và sửa gọn 6 lỗi căn lề/tràn chữ ở S06, S07, S09, S10, S20, S26 rồi sinh lại `.pptx`/`.pdf` và kiểm tra lại đạt 100% _(AC-1, AC-3, AC-4, AC-6, AC-7)_

<!-- Mục 6 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
