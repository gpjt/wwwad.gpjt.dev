# wwwad.gpjt.dev

The pages at `wwwad.gpjt.dev`, which belong to the
[World-wide WAD](https://github.com/gpjt/world-wide-wad) sites that
Giles Thomas runs. So far there is one: the privacy page, at
`/privacy.html`.

## What is here

- `pages/`: each page as a Markdown file. `pages/privacy.md` is served
  at `/privacy.html`.
- `app.py`: a small Flask app that serves each file as a web page, and
  makes the page again whenever its file has changed.
- `test_app.py`: its tests.
- `deploy/`: a systemd service and nginx's part, for a machine set up
  as [wwwad-core](https://github.com/gpjt/wwwad-core)'s
  `docs/DEPLOY.md` describes.

The pages fetch nothing from any other site and set no cookies.

## The privacy page must stay true

`pages/privacy.md` says what the sites keep and send. It was written
from the code on 30 December 2026: wwwad-core at `55b4e5f`, the seven
sites and the three bots. **A change to what any of them keeps, logs
or sends anywhere means a change here**, and the date at the top of
the page with it. The seven days it gives for logs is a setting on
the machine the sites run on, not anything in a repository.

## Running it

```
uv sync
uv run pytest -q
uv run flask --app app run --port 8790
```

Then open `http://127.0.0.1:8790/privacy.html`. Edit the Markdown and
reload.

## Putting it on a machine

On a machine that already runs a World-wide WAD site (so the `wwwad`
user and nginx's part are there), and with DNS and a certificate for
the name arranged as for any site:

```
sudo mkdir /opt/wwwad.gpjt.dev && sudo chown wwwad:wwwad /opt/wwwad.gpjt.dev
sudo -u wwwad -H bash -c "git clone https://github.com/gpjt/wwwad.gpjt.dev.git /opt/wwwad.gpjt.dev && cd /opt/wwwad.gpjt.dev && uv sync --no-dev"
sudo cp /opt/wwwad.gpjt.dev/deploy/wwwad-gpjt-dev.service /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now wwwad-gpjt-dev
sudo cp /opt/wwwad.gpjt.dev/deploy/nginx.conf /etc/nginx/wwwad/wwwad-gpjt-dev.conf
sudo nginx -t && sudo systemctl reload nginx
```

To see that it answers:

```
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8790/privacy.html
```

It should print `200`.

## Updating

A change to a page needs no restart:

```
sudo -u wwwad -H bash -c "cd /opt/wwwad.gpjt.dev && git pull"
```

A change to `app.py` or `pyproject.toml` does:

```
sudo -u wwwad -H bash -c "cd /opt/wwwad.gpjt.dev && git pull && uv sync --no-dev" && sudo systemctl restart wwwad-gpjt-dev
```
