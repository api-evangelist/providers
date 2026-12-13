---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Blockchain.com Agentic Access
  operation_count: 66
  slug: blockchain.com-agentic-access
  summary_line: 66 operations · 5 acting
api_count: 11
apis:
- description: Real-time WebSocket gateway for the Blockchain.com Exchange. Anonymous channels stream heartbeat, L2/L3 order books, prices, symbols, ticker and trades; authenticated channels cover auth, balances and
  name: Blockchain.com Exchange WebSocket API
  slug: blockchaincom-exchange-websocket-api
- description: Free JSON API over the Blockchain.com Explorer data set — single blocks, transactions, addresses, unspent outputs, block height and latest block queries for Bitcoin.
  name: Blockchain Data API
  slug: blockchain-data-api
- description: Plain-text query API returning single values for blockchain statistics such as block count, difficulty, hash rate, total bitcoins in circulation, market cap and address balances.
  name: Blockchain.com Simple Query API
  slug: blockchaincom-simple-query-api
- description: Ticker and currency-conversion API returning bitcoin exchange rates across major fiat currencies, aggregated from the major exchanges.
  name: Blockchain.com Exchange Rates API
  slug: blockchaincom-exchange-rates-api
- description: JSON/CSV feed behind the Blockchain.com charts and stats pages — per-chart time series, network statistics, and mining pool distribution.
  name: Blockchain.com Charts and Statistics API
  slug: blockchaincom-charts-and-statistics-api
- description: Low-latency streaming socket channel providing notifications on new bitcoin blocks, unconfirmed transactions and watched addresses via the unconfirmed_sub, blocks_sub and addr_sub subscription operati
  name: Blockchain.com Explorer WebSocket API
  slug: blockchaincom-explorer-websocket-api
- baseURL: https://api.blockchain.com/nft-market-api
  baseurl_source: declared
  description: Public backend service for NFT market data, returning NFT assets owned by an address and individual asset lookups by network, contract address and token id. Publishes a Swagger 2.0 definition at its d
  name: Blockchain.com NFT Market API
  slug: blockchaincom-nft-market-api
- description: OAuth 2.0 resource gateway that lets a third-party app read a consenting user's Blockchain.com custodial wallet data. Two endpoints are documented — transaction history (scope read_transactions, up to
  name: Blockchain.com OAuth Resources API
  slug: blockchaincom-oauth-resources-api
- description: Open-source Wallet API service (service-my-wallet-v3) that runs locally and exposes HTTP endpoints for creating wallets, sending payments, and checking balances against Blockchain.com wallets, plus th
  name: Blockchain.com Wallet API
  slug: blockchaincom-wallet-api
- baseURL: https://api.blockchain.info/partner-gateway/partner-api
  baseurl_source: contract
  description: Available currencies, regions, and payment methods for the partner account.
  name: Blockchain.com Eligibility API
  slug: blockchain.com-eligibility-api
- baseURL: https://api.blockchain.info/nft-market-api
  baseurl_source: contract
  description: The nft API from Blockchain.com — 1 operation(s) for nft.
  name: Blockchain.com Nft API
  slug: blockchain.com-nft-api
- baseURL: https://api.blockchain.info/nft-market-api
  baseurl_source: contract
  description: The nft_v2 API from Blockchain.com — 2 operation(s) for nft_v2.
  name: Blockchain.com Nft V2 API
  slug: blockchain.com-nft-v2-api
- baseURL: https://api.blockchain.info/partner-gateway/partner-api
  baseurl_source: contract
  description: Order listing and lookup.
  name: Blockchain.com Orders API
  slug: blockchain.com-orders-api
- baseURL: https://api.blockchain.com/v3/exchange
  baseurl_source: declared
  description: Get account status and initiate deposits and withdrawals
  name: Blockchain.com Payments API
  slug: blockchain.com-payments-api
- baseURL: https://api.blockchain.info/nft-market-api
  baseurl_source: contract
  description: The Public API from Blockchain.com — 3 operation(s) for public.
  name: Blockchain.com Public API
  slug: blockchain.com-public-api
- baseURL: https://api.blockchain.info/partner-gateway/partner-api
  baseurl_source: contract
  description: Real-time buy quotes.
  name: Blockchain.com Quote API
  slug: blockchain.com-quote-api
- baseURL: https://api.blockchain.com/v3/exchange
  baseurl_source: declared
  description: Post orders and get information about historical trades
  name: Blockchain.com Trading API
  slug: blockchain.com-trading-api
- baseURL: https://api.blockchain.com/v3/exchange
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve current prices and markets
  name: Blockchain.com Unauthenticated API
  slug: blockchain.com-unauthenticated-api
- description: Real-time WebSocket APIs covering two distinct surfaces — the Bitcoin / blockchain.info explorer socket (unconfirmed transactions, new blocks, per-address activity) and the Blockchain.com Exchange mer
  name: Blockchain.com WebSocket APIs
  slug: blockchaincom-websocket-apis
- description: 'Partner API for embedding Blockchain.com crypto purchases. Covers authentication, eligibility (supported currencies / regions), quotes (pricing for crypto transactions), and order state. Rate-limited '
  name: Blockchain.com Pay Partner API
  slug: blockchaincom-pay-partner-api
- baseURL: https://api.blockchain.info
  baseurl_source: declared
  description: Bitcoin address summaries and unspent outputs.
  name: Blockchain.com Addresses API
  slug: blockchain.com-addresses-api
- baseURL: https://api.blockchain.info
  baseurl_source: declared
  description: Bitcoin block lookups and the latest block.
  name: Blockchain.com Blocks API
  slug: blockchain.com-blocks-api
- baseURL: https://api.blockchain.info
  baseurl_source: declared
  description: Historical time-series datasets for Bitcoin network metrics.
  name: Blockchain.com Charts API
  slug: blockchain.com-charts-api
- baseURL: https://api.blockchain.info
  baseurl_source: declared
  conformant_ops: 0
  description: Bitcoin exchange rates and fiat conversion.
  name: Blockchain.com Market Data API
  slug: blockchain.com-market-data-api
- baseURL: https://api.blockchain.info
  baseurl_source: declared
  description: Simple network metrics — difficulty, block height, supply, ETA, averages.
  name: Blockchain.com Network API
  slug: blockchain.com-network-api
- baseURL: https://api.blockchain.info
  baseurl_source: declared
  conformant_ops: 0
  description: Mining pool distribution.
  name: Blockchain.com Pools API
  slug: blockchain.com-pools-api
- baseURL: https://api.blockchain.info
  baseurl_source: declared
  conformant_ops: 1
  description: Real-time blockchain statistics.
  name: Blockchain.com Stats API
  slug: blockchain.com-stats-api
- baseURL: https://api.blockchain.info
  baseurl_source: declared
  description: Bitcoin transaction lookups.
  name: Blockchain.com Transactions API
  slug: blockchain.com-transactions-api
artifact_total: 49
asyncapis:
- description: ''
  name: Blockchain.Com Event Surface
  slug: blockchain.com-event-surface
collections:
- collection_type: open
  name: Blockchain.com Pay Partner Eligibility API
  slug: open-blockchain
- collection_type: open
  name: Market Nft API
  slug: open-blockchain
- collection_type: open
  name: NFT Market Nft V2 API
  slug: open-blockchain
- collection_type: open
  name: Blockchain.com Pay Partner Orders API
  slug: open-blockchain
- collection_type: open
  name: Blockchain.com Exchange REST Payments API
  slug: open-blockchain
- collection_type: open
  name: NFT Market Public API
  slug: open-blockchain
- collection_type: open
  name: Blockchain.com Pay Partner Quote API
  slug: open-blockchain
- collection_type: open
  name: Blockchain.com Exchange REST Trading API
  slug: open-blockchain
- collection_type: open
  name: Blockchain.com Exchange REST Unauthenticated API
  slug: open-blockchain
common:
- group: agent
  href: https://artifacts.apis.io/blockchain.com/mcp/blockchain.com-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/blockchain.com-mcp.yml
- group: other
  href: https://artifacts.apis.io/blockchain.com/overlays/blockchain.com-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blockchain.com-exchange-overlay.yaml
- group: build
  href: https://artifacts.apis.io/blockchain.com/packages/blockchain.com-packages.yml
  title: ''
  type: Packages
  url: packages/blockchain.com-packages.yml
- group: build
  href: https://artifacts.apis.io/blockchain.com/packages/blockchain.com-packages.yml
  title: ''
  type: SDKs
  url: packages/blockchain.com-packages.yml
- group: agent
  href: https://artifacts.apis.io/blockchain.com/well-known/blockchain.com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockchain.com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/blockchain.com/well-known/blockchain.com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blockchain.com-security.txt
- group: design
  href: https://artifacts.apis.io/blockchain.com/conventions/blockchain.com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blockchain.com-conventions.yml
- group: design
  href: https://artifacts.apis.io/blockchain.com/lifecycle/blockchain.com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blockchain.com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blockchain.com/conformance/blockchain.com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blockchain.com-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.blockchain.com/legal/licenses
- group: design
  href: https://artifacts.apis.io/blockchain.com/errors/blockchain.com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blockchain.com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blockchain.com/data-model/blockchain.com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blockchain.com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/blockchain.com/scopes/blockchain.com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blockchain.com-scopes.yml
- group: design
  href: https://artifacts.apis.io/blockchain.com/components/blockchain.com-components.yml
  title: ''
  type: Components
  url: components/blockchain.com-components.yml
- group: operate
  href: https://artifacts.apis.io/blockchain.com/rate-limits/blockchain.com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blockchain.com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/blockchain.com/asyncapi/blockchain.com-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/blockchain.com-event-surface.yml
- group: agent
  href: https://artifacts.apis.io/blockchain.com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/blockchain.com/agentic-access/blockchain.com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blockchain.com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blockchain.com/security/blockchain.com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blockchain.com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blockchain.com/security/blockchain.com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockchain.com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blockchain.com/authentication/blockchain.com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockchain.com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.blockchain.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.blockchain.com/explorer/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blockchain.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.blockchain.com/v3/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blockchain.com/pay/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.blockchain.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blockchain
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blockchain.com/prices
- group: start
  title: ''
  type: SignUp
  url: https://login.blockchain.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blockchain.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blockchain.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.blockchain.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blockchain.com/
- group: auth
  title: ''
  type: Security
  url: https://www.blockchain.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/blockchain.com/llms/blockchain.com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockchain.com-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.blockchain.com/api
- group: commercial
  href: https://artifacts.apis.io/blockchain.com/terms/blockchain.com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blockchain.com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blockchain.com/compliance/blockchain.com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blockchain.com-compliance.yml
- group: other
  href: https://artifacts.apis.io/blockchain.com/eligibility/blockchain.com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blockchain.com-eligibility.yml
created: '2026-08-02'
description: Blockchain.com is a cryptocurrency financial services company that operates the Blockchain.com Explorer (one of the longest-running Bitcoin block explorers), a self-custody and custodial wallet, an institutional spot exchange, and Blockchain.com Pay, an embeddable fiat-to-crypto on-ramp and off-ramp for partners. Its public API surface spans the Exchange REST API (market data, trading, deposits and withdrawals, authenticated with an X-API-Token header), a FIX-named WebSocket trading and market-data gateway, the Pay Partner API (eligibility, quotes and orders, authenticated with public and private API key headers plus order webhooks), the free Blockchain Data, Simple Query, Exchange Rates and Charts & Statistics APIs on blockchain.info, a real-time blockchain WebSocket notification stream, an NFT Market API, and the open-source Wallet API service (service-my-wallet-v3) with first-party client libraries for Python, Node.js, Ruby, PHP and Java.
image: https://www.blockchain.com/static/apple-touch-icon.png
json_schemas:
- name: Blockchain.Com Pay Webhook Event
  property_count: 26
  slug: blockchain.com-pay-webhook-event
layout: provider
modified: '2026-08-02'
name: Blockchain.com
nav: Providers
network: true
overview: 'Blockchain.com publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including NFT Market API, Eligibility API, Nft API, and 25 more. Tagged areas include Cryptocurrency, Bitcoin, Blockchain, Exchange, and Trading.


  The Blockchain.com catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Blockchain.com''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 33 more developer resources.'
random_paper: 3
rate_limits:
- limit_count: 2
  name: Blockchain.com Rate Limits
  slug: blockchain.com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Blockchain.com API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 11
  slug: blockchain.com-rules
scopes:
- name: Blockchain.com Scopes
  scope_count: 2
  slug: blockchain.com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 19.5
      score: 41.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.25
  coverage:
    artifact_dirs: 36
    catalog_earned: 57.9
    catalog_earned_first_party: 8.0
    catalog_gap: 57.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.4
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 44.5
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 47.1
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blockchain.com/blockchain.com-2026-08-07T162627.png
security:
- kind: authentication
  name: Blockchain.com Authentication
  slug: blockchain.com-authentication
  summary_line: apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: Blockchain.com Domain Security
  slug: blockchain.com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Blockchain.com Vulnerability Disclosure
  slug: blockchain.com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Fund and withdraw from a Blockchain.com Exchange account
  slug: blockchain.com-exchange-deposit-and-withdraw
- name: Place and manage an order on the Blockchain.com Exchange
  slug: blockchain.com-exchange-place-and-manage-order
- name: Quote a crypto purchase and track the order with Blockchain.com Pay
  slug: blockchain.com-pay-quote-and-track-order
slug: blockchain.com
tags:
- Cryptocurrency
- Bitcoin
- Blockchain
- Exchange
- Trading
- Market Data
- Payments
- On-Ramp
- Wallets
- Block Explorer
- Fintech
- Webhook
- Data
website: https://www.blockchain.com/
---
