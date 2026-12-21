from pathlib import Path

src = Path(r"C:\Users\刘青松\Doubao\chats\2026-12-21\new-chat\验证码页面\验证码页面.html")
out = src.parent / "_shots_state" / "preview-success.html"
html = src.read_text(encoding="utf-8")
html = html.replace('<section class="success" id="success"', '<section class="success on" id="success"')
out.write_text(html, encoding="utf-8")
print(out)
