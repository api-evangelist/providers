---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 7
  name: fxapis-com Agentic Access
  operation_count: 100
  slug: fxapis-com-agentic-access
  summary_line: 100 operations · 51 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: Connecting MT5 accounts and reading their state.
  name: fxapis-com Accounts API
  phrasing_intents:
  - id: getV1Accounts
    intent: List connected MT5 accounts
    question: Which MetaTrader 5 accounts are connected to my workspace?
  - id: postV1Accounts
    intent: Connect an MT5 account
    question: How do I connect my MetaTrader 5 account to fxapis?
  - id: getV1AccountsById
    intent: Get one connected MT5 account
    question: What state is a particular MT5 account in?
  - id: deleteV1AccountsById
    intent: Delete an MT5 account and its history
    question: How do I delete an MT5 account and its order history for good?
  - id: getV1AccountsByIdStatus
    intent: Poll an MT5 account's lifecycle state
    question: Is my MT5 account online and ready to trade yet?
  - id: getV1AccountsByIdFigures
    intent: Get an MT5 account's balance, equity and margin
    question: What is the current balance and equity of my MT5 account?
  - id: postV1AccountsByIdPassword
    intent: Replace an MT5 account's password
    question: How do I change the trading password of an MT5 account?
  - id: postV1AccountsByIdServer
    intent: Move an MT5 account to another server
    question: How do I move an MT5 account to a different broker server?
  phrasing_ops: 10
  slug: fxapis-com-accounts-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: 'TradingView alert hooks: a secret URL that turns TradingView alerts into orders on your accounts, with no EA and no VPS. The URL is returned once, when a hook is created or rotated.'
  name: fxapis-com Alerts API
  phrasing_intents:
  - id: getV1AlertHooks
    intent: List TradingView alert hooks
    question: Which TradingView alert hooks have I set up?
  - id: postV1AlertHooks
    intent: Create a TradingView alert hook
    question: How do I get TradingView alerts to open trades on my MetaTrader 5 accounts?
  - id: getV1AlertHooksById
    intent: Read one alert hook
    question: Which accounts and defaults does a particular alert hook use?
  - id: patchV1AlertHooksById
    intent: Change an alert hook's accounts or defaults
    question: Can I change which accounts an alert hook trades?
  - id: deleteV1AlertHooksById
    intent: Delete an alert hook
    question: How do I stop TradingView alerts from trading my accounts?
  - id: postV1AlertHooksByIdRotate
    intent: Rotate an alert hook's URL
    question: How do I rotate an alert hook's URL after it was leaked?
  - id: postV1AlertHooksByIdEnable
    intent: Enable an alert hook
    question: How do I start trading again after disabling an alert hook?
  - id: postV1AlertHooksByIdDisable
    intent: Disable an alert hook
    question: How do I pause TradingView alerts from trading my accounts?
  phrasing_ops: 9
  slug: fxapis-com-alerts-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: Issuing, renaming, re-scoping and revoking this workspace's ordinary keys. Needs an admin key (`fx_admin_…`) — or a signed-in owner or admin in the console; ordinary keys are refused. A key's secret i
  name: fxapis-com API keys API
  phrasing_intents:
  - id: getV1ApiKeys
    intent: List API keys in the workspace
    question: Which API keys exist in my fxapis workspace?
  - id: postV1ApiKeys
    intent: Create an API key
    question: How do I create a new API key for my workspace?
  - id: getV1ApiKeysById
    intent: Get one API key
    question: What scopes and when was a specific key last used?
  - id: patchV1ApiKeysById
    intent: Rename or re-scope an API key
    question: Can I change the scopes of an existing key?
  - id: postV1ApiKeysByIdRevoke
    intent: Revoke an API key
    question: How do I revoke an API key so it stops working right away?
  phrasing_ops: 5
  slug: fxapis-com-api-keys-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: Plans, usage, what the month would cost, invoices, and paying for a plan.
  name: fxapis-com Billing API
  phrasing_intents:
  - id: getV1Plans
    intent: List the available plans and their costs
    question: What plans are available and what do they include?
  - id: getV1BillingUsage
    intent: See this month's usage and cost
    question: How much have I used so far this month, and what would it cost?
  - id: getV1BillingUsageDaily
    intent: Break down usage by day
    question: How did my usage look each day this month?
  - id: getV1BillingSubscription
    intent: View the current subscription
    question: Which plan is my workspace currently paying for?
  - id: getV1BillingInvoices
    intent: List invoices, newest first
    question: What invoices have I been billed for, newest first?
  - id: getV1BillingCryptoCoins
    intent: List coins accepted for crypto payment
    question: Which cryptocurrencies can I pay my bill with?
  - id: getV1BillingInvoicesById
    intent: Get one invoice by id
    question: What are the lines and payment status of a specific invoice?
  phrasing_ops: 7
  slug: fxapis-com-billing-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: 'Managed copy trading: mark an always-on account as a strategy, subscribe other accounts in this workspace, and fxapis repeats the master''s opens, closes, partial closes and stop moves on every followe'
  name: fxapis-com Copy trading API
  phrasing_intents:
  - id: getV1CopyStatus
    intent: Check whether copy trading is paused
    question: Is copy trading currently paused on this server?
  - id: getV1CopyStrategies
    intent: List copy trading strategies
    question: Which accounts are set up as copy trading strategies?
  - id: postV1CopyStrategies
    intent: Make an account a copy trading strategy
    question: How do I turn a master account into a copy trading strategy?
  - id: getV1CopyStrategiesById
    intent: Get a copy trading strategy
    question: What are the details of one copy trading strategy?
  - id: patchV1CopyStrategiesById
    intent: Rename, pause or resume a strategy
    question: Can I rename a copy trading strategy?
  - id: deleteV1CopyStrategiesById
    intent: Archive a copy trading strategy
    question: How do I archive a strategy so no one copies it?
  - id: getV1CopySubscriptions
    intent: List copy trading subscriptions
    question: Which followers are subscribed to copy trading strategies?
  - id: postV1CopySubscriptions
    intent: Subscribe an account to a strategy
    question: How do I start copying a strategy with my own settings?
  phrasing_ops: 14
  slug: fxapis-com-copy-trading-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: 'The event log: every event in this workspace, exactly as webhooks deliver it, kept 7, 30 or 90 days by plan. To catch up after downtime, ask for everything `after` the last event you read from this li'
  name: fxapis-com Events API
  phrasing_intents:
  - id: getV1Events
    intent: List events from webhooks
    question: Which events happened in my workspace while webhooks were on?
  - id: getV1EventsById
    intent: Read one event
    question: What exactly did a webhook deliver for a particular event?
  phrasing_ops: 2
  slug: fxapis-com-events-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  conformant_ops: 2
  description: Liveness and readiness. No key required.
  name: fxapis-com Health API
  phrasing_intents:
  - id: getHealthz
    intent: Check the API process is up
    question: Is the fxapis API process up?
  - id: getReadyz
    intent: Check the API can serve traffic
    question: Is the API ready to serve traffic right now?
  phrasing_ops: 2
  slug: fxapis-com-health-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: 'The durable record: every order, every deal the broker recorded, and what it returned. Includes deals no order of yours caused.'
  name: fxapis-com History API
  phrasing_intents:
  - id: getV1Orders
    intent: List orders across all accounts
    question: Which orders has my workspace placed across every account?
  - id: getV1OrdersById
    intent: Get one order's full record
    question: What did the broker return for a specific order, and what state is it in?
  - id: getV1OrdersByIdDeals
    intent: List deals from one order
    question: How many deals did a single order produce?
  - id: getV1AccountsByIdDeals
    intent: Get an account's full deal history
    question: What deals has the broker recorded against an account, including my own?
  phrasing_ops: 4
  slug: fxapis-com-history-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: 'Markets named once — `XAUUSD`, `US30`, `BTCUSD` — and how each maps onto an account''s broker symbols. An order can name an `instrument` instead of a `symbol`, and trades that account''s own symbol for '
  name: fxapis-com Instruments API
  phrasing_intents:
  - id: getV1Instruments
    intent: List the instruments a signal can name
    question: Which currency pairs, metals and indices can a signal trade?
  - id: getV1AccountsByIdSymbols
    intent: List an account's broker symbols
    question: What symbols does my broker offer?
  - id: getV1AccountsByIdInstruments
    intent: See how an account maps instruments
    question: Which symbol on an account matches a market symbol?
  - id: getV1AccountsByIdSessions
    intent: Get market hours for a symbol
    question: When is a symbol open for trading?
  - id: postV1AccountsByIdSymbolsSync
    intent: Refresh an account's symbol list
    question: How do I force an account to reload its symbols from the broker?
  phrasing_ops: 5
  slug: fxapis-com-instruments-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: Bringing an account online, taking it offline, and changing how it stays connected.
  name: fxapis-com Lifecycle API
  phrasing_intents:
  - id: postV1AccountsByIdWarm
    intent: Bring an account online
    question: How do I connect an account so I can trade it?
  - id: postV1AccountsPrepare
    intent: Bring several accounts online at once
    question: Can I get a batch of accounts online at the same time for a signal?
  - id: postV1AccountsByIdCool
    intent: Take an account offline
    question: How do I take an account offline but keep its stored password?
  - id: postV1AccountsByIdRestart
    intent: Restart an account's connection
    question: My account is online but quotes are stale; can I restart it?
  - id: postV1AccountsByIdDisconnect
    intent: Disconnect and erase an account's credential
    question: How do I disconnect an account and delete its stored password?
  - id: postV1AccountsByIdMode
    intent: Change how eagerly an account stays connected
    question: Can I make an account stay connected only when I need it?
  phrasing_ops: 6
  slug: fxapis-com-lifecycle-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: Prices from each account's own broker, read live from its terminal. Each broker quotes differently, and these are the prices that account trades at.
  name: fxapis-com Market data API
  phrasing_intents:
  - id: getV1AccountsByIdQuotes
    intent: Get live broker prices for an account
    question: What are the live bid, ask and spread prices my account trades at?
  - id: getV1AccountsByIdCandles
    intent: Get price history bars for an account's broker
    question: Can I pull daily or hourly candles from my account's broker?
  phrasing_ops: 2
  slug: fxapis-com-market-data-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: Who is in this workspace, who has been invited, and what each may do. **Console only:** managed by a signed-in owner or admin in the fxapis console. Every API key and admin key is refused, so these op
  name: fxapis-com Members API
  phrasing_intents:
  - id: getV1Members
    intent: List members of the workspace
    question: Who are the members of my fxapis workspace and what roles do they hold?
  - id: patchV1MembersById
    intent: Change a member's role
    question: How do I change a workspace member's role?
  - id: postV1MembersByIdRemove
    intent: Remove a workspace member
    question: How do I remove someone from my workspace?
  - id: getV1MembersInvitations
    intent: List open invitations
    question: Which invitations to my workspace are still open?
  - id: postV1MembersInvitations
    intent: Invite someone to the workspace
    question: How do I invite a colleague to my workspace?
  - id: postV1MembersInvitationsByIdRevoke
    intent: Withdraw an invitation
    question: How do I withdraw an invitation I sent?
  - id: postV1MembersInvitationsByIdResend
    intent: Resend an invitation
    question: How do I send an invitation again to someone who didn't get it?
  phrasing_ops: 7
  slug: fxapis-com-members-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: Placing orders and reading positions. The endpoints that move money.
  name: fxapis-com Trading API
  phrasing_intents:
  - id: postV1AccountsByIdOrdersMarket
    intent: Place a market order
    question: How do I buy or sell a currency pair at the current market price?
  - id: postV1AccountsByIdPositionsByPositionIdClose
    intent: Close a position
    question: How do I close an open position in my account?
  - id: postV1AccountsByIdPositionsByPositionIdModify
    intent: Move a position's stop loss or take profit
    question: How do I change the stop loss on an open position?
  - id: postV1AccountsByIdOrdersPending
    intent: Place a limit, stop or stop-limit order
    question: How do I buy a currency pair at a better price than the market?
  - id: postV1OrdersByIdModify
    intent: Move a pending order's price or levels
    question: How do I change the price of an order that hasn't triggered yet?
  - id: postV1OrdersByIdCancel
    intent: Cancel a pending order
    question: How do I cancel an order that hasn't triggered yet?
  - id: postV1AccountsByIdCalculate
    intent: Check margin or profit before placing an order
    question: Will placing this order push me over my margin limit?
  - id: postV1AccountsByIdReconcile
    intent: Reconcile pending order results with the broker
    question: How do I confirm the result of an order that came back as unknown?
  phrasing_ops: 9
  slug: fxapis-com-trading-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: 'Multi-account orders: one trade placed on many accounts at once, with a result for each account. For signals that should reach every follower at the same moment.'
  name: fxapis-com Waves API
  phrasing_intents:
  - id: postV1ExecutionWaves
    intent: Place one trade on many accounts
    question: How do I open the same trade on several of my MetaTrader 5 accounts at once?
  - id: getV1ExecutionWaves
    intent: List multi-account orders
    question: Which multi-account orders have I placed in this workspace?
  - id: getV1ExecutionWavesById
    intent: Follow a multi-account order
    question: Has my multi-account wave been sent yet?
  - id: postV1ExecutionWavesByIdCancel
    intent: Cancel a multi-account order
    question: Can I cancel a multi-account wave before any orders go out?
  phrasing_ops: 4
  slug: fxapis-com-waves-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: 'Event webhooks: a signed POST to your HTTPS endpoint when an order fills or is rejected, a position opens or closes, an account changes state, or a multi-account order finishes. Retried over about 44.'
  name: fxapis-com Webhooks API
  phrasing_intents:
  - id: getV1Webhooks
    intent: List webhook endpoints
    question: Which webhook endpoints have I set up for my MT5 account?
  - id: postV1Webhooks
    intent: Create a webhook endpoint
    question: How do I get MT5 events pushed to my own server?
  - id: getV1WebhooksById
    intent: Read a webhook endpoint
    question: What is the health of one webhook endpoint?
  - id: patchV1WebhooksById
    intent: Change a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: deleteV1WebhooksById
    intent: Delete a webhook endpoint
    question: How do I stop MT5 events being sent to an endpoint?
  - id: postV1WebhooksByIdEnable
    intent: Enable a webhook endpoint
    question: How do I turn a disabled webhook endpoint back on?
  - id: postV1WebhooksByIdDisable
    intent: Disable a webhook endpoint
    question: How do I pause events going to a webhook endpoint?
  - id: postV1WebhooksByIdRotate
    intent: Rotate a webhook endpoint's secret
    question: How do I rotate the signing secret of a webhook endpoint?
  phrasing_ops: 13
  slug: fxapis-com-webhooks-api
- baseURL: https://api.fxapis.com
  baseurl_source: declared
  description: 'The workspace a credential belongs to: its plan, and whether trading is switched off.'
  name: fxapis-com Workspace API
  phrasing_intents:
  - id: getV1Workspace
    intent: See the workspace this credential belongs to
    question: Which workspace does my API credential belong to?
  phrasing_ops: 1
  slug: fxapis-com-workspace-api
artifact_total: 23
asyncapis:
- description: ''
  name: Fxapis Com Webhooks
  slug: fxapis-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fxapis-com/capabilities/fxapis-com-capability-edges.yml
  title: fxapis-com Business Capability Map
  type: CapabilityMap
  url: capabilities/fxapis-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fxapis-com/agentic-access/fxapis-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fxapis-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fxapis-com/plans/fxapis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fxapis-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fxapis-com/rules/fxapis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fxapis-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fxapis-com/vocabulary/fxapis-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fxapis-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fxapis-com/asyncapi/fxapis-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fxapis-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/fxapis-com/changelog/fxapis-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fxapis-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/fxapis-com/conventions/fxapis-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fxapis-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fxapis-com/conventions/fxapis-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fxapis-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fxapis-com/authentication/fxapis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fxapis-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fxapis.com
- group: design
  href: https://artifacts.apis.io/fxapis-com/lifecycle/fxapis-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fxapis-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fxapis-com/errors/fxapis-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fxapis-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fxapis-com/conformance/fxapis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fxapis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fxapis-com/llms/fxapis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fxapis-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fxapis-com/well-known/fxapis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fxapis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fxapis-com/hosts/fxapis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fxapis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fxapis-com/vendors/fxapis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fxapis-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fxapis-com/packages/fxapis-com-packages.yml
  title: ''
  type: SDKs
  url: packages/fxapis-com-packages.yml
- group: build
  href: https://artifacts.apis.io/fxapis-com/packages/fxapis-com-packages.yml
  title: ''
  type: Packages
  url: packages/fxapis-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://fxapis.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://fxapis.com/changelog
- group: auth
  href: https://artifacts.apis.io/fxapis-com/security/fxapis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fxapis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fxapis.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fxapis.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fxapis.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fxapis.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fxapis.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://fxapis.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fxapis.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fxapis.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fxapis.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FXapis
- group: commercial
  href: https://artifacts.apis.io/fxapis-com/terms/fxapis-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fxapis-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fxapis-com/privacy/fxapis-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fxapis-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fxapis-com/eligibility/fxapis-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fxapis-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fxapis-com/ai-preferences/fxapis-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fxapis-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fxapis/fxapis-claude-plugins
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.fxapis.com/openapi.json
  - status: 401
    url: https://api.fxapis.com/mcp
  - status: 200
    url: https://fxapis.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Fxapis provides a cloud-hosted MetaTrader 5 (MT5) API that enables developers to connect, trade, and manage multiple MT5 broker accounts via a single RESTful interface. The platform offers scoped API keys, idempotent order execution, multi‑account batch trading, and comprehensive SDKs in TypeScript and Python. It targets fintech developers, signal providers, copy‑trading services, and prop‑firms seeking fast, reliable access to MT5 brokerage functionality without managing terminals or VPS infrastructure. Fxapis also supplies open‑source client libraries, example projects, and a hosted MCP server for AI agent integration.
finops:
- has_sources: true
  method: derived
  name: fxapis-com Finops
  primary_unit: seat
  service_category: ''
  slug: fxapis-com-finops
  template: false
image: https://fxapis.com/opengraph-image
layout: provider
modified: '2026-10-30'
name: fxapis-com
nav: Providers
network: true
overview: 'fxapis-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accounts API, Alerts API, API keys API, and 13 more. Tagged areas include Company, Fintech, Trading, MT5, and Cloud.


  The fxapis-com catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  fxapis-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: fxapis-com Plans Pricing
  plan_count: 4
  slug: fxapis-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: fxapis-com API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 9
  slug: fxapis-com-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.82
  coverage:
    artifact_dirs: 37
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 64.4
    discoverability: 73.2
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fxapis-com/fxapis-com-2026-11-03T132411.png
security:
- kind: authentication
  name: fxapis-com Authentication
  slug: fxapis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: fxapis-com Domain Security
  slug: fxapis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fxapis-com
tags:
- Company
- Fintech
- Trading
- MT5
- Cloud
website: https://fxapis.com/
---
