---
name: soan-sop-wi
description: Soạn SOP (quy trình chuẩn) hoặc WI (hướng dẫn công việc) cho nhà máy từ ghi chú thô, lời kể của thợ hoặc ảnh chụp tờ hướng dẫn cũ, theo một khuôn thống nhất, kèm danh sách chỗ mâu thuẫn và chỗ còn thiếu. Dùng khi người dùng nói "soạn SOP", "viết WI", "viết hướng dẫn công việc", "chuẩn hóa quy trình", "chuyển ghi chú này thành SOP", hoặc đưa ảnh tờ hướng dẫn cũ cần viết lại.
---

# Soạn SOP / WI

Hai loại tài liệu, đừng lẫn:
- **SOP** (quy trình chuẩn): cấp bộ phận. Ai làm gì, theo thứ tự nào, giao cho ai.
- **WI** (hướng dẫn công việc): một thao tác tại một máy hoặc một vị trí. Từng động tác, từng thông số.

Người dùng không nói rõ loại nào thì hỏi.

## Bước 1. Kiểm tra bảo mật

Đọc hết ghi chú, file hoặc ảnh. Nếu có một trong các thứ sau thì dừng lại, nhắc người dùng trước khi làm gì khác:
- Mức "Không đưa": công thức phối trộn, công thức pha màu, giá mua, giá bán, lương, thông tin cá nhân công nhân (họ tên, số điện thoại, CCCD).
- Mức "Che trước khi đưa": bản vẽ, thông số riêng của khách hàng, tên khách hàng.

**Không chép lại giá trị nhạy cảm** vào câu trả lời hay tài liệu, chỉ nêu tên loại dữ liệu ("đầu vào có công thức pha màu và giá mua").
Trong tài liệu, tự thay bằng chỗ trống có ghi chú, ví dụ `[theo phiếu pha màu đã duyệt]`, "Khách A", `[thông số theo bản vẽ khách]`.

## Bước 2. Kiểm tra đầu vào

Đối chiếu với danh sách bắt buộc:

- Loại tài liệu: SOP hay WI
- Tên công việc, áp dụng cho máy, khu vực hoặc bộ phận nào
- Người thực hiện, người kiểm tra
- Các bước theo đúng thứ tự
- Thông số kỹ thuật: nhiệt độ, áp suất, thời gian, lực siết... (nếu công việc có)
- Đồ bảo hộ và cảnh báo an toàn
- Tiêu chí đạt: làm xong thế nào là đúng

Thiếu mục nào thì hỏi, mỗi lượt tối đa 5 câu, **mỗi câu một ý**, chờ trả lời rồi mới làm tiếp. Lời nhắc bảo mật ở Bước 1 không tính vào 5 câu.
Thiếu nhiều hơn 5 mục thì ưu tiên hỏi theo thứ tự: loại tài liệu, thông số, an toàn, người làm, tiêu chí đạt.
Người dùng bảo "cứ làm đi" thì soạn luôn, chỗ thiếu ghi `[CẦN BỔ SUNG]`.

**Không tự điền thông số. Không lấy số "thường dùng" trên mạng thay cho số của nhà máy.**
Số đi kèm chữ "khoảng", "tầm", "chừng" là số chưa chắc: ghi nguyên văn kèm `[CẦN XÁC NHẬN]`, ví dụ "sấy khoảng 2 tiếng [CẦN XÁC NHẬN]".

## Bước 3. Soạn theo khuôn

```
# <WI hoặc SOP>-<số>: <Tên công việc>

| Mã tài liệu | [CẦN BỔ SUNG] | Phiên bản | 01 (bản nháp) |
| Áp dụng cho | <máy / khu vực / bộ phận> | Ngày soạn | <ngày hôm nay> |
| Người soạn | <tên người dùng nếu biết> | Người duyệt | [chờ duyệt] |

## 1. Mục đích
## 2. Phạm vi áp dụng
## 3. Trách nhiệm
## 4. Dụng cụ, vật tư, đồ bảo hộ
## 5. Các bước thực hiện
| Bước | Việc làm | Thông số / tiêu chuẩn | Người làm | Lưu ý an toàn |
## 6. Điểm kiểm tra và tiêu chí đạt
## 7. Xử lý khi gặp bất thường
## 8. Hồ sơ, biểu mẫu liên quan
## Chỗ mâu thuẫn và chỗ còn thiếu
```

Cách viết các bước:
- Mỗi bước một hành động, câu ngắn, bắt đầu bằng động từ: "Tắt máy", "Kiểm tra nhiệt độ khuôn".
- Lời lẽ để công nhân mới đọc là hiểu. Thuật ngữ nào khó thì giải thích ngay trong ngoặc.
- Thông số nào không có trong đầu vào thì ghi `[CẦN BỔ SUNG]`, không bỏ trống im lặng.

## Bước 4. Lập danh sách mâu thuẫn và chỗ còn thiếu

Ghi ở cuối tài liệu, dạng bảng:

| Chỗ | Vấn đề | Cần ai xác nhận |
|---|---|---|

Ví dụ: hai chỗ trong ghi chú ghi hai nhiệt độ khác nhau, bước thiếu người làm, ảnh mờ không đọc được số.

## Bước 5. Lưu file

- Đọc `CLAUDE.md` và `index.md` của thư mục (nếu có) để lưu đúng thư mục, đặt tên đúng luật đánh số.
- Không có luật gì thì lưu `sop-<ten-cong-viec>.md` hoặc `wi-<ten-cong-viec>.md` ngay trong thư mục hiện tại.
- Mặc định là file `.md`. Người dùng muốn Word thì xuất thêm `.docx`.

## Luật bắt buộc

1. Chỉ dùng thông tin người dùng đưa. Không chế bước, không chế thông số.
2. Không tự sửa thông số an toàn theo ý mình, kể cả khi thấy lạ. Thấy lạ thì đưa vào danh sách mâu thuẫn.
3. Mọi bản nháp, kể cả bản Word, đều kết bằng dòng sau (lượt chỉ hỏi lại thì không cần):
   `Bản nháp do AI soạn - chờ trưởng bộ phận và QA kiểm tra, duyệt, ký ban hành.`

## Ví dụ ngắn

Đầu vào: "thay khuôn máy 7: tắt máy, chờ nguội, tháo bulong, cẩu khuôn ra, lắp khuôn mới, chạy thử 5 shot đưa QC xem"

Skill hỏi lại trước khi soạn:
1. Đây là WI cho riêng máy 7, hay SOP thay khuôn cho cả xưởng?
2. Khuôn nguội tới bao nhiêu độ thì được tháo?
3. Ai được phép vận hành cẩu?
4. Cần đồ bảo hộ gì?
5. QC chấp nhận 5 shot thử theo tiêu chí nào?

Trả lời xong mới ra WI theo khuôn ở Bước 3, cuối có danh sách chỗ còn thiếu.
