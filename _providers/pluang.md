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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://pluang.com/
- group: operate
  title: ''
  type: Support
  url: https://help.pluang.com/
- group: company
  title: ''
  type: Blog
  url: https://pluang.com/akademi
- group: start
  title: ''
  type: Login
  url: https://trade.pluang.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pluang.com/tnc/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pluang.com/tnc/privacy-policy
- group: auth
  href: https://artifacts.apis.io/pluang/security/pluang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pluang-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pluang/llms/pluang-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pluang-llms.txt
- group: other
  href: https://artifacts.apis.io/pluang/privacy/pluang-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pluang-privacy-policy.yml
created: '2026-07-17'
description: Pluang is an Indonesian multi-asset investment and trading platform that lets retail users invest across a single app in US stocks and ETFs (fractional from $1), Indonesian stocks, cryptocurrencies with staking, mutual funds (Reksa Dana), physical gold and silver, options, and leveraged crypto futures. Features include Auto Invest dollar-cost averaging, the Pocket portfolio bundling tool, TradingView-powered charting, USD yield products, and the Aura AI recommendation assistant. Pluang operates under OJK and Bappebti regulatory oversight across its subsidiaries and reports 12M+ users. It exposes no public developer API; this profile captures its public web, legal, and security surface. Surfaced as an accel portfolio company and enriched by the API Evangelist pipeline.
image: https://image-cdn.pluang.com/web/og-banners/homePage.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pluang.com over HTTP.
  name: Pluang MCP Server
  slug: pluang
modified: '2026-07-20'
name: Pluang
nav: Providers
network: true
overview: 'Pluang is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fintech, Investing, and Trading.


  Pluang''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 20.6
      score: 10.2
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pluang/pluang-2026-09-02T151531.png
security:
- kind: domain-security
  name: Pluang Domain Security
  slug: pluang-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pluang
tags:
- Company
- Consumer
- Fintech
- Investing
- Trading
- Cryptocurrency
- Stocks
- Wealth Management
- Indonesia
website: https://pluang.com/
---
