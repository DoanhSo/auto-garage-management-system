# Kế Hoạch Kiểm Tra Và Điều Chỉnh Giao Diện AutoGarage Theo Chuẩn UI Mới (Đợt 1)

> **Mã plan**: `ui-standard-alignment-phase-1`
> **Chế độ**: `PLAN:` (tuân thủ `AGENTS.md`, `docs/CODING_GUIDELINES.md`, `docs/UI_DESIGN_GUIDELINES.md` và chuẩn UI toàn cục `ui-guidelines.md`).

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Hiện trạng
- `frontend/src/styles.css:3–17`: `:root` mới chỉ có 5 biến (`--primary`, `--border`, `--muted`, `--danger`, `--sidebar`), chưa có hệ token màu semantic đầy đủ, chưa có Dark mode, chưa có biến co giãn chiều cao control (`--control-h`) cho laptop màn thấp (~700px), chưa có `@media (pointer: coarse)` cho cảm ứng, và thiếu `textarea:focus-visible` (`styles.css:79–84`).
- `frontend/src/app/layouts/AppShell.tsx:24, 110–167`: lặp nút "Trang chủ" (cả chân sidebar lẫn topbar), lặp tên người dùng (sidebar footer và `header-user-pill`), có pill `Ca sáng / Ca chiều` tính cứng theo giờ máy thay vì dữ liệu ca thật.
- `frontend/src/shared/components/ui.tsx:132–160`: `PageHeader` bắt buộc `description: string` (dẫn tới nhiều màn lặp lại tiêu đề) và có `eyebrow` chữ in hoa giãn cách; `Loading` chỉ có spinner, chưa có `TableSkeleton`.
- `frontend/src/shared/components/MetricGrid.tsx:13–32` và `styles.css:1719–1775, 2449, 2856`: thẻ thống kê chiếm nhiều chiều cao trên laptop màn thấp.
- 5 màn nghiệp vụ cốt lõi (`RepairOrdersPage.tsx`, `BookingsPage.tsx`, `EstimatesPage.tsx`, `InvoicesPage.tsx`, `SchedulingPage.tsx`): đều dùng `<Loading />` spinner thay vì `TableSkeleton`; `EstimatesPage.tsx` chưa đồng bộ bộ lọc/phân trang lên URL; `InvoicesPage.tsx` còn 13 mã màu hex cứng inline (`L289–655`).
- `docs/UI_DESIGN_GUIDELINES.md`: chưa đồng bộ chuẩn UI mới (Light/Dark mode, token semantic, mật độ theo chiều cao, `pointer: coarse`, `TableSkeleton`, chống AI slop).

### 1.2. Mục tiêu
- Chuẩn hóa toàn bộ lớp nền tảng giao diện (`src/styles/tokens.css`, `ThemeProvider`, `styles.css`, `AppShell`, `ui.tsx`, `DataTable`, `MetricGrid`) theo chuẩn UI mới: hỗ trợ Light + Dark mode thật (WCAG 4.5:1), mật độ co theo chiều cao viewport, vùng bấm cảm ứng ≥ 44px, đủ 3 trạng thái tải (Skeleton) / lỗi (Thử lại) / rỗng (hướng dẫn hành động tiếp theo), tối giản khung chrome.
- Rà soát và điều chỉnh 5 màn nghiệp vụ cốt lõi: Lệnh sửa chữa (`RepairOrdersPage`), Tiếp nhận & Lịch hẹn (`BookingsPage`), Báo giá (`EstimatesPage`), Hóa đơn (`InvoicesPage`), Lịch & Ca làm việc (`SchedulingPage`).
- Đồng bộ tài liệu `docs/UI_DESIGN_GUIDELINES.md`.

### 1.3. Ngoài phạm vi
- 16 màn quản trị còn lại, trang chủ landing (`HomePage`) và nhóm `Auth` (chuyển sang Đợt 2: `ui-standard-alignment-phase-2`).
- Không thay đổi backend, API contract hay logic nghiệp vụ.
- Không tách toàn bộ `styles.css` thành nhiều module CSS (chỉ tách `src/styles/tokens.css`).
- Không xây dựng nhiều bộ theme/accent kiểu `classic/clear/modern` (chỉ 1 cặp Light/Dark chuẩn nhận diện AutoGarage).

## 2. Tiêu Chí Chấp Nhận (Acceptance Criteria)

- **AC-1 (Token màu semantic & Dark mode thật)**: `frontend/src/styles/tokens.css` khai báo đầy đủ token Light (`:root`) và Dark (`[data-theme='dark']` / `.dark`): `--bg`, `--surface`, `--surface-muted`, `--sidebar-bg`, `--text`, `--text-muted`, `--border`, `--border-strong`, `--primary`, `--primary-hover`, `--primary-bg`, `--success`/`--warning`/`--danger`/`--info` + `-bg`, `--focus-ring`. Tương phản ≥ 4.5:1 cho chữ thường và ≥ 3:1 cho chữ lớn/icon ở cả 2 chế độ. Có nút chuyển Light/Dark trên topbar `AppShell`, lưu `localStorage` (`autogarage.theme`), tôn trọng `prefers-color-scheme` lần đầu và có inline script nhỏ trong `frontend/index.html` chống nháy trắng khi reload. _Kiểm chứng_: unit test `ThemeProvider` + kiểm tra trực quan Light/Dark.
- **AC-2 (Mật độ theo chiều cao, cảm ứng & A11y)**: `tokens.css` định nghĩa `--control-h` (36px → 32px ở `@media (max-height: 760px)`), `--control-h-sm`, `--control-h-xs`, `--form-gap`, `--field-gap`, `--block-pad`. Trên `@media (pointer: coarse)` vùng bấm tối thiểu ≥ 44px. `styles.css` bổ sung `textarea:focus-visible` đồng bộ với `input`/`select`, giữ nguyên `prefers-reduced-motion: reduce`. _Kiểm chứng_: kiểm tra CSS + test ở viewport 1366×700, 375px và zoom 200%.
- **AC-3 (AppShell & PageHeader tối giản)**: `AppShell.tsx` bỏ nút "Trang chủ" trùng trên topbar (giữ ở brand logo & chân sidebar), bỏ pill `Ca sáng / Ca chiều` giả lập (`L24`, `L143–145`), bỏ `header-user-pill` lặp tên user trên topbar (giữ thông tin user ở sidebar footer); topbar phải chỉ còn nút chuyển Light/Dark, `NotificationPopover` và nút Đăng xuất. `PageHeader` trong `ui.tsx` đổi `description?: string` (optional) và bỏ/không bắt buộc `eyebrow`. _Kiểm chứng_: Vitest `AppShell` / `navItems.test.ts` + kiểm tra giao diện.
- **AC-4 (TableSkeleton & MetricGrid compact)**: Thêm `TableSkeleton` trong `shared/components/ui.tsx` (hoặc `DataTable.tsx`) hỗ trợ cấu hình `columns`/`rows` với hiệu ứng shimmer tôn trọng `prefers-reduced-motion`. Thu gọn `MetricGrid` (`MetricGrid.tsx` + `styles.css`) thành dải chỉ số mỏng (`compact strip`) để bảng dữ liệu hiển thị ngay trong khung nhìn laptop ~700px. _Kiểm chứng_: render test + kiểm tra trực quan.
- **AC-5 (5 màn cốt lõi: 3 trạng thái & URL có nghĩa)**: `RepairOrdersPage`, `BookingsPage`, `EstimatesPage`, `InvoicesPage`, `SchedulingPage` đều dùng `TableSkeleton` khi tải lần đầu, giữ dữ liệu cũ (`busy`) khi đổi trang/lọc, có `QueryError` + nút Thử lại, có `Empty` + hành động tiếp theo; `EstimatesPage` đồng bộ filter/search/page/size lên URL (`useTableSearchParams` hoặc `useSearchParams`); cột tiền/số lượng căn phải và dùng `tabular-nums`. _Kiểm chứng_: Vitest + kiểm tra URL reload/Back trên trình duyệt.
- **AC-6 (Dẹp mã hex cứng & AI slop ở 5 màn cốt lõi)**: 0 mã màu hex cứng inline trong `InvoicesPage.tsx` (`L289–655`) và các component thuộc 5 phân hệ cốt lõi; bỏ `description` lặp tiêu đề trên `PageHeader` của 5 màn; dẹp lồng card trong card thừa. _Kiểm chứng_: grep `#[0-9a-fA-F]{3,6}` trong 5 màn mục tiêu trả về 0.
- **AC-7 (Cập nhật tài liệu chuẩn UI)**: `docs/UI_DESIGN_GUIDELINES.md` phản ánh đầy đủ hệ token Light/Dark (`tokens.css`), mật độ theo chiều cao, `pointer: coarse`, `TableSkeleton`, tối giản `AppShell`/`PageHeader` và checklist chống AI slop. _Kiểm chứng_: đối chiếu nội dung file.
- **AC-8 (Build & Test xanh)**: `npm run test` và `npm run build` tại `AutoGarage/frontend` pass 100% không lỗi TypeScript/test.

## 3. Danh Sách File Mục Tiêu

| File | Vùng dòng | Thay đổi |
|---|---|---|
| `frontend/index.html` | 1–16 | Thêm inline script đọc `localStorage('autogarage.theme')` / `prefers-color-scheme` gắn `data-theme` trước khi render React để tránh FOUC |
| `frontend/src/styles/tokens.css` | _(mới)_ | Hệ token Light & Dark, biến mật độ `--control-h*` / `--form-gap` / `--field-gap` / `--block-pad`, media query `@media (max-height: 760px)` và `@media (pointer: coarse)` |
| `frontend/src/styles.css` | 1–25, 74–88, 128–235, 389–675, 1087–1375, 1719–1775, 2314–2910 | `@import './styles/tokens.css'`, thay màu hex cứng sang CSS vars ở các vùng cốt lõi (layout, button, input, table, modal/sheet, metric-grid, badge, alert), thêm `textarea:focus-visible`, style `.table-skeleton`, thu gọn `.metric-grid` thành compact strip, rút gọn `.app-header` và `.page-header` |
| `frontend/src/app/providers/ThemeProvider.tsx` | _(mới)_ | Cung cấp `useTheme()` (`theme`, `resolvedTheme`, `toggleTheme`, `setTheme`) |
| `frontend/src/app/App.tsx` | 1–30, vùng bọc provider | Bọc `ThemeProvider` quanh ứng dụng |
| `frontend/src/app/layouts/AppShell.tsx` | 1–45, 127–170 | Bỏ `shiftLabel`, bỏ nút "Trang chủ" trùng và `header-user-pill` trên topbar, thêm nút chuyển Light/Dark có `aria-label` + tooltip rõ ràng |
| `frontend/src/shared/components/ui.tsx` | 132–165 | `PageHeader` đổi `description?: string`; bổ sung `TableSkeleton` |
| `frontend/src/shared/components/DataTable.tsx` | 8–75 | Hỗ trợ prop `loading?: boolean` để tự hiển thị `TableSkeleton` khớp số cột; căn phải & `tabular-nums` cho cột số/tiền khi có meta hoặc class chuẩn |
| `frontend/src/shared/components/MetricGrid.tsx` | 1–32 | Hỗ trợ layout dải chỉ số mỏng (`metric-strip`) |
| `frontend/src/features/repair/pages/RepairOrdersPage.tsx` | 114–225 | Bỏ description thừa, dùng `TableSkeleton`, chuẩn hóa 3 trạng thái & căn số |
| `frontend/src/features/reception/pages/BookingsPage.tsx` | 276–410 | Bỏ description thừa, dùng `TableSkeleton`, rà soát 3 trạng thái |
| `frontend/src/features/estimate/pages/EstimatesPage.tsx` | 253–425 | Đồng bộ filter/search/pagination lên URL, dùng `TableSkeleton`, thu gọn `MetricGrid`, bỏ description thừa |
| `frontend/src/features/billing/pages/InvoicesPage.tsx` | 285–410, 433–680, 979 | Thay toàn bộ 13 mã hex cứng sang class/token semantic, dùng `TableSkeleton`, thu gọn `MetricGrid`, bỏ description thừa |
| `frontend/src/features/scheduling/pages/SchedulingPage.tsx` | 708–995 | Dùng `TableSkeleton`, thu gọn `MetricGrid`, bỏ description thừa, kiểm tra 3 trạng thái các tab |
| `docs/UI_DESIGN_GUIDELINES.md` | Toàn file | Cập nhật đồng bộ chuẩn UI mới |
| `frontend/src/app/providers/ThemeProvider.test.tsx`, `SchedulingPage.test.tsx`, `workflows.test.tsx` | _(mới / cập nhật nếu cần)_ | Unit test cho `ThemeProvider` và cập nhật test bị ảnh hưởng bởi `AppShell` |

## 4. Hợp Đồng Kỹ Thuật

- **`ThemeProvider`**:
  - `type ThemeMode = 'light' | 'dark' | 'system'`
  - Storage key: `'autogarage.theme'`
  - Gắn `document.documentElement.dataset.theme = resolvedTheme` và toggle class `.dark`.
- **`PageHeader`**:
  - Props: `{ eyebrow?: string; title: string; description?: string; actions?: ReactNode }`
  - Mặc định không render `<p className="description">` nếu `description` rỗng.
- **`TableSkeleton`**:
  - Props: `{ columns?: number; rows?: number; label?: string }`
  - Dùng `role="status"` + `aria-label`.
- **CSS utility classes mới thay màu inline trong TSX**:
  - `.text-primary`, `.text-success`, `.text-danger`, `.text-warning`, `.text-muted`
  - `.bg-primary-soft`, `.bg-success-soft`, `.bg-danger-soft`, `.bg-warning-soft`
  - `.num-col` (`text-align: right; font-variant-numeric: tabular-nums;`)

## 5. Checklist Thực Thi

- [x] **Step 1: Tạo hệ Design Tokens (`tokens.css`), `ThemeProvider` và chống FOUC (`index.html`)** _(AC-1, AC-2)_
- [x] **Step 2: Cập nhật `styles.css` dùng token Light/Dark, co giãn chiều cao, `pointer: coarse`, `textarea:focus-visible` và utility classes semantic** _(AC-1, AC-2)_
- [x] **Step 3: Tối giản `AppShell`, cập nhật `PageHeader`, thêm `TableSkeleton` vào `ui.tsx`/`DataTable.tsx` và thu gọn `MetricGrid`** _(AC-3, AC-4)_
- [x] **Step 4: Điều chỉnh `RepairOrdersPage` và `BookingsPage` theo chuẩn mới** _(AC-5, AC-6)_
- [x] **Step 5: Điều chỉnh `EstimatesPage` (thêm URL state), `InvoicesPage` (dẹp 13 hex cứng) và `SchedulingPage`** _(AC-5, AC-6)_
- [x] **Step 6: Cập nhật `docs/UI_DESIGN_GUIDELINES.md` theo chuẩn UI mới** _(AC-7)_
- [x] **Step 7: Viết/cập nhật unit test, chạy `npm run test` & `npm run build` và xác minh Light/Dark + responsive** _(AC-8, tất cả AC)_

<!-- Mục 6 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
