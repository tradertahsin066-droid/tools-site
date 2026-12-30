import json, html, datetime, pathlib

tools = json.loads(pathlib.Path("tools.json").read_text())
today = datetime.date.today().isoformat()

rows = "\n".join(
    f'<li><a href="{html.escape(t["url"])}" rel="nofollow sponsored">'
    f'{html.escape(t["name"])}</a> — {html.escape(t["desc"])}</li>'
    for t in tools
)

page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Useful Tools</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
</head><body>
<h1>Useful Tools</h1>
<p>Updated {today}</p>
<ul>{rows}</ul>
<p><small>Some links are affiliate links.</small></p>
</body></html>"""

pathlib.Path("public").mkdir(exist_ok=True)
pathlib.Path("public/index.html").write_text(page)
print("Generated public/index.html")
