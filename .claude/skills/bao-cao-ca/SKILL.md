---
name: bao-cao-ca
description: Lập báo cáo ca một trang từ nhật ký ca hoặc nhật ký máy ghi tay (viết tắt, thiếu giờ, ghi lộn xộn) - sản lượng so với kế hoạch, dừng máy, chất lượng, an toàn, việc bàn giao ca sau, và bảng các dòng cần trưởng ca xác nhận. Dùng khi người dùng nói "báo cáo ca", "tổng hợp ca", "làm báo cáo cuối ca", "ca 2 hôm qua thế nào", "máy nào dừng lâu nhất", hoặc đưa nhật ký ca, nhật ký máy, ảnh sổ giao ca.
---

# Báo cáo ca

Nhật ký ca thường ghi vội: viết tắt, thiếu giờ, số lệch nhau. Việc của skill là **tổng hợp đúng phần chắc chắn, và chỉ rõ phần chưa chắc**, không đoán thay người ghi.

## Bước 1. Kiểm tra đầu vào

Cần có:
- Nhật ký ca hoặc nhật ký máy: dán chữ, file Excel/CSV, hoặc ảnh sổ.
- Ca nào, ngày nào.
- Kế hoạch sản lượng theo từng máy. Máy nào thiếu kế hoạch hoặc thiếu sản lượng thực tế thì **không tính % cho máy đó**, ghi "chưa có kế hoạch" hoặc "chưa ghi thực tế".
- Nhật ký không ghi năm thì dùng năm hiện tại và ghi vào mục 7 để xác nhận.

Đọc từng dòng nhật ký. Dòng nào thuộc một trong các loại sau thì đưa vào danh sách "cần xác nhận":
- Thiếu giờ bắt đầu hoặc giờ kết thúc dừng máy
- Viết tắt hoặc tiếng lóng chưa rõ nghĩa
- Số mâu thuẫn, ví dụ sản lượng lớn hơn công suất máy, phế phẩm lớn hơn sản lượng
- Chữ trong ảnh mờ, không đọc chắc được

Có dòng cần xác nhận thì hỏi người dùng trước, mỗi lượt tối đa 5 câu, mỗi câu một ý. Người dùng bảo "cứ làm đi" thì vẫn làm, nhưng giữ các dòng đó trong mục 7 của báo cáo.

**Viết tắt lạ thì hỏi, không đoán.** Người dùng giải thích xong, hỏi họ có muốn ghi vào mục "Từ điển viết tắt" trong `CLAUDE.md` để lần sau khỏi hỏi lại không.

## Bước 2. Kiểm tra bảo mật

Nhật ký có tên khách hàng, giá, lương, thông tin cá nhân công nhân thì nhắc người dùng. Báo cáo ca chỉ ghi tên người theo vai trò hoặc mã, ví dụ "thợ đứng máy 7".

## Bước 3. Tính toán

- Tổng phút dừng chỉ cộng các dòng **đủ cả giờ bắt đầu và giờ kết thúc**. Ghi rõ: "chưa tính N dòng thiếu giờ".
- Ghi phép tính ngắn bên cạnh con số tổng, để người duyệt kiểm lại được.
- % đạt kế hoạch = thực tế / kế hoạch x 100, làm tròn một chữ số thập phân.

## Bước 4. Viết báo cáo theo khuôn

```
# Báo cáo ca <số ca> - ngày <dd/mm/yyyy>
Người lập: <vai trò> | Trưởng ca: [chờ xác nhận]

## 1. Tóm tắt 3 dòng
## 2. Sản lượng
| Máy | Sản phẩm / khuôn | Kế hoạch | Thực tế | Đạt % | Phế phẩm |
## 3. Dừng máy
| Máy | Từ | Đến | Phút | Lý do | Đã xử lý chưa |
Tổng phút dừng: ... (phép tính). Máy dừng lâu nhất (chỉ xét dòng đủ giờ): ...
Có dòng thiếu giờ thì ghi thêm: "có thể chưa phải máy dừng lâu nhất, xem mục 7".
## 4. Chất lượng
## 5. An toàn
## 6. Bàn giao cho ca sau
## 7. Dòng cần trưởng ca xác nhận
| Dòng gốc trong nhật ký | Vì sao chưa chắc | Cần hỏi gì |
```

Mặc định gọn trong một trang. Người dùng muốn bản gửi tin nhắn Zalo thì rút còn tối đa 10 dòng, giữ nguyên số liệu và câu "chờ xác nhận". Bản Zalo vẫn kết bằng dòng "Bản nháp do AI soạn...", dòng này không tính vào 10 dòng.

## Bước 5. Lưu file

- Đọc `CLAUDE.md` và `index.md` của thư mục (nếu có) để lưu đúng thư mục, đặt tên đúng luật đánh số.
- Không có luật gì thì lưu `bao-cao-ca-<so-ca>-<yyyy-mm-dd>.md` ngay trong thư mục hiện tại.

## Luật bắt buộc

1. Không bịa số. Không tự điền giờ dừng, không ước lượng sản lượng.
2. Không gộp lý do dừng máy khác nhau thành một nếu nhật ký không ghi vậy.
3. Không đưa ra kết luận kỹ thuật như "hỏng gia nhiệt". Chỉ ghi lại đúng lý do người thợ đã ghi, và đề xuất kiểm tra nếu cần.
4. Mục nào nhật ký không ghi thì viết "Nhật ký không ghi". **Không bao giờ viết "không có sự cố"** khi nhật ký không nói vậy, nhất là mục An toàn.
5. Mọi bản nháp, kể cả bản Zalo, đều kết bằng dòng sau (lượt chỉ hỏi lại thì không cần):
   `Bản nháp do AI soạn - chờ trưởng ca xác nhận trước khi gửi quản đốc.`

## Ví dụ ngắn

Đầu vào:
```
Ca 2 - 22/11. M3 dừng 20h15-21h05 kẹt khuôn. M7 dừng thay khuôn. M11 rò dầu, đã báo BT.
M3 ra 2.400 sp, phế 35. M7 ra 1.100.
```

Skill hỏi lại: máy 7 dừng thay khuôn từ mấy giờ tới mấy giờ, "BT" có phải là bộ phận bảo trì không, máy 11 có phải dừng không, kế hoạch sản lượng ca 2 là bao nhiêu.
Báo cáo ra: máy 3 dừng 50 phút (20h15 tới 21h05). Dòng máy 7 nằm trong mục 7, chưa được cộng vào tổng phút dừng.
