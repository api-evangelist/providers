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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 664
  human_in_the_loop: 4
  name: Fincept Terminal Agentic Access
  operation_count: 766
  slug: fincept-in-agentic-access
  summary_line: 766 operations · 664 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The admin API from Fincept Terminal — 28 operation(s) for admin.
  name: Fincept Terminal Admin API
  slug: fincept-in-admin-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The agent-profile API from Fincept Terminal — 3 operation(s) for agent-profile.
  name: Fincept Terminal Agent Profile API
  slug: fincept-in-agent-profile-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The Auth API from Fincept Terminal — 1 operation(s) for auth.
  name: Fincept Terminal Auth API
  slug: fincept-in-auth-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The authentication API from Fincept Terminal — 1 operation(s) for authentication.
  name: Fincept Terminal Authentication API
  slug: fincept-in-authentication-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The chat API from Fincept Terminal — 12 operation(s) for chat.
  name: Fincept Terminal Chat API
  slug: fincept-in-chat-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The Fincept API API from Fincept Terminal — 1 operation(s) for fincept api.
  name: Fincept Terminal Fincept API
  slug: fincept-in-fincept-api-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The Health API from Fincept Terminal — 1 operation(s) for health.
  name: Fincept Terminal Health API
  slug: fincept-in-health-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The macroeconomic API from Fincept Terminal — 16 operation(s) for macroeconomic.
  name: Fincept Terminal Macroeconomic API
  slug: fincept-in-macroeconomic-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The marine API from Fincept Terminal — 5 operation(s) for marine.
  name: Fincept Terminal Marine API
  slug: fincept-in-marine-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The market API from Fincept Terminal — 9 operation(s) for market.
  name: Fincept Terminal Market API
  slug: fincept-in-market-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The news API from Fincept Terminal — 1 operation(s) for news.
  name: Fincept Terminal News API
  slug: fincept-in-news-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The payments API from Fincept Terminal — 12 operation(s) for payments.
  name: Fincept Terminal Payments API
  slug: fincept-in-payments-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The portfolio-monitor API from Fincept Terminal — 5 operation(s) for portfolio-monitor.
  name: Fincept Terminal Portfolio Monitor API
  slug: fincept-in-portfolio-monitor-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-analysis API from Fincept Terminal — 122 operation(s) for quantlib-analysis.
  name: Fincept Terminal Quantlib Analysis API
  slug: fincept-in-quantlib-analysis-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-core API from Fincept Terminal — 51 operation(s) for quantlib-core.
  name: Fincept Terminal Quantlib Core API
  slug: fincept-in-quantlib-core-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-curves API from Fincept Terminal — 31 operation(s) for quantlib-curves.
  name: Fincept Terminal Quantlib Curves API
  slug: fincept-in-quantlib-curves-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-economics API from Fincept Terminal — 25 operation(s) for quantlib-economics.
  name: Fincept Terminal Quantlib Economics API
  slug: fincept-in-quantlib-economics-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-instruments API from Fincept Terminal — 26 operation(s) for quantlib-instruments.
  name: Fincept Terminal Quantlib Instruments API
  slug: fincept-in-quantlib-instruments-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-ml API from Fincept Terminal — 48 operation(s) for quantlib-ml.
  name: Fincept Terminal Quantlib Ml API
  slug: fincept-in-quantlib-ml-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-models API from Fincept Terminal — 14 operation(s) for quantlib-models.
  name: Fincept Terminal Quantlib Models API
  slug: fincept-in-quantlib-models-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-numerical API from Fincept Terminal — 28 operation(s) for quantlib-numerical.
  name: Fincept Terminal Quantlib Numerical API
  slug: fincept-in-quantlib-numerical-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-physics API from Fincept Terminal — 24 operation(s) for quantlib-physics.
  name: Fincept Terminal Quantlib Physics API
  slug: fincept-in-quantlib-physics-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-portfolio API from Fincept Terminal — 15 operation(s) for quantlib-portfolio.
  name: Fincept Terminal Quantlib Portfolio API
  slug: fincept-in-quantlib-portfolio-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-pricing API from Fincept Terminal — 29 operation(s) for quantlib-pricing.
  name: Fincept Terminal Quantlib Pricing API
  slug: fincept-in-quantlib-pricing-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-regulatory API from Fincept Terminal — 11 operation(s) for quantlib-regulatory.
  name: Fincept Terminal Quantlib Regulatory API
  slug: fincept-in-quantlib-regulatory-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-risk API from Fincept Terminal — 25 operation(s) for quantlib-risk.
  name: Fincept Terminal Quantlib Risk API
  slug: fincept-in-quantlib-risk-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-scheduling API from Fincept Terminal — 14 operation(s) for quantlib-scheduling.
  name: Fincept Terminal Quantlib Scheduling API
  slug: fincept-in-quantlib-scheduling-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-solver API from Fincept Terminal — 25 operation(s) for quantlib-solver.
  name: Fincept Terminal Quantlib Solver API
  slug: fincept-in-quantlib-solver-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-statistics API from Fincept Terminal — 52 operation(s) for quantlib-statistics.
  name: Fincept Terminal Quantlib Statistics API
  slug: fincept-in-quantlib-statistics-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-stochastic API from Fincept Terminal — 36 operation(s) for quantlib-stochastic.
  name: Fincept Terminal Quantlib Stochastic API
  slug: fincept-in-quantlib-stochastic-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The quantlib-volatility API from Fincept Terminal — 14 operation(s) for quantlib-volatility.
  name: Fincept Terminal Quantlib Volatility API
  slug: fincept-in-quantlib-volatility-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The research API from Fincept Terminal — 15 operation(s) for research.
  name: Fincept Terminal Research API
  slug: fincept-in-research-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The support API from Fincept Terminal — 10 operation(s) for support.
  name: Fincept Terminal Support API
  slug: fincept-in-support-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The Telegram API from Fincept Terminal — 1 operation(s) for telegram.
  name: Fincept Terminal Telegram API
  slug: fincept-in-telegram-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The Test API from Fincept Terminal — 1 operation(s) for test.
  name: Fincept Terminal Test API
  slug: fincept-in-test-api
- baseURL: https://api.fincept.in
  baseurl_source: declared
  description: The users API from Fincept Terminal — 39 operation(s) for users.
  name: Fincept Terminal Users API
  slug: fincept-in-users-api
artifact_total: 114
common:
- group: other
  href: https://artifacts.apis.io/fincept-in/capabilities/fincept-in-capability-edges.yml
  title: Fincept Terminal Business Capability Map
  type: CapabilityMap
  url: capabilities/fincept-in-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fincept-in/agentic-access/fincept-in-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fincept-in-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fincept-in/rate-limits/fincept-in-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fincept-in-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fincept-in/plans/fincept-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fincept-in-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fincept-in/rules/fincept-in-rules.yml
  title: ''
  type: Spectral
  url: rules/fincept-in-rules.yml
- group: design
  href: https://artifacts.apis.io/fincept-in/json-ld/fincept-in-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fincept-in-context.jsonld
- group: design
  href: https://artifacts.apis.io/fincept-in/vocabulary/fincept-in-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fincept-in-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fincept-in/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fincept-in/data-model/fincept-in-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fincept-in-data-model.yml
- group: design
  href: https://artifacts.apis.io/fincept-in/conventions/fincept-in-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fincept-in-conventions.yml
- group: start
  href: https://artifacts.apis.io/fincept-in/sandbox/fincept-in-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fincept-in-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fincept-in/scopes/fincept-in-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fincept-in-scopes.yml
- group: design
  href: https://artifacts.apis.io/fincept-in/errors/fincept-in-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fincept-in-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fincept-in/conformance/fincept-in-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fincept-in-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fincept-in/llms/fincept-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fincept-in-llms.txt
- group: other
  href: https://artifacts.apis.io/fincept-in/a2a/fincept-in-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fincept-in-a2a.yml
- group: build
  href: https://artifacts.apis.io/fincept-in/mcp/fincept-in-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fincept-in-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fincept-in/mcp/fincept-in-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fincept-in-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fincept-in/well-known/fincept-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fincept-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/fincept-in/hosts/fincept-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fincept-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/fincept-in/vendors/fincept-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fincept-in-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fincept-in/authentication/fincept-in-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fincept-in-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fincept-in/security/fincept-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fincept-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fincept.in/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fincept.in
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fincept.in/reference/endpoint
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fincept.in/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fincept-Corporation
- group: start
  title: ''
  type: Login
  url: https://fincept.in/enterprise/login
- group: start
  title: ''
  type: SignUp
  url: https://fincept.in/enterprise/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://fincept.in/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fincept.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fincept.in/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.fincept.in/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.fincept.in/.well-known/skills/index.json
created: '2026-11-07'
description: Fincept Terminal is a private research terminal for investment teams that combines agentic research, a quant lab with backtesting, derivatives and macro coverage, and a private dataroom across 41 modules on proprietary data. Fincept also publishes Fincept MCP, a hosted Model Context Protocol server exposing Fincept Terminal's markets, research, analytics and statistics (quotes, candles, option chains, fundamentals, SEC filings, portfolios, paper trading, news and alternative data) as tools for Claude Code, Codex, Cursor and other MCP clients, available under the Exclusive, Exclusive+ and Exclusive Pro plans.
image: https://fincept.in/capture.png
json_schemas:
- name: AreaSearchRequest
  property_count: 5
  slug: fincept-in-area-search-request
- name: BankingRequest
  property_count: 19
  slug: fincept-in-banking-request
- name: BasisSpreadRequest
  property_count: 7
  slug: fincept-in-basis-spread-request
- name: BinomialBarrierRequest
  property_count: 13
  slug: fincept-in-binomial-barrier-request
- name: BondPriceRequest
  property_count: 8
  slug: fincept-in-bond-price-request
- name: BroadcastMessageRequest
  property_count: 3
  slug: fincept-in-broadcast-message-request
- name: CDSRequest
  property_count: 9
  slug: fincept-in-cdsrequest
- name: CESRequest
  property_count: 5
  slug: fincept-in-cesrequest
- name: ChatMessageSave
  property_count: 8
  slug: fincept-in-chat-message-save
- name: ChatSessionCreate
  property_count: 1
  slug: fincept-in-chat-session-create
- name: CreateOrderRequest
  property_count: 4
  slug: fincept-in-create-order-request
- name: CrossCurrencyBasisRequest
  property_count: 6
  slug: fincept-in-cross-currency-basis-request
- name: DatabaseCreateRequest
  property_count: 9
  slug: fincept-in-database-create-request
- name: DupireRequest
  property_count: 9
  slug: fincept-in-dupire-request
- name: EnsembleRequest
  property_count: 6
  slug: fincept-in-ensemble-request
- name: ExchangeEconomyRequest
  property_count: 3
  slug: fincept-in-exchange-economy-request
- name: FictitiousPlayRequest
  property_count: 4
  slug: fincept-in-fictitious-play-request
- name: FixedLegRequest
  property_count: 7
  slug: fincept-in-fixed-leg-request
- name: FixedPeriodRequest
  property_count: 6
  slug: fincept-in-fixed-period-request
- name: FloatLegRequest
  property_count: 8
  slug: fincept-in-float-leg-request
- name: FloatPeriodRequest
  property_count: 7
  slug: fincept-in-float-period-request
- name: FRARequest
  property_count: 8
  slug: fincept-in-frarequest
- name: FreeEnergyRequest
  property_count: 6
  slug: fincept-in-free-energy-request
- name: GBMPathsRequest
  property_count: 8
  slug: fincept-in-gbmpaths-request
- name: HestonMCRequest
  property_count: 13
  slug: fincept-in-heston-mcrequest
- name: HestonModelRequest
  property_count: 10
  slug: fincept-in-heston-model-request
- name: InflationBootstrapRequest
  property_count: 6
  slug: fincept-in-inflation-bootstrap-request
- name: InsuranceRequest
  property_count: 14
  slug: fincept-in-insurance-request
- name: InterpretabilityRequest
  property_count: 7
  slug: fincept-in-interpretability-request
- name: IsingRequest
  property_count: 6
  slug: fincept-in-ising-request
- name: KouModelRequest
  property_count: 10
  slug: fincept-in-kou-model-request
- name: MarkovEntropyRequest
  property_count: 3
  slug: fincept-in-markov-entropy-request
- name: MonitorStatusResponse
  property_count: 12
  slug: fincept-in-monitor-status-response
- name: MonteCarloIntRequest
  property_count: 4
  slug: fincept-in-monte-carlo-int-request
- name: MultiCurveSetupRequest
  property_count: 7
  slug: fincept-in-multi-curve-setup-request
- name: MultiVesselRequest
  property_count: 1
  slug: fincept-in-multi-vessel-request
- name: NashCheckRequest
  property_count: 4
  slug: fincept-in-nash-check-request
- name: NewsAnalysisRequest
  property_count: 1
  slug: fincept-in-news-analysis-request
- name: NLLeastSquaresRequest
  property_count: 4
  slug: fincept-in-nlleast-squares-request
- name: NNCurveRequest
  property_count: 5
  slug: fincept-in-nncurve-request
- name: NNVolSurfaceRequest
  property_count: 7
  slug: fincept-in-nnvol-surface-request
- name: ODERequest
  property_count: 6
  slug: fincept-in-oderequest
- name: OISRequest
  property_count: 8
  slug: fincept-in-oisrequest
- name: PlanUpdateRequest
  property_count: 8
  slug: fincept-in-plan-update-request
- name: ProfileCreate
  property_count: 3
  slug: fincept-in-profile-create
- name: ProfileUpdate
  property_count: 3
  slug: fincept-in-profile-update
- name: VaRRequest
  property_count: 6
  slug: fincept-in-quantlib-api-core-va-rrequest
- name: ForwardRateRequest
  property_count: 7
  slug: fincept-in-quantlib-api-curves-forward-rate-request
- name: BondYieldRequest
  property_count: 8
  slug: fincept-in-quantlib-api-instruments-bond-yield-request
- name: MertonModelRequest
  property_count: 9
  slug: fincept-in-quantlib-api-models-merton-model-request
- name: RealRateCurveRequest
  property_count: 7
  slug: fincept-in-real-rate-curve-request
- name: REITRequest
  property_count: 17
  slug: fincept-in-reitrequest
- name: RootNDRequest
  property_count: 5
  slug: fincept-in-root-ndrequest
- name: Root1DRequest
  property_count: 6
  slug: fincept-in-root1-drequest
- name: ShortRateMCRequest
  property_count: 9
  slug: fincept-in-short-rate-mcrequest
- name: SimulateAuctionsRequest
  property_count: 5
  slug: fincept-in-simulate-auctions-request
- name: StratifiedSamplingRequest
  property_count: 6
  slug: fincept-in-stratified-sampling-request
- name: SwapRequest
  property_count: 10
  slug: fincept-in-swap-request
- name: SystemConfigRequest
  property_count: 4
  slug: fincept-in-system-config-request
- name: TechnicalRequest
  property_count: 6
  slug: fincept-in-technical-request
- name: TreeRequest
  property_count: 7
  slug: fincept-in-tree-request
- name: UserCreateRequest
  property_count: 7
  slug: fincept-in-user-create-request
- name: UserUpdateRequest
  property_count: 7
  slug: fincept-in-user-update-request
- name: UtilityRequest
  property_count: 17
  slug: fincept-in-utility-request
- name: VesselPositionRequest
  property_count: 1
  slug: fincept-in-vessel-position-request
- name: WalrasianRequest
  property_count: 5
  slug: fincept-in-walrasian-request
jsonld:
- class_count: 120
  name: Fincept In Context
  property_count: 326
  slug: fincept-in-context
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server exposing Fincept Terminal's markets, research, analytics and statistics as tools for MCP clients (Claude Code, Codex, Cursor, VS Code). Documented at https://docs.
  name: Fincept MCP
  slug: fincept-mcp
modified: '2026-11-07'
name: Fincept Terminal
nav: Providers
network: true
overview: 'Fincept Terminal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Admin API, Agent Profile API, Auth API, and 33 more. Tagged areas include Company, Financial Data, Market Data, Research, and Analytics.


  The Fincept Terminal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fincept Terminal''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 28 more developer resources.'
plans:
- name: Fincept Terminal Plans Pricing
  plan_count: 3
  slug: fincept-in-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Fincept Terminal Rate Limits
  slug: fincept-in-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Fincept Terminal API Rules
  rule_count: 51
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 16
  slug: fincept-in-rules
scopes:
- name: Fincept Terminal Scopes
  scope_count: 1
  slug: fincept-in-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.63
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.6
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 36
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fincept Terminal Authentication
  slug: fincept-in-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Fincept Terminal Domain Security
  slug: fincept-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: fincept-in-research-news-events
  slug: fincept-in-research-news-events
  url: https://artifacts.apis.io/fincept-in/skills/fincept-in-research-news-events.md
- name: fincept-in-research-papers-trending
  slug: fincept-in-research-papers-trending
  url: https://artifacts.apis.io/fincept-in/skills/fincept-in-research-papers-trending.md
- name: fincept-in-session-health
  slug: fincept-in-session-health
  url: https://artifacts.apis.io/fincept-in/skills/fincept-in-session-health.md
slug: fincept-in
tags:
- Company
- Financial Data
- Market Data
- Research
- Analytics
- Quant
- Backtesting
- Portfolio Management
- MCP
- AI Agents
website: https://fincept.in/
---
