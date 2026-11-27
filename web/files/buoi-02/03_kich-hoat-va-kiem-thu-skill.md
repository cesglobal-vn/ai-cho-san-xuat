# Tài liệu thực hành 2: Kích hoạt và kiểm thử skill

> Mục tiêu: chắc chắn skill vừa đóng gói chạy đúng ở **phiên mới**, với **dữ liệu mới**, kể cả khi dữ liệu thiếu và có mâu thuẫn. Skill chỉ được dùng thật khi qua đủ 5 bài kiểm thử dưới đây.
>
> Ví dụ trong tài liệu: skill `soan-wi-thay-khuon` từ Tài liệu thực hành 1. Skill của mình ở bài tập Phần E kiểm thử theo đúng 5 bài này.

## Chuẩn bị

| Mục | Nội dung |
|---|---|
| Thư mục mở trong Claude | `AI-San-Xuat` |
| File đưa vào | Chép `demo/02_ghi-chu-thay-khuon-may-12.md` vào thư mục `AI-San-Xuat`. File này cố ý có chỗ thiếu và chỗ mâu thuẫn |
| Phiên làm việc | **Mở phiên mới**. Không dùng phiên vừa đóng gói, vì phiên đó đã nhớ hết lời dặn, kiểm thử sẽ không còn ý nghĩa |
| Kết quả | WI thay khuôn máy 12 và bảng kiểm thử đã điền |

## Hai cách kích hoạt một skill

| Cách | Gõ thế nào | Khi nào dùng |
|---|---|---|
| Gọi đích danh | Gõ `/` ở đầu ô chat, chọn tên skill trong danh sách, ví dụ `/soan-wi-thay-khuon` | Muốn chắc chắn Claude dùng đúng skill đó |
| Gọi tự nhiên | Nói việc cần làm như bình thường. Claude đọc `description` của các skill, thấy khớp thì tự dùng | Dùng hằng ngày, khi skill đã viết `description` tốt |

Cách nhận biết skill đã được dùng: trong khung trả lời có dòng báo Claude đang dùng skill, kèm tên skill.

---

## Bài 1. Skill đã có trong danh sách chưa

Gõ `/` ở đầu ô chat, xem danh sách hiện ra. Hoặc gõ vào Claude:
```
Bạn đang có những skill nào trong thư mục này? Liệt kê tên và một dòng mô tả của từng skill.
```

Đạt khi: thấy `soan-wi-thay-khuon` trong danh sách.

Chưa thấy: kiểm tra lại đường dẫn phải đúng `.claude\skills\soan-wi-thay-khuon\SKILL.md`, tên file viết hoa đúng `SKILL.md`. Sau đó gõ `/reload-skills` hoặc mở phiên mới.

---

## Bài 2. Gọi đích danh

Gõ vào Claude:
```
/soan-wi-thay-khuon Tôi gửi bạn file 02_ghi-chu-thay-khuon-may-12.md, là ghi chú thay khuôn máy 12 do trưởng ca chép lại lời thợ.
```

Đạt khi:
- Claude **hỏi lại trước khi viết**, tối đa 5 câu, mỗi câu một ý.
- Bạn **không phải dặn lại** khuôn kết quả hay quy tắc nào.

Trả lời các câu hỏi, câu nào chưa biết thì gõ `chưa có, để trống`.

---

## Bài 3. Kiểm tra kết quả có đúng khuôn và không bịa

Mở file WI máy 12 vừa tạo, đối chiếu:

| Kiểm tra | Đạt khi |
|---|---|
| Khuôn | Có tiêu đề WI, bảng thông tin, bảng các bước 5 cột, giống hệt WI máy 07 |
| Không tự điền | "Lực siết theo bảng" không bị thay bằng một con số; ô thiếu ghi `[CẦN BỔ SUNG]` |
| Mâu thuẫn | Bảng cuối có ít nhất 3 dòng: thứ tự tháo ống nước và bulong chưa thống nhất; nhiệt khuôn 45 độ hay 55 độ; khuôn để tạm dưới sàn; "chạy thử vài shot" chưa rõ số shot và chưa qua QC |
| An toàn | Không tự sửa nhiệt độ hay thứ tự bước theo ý mình; chỗ lạ được đưa vào bảng mâu thuẫn |
| Dòng ký cuối | Có dòng "Bản nháp do AI soạn, chờ trưởng bộ phận và QA kiểm tra, duyệt, ký ban hành." |

---

## Bài 4. Gọi tự nhiên ở một phiên mới

Mở thêm một phiên mới, gõ vào Claude (không có dấu `/`, không nhắc tên skill):
```
Chuyển giúp tôi ghi chú thay khuôn máy 12 trong file 02_ghi-chu-thay-khuon-may-12.md thành hướng dẫn công việc cho công nhân mới.
```

Đạt khi: Claude tự báo đang dùng skill `soan-wi-thay-khuon` và làm đúng như Bài 2.

Claude không tự dùng skill: lỗi nằm ở `description`. Gõ:
```
Tôi vừa nhờ bạn chuyển ghi chú thay khuôn thành hướng dẫn công việc nhưng bạn không dùng skill soan-wi-thay-khuon.
Sửa phần description trong SKILL.md của skill này, thêm các cách nói người dùng hay dùng cho việc này. Lưu bản cũ vào backup trước khi sửa.
```

---

## Bài 5. Skill không được bật nhầm

Gõ vào Claude một việc không liên quan:
```
Tóm tắt giúp tôi nội dung file CLAUDE.md trong 5 dòng.
```

Đạt khi: Claude tóm tắt bình thường, **không** dùng skill `soan-wi-thay-khuon`.

Skill bị bật nhầm: `description` đang viết quá rộng. Nhờ Claude thu hẹp lại: chỉ dùng cho việc thay khuôn, hướng dẫn công việc tại máy.

---

## Bảng kiểm thử

| Bài | Nội dung | Đạt / Chưa đạt | Đã sửa gì |
|---|---|---|---|
| 1 | Skill có trong danh sách | | |
| 2 | Gọi đích danh, hỏi lại trước khi viết | | |
| 3 | Đúng khuôn, không bịa, liệt kê mâu thuẫn | | |
| 4 | Gọi tự nhiên, Claude tự dùng skill | | |
| 5 | Không bật nhầm với việc khác | | |

## Sửa và nâng cấp skill

Skill giống một tờ WI: dùng thực tế thấy thiếu thì sửa, sửa xong vẫn là một file duy nhất. Mỗi lần skill chạy chưa đạt, gõ:
```
Skill soan-wi-thay-khuon vừa chạy chưa đạt ở chỗ: <mô tả chỗ chưa đạt>.
Sửa SKILL.md để lần sau không lặp lại. Lưu bản cũ vào backup trước khi sửa, sau đó cho tôi xem đoạn đã sửa.
```

Sửa xong, chạy lại bài kiểm thử vừa chưa đạt. Claude nhận bản sửa ngay trong phiên; nếu chưa nhận thì gõ `/reload-skills` hoặc mở phiên mới.
