# E03 — GIS, tính toán khoa học và high-performance computing

## Bài toán mở đầu

Người phân tích cần tính diện tích vùng ngập và so ảnh theo ngày, còn pipeline xử lý trên nhiều node cho kết quả chậm hơn dự đoán. Chương nối đơn vị không gian, định dạng khoa học và chi phí giao tiếp song song.

## Từ cách cũ đến cách hiện đại

Dữ liệu cục bộ trong tệp có thể đủ cho khu vực nhỏ. Chuẩn không gian hỗ trợ trao đổi và biết tọa độ nào có nghĩa. Khi dữ liệu lớn, song song liên máy tăng tài nguyên, nhưng truyền và I/O có thể trở thành nút thắt.

## E03.01 — Không gian, tọa độ và dịch vụ bản đồ

Xác định CRS, unit, footprint và truy vấn trước khi chọn index hoặc hiển thị.

### E03.01.01 — CRS, phép chiếu, vector, raster và sai đơn vị

CRS mô tả cách diễn giải tọa độ. Dùng hệ phù hợp cho phép tính diện tích hoặc khoảng cách; độ kinh/vĩ không trực tiếp là mét. Vector giữ điểm, đường và vùng; raster giữ lưới giá trị theo ô. Khi resample ảnh và chiếu lại, ghi độ phân giải và phương pháp, bởi giá trị và diện tích vùng có thể đổi.

[OGC API — Features](https://ogcapi.ogc.org/features/) · [PostGIS Manual](https://postgis.net/docs/)

### E03.01.02 — Spatial index, geofencing, routing và map tiles

Spatial index giảm ứng viên dựa trên vị trí hoặc hộp bao trước kiểm hình học chính xác. Geofencing xét điểm vào vùng theo chính sách biên. Routing xét mạng đường, trọng số và ràng buộc, không chỉ khoảng cách thẳng. Map tiles phân không gian theo zoom và ô; mảnh tile đúng không tự bảo đảm CRS hoặc quyền dữ liệu đúng.

[OGC API — Features](https://ogcapi.ogc.org/features/) · [PostGIS Manual](https://postgis.net/docs/)

### E03.01.03 — GeoJSON, imagery, STAC và phát hành dữ liệu

GeoJSON chuẩn hóa biểu diễn geometry và thuộc tính theo quy ước. Ảnh có extent, nhiều band, thời điểm và độ phân giải. STAC mô tả item và asset để truy theo nơi và thời gian. Catalog cần coverage, phiên bản và nguồn. Khi dữ liệu cũ hoặc mây che, giữ thuộc tính chất lượng thay vì hiển thị như quan sát hoàn chỉnh.

[RFC 7946](https://www.rfc-editor.org/rfc/rfc7946) · [STAC](https://stacspec.org/)

## E03.02 — Tính toán song song và tái lập khoa học

Đo tính đúng và khả năng tái lập cùng scaling, checkpoint và nguồn dữ liệu.

### E03.02.01 — MPI, OpenMP và HPC scheduling

MPI giao tiếp giữa process, OpenMP hỗ trợ song song bộ nhớ chia sẻ, scheduler cấp node và tài nguyên theo job. Strong scaling tăng tài nguyên với bài toán cố định; weak scaling giữ xấp xỉ phần việc mỗi worker. Đo compute, giao tiếp và I/O. Bài toán nhiều trao đổi biên có thể không tăng tốc như lượng lõi thô.

[MPI Forum](https://www.mpi-forum.org/docs/) · [OpenMP Specs](https://www.openmp.org/specifications/)

### E03.02.02 — Scientific data, checkpoint/restart và provenance

Định dạng như HDF5 lưu dữ liệu và metadata cấu trúc. Checkpoint cần trạng thái, tham số và mốc nhất quán. Restart thử biết kết quả khác bao nhiêu theo tolerance. Provenance lưu nguồn, seed, compiler hoặc thư viện và điều kiện chạy. So hash cho đầu ra xác định, còn phép tính song song dấu phẩy động có thể cần tiêu chí sai số.

[HDF5 Documentation](https://portal.hdfgroup.org/documentation/hdf5/latest/index.html) · [W3C PROV Overview](https://www.w3.org/TR/prov-overview/)

## So hai raster có cùng số ô

Hai ảnh đều có 100 × 100 ô. Ở ảnh thứ nhất mỗi ô vuông cạnh 10 m, ở ảnh thứ hai cạnh 20 m trong hệ tọa độ phẳng dùng cho ví dụ. Nếu toàn bộ ô hợp lệ, diện tích tương ứng là 1 và 4 km². Chỉ so số ô bị ngập sẽ đánh giá sai độ phủ. Đổi về đơn vị diện tích và kiểm mặt nạ ô thiếu dữ liệu trước khi so giữa hai ngày.

## Bài thực hành và tiêu chí kiểm chứng

Dùng hai lớp tọa độ cho cùng khu vực, đổi về CRS phù hợp, tính diện tích và chọn ảnh theo coverage. So strong/weak scaling của pipeline và chạy lại từ checkpoint.

**Đợt rà kỹ thuật:** Ghi version dữ liệu, CRS, phép chiếu, MPI/runtime và tolerance của thí nghiệm.

**Đề cương gốc:** [E03 — GIS, tính toán khoa học và high-performance computing](../outline/e03-geo-science-hpc.md).
