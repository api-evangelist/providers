---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Phemex Agentic Access
  operation_count: 89
  slug: phemex-agentic-access
  summary_line: 89 operations · 32 acting
api_count: 4
apis:
- baseURL: https://api.phemex.com
  baseurl_source: declared
  description: The Account API from Phemex — 10 operation(s) for account.
  name: Phemex Account API
  slug: phemex-account-api
- baseURL: https://api.phemex.com
  baseurl_source: declared
  description: The Conversion API from Phemex — 2 operation(s) for conversion.
  name: Phemex Conversion API
  slug: phemex-conversion-api
- baseURL: https://api.phemex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Market Data API from Phemex — 12 operation(s) for market data.
  name: Phemex Market Data API
  slug: phemex-market-data-api
- baseURL: https://api.phemex.com
  baseurl_source: declared
  description: The Orders API from Phemex — 26 operation(s) for orders.
  name: Phemex Orders API
  slug: phemex-orders-api
- baseURL: https://api.phemex.com
  baseurl_source: declared
  description: The Positions API from Phemex — 6 operation(s) for positions.
  name: Phemex Positions API
  slug: phemex-positions-api
- baseURL: https://api.phemex.com
  baseurl_source: declared
  description: The Sub-Account Transfers API from Phemex — 2 operation(s) for sub-account transfers.
  name: Phemex Sub-Account Transfers API
  slug: phemex-sub-account-transfers-api
- baseURL: https://api.phemex.com
  baseurl_source: declared
  description: The Trades API from Phemex — 7 operation(s) for trades.
  name: Phemex Trades API
  slug: phemex-trades-api
- baseURL: https://api.phemex.com
  baseurl_source: declared
  description: The Transfers API from Phemex — 2 operation(s) for transfers.
  name: Phemex Transfers API
  slug: phemex-transfers-api
- baseURL: https://api.phemex.com
  baseurl_source: declared
  description: The Wallets API from Phemex — 8 operation(s) for wallets.
  name: Phemex Wallets API
  slug: phemex-wallets-api
artifact_total: 34
collections:
- collection_type: open
  name: Phemex Contract Trading Account API
  slug: open-phemex-account-api
- collection_type: open
  name: Phemex Contract Trading Account Conversion API
  slug: open-phemex-conversion-api
- collection_type: open
  name: Phemex Contract Trading Account Market Data API
  slug: open-phemex-market-data-api
- collection_type: open
  name: Phemex Contract Trading Account Orders API
  slug: open-phemex-orders-api
- collection_type: open
  name: Phemex Contract Trading Account Positions API
  slug: open-phemex-positions-api
- collection_type: open
  name: Phemex Contract Trading Account Sub-Account Transfers API
  slug: open-phemex-sub-account-transfers-api
- collection_type: open
  name: Phemex Contract Trading Account Trades API
  slug: open-phemex-trades-api
- collection_type: open
  name: Phemex Contract Trading Account Transfers API
  slug: open-phemex-transfers-api
- collection_type: open
  name: Phemex Contract Trading Account Wallets API
  slug: open-phemex-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/phemex/capabilities/phemex-capability-edges.yml
  title: Phemex Business Capability Map
  type: CapabilityMap
  url: capabilities/phemex-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://phemex.com/news
- group: company
  title: ''
  type: Website
  url: https://phemex.com
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/phemex/phemex-api-docs/issues
- group: agent
  href: https://artifacts.apis.io/phemex/agentic-access/phemex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phemex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/phemex/security/phemex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phemex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/phemex/authentication/phemex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phemex-authentication.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/phemex/phemex-api-docs
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/phemex/refs/heads/main/json-ld/phemex.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/phemex/refs/heads/main/vocabulary/phemex-vocabulary.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/phemex/phemex-api-docs
- group: auth
  title: ''
  type: Authentication
  url: https://github.com/phemex/phemex-api-docs/blob/master/Generic-API-Info.en.md
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/phemex/refs/heads/main/rate-limits/overview.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/phemex/refs/heads/main/plans/plans.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/phemex/refs/heads/main/finops/finops.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://phemex.com/help-center
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ccxt/ccxt
- group: build
  title: ''
  type: JavaClient
  url: https://github.com/phemex/java-client
- group: design
  title: ''
  type: ErrorCodes
  url: https://github.com/phemex/phemex-api-docs/blob/master/TradingErrorCode.md
- group: operate
  title: ''
  type: StatusPage
  url: https://status.phemex.com
- group: other
  title: ''
  type: Testnet
  url: https://testnet.phemex.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/phemex/phemex-cli
created: '2026-06-13'
description: Phemex is a cryptocurrency derivatives exchange offering REST and WebSocket APIs for spot trading, perpetual contracts, futures, hedged perpetual contracts, asset transfers, and real-time market data. The platform provides low-latency trading infrastructure with HMAC SHA256 authentication and tiered rate limiting for institutional and retail traders.
examples:
- key_count: 5
  name: Place Contract Order
  slug: place-contract-order
- key_count: 5
  name: Place Spot Order
  slug: place-spot-order
finops:
- has_sources: true
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phemex.png
json_schemas:
- name: Phemex Order
  property_count: 27
  slug: order
- name: Phemex Position
  property_count: 19
  slug: position
jsonld:
- class_count: 0
  name: Phemex Context
  property_count: 0
  slug: phemex
layout: provider
modified: '2026-10-06'
name: Phemex
nav: Providers
network: true
overview: 'Phemex publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Conversion API, Market Data API, and 6 more. Tagged areas include Cryptocurrency, Derivatives, Spot Trading, Perpetual Contracts, and Futures.


  The Phemex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Phemex''s developer surface includes engineering blog, authentication, documentation, and 19 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 7
rate_limits:
- limit_count: 0
  name: Contract
  slug: contract
- limit_count: 0
  name: Hedged Perpetual
  slug: hedged-perpetual
- limit_count: 0
  name: Overview
  slug: overview
- limit_count: 0
  name: Spot
  slug: spot
- limit_count: 0
  name: Transfer
  slug: transfer
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Phemex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: phemex-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.6
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 57.2
    developer_ergonomics: 41.2
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/phemex/phemex-2026-06-20T191642.png
security:
- kind: authentication
  name: Phemex Authentication
  slug: phemex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Phemex Domain Security
  slug: phemex-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: phemex
tags:
- Cryptocurrency
- Derivatives
- Spot Trading
- Perpetual Contracts
- Futures
- WebSocket
- Market Data
website: https://phemex.com
---
