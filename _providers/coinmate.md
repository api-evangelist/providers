---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Coinmate Agentic Access
  operation_count: 56
  slug: coinmate-agentic-access
  summary_line: 56 operations · 32 acting
api_count: 1
apis:
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Account balances, trading fees, sub-account listing and transfers between own accounts
  name: Coinmate Account API
  slug: coinmate-account-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Bitcoin and Lightning Network operations
  name: Coinmate Bitcoin API
  slug: coinmate-bitcoin-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Cardano (ADA) withdrawal and deposit
  name: Coinmate Cardano API
  slug: coinmate-cardano-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Currency and network information
  name: Coinmate Currencies API
  slug: coinmate-currencies-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Ethereum withdrawal and deposit
  name: Coinmate Ethereum API
  slug: coinmate-ethereum-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Bank wire withdrawal
  name: Coinmate FIAT API
  slug: coinmate-fiat-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Transaction, trade, and transfer history
  name: Coinmate History API
  slug: coinmate-history-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Litecoin withdrawal and deposit
  name: Coinmate Litecoin API
  slug: coinmate-litecoin-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Public endpoints — no authentication required
  name: Coinmate Market Data API
  slug: coinmate-market-data-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Order placement, cancellation, and queries
  name: Coinmate Orders API
  slug: coinmate-orders-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Ripple (XRP) withdrawal and deposit
  name: Coinmate Ripple API
  slug: coinmate-ripple-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Solana (SOL) withdrawal and deposit
  name: Coinmate Solana API
  slug: coinmate-solana-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: System-level endpoints
  name: Coinmate System API
  slug: coinmate-system-api
- baseURL: https://coinmate.io/api
  baseurl_source: declared
  description: Generic virtual currency operations (ADA, BTC, ETH, LTC, SOL, USDT, XRP)
  name: Coinmate Virtual Currency API
  slug: coinmate-virtual-currency-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/coinmate/capabilities/coinmate-capability-edges.yml
  title: Coinmate Business Capability Map
  type: CapabilityMap
  url: capabilities/coinmate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coinmate/agentic-access/coinmate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinmate-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/coinmate/rules/coinmate-rules.yml
  title: ''
  type: Spectral
  url: rules/coinmate-rules.yml
- group: design
  href: https://artifacts.apis.io/coinmate/json-ld/coinmate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coinmate-context.jsonld
- group: design
  href: https://artifacts.apis.io/coinmate/vocabulary/coinmate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coinmate-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coinmate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coinmate/data-model/coinmate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinmate-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/coinmate#user-content-vulnerability-disclosure-policy
- group: design
  href: https://artifacts.apis.io/coinmate/errors/coinmate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinmate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinmate/conformance/coinmate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinmate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coinmate/llms/coinmate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinmate-llms.txt
- group: auth
  href: https://artifacts.apis.io/coinmate/well-known/coinmate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coinmate-security.txt
- group: agent
  href: https://artifacts.apis.io/coinmate/well-known/coinmate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinmate-well-known.yml
- group: other
  href: https://artifacts.apis.io/coinmate/hosts/coinmate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinmate-hosts.yml
- group: other
  href: https://artifacts.apis.io/coinmate/vendors/coinmate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinmate-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coinmate.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coinmate.io/api/docs/
- group: auth
  href: https://artifacts.apis.io/coinmate/authentication/coinmate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinmate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coinmate/security/coinmate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinmate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinmate/security/coinmate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinmate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coinmate.io/
created: '2026-11-16'
description: Coinmate is a European cryptocurrency exchange offering trading, recurring buy, and prime services. It provides a public HTTP API for market data, order management, and account operations, documented at docs.coinmate.io. The platform supports fiat deposits, multiple crypto assets, and features a rate‑limited API (100 requests per minute per key). Coinmate aims to be a user‑friendly gateway for investors seeking to buy, sell, and manage digital assets.
json_schemas:
- name: LimitOrderRequest
  property_count: 13
  slug: coinmate-limit-order-request
- name: ReplaceLimitOrderRequest
  property_count: 14
  slug: coinmate-replace-limit-order-request
- name: TradeHistoryRequest
  property_count: 11
  slug: coinmate-trade-history-request
- name: TransactionHistoryRequest
  property_count: 11
  slug: coinmate-transaction-history-request
- name: TransferHistoryRequest
  property_count: 10
  slug: coinmate-transfer-history-request
- name: WithdrawVirtualCurrencyRequest
  property_count: 10
  slug: coinmate-withdraw-virtual-currency-request
jsonld:
- class_count: 89
  name: Coinmate Context
  property_count: 117
  slug: coinmate-context
layout: provider
modified: '2026-11-16'
name: Coinmate
nav: Providers
network: true
overview: 'Coinmate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Bitcoin API, Cardano API, and 11 more. Tagged areas include Cryptocurrency Exchange, Trading Platform, Recurring Buy, Premium Trading, and Czech Market.


  The Coinmate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coinmate''s developer surface includes documentation, API reference, authentication, and 18 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Coinmate API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 3
  slug: coinmate-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 20.6
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 29.7
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Coinmate Authentication
  slug: coinmate-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Coinmate Domain Security
  slug: coinmate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Coinmate Vulnerability Disclosure
  slug: coinmate-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: coinmate-bitcoin-withdrawal
  slug: coinmate-bitcoin-withdrawal
  url: https://artifacts.apis.io/coinmate/skills/coinmate-bitcoin-withdrawal.md
- name: coinmate-ethereum-withdrawal
  slug: coinmate-ethereum-withdrawal
  url: https://artifacts.apis.io/coinmate/skills/coinmate-ethereum-withdrawal.md
- name: coinmate-place-and-fetch-order
  slug: coinmate-place-and-fetch-order
  url: https://artifacts.apis.io/coinmate/skills/coinmate-place-and-fetch-order.md
slug: coinmate
tags:
- Cryptocurrency Exchange
- Trading Platform
- Recurring Buy
- Premium Trading
- Czech Market
website: https://coinmate.io/
---
