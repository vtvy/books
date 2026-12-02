# E02 — Embedded, real-time, IoT và robotics

- **Bàn giao khi viết:** Một thiết kế sensor-to-cloud và trace deadline của vòng điều khiển.
- **Mạch cũ → mới:** Polling trên vi điều khiển → interrupt và RTOS → mạng thiết bị và stack robotics.
- **Kiến thức nối sang:** [A03](a03-representations-hardware.md), [A04](a04-os-storage.md), [A05](a05-networks.md), [A10](a10-concurrency-parallel.md), [C06](c06-defense-privacy.md).

**Nguồn cấp chương.** [FreeRTOS Docs](https://docs.freertos.org/) · [ROS 2 Concepts](https://docs.ros.org/en/rolling/Concepts.html)

## E02.01 — Firmware và hệ thời gian thực

**Nguồn cấp mục.** [FreeRTOS Docs](https://docs.freertos.org/) · [Zephyr Documentation](https://docs.zephyrproject.org/latest/)

- **E02.01.01 MCU, GPIO, UART, SPI, I²C, interrupt và DMA.** Vẽ đường dữ liệu và lý do dùng interrupt hoặc DMA. [FreeRTOS Docs](https://docs.freertos.org/) · [Zephyr Documentation](https://docs.zephyrproject.org/latest/)
- **E02.01.02 RTOS, deadline, priority inversion và watchdog.** Phân tích một tác vụ ưu tiên cao bị chặn. [FreeRTOS Docs](https://docs.freertos.org/) · [Zephyr Documentation](https://docs.zephyrproject.org/latest/)
- **E02.01.03 Bootloader, OTA, device identity và power budget.** Thiết kế hồi phục khi cập nhật mất điện. [MCUboot Design](https://docs.mcuboot.com/design.html) · [Zephyr Power Management](https://docs.zephyrproject.org/latest/services/pm/index.html)

## E02.02 — IoT, công nghiệp và robotics

**Nguồn cấp mục.** [OASIS MQTT](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html) · [ROS 2 Concepts](https://docs.ros.org/en/rolling/Concepts.html)

- **E02.02.01 Edge, MQTT, QoS, provisioning và fleet management.** Theo dõi message khi mạng đứt và thiết bị gửi lại. [OASIS MQTT](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html)
- **E02.02.02 PLC/SCADA, OPC UA, historian và giám sát OT.** Tách điều khiển cục bộ khỏi telemetry và phân quyền. [OPC Foundation Online Reference](https://reference.opcfoundation.org/) · [NIST OT Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- **E02.02.03 ROS 2, perception, localization, planning và control.** Tách sai định vị khỏi điều khiển bám quỹ đạo. [ROS 2 Concepts](https://docs.ros.org/en/rolling/Concepts.html) · [Nav2 Concepts](https://docs.nav2.org/jazzy/getting_started/navigation_concepts/)
