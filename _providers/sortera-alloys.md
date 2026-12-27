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
  href: https://artifacts.apis.io/sortera-alloys/security/sortera-alloys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sortera-alloys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sorteratechnologies.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sorteratechnologies.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.sorteratechnologies.com/contact/
- group: company
  title: ''
  type: News
  url: https://www.sorteratechnologies.com/news-press/
- group: company
  title: ''
  type: Careers
  url: https://www.sorteratechnologies.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sorteratech
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/sortera-alloys_stock/
coverage:
  checked: '2026-08-05'
  detail: Sortera sells sorted aluminum scrap rather than software - its AI runs inside its own sortation lines - and the published sitemap.xml enumerates only marketing, team, careers and press pages, with /developers, /api and /docs returning 404 and no api., docs. or developer. subdomain resolving in DNS.
  evidence:
  - status: 200
    url: https://www.sorteratechnologies.com/sitemap.xml
  - status: 404
    url: https://www.sorteratechnologies.com/developers
  - status: 404
    url: https://www.sorteratechnologies.com/api
  - status: 404
    url: https://www.sorteratechnologies.com/docs
  - status: 404
    url: https://www.sorteratechnologies.com/openapi.json
  - status: 404
    url: https://www.sorteratechnologies.com/llms.txt
  - status: 404
    url: https://www.sorteratechnologies.com/.well-known/agent-card.json
  - status: 404
    url: https://www.sorteratechnologies.com/.well-known/agent.json
  - status: 404
    url: https://www.sorteratechnologies.com/.well-known/security.txt
  - status: 0
    url: https://api.sorteratechnologies.com/
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Sortera Technologies (formerly Sortera Alloys) is an AI-driven metals recycling company founded in 2020 and headquartered in Markle / Fort Wayne, Indiana. It combines sensor fusion (XRF plus optical), machine-learning image and data analytics, and an advanced high-throughput scrap feeder to sort end-of-life scrap by metal type and alloy composition, upgrading feedstock streams and removing contaminants at industrial scale. From a 200,000 square foot sortation facility opened in 2023 the company produces specification aluminum scrap across cast, extrusion and sheet fractions - including 380, 356, 319 and wrought grades such as 3105 - and sells it back into domestic manufacturing. Its stated vision is 100% reuse of metals recovered from end-of-life products. The artificial intelligence runs inside Sortera's own sorting lines as an in-house platform; the product sold is recycled metal, not software, and the company publishes no public API, SDK, developer portal or machine-readable
  specification.
image: https://sortera.wpengine.com/wp-content/uploads/2022/07/Screen-Shot-2022-07-07-at-10.01.57-AM.png
layout: provider
modified: '2026-08-05'
name: Sortera Technologies
nav: Providers
network: true
overview: 'Sortera Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recycling, Metals, Manufacturing, and Artificial Intelligence.


  Sortera Technologies'' developer surface includes product news and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.26
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sortera-alloys/sortera-alloys-2026-09-02T160237.png
security:
- kind: domain-security
  name: Sortera Technologies Domain Security
  slug: sortera-alloys-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sortera-alloys
tags:
- Company
- Recycling
- Metals
- Manufacturing
- Artificial Intelligence
- Circular Economy
- Industrial
- Sustainability
website: https://www.sorteratechnologies.com/
---
