# E02 — Embedded, real-time, IoT và robotics

## Bài toán mở đầu

Một thiết bị lạnh đo nhiệt độ, gửi dữ liệu lên hệ thống và vẫn điều khiển tại chỗ khi mạng mất. Trong lúc cập nhật firmware thì mất điện. Chương này tách thời gian thực, trạng thái thiết bị và telemetry.

## Từ cách cũ đến cách hiện đại

Polling trên MCU dễ triển khai nhưng dùng thời gian CPU và có độ trễ. Interrupt và RTOS giúp đáp ứng theo điều kiện. Network và robotics đưa dữ liệu qua nhiều thành phần có deadline và safety assumptions khác nhau.

## E02.01 — Firmware và hệ thời gian thực

Thiết kế đường dữ liệu và deadline trước khi chọn driver, scheduler hoặc cập nhật từ xa.

### E02.01.01 — MCU, GPIO, UART, SPI, I²C, interrupt và DMA

MCU có CPU, RAM, flash và ngoại vi. GPIO xử lý tín hiệu mức logic. UART là giao tiếp nối tiếp theo framing, SPI và I²C có cơ chế clock, địa chỉ hoặc chip select khác. Interrupt báo dữ kiện cần phục vụ; DMA chuyển block giảm việc CPU theo byte. Tính sample rate và đầu việc trong handler. Chuyển phần nặng sang task, giữ buffer và cảnh báo khi tràn.

[FreeRTOS Docs](https://docs.freertos.org/) · [Zephyr Documentation](https://docs.zephyrproject.org/latest/)

### E02.01.02 — RTOS, deadline, priority inversion và watchdog

RTOS đặt lịch theo policy và ưu tiên, deadline là mốc hoàn thành có nghĩa. Priority inversion xảy ra khi tác vụ cao chờ khóa tác vụ thấp, còn task trung gian ngăn tác vụ thấp chạy. Giảm vùng giữ khóa hoặc dùng cơ chế như priority inheritance theo nền. Watchdog phát hiện tiến trình điều khiển không báo sống, cần kiểm trạng thái sau reset và điều kiện không tạo vòng reset.

[FreeRTOS Docs](https://docs.freertos.org/) · [Zephyr Documentation](https://docs.zephyrproject.org/latest/)

### E02.01.03 — Bootloader, OTA, device identity và power budget

Bootloader chọn và xác minh image theo thiết kế. OTA tải và chuyển phiên bản qua nhiều bước. Dùng phân vùng hoặc đường phục hồi phù hợp và điều kiện xác nhận boot. Khi mất điện giữa chừng, hệ thống phải xác định bản còn khởi động được. Device identity giữ quyền của từng thiết bị. Đo pin ở chế độ ngủ, truyền và cập nhật để quyết định nhịp gửi.

[MCUboot Design](https://docs.mcuboot.com/design.html) · [Zephyr Power Management](https://docs.zephyrproject.org/latest/services/pm/index.html)

## E02.02 — IoT, công nghiệp và robotics

Giữ điều khiển tại nơi đáp ứng được deadline; dùng mạng để báo, điều phối và quản trị khi phù hợp.

### E02.02.01 — Edge, MQTT, QoS, provisioning và fleet management

Edge xử lý tại chỗ, giữ queue khi mất mạng. MQTT truyền qua broker, QoS có bảo đảm theo phiên và giữa endpoint theo spec. Ứng dụng vẫn cần ID và thời gian để chống ảnh hưởng lặp, lưu đủ dữ liệu khi offline. Provisioning gắn identity và cấu hình; fleet management theo dõi version, heartbeat và rollout từng nhóm.

[OASIS MQTT](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html)

### E02.02.02 — PLC/SCADA, OPC UA, historian và giám sát OT

PLC xử lý điều khiển cục bộ; SCADA quan sát và điều phối ở phạm vi tương ứng. OPC UA có mô hình thông tin và cơ chế giao tiếp dùng trong công nghiệp. Historian lưu chuỗi thời gian. Giữ telemetry và đường điều khiển tách theo quyền, deadline và đánh giá rủi ro. Nếu kết nối trung tâm mất, xác định phần chức năng tại chỗ còn chạy và cách ghi sự cố.

[OPC Foundation Online Reference](https://reference.opcfoundation.org/) · [NIST OT Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final)

### E02.02.03 — ROS 2, perception, localization, planning và control

ROS 2 nối node qua topic, service và action theo cơ chế. Perception giải dữ kiện cảm biến, localization ước tính pose, planning chọn đường hoặc hành vi, control theo các lệnh. Nếu robot lệch tuyến, phân biệt pose estimate sai với controller không bám. Dùng simulator, ghi timestamp, frame và trạng thái ở mỗi tầng trước khi thử phần cứng.

[ROS 2 Concepts](https://docs.ros.org/en/rolling/Concepts.html) · [Nav2 Concepts](https://docs.nav2.org/jazzy/getting_started/navigation_concepts/)

## Bộ đệm đủ dùng được bao lâu?

Thiết bị ghi một mẫu mỗi giây, mỗi mẫu sau mã hóa chiếm 32 byte. Bộ đệm dành riêng cho payload có 64 KiB nên giữ được 2.048 mẫu, tương đương 34 phút 8 giây. Nếu offline lâu hơn, firmware phải có chính sách khi đầy. Khi nối mạng lại, gửi từng mẫu với ID ổn định. Header, metadata và hao phí lưu trữ sẽ làm thời lượng thực tế ngắn hơn nếu chúng dùng chung vùng nhớ này.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ đường sensor→buffer→control→MQTT. Lập trace mất mạng và mất nguồn lúc OTA. Trong mô phỏng, sai một tín hiệu pose rồi xác định phần chịu trách nhiệm.

**Đợt rà kỹ thuật:** Đối chiếu RTOS, QoS, khả năng phục hồi và deadline bằng mô phỏng hoặc thiết bị lab; dùng ví dụ không ảnh hưởng thiết bị sản xuất.

**Đề cương gốc:** [E02 — Embedded, real-time, IoT và robotics](../outline/e02-embedded-iot-robotics.md).
