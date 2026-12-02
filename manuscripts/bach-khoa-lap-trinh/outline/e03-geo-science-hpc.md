# E03 — GIS, tính toán khoa học và high-performance computing

- **Bàn giao khi viết:** Một pipeline địa lý và báo cáo mở rộng song song có kiểm chứng.
- **Mạch cũ → mới:** Dữ liệu cục bộ và xử lý đơn lõi → định dạng và chuẩn không gian → song song liên máy.
- **Kiến thức nối sang:** [A08](a08-theory-numerical.md), [A10](a10-concurrency-parallel.md), [C07](c07-data-engineering.md).

**Nguồn cấp chương.** [OGC Standards and Resources](https://www.ogc.org/standards/) · [MPI Forum Documents](https://www.mpi-forum.org/docs/)

## E03.01 — Không gian, tọa độ và dịch vụ bản đồ

**Nguồn cấp mục.** [OGC API — Features](https://ogcapi.ogc.org/features/) · [PostGIS Manual](https://postgis.net/docs/)

- **E03.01.01 CRS, phép chiếu, vector, raster và sai đơn vị.** Chọn hệ tọa độ cho khoảng cách và diện tích. [OGC API — Features](https://ogcapi.ogc.org/features/) · [PostGIS Manual](https://postgis.net/docs/)
- **E03.01.02 Spatial index, geofencing, routing và map tiles.** Vẽ truy vấn tìm điểm gần nhất và cách chia tile. [OGC API — Features](https://ogcapi.ogc.org/features/) · [PostGIS Manual](https://postgis.net/docs/)
- **E03.01.03 GeoJSON, imagery, STAC và phát hành dữ liệu.** Lập catalog cho ảnh có coverage và mốc thời gian. [RFC 7946](https://www.rfc-editor.org/rfc/rfc7946) · [STAC](https://stacspec.org/)

## E03.02 — Tính toán song song và tái lập khoa học

**Nguồn cấp mục.** [MPI Forum Documents](https://www.mpi-forum.org/docs/) · [HDF5 Documentation](https://portal.hdfgroup.org/documentation/hdf5/latest/index.html)

- **E03.02.01 MPI, OpenMP và HPC scheduling.** Đo strong/weak scaling và giải thích chi phí truyền qua node. [MPI Forum](https://www.mpi-forum.org/docs/) · [OpenMP Specs](https://www.openmp.org/specifications/)
- **E03.02.02 Scientific data, checkpoint/restart và provenance.** Thử khởi động lại một thí nghiệm có nguồn, tham số và chuẩn số liệu. [HDF5 Documentation](https://portal.hdfgroup.org/documentation/hdf5/latest/index.html) · [W3C PROV Overview](https://www.w3.org/TR/prov-overview/)
