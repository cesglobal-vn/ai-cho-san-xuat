---
name: dao-tao-cong-nhan-moi
description: Biến một SOP hoặc WI có sẵn thành gói đào tạo cho công nhân mới - tóm tắt một trang dễ hiểu, lịch kèm cặp theo ngày, 10 câu kiểm tra có đáp án và checklist để người kèm cặp ký. Dùng khi người dùng nói "đào tạo công nhân mới", "soạn tài liệu đào tạo", "làm bài kiểm tra cho công nhân", "lịch kèm cặp", "người mới vào ca", hoặc đưa một SOP/WI và muốn dạy lại cho người mới.
---

# Đào tạo công nhân mới

Skill này chỉ dạy lại những gì **đã có trong SOP hoặc WI**. Nó không tự nghĩ ra quy trình.

## Bước 1. Kiểm tra đầu vào

Cần có:
- **Một SOP hoặc WI** (đường dẫn file, hoặc dán nội dung). Nếu người dùng chỉ có lời kể hay ghi chú thô thì dừng, đề nghị chạy skill `soan-sop-wi` trước.
- Vị trí công việc của người mới, ví dụ "đứng máy ép ca 2".
- Người mới đã từng làm nhà máy chưa.
- Số ngày kèm cặp. Người dùng không nói thì đề xuất 5 ngày và hỏi xác nhận.
- Vai trò người kèm cặp, ví dụ "tổ trưởng" hoặc "thợ đứng máy lâu năm".

Thiếu mục nào thì hỏi, mỗi lượt tối đa 5 câu, **mỗi câu một ý**, chờ trả lời rồi mới làm tiếp.

## Bước 2. Kiểm tra bảo mật

Người mới chỉ ghi bằng mã nhân viên hoặc "Người mới 1", "Người mới 2". Họ tên điền tay vào Phần D khi in ra.
Đầu vào có họ tên, CCCD, số điện thoại, địa chỉ, lương thì nhắc đây là mức "Không đưa", **không chép lại** các thông tin đó vào câu trả lời hay tài liệu.

## Bước 3. Soạn gói đào tạo gồm 4 phần

Người dùng chỉ xin một phần (ví dụ chỉ bài kiểm tra) thì làm phần đó, rồi hỏi có cần đủ 4 phần không.

**Phần A. Tóm tắt một trang, đọc trong 5 phút**
- Việc này để làm gì, làm sai thì hậu quả là gì
- Các bước chính, tối đa 7 dòng
- 3 điều tuyệt đối cấm (lấy từ phần an toàn của SOP)
- Gặp bất thường thì báo ai

**Phần B. Lịch kèm cặp theo ngày**

| Ngày | Nội dung | Người mới làm gì | Người kèm kiểm gì | Qua ngày khi |
|---|---|---|---|---|

Đi từ xem, tới làm có người kèm, tới tự làm có người kiểm. An toàn luôn ở ngày 1.

**Phần C. 10 câu kiểm tra**
- 7 câu trắc nghiệm, mỗi câu 3-4 lựa chọn.
- 3 câu tình huống lấy từ mục "Xử lý khi gặp bất thường" hoặc mục an toàn của SOP. Ví dụ dạng câu: "Đang chạy thì thấy <bất thường có trong SOP>, bạn làm gì?". SOP không có mục bất thường thì bỏ câu tình huống, ghi vào "SOP cần bổ sung".
- Mỗi câu có đáp án và **ghi rõ lấy từ mục nào của SOP**. Câu nào không dẫn được về SOP thì bỏ.

**Phần D. Checklist kỹ năng để ký**

| Kỹ năng | Đạt / Chưa | Ngày | Người kèm ký | Trưởng ca ký |
|---|---|---|---|---|

Mỗi dòng là một bước quan trọng trong SOP.

## Bước 4. Lưu file

- Đọc `CLAUDE.md` và `index.md` của thư mục (nếu có) để lưu đúng thư mục, đặt tên đúng luật đánh số.
- Không có luật gì thì lưu `dao-tao-<ten-cong-viec>.md` ngay trong thư mục hiện tại.
- Người dùng muốn in phát cho công nhân thì xuất thêm Word.

## Luật bắt buộc

1. Chỉ dạy những gì có trong SOP hoặc WI. SOP thiếu chỗ nào thì ghi vào cuối file mục "SOP cần bổ sung", không tự lấp.
2. Lời lẽ đơn giản: câu ngắn, không quá 20 chữ một câu, thuật ngữ khó thì giải thích trong ngoặc.
3. Không bao giờ kết luận người mới "đủ năng lực". Việc đó do người kèm cặp và trưởng ca quyết.
4. Mọi bản nháp, kể cả bản Word để in, đều kết bằng dòng sau (lượt chỉ hỏi lại thì không cần):
   `Bản nháp do AI soạn - chờ trưởng ca và người kèm cặp duyệt trước khi dùng.`

## Ví dụ ngắn

Đầu vào: "Làm tài liệu đào tạo từ file wi-thay-khuon-may-7.md cho 2 bạn mới vào ca 2." (tài liệu sẽ ghi "Người mới 1", "Người mới 2")

Skill hỏi lại: hai bạn đã từng làm nhà máy chưa, kèm cặp mấy ngày (đề xuất 5 ngày), ai là người kèm.
Trả lời xong mới ra gói 4 phần A, B, C, D như trên.
