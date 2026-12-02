# E01 — Đồ họa máy tính, game, mô phỏng và XR

## Bài toán mở đầu

Một cảnh 3D có vật đi qua sàn, camera quay và âm thanh bị giật khi tải texture. Khi chơi qua mạng, hai máy thấy nhân vật cách nhau một chút. Chương này tách frame hiển thị, trạng thái mô phỏng, truyền mạng và input.

## Từ cách cũ đến cách hiện đại

Điểm ảnh tính bằng CPU và cách vẽ cố định phù hợp cảnh đơn giản. GPU và shader mở nhiều giai đoạn có thể lập trình. Engine nối rendering với asset, vật lý, audio và mạng. Mỗi lớp có tốc độ và chi phí riêng.

## E01.01 — Geometry, rendering và GPU

Theo dấu hình học đến pixel và xác định dữ liệu đi qua các tầng.

### E01.01.01 — Vector 2D/3D, transform, camera và projection

Vector biểu diễn vị trí hoặc hướng. Model transform đặt vật từ hệ địa phương sang thế giới. View transform đưa điểm về hệ camera. Projection đổi sang clip space; sau chia phối cảnh và viewport, ta có tọa độ màn hình theo quy ước nền. Giữ thứ tự nhân, handedness và đơn vị. Một camera quay có thể làm object di chuyển trên màn dù tọa độ world không đổi.

[Khronos glTF Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

### E01.01.02 — Rasterization, shader, texture, lighting và ray tracing

Rasterization chuyển primitive thành ứng viên fragment; shader tính phần dữ liệu theo pipeline. Texture lấy mẫu vật liệu hoặc dữ liệu khác, lighting dùng tham số môi trường và bề mặt theo mô hình. Ray tracing lần tương tác qua tia và cấu trúc tăng tốc. So độ trung thực cùng chi phí dựng cảnh, số mẫu, noise và frame time. Nhiều hệ kết hợp các phương pháp.

[Khronos Vulkan Guide](https://docs.vulkan.org/guide/latest/)

### E01.01.03 — Asset pipeline, animation, audio và profiling frame

Asset pipeline nhập, chuyển đổi, nén và phân phối dữ liệu. Animation nội suy pose hoặc điều khiển trạng thái; audio có cadence và buffer riêng. Khi load texture bắt đầu frame chậm, tách thời gian đọc, giải nén, upload và đợi GPU. Profile CPU/GPU có thể chỉ những vùng khác nhau; đo lúc warm cache và lúc asset mới.

[Godot Documentation](https://docs.godotengine.org/en/stable/) · [Khronos glTF Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

## E01.02 — Game engine, multiplayer và XR

Nhịp mô phỏng, nhịp hình và nhịp cập nhật mạng có thể khác. Chọn mô hình để sai lệch có thể kiểm soát.

### E01.02.01 — Game loop, fixed timestep, collision và ECS

Game loop đọc input, cập nhật mô phỏng và dựng hình. Fixed timestep giúp vật lý nhận bước thời gian ổn định; render có thể nội suy giữa trạng thái mô phỏng. Collision làm việc với hình đại diện và broad/narrow phase tùy engine. ECS tổ chức state và logic theo component/system để tách cách lưu và xử lý. Kiểm hành vi khi frame mất lâu và số bước catch-up bị giới hạn.

[Godot Idle and Physics Processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html) · [Unity Entities](https://docs.unity3d.com/Packages/com.unity.entities@1.0/manual/index.html)

### E01.02.02 — Replication, prediction, reconciliation và matchmaking

Server authoritative quyết định state chung theo mô hình. Client prediction có thể phản hồi trước khi nhận server. Reconciliation áp kết quả xác nhận rồi tái thực hiện input còn chờ theo thiết kế. Replication chọn state, rate và phạm vi quan tâm. Matchmaking chọn điều kiện phiên như độ trễ, kỹ năng và chờ. Dựng ví dụ server trả state cũ để thấy vì sao phải giữ thứ tự input.

[Unreal Engine Networking Overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine)

### E01.02.03 — AR/VR, spatial tracking, input và comfort

AR/VR dùng tracking đầu, tay hoặc môi trường ở nhiều hệ tọa độ. Giữ ngân sách frame phù hợp với thiết bị và giảm hành vi có thể gây khó chịu. Khi mất tracking, dừng hoặc hạ trải nghiệm ở mức an toàn theo ứng dụng, cho trạng thái rõ. Input cần xem thiết bị, thao tác thay thế và quyền truy cập cảm biến.

[Khronos OpenXR](https://www.khronos.org/openxr/)

## Tách nhịp mô phỏng khỏi nhịp vẽ

Một vật di chuyển đều 6 m/s. Mô phỏng chạy 60 bước/giây, mỗi bước tăng 0,1 m. Nếu ứng dụng chỉ vẽ được 30 khung/giây nhưng vẫn thực hiện đủ hai bước mô phỏng giữa hai khung, sau một giây vật đi 6 m. Nếu vô tình cập nhật đúng một bước trên mỗi lần vẽ, vật chỉ đi 3 m. Lỗi nhìn giống vấn đề tốc độ đồ họa, nhưng bắt nguồn từ nơi đặt phép cập nhật trạng thái.

## Bài thực hành và tiêu chí kiểm chứng

Theo dấu một điểm từ model space đến màn hình. Thu frame profile có tải asset, bật fixed timestep và mô phỏng mạng trễ. Ghi bước bị vượt budget và kịch bản mất tracking.

**Đợt rà kỹ thuật:** Chạy trên engine và thiết bị chọn. Kiểm không gian tọa độ, latency, FPS và lỗi tác vụ mạng.

**Đề cương gốc:** [E01 — Đồ họa máy tính, game, mô phỏng và XR](../outline/e01-graphics-games.md).
