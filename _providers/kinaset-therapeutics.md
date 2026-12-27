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
  href: https://artifacts.apis.io/kinaset-therapeutics/security/kinaset-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinaset-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kinasettherapeutics.com/
- group: company
  title: ''
  type: News
  url: https://www.kinasettherapeutics.com/news
- group: company
  title: ''
  type: About
  url: https://www.kinasettherapeutics.com/about-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kinaset-tx/
- group: other
  title: Nasdaq Private Market secondary-market venue listing
  type: Profile
  url: https://www.nasdaqprivatemarket.com/
- group: agent
  href: https://artifacts.apis.io/kinaset-therapeutics/llms/kinaset-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kinaset-therapeutics-llms.txt
coverage:
  checked: '2026-08-23'
  detail: Kinaset Therapeutics is a clinical-stage inhaled-respiratory drug developer whose product is the frevecitinib (KN-002) pipeline, not software; its whole public surface is a 34-URL Squarespace marketing and investor-news site with no developer, API or docs route, no api/developer/docs subdomain (NXDOMAIN on all three), no GitHub organization and no first-party package on any registry, and its robots.txt additionally disallows every Squarespace JSON view and blocks the major AI crawlers by user agent.
  evidence:
  - status: 404
    url: https://www.kinasettherapeutics.com/openapi.json
  - status: 404
    url: https://www.kinasettherapeutics.com/swagger.json
  - status: 404
    url: https://www.kinasettherapeutics.com/api-docs
  - status: 404
    url: https://www.kinasettherapeutics.com/graphql
  - status: 404
    url: https://www.kinasettherapeutics.com/_api/mcp
  - status: 404
    url: https://www.kinasettherapeutics.com/.well-known/agent-card.json
  - status: 404
    url: https://www.kinasettherapeutics.com/.well-known/agent.json
  - status: 404
    url: https://www.kinasettherapeutics.com/.well-known/security.txt
  - status: 404
    url: https://www.kinasettherapeutics.com/llms.txt
  - status: 200
    url: https://www.kinasettherapeutics.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Kinaset Therapeutics, Inc. is a clinical-stage biopharmaceutical company based in Medfield, Massachusetts, founded in 2020 by Robert Clarke (CEO), Roger Heerman (COO) and Frazer Morgan (CDO) to develop novel inhaled therapeutics for severe respiratory disease. Its lead candidate, frevecitinib (KN-002), is a dry-powder inhaled pan-JAK inhibitor — potent and balanced across JAK1, JAK2, JAK3 and TYK2 — designed as a non-invasive anti-inflammatory add-on to standard of care for all severe asthma patients regardless of the underlying cause of inflammation, and explored in COPD. The company completed a Phase 1/1b program (NCT05006521), received FDA IND clearance, and in July 2026 dosed the first patient in the Phase 2b PANAIRAMA trial (NCT07532265) after closing a $103M oversubscribed Series B in January 2026 led by RA Capital Management and Forge Life Science Partners, with EQT Life Sciences, Vivo Capital, Schroders Capital, Willett Advisors, Pictet Alternative Advisors, Sixty Degree
  Capital, Atlas Venture, 5AM Ventures and Gimv participating on roughly $143M raised to date. Kinaset is a drug developer, not a software company: its product is a clinical pipeline, and it publishes no developer program, no public API, no SDKs, no webhooks and no machine-readable API contract. Its entire public surface is a 34-page Squarespace marketing and investor-news site whose robots.txt disallows every platform JSON view and blocks the major AI crawlers by user agent.'
image: https://images.squarespace-cdn.com/content/6074890838dd81772d76a539/a1b26a82-6ba5-42b8-a5b7-d9307544c035/Kinaset-share-social.png?content-type=image%2Fpng
layout: provider
modified: '2026-08-23'
name: Kinaset Therapeutics
nav: Providers
network: true
overview: 'Kinaset Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Clinical Stage.


  Kinaset Therapeutics'' developer surface includes product news and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.46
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kinaset-therapeutics/kinaset-therapeutics-2026-09-02T150050.png
security:
- kind: domain-security
  name: Kinaset Therapeutics Domain Security
  slug: kinaset-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kinaset-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Clinical Stage
- Drug Discovery
- Respiratory
- Asthma
- COPD
- Inhaled Therapeutics
- Healthcare
website: https://www.kinasettherapeutics.com/
---
