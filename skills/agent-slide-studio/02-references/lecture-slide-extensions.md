---
title: "Luật slide bài giảng mở rộng"
description: "Bảy luật bổ sung cho slide bài giảng (ngưỡng chữ, không gán giảng viên, chữ trên nền hình, ba kiểu vạch, thang chữ cách đều, ký hiệu công thức, ảnh có ID) và bảng đối chiếu các điểm chưa thành luật."
document_type: reference-guide
status: active
---

# Luật slide bài giảng mở rộng

Tài liệu này chỉ thêm các luật **mới** và **chênh** so với luật hiện hành của gói. Nó không thay luật gốc: khi hai bên khác nhau, đọc luật gốc trước rồi mới áp phần mở rộng. Luật gốc nằm ở [design-system.md](../01-design/design-system.md) (canvas, lưới, cỡ chữ, đường nối), [principles.md](../01-design/principles.md) (mạch bài, mật độ, ID chữ) và [review-and-handoff.md](../04-templates/review-and-handoff.md) (cổng QA từng ảnh và toàn deck).

Hai ràng buộc giữ nguyên cho mọi luật dưới đây:

- Sàn chữ 18 pt của xưởng không bị hạ ([design-system.md](../01-design/design-system.md), mục Cấp bậc chữ). Không luật nào ở đây dùng số điểm ảnh hay khung toạ độ để đo.
- Ngưỡng nào chưa đo trên deck thật được ghi rõ là chưa đo; QA ghi `unverified` thay vì suy ra.

## L-A. Chữ hiển thị là ý ngắn

- **Luật:** mỗi ý hiển thị trên slide bài giảng nên dài khoảng 20 từ trở xuống. Câu dài hơn là dấu hiệu lời giảng bị dán lên slide; chuyển phần thừa sang ghi chú giảng viên hoặc tách ý.
- **Lý do:** slide hỗ trợ người học theo dõi và tra cứu, không thay lời giảng. Luật gốc đã tách chữ hiển thị khỏi ghi chú nhưng chưa có ngưỡng đếm.
- **Cách kiểm khi QA:** đếm từ từng ý trong khóa chữ của slide; ý vượt ngưỡng thì đánh dấu `needs_revision` và ghi slide lệch ở dòng «Nhịp, density, thuật ngữ». Ngưỡng 20 từ là giá trị mượn, **chưa đo trên deck thật**; nếu một deck có thuật ngữ dài hợp lý thì ghi ngoại lệ có lý do thay vì ép.
- **Mở rộng từ:** [principles.md](../01-design/principles.md) mục Slide phục vụ một kết quả và mục Mật độ và bản chữ.

## L-B. Không gán lời hay vai giảng viên vào chữ slide

- **Luật:** chữ hiển thị không mang giọng hay tên của một người dạy: không «mẹo của thầy/cô», không tiêu đề nhắc giảng viên. Lời nhắn riêng cho người dạy ở lại ghi chú giảng viên.
- **Lý do:** deck được dùng lại bởi nhiều người dạy và nhiều lớp; chữ gán cho một người làm deck lạc chỗ khi đổi người trình bày.
- **Cách kiểm khi QA:** thêm một lượt rà ở mục «Nhịp, density, thuật ngữ» của QA toàn deck: tìm tên riêng, đại từ xưng hô và nhãn vai giảng viên trong mọi chữ hiển thị; mỗi chỗ tìm thấy là một lỗi `failed` có số slide.
- **Mở rộng từ:** [principles.md](../01-design/principles.md) mục Slide phục vụ một kết quả (tách ghi chú giảng viên) và [review-and-handoff.md](../04-templates/review-and-handoff.md) mục QA toàn deck.

## L-C. Chữ đặt trên nền hình có khung bao đều

- **Luật:** chữ nằm trên ảnh hay nền phức tạp phải có một khung nền bao quanh; khung có đệm đều bốn phía và chữ nằm giữa khung. Khung vừa đủ ôm chữ, không để chữ sát mép hay tràn ra ngoài.
- **Lý do:** chữ đặt thẳng lên hình mất tương phản và dễ bị cắt khi hình đổi; khung đệm đều giữ khả năng đọc và nhịp với card khác trong deck.
- **Cách kiểm khi QA:** mở ảnh ở kích thước đầy đủ, nhìn từng khối chữ trên nền hình: có khung, đệm bốn phía nhìn đều, chữ ở giữa khung. Ghi kết quả ở cổng «Crop, overlap, safe margin». Không đo bằng số điểm ảnh; không có công thức tính khung.
- **Mở rộng từ:** [design-system.md](../01-design/design-system.md) mục Canvas và lưới (căn mép card trước khi thêm bóng) và [principles.md](../01-design/principles.md) mục Tổ chức nhận thức (hình và card phải giải thích ý).

## L-D. Ba kiểu vạch có tên, mỗi vạch phải có nghĩa

- **Luật:** vạch trang trí chỉ được dùng theo ba kiểu có tên, mỗi kiểu một vai:
  1. **Gạch chân tiêu đề:** một vạch ngắn dưới tiêu đề để neo vùng title.
  2. **Vạch phân mục:** một vạch ngang tách hai nhóm ý trong cùng slide.
  3. **Vạch đánh dấu đoạn:** một vạch đứng cạnh một đoạn để nhấn đoạn đó là trích dẫn, ví dụ hoặc lưu ý.
  Điều kiện chung của xưởng vẫn áp: mỗi đường phải có nghĩa, không trang trí rỗng, không xuyên chữ hay icon.
- **Lý do:** vạch có tên giúp deck nhất quán; điều kiện «đường phải có nghĩa» ngăn việc thêm vạch chỉ để lấp chỗ trống.
- **Cách kiểm khi QA:** với mỗi vạch trên slide, trả lời được: thuộc kiểu nào trong ba kiểu, và bỏ nó đi thì nghĩa nào mất. Vạch không trả lời được thì ghi lỗi ở cổng «Khả năng đọc và phân cấp». Ba kiểu trong một slide là quá tay; tối đa một kiểu nổi bật mỗi slide.
- **Mở rộng từ:** [design-system.md](../01-design/design-system.md) mục Icon, hình neo và đường nối; [principles.md](../01-design/principles.md) mục Tổ chức nhận thức (đường nối và mũi tên phải có nghĩa).

## L-E. Thang chữ cách đều, tính theo pt, không dưới sàn 18 pt

- **Luật:** các cấp chữ liền nhau trong một deck (tiêu đề, phụ đề, ý chính, thân) cách nhau một bước đều và nhìn thấy được; mọi cấp tính theo pt và **không cấp nào dưới sàn 18 pt**. Chú thích nhỏ hơn sàn phải tách slide hoặc rút gọn có duyệt, không hạ cỡ.
- **Lý do:** thứ bậc đều giúp mắt đi đúng đường đọc; số đo theo pt khớp luật gốc, tránh trộn hai đơn vị.
- **Cách kiểm khi QA:** lập danh sách các cấp chữ dùng trong deck; kiểm hai cấp liền nhau cách nhau đều (không có cặp quá gần hoặc quá xa so với cặp khác) và không cấp nào dưới 18 pt. Cấp thấp nhất chỉ xác nhận được trên artifact có cỡ thật; ảnh sinh chỉ cho thấy font appearance nên ghi `unverified` nếu không có artifact.
- **Mở rộng từ:** [design-system.md](../01-design/design-system.md) mục Cấp bậc chữ (tiêu đề 32–40 pt, thân 20–24 pt, sàn 18 pt).

## L-F. Chữ hiển thị không chứa ký hiệu lệnh công thức

- **Luật:** chữ hiển thị không được lọt ký hiệu lệnh của ngôn ngữ soạn công thức (dạng gạch chéo ngược kèm tên lệnh, mũ và chỉ số trong ngoặc nhọn). Công thức là một khối riêng, dựng đúng dạng hiển thị, không lẫn vào dòng chữ thường.
- **Lý do:** ký hiệu lệnh lọt vào ảnh làm người học thấy mã thay vì công thức; lỗi này dễ xảy ra khi nội dung đi qua nhiều bước sinh.
- **Cách kiểm khi QA:** thêm một dòng vào cổng «Exact text, dấu, số, đơn vị» của QA từng ảnh: đọc mọi chữ hiển thị tìm ký hiệu lệnh; công thức nếu có phải nằm trong khối riêng và đọc ra đúng dạng toán học. Ghi `failed` kèm vị trí khi tìm thấy.
- **Mở rộng từ:** [review-and-handoff.md](../04-templates/review-and-handoff.md) cổng Exact text; [principles.md](../01-design/principles.md) mục Tổ chức nhận thức (công thức chỉ thêm khi hoàn tất thông điệp).

## L-G. Ảnh trong deck map có ID và nguồn

- **Luật:** mỗi ảnh dùng trong deck được ghi vào deck map với ID ổn định và nguồn, như chữ hiển thị đã phải có. Không bịa ảnh không có nguồn; ảnh giữ nguyên tỷ lệ gốc, không kéo méo để vừa khung.
- **Lý do:** luật «không bịa nguồn» hiện chỉ áp cho chữ; ảnh không nguồn là rủi ro bản quyền và sai sự thật trong bài giảng.
- **Cách kiểm khi QA:** đối chiếu từng ảnh trên slide với deck map: có ID, có nguồn, và tỷ lệ hiển thị khớp tỷ lệ gốc (cổng «Dimensions / ratio»). Ảnh thiếu ID hoặc nguồn là `failed`.
- **Mở rộng từ:** [principles.md](../01-design/principles.md) mục Mật độ và bản chữ (ID và nguồn) và [review-and-handoff.md](../04-templates/review-and-handoff.md) cổng Dimensions / ratio.

## Bảng đối chiếu: điểm chưa thành luật

Các dòng dưới đây chỉ ghi nhận, không phải luật. Không dòng nào đưa số điểm ảnh vào xưởng.

| Điểm | Quyết định | Lý do |
|---|---|---|
| Tỷ lệ chữ trên ô của ảnh sinh | Chưa thử đo; không thành luật | Cần một lần đo thử trên ảnh sinh thật trước khi đặt ngưỡng; không dùng công thức toạ độ. |
| Ngưỡng lệch tâm khi căn giữa | Giữ luật căn đều của xưởng; ngưỡng 2 px không áp cho ảnh sinh | Ảnh sinh không có khung điểm ảnh cố định để đo. |
| Khoảng cách chuẩn giữa các thành phần | Chỉ thêm sau khi đo trên canvas 1920×1080 | Xưởng chưa có số khoảng cách; không lấy số từ nguồn ngoài. |

## Nguồn ý

Các ý trong tài liệu này được viết lại bằng lời của xưởng sau khi đối chiếu với mẫu thiết kế slide của THU-MAIC/OpenMAIC (commit `d710d7219`, giấy phép MIT). Không trích nguyên văn, không chép khung toạ độ hay số điểm ảnh. Ghi công ở [NOTICE.md](../NOTICE.md). Điểm trùng với luật hiện hành (phần tử song song, chồng chéo) không thành luật ở đây.
