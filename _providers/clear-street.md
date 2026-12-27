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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Clear Street Agentic Access
  operation_count: 98
  slug: clear-street-agentic-access
  summary_line: 98 operations · 34 acting
api_count: 3
apis:
- description: Clear Street's official remote Model Context Protocol server, exposing the Clear Street Trading API to AI assistants such as Claude and Gemini. OAuth-protected per RFC 9728 — an anonymous request retu
  name: Clear Street MCP Server
  slug: mcp
- baseURL: https://api.clearstreet.io/v1
  baseurl_source: declared
  description: Clear Street's legacy post-trade API for booking and cancelling trades and for submitting bulk trade-file uploads. Published as a Swagger 2.0 document in the clear-street/docs GitHub repository alongs
  name: Clear Street API (Trades and Uploads)
  slug: legacy-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Accounts API from Clear Street — 6 operation(s) for accounts.
  name: Clear Street Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List all accounts
    question: Which accounts are available to me?
  - id: getAccount
    intent: Look up an account by ID or number
    question: How do I find an account when I only have its number?
  - id: get_accounts
    intent: List accounts with filters
    question: Can I find accounts whose name contains a word?
  - id: get_account_by_id
    intent: Get an account's details
    question: What are the mailing address and phone number on file for an account?
  - id: patch_account_by_id
    intent: Update an account's risk settings
    question: How do I change the risk settings on an account?
  - id: get_account_balances
    intent: Get an account's balances
    question: What are the current balances in an account?
  - id: get_portfolio_history
    intent: Get daily portfolio history
    question: How has an account's portfolio changed day by day?
  phrasing_ops: 7
  slug: clear-street-accounts-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for API service metadata.
  name: Clear Street API version API
  phrasing_intents:
  - id: get_version
    intent: Get the API version string
    question: Which version of the Clear Street API is this endpoint on?
  phrasing_ops: 1
  slug: clear-street-api-version-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Access clocks and financial calendars for market sessions and events.
  name: Clear Street Calendar API
  phrasing_intents:
  - id: get_market_hours_calendar
    intent: Get market hours for a date
    question: When does the US equities market open and close today?
  - id: get_clock
    intent: Get the current server time
    question: What time is it on the server right now?
  phrasing_ops: 2
  slug: clear-street-calendar-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Entities API from Clear Street — 2 operation(s) for entities.
  name: Clear Street Entities API
  phrasing_intents:
  - id: listEntities
    intent: List entities
    question: Which entities are available in Clear Street?
  - id: getEntity
    intent: Get an entity
    question: How do I look up one entity by its ID?
  phrasing_ops: 2
  slug: clear-street-entities-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Holdings API from Clear Street — 1 operation(s) for holdings.
  name: Clear Street Holdings API
  phrasing_intents:
  - id: listHoldings
    intent: List a brokerage account's holdings
    question: What positions does a brokerage account hold?
  phrasing_ops: 1
  slug: clear-street-holdings-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Retrieve instrument analytics, market data, news, and related reference data.
  name: Clear Street Instrument Data API
  phrasing_intents:
  - id: get_all_instrument_events
    intent: List corporate events across all securities
    question: What dividends, splits and earnings are coming up across every security?
  - id: get_instrument_analyst_consensus
    intent: Get analyst ratings and price targets
    question: What price target and rating do analysts have for this stock?
  - id: get_instrument_balance_sheet_statements
    intent: Get an instrument's balance sheets
    question: Where can I see a company's balance sheets?
  - id: get_instrument_cash_flow_statements
    intent: Get an instrument's cash flow statements
    question: How much cash does a company generate from operations, investing and financing?
  - id: get_instrument_events
    intent: List an instrument's corporate events
    question: When is the next dividend or split for this stock?
  - id: get_instrument_fundamentals
    intent: Get an instrument's fundamentals and company profile
    question: What are the key fundamentals and company profile for this stock?
  - id: get_instrument_income_statements
    intent: Get an instrument's income statements
    question: What are a company's quarterly revenues and earnings?
  - id: get_daily_summaries
    intent: Get OHLV and current price for securities
    question: What is the open, high, low, volume and current price for my securities?
  phrasing_ops: 10
  slug: clear-street-instrument-data-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Instruments API from Clear Street — 6 operation(s) for instruments.
  name: Clear Street Instruments API
  phrasing_intents:
  - id: listInstruments
    intent: List all available instruments
    question: What instruments can I trade?
  - id: getInstrument
    intent: Look up an instrument by symbol
    question: How do I look up an instrument's details from its symbol?
  - id: get_instruments
    intent: List tradeable instruments
    question: Which stocks are marginable?
  - id: get_option_contracts
    intent: List options contracts for an underlier
    question: What options contracts exist for a given stock?
  - id: search_instruments
    intent: Search instruments by symbol, name or CUSIP
    question: How do I find a stock by its ticker or company name?
  - id: get_instrument_by_id
    intent: Get an instrument's details by ID
    question: How do I get full details for one instrument?
  phrasing_ops: 6
  slug: clear-street-instruments-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Inventories API from Clear Street — 1 operation(s) for inventories.
  name: Clear Street Inventories API
  phrasing_intents:
  - id: getInventory
    intent: Get located inventory for a symbol
    question: How much of a stock symbol do I have on location?
  phrasing_ops: 1
  slug: clear-street-inventories-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Locates API from Clear Street — 2 operation(s) for locates.
  name: Clear Street Locates API
  phrasing_intents:
  - id: createLocateOrder
    intent: Request borrowed shares for short-selling
    question: How do I borrow shares to short-sell a stock?
  - id: listLocateOrders
    intent: List locate orders
    question: Which borrowed shares have I requested for short-selling?
  - id: getLocateOrder
    intent: Get a locate order
    question: What is the status of one locate order?
  - id: updateLocateOrder
    intent: Accept or decline a locate order
    question: How do I accept or decline a borrowed shares offer?
  phrasing_ops: 4
  slug: clear-street-locates-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Margin API from Clear Street — 2 operation(s) for margin.
  name: Clear Street Margin API
  phrasing_intents:
  - id: getRegTMargin
    intent: Get Reg-T margin for an entity
    question: What is the latest Reg-T margin for my entity?
  - id: getPortfolioMargin
    intent: Get portfolio margin for an entity
    question: What is the latest portfolio margin for my entity?
  phrasing_ops: 2
  slug: clear-street-margin-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Margin Simulations API from Clear Street — 2 operation(s) for margin simulations.
  name: Clear Street Margin Simulations API
  phrasing_intents:
  - id: createRegTMarginSimulation
    intent: Simulate Reg-T margin for prices or trades
    question: How do I estimate Reg-T margin if prices move up or down?
  - id: getRegTMarginSimulation
    intent: Get a Reg-T margin simulation
    question: What margin would a Reg-T simulation have returned?
  phrasing_ops: 2
  slug: clear-street-margin-simulations-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Thread-centric AI assistant for conversational trading. Create threads to start conversations, poll response objects for in-progress output, and read finalized messages from thread history. Thread/mes
  name: Clear Street Omni AI API
  phrasing_intents:
  - id: get_entitlement_agreements
    intent: List signable entitlement agreements
    question: Which consent agreements can I sign before using Omni AI?
  - id: get_entitlements
    intent: List my active entitlement grants
    question: Which entitlement grants have I been given?
  - id: create_entitlements
    intent: Record consent and upsert entitlement grants
    question: How do I record consent for several accounts and upsert their entitlement grants at once?
  - id: delete_entitlement
    intent: Revoke an entitlement grant
    question: How do I revoke a single entitlement grant?
  - id: get_message_by_id
    intent: Get a finalized assistant message
    question: Where do I fetch a finalized assistant message after its turn completes?
  - id: submit_feedback
    intent: Rate a finalized assistant message
    question: How do I rate an assistant message with a score and comment?
  - id: get_response_by_id
    intent: Poll an in-progress or completed response
    question: How do I poll an assistant response while it's still running?
  - id: cancel_response
    intent: Cancel an in-progress response
    question: How do I cancel an assistant response that's still queued or running?
  phrasing_ops: 14
  slug: clear-street-omni-ai-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Orders API from Clear Street — 6 operation(s) for orders.
  name: Clear Street Orders API
  phrasing_intents:
  - id: createBulkOrders
    intent: Create many orders in one request
    question: Can I submit up to 1000 orders in a single request?
  - id: createOrder
    intent: Place a single order
    question: How do I buy or sell a stock with a limit price?
  - id: listOrders
    intent: List today's orders for an account
    question: What orders did I place today on my account?
  - id: deleteAllOrders
    intent: Cancel all open orders in an account
    question: Can I clear out every open order on an account in one call?
  - id: getOrder
    intent: Get an order by ID
    question: What is the status of one order I placed?
  - id: deleteOrder
    intent: Cancel one order
    question: Can I cancel a single order that is still open?
  - id: updateOrder
    intent: Change an order's price or quantity
    question: Can I change the price of an order I already placed?
  - id: get_executions
    intent: List filled executions for an account
    question: Which trades have executed against my orders?
  phrasing_ops: 14
  slug: clear-street-orders-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Performance API from Clear Street — 1 operation(s) for performance.
  name: Clear Street Performance API
  phrasing_intents:
  - id: listPNLSums
    intent: List PNL summations for an account
    question: How has my account performed in P&L over a date range?
  phrasing_ops: 1
  slug: clear-street-performance-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The PNL API from Clear Street — 3 operation(s) for pnl.
  name: Clear Street PNL API
  phrasing_intents:
  - id: getEntityPnlSummary
    intent: Get P&L summary for an entity
    question: What is the profit and loss for all accounts in an entity?
  - id: getAccountPnlSummary
    intent: Get P&L summary for an account
    question: What is the profit and loss for one account?
  - id: listPnlDetails
    intent: List P&L details for an account
    question: What are the line-item P&L details for an account?
  phrasing_ops: 3
  slug: clear-street-pnl-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Positions API from Clear Street — 6 operation(s) for positions.
  name: Clear Street Positions API
  phrasing_intents:
  - id: getPosition
    intent: Get one position
    question: What is my current position in a particular stock?
  - id: listPositions
    intent: List positions for an account
    question: Which positions do I hold across my whole account?
  - id: get_positions
    intent: List positions for an account (v1)
    question: Can I list every position in an account using the v1 endpoint?
  - id: close_positions
    intent: Close all positions in an account
    question: How do I close every position in an account at once?
  - id: get_position_instructions
    intent: Check position instructions
    question: What position instructions are still pending for my account?
  - id: submit_position_instructions
    intent: Submit position instructions
    question: How do I exercise or do not exercise options against my account?
  - id: cancel_position_instruction
    intent: Cancel a position instruction
    question: Can I cancel an option exercise instruction I submitted?
  - id: close_position
    intent: Close one position
    question: How do I close just one position in an account?
  phrasing_ops: 8
  slug: clear-street-positions-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Rates API from Clear Street — 1 operation(s) for rates.
  name: Clear Street Rates API
  phrasing_intents:
  - id: listEasyBorrows
    intent: List easy-to-borrow stock symbols
    question: Which stocks can I borrow easily right now?
  phrasing_ops: 1
  slug: clear-street-rates-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Search instruments and manage saved screeners.
  name: Clear Street Screener API
  phrasing_intents:
  - id: get_screeners
    intent: List my saved screeners
    question: Which saved screener configurations do I have?
  - id: create_screener
    intent: Save a new screener
    question: How do I save a new screener with filters and columns?
  - id: get_screener_by_id
    intent: Get a saved screener
    question: What filters and columns does a particular screener have?
  - id: replace_screener
    intent: Update a saved screener
    question: How do I change the filters on a screener I already saved?
  - id: delete_screener
    intent: Delete a saved screener
    question: Can I delete a screener I no longer use?
  - id: search_screener
    intent: Search instruments with filters
    question: How do I screen stocks or instruments with structured filters?
  phrasing_ops: 6
  slug: clear-street-screener-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Trade endpoints are used to insert or cancel trades into a our systems.
  name: Clear Street Trades API
  phrasing_intents:
  - id: trades_insert
    intent: Insert trades atomically
    question: How do I send a batch of trades so they all go through or none at all?
  - id: trades_cancel
    intent: Cancel a trade
    question: How do I cancel a trade by its trade ID?
  - id: getTrade
    intent: Get a trade
    question: What is the status of a specific trade?
  - id: listTrades
    intent: List trades for today
    question: What trades has an account done today?
  phrasing_ops: 4
  slug: clear-street-trades-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: 'Upload endpoints allow you to upload a `CSV` file that contain trades, in the same format as our <b>[trade-file specification](https://github.com/clear-street/docs/blob/master/trade_file.md)</b>. You '
  name: Clear Street Uploads API
  phrasing_intents:
  - id: uploads_insert_create
    intent: Upload a CSV of trades to insert
    question: How do I bulk upload a CSV of trades to insert?
  - id: uploads_cancel_create
    intent: Upload a CSV of trades to cancel
    question: How do I bulk cancel trades with a CSV?
  - id: uploads_get_by_id
    intent: Check a trade upload's status
    question: Has my trade upload finished processing?
  phrasing_ops: 3
  slug: clear-street-uploads-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Create and manage watchlists.
  name: Clear Street Watchlist API
  phrasing_intents:
  - id: get_watchlists
    intent: List watchlists
    question: Which watchlists do I have set up?
  - id: create_watchlist
    intent: Create a watchlist
    question: How do I create a new watchlist?
  - id: get_watchlist_by_id
    intent: Get a watchlist with its items
    question: What instruments are in a particular watchlist?
  - id: delete_watchlist
    intent: Delete a watchlist and its items
    question: How do I delete a watchlist and everything in it?
  - id: add_watchlist_item
    intent: Add an instrument to a watchlist
    question: How do I add a stock or option to a watchlist?
  - id: delete_watchlist_item
    intent: Remove an instrument from a watchlist
    question: How do I take an instrument off a watchlist?
  phrasing_ops: 6
  slug: clear-street-watchlist-api
artifact_total: 58
asyncapis:
- description: ''
  name: Clear Street Studio Events
  slug: clear-street-studio-events
collections:
- collection_type: open
  name: Clear Street Accounts API
  slug: open-clear-street-accounts-api
- collection_type: open
  name: Clear Street Trading API version API
  slug: open-clear-street-api-version-api
- collection_type: open
  name: Clear Street Trading Calendar API
  slug: open-clear-street-calendar-api
- collection_type: open
  name: Common API Models Entities API
  slug: open-clear-street-entities-api
- collection_type: open
  name: Common API Models Holdings API
  slug: open-clear-street-holdings-api
- collection_type: open
  name: Clear Street Trading Instrument Data API
  slug: open-clear-street-instrument-data-api
- collection_type: open
  name: Clear Street Instruments API
  slug: open-clear-street-instruments-api
- collection_type: open
  name: Common API Models Inventories API
  slug: open-clear-street-inventories-api
- collection_type: open
  name: Common API Models Locates API
  slug: open-clear-street-locates-api
- collection_type: open
  name: Common API Models Margin API
  slug: open-clear-street-margin-api
- collection_type: open
  name: Common API Models Margin Simulations API
  slug: open-clear-street-margin-simulations-api
- collection_type: open
  name: Clear Street Trading Omni AI API
  slug: open-clear-street-omni-ai-api
- collection_type: open
  name: Clear Street Orders API
  slug: open-clear-street-orders-api
- collection_type: open
  name: Common API Models Performance API
  slug: open-clear-street-performance-api
- collection_type: open
  name: Common API Models PNL API
  slug: open-clear-street-pnl-api
- collection_type: open
  name: Clear Street Positions API
  slug: open-clear-street-positions-api
- collection_type: open
  name: Common API Models Rates API
  slug: open-clear-street-rates-api
- collection_type: open
  name: Clear Street Trading Screener API
  slug: open-clear-street-screener-api
- collection_type: open
  name: Clear Street Trades API
  slug: open-clear-street-trades-api
- collection_type: open
  name: Clear Street Uploads API
  slug: open-clear-street-uploads-api
- collection_type: open
  name: Clear Street Trading Watchlist API
  slug: open-clear-street-watchlist-api
common:
- group: other
  href: https://artifacts.apis.io/clear-street/capabilities/clear-street-capability-edges.yml
  title: Clear Street Business Capability Map
  type: CapabilityMap
  url: capabilities/clear-street-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clear-street/agentic-access/clear-street-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clear-street-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.clearstreet.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.clearstreet.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clearstreet.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clearstreet.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clearstreet.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.clearstreet.com/
- group: start
  title: ''
  type: Login
  url: https://auth.clearstreet.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearstreet.io/legal/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearstreet.io/legal/regulatory-disclosures
- group: operate
  title: ''
  type: Support
  url: https://www.clearstreet.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.clearstreet.io/news/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clear-street
- group: agent
  href: https://artifacts.apis.io/clear-street/llms/clear-street-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clear-street-llms.txt
- group: build
  href: https://artifacts.apis.io/clear-street/packages/clear-street-packages.yml
  title: ''
  type: Packages
  url: packages/clear-street-packages.yml
- group: build
  href: https://artifacts.apis.io/clear-street/packages/clear-street-packages.yml
  title: ''
  type: SDKs
  url: packages/clear-street-packages.yml
- group: build
  href: https://artifacts.apis.io/clear-street/cli/clear-street-cli.yml
  title: ''
  type: CLI
  url: cli/clear-street-cli.yml
- group: agent
  href: https://artifacts.apis.io/clear-street/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/clear-street/mcp/clear-street-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clear-street-mcp.yml
- group: build
  href: https://artifacts.apis.io/clear-street/mcp/clear-street-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clear-street-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clear-street/well-known/clear-street-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clear-street-well-known.yml
- group: auth
  href: https://artifacts.apis.io/clear-street/authentication/clear-street-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clear-street-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clear-street/scopes/clear-street-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clear-street-scopes.yml
- group: design
  href: https://artifacts.apis.io/clear-street/conventions/clear-street-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clear-street-conventions.yml
- group: design
  href: https://artifacts.apis.io/clear-street/conventions/clear-street-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clear-street-conventions.yml
- group: design
  href: https://artifacts.apis.io/clear-street/errors/clear-street-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clear-street-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clear-street/lifecycle/clear-street-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clear-street-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.clearstreet.com/changelog/
- group: operate
  href: https://artifacts.apis.io/clear-street/changelog/clear-street-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clear-street-changelog.yml
- group: design
  href: https://artifacts.apis.io/clear-street/conformance/clear-street-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clear-street-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.clearstreet.io/legal/clear-street-trust-center
- group: auth
  href: https://artifacts.apis.io/clear-street/security/clear-street-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clear-street-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.clearstreet.io/legal/security
- group: auth
  href: https://artifacts.apis.io/clear-street/security/clear-street-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clear-street-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clear-street/security/clear-street-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clear-street-domain-security.yml
- group: start
  href: https://artifacts.apis.io/clear-street/sandbox/clear-street-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clear-street-sandbox.yml
- group: design
  href: https://artifacts.apis.io/clear-street/asyncapi/clear-street-studio-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/clear-street-studio-events.yml
- group: design
  href: https://artifacts.apis.io/clear-street/data-model/clear-street-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clear-street-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clear-street/deprecation/clear-street-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/clear-street-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/clear-street/compliance/clear-street-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clear-street-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clear-street/clearstreet-skills
created: '2026-08-02'
description: 'Clear Street is a New York–based financial technology firm building independent, cloud-native prime brokerage, clearing, and execution infrastructure for institutional and active individual traders. It is a FINRA/SIPC member broker-dealer, a CFTC-registered Futures Commission Merchant, and FCA-authorised in the UK. Clear Street ships three public API surfaces: the Clear Street Trading API (OpenAPI 3.1, api.clearstreet.com) covering accounts, orders, executions, positions, instruments, market data, screeners, watchlists and the Omni AI financial copilot; the Clear Street Studio API (OpenAPI 3.0, prime-brokerage holdings, locates, easy-borrows, P&L, and Reg-T/portfolio margin) with a companion WebSocket activity stream; and an OAuth-protected remote MCP server for AI agents. First-party SDKs ship for Python, TypeScript, Go and Kotlin/Java, alongside a Go CLI (clst) and a published set of open Agent Skills.'
image: https://clear-street.github.io/docs/assets/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.clearstreet.com over HTTP.
  name: Clear Street MCP
  slug: clear-street-mcp
modified: '2026-08-02'
name: Clear Street
nav: Providers
network: true
overview: 'Clear Street publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including API (Trades and Uploads), Accounts API, API version API, and 20 more. Tagged areas include Company, Financial Services, Capital Markets, Prime Brokerage, and Trading.


  The Clear Street catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Clear Street''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, CLI, and 35 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Clear Street API Rules
  rule_count: 63
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 13
  slug: clear-street-rules
scopes:
- name: Clear Street Scopes
  scope_count: 5
  slug: clear-street-scopes
  summary_line: 5 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 20.6
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.32
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 61.9
    developer_ergonomics: 86.0
    discoverability: 80.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 4.8
      total: 21
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/clear-street/clear-street-2026-08-07T163444.png
security:
- kind: authentication
  name: Clear Street Authentication
  slug: clear-street-authentication
  summary_line: http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Clear Street Domain Security
  slug: clear-street-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clear Street Vulnerability Disclosure
  slug: clear-street-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Clear Street Trust Center
  slug: clear-street-trust-center
  summary_line: SOC 2 Type II
skill_count: 5
skills:
- name: clearstreet-borrow-check
  slug: clearstreet-borrow-check
  url: https://artifacts.apis.io/clear-street/skills/clearstreet-borrow-check.md
- name: clearstreet-earnings-radar
  slug: clearstreet-earnings-radar
  url: https://artifacts.apis.io/clear-street/skills/clearstreet-earnings-radar.md
- name: clearstreet-fundamentals-deep-dive
  slug: clearstreet-fundamentals-deep-dive
  url: https://artifacts.apis.io/clear-street/skills/clearstreet-fundamentals-deep-dive.md
- name: clearstreet-omni-research
  slug: clearstreet-omni-research
  url: https://artifacts.apis.io/clear-street/skills/clearstreet-omni-research.md
- name: clearstreet-screener
  slug: clearstreet-screener
  url: https://artifacts.apis.io/clear-street/skills/clearstreet-screener.md
slug: clear-street
tags:
- Company
- Financial Services
- Capital Markets
- Prime Brokerage
- Trading
- Brokerage
- Clearing
- Market Data
- Fintech
- Investing
website: https://www.clearstreet.io/
---
