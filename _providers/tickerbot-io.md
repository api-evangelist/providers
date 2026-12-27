---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: tickerbot-io Agentic Access
  operation_count: 41
  slug: tickerbot-io-agentic-access
  summary_line: 41 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: The Bars API from tickerbot-io — 1 operation(s) for bars.
  name: tickerbot-io Bars API
  phrasing_intents:
  - id: get_bars
    intent: Get OHLCV bars for a ticker
    question: Can I get daily bars for a stock going back to 2003?
  phrasing_ops: 1
  slug: tickerbot-io-bars-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: Phone registrations backing the mobile_push webhook channel.
  name: tickerbot-io Devices API
  phrasing_intents:
  - id: register_device
    intent: Register a mobile push token
    question: How do I get push notifications on my phone?
  - id: list_devices
    intent: List registered devices
    question: Which devices are registered on my account?
  - id: delete_device
    intent: Unregister a mobile device
    question: How do I stop push notifications going to a device?
  phrasing_ops: 3
  slug: tickerbot-io-devices-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: The ETF API from tickerbot-io — 2 operation(s) for etf.
  name: tickerbot-io ETF API
  phrasing_intents:
  - id: get_etf_holdings
    intent: List an ETF's holdings ranked by weight
    question: What does an ETF hold, heaviest first?
  - id: get_etf_sectors
    intent: List an ETF's sector weights
    question: What sectors make up an ETF?
  phrasing_ops: 2
  slug: tickerbot-io-etf-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: One cross-ticker timeline over dividends, splits, insider transactions, and analyst actions, plus fire-on-ingest webhooks.
  name: tickerbot-io Events API
  phrasing_intents:
  - id: list_events
    intent: List corporate events across tickers
    question: What earnings, dividends and splits happened across the market today?
  - id: subscribe_events
    intent: Send new earnings and dividend events to a webhook
    question: How do I get every earnings announcement for the stocks I own pushed to my server?
  phrasing_ops: 2
  slug: tickerbot-io-events-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  conformant_ops: 2
  description: Health and version probes.
  name: tickerbot-io Meta API
  phrasing_intents:
  - id: get_health
    intent: Check the service is up
    question: Is the tickerbot service up right now?
  - id: get_version
    intent: Get the running service version
    question: Which build of tickerbot is running?
  phrasing_ops: 2
  slug: tickerbot-io-meta-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: Article-level news with sentiment, queryable through the same SQL grammar as /scan.
  name: tickerbot-io News API
  phrasing_intents:
  - id: search_news
    intent: Search the news archive
    question: Can I find news articles about a stock using full-text search?
  phrasing_ops: 1
  slug: tickerbot-io-news-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: Universe-wide SQL queries, live and at any past moment, with resource-level subscribe.
  name: tickerbot-io Scan API
  phrasing_intents:
  - id: get_scan
    intent: Run a scan with a GET request
    question: Can I run a ticker scan using query-string parameters instead of a JSON body?
  - id: scan
    intent: Run a SQL scan across tickers
    question: How do I find every stock that broke out above its 200-day high?
  - id: subscribe_scan
    intent: Subscribe a webhook to a scan
    question: How do I get a webhook that fires every time a stock hits a new high?
  phrasing_ops: 3
  slug: tickerbot-io-scan-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: The Series API from tickerbot-io — 1 operation(s) for series.
  name: tickerbot-io Series API
  phrasing_intents:
  - id: get_series
    intent: Get aligned signals for tickers over time
    question: Can I pull a single column's history for several tickers on the same time grid?
  phrasing_ops: 1
  slug: tickerbot-io-series-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: Unified catalog, live + as-of match sets, per-ticker time series, custom-signal CRUD (every plan), and resource-level subscribe.
  name: tickerbot-io Signals API
  phrasing_intents:
  - id: list_signals
    intent: List built-in and custom signals
    question: What built-in signals can I name in a query?
  - id: create_custom_signal
    intent: Save a custom boolean signal
    question: How do I save a named boolean SQL predicate as a custom signal?
  - id: get_signal
    intent: See which tickers match a signal now
    question: Which stocks are currently above their 50-day moving average?
  - id: update_custom_signal
    intent: Edit a custom signal's expression or description
    question: Can I rename a custom signal or change its expression?
  - id: delete_custom_signal
    intent: Delete a custom signal
    question: How do I delete a custom signal I no longer use?
  - id: subscribe_signal
    intent: Push a webhook when a ticker matches a signal
    question: How do I get a webhook fired whenever a stock hits a condition?
  phrasing_ops: 6
  slug: tickerbot-io-signals-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: Current state, point-in-time snapshot (?asof=), corporate-event log, and resource-level subscribe.
  name: tickerbot-io Tickers API
  phrasing_intents:
  - id: list_tickers
    intent: Browse every tracked ticker
    question: Which symbols does Tickerbot track, active or delisted?
  - id: get_ticker
    intent: Get the current state of one or more tickers
    question: What is the current price and volume of a stock right now?
  - id: get_ticker_coverage
    intent: See how far back data is held for a ticker
    question: How much historical data do we have for this ticker?
  - id: subscribe_ticker
    intent: Push a ticker when a condition matches
    question: Can I get a webhook fired whenever a stock price crosses a threshold?
  phrasing_ops: 4
  slug: tickerbot-io-tickers-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: Named ticker lists — customer-defined and system-managed (top_10, top_100).
  name: tickerbot-io Universes API
  phrasing_intents:
  - id: list_universes
    intent: List my ticker universes
    question: Which ticker universes have I saved?
  - id: create_universe
    intent: Create a named ticker universe
    question: How do I save a list of tickers as a named universe?
  - id: list_system_universes
    intent: List the built-in ticker universes
    question: What are the built-in universes like top_10 and top_100?
  - id: get_universe
    intent: Fetch a single universe
    question: What tickers are in a particular universe?
  - id: update_universe
    intent: Update a universe's members or name
    question: How do I add or remove tickers from an existing universe?
  - id: delete_universe
    intent: Delete one of my universes
    question: How do I permanently delete a universe I no longer use?
  phrasing_ops: 6
  slug: tickerbot-io-universes-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: Registry for subscriptions created via resource-level subscribe endpoints. HMAC-signed delivery with retry semantics.
  name: tickerbot-io Webhooks API
  phrasing_intents:
  - id: create_webhook
    intent: Subscribe a trigger to a delivery
    question: How do I get a price alert fired to my URL when a condition matches?
  - id: list_webhooks
    intent: List webhook subscriptions
    question: Which webhooks are subscribed on my account?
  - id: get_webhook
    intent: Get a webhook subscription
    question: What is the current state of one webhook subscription?
  - id: update_webhook
    intent: Edit a webhook's name, cadence or target
    question: Can I change the URL a webhook delivers to without recreating it?
  - id: delete_webhook
    intent: Delete a webhook and its history
    question: How do I permanently remove a webhook and its delivery history?
  - id: list_webhook_deliveries
    intent: Inspect a webhook's recent deliveries
    question: Did my endpoint receive the last few deliveries from a webhook?
  - id: enable_webhook
    intent: Re-enable a disabled webhook
    question: How do I turn a webhook back on after it was disabled?
  - id: test_webhook
    intent: Send a test fire to my endpoint
    question: Can I send a real-shape test POST to my endpoint to check the payload shape?
  phrasing_ops: 9
  slug: tickerbot-io-webhooks-api
- baseURL: https://api.tickerbot.io
  baseurl_source: declared
  description: The Websockets API from tickerbot-io — 1 operation(s) for websockets.
  name: tickerbot-io WebSockets API
  phrasing_intents:
  - id: get_stream_usage
    intent: Check WebSocket streaming usage
    question: How many distinct tickers am I currently streaming?
  phrasing_ops: 1
  slug: tickerbot-io-websockets-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/tickerbot-io/capabilities/tickerbot-io-capability-edges.yml
  title: tickerbot-io Business Capability Map
  type: CapabilityMap
  url: capabilities/tickerbot-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tickerbot-io/agentic-access/tickerbot-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickerbot-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tickerbot-io/rate-limits/tickerbot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tickerbot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tickerbot-io/plans/tickerbot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tickerbot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tickerbot-io/rules/tickerbot-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tickerbot-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tickerbot-io/json-ld/tickerbot-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tickerbot-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tickerbot-io/vocabulary/tickerbot-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tickerbot-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tickerbot-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tickerbot-io/data-model/tickerbot-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickerbot-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/tickerbot-io/cli/tickerbot-io-cli.yml
  title: ''
  type: CLI
  url: cli/tickerbot-io-cli.yml
- group: design
  href: https://artifacts.apis.io/tickerbot-io/conventions/tickerbot-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tickerbot-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/tickerbot-io/conventions/tickerbot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tickerbot-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tickerbot-io/authentication/tickerbot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickerbot-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/tickerbot-io/lifecycle/tickerbot-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tickerbot-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tickerbot-io/errors/tickerbot-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickerbot-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tickerbot-io/conformance/tickerbot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickerbot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickerbot-io/llms/tickerbot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickerbot-io-llms.txt
- group: build
  href: https://artifacts.apis.io/tickerbot-io/mcp/tickerbot-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tickerbot-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tickerbot-io/mcp/tickerbot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tickerbot-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tickerbot-io/well-known/tickerbot-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickerbot-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tickerbot-io/hosts/tickerbot-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickerbot-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickerbot-io/vendors/tickerbot-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickerbot-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/tickerbot-io/packages/tickerbot-io-packages.yml
  title: ''
  type: SDKs
  url: packages/tickerbot-io-packages.yml
- group: build
  href: https://artifacts.apis.io/tickerbot-io/packages/tickerbot-io-packages.yml
  title: ''
  type: Packages
  url: packages/tickerbot-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://tickerbot.io/status/
- group: start
  title: ''
  type: SignUp
  url: https://tickerbot.io/signup/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tickerbot.io</code
- group: docs
  title: ''
  type: APIReference
  url: https://tickerbot.io/docs/changelog/
- group: auth
  href: https://artifacts.apis.io/tickerbot-io/security/tickerbot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickerbot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickerbot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tickerbot.io/docs/
- group: operate
  title: ''
  type: Support
  url: https://tickerbot.io/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://tickerbot.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickerbot.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickerbot.io/privacy/
- group: commercial
  href: https://artifacts.apis.io/tickerbot-io/terms/tickerbot-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tickerbot-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tickerbot-io/privacy/tickerbot-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tickerbot-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tickerbot-io/eligibility/tickerbot-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tickerbot-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tickerbot-io/ai-preferences/tickerbot-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tickerbot-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tickerbot-io/data-license/tickerbot-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tickerbot-io-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://tickerbot.io/openapi.yaml
  - status: 401
    url: https://api.tickerbot.io/mcp
  - status: 200
    url: https://tickerbot.io/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: 'Tickerbot is the stock market API designed for agents. We serve real-time and historical market data as one queryable table. You and your agents can ask it anything, without building anything custom. Every ticker is a row. Every data point is a column. 23,000+ tickers, covering US stocks and ETFs, FX, crypto, rates and metals. 452+ columns, covering raw data, calculations and conditions: price, volume, price action, technicals, fundamentals, events, profile, analyst ratings and news. Refreshed every minute, historized back to 2003. Free plan: 10,000 calls a month, no card required.'
finops:
- has_sources: true
  method: derived
  name: tickerbot-io Finops
  primary_unit: ''
  service_category: ''
  slug: tickerbot-io-finops
  template: true
image: https://tickerbot.io/opengraph-image?30d0ca57b71fec05
json_schemas:
- name: TickerRow
  property_count: 461
  slug: tickerbot-io-ticker-row
jsonld:
- class_count: 1
  name: Tickerbot Io Context
  property_count: 459
  slug: tickerbot-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tickerbot.io.
  name: tickerbot-io MCP Server
  slug: tickerbot-io-mcp-yml
modified: '2026-10-31'
name: tickerbot-io
nav: Providers
network: true
overview: 'tickerbot-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Bars API, Devices API, ETF API, and 10 more. Tagged areas include Company, Stock Market, Real-Time Data, Historical Data, and Financial-Agents.


  The tickerbot-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tickerbot-io''s developer surface includes CLI, authentication, signup flow, API reference, documentation, support, pricing, and 33 more developer resources.'
plans:
- name: tickerbot-io Plans Pricing
  plan_count: 4
  slug: tickerbot-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: tickerbot-io Rate Limits
  slug: tickerbot-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: tickerbot-io API Rules
  rule_count: 19
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 5
  slug: tickerbot-io-rules
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.86
  coverage:
    artifact_dirs: 41
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 73.6
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: tickerbot-io Authentication
  slug: tickerbot-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tickerbot-io Domain Security
  slug: tickerbot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: tickerbot
  slug: tickerbot-io-tickerbot
  url: https://artifacts.apis.io/tickerbot-io/skills/tickerbot-io-tickerbot.md
slug: tickerbot-io
tags:
- Company
- Stock Market
- Real-Time Data
- Historical Data
- Financial-Agents
website: https://tickerbot.io/
---
