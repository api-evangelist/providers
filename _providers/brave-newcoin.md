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
- description: Real-time and historic crypto data from more than 200+ exchanges
  name: Brave NewCoin
  slug: brave-newcoin
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/brave-newcoin/hosts/brave-newcoin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brave-newcoin-hosts.yml
- group: other
  href: https://artifacts.apis.io/brave-newcoin/vendors/brave-newcoin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brave-newcoin-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bravenewcoin.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bravenewcoin.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://bravenewcoin.com/insights/news
- group: auth
  href: https://artifacts.apis.io/brave-newcoin/security/brave-newcoin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brave-newcoin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bravenewcoin.com/developers
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://bravenewcoin.com/rss/insights
coverage:
  checked: '2026-12-23'
  detail: Developers page provides HTML docs but no machine-readable OpenAPI spec was found.
  evidence:
  - status: 0
    url: https://api.bravenewcoin.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Brave New Coin provides real-time and historic cryptocurrency market data, price feeds, and analytics sourced from over 200 exchanges worldwide. The platform offers comprehensive API access for developers to integrate crypto price, volume, and market insights into applications, dashboards, and trading tools, supporting a wide range of digital assets and blockchain ecosystems.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brave-newcoin.png
layout: provider
modified: '2026-05-28'
name: Brave NewCoin
nav: Providers
network: true
overview: 'Brave NewCoin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Public APIs, Market Data, Crypto Prices, and Blockchain.


  Brave NewCoin''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 20.6
      score: 10.2
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.6
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brave-newcoin/brave-newcoin-2026-06-20T173642.png
security:
- kind: domain-security
  name: Brave NewCoin Domain Security
  slug: brave-newcoin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brave-newcoin
tags:
- Cryptocurrency
- Public APIs
- Market Data
- Crypto Prices
- Blockchain
website: https://bravenewcoin.com/developers
---
