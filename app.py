"""The pages of wwwad.gpjt.dev: each a Markdown file in pages/, served as HTML.

    GET /privacy.html    pages/privacy.md, as a web page
    GET /                sent on to /privacy.html, the one page there is so far

A page is made from its file the first time it is asked for, and again
whenever the file has changed since. So changing the site is changing the
Markdown: `git pull` on the machine is enough, with no restart.

The pages are made to ask nothing of anyone else: no fonts, scripts or
pictures from other sites, and no cookies. A page about privacy should not
tell third parties who read it.
"""

import html
import re
from pathlib import Path

import markdown
from flask import Flask, abort, redirect

PAGES = Path(__file__).parent / "pages"

# The only names a page may have. Nothing with a dot or a slash in it, so no
# request can name a file outside the folder.
NAME = re.compile(r"[a-z0-9-]+")

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{ color-scheme: light dark; }}
  body {{ font: 17px/1.6 system-ui, sans-serif; max-width: 42rem; margin: 0 auto; padding: 1.5rem 1.2rem 4rem; }}
  h1 {{ font-size: 1.7rem; line-height: 1.25; }}
  h2 {{ font-size: 1.2rem; margin-top: 2.2rem; }}
  li {{ margin: 0.35rem 0; }}
  code {{ font-size: 0.92em; }}
</style>
</head>
<body>
{body}
</body>
</html>
"""

app = Flask(__name__, static_folder=None)

# name -> (when its file was last changed, the page made from it)
_made = {}


def page(name):
    """The web page for pages/<name>.md, or None if there is no such file."""
    path = PAGES / (name + ".md")
    try:
        changed = path.stat().st_mtime_ns
    except OSError:
        return None
    kept = _made.get(name)
    if kept is None or kept[0] != changed:
        text = path.read_text(encoding="utf-8")
        # "toc" gives each heading an id, so that a link can point at a section.
        body = markdown.markdown(text, extensions=["toc"])
        # The page's title is its first heading.
        heading = re.search(r"^# +(.+)$", text, re.MULTILINE)
        title = heading.group(1).strip() if heading else name
        kept = (changed, SHELL.format(title=html.escape(title), body=body))
        _made[name] = kept
    return kept[1]


@app.get("/")
def front():
    return redirect("/privacy.html")


@app.get("/<name>.html")
def show(name):
    made = page(name) if NAME.fullmatch(name) else None
    if made is None:
        abort(404)
    return made


@app.after_request
def headers(response):
    # A browser asks again each time, so a changed page is seen at once.
    response.headers["Cache-Control"] = "no-cache"
    response.headers["X-Content-Type-Options"] = "nosniff"
    # The page may use its own styles and nothing else: no scripts, and
    # nothing fetched from anywhere.
    response.headers["Content-Security-Policy"] = "default-src 'none'; style-src 'unsafe-inline'"
    response.headers["Referrer-Policy"] = "no-referrer"
    return response
