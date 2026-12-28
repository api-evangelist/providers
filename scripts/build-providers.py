#!/usr/bin/env python3
"""
Build the API Evangelist provider detail pages.

Reintroduces a first-class, NARRATIVE detail page for every provider in the
API Evangelist network at providers.apievangelist.com/providers/<slug>/.

Every provider on the network gets a page. The heavy derivation work — parsing
each provider's OpenAPI/AsyncAPI/GraphQL/scopes/security/etc. into the artifact
lists, the Kin Score, agent readiness, and the access model — already happens in
the apis.io build (api-search/providers/_providers/<slug>.md). Rather than
re-derive any of it, this script REUSES that data: it reads each apis.io
provider file, trims it to the fields the narrative page needs (dropping the
large source_yaml blob, the per-spec api_specs list, and the subway map), and
writes a lightweight collection document into this repo's _providers/.

Providers that exist in all/* but have not yet been picked up by the apis.io
build (a couple hundred, mostly VC firms) get a minimal page built straight from
their all/<slug>/apis.yml so the coverage is complete — "loop through all/* and
make sure every provider is represented."

It also writes _data/papers.json (the API Evangelist white-paper catalogue, for
the random paper feature in the right sidebar) and stamps a deterministic
`random_paper` onto every provider so each page features one, varying by slug.

Sources
  - ../../all/*/apis.yml                              : the canonical provider list
  - ../../api-search/providers/_providers/<slug>.md   : derived artifact + score data
  - ../../papers/_papers/*.md                         : white-paper catalogue

Output
  - _providers/<slug>.md         : one narrative provider page per provider
  - _data/papers.json            : white-paper catalogue for the sidebar feature

Idempotent and re-runnable. Pass --limit N to build only the first N (for a
quick local render check).
"""
import argparse
import glob
import json
import os
import sys
import re
import shutil

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(SITE))
ALL = os.path.join(ROOT, "all")
APISIO = os.path.join(ROOT, "api-search", "providers", "_providers")
PAPERS = os.path.join(ROOT, "api-evangelist", "papers", "_papers")
OUT = os.path.join(SITE, "_providers")
DATA = os.path.join(SITE, "_data")
DELISTED_YML = os.path.join(ROOT, "api-search", "network", "_data", "delisted.yml")

# Fields carried from the apis.io provider file onto the API Evangelist page.
# Everything the narrative + artifact cards + sidebar need, and nothing heavy:
# source_yaml (the biggest field by far), api_specs (a per-spec duplicate of
# `apis`), subway_map, and the source_* pointers are deliberately dropped.
KEEP = [
    # identity
    "name", "slug", "description", "overview", "website", "image", "screenshot",
    "tags", "api_count", "created", "modified", "deprecated", "deprecated_note",
    # rating
    "score", "agent_readiness", "access_model",
    # artifact collections (each is a list the page renders as cards)
    "apis", "arazzos", "asyncapis", "collections", "examples", "features",
    "finops", "graphqls", "json_schemas", "json_structures", "jsonld",
    "plans", "rate_limits", "rules", "scopes", "security", "skills",
    "solutions", "use_cases", "integrations", "agentic_access",
    "mcp_servers", "skill_count", "press", "crds", "common",
    # why a thin profile is thin (all/<slug>/apis.yml x-coverage)
    "coverage",
]

# x-coverage states that may be shown publicly. `blocked` is a statement about OUR
# probe, not about the provider — it is a retry marker and must never be published as
# though it described the company. See all/0-working/coverage-vocab.yml.
PUBLIC_COVERAGE_STATES = {"none", "gated", "unreadable"}

# The artifact collections, in the order the page tells the story. Each entry:
# (frontmatter_key, human label) — used to compute which specs a provider has
# for the intro narrative and the "artifacts" count.
ARTIFACT_KEYS = [
    ("apis", "APIs"), ("collections", "collections"), ("arazzos", "Arazzo workflows"),
    ("mcp_servers", "MCP servers"), ("skills", "agent skills"), ("graphqls", "GraphQL schemas"),
    ("plans", "pricing plans"), ("rate_limits", "rate limits"), ("finops", "FinOps profiles"),
    ("features", "features"), ("asyncapis", "event specifications"), ("jsonld", "semantic vocabularies"),
    ("rules", "Spectral rulesets"), ("json_schemas", "JSON Schema definitions"),
    ("json_structures", "JSON Structure definitions"), ("examples", "examples"),
    ("security", "security signals"), ("scopes", "OAuth scope sets"),
    ("agentic_access", "agentic-access contracts"), ("use_cases", "use cases"),
    ("integrations", "integrations"), ("solutions", "solutions"),
]


def delisted_slugs():
    """Slugs a company has asked us to remove — never list these, ever.

    See network/_data/delisted.yml, the network-wide takedown registry. A
    delisted provider keeps a bare repo under all/<slug>/, so any scan of
    all/* must exclude it explicitly rather than rely on which artifacts the
    takedown happened to delete.
    """
    if not os.path.isfile(DELISTED_YML):
        print("WARNING: %s not found — delisting guard is INACTIVE" % DELISTED_YML)
        return set()
    with open(DELISTED_YML, "r", encoding="utf-8") as fh:
        doc = yaml.safe_load(fh) or []
    rows = doc if isinstance(doc, list) else doc.get("delisted", doc.get("providers", []))
    return {r["slug"] for r in rows if isinstance(r, dict) and r.get("slug")}


def prospect_slugs():
    """Companies profiled PRIVATELY, at their own pre-submission request — never publish.

    A prospect is the inverse of a delisting: enrichment and scoring deliberately RUN on
    it (it lives in all/<slug>/ with a full apis.yml), and lib_prospects states the contract
    plainly — "every publish surface must skip it". This builder is a publish surface and
    did not, so Videri — which asked for a private score report before deciding whether to
    be listed at all — had a live provider page here from the day it was profiled.

    Read the network registry rather than a local copy, so this agrees with build.py,
    build-index.mjs and score.rb by construction.
    """
    scripts = os.path.join(ROOT, "api-search", "network", "scripts")
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    try:
        import lib_prospects
        return set(lib_prospects.active_prospect_slugs())
    except Exception as exc:  # noqa: BLE001
        print("WARNING: prospect guard INACTIVE (%s) — a private evaluation may publish" % exc)
        return set()


def read_frontmatter(path):
    """Return the YAML front matter of a Jekyll doc as a dict (or None).

    The apis.io provider files carry `source_yaml`, a double-quoted scalar
    holding the provider's whole raw apis.yml. YAML wraps long quoted scalars
    across physical lines, so a bare `---` can and does land INSIDE that value.
    Splitting on the first `---` therefore cuts mid-scalar, YAML raises, and the
    caller silently falls back to a minimal page with no score or agent_readiness
    — which is how 975 providers (Stripe among them) lost their Kin Score panels.

    So: walk every candidate closing delimiter and take the first that actually
    parses into a mapping.
    """
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return None
    if not text.startswith("---\n"):
        return None
    for match in re.finditer(r"^---[ \t]*$", text[4:], re.MULTILINE):
        block = text[4:4 + match.start()]
        try:
            data = yaml.safe_load(block)
        except yaml.YAMLError:
            continue
        if isinstance(data, dict):
            return data
    return None


def load_papers():
    """The catalogue behind the random-paper sidebar feature.

    Papers only. The reports line was retired on 2026-08-21 and
    reports.apievangelist.com was taken down, so a report entry here would
    put a dead host in the sidebar of every provider page. Entries still
    carry an absolute `url` and `cover`, and the template links what it is
    given rather than guessing.
    """
    out = []
    for base, src, kind in (
        ("https://papers.apievangelist.com/papers", PAPERS, "paper"),
    ):
        if not src or not os.path.isdir(src):
            continue
        host = base.rsplit("/", 1)[0]
        for path in sorted(glob.glob(os.path.join(src, "*.md"))):
            fm = read_frontmatter(path)
            if not fm or not fm.get("slug"):
                continue
            if fm.get("published") is False:
                continue          # withdrawn — keep the slug on record, off the site
            cover = fm.get("cover") or "/assets/covers/%s.png" % fm["slug"]
            if cover.startswith("/"):
                cover = host + cover
            out.append({
                "slug": fm["slug"],
                "kind": kind,
                "url": "%s/%s/" % (base, fm["slug"]),
                "title": fm.get("title", fm["slug"]),
                "tagline": (fm.get("tagline") or fm.get("summary") or "").strip(),
                "area": fm.get("area", "White Paper"),
                "price": str(fm.get("price", "")).replace(".00", ""),
                "cover": cover,
            })
    seen, deduped = set(), []
    for e in out:
        if e["slug"] in seen:
            continue
        seen.add(e["slug"])
        deduped.append(e)
    return sorted(deduped, key=lambda e: e["slug"])


def artifact_summary(fm):
    """List of 'N label' phrases for the collections a provider actually has."""
    phrases = []
    total = 0
    for key, label in ARTIFACT_KEYS:
        val = fm.get(key)
        n = len(val) if isinstance(val, list) else 0
        if n:
            total += n
            phrases.append((n, label))
    return phrases, total


# Mirrors api-search/network/scripts/build.py (_URL_SCHEME_RE, _RAW_GH, _resolve_repo_url) so both
# sites resolve a common[] url to the same address.
_URL_SCHEME_RE = re.compile(r"^[a-z][a-z0-9+.\-]*:", re.I)
_RAW_GH = re.compile(r"https?://(?:raw\.githubusercontent\.com/api-evangelist/([A-Za-z0-9._-]+)/(?:refs/heads/)?main/"
                     r"|github\.com/api-evangelist/([A-Za-z0-9._-]+)/(?:blob|raw)/main/)(.+)$")


def artifact_url(slug, u):
    """An apis.yml url as a page can link it (roadmap#1352).

    common[] entries carry repository-relative paths (plans/<slug>-plans-pricing.yml). Printed
    as-is they resolve under /providers/<slug>/ and 404; the file is served by the profile store
    at https://artifacts.apis.io/<slug>/<path>, as apis.io links it. Raw-GitHub URLs into the
    provider's own repo were emptied by the 2026-10-26 S3 move and get the same rewrite. Any
    other absolute URL (the provider's docs, status page, ...) is returned untouched.
    """
    v = str(u or "").strip()
    if not v or v.startswith("#"):
        return v
    if v.startswith("//") or _URL_SCHEME_RE.match(v):
        m = _RAW_GH.match(v)
        return f"https://artifacts.apis.io/{m.group(1) or m.group(2)}/{m.group(3)}" if m else v
    path = v.lstrip("/")
    while path.startswith("./"):
        path = path[2:]
    return f"https://artifacts.apis.io/{slug}/{path}"


def trim(fm):
    """Keep only the fields the narrative page needs."""
    out = {}
    for k in KEEP:
        if k in fm and fm[k] not in (None, "", [], {}):
            out[k] = fm[k]
    slug = out.get("slug")
    if slug and isinstance(out.get("common"), list):
        out["common"] = [dict(c, url=artifact_url(slug, c.get("url"))) if isinstance(c, dict) and c.get("url") else c
                         for c in out["common"]]
    return out


def minimal_from_all(slug):
    """Fallback page data from all/<slug>/apis.yml for providers the apis.io
    build has not yet picked up."""
    # A bare page from the slug alone — the last-resort stub so a provider whose
    # apis.yml won't parse still gets a page rather than a 404.
    stub = {"name": slug.replace("-", " ").title(), "slug": slug}
    path = os.path.join(ALL, slug, "apis.yml")
    try:
        with open(path, encoding="utf-8") as fh:
            doc = yaml.safe_load(fh)
    except (OSError, yaml.YAMLError):
        return stub
    if not isinstance(doc, dict):
        return stub
    apis = doc.get("apis") or []
    out = {
        "name": doc.get("name", slug),
        "slug": slug,
        "description": doc.get("description", ""),
        "tags": doc.get("tags") or [],
        "image": doc.get("image"),
        "created": doc.get("created"),
        "modified": doc.get("modified"),
        "api_count": len(apis) if isinstance(apis, list) else 0,
    }
    am = doc.get("accessModel")
    if isinstance(am, dict):
        out["access_model"] = am
    return {k: v for k, v in out.items() if v not in (None, "", [], {})}


def read_coverage(slug):
    """Read the x-coverage block from all/<slug>/apis.yml — WHY this profile is thin.

    Returns None unless the block is present, well-formed, and in a state we may
    publish. A `blocked` state describes our own failed probe, so it is deliberately
    dropped here rather than rendered as a fact about the provider.
    """
    path = os.path.join(ALL, slug, "apis.yml")
    try:
        with open(path, encoding="utf-8") as fh:
            doc = yaml.safe_load(fh)
    except (OSError, yaml.YAMLError):
        return None
    if not isinstance(doc, dict):
        return None
    cov = doc.get("x-coverage")
    if not isinstance(cov, dict):
        return None
    if cov.get("state") not in PUBLIC_COVERAGE_STATES:
        return None
    if not cov.get("reason") or not cov.get("detail"):
        return None
    out = {k: cov[k] for k in ("state", "reason", "detail", "checked", "migrated") if cov.get(k)}
    ev = [e for e in (cov.get("evidence") or []) if isinstance(e, dict) and e.get("url")]
    if ev:
        out["evidence"] = ev
    return out


def dump(slug, data, papers_len, paper_index=None):
    """Write _providers/<slug>.md with trimmed front matter + narrative body seed."""
    data["layout"] = "provider"
    data["nav"] = "Providers"
    data["network"] = True
    # Deterministic per-provider paper pick — varies by slug, stable across runs.
    # There used to be an exception here: a provider with its own Profile Report
    # (insights-<slug>) featured that instead of a rotating pick. The reports line
    # was retired on 2026-08-21, so there is nothing per-provider left to pin and
    # every page gets the rotating pick.
    if papers_len:
        data["random_paper"] = sum(ord(c) for c in slug) % papers_len
        data.pop("paper_is_own", None)
    phrases, total = artifact_summary(data)
    data["artifact_total"] = total
    cov = read_coverage(slug)
    if cov:
        data["coverage"] = cov
    else:
        data.pop("coverage", None)
    body = ""  # the layout renders everything from front matter
    with open(os.path.join(OUT, slug + ".md"), "w", encoding="utf-8") as fh:
        fh.write("---\n")
        yaml.safe_dump(data, fh, sort_keys=True, allow_unicode=True, default_flow_style=False, width=1000)
        fh.write("---\n")
        fh.write(body)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="build only the first N providers")
    ap.add_argument("--only", help="comma-separated slugs to build")
    args = ap.parse_args()

    os.makedirs(OUT, exist_ok=True)
    os.makedirs(DATA, exist_ok=True)

    # Mirror the resource-group taxonomy from the apis.io build so the Resources
    # section groups the same way it does there.
    rg_src = os.path.join(ROOT, "api-search", "providers", "_data", "resource_groups.yml")
    if os.path.isfile(rg_src):
        shutil.copyfile(rg_src, os.path.join(DATA, "resource_groups.yml"))

    papers = load_papers()
    paper_index = {p["slug"]: i for i, p in enumerate(papers)}
    with open(os.path.join(DATA, "papers.json"), "w", encoding="utf-8") as fh:
        json.dump(papers, fh, ensure_ascii=False, indent=2)
    print("papers.json: %d entries (%d papers, %d reports)"
          % (len(papers),
             sum(1 for p in papers if p["kind"] == "paper"),
             sum(1 for p in papers if p["kind"] == "report")))

    slugs = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(ALL, "*", "apis.yml")))
    delisted = delisted_slugs() | prospect_slugs()
    if delisted:
        blocked = [s for s in slugs if s in delisted]
        if blocked:
            print("delisted/prospect, excluded: %d (%s)" % (len(blocked), ", ".join(blocked)))
        slugs = [s for s in slugs if s not in delisted]

        # Skipping the write is not enough. A provider delisted AFTER their page
        # was generated keeps a live page at /providers/<slug>/ forever, because
        # nothing here prunes. That is a takedown obligation quietly going unmet,
        # so remove the page every run rather than trusting someone to notice.
        pruned = []
        for slug in sorted(delisted):
            stale = os.path.join(OUT, "%s.md" % slug)
            if os.path.isfile(stale):
                os.remove(stale)
                pruned.append(slug)
        if pruned:
            print("delisted/prospect, page pruned: %d (%s)" % (len(pruned), ", ".join(pruned)))
    if args.only:
        want = set(args.only.split(","))
        slugs = [s for s in slugs if s in want]
    if args.limit:
        slugs = slugs[:args.limit]

    reused = minimal = skipped = 0
    for i, slug in enumerate(slugs):
        apisio_path = os.path.join(APISIO, slug + ".md")
        fm = read_frontmatter(apisio_path)
        if fm:
            data = trim(fm)
            data["slug"] = slug
            if not data.get("name"):
                data["name"] = slug
            reused += 1
        else:
            data = minimal_from_all(slug)
            if not data:
                skipped += 1
                continue
            minimal += 1
        dump(slug, data, len(papers), paper_index)
        if (i + 1) % 2000 == 0:
            print("  ... %d/%d" % (i + 1, len(slugs)))

    print("providers written: %d (reused apis.io: %d, minimal from all/: %d, skipped: %d)"
          % (reused + minimal, reused, minimal, skipped))
    write_tombstones(prune_loops=not (args.only or args.limit))


RETIRED_YML = os.path.join(ROOT, "api-search", "network", "_data", "retired.yml")


def write_tombstones(prune_loops=False):
    """Replace pages for retired slugs with a redirect stub.

    This build does NOT prune: a provider retired out of all/* keeps its page here forever,
    because nothing ever removes it. On 2026-08-07 that was 22 pages still serving full
    profiles for companies that had been merged into a survivor on the apis.io side —
    active-campaign, nine GraphQL tooling repos consolidated into the-guild-dev,
    wundergraph-cloud, verizon-communications and others.

    The mapping is NOT re-derived here. api-search/network/_data/retired.yml is the decision
    of record, made when the slug was retired, and guessing a second time gets it wrong: a
    plausible-looking `envelop` -> `envelop-risk` is an insurance company, while the real
    answer is the-guild-dev. Read the map; never infer it.

    Idempotent, and re-run on every build, so a retirement cannot decay back into a stale
    profile page.

    A row merged into ITSELF is not a retirement of the company (roadmap#1088). retired.yml holds
    thousands of them: autotombstone_drops.py writes one when a live provider's API pages move,
    and its target is correct on apis.io, where /providers/<slug>/ is a separate real page. Here
    that path IS this page, so the stub refreshed to itself forever and the profile never opened.
    Such a row writes nothing, and the page dump() wrote stands. A delisted self-row stays gone:
    main() prunes that page and nothing here writes it back.

    A loop left by an earlier build, for a slug dump() did not rewrite, is removed on a full run,
    because a 404 is honest and a page that never opens is not.
    """
    if not os.path.isfile(RETIRED_YML):
        print("tombstones:   skipped (no retired.yml at %s)" % RETIRED_YML)
        return
    try:
        with open(RETIRED_YML, encoding="utf-8") as fh:
            entries = yaml.safe_load(fh) or []
    except Exception as exc:
        print("tombstones:   skipped (%s)" % exc)
        return

    written = 0
    restored = 0
    orphaned = []
    self_rows = set()
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        slug, survivor = entry.get("slug"), entry.get("merged_into")
        if not slug or not survivor:
            continue
        # YAML TYPES THE VALUE, NOT THE FIELD, and one row is `slug: 21` -- which parses as
        # the int 21, not "21". So self_rows ended up a set of 3,591 strings with a single int
        # in it, and `sorted(self_rows)` below raised
        #   TypeError: '<' not supported between instances of 'int' and 'str'
        # That crashed write_tombstones() on EVERY build since the prune shipped (roadmap#1088,
        # 2026-11-02) -- after the redirects were written but before the prune ran -- which is
        # the whole reason 3,591 self-redirect loops stayed live on the site for five weeks.
        # The crash was invisible because the phase prints its "retired slug(s) redirected"
        # line first and the traceback went to a log nobody read.
        #
        # COERCE BOTH, never just one: `str(slug) == survivor` is False for that row, so
        # coercing only the slug would reclassify it as a real retirement and write it a
        # tombstone pointing at /providers/21/ -- its own URL. That turns the bug into a new
        # instance of the bug.
        slug, survivor = str(slug), str(survivor)
        if slug == survivor:
            self_rows.add(slug)
            continue
        # WRITTEN WHETHER OR NOT A PAGE IS THERE TO REPLACE (roadmap#216).
        #
        # This used to skip a slug with no page, on the reasonable-sounding grounds that there
        # was nothing to tombstone. But the prune above deletes pages for slugs the catalog no
        # longer carries, and it runs FIRST — so a slug dropped and retired in the SAME cycle
        # had its page removed and then found no file to rewrite. No page, no redirect, a live
        # URL returning 404, and the tombstone count never moved because the other 349 were
        # rewritten correctly every build.
        #
        # Writing unconditionally also repairs history: any tombstone lost to an earlier run of
        # this bug is restored on the next build rather than needing to be hand-written, which
        # is how `mac-address-vendor-lookup` was fixed on 2026-08-30.
        #
        # The SURVIVOR check stays, and is the one that was always doing real work: a redirect
        # into a page that does not exist turns one 404 into two and loses the reason.
        page = os.path.join(OUT, "%s.md" % slug)
        if not os.path.isfile(os.path.join(OUT, "%s.md" % survivor)):
            orphaned.append("%s -> %s" % (slug, survivor))
            continue
        existed = os.path.isfile(page)
        with open(page, "w", encoding="utf-8") as fh:
            fh.write(
                "---\n"
                "layout: redirect\n"
                "title: Moved to %s\n"
                "redirect_to: /providers/%s/\n"
                "sitemap: false\n"
                "# Generated by write_tombstones() from api-search/network/_data/retired.yml.\n"
                "# %s was merged into %s; do not hand-edit.\n"
                "---\n" % (survivor, survivor, slug, survivor)
            )
        written += 1
        if not existed:
            restored += 1
    # `restored` is the number this issue is about: tombstones that did not exist before this
    # run. A nonzero count on a normal build means a same-cycle retirement was caught, which is
    # the case that used to 404 silently.
    print("tombstones:   %d retired slug(s) redirected (%d newly written)" % (written, restored))
    # A SELF-MERGED ROW WITH NO LOCAL SOURCE IS SENT TO apis.io, NOT DELETED AND NOT LOOPED.
    #
    # Nearly every self-merged row is fine: the provider is live, dump() wrote it a real page,
    # and that page stands. The exceptions are slugs with no all/<slug>/apis.yml -- this site
    # has nothing to build a page FROM, so dump() skips them and all that is left is the
    # previous build's stub, whose `redirect_to: /providers/<slug>/` is its own URL. Those
    # refreshed forever (3,591 of them did, for five weeks).
    #
    # Deleting them 404s a provider that is demonstrably still published, and it trips the
    # deploy gate's deleted-page check -- correctly, because a live page would be coming off
    # the site with no registry entry to explain it. The record is not gone, though: it is on
    # apis.io, which is the canonical catalog and where this site's own pages are derived
    # from. So point there, absolutely and cross-host, which is the question
    # ae-provider-tombstones-self-redirect left open: qualify the target to the apis.io host
    # rather than emitting an apis.io-relative path onto this domain.
    #
    # DELISTED AND PROSPECT SLUGS STAY GONE. main() deletes their pages on purpose, and a
    # redirect is still publishing a record about a company that asked to be removed -- so
    # they are skipped here, never rewritten. That ordering matters: this function runs after
    # main()'s prune, so without this guard it would resurrect every takedown as a redirect.
    blocked = delisted_slugs() | prospect_slugs()
    rehomed, held = [], []
    for slug in sorted(self_rows):
        page = os.path.join(OUT, "%s.md" % slug)
        if os.path.isfile(page):
            with open(page, encoding="utf-8") as fh:
                if "redirect_to: /providers/%s/\n" % slug not in fh.read(300):
                    continue          # dump() wrote a real page over the stub; it stands
        # Either there is no page at all, or the only page is a stub pointing at itself.
        if slug in blocked:
            held.append(slug)
            if os.path.isfile(page) and prune_loops:
                os.remove(page)
            continue
        with open(page, "w", encoding="utf-8") as fh:
            fh.write(
                "---\n"
                "layout: redirect\n"
                "title: Moved to apis.io\n"
                "redirect_to: https://apis.io/providers/%s/\n"
                "sitemap: false\n"
                "# Generated by write_tombstones() from api-search/network/_data/retired.yml.\n"
                "# %s is live but has no all/%s/apis.yml for this site to build a page from,\n"
                "# so its record is served by apis.io; do not hand-edit.\n"
                "---\n" % (slug, slug, slug)
            )
        rehomed.append(slug)
    print("tombstones:   %d self-merged row(s) kept as live pages, %d with no local source "
          "sent to apis.io%s"
          % (len(self_rows) - len(rehomed) - len(held), len(rehomed),
             ", %d delisted/prospect held gone" % len(held) if held else ""))
    if rehomed:
        print("tombstones:   -> %s" % ", ".join(rehomed[:8]) + (" …" if len(rehomed) > 8 else ""))
    if orphaned:
        print("tombstones:   %d skipped — survivor has no page: %s"
              % (len(orphaned), ", ".join(orphaned[:5]) + (" …" if len(orphaned) > 5 else "")))


if __name__ == "__main__":
    main()
