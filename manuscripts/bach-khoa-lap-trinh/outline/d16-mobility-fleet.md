# D16 — Mobility, quản lý đội xe và giao thông công cộng

- **Bàn giao khi viết:** Hai trace hành trình từ lịch dự kiến đến sự kiện vận hành thực tế.
- **Mạch cũ → mới:** Lịch tĩnh và bản đồ rời → dữ liệu hành trình thời gian thực và tối ưu điều phối.
- **Kiến thức nối sang:** [D05](d05-warehouse-supply-chain.md), [D13](d13-telecom-utilities.md), [E03](e03-geo-science-hpc.md).

**Nguồn cấp chương.** [GTFS Documentation](https://gtfs.org/documentation/overview/) · [MobilityData GBFS](https://gbfs.org/)

## D16.01 — Lập kế hoạch, telemetry và điều phối

**Nguồn cấp mục.** [GTFS Documentation](https://gtfs.org/documentation/overview/) · [MobilityData GBFS](https://gbfs.org/)

- **D16.01.01 Route, stop, trip, lịch và thông báo thay đổi.** So route theo lịch với luồng cập nhật chuyến đến muộn. [GTFS Documentation](https://gtfs.org/documentation/overview/)
- **D16.01.02 Shared mobility, availability và định vị tài sản.** Quyết định dữ liệu nào được công khai và dữ liệu nào chỉ để vận hành. [MobilityData GBFS](https://gbfs.org/)
- **D16.01.03 Vehicle routing, time window và fleet dispatch.** Giải thích khi phương án cự ly ngắn nhất không đáp ứng giờ phục vụ. [Google OR-Tools Vehicle Routing](https://developers.google.com/optimization/routing)
