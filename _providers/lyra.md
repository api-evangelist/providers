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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Public REST API endpoints for querying market data, instruments, tickers, options boards, implied volatility, settlement history, and liquidity pool analytics without authentication.
  name: Lyra Public REST API
  slug: lyra-public-rest-api
- description: Authenticated REST API endpoints for managing subaccounts, submitting and cancelling orders, transferring collateral and positions, accessing order history, handling RFQs, and performing margin calcul
  name: Lyra Private REST API
  slug: lyra-private-rest-api
- description: WebSocket API for real-time streaming of market data, order book updates, ticker subscriptions, and private account notifications. Authentication uses wallet-signed timestamps via the login endpoint.
  name: Lyra WebSocket API
  slug: lyra-websocket-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.derive.xyz/
- group: auth
  href: https://artifacts.apis.io/lyra/security/lyra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyra-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.derive.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/derivexyz
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/derive
- group: company
  title: ''
  type: Blog
  url: https://insights.derive.xyz/
- group: other
  title: ''
  type: BlockExplorer
  url: https://explorer.lyra.finance
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.derive.xyz/reference/rate-limits
- group: operate
  title: ''
  type: StatusPage
  url: https://status.derive.xyz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://derive.xyz/terms
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/lyra/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/lyra/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/lyra/refs/heads/main/finops/finops.yml
created: '2026-06-14'
description: Lyra (now Derive) is an institutional-grade options AMM protocol built on Ethereum, offering REST and WebSocket APIs for querying options boards, strike prices, implied volatility, trading positions, and liquidity pool analytics. The platform provides onchain options and perpetual futures trading with TradFi-level speed via an OP Stack rollup (Chain ID 957).
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lyra.png
layout: provider
modified: '2026-06-14'
name: Lyra
nav: Providers
network: true
overview: 'Lyra is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Public REST API, and 2 more. Tagged areas include Options, AMM, DeFi, Derivatives, and Implied Volatility.


  Lyra''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 0
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 20.6
      score: 13.7
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 19.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lyra/lyra-2026-06-20T184813.png
security:
- kind: domain-security
  name: Lyra Domain Security
  slug: lyra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lyra
tags:
- Options
- AMM
- DeFi
- Derivatives
- Implied Volatility
- Perpetuals
- Cryptocurrency
- Finance
website: https://www.derive.xyz/
---
