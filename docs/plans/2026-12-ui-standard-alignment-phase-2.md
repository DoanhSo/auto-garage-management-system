# Kế Hoạch Kiểm Tra Và Điều Chỉnh Giao Diện AutoGarage Theo Chuẩn UI Mới (Đợt 2 — 16 Màn Quản Trị Còn Lại)

> **Mã plan**: `ui-standard-alignment-phase-2`
> **Chế độ**: `PLAN:` (tuân thủ `AGENTS.md`, `docs/CODING_GUIDELINES.md`, `docs/UI_DESIGN_GUIDELINES.md` và chuẩn UI toàn cục `ui-guidelines.md`).
> **Kế thừa từ**: `plans/2026-12-ui-standard-alignment-phase-1.md` (đã chuẩn hóa `tokens.css`, `ThemeProvider`, `AppShell`, `TableSkeleton`, `MetricGrid` compact và 5 màn nghiệp vụ cốt lõi).

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Hiện trạng (đã khảo sát 16 màn quản trị còn lại)
- **Cụm Tài chính & Bảo hành (4 màn):**
  - `DebtLedgerPage.tsx`: còn `eyebrow`, `<Loading />`, 12 mã màu hex cứng (`L192–671`), 1 inline `background: 'white'`.
  - `PaymentsPage.tsx`: còn `eyebrow`, `<Loading />`, 14 mã màu hex cứng (`L187–488`), 1 inline `background: 'white'`, chưa đồng bộ filter lên URL.
  - `WarrantiesPage.tsx`: còn `eyebrow`, `<Loading />` ở bảng.
  - `PayrollPage.tsx` + `PayrollManagerView.tsx` + `SalaryCoefficientManager.tsx`: còn `eyebrow`, `<Loading />` ở bảng (`PayrollManagerView.tsx:426`, `SalaryCoefficientManager.tsx:104`).
- **Cụm Kho & Danh mục (5 màn):**
  - `PartsPage.tsx`: còn `eyebrow`, `<Loading />`, 12 mã hex cứng (`L225–578`), 2 inline `background: 'white'`/`'#fff'`, chưa đồng bộ filter lên URL.
  - `InventoryDocumentsPage.tsx`: còn `eyebrow`, `<Loading />`, 27 mã hex cứng (`L355–1264`), 1 inline white.
  - `StockReconciliationPage.tsx`: còn `eyebrow`, `<Loading />`, 14 mã hex cứng (`L68–364`), 2 inline white.
  - `SuppliersPage.tsx`: còn `eyebrow`, `<Loading />`, 6 mã hex cứng (`L191–482`), 1 inline white.
  - `ServicesPage.tsx`: còn `eyebrow`, `<Loading />`.
- **Cụm Khách hàng, Xe, Nhân sự & Hệ thống (7 màn):**
  - `CustomersPage.tsx`, `VehiclesPage.tsx`: còn `eyebrow`, `<Loading />`.
  - `StaffPage.tsx` + `EmployeeDirectory.tsx`: còn `eyebrow`, `<Loading />` (`EmployeeDirectory.tsx:256`).
  - `UsersPage.tsx`, `AuditPage.tsx`, `ReportsPage.tsx`: còn `eyebrow`, `<Loading />` ở vùng bảng/dữ liệu.
  - `NotificationsPage.tsx`: còn `<Loading />` ở bảng thông báo.
- **`frontend/src/styles.css` (vùng 2500–4410):** còn ~15 dòng màu nền `#fff`/`#fff8e6`/`#fff4e0` và màu chữ `#0f172a`/`#172338`/`#253f61`/`#334155` ở các khối notification, account-profile, customer, payroll, audit, attachment/timeslot cần chuyển sang token để Dark mode đồng nhất.

### 1.2. Mục tiêu
- Đưa toàn bộ 16 màn quản trị còn lại đạt chuẩn UI mới giống Đợt 1: 0 mã màu hex cứng & 0 inline `background: 'white'` trong `.tsx`, dùng `TableSkeleton` thay `<Loading />` ở vùng bảng, bỏ `eyebrow` & `description` lặp lại tiêu đề trên `PageHeader`, căn phải `.num-col` (`meta: { align: 'right' }`) cho cột tiền/số lượng/tồn kho, đủ 3 trạng thái `TableSkeleton` / `QueryError` / `Empty`, đồng bộ filter lên URL ở các màn danh sách trọng yếu (`PaymentsPage`, `PartsPage`, `SuppliersPage`).
- Hoàn thiện các vùng CSS đặc thù còn lại trong `styles.css` (`notification-*`, `account-profile-banner`, `code-tag`, `plate-badge`, `customer-card-details`, `timeslot-picker`, `attachment-thumb`, `compare-block`, `payroll-*`, `audit-*`) để Dark mode hiển thị đồng bộ trên toàn bộ 21 màn quản trị.

### 1.3. Ngoài phạm vi
- Nhóm Public Landing (`HomePage.tsx`, `home.css`) và nhóm Auth (`LoginPage`, `RegistrationPage`, `AccountPage`, `auth.css`) — chuyển sang Đợt 3 nếu cần.
- Không thay đổi API backend, hợp đồng DTO hay logic nghiệp vụ.

## 2. Tiêu Chí Chấp Nhận (Acceptance Criteria)

- **AC-1 (0 màu hex cứng & 0 inline white trên 16 màn quản trị)**: Toàn bộ 16 màn quản trị (và các component con trong `billing`, `inventory`, `warranty`, `payroll`, `catalog`, `customer`, `vehicle`, `staff`, `identity`, `notification`, `audit`, `reporting`) có **0** mã màu hex cứng (`#[0-9a-fA-F]{3,6}`) và **0** `background: 'white'`/`'#fff'` inline; thay bằng class semantic (`.text-primary`, `.text-success`, `.text-danger`, `.text-warning`, `.text-muted`, `.bg-*-soft`) và CSS vars (`var(--surface)`, `var(--surface-muted)`, `var(--border)`, `var(--border-light)`). _Kiểm chứng_: grep trên 12 thư mục feature trả về 0 kết quả.
- **AC-2 (Cụm Tài chính & Bảo hành — 4 màn)**: `DebtLedgerPage`, `PaymentsPage`, `WarrantiesPage`, `PayrollPage` (+ `PayrollManagerView`, `SalaryCoefficientManager`) bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton` khi tải bảng, căn phải `.num-col` cho các cột tiền/công nợ/hệ số, giữ dữ liệu cũ khi `isFetching` (`busy`), đủ `QueryError` + `Empty`; `PaymentsPage` đồng bộ filter/search/page lên URL. _Kiểm chứng_: kiểm tra code + Vitest.
- **AC-3 (Cụm Kho & Danh mục — 5 màn)**: `PartsPage`, `InventoryDocumentsPage`, `StockReconciliationPage`, `SuppliersPage`, `ServicesPage` bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton` khi tải bảng, căn phải `.num-col` cho cột giá/tồn kho/chênh lệch/tổng giá trị, đủ `QueryError` + `Empty`; `PartsPage` và `SuppliersPage` đồng bộ filter/search chính lên URL. _Kiểm chứng_: kiểm tra code + Vitest.
- **AC-4 (Cụm Khách hàng, Xe, Nhân sự & Hệ thống — 7 màn)**: `CustomersPage`, `VehiclesPage`, `StaffPage` (+ `EmployeeDirectory`), `UsersPage`, `NotificationsPage`, `AuditPage`, `ReportsPage` bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton` khi tải bảng, căn phải `.num-col` cho cột số/tiền/công nợ/km, đủ `QueryError` + `Empty`. _Kiểm chứng_: kiểm tra code + Vitest.
- **AC-5 (Đồng bộ Dark mode trong `styles.css`)**: Các khối CSS của 16 màn trên (`notification-*`, `account-profile-banner`, `code-tag`, `plate-badge`, `customer-card-details`, `timeslot-picker`, `attachment-thumb`, `compare-block`, `payroll-*`, `audit-*`) chuyển từ mã màu cứng sang token trong `tokens.css`, đảm bảo tương phản ≥ 4.5:1 ở cả Light & Dark mode. _Kiểm chứng_: grep `background:\s*(#fff|#ffffff|white)` trong `styles.css` (trừ `.vietqr-image` giữ nền trắng để quét QR) trả về 0.
- **AC-6 (Build & Test xanh)**: `npm run build` (`tsc -b && vite build`) và `npx vitest run --maxWorkers=4` tại `AutoGarage/frontend` pass 100%.

## 3. Danh Sách File Mục Tiêu

| File | Vùng / Hiện trạng | Thay đổi |
|---|---|---|
| `frontend/src/features/billing/pages/DebtLedgerPage.tsx` | 746L · 12 hex, 1 inline white | Dẹp hex cứng & inline white, bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col` |
| `frontend/src/features/billing/pages/PaymentsPage.tsx` | 672L · 14 hex, 1 inline white | Dẹp hex cứng & inline white, bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col`, đồng bộ filter lên URL |
| `frontend/src/features/warranty/pages/WarrantiesPage.tsx` | 584L | Bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton` ở bảng, căn phải `.num-col` nếu có cột số/km |
| `frontend/src/features/payroll/pages/PayrollPage.tsx` & `components/PayrollManagerView.tsx`, `SalaryCoefficientManager.tsx` | `PayrollManagerView:426`, `SalaryCoefficientManager:104` | Bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col` cho cột tiền/hệ số |
| `frontend/src/features/inventory/pages/PartsPage.tsx` | 939L · 12 hex, 2 inline white | Dẹp hex cứng & inline white, bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col`, đồng bộ filter lên URL |
| `frontend/src/features/inventory/pages/InventoryDocumentsPage.tsx` | 1309L · 27 hex, 1 inline white | Dẹp 27 hex cứng & inline white, bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col` |
| `frontend/src/features/inventory/pages/StockReconciliationPage.tsx` | 384L · 14 hex, 2 inline white | Dẹp 14 hex cứng & inline white, bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col` |
| `frontend/src/features/inventory/pages/SuppliersPage.tsx` | 755L · 6 hex, 1 inline white | Dẹp 6 hex cứng & inline white, bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col`, đồng bộ filter lên URL |
| `frontend/src/features/catalog/pages/ServicesPage.tsx` | 343L | Bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col` cho cột đơn giá |
| `frontend/src/features/customer/pages/CustomersPage.tsx` | 361L | Bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col` nếu có cột hạn mức/công nợ |
| `frontend/src/features/vehicle/pages/VehiclesPage.tsx` | 404L | Bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton`, căn phải `.num-col` cho cột ODO |
| `frontend/src/features/staff/pages/StaffPage.tsx` & `components/EmployeeDirectory.tsx` | `EmployeeDirectory:256` | Bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton` |
| `frontend/src/features/identity/pages/UsersPage.tsx` | 318L | Bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton` ở bảng |
| `frontend/src/features/notification/pages/NotificationsPage.tsx` | 346L | Dùng `TableSkeleton` ở bảng thông báo |
| `frontend/src/features/audit/pages/AuditPage.tsx` | 383L | Bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton` ở bảng |
| `frontend/src/features/reporting/pages/ReportsPage.tsx` | 885L | Bỏ `eyebrow`/mô tả lặp, dùng `TableSkeleton` ở các vùng bảng báo cáo, căn phải `.num-col` |
| `frontend/src/styles.css` | Vùng L2500–4410 (~15 dòng màu cứng) | Chuyển các bề mặt/chữ còn cứng sang `tokens.css` (giữ `.vietqr-image { background: #fff }` để quét QR) |

## 4. Hợp Đồng Kỹ Thuật

- Tái sử dụng toàn bộ hợp đồng từ Đợt 1: `tokens.css`, `TableSkeleton`, `DataTable` (`loading`, `busy`, `meta: { align: 'right' }`), `PageHeader` (`description?: string`), `useTableSearchParams`, utility classes `.text-primary`, `.text-success`, `.text-danger`, `.text-warning`, `.text-muted`, `.bg-primary-soft`, `.bg-success-soft`, `.bg-danger-soft`, `.bg-warning-soft`, `.num-col`.
- Không đổi `background: #fff` trên `.vietqr-image` vì camera ngân hàng yêu cầu vùng nền trắng tương phản cao khi quét QR trong Dark mode.

## 5. Checklist Thực Thi

- [x] **Step 1: Chuẩn hóa Cụm Tài chính & Bảo hành (`DebtLedgerPage`, `PaymentsPage`, `WarrantiesPage`, `PayrollPage` + subcomponents)** _(AC-1, AC-2)_
- [x] **Step 2: Chuẩn hóa `PartsPage` và `InventoryDocumentsPage` (dẹp 39 mã hex cứng + `TableSkeleton` + URL state)** _(AC-1, AC-3)_
- [x] **Step 3: Chuẩn hóa `StockReconciliationPage`, `SuppliersPage` và `ServicesPage`** _(AC-1, AC-3)_
- [x] **Step 4: Chuẩn hóa `CustomersPage`, `VehiclesPage`, `StaffPage` (+ `EmployeeDirectory`) và `UsersPage`** _(AC-1, AC-4)_
- [x] **Step 5: Chuẩn hóa `NotificationsPage`, `AuditPage` và `ReportsPage`** _(AC-1, AC-4)_
- [x] **Step 6: Hoàn thiện Dark mode tokens cho các khối CSS còn lại trong `styles.css` (vùng 2500–4410)** _(AC-5)_
- [x] **Step 7: Grep kiểm chứng 0 hex cứng, chạy `npm run build` & `npx vitest run --maxWorkers=4` và cập nhật `CURRENT_PLAN.md`** _(AC-6, tất cả AC)_

<!-- Mục 6 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
