---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 2
  name: SnapTrade Agentic Access
  operation_count: 42
  slug: snaptrade-agentic-access
  summary_line: 42 operations · 16 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.snaptrade.com
  baseurl_source: declared
  description: Retrieve account information, such as positions, balances, etc.
  name: SnapTrade Account Information API
  phrasing_intents:
  - id: AccountInformation_listAllUserAccounts
    intent: List all user accounts
    question: Which investment, deposit and line of credit accounts does a user have across all connections?
  - id: AccountInformation_getAccountDetails
    intent: Get an account's details
    question: What is the opening date and net value of an investment account?
  - id: AccountInformation_getUserAccountBalance
    intent: List an account's balances by currency
    question: How much cash does an account hold in each currency?
  - id: AccountInformation_getAllAccountPositions
    intent: List all positions in an account
    question: What stocks, ETFs, crypto and options are held in an account?
  - id: AccountInformation_getUserAccountOrders
    intent: List recent orders in an account
    question: What orders has an account placed in the last 30 days?
  - id: AccountInformation_getAccountBalanceHistory
    intent: Get historical total account value
    question: What has been the estimated total value of an account over time?
  - id: AccountInformation_getUserAccountRecentOrders
    intent: List orders placed in the last 24 hours
    question: Has anything executed in an account in the last day?
  - id: AccountInformation_getAccountActivities
    intent: List an account's transaction history
    question: What deposits, withdrawals and trades has an account had?
  phrasing_ops: 9
  slug: snaptrade-account-information-api
- baseURL: https://api.snaptrade.com
  baseurl_source: declared
  conformant_ops: 1
  description: Check whether the API is operational and verify timestamps.
  name: SnapTrade API Status API
  phrasing_intents:
  - id: ApiStatus_check
    intent: Check whether the API is up
    question: Is the SnapTrade API currently up?
  phrasing_ops: 1
  slug: snaptrade-api-status-api
- baseURL: https://api.snaptrade.com
  baseurl_source: declared
  description: Register and authenticate users with SnapTrade.
  name: SnapTrade Authentication API
  phrasing_intents:
  - id: Authentication_listSnapTradeUsers
    intent: List all registered SnapTrade users
    question: Which SnapTrade user IDs have I registered?
  - id: Authentication_registerSnapTradeUser
    intent: Register a new SnapTrade user
    question: How do I register a new user under my client ID?
  - id: Authentication_deleteSnapTradeUser
    intent: Delete a registered SnapTrade user
    question: How do I permanently delete a SnapTrade user and their data?
  - id: Authentication_loginSnapTradeUser
    intent: Get a brokerage connection URL for a user
    question: How do I connect a user's brokerage account?
  - id: Authentication_resetSnapTradeUserSecret
    intent: Rotate a user's secret
    question: What should I do if a user's secret is compromised?
  phrasing_ops: 5
  slug: snaptrade-authentication-api
- baseURL: https://api.snaptrade.com
  baseurl_source: declared
  description: Retrieve and manage user connections.
  name: SnapTrade Connections API
  phrasing_intents:
  - id: Connections_listBrokerageAuthorizations
    intent: List a user's brokerage connections
    question: Which brokerage connections does a user have set up?
  - id: Connections_detailBrokerageAuthorization
    intent: Get a brokerage connection
    question: What brokerage accounts are attached to a given connection?
  - id: Connections_deleteConnection
    intent: Delete a brokerage connection
    question: How do I remove a brokerage connection and its accounts from SnapTrade?
  - id: Connections_refreshBrokerageAuthorization
    intent: Refresh holdings for a connection
    question: How do I force a holdings sync for all accounts under a connection?
  - id: Connections_syncBrokerageAuthorizationTransactions
    intent: Sync transactions for a connection
    question: How do I ensure yesterday's transactions are synced for a connection?
  - id: Connections_disableBrokerageAuthorization
    intent: Force-disable a connection for testing
    question: How do I manually disable a connection to test reconnecting?
  - id: Connections_listConnectionAccounts
    intent: List accounts under a connection
    question: What investment, deposit and credit accounts are in a connection?
  phrasing_ops: 7
  slug: snaptrade-connections-api
- baseURL: https://api.snaptrade.com
  baseurl_source: declared
  description: Retrieve usage information about your SnapTrade Client ID.
  name: SnapTrade Management API
  phrasing_intents:
  - id: Management_getStats
    intent: Get user, connection and asset totals
    question: How many users and connections does my SnapTrade client have?
  - id: Management_getStatsLegacy
    intent: Get usage stats (legacy)
    question: Can I still use the older /snapTrade/stats endpoint for usage stats?
  phrasing_ops: 2
  slug: snaptrade-management-api
- baseURL: https://api.snaptrade.com
  baseurl_source: declared
  description: Retrieve basic information for API use, such as supported brokerages, exchanges, currencies, etc.
  name: SnapTrade Reference Data API
  phrasing_intents:
  - id: ReferenceData_getPartnerInfo
    intent: Get my client ID's brokerage and data settings
    question: Which brokerages can I connect for my client ID?
  - id: ReferenceData_symbolSearchUserAccount
    intent: Search symbols for one account
    question: How do I find a stock by ticker name in a specific user account?
  - id: ReferenceData_listAllBrokerageInstruments
    intent: List all instruments for a brokerage
    question: What instruments does a brokerage offer?
  - id: ReferenceData_getSymbols
    intent: Search symbols across all brokerages
    question: How do I find a stock by ticker across all supported brokerages?
  - id: ReferenceData_getSymbolsByTicker
    intent: Get a symbol by ticker
    question: What is the universal symbol for a given ticker?
  phrasing_ops: 5
  slug: snaptrade-reference-data-api
- baseURL: https://api.snaptrade.com
  baseurl_source: declared
  description: Manage orders on user accounts.
  name: SnapTrade Trading API
  phrasing_intents:
  - id: Trading_getUserAccountQuotes
    intent: Get equity quotes for an account
    question: Can I get delayed quotes for several stocks from a brokerage account?
  - id: Trading_placeForceOrder
    intent: Place an order without checking impact
    question: How do I place an order on a brokerage account without simulating its impact first?
  - id: Trading_placeComplexOrder
    intent: Place an OCO, OTO or OTOCO order
    question: Can I place an OCO or OTO order on a brokerage account?
  - id: Trading_replaceOrder
    intent: Replace a pending brokerage order
    question: How do I change a pending order by cancelling it and placing a new one?
  - id: Trading_getOrderImpact
    intent: Simulate an equity order's impact
    question: How much will an order cost and how will it affect my account balance before I place it?
  - id: Trading_placeOrder
    intent: Place a checked equity order
    question: How do I place an order I already checked for impact?
  - id: Trading_placeCryptoOrder
    intent: Place a crypto order
    question: How do I buy or sell a cryptocurrency on a brokerage account?
  - id: Trading_cancelOrder
    intent: Cancel an order on an account
    question: How do I cancel an order on a brokerage account?
  phrasing_ops: 13
  slug: snaptrade-trading-api
artifact_total: 30
asyncapis:
- description: ''
  name: Snaptrade Webhooks
  slug: snaptrade-webhooks
common:
- group: other
  href: https://artifacts.apis.io/snaptrade/capabilities/snaptrade-capability-edges.yml
  title: SnapTrade Business Capability Map
  type: CapabilityMap
  url: capabilities/snaptrade-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snaptrade/agentic-access/snaptrade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snaptrade-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/snaptrade/rate-limits/snaptrade-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snaptrade-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/snaptrade/plans/snaptrade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snaptrade-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snaptrade/rules/snaptrade-rules.yml
  title: ''
  type: Spectral
  url: rules/snaptrade-rules.yml
- group: design
  href: https://artifacts.apis.io/snaptrade/json-ld/snaptrade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snaptrade-context.jsonld
- group: design
  href: https://artifacts.apis.io/snaptrade/vocabulary/snaptrade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snaptrade-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/snaptrade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/snaptrade/asyncapi/snaptrade-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/snaptrade-webhooks.yml
- group: design
  href: https://artifacts.apis.io/snaptrade/data-model/snaptrade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snaptrade-data-model.yml
- group: build
  href: https://artifacts.apis.io/snaptrade/cli/snaptrade-cli.yml
  title: ''
  type: CLI
  url: cli/snaptrade-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.snaptrade.com/
- group: auth
  href: https://artifacts.apis.io/snaptrade/authentication/snaptrade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snaptrade-authentication.yml
- group: design
  href: https://artifacts.apis.io/snaptrade/errors/snaptrade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snaptrade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snaptrade/conformance/snaptrade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snaptrade-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snaptrade/llms/snaptrade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snaptrade-llms.txt
- group: auth
  href: https://artifacts.apis.io/snaptrade/well-known/snaptrade-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snaptrade-support-security.txt
- group: agent
  href: https://artifacts.apis.io/snaptrade/well-known/snaptrade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snaptrade-well-known.yml
- group: other
  href: https://artifacts.apis.io/snaptrade/hosts/snaptrade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snaptrade-hosts.yml
- group: other
  href: https://artifacts.apis.io/snaptrade/vendors/snaptrade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snaptrade-vendors.yml
- group: build
  href: https://artifacts.apis.io/snaptrade/packages/snaptrade-packages.yml
  title: ''
  type: SDKs
  url: packages/snaptrade-packages.yml
- group: build
  href: https://artifacts.apis.io/snaptrade/packages/snaptrade-packages.yml
  title: ''
  type: Packages
  url: packages/snaptrade-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snaptrade.com/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://snaptrade.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snaptrade.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://snaptrade.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://snaptrade.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.snaptrade.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.snaptrade.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.snaptrade.com/reference/API%20Status/ApiStatus_check
- group: auth
  href: https://artifacts.apis.io/snaptrade/security/snaptrade-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snaptrade-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/snaptrade/security/snaptrade-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snaptrade-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snaptrade/security/snaptrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snaptrade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snaptrade.com/
- group: commercial
  href: https://artifacts.apis.io/snaptrade/terms/snaptrade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snaptrade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snaptrade/privacy/snaptrade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snaptrade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snaptrade/eligibility/snaptrade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snaptrade-eligibility.yml
created: '2026-10-21'
description: SnapTrade provides a unified API platform that enables developers and financial institutions to integrate brokerage services, account aggregation, and trading functionalities into their applications. The service offers real-time market data, order execution, portfolio management, and compliance tools, supporting multiple asset classes and broker integrations. SnapTrade aims to simplify the complexities of financial APIs, delivering secure, scalable, and well-documented endpoints for building fintech solutions.
finops:
- has_sources: true
  method: derived
  name: SnapTrade Finops
  primary_unit: subscription
  service_category: ''
  slug: snaptrade-finops
  template: false
image: https://snaptrade.com/brand/snaptrade-brand-og.png
json_schemas:
- name: AccountOrderRecord
  property_count: 25
  slug: snaptrade-account-order-record
- name: BrokerageAuthorization
  property_count: 11
  slug: snaptrade-brokerage-authorization
- name: ConnectedAssetPartnerStats
  property_count: 14
  slug: snaptrade-connected-asset-partner-stats
- name: encryptedResponse
  property_count: 2
  slug: snaptrade-encrypted-response
- name: PartnerStats
  property_count: 14
  slug: snaptrade-partner-stats
- name: Status
  property_count: 3
  slug: snaptrade-status
- name: UniversalSymbol
  property_count: 10
  slug: snaptrade-universal-symbol
jsonld:
- class_count: 120
  name: Snaptrade Context
  property_count: 266
  slug: snaptrade-context
layout: provider
modified: '2026-10-21'
name: SnapTrade
nav: Providers
network: true
overview: 'SnapTrade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account Information API, API Status API, Authentication API, and 4 more. Tagged areas include Company, Fintech, Brokerage, and Trading.


  The SnapTrade catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SnapTrade''s developer surface includes CLI, authentication, pricing, getting-started guide, documentation, API reference, and 31 more developer resources.'
plans:
- name: SnapTrade Plans Pricing
  plan_count: 2
  slug: snaptrade-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: SnapTrade Rate Limits
  slug: snaptrade-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: SnapTrade API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 1
  slug: snaptrade-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 20.6
      score: 41.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.44
  coverage:
    artifact_dirs: 36
    catalog_earned: 76.8
    catalog_earned_first_party: 16.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 41.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snaptrade/snaptrade-2026-11-03T143410.png
security:
- kind: authentication
  name: SnapTrade Authentication
  slug: snaptrade-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SnapTrade Domain Security
  slug: snaptrade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SnapTrade Vulnerability Disclosure
  slug: snaptrade-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: SnapTrade Trust Center
  slug: snaptrade-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: snaptrade-account-overview
  slug: snaptrade-account-overview
  url: https://artifacts.apis.io/snaptrade/skills/snaptrade-account-overview.md
- name: snaptrade-manage-users
  slug: snaptrade-manage-users
  url: https://artifacts.apis.io/snaptrade/skills/snaptrade-manage-users.md
- name: snaptrade-place-equity-order
  slug: snaptrade-place-equity-order
  url: https://artifacts.apis.io/snaptrade/skills/snaptrade-place-equity-order.md
- name: snaptrade-reference-data-symbol-search
  slug: snaptrade-reference-data-symbol-search
  url: https://artifacts.apis.io/snaptrade/skills/snaptrade-reference-data-symbol-search.md
- name: snaptrade-sync-connection
  slug: snaptrade-sync-connection
  url: https://artifacts.apis.io/snaptrade/skills/snaptrade-sync-connection.md
slug: snaptrade
tags:
- Company
- Fintech
- Brokerage
- Trading
website: https://snaptrade.com/
---
