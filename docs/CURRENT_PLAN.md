# Kế Hoạch Kiểm Tra Và Điều Chỉnh Giao Diện AutoGarage Theo Chuẩn UI Mới (Đợt 3 — Auth & Trang Chủ Landing)

> **Mã plan**: `ui-standard-alignment-phase-3`
> **Chế độ**: `PLAN:` (tuân thủ `AGENTS.md`, `docs/CODING_GUIDELINES.md`, `docs/UI_DESIGN_GUIDELINES.md` và chuẩn UI toàn cục `ui-guidelines.md`).
> **Kế thừa từ**: `plans/2026-12-ui-standard-alignment-phase-1.md` và `plans/2026-12-ui-standard-alignment-phase-2.md` (đã chuẩn hóa toàn bộ 21 màn quản trị và hệ token Light/Dark).

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Hiện trạng
- `frontend/src/features/auth/auth.css` (486 dòng): khai báo `--auth-*` bằng 14 mã màu hex cứng chỉ hỗ trợ Light mode, chưa nối về `tokens.css` và chưa có `@media (prefers-reduced-motion: reduce)`.
- `frontend/src/features/auth/components/AuthLayout.tsx` (73 dòng): header chưa có nút chuyển Light/Dark. Cần đọc theme an toàn qua helper không throw để không ảnh hưởng unit test render `LoginPage`/`RegistrationPage` độc lập ngoài `ThemeProvider`.
- `frontend/src/features/auth/pages/AccountPage.tsx` (134 dòng): còn `eyebrow="KHÔNG GIAN CÁ NHÂN"` và mô tả lặp trên `PageHeader` (`L27–31`).
- `frontend/src/styles/home.css` (709 dòng): khai báo `--home-*` bằng 21 mã màu hex cứng chỉ hỗ trợ Light mode, `.home-header` dùng nền `rgb(255 255 255 / 0.92)` cứng.
- `frontend/src/features/home/components/HomeHeader.tsx` (74 dòng) & `HomeFooter.tsx` (38 dòng): `HomeHeader` chưa có nút chuyển Light/Dark; `HomeFooter.tsx` còn 1 mã hex cứng; cần rà soát lại `alt` ảnh và `aria-label` trên toàn bộ `features/home/components/*` theo chuẩn **Site**.

### 1.2. Mục tiêu
- Đồng bộ nhóm Auth (`LoginPage`, `RegistrationPage`, `AccountPage`, `AuthLayout`, `auth.css`) với hệ token Light/Dark từ `tokens.css`, có nút chuyển Light/Dark trên `AuthLayout`, hỗ trợ `prefers-reduced-motion`, bỏ `eyebrow`/mô tả lặp ở `AccountPage`.
- Đồng bộ Trang chủ Landing (`HomePage`, `HomeHeader`, `HomeFooter`, `home.css` và các section) với Light/Dark mode, có nút chuyển Light/Dark trên `HomeHeader`, giữ tương phản ≥ 4.5:1 trên cả hai chế độ (và giữ chữ trắng tương phản trên vùng hero/overlay ảnh tối), kiểm tra `alt` ảnh và responsive ở 375px / zoom 200%.

### 1.3. Ngoài phạm vi
- 21 màn quản trị (đã hoàn thành ở Đợt 1 & Đợt 2).
- Không thay đổi API backend, cấu trúc route hay luồng xác thực Keycloak.

## 2. Tiêu Chí Chấp Nhận (Acceptance Criteria)

- **AC-1 (Token Light/Dark & A11y cho Auth)**: `auth.css` nối toàn bộ `--auth-*` về biến trong `tokens.css` (`var(--bg)`, `var(--surface)`, `var(--text)`, `var(--text-muted)`, `var(--border)`, `var(--border-strong)`, `var(--primary)`, `var(--primary-bg)`), chuyển các màu nền/chữ cứng còn lại trong `auth.css` sang token để Dark mode đạt tương phản ≥ 4.5:1 và bổ sung `@media (prefers-reduced-motion: reduce)`. `AuthLayout.tsx` có nút chuyển Light/Dark (dùng `useOptionalTheme()` để không throw khi render ngoài `ThemeProvider`). _Kiểm chứng_: `RegistrationPage.test.tsx` và `workflows.test.tsx` pass 100%.
- **AC-2 (`AccountPage` đồng bộ chuẩn App)**: Bỏ `eyebrow` và mô tả lặp trên `PageHeader` của `AccountPage.tsx` (`L27–31`). _Kiểm chứng_: kiểm tra code.
- **AC-3 (Token Light/Dark cho Landing `HomePage` & `home.css`)**: `home.css` nối `--home-*` về `tokens.css`, cập nhật `.home-header` và các bề mặt cứng còn lại sang token để hiển thị sạch ở cả Light và Dark mode; dẹp mã hex cứng trong `HomeFooter.tsx`; `HomeHeader.tsx` có nút chuyển Light/Dark. _Kiểm chứng_: grep hex cứng trong `features/home/**/*.tsx` trả về 0.
- **AC-4 (Chuẩn Site & A11y cho Landing)**: Mọi ảnh trong `HomePage` (`HomeImage` và các section) có `alt` phù hợp; không có nút chỉ có icon thiếu `aria-label`; không cuộn ngang ở 375px. _Kiểm chứng_: kiểm tra code các component trong `features/home/components/`.
- **AC-5 (Build & Test xanh)**: `npm run build` (`tsc -b && vite build`) và `npx vitest run --maxWorkers=4` tại `AutoGarage/frontend` pass 100%.

## 3. Danh Sách File Mục Tiêu

| File | Vùng dòng | Thay đổi |
|---|---|---|
| `frontend/src/app/providers/ThemeProvider.tsx` | Hook export | Bổ sung `useOptionalTheme()` trả về `null` khi ngoài `ThemeProvider` |
| `frontend/src/features/auth/auth.css` | 1–486 | Nối `--auth-*` về `tokens.css`, chuyển màu cứng còn lại sang token, bổ sung `@media (prefers-reduced-motion: reduce)` |
| `frontend/src/features/auth/components/AuthLayout.tsx` | 1–73 | Thêm nút chuyển Light/Dark trên header qua `useOptionalTheme()` |
| `frontend/src/features/auth/pages/AccountPage.tsx` | 27–31 | Bỏ `eyebrow` và `description` lặp trên `PageHeader` |
| `frontend/src/styles/home.css` | 1–709 | Nối `--home-*` về `tokens.css`, chuyển `.home-header` và các bề mặt/chữ cứng sang token cho Light/Dark mode |
| `frontend/src/features/home/components/HomeHeader.tsx` | 1–74 | Thêm nút chuyển Light/Dark qua `useOptionalTheme()` |
| `frontend/src/features/home/components/HomeFooter.tsx` | 1–38 | Dẹp 1 mã hex cứng sang token CSS |

## 4. Hợp Đồng Kỹ Thuật

- `export function useOptionalTheme(): ThemeContextValue | null` trong `ThemeProvider.tsx`.
- Tái sử dụng token từ `frontend/src/styles/tokens.css`, đảm bảo vùng ảnh tối/hero overlay giữ chữ trắng tương phản cao ở cả Light lẫn Dark mode.

## 5. Checklist Thực Thi

- [x] **Step 1: Bổ sung `useOptionalTheme()` trong `ThemeProvider.tsx` và chuẩn hóa `AuthLayout.tsx`, `AccountPage.tsx`, `auth.css`** _(AC-1, AC-2)_
- [x] **Step 2: Chuẩn hóa `HomeHeader.tsx`, `HomeFooter.tsx`, rà soát `features/home/components/*` và cập nhật `styles/home.css` theo Light/Dark tokens** _(AC-3, AC-4)_
- [x] **Step 3: Grep kiểm chứng 0 hex cứng trong `features/auth` & `features/home`, chạy `npm run build` & `npx vitest run --maxWorkers=4`, cập nhật `CURRENT_PLAN.md`** _(AC-5, tất cả AC)_

<!-- Mục 6 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
