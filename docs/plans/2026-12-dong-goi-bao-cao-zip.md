# Kế Hoạch Đóng Gói Báo Cáo Và Các Hình Thành Một File Zip

> **Mã plan**: `dong-goi-bao-cao-zip`
> **Chế độ**: `PLAN:`. Không sửa code ứng dụng, không sửa nội dung báo cáo.
> **Kế thừa từ**: `plans/2026-11-bao-cao-do-an-chuan.md`, `plans/2026-12-fix-keycloak-flow-and-erd-layout.md` (báo cáo và hình đã hoàn thiện).

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Hiện trạng

- Người dùng gửi bản báo cáo cuối: `C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.docx` (2,8 MB, sửa ngày 01/12/2026).
- Trong file có **24 ảnh**:
  - 1 ảnh logo Trường Đại học Thủy lợi trên bìa (`image10.jpg`, không có chú thích);
  - 23 hình có chú thích, từ Hình 2.1 đến Hình 2.23.
- Tên ảnh trong file Word là `image1…image24`, không theo thứ tự xuất hiện. Thứ tự đã đối chiếu bằng chú thích ngay sau mỗi ảnh:

| Hình | Nội dung | Ảnh trong docx |
|---|---|---|
| — | Logo trường (bìa) | image10.jpg |
| 2.1 | Sơ đồ hoạt động từ tiếp nhận xe đến bàn giao | image19.png |
| 2.2 | Sơ đồ Use Case tổng quát | image17.png |
| 2.3–2.8 | Use Case 6 phân hệ | image14, 2, 9, 4, 15, 13 |
| 2.9 | Kiến trúc tổng thể | image20.png |
| 2.10 | Các phân hệ của máy chủ ứng dụng | image1.png |
| 2.11 | Luồng đăng nhập và kiểm tra quyền | image12.png |
| 2.12 | ERD tổng quan (Chen) | image3.png |
| 2.13–2.19 | ERD 7 nhóm dữ liệu | image18, 6, 5, 7, 21, 22, 23 |
| 2.20–2.22 | Sơ đồ hoạt động lịch hẹn, báo giá, hóa đơn | image24, 8, 11 |
| 2.23 | Sơ đồ trạng thái phiếu sửa chữa | image16.png |

- Chưa có bản PDF của file Word này.

### 1.2. Mục tiêu

Tạo **một file zip** chứa báo cáo và toàn bộ hình. Mỗi hình đặt tên cụ thể, có số hình và nội dung, sắp xếp đúng thứ tự trong báo cáo để dễ theo dõi.

### 1.3. Ngoài phạm vi

- Không sửa file Word của người dùng (chỉ đọc, xuất PDF ra bản riêng).
- Không vẽ lại hay chỉnh sửa hình; ảnh lấy nguyên byte từ file Word.
- Không đưa mã nguồn, tệp `.drawio` hay ảnh không dùng trong báo cáo vào zip.

## 2. Tiêu Chí Chấp Nhận

- **AC-1**: Có file `C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.zip`, cấu trúc như mục 4.
  - _Kiểm chứng_: liệt kê nội dung zip.
- **AC-2**: Thư mục `Hinh/` có đúng **24 ảnh** (23 hình + logo). Tên theo quy tắc mục 4, chỉ dùng chữ không dấu, số, `_` và `-`. Số hình đệm 2 chữ số để sắp xếp đúng thứ tự.
- **AC-3**: Mỗi ảnh trùng khớp byte với ảnh tương ứng trong file Word, và đúng hình theo chú thích.
  - _Kiểm chứng_: so sánh SHA-256; mở thử 3 ảnh (đầu, giữa, cuối) xem nội dung khớp tên.
- **AC-4**: Có `DANH_SACH_HINH.txt` (UTF-8) liệt kê: tên tệp → số hình → chú thích gốc có dấu → trang trong PDF.
- **AC-5**: Có bản PDF `BaoCao_ChuyenDe_AutoGarage.pdf` xuất từ chính file Word bằng Microsoft Word (mục lục và số trang cập nhật). File Word gốc không bị thay đổi (dấu thời gian sửa giữ nguyên).
- **AC-6**: Zip mở được bằng Windows Explorer; tên tệp tiếng Việt và ký tự không bị lỗi.

## 3. Danh Sách File

| File | Thay đổi |
|---|---|
| `C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.docx` | Chỉ đọc |
| `C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.zip` | **Tạo mới** |
| Thư mục tạm trong scratchpad | Dựng cấu trúc zip trước khi nén |

## 4. Cấu Trúc Zip Và Quy Tắc Đặt Tên

```
BaoCao_ChuyenDe_AutoGarage.zip
└── BaoCao_ChuyenDe_AutoGarage/
    ├── BaoCao_ChuyenDe_AutoGarage.docx
    ├── BaoCao_ChuyenDe_AutoGarage.pdf
    ├── DANH_SACH_HINH.txt
    └── Hinh/
        ├── Hinh-0.00_Logo-Dai-hoc-Thuy-loi.jpg
        ├── Hinh-2.01_HoatDong_Tiep-nhan-den-ban-giao.png
        ├── Hinh-2.02_UseCase_Tong-quat.png
        ├── Hinh-2.03_UseCase_Tai-khoan-va-danh-muc.png
        ├── Hinh-2.04_UseCase_Lich-hen-va-tiep-nhan-xe.png
        ├── Hinh-2.05_UseCase_Bao-gia-va-thi-cong.png
        ├── Hinh-2.06_UseCase_Kho-phu-tung.png
        ├── Hinh-2.07_UseCase_QC-hoa-don-thanh-toan-ban-giao.png
        ├── Hinh-2.08_UseCase_Hau-mai-va-quan-tri.png
        ├── Hinh-2.09_KienTruc_Tong-the.png
        ├── Hinh-2.10_KienTruc_Cac-phan-he-may-chu.png
        ├── Hinh-2.11_KienTruc_Luong-dang-nhap-kiem-tra-quyen.png
        ├── Hinh-2.12_ERD_Tong-quan-Chen.png
        ├── Hinh-2.13_ERD_Nhom1-Khach-hang-xe-lich-hen-dich-vu-tai-khoan.png
        ├── Hinh-2.14_ERD_Nhom2-Tiep-nhan-hien-trang-ho-so-sua-chua.png
        ├── Hinh-2.15_ERD_Nhom3-Nhan-vien-ca-lam-khoang.png
        ├── Hinh-2.16_ERD_Nhom4-Bao-gia-cong-viec-phan-cong-gio-cong.png
        ├── Hinh-2.17_ERD_Nhom5-Nha-cung-cap-phu-tung-chung-tu-kho.png
        ├── Hinh-2.18_ERD_Nhom6-Hoa-don-thanh-toan-bao-hanh.png
        ├── Hinh-2.19_ERD_Nhom7-Thong-bao-nhat-ky-kiem-toan.png
        ├── Hinh-2.20_HoatDong_Lich-hen.png
        ├── Hinh-2.21_HoatDong_Bao-gia.png
        ├── Hinh-2.22_HoatDong_Hoa-don-thu-tien.png
        └── Hinh-2.23_TrangThai_Phieu-sua-chua.png
```

**Quy tắc tên ảnh**: `Hinh-<phần>.<số 2 chữ số>_<Loại>_<Nội-dung-không-dấu>.<đuôi gốc>`
- **Loại**: `HoatDong`, `UseCase`, `KienTruc`, `ERD`, `TrangThai`. Nhờ vậy lọc theo loại được ngay trong Explorer.
- Đuôi ảnh giữ như trong file Word (`.png`, `.jpg`).
- Tên tệp ghép từ chú thích thật đọc trong file Word lúc chạy, không gõ tay. Nếu người dùng đổi chú thích thì tên đổi theo.

## 5. Checklist Thực Thi

- [x] **Step 1: Trích ảnh theo thứ tự xuất hiện** _(AC-2, AC-3)_
  - Đọc file Word, ghép mỗi ảnh với chú thích ngay sau nó.
  - Đặt tên theo mục 4; ghi SHA-256.
  - Kiểm tra đủ 24 ảnh, không trùng tên.
- [x] **Step 2: Xuất PDF** từ bản sao của file Word bằng Microsoft Word: cập nhật mục lục, ghi số trang của từng hình _(AC-4, AC-5)_
- [x] **Step 3: Viết `DANH_SACH_HINH.txt`**: tên tệp, số hình, chú thích có dấu, trang _(AC-4)_
- [x] **Step 4: Nén zip** vào thư mục Downloads với tên tệp UTF-8 _(AC-1, AC-6)_
- [x] **Step 5: Kiểm tra** _(tất cả AC)_
  - Liệt kê zip; so SHA-256 với ảnh trong file Word.
  - Xem 3 ảnh mẫu; xác nhận dấu thời gian file Word gốc không đổi.

## 6. Câu Hỏi Mở

1. Có cần **bản PDF** trong zip không? Plan đang đưa vào (mặc định có).
2. Có muốn **chia thư mục con theo loại hình** (`UseCase/`, `ERD/`, `HoatDong/`…) thay vì để chung một thư mục `Hinh/` không? Plan đang để chung, sắp xếp theo số hình cho khớp báo cáo.

- _02/12/2026_: zip 7,86 MB, 27 mục (docx, pdf 44 trang, DANH_SACH_HINH.txt, 24 ảnh); SHA-256 cả 24 ảnh khớp ảnh trong file Word; docx trong zip trùng byte và file gốc không đổi (cùng thời điểm sửa, cùng kích thước); xem 3 ảnh mẫu khớp tên. Lệch nhỏ: tên ảnh lấy theo bảng số hình ở mục 4, chú thích thật chỉ dùng để kiểm tra khớp nội dung (dừng nếu lệch).

<!-- Mục 7 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
