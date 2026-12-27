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
- description: Higher Ground provides a private API for its secondary market platform, but no public machine‑readable contract (OpenAPI, GraphQL, etc.) was found despite public documentation pages.
  name: Higher Ground API
  slug: higher-ground-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/higher-ground/vendors/higher-ground-vendors.yml
  title: ''
  type: Vendors
  url: vendors/higher-ground-vendors.yml
- group: other
  href: https://artifacts.apis.io/higher-ground/hosts/higher-ground-hosts.yml
  title: ''
  type: Hosts
  url: hosts/higher-ground-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://forgeglobal.com/higher-ground_stock/
- group: auth
  href: https://artifacts.apis.io/higher-ground/security/higher-ground-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/higher-ground-domain-security.yml
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, GraphQL, or other machine‑readable contract was discovered on the provider's website or documented developer portal.
  evidence:
  - status: 404
    url: https://www.higherground.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Higher Ground is a private company that filed for Chapter 11 bankruptcy in June 2025. It operates in the secondary market for private company shares, allowing investors to buy and sell its stock through platforms like Forge. The company’s financials, valuation, and trading activity are listed on marketplace sites, but no dedicated corporate website was identified. Higher Ground’s services focus on facilitating liquidity for private equity holders and providing market data for interested parties.
layout: provider
modified: '2026-12-03'
name: Higher Ground
nav: Providers
network: true
overview: Higher Ground is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Marketplace, Private Equity, and Liquidity.
random_paper: 11
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Higher Ground Domain Security
  slug: higher-ground-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: higher-ground
tags:
- Company
- Finance
- Marketplace
- Private Equity
- Liquidity
website: https://forgeglobal.com/higher-ground_stock/
---
