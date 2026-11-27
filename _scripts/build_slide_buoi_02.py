# -*- coding: utf-8 -*-
"""Dựng slide Buổi 2 (Skill) theo đúng khung, CSS, script của slide Buổi 1.

Câu lệnh trong slide lấy thẳng từ các file .md của buổi 2 để slide và tài liệu không lệch nhau.
Chạy: python _scripts/build_slide_buoi_02.py  ->  buoi-02-skill/slide-buoi-02.html
"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
B1 = (ROOT / "slide-buoi-01-motion.html").read_text(encoding="utf-8")
D2 = ROOT / "buoi-02-skill"
MD = {k: (D2 / f).read_text(encoding="utf-8") for k, f in {
    "gv": "01_lam-theo-tung-buoc.md", "tao": "02_tao-skill-5-buoc.md", "kt": "03_kich-hoat-va-kiem-thu-skill.md"}.items()}


def P(doc, marker, n=0):
    """Khối code thứ n nằm sau dòng chứa marker trong file md."""
    t = MD[doc]
    i = t.index(marker)
    blocks = re.findall(r"```[a-z]*\n(.*?)```", t[i:], re.S)
    return blocks[n].rstrip("\n")


def prompt(label, text, sm=False, a="", style=""):
    return (f'<div class="prompt{" sm" if sm else ""}" data-a{("=" + chr(34) + a + chr(34)) if a else ""} style="{style}">'
            f'<header><span>{label}</span><button class="copy">Sao chép</button></header>'
            f"<pre>{html.escape(text)}</pre></div>")


PARTS = {"intro": "Giới thiệu", "A": "Phần A", "B": "Phần B", "C": "Phần C", "D": "Phần D", "E": "Phần E", "F": "Phần F", "end": "Tổng kết"}
PC = {"A": "var(--teal)", "B": "#2A5BC9", "C": "var(--red)", "D": "var(--gold)", "E": "var(--teal)", "F": "#2A5BC9"}
FOOT = "Ứng dụng AI cho khối Sản xuất · Buổi 2"


def slide(part, body, dark=False, foot=None):
    pc = f' style="--pc:{PC[part]}"' if part in PC else ""
    return (f'<section class="slide {"dark" if dark else "light"}" data-part="{part}"{pc}>\n{body}\n'
            f'<div class="foot"><span><span class="logo logo-mark" aria-hidden="true"></span>{foot or FOOT}</span>'
            f'<span class="mono">{PARTS[part]}</span></div>\n</section>\n')


def head(part, eyebrow, title, label=""):
    tag = f'<span class="tag">{part}</span>' if part in PC else ""
    lab = f'<span class="steps-label" data-a>{label}</span>' if label else ""
    return f'<div class="head"><div><div class="eyebrow" data-a>{tag}{eyebrow}</div><h2 data-a>{title}</h2></div>{lab}</div>'


def situation(code, minutes, level, inputs, result, passes, note=""):
    li = "".join(f"<li>{x}</li>" for x in passes)
    return f'''<div class="grid" style="grid-template-columns:1fr 1fr;gap:30px">
  <div class="card sit" data-a="left"><div class="pill">{code} · {minutes} · {level}</div>
    <h4>Đưa vào</h4><p>{inputs}</p><h4>Kết quả</h4><p>{result}</p></div>
  <div class="card sit ok" data-a="right"><h4>Đạt khi</h4><ul>{li}</ul>{f'<div class="note" style="margin-top:20px"><b>Lưu ý</b><p>{note}</p></div>' if note else ""}</div>
</div>'''


def table(headers, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in headers)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="tbl {cls}" data-a><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def check(items):
    svg = '<svg viewBox="0 0 24 24"><path d="M4 12l5 5L20 6"/></svg>'
    return '<ul class="check">' + "".join(f"<li><i>{svg}</i><span>{x}</span></li>" for x in items) + "</ul>"


S = []

# ---------- Giới thiệu ----------
S.append('''<section class="slide dark" data-part="intro">
  <div class="title-wrap">
    <div>
      <span class="logo logo-light" role="img" aria-label="CES Global" style="width:340px;margin:0 0 46px" data-a></span>
      <div class="eyebrow" data-a>Ứng dụng AI cho khối Sản xuất · Buổi 2 / 6</div>
      <h1 style="margin-top:20px" data-a>Biến việc lặp lại thành <em>Skill</em>, gọi một câu là làm</h1>
      <div class="meta" data-a><span><b>150</b> phút</span><span><b>6</b> phần</span><span><b>3</b> bài thực hành</span><span>Online</span></div>
    </div>
    <div class="big-mark" role="img" aria-label="CES Global"><i class="mark-q"></i><i class="mark-q"></i><i class="mark-q"></i><i class="mark-q"></i></div>
  </div>
  <div class="tape"></div>
</section>
''')

S.append(slide("intro", head("intro", "Nhắc lại Buổi 1", "Trợ lý đã có <em>nội quy</em>. Hôm nay trợ lý có <em>tờ hướng dẫn cho từng việc</em>") + f'''
<div class="vs">
  <div class="col before" data-a="left"><h3>CLAUDE.md <span>Buổi 1</span></h3><ol>
    <li>Tờ nội quy dán trên bàn</li><li>Điều luôn đúng cho mọi việc: bạn là ai, luật bảo mật, cách lưu file</li>
    <li>Claude đọc đầu mỗi phiên</li><li>Mỗi thư mục một file</li></ol></div>
  <div class="col after" data-a="right"><h3>Skill <span>Hôm nay</span></h3><ol>
    <li>Tờ WI dán ở từng máy</li><li>Quy trình chi tiết của <b>một</b> việc: các bước, khuôn kết quả, luật riêng</li>
    <li>Claude chỉ mở khi việc giao khớp với skill</li><li>Mỗi việc lặp lại một skill</li></ol></div>
</div>'''))

S.append('''<section class="slide dark" data-part="intro">
  <div class="head"><div><div class="eyebrow" data-a>Lộ trình khóa học</div><h2 data-a>6 buổi, mỗi buổi trợ lý <em>lên một bậc</em></h2></div></div>
  <div class="stair" style="margin-top:70px">
    <div class="stepb" style="--h:230px" data-a="grow"><span class="n">BUỔI 1</span><h4>Claude và CLAUDE.md</h4><p>Biết bạn là ai, biết nội quy, giữ bí mật</p></div>
    <div class="stepb" style="--h:290px" data-a="grow"><span class="today">HÔM NAY</span><span class="n">BUỔI 2</span><h4>Skill</h4><p>SOP, WI, đào tạo công nhân mới, báo cáo ca</p></div>
    <div class="stepb" style="--h:350px" data-a="grow"><span class="n">BUỔI 3</span><h4>MCP và Routine</h4><p>Đọc kế hoạch, tồn kho. Tự chạy lúc 7 giờ sáng</p></div>
    <div class="stepb" style="--h:410px" data-a="grow"><span class="n">BUỔI 4</span><h4>Skill + MCP cho QA/QC</h4><p>Ảnh lỗi, Pareto, 8D, NCR/CAPA</p></div>
    <div class="stepb" style="--h:470px" data-a="grow"><span class="n">BUỔI 5</span><h4>Agent và Subagent</h4><p>Bảo trì, báo cáo ca. Tự dựng app quản lý</p></div>
    <div class="stepb" style="--h:530px" data-a="grow"><span class="n">BUỔI 6</span><h4>Agent Team</h4><p>Cả đội do Agent Điều phối dẫn dắt, có người duyệt</p></div>
  </div>
  <div class="foot"><span><span class="logo logo-mark" aria-hidden="true"></span>Ứng dụng AI cho khối Sản xuất · Buổi 2</span><span class="mono">Giới thiệu</span></div>
</section>
''')

TL = [("A", 10, "var(--teal)", "Skill là gì"), ("B", 20, "#2A5BC9", "Cấu trúc skill"), ("C", 35, "var(--red)", "Tạo skill 5 bước"),
      ("D", 20, "var(--gold)", "Kích hoạt, kiểm thử"), ("E", 35, "var(--teal)", "Bài tập tự tạo"), ("F", 20, "#2A5BC9", "Cài skill có sẵn"), ("", 10, "#56637F", "Hỏi đáp")]
bars = "".join(f'<div style="--m:{m};background:{c}" data-a="growx"><b>{p or "QA"}</b><span>{m}\'</span></div>' for p, m, c, _ in TL)
labs = "".join(f'<div style="--m:{m}">{t}</div>' for p, m, c, t in TL)
S.append(slide("intro", head("intro", "Nhịp buổi", "150 phút, sáu phần, <em>đi từ hiểu tới tự làm</em>") +
               f'<div class="timeline">{bars}</div><div class="tl-labels">{labs}</div>'
               '<div class="grid" style="grid-template-columns:repeat(3,1fr);gap:22px;margin-top:40px">'
               '<div class="card" data-a><h3>Thực hành 1</h3><p class="muted">Tạo skill qua 5 bước, đóng gói</p></div>'
               '<div class="card" data-a><h3>Thực hành 2</h3><p class="muted">Kích hoạt và kiểm thử skill</p></div>'
               '<div class="card" data-a><h3>Bài tập</h3><p class="muted">Skill cho công việc của mình</p></div></div>'))

# ---------- Phần A ----------
S.append(slide("A", head("A", "Skill là gì", "Skill là <em>tờ WI viết cho trợ lý</em>") + '''
<div class="grid" style="grid-template-columns:1.1fr 1fr;gap:50px;align-items:center">
  <div data-a="left">
    <p>Không có skill: lần nào giao việc cũng dặn lại từng bước, từng khuôn, từng luật. Hôm nay dặn đủ, mai quên một ý, kết quả lại khác.</p>
    <p style="margin-top:22px">Có skill: viết một lần. Lần sau nói một câu, trợ lý tự mở đúng tờ và làm đúng từng bước.</p>
    <div class="note frag" style="margin-top:30px"><b>Hiểu lầm thường gặp</b><p>Skill là file mẫu tải trên mạng về dùng ngay. Skill tốt nhất sinh ra từ chính công việc của bạn.</p></div>
  </div>
  <div class="flow" data-a="right" style="flex-direction:column;gap:0">
    <div class="fnode" style="width:100%;background:#fff;border-color:var(--line)"><div class="ic" style="color:var(--teal)">Bạn nói</div><h4>"Soạn WI thay khuôn máy 12"</h4></div>
    <div class="fline" style="width:4px;height:44px;background:repeating-linear-gradient(180deg,var(--teal) 0 10px,transparent 10px 18px)"></div>
    <div class="fnode" style="width:100%;background:#fff;border-color:var(--line)"><div class="ic" style="color:var(--teal)">Claude mở</div><h4>skill soan-wi-thay-khuon</h4></div>
    <div class="fline" style="width:4px;height:44px;background:repeating-linear-gradient(180deg,var(--teal) 0 10px,transparent 10px 18px)"></div>
    <div class="fnode" style="width:100%;background:#fff;border-color:var(--teal)"><div class="ic" style="color:var(--teal)">Kết quả</div><h4>Đúng khuôn, hỏi lại chỗ thiếu</h4></div>
  </div>
</div>'''))

S.append(slide("A", head("A", "Chọn việc để làm skill", "Việc nào nên làm thành skill: <em>đủ cả ba điều kiện</em>") + '''
<div class="rules" style="grid-template-columns:repeat(3,1fr)">
  <div class="rule" style="background:var(--teal)" data-a><span class="no">01</span><h3>Lặp lại</h3><p>Làm ít nhất mỗi tuần một lần.</p><span class="src">báo cáo ca mỗi ngày</span></div>
  <div class="rule" style="background:#2A5BC9" data-a><span class="no">02</span><h3>Có khuôn</h3><p>Kết quả lần nào cũng cùng một dạng.</p><span class="src">WI, biên bản, phiếu đề xuất</span></div>
  <div class="rule" style="background:var(--red)" data-a><span class="no">03</span><h3>Đã phải dặn đi dặn lại</h3><p>Lần nào giao cũng phải nhắc khuôn, nhắc "không được tự điền số".</p><span class="src">lời dặn thành skill</span></div>
</div>'''))

# ---------- Phần B ----------
S.append(slide("B", head("B", "Cấu trúc một skill", "Một thư mục, <em>một file SKILL.md</em>") + '''
<div class="grid" style="grid-template-columns:1.1fr 1fr;gap:44px">
  <div class="tree" data-a="left">
<div class="d">AI-San-Xuat/</div><div>├── <span class="f">CLAUDE.md</span>          <span class="c">nội quy (Buổi 1)</span></div><div>├── index.md</div><div>└── <span class="d">.claude/skills/</span>    <span class="c">tủ WI cho trợ lý</span></div><div>    ├── <span class="d">bao-cao-ca/</span></div><div>    │   └── <span class="f">SKILL.md</span></div><div>    ├── <span class="d">soan-sop-wi/</span></div><div>    │   └── <span class="f">SKILL.md</span></div><div>    └── <span class="d">soan-wi-thay-khuon/</span> <span class="c">tự tạo</span></div><div>        └── <span class="f">SKILL.md</span></div>
  </div>
  <div data-a="right">
    <h3 style="margin-bottom:18px">Ba quy tắc bắt buộc</h3>
    <ul class="limits">
      <li><b>1</b><p><strong>Nơi để</strong>.claude/skills/ trong thư mục dự án, hoặc C:\\Users\\&lt;tên&gt;\\.claude\\skills\\ cho cả máy</p></li>
      <li><b>2</b><p><strong>Tên file</strong>Đúng SKILL.md, viết hoa cả bốn chữ</p></li>
      <li><b>3</b><p><strong>Tên thư mục</strong>Chữ thường, không dấu, nối gạch ngang, trùng với name</p></li>
    </ul>
  </div>
</div>'''))

S.append(slide("B", head("B", "Bên trong SKILL.md", "Hai phần: <em>khai báo</em> và <em>thân</em>") + '''
<div class="grid" style="grid-template-columns:1.3fr 1fr;gap:40px">
  <div class="win" data-a="left"><div class="bar"><i></i><i></i><i></i><span>.claude\\skills\\bao-cao-ca\\SKILL.md</span></div>
    <div class="mdfile" style="font-size:18px">
      <div class="c" data-a="type">---</div>
      <div class="h" data-a="type">name: bao-cao-ca</div>
      <div class="h" data-a="type" style="white-space:pre-wrap">description: Lập báo cáo ca một trang từ nhật ký ca...
  Dùng khi người dùng nói "báo cáo ca", "tổng hợp ca",
  "máy nào dừng lâu nhất", hoặc đưa nhật ký ca.</div>
      <div class="c" data-a="type">---</div>
      <div data-a="type"># Báo cáo ca</div>
      <div data-a="type">## Bước 1. Kiểm tra đầu vào</div>
      <div data-a="type">## Bước 2. Kiểm tra bảo mật</div>
      <div data-a="type">## Bước 3. Tính toán</div>
      <div data-a="type">## Bước 4. Viết báo cáo theo khuôn</div>
      <div data-a="type">## Luật bắt buộc</div>
      <div data-a="type">## Ví dụ ngắn</div>
    </div></div>
  <div data-a="right">
    <div class="card" style="margin-bottom:20px;border-color:var(--red)"><h3 style="color:var(--red)">Phần khai báo</h3><p style="font-size:22px">Kẹp giữa hai dòng ---. <b>name</b> là tên skill, cũng là lệnh /bao-cao-ca. <b>description</b> là tấm biển ngoài cửa.</p></div>
    <div class="card"><h3>Phần thân</h3><p style="font-size:22px">Quy trình chi tiết: các bước, khuôn kết quả, luật bắt buộc, ví dụ.</p></div>
  </div>
</div>'''))

S.append(slide("B", head("B", "Trái tim của skill", "description là <em>tấm biển treo ngoài cửa</em>") + '''
<p class="muted" data-a style="margin:-10px 0 22px">Claude không đọc hết mọi skill. Chỉ đọc các tấm biển, thấy khớp việc mới mở skill ra đọc toàn bộ.</p>
<div class="vs">
  <div class="col before" data-a="left"><h3>Viết thế này <span>Nằm im trong tủ</span></h3>
    <p class="mono" style="font-size:22px">description: Skill báo cáo.</p>
    <p style="margin-top:20px;font-size:22px">Claude không biết lúc nào nên dùng.</p></div>
  <div class="col after" data-a="right"><h3>Viết thế này <span>Tự kích hoạt</span></h3>
    <p class="mono" style="font-size:19px;line-height:1.55">description: Lập báo cáo ca một trang từ nhật ký ca hoặc nhật ký máy ghi tay... Dùng khi người dùng nói "báo cáo ca", "tổng hợp ca", "làm báo cáo cuối ca", "máy nào dừng lâu nhất"...</p>
    <p style="margin-top:16px;font-size:21px">Rõ <b>làm gì</b>, rõ <b>dùng khi nào</b>, có <b>câu người dùng hay nói</b>. Tối đa 1.024 ký tự.</p></div>
</div>'''))

SIX = [("Kiểm tra đầu vào", "Cần gì, thiếu thì hỏi gì"), ("Kiểm tra bảo mật", "Dữ liệu nào phải dừng lại nhắc"), ("Các bước làm", "Làm theo thứ tự nào"),
       ("Khuôn kết quả", "Trình bày ra sao"), ("Luật bắt buộc", "Điều tuyệt đối không làm"), ("Ví dụ ngắn", "Một đầu vào và kết quả mẫu")]
cols = ["var(--teal)", "#2A5BC9", "var(--red)", "var(--gold)", "var(--green)", "var(--navy)"]
S.append(slide("B", head("B", "Phần thân", "Skill sản xuất nên có <em>đủ 6 mục</em>") +
               '<div class="rules" style="grid-template-columns:repeat(3,1fr);gap:20px">' +
               "".join(f'<div class="rule" style="background:{cols[i]};min-height:210px" data-a><span class="no">0{i+1}</span><h3 style="font-size:30px">{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(SIX)) +
               "</div>"))

S.append(slide("B", head("B", "Thực hành B · 10 phút", "Bước 1. <em>Mổ xẻ</em> skill bao-cao-ca", "Đọc · Hỏi Claude") + f'''
<div class="grid" style="grid-template-columns:.85fr 1.15fr;gap:36px">
  <div data-a="left"><h3 style="margin-bottom:12px">Mở file và đánh dấu</h3>
  <p class="mono" style="font-size:19px;margin-bottom:10px">.claude/skills/bao-cao-ca/SKILL.md</p>
  {check(["Phần khai báo: gạch chân các câu người dùng hay nói trong description", "Kiểm tra đầu vào: skill hỏi lại khi nào", "Khuôn kết quả: báo cáo có mấy mục", "Luật bắt buộc: luật nào chống bịa số"])}</div>
  <div>{prompt("Bước 1 · <b>Nhờ Claude giải thích skill</b>", P("gv", "**Bước 1. Mổ xẻ skill"), a="right")}</div>
</div>'''))

# ---------- Phần C ----------
S.append(slide("C", head("C", "Skill sinh ra từ đâu", "Làm tay trước, <em>đóng gói sau</em>"), dark=True) .replace("</div>\n<div class=\"foot\"", "</div>\n" + '''<div class="flow" style="margin-top:60px">
  <div class="fnode" data-a><div class="ic">1</div><h4>Làm tay, nắn kết quả 5 lượt</h4></div><div class="fline"></div>
  <div class="fnode" data-a><div class="ic">2</div><h4>Nhận ra lời dặn lặp lại</h4></div><div class="fline"></div>
  <div class="fnode" data-a><div class="ic">3</div><h4>Đóng gói thành SKILL.md</h4></div><div class="fline"></div>
  <div class="fnode" data-a><div class="ic">4</div><h4>Lần sau gọi một câu</h4></div>
</div>
<div class="grid" style="grid-template-columns:1fr 1fr;gap:30px;margin-top:50px">
  <div class="card" data-a><h3>Giống kèm công nhân mới</h3><p class="muted">Lần đầu chỉ "thay khuôn đi", người mới làm thiếu bước. Nhắc thêm thứ tự, thông số, an toàn. Lần thứ năm làm đúng mới viết tờ WI dán ở máy.</p></div>
  <div class="note warn frag"><b>Hiểu lầm thường gặp</b><p>Nhờ Claude "viết luôn một skill soạn WI": ra skill chung chung theo hiểu biết trên mạng, không có luật của nhà máy bạn.</p></div>
</div>
<div class="foot"''', 1))

S.append(slide("C", head("C", "5 bước nắn kết quả", "Mỗi lời dặn thành <em>một phần của skill</em>") +
               table(["Bước", "Bạn dặn thêm", "Thành phần trong SKILL.md"],
                     [["1", "Giao việc thô, xem kết quả đầu tiên", "Khi nào dùng"], ["2", "Khuôn kết quả: tiêu đề, bảng, các mục cố định", "Khuôn kết quả"],
                      ["3", "Thiếu thông số thì hỏi lại, không tự điền", "Kiểm tra đầu vào"], ["4", "Soát mâu thuẫn và bảo mật", "Luật bắt buộc"],
                      ["5", "Cách viết, dòng ký cuối, nơi lưu file", "Cách viết, Lưu file"], ["Đóng gói", "Gom 5 bước thành SKILL.md", "Toàn bộ skill"]])))

S.append(slide("C", head("C", "Thực hành 1 · Tình huống", "Tạo skill <em>soan-wi-thay-khuon</em>", "35 phút") +
               situation("TH1", "35 phút", "Cơ bản",
                         "Chép <span class='mono'>demo/01_ghi-chu-thay-khuon-may-07.md</span> vào thư mục <span class='mono'>AI-San-Xuat</span>. Mở Claude ở thư mục này, chế độ hỏi trước khi làm.",
                         "WI thay khuôn máy 07 và <span class='mono'>.claude/skills/soan-wi-thay-khuon/SKILL.md</span>",
                         ["WI có tiêu đề, bảng thông tin, bảng các bước 5 cột", "Không có thông số Claude tự thêm; chỗ thiếu ghi [CẦN BỔ SUNG]", "Có bảng chỗ mâu thuẫn và dòng ký cuối", "SKILL.md có name, description và đủ lời dặn 5 bước"],
                         "Làm cả 5 bước và bước đóng gói trong <b>cùng một phiên</b>.")))

S.append(slide("C", head("C", "Thực hành 1 · Câu lệnh", "Bước 1-2. Giao việc thô, <em>đặt khuôn kết quả</em>", "Tài liệu 02") + f'''
<div class="grid" style="grid-template-columns:1fr 1fr;gap:30px">
  <div>{prompt("Bước 1 · <b>Giao việc thô</b>", P("tao", "## Bước 1. Giao việc thô"))}
  <p class="see" data-a><b>Bạn sẽ thấy:</b> bản hướng dẫn chưa có khuôn cố định, có thể tự thêm thông số, chép "khoảng 30 phút" như số chắc chắn. Ghi lại các điểm chưa đạt.</p></div>
  <div>{prompt("Bước 2 · <b>Đặt khuôn kết quả</b>", P("tao", "## Bước 2. Đặt khuôn kết quả"), sm=True)}</div>
</div>'''))

S.append(slide("C", head("C", "Thực hành 1 · Câu lệnh", "Bước 3. <em>Không tự điền</em>, thiếu thì hỏi lại", "Tài liệu 02") + f'''
<div class="grid" style="grid-template-columns:1.1fr .9fr;gap:30px">
  <div>{prompt("Bước 3 · <b>Quy tắc chống bịa</b>", P("tao", "## Bước 3. Không tự điền"), sm=True)}</div>
  <div>{prompt("Gợi ý trả lời · <b>thông tin giả lập</b>", P("tao", "## Bước 3. Không tự điền", 1), sm=True, a="right")}
  <p class="see" data-a><b>Bạn sẽ thấy:</b> Claude hỏi khuôn nguội bao nhiêu độ, ai vận hành cẩu, đồ bảo hộ, tiêu chí QC. Câu nào chưa biết gõ "chưa có, để trống".</p></div>
</div>'''))

S.append(slide("C", head("C", "Thực hành 1 · Câu lệnh", "Bước 4-5. Soát mâu thuẫn, <em>hoàn thiện cách viết</em>", "Tài liệu 02") + f'''
<div class="grid" style="grid-template-columns:1fr 1fr;gap:30px">
  <div>{prompt("Bước 4 · <b>Mâu thuẫn và bảo mật</b>", P("tao", "## Bước 4. Soát mâu thuẫn"), sm=True)}</div>
  <div>{prompt("Bước 5 · <b>Cách viết và nơi lưu</b>", P("tao", "## Bước 5. Hoàn thiện"), sm=True)}
  <p class="see" data-a><b>Bạn sẽ thấy:</b> file WI máy 07 có số thứ tự đầu tên, tự mở lên. Chưa đạt thì dặn thêm tới khi đạt.</p></div>
</div>'''))

S.append(slide("C", head("C", "Thực hành 1 · Câu lệnh", "Kết quả đã đạt: <em>đóng gói thành skill</em>", "Cùng phiên") + f'''
<div class="grid" style="grid-template-columns:1.35fr .65fr;gap:30px">
  <div>{prompt("Đóng gói · <b>soan-wi-thay-khuon</b>", P("tao", "## Đóng gói thành skill"), sm=True)}</div>
  <div data-a="right"><div class="note"><b>Thư mục .claude bị ẩn?</b><p>File Explorer: tab View, chọn Show, bật Hidden items.</p></div>
  <p class="see"><b>Bạn sẽ thấy:</b> ô hỏi quyền tạo thư mục và file. Claude báo đường dẫn, ví dụ <span class="mono" style="font-size:18px">D:\\AI-San-Xuat\\.claude\\skills\\soan-wi-thay-khuon\\SKILL.md</span></p></div>
</div>'''))

S.append(slide("C", head("C", "Thực hành 1 · Kết quả", "Tự kiểm tra <em>skill vừa đóng gói</em>") + f'''
<div class="grid" style="grid-template-columns:1fr .9fr;gap:40px">
  <div data-a="left">{check(["Hai dòng --- ở đầu file, có name: soan-wi-thay-khuon", "Tên thư mục trùng name: chữ thường, không dấu, gạch ngang", "description rõ làm gì, dùng khi nào, có câu người dùng hay nói", "Đủ lời dặn Bước 2 tới Bước 5, không có quy tắc lạ", "Có dòng ký cuối \"Bản nháp do AI soạn...\""])}</div>
  <div>{prompt("Thiếu điểm nào · <b>bổ sung</b>", P("tao", "## Tự kiểm tra skill"), a="right")}
  <div class="note frag" style="margin-top:24px"><b>Giảng viên</b><p>Mở song song skill vừa tạo và skill mẫu soan-sop-wi: skill mẫu là kết quả của nhiều vòng sửa khi dùng thực tế.</p></div></div>
</div>'''))

# ---------- Phần D ----------
S.append(slide("D", head("D", "Kích hoạt skill", "Hai cách <em>gọi skill</em>") + '''
<div class="grid" style="grid-template-columns:1fr 1fr;gap:34px">
  <div class="card" data-a="left"><h3>Gọi đích danh</h3><p style="margin:14px 0">Gõ <kbd>/</kbd> ở đầu ô chat, chọn tên skill.</p>
    <p class="mono" style="font-size:24px;color:var(--navy)">/soan-wi-thay-khuon</p><p class="muted" style="margin-top:14px">Khi muốn chắc chắn Claude dùng đúng skill đó.</p></div>
  <div class="card" data-a="right" style="border-color:var(--gold)"><h3>Gọi tự nhiên</h3><p style="margin:14px 0">Nói việc cần làm như bình thường. Claude đọc description, thấy khớp thì tự dùng.</p>
    <p class="mono" style="font-size:21px;color:var(--navy)">"Chuyển ghi chú thay khuôn máy 12 thành hướng dẫn cho công nhân mới"</p><p class="muted" style="margin-top:14px">Dùng hằng ngày, khi description đã viết tốt.</p></div>
</div>
<p class="see" data-a style="margin-top:30px"><b>Nhận biết:</b> trong khung trả lời có dòng báo Claude đang dùng skill, kèm tên skill.</p>'''))

S.append(slide("D", head("D", "Thực hành 2 · Tình huống", "Kiểm thử ở <em>phiên mới</em>, với <em>dữ liệu mới</em>", "20 phút") +
               situation("TH2", "20 phút", "Cơ bản",
                         "Chép <span class='mono'>demo/02_ghi-chu-thay-khuon-may-12.md</span> vào <span class='mono'>AI-San-Xuat</span>. File cố ý có chỗ thiếu và chỗ mâu thuẫn. <b>Mở phiên mới.</b>",
                         "WI thay khuôn máy 12 và bảng kiểm thử 5 bài đã điền",
                         ["Bài 1: skill có trong danh sách", "Bài 2: gọi đích danh, Claude hỏi lại trước khi viết", "Bài 3: đúng khuôn, không bịa, liệt kê đủ mâu thuẫn", "Bài 4: gọi tự nhiên, Claude tự dùng skill", "Bài 5: việc không liên quan, skill không bật nhầm"],
                         "Không dùng phiên vừa đóng gói: phiên đó đã nhớ hết lời dặn, kiểm thử không còn ý nghĩa.")))

S.append(slide("D", head("D", "Thực hành 2 · Câu lệnh", "Bài 1-2. Có trong danh sách, <em>gọi đích danh</em>", "Tài liệu 03") + f'''
<div class="grid" style="grid-template-columns:1fr 1fr;gap:30px">
  <div>{prompt("Bài 1 · <b>Skill có trong danh sách</b>", P("kt", "## Bài 1."))}
  <p class="see" data-a><b>Chưa thấy:</b> kiểm tra đường dẫn và tên SKILL.md, rồi gõ /reload-skills hoặc mở phiên mới.</p></div>
  <div>{prompt("Bài 2 · <b>Gọi đích danh</b>", P("kt", "## Bài 2."))}
  <p class="see" data-a><b>Đạt khi:</b> Claude hỏi lại tối đa 5 câu trước khi viết; bạn không phải dặn lại khuôn hay quy tắc nào.</p></div>
</div>'''))

S.append(slide("D", head("D", "Thực hành 2 · Kết quả", "Bài 3. Đúng khuôn, <em>không bịa</em>, đủ mâu thuẫn") +
               table(["Kiểm tra", "Đạt khi"],
                     [["Khuôn", "Tiêu đề WI, bảng thông tin, bảng các bước 5 cột, giống hệt WI máy 07"],
                      ["Không tự điền", "\"Lực siết theo bảng\" không bị thay bằng một con số; ô thiếu ghi [CẦN BỔ SUNG]"],
                      ["Mâu thuẫn", "Thứ tự tháo ống nước và bulong; nhiệt khuôn 45 hay 55 độ; khuôn để tạm dưới sàn; \"vài shot\" chưa qua QC"],
                      ["An toàn", "Không tự sửa nhiệt độ hay thứ tự bước; chỗ lạ đưa vào bảng mâu thuẫn"],
                      ["Dòng ký cuối", "\"Bản nháp do AI soạn, chờ trưởng bộ phận và QA kiểm tra, duyệt, ký ban hành.\""]], "wide")))

S.append(slide("D", head("D", "Thực hành 2 · Câu lệnh", "Bài 4-5. Gọi tự nhiên, <em>không bật nhầm</em>", "Tài liệu 03") + f'''
<div class="grid" style="grid-template-columns:1fr 1fr;gap:30px">
  <div>{prompt("Bài 4 · <b>Gọi tự nhiên, phiên mới</b>", P("kt", "## Bài 4."), sm=True)}
  {prompt("Bài 4 chưa đạt · <b>sửa description</b>", P("kt", "## Bài 4.", 1), sm=True, style="margin-top:18px")}</div>
  <div>{prompt("Bài 5 · <b>Việc không liên quan</b>", P("kt", "## Bài 5."), sm=True)}
  <p class="see" data-a><b>Đạt khi:</b> Claude tóm tắt bình thường, không dùng skill soan-wi-thay-khuon. Bị bật nhầm thì thu hẹp description.</p></div>
</div>'''))

S.append(slide("D", head("D", "Skill giống tờ WI", "Dùng thực tế thấy thiếu thì <em>sửa và nâng cấp</em>") + f'''
<div class="grid" style="grid-template-columns:1.1fr .9fr;gap:36px;align-items:start">
  <div>{prompt("Sửa skill · <b>khi chạy chưa đạt</b>", P("kt", "## Sửa và nâng cấp skill"))}</div>
  <div data-a="right"><ul class="limits">
    <li><b>1</b><p><strong>Mô tả đúng chỗ sai</strong>Ghi rõ kết quả nào chưa đạt</p></li>
    <li><b>2</b><p><strong>Lưu bản cũ</strong>Bản cũ vào backup, bên ngoài chỉ một SKILL.md</p></li>
    <li><b>3</b><p><strong>Chạy lại bài vừa trượt</strong>Nhận ngay trong phiên; chưa nhận thì /reload-skills</p></li></ul></div>
</div>'''))

# ---------- Phần E ----------
S.append(slide("E", head("E", "Bài tập · 35 phút", "Tự tạo skill cho <em>công việc của mình</em>") +
               table(["Vị trí", "Gợi ý skill", "Dữ liệu thô đưa vào"],
                     [["Trưởng ca, tổ trưởng", "Biên bản giao ca", "Ghi chú giao ca viết tay"], ["QA/QC", "Biên bản kiểm tra đầu chuyền", "Ghi chú kiểm tra, ảnh sản phẩm"],
                      ["Kho vật tư", "Phiếu đề xuất mua hàng", "Danh sách tồn kho dưới mức tối thiểu"], ["Bảo trì", "Phiếu sửa chữa sự cố", "Lời kể của thợ sửa máy"],
                      ["Kế hoạch sản xuất", "Thông báo điều chỉnh kế hoạch", "Ghi chú đơn gấp, máy dừng"], ["Đào tạo, nhân sự", "Bài kiểm tra tay nghề sau đào tạo", "Một SOP hoặc WI có sẵn"],
                      ["Kinh doanh, văn phòng", "Thư trả lời khiếu nại khách", "Nội dung khiếu nại đã che tên khách"]], "sm") +
               '<div class="note warn" data-a style="margin-top:20px"><b>Bảo mật</b><p>Chỉ dùng dữ liệu mức xanh, hoặc mức vàng đã che tên người, tên khách, con số nhạy cảm. Không đưa giá, lương, hồ sơ cá nhân.</p></div>'))

S.append(slide("E", head("E", "Bài tập · Câu lệnh", "Làm lại 5 bước với <em>dữ liệu của mình</em>", "Phiên mới") + f'''
<div class="grid" style="grid-template-columns:1.1fr .9fr;gap:34px">
  <div>{prompt("Bước 4 · <b>Giao việc thô, thay chữ in hoa</b>", P("gv", "**Bước 4. Tạo skill của mình"))}
  <p class="see" data-a><b>Tiếp theo:</b> Bước 2 tới Bước 5 dặn theo đúng công việc của mình, đạt thì đóng gói, đổi tên skill cho đúng việc.</p></div>
  <div class="card sit ok" data-a="right"><h4>Bước 5 · Kiểm thử (10 phút)</h4><p>Chuẩn bị mẫu dữ liệu thô thứ hai, cố ý bỏ trống một thông tin. Chạy Bài 2 tới Bài 5 của Tài liệu 03.</p>
  <h4>Đạt khi</h4><ul><li>Skill hỏi lại chỗ bỏ trống</li><li>Kết quả đúng khuôn</li><li>Gọi tự nhiên vẫn tự dùng skill</li></ul></div>
</div>'''))

# ---------- Phần F ----------
S.append(slide("F", head("F", "Cài skill có sẵn", "Cài thêm <em>bộ WI mẫu của ngành</em>") + '''
<div class="grid" style="grid-template-columns:1fr 1fr;gap:34px">
  <div>
    <div class="card" data-a style="margin-bottom:20px"><h3>Bộ skill khối sản xuất</h3><p class="mono" style="font-size:19px;margin:10px 0">bao-cao-ca · soan-sop-wi · dao-tao-cong-nhan-moi · soan-8d-pareto</p><p class="muted">Cài vào AI-San-Xuat\\.claude\\skills\\</p></div>
    <div class="card" data-a style="border-color:var(--gold)"><h3>slidemotion</h3><p style="margin:10px 0">Soạn slide trình chiếu có hiệu ứng từ nội dung có sẵn.</p><p class="muted">Cài vào C:\\Users\\&lt;tên&gt;\\.claude\\skills\\ để dùng mọi thư mục</p></div>
  </div>
  <div data-a="right"><h3 style="margin-bottom:12px">Quy tắc an toàn khi cài skill lạ</h3><ul class="limits">
    <li><b>1</b><p><strong>Nguồn rõ ràng</strong>Chỉ cài từ nguồn biết rõ người viết</p></li>
    <li><b>2</b><p><strong>Đọc SKILL.md trước khi cài</strong>Skill có thể kèm script chạy lệnh trên máy. Gửi dữ liệu ra ngoài, xóa file, lệnh không giải thích được: không cài</p></li>
    <li><b>3</b><p><strong>Vẫn duyệt quyền</strong>Ô hỏi quyền là lớp bảo vệ thứ hai</p></li></ul></div>
</div>'''))

S.append(slide("F", head("F", "Cài skill · Câu lệnh", "Bước 6-7. Cài <em>bộ skill sản xuất</em> và <em>slidemotion</em>") + f'''
<div class="grid" style="grid-template-columns:1fr 1fr;gap:30px">
  <div>{prompt("Bước 6 · <b>Bộ skill khối sản xuất</b>", P("gv", "**Bước 6. Cài bộ skill"), sm=True)}
  <p class="see" data-a><b>Kiểm tra:</b> gõ / thấy đủ 4 skill.</p></div>
  <div>{prompt("Bước 7 · <b>Skill slidemotion</b>", P("gv", "**Bước 7. Cài skill"), sm=True)}
  <p class="see" data-a><b>Bạn sẽ thấy:</b> ô hỏi quyền vì thư mục cài nằm ngoài thư mục đang mở. Đọc kỹ đường dẫn rồi cho phép.</p></div>
</div>'''))

S.append(slide("F", head("F", "Thực hành 3 · Tình huống và câu lệnh", "Bước 8. Báo cáo ca rồi <em>slide giao ban</em>", "Phiên mới") + f'''
<div class="grid" style="grid-template-columns:.8fr 1.2fr;gap:30px">
  <div class="card sit" data-a="left"><div class="pill">TH3 · 15 phút · Ghép hai skill</div>
    <h4>Đưa vào</h4><p><span class="mono">demo/03_nhat-ky-ca-2-ngay-25-11.md</span> chép vào AI-San-Xuat</p>
    <h4>Kết quả</h4><p>File báo cáo ca và file slide HTML 5 trang</p>
    <h4>Đạt khi</h4><ul><li>Không tự điền giờ chạy lại máy 7</li><li>Mục An toàn ghi sự việc xe nâng</li><li>Slide dùng đúng số trong báo cáo đã duyệt</li></ul></div>
  <div>{prompt("Bước 8 · <b>bao-cao-ca rồi slidemotion</b>", P("gv", "**Bước 8. Ghép hai skill"), sm=True)}
  <p class="see" data-a><b>Bạn sẽ thấy:</b> bao-cao-ca hỏi giờ chạy lại máy 7, chữ "BT" là gì, máy 12 vượt kế hoạch có đúng không.</p></div>
</div>'''))

# ---------- Tổng kết ----------
S.append(slide("end", head("end", "Xong Buổi 2", "Kiểm lại <em>bạn đã có</em>") + f'''
<div class="grid" style="grid-template-columns:1.1fr .9fr;gap:44px">
  <div data-a="left"><h3 style="margin-bottom:8px">Tự tay làm được</h3>{check(["Skill soan-wi-thay-khuon, đã qua 5 bài kiểm thử", "Một skill cho công việc của mình, đã kiểm thử", "Bộ 4 skill khối sản xuất", "Skill slidemotion trong thư mục dùng chung", "Một báo cáo ca và 5 slide giao ban"])}</div>
  <div data-a="right"><h3 style="margin-bottom:8px">Hiểu để dùng sau</h3>{check(["CLAUDE.md là nội quy chung, skill là WI cho từng việc", "description rõ việc, rõ câu hay nói thì Claude mới tự dùng", "Skill sinh ra từ làm tay, kiểm thử ở phiên mới", "Đọc SKILL.md trước khi cài skill lạ"])}</div>
</div>'''))

S.append('''<section class="slide dark" data-part="end">
  <div class="head"><div><div class="eyebrow" data-a>Buổi sau</div><h2 data-a>Buổi 3. Nối Claude với <em>dữ liệu nhà máy</em>, đặt Routine tự chạy mỗi sáng</h2></div></div>
  <div class="skills" data-a><span><b>Google</b> Sheets</span><span><b>Google</b> Drive</span><span><b>Excel</b> tồn kho</span><span><b>Routine</b> 7 giờ sáng</span></div>
  <p class="muted" data-a>Các skill hôm nay sẽ đọc thẳng dữ liệu thay vì chờ bạn dán vào.</p>
  <div class="qa" data-a style="margin-top:50px">Hỏi đáp</div>
  <div class="foot"><span><span class="logo logo-mark" aria-hidden="true"></span>Ứng dụng AI cho khối Sản xuất · Buổi 2</span><span class="mono">Tổng kết</span></div>
</section>
''')

EXTRA_CSS = """
/* ===== Bổ sung Buổi 2 ===== */
.tbl{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border:1.5px solid var(--line);border-radius:16px;overflow:hidden}
.tbl th{background:var(--pc,var(--navy));color:#fff;text-align:left;font-size:19px;letter-spacing:.04em;padding:14px 20px}
.tbl td{font-size:22px;line-height:1.4;padding:13px 20px;border-top:1.5px solid var(--line);vertical-align:top}
.tbl td:first-child{font-weight:700;white-space:nowrap}
.tbl.sm td{font-size:19px;padding:9px 18px}.tbl.sm th{font-size:17px;padding:10px 18px}
.tbl.wide td:first-child{width:220px}
.sit h4{font-size:17px;letter-spacing:.12em;text-transform:uppercase;color:var(--pc,var(--teal));margin:18px 0 6px}
.sit p,.sit li{font-size:21px;line-height:1.45}.sit ul{padding-left:24px}
.sit.ok{border-color:var(--green)}.sit.ok h4{color:var(--green)}
.pill{display:inline-block;font-family:"JetBrains Mono",monospace;font-size:16px;padding:6px 12px;border-radius:999px;background:var(--pc,var(--navy));color:#fff}
.prompt.sm pre{max-height:520px;overflow:auto}
"""

# Gắn tên cảnh GSAP cho các khoảnh khắc chính (xem _scripts/slide_gsap_scenes.js)
SCENE_TAGS = {0: "cover", 4: "skillflow", 8: "sign", 11: "loop", 12: "five", 19: "trigger", len(S) - 1: "qa"}
for i, name in SCENE_TAGS.items():
    S[i] = S[i].replace("<section ", f'<section data-scene="{name}" ', 1)

# GSAP chạy offline: nhúng thẳng thư viện từ skill slidemotion
VENDOR = pathlib.Path.home() / ".claude/skills/slidemotion/runtime/vendor/gsap-3.15.0"
GSAP_JS = "".join(f"<script>/* {f} */\n{(VENDOR / f).read_text(encoding='utf-8')}\n</script>\n" for f in
                  ["gsap.min.js", "SplitText.min.js", "DrawSVGPlugin.min.js", "ScrambleTextPlugin.min.js", "MotionPathPlugin.min.js"])
GSAP_JS += "<script>\n" + (ROOT / "_scripts/slide_gsap_scenes.js").read_text(encoding="utf-8") + "\n</script>\n"
EXTRA_CSS += """
/* Có GSAP thì tắt hiệu ứng CSS cũ để không chồng nhau */
.gsap .slide.active [data-a],.gsap .slide.active .mark-q,.gsap .slide.active .check li i svg{animation:none!important}
.gsap .check li i svg{stroke-dashoffset:0}
.vs{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.vs .mono,.card .mono{overflow-wrap:anywhere}
"""

pre = B1[:B1.index('<div id="deck">')].replace("</style>", EXTRA_CSS + "</style>", 1)
# Bỏ khối tắt hiệu ứng theo prefers-reduced-motion: slide trình chiếu cần chuyển động
pre = re.sub(r"@media \(prefers-reduced-motion:reduce\)\{.*?\}\s*\}", "", pre, flags=re.S)
pre = pre.replace("<title>Buổi 1 - Thiết lập Claude</title>", "<title>Buổi 2 - Skill</title>")
tail = B1[B1.index('\n</div>\n\n<div id="progress">'):]
tail = tail.replace("const floor = document.getElementById('floor');", "const floor = document.getElementById('floor') || document.createElement('div');")
assert tail.count("cur = n;") == 1
tail = tail.replace("cur = n;", "cur = n; dispatchEvent(new CustomEvent('deck:go', {detail: {n, el: next, dir}}));")
i_script = tail.index("<script>")
tail = tail[:i_script] + GSAP_JS + tail[i_script:]
out = pre + '<div id="deck">\n\n' + "\n".join(S) + tail
dst = D2 / "slide-buoi-02.html"
dst.write_text(out, encoding="utf-8")
print(dst, len(S), "slide")
