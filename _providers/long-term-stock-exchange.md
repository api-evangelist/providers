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
  href: https://artifacts.apis.io/long-term-stock-exchange/security/long-term-stock-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/long-term-stock-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ltse.com
- group: docs
  title: ''
  type: Documentation
  url: https://ltse.com/trading/user-guide-technical-specifications
- group: operate
  title: ''
  type: Support
  url: https://ltse.com/contact
- group: company
  title: ''
  type: Blog
  url: https://ltse.com/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://ltse.com/trading/fees-and-incentives
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ltse.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ltse.com/privacy
- group: commercial
  href: https://artifacts.apis.io/long-term-stock-exchange/terms/long-term-stock-exchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/long-term-stock-exchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/long-term-stock-exchange/eligibility/long-term-stock-exchange-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/long-term-stock-exchange-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/long-term-stock-exchange/ai-preferences/long-term-stock-exchange-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/long-term-stock-exchange-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/long-term-stock-exchange/data-license/long-term-stock-exchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/long-term-stock-exchange-data-license.yml
created: '2026-07-17'
description: The Long-Term Stock Exchange (LTSE) is a U.S. Securities and Exchange Commission-registered national securities exchange headquartered in New York, built to support companies and investors committed to long-term value creation. LTSE operates a principles-based equities trading platform that accepts order entry over the MEMO FIX and MEMO SBE (Simple Binary Encoding) protocols and distributes real-time market data - depth of book, top of book, and last sale - via the MEMOIR multicast feed. Beyond the exchange it offers private-markets and cap-table software plus long-term listing standards. LTSE does not publish a public REST/OpenAPI developer API; participant connectivity (Direct, Extranet, Telco via NY4) and technical specifications are provided through its Market Operations team.
image: https://cdn.prod.website-files.com/6462417e8db99f8baa069524/646243a7917deda53e272fee_LTSE%20Desktop.svg
layout: provider
modified: '2026-07-20'
name: Long-Term Stock Exchange
nav: Providers
network: true
overview: 'Long-Term Stock Exchange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stock Exchange, Capital Markets, Financial Services, and Market Data.


  Long-Term Stock Exchange''s developer surface includes documentation, support, engineering blog, pricing, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 15.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/long-term-stock-exchange/long-term-stock-exchange-2026-07-25T225513.png
security:
- kind: domain-security
  name: Long-Term Stock Exchange Domain Security
  slug: long-term-stock-exchange-domain-security
  summary_line: TLSv1.3 · DMARC
slug: long-term-stock-exchange
tags:
- Company
- Stock Exchange
- Capital Markets
- Financial Services
- Market Data
- Trading
- Securities
- FIX Protocol
website: https://ltse.com
---
