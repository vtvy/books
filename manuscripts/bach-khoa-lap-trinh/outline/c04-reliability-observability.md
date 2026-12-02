# C04 — SRE, observability và phục hồi sự cố

- **Bàn giao khi viết:** Dashboard SLO, runbook và diễn tập restore có kết quả đo.
- **Mạch cũ → mới:** Kiểm tra máy bằng tay → telemetry liên kết → vận hành theo SLO và phản hồi sự cố.
- **Kiến thức nối sang:** [C01](c01-distributed-systems.md), [C03](c03-cloud-containers.md).

**Nguồn cấp chương.** [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/)

## C04.01 — Telemetry, alert và độ tin cậy

**Nguồn cấp mục.** [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

- **C04.01.01 Log, metric, trace, profile và correlation.** Dùng trace tìm phụ thuộc chậm rồi xác nhận bằng metric. [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- **C04.01.02 SLI/SLO/SLA, error budget và burn rate.** Tính tác động của gián đoạn và phát hiện lỗi nhanh/chậm. [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- **C04.01.03 Cardinality, sampling và dữ liệu nhạy cảm trong log.** Đặt chính sách thu thập để cân bằng chi phí và chẩn đoán. [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

## C04.02 — Incident, năng lực và disaster recovery

**Nguồn cấp mục.** [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

- **C04.02.01 On-call, incident command và postmortem.** Lập timeline và hành động giảm xác suất lặp. [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)
- **C04.02.02 RTO, RPO, backup, restore và failover.** Đo khả năng khôi phục với một dữ liệu có điểm kiểm chứng. [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)
- **C04.02.03 Tail latency, saturation và capacity planning.** Tách tăng tải dần khỏi một đỉnh đột ngột. [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)
