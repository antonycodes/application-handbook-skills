# Kiểm toán Product Discovery — Ask Why (BA Zone)

Ngày khảo sát: 30/12/2026. Nguồn: https://github.com/phucnt-bazone-vietnam/product-discovery.git
Snapshot nhánh main: `6665fba8bafb8198c2d0416415bccd472c0a2b2e` (29/05/2026, Update README.md).
Phạm vi: toàn bộ 13 file tracked tại commit này, không bao gồm lịch sử Git, branches khác hay tài liệu khóa học riêng. Bản gốc được lưu nguyên trạng trong vendor/product-discovery; LICENSE-UPSTREAM giữ nguyên cả ghi chú attribution và phương pháp nâng cao không công khai.

## Kiểm tra từng file

| File | Quan sát thực tế | Áp dụng / giới hạn |
|---|---|---|
| .gitignore | Bỏ file metadata OS/editor | Không cần tích hợp vào workflow |
| LICENSE | MIT kèm yêu cầu ghi tác giả, ghi chú methodology nâng cao proprietary | Giữ nguyên đầy đủ; không tuyên bố sử dụng phần không công khai |
| CHANGELOG.md | V1.0.0, mô tả workflow, references và ví dụ | Snapshot cố định, không coi mô tả changelog là test |
| README.md | Song ngữ, hướng dẫn Projects/prompt/skill-runner, giới hạn viết spec | Tạo hướng dẫn CLI hiện hành riêng |
| SKILL.md | 10 intent, 5 lớp, bảng thiếu dữ kiện, hỏi theo ưu tiên, scan ngoại lệ, stop gate, 13 trường | Adapt cho khảo sát as-is trước, không hỏi thông tin đã có; giữ stop gate cho mục tiêu tương lai |
| references/detection-logic.md | 10 nhóm tín hiệu, solution bias ưu tiên, phản hồi theo bối cảnh | Dùng cho elicitation, không mặc định mọi task tài liệu là feature request |
| references/requirement-layers.md | Business, stakeholder, functional, NFR, transition; ví dụ và dấu hiệu thiếu | Ghi trạng thái đủ/một phần/chưa biết + bằng chứng; N/A có lý do |
| references/question-library.json | 12 nhóm câu hỏi domain, dạng JSON dữ liệu | Chọn theo gap; không chạy như JSON Schema dù có khóa $schema |
| references/output-schema.json | 13 trường required, 2 string + 11 array of string; draft-07 | Thiếu cấu trúc evidence, định danh, as-is/to-be, owner và transition riêng; giữ schema gốc không sửa |
| templates/findings-summary.md | Template có cú pháp Handlebars, 13 mục, KPI/role/risk/owner fields | Không tương thích trực tiếp với array string trong schema; thay bằng schema/Markdown contract riêng, không render ngầm |
| examples/test-ai-feature-digital-school.md | Hai lượt, kiểm tra bias, phương án không AI, KPI, privacy | Hữu ích nhưng lượt 2 có nhiều câu hơn giới hạn; target X% chưa xác nhận mà đánh lớp business đủ |
| examples/test-mentor-booking-bazone.md | Workaround, ops pain, no-show, quota, phương án lịch dùng chung | Không mặc định thiếu hệ thống là nguyên nhân gốc; cần xác nhận, gom câu hỏi theo ưu tiên |
| examples/test-certificate-digital-school.md | Điều kiện cấp, xác minh QR, gian lận, thu hồi, NFR | Tách điều kiện người dùng xác nhận khỏi mục tiêu suy luận; phân kỳ câu hỏi |

## Kết luận và quyết định thiết kế

- Mạnh ở discovery-first: phân biệt triệu chứng/giải pháp/nhu cầu, hỏi ngắn, phản hồi xác nhận và phát hiện rủi ro. Không có script thực thi và không có pipeline đọc code, quản lý bằng chứng, cập nhật theo Git hoặc bộ test tự động.
- Metadata gốc có author/website/license/version ngoài name/description; vẫn giữ nguyên ở vendor nhưng skill mới chỉ dùng 2 trường portable.
- Số Step 6 bị lặp (edge case và stop condition). Tách rõ các cổng thực thi trong orchestrator.
- Template tham chiếu KPI baseline/target/deadline, stakeholder role/org/interest, risk description/likelihood/impact/mitigation, open question question/owner/deadline; schema gốc không có các cấu trúc đó. Không ép dữ liệu thành string giả.
- 5 lớp có transition nhưng schema không có trường transition riêng. Bổ sung trong discovery draft của bộ mới.
- Stop gate gốc hợp lý cho future spec; với tài liệu hệ thống đang chạy, cho phép phát hành bản nháp có UNKNOWN và CONFLICT, không giả định đã hoàn tất discovery.
- Chỉ bản nguyên vẹn của upstream được đặt ở vendor, không đăng ký làm skill tự động. Các reference cần thiết được phân phối với hb-product-discovery (giữ nguyên attribution và LICENSE); adapter mới có tên khác để tránh xung đột.
- Ví dụ gốc là checklist thủ công, không phải log chạy thành công. Bộ mới có fixture và unit test xác thực cấu trúc; chất lượng câu trả lời agent vẫn cần đánh giá thực tế trên CLI.
