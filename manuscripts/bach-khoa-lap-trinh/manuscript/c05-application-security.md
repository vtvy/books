# C05 — Bảo mật ứng dụng và quản lý danh tính

## Bài toán mở đầu

Ứng dụng đơn hàng mở trang quản trị hoàn tiền cho nhiều cửa hàng. Nhân viên cần xử lý trong phạm vi được giao. Khi người dùng đổi vai trò hoặc xin khôi phục tài khoản, quyền có thể thay đổi. Mục tiêu của chương là ghi lại tài sản, đường đi dữ liệu và bằng chứng mỗi lớp thực hiện kiểm soát, rồi kiểm thử những trường hợp hệ thống phải từ chối.

## Từ cách cũ đến cách hiện đại

Khi ứng dụng nhỏ và chỉ có một nhóm, mạng nội bộ hoặc quyền chung có thể được xem như đường biên. Khi hệ thống mở API, kết nối nhà cung cấp và có nhiều tenant, danh tính, quyền theo đối tượng và cách chứng minh yêu cầu hợp lệ phải được xác nhận ở từng lớp phù hợp. Điểm tiến bộ là biến yêu cầu bảo vệ thành hợp đồng và test có thể chạy theo thay đổi.

## C05.01 — Mô hình đe dọa và phát triển an toàn

Threat model bắt đầu từ thứ cần giữ và luồng dữ liệu, sau đó dùng kiểm thử phòng thủ để xác nhận các điều kiện từ chối.

### C05.01.01 — Asset, trust boundary, abuse case và risk

Tài sản gồm tiền, thông tin cá nhân và khả năng thay đổi quyền. Vẽ các thành phần: browser, API, kho phiên, hệ thống thanh toán và người duyệt. Đánh dấu điểm dữ liệu đổi phạm vi kiểm soát. Mô tả abuse case dưới dạng tác động cần ngăn, ví dụ hoàn tiền cho đơn ngoài cửa hàng của nhân viên, rồi ghi kiểm soát và bằng chứng. Chọn thứ tự xử lý theo độ nghiêm trọng, khả năng xảy ra, phạm vi ảnh hưởng và hiệu quả phát hiện. Làm mới mô hình khi thay đổi boundary hoặc cơ chế cấp quyền.

[OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)

### C05.01.02 — Input validation, output encoding và quản lý session

Validation xác nhận kiểu, kích thước, cấu trúc và các điều kiện nghiệp vụ trước khi dùng. Output encoding phụ thuộc vị trí dữ liệu đi vào, chẳng hạn văn bản HTML có cách xử lý khác URL. Dùng các API khi render và middleware của framework theo hợp đồng, giữ kiểm soát phía server cho hành động thực tế. Quản lý session gồm tạo, gia hạn, thu hồi và bảo vệ cookie dựa trên cấu hình hợp lý. Ca kiểm thử phòng thủ hữu ích có dữ liệu sai kiểu, session đã thu hồi và cookie được xử lý theo đúng phạm vi.

[OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)

### C05.01.03 — Vulnerability class, triage và khắc phục

Phân loại lỗ hổng theo nguyên nhân giúp tránh chỉ sửa đường thấy được. Lỗi kiểm quyền thường cần kiểm soát đối tượng ở nhiều entry point. Thư viện cũ cần biết thành phần có thực sự được dùng và mức phơi nhiễm. Lỗi cấu hình cần kiểm tra cách cấu hình được triển khai, theo dõi lệch và kiểm tra sau thay đổi. Một ticket triage ghi tài sản, điều kiện, ảnh hưởng, người phụ trách, bản sửa và bằng chứng hồi quy. Bảo vệ log và thông tin sự cố theo vai trò khi phối hợp.

[OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)

## C05.02 — Identity, authorization và cryptography ứng dụng

Tách ba câu hỏi: người dùng chứng minh danh tính bằng gì, phần mềm có quyền làm việc gì, và dữ liệu được bảo vệ ở biên nào.

### C05.02.01 — Mật khẩu, MFA, passkey và khôi phục tài khoản

Mật khẩu cần lưu bằng cơ chế chuyên cho password hashing với cấu hình đã xác minh. MFA thêm yếu tố bảo vệ, còn passkey sử dụng khóa công khai trong phạm vi thiết bị hoặc hệ sinh thái hỗ trợ và gắn với relying party. Quy trình khôi phục phải có mức kiểm chứng theo yêu cầu bảo đảm của hệ thống. Hãy trace đổi email, mất passkey và thu hồi phiên. Xác định yếu tố nào còn hiệu lực, cảnh báo đến đâu và hành động nhạy cảm nào yêu cầu xác thực lại.

[NIST Authentication](https://pages.nist.gov/800-63-4/sp800-63b.html) · [W3C WebAuthn](https://www.w3.org/TR/webauthn-3/)

### C05.02.02 — Session, OAuth, OpenID Connect và federation

Session ứng dụng ghi quan hệ giữa một lần đăng nhập và yêu cầu sau đó. OAuth cung cấp cách ủy quyền quyền truy cập theo cấu hình. OpenID Connect bổ sung lớp thông tin xác thực danh tính qua provider. Khi API nhận token, kiểm tra signature, issuer, audience, thời hạn và các điều kiện theo profile hỗ trợ. Một token dùng cho client hoặc dịch vụ khác không trở thành bằng chứng truy cập hợp lệ cho API này. Federation chuyển một phần trách nhiệm xác thực sang IdP, vẫn cần mô hình quyền trong ứng dụng và xử lý khi người dùng rời tổ chức.

[RFC 9700](https://www.rfc-editor.org/rfc/rfc9700) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)

### C05.02.03 — RBAC, ABAC, ReBAC và quyền tối thiểu

RBAC gắn quyền với vai trò. ABAC xét thuộc tính như chi nhánh, mức giao dịch và giờ làm việc. ReBAC diễn tả quan hệ như thành viên của nhóm sở hữu tài nguyên. Chọn mô hình thao tác hoàn tiền bằng chủ thể, hành động, tài nguyên và điều kiện. Tách quyền xem khỏi quyền duyệt, kiểm quyền tại API cho mọi tài nguyên, đặt thời điểm hiệu lực và đọc thay đổi quyền trong giới hạn độ trễ chấp nhận. Test ca một người có hai vai trò hoặc vừa chuyển sang đơn vị khác.

[NIST ABAC](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) · [Google Zanzibar paper](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)

### C05.02.04 — Hash, MAC, chữ ký, mã hóa và quản lý khóa

Hash không khóa hỗ trợ nhận diện nội dung theo mô hình dùng phù hợp, nhưng một hash gửi cùng dữ liệu không chứng minh người gửi khi cả hai có thể bị thay. MAC xác minh tính toàn vẹn với khóa chung. Chữ ký dùng khóa bí mật và xác minh bằng khóa công khai. Mã hóa giữ bí mật, và cần thiết kế thêm tính toàn vẹn tùy primitive và giao thức. Dùng thư viện đã được thẩm định và theo dõi key ID, rotation, phạm vi giữ khóa, khả năng thu hồi và dữ liệu cần giải mã lại. Giả định kiểm thử là khóa cũ còn xác minh đúng trong giai đoạn chuyển nếu chính sách cho phép.

[NIST Key Management](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Google Tink](https://developers.google.com/tink)

## Quyền duyệt gắn với từng cửa hàng

Lan có quyền duyệt hoàn tiền ở cửa hàng A. Đơn O8 thuộc cửa hàng B. Hệ thống xác thực phiên của Lan thành công, rồi tra chủ sở hữu O8 và đối chiếu quyền theo cửa hàng. Kết quả mong đợi là từ chối, số dư giữ nguyên và nhật ký lưu mã lý do. Lặp ca kiểm thử sau khi cấp quyền ở B và sau khi thu hồi để đo độ trễ áp dụng quyền.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ data flow và ma trận cho xem đơn, yêu cầu hoàn, duyệt và xác nhận. Kiểm tra quyền chéo tenant, sau thu hồi phiên và khi một người vừa có quyền đề xuất vừa có quyền duyệt. Xác nhận audit giữ đủ mốc, danh tính và mã quyết định.

**Đợt rà kỹ thuật:** Đối chiếu baseline với ASVS, kiểm chứng thực tế theo phiên bản IdP, framework và thư viện, và đọc lại các yêu cầu bảo vệ theo dữ liệu.

**Đề cương gốc:** [C05 — Bảo mật ứng dụng và quản lý danh tính](../outline/c05-application-security.md).
