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
  href: https://artifacts.apis.io/myhero/security/myhero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myhero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://en.tradehero.mobi
- group: company
  title: ''
  type: Blog
  url: https://tradehero.mobi/en-sub/blog
- group: operate
  title: ''
  type: Support
  url: https://tradehero.mobi/en-sub/contact
created: '2026-07-17'
description: TradeHero (operated by My Manisku Pte Ltd, Singapore) is a gamified virtual stock-trading and social-investing mobile app. Users start with 100,000 virtual dollars to practice trading risk-free across 28 stock exchanges and 10 currency pairs, follow and copy validated top traders, learn through a short-tutorial investing academy, and compete on cash-prize leaderboards backed by real-time market data. Founded by former Wall Street trading-platform and Electronic Arts mobile-gaming veterans, and backed by venture firms including 500 Global, KPCB China, and IPV Capital. The public surface is a consumer mobile app and marketing site; no developer API, SDK, or developer portal is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/myhero.png
layout: provider
modified: '2026-07-20'
name: Myhero
nav: Providers
network: true
overview: 'Myhero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Trading, Investing, and Stock Market.


  Myhero''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.09
      facet: regulatory
      mean: 20.6
      score: 0.0
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 3.1
  provenance: null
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
screenshot: https://apis.io/screenshots/myhero/myhero-2026-08-07T184527.png
security:
- kind: domain-security
  name: Myhero Domain Security
  slug: myhero-domain-security
  summary_line: TLSv1.3
slug: myhero
tags:
- Company
- Fintech
- Trading
- Investing
- Stock Market
- Social Trading
- Mobile
- Gamification
- Singapore
website: https://en.tradehero.mobi
---
