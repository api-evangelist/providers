---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
  score: 20.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dopex Agentic Access
  operation_count: 20
  slug: dopex-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- description: REST API for liquidity providers participating in Dopex CLAMM vaults. Exposes endpoints to prepare deposit transaction calldata, query current LP positions for a given wallet address, retrieve deposit
  name: Dopex LP Management API
  slug: lp-management-api
- description: REST API for querying xSYK (escrowed SYK) staking and vesting positions for a given account address. Returns details of vested and staked xSYK allocations including total allocation amounts and pendin
  name: Dopex xSYK Staking Positions API
  slug: xsyk-staking-api
- baseURL: https://api.stryke.xyz
  baseurl_source: declared
  description: The deposit API from Dopex — 3 operation(s) for deposit.
  name: Dopex Deposit API
  slug: dopex-deposit-api
- baseURL: https://api.stryke.xyz
  baseurl_source: declared
  description: The exercise API from Dopex — 2 operation(s) for exercise.
  name: Dopex Exercise API
  slug: dopex-exercise-api
- baseURL: https://api.stryke.xyz
  baseurl_source: declared
  description: The option-markets API from Dopex — 2 operation(s) for option-markets.
  name: Dopex Option Markets API
  slug: dopex-option-markets-api
- baseURL: https://api.stryke.xyz
  baseurl_source: declared
  description: The purchase API from Dopex — 3 operation(s) for purchase.
  name: Dopex Purchase API
  slug: dopex-purchase-api
- baseURL: https://api.stryke.xyz
  baseurl_source: declared
  description: The stats API from Dopex — 7 operation(s) for stats.
  name: Dopex Stats API
  slug: dopex-stats-api
- baseURL: https://api.stryke.xyz
  baseurl_source: declared
  description: The strikes-chain API from Dopex — 1 operation(s) for strikes-chain.
  name: Dopex Strikes Chain API
  slug: dopex-strikes-chain-api
- baseURL: https://api.stryke.xyz
  baseurl_source: declared
  description: The withdraw API from Dopex — 1 operation(s) for withdraw.
  name: Dopex Withdraw API
  slug: dopex-withdraw-api
- baseURL: https://api.stryke.xyz
  baseurl_source: declared
  description: The xSYK API from Dopex — 1 operation(s) for xsyk.
  name: Dopex xSYK API
  slug: dopex-xsyk-api
artifact_total: 33
collections:
- collection_type: open
  name: Stryke deposit API
  slug: open-dopex-deposit-api
- collection_type: open
  name: Stryke deposit exercise API
  slug: open-dopex-exercise-api
- collection_type: open
  name: Stryke deposit option-markets API
  slug: open-dopex-option-markets-api
- collection_type: open
  name: Stryke deposit purchase API
  slug: open-dopex-purchase-api
- collection_type: open
  name: Stryke deposit stats API
  slug: open-dopex-stats-api
- collection_type: open
  name: Stryke deposit strikes-chain API
  slug: open-dopex-strikes-chain-api
- collection_type: open
  name: Stryke deposit withdraw API
  slug: open-dopex-withdraw-api
- collection_type: open
  name: Stryke deposit xSYK API
  slug: open-dopex-xsyk-api
common:
- group: agent
  href: https://artifacts.apis.io/dopex/agentic-access/dopex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dopex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dopex/security/dopex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dopex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stryke.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stryke.xyz
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.dopex.io
- group: docs
  title: ''
  type: LegacyDocs
  url: https://docs.dopex.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/stryke-xyz
- group: build
  title: Legacy SDK (dopex-io/elvarg)
  type: GitHub
  url: https://github.com/dopex-io/elvarg
- group: company
  title: ''
  type: Blog
  url: https://teamdopex.medium.com
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/stryke
- group: other
  title: ''
  type: X
  url: https://twitter.com/stryke_xyz
- group: commercial
  href: https://artifacts.apis.io/dopex/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/dopex/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dopex/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: other
  title: ''
  type: Audits
  url: https://docs.stryke.xyz/security-audits
- group: auth
  title: ''
  type: BugBounty
  url: https://docs.stryke.xyz/bug-bounty
created: '2026-06-14'
description: Dopex (Decentralized Options Exchange) is a DeFi protocol built on Arbitrum that enables users to trade and write options through Single Staking Option Vaults (SSOV). The protocol uses a dual-token model — DPX (governance and fee accrual) and rDPX (rebate token) — and prices options on-chain using the Black-Scholes formula with implied volatility sourced via Chainlink adapters. SSOVs allow liquidity providers to lock collateral for monthly epochs and sell call or put options at defined strike prices, earning premiums plus base DeFi yield. Dopex has since evolved into Stryke (stryke.xyz), which extends the model with Concentrated Liquidity AMM Options (CLAMM) and cross-chain support via LayerZero and Chainlink CCIP. The REST API (api.stryke.xyz) exposes endpoints for option market data, strike chains, LP position management, trade history, and xSYK staking positions, supporting integrators building on-chain options products and analytics on Arbitrum and other EVM chains.
examples:
- key_count: 3
  name: Purchase Quote Response
  slug: purchase-quote-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dopex.png
json_schemas:
- name: OptionMarketsResponseDtoV2
  property_count: 18
  slug: OptionMarketsResponseDtoV2
- name: PurchasePositionMetaDto
  property_count: 4
  slug: PurchasePositionMetaDto
- name: PurchasePositionMetaHandlerDto
  property_count: 4
  slug: PurchasePositionMetaHandlerDto
- name: PurchasePositionsResponseDto
  property_count: 6
  slug: PurchasePositionsResponseDto
- name: QuoteResponseDto
  property_count: 3
  slug: QuoteResponseDto
- name: TokenDto
  property_count: 3
  slug: TokenDto
- name: UserXSykDataResponseDto
  property_count: 3
  slug: UserXSykDataResponseDto
- name: VestPositionsResponseDto
  property_count: 7
  slug: VestPositionsResponseDto
layout: provider
modified: '2026-06-14'
name: Dopex
nav: Providers
network: true
overview: 'Dopex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Deposit API, Exercise API, Option Markets API, and 7 more. Tagged areas include DeFi, Decentralized Options, SSOV, Options Exchange, and Arbitrum.


  The Dopex catalog on APIs.io includes 1 Spectral governance ruleset.


  Dopex''s developer surface includes documentation, GitHub presence, engineering blog, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 24
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dopex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dopex-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 24.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.3
    catalog_earned_first_party: 0.0
    catalog_gap: 75.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 42.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 19.0
  previous_composite: 22.4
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
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dopex/dopex-2026-06-20T180154.png
security:
- kind: domain-security
  name: Dopex Domain Security
  slug: dopex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dopex
tags:
- DeFi
- Decentralized Options
- SSOV
- Options Exchange
- Arbitrum
- DPX
- rDPX
- Staking
- Implied Volatility
- Black-Scholes
- Options Pricing
- CLAMM
- Cryptocurrency
- Web3
- EVM
website: https://www.stryke.xyz
---
