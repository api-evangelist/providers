---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Sentralis provides read‑only portfolio intelligence APIs. Documentation page not found, and no machine‑readable spec discovered.
  name: Sentralis API
  slug: sentralis-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sentralis-io/plans/sentralis-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentralis-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sentralis-io/hosts/sentralis-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sentralis-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sentralis-io/vendors/sentralis-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sentralis-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sentralis-io/security/sentralis-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentralis-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentralis.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://sentralis.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://sentralis.io/teardowns/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sentralis.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sentralis.io/legal/terms
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found on the API host or documentation pages.
  evidence:
  - status: 404
    url: https://api.sentralis.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sentralis provides professional, non-custodial portfolio intelligence for crypto holders. It offers read‑only, educational analytics across spot holdings, risk metrics, scenario analysis, and AI‑assisted reports. Users can import data from exchanges like Binance, Kraken, Coinbase, Bybit, and Gate.io, or enter portfolios manually. The platform delivers PDF or JSON summaries on a daily to monthly cadence, with free and paid tiers.
image: https://sentralis.io/vendor/sentralis/media/hero-sc001-poster.jpg
layout: provider
modified: '2026-11-24'
name: Sentralis
nav: Providers
network: true
overview: 'Sentralis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Portfolio Analytics, Risk Analysis, scenario testing, and Non-custodial.


  Sentralis'' developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Sentralis Plans Pricing
  plan_count: 4
  slug: sentralis-io-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sentralis Domain Security
  slug: sentralis-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sentralis-io
tags:
- Cryptocurrency
- Portfolio Analytics
- Risk Analysis
- scenario testing
- Non-custodial
website: https://sentralis.io/
---
