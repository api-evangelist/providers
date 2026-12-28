"""roadmap#1352: every common[] url build-providers writes must be absolute.

Run: python3 scripts/test_artifact_urls.py   (exit 1 on any failure)
"""
import glob, importlib.util, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("bp", os.path.join(HERE, "build-providers.py"))
bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
fails = []

def check(name, got, want):
    if got != want:
        fails.append(f"{name}: got {got!r}, want {want!r}")

au = bp.artifact_url
check("relative", au("acme", "plans/acme-plans.yml"), "https://artifacts.apis.io/acme/plans/acme-plans.yml")
check("leading slash", au("acme", "/plans/x.yml"), "https://artifacts.apis.io/acme/plans/x.yml")
check("dot slash", au("acme", "./skills/_index.yml"), "https://artifacts.apis.io/acme/skills/_index.yml")
check("whitespace", au("acme", "  llms/x.txt \n"), "https://artifacts.apis.io/acme/llms/x.txt")
check("external untouched", au("acme", "https://docs.acme.com/api"), "https://docs.acme.com/api")
check("mailto untouched", au("acme", "mailto:dev@acme.com"), "mailto:dev@acme.com")
check("raw github rewrite", au("acme", "https://raw.githubusercontent.com/api-evangelist/acme/refs/heads/main/plans/x.yml"),
      "https://artifacts.apis.io/acme/plans/x.yml")
check("github blob rewrite", au("acme", "https://github.com/api-evangelist/acme/blob/main/rules/r.yml"),
      "https://artifacts.apis.io/acme/rules/r.yml")
check("other github untouched", au("acme", "https://github.com/acme/sdk"), "https://github.com/acme/sdk")
check("empty", au("acme", ""), "")

out = bp.trim({"slug": "acme", "name": "Acme", "common": [
    {"type": "PlansPricing", "url": "plans/acme.yml"}, {"type": "Documentation", "url": "https://acme.com/docs"},
    {"type": "Note"}, "not-a-dict"]})
check("trim rewrites relative", out["common"][0]["url"], "https://artifacts.apis.io/acme/plans/acme.yml")
check("trim keeps other keys", out["common"][0]["type"], "PlansPricing")
check("trim leaves external", out["common"][1]["url"], "https://acme.com/docs")
check("trim leaves url-less entry", out["common"][2], {"type": "Note"})
check("trim leaves non-dict", out["common"][3], "not-a-dict")

# Property over the real catalog: a 120-page sample of what the builder reads has no relative url left.
pages = sorted(glob.glob(os.path.join(bp.APISIO, "*.md")))
if pages:
    random.seed(1352)
    rel = 0
    for p in random.sample(pages, min(120, len(pages))):
        fm = bp.read_frontmatter(p) or {}
        for c in bp.trim(fm).get("common") or []:
            u = (c or {}).get("url") if isinstance(c, dict) else None
            if u and not (u.startswith("//") or bp._URL_SCHEME_RE.match(u)):
                rel += 1
    check("120-page sample: relative urls", rel, 0)

print("\n".join(fails) or "ok: all artifact-url checks pass")
sys.exit(1 if fails else 0)
