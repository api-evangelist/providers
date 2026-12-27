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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.iex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.iex.io/resources/trading/documents
- group: docs
  title: ''
  type: APIReference
  url: https://www.iex.io/resources/trading/market-data
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iex.io/resources/trading/fee-schedule
- group: operate
  title: ''
  type: StatusPage
  url: https://notifications.iex.io/status
- group: company
  title: ''
  type: Blog
  url: https://www.iex.io/news
- group: start
  title: ''
  type: Login
  url: https://auth.iextrading.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iex.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iex.io/legal/privacy
- group: auth
  href: https://artifacts.apis.io/iex/security/iex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iex-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/iex/llms/iex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iex-llms.txt
- group: commercial
  href: https://artifacts.apis.io/iex/terms/iex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iex/privacy/iex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iex/eligibility/iex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/iex/data-license/iex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iex-data-license.yml
created: '2026-07-17'
description: 'IEX Group, Inc. operates IEX Exchange, a U.S. national securities exchange for equities founded to make trading fairer and more transparent, along with IEX Options (coming soon). IEX is known for its Speed Bump, the IEX Signal, and the D-Limit order type. Its developer- and data-facing surface is market data and connectivity rather than a public REST API: real-time depth-of-book and top-of-book feeds (DEEP+, DEEP, and TOPS, plus their SNAP variants) are distributed over the binary IEX Transport Protocol (IEX-TP v1), with published feed specifications, downloadable historical PCAP samples, and market statistics. Data access is arranged through a Data Subscriber Agreement and direct or third-party connectivity. Sector: fintech / financial markets infrastructure. Backed by Bain Capital Ventures, ICONIQ Capital, IVP, and Sapphire Ventures.'
image: https://cdn.prod.website-files.com/63bc910a330e72662c5681bc/640645b90ac2aca1a1409fa6_IEX_Open-Graph.jpg
layout: provider
modified: '2026-07-19'
name: IEX
nav: Providers
network: true
overview: 'IEX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Stock Exchange, Market Data, and Trading.


  IEX''s developer surface includes documentation, API reference, pricing, engineering blog, and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 20.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iex/iex-2026-07-25T222057.png
security:
- kind: domain-security
  name: IEX Domain Security
  slug: iex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iex
tags:
- Company
- Fintech
- Stock Exchange
- Market Data
- Trading
- Stocks
- Options
- Financial Services
- Market Infrastructure
website: https://www.iex.io/
---
