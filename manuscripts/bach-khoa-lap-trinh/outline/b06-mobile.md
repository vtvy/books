# B06 — Mobile native, đa nền tảng và phát hành

- **Bàn giao khi viết:** Một luồng offline-first, có lifecycle trace và kịch bản triển khai.
- **Mạch cũ → mới:** Màn hình native giữ nhiều trạng thái → UI declarative → chia sẻ mã với lớp tích hợp native.
- **Kiến thức nối sang:** [A04](a04-os-storage.md), [A06](a06-programming-basics.md), [B04](b04-backend-api.md).

**Nguồn cấp chương.** [Android App Architecture](https://developer.android.com/topic/architecture) · [Apple SwiftUI](https://developer.apple.com/documentation/swiftui)

## B06.01 — Native Android và iOS

**Nguồn cấp mục.** [Android App Architecture](https://developer.android.com/topic/architecture) · [Apple UIKit](https://developer.apple.com/documentation/uikit)

- **B06.01.01 Android Activity, Fragment, ViewModel và Compose.** Trace rotation và process death khi request đang chạy. [Android Activity Lifecycle](https://developer.android.com/guide/components/activities/activity-lifecycle) · [Android Compose State](https://developer.android.com/develop/ui/compose/state)
- **B06.01.02 UIKit, SwiftUI, data flow và Swift Concurrency.** Theo dõi view identity và hủy tác vụ khi view rời màn hình. [Apple SwiftUI](https://developer.apple.com/documentation/swiftui) · [Swift Concurrency](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/concurrency/)
- **B06.01.03 Permission, deep link, push và background work.** Thiết kế trạng thái người dùng từ chối quyền và hệ điều hành trì hoãn công việc. [Android Background Tasks](https://developer.android.com/develop/background-work/background-tasks) · [Apple Background Tasks](https://developer.apple.com/documentation/backgroundtasks)

## B06.02 — Đa nền tảng, dữ liệu và release

**Nguồn cấp mục.** [React Native Architecture](https://reactnative.dev/architecture/landing-page) · [Flutter Architectural Overview](https://docs.flutter.dev/resources/architectural-overview)

- **B06.02.01 React Native Bridge, JSI, Fabric, TurboModules và Expo.** Theo dấu lời gọi native và xác định phần do build service thực hiện. [React Native Architecture](https://reactnative.dev/architecture/landing-page) · [Expo Development Builds](https://docs.expo.dev/develop/development-builds/introduction/)
- **B06.02.02 Flutter, platform channels và Kotlin Multiplatform.** So vùng chia sẻ UI, logic, I/O và kỹ năng debug. [Flutter Architectural Overview](https://docs.flutter.dev/resources/architectural-overview) · [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform.html)
- **B06.02.03 Offline sync, secure storage, signing và staged rollout.** Thử ghi offline, khôi phục phiên và kiểm tra khả năng rollout có kiểm soát. [Android Offline-first](https://developer.android.com/topic/architecture/data-layer/offline-first) · [Android App Signing](https://developer.android.com/studio/publish/app-signing)
