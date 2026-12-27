---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/ohalo-genetics/security/ohalo-genetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohalo-genetics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ohalo.com/
- group: company
  title: ''
  type: About
  url: https://www.ohalo.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.ohalo.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ohalogenetics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ohalo-genetics
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/ohalogenetics
coverage:
  checked: '2026-08-26'
  detail: Ohalo Genetics sells plant genetics — Boosted Breeding services, True Seed seedlings and proprietary potato, almond and strawberry varieties — and ohalo.com is a five-page Webflow marketing site with no /docs, /api, /developer, /llms.txt or sitemap, no api/app/docs/developer subdomain in DNS, and a 404 on every /.well-known/ path including a nonsense control path.
  evidence:
  - status: 200
    url: https://www.ohalo.com/
  - status: 404
    url: https://www.ohalo.com/docs
  - status: 404
    url: https://www.ohalo.com/openapi.json
  - status: 404
    url: https://www.ohalo.com/llms.txt
  - status: 404
    url: https://www.ohalo.com/.well-known/api-catalog
  - status: 404
    url: https://www.ohalo.com/.well-known/agent-card.json
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Ohalo Genetics is an American agricultural biotechnology company founded in 2019 and led by CEO David Friedberg, developing plant-breeding platforms and proprietary crop varieties. Its flagship Boosted Breeding technology — marketed as "2x + 2x = 4x" — alters the reproductive circuitry of parent plants so each parent passes its entire genome to the next generation rather than a random half, producing polyploid offspring that carry the full genetic contribution of both parents and, in early field trials, substantially higher yields. Ohalo pairs this with an Agile Breeding service and a True Seed program that ships uniform, disease-free seedlings directly to growers, with active programs in potato, almond (the FruitionOne self-fertile Nonpareil variety), strawberry and corn, delivered through partnerships such as the Allied Potato partnership and a strawberry consortium. The company sells plant genetics and breeding services to agricultural partners; it is not a software vendor
  and publishes no public developer program, API, SDK or machine-readable contract.
image: https://cdn.prod.website-files.com/671a849e68709c39225eaca5/67472bba15de91cf033f3a59_Ohalo-Logo.svg
layout: provider
modified: '2026-08-26'
name: Ohalo Genetics
nav: Providers
network: true
overview: 'Ohalo Genetics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Biotechnology, and Genetics.


  Ohalo Genetics'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.97
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ohalo-genetics/ohalo-genetics-2026-09-02T150831.png
security:
- kind: domain-security
  name: Ohalo Genetics Domain Security
  slug: ohalo-genetics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ohalo-genetics
tags:
- Company
- Agriculture
- AgTech
- Biotechnology
- Genetics
- Plant Breeding
- Seeds
- Food
website: https://www.ohalo.com/
---
