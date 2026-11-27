# Tài liệu thực hành 1: Tạo Skill qua 5 bước, sau đó đóng gói

> Mục tiêu: từ một ghi chú thô, nắn kết quả qua 5 lượt cho tới khi đạt, rồi đóng gói toàn bộ lời dặn thành một skill dùng lại được.
>
> Ví dụ trong tài liệu: skill `soan-wi-thay-khuon`, biến ghi chú thay khuôn của thợ thành hướng dẫn công việc (WI) cho công nhân mới. Làm xong ví dụ, áp dụng đúng 5 bước này cho công việc của mình ở bài tập Phần E.

## Chuẩn bị

| Mục | Nội dung |
|---|---|
| Thư mục mở trong Claude | `AI-San-Xuat` (thư mục đã tạo ở Buổi 1, có sẵn `CLAUDE.md`) |
| File đưa vào | Chép `demo/01_ghi-chu-thay-khuon-may-07.md` vào thư mục `AI-San-Xuat` |
| Chế độ quyền | Hỏi trước khi làm (Ask permissions) |
| Kết quả | Một file WI thay khuôn máy 07 và thư mục `.claude/skills/soan-wi-thay-khuon/` có file `SKILL.md` |

**Quy tắc quan trọng:** làm cả 5 bước trong **cùng một phiên**. Bước đóng gói cần Claude nhớ toàn bộ những gì bạn đã dặn ở 5 bước trước.

---

## Vì sao phải làm tay trước rồi mới đóng gói

Skill tốt không viết ra từ trí tưởng tượng. Skill tốt là **những lời bạn đã phải dặn đi dặn lại**, được ghi lại một lần.

Giống như kèm một công nhân mới: lần đầu bạn chỉ "thay khuôn đi", người mới làm thiếu bước. Bạn nhắc thêm thứ tự, thêm thông số, thêm an toàn. Tới lần thứ năm người đó làm đúng, bạn mới viết ra tờ WI dán ở máy. Tờ WI đó chính là skill.

| Bước | Bạn dặn thêm điều gì | Sau này thành phần nào trong `SKILL.md` |
|---|---|---|
| 1 | Giao việc thô, xem kết quả đầu tiên | Phần "Khi nào dùng" |
| 2 | Khuôn đầu ra: tiêu đề, bảng, các mục cố định | Phần "Khuôn kết quả" |
| 3 | Thiếu thông số thì hỏi lại, không tự điền | Phần "Kiểm tra đầu vào" |
| 4 | Soát mâu thuẫn và bảo mật | Phần "Luật bắt buộc" |
| 5 | Cách viết, dòng ký cuối, nơi lưu file | Phần "Cách viết" và "Lưu file" |
| Đóng gói | Gom 5 bước thành `SKILL.md` | Toàn bộ skill |

---

## Bước 1. Giao việc thô

Gõ vào Claude:
```
Tôi gửi bạn file 01_ghi-chu-thay-khuon-may-07.md, là ghi chú thay khuôn máy 07 do tổ trưởng ghi vội.

Việc cần làm: viết lại ghi chú này thành hướng dẫn thay khuôn cho công nhân.
```

Bạn sẽ thấy: Claude viết được một bản hướng dẫn, nhưng thường gặp ba điểm chưa đạt:
- Trình bày mỗi lần một kiểu, không có mã tài liệu, người làm, người duyệt.
- Có thể tự thêm thông số không có trong ghi chú, ví dụ nhiệt độ khuôn, lực siết.
- Chép nguyên chữ "khoảng 30 phút" như một con số chắc chắn.

Ghi lại các điểm chưa đạt. Mỗi điểm sẽ thành một lời dặn ở bước sau.

---

## Bước 2. Đặt khuôn kết quả

Gõ vào Claude:
```
Viết lại theo đúng khuôn sau, lần nào cũng dùng khuôn này:

1. Tiêu đề: WI-<số>: <tên công việc>
2. Bảng thông tin: mã tài liệu, áp dụng cho máy nào, người soạn, người duyệt, ngày soạn, phiên bản
3. Các mục: Mục đích, Phạm vi, Dụng cụ và đồ bảo hộ, Các bước thực hiện, Tiêu chí đạt, Xử lý khi bất thường
4. Mục "Các bước thực hiện" là bảng 5 cột: Bước, Việc làm, Thông số, Người làm, Lưu ý an toàn
```

Bạn sẽ thấy: bản hướng dẫn có tiêu đề, bảng thông tin và bảng các bước rõ ràng. Một số ô thông số, người làm còn trống hoặc bị điền đại.

---

## Bước 3. Không tự điền, thiếu thì hỏi lại

Gõ vào Claude:
```
Thêm quy tắc cho việc này:

1. Không tự điền thông số, người làm, đồ bảo hộ nếu ghi chú không có. Ô nào thiếu thì ghi [CẦN BỔ SUNG].
2. Số đi kèm chữ "khoảng", "tầm", "chừng" thì ghi nguyên văn và thêm [CẦN XÁC NHẬN].
3. Trước khi viết, hỏi tôi tối đa 5 câu về những chỗ còn thiếu, mỗi câu một ý, chờ tôi trả lời rồi mới viết.

Làm lại từ đầu với file ghi chú máy 07 theo quy tắc này.
```

Bạn sẽ thấy: Claude hỏi lại, ví dụ khuôn nguội tới bao nhiêu độ thì được tháo, ai được vận hành cẩu, cần đồ bảo hộ gì, QC xem 5 shot theo tiêu chí nào. Trả lời 2-3 câu, câu nào chưa biết thì gõ `chưa có, để trống`.

Gợi ý trả lời (thông tin giả lập của nhà máy Minh An):
```
1. Khuôn nguội dưới 60 độ mới được tháo.
2. Chỉ người có chứng chỉ vận hành cẩu mới được cẩu khuôn.
3. Đồ bảo hộ: găng tay chịu nhiệt, giày bảo hộ, mũ bảo hộ.
4. Tiêu chí QC: chưa có, để trống.
```

---

## Bước 4. Soát mâu thuẫn và bảo mật

Gõ vào Claude:
```
Thêm hai quy tắc nữa:

1. Cuối tài liệu luôn có bảng "Chỗ mâu thuẫn và chỗ còn thiếu", 3 cột: Chỗ nào, Vấn đề là gì, Cần ai xác nhận.
2. Nếu ghi chú có tên khách hàng, giá, công thức pha màu, thông tin cá nhân công nhân thì dừng lại nhắc tôi, không chép các thông tin đó vào tài liệu.
```

Bạn sẽ thấy: cuối tài liệu có bảng các chỗ còn thiếu, ví dụ tiêu chí QC chưa có, thời gian chờ nguội mới là ước lượng.

---

## Bước 5. Hoàn thiện cách viết và nơi lưu

Gõ vào Claude:
```
Thêm các quy tắc cuối:

1. Mỗi bước bắt đầu bằng động từ, câu ngắn, để công nhân mới đọc là hiểu. Từ chuyên môn khó thì giải thích ngay trong câu.
2. Dòng cuối tài liệu luôn là: "Bản nháp do AI soạn, chờ trưởng bộ phận và QA kiểm tra, duyệt, ký ban hành."
3. Lưu file theo luật đánh số và thư mục trong CLAUDE.md, rồi mở file lên cho tôi xem.
```

Bạn sẽ thấy: file WI thay khuôn máy 07 được lưu đúng thư mục, có số thứ tự đầu tên, tự mở lên. Đọc lại một lượt. Chưa đạt chỗ nào thì dặn thêm cho tới khi đạt, mỗi lời dặn thêm cũng sẽ được đóng gói.

---

## Đóng gói thành skill

Kết quả đã đạt. Giờ gom toàn bộ lời dặn thành skill.

Gõ vào Claude (vẫn trong phiên đang làm):
```
Kết quả này đã đạt. Hãy đóng gói toàn bộ những gì tôi đã dặn trong phiên này thành một skill tên soan-wi-thay-khuon.

Việc cần làm:
1. Tạo thư mục .claude/skills/soan-wi-thay-khuon/ trong thư mục đang mở, bên trong có file SKILL.md.
2. Đầu file có phần khai báo gồm name và description. Description viết rõ skill làm gì và dùng khi nào, có các câu người dùng hay nói như "viết WI thay khuôn", "chuẩn hóa ghi chú thay khuôn", "soạn hướng dẫn thay khuôn".
3. Phần thân gồm: Khi nào dùng, Kiểm tra đầu vào (hỏi tối đa 5 câu), Khuôn kết quả, Cách viết, Luật bắt buộc, Lưu file, và một ví dụ ngắn lấy từ ghi chú máy 07.
4. Chỉ ghi những quy tắc tôi đã dặn, không tự thêm quy tắc mới.

Kết quả: báo cho tôi đường dẫn file SKILL.md và tóm tắt skill trong 5 dòng.
```

Bạn sẽ thấy: ô hỏi quyền tạo thư mục và file, đọc rồi cho phép. Claude báo đường dẫn, ví dụ `D:\AI-San-Xuat\.claude\skills\soan-wi-thay-khuon\SKILL.md`.

Lưu ý: thư mục `.claude` có thể bị ẩn trong File Explorer. Bật xem file ẩn: tab **View** (Xem), chọn **Show**, chọn **Hidden items**.

---

## Tự kiểm tra skill vừa đóng gói

Mở file `SKILL.md`, đối chiếu 5 điểm sau:

- [ ] Hai dòng `---` ở đầu file kẹp phần khai báo, có `name: soan-wi-thay-khuon`
- [ ] Tên thư mục trùng với `name`: chữ thường, không dấu, nối bằng gạch ngang
- [ ] `description` nói rõ **làm gì** và **dùng khi nào**, có các câu người dùng hay nói
- [ ] Có đủ các lời dặn ở Bước 2 tới Bước 5, không có quy tắc lạ Claude tự thêm
- [ ] Có dòng ký cuối "Bản nháp do AI soạn..."

Thiếu điểm nào thì gõ:
```
File SKILL.md còn thiếu: <ghi điểm còn thiếu>. Bổ sung giúp tôi, lưu bản cũ vào backup trước khi sửa.
```

Xong phần này, chuyển sang **Tài liệu thực hành 2: Kích hoạt và kiểm thử skill**.
