"""Render the advisory landing pages without changing the historical tools or portal."""
import json, re, html
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def render_advisory(site_url):
    site_url = site_url.rstrip("/")
    template = (ROOT / "advisory-template.html").read_text(encoding="utf-8")
    translations = json.loads((ROOT / "advisory-copy.json").read_text(encoding="utf-8"))
    config = json.loads((ROOT / "advisory-config.json").read_text(encoding="utf-8"))
    intake = json.loads((ROOT / "advisory-intake.json").read_text(encoding="utf-8"))
    signature = json.loads((ROOT / "signature-copy.json").read_text(encoding="utf-8"))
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
        values.update({f"S{i}":esc(s) for i,s in enumerate(signature[lang])})
        costs = [3500,5000,4500,3000,6500,22000]
        values["ATLAS_PROJECTS"] = "".join(f'<div class="atlas-project" data-atlas-project="{chr(65+i)}"><span>{chr(65+i)}</span><span>{esc(signature[lang][30+i])}</span><span class="project-cost">{costs[i]:,} € <b class="project-status">–</b></span></div>'.replace(",", " ") for i in range(6))
        result = re.sub(r"\{\{([A-Z0-9_]+)\}\}", lambda m: values[m[1]], template)
        if "{{" in result:
            raise ValueError("Unresolved advisory template placeholder")
        path = ROOT / "index.html" if root else ROOT / lang / "index.html"
        path.parent.mkdir(exist_ok=True)
        path.write_text(result, encoding="utf-8")
    return [site_url + "/blueprint-exemple.html"]

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--site-url", default="https://achraf-saidi.github.io/novalisai")
    args = parser.parse_args()
    render_advisory(args.site_url)
