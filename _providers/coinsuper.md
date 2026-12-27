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
  href: https://artifacts.apis.io/coinsuper/security/coinsuper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinsuper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coinsuper.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.coinsuper.com/feed/
created: '2026-07-17'
description: Coinsuper presents itself as a cryptocurrency exchange offering USD-compliant crypto trading, spot markets, an exchange and trade interface, a token listing application process, a referral program, and blockchain products (LENS and Blockchain+). The public site markets white-label trading-system solutions, enterprise cold and hot wallet asset management, and industrial blockchain technical services, citing patents in crypto trading and blockchain core technology. Coinsuper was originally a Hong Kong exchange surfaced as a portfolio company of pantera-capital and added to the API Evangelist network for enrichment; the current site is a WordPress-hosted brand presence with no publicly documented developer API, SDKs, or developer portal at the time of this pass.
image: https://www.coinsuper.com/wp-content/uploads/2025/05/favicon.png
layout: provider
modified: '2026-07-18'
name: Coinsuper
nav: Providers
network: true
overview: Coinsuper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Blockchain.
random_paper: 24
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.09
      facet: regulatory
      mean: 20.6
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.73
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 1.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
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
screenshot: https://apis.io/screenshots/coinsuper/coinsuper-2026-07-25T210037.png
security:
- kind: domain-security
  name: Coinsuper Domain Security
  slug: coinsuper-domain-security
  summary_line: TLSv1.3
slug: coinsuper
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Blockchain
- Bitcoin
website: https://www.coinsuper.com/
---
