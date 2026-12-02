# Kế Hoạch Cổng 5173, Chụp Ảnh Đính Kèm, Thuế Theo Phần Trăm Và Mã QR Thanh Toán

> **Mã plan**: `port-camera-vat-vietqr`
> **Chế độ**: `PLAN:` (tuân thủ `AGENTS.md`, `docs/CODING_GUIDELINES.md`, `docs/UI_DESIGN_GUIDELINES.md`).
> **Kế thừa từ**: `plans/2026-11-bao-cao-tong-ket-du-an.md`, mục 3.4 C4 (VAT chưa thống nhất: dữ liệu mẫu 10%, ứng dụng 0%).

---

## 1. Mục Tiêu & Phạm Vi

### 1.1. Hiện trạng

**A. Cổng giao diện**
- Bản Docker phục vụ giao diện ở cổng **3000**. Giá trị mặc định nằm ở:
  - `compose.yaml` dòng 50, 76, 108, 136: `FRONTEND_PORT:-3000` (dùng cho Keycloak URL, `FRONTEND_PUBLIC_URL`, `AUTH_CORS_ORIGINS`, ánh xạ cổng).
  - `.env.example` dòng 3: `FRONTEND_PORT=3000`.
  - `scripts/docker-common.ps1` dòng 46: cổng tự chọn bắt đầu từ 3000.
  - `docs/DOCKER.md` dòng 18, 51, 68.
- Vite dev đã chạy cổng 5173 (`frontend/vite.config.ts`, `strictPort: true`).
- Keycloak đã cho phép `http://localhost:5173` sẵn (`docker/keycloak/realm-export.json` dòng 102–113, `docker/keycloak/setup.sh` dòng 19).

**B. Ảnh đính kèm**
- `frontend/src/features/reception/components/AttachmentFilePicker.tsx` chỉ có một `<input type="file">` để chọn tệp có sẵn.
- Component này được dùng ở ba nơi:
  - `CheckInModal.tsx` dòng 327 (tiếp nhận xe);
  - `VehicleCheckModal.tsx` dòng 198 (kiểm tra xe);
  - `repair/components/DiagnosisAttachmentGallery.tsx` dòng 137 (ảnh chẩn đoán).
- Không có cách chụp ảnh trực tiếp từ camera.

**C. Thuế**
- Thuế hiện là **số tiền nhập tay**, không phải phần trăm:
  - Báo giá: `EstimateItemCreateRequest.taxAmount` (dòng 41), `EstimateServiceImpl.createEstimate` dòng 194–206 lấy nguyên số tiền client gửi lên. Frontend không gửi giá trị này nên thuế luôn bằng 0.
  - Hóa đơn: `BillingServiceImpl.issueInvoice` dòng 172 lấy `request.taxAmount` làm "thuế bổ sung" ở đầu hóa đơn. Mỗi dòng cộng thêm `ei.tax_amount` của báo giá (dòng 193, 196, 235). Tổng tính ở khoảng dòng 265–270: `total = subtotal − discount + taxAmount`.
  - Giao diện: `InvoicesPage.tsx` dòng 782–786 có ô "Thuế bổ sung (đ)"; dòng 1010–1012 hiển thị "thuế bổ sung".
- Dữ liệu mẫu (`scripts/seed-production-real-data.sql`) tính VAT 10%. Hai nơi không thống nhất.

**D. Thanh toán QR**
- Đã có phương thức `VIETQR` (`BillingOperations.PaymentMethod`, `frontend/src/features/billing/types/billing.ts` dòng 4). Form thu tiền chọn sẵn VietQR (`InvoicesPage.tsx` dòng 204–216, 830–900).
- Nhưng **không sinh mã QR nào**. Chưa có cấu hình tài khoản nhận tiền. Frontend chưa có thư viện vẽ QR.

### 1.2. Mục tiêu

1. Bản Docker phục vụ giao diện ở `http://localhost:5173`. Đăng nhập, đăng xuất và gọi API vẫn chạy bình thường.
2. Ở mọi nơi chọn ảnh đính kèm, có thêm nút **"Chụp ảnh"**:
   - Máy tính có webcam: mở cửa sổ xem camera, bấm chụp, xem lại, rồi dùng ảnh hoặc chụp lại.
   - Điện thoại: mở thẳng camera sau.
   - Ảnh chụp được thêm vào danh sách tệp như ảnh chọn từ máy.
3. Thuế tính **theo một phần trăm VAT thống nhất** do cấu hình hệ thống quy định, mặc định **8%** (người dùng chốt ngày 24/11/2026):
   - Báo giá và hóa đơn tự tính tiền thuế từ phần trăm này.
   - Người dùng không nhập số tiền thuế nữa.
   - Giao diện hiển thị rõ "VAT 8%".
4. Khi thu tiền bằng **VietQR** hoặc **chuyển khoản**, form hiện **mã QR chuẩn VietQR (Napas 247)**:
   - Tài khoản nhận: **MB Bank (mã BIN 970422), số tài khoản `09639438720811`**.
   - Số tiền đúng bằng ô "Số tiền thu".
   - Nội dung chuyển khoản: `Thanh toan <mã hóa đơn> <biển số> <tên chủ xe>`, ví dụ `Thanh toan INVC70426E0 30K12345 NGUYEN VAN A`.
   - Hiện tên chủ tài khoản cạnh QR.
   - Khách quét bằng app ngân hàng thì số tiền và nội dung được điền sẵn.

### 1.3. Ngoài phạm vi

- Không tự đối soát tiền về tài khoản. Không tích hợp webhook hay API ngân hàng. Lễ tân vẫn bấm "Ghi nhận thanh toán" sau khi thấy tiền về.
- Không cho khách tự quét QR trên màn hình của khách (chỉ hiện trong form thu tiền của nhân viên).
- Không tính lại thuế cho báo giá và hóa đơn đã có trước khi đổi. Chứng từ cũ giữ nguyên số liệu.
- Không áp nhiều thuế suất khác nhau theo loại hàng (toàn hệ thống một mức).
- Không đổi thuế chứng từ nhập kho của nhà cung cấp (`InventoryDocumentCreateRequest.taxAmount`). Đó là thuế đầu vào, theo hóa đơn nhà cung cấp.
- Không sửa các thư mục `release/*`.
- Không đổi cổng Vite dev. Lưu ý: Vite dev và Docker cùng dùng 5173 nên **không chạy đồng thời được**.

## 2. Tiêu Chí Chấp Nhận

- **AC-1 (cổng)**: Chạy `docker compose up -d --wait` với `.env` không đặt `FRONTEND_PORT` (hoặc đặt 5173) thì:
  - `http://localhost:5173/login` mở được giao diện;
  - đăng nhập bằng tài khoản admin thành công;
  - không lỗi CORS khi gọi API.
  - _Kiểm chứng_: trình duyệt, và `docker compose ps` thấy `127.0.0.1:5173->80`.
- **AC-2 (cổng)**: Không còn mặc định 3000 trong `compose.yaml`, `.env.example`, `scripts/docker-common.ps1`, `docs/DOCKER.md`.
  - _Kiểm chứng_: grep `3000` trong 4 tệp này, chỉ còn các số tiền hoặc số không liên quan.
- **AC-3 (chụp ảnh)**: `AttachmentFilePicker` có nút "Chụp ảnh" bên cạnh "Chọn ảnh hoặc PDF".
  - Khi trình duyệt có `navigator.mediaDevices.getUserMedia`: bấm nút mở `CameraCaptureModal`; bấm "Chụp" rồi "Dùng ảnh" thì gọi `onChange` với tệp mới loại `image/jpeg`, tên `anh-chup-YYYYMMDD-HHmmss.jpg`.
  - Đóng cửa sổ thì camera tắt (mọi track `stop()`).
  - _Kiểm chứng_: test Vitest có giả lập `getUserMedia`, kiểm tra tệp được thêm và track được dừng.
- **AC-4 (chụp ảnh)**: Hai trường hợp lỗi phải xử lý đúng.
  - Không có `getUserMedia`, hoặc người dùng từ chối quyền: hiện thông báo tiếng Việt rõ ràng ("Trình duyệt chưa cho phép dùng camera…"), và dùng `<input type="file" accept="image/*" capture="environment">` làm đường dự phòng.
  - _Kiểm chứng_: test Vitest cho nhánh `NotAllowedError` và nhánh không có `mediaDevices`.
- **AC-5 (chụp ảnh)**: Ảnh chụp tải lên thành công ở cả ba nơi (tiếp nhận xe, kiểm tra xe, chẩn đoán).
  - _Kiểm chứng_: thao tác trình duyệt trên `localhost:5173` có webcam.
- **AC-6 (thuế)**: Thuế dòng báo giá được tính ở backend, không lấy từ client.
  - Công thức: `round_half_up((số lượng × đơn giá − giảm giá dòng) × VAT% / 100, 0)`.
  - Lưu `estimate_items.tax_rate` bằng mức VAT lúc lập. Giá trị `taxAmount` client gửi lên bị bỏ qua.
  - _Kiểm chứng_: `EstimateServiceTest`: 2 dòng (1.000.000 đ, 300.000 đ giảm 50.000 đ), VAT 8% → thuế 80.000 + 20.000, tổng 1.350.000.
- **AC-7 (thuế)**: Hóa đơn phát hành từ báo giá có `tax_rate`:
  - `invoices.tax_rate` = mức đó;
  - `subtotal` = Σ(thành tiền trước thuế của từng dòng sau giảm giá dòng);
  - `taxAmount` = `round_half_up((subtotal − giảm giá chung) × tax_rate / 100, 0)`;
  - `totalAmount` = `subtotal − giảm giá chung + taxAmount`.
  - Không có giảm giá chung thì tổng hóa đơn bằng tổng các dòng đã duyệt của báo giá.
  - _Kiểm chứng_: test tích hợp MySQL `InvoiceVatIntegrationTest`.
- **AC-8 (thuế, chứng từ cũ)**: Hóa đơn lập từ báo giá cũ (`tax_rate` NULL) tính theo cách cũ (cộng `tax_amount` từng dòng), `invoices.tax_rate` để NULL. Không đổi số tiền của hóa đơn đã phát hành.
  - _Kiểm chứng_: test tích hợp cùng lớp, ca "báo giá cũ".
- **AC-9 (thuế, giao diện)**:
  - Ô "Thuế bổ sung (đ)" bị bỏ khỏi form phát hành hóa đơn.
  - Form lập báo giá xem trước "VAT 8%: …đ" và tổng sau thuế.
  - Chi tiết báo giá và hóa đơn ghi "Tạm tính · VAT x% · Tổng cộng". Chứng từ cũ ghi "Thuế" không kèm phần trăm.
  - Mức VAT lấy từ `GET /api/v1/policy/ui` (`vatRatePercent`), không viết cứng trong frontend.
  - _Kiểm chứng_: test Vitest cho `EstimateEditor` hoặc `CreateEstimateModal` và `InvoicesPage`.
- **AC-10 (QR)**: Gọi `GET /api/v1/billing/payments/vietqr?invoiceId={id}&amount={số}` với vai trò ADMIN hoặc RECEPTIONIST trả về:
  - `payload`: chuỗi EMVCo hợp lệ, gồm `0002 01`, `0102 12`, mục 38 chứa `A000000727` / `970422` / `09639438720811` / `QRIBFTTA`, `5303704`, `54` = số tiền nguyên, `5802VN`, `62.08` = nội dung, `63` = CRC16-CCITT (FALSE) đúng;
  - các trường hiển thị: `bankName`, `accountNumber`, `accountName`, `amount`, `description`.
  - Vai trò khác nhận 403.
  - _Kiểm chứng_: `VietQrPayloadTest` (CRC với chuỗi mẫu đã biết, độ dài từng trường) và test controller 403.
- **AC-11 (QR, kiểm tra số tiền)**:
  - Số tiền ≤ 0, không phải số nguyên đồng, hoặc lớn hơn số còn nợ → `BusinessException` cùng mã mà `receivePayment` đang dùng cho số tiền không hợp lệ.
  - Hóa đơn đã hủy hoặc đã thu đủ → `PAYMENT_BLOCKED`.
  - Chưa cấu hình số tài khoản → `PAYMENT_QR_NOT_CONFIGURED` (mã mới).
  - _Kiểm chứng_: unit test `BillingServiceImpl`.
- **AC-12 (QR, giao diện)**: Trong form "Thu tiền hóa đơn", khi phương thức là VietQR hoặc Chuyển khoản:
  - hiện ảnh QR (vẽ tại trình duyệt bằng thư viện `qrcode`, không gửi dữ liệu ra dịch vụ ngoài);
  - bên cạnh ghi: MB Bank, số tài khoản, **tên chủ tài khoản**, **số tiền** và **nội dung**;
  - sửa số tiền thì QR cập nhật sau khoảng 400 ms;
  - số tiền không hợp lệ thì ẩn QR và hiện lý do;
  - có nút "Tải ảnh QR".
  - _Kiểm chứng_: test Vitest (MSW trả payload, thấy ảnh QR và số tiền); quét thử bằng app ngân hàng (xem AC-13).
- **AC-13 (QR, thực tế)**: Quét QR bằng app MB Bank hoặc app ngân hàng khác thấy đúng ngân hàng, đúng số tài khoản, đúng tên chủ tài khoản, đúng số tiền, đúng nội dung (gồm mã hóa đơn, biển số, tên chủ xe).
  - _Kiểm chứng_: người dùng quét thử, **không cần chuyển tiền thật**.

## 3. Danh Sách File Mục Tiêu

| File | Vùng dòng | Thay đổi |
|---|---|---|
| `compose.yaml` | 50, 76, 108, 136 | `FRONTEND_PORT:-3000` → `FRONTEND_PORT:-5173` |
| `.env.example` | 3 | `FRONTEND_PORT=5173`; thêm `BILLING_VAT_RATE_PERCENT=8`, `VIETQR_BANK_BIN=970422`, `VIETQR_BANK_NAME=MB Bank`, `VIETQR_ACCOUNT_NUMBER=09639438720811`, `VIETQR_ACCOUNT_NAME=` |
| `scripts/docker-common.ps1` | 46 | Cổng mặc định 5173 |
| `docs/DOCKER.md` | 18, 51, 68 | Đổi hướng dẫn sang 5173; ghi chú không chạy đồng thời với `npm run dev` |
| `docs/bao-cao/BaoCao_TongKet_AutoGarage.md` | Phụ lục B | Đổi `localhost:3000` → `5173` (không xuất lại docx/pdf trừ khi người dùng yêu cầu) |
| `frontend/src/features/reception/components/AttachmentFilePicker.tsx` | 32–49 | Thêm nút "Chụp ảnh" và input dự phòng `capture="environment"` |
| `frontend/src/shared/components/CameraCaptureModal.tsx` | mới | Modal camera: `getUserMedia({ video: { facingMode: 'environment' } })`, video xem trước, Chụp / Chụp lại / Dùng ảnh, `canvas.toBlob('image/jpeg', 0.9)`, dừng track khi đóng, xử lý lỗi |
| `frontend/src/styles.css` | khối `.attachment-picker` | Kiểu cho khung video và ảnh xem lại (dùng token sẵn có) |
| `src/main/resources/db/migration/V21__vat_rate.sql` | mới | `estimate_items.tax_rate DECIMAL(5,2) NULL`, `invoices.tax_rate DECIMAL(5,2) NULL` |
| `src/main/resources/application.yaml` | khối `garage:` (khoảng dòng 77) | `billing.vat-rate-percent: ${BILLING_VAT_RATE_PERCENT:8}`; `payment.vietqr.bank-bin`, `bank-name`, `account-number`, `account-name` |
| `src/main/java/.../common/config/BillingProperties.java` | mới | `@ConfigurationProperties("garage.billing")` + lớp con `VietQr`; kiểm tra 0 ≤ VAT ≤ 100 |
| `src/main/java/.../common/config/PolicyConfiguration.java` | 13 | Đăng ký `BillingProperties` |
| `src/main/java/.../common/dto/UiPolicyResponse.java`, `common/service/impl/UiPolicyServiceImpl.java` | | Thêm `vatRatePercent` (công khai, không chứa thông tin tài khoản) |
| `src/main/java/.../estimate/entity/EstimateItem.java` | khoảng 59–61 | Trường `taxRate` |
| `src/main/java/.../estimate/service/impl/EstimateServiceImpl.java` | 192–206 | Tính thuế dòng theo VAT; bỏ qua `itemReq.taxAmount`. Kiểm tra mọi chỗ khác tạo `EstimateItem` (báo giá phát sinh, sửa dòng) dùng cùng hàm |
| `src/main/java/.../estimate/dto/request/EstimateItemCreateRequest.java` | 41 | Đánh dấu `taxAmount` là `@Deprecated`, bị bỏ qua (giữ để client cũ không lỗi 400) |
| `src/main/java/.../estimate/dto/response/EstimateItemResponse.java`, `EstimateResponse.java`, mapper | | Thêm `taxRate` |
| `src/main/java/.../billing/entity/Invoice.java` | khoảng 77 | Trường `taxRate` |
| `src/main/java/.../billing/service/impl/BillingServiceImpl.java` | 160–275 | Tính lại `subtotal`/`taxAmount`/`total` theo AC-7, AC-8; bỏ `request.taxAmount` |
| `src/main/java/.../billing/dto/request/InvoiceIssueRequest.java` | 30 | `taxAmount` `@Deprecated`, bị bỏ qua |
| `src/main/java/.../billing/dto/response/InvoiceResponse.java`, `InvoiceMapper.java` | | Thêm `taxRate` |
| `src/main/java/.../billing/util/VietQrPayload.java` | mới | Dựng chuỗi EMVCo + CRC16-CCITT-FALSE (poly 0x1021, init 0xFFFF); nội dung bỏ dấu tiếng Việt (Đ→D), chữ in hoa cho tên, chỉ giữ chữ, số, khoảng trắng, tối đa 50 ký tự (cắt bớt tên chủ xe trước nếu quá dài) |
| `src/main/java/.../billing/dto/response/VietQrResponse.java` | mới | `payload, bankName, bankBin, accountNumber, accountName, amount, description` |
| `src/main/java/.../billing/service/BillingService.java` + impl | | `VietQrResponse buildVietQr(long invoiceId, BigDecimal amount)` |
| `src/main/java/.../billing/controller/PaymentController.java` | sau dòng 79 | `@GetMapping(ApiPaths.PAYMENTS_VIETQR)`, `@PreAuthorize(SecurityConstants.HAS_ROLE_RECEPTION_OR_ADMIN)` |
| `src/main/java/.../common/constant/ApiPaths.java` | 106 | `PAYMENTS_VIETQR = "/vietqr"` |
| `src/main/java/.../common/enums/ResponseCode.java` | gần `PAYMENT_BLOCKED` (63) | `PAYMENT_QR_NOT_CONFIGURED` (số kế tiếp trong nhóm billing) |
| `docs/api/SECURITY.md` | bảng payments | Thêm dòng `GET /billing/payments/vietqr` |
| `frontend/package.json` | dependencies | `qrcode` + `@types/qrcode` (devDependencies) |
| `frontend/src/features/billing/api/billingApi.ts`, `hooks`, `types/billing.ts` | | `getVietQr(invoiceId, amount)`, kiểu `VietQr`, hook `useVietQrQuery` (debounce, `enabled` khi số tiền hợp lệ) |
| `frontend/src/features/billing/components/VietQrPanel.tsx` | mới | Vẽ QR (`QRCode.toDataURL`), thông tin tài khoản, số tiền, nội dung, nút "Tải ảnh QR" |
| `frontend/src/features/billing/pages/InvoicesPage.tsx` | 168, 782–786, 860–900, 1010–1012 | Bỏ ô thuế bổ sung; chèn `VietQrPanel` khi method ∈ {VIETQR, BANK_TRANSFER}; hiển thị VAT % |
| `frontend/src/shared/config/policy.ts` | 7 | `vatRatePercent: z.number().min(0).max(100)` |
| `frontend/src/features/estimate/components/EstimateEditor.tsx`, `repair/components/CreateEstimateModal.tsx`, `estimate/pages/EstimatesPage.tsx`, `estimate/types/estimateTypes.ts` | | Xem trước VAT, hiển thị `taxRate` |
| Test | mới/sửa | `VietQrPayloadTest`, `BillingServiceTest` (QR), `InvoiceVatIntegrationTest`, `EstimateServiceTest`, `MigrationSchemaTests` (21 migration, 35 bảng), `AttachmentFilePicker.test.tsx`, `VietQrPanel.test.tsx`, `InvoicesPage.test.tsx`, test báo giá |

## 4. Hợp Đồng Kỹ Thuật

**Cấu hình** (`application.yaml`):
```yaml
garage:
  billing:
    vat-rate-percent: ${BILLING_VAT_RATE_PERCENT:8}
  payment:
    vietqr:
      bank-bin: ${VIETQR_BANK_BIN:970422}
      bank-name: ${VIETQR_BANK_NAME:MB Bank}
      account-number: ${VIETQR_ACCOUNT_NUMBER:09639438720811}
      account-name: ${VIETQR_ACCOUNT_NAME:<TÊN CHỦ TK, chữ in hoa không dấu — người dùng cung cấp>}
```

**Tính thuế** (một hàm dùng chung, ví dụ `TaxCalculator.lineTax(base, discount, rate)` trong `shared` hoặc `billing/util`):
- `tax = (base − discount) × rate / 100`, làm tròn `HALF_UP` về 0 chữ số thập phân (đồng).
- Báo giá: `estimate.taxAmount = Σ tax dòng`; `totalAmount = subtotal − discount + taxAmount` (giữ công thức `Estimate` dòng 94).
- Hóa đơn: theo AC-7 và AC-8. `InvoiceItem.lineTotal` vẫn = trước thuế − giảm giá + thuế dòng để hiển thị từng dòng.

**API mới**:
```
GET /api/v1/billing/payments/vietqr?invoiceId=21&amount=1375000
@PreAuthorize(HAS_ROLE_RECEPTION_OR_ADMIN)
200 ApiResponse<VietQrResponse> {
  payload: "00020101021238570010A000000727...6304ABCD",
  bankName: "MB Bank", bankBin: "970422",
  accountNumber: "09639438720811", accountName: "",
  amount: 1350000, description: "Thanh toan INVC70426E0 30K12345 NGUYEN VAN A"
}
```

**Dựng payload VietQR**: mỗi trường là `ID(2) + độ dài(2) + giá trị`.

| Trường | Giá trị |
|---|---|
| `00` | `01` |
| `01` | `12` (QR động, có số tiền) |
| `38` | `00 A000000727` + `01 [00 970422, 01 <số TK>]` + `02 QRIBFTTA` |
| `53` | `704` |
| `54` | số tiền nguyên, không dấu phân cách |
| `58` | `VN` |
| `62` | `08 <nội dung>`: `Thanh toan` + mã hóa đơn (bỏ `-`) + biển số (bỏ `-`, `.`) + tên chủ xe, lấy từ `customerSnapshot`/`vehicleSnapshot` của hóa đơn; ASCII không dấu, ≤ 50 ký tự |
| `63` | `04` + CRC16-CCITT-FALSE (chữ hoa, 4 ký tự hex), tính trên toàn chuỗi kể cả `6304` |

**Mã lỗi**:
- `PAYMENT_QR_NOT_CONFIGURED`: "Chưa cấu hình tài khoản nhận tiền VietQR".
- Số tiền vượt nợ: dùng lại mã mà `receivePayment` đang dùng.
- Hóa đơn hủy hoặc đã thu đủ: `PAYMENT_BLOCKED`.

**Giao diện**:
- `CameraCaptureModal` dùng `Modal`/`Sheet` giữa màn hình (`placement="center"`) và `Button` từ `shared/components/ui`.
- `VietQrPanel` dùng thẻ hai cột trên máy tính (QR bên trái, thông tin bên phải) và một cột trên điện thoại.
- Nhãn tiếng Việt, tiền định dạng `vi-VN`.

## 5. Checklist Thực Thi

- [x] **Step 1: Đổi cổng giao diện sang 5173** ở `compose.yaml`, `.env.example`, `scripts/docker-common.ps1`, `docs/DOCKER.md`, phụ lục báo cáo. _(AC-1, AC-2)_
  - Nhắc người dùng tự sửa `FRONTEND_PORT` trong `.env` nếu tệp đó đang đặt 3000 (agent không đọc `.env`).
- [x] **Step 2: Nút chụp ảnh** _(AC-3, AC-4)_
  - Tạo `CameraCaptureModal`, nối vào `AttachmentFilePicker`, thêm CSS.
  - Viết `AttachmentFilePicker.test.tsx` (giả lập `getUserMedia`, `NotAllowedError`, không có `mediaDevices`).
- [x] **Step 3: Cấu hình và migration** _(AC-6, AC-7, AC-9, AC-10)_
  - Tạo `BillingProperties`, khối `garage.billing` / `garage.payment.vietqr`, `V21__vat_rate.sql`.
  - Thêm `vatRatePercent` vào UI policy.
  - Cập nhật `MigrationSchemaTests`.
- [x] **Step 4: Thuế theo phần trăm ở báo giá** _(AC-6)_
  - Hàm tính thuế dùng chung; `EstimateServiceImpl` và mọi chỗ tạo dòng báo giá; `taxRate` trong entity, DTO, mapper.
  - Test `EstimateServiceTest`.
- [x] **Step 5: Thuế theo phần trăm ở hóa đơn** _(AC-7, AC-8)_
  - `BillingServiceImpl.issueInvoice`, `Invoice.taxRate`, DTO, mapper.
  - Test `InvoiceVatIntegrationTest` (ca mới và ca báo giá cũ); chạy lại các test billing hiện có.
- [x] **Step 6: Giao diện thuế** _(AC-9)_
  - Bỏ ô thuế bổ sung; xem trước VAT ở form báo giá; hiển thị VAT % ở chi tiết báo giá và hóa đơn.
  - Test Vitest.
- [x] **Step 7: API VietQR** _(AC-10, AC-11)_
  - `VietQrPayload`, `buildVietQr`, endpoint, `ApiPaths`, `ResponseCode`, `SECURITY.md`.
  - Test `VietQrPayloadTest`, unit test service, test 403.
- [x] **Step 8: Giao diện QR khi thu tiền** _(AC-12)_
  - Cài `qrcode` + `@types/qrcode`; `VietQrPanel`, API, hook, chèn vào form thu tiền.
  - Test Vitest.
- [ ] **Step 9: Kiểm thử và xác minh** _(tất cả AC)_
  - _25/11/2026_: frontend đạt (Vitest 31 tệp, 206/206 ca; ESLint; tsc; build). Backend: test đơn vị đạt (`BillingServiceTest` 67, `EstimateServiceTest`, `EstimateApprovalServiceTest`, `VietQrPayloadTest`). **Chưa chạy** `./mvnw test` đầy đủ (MySQL, `SecurityIntegrationTests`, `MigrationSchemaTests`), chưa build container, chưa thử trên trình duyệt và chưa quét QR thật, vì Docker đang tắt.
  - _25/11/2026 (Docker bật)_: `./mvnw test` 644 ca; 3 ca mong đợi cũ (`BusinessWorkflowIntegrationTests` tổng hóa đơn 280.500/326.000 → 297.000/345.600 với VAT 8%, `HttpErrorContractIntegrationTest` số trường chính sách 7 → 8) được cập nhật và chạy lại đạt cùng `SecurityIntegrationTests` (có ca 403 API QR) và `MigrationSchemaTests`. Build lại image, stack chạy ở `127.0.0.1:5173` (đặt `FRONTEND_PORT=5173` khi chạy lệnh vì `.env` của người dùng còn 3000); `/login` 200, `vatRatePercent` 8, CORS cho `localhost:5173`, Flyway lên V21. Còn lại: thử chụp ảnh và quét QR trên trình duyệt/app ngân hàng (AC-5, AC-13).
  - Lệch nhỏ so với hợp đồng: cấu hình VietQR nằm ở `garage.billing.vietqr.*` thay vì `garage.payment.vietqr.*`; test hóa đơn viết dạng unit test (mock JDBC) thay cho `InvoiceVatIntegrationTest`, câu SQL mới được kiểm qua `BusinessWorkflowIntegrationTests` khi chạy đủ bộ.
  - `./mvnw test` (cần Docker và `mysql-test`); `npm --prefix frontend run test -- --run --maxWorkers=3 --testTimeout=30000`; `npm --prefix frontend run lint`; `npm --prefix frontend run build`.
  - Build lại container, mở `http://localhost:5173`: thử chụp ảnh ở 3 nơi, lập báo giá thấy VAT 8%, phát hành hóa đơn, mở form thu tiền thấy QR.
  - Người dùng quét thử QR bằng app ngân hàng (AC-13), không chuyển tiền.

## 6. Quyết Định Của Người Dùng (24/11/2026)

1. **Mức VAT: 8%** (cấu hình `BILLING_VAT_RATE_PERCENT`, đổi được không cần sửa code). Dữ liệu mẫu cũ tính 10% vẫn giữ nguyên vì là chứng từ cũ.
2. **Hiện tên chủ tài khoản** cạnh QR. _Còn chờ_: người dùng cung cấp tên chủ tài khoản MB Bank (in hoa, không dấu) để điền `VIETQR_ACCOUNT_NAME`. Nếu chưa có, ô tên để trống và giao diện ẩn dòng tên.
3. **Nội dung chuyển khoản**: `Thanh toan <mã hóa đơn> <biển số> <tên chủ xe>`. Bỏ dấu vì chuẩn chuyển khoản liên ngân hàng chỉ nhận ký tự không dấu; một số app ngân hàng có thể cắt bớt nội dung dài, nên tên chủ xe được cắt trước để mã hóa đơn luôn còn đủ.
4. **Số tài khoản** `09639438720811`: người dùng đã xác nhận đúng (24/11/2026). AC-13 vẫn quét thử để kiểm tra mã QR.
5. Khách tự xem QR trên màn của khách: ngoài phạm vi.

<!-- Mục 7 "Kết Quả Hội Tụ" do /converge thêm vào, không viết sẵn. -->
