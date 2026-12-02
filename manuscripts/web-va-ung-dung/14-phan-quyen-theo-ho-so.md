**Đầu ra.** Lập bảng ai được thực hiện hành động nào trên hồ sơ của thư viện Mộc, rồi dùng dữ liệu giả để kiểm từng quyết định ở máy chủ. Bài nối với hồ sơ [W11](11-dat-cho-dung-cho.md) và bảng lưu giữ dữ liệu ở [L13](../doc-phap-luat-viet-nam/13-luu-giu-va-xoa-du-lieu.html).

## W14.01 · Tách danh tính, hành động và phạm vi

Đăng nhập giúp máy chủ biết danh tính. Phân quyền kiểm người đó có được làm việc cụ thể trên hồ sơ đã chọn hay không. Một khách có thể xem lượt của mình. Điều phối viên có thể sửa giờ của một lượt còn hiệu lực tại chi nhánh được phân công. Nhân viên tài chính xem thông tin đủ để hoàn tiền theo phạm vi công việc. Quyền sửa giờ không tự mở quyền duyệt hoàn. Dùng vai trò để diễn tả chức trách, rồi thêm thuộc tính của chủ thể, tài nguyên và ngữ cảnh để giới hạn đúng phạm vi. [NIST SP 800-162, kiểm soát truy cập theo thuộc tính](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) · [NIST CSF, quyền tối thiểu và tách nhiệm vụ](https://csrc.nist.gov/projects/cybersecurity-framework/filters)

| Hành động | Người được thực hiện trong mô hình lớp học | Điều kiện thêm |
|---|---|---|
| Xem lượt cá nhân | Khách sở hữu lượt | Chỉ trả trường cần cho khách |
| Đổi giờ một lượt | Điều phối viên của cùng chi nhánh | Lượt chưa đóng và giờ mới còn chỗ |
| Đề nghị hoàn | Điều phối viên của cùng chi nhánh | Có giao dịch liên kết và lý do |
| Duyệt hoàn | Nhân viên tài chính phụ trách chi nhánh | Người duyệt khác người đề nghị |
| Xem báo cáo tổng | Người có nhiệm vụ báo cáo | Chỉ mức tổng hợp được cấp |

## W14.02 · Kiểm trên đường dữ liệu thật

Quyền phải được quyết định ở máy chủ. Từ phiên, lấy danh tính và phạm vi đang có hiệu lực. Tìm hồ sơ trong phạm vi được phép, kiểm trạng thái nghiệp vụ, rồi áp đúng hành động. Khi quy tắc cần tách đề nghị và duyệt, đọc người đề nghị từ tác vụ thực sự được lưu. Các mã vai trò hoặc chi nhánh đến từ biểu mẫu chỉ giúp chọn giao diện. Dùng trạng thái trong cùng giao dịch khi cạnh tranh có thể làm đổi kết quả, chẳng hạn hai người cùng xử lý một yêu cầu hoàn.

Đường tải PDF, xuất báo cáo, thao tác hàng loạt và tác vụ nền cần giữ cùng nguyên tắc. Kiểm mỗi đối tượng trong lô, mô tả rõ giao dịch phải làm toàn bộ hay có kết quả từng dòng. Ghi ai thực hiện, hành động, mã hồ sơ, quyết định và lý do đủ dùng; giữ dữ liệu nhạy cảm khỏi log thông thường. Một số trường chỉ cần ở bước thanh toán, nên giới hạn cả trường trả về chứ không chỉ kiểm quyền thấy trang.

Ví dụ dưới đây chỉ xét quyết định duyệt. `session` lấy từ thông tin quyền đang có hiệu lực; `request` do máy chủ đọc từ sổ hoàn. Sau khi được phép, thao tác cập nhật vẫn phải giữ điều kiện trạng thái và ghi hiệu ứng một lần.

```python
def can_approve_refund(session, request):
    if not session or not request:
        return False
    branch = request["branch_id"]
    return (
        branch in session["finance_branch_ids"]
        and session["account_id"] != request["proposed_by"]
        and request["status"] == "pending_approval"
    )
```

Quy tắc duyệt có thể cần thêm ngưỡng tiền và phê duyệt cấp hai theo chính sách. Viết từng yêu cầu thành điều kiện có dữ kiện nguồn và thử ca thất bại trước khi tích hợp.

## W14.03 · Lập bộ ca từ ma trận quyền

Dùng chi nhánh A và B, hai khách, một điều phối viên mỗi nơi và một tài khoản có hai vai trò. Mỗi hành động có ít nhất một ca được phép, một ca khác phạm vi và một ca sai trạng thái. Nếu quyền thay đổi giữa yêu cầu đầu và lần gửi lại, thực thi chính sách hiện tại trước khi trả dữ liệu. Xem [W06 về kết quả gửi lại](06-thao-tac-lap.md). Kiểm riêng quyền tải tài liệu và kết quả khi phiên hết hạn.

### Bài W14-E1 · Đúng vai trò, sai chi nhánh

Điều phối viên A đổi giờ cho lượt thuộc chi nhánh B. Giao diện có nút đổi giờ. Kết quả nghiệp vụ cần là gì?

<details>
<summary>Lời giải W14-E1</summary>

Máy chủ từ chối cập nhật vì phạm vi không khớp. Không ghi thay đổi lịch hoặc giữ chỗ mới. Ghi quyết định theo quy tắc log. Sau đó thử người đúng chi nhánh với lượt cùng trạng thái để có ca đối chiếu được phép.

</details>

### Bài W14-E2 · Một tài khoản có hai vai trò

Một người vừa có vai trò điều phối vừa phụ trách tài chính và đã lập yêu cầu hoàn. Người đó bấm duyệt. Kiểm điều gì?

<details>
<summary>Lời giải W14-E2</summary>

So danh tính người duyệt với người đề nghị đã ghi trong hồ sơ. Từ chối dù tài khoản thuộc hai vai trò. Một nhân viên tài chính khác đúng phạm vi mới có thể thực hiện nếu các điều kiện khác đạt. Kiểm sổ hoàn vẫn chưa có hiệu lực sau lần từ chối.

</details>

### Bài W14-E3 · Tải báo cáo và phiên cũ

Một người đã chuyển khỏi nhóm báo cáo, còn tab và đường tải cũ. Viết hai ca cần chạy.

<details>
<summary>Lời giải W14-E3</summary>

Thử tải với quyền đã thu hồi và xác nhận máy chủ không gửi báo cáo. Thử một tài khoản còn quyền và kiểm chỉ nhận mức tổng hợp đã cấp. Xem cả dữ liệu đã được lưu cục bộ hoặc phản hồi có bộ nhớ đệm theo [W10](10-bo-nho-dem-http.md). Tab mở sẵn không cấp quyền mới.

</details>
