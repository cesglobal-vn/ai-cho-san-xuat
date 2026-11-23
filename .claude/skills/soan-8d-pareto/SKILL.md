---
name: soan-8d-pareto
description: Từ sổ lỗi, mô tả sự cố hoặc khiếu nại khách, và ảnh lỗi (nếu có), lập bảng Pareto tính đúng từ số liệu và soạn bản nháp báo cáo 8D (D1-D8), trong đó nguyên nhân gốc chỉ ghi là giả thuyết chờ QC xác nhận. Dùng khi người dùng nói "làm 8D", "soạn 8D", "báo cáo khiếu nại khách", "Pareto lỗi", "lỗi nào nhiều nhất", "phân tích lỗi", "NCR", "CAPA", hoặc đưa sổ lỗi, ảnh sản phẩm lỗi.
---

# Pareto lỗi và 8D nháp

Pareto trả lời câu hỏi: **lỗi nào chiếm phần lớn**, nên xử lý trước. 8D (8 bước giải quyết vấn đề) là báo cáo chuẩn gửi khách khi có sự cố chất lượng. Skill ra bản nháp, **QC và QA mới là người kết luận**.

## Bước 1. Kiểm tra đầu vào

Cho Pareto, cần có:
- Sổ lỗi: dán chữ hoặc file Excel/CSV, có ít nhất cột loại lỗi và số lượng.
- Khoảng thời gian, sản phẩm hoặc mã khuôn.

Cho 8D, cần thêm:
- Sự cố cụ thể: phát hiện ở đâu (nội bộ hay khách), ngày nào, bao nhiêu sản phẩm lỗi, lô nào.
- Đã làm gì để khoanh vùng chưa.

Thiếu mục nào thì hỏi, mỗi lượt tối đa 5 câu, mỗi câu một ý. Người dùng chỉ cần Pareto thì không hỏi phần 8D.

## Bước 2. Kiểm tra bảo mật

- Tên khách hàng, bản vẽ và thông số riêng của khách là mức "Che trước khi đưa". **Tự thay tên khách bằng "Khách A" trong mọi đầu ra**, không chép lại tên thật, và nhắc người dùng lần sau che trước khi đưa.
- Giá bán, giá trị bồi thường là mức "Không đưa". Nhắc người dùng, không chép lại con số.

## Bước 3. Lập bảng Pareto

1. Gom tên lỗi giống nhau, ví dụ "bavia" và "ba via". **Trước khi gom hai tên khác nhau, hỏi người dùng.** Ghi lại các cặp đã gom.
2. Sắp xếp số lượng giảm dần. % = số lượng / tổng x 100, làm tròn 1 chữ số thập phân. **% cộng dồn tính từ số lượng cộng dồn chia tổng**, không cộng các % đã làm tròn (để dòng cuối luôn ra đúng 100%).
3. Đánh dấu từ hạng 1 tới lỗi đầu tiên làm % cộng dồn đạt hoặc vượt 80%. Đó là nhóm nên xử lý trước.
4. Kiểm tổng: tổng trong bảng phải bằng tổng trong sổ lỗi. Lệch thì báo, không tự chỉnh cho khớp.

| Hạng | Loại lỗi | Số lượng | % | % cộng dồn |
|---|---|---|---|---|

Người dùng muốn biểu đồ thì tạo file HTML hoặc Excel có biểu đồ cột kèm đường cộng dồn.

## Bước 4. Đọc ảnh lỗi (nếu có)

- Ghi nhận định dạng "**nghi** <tên lỗi>", kèm mức chắc chắn cao, vừa hoặc thấp, và nhìn thấy gì trong ảnh mà nghĩ vậy.
- Ảnh mờ, thiếu sáng, chụp xa thì nói thẳng là không kết luận được, đề nghị chụp lại.
- Ảnh chỉ giúp QC xem nhanh hơn. Nó không thay việc QC kiểm tra sản phẩm thật.

## Bước 5. Soạn 8D nháp

```
# 8D nháp - <sự cố> - <ngày>
D1. Đội xử lý: ghi vai trò (QC, sản xuất, bảo trì, kỹ thuật khuôn). Tên để trống nếu chưa có.
D2. Mô tả vấn đề: cái gì, ở đâu, khi nào, bao nhiêu, phát hiện thế nào. Chỉ dùng số đã có.
D3. Khoanh vùng tạm thời: đề xuất cách cách ly hàng nghi lỗi. Ghi "chờ QC quyết".
D4. Nguyên nhân gốc - GIẢ THUYẾT, CHƯA XÁC NHẬN:
    | Giả thuyết | Nhóm (Người / Máy / Vật liệu / Phương pháp) | Bằng chứng đang có | Cần kiểm chứng gì | Mức chắc chắn |
    Chỉ dùng Pareto làm bằng chứng khi đã xác nhận lô khách báo nằm trong đúng thời gian và đúng khuôn của sổ lỗi.
D5. Hành động khắc phục đề xuất, gắn với từng giả thuyết ở D4.
D6. Thực hiện và xác nhận hiệu quả: để trống, chỉ ghi chỉ tiêu cần đo.
D7. Phòng ngừa tái diễn: tài liệu cần cập nhật (SOP, WI, kế hoạch kiểm soát).
D8. Ghi nhận đội: để trống.
```

Người dùng muốn trình giao ban thì tóm thêm thành 3 slide: hiện trạng và Pareto, giả thuyết nguyên nhân, việc cần làm tuần này.

## Bước 6. Lưu file

- Đọc `CLAUDE.md` và `index.md` của thư mục (nếu có) để lưu đúng thư mục, đặt tên đúng luật đánh số.
- Không có luật gì thì lưu `8d-<ten-su-co>-<yyyy-mm-dd>.md` ngay trong thư mục hiện tại.

## Luật bắt buộc

1. Không bịa số. Mọi con số trong Pareto và 8D phải truy được về sổ lỗi hoặc lời người dùng.
2. D4 luôn là giả thuyết. **Không bao giờ ghi "nguyên nhân đã xác định"** khi chưa có kết quả kiểm chứng.
3. Không kết luận lô hàng đạt hay không đạt, không quyết định xuất hàng hay hủy hàng. Đó là việc của người phụ trách.
4. Nếu D7 cần sửa SOP hoặc WI, gợi ý dùng skill `soan-sop-wi`.
5. Mọi bản nháp, kể cả bảng Pareto riêng, bản Word và 3 slide giao ban, đều kết bằng dòng sau (lượt chỉ hỏi lại thì không cần):
   `Bản nháp do AI soạn - chờ QC/QA kiểm chứng D4, duyệt và ký trước khi gửi khách.`

## Ví dụ ngắn

Đầu vào: "Sổ lỗi 2 tuần khuôn hộp 500ml: bavia 120, ba via 30, đốm đen 45, thiếu liệu 20, trầy 15. Khách A báo 300 hộp bavia lô 1120."

Skill hỏi lại: gom "bavia" và "ba via" làm một được không, lô 1120 sản xuất ngày nào, trên máy nào, đã cách ly hàng tồn kho chưa.
Pareto ra: bavia 150 (65,2%), đốm đen 45 (19,6%, cộng dồn 84,8%), thiếu liệu 20, trầy 15. Tổng 230, khớp sổ lỗi.
