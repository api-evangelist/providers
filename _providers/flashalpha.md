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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FlashAlpha Agentic Access
  operation_count: 1
  slug: flashalpha-agentic-access
  summary_line: 1 operation
api_count: 4
apis:
- baseURL: https://historical.flashalpha.com
  baseurl_source: declared
  description: Point-in-time historical replay of FlashAlpha analytics (exposure, volatility, flow, expiry impact, strike dependency, income replay and research packs) at minute resolution, available on the Alpha pl
  name: FlashAlpha Historical API
  slug: flashalpha-historical-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Admin API from Flashalpha, for admin.
  name: Flashalpha Admin API
  slug: flashalpha-admin-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The AdminDashboard API from Flashalpha, for admindashboard.
  name: Flashalpha Admin Dashboard API
  slug: flashalpha-admindashboard-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Affiliates API from Flashalpha, for affiliates.
  name: Flashalpha Affiliates API
  slug: flashalpha-affiliates-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Authorization API from Flashalpha, for authorization.
  name: Flashalpha Authorization API
  slug: flashalpha-authorization-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The AuthorizationServerMetadata API from Flashalpha, for authorizationservermetadata.
  name: Flashalpha Authorization Server Metadata API
  slug: flashalpha-authorizationservermetadata-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The ColumnSets API from Flashalpha, for columnsets.
  name: Flashalpha Column Sets API
  slug: flashalpha-columnsets-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The DashboardColumnSets API from Flashalpha, for dashboardcolumnsets.
  name: Flashalpha Dashboard Column Sets API
  slug: flashalpha-dashboardcolumnsets-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Earnings calendar, implied moves, IV crush, VRP, dealer positioning and screening.
  name: Flashalpha Earnings API
  slug: flashalpha-earnings-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The EvSimulation API from Flashalpha, for evsimulation.
  name: Flashalpha Ev Simulation API
  slug: flashalpha-evsimulation-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: 'Dealer positioning on settled open interest: GEX, DEX, VEX, CHEX, levels, summary, narrative, 0DTE, max pain.'
  name: Flashalpha Exposure API
  slug: flashalpha-exposure-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Filters API from Flashalpha, for filters.
  name: Flashalpha Filters API
  slug: flashalpha-filters-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Exposure on effective open interest (settled OI plus the intraday flow estimate) and scored unusual flow.
  name: Flashalpha Flow Analytics API
  slug: flashalpha-flow-analytics-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The HistoricalOps API from Flashalpha, for historicalops.
  name: Flashalpha Historical Ops API
  slug: flashalpha-historicalops-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Home API from Flashalpha, for home.
  name: Flashalpha Home API
  slug: flashalpha-home-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Login API from Flashalpha, for login.
  name: Flashalpha Login API
  slug: flashalpha-login-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Stock and option quotes, the volatility surface and the stock summary.
  name: Flashalpha Market Data API
  slug: flashalpha-market-data-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The MarketContext API from Flashalpha, for marketcontext.
  name: Flashalpha Market Context API
  slug: flashalpha-marketcontext-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The McSimulation API from Flashalpha, for mcsimulation.
  name: Flashalpha Mc Simulation API
  slug: flashalpha-mcsimulation-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Onboarding API from Flashalpha, for onboarding.
  name: Flashalpha Onboarding API
  slug: flashalpha-onboarding-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The PageState API from Flashalpha, for pagestate.
  name: Flashalpha Page State API
  slug: flashalpha-pagestate-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Portfolios API from Flashalpha, for portfolios.
  name: Flashalpha Portfolios API
  slug: flashalpha-portfolios-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Black-Scholes-Merton Greeks, the implied volatility solver and Kelly sizing.
  name: Flashalpha Pricing API
  slug: flashalpha-pricing-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The ProductEvents API from Flashalpha, for productevents.
  name: Flashalpha Product Events API
  slug: flashalpha-productevents-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Tickers, option chain metadata and symbol lists.
  name: Flashalpha Reference API
  slug: flashalpha-reference-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Registration API from Flashalpha, for registration.
  name: Flashalpha Registration API
  slug: flashalpha-registration-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Scanner API from Flashalpha, for scanner.
  name: Flashalpha Scanner API
  slug: flashalpha-scanner-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Cross-sectional screening over the live universe.
  name: Flashalpha Screener API
  slug: flashalpha-screener-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Screeners API from Flashalpha, for screeners.
  name: Flashalpha Screeners API
  slug: flashalpha-screeners-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Session API from Flashalpha, for session.
  name: Flashalpha Session API
  slug: flashalpha-session-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The SignalR API from Flashalpha, for signalr.
  name: Flashalpha Signal R API
  slug: flashalpha-signalr-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Stocks API from Flashalpha, for stocks.
  name: Flashalpha Stocks API
  slug: flashalpha-stocks-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Decision-support signals that share one response envelope.
  name: Flashalpha Strategies API
  slug: flashalpha-strategies-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Stripe API from Flashalpha, for stripe.
  name: Flashalpha Stripe API
  slug: flashalpha-stripe-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The StripeTest API from Flashalpha, for stripetest.
  name: Flashalpha Stripe Test API
  slug: flashalpha-stripetest-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Multi-leg P&L and Greeks from legs you supply.
  name: Flashalpha Structures API
  slug: flashalpha-structures-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Svi API from Flashalpha, for svi.
  name: Flashalpha Svi API
  slug: flashalpha-svi-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Telemetry API from Flashalpha, for telemetry.
  name: Flashalpha Telemetry API
  slug: flashalpha-telemetry-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The ThreadPacks API from Flashalpha, for threadpacks.
  name: Flashalpha Thread Packs API
  slug: flashalpha-threadpacks-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Option and stock trade tape roll-ups. These responses use camelCase field names.
  name: Flashalpha Trade Flow API
  slug: flashalpha-trade-flow-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Underlying API from Flashalpha, for underlying.
  name: Flashalpha Underlying API
  slug: flashalpha-underlying-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Users API from Flashalpha, for users.
  name: Flashalpha Users API
  slug: flashalpha-users-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Realized and implied volatility, skew, term structure, VRP, forecasts, dispersion and liquidity.
  name: Flashalpha Volatility API
  slug: flashalpha-volatility-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The WatchlistData API from Flashalpha, for watchlistdata.
  name: Flashalpha Watchlist Data API
  slug: flashalpha-watchlistdata-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Watchlists API from Flashalpha, for watchlists.
  name: Flashalpha Watchlists API
  slug: flashalpha-watchlists-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The Winback API from Flashalpha, for winback.
  name: Flashalpha Winback API
  slug: flashalpha-winback-api
- baseURL: https://lab.flashalpha.com
  baseurl_source: declared
  description: Intraday views of today's 0DTE positioning, hedge flow and per-strike flow.
  name: Flashalpha Zero-DTE Flow API
  slug: flashalpha-zero-dte-flow-api
- baseURL: https://api.flashalpha.com
  baseurl_source: declared
  description: The User Info API from FlashAlpha, for user info.
  name: FlashAlpha User Info API
  slug: flashalpha-user-info-api
artifact_total: 169
common:
- group: other
  href: https://artifacts.apis.io/flashalpha/capabilities/flashalpha-capability-edges.yml
  title: FlashAlpha Business Capability Map
  type: CapabilityMap
  url: capabilities/flashalpha-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/flashalpha/rate-limits/flashalpha-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flashalpha-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/flashalpha/json-ld/flashalpha-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flashalpha-context.jsonld
- group: design
  href: https://artifacts.apis.io/flashalpha/vocabulary/flashalpha-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flashalpha-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flashalpha/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flashalpha/data-model/flashalpha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flashalpha-data-model.yml
- group: design
  href: https://artifacts.apis.io/flashalpha/errors/flashalpha-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flashalpha-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/flashalpha/mcp/flashalpha-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flashalpha-hosted-mcp.yml
- group: build
  href: https://artifacts.apis.io/flashalpha/integrations/flashalpha-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flashalpha-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://flashalpha.com/security
- group: agent
  href: https://artifacts.apis.io/flashalpha/mcp/flashalpha-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/flashalpha-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flashalpha/agentic-access/flashalpha-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flashalpha-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flashalpha/plans/flashalpha-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flashalpha-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flashalpha/rules/flashalpha-rules.yml
  title: ''
  type: Spectral
  url: rules/flashalpha-rules.yml
- group: operate
  href: https://artifacts.apis.io/flashalpha/changelog/flashalpha-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flashalpha-changelog.yml
- group: auth
  href: https://artifacts.apis.io/flashalpha/authentication/flashalpha-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flashalpha-authentication.yml
- group: design
  href: https://artifacts.apis.io/flashalpha/conformance/flashalpha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flashalpha-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flashalpha/llms/flashalpha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flashalpha-llms.txt
- group: agent
  href: https://artifacts.apis.io/flashalpha/well-known/flashalpha-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flashalpha-well-known.yml
- group: other
  href: https://artifacts.apis.io/flashalpha/hosts/flashalpha-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flashalpha-hosts.yml
- group: other
  href: https://artifacts.apis.io/flashalpha/vendors/flashalpha-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flashalpha-vendors.yml
- group: build
  href: https://artifacts.apis.io/flashalpha/packages/flashalpha-packages.yml
  title: ''
  type: SDKs
  url: packages/flashalpha-packages.yml
- group: build
  href: https://artifacts.apis.io/flashalpha/packages/flashalpha-packages.yml
  title: ''
  type: Packages
  url: packages/flashalpha-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flashalpha.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flashalpha.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://flashalpha.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlashAlpha-lab
- group: operate
  title: ''
  type: ChangeLog
  url: https://flashalpha.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/flashalpha/security/flashalpha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flashalpha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flashalpha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flashalpha.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://flashalpha.com/docs/lab-api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://flashalpha.com/docs/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://flashalpha.com/pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@flashalpha.com
- group: operate
  title: ''
  type: StatusPage
  url: https://flashalpha.com/status
- group: company
  title: ''
  type: Blog
  url: https://flashalpha.com/articles/
- group: commercial
  href: https://artifacts.apis.io/flashalpha/terms/flashalpha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flashalpha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flashalpha/privacy/flashalpha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flashalpha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flashalpha/eligibility/flashalpha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flashalpha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flashalpha/ai-preferences/flashalpha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flashalpha-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flashalpha/data-license/flashalpha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flashalpha-data-license.yml
created: '2026-10-16'
description: FlashAlpha is an options analytics platform delivering real-time Greeks, dealer exposure (GEX, DEX, VEX, CHEX), flow analytics, volatility surfaces, VRP and earnings analytics across equities, ETFs, indexes and CME futures. It publishes an OpenAPI 3.1 live API at lab.flashalpha.com, a point-in-time historical replay API at historical.flashalpha.com, and a remote Streamable HTTP MCP server with API-key and OAuth 2.1 endpoints, with free, Basic, Growth, Alpha and Enterprise plans gated by daily quota and symbol class.
image: https://flashalpha.com/images/hero-image-2.jpg
json_schemas:
- name: ActiveSymbolsResponse
  property_count: 4
  slug: flashalpha-active-symbols-response
- name: AddFilterRequest
  property_count: 6
  slug: flashalpha-add-filter-request
- name: AddPageStateModel
  property_count: 4
  slug: flashalpha-add-page-state-model
- name: AddStocksModel
  property_count: 2
  slug: flashalpha-add-stocks-model
- name: AddWatchlistSymbolRequest
  property_count: 1
  slug: flashalpha-add-watchlist-symbol-request
- name: AdvancedVolatilityResponse
  property_count: 10
  slug: flashalpha-advanced-volatility-response
- name: BillingModel
  property_count: 7
  slug: flashalpha-billing-model
- name: BsmGreeksResponse
  property_count: 6
  slug: flashalpha-bsm-greeks-response
- name: BulkOutreachRequest
  property_count: 3
  slug: flashalpha-bulk-outreach-request
- name: CancelSubscriptionRequest
  property_count: 3
  slug: flashalpha-cancel-subscription-request
- name: ClickRequest
  property_count: 1
  slug: flashalpha-click-request
- name: ClosePositionRequest
  property_count: 2
  slug: flashalpha-close-position-request
- name: CommercialInterestDTO
  property_count: 6
  slug: flashalpha-commercial-interest-dto
- name: CommercialInviteRequest
  property_count: 2
  slug: flashalpha-commercial-invite-request
- name: ContactFormDTO
  property_count: 5
  slug: flashalpha-contact-form-dto
- name: Contact
  property_count: 3
  slug: flashalpha-contact
- name: CreateCheckoutObject
  property_count: 18
  slug: flashalpha-create-checkout-object
- name: CreateColumnSetRequest
  property_count: 3
  slug: flashalpha-create-column-set-request
- name: CreateDashboardViewRequest
  property_count: 3
  slug: flashalpha-create-dashboard-view-request
- name: CreatePortfolioRequest
  property_count: 2
  slug: flashalpha-create-portfolio-request
- name: CreatePositionRequest
  property_count: 2
  slug: flashalpha-create-position-request
- name: CreateScreenerRequest
  property_count: 2
  slug: flashalpha-create-screener-request
- name: CreateWatchlistRequest
  property_count: 2
  slug: flashalpha-create-watchlist-request
- name: DcrRequest
  property_count: 13
  slug: flashalpha-dcr-request
- name: DealerPremiumResponse
  property_count: 10
  slug: flashalpha-dealer-premium-response
- name: DeleteAllFiltersByScanner
  property_count: 2
  slug: flashalpha-delete-all-filters-by-scanner
- name: DeleteFilterRequest
  property_count: 4
  slug: flashalpha-delete-filter-request
- name: EarningsCalendarResponse
  property_count: 2
  slug: flashalpha-earnings-calendar-response
- name: EarningsDealerPositioningResponse
  property_count: 10
  slug: flashalpha-earnings-dealer-positioning-response
- name: EarningsExpectedMoveResponse
  property_count: 7
  slug: flashalpha-earnings-expected-move-response
- name: EarningsScreenerResponse
  property_count: 2
  slug: flashalpha-earnings-screener-response
- name: EarningsStrategiesResponse
  property_count: 5
  slug: flashalpha-earnings-strategies-response
- name: EarningsVrpResponse
  property_count: 7
  slug: flashalpha-earnings-vrp-response
- name: EmailPrefsDto
  property_count: 4
  slug: flashalpha-email-prefs-dto
- name: ExposureSummaryResponse
  property_count: 9
  slug: flashalpha-exposure-summary-response
- name: FlashAlphaAccessRequestDTO
  property_count: 6
  slug: flashalpha-flash-alpha-access-request-dto
- name: FlowDealerRiskResponse
  property_count: 16
  slug: flashalpha-flow-dealer-risk-response
- name: FlowGexResponse
  property_count: 9
  slug: flashalpha-flow-gex-response
- name: FlowLiveResponse
  property_count: 20
  slug: flashalpha-flow-live-response
- name: FlowSignalsResponse
  property_count: 8
  slug: flashalpha-flow-signals-response
- name: FlowSignalsSummaryResponse
  property_count: 12
  slug: flashalpha-flow-signals-summary-response
- name: GexResponse
  property_count: 8
  slug: flashalpha-gex-response
- name: ImpliedVolatilityResponse
  property_count: 3
  slug: flashalpha-implied-volatility-response
- name: JoinRequest
  property_count: 1
  slug: flashalpha-join-request
- name: KellySizingResponse
  property_count: 4
  slug: flashalpha-kelly-sizing-response
- name: MarkPaidRequest
  property_count: 2
  slug: flashalpha-mark-paid-request
- name: MaxPainResponse
  property_count: 15
  slug: flashalpha-max-pain-response
- name: McSimulationRequestDTO
  property_count: 4
  slug: flashalpha-mc-simulation-request-dto
- name: McSimulationResultDTO
  property_count: 3
  slug: flashalpha-mc-simulation-result-dto
- name: McSummary
  property_count: 8
  slug: flashalpha-mc-summary
- name: OnboardingAnswerDto
  property_count: 7
  slug: flashalpha-onboarding-answer-dto
- name: OptionChainMetaResponse
  property_count: 4
  slug: flashalpha-option-chain-meta-response
- name: OptionQuoteResponse
  property_count: 0
  slug: flashalpha-option-quote-response
- name: OptionTradesHistoryResponse
  property_count: 4
  slug: flashalpha-option-trades-history-response
- name: OptionTradesRecentResponse
  property_count: 5
  slug: flashalpha-option-trades-recent-response
- name: OptionTradesSummaryResponse
  property_count: 9
  slug: flashalpha-option-trades-summary-response
- name: OptionsData
  property_count: 3
  slug: flashalpha-options-data
- name: OutreachRequest
  property_count: 4
  slug: flashalpha-outreach-request
- name: PatchScreenerRequest
  property_count: 3
  slug: flashalpha-patch-screener-request
- name: PauseSubscriptionRequest
  property_count: 2
  slug: flashalpha-pause-subscription-request
- name: PaymentStatus
  property_count: 1
  slug: flashalpha-payment-status
- name: ReactivateSubscriptionRequest
  property_count: 1
  slug: flashalpha-reactivate-subscription-request
- name: RedeemWinbackRequest
  property_count: 1
  slug: flashalpha-redeem-winback-request
- name: Register
  property_count: 14
  slug: flashalpha-register
- name: RenameDashboardViewRequest
  property_count: 1
  slug: flashalpha-rename-dashboard-view-request
- name: RenameRequest
  property_count: 1
  slug: flashalpha-rename-request
- name: ReorderSymbolsRequest
  property_count: 1
  slug: flashalpha-reorder-symbols-request
- name: Request
  property_count: 6
  slug: flashalpha-request
- name: ResumeSubscriptionRequest
  property_count: 1
  slug: flashalpha-resume-subscription-request
- name: ScannerDeleteDTO
  property_count: 2
  slug: flashalpha-scanner-delete-dto
- name: ScannerDTO
  property_count: 2
  slug: flashalpha-scanner-dto
- name: ScannerModel
  property_count: 3
  slug: flashalpha-scanner-model
- name: ScreenerFieldsResponse
  property_count: 2
  slug: flashalpha-screener-fields-response
- name: ScreenerRequest
  property_count: 7
  slug: flashalpha-screener-request
- name: ScreenerResponse
  property_count: 2
  slug: flashalpha-screener-response
- name: SellWindowResponse
  property_count: 3
  slug: flashalpha-sell-window-response
- name: SetPasswordRequest
  property_count: 1
  slug: flashalpha-set-password-request
- name: SettingsRequest
  property_count: 3
  slug: flashalpha-settings-request
- name: StartRequest
  property_count: 5
  slug: flashalpha-start-request
- name: StockFlowBarsResponse
  property_count: 6
  slug: flashalpha-stock-flow-bars-response
- name: StockSummaryResponse
  property_count: 8
  slug: flashalpha-stock-summary-response
- name: StockTradesHistoryResponse
  property_count: 4
  slug: flashalpha-stock-trades-history-response
- name: StockTradesSummaryResponse
  property_count: 8
  slug: flashalpha-stock-trades-summary-response
- name: StopRequest
  property_count: 1
  slug: flashalpha-stop-request
- name: StrategyDecision
  property_count: 13
  slug: flashalpha-strategy-decision
- name: StructureGreeksRequest
  property_count: 5
  slug: flashalpha-structure-greeks-request
- name: StructureGreeksResponse
  property_count: 7
  slug: flashalpha-structure-greeks-response
- name: StructurePnlRequest
  property_count: 4
  slug: flashalpha-structure-pnl-request
- name: StructurePnlResponse
  property_count: 5
  slug: flashalpha-structure-pnl-response
- name: Subscription
  property_count: 6
  slug: flashalpha-subscription
- name: SviCalibrationRequest
  property_count: 1
  slug: flashalpha-svi-calibration-request
- name: SviCalibrationResponse
  property_count: 3
  slug: flashalpha-svi-calibration-response
- name: SviEvaluationRequest
  property_count: 3
  slug: flashalpha-svi-evaluation-request
- name: SviEvaluationResponse
  property_count: 2
  slug: flashalpha-svi-evaluation-response
- name: SviValidationRequest
  property_count: 4
  slug: flashalpha-svi-validation-request
- name: SviValidationResponse
  property_count: 7
  slug: flashalpha-svi-validation-response
- name: Symbol
  property_count: 2
  slug: flashalpha-symbol
- name: TemplateEmailRequest
  property_count: 5
  slug: flashalpha-template-email-request
- name: ThreadPackChangeRequest
  property_count: 3
  slug: flashalpha-thread-pack-change-request
- name: TickersResponse
  property_count: 2
  slug: flashalpha-tickers-response
- name: TomCancelRequest
  property_count: 2
  slug: flashalpha-tom-cancel-request
- name: TomCreateRequest
  property_count: 1
  slug: flashalpha-tom-create-request
- name: TomPauseRequest
  property_count: 2
  slug: flashalpha-tom-pause-request
- name: TomWireSessionRequest
  property_count: 2
  slug: flashalpha-tom-wire-session-request
- name: UniverseResponse
  property_count: 6
  slug: flashalpha-universe-response
- name: UpdateColumnSetRequest
  property_count: 2
  slug: flashalpha-update-column-set-request
- name: UpdatePositionRequest
  property_count: 1
  slug: flashalpha-update-position-request
- name: UpdateUserRequest
  property_count: 10
  slug: flashalpha-update-user-request
- name: VolatilityForecastResponse
  property_count: 6
  slug: flashalpha-volatility-forecast-response
- name: VolatilityResponse
  property_count: 16
  slug: flashalpha-volatility-response
- name: VrpResponse
  property_count: 18
  slug: flashalpha-vrp-response
- name: ZeroDteResponse
  property_count: 22
  slug: flashalpha-zero-dte-response
jsonld:
- class_count: 120
  name: Flashalpha Context
  property_count: 418
  slug: flashalpha-context
layout: provider
mcp_servers:
- description: Remote MCP server at lab.flashalpha.com.
  name: FlashAlpha MCP Server
  slug: flashalpha-hosted-mcp-yml
modified: '2026-12-19'
name: FlashAlpha
nav: Providers
network: true
overview: 'FlashAlpha publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Historical API, Admin API, Admin Dashboard API, and 45 more. Tagged areas include Company, Finance, Options, Analytics, and Options Analytics.


  The FlashAlpha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlashAlpha''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 35 more developer resources.'
plans:
- name: FlashAlpha Plans Pricing
  plan_count: 5
  slug: flashalpha-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: FlashAlpha Rate Limits
  slug: flashalpha-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: FlashAlpha API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 8
  slug: flashalpha-rules
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.45
  coverage:
    artifact_dirs: 33
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 55.2
    discoverability: 81.7
    operational_transparency: 71.4
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 27.1
      derived: 0
      marker_coverage: 100.0
      total: 48
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/flashalpha/flashalpha-2026-11-03T132119.png
security:
- kind: authentication
  name: FlashAlpha Authentication
  slug: flashalpha-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FlashAlpha Domain Security
  slug: flashalpha-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: flashalpha-screener-run
  slug: flashalpha-screener-run
  url: https://artifacts.apis.io/flashalpha/skills/flashalpha-screener-run.md
slug: flashalpha
tags:
- Company
- Finance
- Options
- Analytics
- Options Analytics
- Greeks
- Gamma Exposure
- Volatility Surfaces
- CME Futures
- Quantitative Research
- Institutional Trading
website: https://flashalpha.com/
---
