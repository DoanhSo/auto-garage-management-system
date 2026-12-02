# Kế Hoạch Viết Lại Báo Cáo Bài Tập Lớn Theo Bố Cục 3 Phần, Có Use Case Và ERD

> **Mã plan**: `bao-cao-do-an-chuan`
> **Chế độ**: `PLAN:`. Plan chỉ tạo tài liệu, **không sửa code ứng dụng**.
> **Kế thừa từ**:
> - `plans/2026-11-bao-cao-tong-ket-du-an.md` (nội dung 3 phần đã có);
> - báo cáo phân tích thiết kế cũ (sơ đồ hoạt động, ERD Chen);
> - `plans/2026-11-port-camera-vat-vietqr.md` (chụp ảnh, VAT 8%, VietQR).

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Yêu cầu gốc của người dùng (giữ nguyên bố cục này)

Báo cáo cụ thể, chi tiết, gồm **3 phần**:
1. **Phần 1: Mục tiêu.** Có mục tiêu chính (tổng quan) và các mục tiêu cụ thể.
2. **Phần 2: Mô hình kiến trúc, danh sách các tính năng, công nghệ sử dụng.**
3. **Phần 3: Kết quả đạt được.** Gồm:
   - những gì làm được;
   - những gì chưa làm được;
   - dự kiến hoặc kế hoạch cải thiện và phát triển trong tương lai.

Yêu cầu bổ sung (25/11/2026):
- Viết **theo hướng báo cáo**: văn phong báo cáo, câu hoàn chỉnh, hình và bảng có đánh số.
- **Không dùng** Docker, container, cổng, lệnh chạy, tên tệp tài liệu nội bộ (các tệp `.md`, đường dẫn kho mã), tên lớp hay annotation trong code, quy trình làm việc nội bộ của nhóm.
- **Có Use Case và ERD.**
- Trang bìa: Trường Đại học Thủy lợi, Khoa Công nghệ thông tin, **Báo cáo bài tập lớn môn Chuyên đề công nghệ thông tin**.
- Giảng viên: Hoàng Quốc Dũng.
- Nhóm 13, lớp 65CNTT:

  | Mã sinh viên | Họ tên |
  |---|---|
  | 2351060429 | Nguyễn Quốc Doanh (nhóm trưởng) |
  | 2351060435 | Nguyễn Thái Dương |
  | 2351060446 | Lê Hữu Hiệu |
  | 2351060467 | Thân Đức Minh |

  Không ghi phân công của 3 thành viên còn lại.
- Độ dài **khoảng 40 trang**, tính cả bìa, mục lục và hình.

### 1.2. Hiện trạng

- **Văn phong báo cáo hiện tại** (`docs/bao-cao/BaoCao_TongKet_AutoGarage.*`, 25 trang) đã có 3 phần nhưng còn văn phong tài liệu kỹ thuật. Bản này nhắc:
  - tệp tài liệu, Docker Compose, cổng;
  - tên lớp code;
  - lệnh đo số liệu;
  - quy trình nội bộ của nhóm.
- **Thiếu hình**: không có sơ đồ Use Case; ERD chỉ được nhắc tên.
- **Nguồn hình có sẵn** trong báo cáo phân tích thiết kế cũ:
  - 8 sơ đồ hoạt động A1–A8;
  - 1 ERD Chen tổng quan;
  - 7 ERD Chen theo nhóm dữ liệu.
- **Nguồn dữ liệu có sẵn**:
  - danh sách 38 use case kèm tác nhân;
  - ma trận use case × vai trò;
  - 24 quy tắc nghiệp vụ;
  - 35 bảng dữ liệu và quan hệ khóa ngoại.
- Máy không có PlantUML. Sơ đồ mới vẽ bằng matplotlib.

### 1.3. Ngoài phạm vi

- Không sửa code, không sửa dữ liệu, không đổi báo cáo phân tích cũ.
- Không vẽ lại 8 sơ đồ hoạt động và 8 ERD Chen, chỉ dùng lại ảnh.
- Không đặc tả đủ 38 use case. Đặc tả 5 use case tiêu biểu, còn lại trình bày bằng bảng.
- Không có ảnh chụp màn hình giao diện (người dùng chưa yêu cầu).

## 2. Tiêu Chí Chấp Nhận

- **AC-1 (đúng bố cục 3 phần)**:
  - Phần đầu: bìa, lời cảm ơn, lời mở đầu, mục lục, danh mục hình, danh mục bảng, từ viết tắt.
  - Thân bài đúng 3 phần, đúng tên: **Phần 1. Mục tiêu**; **Phần 2. Mô hình kiến trúc, danh sách tính năng và công nghệ sử dụng**; **Phần 3. Kết quả đạt được**.
  - Phần cuối: kết luận, tài liệu tham khảo.
  - _Kiểm chứng_: grep tiêu đề cấp 1.
- **AC-2 (Phần 1)**: Có mục tiêu tổng quan (một đoạn) và 11 mục tiêu cụ thể dạng bảng. Mỗi mục tiêu có chỉ số hoặc tiêu chí hoàn thành và được đối chiếu lại ở Phần 3.
- **AC-3 (Phần 2 có UC)**:
  - 1 sơ đồ Use Case tổng quát (5 tác nhân, các gói chức năng).
  - Ít nhất 6 sơ đồ Use Case theo phân hệ.
  - Bảng 38 use case kèm tác nhân.
  - Đặc tả 5 use case: UC01 Đăng nhập, UC09 Tiếp nhận xe, UC14 Khách duyệt từng hạng mục, UC28 Lập hóa đơn, UC29 Ghi nhận thanh toán có mã VietQR.
  - Ký hiệu UML: tác nhân hình người, use case elip, khung hệ thống.
- **AC-4 (Phần 2 có ERD)**:
  - **Toàn bộ ERD theo chuẩn Chen** (người dùng chốt 25/11/2026), không dùng ký hiệu chân quạ:
    - thực thể là hình chữ nhật, thực thể yếu viền đôi;
    - mối quan hệ là hình thoi;
    - thuộc tính là hình elip, khóa gạch chân;
    - bản số 1/N ghi trên cạnh.
  - 1 ERD Chen tổng quan vẽ mới, khoảng 15–20 thực thể chính và quan hệ, chỉ ghi thuộc tính khóa, đọc được trên khổ A4.
  - 7 ERD Chen chi tiết theo nhóm dữ liệu dùng lại từ báo cáo phân tích.
  - Bảng mô tả các bảng dữ liệu chính.
- **AC-5 (Phần 2 đủ ý)**:
  - Mô hình kiến trúc: sơ đồ tổng thể vẽ lại, không Docker và không cổng; kiến trúc phân lớp; bảo mật và phân quyền.
  - Sơ đồ hoạt động và trạng thái phiếu sửa chữa.
  - Danh sách tính năng theo phân hệ và vai trò, gồm chụp ảnh, VAT 8%, VietQR.
  - Bảng công nghệ sử dụng kèm lý do chọn, không có Docker.
- **AC-6 (Phần 3)**:
  - Bảng đối chiếu 11 mục tiêu.
  - Mục "Những gì đã làm được", có kết quả kiểm thử 644 ca backend và 206 ca frontend.
  - Mục "Những gì chưa làm được".
  - Mục "Kế hoạch cải thiện và phát triển" chia ngắn hạn, trung hạn, dài hạn.
- **AC-7 (văn phong)**: Bản Markdown và PDF không chứa: `docker`, `compose`, `container`, `localhost`, `.md`, `docs/`, `mvnw`, `npm`, `converge`, `current_plan`, `guideline`, hoặc annotation dạng `@Tên`.
  - _Kiểm chứng_: grep không phân biệt hoa thường, không có kết quả.
- **AC-8 (đầu ra)**:
  - Ghi đè `docs/bao-cao/BaoCao_TongKet_AutoGarage.md/.docx/.pdf`.
  - Bản Word có mục lục tự động, đánh số trang, hình và bảng có chú thích.
  - PDF xuất từ Word, khoảng 40 trang (35–45).

## 3. Danh Sách File

| File | Thay đổi |
|---|---|
| `docs/bao-cao/BaoCao_TongKet_AutoGarage.md` | **Viết lại toàn bộ** theo dàn ý mục 4 |
| `docs/bao-cao/BaoCao_TongKet_AutoGarage.docx`, `.pdf` | Xuất lại |
| `docs/bao-cao/img/` | Thêm hình mới:<br>• `uc-00-tong-quat.png`, `uc-01…uc-06-*.png`;<br>• `erd-chen-tong-quan.png` (Chen, vẽ mới);<br>• `kien-truc.png` (không Docker);<br>• `hd-a1…a8.png` và `erd-chen-1…7.png` (7 nhóm, Chen) lấy từ báo cáo phân tích cũ |
| Script trong scratchpad | Vẽ Use Case và ERD (matplotlib). Chuyển Markdown sang Word: bìa riêng, danh mục hình/bảng, ngắt trang theo phần |
| Chỉ đọc | Danh sách UC, quy tắc nghiệp vụ, ma trận UC × vai trò, kiểm kê bảng dữ liệu, vòng đời phiếu sửa chữa, báo cáo phân tích cũ, báo cáo tổng kết hiện tại |

## 4. Dàn Ý Báo Cáo (khoảng 40 trang)

**Phần đầu** (khoảng 6 trang)
- Trang bìa: Trường Đại học Thủy lợi, Khoa Công nghệ thông tin; "Báo cáo bài tập lớn môn Chuyên đề công nghệ thông tin"; đề tài "Xây dựng hệ thống quản lý gara ô tô AutoGarage"; giảng viên Hoàng Quốc Dũng; nhóm 13, lớp 65CNTT; bảng 4 thành viên; Hà Nội, tháng 11/2026.
- Lời cảm ơn, lời mở đầu.
- Mục lục, danh mục hình, danh mục bảng, từ viết tắt.

**Phần 1. Mục tiêu** (khoảng 5 trang)
- 1.1 Bối cảnh và lý do chọn đề tài: bảng 7 vấn đề của gara khi quản lý thủ công.
- 1.2 Mục tiêu tổng quan.
- 1.3 Mục tiêu cụ thể: bảng MT1–MT11 kèm chỉ số và use case liên quan.
- 1.4 Phạm vi đề tài.
- 1.5 Đối tượng sử dụng: 5 vai trò.

**Phần 2. Mô hình kiến trúc, danh sách tính năng và công nghệ sử dụng** (khoảng 20 trang)
- 2.1 Phân tích yêu cầu:
  - quy trình nghiệp vụ tổng quát (sơ đồ hoạt động A2);
  - yêu cầu chức năng và phi chức năng.
- 2.2 Mô hình Use Case:
  - tác nhân;
  - sơ đồ Use Case tổng quát và 6 sơ đồ phân hệ;
  - bảng 38 use case;
  - đặc tả 5 use case tiêu biểu.
- 2.3 Mô hình kiến trúc hệ thống:
  - kiến trúc tổng thể ba lớp với máy chủ định danh riêng;
  - kiến trúc phân lớp phía máy chủ theo phân hệ, và kiến trúc phía giao diện;
  - bảo mật và phân quyền.
- 2.4 Thiết kế cơ sở dữ liệu:
  - quy ước ký hiệu Chen;
  - ERD Chen tổng quan;
  - ERD Chen chi tiết theo 7 nhóm;
  - bảng các bảng dữ liệu chính.
- 2.5 Luồng xử lý chính: các sơ đồ hoạt động tiêu biểu và sơ đồ trạng thái phiếu sửa chữa, kèm các điểm chặn nghiệp vụ.
- 2.6 Danh sách tính năng: bảng theo phân hệ và vai trò, ma trận vai trò × màn hình.
- 2.7 Công nghệ sử dụng: bảng gồm tầng, công nghệ, phiên bản, vai trò, lý do chọn.

**Phần 3. Kết quả đạt được** (khoảng 7 trang)
- 3.1 Đối chiếu mục tiêu và kết quả: bảng MT1–MT11.
- 3.2 Những gì đã làm được: quy mô sản phẩm, kết quả theo phân hệ, các giải pháp tiêu biểu, kết quả kiểm thử.
- 3.3 Những gì chưa làm được và hạn chế.
- 3.4 Dự kiến và kế hoạch cải thiện, phát triển: ngắn hạn, trung hạn, dài hạn.

**Phần cuối** (khoảng 2 trang)
- Kết luận.
- Tài liệu tham khảo: tài liệu chính thức của Spring Boot, React, Keycloak, MySQL; tài liệu UML; chuẩn VietQR/Napas.

**Văn phong**:
- Xưng "nhóm em".
- Mỗi mục mở đầu bằng một đoạn dẫn.
- Hình và bảng đánh số theo phần (Hình 2.3, Bảng 3.1) và có câu nhắc đến trong bài.

## 5. Checklist Thực Thi

- [x] **Step 1: Chuẩn bị hình** _(AC-3, AC-4, AC-5)_
  - Lấy ảnh hoạt động và ERD Chen từ báo cáo cũ.
  - Vẽ Use Case tổng quát và 6 sơ đồ phân hệ, ERD Chen tổng quan, kiến trúc không Docker.
  - Xem lại từng hình.
- [x] **Step 2: Viết phần đầu và Phần 1** _(AC-1, AC-2)_
- [x] **Step 3: Viết Phần 2** (Use Case, kiến trúc, CSDL, luồng, tính năng, công nghệ) _(AC-3, AC-4, AC-5)_
- [x] **Step 4: Viết Phần 3**, kết luận, tài liệu tham khảo _(AC-6)_
- [x] **Step 5: Xuất Word và PDF**: bìa riêng, mục lục, danh mục hình/bảng, đánh số trang _(AC-8)_
- [x] **Step 6: Kiểm tra**: grep từ cấm, đếm trang, xem bìa, trang Use Case và trang ERD _(tất cả AC)_

## 6. Quyết Định Của Người Dùng (25/11/2026)

1. Trang bìa: Trường Đại học Thủy lợi, Khoa Công nghệ thông tin, Báo cáo bài tập lớn môn Chuyên đề công nghệ thông tin.
2. Giảng viên Hoàng Quốc Dũng; Nguyễn Quốc Doanh là nhóm trưởng; 3 thành viên còn lại không ghi phân công.
3. Độ dài khoảng 40 trang.
4. Ảnh chụp màn hình: chưa yêu cầu, không đưa vào.
5. ERD vẽ theo chuẩn Chen, cả ERD tổng quan lẫn chi tiết.

- _25/11/2026_: PDF 41 trang; grep từ cấm trên bản Markdown và PDF không có kết quả; 7 sơ đồ Use Case, 1 ERD Chen tổng quan vẽ mới, 7 ERD Chen chi tiết, 4 sơ đồ hoạt động, 1 sơ đồ trạng thái; mục lục, danh mục hình và bảng do Word tự cập nhật. Không có ảnh chụp màn hình (chưa yêu cầu).

<!-- Mục 7 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
