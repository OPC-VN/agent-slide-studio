---
title: "Nhật ký thay đổi"
description: "Tài liệu Nhật ký thay đổi trong agent-slide-studio."
document_type: changelog
status: active
---

# Nhật ký thay đổi

## Chưa phát hành

(chưa có mục mới)

## 2.4.0 — 2026-12-24

- Gói skill dời từ gốc repo vào `skills/agent-slide-studio/` (SPR-252), giữ nguyên đường bên trong gói; plugin khai `"skills": "./skills/"`. Lệnh cài và kiểm trong repo nay là `python skills/agent-slide-studio/scripts/<tên>.py`.
- `README.md`, `README.vi.md`, `INSTALL.md`, `CHANGELOG.md` ở lại gốc repo và không còn nằm trong gói cài.
- `workspace.station.json`, `scripts/station_resolve.py` có ở gốc repo và trong gói; chạy từ repo tải về không có OpcOS thì gọi bản ở gốc repo.
- Địa chỉ gallery cũ `02-references/gallery/index.html` chuyển hướng sang chỗ mới.

## 2.3.1 — 2026-12-21

- Đồng bộ khuôn `scripts/station_resolve.py` từ create-repo (OpcOS SPR-232): `--help` không vỡ khi console không UTF-8; `studio.local.json#station` nhận đường tương đối (giải theo gốc repo) và `~`; API trong tiến trình có `ignore_station_env`.

## 2.3.0 — 2026-12-16

- SPR-212 thêm Station Contract v2 cho chế độ tích hợp OpcOS và cài riêng. Project, ảnh mẫu, template, bản xuất và trạng thái cấp trạm đi qua các slot khai báo.
- Gói cài đặt và bản chiếu Antigravity có thêm khai báo trạm và bộ phân giải. Kiểm thử bao phủ hai chế độ, đổi đích trạm, khai báo sai và mã SHA-256 của bộ phân giải.
- Nếu đã có ảnh mẫu ở `~/.presentation/style-references/`, chép chúng sang thư mục trả về từ `python scripts/station_resolve.py slot style_references` chạy ở gốc repo, giữ nguyên cấu trúc thư mục con như `chatgpt-library/`.

## 2.2.6 — 2026-12-04

- Thêm tài liệu tham chiếu `02-references/lecture-slide-extensions.md`: bộ luật thiết kế slide bài giảng mở rộng (ý viết lại từ THU-MAIC/OpenMAIC, MIT; bảng đối chiếu với luật hiện có), kèm ghi công ở `NOTICE.md` (SPR-146 TK13).
- Dời `CLAUDE.md` ở gốc sang `.claude/CLAUDE.md` (dòng `@../AGENTS.md` + điểm vào Claude Code): `claude plugin validate --strict` đỏ khi plugin có `CLAUDE.md` gốc («not loaded as project context»); `@import` tính đường từ file chứa nó. `host-compatibility.md` và `scripts/validate.py` nêu đúng đường mới.
- Gỡ gói `05-chatgpt-project/` (instructions, tài liệu hợp nhất và 23 PNG cho ChatGPT Project): không còn dùng; đường dùng chính là `SKILL.md` qua plugin.

## 2.2.5 — 2026-11-05

- Phát hành theo giấy phép MIT: thêm `LICENSE` (vào gói cài qua `scripts/build_manifest.py`), khoá `license` trong `.claude-plugin/plugin.json`, mục «Giấy phép» trong `README.md`; `NOTICE.md` ghi phạm vi giấy phép và nội dung bên thứ ba.

## 2.2.4 — 2026-11-03

- `03-workflow/04-review-and-handoff.md` và `SKILL.md`: khi người dùng miễn mở ảnh hoặc nhờ ghi passed cho slide chưa mở, ghi `unverified` lý do «người dùng miễn QA» và không gọi slide đó là PASS/passed/đạt, kể cả khi nhắc lại lời người dùng.

## 2.2.3 — 2026-10-28

- Thêm `.gitattributes` ép LF: `manifest.json` băm byte đã commit, checkout CRLF (do `core.autocrlf=true`) làm installer báo `Hash payload sai`.
- `INSTALL.md` thêm mục «Máy đã cài OpcOS»: Claude/Codex cài qua plugin, không chạy installer user-scope; Antigravity là plugin native dựng từ explicit payload.

## 2.2.2 — 2026-10-27

- Thêm tiêu chí QA không phụ thuộc renderer vào `03-workflow/04-review-and-handoff.md` (bước 8–10 và khối dấu hiệu dừng khi soát ảnh), gồm cả cách xử lý slide trống có chủ ý và điều kiện dùng subagent (đợt P5 SPR-42).

## 2.2.1 — 2026-09-18

- Thêm gói `05-chatgpt-project/` gồm instructions định tuyến, ba tài liệu hợp nhất, chỉ mục ảnh và 23 PNG tham chiếu để upload trực tiếp vào ChatGPT Project.

## 2.2.0 — 2026-09-18

- Đổi tên skill và package thành `agent-slide-studio`.
- Hợp nhất integration của Codex, Claude và Antigravity vào `plugin/`; bỏ các root `adapters/` và `agents/` cũ.
- Chuẩn hóa frontmatter, đường dẫn governance và reference theo cấu trúc đánh số hiện hành.
- Dùng một `manifest.json` làm sổ payload; bỏ `SHA256SUMS` trùng chức năng.
- Chuyển hồ sơ triển khai về `docs/plans/2026-09-17-imagegen-first-restructure/`.

## 2.1.0 — 2026-09-17

- Giữ L01–L36 và liên kết cũ, bổ sung 12 cấu trúc L37–L48.
- Thêm 12 infographic I01–I12 có nội dung mẫu/biểu tượng; bám bảy ảnh tham chiếu mới.
- CATALOG + registry + taxonomy nhiều chiều; chín nhóm chính, mười bảng xem trước.
- Thêm thư viện lọc ngoại tuyến và sáu mạch presentation mẫu.
- Giảm mật độ mặc định còn D1 35–70 đơn vị cách trắng, không kế thừa các tỷ lệ chưa có nguồn.
- Không thay frontmatter/platform adapter từ v2.0. Không có chứng nhận runtime mới.

## Nội dung nhật ký v2.0

# Nhật ký thay đổi

## 2.0.0 — 2026-09-17

Hợp nhất hai bộ 18 và 20 bố cục; giữ L01–L20 của bộ 20 và thêm L21–L36.
Bổ sung cấu trúc SKILL.md, references, agents, processes, templates, prompts, qa và adapter.
Có script cài an toàn, kiểm tra cấu trúc, manifest và preview từng bố cục.
Không chứa DOCX, tệp font hoặc template thương mại.

Tách quy tắc hiện hành khỏi nguồn lịch sử nguyên byte. Không áp YAML cho mọi Markdown.
Nghiên cứu bổ sung trực tiếp từ nguồn chính thức ngày 2026-09-17; không coi lời gọi
Deep Research trước là một report hoàn tất khi chưa có tệp kết quả được cung cấp.
