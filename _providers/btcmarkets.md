---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: BTC Markets Agentic Access
  operation_count: 35
  slug: btcmarkets-agentic-access
  summary_line: 35 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.btcmarkets.net
  baseurl_source: declared
  description: The Account APIs API from BTC Markets — 4 operation(s) for account apis.
  name: BTC Markets Account APIs API
  slug: btcmarkets-account-apis-api
- baseURL: https://api.btcmarkets.net
  baseurl_source: declared
  description: The Batch Order APIs API from BTC Markets — 2 operation(s) for batch order apis.
  name: BTC Markets Batch Order APIs API
  slug: btcmarkets-batch-order-apis-api
- baseURL: https://api.btcmarkets.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Fund Management APIs API from BTC Markets — 9 operation(s) for fund management apis.
  name: BTC Markets Fund Management APIs API
  slug: btcmarkets-fund-management-apis-api
- baseURL: https://api.btcmarkets.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Market Data APIs API from BTC Markets — 7 operation(s) for market data apis.
  name: BTC Markets Market Data APIs API
  slug: btcmarkets-market-data-apis-api
- baseURL: https://api.btcmarkets.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Misc APIs API from BTC Markets — 1 operation(s) for misc apis.
  name: BTC Markets Misc APIs API
  slug: btcmarkets-misc-apis-api
- baseURL: https://api.btcmarkets.net
  baseurl_source: declared
  description: The Order Placement APIs API from BTC Markets — 2 operation(s) for order placement apis.
  name: BTC Markets Order Placement APIs API
  slug: btcmarkets-order-placement-apis-api
- baseURL: https://api.btcmarkets.net
  baseurl_source: declared
  description: The Report APIs API from BTC Markets — 2 operation(s) for report apis.
  name: BTC Markets Report APIs API
  slug: btcmarkets-report-apis-api
- baseURL: https://api.btcmarkets.net
  baseurl_source: declared
  description: The Trade APIs API from BTC Markets — 2 operation(s) for trade apis.
  name: BTC Markets Trade APIs API
  slug: btcmarkets-trade-apis-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/btcmarkets/capabilities/btcmarkets-capability-edges.yml
  title: BTC Markets Business Capability Map
  type: CapabilityMap
  url: capabilities/btcmarkets-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/btcmarkets/rate-limits/btcmarkets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/btcmarkets-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/btcmarkets/agentic-access/btcmarkets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/btcmarkets-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/btcmarkets/rules/btcmarkets-rules.yml
  title: ''
  type: Spectral
  url: rules/btcmarkets-rules.yml
- group: design
  href: https://artifacts.apis.io/btcmarkets/json-ld/btcmarkets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/btcmarkets-context.jsonld
- group: design
  href: https://artifacts.apis.io/btcmarkets/vocabulary/btcmarkets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/btcmarkets-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/btcmarkets/data-model/btcmarkets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/btcmarkets-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.btcmarkets.net/
- group: design
  href: https://artifacts.apis.io/btcmarkets/errors/btcmarkets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/btcmarkets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/btcmarkets/conformance/btcmarkets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/btcmarkets-conformance.yml
- group: auth
  href: https://artifacts.apis.io/btcmarkets/well-known/btcmarkets-v3-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/btcmarkets-v3-security.txt
- group: auth
  href: https://artifacts.apis.io/btcmarkets/well-known/btcmarkets-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/btcmarkets-status-security.txt
- group: auth
  href: https://artifacts.apis.io/btcmarkets/well-known/btcmarkets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/btcmarkets-security.txt
- group: auth
  href: https://artifacts.apis.io/btcmarkets/well-known/btcmarkets-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/btcmarkets-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/btcmarkets/well-known/btcmarkets-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/btcmarkets-app-security.txt
- group: auth
  href: https://artifacts.apis.io/btcmarkets/well-known/btcmarkets-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/btcmarkets-api-security.txt
- group: agent
  href: https://artifacts.apis.io/btcmarkets/well-known/btcmarkets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/btcmarkets-well-known.yml
- group: other
  href: https://artifacts.apis.io/btcmarkets/hosts/btcmarkets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/btcmarkets-hosts.yml
- group: other
  href: https://artifacts.apis.io/btcmarkets/vendors/btcmarkets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/btcmarkets-vendors.yml
- group: build
  href: https://artifacts.apis.io/btcmarkets/packages/btcmarkets-packages.yml
  title: ''
  type: SDKs
  url: packages/btcmarkets-packages.yml
- group: build
  href: https://artifacts.apis.io/btcmarkets/packages/btcmarkets-packages.yml
  title: ''
  type: Packages
  url: packages/btcmarkets-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.btcmarkets.net/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.btcmarkets.net/blog/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.btcmarkets.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.btcmarkets.net/prices
- group: start
  title: ''
  type: Login
  url: https://app.btcmarkets.net/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BTCMarkets
- group: auth
  href: https://artifacts.apis.io/btcmarkets/security/btcmarkets-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/btcmarkets-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/btcmarkets/security/btcmarkets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/btcmarkets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/btcmarkets/security/btcmarkets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/btcmarkets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.btcmarkets.net
- group: docs
  title: ''
  type: Documentation
  url: https://docs.btcmarkets.net/
- group: company
  title: ''
  type: Blog
  url: https://www.btcmarkets.net/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.btcmarkets.net/
- group: operate
  title: ''
  type: Support
  url: https://support.btcmarkets.net/
- group: commercial
  href: https://artifacts.apis.io/btcmarkets/terms/btcmarkets-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/btcmarkets-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/btcmarkets/privacy/btcmarkets-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/btcmarkets-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/btcmarkets/compliance/btcmarkets-compliance.yml
  title: ''
  type: Attestations
  url: compliance/btcmarkets-compliance.yml
- group: other
  href: https://artifacts.apis.io/btcmarkets/eligibility/btcmarkets-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/btcmarkets-eligibility.yml
created: '2026-10-13'
description: BTC Markets is an Australian cryptocurrency exchange. Its public v3 REST API at api.btcmarkets.net covers market data (markets, tickers, order books, trades, candles), trading (orders, batch orders, trades), funding (deposits, withdrawals, transfers, addresses) and account data (balances, fees, transactions, reports), with a WebSocket feed at wss://socket.btcmarkets.net/v2 and a FIX API.
image: https://assets.btcmarkets.net/images/marketing/og-images/og-default.jpg
json_schemas:
- name: CancelOrderResponse
  property_count: 2
  slug: btcmarkets-cancel-order-response
- name: CreateReportRequest
  property_count: 2
  slug: btcmarkets-create-report-request
- name: CreateWithdrawRequest
  property_count: 10
  slug: btcmarkets-create-withdraw-request
- name: Order
  property_count: 16
  slug: btcmarkets-order
- name: PlaceOrderRequest
  property_count: 11
  slug: btcmarkets-place-order-request
- name: ReplaceOrderRequest
  property_count: 3
  slug: btcmarkets-replace-order-request
jsonld:
- class_count: 13
  name: Btcmarkets Context
  property_count: 31
  slug: btcmarkets-context
layout: provider
modified: '2026-10-13'
name: BTC Markets
nav: Providers
network: true
overview: 'BTC Markets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account APIs API, Batch Order APIs API, Fund Management APIs API, and 5 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Market Data.


  The BTC Markets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BTC Markets'' developer surface includes pricing, documentation, engineering blog, support, and 35 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 8
  name: BTC Markets Rate Limits
  slug: btcmarkets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: BTC Markets API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: btcmarkets-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.33
      facet: regulatory
      mean: 20.6
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.09
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/btcmarkets/btcmarkets-2026-11-03T122710.png
security:
- kind: domain-security
  name: BTC Markets Domain Security
  slug: btcmarkets-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BTC Markets Vulnerability Disclosure
  slug: btcmarkets-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: BTC Markets Trust Center
  slug: btcmarkets-trust-center
  summary_line: ISO 27001
slug: btcmarkets
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Market Data
- Australia
website: https://www.btcmarkets.net
---
