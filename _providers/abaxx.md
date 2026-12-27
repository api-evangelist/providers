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
  href: https://artifacts.apis.io/abaxx/security/abaxx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abaxx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.abaxx.tech
- group: other
  title: ''
  type: Exchange
  url: https://abaxx.exchange
- group: start
  title: ''
  type: Login
  url: https://markets.abaxx.exchange
- group: other
  title: ''
  type: MarketData
  url: https://abaxx.exchange/market-data
- group: operate
  title: ''
  type: Support
  url: https://abaxx.exchange/about/contact
- group: agent
  href: https://artifacts.apis.io/abaxx/llms/abaxx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abaxx-llms.txt
created: '2026-07-17'
description: 'Abaxx Technologies is a financial software and market infrastructure company whose principal operating business, Abaxx Exchange, is a centrally-cleared commodity futures and derivatives exchange headquartered in Singapore and focused on energy-transition commodities across four markets: Energy (LNG), Environmental (carbon credits), Battery Materials (nickel, lithium), and Precious Metals. Abaxx Clearing (Abaxx Singapore Clearing Corporation) centrally clears the contracts, and the group also develops SMX (smart data / consensus-formation) technology. Trading runs on the markets.abaxx.exchange platform; market data is distributed to third parties including TradingView (ABAXX: symbol prefix), ipushpull (Microsoft Excel add-in) and LSEG/Refinitiv. Abaxx Technologies is publicly listed (Cboe Canada: ABXX; OTCQX: ABXXF). Abaxx does not currently publish a public developer portal, OpenAPI/FIX specification, SDKs or an MCP server; connectivity is arranged through member/broker onboarding.
  This profile originated as an earlybird portfolio lead in the API Evangelist network and has been enriched with verified public identity and security-posture signals.'
image: https://www.abaxx.tech/favicon.ico
layout: provider
modified: '2026-07-17'
name: Abaxx
nav: Providers
network: true
overview: 'Abaxx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commodities, Futures, Derivatives, and Exchange.


  Abaxx''s developer surface includes support and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 8.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.83
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abaxx/abaxx-2026-07-25T181337.png
security:
- kind: domain-security
  name: Abaxx Domain Security
  slug: abaxx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: abaxx
tags:
- Company
- Commodities
- Futures
- Derivatives
- Exchange
- Clearing
- Market Data
- Energy
- Trading
- Financial Services
website: https://www.abaxx.tech
---
