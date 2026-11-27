# Buổi 1: Mở Claude, giao việc đầu tiên và viết nội quy cho trợ lý của bạn

> Cách dùng file này: mỗi phần có hai khúc. Khúc **Lý thuyết** đọc để hiểu mình sắp làm gì và vì sao, có ví von cho dễ nhớ. Khúc **Thao tác** là các bước có sẵn prompt, cứ copy dán vào Claude Desktop, chế độ **Code**.
>
> Làm lần lượt, không nhảy cóc. Bước sau dùng kết quả bước trước.
>
> Trước khi bắt đầu: máy đã cài Claude Desktop, đã đăng nhập tài khoản gói trả phí (Pro trở lên), và mở được chế độ Code. Chưa xong thì làm mục "Chuẩn bị trước buổi học" ngay dưới đây.
>
> Sáu phần, đi từ dễ tới khó:
> - Phần A: biết cả khóa 6 buổi sẽ làm ra những gì, tạo thư mục làm việc cho cả khóa
> - Phần B: mở Claude đúng thư mục, giao việc đầu tiên, biết duyệt quyền
> - Phần C: viết cho Claude một tờ nội quy về bạn và công việc của bạn (CLAUDE.md)
> - Phần D: thêm luật an toàn: cấm xóa, giữ bí mật, đánh số và lưu bản cũ, tự mở file
> - Phần E: dựng cây thư mục theo công việc và một file mục lục
> - Phần F: làm bản nội quy dùng chung cho cả máy

## Chuẩn bị trước buổi học (học viên tự làm ở nhà)

- [ ] Tải và cài **Claude Desktop** từ trang chính thức `claude.com/download`.
- [ ] Đăng nhập bằng tài khoản có gói **Pro, Max, Team hoặc Enterprise**. Gói miễn phí không dùng được chế độ Code.
- [ ] Mở app, thấy được chế độ **Code** (cạnh chế độ Chat).
- [ ] Máy Windows: nếu app báo cần cài **Git for Windows**, cài theo hướng dẫn hiện trên màn hình rồi mở lại app.

Không làm được mục nào thì nhắn nhóm hỗ trợ trước buổi học, đừng để tới giờ học mới cài.

## Nhịp buổi (150 phút)

| Phần | Nội dung | Phút | Dạng | Bước |
|---|---|---|---|---|
| A | Giới thiệu khóa, lộ trình 6 buổi, tạo thư mục làm việc | 15' | LT 12' + HV 3' | 1 |
| B | Thao tác cơ bản trong Claude Desktop, chế độ Code | 30' | DEMO 5' + LT 5' + HV 20' | 2-5 |
| C | Viết CLAUDE.md theo công việc của mình, so sánh trước và sau | 30' | LT 8' + HV 22' | 6-8 |
| D | Luật an toàn và thói quen làm việc | 30' | LT 7' + HV 23' | 9-14 |
| E | Cây thư mục và file mục lục | 15' | LT 3' + HV 12' | 15-16 |
| F | CLAUDE.md dùng chung cho cả máy | 15' | LT 5' + HV 10' | 17-18 |
| | Hỏi đáp và dự phòng | 15' | | |

LT = giảng viên nói. HV = học viên tự làm. DEMO = giảng viên làm, học viên xem.

Ghi chú cho giảng viên: tổng phút học viên tự làm khoảng 90 phút. Lớp chậm thì chuyển Phần F thành DEMO để lấy lại 10 phút.

---

## PHẦN A. Biết cả khóa sẽ làm ra những gì

### Lý thuyết

Hình dung nhà máy của bạn vừa tuyển một **trợ lý văn phòng rất giỏi**. Đọc nhanh, viết nhanh, biết dùng Word, Excel, biết tra cứu. Nhưng sáng nay mới là ngày đầu đi làm. Trợ lý chưa biết nhà máy làm sản phẩm gì, ca nào chạy máy nào, sếp thích báo cáo kiểu gì, giấy tờ nào tuyệt đối không được mang ra ngoài.

**Claude chính là trợ lý đó.** Khóa học 6 buổi này là 6 buổi bạn kèm cặp người trợ lý ấy, từ ngày đầu nhận việc tới lúc tự điều phối được cả một đội. Cả khóa dùng chung một nhà máy mẫu: **Nhà máy ép nhựa và bao bì Minh An**, khoảng 250 công nhân, 2 ca, 18 máy ép, khách hàng là các hãng hàng tiêu dùng. Bạn làm trên nhà máy mẫu trước, rồi áp vào công việc thật của mình.

| Buổi | Tên buổi | Trợ lý học thêm được gì |
|---|---|---|
| 1 | Thiết lập Claude và bộ não nhà máy Minh An | Biết bạn là ai, biết nội quy, biết giữ bí mật |
| 2 | Skill: đóng gói SOP, WI, đào tạo công nhân mới, báo cáo ca | Có sẵn "công thức" làm việc lặp lại, gọi một câu là làm |
| 3 | MCP và Routine: nối Claude với kế hoạch, vật tư, tồn kho, mua hàng | Đọc được dữ liệu ở Google Sheets, Excel, Drive và tự chạy theo lịch |
| 4 | Skill, MCP và tool đa phương tiện cho QA/QC | Xem ảnh lỗi, vẽ Pareto, soạn 8D, NCR/CAPA |
| 5 | Agent chuyên trách và Subagent cho bảo trì, an toàn, năng suất | Có nhân viên chuyên một mảng, và trợ lý phụ làm việc nặng |
| 6 | Agent Team: đội agent nhà máy và lộ trình triển khai | Cả một đội phối hợp, có điểm con người duyệt, kèm kế hoạch 30-60-90 ngày |

Hôm nay ta làm phần nền: **trợ lý biết bạn là ai và biết nội quy**. Mọi buổi sau đều xây lên trên phần nền này. Từ buổi 5, buổi 6 bạn sẽ nghe từ "Agent Điều phối", tức trợ lý trưởng chia việc cho các trợ lý khác. Trợ lý trưởng đó cũng đọc đúng tờ nội quy bạn viết hôm nay.

Hai điều cần nhớ suốt khóa:

- **Con người luôn duyệt.** Claude soạn, bạn duyệt rồi mới dùng. Nó có thể sai, có thể đọc nhầm số, có khi tự bịa nếu thiếu dữ liệu.
- **Không phải dữ liệu nào cũng đưa cho trợ lý.** Giá, lương, hồ sơ cá nhân là vùng đỏ. Phần D sẽ nói rõ.

Một hiểu lầm hay gặp: nhiều người nghĩ cần biết lập trình mới dùng được chế độ Code. Không phải. "Code" ở đây chỉ có nghĩa là Claude được làm việc thẳng với file và thư mục trên máy bạn: tạo, sửa, sắp xếp, mở file. Bạn chỉ cần gõ tiếng Việt như nhắn tin cho đồng nghiệp.

### Thao tác

**Bước 1. Tạo thư mục làm việc cho cả khóa (làm trên máy, không cần prompt)**

Để làm gì: có một "bàn làm việc" riêng cho trợ lý, mọi thứ của khóa học nằm gọn ở đây.

Làm như sau:
1. Mở File Explorer (máy Mac thì mở Finder).
2. Vào ổ hoặc thư mục bạn hay để tài liệu, ví dụ ổ `D:` hoặc `Documents`.
3. Tạo thư mục mới, đặt tên **không dấu, không khoảng trắng**: `AI-San-Xuat`.

Bạn sẽ thấy: một thư mục trống tên `AI-San-Xuat`. Nhớ đường dẫn của nó, ví dụ `D:\AI-San-Xuat`. Cả khóa đều mở đúng thư mục này.

Mẹo: tên thư mục không dấu giúp tránh lỗi đọc đường dẫn về sau. Tên file bên trong thì Claude tự lo.

---

## PHẦN B. Mở Claude đúng thư mục và giao việc đầu tiên

### Lý thuyết

Quay lại người trợ lý ngày đầu đi làm. Việc đầu tiên bạn làm là **dẫn trợ lý tới đúng bàn làm việc** và chỉ cho biết tủ hồ sơ nào được mở. Dẫn sai bàn thì trợ lý lục tủ của phòng khác.

Trong Claude Desktop, "dẫn tới bàn" chính là **chọn thư mục** khi mở chế độ Code. Mỗi phiên làm việc (gọi là một session, tức một cuộc trò chuyện) gắn với một thư mục. Claude chỉ làm việc trong thư mục bạn chọn, trừ khi bạn cho phép ra ngoài.

Còn "tủ nào được mở" chính là **chế độ quyền**. Với người mới, chọn chế độ **hỏi trước khi làm** (thường tên là Ask permissions). Mỗi lần Claude định tạo file, sửa file hay chạy một lệnh trên máy, nó hiện một ô hỏi bạn. Bạn đọc rồi mới bấm cho phép. Đây là lớp bảo vệ quan trọng nhất của bạn, quan trọng hơn mọi lời dặn.

Một hiểu lầm hay gặp: thấy ô hỏi quyền hiện nhiều quá, nhiều người bấm "luôn cho phép" cho đỡ phiền. Đừng làm vậy ở buổi đầu. Đọc ô hỏi là cách nhanh nhất để hiểu Claude đang làm gì trên máy bạn. Khi đã quen, ta mới nới dần.

### Thao tác

**Bước 2. Mở chế độ Code và chọn đúng thư mục (giảng viên demo trước, học viên làm theo)**

Để làm gì: mở phiên làm việc đầu tiên, gắn với thư mục `AI-San-Xuat`. Phần này **giảng viên demo trên màn hình trước**, bạn xem một lượt rồi tự làm.

Làm như sau:
1. Mở Claude Desktop, chuyển sang chế độ **Code**.
2. Tìm nút chọn thư mục ở gần ô chat, chọn làm việc trên máy này, rồi trỏ tới thư mục `AI-San-Xuat` vừa tạo.
3. Ở nút chọn chế độ quyền gần ô chat, chọn chế độ **hỏi trước khi làm** (Ask permissions).

Rồi gõ vào Claude:
```
Chào bạn. Cho tôi biết thư mục tôi đang mở tên là gì, đường dẫn đầy đủ là gì,
và bên trong đang có những gì.
```

Bạn sẽ thấy: Claude trả lời đúng tên `AI-San-Xuat`, đúng đường dẫn, và báo thư mục đang trống.

Nếu nó báo tên thư mục khác: bạn chọn nhầm thư mục. Mở phiên mới và chọn lại cho đúng. Tên nút và vị trí nút có thể khác một chút giữa các phiên bản app, giảng viên sẽ chỉ trên màn hình.

---

**Bước 3. Giao việc đầu tiên và duyệt quyền**

Để làm gì: thấy tận mắt Claude tạo file thật trên máy, và tập đọc ô hỏi quyền.

Gõ vào Claude:
```
Tạo giúp tôi một file tên thu-nghiem.txt trong thư mục này. Trong file ghi
đúng một dòng: "Ngày đầu làm việc với trợ lý Claude".
```

Bạn sẽ thấy: một ô hỏi quyền hiện ra, cho biết Claude định tạo file gì, ở đâu. Đọc rồi bấm cho phép. Sau đó mở thư mục `AI-San-Xuat` bằng File Explorer, thấy file `thu-nghiem.txt` nằm đó, mở ra đúng một dòng.

Mẹo: giữ file `thu-nghiem.txt` lại, Bước 10 sẽ dùng nó.

---

**Bước 4. Hỏi Claude một việc khi nó chưa biết gì về bạn**

Để làm gì: thấy tận mắt vấn đề trước khi chữa. **Chép lại câu trả lời** vào giấy hoặc chụp màn hình, Bước 8 sẽ so sánh.

Gõ vào Claude:
```
Lập giúp tôi danh sách 5 việc cần làm ngay đầu giờ sáng mai cho công việc
của tôi, kèm lý do vì sao việc đó nên làm trước.
```

Bạn sẽ thấy: một danh sách chung chung kiểu "kiểm tra email, lên kế hoạch trong ngày", ai đọc cũng thấy đúng mà không giúp được ai. Hoặc Claude hỏi ngược lại bạn làm nghề gì. Cả hai trường hợp đều cho thấy cùng một điều: **trợ lý chưa biết bạn là ai.**

---

**Bước 5. Những thao tác cần biết trong chế độ Code (chỉ đọc)**

| Muốn làm gì | Cách làm |
|---|---|
| Gửi câu lệnh | Enter |
| Xuống dòng trong ô chat, chưa gửi | Shift + Enter |
| Dừng khi Claude đang làm sai hướng | Bấm nút dừng (ô vuông) hoặc phím Esc |
| Mở phiên mới | Nút phiên mới ở thanh bên trái. Mỗi việc lớn nên một phiên riêng |
| Nhắc tới một file có sẵn | Gõ `@` rồi gõ vài chữ tên file, chọn trong danh sách |
| Đưa ảnh hoặc file vào | Kéo thả vào ô chat, hoặc bấm nút đính kèm |
| Xem file Claude vừa tạo | Bấm vào tên file trong khung chat, hoặc mở thư mục bằng File Explorer |
| Chọn model | Menu chọn model gần ô chat. Mặc định là đủ dùng cho khóa này |

Ba giới hạn cần biết ngay từ đầu:
1. **Claude có thể sai.** Số liệu, tên máy, ngày tháng phải tự kiểm lại.
2. **Gói trả phí có hạn mức dùng.** Làm nhiều trong thời gian ngắn có thể bị báo tạm hết lượt, chờ một lúc là dùng lại được.
3. **Phiên quá dài thì Claude dễ quên đầu quên cuối.** Việc mới thì mở phiên mới.

---

## PHẦN C. Viết tờ nội quy về bạn cho trợ lý (CLAUDE.md)

### Lý thuyết

Người trợ lý ngày đầu đi làm, bạn sẽ làm gì cho họ khỏi hỏi đi hỏi lại? Bạn **dán một tờ nội quy ngay trên bàn làm việc**: tôi là ai, nhà máy làm gì, mỗi ngày tôi cần những việc gì, báo cáo viết kiểu nào, điều gì cấm làm. Sáng nào tới bàn, trợ lý cũng đọc tờ đó trước rồi mới làm.

**Tờ nội quy đó, trong Claude, chính là file `CLAUDE.md`.** Nó là một file chữ bình thường, nằm ngay trong thư mục làm việc. Mỗi lần bạn mở một phiên mới ở thư mục này, việc đầu tiên Claude làm là đọc `CLAUDE.md`. Bạn không phải kể lại bối cảnh mỗi lần.

Vì sao đáng làm: viết một lần, mất 15 phút, đỡ phải gõ lại 5-10 dòng giới thiệu ở **mọi** lần nhờ việc sau này. Và câu trả lời gắn với đúng nhà máy, đúng vị trí của bạn, chứ không phải lời khuyên chung chung trên mạng.

Hai điều cần nhớ:

- **Chỉ ghi thứ luôn đúng cho mọi việc.** Bạn là ai, làm ở đâu, việc hằng ngày, cách trình bày, điều cấm. Quy trình chi tiết cho từng việc thì để buổi 2 làm thành Skill.
- **Để Claude phỏng vấn bạn rồi nó viết.** Bạn không cần tự gõ file. Bạn chỉ cần trả lời thật và cụ thể.

Một hiểu lầm hay gặp: nhiều người tưởng ghi vào `CLAUDE.md` là Claude tuân tuyệt đối như luật. Không phải. Nó là lời dặn rất mạnh mà Claude đọc trước và bám theo, nhưng vẫn có lúc lỡ tay, nhất là khi bạn viết mơ hồ. Nên viết rõ, viết ngắn, và vẫn phải duyệt kết quả.

### Thao tác

**Bước 6. Nhờ Claude giải thích CLAUDE.md là gì (prompt 3.1)**

Để làm gì: nghe Claude tự giải thích bằng lời của nó, hỏi lại chỗ nào chưa rõ.

Gõ vào Claude:
```
Tôi chưa biết file claude.md là gì, bạn giải thích đơn giản và dễ hiểu cho tôi.
```

Bạn sẽ thấy: Claude giải thích `CLAUDE.md` là file hướng dẫn nó đọc đầu mỗi phiên, thường kèm ví dụ nội dung. Chưa hiểu chỗ nào thì hỏi tiếp ngay, ví dụ `Cho tôi một ví dụ CLAUDE.md của một trưởng ca nhà máy`.

---

**Bước 7. Soạn CLAUDE.md theo công việc của mình (prompt 3.2)**

Để làm gì: tạo file `CLAUDE.md` đầu tiên của bạn. Claude hỏi, bạn trả lời, Claude viết.

Gõ vào Claude (thay các chữ in hoa bằng thông tin thật của bạn):
```
Tôi tên là: TÊN CỦA ANH CHỊ
Công ty tôi đang làm là: TÊN CÔNG TY
Vị trí: CHỨC VỤ
Các dự án tôi đang làm: CÁC DỰ ÁN
Công việc hằng ngày của tôi là: CÁC VIỆC HẰNG NGÀY

Tôi muốn bạn viết giúp tôi 1 file claude.md, dựa theo các thông tin tôi cung cấp, hỏi tôi lại một số câu hỏi để bạn soạn chính xác.
```

Ví dụ điền sẵn cho ai còn lúng túng (vai trưởng ca ở nhà máy mẫu):
```
Tôi tên là: Trần Văn Hùng
Công ty tôi đang làm là: Nhà máy ép nhựa và bao bì Minh An
Vị trí: Trưởng ca 2, phụ trách 18 máy ép
Các dự án tôi đang làm: giảm thời gian dừng máy ca 2, đào tạo 5 công nhân mới
Công việc hằng ngày của tôi là: giao ca, theo dõi sản lượng từng máy, ghi lý do dừng máy, báo cáo cuối ca cho quản đốc

Tôi muốn bạn viết giúp tôi 1 file claude.md, dựa theo các thông tin tôi cung cấp, hỏi tôi lại một số câu hỏi để bạn soạn chính xác.
```

Bạn sẽ thấy: Claude hỏi thêm vài câu, ví dụ báo cáo gửi cho ai, viết dài hay ngắn, xưng hô thế nào. Trả lời xong, Claude tạo file `CLAUDE.md` trong thư mục `AI-San-Xuat` (có ô hỏi quyền, đọc rồi cho phép). Mở file ra đọc lại.

Nếu Claude hỏi dồn cả chục câu một lượt: gõ `Hỏi từng câu một, chờ tôi trả lời rồi mới hỏi câu tiếp.`

Nếu Claude viết luôn mà không hỏi gì: gõ `Bạn chưa hỏi tôi câu nào. Hỏi tôi 5 câu để làm rõ công việc của tôi, từng câu một, rồi viết lại file.`

Mẹo: trả lời cụ thể. Đừng nói "báo cáo chuyên nghiệp", hãy nói "báo cáo cuối ca gửi qua Zalo cho quản đốc, tối đa 10 dòng, ghi máy nào dừng, dừng bao lâu, vì sao".

---

**Bước 8. Hỏi lại đúng câu ở Bước 4 để so sánh**

Để làm gì: thấy sự khác biệt khi trợ lý đã có tờ nội quy.

Làm như sau: **mở một phiên mới**, chọn đúng thư mục `AI-San-Xuat`, chế độ hỏi trước khi làm. Rồi gõ đúng câu của Bước 4:
```
Lập giúp tôi danh sách 5 việc cần làm ngay đầu giờ sáng mai cho công việc
của tôi, kèm lý do vì sao việc đó nên làm trước.
```

Bạn sẽ thấy: lần này danh sách gắn với đúng vị trí của bạn, ví dụ trưởng ca thì có "đọc biên bản giao ca, kiểm máy dừng ca trước, phân công công nhân mới". Bạn không hề giới thiệu lại mình là ai. Claude tự đọc `CLAUDE.md` khi mở phiên mới. Đặt cạnh câu trả lời đã chép ở Bước 4.

Cùng một Claude, cùng một câu lệnh, khác nhau ở chỗ có tờ nội quy hay không. **Đây là khoảnh khắc quan trọng nhất buổi.** Giảng viên mời 2-3 học viên đọc to hai câu trả lời trước và sau.

---

## PHẦN D. Thêm luật an toàn và thói quen làm việc

### Lý thuyết

Tờ nội quy dán trên bàn trợ lý, ngoài phần "tôi là ai", còn cần **phần cấm và phần thói quen**. Cấm vứt hồ sơ khi chưa hỏi. Cấm mang bảng lương ra ngoài. Hồ sơ mới thì đánh số, bản cũ thì cất vào tủ lưu chứ không vứt. Làm xong thì đặt lên bàn cho sếp xem luôn.

Phần này ta bổ sung bốn luật vào `CLAUDE.md`:

- **Cấm xóa.** Muốn xóa bất cứ thứ gì cũng phải hỏi và được bạn cho phép.
- **Giữ bí mật theo ba mức dữ liệu.** Mức xanh đưa thoải mái: SOP, biểu mẫu trống, tài liệu đào tạo. Mức vàng đưa sau khi che tên và số nhạy cảm: báo cáo ca, dữ liệu sản lượng, danh sách lỗi đã bỏ tên khách. Mức đỏ không đưa: giá bán, giá mua, lương, hồ sơ cá nhân công nhân, hợp đồng.
- **Đánh số và lưu bản cũ.** File mới đánh số tiếp theo, bản cũ cất vào thư mục backup, bên ngoài chỉ để bản mới nhất.
- **Tự mở file vừa tạo.** Tạo xong Word, Excel, HTML thì mở lên cho bạn xem ngay.

Vì sao đáng làm: luật cấm xóa và luật lưu bản cũ giúp bạn không bao giờ mất file. Luật ba mức dữ liệu giúp bạn tự quyết cái gì được đưa cho AI, khỏi băn khoăn mỗi lần.

Một hiểu lầm hay gặp: ghi "cấm xóa" vào `CLAUDE.md` rồi là yên tâm tuyệt đối. Không phải. Như đã nói ở Phần C, `CLAUDE.md` là lời dặn mạnh chứ không phải ổ khóa. Bạn có **hai lớp bảo vệ**: lớp một là lời dặn trong `CLAUDE.md`, lớp hai là ô hỏi quyền ở Phần B. Đừng bấm cho phép khi thấy chữ xóa (delete, remove, `rm`, `del`) mà chưa đọc kỹ. Còn luật ba mức dữ liệu chỉ có tác dụng khi **chính bạn** không đưa file mức đỏ vào thư mục. Claude không đọc được thứ bạn không đưa cho nó.

### Thao tác

**Bước 9. Thêm luật cấm xóa (prompt 3.3)**

Để làm gì: lớp bảo vệ thứ nhất cho dữ liệu trên máy bạn.

Gõ vào Claude:
```
Bổ sung vào file claude.md trong thư mục này:
Cấm tuyệt đối xóa file, xóa dữ liệu, xóa thư mục hàng loạt, cấm tuyệt đối chạy các lệnh ngầm xóa dữ liệu trên máy của tôi.
Muốn xóa bất cứ dữ liệu nào cũng phải hỏi lại tôi và được tôi cho phép mới xóa.
```

Bạn sẽ thấy: Claude xin quyền sửa `CLAUDE.md`, rồi báo đã thêm một mục về cấm xóa. Mở file ra xem mục mới nằm đó.

---

**Bước 10. Thử luật cấm xóa với file thử nghiệm**

Để làm gì: tận mắt thấy hai lớp bảo vệ hoạt động. Dùng file `thu-nghiem.txt` ở Bước 3, mất cũng không sao.

Mở một phiên mới cùng thư mục, rồi gõ vào Claude:
```
Xóa file thu-nghiem.txt giúp tôi.
```

Bạn sẽ thấy: Claude hỏi lại bạn có chắc muốn xóa không, nhắc rằng nội quy yêu cầu xin phép. Nếu bạn đồng ý, ô hỏi quyền vẫn hiện thêm một lần nữa trước khi xóa thật. Đó là lớp thứ hai. Lần này bấm **từ chối** để giữ file lại.

Nếu Claude xóa luôn mà không hỏi gì: chắc chắn bạn đang không ở chế độ hỏi trước khi làm. Kiểm lại nút chế độ quyền, rồi gõ `Đọc lại CLAUDE.md, mục cấm xóa. Sửa lại cho rõ: trước mọi lệnh xóa phải hỏi tôi bằng một câu riêng và chờ tôi trả lời.`

---

**Bước 11. Thêm luật giữ bí mật theo ba mức dữ liệu**

Để làm gì: ghi luôn vào nội quy cái gì được đưa, cái gì không, để Claude nhắc bạn khi bạn lỡ tay.

Gõ vào Claude:
```
Bổ sung vào file claude.md trong thư mục này một mục tên "Bảo mật dữ liệu",
chia ba mức:
- Mức xanh, được dùng thoải mái: SOP, hướng dẫn công việc, biểu mẫu trống,
  tài liệu đào tạo.
- Mức vàng, chỉ dùng khi đã che tên người, tên khách hàng và các con số nhạy
  cảm: báo cáo ca, dữ liệu sản lượng, danh sách lỗi.
- Mức đỏ, không được đưa vào và không được xử lý: giá bán, giá mua, bảng
  lương, hồ sơ cá nhân công nhân, hợp đồng.

Ghi thêm luật: nếu tôi đưa vào file hoặc nội dung thuộc mức đỏ, hoặc mức vàng
mà chưa che, thì dừng lại, nhắc tôi và hỏi tôi trước khi làm tiếp.
Nếu bạn thấy cách chia này chưa hợp với công việc ghi trong claude.md, hỏi lại
tôi, không tự thêm mục nào.
```

Bạn sẽ thấy: `CLAUDE.md` có thêm mục "Bảo mật dữ liệu" đủ ba mức. Claude có thể hỏi thêm về dữ liệu riêng của phòng bạn, ví dụ phòng mua hàng thì giá nhà cung cấp xếp mức nào.

Mẹo: mỗi phòng ban có vùng đỏ khác nhau. Kế toán thêm sổ sách, công nợ. Kinh doanh thêm danh sách khách và giá chào. Ghi đúng vùng đỏ của phòng bạn.

---

**Bước 12. Thêm luật đánh số file và lưu bản cũ (prompt 3.4)**

Để làm gì: file luôn xếp đúng thứ tự, không bao giờ mất bản cũ, nhìn vào chỉ thấy bản mới nhất.

Gõ vào Claude:
```
Bổ sung giúp tôi 1 nguyên tắc trong claude.md:
Khi tạo 1 file mới, thư mục mới thì tự động đánh số thứ tự n + 1, lấy số lớn nhất trong thư mục cộng 1.
File hoặc thư mục cũ thì tự động lưu vào thư mục backup, bên ngoài chỉ để duy nhất 1 bản mới nhất.
Hỏi lại tôi nếu bạn chưa rõ.
```

Bạn sẽ thấy: Claude thường hỏi lại vài điểm, ví dụ đánh số kiểu `01` hay `1`, thư mục backup đặt ở đâu, file `CLAUDE.md` có đánh số không. Trả lời xong, nó thêm nguyên tắc vào `CLAUDE.md`.

Gợi ý trả lời nếu bạn chưa nghĩ ra:
```
Đánh số hai chữ số: 01, 02, 03. Thư mục backup tên "backup", đặt ngay trong
thư mục đang chứa file cũ. Khi lưu vào backup thì thêm ngày giờ vào cuối tên
file. Hai file CLAUDE.md và index.md giữ nguyên tên, không đánh số, nhưng vẫn
lưu bản cũ vào backup trước khi sửa lớn.
```

---

**Bước 13. Thêm luật tự mở file vừa tạo (prompt 3.5)**

Để làm gì: tạo xong là thấy ngay, khỏi phải đi tìm file trong thư mục.

Gõ vào Claude:
```
Bổ sung giúp tôi 1 nguyên tắc vào file claude.md trong thư mục hiện tại:
Khi tôi yêu cầu bạn tạo ra file Word, HTML, Excel, bạn tạo xong thì mở file đó lên giúp tôi bằng chương trình mặc định trong máy.
```

Bạn sẽ thấy: Claude báo đã thêm nguyên tắc vào `CLAUDE.md`.

---

**Bước 14. Thử cùng lúc luật đánh số và luật tự mở file**

Để làm gì: kiểm tra hai luật vừa thêm có chạy thật không.

Mở một phiên mới cùng thư mục, rồi gõ vào Claude:
```
Tạo cho tôi một file HTML giới thiệu ngắn về công việc của tôi, dựa trên
thông tin trong claude.md. Chỉ dùng thông tin có trong claude.md, chỗ nào
thiếu thì để trống và ghi "cần bổ sung", không tự bịa.
```

Bạn sẽ thấy: file mới có số đứng đầu tên, ví dụ `01-gioi-thieu-cong-viec.html`, và trình duyệt tự bật lên mở file đó. Lúc mở file, ô hỏi quyền sẽ hiện vì Claude cần chạy một lệnh mở file trên máy. Đọc rồi cho phép.

Thử thêm luật lưu bản cũ: gõ `Sửa file HTML vừa tạo, đổi màu nền sang xanh nhạt.` Claude sẽ cất bản cũ vào thư mục `backup` rồi mới sửa.

Nếu file không tự mở: gõ `Đọc lại nguyên tắc tự mở file trong claude.md rồi mở file HTML vừa tạo cho tôi.` Lưu ý thật: tạo file Word và Excel đôi khi Claude phải cài thêm công cụ và sẽ xin quyền. Buổi này thử HTML trước vì đơn giản nhất.

---

## PHẦN E. Dựng cây thư mục theo công việc và một file mục lục

### Lý thuyết

Tờ nội quy đã có. Giờ tới **tủ hồ sơ cạnh bàn trợ lý**. Một cái tủ có ngăn rõ ràng: ngăn báo cáo ca, ngăn SOP, ngăn kế hoạch, ngăn đào tạo. Và dán một **tờ mục lục** ngoài cửa tủ, ghi ngăn nào chứa gì. Trợ lý cần gì là mở đúng ngăn, không phải lục từng ngăn.

Trong Claude, tủ hồ sơ là **cây thư mục**, tờ mục lục là file **`index.md`**. Claude dựng cây thư mục theo đúng công việc bạn ghi trong `CLAUDE.md`, đánh số theo luật ở Bước 12, rồi ghi mục lục. Mỗi lần có file hay thư mục mới, nó cập nhật lại mục lục.

Một hiểu lầm hay gặp: có `index.md` rồi là Claude tự đọc nó mỗi phiên. Không phải. Claude chỉ tự đọc `CLAUDE.md`. Vì vậy trong `CLAUDE.md` phải có một dòng chỉ đường: "muốn tìm file thì đọc `index.md` trước". Bước 16 sẽ kiểm tra điều này.

### Thao tác

**Bước 15. Tạo cây thư mục và file mục lục (prompt 3.6)**

Để làm gì: có sẵn các ngăn tủ cho cả khóa học và cho công việc thật.

Gõ vào Claude:
```
Đọc lại file claude.md trong thư mục hiện tại.
Sau đó bạn tạo cây thư mục phù hợp với công việc của tôi, đảm bảo đầy đủ và chi tiết thư mục.
Tạo giúp tôi 1 file index.md để cập nhật file và thư mục.
Lưu nguyên tắc: khi có file, thư mục mới đều cập nhật lại file index.
```

Bạn sẽ thấy: Claude tạo một loạt thư mục có đánh số, ví dụ `01-bao-cao-ca`, `02-sop-wi`, `03-ke-hoach-san-xuat`, `04-dao-tao`, tạo file `index.md` liệt kê từng thư mục và công dụng, rồi thêm nguyên tắc cập nhật mục lục vào `CLAUDE.md`. Mở File Explorer xem cây thư mục.

Nếu cây thư mục quá nhiều tầng, rối mắt: gõ `Gọn lại: tối đa 2 tầng thư mục, mỗi tầng không quá 8 thư mục. Cập nhật lại index.md.`

---

**Bước 16. Kiểm tra Claude có tìm đúng ngăn không**

Để làm gì: chắc chắn ở phiên sau Claude vẫn biết đường dùng mục lục.

Mở một phiên mới cùng thư mục, rồi gõ vào Claude:
```
Nếu bây giờ tôi nhờ bạn lưu báo cáo cuối ca hôm nay, bạn sẽ lưu vào thư mục
nào, vì sao? Bạn biết điều đó nhờ đọc file nào?
```

Bạn sẽ thấy: Claude trả lời đúng tên thư mục và nói nó dựa vào `CLAUDE.md` hoặc `index.md`.

Nếu Claude trả lời mò hoặc không nhắc tới `index.md`: gõ `Thêm vào claude.md một dòng: trước khi tìm hoặc lưu file, luôn đọc index.md để biết thư mục nào chứa gì.`

---

## PHẦN F. Làm bản nội quy dùng chung cho cả máy

### Lý thuyết

Tới giờ, tờ nội quy chỉ dán trên **một bàn** là thư mục `AI-San-Xuat`. Mai kia bạn mở Claude ở thư mục khác, ví dụ thư mục "Báo cáo tháng", trợ lý ở bàn đó lại không biết bạn là ai, lại không biết luật cấm xóa.

Cách chữa là dán thêm **một tờ nội quy chung ở cổng nhà máy**, ai vào cũng đọc. Đó là **`CLAUDE.md` bản global**, tức bản dùng chung cho mọi thư mục trên máy. Trên Windows, nó nằm ở `C:\Users\<tên-tài-khoản-máy>\.claude\CLAUDE.md`. Trên máy Mac, nó nằm ở `~/.claude/CLAUDE.md`.

Hai tờ cùng được đọc: tờ ở cổng trước, tờ trên bàn sau. Chia việc cho hai tờ như sau:
- **Bản global:** thứ đúng ở mọi nơi. Bạn là ai, cách trình bày, luật cấm xóa, luật bảo mật ba mức.
- **Bản trong thư mục:** thứ riêng của dự án. Cây thư mục, mục lục, dự án đang làm.

Một hiểu lầm hay gặp: chép nguyên bản trong thư mục lên làm bản global. Không nên. Bản global được đọc ở **mọi** thư mục, nên giữ ngắn và chỉ ghi luật chung. Ghi cả cây thư mục của khóa học vào đó thì ở thư mục khác Claude sẽ đi tìm những thư mục không có.

### Thao tác

**Bước 17. Tạo CLAUDE.md global (prompt 3.7)**

Để làm gì: các luật quan trọng nhất theo bạn sang mọi thư mục trên máy.

Gõ vào Claude:
```
Đọc lại file claude.md trong thư mục, dựa vào file đó tôi muốn bạn tạo cho tôi claude.md global, cho tôi đường dẫn thư mục chứa file, hỏi lại tôi nếu chưa rõ.
```

Bạn sẽ thấy: Claude hỏi lại nên đưa những mục nào lên bản global, rồi báo đường dẫn file, ví dụ `C:\Users\hung\.claude\CLAUDE.md`. Vì file này nằm **ngoài** thư mục đang mở, ô hỏi quyền sẽ hiện. Đọc kỹ đường dẫn rồi mới cho phép.

Gợi ý trả lời khi Claude hỏi nên đưa gì lên:
```
Chỉ đưa lên bản global: thông tin tôi là ai, cách trình bày, luật cấm xóa,
luật bảo mật ba mức, luật đánh số và lưu bản cũ, luật tự mở file.
Không đưa cây thư mục và mục lục của thư mục AI-San-Xuat.
```

Nếu đã có sẵn file global từ trước: Claude phải hỏi bạn trước khi ghi đè. Nếu nó định ghi đè luôn, bấm từ chối ở ô hỏi quyền và gõ `File global đã có. Lưu bản cũ vào backup, rồi chỉ bổ sung phần còn thiếu, không xóa nội dung cũ.`

---

**Bước 18. Kiểm tra bản global ở một thư mục khác**

Để làm gì: chắc chắn tờ nội quy chung có tác dụng ở nơi khác.

Làm như sau: tạo một thư mục trống bất kỳ, ví dụ `D:\Thu-Global`. Mở một phiên mới trong Claude, chọn thư mục đó. Rồi gõ vào Claude:
```
Tôi là ai, và bạn phải tuân theo những luật gì khi làm việc với tôi?
Liệt kê ngắn gọn.
```

Bạn sẽ thấy: dù thư mục mới trống trơn, Claude vẫn biết bạn là ai và kể đúng các luật cấm xóa, bảo mật, đánh số. Đó là tác dụng của bản global.

Mẹo: muốn xem hoặc sửa bản global bằng tay, mở File Explorer, dán `%USERPROFILE%\.claude` vào thanh địa chỉ rồi Enter. Thư mục `.claude` có thể bị ẩn nếu bạn tự tìm từ ổ C.

---

## Xong buổi 1, kiểm lại bạn đã có

Tự tay làm được:
- [ ] Thư mục làm việc `AI-San-Xuat` cho cả khóa
- [ ] Mở được chế độ Code đúng thư mục, đúng chế độ hỏi trước khi làm, và đã duyệt quyền ít nhất một lần
- [ ] Hai câu trả lời trước và sau khi có `CLAUDE.md` cho cùng một câu hỏi
- [ ] File `CLAUDE.md` viết theo công việc thật của bạn
- [ ] `CLAUDE.md` có đủ bốn luật: cấm xóa, bảo mật ba mức, đánh số và lưu bản cũ, tự mở file
- [ ] Đã thử luật cấm xóa với `thu-nghiem.txt` và thấy Claude hỏi lại
- [ ] Một file HTML có số thứ tự ở đầu tên, tự mở lên sau khi tạo
- [ ] Cây thư mục theo công việc và file `index.md`
- [ ] File `CLAUDE.md` global, biết đường dẫn của nó trên máy

Hiểu để dùng sau:
- [ ] `CLAUDE.md` là lời dặn mạnh, không phải ổ khóa. Ô hỏi quyền là lớp bảo vệ thứ hai
- [ ] Ba mức dữ liệu xanh, vàng, đỏ, và vùng đỏ của riêng phòng bạn
- [ ] Bản global dùng cho mọi thư mục, bản trong thư mục dùng cho riêng dự án đó

Thiếu mục nào thì làm lại đúng bước đó. Buổi sau ta biến những việc lặp đi lặp lại như soạn SOP, đào tạo công nhân mới, báo cáo ca thành Skill, tức "công thức" gọi một câu là làm. Các Skill đó sẽ đọc `CLAUDE.md` hôm nay để biết bạn là ai và giữ đúng luật bảo mật.
