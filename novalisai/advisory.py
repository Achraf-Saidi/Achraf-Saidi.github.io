"""Render the advisory landing pages without changing the historical tools or portal."""
import json, re, html, math
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def render_advisory(site_url):
    site_url = site_url.rstrip("/")
    template = (ROOT / "advisory-template.html").read_text(encoding="utf-8")
    translations = json.loads((ROOT / "advisory-copy.json").read_text(encoding="utf-8"))
    config = json.loads((ROOT / "advisory-config.json").read_text(encoding="utf-8"))
    intake = json.loads((ROOT / "advisory-intake.json").read_text(encoding="utf-8"))
    studio = json.loads((ROOT / "studio-copy.json").read_text(encoding="utf-8"))
    def art_paths(cx, cy, scale, count):
        paths = []
        for i in range(count):
            points = []
            phase = i / count * 2 * math.pi
            for j in range(201):
                t = j / 200 * 2 * math.pi
                x = cx + scale * (0.74 * math.sin(t + phase) + 0.26 * math.sin(3*t-phase))
                y = cy + scale * (0.74 * math.cos(2*t+phase) + 0.26 * math.cos(t-phase))
                points.append(f"{x:.2f} {y:.2f}")
            paths.append('<path d="M' + "L".join(points) + 'Z" opacity=".65"/>')
        return "".join(paths)
    for lang in translations:
        if len(translations[lang]) != len(translations["fr"]):
            raise ValueError(f"Incomplete translation: {lang}")
    def esc(s):
        return html.escape(str(s), quote=True)
    for lang, root in [(l, False) for l in translations] + [("fr", True)]:
        prefix = "" if root else "../"
        canonical = site_url + "/" + ("" if root else lang + "/")
        locale, description, hours, nav, foot, report, note = config[lang]
        alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{esc(site_url)}/{l}/">' for l in translations)
        alternates += f'<link rel="alternate" hreflang="x-default" href="{esc(site_url)}/">'
        links = "".join(f'<a href="{prefix}{l}/" lang="{l}" hreflang="{l}"' + (' aria-current="page"' if l == lang else '') + f'>{l.upper()}</a>' for l in translations)
        values = {f"T{i}":esc(s) for i,s in enumerate(translations[lang])}
        values.update(LANG=lang, PREFIX=prefix, LOCALE=locale, DESCRIPTION=esc(description), HOURS_LABEL=esc(hours), NAVLABEL=esc(nav), FOOTLABEL=esc(foot), REPORT_LINK=esc(report), REPORT_NOTE=esc(note), TITLE=esc(translations[lang][0]), CANONICAL=esc(canonical), ALTERNATES=alternates, LANG_LINKS=links)
        form = intake[lang]["form"].replace("__PREFIX__", prefix)
        client_data = {"premium": intake[lang]["premium"], "runtime_config": prefix + "runtime-config.json", "tracking_path": prefix + lang + "/suivi/"}
        values.update(INTAKE=form, INTAKE_DATA=json.dumps(client_data, ensure_ascii=False).replace("<", "\\u003c"), TRACK_LINK=esc(intake[lang]["track"]))
        values.update({f"U{i}":esc(s) for i,s in enumerate(studio[lang])})
        values.update(ART_PATHS=art_paths(320,295,205,27), FOLIO_PATHS=art_paths(110,85,72,16))
        result = re.sub(r"\{\{([A-Z0-9_]+)\}\}", lambda m: values[m[1]], template)
        if "{{" in result:
            raise ValueError("Unresolved advisory template placeholder")
        path = ROOT / "index.html" if root else ROOT / lang / "index.html"
        path.parent.mkdir(exist_ok=True)
        path.write_text(result, encoding="utf-8")
    return [site_url + "/blueprint-exemple.html", site_url + "/atlas.html"]

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--site-url", default="https://achraf-saidi.github.io/novalisai")
    args = parser.parse_args()
    render_advisory(args.site_url)
