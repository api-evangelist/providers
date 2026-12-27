---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Refinitiv Eikon Agentic Access
  operation_count: 28
  slug: refinitiv-eikon-agentic-access
  summary_line: 28 operations · 8 acting
api_count: 3
apis:
- description: Python and R library that allows programmatic access to Refinitiv Eikon data. Provides access to instrument pricing, fundamentals, estimates, time series, news, and symbology. Requires the Eikon or LS
  name: Eikon Data API
  slug: eikon-data-api
- description: SDK for building intelligent, compliant messaging bots within the LSEG Messenger platform. Enables sending, receiving, and replying to messages in one-to-one and group chat contexts with full OAuth 2.
  name: LSEG Messenger Bot SDK
  slug: lseg-messenger-bot-sdk
- description: API allowing external applications to connect with and pass information into LSEG Messenger. Requires user interaction and enables integration of third-party applications alongside the messenger for c
  name: Messenger Side by Side API
  slug: messenger-side-by-side-api
- description: Python library providing uniform, ease-of-use interfaces for accessing the breadth and depth of financial data and services on the LSEG Data Platform. Returns data as Pandas DataFrames and supports bo
  name: Refinitiv Data Library for Python
  slug: refinitiv-data-library-for-python
- description: TypeScript and JavaScript library providing ease-of-use interfaces for accessing financial data and services on the Refinitiv Data Platform. Supports both streaming and non-streaming data services for
  name: Refinitiv Data Library for TypeScript
  slug: refinitiv-data-library-for-typescript
- description: '.NET library providing uniform interfaces for accessing the Refinitiv Data Platform. Supports streaming and non-streaming data services for C# and other .NET languages, rebranded as LSEG Data Library '
  name: Refinitiv Data Library for .NET
  slug: refinitiv-data-library-for-net
- description: API providing access to Datastream content, the world's leading time series database, via SOAP/XML and REST/JSON protocols. Enables strategists, economists, and research communities to access comprehe
  name: Datastream Web Service API
  slug: datastream-web-service-api
- baseURL: wss://api.refinitiv.com
  baseurl_source: declared
  description: Standards-based WebSocket API for real-time pricing streaming using JSON message formats. Connects to Real-Time Distribution Systems and Real-Time Optimized cloud solutions for data consumption, contr
  name: LSEG WebSocket API
  slug: lseg-websocket-api
- description: Java SDK encompassing the Enterprise Message API (EMA) and Enterprise Transport API (ETA) for building high-performance real-time data applications. Provides consumer, provider, and publisher features
  name: Real-Time Java SDK
  slug: real-time-java-sdk
- description: C and C++ SDK providing the Enterprise Message API (EMA) and Enterprise Transport API (ETA) for ultra-low-latency, high-throughput real-time data applications. The ETA foundation enables the highest p
  name: Real-Time C/C++ SDK
  slug: real-time-cc-sdk
- description: C# SDK providing the Enterprise Transport API (ETA) for building high-performance real-time data applications on .NET. Supports consuming, providing, and publishing real-time content using the Open Me
  name: Real-Time C# SDK
  slug: real-time-c-sdk
- description: Web API for integrating standalone desktop applications with Refinitiv Eikon to create dynamic custom workflows. Enables launching Eikon apps programmatically and exchanging context such as portfolios
  name: Eikon Side by Side Interoperability API
  slug: eikon-side-by-side-interoperability-api
- description: 'API enabling interoperability and context passing between LSEG Workspace Web and external web applications within the same browser instance. Supports authentication, metadata exchange, and navigation '
  name: Workspace Web Side by Side API
  slug: workspace-web-side-by-side-api
- description: End-to-end financial application development kit for designing GUI applications, powering them with market data, and integrating workflow logic into LSEG Workspace. Provides UI components, data integr
  name: Workspace SDK
  slug: workspace-sdk
- description: REST API providing programmatic access to the DataScope Select platform for extracting global prices, corporate actions, reference data, historical data, cross-reference data, and entity data. Support
  name: LSEG DataScope Select REST API
  slug: lseg-datascope-select-rest-api
- description: REST API providing programmatic access to historical tick-level market data through the DataScope Select platform. Supports on-demand and scheduled extractions of tick data, intraday bars, and end-of-
  name: LSEG Tick History REST API
  slug: lseg-tick-history-rest-api
- description: RESTful API for searching and discovering organizations, equity instruments, and equity quotes using PermID identifiers. Supports searching by name, ticker, RIC, LEI, and other standard identifiers ac
  name: PermID Entity Search API
  slug: permid-entity-search-api
- description: RESTful API for matching unstructured entity records to PermID identifiers. Enables concordance by mapping external entity data to LSEG permanent identifiers for organizations and instruments.
  name: PermID Record Matching API
  slug: permid-record-matching-api
- description: RESTful API for extracting entities, topics, and metadata from unstructured text content. Identifies organizations, people, instruments, and other financial entities within documents using natural lan
  name: Intelligent Tagging API
  slug: intelligent-tagging-api
- description: Web services API integrating financial market data, news, and analytics into websites, trading platforms, advisory portals, and mobile applications. Delivers pricing, news, fundamental data, consensus
  name: Refinitiv Knowledge Direct API
  slug: refinitiv-knowledge-direct-api
- description: Discovery Symbology API for concordance, navigation, and discovery of financial content. Enables mapping from external identifiers to LSEG PermIDs and navigating between a wide range of identifier typ
  name: Symbology API
  slug: symbology-api
- description: API enabling search across organizations, instruments, quotes, and economic indicators on the Refinitiv Data Platform. Part of the Search Light family of APIs for wealth management applications.
  name: Search API
  slug: search-api
- description: API built on the Refinitiv Data Platform providing streamlined access to real-time and historical sell-side research reports. Serves as the aggregate delivery system for providing buy-side institution
  name: Research API
  slug: research-api
- description: API providing access to financial news content for wealth management applications. Delivers real-time and historical news from Reuters and other sources through the Refinitiv Data Platform.
  name: News API for Wealth
  slug: news-api-for-wealth
- description: API providing access to Lipper fund data for wealth management applications. Delivers fund performance, classifications, ratings, and other mutual fund data through the Refinitiv Data Platform.
  name: Funds API for Wealth
  slug: funds-api-for-wealth
- description: API providing access to consensus estimates data for wealth management applications. Delivers analyst estimates, recommendations, and forecasts through the Refinitiv Data Platform.
  name: Estimates API for Wealth
  slug: estimates-api-for-wealth
- description: API providing access to institutional and fund ownership data for wealth management applications. Delivers ownership holdings, stakes, and shareholder information through the Refinitiv Data Platform.
  name: Ownership API for Wealth
  slug: ownership-api-for-wealth
- description: API providing access to regulatory filings data through the Refinitiv Data Platform. Delivers SEC filings, annual reports, and other regulatory documents for financial analysis and compliance workflow
  name: Filings API
  slug: filings-api
- description: Workflow-based REST/JSON API for screening entities against the World-Check risk intelligence database. Supports due diligence in the fight against financial crime, bribery, and corruption by enabling
  name: World-Check One API
  slug: world-check-one-api
- description: Cloud-native, stateless screening API purpose-built for real-time, low-latency screening of individuals and entities in modern payment workflows. Screens against World-Check risk intelligence data and
  name: World-Check Verify API
  slug: world-check-verify-api
- description: Web SDK for building custom applications using HTML5 and JavaScript within the Eikon App Studio environment. Provides access to Eikon JavaScript libraries, UI controls, and data APIs for creating embe
  name: App Studio Web SDK
  slug: app-studio-web-sdk
- description: COM APIs for integrating Refinitiv Eikon data into Microsoft Office applications. Provides access to real-time market data, news, fundamental data, and analytics through Visual Basic for Applications,
  name: Eikon COM APIs for Microsoft Office
  slug: eikon-com-apis-for-microsoft-office
- description: .NET APIs for building custom standalone applications that access Refinitiv Eikon data including real-time market data, news, fundamentals, and time series. Requires the Eikon application running with
  name: Eikon .NET APIs
  slug: eikon-net-apis
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Environmental, Social, and Governance data and scores
  name: Refinitiv Eikon ESG API
  phrasing_intents:
  - id: getEsgScoresFull
    intent: Get full ESG scores for instruments
    question: What ESG pillar and category scores does each company have?
  - id: getEsgMeasuresFull
    intent: Get detailed ESG measures for instruments
    question: What raw ESG metrics underlie the scores for each company?
  phrasing_ops: 2
  slug: refinitiv-eikon-esg-api
- baseURL: https://selectapi.datascope.refinitiv.com/RestApi/v1
  baseurl_source: contract
  description: On-demand and managed data extractions
  name: Refinitiv Eikon Extractions API
  phrasing_intents:
  - id: extractRaw
    intent: Run an on-demand raw extraction
    question: How do I pull end-of-day prices for a list of instruments right now?
  - id: extractWithNotes
    intent: Run an extraction with processing notes
    question: Can I get both the extracted data and notes about which fields failed?
  - id: listExtractedFiles
    intent: List completed extraction files
    question: Which extraction files have finished and are ready to download?
  - id: downloadExtractedFile
    intent: Download an extraction file
    question: How do I download the raw data from one finished extraction?
  phrasing_ops: 4
  slug: refinitiv-eikon-extractions-api
- baseURL: https://selectapi.datascope.refinitiv.com/RestApi/v1
  baseurl_source: contract
  description: Extracted file management and download
  name: Refinitiv Eikon Files API
  phrasing_intents:
  - id: listExtractedFiles
    intent: List tick history extraction files
    question: Which tick history files have been extracted?
  - id: downloadExtractedFile
    intent: Download a tick history file
    question: How do I download the raw tick data file from an extraction?
  phrasing_ops: 2
  slug: refinitiv-eikon-files-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Historical price data including interday and intraday summaries
  name: Refinitiv Eikon Historical Pricing API
  phrasing_intents:
  - id: getInterdaySummaries
    intent: Get daily interday summary prices
    question: What were the daily open, high, low and close prices for a stock?
  - id: getIntradaySummaries
    intent: Get intraday summary prices
    question: What were the minute-by-minute intraday prices for a stock?
  phrasing_ops: 2
  slug: refinitiv-eikon-historical-pricing-api
- baseURL: https://selectapi.datascope.refinitiv.com/RestApi/v1
  baseurl_source: contract
  description: Management of instrument lists for extractions
  name: Refinitiv Eikon Instrument Lists API
  phrasing_intents:
  - id: listInstrumentLists
    intent: List my instrument lists
    question: Which instrument lists have I saved for extractions?
  - id: createInstrumentList
    intent: Create an instrument list
    question: How do I save a set of instruments as a list for extractions?
  phrasing_ops: 2
  slug: refinitiv-eikon-instrument-lists-api
- baseURL: https://selectapi.datascope.refinitiv.com/RestApi/v1
  baseurl_source: contract
  description: Extraction job management and status monitoring
  name: Refinitiv Eikon Jobs API
  phrasing_intents:
  - id: getExtractionNote
    intent: Read the processing notes of a completed extraction
    question: What issues did instrument validation report for a completed tick extraction?
  - id: listJobs
    intent: List extraction jobs and their statuses
    question: Which tick extractions are still running or failed?
  - id: getJobStatus
    intent: Get the status of one extraction job
    question: Has a specific tick extraction finished yet?
  - id: cancelJob
    intent: Cancel a running extraction job
    question: Can I stop a tick extraction that hasn't completed?
  phrasing_ops: 4
  slug: refinitiv-eikon-jobs-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Financial news headlines and stories from Reuters and other sources
  name: Refinitiv Eikon News API
  phrasing_intents:
  - id: getNewsHeadlines
    intent: Search financial news headlines
    question: What financial headlines match a keyword search?
  - id: getNewsStory
    intent: Read a full news story
    question: How do I read the full text of a news story?
  phrasing_ops: 2
  slug: refinitiv-eikon-news-api
- baseURL: https://selectapi.datascope.refinitiv.com/RestApi/v1
  baseurl_source: contract
  description: Immediate tick data extraction requests
  name: Refinitiv Eikon On-Demand Extractions API
  phrasing_intents:
  - id: extractTickHistoryRaw
    intent: Extract tick history data
    question: How do I pull tick history for a stock over a date range?
  phrasing_ops: 1
  slug: refinitiv-eikon-on-demand-extractions-api
- baseURL: https://selectapi.datascope.refinitiv.com/RestApi/v1
  baseurl_source: contract
  description: Configuration of extraction report templates
  name: Refinitiv Eikon Report Templates API
  phrasing_intents:
  - id: listReportTemplates
    intent: List my report templates
    question: Which report templates have I saved for extractions?
  phrasing_ops: 1
  slug: refinitiv-eikon-report-templates-api
- baseURL: https://selectapi.datascope.refinitiv.com/RestApi/v1
  baseurl_source: contract
  description: Scheduled extraction management
  name: Refinitiv Eikon Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List my extraction schedules
    question: Which extractions does my user account have scheduled?
  - id: createSchedule
    intent: Schedule an automatic extraction
    question: How do I get a report sent to me automatically every day?
  phrasing_ops: 2
  slug: refinitiv-eikon-schedules-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Snapshot and streaming price data for financial instruments
  name: Refinitiv Eikon Streaming Pricing API
  phrasing_intents:
  - id: getPricingSnapshots
    intent: Get latest snapshot pricing for instruments
    question: How do I get the latest price snapshot for a list of RICs?
  phrasing_ops: 1
  slug: refinitiv-eikon-streaming-pricing-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Instrument identifier concordance and navigation
  name: Refinitiv Eikon Symbology API
  phrasing_intents:
  - id: lookupSymbology
    intent: Map instrument identifiers across types
    question: How do I turn a ticker into a PermID or RIC?
  phrasing_ops: 1
  slug: refinitiv-eikon-symbology-api
- baseURL: https://selectapi.datascope.refinitiv.com/RestApi/v1
  baseurl_source: declared
  description: OAuth 2.0 token management for API access
  name: Refinitiv Eikon Authentication API
  phrasing_intents:
  - id: requestToken
    intent: Request a 24-hour session token
    question: How do I authenticate and get a session token for the Eikon API?
  - id: getAccessToken
    intent: Get an OAuth 2.0 access token
    question: How do I get a short-lived OAuth 2.0 access token for the Eikon Data Platform?
  phrasing_ops: 2
  slug: refinitiv-eikon-authentication-api
- baseURL: https://selectapi.datascope.refinitiv.com/RestApi/v1
  baseurl_source: declared
  description: Search across organizations, instruments, quotes, and indicators
  name: Refinitiv Eikon Search API
  phrasing_intents:
  - id: searchInstruments
    intent: Look up an instrument by identifier
    question: How do I find an instrument's RIC from its ticker symbol?
  - id: searchInstruments
    intent: Search instruments, organizations and indicators
    question: How do I find a company's ticker and exchange by name?
  phrasing_ops: 2
  slug: refinitiv-eikon-search-api
arazzos:
- description: Authenticate, run an on-demand DataScope Select extraction, list produced files, and download one.
  name: Refinitiv Eikon DataScope Extraction and Download
  slug: refinitiv-eikon-datascope-extraction-download-workflow
- description: Resolve an instrument by search, pull its full ESG scores, then drill into detailed ESG measures.
  name: Refinitiv Eikon Instrument ESG Profile
  slug: refinitiv-eikon-instrument-esg-profile-workflow
- description: Search news headlines for a query, then fetch the full story body for the most recent match.
  name: Refinitiv Eikon News Headline to Story
  slug: refinitiv-eikon-news-headline-to-story-workflow
- description: Search for an instrument by free text, then pull the latest pricing snapshot for the top match.
  name: Refinitiv Eikon Search to Pricing Snapshot
  slug: refinitiv-eikon-search-to-snapshot-workflow
- description: Resolve an external instrument identifier to a RIC, then pull its historical interday pricing summaries.
  name: Refinitiv Eikon Symbol to Time Series
  slug: refinitiv-eikon-symbol-to-timeseries-workflow
- description: Authenticate, submit a tick history extraction, check the job status, and download the result when complete.
  name: Refinitiv Eikon Tick History Extraction and Poll
  slug: refinitiv-eikon-tickhistory-extraction-poll-workflow
artifact_total: 152
asyncapis:
- description: Standards-based WebSocket API providing real-time streaming market data using JSON message formats following the Open Message Model (OMM). Connects to Refinitiv Real-Time Distribution Systems (RTDS) a
  name: LSEG (Refinitiv) Real-Time WebSocket API
  slug: refinitiv-eikon-asyncapi
collections:
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication API
  slug: postman-refinitiv-eikon-authentication-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication ESG API
  slug: postman-refinitiv-eikon-esg-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Extractions API
  slug: postman-refinitiv-eikon-extractions-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Files API
  slug: postman-refinitiv-eikon-files-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Historical Pricing API
  slug: postman-refinitiv-eikon-historical-pricing-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Instrument Lists API
  slug: postman-refinitiv-eikon-instrument-lists-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Jobs API
  slug: postman-refinitiv-eikon-jobs-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication News API
  slug: postman-refinitiv-eikon-news-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication On-Demand Extractions API
  slug: postman-refinitiv-eikon-on-demand-extractions-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Report Templates API
  slug: postman-refinitiv-eikon-report-templates-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Schedules API
  slug: postman-refinitiv-eikon-schedules-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Search API
  slug: postman-refinitiv-eikon-search-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Streaming Pricing API
  slug: postman-refinitiv-eikon-streaming-pricing-api
- collection_type: postman
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Symbology API
  slug: postman-refinitiv-eikon-symbology-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication API
  slug: open-refinitiv-eikon-authentication-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs
  slug: open-refinitiv-eikon-data-platform
- collection_type: open
  name: Refinitiv Eikon LSEG DataScope Select REST API
  slug: open-refinitiv-eikon-datascope-select
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication ESG API
  slug: open-refinitiv-eikon-esg-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Extractions API
  slug: open-refinitiv-eikon-extractions-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Files API
  slug: open-refinitiv-eikon-files-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Historical Pricing API
  slug: open-refinitiv-eikon-historical-pricing-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Instrument Lists API
  slug: open-refinitiv-eikon-instrument-lists-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Jobs API
  slug: open-refinitiv-eikon-jobs-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication News API
  slug: open-refinitiv-eikon-news-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication On-Demand Extractions API
  slug: open-refinitiv-eikon-on-demand-extractions-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Report Templates API
  slug: open-refinitiv-eikon-report-templates-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Schedules API
  slug: open-refinitiv-eikon-schedules-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Search API
  slug: open-refinitiv-eikon-search-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Streaming Pricing API
  slug: open-refinitiv-eikon-streaming-pricing-api
- collection_type: open
  name: Refinitiv Eikon Refinitiv Data Platform APIs Authentication Symbology API
  slug: open-refinitiv-eikon-symbology-api
- collection_type: open
  name: Refinitiv Eikon LSEG Tick History REST API
  slug: open-refinitiv-eikon-tick-history
common:
- group: start
  title: ''
  type: Login
  url: https://serviceinsight.lseg.com/signin
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/rules/refinitiv-eikon-rules.yml
  title: ''
  type: Spectral
  url: rules/refinitiv-eikon-rules.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/rules/refinitiv-eikon-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/refinitiv-eikon-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/rules/refinitiv-eikon-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/refinitiv-eikon-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/json-ld/refinitiv-eikon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/refinitiv-eikon-context.jsonld
- group: agent
  href: https://artifacts.apis.io/refinitiv-eikon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/data-model/refinitiv-eikon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/refinitiv-eikon-data-model.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/conventions/refinitiv-eikon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/refinitiv-eikon-conventions.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/errors/refinitiv-eikon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/refinitiv-eikon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/conformance/refinitiv-eikon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/refinitiv-eikon-conformance.yml
- group: other
  href: https://artifacts.apis.io/refinitiv-eikon/overlays/refinitiv-eikon-authentication-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/refinitiv-eikon-authentication-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/refinitiv-eikon/hosts/refinitiv-eikon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/refinitiv-eikon-hosts.yml
- group: other
  href: https://artifacts.apis.io/refinitiv-eikon/vendors/refinitiv-eikon-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/refinitiv-eikon-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/refinitiv-eikon/plans/refinitiv-eikon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/refinitiv-eikon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/refinitiv-eikon/rate-limits/refinitiv-eikon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/refinitiv-eikon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/refinitiv-eikon/finops/refinitiv-eikon-finops.yml
  title: ''
  type: FinOps
  url: finops/refinitiv-eikon-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/datastreamapi/DatastreamPy/issues
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/refinitiv-eikon/overview
- group: agent
  href: https://artifacts.apis.io/refinitiv-eikon/agentic-access/refinitiv-eikon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/refinitiv-eikon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/refinitiv-eikon/security/refinitiv-eikon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refinitiv-eikon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/refinitiv-eikon/authentication/refinitiv-eikon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/refinitiv-eikon-authentication.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/arazzo/refinitiv-eikon-datascope-extraction-download-workflow.yml
  title: Refinitiv Eikon DataScope Extraction and Download
  type: Arazzo
  url: arazzo/refinitiv-eikon-datascope-extraction-download-workflow.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/arazzo/refinitiv-eikon-instrument-esg-profile-workflow.yml
  title: Refinitiv Eikon Instrument ESG Profile
  type: Arazzo
  url: arazzo/refinitiv-eikon-instrument-esg-profile-workflow.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/arazzo/refinitiv-eikon-news-headline-to-story-workflow.yml
  title: Refinitiv Eikon News Headline to Story
  type: Arazzo
  url: arazzo/refinitiv-eikon-news-headline-to-story-workflow.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/arazzo/refinitiv-eikon-search-to-snapshot-workflow.yml
  title: Refinitiv Eikon Search to Pricing Snapshot
  type: Arazzo
  url: arazzo/refinitiv-eikon-search-to-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/arazzo/refinitiv-eikon-symbol-to-timeseries-workflow.yml
  title: Refinitiv Eikon Symbol to Time Series
  type: Arazzo
  url: arazzo/refinitiv-eikon-symbol-to-timeseries-workflow.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/arazzo/refinitiv-eikon-tickhistory-extraction-poll-workflow.yml
  title: Refinitiv Eikon Tick History Extraction and Poll
  type: Arazzo
  url: arazzo/refinitiv-eikon-tickhistory-extraction-poll-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/refinitiv-eikon
- group: start
  title: ''
  type: Portal
  url: https://developers.lseg.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lseg.com/en/api-catalog/refinitiv-data-platform/refinitiv-data-platform-apis/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lseg.com/en/api-catalog
- group: start
  title: ''
  type: Signup
  url: https://developers.lseg.com/en/register
- group: company
  title: ''
  type: Blog
  url: https://medium.com/lseg-developer-community
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/lseg-developer-community
- group: operate
  title: ''
  type: Community
  url: https://community.developers.refinitiv.com/
- group: operate
  title: ''
  type: Support
  url: https://my.refinitiv.com/content/mytr/en/helpandsupport.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.refinitiv.com/en/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.refinitiv.com/en/policies/privacy-statement
- group: operate
  title: ''
  type: StatusPage
  url: https://status.refinitiv.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LSEG-API-Samples
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Refinitiv/Real-Time-SDK
- group: build
  title: ''
  type: Developer Tools
  url: https://apidocs.refinitiv.com/Apps/ApiDocs
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.developers.refinitiv.com/discussions
- group: start
  title: ''
  type: Console
  url: https://my.refinitiv.com
- group: company
  title: ''
  type: Website
  url: https://www.lseg.com
- group: docs
  href: https://artifacts.apis.io/refinitiv-eikon/openapi/_original/refinitiv-eikon-data-platform-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/refinitiv-eikon-data-platform-openapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv-eikon/openapi/_original/refinitiv-eikon-datascope-select-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/refinitiv-eikon-datascope-select-openapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv-eikon/openapi/_original/refinitiv-eikon-tick-history-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/refinitiv-eikon-tick-history-openapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv-eikon/asyncapi/refinitiv-eikon-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/refinitiv-eikon-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv-eikon/json-schema/refinitiv-eikon-instrument-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-eikon-instrument-schema.json
- group: docs
  href: https://artifacts.apis.io/refinitiv-eikon/json-schema/refinitiv-eikon-esg-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-eikon-esg-schema.json
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/json-structure/refinitiv-eikon-data-platform-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/refinitiv-eikon-data-platform-structure.json
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/json-ld/refinitiv-eikon-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/refinitiv-eikon-context.jsonld
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/rules/refinitiv-eikon-rules.yml
  title: ''
  type: SpectralRules
  url: rules/refinitiv-eikon-rules.yml
- group: design
  href: https://artifacts.apis.io/refinitiv-eikon/vocabulary/refinitiv-eikon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/refinitiv-eikon-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/refinitiv-eikon/terms/refinitiv-eikon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/refinitiv-eikon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/refinitiv-eikon/privacy/refinitiv-eikon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/refinitiv-eikon-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/refinitiv-eikon/deprecation/refinitiv-eikon-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/refinitiv-eikon-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/refinitiv-eikon/eligibility/refinitiv-eikon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/refinitiv-eikon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv-eikon/ai-preferences/refinitiv-eikon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/refinitiv-eikon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/refinitiv-eikon/data-license/refinitiv-eikon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/refinitiv-eikon-data-license.yml
coverage:
  checked: '2026-12-22'
  detail: Documentation pages are HTML without a published OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://developers.lseg.com/en/api-catalog/eikon/eikon-data-api/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-01'
description: Refinitiv Eikon provides financial professionals with access to real-time market data, news, analytics, and trading capabilities. The Eikon Data API allows programmatic access to financial data including prices, fundamentals, reference data, and time series. Eikon was withdrawn from the LSEG product line on June 30, 2025, and has been succeeded by LSEG Workspace.
examples:
- key_count: 2
  name: Refinitiv Eikon Get Esg Scores Example
  slug: refinitiv-eikon-get-esg-scores-example
- key_count: 2
  name: Refinitiv Eikon Get Interday Pricing Example
  slug: refinitiv-eikon-get-interday-pricing-example
finops:
- has_sources: true
  method: generated
  name: Refinitiv Eikon Finops
  primary_unit: ''
  service_category: Market Data
  slug: refinitiv-eikon-finops
  template: false
image: https://www.refinitiv.com/content/dam/marketing/en_us/images/logos/refinitiv-logo.png
json_schemas:
- name: Error
  property_count: 1
  slug: refinitiv-eikon-error
- name: EsgMeasuresResponse
  property_count: 1
  slug: refinitiv-eikon-esg-measures-response
- name: Refinitiv Eikon ESG Score
  property_count: 9
  slug: refinitiv-eikon-esg
- name: EsgScoresResponse
  property_count: 1
  slug: refinitiv-eikon-esg-scores-response
- name: EsgMeasuresResponse
  property_count: 1
  slug: refinitiv-eikon-esgmeasuresresponse
- name: EsgScoresResponse
  property_count: 1
  slug: refinitiv-eikon-esgscoresresponse
- name: ExtractedFile
  property_count: 6
  slug: refinitiv-eikon-extracted-file
- name: ExtractedFile
  property_count: 6
  slug: refinitiv-eikon-extractedfile
- name: ExtractionJob
  property_count: 4
  slug: refinitiv-eikon-extraction-job
- name: ExtractionRequest
  property_count: 1
  slug: refinitiv-eikon-extraction-request
- name: ExtractionResponse
  property_count: 4
  slug: refinitiv-eikon-extraction-response
- name: ExtractionWithNotesResponse
  property_count: 3
  slug: refinitiv-eikon-extraction-with-notes-response
- name: ExtractionJob
  property_count: 4
  slug: refinitiv-eikon-extractionjob
- name: ExtractionRequest
  property_count: 1
  slug: refinitiv-eikon-extractionrequest
- name: ExtractionResponse
  property_count: 4
  slug: refinitiv-eikon-extractionresponse
- name: ExtractionWithNotesResponse
  property_count: 3
  slug: refinitiv-eikon-extractionwithnotesresponse
- name: HistoricalPricingResponse
  property_count: 1
  slug: refinitiv-eikon-historical-pricing-response
- name: HistoricalPricingResponse
  property_count: 1
  slug: refinitiv-eikon-historicalpricingresponse
- name: InstrumentList
  property_count: 3
  slug: refinitiv-eikon-instrument-list
- name: Refinitiv Eikon Financial Instrument
  property_count: 11
  slug: refinitiv-eikon-instrument
- name: InstrumentSearchResult
  property_count: 5
  slug: refinitiv-eikon-instrument-search-result
- name: InstrumentList
  property_count: 3
  slug: refinitiv-eikon-instrumentlist
- name: InstrumentSearchResult
  property_count: 5
  slug: refinitiv-eikon-instrumentsearchresult
- name: NewsHeadlinesResponse
  property_count: 2
  slug: refinitiv-eikon-news-headlines-response
- name: NewsStory
  property_count: 8
  slug: refinitiv-eikon-news-story
- name: NewsHeadline
  property_count: 5
  slug: refinitiv-eikon-newsheadline
- name: NewsHeadlinesResponse
  property_count: 2
  slug: refinitiv-eikon-newsheadlinesresponse
- name: NewsStory
  property_count: 8
  slug: refinitiv-eikon-newsstory
- name: PricingSnapshotResponse
  property_count: 1
  slug: refinitiv-eikon-pricing-snapshot-response
- name: PricingDataPoint
  property_count: 8
  slug: refinitiv-eikon-pricingdatapoint
- name: PricingSnapshotResponse
  property_count: 1
  slug: refinitiv-eikon-pricingsnapshotresponse
- name: ReportTemplate
  property_count: 4
  slug: refinitiv-eikon-report-template
- name: ReportTemplate
  property_count: 4
  slug: refinitiv-eikon-reporttemplate
- name: Schedule
  property_count: 5
  slug: refinitiv-eikon-schedule
- name: SearchRequest
  property_count: 7
  slug: refinitiv-eikon-search-request
- name: SearchResponse
  property_count: 2
  slug: refinitiv-eikon-search-response
- name: SearchRequest
  property_count: 7
  slug: refinitiv-eikon-searchrequest
- name: SearchResponse
  property_count: 2
  slug: refinitiv-eikon-searchresponse
- name: SymbologyLookupRequest
  property_count: 3
  slug: refinitiv-eikon-symbology-lookup-request
- name: SymbologyLookupResponse
  property_count: 1
  slug: refinitiv-eikon-symbology-lookup-response
- name: SymbologyLookupRequest
  property_count: 3
  slug: refinitiv-eikon-symbologylookuprequest
- name: SymbologyLookupResponse
  property_count: 1
  slug: refinitiv-eikon-symbologylookupresponse
- name: TickHistoryExtractionRequest
  property_count: 1
  slug: refinitiv-eikon-tick-history-extraction-request
- name: TickHistoryExtractionResponse
  property_count: 3
  slug: refinitiv-eikon-tick-history-extraction-response
- name: TickHistoryExtractionRequest
  property_count: 1
  slug: refinitiv-eikon-tickhistoryextractionrequest
- name: TickHistoryExtractionResponse
  property_count: 3
  slug: refinitiv-eikon-tickhistoryextractionresponse
- name: TokenResponse
  property_count: 5
  slug: refinitiv-eikon-token-response
- name: TokenResponse
  property_count: 5
  slug: refinitiv-eikon-tokenresponse
json_structures:
- name: Refinitiv Eikon Data Platform Structure
  property_count: 0
  slug: refinitiv-eikon-data-platform-structure
- name: Refinitiv Eikon Structure
  property_count: 0
  slug: refinitiv-eikon-structure
jsonld:
- class_count: 6
  name: Refinitiv Eikon Context
  property_count: 17
  slug: refinitiv-eikon-context
layout: provider
modified: '2026-05-29'
name: Refinitiv Eikon
nav: Providers
network: true
overview: 'Refinitiv Eikon publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including LSEG WebSocket API, ESG API, Extractions API, and 44 more. Tagged areas include Analytics, Financial Data, Financial News, Market Data, and Real-Time Data.


  The Refinitiv Eikon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Refinitiv Eikon''s developer surface includes authentication, developer portal, getting-started guide, documentation, signup flow, engineering blog, support, and 54 more developer resources.'
plans:
- name: Refinitiv Eikon Plans Pricing
  plan_count: 1
  slug: refinitiv-eikon-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Refinitiv Eikon Rate Limits
  slug: refinitiv-eikon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Refinitiv Eikon — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: refinitiv-eikon-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Refinitiv Eikon — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: refinitiv-eikon-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Refinitiv Eikon API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 6
  slug: refinitiv-eikon-rules
score:
  band: strong
  composite: 54.4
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
    base: 54.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.44
  coverage:
    artifact_dirs: 44
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 68.0
    developer_ergonomics: 58.7
    discoverability: 71.4
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/refinitiv-eikon/refinitiv-eikon-2026-06-20T192745.png
security:
- kind: authentication
  name: Refinitiv Eikon Authentication
  slug: refinitiv-eikon-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Refinitiv Eikon Domain Security
  slug: refinitiv-eikon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: refinitiv-eikon-authenticate
  slug: refinitiv-eikon-authenticate
  url: https://artifacts.apis.io/refinitiv-eikon/skills/refinitiv-eikon-authenticate.md
- name: refinitiv-eikon-extractions-download
  slug: refinitiv-eikon-extractions-download
  url: https://artifacts.apis.io/refinitiv-eikon/skills/refinitiv-eikon-extractions-download.md
- name: refinitiv-eikon-instrument-lists-workflow
  slug: refinitiv-eikon-instrument-lists-workflow
  url: https://artifacts.apis.io/refinitiv-eikon/skills/refinitiv-eikon-instrument-lists-workflow.md
- name: refinitiv-eikon-schedules-create-and-list
  slug: refinitiv-eikon-schedules-create-and-list
  url: https://artifacts.apis.io/refinitiv-eikon/skills/refinitiv-eikon-schedules-create-and-list.md
- name: refinitiv-eikon-search-instruments
  slug: refinitiv-eikon-search-instruments
  url: https://artifacts.apis.io/refinitiv-eikon/skills/refinitiv-eikon-search-instruments.md
slug: refinitiv-eikon
tags:
- Analytics
- Financial Data
- Financial News
- Market Data
- Real-Time Data
- Trading
- Real-Time
website: https://www.lseg.com
---
