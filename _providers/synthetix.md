---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Synthetix Agentic Access
  operation_count: 31
  slug: synthetix-agentic-access
  summary_line: 31 operations
api_count: 1
apis:
- description: Public REST API for accessing Synthetix market data including markets, prices, candles, funding rates, collateral configurations, contract specs, orderbook depth, exchange status, and fee tier informa
  name: Synthetix Info API
  slug: synthetix-info-api
- description: Authenticated REST API for trading operations and account management on the Synthetix perpetuals exchange. Supports order placement, cancellation, position management, collateral operations, subaccoun
  name: Synthetix Trade API
  slug: synthetix-trade-api
- description: Public WebSocket API for real-time Synthetix market data subscriptions including live market prices, candles, and orderbook depth updates. No authentication required. Supports heartbeat management for
  name: Synthetix WebSocket Info API
  slug: synthetix-websocket-info-api
- description: 'Authenticated WebSocket API for real-time trading operations and account event streaming on Synthetix. Supports live order management, position updates, account activity subscriptions, and delegation '
  name: Synthetix WebSocket Trade API
  slug: synthetix-websocket-trade-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The escrowed-balance API from Synthetix — 4 operation(s) for escrowed-balance.
  name: Synthetix Escrowed Balance API
  slug: synthetix-escrowed-balance-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The health-check API from Synthetix — 2 operation(s) for health-check.
  name: Synthetix Health Check API
  slug: synthetix-health-check-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The staking API from Synthetix — 2 operation(s) for staking.
  name: Synthetix Staking API
  slug: synthetix-staking-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The stats API from Synthetix — 1 operation(s) for stats.
  name: Synthetix Stats API
  slug: synthetix-stats-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The supply API from Synthetix — 2 operation(s) for supply.
  name: Synthetix Supply API
  slug: synthetix-supply-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The vested-balance API from Synthetix — 1 operation(s) for vested-balance.
  name: Synthetix Vested Balance API
  slug: synthetix-vested-balance-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The Arbitrum API from Synthetix — 3 operation(s) for arbitrum.
  name: Synthetix Arbitrum API
  slug: synthetix-arbitrum-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The Base API from Synthetix — 8 operation(s) for base.
  name: Synthetix Base API
  slug: synthetix-base-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The Mainnet API from Synthetix — 3 operation(s) for mainnet.
  name: Synthetix Mainnet API
  slug: synthetix-mainnet-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The Optimism API from Synthetix — 2 operation(s) for optimism.
  name: Synthetix Optimism API
  slug: synthetix-optimism-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The Top Asset API from Synthetix — 1 operation(s) for top asset.
  name: Synthetix Top Asset API
  slug: synthetix-top-asset-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The Tvl API from Synthetix — 1 operation(s) for tvl.
  name: Synthetix Tvl API
  slug: synthetix-tvl-api
- baseURL: https://papi.synthetix.io/v1/info
  baseurl_source: declared
  description: The Tvl420 API from Synthetix — 1 operation(s) for tvl420.
  name: Synthetix Tvl420 API
  slug: synthetix-tvl420-api
artifact_total: 33
collections:
- collection_type: open
  name: Synthetix escrowed-balance API
  slug: open-synthetix-escrowed-balance-api
- collection_type: open
  name: Synthetix escrowed-balance health-check API
  slug: open-synthetix-health-check-api
- collection_type: open
  name: Synthetix escrowed-balance staking API
  slug: open-synthetix-staking-api
- collection_type: open
  name: Synthetix escrowed-balance stats API
  slug: open-synthetix-stats-api
- collection_type: open
  name: Synthetix escrowed-balance supply API
  slug: open-synthetix-supply-api
- collection_type: open
  name: Synthetix escrowed-balance v3 API
  slug: open-synthetix-v3-api
- collection_type: open
  name: Synthetix escrowed-balance vested-balance API
  slug: open-synthetix-vested-balance-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.synthetix.io/rss/
- group: company
  title: ''
  type: Website
  url: https://www.synthetix.io/
- group: agent
  href: https://artifacts.apis.io/synthetix/agentic-access/synthetix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synthetix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/synthetix/security/synthetix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synthetix-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.synthetix.io/
- group: start
  title: ''
  type: PortalDocumentation
  url: https://docs.synthetix.io/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Synthetixio
- group: build
  title: ''
  type: X-python-sdk
  url: https://synthetixio.github.io/python-sdk/
- group: commercial
  title: ''
  type: Plans
  url: https://synthetix.io/plans.html
- group: commercial
  title: ''
  type: FinOps
  url: https://synthetix.io/finops.html
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.synthetix.io/developer-resources/api/rate-limits
- group: operate
  title: ''
  type: X-discord
  url: https://discord.gg/synthetix
- group: company
  title: ''
  type: X-twitter
  url: https://twitter.com/synthetix_io
- group: build
  title: ''
  type: X-github
  url: https://github.com/Synthetixio/synthetix-v3
- group: other
  title: ''
  type: X-deposit-contract
  url: https://etherscan.io/address/0xD62595c3c23B690BAEE0935e107A209Cb1Dbd37B
- group: docs
  title: ''
  type: X-authentication-docs
  url: https://developers.synthetix.io/developer-resources/api/authentication
- group: design
  title: ''
  type: X-error-handling
  url: https://developers.synthetix.io/developer-resources/api/error-handling
description: Synthetix is a derivatives liquidity protocol built on Ethereum and EVM-compatible L2 networks (Optimism, Base). It provides perpetual futures trading with deep onchain liquidity, supporting a wide range of synthetic assets. The platform exposes REST and WebSocket APIs for querying collateral, managing positions, accessing funding rates, monitoring liquidations, tracking staking rewards, and interacting with V3 markets across Optimism and Base.
examples:
- key_count: 29
  name: Examples
  slug: examples
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: Synthetix exposes GraphQL APIs via The Graph protocol, providing indexed blockchain data for the Synthetix V3 derivatives liquidity protocol. Subgraphs are available for the core protocol (pools, coll
  name: Synthetix GraphQL API
  slug: synthetix-graphql
image: https://synthetix.io/favicon.ico
json_schemas:
- name: Synthetix API Schemas
  property_count: 0
  slug: synthetix
layout: provider
modified: '2026-10-06'
name: Synthetix
nav: Providers
network: true
overview: 'Synthetix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Escrowed Balance API, Health Check API, Staking API, and 14 more. Tagged areas include DeFi, Derivatives, Perpetuals, Synthetic Assets, and Liquidity Protocol.


  The Synthetix catalog on APIs.io includes 1 Spectral governance ruleset.


  Synthetix''s developer surface includes documentation and 16 more developer resources.'
plans:
- name: Plans
  plan_count: 9
  slug: plans
random_paper: 8
rate_limits:
- limit_count: 11
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Synthetix — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: synthetix-jsonschema-spectral-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 20.6
      score: 8.4
      weight: 0.15
    base: 22.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.89
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.3
    catalog_earned_first_party: 0.0
    catalog_gap: 71.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 50.6
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 11.9
  previous_composite: 20.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/synthetix/synthetix-2026-06-20T194832.png
security:
- kind: domain-security
  name: Synthetix Domain Security
  slug: synthetix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: synthetix
tags:
- DeFi
- Derivatives
- Perpetuals
- Synthetic Assets
- Liquidity Protocol
- Blockchain
- Ethereum
- Optimism
- Base
- Trading
website: https://www.synthetix.io/
---
