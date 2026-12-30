"""Tests of the pages' server. Run with: uv run pytest -q"""

import os

import pytest

import app as site


@pytest.fixture
def pages(tmp_path, monkeypatch):
    """A folder of pages of the test's own, and a client that asks for them."""
    monkeypatch.setattr(site, "PAGES", tmp_path)
    site._made.clear()
    return tmp_path, site.app.test_client()


def test_a_markdown_file_is_served_as_a_web_page_titled_by_its_heading(pages):
    folder, client = pages
    (folder / "about.md").write_text("# About <this>\n\nSome *words*.\n\n## A part\n")
    reply = client.get("/about.html")
    assert reply.status_code == 200
    text = reply.get_data(as_text=True)
    assert "<title>About &lt;this&gt;</title>" in text
    assert "<em>words</em>" in text
    assert '<h2 id="a-part">A part</h2>' in text


def test_a_changed_file_is_made_into_a_page_again(pages):
    folder, client = pages
    path = folder / "about.md"
    path.write_text("# First\n")
    assert "First" in client.get("/about.html").get_data(as_text=True)
    path.write_text("# Second\n")
    os.utime(path, ns=(1, 1))      # whatever the clock's grain, the file's time has changed
    text = client.get("/about.html").get_data(as_text=True)
    assert "Second" in text and "First" not in text


def test_a_page_that_is_not_there_is_not_found(pages):
    _, client = pages
    assert client.get("/nothing.html").status_code == 404


@pytest.mark.parametrize("address", ["/../app.html", "/..%2Fapp.html", "/a.b.html", "/A.html", "/sub/about.html", "/.html"])
def test_no_address_reaches_a_file_outside_the_folder(pages, address):
    folder, client = pages
    (folder.parent / "app.md").write_text("# Outside\n")
    (folder / "about.md").write_text("# Inside\n")
    reply = client.get(address)
    assert reply.status_code in (404, 308) and "Outside" not in reply.get_data(as_text=True)


def test_the_front_door_leads_to_the_privacy_page(pages):
    _, client = pages
    reply = client.get("/")
    assert reply.status_code == 302 and reply.headers["Location"] == "/privacy.html"


def test_a_page_may_load_nothing_from_anywhere(pages):
    folder, client = pages
    (folder / "about.md").write_text("# About\n")
    reply = client.get("/about.html")
    assert reply.headers["Content-Security-Policy"] == "default-src 'none'; style-src 'unsafe-inline'"
    assert reply.headers["Cache-Control"] == "no-cache"
    assert "Set-Cookie" not in reply.headers


def test_the_real_privacy_page_is_there_and_asks_nothing_of_other_sites():
    site._made.clear()
    text = site.app.test_client().get("/privacy.html").get_data(as_text=True)
    assert "<h1" in text and "Privacy" in text
    assert "<script" not in text and "<img" not in text and "<link" not in text
