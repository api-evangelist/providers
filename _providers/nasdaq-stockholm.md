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
  href: https://artifacts.apis.io/nasdaq-stockholm/hosts/nasdaq-stockholm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nasdaq-stockholm-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nasdaq-stockholm/security/nasdaq-stockholm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nasdaq-stockholm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nasdaqomxnordic.com/
coverage:
  checked: '2026-10-15'
  detail: Nasdaq Stockholm provides market data platforms but does not expose a public API.
  evidence:
  - status: 200
    url: https://nasdaqomxnordic.com/
  reason: not-a-software-company
  state: none
created: '2026-10-15'
description: Nasdaq Stockholm is the Swedish branch of Nasdaq, providing a European market activity platform for stocks, bonds, ETFs and other financial instruments. It offers market data, trading information, and regulatory resources for investors and issuers across the Nordic region, supporting transparency and efficient capital markets.
image: https://www.nasdaq.com/sites/acquia.prod/files/2024/04/05/Nasdaq%20default%20share%20image.jpg?526037902
layout: provider
modified: '2026-10-15'
name: Nasdaq Stockholm
nav: Providers
network: true
overview: Nasdaq Stockholm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Market Data, Listings, Exchange, Fixed Income, and ETFs.
random_paper: 17
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.09
      facet: regulatory
      mean: 20.6
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.73
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 1.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nasdaq-stockholm/nasdaq-stockholm-2026-11-03T140007.png
security:
- kind: domain-security
  name: Nasdaq Stockholm Domain Security
  slug: nasdaq-stockholm-domain-security
  summary_line: TLSv1.3
slug: nasdaq-stockholm
tags:
- Market Data
- Listings
- Exchange
- Fixed Income
- ETFs
- Derivatives
- Commodities
- Sustainability
website: https://nasdaqomxnordic.com/
---
