### Chạy client mẫu trước

Thực hiện từ `P:\videos`. Dùng Python riêng cho lab để giữ thư viện AIVE ổn định. Bước cài thư viện có thể đọc từ bộ wheelhouse chuẩn bị trước. Nếu bạn dùng bản offline, đặt wheel của SDK và các phụ thuộc vào `wheelhouse`, rồi dùng `--no-index --find-links .\wheelhouse` khi cài. Các bước initialize và đọc job bên dưới chạy local.

~~~powershell
python -m venv .\ai-media-agents-book\lab\.venv
$labPython = Join-Path $PWD 'ai-media-agents-book\lab\.venv\Scripts\python.exe'
& $labPython -m pip install -r .\ai-media-agents-book\lab\requirements.txt

.\ai-media-agents-book\lab\smoke.ps1 -JobId smoke-cua-minh
& $labPython .\ai-media-agents-book\lab\mcp_check.py smoke-cua-minh
~~~

Nếu đã chạy `smoke-cua-minh` ở Chương 2, dùng luôn ID đó và bỏ dòng tạo job. Kết quả mong đợi ghi `MCP 2025-11-25` với thông tin nguồn 6 giây, 640×360, `24/1`, có audio. Script kiểm initialize, công cụ, resource, prompt, đọc một trang scene và lỗi cho ID `..`. File [mcp_check.py](lab/mcp_check.py) khởi chạy server qua stdin/stdout để bạn có thể xem toàn bộ luồng gọi.

### Đọc cấu trúc server

[mcp_server.py](lab/mcp_server.py) đăng ký hai tool. `media_job_overview` đọc thông số cơ bản và báo loại dữ liệu có thể hỏi. `media_job_rows` lấy scene, transcript hoặc plan theo trang, với `offset` bắt đầu từ 0, `limit` tối đa 20, và `next_offset` dùng để lấy phần sau. Kết quả có kiểu Pydantic và trường `time_base`. Chỉ định kiểu đầu ra rõ ràng giúp SDK công bố schema và trả `structuredContent`.

~~~json
{"job_id": "phong-van-01", "artifact": "transcript", "offset": 0, "limit": 8}
~~~

Hãy tạo job `phong-van-01` theo Chương 6 để tool có transcript thật. Đọc overview trước để biết dữ liệu nào sẵn có. Server giới hạn tên ID và file được phép, kiểm đường dẫn đã resolve, giới hạn 2 MB mỗi tệp đầu vào và cắt mỗi trường văn bản trả về ở 600 ký tự. Nếu file lớn vượt giới hạn, tạo một job ngắn hơn cho lab hoặc thiết kế kho chỉ mục cho transcript dài. Chữ trong transcript là dữ liệu nguồn. Khi làm agent, dẫn rõ phần nào là ủy quyền của người dùng, phần nào là lời thoại nhận dạng.

### Chạy agent biên tập có LLM local

[edit_agent.py](lab/edit_agent.py) là một host tối giản đi cùng sách. Client của nó đọc thông số và trang đầu của transcript qua MCP. Nếu job có cảnh và thiếu lời, script dùng trang cảnh. Host lấy tối đa tám ứng viên, giữ cue lời trọn vẹn, và đưa chúng vào `Run.cmd chat` để LLM chọn ID, nêu lý do. Sau đó host tự lấy lại timestamp theo ID trong danh sách gốc. Đây là một lượt biên tập mở đầu có dữ liệu giới hạn, phù hợp cho clip ngắn.

Đợi các job GPU xong trước khi chạy. Có thể bắt đầu từ job smoke để xem kết nối, rồi thử job `phong-van-01` có transcript thật.

~~~powershell
.\Run.cmd start --model moe
& $labPython .\ai-media-agents-book\lab\edit_agent.py smoke-cua-minh --max-seconds 3
~~~

Với smoke, kết quả hợp lệ có `artifact` là `scenes`, khoảng `0–3` giây và `status` là `needs_review`. Agent chỉ biết biên cảnh trong bài này. Với phỏng vấn, mở nguồn ở timestamp trả về và nghe cả câu trước khi đưa đoạn vào plan. Quyết định đọc công cụ được viết thành quy tắc trong host. Lựa chọn ứng viên do model đưa ra. Đoạn mã dừng sau đề xuất để bạn sửa hoặc bỏ trước khi render.

### Nối một host hỗ trợ stdio

Trong phần cấu hình MCP của host local, tạo mục có tên `aive-book`. Đặt command và args như bên dưới. Cách bọc đối tượng này tùy host.

~~~json
{
  "command": "P:/videos/ai-media-agents-book/lab/.venv/Scripts/python.exe",
  "args": ["P:/videos/ai-media-agents-book/lab/mcp_server.py"]
}
~~~

Nạp lại cấu hình theo hướng dẫn host. Gọi `media_job_overview` với `smoke-cua-minh`, rồi yêu cầu đọc `plan`. Kết quả cần nói rõ phút giây dựa trên nguồn 6 giây và hai clip dài tổng 3 giây. Nếu host chạy trong container hoặc WSL, đường dẫn `P:/...` phải được thay theo vị trí mà tiến trình host thực sự nhìn thấy. Nếu tools không xuất hiện, thử client mẫu trước, kiểm interpreter có gói `mcp` và xem stderr của server. Một phiên host có thể chỉ công bố tool mà không có giao diện cho resources.

### Tiến từ đọc sang điều phối

Bản lab cung cấp MCP đọc job. Để mở rộng, thêm tool theo tác vụ cụ thể như `prepare_edit_proposal` hoặc `render_approved_plan`. Tạo adapter có tham số giới hạn và kiểm schema trước khi gọi lệnh. Một kiểu hợp đồng cho render nhận `job_id`, hash của plan đã duyệt và encoder trong danh sách `cpu`, `amd`. Adapter tự ánh xạ sang đường dẫn và output phiên bản, gọi `Run.cmd` bằng lệnh cố định, và trả ID cùng trạng thái. Tránh tham số kiểu câu lệnh tự do. Với một tiến trình dài, dùng bước nộp và tra trạng thái riêng. Khi thử mở rộng, hãy kiểm rằng việc nộp lại cùng ID không tạo bản render trùng.

**Bài tập.** Thêm một job phỏng vấn, đọc overview và trang transcript đầu. Hỏi agent đề xuất hai đoạn mở và nêu bằng chứng. Dùng tay sửa một mốc. Thực thi bản sửa qua `Run.cmd`, rồi xem khác biệt trong `draft.mp4`.
