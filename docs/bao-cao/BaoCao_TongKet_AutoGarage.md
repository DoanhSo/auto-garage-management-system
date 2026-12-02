[[COVER]]
^ BỘ NÔNG NGHIỆP VÀ MÔI TRƯỜNG
^ TRƯỜNG ĐẠI HỌC THỦY LỢI
^ KHOA CÔNG NGHỆ THÔNG TIN
= 
= 
= 
^ BÁO CÁO BÀI TẬP LỚN
^ MÔN: CHUYÊN ĐỀ CÔNG NGHỆ THÔNG TIN
= 
^^ XÂY DỰNG HỆ THỐNG QUẢN LÝ GARA Ô TÔ AUTOGARAGE
= 
= 
= Giảng viên hướng dẫn: Hoàng Quốc Dũng
= Nhóm sinh viên thực hiện: Nhóm 13 – Lớp 65CNTT
= 
| STT | Mã sinh viên | Họ và tên |
|---|---|---|
| 1 | 2351060429 | Nguyễn Quốc Doanh (nhóm trưởng) |
| 2 | 2351060435 | Nguyễn Thái Dương |
| 3 | 2351060446 | Lê Hữu Hiệu |
| 4 | 2351060467 | Thân Đức Minh |
= 
= 
= 
= Hà Nội, tháng 11 năm 2026
[[/COVER]]

# LỜI CẢM ƠN

Trước hết, nhóm em xin gửi lời cảm ơn chân thành đến thầy Hoàng Quốc Dũng, giảng viên hướng dẫn môn Chuyên đề công nghệ thông tin. Trong suốt quá trình thực hiện bài tập lớn, thầy đã định hướng đề tài, góp ý cho từng giai đoạn phân tích, thiết kế và giúp nhóm nhìn ra những điểm cần hoàn thiện.

Nhóm em cũng xin cảm ơn các thầy cô Khoa Công nghệ thông tin, Trường Đại học Thủy lợi đã trang bị cho chúng em nền tảng kiến thức về phân tích thiết kế hệ thống, cơ sở dữ liệu và công nghệ phần mềm. Đó là cơ sở để nhóm có thể hoàn thành đề tài này.

Do thời gian và kinh nghiệm còn hạn chế, báo cáo không tránh khỏi thiếu sót. Nhóm em rất mong nhận được ý kiến đóng góp của thầy để sản phẩm và báo cáo được hoàn thiện hơn.

Nhóm em xin chân thành cảm ơn!

# LỜI MỞ ĐẦU

Ngành dịch vụ sửa chữa và bảo dưỡng ô tô tại Việt Nam phát triển nhanh cùng với số lượng xe cá nhân tăng mạnh. Tuy vậy, nhiều gara vừa và nhỏ vẫn quản lý bằng sổ giấy, bảng tính rời rạc và tin nhắn. Cách làm này khiến thông tin về khách, xe, báo giá, phụ tùng và công nợ bị phân tán, dễ sai sót và khó tra cứu khi cần.

Xuất phát từ thực tế đó, nhóm em chọn đề tài **"Xây dựng hệ thống quản lý gara ô tô AutoGarage"**. Hệ thống là một ứng dụng web số hóa toàn bộ vòng đời của chiếc xe tại gara: từ đặt lịch, tiếp nhận, chẩn đoán, báo giá, thi công, kiểm tra chất lượng, lập hóa đơn, thu tiền đến bàn giao và bảo hành.

Báo cáo được trình bày thành ba phần chính:

- **Phần 1. Mục tiêu**: bối cảnh, mục tiêu tổng quan, các mục tiêu cụ thể, phạm vi và đối tượng sử dụng.
- **Phần 2. Mô hình kiến trúc, danh sách tính năng và công nghệ sử dụng**: phân tích yêu cầu, mô hình Use Case, kiến trúc hệ thống, thiết kế cơ sở dữ liệu (ERD), các luồng xử lý chính, danh sách tính năng và công nghệ.
- **Phần 3. Kết quả đạt được**: đối chiếu với mục tiêu, những gì đã làm được, những gì chưa làm được và kế hoạch cải thiện, phát triển.

# MỤC LỤC

[[TOC]]

# DANH MỤC HÌNH

[[LOF]]

# DANH MỤC BẢNG

[[LOT]]

# DANH MỤC TỪ VIẾT TẮT

| Từ viết tắt | Ý nghĩa |
|---|---|
| API | Giao diện lập trình ứng dụng (Application Programming Interface) |
| CSDL | Cơ sở dữ liệu |
| ERD | Sơ đồ thực thể – liên kết (Entity Relationship Diagram) |
| JWT | Chuỗi xác thực dạng JSON có chữ ký (JSON Web Token) |
| KTV | Kỹ thuật viên |
| NCC | Nhà cung cấp |
| QC | Kiểm tra chất lượng sau sửa chữa (Quality Control) |
| REST | Kiểu kiến trúc dịch vụ web dựa trên giao thức HTTP |
| UC | Ca sử dụng (Use Case) |
| UML | Ngôn ngữ mô hình hóa thống nhất (Unified Modeling Language) |
| VAT | Thuế giá trị gia tăng |
| VietQR | Chuẩn mã QR chuyển khoản liên ngân hàng tại Việt Nam (Napas 247) |

# PHẦN 1. MỤC TIÊU

Phần này trình bày bối cảnh hình thành đề tài, mục tiêu tổng quan mà hệ thống hướng tới, các mục tiêu cụ thể có thể đo lường được, phạm vi đề tài và các nhóm người dùng của hệ thống.

## 1.1. Bối cảnh và lý do chọn đề tài

Gara trong đề tài là một gara ô tô có một chi nhánh, nhiều khoang sửa chữa và nhiều nhân viên. Gara phục vụ cả khách đặt lịch trước lẫn khách đến trực tiếp. Mỗi lần sửa chữa, chiếc xe đi qua một chuỗi bước dài do nhiều người phụ trách: lễ tân tiếp nhận và ghi hiện trạng, kỹ thuật viên chẩn đoán, lễ tân lập báo giá để khách duyệt, kho xuất phụ tùng, kỹ thuật viên thi công, kiểm tra chất lượng, lập hóa đơn, thu tiền, bàn giao xe và theo dõi bảo hành.

Khi các bước này được ghi bằng giấy, bảng tính và tin nhắn, gara thường xuyên gặp các vấn đề được tổng hợp trong Bảng 1.1.

Bảng 1.1. Các vấn đề của gara khi quản lý thủ công

| STT | Vấn đề | Hậu quả |
|---|---|---|
| 1 | Xếp lịch bằng tay, không biết khoang và thợ nào đang rảnh | Trùng khoang, trùng thợ, khách phải chờ lâu |
| 2 | Báo giá miệng hoặc trên giấy, khách không duyệt từng hạng mục | Tranh cãi khi thanh toán, khó chứng minh khách đã đồng ý |
| 3 | Giữ và xuất phụ tùng không có chứng từ | Tồn kho trên sổ lệch thực tế, thất thoát vật tư |
| 4 | Thu tiền nhiều lần, ghi tay; thuế tính không thống nhất | Khó đối soát công nợ khách và nhà cung cấp |
| 5 | Không lưu kết quả kiểm tra chất lượng, ảnh hiện trạng, linh kiện đã thay | Thiếu căn cứ khi khách yêu cầu bảo hành |
| 6 | Giờ công và ca làm tính thủ công | Tính lương, hoa hồng chậm và dễ sai |
| 7 | Không có số liệu tổng hợp | Chủ gara không nắm được doanh thu, công nợ, hiệu suất |

Từ những vấn đề trên, nhóm em nhận thấy nhu cầu cần có một hệ thống tập trung, liên kết toàn bộ dữ liệu theo từng lần sửa chữa. Đây là lý do nhóm chọn đề tài xây dựng hệ thống quản lý gara ô tô AutoGarage.

## 1.2. Mục tiêu tổng quan

Mục tiêu tổng quan của đề tài là **xây dựng một hệ thống web số hóa toàn bộ vòng đời của chiếc xe tại gara**: từ đặt lịch, tiếp nhận, chẩn đoán, báo giá, thi công, kiểm tra chất lượng, hóa đơn, thanh toán, bàn giao đến bảo hành và chăm sóc khách hàng. Hệ thống dùng một nguồn dữ liệu duy nhất cho năm nhóm người dùng (quản trị viên, lễ tân, nhân viên kho, kỹ thuật viên và khách hàng). Dữ liệu phải chính xác ngay cả khi nhiều người thao tác cùng lúc, và mọi thao tác quan trọng đều được ghi vết.

## 1.3. Mục tiêu cụ thể

Từ mục tiêu tổng quan, nhóm xác định 11 mục tiêu cụ thể, mỗi mục tiêu có tiêu chí hoàn thành rõ ràng để đối chiếu ở Phần 3 (Bảng 1.2).

Bảng 1.2. Các mục tiêu cụ thể của đề tài

| Mã | Mục tiêu cụ thể | Tiêu chí hoàn thành | Use case |
|---|---|---|---|
| MT1 | Xác thực tập trung, phân quyền theo vai trò và theo từng đối tượng dữ liệu | Đăng nhập qua máy chủ định danh; mọi chức năng kiểm tra quyền ở máy chủ; khách chỉ xem dữ liệu của mình; khóa tài khoản thì phiên cũ hết hiệu lực ngay | UC01–UC03 |
| MT2 | Quản lý khách hàng, phương tiện, đổi chủ xe và lịch sử sửa chữa | Thêm, sửa, tìm kiếm khách và xe; biển số không trùng; tra lịch sử theo xe | UC04–UC05, UC38 |
| MT3 | Đặt lịch, tiếp nhận xe, điều phối khoang, phân công kỹ thuật viên | Đặt, dời, hủy lịch; không xếp trùng khoang hoặc thợ khi thao tác đồng thời; lưu ảnh hiện trạng | UC07–UC11 |
| MT4 | Chẩn đoán, báo giá, khách duyệt từng hạng mục, báo giá phát sinh | Khách duyệt hoặc từ chối từng dòng; chỉ dòng được duyệt mới được thi công | UC12–UC15 |
| MT5 | Thi công có bấm giờ, kiểm tra chất lượng và làm lại | Bắt đầu, tạm dừng, tiếp tục, hoàn thành; giờ công tự trừ thời gian dừng; QC không đạt thì làm lại | UC16–UC19, UC27 |
| MT6 | Quản lý kho đầy đủ chứng từ | Nhập, giữ, xuất, trả, điều chỉnh, đối soát; tồn kho không âm; giá vốn bình quân | UC20–UC26 |
| MT7 | Hóa đơn, thuế, thu tiền, công nợ, chi nhà cung cấp, bàn giao | Hóa đơn chốt dữ liệu không sửa được; thuế theo một mức VAT; mã giao dịch không trùng; có mã QR chuyển khoản đúng số tiền | UC28–UC31 |
| MT8 | Bảo hành, thông báo và nhắc bảo dưỡng | Tự tạo sổ bảo hành khi bàn giao; khách gửi yêu cầu bảo hành; nhắc bảo dưỡng theo chu kỳ | UC32–UC35 |
| MT9 | Ca làm, chấm công, lương và hoa hồng | Đăng ký ca, vào ca/ra ca, kỳ lương theo ca, giờ công và hoa hồng theo phiếu | UC37 |
| MT10 | Báo cáo quản trị và nhật ký kiểm toán | Doanh thu, thu chi, giờ công, công nợ, tồn kho theo kỳ; xuất tệp CSV; ghi lại ai làm gì, lúc nào | UC36 |
| MT11 | Chất lượng phần mềm | Toàn vẹn dữ liệu khi thao tác đồng thời; kiểm thử tự động trên CSDL thật | — |

## 1.4. Phạm vi đề tài

Đề tài tập trung vào một gara có **một chi nhánh và một kho tổng**, với nhiều khoang sửa chữa và nhiều nhân viên. Hệ thống được xây dựng dưới dạng ứng dụng web, dùng được trên máy tính và trình duyệt điện thoại.

Các nội dung **nằm ngoài phạm vi** gồm: quản lý nhiều chi nhánh, hóa đơn điện tử theo quy định của cơ quan thuế, kết nối trực tiếp với ngân hàng để tự đối soát tiền về, và ứng dụng di động cài đặt riêng.

## 1.5. Đối tượng sử dụng

Hệ thống phục vụ năm nhóm người dùng, tương ứng năm vai trò trong hệ thống (Bảng 1.3). Riêng kỹ thuật viên có thể được cấp thêm quyền kiểm tra chất lượng.

Bảng 1.3. Các vai trò người dùng của hệ thống

| Vai trò | Công việc chính trên hệ thống |
|---|---|
| Quản trị viên (chủ gara) | Quản lý tài khoản và phân quyền; duyệt các trường hợp ngoại lệ; chi tiền nhà cung cấp; quyết định bảo hành; hủy hóa đơn; xem mọi báo cáo và nhật ký |
| Lễ tân (cố vấn dịch vụ) | Đón khách, đặt và điều phối lịch, tiếp nhận xe, xếp khoang, phân công thợ, lập báo giá, lập hóa đơn, thu tiền, bàn giao xe; tạo hoặc nối tài khoản cho khách |
| Nhân viên kho | Quản lý phụ tùng và nhà cung cấp; nhập mua, giữ hàng, xuất cho sửa chữa, nhập trả, điều chỉnh và đối soát tồn kho |
| Kỹ thuật viên | Chẩn đoán, bấm giờ thi công, hoàn thành công việc; kiểm tra chất lượng nếu được cấp quyền; đăng ký ca, xem lương |
| Khách hàng | Tự đăng ký, quản lý xe, đặt lịch, duyệt từng hạng mục báo giá, theo dõi tiến độ, xem hóa đơn, gửi yêu cầu bảo hành |

# PHẦN 2. MÔ HÌNH KIẾN TRÚC, DANH SÁCH TÍNH NĂNG VÀ CÔNG NGHỆ SỬ DỤNG

Phần này trình bày kết quả phân tích và thiết kế hệ thống. Trước hết là phân tích yêu cầu và mô hình Use Case. Tiếp theo là mô hình kiến trúc, thiết kế cơ sở dữ liệu và các luồng xử lý chính. Cuối cùng là danh sách tính năng đã xây dựng và các công nghệ được sử dụng.

## 2.1. Phân tích yêu cầu

### 2.1.1. Quy trình nghiệp vụ tổng quát

Quy trình nghiệp vụ trung tâm của gara là vòng đời của một phiếu sửa chữa (Hình 2.1). Khi xe đến gara, lễ tân tiếp nhận xe, ghi số km, mức nhiên liệu, lời mô tả của khách và chụp ảnh hiện trạng. Kỹ thuật viên chẩn đoán và ghi kết luận. Lễ tân lập báo giá gồm các hạng mục dịch vụ và phụ tùng, gửi cho khách duyệt từng dòng. Sau khi khách duyệt, phụ tùng được giữ và xuất kho, kỹ thuật viên bấm giờ thi công. Khi mọi công việc hoàn thành, xe được kiểm tra chất lượng; nếu không đạt thì làm lại. Khi đạt, lễ tân lập hóa đơn, thu tiền và bàn giao xe, đồng thời hệ thống tự tạo sổ bảo hành cho các linh kiện đã thay.

![Hình 2.1. Sơ đồ hoạt động từ tiếp nhận xe đến bàn giao](img/hd-a2.png){w=13}

### 2.1.2. Yêu cầu chức năng

Các yêu cầu chức năng được nhóm thành bảy phân hệ, tương ứng 38 use case (Bảng 2.1).

Bảng 2.1. Yêu cầu chức năng theo phân hệ

| Phân hệ | Use case | Nội dung chính |
|---|---|---|
| Tài khoản và danh mục | UC01–UC06 | Đăng nhập, đăng xuất, tài khoản và vai trò, khách hàng, phương tiện, dịch vụ và gói |
| Lịch hẹn và tiếp nhận | UC07–UC12 | Đặt, dời, hủy lịch; tiếp nhận xe và hiện trạng; điều phối khoang; phân công; chẩn đoán |
| Báo giá và thi công | UC13–UC19 | Lập và gửi báo giá, khách duyệt từng dòng, báo giá phát sinh, bấm giờ, hoàn thành việc |
| Kho phụ tùng | UC20–UC26 | Nhà cung cấp, phụ tùng, nhập mua và đầu kỳ, giữ hàng, xuất, trả, điều chỉnh tồn |
| QC, tài chính, bàn giao | UC27–UC31 | Kiểm tra chất lượng và làm lại, hóa đơn, thu tiền khách, chi nhà cung cấp, bàn giao |
| Hậu mãi | UC32–UC35, UC38 | Yêu cầu và quyết định bảo hành, thông báo, nhắc bảo dưỡng, tra cứu lịch sử xe |
| Quản trị | UC36–UC37 | Báo cáo quản trị, ca làm và khoang sửa chữa |

### 2.1.3. Yêu cầu phi chức năng

Bên cạnh chức năng, hệ thống cần đáp ứng các yêu cầu phi chức năng trong Bảng 2.2.

Bảng 2.2. Yêu cầu phi chức năng

| Yêu cầu | Cách đáp ứng |
|---|---|
| Bảo mật theo đối tượng | Mọi quyền được kiểm tra ở máy chủ trên từng khách, xe, phiếu, ảnh; không chỉ dựa vào việc ẩn menu |
| Toàn vẹn tiền tệ | Tiền lưu dạng số thập phân chính xác, làm tròn nửa lên theo từng dòng |
| An toàn khi đồng thời | Khóa bản ghi trước khi kiểm tra trùng khoang, tồn kho, bấm giờ; ràng buộc duy nhất ở CSDL |
| Chống thao tác lặp | Mỗi yêu cầu ghi tiền hoặc kho mang một khóa yêu cầu; gửi lại không tạo bản ghi trùng |
| Thông báo tin cậy | Thông báo được ghi cùng giao dịch nghiệp vụ, tác vụ nền gửi sau và tự thử lại |
| Kiểm toán | Thao tác nhạy cảm được ghi nhật ký; không ghi mật khẩu hay thông tin nhạy cảm |
| Bảo toàn lịch sử | Không xóa vật lý dữ liệu đã có giao dịch; hóa đơn và sổ kho không sửa đè |
| Thời gian thống nhất | Thời điểm lưu theo giờ chuẩn quốc tế, hiển thị theo múi giờ của gara |

## 2.2. Mô hình Use Case

### 2.2.1. Tác nhân

Hệ thống có năm tác nhân là con người, ứng với năm vai trò ở Bảng 1.3. Ngoài ra còn hai tác nhân hệ thống: **tác vụ nền** (nhắc bảo dưỡng, gửi thông báo theo hàng đợi) và **hệ thống** (tự động giữ phụ tùng khi khách duyệt báo giá). Các tác nhân ngoài hệ thống gồm nhà cung cấp, ngân hàng (qua mã VietQR) và máy chủ định danh.

### 2.2.2. Sơ đồ Use Case tổng quát

Hình 2.2 thể hiện quan hệ giữa các tác nhân và bảy gói chức năng của hệ thống. Quản trị viên có quyền trên hầu hết các gói. Lễ tân là tác nhân trung tâm của quy trình vận hành. Khách hàng tham gia ở các bước đặt lịch, duyệt báo giá, thanh toán và bảo hành.

![Hình 2.2. Sơ đồ Use Case tổng quát](img/uc-00-tong-quat.png){w=15}

### 2.2.3. Sơ đồ Use Case theo phân hệ

Các hình từ Hình 2.3 đến Hình 2.8 chi tiết hóa từng gói chức năng. Những use case được bổ sung trong quá trình phát triển (tạo và nối tài khoản cho khách, chụp ảnh hiện trạng, tính VAT, tạo mã VietQR) được tô màu vàng nhạt.

![Hình 2.3. Use Case phân hệ tài khoản và danh mục](img/uc-01-tai-khoan.png){w=13}

![Hình 2.4. Use Case phân hệ lịch hẹn và tiếp nhận xe](img/uc-02-lich-hen.png){w=13}

![Hình 2.5. Use Case phân hệ báo giá và thi công](img/uc-03-bao-gia.png){w=13}

![Hình 2.6. Use Case phân hệ quản lý kho phụ tùng](img/uc-04-kho.png){w=13}

![Hình 2.7. Use Case phân hệ QC, hóa đơn, thanh toán và bàn giao](img/uc-05-tai-chinh.png){w=13}

![Hình 2.8. Use Case phân hệ hậu mãi và quản trị](img/uc-06-hau-mai.png){w=13}

### 2.2.4. Danh sách use case

Bảng 2.3 liệt kê đầy đủ 38 use case cùng tác nhân chính và tác nhân phụ.

Bảng 2.3. Danh sách use case của hệ thống

| Mã | Tên use case | Tác nhân chính | Tác nhân phụ |
|---|---|---|---|
| UC01 | Đăng nhập | Mọi vai trò | — |
| UC02 | Đăng xuất | Mọi vai trò | — |
| UC03 | Quản lý tài khoản và vai trò | Quản trị viên | — |
| UC04 | Quản lý hồ sơ khách hàng | Lễ tân, Quản trị viên | Khách hàng |
| UC05 | Quản lý phương tiện | Lễ tân, Quản trị viên | Khách hàng |
| UC06 | Quản lý dịch vụ và gói | Quản trị viên | — |
| UC07 | Đặt lịch hẹn | Khách hàng | Lễ tân |
| UC08 | Xác nhận, dời hoặc hủy lịch | Lễ tân, Quản trị viên | Khách hàng |
| UC09 | Tiếp nhận xe và hiện trạng | Lễ tân, Quản trị viên | Khách hàng |
| UC10 | Điều phối xe đến khoang | Lễ tân, Quản trị viên | Kỹ thuật viên |
| UC11 | Phân công kỹ thuật viên | Lễ tân, Quản trị viên | Kỹ thuật viên |
| UC12 | Ghi chẩn đoán kỹ thuật | Kỹ thuật viên | Lễ tân |
| UC13 | Lập và gửi báo giá | Lễ tân, Quản trị viên | Khách hàng |
| UC14 | Khách duyệt từng hạng mục | Khách hàng | Lễ tân |
| UC15 | Lập báo giá phát sinh | Lễ tân, Quản trị viên | Kỹ thuật viên, Khách hàng |
| UC16 | Bắt đầu công việc và bấm giờ | Kỹ thuật viên | — |
| UC17 | Tạm dừng công việc | Kỹ thuật viên | — |
| UC18 | Tiếp tục công việc | Kỹ thuật viên | — |
| UC19 | Hoàn thành công việc | Kỹ thuật viên | Quản trị viên |
| UC20 | Quản lý nhà cung cấp | Nhân viên kho, Quản trị viên | — |
| UC21 | Quản lý phụ tùng vật tư | Nhân viên kho, Quản trị viên | — |
| UC22 | Nhập kho mua hàng hoặc đầu kỳ | Nhân viên kho | Quản trị viên |
| UC23 | Giữ phụ tùng sau khi khách duyệt | Hệ thống | Lễ tân, Nhân viên kho |
| UC24 | Xuất phụ tùng cho sửa chữa | Nhân viên kho | Kỹ thuật viên |
| UC25 | Trả phụ tùng chưa sử dụng | Nhân viên kho | Kỹ thuật viên |
| UC26 | Điều chỉnh tồn kho | Nhân viên kho | Quản trị viên |
| UC27 | Kiểm tra chất lượng và làm lại | Kỹ thuật viên (có quyền QC), Quản trị viên | Kỹ thuật viên |
| UC28 | Lập và phát hành hóa đơn | Lễ tân, Quản trị viên | Khách hàng |
| UC29 | Ghi nhận thanh toán khách | Lễ tân, Quản trị viên | Khách hàng |
| UC30 | Thanh toán nhà cung cấp | Quản trị viên | Nhà cung cấp |
| UC31 | Bàn giao xe và đóng phiếu | Lễ tân, Quản trị viên | Khách hàng |
| UC32 | Tiếp nhận yêu cầu bảo hành | Khách hàng | Lễ tân |
| UC33 | Quyết định và xử lý bảo hành | Quản trị viên | Kỹ thuật viên |
| UC34 | Chăm sóc khách, theo dõi thông báo | Lễ tân, Quản trị viên | Khách hàng |
| UC35 | Nhắc bảo dưỡng và hạn bảo hành | Tác vụ nền | Lễ tân |
| UC36 | Báo cáo quản trị | Quản trị viên | Lễ tân, Nhân viên kho |
| UC37 | Ca làm và khoang sửa chữa | Quản trị viên | Lễ tân |
| UC38 | Tra cứu lịch sử xe | Khách hàng | Lễ tân, Quản trị viên |

### 2.2.5. Đặc tả một số use case tiêu biểu

Năm use case dưới đây được chọn vì nằm trên luồng nghiệp vụ chính và chứa nhiều quy tắc quan trọng.

Bảng 2.4. Đặc tả use case UC01 – Đăng nhập

| Mục | Nội dung |
|---|---|
| Tác nhân | Mọi vai trò |
| Mô tả | Người dùng đăng nhập để sử dụng các chức năng theo vai trò |
| Tiền điều kiện | Tài khoản đã tồn tại và đang hoạt động |
| Luồng chính | 1. Người dùng nhập tên đăng nhập và mật khẩu; trình duyệt gửi trực tiếp thông tin xác thực tới máy chủ định danh (mật khẩu không đi qua máy chủ ứng dụng). 2. Máy chủ định danh xác thực tài khoản và trả về chuỗi xác thực ký số RS256. 3. Khi trình duyệt gọi API kèm chuỗi xác thực, máy chủ ứng dụng tải khóa công khai từ máy chủ định danh (theo chiều đọc một chiều) để kiểm tra chữ ký và hạn dùng. 4. Máy chủ ứng dụng đối chiếu tài khoản trong CSDL nghiệp vụ (còn hoạt động, chưa bị xóa, đúng phiên bản quyền) và trả dữ liệu phù hợp vai trò |
| Luồng ngoại lệ | Sai mật khẩu: báo "Tên đăng nhập hoặc mật khẩu không đúng". Tài khoản bị khóa hoặc đổi vai trò: phiên cũ bị từ chối ngay, yêu cầu đăng nhập lại |
| Hậu điều kiện | Người dùng có phiên làm việc hợp lệ; thời điểm đăng nhập được ghi nhận |

Bảng 2.5. Đặc tả use case UC09 – Tiếp nhận xe và hiện trạng

| Mục | Nội dung |
|---|---|
| Tác nhân | Lễ tân (chính), khách hàng (phụ) |
| Mô tả | Lễ tân tạo phiếu sửa chữa khi xe vào xưởng và ghi nhận hiện trạng |
| Tiền điều kiện | Khách và xe đã có hồ sơ, hoặc được tạo mới ngay khi tiếp nhận |
| Luồng chính | 1. Lễ tân chọn lịch hẹn hoặc khách đến trực tiếp. 2. Nhập số km, mức nhiên liệu, lời mô tả của khách. 3. Đính kèm ảnh hiện trạng bằng cách chọn tệp hoặc chụp trực tiếp bằng camera. 4. Hệ thống tạo phiếu ở trạng thái "Mới tiếp nhận" và giải phóng khoang đã giữ cho lịch hẹn |
| Luồng thay thế | Trình duyệt không cho dùng camera: hệ thống báo lý do và cho chọn ảnh từ thiết bị |
| Hậu điều kiện | Phiếu sửa chữa được tạo; một lịch hẹn chỉ sinh tối đa một phiếu |

Bảng 2.6. Đặc tả use case UC14 – Khách duyệt từng hạng mục

| Mục | Nội dung |
|---|---|
| Tác nhân | Khách hàng (chính), lễ tân (phụ) |
| Mô tả | Khách xem báo giá và quyết định đồng ý hoặc từ chối từng dòng |
| Tiền điều kiện | Báo giá đã được gửi cho khách |
| Luồng chính | 1. Khách mở báo giá của xe mình. 2. Hệ thống hiển thị các dòng kèm tạm tính, VAT và tổng tiền. 3. Khách chọn đồng ý hoặc từ chối từng dòng và xác nhận. 4. Hệ thống tạo công việc cho dòng được duyệt và giữ phụ tùng tương ứng; phiếu chuyển sang "Đã duyệt" |
| Luồng ngoại lệ | Khách từ chối toàn bộ: phiếu quay lại bước chẩn đoán. Không đủ tồn kho để giữ: báo lý do, dòng đó chờ nhập hàng |
| Hậu điều kiện | Chỉ các dòng được duyệt mới được thi công và tính tiền |

Bảng 2.7. Đặc tả use case UC28 – Lập và phát hành hóa đơn

| Mục | Nội dung |
|---|---|
| Tác nhân | Lễ tân, quản trị viên |
| Mô tả | Lập hóa đơn từ các công việc đã hoàn thành và phụ tùng đã xuất |
| Tiền điều kiện | Kiểm tra chất lượng gần nhất đạt; mọi công việc đã xong; đã xuất đủ phụ tùng; không còn đồng hồ bấm giờ đang chạy |
| Luồng chính | 1. Lễ tân chọn phiếu và mở hộp phát hành hóa đơn. 2. Hệ thống tính tạm tính từ các dòng đã duyệt, trừ chiết khấu, tính VAT 8% trên số tiền sau chiết khấu. 3. Hệ thống chụp lại thông tin khách, xe và giá tại thời điểm phát hành. 4. Phiếu chuyển sang "Đã lập hóa đơn" |
| Luồng ngoại lệ | Chưa đủ điều kiện: hệ thống liệt kê từng điều kiện còn thiếu (ví dụ phụ tùng chưa xuất) |
| Hậu điều kiện | Hóa đơn không sửa được; muốn thay đổi phải hủy và lập lại |

Bảng 2.8. Đặc tả use case UC29 – Ghi nhận thanh toán khách (có mã VietQR)

| Mục | Nội dung |
|---|---|
| Tác nhân | Lễ tân (chính), khách hàng (phụ) |
| Mô tả | Ghi nhận tiền khách trả cho hóa đơn, có thể trả nhiều lần |
| Tiền điều kiện | Hóa đơn chưa bị hủy và còn nợ |
| Luồng chính | 1. Lễ tân mở form thu tiền, hệ thống đề xuất số tiền còn nợ. 2. Lễ tân chọn phương thức. Với chuyển khoản hoặc VietQR, hệ thống hiển thị mã QR mang đúng số tiền, tài khoản MB Bank của gara và nội dung "Thanh toan mã hóa đơn, biển số, tên chủ xe". 3. Khách quét mã bằng ứng dụng ngân hàng và chuyển tiền. 4. Lễ tân xác nhận tiền đã về và ghi nhận. 5. Hệ thống sinh mã giao dịch không trùng, cập nhật công nợ |
| Luồng ngoại lệ | Số tiền lớn hơn số còn nợ hoặc không phải số đồng nguyên: hệ thống ẩn mã QR và báo lý do |
| Hậu điều kiện | Hóa đơn chuyển sang "Thanh toán một phần" hoặc "Đã thanh toán" |

### 2.2.6. Các quy tắc nghiệp vụ chính

Trong quá trình phân tích, nhóm xác định 24 quy tắc nghiệp vụ. Bảng 2.9 tóm tắt những quy tắc quan trọng nhất.

Bảng 2.9. Các quy tắc nghiệp vụ chính

| Mã | Quy tắc | Nội dung |
|---|---|---|
| BR02 | Quyền theo đối tượng | Kiểm tra vai trò và quyền trên từng khách, xe, phiếu, ảnh ở máy chủ |
| BR06 | Khoang không trùng | Hai lịch không được giao nhau trên cùng khoang, kể cả khi đặt đồng thời |
| BR08 | Phiếu từ tiếp nhận | Một lịch hẹn sinh tối đa một phiếu; chưa duyệt báo giá thì chưa sửa |
| BR10 | Một đồng hồ mỗi thợ | Mỗi kỹ thuật viên chỉ có một phiên bấm giờ đang chạy |
| BR11 | Giờ công trừ thời gian dừng | Giờ công là tổng các phiên làm việc, không tính thời gian tạm dừng |
| BR13 | Duyệt theo từng dòng | Chỉ dòng được duyệt mới sinh công việc hoặc giữ kho |
| BR14 | Tồn thực và lượng giữ | Số khả dụng bằng tồn thực trừ lượng đang giữ; tồn không được âm |
| BR17 | QC đạt trước hóa đơn | Chỉ lập hóa đơn và bàn giao khi kiểm tra chất lượng gần nhất đạt |
| BR18 | Chốt giá trên hóa đơn | Hóa đơn lưu lại tên, giá bán, giá vốn, thuế tại thời điểm phát hành |
| BR19 | Thu tiền và hạn mức nợ | Không thu vượt số còn nợ; bàn giao khi đã thu đủ hoặc nợ trong hạn mức |
| BR21 | Bảo hành từ hóa đơn | Sổ bảo hành lấy chính sách từ từng dòng hóa đơn khi bàn giao |
| BR24 | Không xóa vật lý | Dữ liệu đã có lịch sử chỉ được ngừng hoạt động, không bị xóa |

## 2.3. Mô hình kiến trúc hệ thống

### 2.3.1. Kiến trúc tổng thể

Hệ thống được xây dựng theo mô hình **khách – chủ ba lớp**, tách riêng máy chủ định danh (Hình 2.9):

- **Lớp giao diện**: ứng dụng web một trang chạy trên trình duyệt, viết bằng React và TypeScript.
- **Lớp nghiệp vụ**: máy chủ ứng dụng Spring Boot cung cấp các dịch vụ REST, kiểm tra quyền và thực thi toàn bộ quy tắc nghiệp vụ.
- **Lớp dữ liệu**: CSDL MySQL lưu dữ liệu nghiệp vụ.
- **Máy chủ định danh Keycloak** quản lý tài khoản, mật khẩu và cấp chuỗi xác thực có chữ ký. Máy chủ định danh dùng CSDL PostgreSQL riêng.

![Hình 2.9. Kiến trúc tổng thể của hệ thống](img/kien-truc.png){w=15}

Việc tách riêng máy chủ định danh giúp mật khẩu và quy trình xác thực đi thẳng từ trình duyệt tới máy chủ định danh, không đi qua máy chủ ứng dụng. Theo nguyên tắc tin cậy một chiều, máy chủ định danh không kết nối ngược và không biết tới máy chủ ứng dụng hay dữ liệu nghiệp vụ; máy chủ ứng dụng chỉ chủ động tải khóa công khai để xác minh chữ ký chuỗi xác thực và đối chiếu tài khoản trong CSDL nghiệp vụ.

### 2.3.2. Kiến trúc phân lớp phía máy chủ

Máy chủ ứng dụng là **một ứng dụng duy nhất nhưng chia theo phân hệ nghiệp vụ**, gồm 17 phân hệ (Hình 2.10). Cách tổ chức này giữ được sự đơn giản khi triển khai, đồng thời phân chia rõ ranh giới để các thành viên làm việc song song. Các phân hệ chỉ gọi nhau qua những giao diện đã thống nhất, không truy cập trực tiếp dữ liệu của nhau.

![Hình 2.10. Các phân hệ của máy chủ ứng dụng](img/h2-module.png){w=14}

Bên trong mỗi phân hệ, mã nguồn được chia thành bảy tầng: lược đồ CSDL, thực thể, đối tượng truyền dữ liệu, bộ ánh xạ, tầng truy cập dữ liệu, tầng nghiệp vụ và tầng điều khiển. Tầng điều khiển chỉ nhận yêu cầu, kiểm tra dữ liệu đầu vào và quyền truy cập. Toàn bộ quy tắc nghiệp vụ nằm ở tầng nghiệp vụ. Khi vi phạm quy tắc, hệ thống trả về mã lỗi thống nhất kèm thông báo tiếng Việt.

Phía giao diện, mã nguồn được chia theo tính năng tương ứng với các phân hệ phía máy chủ. Mỗi màn hình chỉ hiện với những vai trò được phép; các biểu mẫu thêm và sửa dùng cửa sổ giữa màn hình.

### 2.3.3. Bảo mật và phân quyền

Hình 2.11 mô tả luồng đăng nhập và kiểm tra quyền.

![Hình 2.11. Luồng đăng nhập và kiểm tra quyền](img/h3-dang-nhap.png){w=14}

Các điểm chính của thiết kế bảo mật:

- **Mật khẩu chỉ nằm ở máy chủ định danh; nguyên tắc tin cậy một chiều.** Trình duyệt xác thực trực tiếp với máy chủ định danh, không gửi mật khẩu qua máy chủ ứng dụng; máy chủ định danh hoàn toàn không biết máy chủ ứng dụng để tránh rò rỉ dữ liệu tài nguyên. Máy chủ ứng dụng chỉ tải khóa công khai một chiều để xác minh chữ ký RS256, kết hợp cookie phiên chỉ máy chủ đọc nhằm bảo vệ phiên làm việc an toàn.
- **Thu hồi phiên tức thì.** Mỗi tài khoản có một số phiên bản quyền. Khi bị khóa, đổi vai trò hoặc xóa, số này tăng lên nên mọi phiên cũ bị từ chối ngay, không phải chờ hết hạn.
- **Phân quyền hai lớp**: theo vai trò trên từng chức năng và theo đối tượng dữ liệu. Ví dụ, khách hàng chỉ xem được báo giá thuộc xe của chính mình.
- **Nhật ký kiểm toán** ghi lại thao tác quan trọng trong cùng giao dịch: nếu không ghi được nhật ký thì thao tác cũng bị hủy.

## 2.4. Thiết kế cơ sở dữ liệu

### 2.4.1. Quy ước ký hiệu

Sơ đồ thực thể – liên kết được vẽ theo **ký hiệu Chen**:

- Hình chữ nhật biểu diễn thực thể; hình chữ nhật viền đôi là thực thể yếu.
- Hình thoi biểu diễn mối quan hệ, bản số (1, N, M) ghi trên cạnh nối.
- Hình elip biểu diễn thuộc tính; thuộc tính khóa được gạch chân.

CSDL gồm 35 bảng. Để dễ theo dõi, sơ đồ tổng quan chỉ thể hiện 17 thực thể chính cùng thuộc tính khóa. Các sơ đồ chi tiết thể hiện đầy đủ thuộc tính theo từng nhóm dữ liệu.

### 2.4.2. ERD tổng quan

Hình 2.12 cho thấy **phiếu sửa chữa** là thực thể trung tâm, nối khách hàng và phương tiện với báo giá, hóa đơn và khoang sửa chữa. Mỗi dòng báo giá được duyệt sinh ra một công việc. Nhân viên thực hiện công việc theo quan hệ nhiều – nhiều. Hóa đơn được thu bằng nhiều lần thanh toán và phát sinh các sổ bảo hành.

![Hình 2.12. ERD tổng quan theo ký hiệu Chen](img/erd-chen-tong-quan.png){w=16}

### 2.4.3. ERD chi tiết theo nhóm dữ liệu

Các hình từ Hình 2.13 đến Hình 2.19 trình bày ERD chi tiết của bảy nhóm dữ liệu.

![Hình 2.13. ERD nhóm 1 – Khách hàng, phương tiện, lịch hẹn, dịch vụ và tài khoản](img/erd-chen-1.png){w=12}

![Hình 2.14. ERD nhóm 2 – Tiếp nhận, hiện trạng và hồ sơ sửa chữa](img/erd-chen-2.png){w=13}

![Hình 2.15. ERD nhóm 3 – Nhân viên, ca làm việc và khoang sửa chữa](img/erd-chen-3.png){w=16}

![Hình 2.16. ERD nhóm 4 – Báo giá, công việc, phân công và giờ công](img/erd-chen-4.png){w=16}

![Hình 2.17. ERD nhóm 5 – Nhà cung cấp, phụ tùng, chứng từ kho và sổ kho](img/erd-chen-5.png){w=13}

![Hình 2.18. ERD nhóm 6 – Hóa đơn, thanh toán và bảo hành](img/erd-chen-6.png){w=16}

![Hình 2.19. ERD nhóm 7 – Thông báo và nhật ký kiểm toán](img/erd-chen-7.png){w=16}

### 2.4.4. Mô tả các bảng dữ liệu chính

Bảng 2.10 mô tả các bảng dữ liệu chính và quan hệ của chúng.

Bảng 2.10. Các bảng dữ liệu chính

| Bảng | Ý nghĩa | Khóa chính / khóa duy nhất | Quan hệ chính |
|---|---|---|---|
| users | Tài khoản đăng nhập và vai trò | id; tên đăng nhập, email | Một – một với khách hàng hoặc nhân viên |
| customers | Hồ sơ khách hàng | id; mã khách, số điện thoại | Một khách sở hữu nhiều xe |
| vehicles | Phương tiện | id; biển số, số khung | Thuộc một khách hàng |
| bookings | Lịch hẹn | id; mã lịch hẹn | Của khách và xe; chọn một dịch vụ |
| repair_orders | Phiếu sửa chữa | id; mã phiếu | Của khách và xe; có báo giá, công việc, hóa đơn |
| estimates, estimate_items | Báo giá và các dòng báo giá | id; mã báo giá, số phiên bản | Dòng tham chiếu dịch vụ hoặc phụ tùng; lưu mức VAT |
| repair_tasks, task_assignments, labor_sessions | Công việc, phân công, phiên bấm giờ | id | Công việc sinh từ dòng báo giá được duyệt |
| vehicle_checks, attachments | Biên bản kiểm tra và ảnh đính kèm | id | Gắn với phiếu sửa chữa |
| parts, suppliers | Phụ tùng và nhà cung cấp | id; mã SKU, mã NCC | Phụ tùng có nhà cung cấp ưu tiên |
| inventory_documents, inventory_transactions | Chứng từ kho và sổ kho | id; mã chứng từ | Mỗi dòng chứng từ ghi đúng một dòng sổ |
| invoices, invoice_items | Hóa đơn và dòng hóa đơn | id; mã hóa đơn | Một phiếu có tối đa một hóa đơn còn hiệu lực; lưu mức VAT |
| payments | Phiếu thu, phiếu chi | id; mã giao dịch | Thu cho hóa đơn hoặc chi cho chứng từ nhập |
| warranties, warranty_claims | Sổ bảo hành và yêu cầu bảo hành | id; mã bảo hành | Sổ sinh từ dòng hóa đơn khi bàn giao |
| employees, employee_shifts, service_bays | Nhân viên, ca làm, khoang | id; mã nhân viên, mã khoang | Ca gắn nhân viên và khoang |
| payroll_periods, payroll_items, order_commissions | Kỳ lương, lương nhân viên, hoa hồng | id; mã kỳ lương | Hoa hồng tính theo phiếu và công việc |
| notifications, audit_events | Thông báo và nhật ký kiểm toán | id; khóa sự kiện, khóa yêu cầu | Gắn với người dùng thực hiện |

## 2.5. Các luồng xử lý chính

### 2.5.1. Sơ đồ hoạt động

Ngoài luồng tiếp nhận đến bàn giao ở Hình 2.1, các luồng tiêu biểu khác được trình bày ở Hình 2.20 đến Hình 2.22.

![Hình 2.20. Sơ đồ hoạt động đặt, xác nhận, dời và hủy lịch hẹn](img/hd-a1.png){w=13}

![Hình 2.21. Sơ đồ hoạt động lập, gửi, duyệt báo giá và báo giá phát sinh](img/hd-a3.png){w=14}

![Hình 2.22. Sơ đồ hoạt động lập hóa đơn, thu tiền, hủy và lập lại](img/hd-a5.png){w=13}

### 2.5.2. Vòng đời phiếu sửa chữa

Phiếu sửa chữa đi qua 12 trạng thái (Hình 2.23). Hệ thống áp dụng nguyên tắc **chốt dữ liệu theo giai đoạn**: dữ liệu của giai đoạn nào chỉ sửa được khi phiếu còn ở giai đoạn đó. Muốn thay đổi sau đó phải tạo bản ghi mới (báo giá phát sinh, biên bản kiểm tra mới, hóa đơn mới), không sửa đè bản cũ.

![Hình 2.23. Sơ đồ trạng thái phiếu sửa chữa](img/h4-vong-doi-phieu.png){w=15}

Các điểm chặn nghiệp vụ trên vòng đời được tóm tắt trong Bảng 2.11.

Bảng 2.11. Các điểm chặn nghiệp vụ trên vòng đời phiếu

| Điểm chặn | Nội dung |
|---|---|
| Trạng thái chỉ đặt qua nghiệp vụ | "Đã duyệt", "QC không đạt", "QC đạt", "Đã lập hóa đơn", "Đã bàn giao" không chuyển tay được |
| Chưa xuất đủ phụ tùng | Không hoàn thành công việc và không chuyển sang chờ kiểm tra chất lượng |
| Còn đồng hồ đang chạy | Không chuyển sang chờ kiểm tra chất lượng |
| Hóa đơn chưa thu đủ mức tối thiểu | Không bàn giao xe |
| Hủy phiếu | Chỉ khi chưa thi công; các báo giá đang mở tự hủy theo |

## 2.6. Danh sách tính năng

Bảng 2.12 liệt kê các tính năng đã xây dựng theo phân hệ và vai trò sử dụng.

Bảng 2.12. Danh sách tính năng theo phân hệ

| Phân hệ | Tính năng | Vai trò sử dụng |
|---|---|---|
| Tài khoản | Đăng nhập, đăng xuất, khách tự đăng ký, đổi mật khẩu | Mọi vai trò |
| | Quản lý tài khoản nhân viên, khóa và mở khóa, đổi vai trò | Quản trị viên |
| | Hiển thị trạng thái tài khoản (chưa có, chưa đăng nhập, đang hoạt động, đã khóa) | Quản trị viên, Lễ tân |
| | Tạo tài khoản cho khách tại quầy; nối tài khoản khách tự đăng ký vào hồ sơ cũ | Quản trị viên, Lễ tân |
| Khách và xe | Hồ sơ khách, tìm kiếm, lọc theo có hoặc chưa có tài khoản | Quản trị viên, Lễ tân |
| | Hồ sơ xe, chuẩn hóa biển số, đổi chủ, lịch sử sửa chữa | Quản trị viên, Lễ tân, Khách hàng |
| | Danh mục dịch vụ và gói dịch vụ | Quản trị viên (sửa), mọi vai trò (xem) |
| Lịch hẹn, tiếp nhận | Đặt, xác nhận, dời, hủy lịch; tiếp nhận xe và hiện trạng | Quản trị viên, Lễ tân, Khách hàng |
| | **Chụp ảnh trực tiếp bằng camera** (webcam hoặc camera sau điện thoại) khi tiếp nhận, kiểm tra xe và chẩn đoán | Quản trị viên, Lễ tân, Kỹ thuật viên |
| Sửa chữa | Phiếu sửa chữa, phân công thợ chính và thợ phụ, xếp khoang, chẩn đoán | Nhân viên, Khách hàng (xem) |
| | Bấm giờ: bắt đầu, tạm dừng, tiếp tục, hoàn thành | Kỹ thuật viên |
| | Kiểm tra chất lượng đạt hoặc không đạt, làm lại; quản trị viên ghi thay | Kỹ thuật viên có quyền QC, Quản trị viên |
| | Bàn giao xe và đóng phiếu | Quản trị viên, Lễ tân |
| Báo giá | Lập, gửi báo giá; báo giá phát sinh; **VAT 8% tự tính**, xem trước tạm tính, thuế và tổng | Quản trị viên, Lễ tân, Kỹ thuật viên |
| | Khách duyệt hoặc từ chối từng dòng | Khách hàng |
| Kho | Phụ tùng, nhà cung cấp, chứng từ nhập, xuất cho phiếu, trả, điều chỉnh, đối soát tồn | Quản trị viên, Nhân viên kho |
| Tài chính | Lập, phát hành, hủy hóa đơn; báo đúng lý do khi chưa lập được; VAT trên tiền sau chiết khấu | Quản trị viên, Lễ tân |
| | Thu tiền nhiều lần, chi nhà cung cấp, mã giao dịch tự sinh không trùng | Quản trị viên, Lễ tân, Nhân viên kho |
| | **Mã VietQR khi thu tiền**: đúng số tiền, tài khoản MB Bank, nội dung gồm mã hóa đơn, biển số, tên chủ xe; tải ảnh QR | Quản trị viên, Lễ tân |
| | Sổ công nợ khách hàng và nhà cung cấp | Quản trị viên, Lễ tân, Nhân viên kho |
| Bảo hành | Sổ bảo hành tự tạo khi bàn giao; yêu cầu và quyết định bảo hành | Quản trị viên, Lễ tân, Kỹ thuật viên, Khách hàng |
| Nhân sự | Khoang và ca làm theo tuần, đăng ký ca, vào ca và ra ca | Quản trị viên, Lễ tân, Kỹ thuật viên |
| | Kỳ lương, giờ công, hoa hồng | Quản trị viên, Lễ tân (quản lý), Kỹ thuật viên (xem) |
| Quản trị | Báo cáo theo kỳ, xuất tệp CSV | Quản trị viên |
| | Nhật ký kiểm toán có tìm kiếm; thông báo trong ứng dụng | Quản trị viên; mọi vai trò |

Bảng 2.13 cho biết mỗi vai trò được truy cập những màn hình nào.

Bảng 2.13. Ma trận vai trò và màn hình

| Màn hình | Quản trị viên | Lễ tân | Nhân viên kho | Kỹ thuật viên | Khách hàng |
|---|---|---|---|---|---|
| Lịch hẹn, phương tiện | ✓ | ✓ | | | ✓ |
| Khách hàng | ✓ | ✓ | | | |
| Phiếu sửa chữa | ✓ | ✓ | ✓ | ✓ | ✓ |
| Báo giá, bảo hành | ✓ | ✓ | | ✓ | ✓ |
| Hóa đơn | ✓ | ✓ | ✓ | | ✓ |
| Thanh toán, công nợ | ✓ | ✓ | ✓ | | |
| Phụ tùng, chứng từ kho | ✓ | ✓ | ✓ | ✓ | |
| Nhà cung cấp, đối soát kho | ✓ | | ✓ | | |
| Khoang và ca, lương | ✓ | ✓ | | ✓ | |
| Nhân viên | ✓ | ✓ | | | |
| Tài khoản, báo cáo, nhật ký | ✓ | | | | |

## 2.7. Công nghệ sử dụng

Nhóm lựa chọn các công nghệ phổ biến, có tài liệu đầy đủ và phù hợp với kiến thức của các thành viên (Bảng 2.14).

Bảng 2.14. Công nghệ sử dụng

| Tầng | Công nghệ | Phiên bản | Vai trò | Lý do chọn |
|---|---|---|---|---|
| Ngôn ngữ máy chủ | Java | 21 | Ngôn ngữ chính phía máy chủ | Bản hỗ trợ dài hạn, ổn định |
| Khung ứng dụng | Spring Boot | 4.1 | Dịch vụ REST, quản lý giao dịch | Hệ sinh thái lớn, nhóm đã quen |
| Bảo mật | Spring Security, OAuth2 | theo Spring Boot | Kiểm tra chuỗi xác thực, phân quyền | Chuẩn công nghiệp, tích hợp sẵn máy chủ định danh |
| Truy cập dữ liệu | Spring Data JPA, Hibernate | theo Spring Boot | Ánh xạ đối tượng – quan hệ, khóa dữ liệu | Giảm mã lặp, hỗ trợ khóa lạc quan và khóa bản ghi |
| Quản lý lược đồ | Flyway | theo Spring Boot | Quản lý phiên bản lược đồ CSDL (21 phiên bản) | Lược đồ có lịch sử, mọi máy giống nhau |
| Ánh xạ dữ liệu | MapStruct, Lombok | 1.6 | Chuyển đổi thực thể và đối tượng truyền dữ liệu | Sinh mã lúc biên dịch, an toàn kiểu |
| Định danh | Keycloak | 26 | Đăng nhập, lưu mật khẩu, cấp chuỗi xác thực | Không phải tự viết phần nhạy cảm nhất |
| CSDL nghiệp vụ | MySQL | 8.4 | Lưu dữ liệu nghiệp vụ | Phổ biến, hỗ trợ ràng buộc và khóa tốt |
| CSDL định danh | PostgreSQL | 16 | Lưu dữ liệu của máy chủ định danh | Được khuyến nghị cho Keycloak |
| Ngôn ngữ giao diện | TypeScript | 5.9 | Kiểu tĩnh cho mã giao diện | Phát hiện lỗi sớm khi biên dịch |
| Thư viện giao diện | React | 19 | Xây dựng ứng dụng web một trang | Phổ biến, nhiều thư viện hỗ trợ |
| Công cụ dựng | Vite | 8 | Chạy thử và đóng gói giao diện | Nhanh |
| Quản lý dữ liệu giao diện | TanStack Query, React Router, React Hook Form, Zod | 5, 7, 7, 4 | Lấy dữ liệu, điều hướng, biểu mẫu, kiểm tra dữ liệu | Giảm mã quản lý trạng thái, khai báo một chỗ |
| Trình bày | Tailwind CSS, Lucide | 4 | Kiểu dáng, biểu tượng | Giao diện thống nhất, nhẹ |
| Mã QR | qrcode | 1.5 | Vẽ mã VietQR ngay trên trình duyệt | Không gửi số tài khoản, số tiền ra dịch vụ bên ngoài |
| Camera | API thiết bị đa phương tiện của trình duyệt | — | Chụp ảnh đính kèm | Không cần cài thêm; có đường dự phòng chọn ảnh |
| Kiểm thử | JUnit 5, Mockito, Vitest, Testing Library | — | Kiểm thử máy chủ và giao diện | Chạy tự động, gần hành vi người dùng |
| Quản lý mã nguồn | Git, GitHub | — | Quản lý phiên bản, làm việc nhóm | Theo dõi thay đổi, rà soát mã |
| Kiểm thử API | Postman, Swagger | — | Gọi thử dịch vụ khi phát triển | Nhanh, trực quan |

# PHẦN 3. KẾT QUẢ ĐẠT ĐƯỢC

Phần này đối chiếu kết quả với các mục tiêu đã đặt ra ở Phần 1. Sau đó trình bày những gì nhóm đã làm được, những gì chưa làm được và kế hoạch cải thiện, phát triển trong thời gian tới.

## 3.1. Đối chiếu mục tiêu và kết quả

Bảng 3.1 đối chiếu 11 mục tiêu cụ thể với kết quả thực tế.

Bảng 3.1. Đối chiếu mục tiêu và kết quả

| Mã | Mục tiêu | Mức độ | Kết quả | Còn thiếu |
|---|---|---|---|---|
| MT1 | Xác thực và phân quyền | Đạt | Đăng nhập qua máy chủ định danh; thu hồi phiên tức thì; phân quyền theo vai trò và theo dữ liệu | Chưa có xác thực email, xác thực hai lớp |
| MT2 | Khách, xe, lịch sử | Đạt | Quản lý khách và xe, chuẩn hóa biển số, tra lịch sử theo xe | Chưa gộp hồ sơ trùng đã có dữ liệu |
| MT3 | Lịch hẹn, tiếp nhận, điều phối | Đạt | Đặt và điều phối lịch không trùng; chụp ảnh hiện trạng bằng camera | Chưa có gợi ý lịch tự động |
| MT4 | Báo giá, duyệt từng dòng | Đạt | Khách duyệt từng dòng; báo giá phát sinh; khách chỉ thấy báo giá của mình | — |
| MT5 | Thi công, bấm giờ, QC | Đạt | Bấm giờ theo phiên; chặn hoàn thành khi chưa xuất đủ phụ tùng; QC và làm lại | — |
| MT6 | Kho | Đạt | Đủ chứng từ nhập, xuất, trả, điều chỉnh, đối soát; tồn không âm | Chưa tự gửi cảnh báo khi tồn thấp |
| MT7 | Hóa đơn, thuế, thanh toán, bàn giao | Đạt | Hóa đơn chốt dữ liệu; VAT 8% thống nhất; mã giao dịch không trùng; mã VietQR đúng số tiền | Chưa tự đối soát tiền về tài khoản |
| MT8 | Bảo hành, thông báo, nhắc bảo dưỡng | Đạt một phần | Sổ bảo hành tự tạo; thông báo trong ứng dụng; nhắc bảo dưỡng | Chưa gửi email, SMS thật |
| MT9 | Ca làm, chấm công, lương | Đạt | Đăng ký ca, vào ca và ra ca, kỳ lương, hoa hồng | Chưa xuất phiếu lương ra tệp |
| MT10 | Báo cáo, kiểm toán | Đạt một phần | Báo cáo theo kỳ, xuất CSV; nhật ký kiểm toán | Một số thao tác chưa ghi nhật ký; chưa có biểu đồ xu hướng |
| MT11 | Chất lượng phần mềm | Đạt một phần | 644 ca kiểm thử máy chủ và 206 ca kiểm thử giao diện đều đạt | Chưa có kiểm thử tự động khi đẩy mã, chưa có giám sát |

Nhìn chung, **8 trên 11 mục tiêu đạt đầy đủ, 3 mục tiêu đạt một phần**, không có mục tiêu nào chưa đạt. Phần đạt một phần chủ yếu là tích hợp với dịch vụ bên ngoài (email, SMS) và hạ tầng vận hành, không thuộc nghiệp vụ cốt lõi.

## 3.2. Những gì đã làm được

### 3.2.1. Quy mô sản phẩm

Bảng 3.2 tổng hợp quy mô của sản phẩm tại thời điểm hoàn thành báo cáo.

Bảng 3.2. Quy mô sản phẩm

| Chỉ số | Giá trị |
|---|---|
| Phân hệ nghiệp vụ phía máy chủ | 17 |
| Dịch vụ REST | 196 |
| Bảng dữ liệu / phiên bản lược đồ | 35 / 21 |
| Màn hình giao diện | khoảng 30 |
| Vai trò người dùng | 5 |
| Use case đã hiện thực | 38, cùng phần mở rộng về ca làm, chấm công, lương |
| Ca kiểm thử tự động | 644 phía máy chủ, 206 phía giao diện |

### 3.2.2. Kết quả theo phân hệ

- **Tài khoản và bảo mật**: đăng nhập tập trung, thu hồi phiên tức thì, khách tự đăng ký. Nhân viên và khách được hiển thị trạng thái tài khoản. Lễ tân có thể tạo tài khoản cho khách tại quầy hoặc nối tài khoản khách tự đăng ký vào hồ sơ cũ.
- **Vận hành xưởng**: toàn bộ vòng đời phiếu sửa chữa với 12 trạng thái và nguyên tắc chốt dữ liệu theo giai đoạn; báo giá duyệt từng dòng; bấm giờ theo phiên; kiểm tra chất lượng và làm lại; ảnh hiện trạng chụp trực tiếp bằng camera.
- **Kho**: đầy đủ chứng từ, xuất kho theo phiếu, đối soát tồn, giá vốn bình quân.
- **Tài chính**: hóa đơn chốt dữ liệu, báo đúng lý do khi chưa lập được hóa đơn. Thuế thống nhất theo một mức VAT cấu hình (8%), tự tính cho báo giá và hóa đơn. Thu tiền nhiều lần với mã giao dịch không trùng. Mã VietQR giúp khách chuyển khoản đúng số tiền.
- **Nhân sự**: khoang và ca làm theo tuần, chấm công, kỳ lương và hoa hồng.
- **Hậu mãi và quản trị**: sổ bảo hành, thông báo trong ứng dụng, nhắc bảo dưỡng, báo cáo theo kỳ, nhật ký kiểm toán.

### 3.2.3. Một số giải pháp kỹ thuật tiêu biểu

- **Chống trùng mã giao dịch khi thu tiền đồng thời.** Khi hai lễ tân cùng thu tiền một lúc, hai giao dịch có thể sinh trùng mã. Nhóm đã tái hiện lỗi này bằng kiểm thử nhiều luồng. Cách giải quyết là đặt khóa bản ghi ở đầu giao dịch, trước mọi thao tác đọc dữ liệu. Kiểm thử sáu luồng đồng thời không còn sinh mã trùng.
- **Thuế theo một mức VAT.** Trước đây thuế là số tiền nhập tay nên không thống nhất. Hiện nay máy chủ tự tính thuế từng dòng theo mức cấu hình và tính lại trên tổng tiền sau chiết khấu khi lập hóa đơn. Mức thuế được lưu kèm chứng từ, nên chứng từ cũ giữ nguyên số liệu khi mức thuế thay đổi.
- **Mã VietQR tạo ngay tại hệ thống.** Nội dung mã QR được dựng theo chuẩn của Napas 247 và có mã kiểm tra lỗi; ảnh được vẽ trên trình duyệt. Nhờ vậy số tài khoản và số tiền không phải gửi qua dịch vụ bên ngoài.
- **Chụp ảnh có đường dự phòng.** Hệ thống ưu tiên mở camera ngay trong trang. Nếu trình duyệt không cho phép, hệ thống chuyển sang chọn ảnh, trên điện thoại sẽ mở camera của máy.

### 3.2.4. Kết quả kiểm thử

Bảng 3.3 tóm tắt kết quả kiểm thử tại thời điểm hoàn thành báo cáo.

Bảng 3.3. Kết quả kiểm thử

| Loại kiểm thử | Phạm vi | Kết quả |
|---|---|---|
| Kiểm thử đơn vị phía máy chủ | Quy tắc nghiệp vụ, phân quyền, tính thuế, mã VietQR | Đạt |
| Kiểm thử tích hợp với CSDL thật | Lược đồ, truy vấn, khóa dữ liệu, toàn bộ luồng từ tiếp nhận đến bàn giao | Đạt |
| Kiểm thử đồng thời | Sinh mã giao dịch, gửi thông báo | Đạt |
| Tổng phía máy chủ | 644 ca | 644/644 đạt |
| Kiểm thử giao diện | 31 tệp, 206 ca: trang, biểu mẫu, hiển thị theo vai trò, chụp ảnh, mã QR | 206/206 đạt |
| Nghiệm thu thủ công | 38 kịch bản ứng với 38 use case | Thực hiện trên trình duyệt |

## 3.3. Những gì chưa làm được và hạn chế

Bên cạnh những kết quả đạt được, hệ thống còn một số hạn chế được tổng hợp trong Bảng 3.4.

Bảng 3.4. Những điểm chưa làm được

| STT | Nội dung | Hiện trạng | Ảnh hưởng |
|---|---|---|---|
| 1 | Xác thực email, quên mật khẩu | Chưa cấu hình máy chủ gửi thư | Khách tự đăng ký chưa tự nối được với hồ sơ cũ; lễ tân phải nối giúp |
| 2 | Gửi thông báo qua email, SMS | Thông báo mới chỉ hiện trong ứng dụng | Khách không có tài khoản không nhận được nhắc lịch |
| 3 | Tự đối soát thanh toán | Mã VietQR chỉ giúp khách chuyển đúng; lễ tân vẫn tự xác nhận tiền về | Phụ thuộc thao tác của lễ tân |
| 4 | Hóa đơn điện tử, nhiều mức thuế | Chỉ có một mức VAT cho mọi hàng hóa, dịch vụ; chưa xuất hóa đơn điện tử | Chưa đáp ứng đầy đủ quy định thuế |
| 5 | Nhật ký kiểm toán | Một số thao tác về lịch hẹn và kho chưa được ghi | Chưa truy vết được mọi thao tác |
| 6 | Kiểm tra trên thiết bị thật | Một số giao diện mới (chụp ảnh, mã QR) mới được kiểm thử tự động | Có thể còn lỗi hiển thị nhỏ trên một số thiết bị |
| 7 | Hạ tầng vận hành | Chưa có kiểm thử tự động khi đẩy mã, sao lưu tự động, giám sát, kết nối mã hóa | Chưa sẵn sàng vận hành trên Internet |
| 8 | Ứng dụng di động, nhiều chi nhánh | Ngoài phạm vi đề tài | Kỹ thuật viên dùng giao diện web trên điện thoại |

Ngoài ra còn một số hạn chế kỹ thuật đã biết. Khi tạo tài khoản, nếu bước lưu vào CSDL nghiệp vụ lỗi thì tài khoản trên máy chủ định danh vẫn còn. Tài khoản do lễ tân tạo cũng chưa bị bắt đổi mật khẩu ở lần đăng nhập đầu.

## 3.4. Dự kiến và kế hoạch cải thiện, phát triển

Kế hoạch được chia thành ba giai đoạn theo mức độ ưu tiên (Bảng 3.5).

Bảng 3.5. Kế hoạch cải thiện và phát triển

| Giai đoạn | Công việc | Lý do | Ưu tiên |
|---|---|---|---|
| Ngắn hạn (1–2 tuần) | Kiểm tra chụp ảnh và quét mã QR trên thiết bị thật theo 38 kịch bản nghiệm thu | Bảo đảm sản phẩm ổn định khi trình bày | Cao |
| | Dọn tài khoản định danh thừa khi lưu dữ liệu lỗi | Tránh tài khoản không dùng được | Trung bình |
| | Chuẩn bị bộ dữ liệu mẫu sạch | Trình bày chuyên nghiệp | Trung bình |
| Trung hạn (1–2 tháng) | Cấu hình gửi thư, bật xác thực email và quên mật khẩu | Khách tự nối hồ sơ cũ, tự lấy lại mật khẩu | Cao |
| | Bắt đổi mật khẩu ở lần đăng nhập đầu | Tăng bảo mật | Cao |
| | Kiểm thử tự động mỗi lần đẩy mã; sao lưu dữ liệu hằng ngày; kết nối mã hóa | Phát hiện lỗi sớm, an toàn dữ liệu | Cao |
| | Gửi nhắc lịch, nhắc bảo dưỡng qua email và SMS | Chăm sóc khách tốt hơn | Trung bình |
| | Ghi nhật ký đầy đủ; biểu đồ xu hướng doanh thu, dịch vụ, hiệu suất thợ | Truy vết đầy đủ, hỗ trợ ra quyết định | Trung bình |
| Dài hạn (3–6 tháng) | Tự đối soát chuyển khoản VietQR khi ngân hàng báo có; cổng thanh toán trực tuyến; hóa đơn điện tử | Giảm thao tác thủ công, đúng quy định | Trung bình |
| | Ứng dụng di động cho khách và kỹ thuật viên | Thao tác tại xưởng nhanh hơn | Trung bình |
| | Hỗ trợ nhiều chi nhánh, kho theo chi nhánh | Mở rộng quy mô | Thấp |
| | Gợi ý lịch và khoang tự động, dự báo nhu cầu phụ tùng | Tối ưu vận hành | Thấp |

# KẾT LUẬN

Qua quá trình thực hiện bài tập lớn, nhóm em đã xây dựng được hệ thống quản lý gara ô tô AutoGarage, số hóa trọn vòng đời chiếc xe tại gara từ đặt lịch đến bàn giao và bảo hành. Hệ thống gồm 17 phân hệ nghiệp vụ, 196 dịch vụ REST và 35 bảng dữ liệu, phục vụ năm vai trò người dùng.

Các quy tắc nghiệp vụ quan trọng đều được bảo đảm ở máy chủ: khách duyệt từng dòng báo giá, chưa xuất đủ phụ tùng thì không hoàn thành công việc, hóa đơn không sửa được, mã giao dịch không trùng. Thuế được tính thống nhất theo mức VAT 8%, và khách có thể chuyển khoản bằng mã VietQR đúng số tiền.

Về mặt phân tích và thiết kế, nhóm đã xây dựng mô hình Use Case với 38 use case, ERD theo ký hiệu Chen cho 35 bảng dữ liệu, cùng các sơ đồ hoạt động và sơ đồ trạng thái cho các luồng chính. Hệ thống được kiểm thử tự động với 644 ca phía máy chủ và 206 ca phía giao diện, tất cả đều đạt.

Qua đề tài, nhóm em rút ra được nhiều kinh nghiệm thực tế: cách đặt khóa dữ liệu đúng chỗ khi nhiều người thao tác đồng thời, lợi ích của việc tách riêng phần định danh, giá trị của kiểm thử trên CSDL thật, và tầm quan trọng của việc hiển thị đúng thông tin cho người dùng. Những phần chưa hoàn thiện, chủ yếu là tích hợp với dịch vụ bên ngoài và hạ tầng vận hành, đã được nhóm đưa vào kế hoạch phát triển ở mục 3.4.

# TÀI LIỆU THAM KHẢO

1. Spring. _Spring Boot Reference Documentation_. https://docs.spring.io/spring-boot/
2. Spring. _Spring Security Reference – OAuth2 Resource Server_. https://docs.spring.io/spring-security/reference/
3. Meta Open Source. _React Documentation_. https://react.dev/
4. Keycloak. _Server Administration Guide_. https://www.keycloak.org/documentation
5. Oracle. _MySQL 8.4 Reference Manual_. https://dev.mysql.com/doc/refman/8.4/en/
6. Redgate. _Flyway Documentation_. https://documentation.red-gate.com/flyway
7. Napas. _Đặc tả mã QR chuyển nhanh liên ngân hàng VietQR_, dựa trên chuẩn EMVCo Merchant-Presented QR.
8. Object Management Group. _Unified Modeling Language (UML) Specification, Version 2.5.1_.
9. Chen, P. P. (1976). _The Entity-Relationship Model – Toward a Unified View of Data_. ACM Transactions on Database Systems, 1(1), 9–36.
10. Sommerville, I. (2016). _Software Engineering_ (10th ed.). Pearson.
