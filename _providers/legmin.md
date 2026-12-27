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
api_count: 1
apis:
- description: API reference for Legmin's agricultural robotics platform.
  name: Legmin API
  slug: legmin-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/legmin/hosts/legmin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/legmin-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legmin.co.jp/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://legmin.co.jp/news/
- group: start
  title: ''
  type: Login
  url: https://app.legmin.co.jp/login
- group: auth
  href: https://artifacts.apis.io/legmin/security/legmin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legmin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://legmin.co.jp/
coverage:
  checked: '2026-12-05'
  detail: Legmin's documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://legmin.co.jp/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Legmin Inc. is an agri‑tech venture based in Japan that develops agricultural support solutions, including pesticide‑spraying robots and labor‑stabilizing services. The company focuses on innovative robotics, AI‑driven farm management, and providing stable workforce solutions to the agricultural sector, aiming to enhance productivity and sustainability across farms.
image: https://legmin.co.jp/wp/wp-content/themes/legmin-theme-v3/assets/img/common/ogp.jpg
layout: provider
modified: '2026-12-05'
name: Legmin
nav: Providers
network: true
overview: Legmin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Robotics, Artificial Intelligence, AgTech, and Japan.
random_paper: 36
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 15.1
      score: 4.7
      weight: 0.15
    base: 9.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legmin/legmin-2026-12-08T224350.png
security:
- kind: domain-security
  name: Legmin Domain Security
  slug: legmin-domain-security
  summary_line: TLSv1.3
slug: legmin
tags:
- Agriculture
- Robotics
- Artificial Intelligence
- AgTech
- Japan
- Company
website: https://legmin.co.jp/
---
