# Khung chương trình 6 buổi: Ứng dụng AI cho khối Sản xuất

Đơn vị tổ chức: CES Global. Giảng viên: Lưu Tuấn Anh.
Nguồn nội dung: chương trình 6 buổi trên landing page khóa học (`F:\GitHub\Ai-san-xuat\src\lib\san-xuat-sessions.ts`) và tài liệu Buổi 1 đã có trong repo.

Mỗi buổi 150 phút, trực tuyến. Công cụ chính: Claude Desktop, chế độ Code, gói Pro trở lên.
Cả khóa dùng chung nhà máy mẫu **Nhà máy ép nhựa và bao bì Minh An** (khoảng 250 công nhân, 2 ca, 18 máy ép). Toàn bộ dữ liệu là giả lập.

## Tổng quan

| Buổi | Tên buổi | Bậc kỹ thuật | Sản phẩm học viên mang về | Trạng thái |
|---|---|---|---|---|
| 1 | Thiết lập Claude và bộ não nhà máy Minh An | Claude Desktop, CLAUDE.md, bảo mật ba mức | Thư mục `AI-San-Xuat`, `CLAUDE.md` dự án và global, cây thư mục, `index.md` | Đã có tài liệu, slide |
| 2 | Skill: đóng gói SOP, WI, đào tạo công nhân mới và báo cáo ca | Skill | Một skill tự tạo theo công việc của mình; bộ 4 skill sản xuất; skill `slidemotion` | Đang soạn (ưu tiên) |
| 3 | MCP và Routine: nối Claude với kế hoạch, vật tư, tồn kho, mua hàng | MCP, tool, Routine, 4 mức kết nối | Bộ kết nối dữ liệu, Routine tồn kho buổi sáng | Khung |
| 4 | Kết hợp Skill, MCP và tool đa phương tiện cho QA/QC | Skill + MCP + ảnh; 4 cách dùng AI | Agent chất lượng, mẫu báo cáo 8D | Khung |
| 5 | Agent chuyên trách và Subagent cho bảo trì, an toàn, năng suất | Agent, Subagent, Vibe Code | `agent-bao-tri`, `agent-bao-cao-ca`, ứng dụng quản lý sản xuất | Khung |
| 6 | Agent Team: đội agent nhà máy và lộ trình triển khai | Agent Team, Vibe Code | Đội Agent Team, dashboard điều hành, kế hoạch 30-60-90 | Khung |

Mỗi buổi giữ cùng một cấu trúc tài liệu:

```
buoi-0X-ten-buoi/
├── 01_lam-theo-tung-buoc.md     giáo án: nhịp buổi, lý thuyết, các bước thao tác, prompt
├── 02_..., 03_...               tài liệu phát học viên cho từng bài thực hành
├── slide-buoi-0X.html           slide trình chiếu (mỗi bài thực hành 3 trang: tình huống, câu lệnh, kết quả)
└── demo/                        bộ file thực hành, đánh số 01_, 02_...
```

---

## Buổi 1. Thiết lập Claude và bộ não nhà máy Minh An

- **Mục tiêu:** Claude biết người dùng là ai, biết nội quy, biết giữ bí mật; mọi buổi sau xây trên phần nền này.
- **Nội dung:** lộ trình 6 buổi; mở chế độ Code đúng thư mục, duyệt quyền; soạn `CLAUDE.md` theo công việc; bốn luật an toàn (cấm xóa, bảo mật ba mức, đánh số và lưu bản cũ, tự mở file); cây thư mục và `index.md`; `CLAUDE.md` global.
- **Màn demo:** cùng một câu hỏi, so sánh câu trả lời trước và sau khi có `CLAUDE.md`.
- **Tài liệu:** `buoi-01-lam-theo-tung-buoc.md`, `slide-buoi-01-motion.html` (đã có).

## Buổi 2. Skill: đóng gói SOP, WI, đào tạo công nhân mới và báo cáo ca

- **Mục tiêu:** đóng gói việc lặp lại thành Skill để gọi lại bằng một câu, kết quả đúng một khuôn cho cả nhà máy.
- **Nội dung:** Skill là gì, khác `CLAUDE.md` ở điểm nào; cấu trúc một skill (thư mục, `SKILL.md`, phần khai báo `name`, `description`, phần thân); quy trình tạo skill 5 bước rồi đóng gói; kích hoạt và kiểm thử skill; bài tập tự tạo skill theo công việc; cài bộ skill sản xuất và skill `slidemotion` làm slide giao ban.
- **Màn demo:** từ ghi chú thô thay khuôn máy 07, nắn kết quả qua 5 lượt rồi nói "đóng gói lại thành skill". Đưa ghi chú thay khuôn máy 12: skill chạy đúng khuôn, liệt kê chỗ mâu thuẫn, gặp chỗ thiếu thông số thì hỏi lại thay vì tự điền.
- **Tài liệu:** thư mục `buoi-02-skill/` (chi tiết bên dưới).

## Buổi 3. MCP và Routine: nối Claude với kế hoạch, vật tư, tồn kho, mua hàng

- **Mục tiêu:** nối Claude với dữ liệu nhà máy theo mức kết nối doanh nghiệp đang có; đặt Routine chạy theo lịch mỗi sáng.
- **Nội dung dự kiến:** MCP và tool là gì; 4 mức kết nối theo landing page (mức 1 file xuất tay; mức 2 bảng tính dùng chung Google Drive, Sheets, OneDrive; mức 3 phần mềm quản trị ERP, kho, kế toán có API, chỉ quyền đọc; mức 4 MES, SCADA, cảm biến qua lớp trung gian do CNTT duyệt, AI không điều khiển máy); kết nối Google Drive và Sheets; đọc tồn kho, email báo giá; Routine chạy theo giờ.
- **Màn demo:** đơn gấp chèn giữa tuần, một câu lệnh ra danh sách vật tư sẽ hụt, kế hoạch tuần nháp và email nhắc nhà cung cấp (chưa gửi); Routine 7 giờ sáng chạy thử trên lớp.
- **Áp dụng văn phòng:** báo cáo chi phí qua Drive, Sheets; so sánh báo giá nhà cung cấp; Routine nhắc lịch bảo trì tới hạn.

## Buổi 4. Kết hợp Skill, MCP và tool đa phương tiện cho QA/QC

- **Mục tiêu:** chọn đúng cách dùng AI cho từng việc (hỏi trực tiếp, Skill, Agent, Subagent); áp dụng vào ảnh lỗi, Pareto, 8D, NCR/CAPA.
- **Nội dung dự kiến:** 4 cách dùng AI và tiêu chí chọn; đọc ảnh lỗi kèm mức độ chắc chắn; skill `soan-8d-pareto`; giới hạn khi ảnh thiếu sáng.
- **Màn demo:** ảnh vỏ hộp nghi lỗi và sổ lỗi hai tuần, một câu lệnh ra nhận định kèm mức chắc chắn, bảng Pareto, 8D nháp và 3 slide giao ban; đưa ảnh thiếu sáng để thấy AI nhận định sai.
- **Áp dụng văn phòng:** đọc ảnh hóa đơn, phiếu nhập kho; soát hồ sơ theo checklist; đọc báo giá PDF.

## Buổi 5. Agent chuyên trách và Subagent cho bảo trì, an toàn, năng suất

- **Mục tiêu:** giao trọn một vai cho Agent (vai trò, dữ liệu, công cụ, quyền, đầu ra); hai agent chạy nối tiếp.
- **Nội dung dự kiến:** khác nhau giữa Skill, Agent, Subagent; tạo `agent-bao-tri`, `agent-bao-cao-ca`; phần Vibe Code: mô tả quy trình bằng lời để Claude dựng ứng dụng quản lý sản xuất (lệnh sản xuất, nhật ký máy, phiếu kho).
- **Màn demo:** nhật ký máy đúng như thợ ghi; `agent-bao-tri` làm sạch, tô vàng dòng chưa chắc, lập Pareto dừng máy; `agent-bao-cao-ca` ra báo cáo ca một trang kèm đề nghị bảo trì ca sau.
- **Áp dụng văn phòng:** agent kế hoạch sản xuất, agent kế toán, agent mua hàng và chăm sóc khách hàng.

## Buổi 6. Agent Team: đội agent nhà máy và lộ trình triển khai

- **Mục tiêu:** ghép các agent thành đội do Agent Điều phối dẫn dắt, chạy song song và tuần tự, có điểm duyệt của con người; học viên bảo vệ đồ án cuối khóa.
- **Nội dung dự kiến:** Agent Điều phối; điểm duyệt của con người; phần Vibe Code: bổ sung dashboard, cảnh báo bảo trì, vật tư cho ứng dụng; kế hoạch 30-60-90 ngày.
- **Màn demo:** giảng viên đóng vai giám đốc lúc 7 giờ sáng: "Chạy ngày vận hành hôm nay". Ba agent chạy song song, Agent Điều phối ra tóm tắt một trang, dashboard báo sự cố cài sẵn kèm danh sách việc cần người quyết định.
- **Áp dụng văn phòng:** dashboard gom xưởng và văn phòng; một đơn hàng đi qua ba phòng; mỗi phòng đưa một quy trình vào kế hoạch 30-60-90.
