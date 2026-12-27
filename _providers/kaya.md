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
  href: https://artifacts.apis.io/kaya/hosts/kaya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaya-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaya/vendors/kaya-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaya-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usekaya.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usekaya.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.usekaya.com/blog
- group: auth
  href: https://artifacts.apis.io/kaya/security/kaya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usekaya.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.usekaya.com/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Kaya is a London‑based startup marketing agency founded in 2021, backed by Y Combinator. It provides competitor ad intelligence tools that help businesses analyze rivals’ advertising strategies, improve ROI, and build data‑driven campaigns.
image: https://www.usekaya.com/_nuxt/launch-hero.ClMokupW.webp
layout: provider
modified: '2026-12-17'
name: Kaya
nav: Providers
network: true
overview: 'Kaya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Kaya''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 7.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kaya Domain Security
  slug: kaya-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kaya
tags:
- Company
website: https://www.usekaya.com/
---
