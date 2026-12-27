---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Ribbon Finance Agentic Access
  operation_count: 33
  slug: ribbon-finance-agentic-access
  summary_line: 33 operations · 10 acting
api_count: 2
apis:
- description: Real-time WebSocket API for Aevo exchange providing low-latency streams for orderbook updates, trade feeds, position fills, index price updates, funding rates, and ticker information. Supports both pu
  name: Aevo Exchange WebSocket API
  slug: aevo-exchange-websocket-api
- description: GraphQL API hosted on The Graph protocol providing indexed on-chain data for Ribbon Finance vaults including vault performance metrics, historical pricing per share, fee collection data, premium earni
  name: Ribbon Finance Subgraph API
  slug: ribbon-finance-subgraph-api
- baseURL: https://api.aevo.xyz
  baseurl_source: declared
  description: Account management endpoints
  name: Ribbon Finance Account API
  slug: ribbon-finance-account-api
- baseURL: https://api.aevo.xyz
  baseurl_source: declared
  description: API key management
  name: Ribbon Finance API Keys API
  slug: ribbon-finance-api-keys-api
- baseURL: https://api.aevo.xyz
  baseurl_source: declared
  conformant_ops: 1
  description: Instrument and market information
  name: Ribbon Finance Instruments API
  slug: ribbon-finance-instruments-api
- baseURL: https://api.aevo.xyz
  baseurl_source: declared
  conformant_ops: 4
  description: Public market data endpoints
  name: Ribbon Finance Market Data API
  slug: ribbon-finance-market-data-api
- baseURL: https://api.aevo.xyz
  baseurl_source: declared
  description: Order management endpoints
  name: Ribbon Finance Orders API
  slug: ribbon-finance-orders-api
- baseURL: https://api.aevo.xyz
  baseurl_source: declared
  description: Position and portfolio endpoints
  name: Ribbon Finance Positions API
  slug: ribbon-finance-positions-api
- baseURL: https://api.aevo.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: Exchange statistics and analytics
  name: Ribbon Finance Statistics API
  slug: ribbon-finance-statistics-api
- baseURL: https://api.aevo.xyz
  baseurl_source: declared
  description: Trade and transaction history endpoints
  name: Ribbon Finance Trade History API
  slug: ribbon-finance-trade-history-api
artifact_total: 27
collections:
- collection_type: open
  name: Aevo Exchange Private REST Account API
  slug: open-ribbon-finance-account-api
- collection_type: open
  name: Aevo Exchange Private REST Account API Keys API
  slug: open-ribbon-finance-api-keys-api
- collection_type: open
  name: Aevo Exchange Private REST Account Instruments API
  slug: open-ribbon-finance-instruments-api
- collection_type: open
  name: Aevo Exchange Private REST Account Market Data API
  slug: open-ribbon-finance-market-data-api
- collection_type: open
  name: Aevo Exchange Private REST Account Orders API
  slug: open-ribbon-finance-orders-api
- collection_type: open
  name: Aevo Exchange Private REST Account Positions API
  slug: open-ribbon-finance-positions-api
- collection_type: open
  name: Aevo Exchange Private REST Account Statistics API
  slug: open-ribbon-finance-statistics-api
- collection_type: open
  name: Aevo Exchange Private REST Account Trade History API
  slug: open-ribbon-finance-trade-history-api
common:
- group: other
  href: https://artifacts.apis.io/ribbon-finance/capabilities/ribbon-finance-capability-edges.yml
  title: Ribbon Finance Business Capability Map
  type: CapabilityMap
  url: capabilities/ribbon-finance-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ribbon-finance/agentic-access/ribbon-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ribbon-finance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ribbon-finance/security/ribbon-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ribbon-finance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ribbon-finance/authentication/ribbon-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ribbon-finance-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ribbon.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aevo.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.aevo.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ribbon-finance
- group: company
  title: ''
  type: Website
  url: https://www.ribbon.finance/
- group: company
  title: ''
  type: Blog
  url: https://ribbonfinance.medium.com/
- group: other
  title: ''
  type: Governance
  url: https://gov.ribbon.finance/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/ribbon-finance/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/ribbon-finance/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/ribbon-finance/refs/heads/main/finops/finops.yml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/ribbon-finance/refs/heads/main/json-ld/ribbon-finance.json
created: '2026-06-14'
description: Ribbon Finance is a DeFi structured products platform that helps users access crypto structured products through automated options strategies. The platform offers Theta Vaults (Decentralized Options Vaults) for covered calls and cash-secured puts, Ribbon Earn for yield optimization, and Ribbon Lend for unsecured lending. Ribbon Finance merged with Aevo, a high-performance Layer-2 order-book decentralized exchange for options and perpetuals trading, providing REST and WebSocket APIs for querying vault performance, options strategies, yield data, and live exchange trading data.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: Ribbon Finance provides a GraphQL API via The Graph protocol, giving developers access to indexed on-chain data for Ribbon Finance Theta Vaults on Ethereum mainnet. The subgraph tracks vault performan
  name: Ribbon Finance GraphQL API
  slug: ribbon-finance-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ribbon-finance.png
layout: provider
modified: '2026-06-14'
name: Ribbon Finance
nav: Providers
network: true
overview: 'Ribbon Finance publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, API Keys API, Instruments API, and 7 more. Tagged areas include DeFi, Finance, Options, Structured Products, and Ethereum.


  The Ribbon Finance catalog on APIs.io includes 1 Spectral governance ruleset.


  Ribbon Finance''s developer surface includes authentication, documentation, API reference, engineering blog, and 11 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 5
rate_limits:
- limit_count: 0
  name: Aevo Websocket
  slug: aevo-websocket
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Ribbon Finance API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: ribbon-finance-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ribbon-finance/ribbon-finance-2026-06-20T193110.png
security:
- kind: authentication
  name: Ribbon Finance Authentication
  slug: ribbon-finance-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Ribbon Finance Domain Security
  slug: ribbon-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ribbon-finance
tags:
- DeFi
- Finance
- Options
- Structured Products
- Ethereum
- Layer 2
- Vault
- Perpetuals
- Yield
website: https://www.ribbon.finance/
---
