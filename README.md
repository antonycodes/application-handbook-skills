# Application Handbook Skills v1.0.0

Bộ 11 Agent Skills để xây dựng và duy trì cẩm nang ứng dụng hiện hữu: bằng chứng trước, discovery sau, biên soạn Markdown, kiểm toán và cập nhật theo thay đổi source code. Dành cho BA/PO, tech lead, đội vận hành và AI coding agents.

Nguồn phương pháp discovery: **Phúc NT · BA Zone · Digital School** — https://bazone.org. Đây là bộ mở rộng độc lập, không phải sản phẩm chính thức BA Zone. Xem [NOTICE](NOTICE.md), [LICENSE-UPSTREAM](LICENSE-UPSTREAM), [đánh giá từng file](docs/upstream-audit.md) và snapshot gốc ở vendor/product-discovery.

## 1. Cài đặt (macOS/Linux/Windows)

Yêu cầu Python 3.10+; Git phục vụ revision/diff. Giải nén ZIP và mở terminal tại thư mục application-handbook-skills. Không cần pip, npm, API key hay dịch vụ bên ngoài. Các skill không yêu cầu MCP hoặc agent framework riêng.

```bash
# Xem trước — chưa ghi file
python3 install.py --target both --scope project --project /path/to/your-app --dry-run

# Cài cả Claude Code và Codex trong project
python3 install.py --target both --scope project --project /path/to/your-app
```

Trên Windows có thể dùng `py -3` thay cho `python3`. Đặt đường dẫn trong dấu nháy nếu có khoảng trắng.

| CLI | Project | User (mọi project) | Kích hoạt rõ ràng |
|---|---|---|---|
| Claude Code | .claude/skills/ | ~/.claude/skills/ | /hb-handbook |
| Codex | .agents/skills/ | ~/.agents/skills/ | $hb-handbook (hoặc /skills chọn skill) |

Cài riêng bằng `--target claude` hoặc `--target codex`. Dùng `--scope user` để cài cho tài khoản hệ điều hành hiện tại (ví dụ VPS). Installer sao chép đủ thư mục skill, từ chối toàn bộ nếu phát hiện tên trùng, không ghi đè. Cài thủ công: copy **các thư mục con** trong skills/ vào đúng đường dẫn trên (không copy thư mục vendor). Không cần cài hai nơi nếu chỉ dùng một CLI. Mở phiên làm việc trong repo ứng dụng và chọn skill rõ ràng; nếu CLI chưa hiện skill, kiểm tra đúng scope/path và khả năng nhận skill ở phiên bản đang dùng.

Tài liệu CLI đối chiếu ngày 30/12/2026:
- Claude Code: https://code.claude.com/docs/en/skills
- Codex: https://developers.openai.com/codex/skills (redirect: https://learn.chatgpt.com/docs/build-skills)
Chỉ dùng frontmatter name/description; metadata agents/openai.yaml tùy chọn cho Codex. Hai CLI đọc cùng nội dung, không phụ thuộc slash-command dispatch tự động. Chưa kiểm thử trực tiếp trong hai runtime.

## 2. Chạy lần đầu

Từ repo ứng dụng, dùng một trong hai prompt (giữ nguyên repo của bạn):
- Claude Code: `/hb-handbook Xây dựng bộ cẩm nang ứng dụng hiện hữu bằng tiếng Việt. Đọc source trước, ghi chứng cứ và câu hỏi chưa biết. Chỉ sửa docs/application-handbook, không sửa code.`
- Codex: `$hb-handbook Xây dựng bộ cẩm nang ứng dụng hiện hữu bằng tiếng Việt. Đọc source trước, ghi chứng cứ và câu hỏi chưa biết. Chỉ sửa docs/application-handbook, không sửa code.`

Prompt tiếp theo:
- RESUME: Tiếp tục từ coverage và registry hiện tại, ưu tiên các câu hỏi chưa xác nhận.
- AUDIT: Chỉ kiểm toán cẩm nang và đối chiếu các claim security/permission/API với code; không chỉnh file.
- UPDATE: Sau release, phân tích thay đổi từ baseline, cập nhật chapter bị ảnh hưởng và báo cáo gap.
- DISCOVER: Làm rõ mục tiêu tính năng mới bằng hb-product-discovery; tách TO_BE khỏi AS_IS.

Đừng gửi bí mật, dữ liệu production hoặc source không có quyền. Chỉ cung cấp repo/môi trường được phép đọc. Không cần trả lời hết câu hỏi để nhận draft; xác nhận nghiệp vụ theo từng vòng.

## 3. Danh mục skill

| Skill | Chức năng |
|---|---|
| hb-handbook | Orchestrator, build/resume/update/audit/discover |
| hb-codebase | Reverse engineering, inventory, trace |
| hb-product-discovery | Ask Why, 5 lớp yêu cầu, gap, stakeholder |
| hb-business | Business rule, chức năng, vai trò, workflow |
| hb-architecture | Component/container, dependency, ADR |
| hb-data-api | Data dictionary, ERD, endpoint, webhook |
| hb-ux-guide | UI inventory, hướng dẫn tác vụ theo vai trò |
| hb-operations | Security, deployment, runbook, kiểm thử |
| hb-writer | Biên soạn, index, cross-reference |
| hb-audit | Kiểm chứng, audit và quality gate |
| hb-change | Git diff, drift, impact, cập nhật gia tăng |

## 4. Đầu ra

Mặc định `docs/application-handbook/`:
- 00-index.md
- 01-product-overview.md đến 18-discovery.md (18 chương bao phủ product, domain, feature, role, workflow, architecture, data, API, UI, user guide, security, deployment, operations, testing, decisions, roadmap, changelog, discovery).
- registry.json: claim, evidence, revision, quan hệ và trạng thái (xem schema trong skills/hb-handbook/references/registry.schema.json).
- coverage.json: trạng thái khảo sát từng chương, không đánh đồng với chất lượng nội dung.

Từng khẳng định có ID ổn định [C-0001], nguồn E-0001 và revision. AS_IS/TO_BE độc lập với độ tin cậy: VERIFIED, CONFIRMED, INFERRED, UNKNOWN, CONFLICT, OUTDATED. Không gọi code tĩnh là bằng chứng runtime. Xem [hợp đồng dữ liệu](skills/hb-handbook/references/contract.md) và [ví dụ](examples/README.md).

## 5. Công cụ tùy chọn (offline)

Từ thư mục gói ZIP, dùng đường dẫn repo thực tế:
```bash
python3 skills/hb-handbook/scripts/handbook.py init --repo /path/to/your-app
python3 skills/hb-handbook/scripts/handbook.py validate --repo /path/to/your-app
python3 skills/hb-handbook/scripts/handbook.py impact --repo /path/to/your-app
```

Init chỉ tạo mới, không đè handbook. Baseline khởi tạo null cho đến khi khảo sát và review xong. Validate trả code 0 nếu không có lỗi cấu trúc (có thể có warnings), 1 khi lỗi cấu trúc, 2 khi lỗi thao tác/đọc. Impact cần baseline SHA đã review và là ancestor của HEAD; trả JSON gồm file thay đổi, claim trực tiếp/gián tiếp, docs, file chưa map và dirty paths. Thay đổi rename được biểu diễn như đường dẫn cũ/mới. Không tự cập nhật baseline. Dùng `--handbook relative/path` với root khác. Không chạy init nếu đã có cẩm nang; hãy yêu cầu agent ánh xạ schema và bảo toàn nội dung.
Validator không chứng minh đúng nghiệp vụ, xác minh nguồn người dùng, độ đủ của coverage, nội dung của locator symbol hoặc quyền triển khai; hb-audit cần đọc nguồn độc lập.

## 6. Kiểm thử

```bash
python3 -m unittest discover -s tests -v
```
Xem [kịch bản thử nghiệm agent](tests/SCENARIOS.md) và [kết quả](docs/validation-report.md). Test tự động sử dụng Git repo giả lập trong thư mục tạm; không truy cập production. Tách kết quả test chương trình khỏi test hành vi LLM.

## 7. Cập nhật / gỡ

Sao lưu skill đã chỉnh riêng. Installer cố ý không có force overwrite. Để nâng cấp, đối chiếu bản cũ và bản mới, chuyển 11 thư mục hb-* của gói sang vị trí backup ngoài các skill directories, rồi cài bản mới. Chỉ gỡ các thư mục được gói này cài (11 tên ở bảng trên), không xóa toàn bộ .claude/skills hoặc .agents/skills; cẩm nang trong repo không bị xóa khi gỡ skill.

## 8. Giới hạn thiết kế

Một workflow hướng dẫn AI agent, không phải ứng dụng tự động reverse-engineer mọi framework. Các bước survey, đọc evidence, viết Markdown và xác nhận stakeholder cần agent thực hiện. Không có kết nối production, crawler, chạy migrations, hooks hoặc tự động CI. Không tự fork/push dự án. Baseline chỉ được cam kết khi review xong; coverage ghi rõ phần chưa khảo sát. Không bảo đảm agent tự kích hoạt đúng trên mọi bản CLI: gọi rõ skill là cách được khuyến nghị.
