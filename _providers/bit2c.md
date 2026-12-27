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
    agentic_commerce: platform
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
  score: 0.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bit2c/well-known/bit2c-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bit2c-well-known.yml
- group: other
  href: https://artifacts.apis.io/bit2c/hosts/bit2c-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bit2c-hosts.yml
- group: other
  href: https://artifacts.apis.io/bit2c/vendors/bit2c-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bit2c-vendors.yml
- group: build
  href: https://artifacts.apis.io/bit2c/packages/bit2c-packages.yml
  title: ''
  type: SDKs
  url: packages/bit2c-packages.yml
- group: build
  href: https://artifacts.apis.io/bit2c/packages/bit2c-packages.yml
  title: ''
  type: Packages
  url: packages/bit2c-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bit2c.co.il/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bit2c.co.il/home/PrivacyPolicy
- group: auth
  href: https://artifacts.apis.io/bit2c/security/bit2c-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bit2c-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bit2c.co.il/
coverage:
  checked: '2026-11-16'
  detail: The provider's site returns HTML pages for typical spec URLs (e.g., https://bit2c.co.il/openapi.json) with no machine‑readable OpenAPI document.
  evidence:
  - status: 200
    url: https://bit2c.co.il/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Bit2C is an Israeli cryptocurrency exchange offering trading of Bitcoin, Ethereum, and other digital assets. The platform provides market data, order placement, and account management through a web interface and API. It serves retail and institutional clients, emphasizing security and compliance with local regulations.
image: https://bit2c.co.il/
layout: provider
modified: '2026-11-16'
name: Bit2C
nav: Providers
network: true
overview: Bit2C is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include OTC.
random_paper: 28
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.25
      facet: regulatory
      mean: 20.6
      score: 12.3
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bit2C Domain Security
  slug: bit2c-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bit2c
tags:
- OTC
website: https://bit2c.co.il/
---
