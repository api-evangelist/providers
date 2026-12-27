---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mobula Agentic Access
  operation_count: 11
  slug: mobula-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://api.mobula.io/api/1
  baseurl_source: declared
  description: Real-time and historical market data for tokens and assets.
  name: Mobula Market API
  slug: mobula-market-api
- baseURL: https://api.mobula.io/api/1
  baseurl_source: declared
  description: Asset and token metadata.
  name: Mobula Metadata API
  slug: mobula-metadata-api
- baseURL: https://api.mobula.io/api/1
  baseurl_source: declared
  description: Universal search and filterable market queries.
  name: Mobula Search API
  slug: mobula-search-api
- baseURL: https://api.mobula.io/api/1
  baseurl_source: declared
  description: Multichain wallet portfolio, history, and transactions.
  name: Mobula Wallet API
  slug: mobula-wallet-api
artifact_total: 17
asyncapis:
- description: AsyncAPI 2.6 description of Mobula's real-time WebSocket feed at `wss://api.mobula.io`. Unlike the SSE-only providers, Mobula publishes a genuine bidirectional WebSocket surface. A client opens a WebS
  name: Mobula Realtime Feed (WebSocket)
  slug: mobula-asyncapi
collections:
- collection_type: open
  name: Mobula Market API
  slug: open-mobula-market-api
- collection_type: open
  name: Mobula Market Metadata API
  slug: open-mobula-metadata-api
- collection_type: open
  name: Mobula Market Search API
  slug: open-mobula-search-api
- collection_type: open
  name: Mobula Market Wallet API
  slug: open-mobula-wallet-api
- collection_type: open
  name: Mobula API
  slug: open-mobula
common:
- group: agent
  href: https://artifacts.apis.io/mobula/agentic-access/mobula-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mobula-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mobula/security/mobula-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobula-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mobula/authentication/mobula-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mobula-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mobula-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mobula
- group: company
  title: ''
  type: Website
  url: https://mobula.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mobula.io
- group: commercial
  href: https://artifacts.apis.io/mobula/plans/mobula-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mobula-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mobula/rate-limits/mobula-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mobula-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mobula/finops/mobula-finops.yml
  title: ''
  type: FinOps
  url: finops/mobula-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.mobula.io/feed
created: '2026-07-01'
description: Mobula is an onchain-native crypto and web3 market data provider. Its REST and WebSocket APIs serve real-time and historical token prices, asset and token metadata, trading pairs and OHLCV candles, and multichain wallet portfolio, net-worth history, and transaction data across EVM, Solana, TON, and other chains, all keyed off a single free API key.
finops:
- has_sources: true
  method: generated
  name: Mobula Finops
  primary_unit: ''
  service_category: Analytics and Data
  slug: mobula-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mobula.png
layout: provider
modified: '2026-07-01'
name: Mobula
nav: Providers
network: true
overview: 'Mobula publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Market API, Metadata API, Search API, and 1 more. Tagged areas include Cryptocurrency, Web3, Market Data, Blockchain, and Wallets.


  The Mobula catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mobula''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Mobula Plans Pricing
  plan_count: 4
  slug: mobula-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 6
  name: Mobula Rate Limits
  slug: mobula-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Mobula — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: mobula-asyncapi-spectral-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 31.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.87
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.5
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.9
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
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mobula/mobula-2026-08-07T183915.png
security:
- kind: authentication
  name: Mobula Authentication
  slug: mobula-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mobula Domain Security
  slug: mobula-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mobula
tags:
- Cryptocurrency
- Web3
- Market Data
- Blockchain
- Wallets
- Real-Time
website: https://mobula.io/
---
