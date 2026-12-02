# Kế Hoạch Vẽ Lại Luồng Đăng Nhập Keycloak & Bố Cục ERD Chen Tổng Quan

> **Mã plan**: `fix-keycloak-flow-and-erd-layout`
> **Chế độ**: `PLAN:` (tuân thủ `AGENTS.md` và chuẩn văn phong báo cáo `plans/2026-11-bao-cao-do-an-chuan.md`).
> **Kế thừa từ**: `plans/2026-11-bao-cao-do-an-chuan.md`. Plan này chỉ cập nhật sơ đồ và tài liệu báo cáo trong `docs/bao-cao/`, **không sửa code ứng dụng**.

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Hiện trạng
- **Hình 2.11** (`docs/bao-cao/img/h3-dang-nhap.png`) đang vẽ sai nguyên tắc OIDC/Keycloak và sai kiến trúc thực tế (`frontend/src/features/auth/api/authApi.ts`, `docs/KEYCLOAK_SETUP.md`, `docs/api/SECURITY.md`):
  - Sơ đồ cũ vẽ `Trình duyệt → POST /auth/login (tên đăng nhập, mật khẩu) → Backend → Keycloak` (đưa mật khẩu đi qua Backend thay vì Trình duyệt làm việc trực tiếp với Keycloak).
  - Thiếu cơ chế Session Bridge (`POST /api/v1/auth/session`) dùng để giữ `refresh_token` trong cookie `HttpOnly`/`SameSite=Strict` và bước xác minh chữ ký JWT RS256 bằng khóa công khai (JWKS) từ Keycloak trên Backend Resource Server.
- **Hình 2.9** (`docs/bao-cao/img/kien-truc.png`) hiện vẽ mũi tên chỉ nối `Giao diện web → Backend → Keycloak`, chưa thể hiện rõ luồng giao diện/trình duyệt nhận token trực tiếp từ Keycloak và Backend xác minh JWT/JWKS với Keycloak.
- **Văn bản báo cáo** (`docs/bao-cao/BaoCao_TongKet_AutoGarage.md`, Bảng 2.4 dòng 272–281 và mục 2.3.3 dòng 373–385) vẫn diễn đạt chung chung theo hướng "hệ thống gửi thông tin đến máy chủ định danh".
- **Hình 2.12** (`docs/bao-cao/img/erd-chen-tong-quan.png`) hiện xếp 17 thực thể quá dày, nhiều cạnh nối cắt chéo xuyên qua hình thoi/elip khóa/chữ (như cạnh `NHÂN VIÊN – LÀ – NGƯỜI DÙNG`, `KHÁCH HÀNG – ĐẶT – LỊCH HẸN`, `LỊCH HẸN – TẠO – PHIẾU SỬA CHỮA`, cụm `HẠNG MỤC BÁO GIÁ – DỊCH VỤ – PHỤ TÙNG`), nhãn bản số `1`, `N`, `M` bị đè lên đường nối.

### 1.2. Mục tiêu
- Vẽ lại **Hình 2.11** (`docs/bao-cao/img/h3-dang-nhap.png`) đúng chuẩn nguyên tắc **tin cậy một chiều (one-way trust)** của OIDC/Keycloak:
  - **Keycloak (Identity Provider) hoàn toàn không biết Backend (Resource Server)** và không bao giờ chủ động gọi vào Backend hay tiếp xúc dữ liệu tài nguyên/nghiệp vụ.
  - Mật khẩu chỉ đi thẳng từ **Trình duyệt → Keycloak**; Keycloak trả về `access_token` (JWT ký bằng RS256).
  - Backend làm OAuth2 Resource Server: khi nhận `Authorization: Bearer <JWT>` từ Trình duyệt, Backend tự tải **khóa công khai (JWKS)** một chiều từ Keycloak (lưu cache) để xác minh chữ ký RS256, `iss`, `aud`, `exp`, rồi mới tra `users` (`identity_id = sub`, `is_active`, `deleted_at`, `auth_version`) trên MySQL để trả dữ liệu hoặc `401 / 403`.
- Cập nhật **Hình 2.9** (`docs/bao-cao/img/kien-truc.png`), Bảng 2.4 và mục 2.3.1/2.3.3 trong `BaoCao_TongKet_AutoGarage.md` đồng bộ với nguyên tắc tin cậy một chiều của Hình 2.11.
- Thiết kế và vẽ lại bố cục **Hình 2.12** (`docs/bao-cao/img/erd-chen-tong-quan.png`) theo chuẩn Chen phân 4 cụm nghiệp vụ thoáng, dễ đọc trên khổ A4: **0 đường nối cắt qua elip/hình thoi/chữ**, mọi elip khóa đặt ở mép ngoài trống, nhãn bản số có nền trắng đệm rõ nét.
- Cập nhật ảnh và chữ đã chỉnh sang `docs/bao-cao/BaoCao_TongKet_AutoGarage.docx` và xuất lại `BaoCao_TongKet_AutoGarage.pdf`.

### 1.3. Ngoài phạm vi
- Không sửa code backend hay frontend (`src/`, `frontend/src/`).
- Không thay đổi cấu trúc 3 phần, đánh số hình/bảng hay thêm ảnh chụp màn hình ngoài 3 hình nêu trên (`h3-dang-nhap.png`, `kien-truc.png`, `erd-chen-tong-quan.png`).
- Không đưa thuật ngữ bị cấm theo chuẩn báo cáo (`docker`, `container`, `localhost`, `.md`, tên class/annotation Java như `@PreAuthorize`, `AccountTokenValidator`) vào phần chữ báo cáo hoặc chữ trên sơ đồ.

## 2. Tiêu Chí Chấp Nhận (Acceptance Criteria)

- **AC-1 (Sơ đồ luồng Keycloak & Kiến trúc tổng thể đúng nguyên tắc tin cậy một chiều)**:
  - `docs/bao-cao/img/h3-dang-nhap.png` có 4 cột (`Trình duyệt`, `Keycloak (IdP)`, `Backend (Resource Server)`, `MySQL`) và chia **2 pha chính mạch lạc**:
    1. *Pha 1 — Xác thực trực tiếp tại Keycloak (tách biệt hoàn toàn khỏi Backend)*: `Trình duyệt → Keycloak` (đăng nhập OIDC trực tiếp, mật khẩu không đi qua Backend) → Keycloak xác thực trên PostgreSQL và ký JWT bằng RS256 → `Keycloak → Trình duyệt` trả `access_token` (JWT RS256). Ghi chú ngắn: không lưu token dài hạn trên trình duyệt (phiên khôi phục bằng cookie `HttpOnly, SameSite=Strict`).
    2. *Pha 2 — Gọi API tài nguyên & kiểm tra quyền tại Backend*: `Trình duyệt → Backend` (`Authorization: Bearer <JWT>`) → `Backend --(nét đứt 1 chiều, cache)--> Keycloak` (`GET /certs` tải khóa công khai JWKS) → Backend tự kiểm tra chữ ký RS256, `iss`, `aud`, `exp` → `Backend → MySQL` tra `users` theo `identity_id = sub`, kiểm tra `is_active`, `deleted_at`, `auth_version`, vai trò & quyền đối tượng → `Backend → Trình duyệt` trả dữ liệu `200 OK` hoặc `401 / 403`.
    - **Tuyệt đối không** có mũi tên từ Keycloak sang Backend, và không còn `POST /auth/login` gửi mật khẩu qua Backend.
  - `docs/bao-cao/img/kien-truc.png` thể hiện đúng nguyên tắc tin cậy một chiều: bỏ mọi mũi tên thể hiện Backend proxy đăng nhập hay Keycloak gọi Backend; vẽ rõ `Giao diện web ⇄ Keycloak` (xác thực OIDC & nhận JWT), `Giao diện web → Backend` (REST API + Bearer JWT), `Backend --(nét đứt 1 chiều: chỉ tải khóa công khai JWKS)--> Keycloak`, `Backend → MySQL`, `Keycloak → PostgreSQL`.
  - _Kiểm chứng_: Mở kiểm tra trực quan 2 ảnh PNG, xác nhận **Keycloak hoàn toàn không kết nối ngược sang Backend** và không còn `POST /auth/login`.

- **AC-2 (Nội dung báo cáo đồng bộ & đúng văn phong)**:
  - Bảng 2.4 (`L272–281`), mục 2.3.1 (`L352–362`) và mục 2.3.3 (`L373–385`) trong `docs/bao-cao/BaoCao_TongKet_AutoGarage.md` diễn giải đúng nguyên tắc một chiều (mật khẩu chỉ đi thẳng tới máy chủ định danh Keycloak; máy chủ định danh không biết máy chủ nghiệp vụ và không chạm dữ liệu tài nguyên; Backend xác minh chữ ký JWT RS256 bằng khóa công khai JWKS một chiều rồi đối chiếu phiên bản quyền trong CSDL; phiên khôi phục dùng cookie `HttpOnly, SameSite=Strict`).
  - Không vi phạm quy tắc văn phong (0 từ cấm theo `2026-11-bao-cao-do-an-chuan.md`).
  - _Kiểm chứng_: Đọc lại các đoạn sửa và chạy kiểm tra regex từ cấm trên `BaoCao_TongKet_AutoGarage.md`.

- **AC-3 (ERD Chen tổng quan rõ ràng, thoáng, không chồng lấn)**:
  - `docs/bao-cao/img/erd-chen-tong-quan.png` giữ nguyên đủ 17 thực thể chính (`NGƯỜI DÙNG`, `NHÂN VIÊN`, `KHÁCH HÀNG`, `PHƯƠNG TIỆN`, `LỊCH HẸN`, `DỊCH VỤ`, `CÔNG VIỆC`, `BÁO GIÁ`, `HẠNG MỤC BÁO GIÁ`, `PHIẾU SỬA CHỮA`, `KHOANG SỬA CHỮA`, `HÓA ĐƠN`, `THANH TOÁN`, `BẢO HÀNH`, `PHỤ TÙNG`, `CHỨNG TỪ KHO`, `NHÀ CUNG CẤP`), 17 thuộc tính khóa gạch chân, đầy đủ hình thoi quan hệ và bản số `1`, `N`, `M`.
  - Bố cục chia 4 cụm rõ ràng trên tỷ lệ ngang rộng (khổ A4 landscape diagram 300 DPI), mọi elip khóa đặt ở mép ngoài không giao cắt đường nối khác, các nhãn bản số có nền trắng đệm (`bbox`) để không bị vạch đè chữ, có phần chú thích ký hiệu Chen ở đáy hình.
  - _Kiểm chứng_: Kiểm tra trực quan file PNG xuất ra bằng `read_file`, xác nhận 0 chữ bị cắt/đè, đọc rõ trên khổ A4.

- **AC-4 (Đồng bộ DOCX & PDF)**:
  - `docs/bao-cao/BaoCao_TongKet_AutoGarage.docx` chứa đúng 3 hình mới và phần chữ cập nhật ở Bảng 2.4, mục 2.3.1, 2.3.3 mà không làm hỏng bìa, mục lục, danh mục hình/bảng hay bố cục các trang khác.
  - `docs/bao-cao/BaoCao_TongKet_AutoGarage.pdf` được cập nhật tương ứng từ `.docx` (hoặc tái tạo chuẩn khớp nội dung `.docx`).
  - _Kiểm chứng_: Kiểm tra kích thước/timestamp `.docx` & `.pdf` và xác nhận text/ảnh trong file.

- **AC-5 (Không chạm code ứng dụng)**:
  - `git status --short` chỉ ghi nhận thay đổi trong `AutoGarage/docs/`.

## 3. Danh Sách File Mục Tiêu

| File | Vùng / Thành phần | Thay đổi |
|---|---|---|
| `docs/bao-cao/img/h3-dang-nhap.png` | Toàn bộ ảnh (300 DPI) | Vẽ lại sơ đồ tuần tự 4 cột theo 2 pha OIDC tin cậy 1 chiều + JWKS/RS256 |
| `docs/bao-cao/img/kien-truc.png` | Toàn bộ ảnh (300 DPI) | Cập nhật kết nối `Giao diện web ⇄ Keycloak` và mũi tên 1 chiều nét đứt `Backend --> Keycloak` (JWKS) |
| `docs/bao-cao/img/erd-chen-tong-quan.png` | Toàn bộ ảnh (300 DPI) | Vẽ lại bố cục ERD Chen 4 cụm thoáng, elip mép ngoài, nhãn có đệm nền |
| `docs/bao-cao/BaoCao_TongKet_AutoGarage.md` | L272–281, L352–362, L373–385 | Đồng bộ mô tả Bảng 2.4 (UC01), mục 2.3.1 và mục 2.3.3 theo luồng Keycloak mới |
| `docs/bao-cao/BaoCao_TongKet_AutoGarage.docx` | Hình 2.9, 2.11, 2.12 & đoạn tương ứng | Cập nhật media ảnh và nội dung XML các đoạn sửa |
| `docs/bao-cao/BaoCao_TongKet_AutoGarage.pdf` | Toàn file | Xuất lại bản PDF khớp bản `.docx` mới nhất |

## 4. Hợp Đồng Kỹ Thuật

- **Công cụ thực thi**: Python (`py`) với `matplotlib 3.10.9`, `Pillow 12.3.0`, `python-docx 1.2.0` (script đặt trong thư mục scratch của hội thoại).
- **Bảng màu & Kiểu vẽ chuẩn báo cáo**:
  - Thực thể Chen: hình chữ nhật nền `#e8f1fb`, viền `#1e3a5f` (`1.6px`), chữ in hoa đậm; hình thoi quan hệ nền `#fef9e7`, viền `#5c4d1f`; elip khóa nền `#ffffff`, viền `#334155`, nhãn khóa gạch chân.
  - Thứ tự cột Hình 2.11: `Trình duyệt` (`#eff6ff`) → `Keycloak (IdP)` (`#f3e8ff`) → `Backend (Resource Server)` (`#ecfdf5`) → `MySQL` (`#fff7ed`).
  - Chia 2 khối nhóm nền nhạt theo pha trên Hình 2.11: Pha 1 *(Xác thực trực tiếp tại Keycloak — mật khẩu không đi qua Backend)*, Pha 2 *(Gọi API tài nguyên, tải JWKS 1 chiều & kiểm tra quyền trên MySQL)* kèm hộp ghi chú về cookie phiên `HttpOnly, SameSite=Strict`.
  - Mọi mũi tên giữa `Backend` và `Keycloak` đều là **1 chiều từ Backend → Keycloak** (tải JWKS `/certs`); **Keycloak không có mũi tên sang Backend**.
- **Bố cục 4 cụm Hình 2.12 (ERD Chen tổng quan)**:
  - **Cụm Trái (Tài khoản & Chủ xe)**: `NHÂN VIÊN`, `NGƯỜI DÙNG`, `KHÁCH HÀNG`, `PHƯƠNG TIỆN` (các elip khóa hướng về phía trái ngoài khung).
  - **Cụm Giữa-Trên (Đặt lịch & Báo giá)**: `LỊCH HẸN`, `DỊCH VỤ`, `CÔNG VIỆC`, `HẠNG MỤC BÁO GIÁ`, `BÁO GIÁ`.
  - **Cụm Giữa-Dưới (Vận hành sửa chữa & Tài chính)**: `PHIẾU SỬA CHỮA` (trung tâm), `KHOANG SỬA CHỮA`, `HÓA ĐƠN`, `THANH TOÁN`, `BẢO HÀNH` (elip hướng xuống dưới hoặc ra mép trống).
  - **Cụm Phải (Kho & Nhà cung cấp)**: `PHỤ TÙNG`, `CHỨNG TỪ KHO`, `NHÀ CUNG CẤP` (elip hướng về phía phải ngoài khung).
  - Cạnh nối dùng đoạn thẳng trực giao hoặc xiên ngắn có khoảng thoáng, gắn nhãn bản số bằng `bbox=dict(facecolor='white', edgecolor='none', pad=1.8)` để tách biệt hoàn toàn khỏi nét vẽ.

## 5. Checklist Thực Thi

- [x] **Step 1: Vẽ lại Hình 2.11 (`h3-dang-nhap.png`) và Hình 2.9 (`kien-truc.png`) bằng script Python 300 DPI, kiểm tra trực quan từng chữ và mũi tên** _(AC-1)_
- [x] **Step 2: Vẽ lại Hình 2.12 (`erd-chen-tong-quan.drawio` & `erd-chen-tong-quan.png`) với bố cục thoáng chuẩn Draw.io màu mặc định, bản số to rõ, kiểm tra trực quan 0 cắt đè** _(AC-3)_
- [x] **Step 3: Cập nhật chữ Bảng 2.4, mục 2.3.1, mục 2.3.3 trong `BaoCao_TongKet_AutoGarage.md`, cập nhật `.docx` & `.pdf` và xác minh không chạm code ứng dụng** _(AC-2, AC-4, AC-5)_

<!-- Mục 6 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
