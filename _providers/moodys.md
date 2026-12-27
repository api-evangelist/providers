---
access_model:
  confidence: high
  gated: partner
  gated_source:
  - x-api-posture
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: Moody's Agentic Access
  operation_count: 94
  slug: moodys-agentic-access
  summary_line: 94 operations · 46 acting
api_count: 5
apis:
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: Moody's Analytics Data Buffet application program interface enables you to retrieve economic, demographic and financial time series directly from the Data Buffet repository, including international an
  name: Moody's Data Buffet API
  phrasing_intents:
  - id: getAccessToken
    intent: Get an access token for the Data Buffet API
    question: How do I get a bearer token to call the Data Buffet API?
  - id: listFrequencies
    intent: List data frequencies for frequency conversion
    question: Which frequencies can I convert my series to, like annual or monthly?
  - id: listVintages
    intent: List data vintages for a series
    question: How do I see the historical revisions of a series as it was originally published?
  - id: listFileTypes
    intent: List supported output file types
    question: Which file formats can I download Data Buffet data in?
  phrasing_ops: 4
  slug: data-buffet-api
- description: Retrieves expected consumer credit loss forecasts under baseline and stress scenarios. The ECCL API combines customer data, economic data from Moody's Analytics, and consumer credit data for credit ri
  name: Moody's Consumer Credit Loss Forecasts API
  slug: eccl-api
- description: The EDF-X API provides easy access to probability of default calculations for approximately 400 million companies globally via the Orbis database. It provides a PD term structure with annualized, cumu
  name: Moody's EDF-X API
  slug: edf-x-api
- description: Moody's Analytics QUIQspread is an intelligent, financial spreading software that will accelerate a company's spreading process. The API enables integration of automated financial statement processing
  name: Moody's QUIQSpread API
  slug: quiqspread-api
- description: Moody's Analytics Capital Risk Analyzer solution is a tool that projects key capital ratios and credit metrics based on various strategic and economic scenarios for capital planning and stress testing
  name: Moody's Capital Risk Analyzer API
  slug: capital-risk-analyzer-api
- description: The Climate On Demand API enables financial services organizations to build physical climate risk applications that leverage the power of the Intelligent Risk Platform.
  name: Moody's Climate on Demand API
  slug: climate-on-demand-api
- description: Location Intelligence API delivers more than 100 data layers across multiple kinds of data including hazard, location, risk score, model, and exposure data to help improve business decisions and bette
  name: Moody's Location Intelligence API
  slug: location-intelligence-api
- description: The Risk Modeler API enables you to manage end-to-end catastrophe modeling workflows using Moody's RMS models for portfolios, accounts, and locations on the Intelligent Risk Platform.
  name: Moody's Risk Modeler API
  slug: risk-modeler-api
- description: Moody's RMS Platform APIs are a collection of REST APIs that enable Intelligent Risk Platform tenants to work more efficiently. Risk Modeler, UnderwriteIQ, TreatyIQ, and ExposureIQ tenants can use the
  name: Moody's Intelligent Risk Platform API
  slug: intelligent-risk-platform-api
- description: API solutions to empower commercial real estate developers to build systems and platforms faster. Brings efficiency and automation into your organization, including the Commercial Location Score API a
  name: Moody's Commercial Real Estate API
  slug: commercial-real-estate-api
- description: Bring together real-time news sources, and the best of the business web and social media to empower decision makers. The NewsEdge API provides access to Moody's 24,000+ news sources for integration in
  name: Moody's NewsEdge API
  slug: newsedge-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The Audit API from Moody's — 2 operation(s) for audit.
  name: Moody's Audit API
  phrasing_intents:
  - id: Audit_AuditProjectAsync
    intent: List audit records for a project
    question: What changes were made to a Scenario Studio project?
  - id: Audit_AuditSizeAsync
    intent: Count audit records for a project
    question: How many audit records exist for a project?
  phrasing_ops: 2
  slug: moodys-audit-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The DataSeries API from Moody's — 3 operation(s) for dataseries.
  name: Moody's Data Series API
  phrasing_intents:
  - id: DataSeries_GetBulkSeriesDataAsync
    intent: Get many series or expressions at once
    question: How do I pull several series and expressions from Scenario Studio in one call?
  - id: DataSeries_GetBulkSeriesDataPostAsync
    intent: Get data for several series or expressions
    question: How do I get the values of several Scenario Studio series for a date range?
  - id: DataSeries_SaveLocalSeriesDataAsync
    intent: Save local series data for a scenario
    question: How do I save my own data for a variable in a scenario?
  - id: DataSeries_ClearLocalAddFactorsAsync
    intent: Clear add factors on claimed series
    question: How do I clear the add factors on series I claimed in a scenario?
  phrasing_ops: 4
  slug: moodys-dataseries-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The Interpolation API from Moody's — 1 operation(s) for interpolation.
  name: Moody's Interpolation API
  phrasing_intents:
  - id: Interpolation_GetInterpolationAsync
    intent: Interpolate annual data to quarterly
    question: How do I turn my annual data series into quarterly values?
  phrasing_ops: 1
  slug: moodys-interpolation-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The Order API from Moody's — 2 operation(s) for order.
  name: Moody's Order API
  phrasing_intents:
  - id: Order_GetOrderAsync
    intent: Get an order in a Scenario Studio project
    question: What is the status of an order in my Scenario Studio project?
  - id: Order_GetProjectBuildOrderAsync
    intent: Check a Scenario Studio project build
    question: Has my Scenario Studio project finished building?
  phrasing_ops: 2
  slug: moodys-order-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The Project API from Moody's — 17 operation(s) for project.
  name: Moody's Project API
  phrasing_intents:
  - id: Project_GetListAsync
    intent: List my Scenario Studio projects
    question: Which Scenario Studio projects do I have access to?
  - id: Project_GetProjectAsync
    intent: Get a Scenario Studio project
    question: What are the details of one Scenario Studio project?
  - id: Project_DeleteAsync
    intent: Delete a Scenario Studio project
    question: How do I delete a Scenario Studio project?
  - id: Project_BuildAsync
    intent: Build a Scenario Studio project
    question: How do I kick off a build of a Scenario Studio project?
  - id: Project_GetCheckpointsAsync
    intent: List checkpoints for a scenario
    question: What checkpoints exist for a scenario in my project?
  - id: Project_UpsertContributorsAsync
    intent: Add contributors to a project
    question: How do I add an admin or editor to a Scenario Studio project?
  - id: Project_GeoListAsync
    intent: List geographies in a project
    question: Which geographies are in my Scenario Studio project?
  - id: Project_GetScenariosAsync
    intent: List scenarios in a project
    question: What scenarios are in my Scenario Studio project?
  phrasing_ops: 18
  slug: moodys-project-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The Scenario API from Moody's — 7 operation(s) for scenario.
  name: Moody's Scenario API
  phrasing_intents:
  - id: Scenario_GetAsync
    intent: Get a scenario's details
    question: What are the settings of a particular scenario in Scenario Studio?
  - id: Scenario_EditOptionsAsync
    intent: Update a scenario's options
    question: How do I change the forecast or history dates on a scenario?
  - id: Series_CreateCheckpointAsync
    intent: Create a checkpoint on a scenario
    question: How do I save a point-in-time copy of a scenario's series?
  - id: Scenario_RestoreCheckpoint
    intent: Restore a scenario from a checkpoint
    question: How do I roll a scenario back to an earlier checkpoint?
  - id: Scenario_SolveCentralAsync
    intent: Run a central solve on a scenario
    question: How do I solve a scenario on the central server?
  - id: Scenario_SolveLocalAsync
    intent: Run a local solve on a scenario
    question: How do I solve a scenario on my own computer?
  - id: Scenario_CreateTransferOrderAsync
    intent: Import series from another scenario
    question: How do I bring data from one scenario into another?
  - id: Scenario_ReendogenizeAsync
    intent: Re-endogenize a project
    question: How do I re-endogenize all scenarios in a project?
  phrasing_ops: 8
  slug: moodys-scenario-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The SeriesSearch API from Moody's — 2 operation(s) for seriessearch.
  name: Moody's Series Search API
  phrasing_intents:
  - id: SeriesSearch_GetCountAsync
    intent: Count series matching a search
    question: How many series match a search in Scenario Studio?
  - id: SeriesSearch_GetResultsAsync
    intent: List series matching a search
    question: Which series match a search in Scenario Studio?
  phrasing_ops: 2
  slug: moodys-seriessearch-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The Universe API from Moody's — 8 operation(s) for universe.
  name: Moody's Universe API
  phrasing_intents:
  - id: Universe_ScenariosListAsync
    intent: List base Moody's scenarios
    question: What base scenarios does Moody's offer?
  - id: Universe_GetScenarioAsync
    intent: Get a base scenario by ID
    question: Can I fetch one base scenario by its ID?
  - id: Universe_ScenarioDetailsAsync
    intent: Get full details of a base scenario
    question: Can I see the full details of a base scenario?
  - id: Universe_SearchBaseScenariosListAsync
    intent: Search base scenarios
    question: How do I search base scenarios by vintage?
  - id: Universe_SearchBaseScenariosListCountAsync
    intent: Count base scenarios matching a search
    question: How many base scenarios match my search terms?
  - id: Universe_ClientsListAsync
    intent: List permissionable clients
    question: Which clients can I permission in Scenario Studio?
  - id: Universe_SearchProjectScenariosListAsync
    intent: Search a client's scenarios
    question: Can I search a client's scenarios by vintage?
  - id: Universe_SearchProjectScenariosListCountAsync
    intent: Count a client's scenarios matching a search
    question: How many of a client's scenarios match my search?
  phrasing_ops: 8
  slug: moodys-universe-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The Vin API from Moody's — 1 operation(s) for vin.
  name: Moody's Vin API
  phrasing_intents:
  - id: Vin_VinLookup
    intent: Look up a vehicle's VIN
    question: Can I get a vehicle's VIN from its make, model and year?
  phrasing_ops: 1
  slug: moodys-vin-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The Frequency API from Moody's — 1 operation(s) for frequency.
  name: Moody's Frequency API
  phrasing_intents:
  - id: Frequency_Index
    intent: List data frequencies
    question: What frequencies are available for economic time series?
  phrasing_ops: 1
  slug: moodys-frequency-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The MultiSeries API from Moody's — 1 operation(s) for multiseries.
  name: Moody's Multi Series API
  phrasing_intents:
  - id: MultiSeries_Get
    intent: Get multi-series data
    question: Can I pull several series' data in one request?
  phrasing_ops: 1
  slug: moodys-multiseries-api
- baseURL: https://api.economy.com
  baseurl_source: declared
  description: The Vintage API from Moody's — 1 operation(s) for vintage.
  name: Moody's Vintage API
  phrasing_intents:
  - id: Vintage_Get
    intent: List vintages available for a series
    question: Which vintages exist for a given series code?
  phrasing_ops: 1
  slug: moodys-vintage-api
- baseURL: https://api.economy.com/data/v1
  baseurl_source: declared
  description: Operations for creating and managing collections of series requests
  name: Moody's Baskets API
  phrasing_intents:
  - id: Baskets_Get
    intent: List my saved data baskets
    question: Which saved baskets of series requests do I have?
  - id: Baskets_Create
    intent: Create a new data basket
    question: How do I save a collection of series requests as a basket?
  - id: Baskets_Delete
    intent: Delete several baskets at once
    question: Can I delete multiple baskets in one request?
  - id: getBasketsById
    intent: Get a basket by its ID
    question: Can I fetch a single basket using its ID?
  - id: Baskets_Edit
    intent: Update a basket's settings and series
    question: Can I edit an existing basket's settings and series in one call?
  - id: Baskets_GetContents
    intent: List the series in a basket
    question: Which series requests are in a basket?
  - id: Baskets_Download
    intent: Download a basket's output file
    question: How do I download the file generated from a basket?
  - id: Baskets_AddSeries
    intent: Add series to an existing basket
    question: Can I add more series to a basket I already have?
  phrasing_ops: 11
  slug: moodys-baskets-api
- baseURL: https://api.economy.com/data/v1
  baseurl_source: declared
  description: The File Types API from Moody's, for file types.
  name: Moody's File Types API
  phrasing_intents:
  - id: FileTypes_Get
    intent: List file types for an object type
    question: Which file types can I download for a given object type?
  phrasing_ops: 1
  slug: moodys-file-types-api
- baseURL: https://api.economy.com/autocycle/v1
  baseurl_source: declared
  description: The Forecast API from Moody's, for forecast.
  name: Moody's Forecast API
  phrasing_intents:
  - id: Forecast_ForecastBatch
    intent: Run a batch of loss forecasts
    question: How do I forecast loss rates for many assets at once?
  - id: Forecast_LookUpForecast
    intent: Look up a loss forecast for a scenario
    question: What loss forecast does a scenario return?
  phrasing_ops: 2
  slug: moodys-forecast-api
- baseURL: https://api.economy.com/data/v1
  baseurl_source: declared
  description: Service health monitoring
  name: Moody's Health API
  phrasing_intents:
  - id: checkHealth
    intent: Check the service health of Data Buffet
    question: Is the Data Buffet service up right now?
  phrasing_ops: 1
  slug: moodys-health-api
- baseURL: https://api.economy.com/autocycle/v1
  baseurl_source: declared
  description: The Health Check API from Moody's, for health check.
  name: Moody's Health Check API
  phrasing_intents:
  - id: HealthCheck_HealthCheck
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: moodys-health-check-api
- baseURL: https://api.economy.com/data/v1
  baseurl_source: declared
  description: Operations for managing data generation orders from baskets
  name: Moody's Orders API
  phrasing_intents:
  - id: Orders_OrderQueue
    intent: List my data generation orders
    question: Which data generation orders have I placed?
  - id: Orders_Execute
    intent: Create a data generation order from a basket
    question: How do I generate a file from a basket I already built?
  - id: Orders_Status
    intent: Check the status of an order
    question: Has my order finished processing yet?
  - id: Orders_DeleteOrder
    intent: Delete an order still in the queue
    question: Can I cancel an order before it starts processing?
  - id: downloadOrder
    intent: Download an order's output file
    question: How do I download the file produced by a completed order?
  phrasing_ops: 5
  slug: moodys-orders-api
- baseURL: https://api.economy.com/data/v1
  baseurl_source: declared
  description: Operations for searching available datasets and series
  name: Moody's Search API
  phrasing_intents:
  - id: Search_Get
    intent: Search available data series
    question: Which economic series are available in Data Buffet for a given keyword?
  phrasing_ops: 1
  slug: moodys-search-api
- baseURL: https://api.economy.com/data/v1
  baseurl_source: declared
  description: Operations for retrieving individual and multi-series time series data
  name: Moody's Series API
  phrasing_intents:
  - id: Series_Get
    intent: Get one economic time series by mnemonic
    question: How do I pull a single economic or financial series by its mnemonic?
  - id: getMultiSeries
    intent: Get up to 25 time series at once
    question: Can I fetch several related economic indicators in one request?
  - id: Series_GetSeriesAsync
    intent: Get a series in a Scenario Studio scenario
    question: How do I read the definition of one series inside a Scenario Studio scenario?
  - id: Series_EditEquation
    intent: Edit a series' equation in a scenario
    question: How do I change the formula behind a series in a Scenario Studio scenario?
  - id: Series_ChangeLastHistorical
    intent: Change a series' last historical end point
    question: How do I extend a series' historical data end point?
  - id: Series_GetSharedownInfoAsync
    intent: Get sharedown info for a series
    question: Who is currently editing a series in a Scenario Studio scenario?
  - id: Series_CheckoutSharedownAsync
    intent: Check out a series for editing
    question: How do I claim a series so I can edit it in a Scenario Studio scenario?
  - id: Series_CheckIn
    intent: Release a series back to the scenario
    question: How do I release a series I was editing back to the scenario?
  phrasing_ops: 19
  slug: moodys-series-api
artifact_total: 141
collections:
- collection_type: postman
  name: Moody's Data Buffet Baskets API
  slug: postman-moodys-baskets-api
- collection_type: postman
  name: Moody's Data Buffet Baskets Health API
  slug: postman-moodys-health-api
- collection_type: postman
  name: Moody's Data Buffet Baskets Orders API
  slug: postman-moodys-orders-api
- collection_type: postman
  name: Moody's Data Buffet Baskets Reference API
  slug: postman-moodys-reference-api
- collection_type: postman
  name: Moody's Data Buffet Baskets Search API
  slug: postman-moodys-search-api
- collection_type: postman
  name: Moody's Data Buffet Baskets Series API
  slug: postman-moodys-series-api
- collection_type: open
  name: Moody's Analytics AutoCycle API
  slug: open-moodys-autocycle-api-swagger
- collection_type: open
  name: Moody's Data Buffet Baskets API
  slug: open-moodys-baskets-api
- collection_type: open
  name: Moody's Data Buffet API
  slug: open-moodys-data-buffet-api
- collection_type: open
  name: Moody's Data Buffet Baskets Health API
  slug: open-moodys-health-api
- collection_type: open
  name: Moody's Analytics Muni Loss Forecast API
  slug: open-moodys-municipal-api-swagger
- collection_type: open
  name: Moody's Data Buffet Baskets Orders API
  slug: open-moodys-orders-api
- collection_type: open
  name: Moody's Data Buffet Baskets Reference API
  slug: open-moodys-reference-api
- collection_type: open
  name: Scenario Studio Api
  slug: open-moodys-scenario-studio-api-swagger
- collection_type: open
  name: Moody's Data Buffet Baskets Search API
  slug: open-moodys-search-api
- collection_type: open
  name: Moody's Data Buffet Baskets Series API
  slug: open-moodys-series-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.moodys.com
- group: design
  href: https://artifacts.apis.io/moodys/rules/moodys-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/moodys-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/moodys/rules/moodys-rules.yml
  title: ''
  type: Spectral
  url: rules/moodys-rules.yml
- group: design
  href: https://artifacts.apis.io/moodys/rules/moodys-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/moodys-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/moodys/json-ld/moodys-data-buffet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moodys-data-buffet-context.jsonld
- group: design
  href: https://artifacts.apis.io/moodys/vocabulary/moodys-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moodys-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/moodys/hosts/moodys-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moodys-hosts.yml
- group: other
  href: https://artifacts.apis.io/moodys/vendors/moodys-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moodys-vendors.yml
- group: other
  href: https://artifacts.apis.io/moodys/capabilities/moodys-capability-edges.yml
  title: Moody's Business Capability Map
  type: X-CapabilityMap
  url: capabilities/moodys-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/moodys/plans/moodys-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moodys-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moodys/rate-limits/moodys-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moodys-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moodys/finops/moodys-finops.yml
  title: ''
  type: FinOps
  url: finops/moodys-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/moodys/overview
- group: agent
  href: https://artifacts.apis.io/moodys/agentic-access/moodys-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moodys-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moodys/security/moodys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moodys-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moodys/authentication/moodys-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moodys-authentication.yml
- group: build
  href: https://artifacts.apis.io/moodys/packages/moodys-packages.yml
  title: ''
  type: Packages
  url: packages/moodys-packages.yml
- group: build
  href: https://artifacts.apis.io/moodys/packages/moodys-packages.yml
  title: ''
  type: SDKs
  url: packages/moodys-packages.yml
- group: build
  href: https://artifacts.apis.io/moodys/cli/moodys-cli.yml
  title: ''
  type: CLI
  url: cli/moodys-cli.yml
- group: agent
  href: https://artifacts.apis.io/moodys/well-known/moodys-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moodys-well-known.yml
- group: agent
  href: https://artifacts.apis.io/moodys/mcp/moodys-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/moodys-mcp.yml
- group: design
  href: https://artifacts.apis.io/moodys/conformance/moodys-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moodys-conformance.yml
- group: design
  href: https://artifacts.apis.io/moodys/errors/moodys-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moodys-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moodys/lifecycle/moodys-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moodys-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/moodys/conventions/moodys-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moodys-conventions.yml
- group: design
  href: https://artifacts.apis.io/moodys/data-model/moodys-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moodys-data-model.yml
- group: start
  href: https://artifacts.apis.io/moodys/sandbox/moodys-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moodys-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/moodys/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.kompany.com/kycapi/docs/guides/guides/working-with-endpoints/working-with-webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moodys.com/termsofuseinfo.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moodys.com/privatepolicy.aspx
- group: start
  title: ''
  type: Portal
  url: https://www.kompany.com/
- group: commercial
  title: ''
  type: Plans
  url: https://www.kompany.com/kycapi/dashboard/plans
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kompany.com/kycapi/docs/quick-start
- group: start
  title: ''
  type: Console
  url: https://www.kompany.com/kycapi/console
- group: company
  title: ''
  type: Blog
  url: https://www.kompany.com/kycapi/community/developer-news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kompany.com/kycapi/docs/guides/guides/get-started
- group: start
  title: ''
  type: Sandbox
  url: https://www.kompany.com/kycapi/docs/guides/guides/get-started/sandbox-overview
- group: other
  title: ''
  type: UseCases
  url: https://www.kompany.com/kycapi/docs/guides/guides/use-cases
- group: other
  title: ''
  type: Resources
  url: https://www.kompany.com/kycapi/docs/resources
- group: build
  title: ''
  type: Integrations
  url: https://www.kompany.com/kycapi/connections
- group: operate
  title: ''
  type: StatusPage
  url: https://kycapi-status.kompany.com/
- group: start
  title: ''
  type: Portal
  url: https://hub.moodysanalytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hub.moodysanalytics.com/products
- group: start
  title: ''
  type: GettingStarted
  url: https://hub.moodysanalytics.com/gettingstarted
- group: operate
  title: ''
  type: Contact
  url: https://hub.moodysanalytics.com/contact
- group: start
  title: ''
  type: Portal
  url: https://developer.rms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.economy.com/products/tools/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moodysanalytics
- group: other
  title: ''
  type: Resources
  url: https://www.rms.com/developer-resources
- group: commercial
  href: https://artifacts.apis.io/moodys/terms/moodys-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moodys-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moodys/privacy/moodys-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moodys-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moodys/eligibility/moodys-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moodys-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moodys/ai-preferences/moodys-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moodys-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moodys/data-license/moodys-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moodys-data-license.yml
created: '2024-09-25T00:00:00.000Z'
description: Moody's provides a comprehensive suite of APIs spanning KYC compliance, economic data and forecasting, credit risk analytics, insurance and catastrophe modeling, climate risk, commercial real estate, and news aggregation. With evolving regulatory pressures and increasingly complex risk landscapes, Moody's technology, data, and analytical capabilities power industry-leading solutions across financial services, insurance, and risk management.
examples:
- key_count: 3
  name: Moody's Data Buffet Access Token Example
  slug: moodys-data-buffet-access-token-example
- key_count: 3
  name: Moody's Data Buffet Basket Create Example
  slug: moodys-data-buffet-basket-create-example
- key_count: 6
  name: Moody's Data Buffet Basket Example
  slug: moodys-data-buffet-basket-example
- key_count: 3
  name: Moody's Data Buffet Error Example
  slug: moodys-data-buffet-error-example
- key_count: 4
  name: Moody's Data Buffet File Type Example
  slug: moodys-data-buffet-file-type-example
- key_count: 3
  name: Moody's Data Buffet Frequency Info Example
  slug: moodys-data-buffet-frequency-info-example
- key_count: 3
  name: Moody's Data Buffet Health Status Example
  slug: moodys-data-buffet-health-status-example
- key_count: 1
  name: Moody's Data Buffet Multi Series Request Example
  slug: moodys-data-buffet-multi-series-request-example
- key_count: 1
  name: Moody's Data Buffet Multi Series Response Example
  slug: moodys-data-buffet-multi-series-response-example
- key_count: 3
  name: Moody's Data Buffet Observation Example
  slug: moodys-data-buffet-observation-example
- key_count: 2
  name: Moody's Data Buffet Order Create Example
  slug: moodys-data-buffet-order-create-example
- key_count: 8
  name: Moody's Data Buffet Order Example
  slug: moodys-data-buffet-order-example
- key_count: 4
  name: Moody's Data Buffet Search Results Example
  slug: moodys-data-buffet-search-results-example
- key_count: 6
  name: Moody's Data Buffet Series Request Example
  slug: moodys-data-buffet-series-request-example
- key_count: 13
  name: Moody's Data Buffet Series Response Example
  slug: moodys-data-buffet-series-response-example
- key_count: 9
  name: Moody's Data Buffet Series Summary Example
  slug: moodys-data-buffet-series-summary-example
- key_count: 2
  name: Moody's Data Buffet Vintage Example
  slug: moodys-data-buffet-vintage-example
features:
- 'Moody''s: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- Moody's Analytics APIs (Ratings, Risk, Economics) are enterprise data subscriptions priced per data product.
finops:
- has_sources: true
  method: derived
  name: Moody's Finops
  primary_unit: user
  service_category: ''
  slug: moodys-finops
  template: false
image: /assets/icons/moodys.png
integrations:
- description: Integration with the Orbis database covering 400 million companies for credit risk analysis.
  name: Orbis Database
- description: Platform integration for catastrophe modeling, underwriting, and reinsurance workflows.
  name: Intelligent Risk Platform
- description: Integration with 24,000+ news sources for real-time media monitoring and sentiment analysis.
  name: News Sources
json_schemas:
- name: AliasedScenario
  property_count: 29
  slug: moodys-aliased-scenario
- name: ApiResponse_IEnumerable_Series
  property_count: 2
  slug: moodys-api-response-ienumerable-series
- name: CheckpointPayload
  property_count: 1
  slug: moodys-checkpoint-payload
- name: Contributor
  property_count: 11
  slug: moodys-contributor
- name: AccessToken
  property_count: 3
  slug: moodys-data-buffet-access-token
- name: BasketCreate
  property_count: 3
  slug: moodys-data-buffet-basket-create
- name: Basket
  property_count: 6
  slug: moodys-data-buffet-basket
- name: Error
  property_count: 3
  slug: moodys-data-buffet-error
- name: FileType
  property_count: 4
  slug: moodys-data-buffet-file-type
- name: FrequencyInfo
  property_count: 3
  slug: moodys-data-buffet-frequency-info
- name: HealthStatus
  property_count: 3
  slug: moodys-data-buffet-health-status
- name: MultiSeriesRequest
  property_count: 1
  slug: moodys-data-buffet-multi-series-request
- name: MultiSeriesResponse
  property_count: 1
  slug: moodys-data-buffet-multi-series-response
- name: Observation
  property_count: 3
  slug: moodys-data-buffet-observation
- name: OrderCreate
  property_count: 2
  slug: moodys-data-buffet-order-create
- name: Order
  property_count: 8
  slug: moodys-data-buffet-order
- name: SearchResults
  property_count: 4
  slug: moodys-data-buffet-search-results
- name: SeriesRequest
  property_count: 6
  slug: moodys-data-buffet-series-request
- name: SeriesResponse
  property_count: 13
  slug: moodys-data-buffet-series-response
- name: SeriesSummary
  property_count: 9
  slug: moodys-data-buffet-series-summary
- name: Vintage
  property_count: 2
  slug: moodys-data-buffet-vintage
- name: FileType
  property_count: 3
  slug: moodys-file-type
- name: FrequencyInfo
  property_count: 2
  slug: moodys-frequency-info
- name: InterpolationPayload
  property_count: 6
  slug: moodys-interpolation-payload
- name: MuniInfo
  property_count: 12
  slug: moodys-muni-info
- name: ProjectInfo
  property_count: 20
  slug: moodys-project-info
- name: ScenarioInfo
  property_count: 26
  slug: moodys-scenario-info
- name: ScenarioSearchOptions
  property_count: 4
  slug: moodys-scenario-search-options
- name: ScenarioTransferOptions
  property_count: 2
  slug: moodys-scenario-transfer-options
- name: SeriesSave
  property_count: 11
  slug: moodys-series-save
- name: SeriesSearchOptions
  property_count: 14
  slug: moodys-series-search-options
- name: SeriesVintage
  property_count: 5
  slug: moodys-series-vintage
- name: SolvePayload
  property_count: 1
  slug: moodys-solve-payload
- name: Moody's Analytics Time Series
  property_count: 17
  slug: moodys-time-series
json_structures:
- name: Moody's Data Buffet Access Token Structure
  property_count: 3
  slug: moodys-data-buffet-access-token-structure
- name: Moody's Data Buffet Basket Create Structure
  property_count: 3
  slug: moodys-data-buffet-basket-create-structure
- name: Moody's Data Buffet Basket Structure
  property_count: 6
  slug: moodys-data-buffet-basket-structure
- name: Moody's Data Buffet Error Structure
  property_count: 3
  slug: moodys-data-buffet-error-structure
- name: Moody's Data Buffet File Type Structure
  property_count: 4
  slug: moodys-data-buffet-file-type-structure
- name: Moody's Data Buffet Frequency Info Structure
  property_count: 3
  slug: moodys-data-buffet-frequency-info-structure
- name: Moody's Data Buffet Health Status Structure
  property_count: 3
  slug: moodys-data-buffet-health-status-structure
- name: Moody's Data Buffet Multi Series Request Structure
  property_count: 1
  slug: moodys-data-buffet-multi-series-request-structure
- name: Moody's Data Buffet Multi Series Response Structure
  property_count: 1
  slug: moodys-data-buffet-multi-series-response-structure
- name: Moody's Data Buffet Observation Structure
  property_count: 3
  slug: moodys-data-buffet-observation-structure
- name: Moody's Data Buffet Order Create Structure
  property_count: 2
  slug: moodys-data-buffet-order-create-structure
- name: Moody's Data Buffet Order Structure
  property_count: 8
  slug: moodys-data-buffet-order-structure
- name: Moody's Data Buffet Search Results Structure
  property_count: 4
  slug: moodys-data-buffet-search-results-structure
- name: Moody's Data Buffet Series Request Structure
  property_count: 6
  slug: moodys-data-buffet-series-request-structure
- name: Moody's Data Buffet Series Response Structure
  property_count: 13
  slug: moodys-data-buffet-series-response-structure
- name: Moody's Data Buffet Series Summary Structure
  property_count: 9
  slug: moodys-data-buffet-series-summary-structure
- name: Moody's Data Buffet Vintage Structure
  property_count: 2
  slug: moodys-data-buffet-vintage-structure
jsonld:
- class_count: 0
  name: Moodys Context
  property_count: 6
  slug: moodys-context
- class_count: 0
  name: Moodys Data Buffet Context
  property_count: 0
  slug: moodys-data-buffet-context
layout: provider
modified: '2026-07-25'
name: Moody's
nav: Providers
network: true
overview: 'Moody''s publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Data Buffet API, Audit API, Data Series API, and 28 more. Tagged areas include Climate Risk, Compliance, Credit Risk, Economic Data, and Entity Verification.


  The Moody''s catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Moody''s'' developer surface includes authentication, CLI, sandbox, developer portal, getting-started guide, developer console, engineering blog, and 48 more developer resources.'
plans:
- name: Moody's Plans Pricing
  plan_count: 5
  slug: moodys-plans-pricing
- name: Moody's Price Estimates
  plan_count: 0
  slug: moodys-price-estimates
press:
- date: ''
  title: Responsible AI Principles at Moody's
  url: https://www.moodys.com/web/en/us/innovation/ai-principles.html
- date: ''
  title: Artificial intelligence insights
  url: https://www.moodys.com/web/en/us/insights/ai.html
- date: ''
  title: Moody's AI Principles
  url: https://www.moodys.com/web/en/us/about-us/trust-center/ai-principles.html
- date: ''
  title: Artificial intelligence on trial
  url: https://www.moodys.com/web/en/us/insights/insurance/artificial-intelligence-on-trial.html
- date: ''
  title: Moody's Advances Decision-Grade Credit Intelligence ...
  url: https://www.businesswire.com/news/home/20260421137955/en/Moodys-Advances-Decision-Grade-Credit-Intelligence-Across-Enterprise-AI-Workflows-Powered-by-Microsoft-365-Copilot
random_paper: 27
rate_limits:
- limit_count: 1
  name: Moody's Rate Limits
  slug: moodys-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Moody's — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: moodys-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Moody's API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 9
  slug: moodys-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Moody's API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 8
  slug: moodys-spectral-rules
scopes:
- name: Moody's Scopes
  scope_count: 0
  slug: moodys-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 16.6
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.47
  coverage:
    artifact_dirs: 49
    catalog_earned: 80.0
    catalog_earned_first_party: 12.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.5
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 53.5
    developer_ergonomics: 77.3
    discoverability: 71.4
    operational_transparency: 31.0
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moodys/moodys-2026-06-20T185751.png
security:
- kind: authentication
  name: Moody's Authentication
  slug: moodys-authentication
  summary_line: oauth2 · 4 schemes
- kind: domain-security
  name: Moody's Domain Security
  slug: moodys-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: run-a-data-buffet-basket-and-download-the-output
  slug: moodys-basket-order-download
  url: https://artifacts.apis.io/moodys/skills/moodys-basket-order-download.md
- name: discover-data-buffet-series-and-metadata
  slug: moodys-discover-series
  url: https://artifacts.apis.io/moodys/skills/moodys-discover-series.md
- name: retrieve-moody-s-economic-time-series
  slug: moodys-retrieve-time-series
  url: https://artifacts.apis.io/moodys/skills/moodys-retrieve-time-series.md
slug: moodys
tags:
- Climate Risk
- Compliance
- Credit Risk
- Economic Data
- Entity Verification
- Financial Analytics
- Insurance
- KYC
- Risk Management
- Screening
use_cases:
- description: Evaluate counterparty credit risk using EDF-X probability of default and loss given default models.
  name: Credit Risk Assessment
- description: Generate stress scenarios for DFAST, CCAR, and EBA regulatory compliance testing.
  name: Regulatory Stress Testing
- description: Automate financial spreading and credit analysis workflows for commercial loan underwriting.
  name: Commercial Lending
- description: Model insurance portfolio risk exposure using catastrophe models and location intelligence.
  name: Catastrophe Modeling
website: https://www.moodys.com
---
