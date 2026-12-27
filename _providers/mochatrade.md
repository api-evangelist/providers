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
  href: https://artifacts.apis.io/mochatrade/security/mochatrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mochatrade-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://mochatrade.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.mochatrade.com
- group: other
  title: ''
  type: Company
  url: https://www.ycombinator.com/companies/mochatrade
created: '2026-07-17'
description: Mochatrade is a regulated neo-brokerage for Indian traders offering onchain perpetual futures on US stocks and commodities. Traders access 50+ US equities (including TSLA, NVDA, AAPL), pre-IPO names, commodities, and crypto with up to 20x leverage, settled in USDC on Hyperliquid, with INR on- and off-ramps via UPI and self-custody wallets. Founded in 2026 by IIT graduates who previously built a crypto wallet acquired after 2M installs, the company brings professional-grade derivatives execution to India's 140M+ demat account holders. Backed by Y Combinator (Spring 2026) and Pioneer. As of this enrichment pass Mochatrade publishes only a marketing landing page (a client-rendered SPA) and no public developer API, documentation, or developer portal surface.
image: https://mochatrade.com/og-image.png
layout: provider
modified: '2026-10-06'
name: Mochatrade
nav: Providers
network: true
overview: 'Mochatrade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Brokerage, Fintech, and Cryptocurrency.


  Mochatrade''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 20.6
      score: 3.2
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.39
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mochatrade/mochatrade-2026-08-07T183906.png
security:
- kind: domain-security
  name: Mochatrade Domain Security
  slug: mochatrade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mochatrade
tags:
- Company
- Trading
- Brokerage
- Fintech
- Cryptocurrency
- Perpetual Futures
- Derivatives
- India
- Financial Services
website: https://www.mochatrade.com
---
