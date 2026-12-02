# Kế Hoạch Viết Báo Cáo Tổng Kết Dự Án AutoGarage

> **Mã plan**: `bao-cao-tong-ket-du-an`
> **Chế độ**: `PLAN:` (tuân thủ `AGENTS.md`). Plan này chỉ tạo tài liệu, **không sửa code ứng dụng**.
> **Kế thừa từ**: báo cáo phân tích thiết kế cũ `docs/bao-cao/BaoCao_PhanTich_ThietKe_AutoGarage.docx` (04/11/2026). Báo cáo mới là bản **tổng kết sau triển khai**, không chép lại phần phân tích.

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Hiện trạng
- Đã có báo cáo phân tích thiết kế (use case, ERD, luồng nghiệp vụ). Chưa có báo cáo tổng kết những gì đã làm được, chưa làm được và hướng phát triển.
- Tài liệu nguồn nằm rải rác:
  - `docs/ARCHITECTURE.md`
  - `docs/ACCEPTANCE_TESTS.md` (T01–T38 ứng với UC01–UC38)
  - `docs/WORK_BREAKDOWN.md`
  - `docs/analysis/*`
  - `docs/erd/*` (có sẵn `svg/`)
  - `docs/REPAIR_ORDER_LIFECYCLE.md`
  - `docs/api/SECURITY.md`
  - `docs/plans/*` (23 plan đã hội tụ)
  - `docs/bugs/*`
- Số liệu đo ngày 24/11/2026. Khi viết phải đo lại (xem AC-4).

| Chỉ số | Giá trị | Cách đo (Git Bash, thư mục `AutoGarage/`) |
|---|---|---|
| Module backend | 18: audit, auth, billing, catalog, common, customer, estimate, identity, inventory, notification, payroll, quality, reception, repair, reporting, scheduling, vehicle, warranty (cộng `shared`) | `ls src/main/java/com/Group13_65CNTT/AutoGarage` |
| File Java chính / test | 458 / 74 | `find src/main -name '*.java'` rồi đếm dòng |
| Số `@Test` | 574. Lần chạy đầy đủ gần nhất: 630/630 qua, tính cả test tham số hóa | `grep -r '@Test' src/test` rồi đếm dòng |
| Controller / endpoint REST | 34 / 195 | grep `@RestController` và các `@...Mapping` |
| Migration Flyway / bảng | 20 (V1–V20) / 35 | `ls src/main/resources/db/migration`, `MigrationSchemaTests` |
| Frontend: file TS/TSX / file test | 211 / 28 | `find frontend/src -name '*.ts*'` |
| Màn hình (route) | khoảng 30: `/login`, `/register`, `reception`, `repair-orders`, `estimates`, `billing/*`, `inventory/*`, `scheduling`, `payroll`, `admin/*`… | grep `path:` trong `frontend/src/app` |
| Vai trò | ADMIN, RECEPTIONIST, TECHNICIAN (MAIN/ASSISTANT), QC, WAREHOUSE_STAFF, CUSTOMER | grep `Role.` trong `src/main/java` |
| Commit | 129, từ 14/10/2026 | `git log --oneline` rồi đếm dòng |

### 1.2. Mục tiêu
- Viết một báo cáo tiếng Việt chi tiết, đọc được độc lập.
- Báo cáo gồm đúng 3 phần người dùng yêu cầu, có bảng, sơ đồ và số liệu thật lấy từ code.

### 1.3. Ngoài phạm vi
- Không sửa code, không chạy lại seed hay sửa dữ liệu, không đổi báo cáo phân tích thiết kế cũ.
- Không viết lại chi tiết use case và ERD, chỉ tóm tắt và tham chiếu.
- Không đưa mật khẩu, `.env`, token hay email thật vào báo cáo.

## 2. Tiêu Chí Chấp Nhận

- **AC-1**: File `docs/bao-cao/BaoCao_TongKet_AutoGarage.md` có đủ 3 phần với các mục con ở mục 4 (Hợp đồng nội dung).
  - _Kiểm chứng_: grep tiêu đề `##`/`###` của file và so với dàn ý.
- **AC-2**: Phần 1 có 1 mục tiêu tổng quan và ít nhất 8 mục tiêu cụ thể. Mỗi mục tiêu cụ thể đo được (có chỉ số hoặc tiêu chí hoàn thành) và được đối chiếu lại ở Phần 3.
  - _Kiểm chứng_: bảng đối chiếu ở mục 3.1 có đủ dòng.
- **AC-3**: Phần 2 có:
  - sơ đồ kiến trúc tổng thể, sơ đồ module, sơ đồ luồng xác thực và vòng đời phiếu sửa chữa (Mermaid hoặc SVG có sẵn);
  - bảng tính năng theo vai trò;
  - bảng công nghệ kèm phiên bản và lý do chọn.
  - _Kiểm chứng_: đếm sơ đồ và bảng; phiên bản khớp `pom.xml`, `frontend/package.json`, `compose.yaml`.
- **AC-4**: Mọi con số được đo lại bằng các lệnh ở bảng 1.1 vào ngày viết; phụ lục ghi lại lệnh đo.
  - _Kiểm chứng_: chạy lại lệnh và so số.
- **AC-5**: Phần 3 tách rõ bốn mục: **Đã làm được**, **Chưa làm được hoặc làm một phần**, **Hạn chế kỹ thuật đã biết**, **Kế hoạch cải thiện**.
  - Kế hoạch chia ngắn hạn, trung hạn, dài hạn; mỗi việc có lý do và mức ưu tiên.
- **AC-6**: Không lộ thông tin nhạy cảm.
  - _Kiểm chứng_: grep `password=`, `secret`, `token`, `@gmail` không ra giá trị thật.
- **AC-7**: Có thêm bản `.docx` và `.pdf` cùng tên trong `docs/bao-cao/`, giữ đúng tiêu đề, bảng và hình.

## 3. Danh Sách File

| File | Thay đổi |
|---|---|
| `docs/bao-cao/BaoCao_TongKet_AutoGarage.md` | **Tạo mới**: bản nguồn của báo cáo |
| `docs/bao-cao/BaoCao_TongKet_AutoGarage.docx`, `.pdf` | **Tạo mới**: bản xuất. Máy chưa có `pandoc`/`soffice`, nên dùng skill `docx` để dựng `.docx` rồi chuyển sang PDF |
| `docs/bao-cao/img/` | **Tạo mới** nếu cần: sơ đồ xuất từ Mermaid, ảnh chụp màn hình |
| Chỉ đọc làm nguồn | `docs/ARCHITECTURE.md`, `docs/ACCEPTANCE_TESTS.md`, `docs/WORK_BREAKDOWN.md`, `docs/analysis/01-mo-ta-bai-toan.md`, `02-nghiep-vu.md`, `06-phat-hien.md`, `docs/erd/README.md`, `docs/erd/svg/*`, `docs/REPAIR_ORDER_LIFECYCLE.md`, `docs/api/SECURITY.md`, `docs/KEYCLOAK_SETUP.md`, `docs/DOCKER.md`, `docs/plans/README.md`, `docs/bugs/README.md`, `pom.xml`, `frontend/package.json`, `compose.yaml`, `frontend/src/app/*` |

## 4. Hợp Đồng Nội Dung (dàn ý bắt buộc)

**Trang đầu**: tên đề tài, nhóm 13 lớp 65CNTT, thành viên (để trống nếu chưa có), ngày, mục lục, danh mục hình và bảng.

### Phần 1. Mục tiêu
- **1.1 Bối cảnh và bài toán**: garage quản lý bằng giấy, Excel, Zalo. Hệ quả: mất dấu xe, báo giá không minh bạch, tồn kho lệch, công nợ khó theo dõi. Nguồn: `analysis/01-mo-ta-bai-toan.md`.
- **1.2 Mục tiêu tổng quan**: một hệ thống web số hóa toàn bộ vòng đời xe tại garage, từ đặt lịch đến bàn giao và hậu mãi, cho 6 nhóm người dùng, chạy được bằng Docker.
- **1.3 Mục tiêu cụ thể**: bảng gồm Mã, Mục tiêu, Chỉ số đo, Use case liên quan.
  - **MT1** Xác thực tập trung, phân quyền theo vai trò và theo đối tượng (UC01–03).
  - **MT2** Quản lý khách hàng, xe, đổi chủ, lịch sử (UC04–05, UC38).
  - **MT3** Đặt lịch, tiếp nhận, điều phối khoang, phân công kỹ thuật viên (UC07–11).
  - **MT4** Chẩn đoán, báo giá, khách duyệt từng hạng mục, báo giá phát sinh (UC12–15).
  - **MT5** Thi công có bấm giờ, kiểm tra chất lượng, làm lại (UC16–19, UC27).
  - **MT6** Kho: nhà cung cấp, nhập, giữ, xuất, trả, điều chỉnh, đối soát (UC20–26).
  - **MT7** Hóa đơn, thu tiền, công nợ, chi nhà cung cấp, bàn giao (UC28–31).
  - **MT8** Bảo hành, chăm sóc khách, nhắc bảo dưỡng (UC32–35).
  - **MT9** Ca làm, chấm công, lương và hoa hồng (UC37, payroll).
  - **MT10** Dashboard, báo cáo, xuất CSV, nhật ký kiểm toán (UC36, audit).
  - **MT11** Phi chức năng: toàn vẹn dữ liệu khi xử lý đồng thời (khóa, `@Version`), kiểm thử tự động, triển khai Docker bằng một lệnh.
- **1.4 Đối tượng sử dụng**: bảng 6 vai trò và việc chính của từng vai trò.

### Phần 2. Mô hình kiến trúc, tính năng, công nghệ
- **2.1 Kiến trúc tổng thể**:
  - Luồng: client React → Nginx frontend → Spring Boot REST `/api/v1` → MySQL.
  - Keycloak (PostgreSQL riêng) cấp JWT RS256.
  - Sơ đồ triển khai Docker Compose: container, cổng, volume, healthcheck.
- **2.2 Kiến trúc backend**:
  - Modular monolith chia theo module nghiệp vụ.
  - Mỗi module 7 tầng: controller, service, impl, repository, entity, dto, mapper.
  - Các module gọi nhau qua `shared/contracts`; có sơ đồ phụ thuộc module.
- **2.3 Kiến trúc frontend**: `features/*`, TanStack Query, zod kiểm tra dữ liệu, component dùng chung, route theo vai trò.
- **2.4 Bảo mật** (có sơ đồ tuần tự):
  - Đăng nhập bằng password grant qua backend.
  - Liên kết tài khoản: `users.identity_id` = `sub`.
  - `AccountTokenValidator` kiểm tra active, `deleted_at`, `auth_version`, vai trò.
  - `@PreAuthorize` trên endpoint.
  - Khách hàng chỉ thấy dữ liệu của mình.
- **2.5 Dữ liệu**:
  - 35 bảng chia nhóm, tham chiếu ERD `docs/erd/svg/00-tong-quan`.
  - Flyway V1–V20.
  - Chiến lược khóa: `payment_code_lock`, `FOR UPDATE`, `@Version`.
  - Outbox thông báo, audit.
- **2.6 Luồng nghiệp vụ chính**: sơ đồ trạng thái vòng đời phiếu sửa chữa và các cổng chặn. Nguồn: `REPAIR_ORDER_LIFECYCLE.md`.
- **2.7 Danh sách tính năng**:
  - Bảng theo module: Tính năng, Vai trò dùng, Màn hình, Trạng thái.
  - Ma trận vai trò × màn hình.
- **2.8 Công nghệ sử dụng**: bảng gồm Tầng, Công nghệ, Phiên bản, Vai trò trong hệ thống, Lý do chọn.
  - **Backend**: Java 21, Spring Boot 4.1.1, Spring Security OAuth2 Resource Server, JPA/Hibernate, Flyway, MapStruct/Lombok.
  - **Dữ liệu và định danh**: MySQL 8.4, Keycloak 26.0 + PostgreSQL 16.
  - **Frontend**: React 19.3, TypeScript 5.9, Vite 8.3, TanStack Query 5, React Router 7, React Hook Form, zod 4.
  - **Kiểm thử**: Vitest 5, JUnit 5/Mockito, MySQL test container.
  - **Triển khai và công cụ**: Docker Compose, Nginx, Git/GitHub.
- **2.9 Quy trình phát triển**:
  - Git và chia việc theo thành viên (`WORK_BREAKDOWN.md`).
  - Quy trình PLAN → CODE → CONVERGE.
  - Hồ sơ lỗi `docs/bugs`, review code.

### Phần 3. Kết quả đạt được
- **3.1 Bảng đối chiếu mục tiêu ↔ kết quả**: MT1–MT11, mức độ (Đạt / Đạt một phần / Chưa đạt), bằng chứng (màn hình, test, plan).
- **3.2 Đã làm được**: theo module, kèm số liệu ở 1.1. Nêu các cải tiến sau phân tích (23 plan), ví dụ: cổng chặn quy trình, khóa sinh mã giao dịch, trạng thái tài khoản, lễ tân tạo/nối tài khoản khách, thông báo, nhật ký kiểm toán. Kèm ảnh chụp các màn chính.
- **3.3 Kết quả kiểm thử**: số test backend/frontend, loại test (đơn vị, tích hợp MySQL, đồng thời), kết quả lần chạy gần nhất, kịch bản nghiệm thu T01–T38.
- **3.4 Chưa làm được hoặc làm một phần**: lấy từ những gì đã biết, xác minh lại khi viết.
  - Chưa bật xác thực email và gửi mail (realm không có SMTP). Khách tự đăng ký không tự nối vào hồ sơ cũ, phải nhờ lễ tân "Nối tài khoản".
  - Chưa tích hợp cổng thanh toán trực tuyến, SMS hay Zalo; thông báo chỉ hiện trong ứng dụng.
  - Thuế VAT chưa thống nhất: dữ liệu mẫu 10%, ứng dụng 0%.
  - Một số giao diện mới chưa kiểm tra trên trình duyệt: cột trạng thái tài khoản, modal tạo/nối tài khoản, chấm công từng dòng, báo giá phía khách.
  - Có thể sót tài khoản Keycloak mồ côi nếu lưu MySQL lỗi sau khi đã tạo trên Keycloak; hiện chỉ ghi log.
  - Chưa có CI/CD, giám sát, sao lưu tự động, HTTPS khi triển khai thật.
  - Test `NotificationConcurrencyTests` thỉnh thoảng chập chờn khi chạy cả bộ.
  - Chưa có ứng dụng di động, chưa hỗ trợ nhiều chi nhánh.
- **3.5 Bài học rút ra**:
  - Snapshot REPEATABLE READ và thứ tự khóa.
  - Tách định danh sang Keycloak.
  - Kiểm thử tích hợp trên MySQL thật thay vì H2.
- **3.6 Kế hoạch cải thiện và phát triển**: bảng gồm Việc, Lý do, Ưu tiên, Thời gian dự kiến.
  - **Ngắn hạn (1–2 tuần)**: sửa VAT, kiểm tra các giao diện còn thiếu, dọn tài khoản Keycloak mồ côi, ổn định test chập chờn.
  - **Trung hạn (1–2 tháng)**: SMTP và xác thực email để tự nối hồ sơ, CI bằng GitHub Actions (Maven + Vitest), sao lưu tự động, HTTPS, nhắc lịch qua email/SMS.
  - **Dài hạn**: thanh toán VNPay/MoMo, ứng dụng di động cho khách và kỹ thuật viên, nhiều chi nhánh, báo cáo nâng cao, giám sát.
- **3.7 Kết luận**.
- **Phụ lục**:
  - Lệnh đo số liệu.
  - Tài khoản demo: chỉ ghi tên đăng nhập, không ghi mật khẩu.
  - Cách chạy Docker.
  - Danh sách plan đã hội tụ.

## 5. Checklist Thực Thi

- [x] **Step 1: Đo lại số liệu** _(AC-4)_
  - _Kết quả_: số liệu khớp bảng 1.1; Vitest 28/28 tệp, 197/197 ca đạt. Không chạy lại được `./mvnw test` vì Docker tắt; báo cáo dùng kết quả 630/630 ngày 11/11/2026 và ghi rõ điều này.
  - Chạy các lệnh ở bảng 1.1.
  - Chạy `./mvnw test` và `npm --prefix frontend run test -- --maxWorkers=3 --testTimeout=30000` để lấy kết quả kiểm thử thật.
- [x] **Step 2: Viết Phần 1** từ `analysis/01-mo-ta-bai-toan.md`, `02-nghiep-vu.md`, `ACCEPTANCE_TESTS.md`. _(AC-1, AC-2)_
- [x] **Step 3: Viết Phần 2** _(AC-1, AC-3)_
  - Sơ đồ Mermaid: kiến trúc, module, đăng nhập, trạng thái phiếu.
  - Bảng tính năng.
  - Bảng công nghệ, đối chiếu `pom.xml`, `package.json`, `compose.yaml`.
- [x] **Step 4: Viết Phần 3** từ `plans/README.md`, `bugs/README.md` và kết quả Step 1. Xác minh từng mục "chưa làm được" bằng code trước khi ghi. _(AC-1, AC-2, AC-5)_
- [ ] **Step 5: Chụp màn hình** các màn chính trên Docker local, lưu vào `docs/bao-cao/img/`. Người dùng cần tự đăng nhập tài khoản demo. _(AC-3)_
  - _Chưa làm (24/11/2026)_: Docker đang tắt và cần người dùng đăng nhập. Báo cáo hiện dùng 4 sơ đồ vẽ lại (`docs/bao-cao/img/`), chưa có ảnh chụp màn hình.
- [x] **Step 6: Xuất `.docx` và `.pdf`** bằng skill `docx`, có mục lục, đánh số hình và bảng. _(AC-7)_
- [x] **Step 7: Kiểm tra AC-1 đến AC-7**: grep dàn ý, so số liệu, quét thông tin nhạy cảm. _(tất cả AC)_

## 6. Câu Hỏi Mở Cho Người Dùng

1. Báo cáo nộp cho ai (giảng viên đồ án hay doanh nghiệp thực tập)? Câu trả lời quyết định giọng văn và độ dài.
2. Họ tên, mã sinh viên và phân công thực tế của 4 thành viên, để điền trang bìa và mục 2.9?
3. Trường có mẫu trình bày bắt buộc không (font Times New Roman 13, lề, đánh số trang)?
4. Có cần ảnh chụp màn hình thật không? Việc này cần chạy Docker và đăng nhập tài khoản demo.

<!-- Mục 7 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
