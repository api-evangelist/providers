---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://data.pascal.trade
  baseurl_source: declared
  description: Unauthenticated REST read API for Pascal markets, market search, order books, trades, trade and mark-price candles, top holders, server time, usernames, referral codes, and per-account state, fills, t
  name: Pascal REST Read API
  slug: pascal-read-api
- baseURL: https://trade.pascal.trade
  baseurl_source: declared
  description: 'Signed REST write API for Pascal: place, replace, cancel and mass-cancel orders, create and revoke trading keys, withdraw and return collateral, register deposit addresses, and manage referral codes, '
  name: Pascal Write API
  slug: pascal-write-api
- description: 'Order Entry WebSocket (wss://trade.pascal.trade/ws) for signed order placement and cancellation, and Market Data WebSocket (wss://data.pascal.trade/ws) with book, trades, candles, mark-price candles, '
  name: Pascal WebSocket APIs
  slug: pascal-websocket-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/pascal/rate-limits/pascal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pascal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pascal/plans/pascal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pascal-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pascal/rules/pascal-rules.yml
  title: ''
  type: Spectral
  url: rules/pascal-rules.yml
- group: design
  href: https://artifacts.apis.io/pascal/json-ld/pascal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pascal-context.jsonld
- group: design
  href: https://artifacts.apis.io/pascal/vocabulary/pascal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pascal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pascal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pascal/data-model/pascal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pascal-data-model.yml
- group: design
  href: https://artifacts.apis.io/pascal/conventions/pascal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pascal-conventions.yml
- group: design
  href: https://artifacts.apis.io/pascal/conventions/pascal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pascal-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pascal/authentication/pascal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pascal-authentication.yml
- group: operate
  href: https://artifacts.apis.io/pascal/lifecycle/pascal-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pascal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pascal/lifecycle/pascal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pascal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pascal/errors/pascal-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pascal-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pascal/conformance/pascal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pascal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pascal/llms/pascal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pascal-llms.txt
- group: other
  href: https://artifacts.apis.io/pascal/hosts/pascal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pascal-hosts.yml
- group: other
  href: https://artifacts.apis.io/pascal/vendors/pascal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pascal-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.pascal.trade/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pascal.trade/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Pascal-Research-Inc/pascal-python-quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pascal-Research-Inc
- group: start
  title: ''
  type: Login
  url: https://app.pascal.trade/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.pascal.trade/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.pascal.trade/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.pascal.trade/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/pascaldottrade
- group: auth
  href: https://artifacts.apis.io/pascal/security/pascal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pascal-domain-security.yml
created: '2026-12-23'
description: 'Pascal (Pascal Research Inc.; its Terms of Service name Koganei Maru Ltd. as the operating company) is a noncustodial prediction market exchange on Solana. Traders post USDC collateral in a Solana program and submit Ed25519-signed orders to an offchain matching engine, which settles matched trades onchain. Pascal publishes public REST and WebSocket APIs: an unauthenticated read API for markets, order books, trades, candles and account history, and a signed write API for order placement, cancellation, trading-key lifecycle, withdrawals and referrals. Backed by Union Square Ventures.'
image: https://www.pascal.trade/opengraph-image.jpg?opengraph-image.ab525445.jpg
json_schemas:
- name: GetApiV1AccountsOwnerBioResponse
  property_count: 5
  slug: pascal-get-api-v1-accounts-owner-bio-response
- name: GetApiV1AccountsOwnerReferralsResponse
  property_count: 11
  slug: pascal-get-api-v1-accounts-owner-referrals-response
- name: GetApiV1TradersSearchResponse
  property_count: 4
  slug: pascal-get-api-v1-traders-search-response
- name: PostApiV1CancelsResponse
  property_count: 5
  slug: pascal-post-api-v1-cancels-response
- name: PostApiV1MassCancelsResponse
  property_count: 5
  slug: pascal-post-api-v1-mass-cancels-response
- name: PostApiV1OrdersResponse
  property_count: 2
  slug: pascal-post-api-v1-orders-response
jsonld:
- class_count: 26
  name: Pascal Context
  property_count: 40
  slug: pascal-context
layout: provider
modified: '2026-12-23'
name: Pascal
nav: Providers
network: true
overview: 'Pascal is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including REST Read API, Write API, and 1 more. Tagged areas include Company, Prediction Markets, Trading, Exchange, and Solana.


  The Pascal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pascal''s developer surface includes authentication, documentation, getting-started guide, and 24 more developer resources.'
plans:
- name: Pascal Plans Pricing
  plan_count: 1
  slug: pascal-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: Pascal Rate Limits
  slug: pascal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Pascal API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: pascal-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 20.6
      score: 28.6
      weight: 0.15
    base: 39.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.29
  coverage:
    artifact_dirs: 24
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 34.3
    discoverability: 78.6
    operational_transparency: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pascal Authentication
  slug: pascal-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Pascal Domain Security
  slug: pascal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: pascal-look-up-market
  slug: pascal-look-up-market
  url: https://artifacts.apis.io/pascal/skills/pascal-look-up-market.md
- name: pascal-place-and-cancel-order
  slug: pascal-place-and-cancel-order
  url: https://artifacts.apis.io/pascal/skills/pascal-place-and-cancel-order.md
slug: pascal
tags:
- Company
- Prediction Markets
- Trading
- Exchange
- Solana
- Cryptocurrency
- Market Data
- WebSocket
website: https://www.pascal.trade/
---
