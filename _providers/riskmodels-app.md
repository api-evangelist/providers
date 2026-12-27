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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: riskmodels-app Agentic Access
  operation_count: 118
  slug: riskmodels-app-agentic-access
  summary_line: 118 operations · 30 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  conformant_ops: 1
  description: Compute-bearing 13F filer endpoints (D.8 Phase 1). Mirror the funds surface but partition by `filer_type × aum_tier` rather than `equity_style_9box`, and include a portfolio-derived 9-box style attrib
  name: riskmodels-app 13F Filers API
  phrasing_intents:
  - id: searchFilers
    intent: Search 13F filers
    question: Which institutional investors file 13F forms, and what are their AUM tiers?
  - id: getFilerMetrics
    intent: Get latest 13F metrics for a filer
    question: What is the latest AUM and ERM3 coverage of a 13F filer?
  - id: getFilerHoldings
    intent: Get a 13F filer's top holdings
    question: What are the top holdings of a 13F filer?
  - id: getFilerPortfolioHistory
    intent: Get a 13F filer's portfolio history
    question: How has a 13F filer's portfolio changed over time?
  - id: getFilerConcentration
    intent: Get a 13F filer's concentration metrics
    question: What is the top-5 and top-10 weight share of a 13F filer?
  - id: getFilerSnapshot
    intent: Get a 13F filer's full snapshot
    question: Can I get a 13F filer's registry, metrics, holdings and attribution in one call?
  - id: getFilerSnapshotPdf
    intent: Render a 13F filer's F1 tearsheet PDF
    question: Can I download a 13F filer's F1 tearsheet as a PDF?
  phrasing_ops: 7
  slug: riskmodels-app-13f-filers-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: Balance, billing, and invoice management.
  name: riskmodels-app Account API
  phrasing_intents:
  - id: getBalance
    intent: Check prepaid balance and rate limits
    question: How much prepaid credit is left on my account?
  - id: patchBalanceAutoRefill
    intent: Turn on auto-refill for prepaid balance
    question: How do I top up my prepaid balance automatically when it runs low?
  - id: getUserBillingConfig
    intent: Get auto-refill billing settings
    question: What auto-refill settings are saved on my account?
  - id: patchUserBillingConfig
    intent: Update auto-refill billing settings
    question: How do I change the auto-refill amount on my account?
  - id: getInvoices
    intent: List invoices and spend summary
    question: What have I spent this month, quarter and year?
  phrasing_ops: 5
  slug: riskmodels-app-account-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: API key provisioning and OAuth2 token management.
  name: riskmodels-app Authentication API
  phrasing_intents:
  - id: registerOAuthClient
    intent: Register an OAuth client for machine-to-machine auth
    question: How do I register an OAuth client for my agent to use the RiskModels API?
  - id: exchangeOAuthToken
    intent: Exchange an OAuth code or refresh token for access
    question: How do I turn an authorization code from the OAuth flow into an API key?
  - id: revokeOAuthToken
    intent: Revoke an access or refresh token
    question: How do I revoke an access token so it stops working?
  - id: provisionToken
    intent: Provision a long-lived API key for an agent
    question: How do I exchange my session JWT for a stable API key?
  - id: provisionFreeToken
    intent: Provision a free-tier API key
    question: Can I get a free API key without giving my email or payment?
  - id: getFreeTierStatus
    intent: Check free-tier usage quota
    question: How many requests are left on my free-tier key?
  phrasing_ops: 6
  slug: riskmodels-app-authentication-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: The Billing API from riskmodels-app — 1 operation(s) for billing.
  name: riskmodels-app Billing API
  phrasing_intents:
  - id: estimateCost
    intent: Estimate the cost of a request
    question: How much will a batch decomposition request cost before I run it?
  phrasing_ops: 1
  slug: riskmodels-app-billing-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: AI marketplace compliance and discovery manifests.
  name: riskmodels-app Compliance API
  phrasing_intents:
  - id: getAIPluginManifest
    intent: Get the GPT Store plugin manifest
    question: How do I make RiskModels available to ChatGPT?
  - id: getAgenticDisclosure
    intent: Get the agentic privacy disclosure
    question: What encryption and retention does RiskModels use for AI agents?
  phrasing_ops: 2
  slug: riskmodels-app-compliance-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: The Deprecated API from riskmodels-app — 2 operation(s) for deprecated.
  name: riskmodels-app Deprecated API
  phrasing_intents:
  - id: getReturns
    intent: Get daily returns for a stock (deprecated)
    question: Is the old /returns endpoint still available for daily stock returns?
  - id: getEtfReturns
    intent: Get daily returns for an ETF (deprecated)
    question: Can I still get daily ETF returns through the old /etf-returns endpoint?
  phrasing_ops: 2
  slug: riskmodels-app-deprecated-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  conformant_ops: 1
  description: Service discovery and capability manifests.
  name: riskmodels-app Discovery API
  phrasing_intents:
  - id: getAIPluginManifest
    intent: Get the OpenAI plugin manifest
    question: How does ChatGPT discover the RiskModels API?
  - id: getMCPManifest
    intent: Get the MCP server manifest
    question: How do AI models connect to the RiskModels MCP server?
  - id: getArtifactCapability
    intent: List renderable artifact types
    question: Which subject kinds can be rendered for a given slug?
  - id: getArtifactAsOf
    intent: List pre-rendered artifact vintages
    question: When were pre-rendered vintages of an artifact available?
  - id: getPricingManifest
    intent: Get public capability pricing
    question: What does each capability cost?
  phrasing_ops: 5
  slug: riskmodels-app-discovery-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: The Fundamentals API from riskmodels-app — 1 operation(s) for fundamentals.
  name: riskmodels-app Fundamentals API
  phrasing_intents:
  - id: getFundamentals
    intent: Get quarterly fundamentals for a stock
    question: What is the ROE and ROA of a company for its most recent quarter?
  phrasing_ops: 1
  slug: riskmodels-app-fundamentals-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  conformant_ops: 1
  description: Compute-bearing fund endpoints. Latest metrics (Stage B.1) join `public.funds` with `public.funds_latest` and return a shaped response with bitemporal lineage. Per-fund time series, holdings, and hedg
  name: riskmodels-app Funds API
  phrasing_intents:
  - id: searchFunds
    intent: Find a fund by ticker or name
    question: How do I resolve a fund's bw_fund_id from its ticker?
  - id: getFundSnapshotJson
    intent: Get a fund's full snapshot as JSON
    question: Can I get a fund's holdings, metrics and portfolio history bundled as JSON?
  - id: getFundSnapshotPdf
    intent: Download a fund's tearsheet as a PDF
    question: Is there a single-page PDF of a fund's holdings and metrics?
  - id: getStyleCohortSnapshotJson
    intent: Get a style cell's snapshot as JSON
    question: Can I get the top holdings and metrics for a style cell as JSON?
  - id: getStyleCohortSnapshotPdf
    intent: Download a style cell's cohort tearsheet as PDF
    question: Is there a PDF of a style cell's top holdings and cohort funds?
  - id: getStyleCohortPortfolioHistory
    intent: Get a style cell's portfolio time series
    question: How has a style cell's portfolio changed over time?
  - id: getStyleCohortHoldings
    intent: Get a style cell's top holdings
    question: What are the top holdings in a style cell?
  - id: getStyleCohortMetrics
    intent: Get a style cell's latest metrics
    question: What are the latest return decomposition metrics for a style cell?
  phrasing_ops: 14
  slug: riskmodels-app-funds-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  conformant_ops: 3
  description: Raw-shape reads against the funds Supabase tables (`funds`, `funds_latest`). Latest knowledge-mode snapshot only — history reads via the per-fund Zarr endpoints in later stages. Public; soft Bearer au
  name: riskmodels-app Funds Data Plane API
  phrasing_intents:
  - id: getFundDataPlane
    intent: Get a fund's registry and latest snapshot
    question: What does a fund's registry row and latest knowledge-mode snapshot show?
  - id: getFundLatestDataPlane
    intent: Get just a fund's latest metrics row
    question: Can I get only a fund's latest wide-row metrics without its registry?
  - id: postFundsBatchDataPlane
    intent: Look up many funds in one call
    question: Can I resolve a batch of fund IDs in a single request?
  - id: getFundsSearchDataPlane
    intent: Search funds by ticker or name
    question: How do I find a fund by its ticker or name?
  - id: getStyleCellMembersDataPlane
    intent: List funds in a 9-box style cell
    question: Which funds belong to a given 9-box style cell?
  - id: searchEtfs
    intent: Search the ETF discovery universe
    question: What's the free discovery endpoint for ETFs?
  - id: getEtfUniverse
    intent: List every known ETF with its capabilities
    question: Which ETFs have cascade, priced or holdings capabilities?
  - id: getEtfMetricsDataPlane
    intent: Get an ETF's capabilities and identifiers
    question: What capabilities does a given ETF have?
  phrasing_ops: 13
  slug: riskmodels-app-funds-data-plane-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: Model Context Protocol server endpoints for AI agents.
  name: riskmodels-app MCP API
  phrasing_intents:
  - id: mcpServerSSE
    intent: Open a stream to the MCP server
    question: How do I connect to the MCP server over Streamable HTTP?
  - id: mcpServerRPC
    intent: Call an MCP tool over JSON-RPC
    question: Can my agent invoke an MCP tool through JSON-RPC?
  - id: getMCPManifest
    intent: Get the MCP server manifest
    question: Where is the MCP server manifest published?
  phrasing_ops: 3
  slug: riskmodels-app-mcp-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: Live portfolio synchronization via Plaid Investments API.
  name: riskmodels-app Plaid Integration API
  phrasing_intents:
  - id: createPlaidLinkToken
    intent: Create a Plaid Link token for Investments
    question: How do I start a Plaid Link session for a user's investment accounts?
  - id: exchangePlaidPublicToken
    intent: Exchange a Plaid public token for an access token
    question: How do I turn the public token from Plaid Link into an access token?
  - id: getPlaidHoldings
    intent: Get risk-enriched holdings from Plaid accounts
    question: What are the risk-adjusted holdings in a user's Plaid-synced investment accounts?
  phrasing_ops: 3
  slug: riskmodels-app-plaid-integration-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: Data handling and privacy disclosure.
  name: riskmodels-app Privacy API
  phrasing_intents:
  - id: getAgenticDisclosure
    intent: Read the agentic privacy disclosure
    question: What encryption and retention does the agentic disclosure document describe?
  phrasing_ops: 1
  slug: riskmodels-app-privacy-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: ERM3 factor hedge ratios, explained risk, and return decompositions.
  name: riskmodels-app Risk Metrics API
  phrasing_intents:
  - id: getMetrics
    intent: Get the latest risk metrics for a ticker
    question: What are the latest L3 hedge ratios and explained risk for a stock?
  - id: decomposePositionV4
    intent: Decompose a position into market, industry and style layers
    question: How do I break a position into market, industry and style bets?
  - id: getHedgeBasket
    intent: Get a hedge basket recommendation for a ticker
    question: What ETFs should I hold to hedge a stock?
  - id: getBatchLatestMetrics
    intent: Get latest L3 metrics for up to 100 tickers
    question: Can I get the latest hedge ratios for a whole list of stocks at once?
  - id: getTickerSnapshotPng
    intent: Get a risk snapshot image for a ticker
    question: Can I get a PNG image of a stock's risk snapshot?
  - id: getDeepDiveSnapshot
    intent: Get a stock deep dive snapshot as image or PDF
    question: Can I download a deep dive snapshot of a stock as a PDF?
  - id: decomposePosition
    intent: Decompose a stock position into hedge layers
    question: How much of a stock's risk is market, sector and subsector, and how do I hedge each layer?
  - id: getTickerReturns
    intent: Get daily returns and rolling hedge ratios for a stock
    question: Can I get a stock's daily returns and rolling hedge ratios over a number of years?
  phrasing_ops: 43
  slug: riskmodels-app-risk-metrics-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  conformant_ops: 1
  description: Ticker search, health, and service discovery.
  name: riskmodels-app Utility API
  phrasing_intents:
  - id: getPeers
    intent: Find a stock's sector peers
    question: Which stocks are in the same subsector as NVDA?
  - id: resolveSecurityIdentity
    intent: Track a security through corporate actions
    question: What did a stock become after a merger or spin-off?
  - id: getTickers
    intent: Search the ticker universe
    question: What tickers match a company name?
  - id: getHealth
    intent: Check service health
    question: Is the service up right now?
  - id: getStatus
    intent: Get aggregate reliability metrics
    question: How reliable is the service over the last 24 hours?
  - id: postFeedback
    intent: Rate an API result
    question: Can I flag a bad result so it gets reviewed?
  - id: cliQuery
    intent: Run a raw SQL query on the database
    question: Can I run a raw SELECT against the RiskModels database?
  - id: getTelemetry
    intent: Get performance telemetry for a capability
    question: How has a specific capability performed over the last 30 days?
  phrasing_ops: 9
  slug: riskmodels-app-utility-api
- baseURL: https://riskmodels.app/api
  baseurl_source: declared
  description: Outbound webhook subscriptions (e.g. batch completion).
  name: riskmodels-app Webhooks API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List my webhook subscriptions
    question: Which URLs am I currently receiving RiskModels events at?
  - id: createWebhookSubscription
    intent: Subscribe a URL to events
    question: How do I get RiskModels events sent to my own HTTPS endpoint?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop events going to a URL I no longer use?
  phrasing_ops: 3
  slug: riskmodels-app-webhooks-api
artifact_total: 51
common:
- group: other
  href: https://artifacts.apis.io/riskmodels-app/capabilities/riskmodels-app-capability-edges.yml
  title: riskmodels-app Business Capability Map
  type: CapabilityMap
  url: capabilities/riskmodels-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/riskmodels-app/agentic-access/riskmodels-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riskmodels-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/riskmodels-app/rate-limits/riskmodels-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/riskmodels-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/riskmodels-app/plans/riskmodels-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riskmodels-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/riskmodels-app/rules/riskmodels-app-rules.yml
  title: ''
  type: Spectral
  url: rules/riskmodels-app-rules.yml
- group: design
  href: https://artifacts.apis.io/riskmodels-app/json-ld/riskmodels-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/riskmodels-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/riskmodels-app/vocabulary/riskmodels-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riskmodels-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/riskmodels-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/riskmodels-app/data-model/riskmodels-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riskmodels-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/riskmodels-app/cli/riskmodels-app-cli.yml
  title: ''
  type: CLI
  url: cli/riskmodels-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/riskmodels-app/changelog/riskmodels-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/riskmodels-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/riskmodels-app/authentication/riskmodels-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riskmodels-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/riskmodels-app/errors/riskmodels-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riskmodels-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riskmodels-app/conformance/riskmodels-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riskmodels-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/riskmodels-app/llms/riskmodels-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riskmodels-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/riskmodels-app/mcp/riskmodels-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/riskmodels-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/riskmodels-app/well-known/riskmodels-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riskmodels-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/riskmodels-app/hosts/riskmodels-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riskmodels-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/riskmodels-app/vendors/riskmodels-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riskmodels-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/riskmodels-app/packages/riskmodels-app-packages.yml
  title: ''
  type: Packages
  url: packages/riskmodels-app-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://github.com/BlueWaterCorp/RiskModels_API/tree/main/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://riskmodels.app/docs/changelog
- group: auth
  href: https://artifacts.apis.io/riskmodels-app/security/riskmodels-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riskmodels-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riskmodels.app/
- group: docs
  title: ''
  type: Documentation
  url: https://riskmodels.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://riskmodels.app/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://riskmodels.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://riskmodels.app/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BlueWaterCorp
- group: commercial
  href: https://artifacts.apis.io/riskmodels-app/terms/riskmodels-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/riskmodels-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/riskmodels-app/eligibility/riskmodels-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/riskmodels-app-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/riskmodels-app/data-license/riskmodels-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/riskmodels-app-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://riskmodels.app/openapi.json
  - status: 401
    url: https://riskmodels.app/api/mcp
  - status: 200
    url: https://riskmodels.app/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: RiskModels provides a precision equity risk intelligence API that decomposes portfolio positions into market, sector, subsector, and residual risk, delivering model‑derived ETF hedge ratios per dollar of stock. The service offers real‑time risk analytics, historical data, and a suite of tools for developers, agents, and financial professionals, enabling data‑driven decision making without requiring extensive infrastructure.
finops:
- has_sources: true
  method: derived
  name: riskmodels-app Finops
  primary_unit: ''
  service_category: ''
  slug: riskmodels-app-finops
  template: true
image: https://riskmodels.app/transparent_logo.svg
json_schemas:
- name: AgentMeta
  property_count: 10
  slug: riskmodels-app-agent-meta
- name: ArtifactCapabilityResponse
  property_count: 10
  slug: riskmodels-app-artifact-capability-response
- name: DecomposeResponse
  property_count: 17
  slug: riskmodels-app-decompose-response
- name: EstimateResponse
  property_count: 9
  slug: riskmodels-app-estimate-response
- name: EtfCapabilities
  property_count: 6
  slug: riskmodels-app-etf-capabilities
- name: EtfIdentifiers
  property_count: 5
  slug: riskmodels-app-etf-identifiers
- name: FundHoldingsResponse
  property_count: 23
  slug: riskmodels-app-fund-holdings-response
- name: FundLatest
  property_count: 21
  slug: riskmodels-app-fund-latest
- name: FundMetricsResponse
  property_count: 11
  slug: riskmodels-app-fund-metrics-response
- name: FundWithLatest
  property_count: 2
  slug: riskmodels-app-fund-with-latest
- name: FundamentalsResponse
  property_count: 8
  slug: riskmodels-app-fundamentals-response
- name: FundsStyleMembersResponse
  property_count: 4
  slug: riskmodels-app-funds-style-members-response
- name: LstarResponse
  property_count: 16
  slug: riskmodels-app-lstar-response
- name: MCPTool
  property_count: 4
  slug: riskmodels-app-mcptool
- name: OAuthClientRegistrationRequest
  property_count: 2
  slug: riskmodels-app-oauth-client-registration-request
- name: OAuthClientRegistrationResponse
  property_count: 7
  slug: riskmodels-app-oauth-client-registration-response
- name: OAuth2RevokeRequest
  property_count: 1
  slug: riskmodels-app-oauth2-revoke-request
- name: OAuth2TokenRequest
  property_count: 6
  slug: riskmodels-app-oauth2-token-request
- name: OAuth2TokenResponse
  property_count: 5
  slug: riskmodels-app-oauth2-token-response
- name: PeersResponse
  property_count: 7
  slug: riskmodels-app-peers-response
- name: PlaidHolding
  property_count: 7
  slug: riskmodels-app-plaid-holding
- name: SurfacePortfolioSeries
  property_count: 9
  slug: riskmodels-app-surface-portfolio-series
- name: TickerReturnsResponseV3
  property_count: 16
  slug: riskmodels-app-ticker-returns-response-v3
jsonld:
- class_count: 99
  name: Riskmodels App Context
  property_count: 466
  slug: riskmodels-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at riskmodels.app.
  name: riskmodels-app MCP Server
  slug: riskmodels-app-mcp-yml
modified: '2026-10-31'
name: riskmodels-app
nav: Providers
network: true
overview: 'riskmodels-app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including 13F Filers API, Account API, Authentication API, and 13 more. Tagged areas include Finance, Risk Management, Analytics, and Equity.


  The riskmodels-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  riskmodels-app''s developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, and 26 more developer resources.'
plans:
- name: riskmodels-app Plans Pricing
  plan_count: 2
  slug: riskmodels-app-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: riskmodels-app Rate Limits
  slug: riskmodels-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: riskmodels-app API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: riskmodels-app-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.13
  coverage:
    artifact_dirs: 45
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 50.5
    discoverability: 66.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/riskmodels-app/riskmodels-app-2026-11-03T142320.png
security:
- kind: authentication
  name: riskmodels-app Authentication
  slug: riskmodels-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: riskmodels-app Domain Security
  slug: riskmodels-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: decompose-position
  slug: decompose-position
  url: https://artifacts.apis.io/riskmodels-app/skills/decompose-position.md
- name: get-fundamentals
  slug: get-fundamentals
  url: https://artifacts.apis.io/riskmodels-app/skills/get-fundamentals.md
- name: get-metrics
  slug: get-metrics
  url: https://artifacts.apis.io/riskmodels-app/skills/get-metrics.md
slug: riskmodels-app
tags:
- Finance
- Risk Management
- Analytics
- Equity
website: https://riskmodels.app/
---
