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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CoinPaprika Agentic Access
  operation_count: 5
  slug: coinpaprika-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.coinpaprika.com/v1
  baseurl_source: declared
  description: The coins API from CoinPaprika — 1 operation(s) for coins.
  name: CoinPaprika Coins API
  slug: coinpaprika-coins-api
- baseURL: https://api.coinpaprika.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The global API from CoinPaprika — 1 operation(s) for global.
  name: CoinPaprika Global API
  slug: coinpaprika-global-api
- baseURL: https://api.coinpaprika.com/v1
  baseurl_source: declared
  description: The search API from CoinPaprika — 1 operation(s) for search.
  name: CoinPaprika Search API
  slug: coinpaprika-search-api
- baseURL: https://api.coinpaprika.com/v1
  baseurl_source: declared
  description: The ticker API from CoinPaprika — 2 operation(s) for ticker.
  name: CoinPaprika Ticker API
  slug: coinpaprika-ticker-api
artifact_total: 23
collections:
- collection_type: open
  name: Coinpaprika coins API
  slug: open-coinpaprika-coins-api
- collection_type: open
  name: Coinpaprika coins global API
  slug: open-coinpaprika-global-api
- collection_type: open
  name: Coinpaprika coins search API
  slug: open-coinpaprika-search-api
- collection_type: open
  name: Coinpaprika coins ticker API
  slug: open-coinpaprika-ticker-api
common:
- group: agent
  href: https://artifacts.apis.io/coinpaprika/agentic-access/coinpaprika-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinpaprika-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coinpaprika/security/coinpaprika-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinpaprika-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinpaprika/security/coinpaprika-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinpaprika-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coinpaprika.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coinpaprika.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/coinpaprika
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coinpaprika/
- group: company
  title: ''
  type: Blog
  url: https://coinpaprika.com/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://coinpaprika.com/api/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coinpaprika.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/coinpaprika
- group: commercial
  href: https://artifacts.apis.io/coinpaprika/plans/coinpaprika-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinpaprika-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coinpaprika/rate-limits/coinpaprika-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinpaprika-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coinpaprika/finops/coinpaprika-finops.yml
  title: ''
  type: FinOps
  url: finops/coinpaprika-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coinpaprika/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coinpaprika/claude-marketplace
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://coinpaprika.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: Free cryptocurrency data REST API providing coin information, exchanges, market data, OHLCV history, ICO data, and global market statistics for 2,000+ coins on the free tier and 59,000+ assets on paid plans.
examples:
- key_count: 6
  name: Coin
  slug: coin
- key_count: 5
  name: Global
  slug: global
- key_count: 5
  name: Search Results
  slug: search-results
- key_count: 15
  name: Tick
  slug: tick
finops:
- has_sources: false
  method: generated
  name: CoinPaprika Finops
  primary_unit: ''
  service_category: ''
  slug: coinpaprika-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coinpaprika.png
json_schemas:
- name: Coin
  property_count: 6
  slug: coin
- name: Global
  property_count: 5
  slug: global
- name: SearchResults
  property_count: 5
  slug: search-results
- name: Tick
  property_count: 15
  slug: tick
layout: provider
modified: '2026-06-13'
name: CoinPaprika
nav: Providers
network: true
overview: 'CoinPaprika publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Coins API, Global API, Search API, and 1 more. Tagged areas include Cryptocurrency, Market Data, Finance, OHLCV, and Blockchain.


  The CoinPaprika catalog on APIs.io includes 1 Spectral governance ruleset.


  CoinPaprika''s developer surface includes documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: CoinPaprika Plans Pricing
  plan_count: 0
  slug: coinpaprika-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: CoinPaprika Rate Limits
  slug: coinpaprika-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CoinPaprika — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: coinpaprika-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 20.6
      score: 20.0
      weight: 0.15
    base: 28.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.3
    catalog_earned_first_party: 0.0
    catalog_gap: 74.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 44.0
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/coinpaprika/coinpaprika-2026-06-20T174741.png
security:
- kind: domain-security
  name: CoinPaprika Domain Security
  slug: coinpaprika-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CoinPaprika Vulnerability Disclosure
  slug: coinpaprika-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: coinpaprika
tags:
- Cryptocurrency
- Market Data
- Finance
- OHLCV
- Blockchain
website: https://coinpaprika.com/
---
