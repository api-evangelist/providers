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
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Clearstreet8e71 Agentic Access
  operation_count: 72
  slug: clearstreet8e71-agentic-access
  summary_line: 72 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Manage trading accounts, balances, and portfolio history.
  name: Clearstreet8e71 Accounts API
  phrasing_intents:
  - id: get_accounts
    intent: List accounts I can access
    question: Which trading accounts can I see?
  - id: get_account_by_id
    intent: Get an account's details
    question: What is the mailing address and tax residency of an account holder?
  - id: patch_account_by_id
    intent: Update an account's risk settings
    question: How do I change the risk settings on an account?
  - id: get_account_balances
    intent: Get an account's balances
    question: What are the current balances of an account?
  - id: get_portfolio_history
    intent: Get an account's daily portfolio history
    question: How has an account's portfolio changed day by day?
  phrasing_ops: 5
  slug: clearstreet8e71-accounts-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for API service metadata.
  name: Clearstreet8e71 API version API
  phrasing_intents:
  - id: get_version
    intent: Get the API version
    question: Which version of the Clear Street API is this endpoint on?
  phrasing_ops: 1
  slug: clearstreet8e71-api-version-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Access clocks and financial calendars for market sessions and events.
  name: Clearstreet8e71 Calendar API
  phrasing_intents:
  - id: get_economic_events_calendar
    intent: Get the economic calendar
    question: When is the next US jobs report?
  - id: get_market_hours_calendar
    intent: Get market trading hours
    question: What are the trading hours for US equities today?
  - id: get_clock
    intent: Get the current server time
    question: What time is it on the server right now?
  phrasing_ops: 3
  slug: clearstreet8e71-calendar-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Retrieve instrument analytics, market data, news, and related reference data.
  name: Clearstreet8e71 Instrument Data API
  phrasing_intents:
  - id: get_all_instrument_events
    intent: List instrument events across all securities
    question: What earnings, dividends and splits happened across every security last month?
  - id: get_instrument_analyst_consensus
    intent: Get analyst ratings and price targets
    question: What price targets and ratings do analysts have for this stock?
  - id: get_instrument_balance_sheet_statements
    intent: Get an instrument's balance sheets
    question: Where can I see a company's balance sheets for the last quarter?
  - id: get_instrument_cash_flow_statements
    intent: Get an instrument's cash flow statements
    question: How much cash did a company generate from operations over the last year?
  - id: get_instrument_events
    intent: List an instrument's corporate events
    question: When is the next earnings date for this stock?
  - id: get_instrument_fundamentals
    intent: Get an instrument's fundamentals and company profile
    question: What are the key fundamentals and company profile details for this stock?
  - id: get_instrument_income_statements
    intent: Get an instrument's income statements
    question: What were a company's revenues and net income over the last quarter?
  - id: get_daily_summaries
    intent: Get OHLV and current price for securities
    question: What is the open, high, low and volume for these securities today?
  phrasing_ops: 10
  slug: clearstreet8e71-instrument-data-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Retrieve core details and discovery endpoints for tradable instruments.
  name: Clearstreet8e71 Instruments API
  phrasing_intents:
  - id: get_instruments
    intent: List tradeable instruments
    question: Which stocks and options can I trade?
  - id: get_option_contracts
    intent: List options contracts for an underlier
    question: What options contracts are available on a stock?
  - id: search_instruments
    intent: Search for stocks, options or other instruments
    question: Can I find a stock by its ticker symbol or company name?
  - id: get_instrument_by_id
    intent: Get an instrument's details
    question: What are the details of a specific stock or option?
  phrasing_ops: 4
  slug: clearstreet8e71-instruments-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Thread-centric AI assistant for conversational trading. Create threads to start conversations, poll response objects for in-progress output, and read finalized messages from thread history. Thread/mes
  name: Clearstreet8e71 Omni AI API
  phrasing_intents:
  - id: get_entitlement_agreements
    intent: List signable consent agreements
    question: Which consent agreements do I need to sign before using Omni AI?
  - id: get_entitlements
    intent: List my active entitlement grants
    question: Which entitlement grants have been given to my account?
  - id: create_entitlements
    intent: Record consent and upsert entitlement grants
    question: How do I record a user's consent and create entitlement grants?
  - id: delete_entitlement
    intent: Revoke an entitlement grant
    question: How do I revoke a single entitlement grant?
  - id: get_message_by_id
    intent: Read a finalized assistant message
    question: How do I read a finalized assistant message by its id?
  - id: submit_feedback
    intent: Score and comment on an assistant message
    question: How do I rate an assistant's answer and leave a comment?
  - id: get_response_by_id
    intent: Poll an in-progress or completed response
    question: How do I poll an assistant response while it's still running?
  - id: cancel_response
    intent: Cancel a queued or running response
    question: How do I cancel an assistant response that's still queued or running?
  phrasing_ops: 14
  slug: clearstreet8e71-omni-ai-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Place, monitor, and manage trading orders.
  name: Clearstreet8e71 Orders API
  phrasing_intents:
  - id: get_executions
    intent: List filled executions on an account
    question: Which trades have been filled on my account recently?
  - id: get_orders
    intent: List orders on an account
    question: What orders have I placed on an account?
  - id: submit_orders
    intent: Place new orders
    question: How do I buy or sell shares through the API?
  - id: cancel_all_open_orders
    intent: Cancel all open orders on an account
    question: How do I clear every open order on an account at once?
  - id: get_order_by_id
    intent: Get a single order by ID
    question: What are the details of one specific order?
  - id: cancel_open_order
    intent: Cancel a single open order
    question: How do I cancel one open order?
  - id: replace_order
    intent: Replace an open order with new parameters
    question: How do I change the price or quantity of an open order?
  phrasing_ops: 7
  slug: clearstreet8e71-orders-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: View positions and manage position instructions.
  name: Clearstreet8e71 Positions API
  phrasing_intents:
  - id: get_positions
    intent: List positions in a trading account
    question: What positions does my trading account hold?
  - id: close_positions
    intent: Close all positions in an account
    question: How do I close every position in a trading account at once?
  - id: get_position_instructions
    intent: Check pending position instructions
    question: What position instructions are still pending for my account?
  - id: submit_position_instructions
    intent: Submit exercise or do-not-exercise instructions
    question: How do I exercise or tell the broker not to exercise an option?
  - id: cancel_position_instruction
    intent: Cancel a pending position instruction
    question: How do I cancel an exercise instruction that hasn't gone through yet?
  - id: close_position
    intent: Close one position in an account
    question: How do I close a single position in a trading account?
  phrasing_ops: 6
  slug: clearstreet8e71-positions-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Browse private-market offerings and their indicative terms. Access requires the account holder to hold an accreditation attestation.
  name: Clearstreet8e71 Private Markets API
  phrasing_intents:
  - id: get_company_by_id
    intent: Get a private-market company profile
    question: Can I fetch the complete profile of a private-market company?
  - id: get_iois
    intent: List my live IOIs
    question: Which IOIs have I placed that are still live?
  - id: create_ioi
    intent: Place an IOI on an offering
    question: How do I express interest in an upcoming offering?
  - id: delete_ioi
    intent: Withdraw an IOI
    question: Can I withdraw an IOI I placed on an offering?
  - id: update_ioi
    intent: Change an IOI's notional
    question: Can I raise the notional amount on an IOI I already placed?
  - id: get_offerings
    intent: List visible private-market offerings
    question: Which private-market offerings are visible to me?
  - id: get_offering_by_id
    intent: Get a private-market offering
    question: Can I fetch one offering with its documents and participants?
  - id: get_spv_by_id
    intent: Get a private-market SPV's economics
    question: Can I see the fee schedule of a private-market SPV?
  phrasing_ops: 8
  slug: clearstreet8e71-private-markets-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Search instruments and manage saved screeners.
  name: Clearstreet8e71 Screener API
  phrasing_intents:
  - id: get_screeners
    intent: List my saved screeners
    question: Which saved screeners do I have configured?
  - id: create_screener
    intent: Save a new screener configuration
    question: How do I save a new screener with filters and columns?
  - id: get_screener_by_id
    intent: Get one saved screener
    question: What filters and columns does a specific saved screener use?
  - id: replace_screener
    intent: Replace a saved screener
    question: Does replacing a screener clear fields I leave out?
  - id: delete_screener
    intent: Delete a saved screener
    question: How do I delete a screener I no longer use?
  - id: patch_screener
    intent: Partially update a saved screener
    question: Can I change just the filters on a saved screener?
  - id: search_screener
    intent: Search instruments with filters
    question: How do I screen stocks with structured filters?
  - id: get_screener_catalog
    intent: Get the screener field catalog
    question: What field kinds and enum values does the screener support?
  phrasing_ops: 8
  slug: clearstreet8e71-screener-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Create and manage watchlists.
  name: Clearstreet8e71 Watchlist API
  phrasing_intents:
  - id: get_watchlists
    intent: List watchlists
    question: Which watchlists do I have?
  - id: create_watchlist
    intent: Create a watchlist
    question: How do I create a new watchlist?
  - id: get_watchlist_by_id
    intent: Get a watchlist and its items
    question: What instruments are in a particular watchlist?
  - id: delete_watchlist
    intent: Delete a watchlist
    question: How do I delete a watchlist and everything in it?
  - id: add_watchlist_item
    intent: Add an instrument to a watchlist
    question: How do I add a stock or option to a watchlist?
  - id: delete_watchlist_item
    intent: Remove an instrument from a watchlist
    question: How do I remove one instrument from a watchlist?
  phrasing_ops: 6
  slug: clearstreet8e71-watchlist-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/clearstreet8e71/capabilities/clearstreet8e71-capability-edges.yml
  title: Clearstreet8e71 Business Capability Map
  type: CapabilityMap
  url: capabilities/clearstreet8e71-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clearstreet8e71/agentic-access/clearstreet8e71-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clearstreet8e71-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/clearstreet8e71/rules/clearstreet8e71-rules.yml
  title: ''
  type: Spectral
  url: rules/clearstreet8e71-rules.yml
- group: design
  href: https://artifacts.apis.io/clearstreet8e71/json-ld/clearstreet8e71-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearstreet8e71-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearstreet8e71/vocabulary/clearstreet8e71-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clearstreet8e71-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clearstreet8e71/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clearstreet8e71/data-model/clearstreet8e71-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearstreet8e71-data-model.yml
- group: build
  href: https://artifacts.apis.io/clearstreet8e71/cli/clearstreet8e71-cli.yml
  title: ''
  type: CLI
  url: cli/clearstreet8e71-cli.yml
- group: design
  href: https://artifacts.apis.io/clearstreet8e71/errors/clearstreet8e71-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clearstreet8e71-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clearstreet8e71/conformance/clearstreet8e71-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearstreet8e71-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clearstreet8e71/well-known/clearstreet8e71-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearstreet8e71-well-known.yml
- group: other
  href: https://artifacts.apis.io/clearstreet8e71/hosts/clearstreet8e71-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clearstreet8e71-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearstreet8e71/vendors/clearstreet8e71-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clearstreet8e71-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.clearstreet.io/legal/security
- group: other
  title: ''
  type: Leadership
  url: https://www.clearstreet.io/about/team/andy-volz
- group: operate
  title: ''
  type: ChangeLog
  url: https://clearstreet.io/studio/releases
- group: auth
  href: https://artifacts.apis.io/clearstreet8e71/authentication/clearstreet8e71-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearstreet8e71-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clearstreet8e71/security/clearstreet8e71-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearstreet8e71-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clearstreet.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clearstreet.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clearstreet.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clearstreet.com/guides/api-fundamentals/
- group: operate
  title: ''
  type: Support
  url: https://www.clearstreet.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.clearstreet.io/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clear-street
- group: start
  title: ''
  type: SignUp
  url: https://app.clearstreet.com/public/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearstreet.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearstreet.io/legal/privacy-notice
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/clear-street/workspace/clear-street-api
created: '2026-10-08'
description: Clearstreet8e71 is a financial technology company offering a modern, cloud‑native brokerage platform for institutional investors and family offices. It provides real‑time trading APIs, market data, clearing, financing, and AI‑driven execution tools. The platform serves over 700 institutional clients, handling billions in assets, and emphasizes speed, transparency, and scalability for sophisticated traders.
image: https://cdn.sanity.io/images/40fnhjbe/production/c122608e711a69935fc1bbbbcc672f01e673e6dc-1200x630.jpg
json_schemas:
- name: AccountBalances
  property_count: 21
  slug: clearstreet8e71-account-balances
- name: AccountWithPersonalDetails
  property_count: 4
  slug: clearstreet8e71-account-with-personal-details
- name: BaseResponse
  property_count: 2
  slug: clearstreet8e71-base-response
- name: Catalog
  property_count: 9
  slug: clearstreet8e71-catalog
- name: ClockDetail
  property_count: 1
  slug: clearstreet8e71-clock-detail
- name: CompanyDetail
  property_count: 9
  slug: clearstreet8e71-company-detail
- name: CreateEntitlementsRequest
  property_count: 3
  slug: clearstreet8e71-create-entitlements-request
- name: CreateFeedbackRequest
  property_count: 4
  slug: clearstreet8e71-create-feedback-request
- name: CreateIoiRequest
  property_count: 3
  slug: clearstreet8e71-create-ioi-request
- name: CreateMessageRequest
  property_count: 4
  slug: clearstreet8e71-create-message-request
- name: CreateScreenerRequest
  property_count: 5
  slug: clearstreet8e71-create-screener-request
- name: CreateThreadRequest
  property_count: 7
  slug: clearstreet8e71-create-thread-request
- name: EconomicEventList
  property_count: 0
  slug: clearstreet8e71-economic-event-list
- name: InstrumentFundamentals
  property_count: 15
  slug: clearstreet8e71-instrument-fundamentals
- name: Instrument
  property_count: 24
  slug: clearstreet8e71-instrument
- name: MarketHoursDetailList
  property_count: 0
  slug: clearstreet8e71-market-hours-detail-list
- name: Message
  property_count: 9
  slug: clearstreet8e71-message
- name: OfferingDetail
  property_count: 22
  slug: clearstreet8e71-offering-detail
- name: Order
  property_count: 34
  slug: clearstreet8e71-order
- name: PatchScreenerRequest
  property_count: 5
  slug: clearstreet8e71-patch-screener-request
- name: PositionInstruction
  property_count: 14
  slug: clearstreet8e71-position-instruction
- name: Response
  property_count: 7
  slug: clearstreet8e71-response
- name: ScreenerEntry
  property_count: 8
  slug: clearstreet8e71-screener-entry
- name: ScreenerSearchRequest
  property_count: 6
  slug: clearstreet8e71-screener-search-request
- name: SpvDetail
  property_count: 23
  slug: clearstreet8e71-spv-detail
- name: UpdateIoiRequest
  property_count: 2
  slug: clearstreet8e71-update-ioi-request
- name: Version
  property_count: 1
  slug: clearstreet8e71-version
jsonld:
- class_count: 120
  name: Clearstreet8E71 Context
  property_count: 396
  slug: clearstreet8e71-context
layout: provider
modified: '2026-10-08'
name: Clearstreet8e71
nav: Providers
network: true
overview: 'Clearstreet8e71 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, API version API, Calendar API, and 8 more. Tagged areas include Company, Fintech, Brokerage, and Institutional.


  The Clearstreet8e71 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clearstreet8e71''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 22 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Clearstreet8e71 API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 2
  slug: clearstreet8e71-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.4
      facet: regulatory
      mean: 20.6
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 46.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.17
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 59.9
    discoverability: 58.9
    operational_transparency: 28.6
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/clearstreet8e71/clearstreet8e71-2026-11-03T124354.png
security:
- kind: authentication
  name: Clearstreet8e71 Authentication
  slug: clearstreet8e71-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Clearstreet8e71 Domain Security
  slug: clearstreet8e71-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: clearstreet8e71-close-position
  slug: clearstreet8e71-close-position
  url: https://artifacts.apis.io/clearstreet8e71/skills/clearstreet8e71-close-position.md
- name: clearstreet8e71-create-and-retrieve-screener
  slug: clearstreet8e71-create-and-retrieve-screener
  url: https://artifacts.apis.io/clearstreet8e71/skills/clearstreet8e71-create-and-retrieve-screener.md
- name: clearstreet8e71-create-ioi
  slug: clearstreet8e71-create-ioi
  url: https://artifacts.apis.io/clearstreet8e71/skills/clearstreet8e71-create-ioi.md
slug: clearstreet8e71
tags:
- Company
- Fintech
- Brokerage
- Institutional
website: https://www.clearstreet.io
---
