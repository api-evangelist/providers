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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Transpose Agentic Access
  operation_count: 21
  slug: transpose-agentic-access
  summary_line: 21 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.transpose.io
  baseurl_source: declared
  description: Low-level blockchain primitives including accounts, blocks, transactions, logs, and traces across EVM chains.
  name: Transpose Block API
  slug: transpose-block-api-api
- baseURL: https://api.transpose.io
  baseurl_source: declared
  description: Ethereum Name Service records and transfer history.
  name: Transpose ENS API
  slug: transpose-ens-api-api
- baseURL: https://api.transpose.io
  baseurl_source: declared
  description: NFT collections, ownership, sales, and transfers for ERC-721 and ERC-1155 tokens.
  name: Transpose NFT API
  slug: transpose-nft-api-api
- baseURL: https://api.transpose.io
  baseurl_source: declared
  description: Custom SQL query interface against Transpose's entire indexed blockchain dataset.
  name: Transpose SQL Analytics API
  slug: transpose-sql-analytics-api-api
- baseURL: https://api.transpose.io
  baseurl_source: declared
  description: ERC-20, ERC-777, and native token balances, transfers, and DEX swaps.
  name: Transpose Token API
  slug: transpose-token-api-api
- baseURL: https://api.transpose.io
  baseurl_source: declared
  description: Real-time and historical OHLC price data for any token including LP tokens.
  name: Transpose Token Prices API
  slug: transpose-token-prices-api-api
artifact_total: 30
collections:
- collection_type: open
  name: Transpose Block API API
  slug: open-transpose-block-api-api
- collection_type: open
  name: Transpose Block API ENS API API
  slug: open-transpose-ens-api-api
- collection_type: open
  name: Transpose Block API NFT API API
  slug: open-transpose-nft-api-api
- collection_type: open
  name: Transpose Block API SQL Analytics API API
  slug: open-transpose-sql-analytics-api-api
- collection_type: open
  name: Transpose Block API Token API API
  slug: open-transpose-token-api-api
- collection_type: open
  name: Transpose Block API Token Prices API API
  slug: open-transpose-token-prices-api-api
common:
- group: company
  title: ''
  type: Website
  url: https://transpose.io
- group: agent
  href: https://artifacts.apis.io/transpose/agentic-access/transpose-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transpose-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/transpose/security/transpose-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transpose-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transpose/security/transpose-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transpose-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/transpose/authentication/transpose-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transpose-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://app.transpose.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.transpose.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.transpose.io/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.transpose.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.transpose.io/blogs
- group: auth
  title: ''
  type: Authentication
  url: https://docs.transpose.io/quickstart/
- group: commercial
  href: https://artifacts.apis.io/transpose/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/transpose/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transpose/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
created: '2026-06-14'
description: Historical blockchain data REST API providing access to transaction history, token transfers, NFT metadata, smart contract events, DEX swaps, and price data across Ethereum and other EVM-compatible chains. Offers five enterprise-grade REST APIs plus a SQL Analytics API for querying indexed blockchain data across Ethereum, Polygon, Optimism, Base, Arbitrum, Avalanche, BSC, Bitcoin, and Tron.
examples:
- key_count: 5
  name: Nft Transfers Request
  slug: nft-transfers-request
- key_count: 4
  name: Nft Transfers Response
  slug: nft-transfers-response
- key_count: 5
  name: Sql Query Request
  slug: sql-query-request
- key_count: 4
  name: Sql Query Response
  slug: sql-query-response
- key_count: 5
  name: Token Price Response
  slug: token-price-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transpose.png
json_schemas:
- name: NFT Transfer
  property_count: 10
  slug: nft-transfer
- name: SQL Query Request
  property_count: 1
  slug: sql-query
- name: Token Transfer
  property_count: 8
  slug: token-transfer
- name: Transaction
  property_count: 12
  slug: transaction
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-09-16'
name: Transpose
nav: Providers
network: true
overview: 'Transpose publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Block API, ENS API, NFT API, and 3 more. Tagged areas include Blockchain, NFT, Cryptocurrency, Web3, and Ethereum.


  The Transpose catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Transpose''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 31
rate_limits:
- limit_count: 5
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Transpose — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: transpose-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 20.6
      score: 26.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 58.7
    developer_ergonomics: 43.0
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/transpose/transpose-2026-06-20T195630.png
security:
- kind: authentication
  name: Transpose Authentication
  slug: transpose-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Transpose Domain Security
  slug: transpose-domain-security
  summary_line: DNSSEC
- kind: vulnerability-disclosure
  name: Transpose Vulnerability Disclosure
  slug: transpose-vulnerability-disclosure
  summary_line: no policy recorded
slug: transpose
tags:
- Blockchain
- NFT
- Cryptocurrency
- Web3
- Ethereum
- Token Transfers
- Smart Contracts
- Historical Data
- DeFi
- Decentralized Exchange
website: https://transpose.io
---
