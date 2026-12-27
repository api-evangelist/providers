---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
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
    pagination_ratio: na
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
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Curve Finance Agentic Access
  operation_count: 43
  slug: curve-finance-agentic-access
  summary_line: 43 operations
api_count: 1
apis:
- description: Public read-only REST API used by the Curve UI and third parties. Endpoints cover /getPools/all, /getSubgraphData, /getFactoryAPYs, /getLendingVaults, /getCrvUsdData, and similar. JSON output. No auth
  name: Curve REST API
  slug: rest-api
- description: Curve's primary surface for swaps and liquidity is a set of audited Vyper smart contracts deployed across multiple chains (StableSwap and CryptoSwap pools, factories, gauges, voting escrow, crvUSD, le
  name: Curve Smart Contracts
  slug: smart-contracts
- baseURL: https://api.curve.finance/api
  baseurl_source: declared
  conformant_ops: 0
  description: The crvUSD API from Curve Finance — 6 operation(s) for crvusd.
  name: Curve Finance Crv USD API
  slug: curve-finance-crvusd-api
- baseURL: https://api.curve.finance/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Deprecated API from Curve Finance — 10 operation(s) for deprecated.
  name: Curve Finance Deprecated API
  slug: curve-finance-deprecated-api
- baseURL: https://api.curve.finance/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Gauges API from Curve Finance — 1 operation(s) for gauges.
  name: Curve Finance Gauges API
  slug: curve-finance-gauges-api
- baseURL: https://api.curve.finance/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Lending API from Curve Finance — 3 operation(s) for lending.
  name: Curve Finance Lending API
  slug: curve-finance-lending-api
- baseURL: https://api.curve.finance/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Misc API from Curve Finance — 5 operation(s) for misc.
  name: Curve Finance Misc API
  slug: curve-finance-misc-api
- baseURL: https://api.curve.finance/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Pools API from Curve Finance — 11 operation(s) for pools.
  name: Curve Finance Pools API
  slug: curve-finance-pools-api
- baseURL: https://api.curve.finance/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Tokens API from Curve Finance — 1 operation(s) for tokens.
  name: Curve Finance Tokens API
  slug: curve-finance-tokens-api
- baseURL: https://api.curve.finance/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Volumes and APYs API from Curve Finance — 8 operation(s) for volumes and apys.
  name: Curve Finance Volumes and APYs API
  slug: curve-finance-volumes-and-apys-api
artifact_total: 27
collections:
- collection_type: open
  name: Curve.finance crvUSD API
  slug: open-curve-finance-crvusd-api
- collection_type: open
  name: Curve.finance crvUSD Deprecated API
  slug: open-curve-finance-deprecated-api
- collection_type: open
  name: Curve.finance crvUSD Gauges API
  slug: open-curve-finance-gauges-api
- collection_type: open
  name: Curve.finance crvUSD Lending API
  slug: open-curve-finance-lending-api
- collection_type: open
  name: Curve.finance crvUSD Misc API
  slug: open-curve-finance-misc-api
- collection_type: open
  name: Curve.finance crvUSD Pools API
  slug: open-curve-finance-pools-api
- collection_type: open
  name: Curve.finance crvUSD Tokens API
  slug: open-curve-finance-tokens-api
- collection_type: open
  name: Curve.finance crvUSD Volumes and APYs API
  slug: open-curve-finance-volumes-and-apys-api
- collection_type: open
  name: Curve.finance API
  slug: open-curve-finance
common:
- group: company
  title: ''
  type: Website
  url: https://www.curve.finance/
- group: agent
  href: https://artifacts.apis.io/curve-finance/agentic-access/curve-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/curve-finance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/curve-finance/security/curve-finance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/curve-finance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/curve-finance/security/curve-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curve-finance-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://curve.fi/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.curve.finance/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/curvefi
- group: operate
  title: ''
  type: Forums
  url: https://gov.curve.finance/
- group: commercial
  href: https://artifacts.apis.io/curve-finance/plans/curve-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curve-finance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/curve-finance/rate-limits/curve-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/curve-finance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/curve-finance/finops/curve-finance-finops.yml
  title: ''
  type: FinOps
  url: finops/curve-finance-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.curve.finance/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://news.curve.finance/rss/
created: '2026-05-08'
description: Curve Finance is a DeFi automated market maker (AMM) optimized for low-slippage swaps among stablecoins and pegged assets across multiple chains. Curve maintains a public read-only REST API at api.curve.finance providing pool, gauge, factory, governance, lending, crvUSD, and TVL data. Smart-contract entry points are the primary write path; the REST API is for indexing and analytics.
finops:
- has_sources: true
  method: generated
  name: Curve Finance Finops
  primary_unit: ''
  service_category: DeFi Protocol
  slug: curve-finance-finops
  template: false
graphqls:
- description: Curve Finance exposes on-chain data through The Graph Protocol subgraphs. The primary production subgraph is maintained by Messari and follows the DEX AMM schema standard (version 1.3.0). It indexes p
  name: Curve Finance GraphQL
  slug: curve-finance-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/curve-finance.png
layout: provider
modified: '2026-05-08'
name: Curve Finance
nav: Providers
network: true
overview: 'Curve Finance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Crv USD API, Deprecated API, Gauges API, and 7 more. Tagged areas include Web3, DeFi, Decentralized Exchange, AMM, and Stablecoins.


  The Curve Finance catalog on APIs.io includes 1 Spectral governance ruleset.


  Curve Finance''s developer surface includes developer portal, documentation, GitHub presence, engineering blog, and 9 more developer resources.'
plans:
- name: Curve Finance Plans Pricing
  plan_count: 2
  slug: curve-finance-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Curve Finance Rate Limits
  slug: curve-finance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Curve Finance API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: curve-finance-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 20.6
      score: 21.1
      weight: 0.15
    base: 30.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.2
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/curve-finance/curve-finance-2026-06-20T175354.png
security:
- kind: domain-security
  name: Curve Finance Domain Security
  slug: curve-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Curve Finance Vulnerability Disclosure
  slug: curve-finance-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: curve-finance
tags:
- Web3
- DeFi
- Decentralized Exchange
- AMM
- Stablecoins
- Pegged Assets
- Multi-Chain
- Open Source
website: https://www.curve.finance/
---
