---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-12'
api_count: 7
apis:
- description: REST and WebSocket endpoints for order book trading, algo orders, block trading, spread trading, and copy trading across spot, futures, options, and perpetual swap instruments.
  name: OKX Trading API
  slug: okx-trading-api
- description: Public REST and WebSocket endpoints delivering real-time and historical market data including order books, tickers, candlesticks, trades, funding rates, open interest, and trading statistics.
  name: OKX Market Data API
  slug: okx-market-data-api
- description: Private endpoints for managing trading accounts, viewing balances and positions, adjusting leverage, and configuring risk settings.
  name: OKX Account API
  slug: okx-account-api
- description: Endpoints for managing asset deposits, withdrawals, and internal transfers between trading and funding accounts.
  name: OKX Funding Account API
  slug: okx-funding-account-api
- description: Endpoints for creating and managing sub-accounts, transferring assets between sub-accounts, and viewing sub-account trading activity.
  name: OKX Sub-Account API
  slug: okx-sub-account-api
- description: Endpoints for on-chain earning, staking, simple earn, and lending products available through the OKX platform.
  name: OKX Financial Products API
  slug: okx-financial-products-api
- description: Developer APIs for OKX Web3 wallet integration, including multi-chain transaction signing, DEX aggregation across 500+ DEXs on 20+ networks, and on-chain account management.
  name: OKX Wallet API (Onchain OS)
  slug: okx-wallet-api-onchain-os
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/okx/json-ld/okx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/okx-context.jsonld
- group: agent
  href: https://artifacts.apis.io/okx/llms/okx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/okx-llms.txt
- group: agent
  href: https://artifacts.apis.io/okx/well-known/okx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/okx-well-known.yml
- group: other
  href: https://artifacts.apis.io/okx/hosts/okx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okx-hosts.yml
- group: build
  href: https://artifacts.apis.io/okx/integrations/okx-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/okx-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/okx/vendors/okx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/okx-vendors.yml
- group: build
  href: https://artifacts.apis.io/okx/packages/okx-packages.yml
  title: ''
  type: SDKs
  url: packages/okx-packages.yml
- group: build
  href: https://artifacts.apis.io/okx/packages/okx-packages.yml
  title: ''
  type: Packages
  url: packages/okx-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.okx.com/en-us/help/terms-of-service-us
- group: operate
  title: ''
  type: Support
  url: https://www.okx.com/en-us/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.okx.com/en-us/help/privacy-policy-statement
- group: start
  title: ''
  type: Login
  url: https://app.okx.com/en-us/account/login
- group: auth
  href: https://artifacts.apis.io/okx/security/okx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.okx.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.okx.com/docs-v5/en/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/okx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/okxofficial
- group: company
  title: ''
  type: Blog
  url: https://www.okx.com/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://www.okx.com/fees
- group: operate
  title: ''
  type: StatusPage
  url: https://www.okx.com/status
- group: other
  title: ''
  type: X
  url: https://x.com/okx
- group: commercial
  href: https://artifacts.apis.io/okx/plans/okx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/okx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/okx/rate-limits/okx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/okx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/okx/finops/okx-finops.yml
  title: ''
  type: FinOps
  url: finops/okx-finops.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.okx.com/docs-v5/log_en/
- group: auth
  title: ''
  type: Authentication
  url: https://www.okx.com/docs-v5/en/#overview-api-key-creation
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/okx/onchainos-skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/okx/agent-skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/okx/agent-trade-kit
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/okx/plugin-store
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/okx/dapp-connect-agenticwallet
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/okx/ai-builder-openapi-md
coverage:
  checked: '2026-12-10'
  detail: Documentation pages provide API URLs but no OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://www.okx.com/docs-v5/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Global cryptocurrency exchange providing a comprehensive REST and WebSocket API for spot and derivatives trading, account management, market data, funding, sub-account operations, block trading, and on-chain wallet services.
finops:
- has_sources: false
  method: generated
  name: OKX Finops
  primary_unit: ''
  service_category: ''
  slug: okx-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/okx.png
jsonld:
- class_count: 14
  name: Okx Context
  property_count: 40
  slug: okx-context
layout: provider
modified: '2026-06-13'
name: OKX
nav: Providers
network: true
overview: 'OKX is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Trading API, and 6 more. Tagged areas include Cryptocurrency, Exchange, Trading, Derivatives, and Spot Trading.


  The OKX catalog on APIs.io includes 1 JSON-LD context.


  OKX''s developer surface includes support, documentation, engineering blog, pricing, changelog, authentication, and 26 more developer resources.'
plans:
- name: OKX Plans Pricing
  plan_count: 6
  slug: okx-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 11
  name: OKX Rate Limits
  slug: okx-rate-limits
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 20.6
      score: 23.1
      weight: 0.15
    base: 40.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.86
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.2
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 46.0
    developer_ergonomics: 41.2
    discoverability: 69.6
    operational_transparency: 40.5
  previous_composite: 30.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/okx/okx-2026-06-20T190651.png
security:
- kind: domain-security
  name: OKX Domain Security
  slug: okx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: okx
tags:
- Cryptocurrency
- Exchange
- Trading
- Derivatives
- Spot Trading
- Futures
- Options
- Market Data
- Web3
- Blockchain
- Wallets
website: https://www.okx.com
---
