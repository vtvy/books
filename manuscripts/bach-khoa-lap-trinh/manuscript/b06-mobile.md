# B06 — Mobile native, đa nền tảng và phát hành

## Bài toán mở đầu

Người dùng sửa hồ sơ trong thang máy và xoay máy khi request còn chạy. Android cũng có thể dừng process khi app ở nền. Phiên bản iOS cần hiển thị cùng hợp đồng nghiệp vụ. Bài học bắt đầu từ một câu hỏi cụ thể: bản nhập dở được lưu ở đâu, ai giữ yêu cầu đang chạy và màn hình nào nhận kết quả sau khi xoay máy?

## Từ cách cũ đến cách hiện đại

Ứng dụng native truyền thống thường trộn view, callback và trạng thái. Khi màn hình được tạo lại, instance giữ callback cũ có thể dẫn đến lỗi. UI declarative mô tả view từ state, thuận lợi nếu phân biệt state ngắn hạn với dữ liệu lưu lâu. Công cụ đa nền tảng chia sẻ UI hoặc logic để giảm lặp, vẫn phải tích hợp vòng đời, tài nguyên và quy trình phân phối của từng hệ điều hành.

## B06.01 — Native Android và iOS

Trace riêng vòng đời object UI, tác vụ và dữ liệu. Chọn nơi đặt state theo thời gian nó cần tồn tại.

### B06.01.01 — Android Activity, Fragment, ViewModel và Compose

Activity có thể bị hủy và tạo lại khi thay đổi cấu hình. Với Fragment, đời sống view và đời sống Fragment là hai phạm vi khác nhau. ViewModel phù hợp cho state gắn màn qua recreation và công việc theo scope của nó, nhưng không tự tồn tại qua process death. Dữ liệu quan trọng cần được phục hồi qua lưu trữ, còn SavedStateHandle phù hợp cho state cần khôi phục có kích thước hợp lý. Trong Compose, `remember` phụ thuộc composition, `rememberSaveable` dựa trên cơ chế khôi phục state hỗ trợ. Hãy ghi điểm tạo request, cancellation và nơi kết quả được quan sát. UI mới đọc state phù hợp thay vì tác vụ cập nhật một View instance cũ.

[Android Activity Lifecycle](https://developer.android.com/guide/components/activities/activity-lifecycle) · [Android Compose State](https://developer.android.com/develop/ui/compose/state)

### B06.01.02 — UIKit, SwiftUI, data flow và Swift Concurrency

UIKit quản lý các đối tượng view và view controller theo lifecycle. SwiftUI xây giao diện từ state và định danh, rồi đối chiếu để cập nhật. Giá trị mô tả View có thể được tạo lại, còn state liên quan tới identity của phần cây. Khi danh sách dùng định danh không ổn định, state có thể chuyển vị trí hoặc reset. Swift Concurrency có task và cancellation hợp tác. Task gắn với view có thể nhận tín hiệu hủy khi view bỏ, nhưng tác vụ chạy bên dưới cũng cần quan sát hủy và giữ quy tắc cập nhật UI trên phạm vi thích hợp.

[Apple SwiftUI](https://developer.apple.com/documentation/swiftui) · [Swift Concurrency](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/concurrency/)

### B06.01.03 — Permission, deep link, push và background work

Xin quyền khi tác vụ cần, cho phép người dùng từ chối và hiển thị đường thay thế. Deep link cần route hợp lệ, kiểm tra tham số và xác thực quyền trước khi hiển thị dữ liệu. Push mang tín hiệu hoặc dữ liệu đã được cho phép, không nên mặc định là bản ghi cuối hay luôn được giao. Background work có giới hạn năng lượng và lịch của hệ điều hành. Thiết kế nhận đề nghị tác vụ, xem trạng thái có thể trễ, chạy lại được và có đường làm mới khi app quay về foreground.

[Android Background Tasks](https://developer.android.com/develop/background-work/background-tasks) · [Apple Background Tasks](https://developer.apple.com/documentation/backgroundtasks)

## B06.02 — Đa nền tảng, dữ liệu và release

Từ một luồng dữ liệu, đánh giá phần có thể chia sẻ và những contract thuộc riêng Android, iOS hoặc hệ điều phối build.

### B06.02.01 — React Native Bridge, JSI, Fabric, TurboModules và Expo

React Native đời cũ giao tiếp JS–native qua bridge với mô hình lời gọi và dữ liệu truyền qua ranh giới. JSI cung cấp giao diện tích hợp runtime JS với native. Fabric là kiến trúc rendering, TurboModules chuyển cách cung cấp native modules. Khi trace gọi chức năng camera, phân biệt lời gọi module với vòng render mới. Expo bổ sung công cụ, SDK và lựa chọn build. Một development build có thể chứa native code riêng, khác tập module cố định có sẵn trong Expo Go. Kiểm tra nền tảng, native dependencies và quy tắc rebuild trước khi quy lỗi cho JS.

[React Native Architecture](https://reactnative.dev/architecture/landing-page) · [Expo Development Builds](https://docs.expo.dev/develop/development-builds/introduction/)

### B06.02.02 — Flutter, platform channels và Kotlin Multiplatform

Flutter đưa lớp UI dùng chung qua bộ framework và engine, trao đổi API nền qua cơ chế như platform channel. Kotlin Multiplatform cho chia sẻ logic, network và data layer, đồng thời giữ hoặc chia sẻ UI theo lựa chọn. Đánh giá dựa trên module cụ thể. Nếu cần tích hợp scanner native tại kho, đo thời gian truyền dữ liệu, cách hủy tác vụ và công cụ debug ở hai platform. Mức dùng chung nhiều làm giảm một nhóm công việc, nhưng yêu cầu đội hiểu bridge hoặc interface và tự đảm bảo trải nghiệm hai nền.

[Flutter Architectural Overview](https://docs.flutter.dev/resources/architectural-overview) · [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform.html)

### B06.02.03 — Offline sync, secure storage, signing và staged rollout

Offline-first thường có cache hoặc kho cục bộ và nhật ký thao tác chờ đồng bộ. Mỗi thay đổi có ID và version phù hợp để xử lý gửi lại, server có chính sách xung đột. Dùng secure storage phù hợp cho token, cùng chính sách đăng xuất và khôi phục. Ký build và staged rollout bảo vệ đường phân phối và giới hạn đối tượng nhận bản mới theo platform. Khôi phục hoặc dừng rollout cần xem client cũ vẫn gọi được API hay không. Không giả định có thể hạ cấp mọi máy ngay khi có sự cố.

[Android Offline-first](https://developer.android.com/topic/architecture/data-layer/offline-first) · [Android App Signing](https://developer.android.com/studio/publish/app-signing)

## Ai nhận kết quả sau khi xoay máy?

Activity A mở màn hình hồ sơ và đăng ký quan sát trạng thái. Trong ví dụ này, ViewModel sở hữu request. Khi xoay máy, A bị hủy, B được tạo và đăng ký quan sát cùng ViewModel. Kết quả đi vào state, rồi B hiển thị khi lifecycle cho phép. Nếu viết callback giữ thẳng View của A thì callback vẫn nhắm tới A. Nếu hệ điều hành kết thúc cả process, ViewModel mất theo. Trường hợp đó cần nguồn dữ liệu bền hoặc thông tin đủ tải lại hồ sơ.

**Hình B06-1. Đường đi của kết quả khi xoay màn hình.** ViewModel giữ yêu cầu trong lần tạo lại Activity do thay đổi cấu hình. Activity B quan sát trạng thái do ViewModel công bố.

```mermaid
sequenceDiagram
    participant A as Activity A
    participant VM as ViewModel
    participant R as Repository
    participant B as Activity B
    A->>VM: Yêu cầu tải hồ sơ
    VM->>R: Bắt đầu đọc
    Note over A,B: A bị hủy khi xoay máy, B được tạo
    B->>VM: Quan sát trạng thái
    R-->>VM: Trả hồ sơ
    VM-->>B: Công bố trạng thái có dữ liệu
```

## Bài thực hành và tiêu chí kiểm chứng

Dựng luồng sửa hồ sơ local-first. Thu lifecycle log khi xoay màn và khi process bị tạo lại. Gửi một thay đổi offline, đăng nhập lại rồi kết nối. Trạng thái kỳ vọng là draft được khôi phục theo chính sách, một update được áp và conflict có thông báo. Ghi scheme ký và điều kiện dừng rollout trong bản thiết kế.

**Đợt rà kỹ thuật:** Chạy trên thiết bị Android và iOS thích hợp, ghi phiên bản, kiểm tra process death riêng với rotation và kiểm tra trạng thái background không phụ thuộc thời điểm cố định.

**Đề cương gốc:** [B06 — Mobile native, đa nền tảng và phát hành](../outline/b06-mobile.md).
