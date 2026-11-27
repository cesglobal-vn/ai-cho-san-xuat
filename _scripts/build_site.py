# -*- coding: utf-8 -*-
"""Dựng website khóa "Ứng dụng AI cho khối Sản xuất" vào thư mục web/ (deploy Vercel).

Nguồn: các file .md, slide .html, thư mục demo/ và .claude/skills/ trong repo.
Buổi chưa có tài liệu thì hiện "Sắp mở". Thêm buổi mới: khai báo trong SESSIONS.
Chạy: python _scripts/build_site.py
"""
import html, pathlib, re, shutil, zipfile
import markdown

ROOT = pathlib.Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
COURSE = "Ứng dụng AI cho khối Sản xuất"
SKILLS = ROOT / ".claude" / "skills"

SESSIONS = [
    {"no": 1, "title": "Thiết lập Claude và bộ não nhà máy Minh An", "level": "Claude Desktop, CLAUDE.md, bảo mật ba mức",
     "goal": "Claude biết bạn là ai, biết nội quy, biết giữ bí mật. Mọi buổi sau xây trên phần nền này.",
     "slide": "slide-buoi-01-motion.html",
     "docs": [("Giáo án và các bước làm theo", "buoi-01-lam-theo-tung-buoc.md")],
     "demo": None, "skills": False},
    {"no": 2, "title": "Skill: đóng gói SOP, WI, đào tạo công nhân mới và báo cáo ca", "level": "Skill",
     "goal": "Đóng gói việc lặp lại thành Skill để gọi lại bằng một câu, kết quả đúng một khuôn cho cả nhà máy.",
     "slide": "buoi-02-skill/slide-buoi-02.html",
     "docs": [("Giáo án và các bước làm theo", "buoi-02-skill/01_lam-theo-tung-buoc.md"),
              ("Tài liệu thực hành 1: Tạo skill qua 5 bước", "buoi-02-skill/02_tao-skill-5-buoc.md"),
              ("Tài liệu thực hành 2: Kích hoạt và kiểm thử skill", "buoi-02-skill/03_kich-hoat-va-kiem-thu-skill.md")],
     "demo": "buoi-02-skill/demo", "skills": True, "inline": {"PHẦN C": 1, "PHẦN D": 2}},
    {"no": 3, "title": "MCP và Routine: nối Claude với kế hoạch, vật tư, tồn kho, mua hàng", "level": "MCP, tool, Routine",
     "goal": "Nối Claude với dữ liệu nhà máy theo mức kết nối doanh nghiệp đang có, đặt Routine chạy theo lịch mỗi sáng."},
    {"no": 4, "title": "Kết hợp Skill, MCP và tool đa phương tiện cho QA/QC", "level": "Skill + MCP + ảnh",
     "goal": "Chọn đúng cách dùng AI cho từng việc; áp dụng vào ảnh lỗi, Pareto, 8D, NCR/CAPA."},
    {"no": 5, "title": "Agent chuyên trách và Subagent cho bảo trì, an toàn, năng suất", "level": "Agent, Subagent, Vibe Code",
     "goal": "Giao trọn một vai cho Agent; hai agent chạy nối tiếp; dựng ứng dụng quản lý sản xuất."},
    {"no": 6, "title": "Agent Team: đội agent nhà máy và lộ trình triển khai", "level": "Agent Team, Vibe Code",
     "goal": "Đội agent do Agent Điều phối dẫn dắt, có điểm duyệt của con người; kế hoạch 30-60-90 ngày."},
]

CSS = """
:root{--navy:#0E3A97;--night:#071431;--teal:#0699B5;--red:#F0393A;--gold:#F09A00;--green:#1E9E6A;
--paper:#F2F4F8;--card:#fff;--ink:#0B1A38;--muted:#56637F;--line:#D5DCEA;--code:#0A1530}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--paper:#0B1224;--card:#121B33;--ink:#E6ECFA;--muted:#9AA8C7;--line:#243154}}
:root[data-theme="dark"]{--paper:#0B1224;--card:#121B33;--ink:#E6ECFA;--muted:#9AA8C7;--line:#243154}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 "Be Vietnam Pro",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--teal)}code,pre,.mono{font-family:"JetBrains Mono",ui-monospace,monospace}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header.top{background:var(--night);color:#EAF0FF}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;height:64px}
header.top a{color:#EAF0FF;text-decoration:none;font-weight:700}
header.top nav{display:flex;gap:6px;flex-wrap:wrap}header.top nav a{font-weight:600;font-size:15px;padding:6px 12px;border-radius:8px;color:#B9C7EA}
header.top nav a.on,header.top nav a:hover{background:rgba(255,255,255,.1);color:#fff}
.brand{display:flex;align-items:center;gap:10px}.brand i{width:26px;height:26px;border-radius:6px;background:conic-gradient(var(--red) 0 25%,var(--navy) 0 50%,var(--teal) 0 75%,var(--gold) 0)}
.hero{background:radial-gradient(900px 400px at 85% 0,#123173 0,transparent 60%),var(--night);color:#EAF0FF;padding:56px 0 64px}
.eyebrow{font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#9FB3E0}
.hero h1{font-size:clamp(30px,5vw,48px);line-height:1.12;margin:12px 0 14px;letter-spacing:-.02em}
.hero h1 em{font-style:normal;color:var(--gold)}.hero p{color:#C3D0EE;max-width:760px;margin:0}
.meta{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}.meta span{font-size:14px;padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16)}
main{padding:36px 0 60px}
h2.sec{font-size:26px;margin:44px 0 16px;letter-spacing:-.01em;scroll-margin-top:80px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:18px}
.card{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:22px 24px;text-decoration:none;color:inherit;display:block;position:relative}
a.card:hover{border-color:var(--teal);transform:translateY(-2px);transition:.2s}
.card .no{font:600 13px "JetBrains Mono",monospace;color:var(--teal)}.card h3{margin:6px 0 8px;font-size:19px;line-height:1.35}
.card p{margin:0;color:var(--muted);font-size:15px}.card .lv{display:inline-block;margin-top:12px;font-size:13px;padding:3px 10px;border-radius:6px;background:rgba(6,153,181,.1);color:var(--teal);font-weight:600}
.card.soon{opacity:.6}.card .badge{position:absolute;right:16px;top:16px;font-size:12px;font-weight:700;padding:3px 10px;border-radius:999px;background:var(--line);color:var(--muted)}
.card.open .badge{background:var(--green);color:#fff}
.btn{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:15px;padding:10px 18px;border-radius:10px;background:var(--navy);color:#fff;text-decoration:none;border:0;cursor:pointer}
.btn.ghost{background:transparent;color:var(--ink);border:1.5px solid var(--line)}
.slidebox{background:#040B1E;border-radius:16px;overflow:hidden;aspect-ratio:16/9}
.slidebox iframe{width:100%;height:100%;border:0;display:block}
.row{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.group{margin:26px 0 8px;font-size:18px;color:var(--muted);font-weight:700}
.pr{background:var(--code);border-radius:14px;overflow:hidden;margin:12px 0 16px;color:#E6EEFF}
.pr header{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 14px 10px 18px;background:#0F1E44;font-size:14px;color:#9CB0DD}
.pr header b{color:var(--gold)}
.pr pre{margin:0;padding:16px 18px 18px;white-space:pre-wrap;word-break:break-word;font-size:14.5px;line-height:1.6}
.copy{font:600 13px "Be Vietnam Pro",sans-serif;color:#fff;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);border-radius:8px;padding:6px 12px;cursor:pointer;white-space:nowrap}
.copy:hover{background:var(--teal)}.copy.done{background:var(--green)}
details.doc{background:var(--card);border:1.5px solid var(--line);border-radius:16px;margin:14px 0;overflow:hidden}
details.doc summary{cursor:pointer;padding:16px 22px;font-weight:700;font-size:17px;display:flex;justify-content:space-between;gap:12px;align-items:center}
details.doc summary small{font-weight:500;color:var(--muted);font-size:13px}
.md{padding:4px 26px 26px;border-top:1.5px solid var(--line)}
.md h1{font-size:26px;line-height:1.3}.md h2{font-size:22px;margin-top:34px;padding-top:12px;border-top:1px dashed var(--line)}.md h3{font-size:18px}
.md table{border-collapse:collapse;width:100%;margin:14px 0;font-size:15px;display:block;overflow-x:auto}
.md th,.md td{border:1px solid var(--line);padding:8px 12px;text-align:left;vertical-align:top}.md th{background:rgba(14,58,151,.08)}
.md blockquote{margin:14px 0;padding:10px 18px;border-left:5px solid var(--teal);background:rgba(6,153,181,.07);border-radius:0 10px 10px 0}
.md code{font-size:.9em;background:rgba(14,58,151,.08);padding:1px 6px;border-radius:5px}.md .pr code{background:none;padding:0;font-size:inherit}
.md li{margin:3px 0}
.files{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.files li{background:var(--card);border:1.5px solid var(--line);border-radius:12px;padding:12px 16px;display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.files li span{font-family:"JetBrains Mono",monospace;font-size:14px;word-break:break-all}.files li small{color:var(--muted);display:block;font-family:"Be Vietnam Pro";font-size:13px}
.note{border-left:5px solid var(--gold);background:rgba(240,154,0,.08);padding:12px 18px;border-radius:0 12px 12px 0;margin:14px 0;font-size:15px}
footer{border-top:1.5px solid var(--line);padding:22px 0;color:var(--muted);font-size:14px}
@media (max-width:640px){header.top nav{display:none}.md{padding:4px 16px 20px}}
"""

JS = """
const copyText=async t=>{try{await navigator.clipboard.writeText(t);return true}catch(e){const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();const ok=document.execCommand('copy');a.remove();return ok}};
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{const t=b.closest('.pr').querySelector('pre').innerText.trim();const l=b.textContent;b.textContent=(await copyText(t))?'Đã chép':'Bôi đen để chép';b.classList.add('done');setTimeout(()=>{b.textContent=l;b.classList.remove('done')},1600)}));
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">')


def page(title, body, nav_on="", desc=""):
    nav = '<a href="index.html"' + (' class="on"' if nav_on == "home" else "") + ">Tổng quan</a>"
    for s in SESSIONS:
        if s.get("docs"):
            nav += f'<a href="buoi-0{s["no"]}.html"' + (' class="on"' if nav_on == s["no"] else "") + f'>Buổi {s["no"]}</a>'
    return f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">{FONTS}<style>{CSS}</style></head><body>
<header class="top"><div class="wrap"><a class="brand" href="index.html"><i></i>AI cho khối Sản xuất</a><nav>{nav}</nav></div></header>
{body}
<footer><div class="wrap">{COURSE} · Đơn vị tổ chức: CES Global · Giảng viên: Lưu Tuấn Anh. Dữ liệu thực hành là dữ liệu giả lập của nhà máy mẫu Minh An.</div></footer>
<script>{JS}</script></body></html>"""


def pr_block(label, code):
    return (f'<div class="pr"><header><span>{label}</span><button class="copy">Sao chép</button></header>'
            f"<pre>{html.escape(code.rstrip())}</pre></div>")


def render_md(text):
    """Markdown -> HTML; mọi khối code thành khung câu lệnh có nút Sao chép."""
    # Python-Markdown cần dòng trống trước danh sách (kể cả trong blockquote); ô tick "[ ]" đổi thành ký hiệu
    lines, prev, in_code = [], "", False
    for ln in text.splitlines():
        if ln.startswith("```"):
            in_code = not in_code
        body = ln[2:] if ln.startswith("> ") else ln
        is_li = bool(re.match(r"\s*(?:[-*]|\d+\.)\s", body))
        prev_body = prev[2:] if prev.startswith("> ") else prev
        prev_li = bool(re.match(r"\s*(?:[-*]|\d+\.)\s", prev_body))
        if not in_code and is_li and prev_body.strip() and not prev_li:
            lines.append(">" if ln.startswith(">") else "")
        lines.append(re.sub(r"^(\s*(?:> )?[-*] )\[ \] ", r"\1☐ ", ln))
        prev = ln
    text = "\n".join(lines)
    out = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])

    def rep(m):
        code = html.unescape(m.group(1))
        return pr_block("Câu lệnh", code)
    return re.sub(r"<pre><code[^>]*>(.*?)</code></pre>", rep, out, flags=re.S)


LABEL = re.compile(r"^(?:#{2,4}\s+|\*\*)(.+?)(?:\*\*)?\s*$")
KEEP = re.compile(r"Bước|Bài|Đóng gói|Tự kiểm tra|Sửa và nâng cấp", re.I)


def extract_prompts(text):
    """Trả về [(nhãn, code)] cho các khối code là câu lệnh (bỏ sơ đồ, cây thư mục, frontmatter mẫu)."""
    res, label, in_code, buf, part = [], "", False, [], ""
    for line in text.splitlines():
        if line.startswith("```"):
            if in_code:
                code = "\n".join(buf)
                if KEEP.search(label) and not code.lstrip().startswith("---") and "├──" not in code and "→" not in code:
                    res.append((part, label, code))
                in_code, buf = False, []
            else:
                in_code = True
            continue
        if in_code:
            buf.append(line)
            continue
        m = LABEL.match(line)
        if m and (line.startswith("#") or line.startswith("**Bước") or line.startswith("**Bài")):
            label = m.group(1).replace("**", "").replace("`", "").strip()
            if line.startswith("## PHẦN"):
                part = label
        elif line.rstrip().endswith(("Gõ:", "gõ:")) and not line.startswith(("Gõ", "Rồi gõ")):
            seg = line.rstrip()[:-3].strip().rsplit(". ", 1)[-1].split(":")[0]
            label = label.split(" · ")[0] + " · " + seg.replace(" thì", "").strip(" ,.")
        elif line.startswith("Gợi ý trả lời") or line.startswith("Ví dụ điền sẵn"):
            label = (label.split(" · ")[0] + " · " + line.split("(")[0].rstrip(": ")).strip()
    return res


def human(n):
    return f"{n/1024:.0f} KB" if n < 1024 * 1024 else f"{n/1024/1024:.1f} MB"


def build_session(s):
    no = s["no"]
    out_dir = WEB / "files" / f"buoi-0{no}"
    out_dir.mkdir(parents=True, exist_ok=True)
    (WEB / "slides").mkdir(exist_ok=True)
    slide_name = f"buoi-0{no}.html"
    shutil.copy2(ROOT / s["slide"], WEB / "slides" / slide_name)

    body = [f'''<section class="hero"><div class="wrap"><div class="eyebrow">{COURSE} · Buổi {no} / 6</div>
<h1>{html.escape(s["title"])}</h1><p>{html.escape(s["goal"])}</p>
<div class="meta"><span>150 phút</span><span>{html.escape(s["level"])}</span><span>Claude Desktop, chế độ Code</span></div></div></section>
<main><div class="wrap">
<div class="row"><a class="btn" href="#slide">Slide</a><a class="btn ghost" href="#cau-lenh">Câu lệnh</a><a class="btn ghost" href="#tai-lieu">Tài liệu</a>{'<a class="btn ghost" href="#file">File thực hành</a>' if s.get("demo") or s.get("skills") else ""}</div>
<h2 class="sec" id="slide">Slide trình chiếu</h2>
<div class="slidebox"><iframe src="slides/{slide_name}" title="Slide Buổi {no}" loading="lazy" allowfullscreen></iframe></div>
<div class="row"><a class="btn" href="slides/{slide_name}" target="_blank" rel="noopener">Mở slide toàn màn hình</a></div>
<p class="note">Điều khiển slide: phím mũi tên trái, phải hoặc Space để chuyển trang; phím F để toàn màn hình. Trang có câu lệnh có nút Sao chép.</p>''']

    # Câu lệnh
    body.append('<h2 class="sec" id="cau-lenh">Câu lệnh</h2><p>Sao chép rồi dán vào Claude Desktop, chế độ Code. Chữ in hoa là chỗ thay bằng thông tin của mình.</p>')
    docs = [extract_prompts((ROOT / rel).read_text(encoding="utf-8")) for _, rel in s["docs"]]
    inline = s.get("inline", {})
    shown, cur = set(), None
    for part, label, code in docs[0]:
        for key, di in inline.items():
            # chèn tài liệu thực hành khi đã tới hoặc đã qua phần tương ứng (so chữ cái của PHẦN)
            if part[:7] >= key[:7] and di not in shown:
                shown.add(di)
                body.append(f'<div class="group">{html.escape(key)} · {html.escape(s["docs"][di][0])}</div>')
                for _, l2, c2 in docs[di]:
                    body.append(pr_block(f"<b>{html.escape(l2)}</b>", c2))
                cur = None
        if part != cur:
            body.append(f'<div class="group">{html.escape(part)}</div>')
            cur = part
        body.append(pr_block(f"<b>{html.escape(label)}</b>", code))
    for di in range(1, len(docs)):
        if di not in shown and docs[di]:
            body.append(f'<div class="group">{html.escape(s["docs"][di][0])}</div>')
            for _, l2, c2 in docs[di]:
                body.append(pr_block(f"<b>{html.escape(l2)}</b>", c2))

    # Tài liệu
    body.append('<h2 class="sec" id="tai-lieu">Tài liệu</h2>')
    for i, (title, rel) in enumerate(s["docs"]):
        src = ROOT / rel
        shutil.copy2(src, out_dir / src.name)
        body.append(f'''<details class="doc"{" open" if i == 0 else ""}><summary>{html.escape(title)}<small><a href="files/buoi-0{no}/{src.name}" download>Tải .md</a></small></summary>
<div class="md">{render_md(src.read_text(encoding="utf-8"))}</div></details>''')

    # File thực hành
    files = []
    if s.get("demo"):
        demo = ROOT / s["demo"]
        zp = out_dir / f"buoi-0{no}-file-thuc-hanh.zip"
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(demo.rglob("*")):
                if f.is_file() and "_backup" not in f.parts:
                    z.write(f, f"buoi-0{no}-file-thuc-hanh/demo/{f.relative_to(demo).as_posix()}")
                    shutil.copy2(f, out_dir / f.name)
            if s.get("skills"):
                for f in sorted(SKILLS.rglob("SKILL.md")):
                    z.write(f, f"buoi-0{no}-file-thuc-hanh/.claude/skills/{f.relative_to(SKILLS).as_posix()}")
        files.append((zp.name, "Bộ file thực hành đầy đủ: thư mục demo và bộ skill mẫu (.claude/skills)", zp.stat().st_size))
        for f in sorted(demo.glob("*")):
            if f.is_file():
                files.append((f.name, "File demo", f.stat().st_size))
    if s.get("skills"):
        zp = out_dir / "bo-skill-khoi-san-xuat.zip"
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(SKILLS.rglob("SKILL.md")):
                z.write(f, f"skills/{f.relative_to(SKILLS).as_posix()}")
        files.append((zp.name, "Bộ 4 skill khối sản xuất: bao-cao-ca, soan-sop-wi, dao-tao-cong-nhan-moi, soan-8d-pareto", zp.stat().st_size))
    if files:
        body.append('<h2 class="sec" id="file">File thực hành</h2><ul class="files">')
        for name, note, size in files:
            body.append(f'<li><span>{html.escape(name)}<small>{html.escape(note)} · {human(size)}</small></span><a class="btn ghost" href="files/buoi-0{no}/{name}" download>Tải về</a></li>')
        body.append("</ul>")
        if s.get("skills"):
            body.append('<p class="note">Cách dùng bộ file: giải nén, chép các file trong <code>demo</code> vào thư mục <code>AI-San-Xuat</code>. Thư mục <code>.claude</code> bị ẩn trong File Explorer: tab View, chọn Show, bật Hidden items.</p>')
            body.append('<h2 class="sec">Skill mẫu</h2>')
            for f in sorted(SKILLS.rglob("SKILL.md")):
                body.append(f'<details class="doc"><summary>{f.parent.name}<small>SKILL.md</small></summary><div class="md">{render_md(f.read_text(encoding="utf-8"))}</div></details>')

    body.append("</div></main>")
    (WEB / f"buoi-0{no}.html").write_text(page(f"Buổi {no}: {s['title']}", "\n".join(body), no, s["goal"]), encoding="utf-8")


def build_index():
    cards = []
    for s in SESSIONS:
        open_ = bool(s.get("docs"))
        tag = "a" if open_ else "div"
        href = f' href="buoi-0{s["no"]}.html"' if open_ else ""
        cards.append(f'<{tag} class="card {"open" if open_ else "soon"}"{href}><span class="badge">{"Đã mở" if open_ else "Sắp mở"}</span>'
                     f'<div class="no">BUỔI {s["no"]}</div><h3>{html.escape(s["title"])}</h3><p>{html.escape(s["goal"])}</p>'
                     f'<span class="lv">{html.escape(s["level"])}</span></{tag}>')
    body = f'''<section class="hero"><div class="wrap"><div class="eyebrow">CES Global · Khóa đào tạo 6 buổi</div>
<h1>Ứng dụng AI cho <em>khối Sản xuất</em></h1>
<p>Kèm cặp trợ lý Claude từ ngày đầu nhận việc tới lúc điều phối được cả một đội agent nhà máy. Mỗi buổi có slide, câu lệnh sao chép sẵn, tài liệu làm theo từng bước và bộ file thực hành.</p>
<div class="meta"><span>6 buổi · 150 phút mỗi buổi</span><span>Claude Desktop, chế độ Code</span><span>Nhà máy mẫu Minh An</span></div></div></section>
<main><div class="wrap">
<h2 class="sec">Lộ trình 6 buổi</h2><div class="cards">{"".join(cards)}</div>
<h2 class="sec">Chuẩn bị trước khóa học</h2>
<div class="card"><ul style="margin:0;padding-left:20px">
<li>Cài Claude Desktop từ trang chính thức <a href="https://claude.com/download" target="_blank" rel="noopener">claude.com/download</a>.</li>
<li>Đăng nhập tài khoản gói Pro, Max, Team hoặc Enterprise. Gói miễn phí không dùng được chế độ Code.</li>
<li>Máy Windows: cài Git for Windows khi ứng dụng yêu cầu.</li>
<li>Dữ liệu đưa vào Claude: chỉ mức xanh, hoặc mức vàng đã che tên người, tên khách hàng, con số nhạy cảm. Không đưa giá, lương, hồ sơ cá nhân.</li></ul></div>
</div></main>'''
    (WEB / "index.html").write_text(page(COURSE, body, "home", "Slide, câu lệnh, tài liệu và file thực hành của khóa Ứng dụng AI cho khối Sản xuất."), encoding="utf-8")


if __name__ == "__main__":
    WEB.mkdir(exist_ok=True)
    for s in SESSIONS:
        if s.get("docs"):
            build_session(s)
    build_index()
    print("Xong:", WEB)
