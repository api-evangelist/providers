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
  score: 24.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: WebSockets feed for order book and ticker data, documented with samples in the independentreserve/websockets GitHub repository.
  name: Independent Reserve WebSockets API
  slug: independent-reserve-websockets
- baseURL: https://api.independentreserve.com
  baseurl_source: declared
  description: The Private API from Independent Reserve — 18 operation(s) for private.
  name: Independent Reserve Private API
  phrasing_intents:
  - id: post_Private_CancelOrder
    intent: Cancel a single order
    question: How do I cancel one order on Independent Reserve?
  - id: post_Private_CancelOrders
    intent: Cancel multiple orders at once
    question: Can I cancel multiple orders with one call?
  - id: post_Private_GetAccounts
    intent: Get my account balances and details
    question: What balance do I have across my cryptocurrency and fiat accounts?
  - id: post_Private_GetBrokerageFees
    intent: Get brokerage fees
    question: What brokerage fees apply to my account?
  - id: post_Private_GetClosedFilledOrders
    intent: List my closed and filled orders
    question: Which of my orders have been filled?
  - id: post_Private_GetClosedOrders
    intent: List my closed and cancelled orders
    question: What orders have been closed or cancelled?
  - id: post_Private_GetDepositLimits
    intent: Get deposit limits
    question: What is the most I can deposit into my account?
  - id: post_Private_GetFiatBankAccounts
    intent: List pre-configured bank accounts
    question: Which external bank accounts are already set up on my account?
  phrasing_ops: 18
  slug: independent-reserve-private-api
- baseURL: https://api.independentreserve.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Public API from Independent Reserve — 18 operation(s) for public.
  name: Independent Reserve Public API
  phrasing_intents:
  - id: get_Public_GetAllOrders
    intent: Get the full order book for a pair
    question: Can I get every buy and sell order for BTC/AUD?
  - id: get_Public_GetCryptoWithdrawalFees2
    intent: Get crypto withdrawal fees
    question: How much do I pay to withdraw Bitcoin?
  - id: get_Public_GetDepositFees
    intent: Get fiat deposit fees
    question: What are the fees for depositing Australian dollars?
  - id: get_Public_GetFiatWithdrawalFees
    intent: Get all withdrawal fees
    question: What are the fees for withdrawing fiat money?
  - id: get_Public_GetFxRates
    intent: Get exchange rates used for deposits
    question: What exchange rate does Independent Reserve use when I deposit?
  - id: get_Public_GetMarketSummary
    intent: Get a market snapshot for a pair
    question: What is the current market snapshot for BTC/AUD?
  - id: get_Public_GetNetworks
    intent: List blockchain networks in use
    question: Which blockchain networks does Independent Reserve use?
  - id: get_Public_GetOrderBook
    intent: Get the order book for a pair
    question: What bids and asks exist for BTC/USD?
  phrasing_ops: 18
  slug: independent-reserve-public-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/independent-reserve/capabilities/independent-reserve-capability-edges.yml
  title: Independent Reserve Business Capability Map
  type: CapabilityMap
  url: capabilities/independent-reserve-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/independent-reserve/rules/independent-reserve-rules.yml
  title: ''
  type: Spectral
  url: rules/independent-reserve-rules.yml
- group: design
  href: https://artifacts.apis.io/independent-reserve/json-ld/independent-reserve-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/independent-reserve-context.jsonld
- group: design
  href: https://artifacts.apis.io/independent-reserve/vocabulary/independent-reserve-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/independent-reserve-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/independent-reserve/data-model/independent-reserve-data-model.yml
  title: ''
  type: DataModel
  url: data-model/independent-reserve-data-model.yml
- group: design
  href: https://artifacts.apis.io/independent-reserve/conventions/independent-reserve-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/independent-reserve-conventions.yml
- group: design
  href: https://artifacts.apis.io/independent-reserve/conventions/independent-reserve-conventions.yml
  title: ''
  type: Conventions
  url: conventions/independent-reserve-conventions.yml
- group: auth
  href: https://artifacts.apis.io/independent-reserve/authentication/independent-reserve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/independent-reserve-authentication.yml
- group: operate
  href: https://artifacts.apis.io/independent-reserve/lifecycle/independent-reserve-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/independent-reserve-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/independent-reserve/lifecycle/independent-reserve-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/independent-reserve-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/independent-reserve/errors/independent-reserve-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/independent-reserve-error-codes.yml
- group: design
  href: https://artifacts.apis.io/independent-reserve/conformance/independent-reserve-conformance.yml
  title: ''
  type: Conformance
  url: conformance/independent-reserve-conformance.yml
- group: other
  href: https://artifacts.apis.io/independent-reserve/hosts/independent-reserve-hosts.yml
  title: ''
  type: Hosts
  url: hosts/independent-reserve-hosts.yml
- group: other
  href: https://artifacts.apis.io/independent-reserve/vendors/independent-reserve-vendors.yml
  title: ''
  type: Vendors
  url: vendors/independent-reserve-vendors.yml
- group: auth
  href: https://artifacts.apis.io/independent-reserve/security/independent-reserve-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/independent-reserve-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/independent-reserve/security/independent-reserve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/independent-reserve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.independentreserve.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.independentreserve.com/features/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.independentreserve.com/features/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.independentreserve.com/help/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.independentreserve.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.independentreserve.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.independentreserve.com/help/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.independentreserve.com/help/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.independentreserve.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.independentreserve.com/features/trust
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/independentreserve
- group: build
  href: https://artifacts.apis.io/independent-reserve/postman/independent-reserve-api-postman-collection.json
  title: ''
  type: Postman
  url: postman/independent-reserve-api-postman-collection.json
- group: start
  title: ''
  type: Login
  url: https://portal.independentreserve.com/
- group: commercial
  href: https://artifacts.apis.io/independent-reserve/terms/independent-reserve-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/independent-reserve-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/independent-reserve/privacy/independent-reserve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/independent-reserve-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/independent-reserve/compliance/independent-reserve-compliance.yml
  title: ''
  type: Attestations
  url: compliance/independent-reserve-compliance.yml
- group: other
  href: https://artifacts.apis.io/independent-reserve/eligibility/independent-reserve-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/independent-reserve-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/independent-reserve/ai-preferences/independent-reserve-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/independent-reserve-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/independent-reserve/data-license/independent-reserve-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/independent-reserve-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://portal.independentreserve.com/mcp
  - status: 200
    url: https://www.independentreserve.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Independent Reserve is an Australian cryptocurrency exchange (also serving New Zealand and Singapore) for personal, business, trust and institutional clients. It publishes a JSON-over-HTTPS trading API at https://api.independentreserve.com with Public (unauthenticated GET) and Private (HMAC-SHA256 signed POST) methods for market data, orders, accounts, deposits and withdrawals, a request-for-quote (RFQ) surface, and a WebSockets market-data feed.
json_schemas:
- name: GetPublicGetmarketsummaryResponse
  property_count: 11
  slug: independent-reserve-get-public-getmarketsummary-response
- name: PostPrivateGetclosedfilledordersRequest
  property_count: 9
  slug: independent-reserve-post-private-getclosedfilledorders-request
- name: PostPrivateGetclosedordersRequest
  property_count: 9
  slug: independent-reserve-post-private-getclosedorders-request
- name: PostPrivateGetopenordersRequest
  property_count: 7
  slug: independent-reserve-post-private-getopenorders-request
- name: PostPrivateGetorderdetailsResponse
  property_count: 12
  slug: independent-reserve-post-private-getorderdetails-response
- name: PostPrivateGettransactionsRequest
  property_count: 10
  slug: independent-reserve-post-private-gettransactions-request
jsonld:
- class_count: 49
  name: Independent Reserve Context
  property_count: 80
  slug: independent-reserve-context
layout: provider
modified: '2026-10-13'
name: Independent Reserve
nav: Providers
network: true
overview: 'Independent Reserve is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Private API, Public API, and 1 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Bitcoin.


  The Independent Reserve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Independent Reserve''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, and 29 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Independent Reserve API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: independent-reserve-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 20.6
      score: 40.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.75
  coverage:
    artifact_dirs: 31
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 29.8
    developer_ergonomics: 50.7
    discoverability: 58.9
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 41.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 40.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/independent-reserve/independent-reserve-2026-11-03T133735.png
security:
- kind: authentication
  name: Independent Reserve Authentication
  slug: independent-reserve-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Independent Reserve Domain Security
  slug: independent-reserve-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Independent Reserve Vulnerability Disclosure
  slug: independent-reserve-vulnerability-disclosure
  summary_line: no policy recorded
slug: independent-reserve
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Bitcoin
- Financial Services
website: https://www.independentreserve.com
---
