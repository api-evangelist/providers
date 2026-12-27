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
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: verified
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 7
  name: tickerall-com Agentic Access
  operation_count: 44
  slug: tickerall-com-agentic-access
  summary_line: 44 operations · 25 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tickerall.com
  baseurl_source: declared
  description: The Accounts API from tickerall-com — 8 operation(s) for accounts.
  name: tickerall-com Accounts API
  phrasing_intents:
  - id: getV1Accounts
    intent: List my connected broker accounts
    question: Which broker accounts are attached to my API key?
  - id: getV1AccountsId
    intent: Get live account info and positions
    question: What is my account's balance, equity and margin right now?
  - id: deleteV1AccountsId
    intent: Remove a broker account from my roster
    question: How do I disconnect a broker account from my API key without touching the account itself?
  - id: getV1AccountsIdPositions
    intent: List current open positions
    question: What positions does an account hold right now?
  - id: postV1AccountsIdMigrate
    intent: Switch an account's terminal type
    question: Can I switch an account to present itself as a mobile or web terminal?
  - id: patchV1AccountsIdAlwayshot
    intent: Keep one account warm 24/7
    question: How do I keep a single account's connection warm all the time?
  - id: patchV1Alwayshot
    intent: Make all eligible accounts always-hot
    question: Can I make every eligible connection stay warm by default?
  - id: getV1AlwayshotPending
    intent: Find accounts needing a credentials refresh
    question: Which always-hot accounts have no live connection and need a credentials refresh?
  phrasing_ops: 10
  slug: tickerall-com-accounts-api
- baseURL: https://api.tickerall.com
  baseurl_source: declared
  description: The Bulk API from tickerall-com — 6 operation(s) for bulk.
  name: tickerall-com Bulk API
  phrasing_intents:
  - id: postV1BulkOrders
    intent: Place many orders across accounts
    question: How do I send a batch of trades to all my connected accounts at once?
  - id: postV1BulkPositionsClose
    intent: Close positions across many accounts
    question: Can I close every open position across all my accounts in one call?
  - id: postV1BulkPositionsModify
    intent: Change stop-loss and take-profit across accounts
    question: How do I move stop-losses on many positions at once?
  - id: postV1BulkOrdersCancel
    intent: Cancel pending orders across accounts
    question: How do I cancel all my pending limit and stop orders across accounts?
  - id: postV1BulkOrdersModify
    intent: Modify pending orders across many accounts
    question: Can I change stop-loss and take-profit on pending orders across all my broker accounts in one request?
  - id: getV1BulkAccounts
    intent: Read live state for many accounts
    question: What is the connection status and financial state of all my accounts right now?
  phrasing_ops: 6
  slug: tickerall-com-bulk-api
- baseURL: https://api.tickerall.com
  baseurl_source: declared
  description: The Candles & History API from tickerall-com — 2 operation(s) for candles & history.
  name: tickerall-com Candles & History API
  phrasing_intents:
  - id: getV1AccountsIdCandles
    intent: Get historical candles from my broker
    question: How do I pull OHLC bars for a symbol on my connected broker?
  - id: getV1PublicCandles
    intent: Read demo candles for sparklines
    question: Where do the sparklines on tickerall.com get their candle data?
  phrasing_ops: 2
  slug: tickerall-com-candles-history-api
- baseURL: https://api.tickerall.com
  baseurl_source: declared
  description: The Copy Trading API from tickerall-com — 6 operation(s) for copy trading.
  name: tickerall-com Copy Trading API
  slug: tickerall-com-copy-trading-api
- baseURL: https://api.tickerall.com
  baseurl_source: declared
  description: The Orders API from tickerall-com — 5 operation(s) for orders.
  name: tickerall-com Orders API
  phrasing_intents:
  - id: postV1AccountsIdOrders
    intent: Place a market or pending order
    question: How do I buy or sell a currency pair immediately?
  - id: getV1AccountsIdOrders
    intent: List pending limit and stop orders
    question: Which pending limit and stop orders are resting on my account?
  - id: deleteV1AccountsIdOrdersTicket
    intent: Cancel a resting pending order
    question: Can I cancel a single limit or stop order that hasn't triggered yet using its ticket?
  - id: patchV1AccountsIdOrdersTicket
    intent: Change a pending order's price or targets
    question: Can I move the trigger price of a pending order?
  - id: postV1AccountsIdOrdersCancelall
    intent: Cancel all pending orders
    question: How do I cancel every pending order on my account at once?
  - id: deleteV1AccountsIdPositionsTicket
    intent: Close an open position
    question: How do I close an open position?
  - id: patchV1AccountsIdPositionsTicket
    intent: Change a position's stop-loss or take-profit
    question: Can I move the stop-loss on an open position?
  - id: postV1AccountsIdPositionsCloseall
    intent: Close every open position
    question: How do I flatten my account by closing all open positions?
  phrasing_ops: 8
  slug: tickerall-com-orders-api
- baseURL: https://api.tickerall.com
  baseurl_source: declared
  description: The Sessions API from tickerall-com — 2 operation(s) for sessions.
  name: tickerall-com Sessions API
  phrasing_intents:
  - id: postV1Sessions
    intent: Connect a broker account
    question: How do I connect my MetaTrader 5 or MT4 broker account to the API?
  - id: deleteV1SessionsAccountId
    intent: Disconnect a broker account
    question: How do I disconnect a broker account and release its connection?
  phrasing_ops: 2
  slug: tickerall-com-sessions-api
- baseURL: https://api.tickerall.com
  baseurl_source: declared
  description: The Symbols API from tickerall-com — 2 operation(s) for symbols.
  name: tickerall-com Symbols API
  phrasing_intents:
  - id: getV1AccountsIdSymbols
    intent: List symbols available to trade
    question: Which symbols can I trade on my account?
  - id: getV1AccountsIdSymbolspecs
    intent: Get per-symbol trading specs
    question: What is the minimum and maximum volume I can trade on each symbol?
  phrasing_ops: 2
  slug: tickerall-com-symbols-api
- baseURL: https://api.tickerall.com
  baseurl_source: declared
  description: The Trade History API from tickerall-com — 4 operation(s) for trade history.
  name: tickerall-com Trade History API
  phrasing_intents:
  - id: getV1AccountsIdHistory
    intent: Get closed-trade history for an account
    question: How do I see the round-trip trades my account closed?
  - id: getV1AccountsIdDealshistory
    intent: Get individual deal fills for an account
    question: How do I see every executed deal fill, not just round-trips?
  - id: getV1AccountsIdOrdershistory
    intent: Get historical order history for an account
    question: How do I see the full lifecycle of every order that reached a terminal state?
  - id: getV1AccountsIdBalanceoperations
    intent: Get balance operations for an account
    question: How do I see deposits, withdrawals and credits on my account?
  phrasing_ops: 4
  slug: tickerall-com-trade-history-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/tickerall-com/capabilities/tickerall-com-capability-edges.yml
  title: tickerall-com Business Capability Map
  type: CapabilityMap
  url: capabilities/tickerall-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tickerall-com/agentic-access/tickerall-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickerall-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tickerall-com/rules/tickerall-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tickerall-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tickerall-com/json-ld/tickerall-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tickerall-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tickerall-com/vocabulary/tickerall-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tickerall-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tickerall-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tickerall-com/data-model/tickerall-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickerall-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tickerall-com/errors/tickerall-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickerall-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tickerall-com/conformance/tickerall-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickerall-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickerall-com/llms/tickerall-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickerall-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tickerall-com/hosts/tickerall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickerall-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickerall-com/vendors/tickerall-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickerall-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tickerall-com/packages/tickerall-com-packages.yml
  title: ''
  type: Packages
  url: packages/tickerall-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://tickerall.com/status
- group: auth
  title: ''
  type: Security
  url: https://tickerall.com/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@tickerall/sdk
- group: start
  title: ''
  type: Login
  url: https://tickerall.com/sign-in
- group: auth
  href: https://artifacts.apis.io/tickerall-com/security/tickerall-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tickerall-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tickerall-com/security/tickerall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickerall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickerall.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tickerall.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://tickerall.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tickerall.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://tickerall.com/download
- group: operate
  title: ''
  type: Support
  url: https://tickerall.com/contact
- group: company
  title: ''
  type: Blog
  url: https://tickerall.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tickerall
- group: commercial
  title: ''
  type: Pricing
  url: https://tickerall.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickerall.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickerall.com/privacy
- group: commercial
  href: https://artifacts.apis.io/tickerall-com/terms/tickerall-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tickerall-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tickerall-com/privacy/tickerall-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tickerall-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tickerall-com/eligibility/tickerall-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tickerall-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tickerall/tickerall-skills
created: '2026-10-31'
description: Ticker All! provides a hosted MT5 & MT4 broker API that enables developers to integrate trading functionality via REST and WebSocket. It offers real‑time market data, order placement, account management, and copy‑trading capabilities without requiring an EA bridge. The service includes free demo access, tiered pricing, comprehensive documentation, and SDKs for multiple languages, making algorithmic trading implementation straightforward and scalable.
image: https://tickerall.com/og-card.png
jsonld:
- class_count: 1
  name: Tickerall Com Context
  property_count: 1
  slug: tickerall-com-context
layout: provider
modified: '2026-10-31'
name: tickerall-com
nav: Providers
network: true
overview: 'tickerall-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Bulk API, Candles & History API, and 5 more. Tagged areas include Finance, Trading, Foreign Exchange, MT5, and MT4.


  The tickerall-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tickerall-com''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 28 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: tickerall-com API Rules
  rule_count: 18
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 2
  slug: tickerall-com-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.02
  coverage:
    artifact_dirs: 33
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tickerall-com/tickerall-com-2026-11-03T144719.png
security:
- kind: authentication
  name: tickerall-com Authentication
  slug: tickerall-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: tickerall-com Domain Security
  slug: tickerall-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: tickerall-com Vulnerability Disclosure
  slug: tickerall-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: connect-broker
  slug: tickerall-com-connect-broker
  url: https://artifacts.apis.io/tickerall-com/skills/tickerall-com-connect-broker.md
- name: copy-trading
  slug: tickerall-com-copy-trading
  url: https://artifacts.apis.io/tickerall-com/skills/tickerall-com-copy-trading.md
- name: manage-accounts
  slug: tickerall-com-manage-accounts
  url: https://artifacts.apis.io/tickerall-com/skills/tickerall-com-manage-accounts.md
- name: place-order
  slug: tickerall-com-place-order
  url: https://artifacts.apis.io/tickerall-com/skills/tickerall-com-place-order.md
slug: tickerall-com
tags:
- Finance
- Trading
- Foreign Exchange
- MT5
- MT4
website: https://tickerall.com/
---
