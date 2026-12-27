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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.exegy.com/category/insights/feed/
- group: auth
  href: https://artifacts.apis.io/exegy/security/exegy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exegy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/exegy/llms/exegy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exegy-llms.txt
- group: build
  href: https://artifacts.apis.io/exegy/packages/exegy-packages.yml
  title: ''
  type: Packages
  url: packages/exegy-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.exegy.com/
- group: start
  title: ''
  type: Portal
  url: https://exegy.com/portal
- group: company
  title: ''
  type: Blog
  url: https://www.exegy.com/category/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.exegy.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exegy.com/legal-patents-privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exegy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exegy
- group: other
  href: https://artifacts.apis.io/exegy/privacy/exegy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exegy-privacy-policy.yml
created: '2026-07-21'
description: Exegy is a St. Louis-based provider of low-latency market data infrastructure, trading platforms, and predictive trading signals for capital markets, backed by Marlin Equity Partners after its 2021 merger with Vela Trading Systems and subsequent acquisitions of Enyx and NovaSparks. The firm sells managed FPGA ticker plants (Exegy Nexus), software feed handlers (SMDS, nxFeed), the Axiom normalized data feed, the Metro options trading platform, and market access products (nxAccess, FrontTrade, SREX). Client access to normalized real-time and historical market data is delivered through the proprietary Exegy Client API (XCAPI), a C++/C#/Java library for Linux and Windows, while Metro exposes the Subway socket API and Freeway algorithmic API - none of which are publicly documented HTTP APIs. All developer documentation sits behind customer logins (Exegy Customer Portal, Object Trading DMA portal, MarketDataPeaks), making this an entirely sales-gated, entitlement-managed offering
  with no self-serve API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exegy.png
layout: provider
modified: '2026-10-06'
name: Exegy
nav: Providers
network: true
overview: 'Exegy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Trading, Real-Time, and Low Latency.


  Exegy''s developer surface includes developer portal, engineering blog, support, and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 20.6
      score: 8.8
      weight: 0.15
    base: 11.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exegy/exegy-2026-07-22T202414.png
security:
- kind: domain-security
  name: Exegy Domain Security
  slug: exegy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: exegy
tags:
- Finance
- Market Data
- Trading
- Real-Time
- Low Latency
- FPGA
- Options
- Feed Handlers
- Order Book
website: https://www.exegy.com/
---
