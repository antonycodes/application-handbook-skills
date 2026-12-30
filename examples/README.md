# Ví dụ minh họa

order-demo/ là một fixture giả lập nhỏ với source Python và cẩm nang nháp đã điền. Không mô phỏng một ứng dụng hoàn chỉnh. Hai claim về hàm có evidence CODE, hai claim còn lại UNKNOWN; không suy ra API, mục tiêu hay persistence. Baseline=null vì chưa gắn vào commit riêng. Bốn chương PARTIAL; các chương còn lại PENDING. Không có dữ liệu thật.

Từ root gói:
```bash
python3 skills/hb-handbook/scripts/handbook.py validate --repo examples/order-demo
```
Kết quả mong đợi: không lỗi cấu trúc, warnings về baseline/working-tree evidence. Dùng một bản sao ở repo riêng để thử UPDATE sau khi tạo Git commit và review thật.

## Ví dụ prompt
- /hb-handbook Hãy xây dựng cẩm nang của ứng dụng đặt hàng hiện tại, lấy source làm bằng chứng as-is; không suy đoán KPI.
- $hb-product-discovery Mục tiêu mới là tự động hóa phê duyệt. Hãy xác định vấn đề và hỏi tối đa 3 câu trước khi thiết kế.
- $hb-change Sau khi đổi guard và thêm role, cập nhật handbook và giữ nguyên ID của claim có cùng ý nghĩa.
