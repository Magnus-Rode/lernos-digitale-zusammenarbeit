"""mkdocs-Hook, nur für die Vorschau des Branches "entwurf".

Kennzeichnet jede Seite als Entwurf, sperrt sie für Suchmaschinen, schaltet die
Kommentare ab und lässt den Stift auf den Branch "entwurf" zeigen.
"""
import os

REPO = os.environ["GITHUB_REPOSITORY"]
BESITZ, NAME = REPO.split("/")
BASIS = f"https://{BESITZ.lower()}.github.io/{NAME}"
HINWEIS = {
    "de": "Entwurf – noch nicht veröffentlicht",
    "en": "Draft – not yet published",
}


def on_config(config):
    sprache = config.theme["language"]
    config.site_url = f"{BASIS}/{sprache}/"
    config.repo_url = f"https://github.com/{REPO}"
    config.repo_name = REPO
    config.edit_uri = f"edit/entwurf/{sprache}/src/"
    config.extra["giscus"] = False
    for eintrag in config.extra.get("alternate", []):
        eintrag["link"] = f"{BASIS}/{eintrag['lang']}/"
    return config


def on_post_page(output, page, config):
    text = HINWEIS.get(config.theme["language"], HINWEIS["en"])
    balken = (
        '<div style="background:#b00020;color:#fff;text-align:center;'
        f'padding:.4rem;font-size:.7rem;font-weight:700">{text}</div>'
    )
    output = output.replace("<head>", '<head><meta name="robots" content="noindex">', 1)
    return output.replace('<header class="md-header', balken + '<header class="md-header', 1)
