# Buổi 2: Biến việc lặp lại thành Skill, gọi một câu là làm

> Cách dùng file này: mỗi phần có hai khúc. Khúc **Lý thuyết** đọc để hiểu mình sắp làm gì và vì sao. Khúc **Thao tác** có sẵn prompt, sao chép rồi dán vào Claude Desktop, chế độ **Code**.
>
> Buổi này dùng kèm hai tài liệu thực hành:
> - `02_tao-skill-5-buoc.md`: tạo skill qua 5 bước rồi đóng gói
> - `03_kich-hoat-va-kiem-thu-skill.md`: kích hoạt và kiểm thử skill
>
> Sáu phần, đi từ dễ tới khó:
> - Phần A: Skill là gì, khác `CLAUDE.md` ở điểm nào, việc nào nên làm thành skill
> - Phần B: cấu trúc một skill, đọc mổ xẻ một skill mẫu của nhà máy
> - Phần C: tạo skill qua 5 bước rồi đóng gói (giảng viên làm mẫu, học viên làm theo)
> - Phần D: kích hoạt và kiểm thử skill
> - Phần E: bài tập: tự tạo skill cho công việc của mình
> - Phần F: cài bộ skill khối sản xuất và skill `slidemotion` làm slide giao ban

## Chuẩn bị trước buổi học

- [ ] Đã xong Buổi 1: có thư mục `AI-San-Xuat`, có `CLAUDE.md` với bốn luật an toàn.
- [ ] Tải bộ file thực hành Buổi 2, chép 3 file trong thư mục `demo/` vào thư mục `AI-San-Xuat`:
  - `01_ghi-chu-thay-khuon-may-07.md`: ghi chú thay khuôn, dùng để tạo skill
  - `02_ghi-chu-thay-khuon-may-12.md`: ghi chú thay khuôn khác, dùng để kiểm thử skill
  - `03_nhat-ky-ca-2-ngay-25-11.md`: nhật ký ca, dùng cho skill `bao-cao-ca` và làm slide
- [ ] Chuẩn bị **một việc lặp lại của mình** cho bài tập Phần E, kèm một mẫu dữ liệu thô đã che tên người, tên khách hàng, con số nhạy cảm (mức xanh hoặc mức vàng đã che).
- [ ] Máy Windows đã cài Git for Windows (Buổi 1). Phần F cần Git để tải skill.

## Nhịp buổi (150 phút)

| Phần | Nội dung | Phút | Dạng |
|---|---|---|---|
| A | Skill là gì, khác `CLAUDE.md`, việc nào nên làm thành skill | 10' | LT 10' |
| B | Cấu trúc một skill, mổ xẻ skill `bao-cao-ca` | 20' | LT 10' + HV 10' |
| C | Tạo skill qua 5 bước, đóng gói | 35' | DEMO 10' + HV 25' |
| D | Kích hoạt và kiểm thử skill | 20' | LT 3' + HV 17' |
| E | Bài tập: tự tạo skill cho công việc của mình | 35' | HV 30' + chữa bài 5' |
| F | Cài bộ skill sản xuất và `slidemotion`, làm slide giao ban | 20' | DEMO 5' + HV 15' |
| | Hỏi đáp, tổng kết | 10' | |

LT = giảng viên giảng. HV = học viên thực hành. DEMO = giảng viên làm mẫu, học viên quan sát.

Ghi chú cho giảng viên: lớp chậm thì Phần F chuyển thành DEMO, học viên tự cài ở nhà theo hướng dẫn.

---

## PHẦN A. Skill là gì

### Lý thuyết

Buổi 1, trợ lý đã có **tờ nội quy** `CLAUDE.md`: biết bạn là ai, biết luật bảo mật. Nhưng nội quy chỉ nói chung. Khi giao một việc cụ thể như soạn WI thay khuôn hay lập báo cáo ca, bạn vẫn phải dặn lại từng bước, từng khuôn, từng luật. Hôm nay dặn đủ, mai quên một ý, kết quả lại khác.

Nhà máy giải quyết chuyện này bằng **WI dán ở máy**: ai đứng máy cũng làm theo cùng một tờ, kết quả đồng đều. **Skill chính là tờ WI viết cho trợ lý.** Viết một lần, lần sau chỉ cần nói một câu, trợ lý tự mở đúng tờ và làm đúng từng bước.

| | `CLAUDE.md` (Buổi 1) | Skill (Buổi 2) |
|---|---|---|
| Giống | Tờ nội quy dán trên bàn | Tờ WI dán ở từng máy |
| Nội dung | Điều luôn đúng cho mọi việc: bạn là ai, luật bảo mật, cách lưu file | Quy trình chi tiết của **một** việc: các bước, khuôn kết quả, luật riêng |
| Khi nào Claude đọc | Đầu mỗi phiên, luôn luôn | Chỉ khi việc bạn giao khớp với skill |
| Số lượng | Một file cho mỗi thư mục | Mỗi việc lặp lại một skill |

Việc nào nên làm thành skill: đủ cả ba điều kiện sau.
1. **Lặp lại**: làm ít nhất mỗi tuần một lần.
2. **Có khuôn**: kết quả lần nào cũng cùng một dạng, ví dụ báo cáo ca, WI, biên bản, phiếu đề xuất.
3. **Đã phải dặn đi dặn lại**: lần nào giao cũng phải nhắc khuôn, nhắc "không được tự điền số".

Một hiểu lầm thường gặp: skill là một file mẫu tải trên mạng về dùng ngay. Skill tốt nhất là skill **sinh ra từ chính công việc của bạn**, từ những lời bạn đã dặn trợ lý. Skill tải về (Phần F) dùng được, nhưng phải đọc trước và chỉnh lại cho đúng nhà máy mình.

---

## PHẦN B. Cấu trúc một skill

### Lý thuyết

Một skill chỉ là **một thư mục chứa một file chữ tên `SKILL.md`**. Không cần cài phần mềm, không cần biết lập trình.

```
AI-San-Xuat/
├── CLAUDE.md                        tờ nội quy (Buổi 1)
├── index.md
└── .claude/
    └── skills/                      tủ đựng các tờ WI cho trợ lý
        ├── bao-cao-ca/
        │   └── SKILL.md
        ├── soan-sop-wi/
        │   └── SKILL.md
        └── soan-wi-thay-khuon/      skill bạn tự tạo ở Phần C
            └── SKILL.md
```

Ba quy tắc bắt buộc:
1. **Nơi để:** `.claude/skills/<ten-skill>/` trong thư mục dự án (chỉ dùng cho thư mục đó), hoặc `C:\Users\<tên-tài-khoản>\.claude\skills\<ten-skill>\` (dùng cho mọi thư mục trên máy).
2. **Tên file:** đúng `SKILL.md`, viết hoa cả bốn chữ.
3. **Tên thư mục:** chữ thường, không dấu, nối bằng gạch ngang, tối đa 64 ký tự, trùng với `name` trong file. Ví dụ `soan-wi-thay-khuon`.

File `SKILL.md` có hai phần:

**Phần khai báo** nằm ở đầu file, kẹp giữa hai dòng `---`:
```
---
name: bao-cao-ca
description: Lập báo cáo ca một trang từ nhật ký ca hoặc nhật ký máy ghi tay... Dùng khi người dùng nói "báo cáo ca", "tổng hợp ca", "làm báo cáo cuối ca", "máy nào dừng lâu nhất", hoặc đưa nhật ký ca, ảnh sổ giao ca.
---
```

- `name`: tên skill, cũng là lệnh gọi đích danh `/bao-cao-ca`.
- `description`: **tấm biển treo ngoài cửa**. Claude không đọc hết mọi skill mỗi lần, chỉ đọc các tấm biển này. Việc bạn giao khớp tấm biển nào, Claude mới mở skill đó ra đọc toàn bộ. Vì vậy `description` phải ghi rõ **làm gì** và **dùng khi nào**, kèm những câu người dùng hay nói. Tối đa 1.024 ký tự.

**Phần thân** là quy trình chi tiết. Skill sản xuất nên có đủ 6 mục:

| Mục | Trả lời câu hỏi | Ví dụ trong `bao-cao-ca` |
|---|---|---|
| Kiểm tra đầu vào | Cần có gì, thiếu thì hỏi gì | Thiếu kế hoạch thì không tính % đạt |
| Kiểm tra bảo mật | Dữ liệu nào phải dừng lại nhắc | Tên khách, giá, lương thì nhắc |
| Các bước làm | Làm theo thứ tự nào | Đọc nhật ký, tính dừng máy, viết báo cáo |
| Khuôn kết quả | Kết quả trình bày ra sao | Báo cáo 7 mục, mục 7 là dòng cần xác nhận |
| Luật bắt buộc | Điều tuyệt đối không làm | Không bịa số, không viết "không có sự cố" khi nhật ký không ghi |
| Ví dụ ngắn | Một đầu vào và kết quả mẫu | Nhật ký ca 2 ngày 22/11 |

Thư mục skill có thể chứa thêm file phụ như biểu mẫu, ví dụ dài. Trong `SKILL.md` ghi rõ bước nào mở file nào. Buổi này chưa cần dùng.

Một hiểu lầm thường gặp: viết `description` thật ngắn cho gọn, ví dụ "Skill báo cáo". Khi đó Claude không biết lúc nào nên dùng, skill nằm im trong tủ. Tấm biển càng rõ việc và rõ câu người dùng hay nói, Claude càng mở đúng skill.

### Thao tác

**Bước 1. Mổ xẻ skill `bao-cao-ca` (học viên đọc, 10 phút)**

Mở file `.claude/skills/bao-cao-ca/SKILL.md` trong bộ file thực hành, tìm và đánh dấu:
- [ ] Phần khai báo: `name`, `description`. Gạch chân các câu người dùng hay nói trong `description`.
- [ ] Mục kiểm tra đầu vào: skill hỏi lại trong trường hợp nào.
- [ ] Khuôn kết quả: báo cáo có mấy mục.
- [ ] Luật bắt buộc: luật nào chống bịa số.

Hoặc nhờ Claude giải thích:
```
Tôi gửi bạn file .claude/skills/bao-cao-ca/SKILL.md, là một skill mẫu.

Việc cần làm: giải thích cho tôi skill này gồm những phần nào, mỗi phần để làm gì, bằng lời đơn giản cho người không biết lập trình. Chỉ ra dòng description, và cho tôi biết câu nào tôi nói thì bạn sẽ dùng skill này.
```

---

## PHẦN C. Tạo skill qua 5 bước rồi đóng gói

### Lý thuyết

Skill tốt không viết ra từ trí tưởng tượng mà sinh ra từ **vòng lặp làm tay**:

```
Làm tay, nắn kết quả 5 lượt  →  nhận ra lời dặn lặp lại  →  đóng gói thành SKILL.md  →  lần sau gọi một câu
```

Giống kèm công nhân mới: lần đầu chỉ "thay khuôn đi", người mới làm thiếu bước. Bạn nhắc thêm thứ tự, thông số, an toàn. Lần thứ năm làm đúng, bạn mới viết tờ WI dán ở máy.

Năm bước nắn kết quả, mỗi bước thành một phần của skill:

| Bước | Bạn dặn thêm | Thành phần nào trong skill |
|---|---|---|
| 1 | Giao việc thô | Khi nào dùng |
| 2 | Khuôn kết quả | Khuôn kết quả |
| 3 | Thiếu thì hỏi lại, không tự điền | Kiểm tra đầu vào |
| 4 | Soát mâu thuẫn, bảo mật | Luật bắt buộc |
| 5 | Cách viết, dòng ký cuối, nơi lưu | Cách viết, Lưu file |

Một hiểu lầm thường gặp: bỏ qua làm tay, nhờ Claude "viết luôn một skill soạn WI". Claude sẽ viết được, nhưng là skill chung chung theo hiểu biết trên mạng, không có luật của nhà máy bạn. Làm tay trước thì mỗi dòng trong skill đều là lời dặn bạn đã kiểm nghiệm.

### Thao tác

**Bước 2. Làm theo Tài liệu thực hành 1 (`02_tao-skill-5-buoc.md`)**

- Giảng viên làm mẫu Bước 1 và Bước 2 trên màn hình (10 phút).
- Học viên làm tiếp từ Bước 1 tới bước đóng gói (25 phút), cùng một phiên.

Kết quả: file WI thay khuôn máy 07 và skill `.claude/skills/soan-wi-thay-khuon/SKILL.md`.

Ghi chú cho giảng viên: sau khi đóng gói, mở song song skill vừa tạo và skill mẫu `soan-sop-wi`. Cho học viên thấy skill mẫu có thêm phần phân biệt SOP và WI, ưu tiên câu hỏi khi thiếu nhiều mục. Đó là kết quả của nhiều vòng sửa sau khi dùng thực tế.

---

## PHẦN D. Kích hoạt và kiểm thử skill

### Lý thuyết

Một tờ WI mới soạn chưa được dán ở máy ngay. Phải cho người khác làm thử theo tờ đó, xem có hiểu nhầm, có thiếu bước không. Skill cũng vậy: kiểm thử ở **phiên mới**, với **dữ liệu mới**, kể cả dữ liệu thiếu và mâu thuẫn.

Hai cách kích hoạt:
- **Gọi đích danh:** gõ `/` ở đầu ô chat, chọn tên skill, ví dụ `/soan-wi-thay-khuon`.
- **Gọi tự nhiên:** nói việc cần làm như bình thường, Claude đọc `description` và tự dùng skill khớp.

### Thao tác

**Bước 3. Làm theo Tài liệu thực hành 2 (`03_kich-hoat-va-kiem-thu-skill.md`)**

Năm bài kiểm thử với ghi chú thay khuôn máy 12:
1. Skill có trong danh sách.
2. Gọi đích danh: Claude hỏi lại trước khi viết.
3. Kết quả đúng khuôn, không bịa, liệt kê đủ chỗ mâu thuẫn.
4. Gọi tự nhiên ở phiên mới: Claude tự dùng skill.
5. Việc không liên quan: skill không bị bật nhầm.

Điền bảng kiểm thử. Bài nào chưa đạt thì sửa skill theo hướng dẫn cuối tài liệu, rồi chạy lại.

---

## PHẦN E. Bài tập: tự tạo skill cho công việc của mình

### Lý thuyết

Áp đúng quy trình Phần C và Phần D cho **một việc lặp lại của chính mình**. Gợi ý theo vị trí:

| Vị trí | Gợi ý skill | Dữ liệu thô đưa vào |
|---|---|---|
| Trưởng ca, tổ trưởng | Biên bản giao ca | Ghi chú giao ca viết tay |
| QA/QC | Biên bản kiểm tra đầu chuyền | Ghi chú kiểm tra, ảnh sản phẩm |
| Kho vật tư | Phiếu đề xuất mua hàng | Danh sách tồn kho dưới mức tối thiểu |
| Bảo trì | Phiếu sửa chữa sự cố | Lời kể của thợ sửa máy |
| Kế hoạch sản xuất | Thông báo điều chỉnh kế hoạch | Ghi chú đơn gấp, máy dừng |
| Đào tạo, nhân sự | Bài kiểm tra tay nghề sau đào tạo | Một SOP hoặc WI có sẵn |
| Kinh doanh, văn phòng | Thư trả lời khiếu nại khách | Nội dung khiếu nại đã che tên khách |

Lưu ý bảo mật: dữ liệu thô chỉ dùng mức xanh, hoặc mức vàng đã che tên người, tên khách hàng, con số nhạy cảm. Không đưa giá, lương, hồ sơ cá nhân.

### Thao tác

**Bước 4. Tạo skill của mình (20 phút)**

Mở **phiên mới** trong thư mục `AI-San-Xuat`. Làm lại 5 bước của `02_tao-skill-5-buoc.md`, thay ghi chú thay khuôn bằng dữ liệu của mình. Bước 1 gõ theo khung:
```
Tôi gửi bạn file <TÊN FILE>, là <MÔ TẢ FILE, ví dụ: ghi chú giao ca tôi viết cuối ca>.

Việc cần làm: <VIỆC CẦN LÀM, ví dụ: viết thành biên bản giao ca để gửi trưởng ca sau>.
```

Bước 2 tới Bước 5: dặn khuôn kết quả, luật không tự điền, soát mâu thuẫn và bảo mật, cách viết và nơi lưu **theo đúng công việc của mình**. Kết quả đạt thì đóng gói với prompt đóng gói trong tài liệu, đổi tên skill cho đúng việc.

**Bước 5. Kiểm thử skill của mình (10 phút)**

Chuẩn bị một mẫu dữ liệu thô thứ hai, cố ý bỏ trống một thông tin. Chạy Bài 2 tới Bài 5 của `03_kich-hoat-va-kiem-thu-skill.md`.

Đạt khi: skill hỏi lại chỗ bỏ trống, kết quả đúng khuôn, gọi tự nhiên vẫn tự dùng skill.

Ghi chú cho giảng viên: mời 2 học viên chia sẻ màn hình, đọc `description` và chạy Bài 4. Chữa trực tiếp `description` nếu skill không tự kích hoạt.

---

## PHẦN F. Cài thêm skill có sẵn: bộ skill sản xuất và `slidemotion`

### Lý thuyết

Ngoài skill tự tạo, có thể cài skill người khác đã viết, giống mua về một bộ WI mẫu của ngành. Hai bộ dùng trong buổi:

| Skill | Làm gì | Cài vào đâu |
|---|---|---|
| Bộ skill khối sản xuất (4 skill) | `bao-cao-ca`, `soan-sop-wi`, `dao-tao-cong-nhan-moi`, `soan-8d-pareto` | Thư mục `AI-San-Xuat\.claude\skills\` |
| `slidemotion` | Soạn slide trình chiếu có hiệu ứng từ nội dung có sẵn | `C:\Users\<tên-tài-khoản>\.claude\skills\` để dùng ở mọi thư mục |

Quy tắc an toàn khi cài skill lạ:
1. Chỉ cài từ nguồn biết rõ người viết.
2. **Đọc `SKILL.md` trước khi cài.** Skill có thể kèm script chạy lệnh trên máy. Skill nào yêu cầu gửi dữ liệu ra ngoài, xóa file, hay chạy lệnh không giải thích được thì không cài.
3. Cài xong vẫn duyệt quyền như thường: ô hỏi quyền vẫn là lớp bảo vệ thứ hai.

### Thao tác

**Bước 6. Cài bộ skill khối sản xuất**

Gõ vào Claude:
```
Tôi muốn cài bộ skill khối sản xuất từ địa chỉ https://github.com/cesglobal-vn/ai-cho-san-xuat vào thư mục đang mở.

Việc cần làm:
1. Tải repo này về một thư mục tạm.
2. Đọc từng file SKILL.md trong thư mục .claude/skills của repo. Tóm tắt cho tôi mỗi skill làm gì, có chạy lệnh hay script nào trên máy không.
3. Chờ tôi đồng ý rồi mới chép các thư mục skill vào .claude/skills của thư mục đang mở. Skill nào trùng tên với skill tôi đã có thì hỏi tôi trước.
```

Bạn sẽ thấy: Claude tóm tắt 4 skill, chờ bạn đồng ý rồi mới chép. Gõ `/` để kiểm tra 4 skill đã có trong danh sách.

**Bước 7. Cài skill `slidemotion`**

Gõ vào Claude:
```
Tôi muốn cài skill slidemotion để làm slide, từ địa chỉ https://github.com/andyluu98/slidemotion.

Việc cần làm:
1. Tải về thư mục skill dùng chung cho cả máy: C:\Users\<tên tài khoản máy của tôi>\.claude\skills\slidemotion
2. Đọc SKILL.md và README.md, tóm tắt skill làm gì và có chạy lệnh nào trên máy không.
3. Báo tôi khi cài xong.
```

Bạn sẽ thấy: ô hỏi quyền vì thư mục cài nằm ngoài thư mục đang mở. Đọc kỹ đường dẫn rồi cho phép.

**Bước 8. Ghép hai skill: báo cáo ca rồi làm slide giao ban**

Mở phiên mới trong thư mục `AI-San-Xuat`, gõ vào Claude:
```
Tôi gửi bạn file 03_nhat-ky-ca-2-ngay-25-11.md, là nhật ký ca 2 ngày 25/11 trưởng ca ghi tay.

Việc cần làm:
1. Dùng skill bao-cao-ca lập báo cáo ca từ nhật ký này. Chỗ nào chưa rõ thì hỏi tôi trước.
2. Sau khi tôi duyệt báo cáo, dùng skill slidemotion làm 5 slide giao ban buổi sáng từ báo cáo đó: sản lượng so với kế hoạch, dừng máy, chất lượng, an toàn, việc bàn giao ca sau.

Kết quả: file báo cáo ca và file slide HTML, lưu theo luật trong CLAUDE.md, mở lên cho tôi xem.
```

Bạn sẽ thấy: `bao-cao-ca` hỏi giờ chạy lại máy 7 (nhật ký quên ghi), ý nghĩa chữ "BT", máy 12 có kế hoạch 1.200 mà ra 1.350 sản phẩm có đúng không. Báo cáo có mục "Dòng cần trưởng ca xác nhận". Sau đó `slidemotion` dựng 5 slide giao ban mở trên trình duyệt.

Đạt khi: báo cáo không tự điền giờ chạy lại máy 7; mục An toàn ghi sự việc xe nâng; slide dùng đúng số trong báo cáo đã duyệt.

---

## Xong buổi 2, kiểm lại bạn đã có

Tự tay làm được:
- [ ] Skill `soan-wi-thay-khuon` tạo qua 5 bước, đã qua 5 bài kiểm thử
- [ ] Một skill tự tạo cho công việc của mình, đã kiểm thử với dữ liệu thứ hai
- [ ] Bộ 4 skill khối sản xuất trong `AI-San-Xuat\.claude\skills\`
- [ ] Skill `slidemotion` trong thư mục skill dùng chung của máy
- [ ] Một báo cáo ca và 5 slide giao ban từ nhật ký ca

Hiểu để dùng sau:
- [ ] `CLAUDE.md` là nội quy chung, skill là WI cho từng việc
- [ ] `description` là tấm biển: rõ việc, rõ câu hay nói thì Claude mới tự dùng
- [ ] Skill sinh ra từ làm tay, kiểm thử ở phiên mới, sửa dần khi dùng thực tế
- [ ] Đọc `SKILL.md` trước khi cài skill lạ

Buổi sau ta nối Claude với dữ liệu nhà máy: Google Sheets, Drive, Excel tồn kho, và đặt Routine tự chạy mỗi sáng. Các skill hôm nay sẽ đọc thẳng dữ liệu đó thay vì chờ bạn dán vào.
