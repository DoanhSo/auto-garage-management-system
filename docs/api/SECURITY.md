# API auth, tài khoản và phân quyền (Keycloak OIDC Resource Server)

Backend theo 7 tầng: `AuthController`/`AuthServiceImpl` và `UserController`/`UserServiceImpl`, MapStruct `UserMapper`, `UserRepository` JPA và `common/security`. Package gốc `com.Group13_65CNTT.AutoGarage`; Java 21/Spring Boot 4.1.1.

## Envelope chuẩn

```json
{"code":1000,"message":"Success","success":true,"data":{"id":1,"identityId":"550e8400-e29b-41d4-a716-446655440000"},"timestamp":"2026-10-22T00:00:00Z","path":"/api/v1/auth/me"}
```

## Kiến trúc Keycloak OIDC & OAuth2 Resource Server

- **Identity Provider (IdP):** Keycloak 26 (Quarkus) kết nối container PostgreSQL 16 độc lập (`keycloak-postgres` trong `compose.yaml`), cấu hình sẵn tại [`docker/keycloak/realm-export.json`](../../docker/keycloak/realm-export.json).
- **Cấp phát & làm mới token:** Form hiện tại dùng password grant tới Keycloak; helper Authorization Code + PKCE vẫn được giữ. Sau đăng nhập, `POST /api/v1/auth/session` nhận Bearer và refresh token, đổi token và kiểm tra cùng subject trước khi đặt cookie HttpOnly. `POST /api/v1/auth/session/refresh` xoay cookie và trả access token trong ApiResponse; `DELETE /api/v1/auth/session` xóa cookie/thu hồi phiên. Refresh token không được trả trong body của session bridge hoặc lưu trong browser storage. Chi tiết tại [KEYCLOAK_SETUP.md](../KEYCLOAK_SETUP.md).
- **Cookie & CSRF:** Cookie phiên `AG_REFRESH` có HttpOnly, SameSite=Strict, Path=/api/v1/auth/session, Secure theo cấu hình (mặc định true; compose HTTP local false). Session bridge yêu cầu Origin khớp allowlist cho cả request cùng origin. Chỉ session bridge bật CORS credentials; API nghiệp vụ vẫn yêu cầu Bearer. Client chờ khôi phục token và xác thực `/auth/me` trước khi mở router, không chuyển về login khi provider chỉ tạm thời 503.
- **Xác thực Token tại Backend (RS256 & JWKS):**
  - `IdentityConfiguration` cấu hình `NimbusJwtDecoder.withJwkSetUri(properties.jwkSetUri()).jwsAlgorithm(SignatureAlgorithm.RS256).build()`.
  - `KeycloakJwtAuthenticationConverter` trích xuất vai trò từ `realm_access.roles` (hoặc claim `role`) và ánh xạ sang `ROLE_<ROLE>` trong `SecurityContextHolder`.
  - `AccountTokenValidator` xác minh chữ ký bất đối xứng, `iss`, `aud`, `exp`, `iat`, `jti`, đối chiếu tài khoản trong bảng `users` (qua `identity_id` hoặc `preferred_username`), kiểm tra trạng thái `is_active`, `deleted_at`, `role` và `auth_version`.
  - `CurrentUserProvider` ánh xạ `JwtAuthenticationToken` trong `SecurityContextHolder` về `users.id` (`long`) để giữ nguyên tính tương thích với toàn bộ các tầng nghiệp vụ và kiểm soát truy cập đối tượng (I01).

## Endpoint

- `GET /api/v1/auth/me`: Yêu cầu Bearer JWT hợp lệ từ Keycloak. Trả về `200 UserResponse` của chính người dùng đang đăng nhập; tự động liên kết `identity_id` (Keycloak `sub` UUID) và cập nhật `last_login_at` trong lần truy cập đầu tiên.
- `POST /api/v1/auth/logout`: Yêu cầu Bearer JWT hợp lệ. Tăng `auth_version` của tài khoản và ghi audit `AUTH_LOGOUT_ALL`, thu hồi tức thì mọi token đã cấp của người dùng đó trên Resource Server.
- `POST /api/v1/customers/{id}/account`: `ADMIN` hoặc `RECEPTIONIST`, body `username`, `email` (tùy chọn, mặc định email hồ sơ), `password` (theo `PasswordPolicy`). Tạo người dùng Keycloak vai trò CUSTOMER, dòng `users` có `identity_id` và gán `customers.user_id`. Từ chối khi khách ngừng hoạt động hoặc đã có tài khoản; trùng tên đăng nhập/email trả `DUPLICATE_RESOURCE`. Nhật ký `CUSTOMER_ACCOUNT_CREATED`.
- `POST /api/v1/customers/{id}/account/link`: `ADMIN` hoặc `RECEPTIONIST`, body `sourceCustomerId`. Chuyển tài khoản của hồ sơ nguồn (thường là hồ sơ `CUS-OIDC-…` do khách tự đăng ký) sang hồ sơ `{id}` và ngừng hoạt động hồ sơ nguồn. Từ chối khi hồ sơ nguồn còn xe, lịch hẹn, phiếu sửa chữa, hóa đơn hoặc bảo hành. Nhật ký `CUSTOMER_ACCOUNT_LINKED`.
- `GET /api/v1/billing/payments/vietqr?invoiceId=&amount=`: `ADMIN` hoặc `RECEPTIONIST`. Trả chuỗi VietQR (Napas 247) để khách chuyển khoản đúng số tiền vào tài khoản cấu hình `garage.billing.vietqr.*`, nội dung `Thanh toan <mã hóa đơn> <biển số> <tên chủ xe>`. Số tiền phải là đồng nguyên, > 0 và ≤ số còn nợ; hóa đơn hủy hoặc đã thu đủ trả `PAYMENT_BLOCKED` (2025); chưa cấu hình số tài khoản trả `PAYMENT_QR_NOT_CONFIGURED` (2029). Chỉ sinh mã, không ghi nhận thanh toán.
- `GET /api/v1/payroll/my-payslips`: `ADMIN`, `RECEPTIONIST`, `TECHNICIAN` hoặc `WAREHOUSE_STAFF`. Chỉ trả phiếu lương đã công bố của chính người gọi (theo hồ sơ nhân viên gắn tài khoản). Các endpoint quản lý kỳ lương vẫn chỉ `ADMIN`, `RECEPTIONIST`; duyệt và chi trả chỉ `ADMIN`.
- `POST /api/v1/admin/users`: `ADMIN`, body `username`, `email`, `fullName`, `role`, và `identityId` (tùy chọn). Trả `201/1001` và header `Location`.
- `GET /api/v1/admin/users`: `ADMIN`, hỗ trợ `keyword`, `active`, `page`, `size`, `sortBy`, `sortDir` với allowlist sort (`id`, `username`, `fullName`, `role`, `active`, `createdAt`).
- `GET /api/v1/admin/users/{id}`: `ADMIN`, trả `200 UserResponse` hoặc `404`.
- `PUT /api/v1/admin/users/{id}`: `ADMIN`, bắt buộc `fullName`, `role`, `active`, `version`. Đổi `role` hoặc `active` tự động tăng `auth_version` để thu hồi token cũ.
- `DELETE /api/v1/admin/users/{id}?version=...`: `ADMIN`, soft-delete (`deleted_at`), đặt `is_active = false`, tăng `auth_version` thu hồi token và giữ toàn vẹn khóa ngoại lịch sử.
