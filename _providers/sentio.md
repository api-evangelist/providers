---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Sentio Agentic Access
  operation_count: 81
  slug: sentio-agentic-access
  summary_line: 81 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  conformant_ops: 1
  description: The AI API from Sentio — 4 operation(s) for ai.
  name: Sentio AI API
  phrasing_intents:
  - id: CreateChatSession
    intent: Start an AI chat session
    question: How do I start a conversation with Sentio AI?
  - id: Healthz
    intent: Check the AI service health
    question: Is the Sentio AI service up?
  - id: PostSessionMessage
    intent: Send a message to an AI chat session
    question: How do I ask Sentio AI a follow-up question in an existing chat?
  - id: QueryChatSession
    intent: Get messages from an AI chat session
    question: What has the AI said in a chat session so far?
  phrasing_ops: 4
  slug: sentio-ai-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Alerts API from Sentio — 4 operation(s) for alerts.
  name: Sentio Alerts API
  phrasing_intents:
  - id: DeleteAlertRule
    intent: Delete an alert rule
    question: How do I remove an alert rule?
  - id: SaveAlertRule2
    intent: Update an existing alert rule
    question: How do I edit an alert rule that already exists?
  - id: GetAlert
    intent: List alerts for an alert rule
    question: What alerts have fired for a particular rule?
  - id: GetAlertRules
    intent: List alert rules in a project
    question: Which alert rules exist in my project?
  - id: SaveAlertRule
    intent: Create an alert rule
    question: How do I create a new alert rule?
  phrasing_ops: 5
  slug: sentio-alerts-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Data API from Sentio — 25 operation(s) for data.
  name: Sentio Data API
  phrasing_intents:
  - id: CancelSQLQuery
    intent: Cancel a running SQL query
    question: How do I stop a long-running SQL query in my project?
  - id: DeleteRefreshableMaterializedView
    intent: Delete a refreshable materialized view
    question: How do I drop a refreshable materialized view I no longer need?
  - id: GetRefreshableMaterializedStatus
    intent: Check a refreshable materialized view's status
    question: Is my refreshable materialized view up to date?
  - id: ExecuteSQL
    intent: Run a SQL query synchronously
    question: How do I run a SQL query right away and get the results back?
  - id: ExecuteSQLAsync
    intent: Run a SQL query asynchronously
    question: Can I submit a SQL query and get the results later?
  - id: GetMetrics
    intent: List metrics in a project
    question: What metrics are available in my project?
  - id: GetSharingSQL
    intent: Get sharing settings for a SQL query
    question: Who has access to a particular SQL query?
  - id: ListCoins
    intent: List coins in a project (v1)
    question: Which coins are tracked in my project?
  phrasing_ops: 27
  slug: sentio-data-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Debug and Simulation API from Sentio — 9 operation(s) for debug and simulation.
  name: Sentio Debug and Simulation API
  phrasing_intents:
  - id: GetCallTraceByBundle
    intent: Get the call trace of a bundle simulation
    question: How do I see the internal calls made by a bundle simulation?
  - id: GetCallTraceBySimulation
    intent: Get the call trace of a simulation
    question: Which calls did a simulation make, including internal ones?
  - id: GetCallTraceByTransaction
    intent: Get the call trace of a transaction
    question: How do I see the call trace of a transaction on a specific chain?
  - id: GetSimulation
    intent: Get a simulation by ID
    question: How do I fetch the details of one simulation?
  - id: GetSimulationBundleInProject
    intent: Get a bundle simulation by ID
    question: How do I fetch a bundle simulation I created?
  - id: GetSimulations
    intent: List simulations in a project
    question: What simulations have I run in this project?
  - id: SearchTransactions
    intent: Search transactions for a contract
    question: Can I search a contract's transactions by method signature?
  - id: SimulateTransaction
    intent: Run a single transaction simulation
    question: How do I simulate a single transaction on a chain?
  phrasing_ops: 9
  slug: sentio-debug-and-simulation-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Forks API from Sentio — 8 operation(s) for forks.
  name: Sentio Forks API
  phrasing_intents:
  - id: CreateFork
    intent: Create a fork of a smart contract
    question: How do I fork a smart contract for debugging?
  - id: ListForks
    intent: List forks of a smart contract
    question: What forks exist for a smart contract?
  - id: DeleteFork
    intent: Delete a fork of a smart contract
    question: How do I delete a contract fork?
  - id: GetFork
    intent: Get a fork of a smart contract
    question: What are the details of one fork of a contract?
  - id: UpdateFork
    intent: Update a fork of a smart contract
    question: Can I change an existing contract fork?
  - id: GetCallTraceOnForkBundle
    intent: Get a call trace for a bundle on a fork
    question: What happened in a bundle simulation on a fork?
  - id: GetCallTraceOnForkSimulation
    intent: Get a call trace for a simulation on a fork
    question: What happened in a transaction simulation on a fork?
  - id: GetCallTraceOnForkTransaction
    intent: Get the call trace of a forked transaction
    question: How do I see the call trace for a specific transaction hash on a Sentio fork?
  phrasing_ops: 11
  slug: sentio-forks-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Move API from Sentio — 2 operation(s) for move.
  name: Sentio Move API
  phrasing_intents:
  - id: GetCallTrace
    intent: Get the call trace of an Aptos transaction
    question: How do I see the call trace of an Aptos transaction?
  - id: GetSuiCallTrace
    intent: Get the call trace of a Sui transaction
    question: How do I see the call trace of a Sui transaction?
  phrasing_ops: 2
  slug: sentio-move-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  conformant_ops: 2
  description: The Price API from Sentio — 5 operation(s) for price.
  name: Sentio Price API
  phrasing_intents:
  - id: AddCoinByGecko
    intent: Add a coin by CoinGecko ID
    question: How do I add a coin to Sentio prices using its CoinGecko ID?
  - id: BatchGetPrices
    intent: Get prices for several coins at once
    question: Can I fetch prices for a batch of coins at specific timestamps?
  - id: CheckLatestPrice
    intent: Check the latest price of a coin
    question: What is the most recent price we have for a coin?
  - id: GetPrice
    intent: Get a coin's price at a timestamp
    question: How do I get a coin's price at a specific point in time?
  - id: PriceListCoins
    intent: List priceable coins
    question: Which coins can I get prices for?
  phrasing_ops: 5
  slug: sentio-price-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Prices API from Sentio — 6 operation(s) for prices.
  name: Sentio Prices API
  phrasing_intents:
  - id: AddAssetByGecko
    intent: Add an asset by CoinGecko ID
    question: How do I add a new token to price tracking using its CoinGecko ID?
  - id: BatchGetPricesV2
    intent: Get prices for many assets at once
    question: Can I fetch prices for a whole portfolio of assets at several timestamps in one call?
  - id: GetPriceSeriesV2
    intent: Get a continuous price series
    question: How has the price of an asset trended over a date range?
  - id: GetPriceV2
    intent: Get a price at a specific time
    question: What was the price of an asset at a past block?
  - id: ListAssetsV2
    intent: List tracked price assets
    question: Which tokens are currently being tracked for price data?
  - id: ResolveAssets
    intent: Resolve an asset reference
    question: Which asset does a token symbol refer to on a specific chain?
  phrasing_ops: 6
  slug: sentio-prices-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Processor API from Sentio — 2 operation(s) for processor.
  name: Sentio Processor API
  phrasing_intents:
  - id: ActivatePendingVersion
    intent: Activate a processor's pending version
    question: How do I promote the pending version of a processor to active?
  - id: GetProcessorStatusV2
    intent: Get a processor's status
    question: Is my processor active or still pending?
  phrasing_ops: 2
  slug: sentio-processor-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The ProcessorExt API from Sentio — 1 operation(s) for processorext.
  name: Sentio ProcessorExt API
  phrasing_intents:
  - id: GetProcessorSourceFiles
    intent: Get a processor's source files
    question: Where can I see the source code of a processor?
  phrasing_ops: 1
  slug: sentio-processorext-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Web API from Sentio — 8 operation(s) for web.
  name: Sentio Web API
  phrasing_intents:
  - id: CreateLinkSession
    intent: Start a dashboard link session
    question: How do I create a link session to share a dashboard?
  - id: DeleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: GetDashboard
    intent: Get a dashboard by id
    question: How do I fetch a dashboard by its id?
  - id: ExportDashboard
    intent: Export a dashboard as JSON
    question: How do I export a dashboard to JSON?
  - id: GetDashboard2
    intent: Get a dashboard by id in a project
    question: How do I fetch a dashboard by id in a project?
  - id: GetDashboardHistory
    intent: Get a dashboard's edit history
    question: How do I see who edited a dashboard and when?
  - id: ImportDashboard
    intent: Import a dashboard from JSON
    question: How do I import a dashboard from a JSON file?
  - id: ListDashboards
    intent: List all dashboards in a project
    question: Which dashboards exist in my project?
  phrasing_ops: 9
  slug: sentio-web-api
artifact_total: 33
asyncapis:
- description: ''
  name: Sentio Webhooks
  slug: sentio-webhooks
collections:
- collection_type: open
  name: Sentio AI API
  slug: open-sentio-ai-api
- collection_type: open
  name: Sentio AI Alerts API
  slug: open-sentio-alerts-api
- collection_type: open
  name: Sentio AI Data API
  slug: open-sentio-data-api
- collection_type: open
  name: Sentio AI Debug and Simulation API
  slug: open-sentio-debug-and-simulation-api
- collection_type: open
  name: Sentio AI Forks API
  slug: open-sentio-forks-api
- collection_type: open
  name: Sentio AI Move API
  slug: open-sentio-move-api
- collection_type: open
  name: Sentio AI Price API
  slug: open-sentio-price-api
- collection_type: open
  name: Sentio AI Prices API
  slug: open-sentio-prices-api
- collection_type: open
  name: Sentio AI Processor API
  slug: open-sentio-processor-api
- collection_type: open
  name: Sentio AI ProcessorExt API
  slug: open-sentio-processorext-api
- collection_type: open
  name: Sentio AI Web API
  slug: open-sentio-web-api
common:
- group: commercial
  href: https://artifacts.apis.io/sentio/plans/sentio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sentio/capabilities/sentio-capability-edges.yml
  title: Sentio Business Capability Map
  type: CapabilityMap
  url: capabilities/sentio-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sentio.xyz/
- group: other
  href: https://artifacts.apis.io/sentio/overlays/sentio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sentio-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sentio/agentic-access/sentio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sentio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sentio/security/sentio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sentio/authentication/sentio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sentio-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sentio.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sentio.xyz/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sentio.xyz/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sentio.xyz/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.sentio.xyz/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sentio.xyz/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sentio.xyz/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentio.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentio.xyz/privacy
- group: operate
  title: ''
  type: Support
  url: https://docs.sentio.xyz/docs/getting-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sentioxyz
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sentio.xyz/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sentio.xyz
- group: other
  title: ''
  type: X
  url: https://twitter.com/sentioxyz
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/vSdkMYqnjb
- group: agent
  href: https://artifacts.apis.io/sentio/llms/sentio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentio-llms.txt
- group: build
  href: https://artifacts.apis.io/sentio/packages/sentio-packages.yml
  title: ''
  type: Packages
  url: packages/sentio-packages.yml
- group: build
  href: https://artifacts.apis.io/sentio/packages/sentio-packages.yml
  title: ''
  type: SDKs
  url: packages/sentio-packages.yml
- group: build
  href: https://artifacts.apis.io/sentio/cli/sentio-cli.yml
  title: ''
  type: CLI
  url: cli/sentio-cli.yml
- group: agent
  href: https://artifacts.apis.io/sentio/mcp/sentio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sentio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sentio/well-known/sentio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sentio-well-known.yml
- group: design
  href: https://artifacts.apis.io/sentio/errors/sentio-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sentio-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sentio/conventions/sentio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sentio-conventions.yml
- group: design
  href: https://artifacts.apis.io/sentio/lifecycle/sentio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sentio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sentio/changelog/sentio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sentio-changelog.yml
- group: design
  href: https://artifacts.apis.io/sentio/conformance/sentio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sentio-conformance.yml
- group: design
  href: https://artifacts.apis.io/sentio/data-model/sentio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sentio-data-model.yml
- group: design
  href: https://artifacts.apis.io/sentio/asyncapi/sentio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sentio-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sentio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/sentio/privacy/sentio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sentio-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sentioxyz/sentio-connect
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sentioxyz/sentio-ai-kit
created: '2026-07-17'
description: Sentio is a developer-first, AI-powered Web3 data and observability platform for building, monitoring, and debugging on-chain applications. It provides indexing processors and hosted subgraphs across EVM, Aptos, Sui, IOTA, Solana and Fuel; a Data API that turns SQL or GraphQL into REST endpoints; metrics, event logs, dashboards and alerts; a crypto price API; and a transaction debugger with forks, simulations and call-trace/fund-tracing tools. Sentio exposes a REST API at api.sentio.xyz (api-key auth), TypeScript SDK and CLI, webhooks, and an official Model Context Protocol server. Backed by Lightspeed Faction and added to the API Evangelist network; profile enriched from Sentio's published developer surface.
finops:
- has_sources: true
  method: derived
  name: Sentio Finops
  primary_unit: 1m sentio units
  service_category: ''
  slug: sentio-finops
  template: false
image: https://www.sentio.xyz/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: Sentio MCP Server
  slug: sentio
modified: '2026-07-21'
name: Sentio
nav: Providers
network: true
overview: 'Sentio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including AI API, Alerts API, Data API, and 8 more. Tagged areas include Web3, Blockchain, Observability, Analytics, and Data.


  The Sentio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sentio''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: Sentio Plans Pricing
  plan_count: 3
  slug: sentio-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Sentio API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 4
  slug: sentio-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.44
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 50.4
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sentio/sentio-2026-08-17T081807.png
security:
- kind: authentication
  name: Sentio Authentication
  slug: sentio-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Sentio Domain Security
  slug: sentio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Look up crypto prices with Sentio
  slug: sentio-coin-prices
  url: https://artifacts.apis.io/sentio/skills/sentio-coin-prices.md
- name: Query Sentio on-chain data with SQL
  slug: sentio-query-onchain-data
  url: https://artifacts.apis.io/sentio/skills/sentio-query-onchain-data.md
- name: Simulate and trace a transaction with Sentio
  slug: sentio-simulate-transaction
  url: https://artifacts.apis.io/sentio/skills/sentio-simulate-transaction.md
slug: sentio
tags:
- Web3
- Blockchain
- Observability
- Analytics
- Data
- Indexing
- Monitoring
- Developer Tools
- Cryptocurrency
website: https://www.sentio.xyz/
---
