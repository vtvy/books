# E01 — Đồ họa máy tính, game, mô phỏng và XR

- **Bàn giao khi viết:** Một frame trace qua CPU, GPU, input và logic, có bộ đo hiệu năng.
- **Mạch cũ → mới:** Điểm ảnh tính bằng CPU → pipeline GPU có shader → engine tương tác và mô phỏng thời gian thực.
- **Kiến thức nối sang:** [A02](a02-math-logic.md), [A03](a03-representations-hardware.md), [A10](a10-concurrency-parallel.md), [B07](b07-ux-desktop-tools.md).

**Nguồn cấp chương.** [Khronos Vulkan Guide](https://docs.vulkan.org/guide/latest/) · [Godot Documentation](https://docs.godotengine.org/en/stable/)

## E01.01 — Geometry, rendering và GPU

**Nguồn cấp mục.** [Khronos Vulkan Guide](https://docs.vulkan.org/guide/latest/)

- **E01.01.01 Vector 2D/3D, transform, camera và projection.** Theo dấu một điểm từ model space đến screen space. [Khronos glTF Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)
- **E01.01.02 Rasterization, shader, texture, lighting và ray tracing.** Chỉ ra dữ liệu mỗi giai đoạn và chi phí độ trung thực. [Khronos Vulkan Guide](https://docs.vulkan.org/guide/latest/)
- **E01.01.03 Asset pipeline, animation, audio và profiling frame.** Tìm độ trễ từ giải nén, upload hoặc xử lý GPU. [Godot Documentation](https://docs.godotengine.org/en/stable/) · [Khronos glTF Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

## E01.02 — Game engine, multiplayer và XR

**Nguồn cấp mục.** [Godot Documentation](https://docs.godotengine.org/en/stable/) · [Khronos OpenXR](https://www.khronos.org/openxr/)

- **E01.02.01 Game loop, fixed timestep, collision và ECS.** Tách trạng thái mô phỏng khỏi cadence render. [Godot Idle and Physics Processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html) · [Unity Entities](https://docs.unity3d.com/Packages/com.unity.entities@1.0/manual/index.html)
- **E01.02.02 Replication, prediction, reconciliation và matchmaking.** Vẽ ứng xử khi mạng trễ và cập nhật server đến muộn. [Unreal Engine Networking Overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine)
- **E01.02.03 AR/VR, spatial tracking, input và comfort.** Đặt ngân sách frame và xử lý mất tracking. [Khronos OpenXR](https://www.khronos.org/openxr/)
