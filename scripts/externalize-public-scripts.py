"""Externalize executable inline JavaScript from the built, public HTML only.

Preserve parser position and classic script execution order. Data/JSON-LD
blocks are not executable and stay in the HTML. Reject inline event handlers,
javascript URLs, unsupported inline script types and ambiguous attributes
rather than silently breaking them. No source HTML is mutated.
"""
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import sys

DATA_TYPES = {"application/json", "application/ld+json"}
JS_TYPES = {"", "text/javascript", "application/javascript", "module"}

class InlineScripts(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=False)
        self.html = html
        self.lines = [0]
        for i, char in enumerate(html):
            if char == "\n":
                self.lines.append(i + 1)
        self.active = None
        self.scripts = []

    def source_position(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key.startswith("on") or (key in {"href", "src", "action", "formaction", "xlink:href"} and value and "".join(value.split()).lower().startswith("javascript:")):
                raise ValueError("inline event handler or javascript URL: " + key)
        if tag != "script":
            return
        if self.active is not None:
            raise ValueError("nested script")
        values = dict(attrs)
        if len(values) != len(attrs):
            raise ValueError("duplicate script attribute")
        typ = (values.get("type") or "").strip().lower()
        raw = self.get_starttag_text()
        self.active = (self.source_position(), raw, values, typ)

    def handle_endtag(self, tag):
        if tag != "script" or self.active is None:
            return
        start, raw, values, typ = self.active
        self.active = None
        stop = self.source_position()
        body = self.html[start + len(raw):stop]
        if "src" in values or typ in DATA_TYPES or not body.strip():
            return
        if typ not in JS_TYPES or any(k in values for k in ("async","defer","integrity","nomodule","nonce")):
            raise ValueError("unsupported inline script attributes: " + str(sorted(values)))
        if "document.currentScript" in body or "document.write(" in body:
            raise ValueError("script requires explicit source-level migration")
        self.scripts.append((start, stop, raw, body, typ))

def extract(html):
    parser = InlineScripts(html)
    parser.feed(html)
    parser.close()
    if parser.active is not None:
        raise ValueError("unterminated script")
    return parser.scripts

def migrate(root):
    root = root.resolve()
    count = 0
    files = sorted(root.rglob("*.html"))
    for page in files:
        if page.is_symlink() or not page.resolve().is_relative_to(root):
            raise ValueError("unexpected public symlink")
        html = page.read_text(encoding="utf-8")
        for start, stop, raw, body, typ in reversed(extract(html)):
            digest = sha256(body.encode("utf-8")).hexdigest()
            filename = "__sky-script-" + digest + (".mjs" if typ == "module" else ".js")
            target = page.parent / filename
            if target.exists() and target.read_bytes() != body.encode("utf-8"):
                raise ValueError("generated script collision")
            target.write_bytes(body.encode("utf-8"))
            html = html[:start] + raw[:-1] + ' src="./' + filename + '">' + html[stop:]
            count += 1
        if extract(html):
            raise ValueError("executable inline script remained: " + str(page))
        page.write_bytes(html.encode("utf-8"))
    if count < 6:
        raise ValueError("unexpectedly low script migration coverage")
    print(f"Strict script policy: {count} executable blocks migrated across {len(files)} built HTML files")

if __name__ == "__main__":
    assert len(extract('<script>let x=1;</script><script type="application/json">{"a":1}</script><script src="a.js"></script>')) == 1
    assert len(extract('<script type="application/ld+json">{"a":1}</script>')) == 0
    try:
        extract('<button onclick="x()">x</button>')
    except ValueError:
        pass
    else:
        raise AssertionError("inline handler accepted")
    migrate(Path(sys.argv[1]))
