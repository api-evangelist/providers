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
  href: https://artifacts.apis.io/peach/security/peach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.discoverpeach.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.discoverpeach.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.discoverpeach.com/privacy
coverage:
  checked: '2026-08-26'
  detail: Peach, inc. wound down and its own homepage now carries a farewell notice ("Peach has closed its doors") pointing shoppers to Cabi Clothing, with the discoverpeach.com TLS certificate expired since 2025-08-03 and every /.well-known/ and spec path returning the storefront's 404 shell.
  evidence:
  - status: 200
    url: https://www.discoverpeach.com/
  - status: 404
    url: https://www.discoverpeach.com/openapi.json
  - status: 404
    url: https://www.discoverpeach.com/.well-known/agent-card.json
  - status: 404
    url: https://www.nasdaqprivatemarket.com/company/peach/
  reason: defunct
  state: none
created: '2026-08-26'
description: 'Peach (Peach, inc., ticker PEAC on secondary markets) was a Waltham, Massachusetts direct-sales retailer of intimate apparel, basics and athleisure for women, founded in 2013 by Janet Kraus (CEO) and Derek Ohly. It blended an in-home personal-styling experience delivered by a network of independent stylists with an online replenishment storefront at discoverpeach.com, raising roughly $10.2M before winding down. The company has since closed: its own homepage carries a farewell notice ("Peach has closed its doors") and refers customers to Cabi Clothing. Peach was a consumer retail brand, not a software vendor — it never operated a developer program, published no API documentation, and no machine-readable contract of any kind was found on its surviving surface.'
image: https://www.discoverpeach.com/assets/favicon-f5817c4c87497f7e49964de306be0d1a88c0c1a396d58bda874a36cfd59d822d.png
layout: provider
modified: '2026-09-15'
name: Peach
nav: Providers
network: true
overview: Peach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Direct Sales.
random_paper: 33
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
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
screenshot: https://apis.io/screenshots/peach/peach-2026-09-02T150926.png
security:
- kind: domain-security
  name: Peach Domain Security
  slug: peach-domain-security
  summary_line: DMARC
slug: peach
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Direct Sales
- Consumer Goods
- Defunct
website: https://www.discoverpeach.com/
---
