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
- group: other
  href: https://artifacts.apis.io/holiferm/hosts/holiferm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/holiferm-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://holiferm.com/wp-content/uploads/2026/04/Privacy-Notice-Cookies-Policy.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://holiferm.com/news
- group: start
  title: ''
  type: Login
  url: https://holiferm.com/login
- group: auth
  href: https://artifacts.apis.io/holiferm/security/holiferm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holiferm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://holiferm.com
coverage:
  checked: '2026-12-03'
  detail: Holiferm provides no public API documentation or machine‑readable contract, and attempts to locate OpenAPI specs on its API host returned absent.
  evidence:
  - status: 0
    url: https://api.holiferm.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Holiferm is a UK‑based biomanufacturing company that creates sustainable performance ingredients for personal care, home care, and agricultural applications. Leveraging advanced fermentation and natural surfactants, they aim to reduce CO₂ emissions by 1 gigaton by 2035 while delivering high‑quality, low‑impact formulations. Their platform partners with brands to develop eco‑friendly products, offering sample requests, safety data sheets, and custom formulation services.
layout: provider
modified: '2026-12-03'
name: Holiferm
nav: Providers
network: true
overview: Holiferm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biomanufacturing, Sustainable, Personal Care, Home Care, and Agriculture.
random_paper: 14
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/holiferm/holiferm-2026-12-08T214845.png
security:
- kind: domain-security
  name: Holiferm Domain Security
  slug: holiferm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: holiferm
tags:
- Biomanufacturing
- Sustainable
- Personal Care
- Home Care
- Agriculture
website: https://holiferm.com
---
