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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Deutsche Börse Agentic Access
  operation_count: 96
  slug: deutsche-boerse-agentic-access
  summary_line: 96 operations · 7 acting
api_count: 13
apis:
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: Constructed historical order books for the T7 trading venues of Deutsche Börse Group (Eurex, Xetra) with nanosecond granularity, accessed over REST with bearer-token authentication.
  name: A7 Analytics Platform - Order Book API
  phrasing_intents:
  - id: getOrderbookT7
    intent: Get a T7 order book
    question: Can I pull the full order book for a listed security on a T7 market?
  - id: getOrderbookCME
    intent: Get CME order books for a time window
    question: Can I get the CME MDP order book for a futures contract at a specific nanosecond timestamp?
  phrasing_ops: 2
  slug: a7-order-book-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: Un-normalized, genuine historical order-by-order market data from the T7 Enhanced Order Book Interface (EOBI) feed for Eurex and Xetra.
  name: A7 Analytics Platform - Market Data API (EOBI)
  phrasing_intents:
  - id: getMarketIds
    intent: List available markets
    question: Which markets does the EOBi feed cover?
  - id: getAvailableDates
    intent: List trading days for a market
    question: Which trading days are available for a market?
  - id: getMarketSegmentIds
    intent: List products for a market and day
    question: What products traded on a given day in a market?
  - id: getSecurityIds
    intent: List instruments for a product
    question: Which instruments traded in a product on a day?
  - id: getTransactTimes
    intent: List transaction times for an instrument
    question: What transaction times are available for an instrument?
  - id: getApplSeqNums
    intent: List application sequence numbers for a time
    question: Which application sequence numbers were sent at a given transaction time?
  - id: getMsgSeqNums
    intent: List message sequence numbers for a time and app seq
    question: Which messages were sent at a transaction time for an application sequence?
  - id: getMessageDetails
    intent: Get the details of one message
    question: What does a specific message contain?
  phrasing_ops: 8
  slug: a7-market-data-eobi-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: Historical CME Group market data from the MDP feed served through the A7 Analytics Platform REST API.
  name: A7 Analytics Platform - CME Market Data API (MDP)
  phrasing_intents:
  - id: getExchanges
    intent: List exchanges available for MDP
    question: Which exchanges can I get MDP data for?
  - id: getAvailableDates
    intent: List trading days for an exchange
    question: Which trading days are available for a given exchange?
  - id: getAssets
    intent: List assets traded on an exchange on a day
    question: What assets traded on an exchange on a specific day?
  - id: getSecurityIds
    intent: List securities for an asset on a day
    question: Which securities are available for an asset on a trading day?
  phrasing_ops: 4
  slug: a7-cme-market-data-mdp-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: Reference data for T7 venues (markets, market segments, securities) from the Reference Data Interface, version 2 of the A7 reference data API.
  name: A7 Analytics Platform - Reference Data API (RDI) v2
  phrasing_intents:
  - id: getMarkets
    intent: List all markets
    question: Which markets does the reference data API support?
  - id: getDates
    intent: List trading days for a market
    question: What trading days are available for a market?
  - id: getMarketSegments
    intent: List market segments for a day
    question: Which market segments traded on a given day?
  - id: getMarketSegmentOverview
    intent: Get product snapshot details for segments
    question: What product snapshot (BU) messages were sent for each market segment?
  - id: getSecurities
    intent: List securities in a segment
    question: Which securities traded in a market segment?
  - id: getMarketSegmentDetails
    intent: Get all messages for a segment
    question: What messages were sent for a market segment?
  - id: getMessages
    intent: List message sequence numbers for a security
    question: Which message sequence numbers exist for a security?
  - id: getSecurityDetails
    intent: Get messages for a security
    question: What messages were sent for a security?
  phrasing_ops: 9
  slug: a7-reference-data-rdi-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: CME Group security-definition reference data served through the A7 Analytics Platform REST API.
  name: A7 Analytics Platform - CME Reference Data API (SD)
  phrasing_intents:
  - id: getExchanges
    intent: List exchanges with reference data
    question: Which exchanges offer reference data?
  - id: getAvailableDates
    intent: List trading days for an exchange
    question: Which trading days are available for a given exchange?
  - id: getAssets
    intent: List assets for an exchange on a date
    question: What assets traded on an exchange on a given day?
  - id: getSecurities
    intent: List securities for an asset on a date
    question: Which securities trade in a given asset class on a date?
  - id: getAllSecurities
    intent: Get all details for securities in an asset
    question: Can I get every field for all securities in an asset at once?
  - id: getSecurityDetails
    intent: Get details for one security
    question: What are the details of a specific security?
  phrasing_ops: 6
  slug: a7-cme-reference-data-sd-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: Create, update, delete, and run custom algos over historical order book data and retrieve their results - a high-performance framework for custom analytics on A7.
  name: A7 Analytics Platform - Algo Management API
  phrasing_intents:
  - id: getOwners
    intent: List algo owners I can access
    question: Which algo owners can I see?
  - id: getAlgos
    intent: List algos for an owner
    question: What algos does a customer have?
  - id: getAlgoMetadata
    intent: Get an algo's configuration
    question: What parameters does a specific algo use?
  - id: addAlgo
    intent: Create or update an algo
    question: How do I create a new algo?
  - id: deleteAlgo
    intent: Delete an algo
    question: Can I delete an algo I no longer use?
  - id: getAlgoCode
    intent: Download an algo's source code
    question: Can I download the source code of an algo?
  - id: runAlgo
    intent: Run an algo on a market
    question: How do I run an algo on a specific security?
  phrasing_ops: 7
  slug: a7-algo-management-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: Off-the-shelf market data insights and analytics derived from A7 granular historical order book data.
  name: A7 Analytics Platform - Market Data Insights API
  phrasing_intents:
  - id: queryInsights
    intent: Query latency insights for a trigger and target
    question: How delayed is a message from a trigger product to a target product?
  phrasing_ops: 1
  slug: a7-market-data-insights-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: Option analytics computed on the A7 Analytics Platform for Eurex-traded options.
  name: A7 Analytics Platform - Option Analytics API
  phrasing_intents:
  - id: getOPT
    intent: Get live option prices for a symbol
    question: What are the live bid, ask and fair value prices for an option on a stock?
  - id: getOPTmat
    intent: Get live option prices for one maturity
    question: What are the live option prices for a specific maturity of a stock?
  phrasing_ops: 2
  slug: a7-option-analytics-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: Management of precalculated analytics runs on the A7 Analytics Platform.
  name: A7 Analytics Platform - Precalc API
  phrasing_intents:
  - id: getOwners
    intent: List owners I can access precalc for
    question: Which precalc owners can I access?
  - id: getPrecalcJobs
    intent: List precalc jobs for an owner
    question: What precalc jobs exist for a given owner?
  - id: getPrecalcDef
    intent: Get the definition of a precalc job
    question: What parameters does a specific precalc job require?
  - id: addPrecalcData
    intent: Create a precalc job
    question: How do I create a new precalc job?
  - id: delPrecalcData
    intent: Delete a precalc job
    question: How do I delete a precalc job?
  - id: activatePrecalc
    intent: Activate a precalc job
    question: How do I activate a precalc job?
  - id: deactivatePrecalc
    intent: Deactivate a precalc job
    question: How do I pause a precalc job without deleting it?
  - id: getPrecalcData
    intent: List dates with tasks for a precalc job
    question: On which dates are tasks available for a precalc job?
  phrasing_ops: 11
  slug: a7-precalc-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: Simulate Xetra auctions against historical order book data on the A7 Analytics Platform.
  name: A7 Analytics Platform - Auction Simulation API
  phrasing_intents:
  - id: getAuctions
    intent: List auction types for a security
    question: What auction types are available for a security on a given day?
  - id: getAuctionsBySymbol
    intent: List auction types by trading symbol
    question: Which auction types exist for a security when I know its trading symbol?
  - id: getAuction
    intent: Get auction historical data and simulate an outcome
    question: Can I see the historical data for an auction and simulate what happens with an extra order?
  - id: getAuctionBySymbol
    intent: Get an auction's result or simulated outcome
    question: What did an auction for a given stock produce?
  phrasing_ops: 4
  slug: a7-auction-simulation-api
- description: Free GraphQL API for Eurex T7 reference data (products, contracts, instrument attributes) in machine- and human-readable JSON, offered with a shared rate-limited public API key or a dedicated key from
  name: Eurex T7 Reference Data API
  slug: eurex-t7-reference-data-api
- baseURL: wss://md.deutsche-boerse.com
  baseurl_source: declared
  description: Cloud-delivered real-time market data streaming over WebSocket (host md.deutsche-boerse.com) with Protocol Buffers or JSON message encoding and API-key authentication - the published sample client sub
  name: Deutsche Börse Cloud Stream Market Data API
  slug: cloud-stream-market-data-api
- baseURL: https://a7.deutsche-boerse.com/api/v1
  baseurl_source: declared
  description: The Dataset API API from Deutsche Börse, for dataset api.
  name: Deutsche Börse Dataset API
  phrasing_intents:
  - id: getOwners
    intent: List the owners of datasets I can access
    question: Which dataset owners do I have access to?
  - id: getAvailableDatasets
    intent: List datasets assigned to an owner
    question: What datasets does a particular owner have assigned?
  - id: getDatasetSpecs
    intent: Get the schema of an owner's dataset
    question: What columns and types does a dataset have?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: getDatasetResults
    intent: Query an owner's dataset
    question: Can I filter and sort an owner's dataset results?
  - id: getAvailableDatasets
    intent: List datasets from one provider
    question: Which datasets does a single provider publish?
  - id: getDatasetSpecs
    intent: Get a dataset's schema
    question: What does the schema of a dataset look like?
  - id: getDatasetResultsForDate
    intent: Query a provider's dataset for a date
    question: Can I get a provider's dataset results for a specific date?
  phrasing_ops: 10
  slug: deutsche-boerse-dataset-api-api
artifact_total: 79
asyncapis:
- description: 'Real-time market data streaming over WebSocket from Deutsche Börse Cloud Stream. Clients connect to md.deutsche-boerse.com with an API key generated in the GUI (passed as a token; the official Python '
  name: Deutsche Börse Cloud Stream Market Data
  slug: deutsche-boerse-cloud-stream-asyncapi
collections:
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API API
  slug: open-deutsche-boerse-algo-management-api-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Auctions API
  slug: open-deutsche-boerse-auctions-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API CME Reference data API API
  slug: open-deutsche-boerse-cme-reference-data-api-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Dataset API API
  slug: open-deutsche-boerse-dataset-api-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Datasets API
  slug: open-deutsche-boerse-datasets-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Exchanges, assets, securities API
  slug: open-deutsche-boerse-exchanges-assets-securities-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Exchanges, symbols, securities API
  slug: open-deutsche-boerse-exchanges-symbols-securities-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Historical Time Series API
  slug: open-deutsche-boerse-historical-time-series-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Indicators API
  slug: open-deutsche-boerse-indicators-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Latency Historgram API
  slug: open-deutsche-boerse-latency-historgram-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Market data API (EOBI) API
  slug: open-deutsche-boerse-market-data-api-eobi-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Option Prices and Greeks API
  slug: open-deutsche-boerse-option-prices-and-greeks-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Order book API API
  slug: open-deutsche-boerse-order-book-api-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Pace of the Roll API
  slug: open-deutsche-boerse-pace-of-the-roll-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Precalc API API
  slug: open-deutsche-boerse-precalc-api-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Reference data API API
  slug: open-deutsche-boerse-reference-data-api-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Sending times, packets, messages API
  slug: open-deutsche-boerse-sending-times-packets-messages-api
- collection_type: open
  name: A7 Analytics Platform - Algo management Algo management API Symbols API
  slug: open-deutsche-boerse-symbols-api
common:
- group: other
  href: https://artifacts.apis.io/deutsche-boerse/overlays/deutsche-boerse-dataset-api-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-boerse-dataset-api-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/deutsche-boerse/agentic-access/deutsche-boerse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deutsche-boerse-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/deutsche-boerse/rules/deutsche-boerse-rules.yml
  title: ''
  type: Spectral
  url: rules/deutsche-boerse-rules.yml
- group: design
  href: https://artifacts.apis.io/deutsche-boerse/json-ld/deutsche-boerse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deutsche-boerse-context.jsonld
- group: design
  href: https://artifacts.apis.io/deutsche-boerse/vocabulary/deutsche-boerse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deutsche-boerse-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/deutsche-boerse/hosts/deutsche-boerse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deutsche-boerse-hosts.yml
- group: build
  href: https://artifacts.apis.io/deutsche-boerse/integrations/deutsche-boerse-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deutsche-boerse-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deutsche-boerse/vendors/deutsche-boerse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deutsche-boerse-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.deutsche-boerse.com/dbg-en/media
- group: other
  href: https://artifacts.apis.io/deutsche-boerse/capabilities/deutsche-boerse-capability-edges.yml
  title: Deutsche Börse Business Capability Map
  type: CapabilityMap
  url: capabilities/deutsche-boerse-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/deutsche-boerse/packages/deutsche-boerse-packages.yml
  title: ''
  type: Packages
  url: packages/deutsche-boerse-packages.yml
- group: build
  href: https://artifacts.apis.io/deutsche-boerse/packages/deutsche-boerse-packages.yml
  title: ''
  type: SDKs
  url: packages/deutsche-boerse-packages.yml
- group: agent
  href: https://artifacts.apis.io/deutsche-boerse/well-known/deutsche-boerse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deutsche-boerse-well-known.yml
- group: auth
  href: https://artifacts.apis.io/deutsche-boerse/well-known/deutsche-boerse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deutsche-boerse-security.txt
- group: agent
  href: https://artifacts.apis.io/deutsche-boerse/mcp/deutsche-boerse-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/deutsche-boerse-mcp.yml
- group: design
  href: https://artifacts.apis.io/deutsche-boerse/conformance/deutsche-boerse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deutsche-boerse-conformance.yml
- group: design
  href: https://artifacts.apis.io/deutsche-boerse/errors/deutsche-boerse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deutsche-boerse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deutsche-boerse/lifecycle/deutsche-boerse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deutsche-boerse-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.deutsche-boerse.com/dbg-en/markets-services/ps-technology/service-status
- group: auth
  title: ''
  type: Security
  url: https://www.deutsche-boerse.com/dbg-en/our-company/contact/report-vulnerabilities
- group: design
  href: https://artifacts.apis.io/deutsche-boerse/conventions/deutsche-boerse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deutsche-boerse-conventions.yml
- group: operate
  href: https://artifacts.apis.io/deutsche-boerse/changelog/deutsche-boerse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deutsche-boerse-changelog.yml
- group: design
  href: https://artifacts.apis.io/deutsche-boerse/data-model/deutsche-boerse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deutsche-boerse-data-model.yml
- group: agent
  href: https://artifacts.apis.io/deutsche-boerse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/deutsche-boerse/asyncapi/deutsche-boerse-cloud-stream-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/deutsche-boerse-cloud-stream-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/deutsche-boerse/graphql/deutsche-boerse-eurex-t7-reference-data.graphql
  title: ''
  type: GraphQL
  url: graphql/deutsche-boerse-eurex-t7-reference-data.graphql
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.developer.deutsche-boerse.com/docs/consumer/rate-limiting
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.developer.deutsche-boerse.com/
- group: docs
  title: ''
  type: APIReference
  url: https://a7.deutsche-boerse.com/doc/api/prod/PROD_API.Documentation.zip
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developer.deutsche-boerse.com/docs/consumer/getting-started/introduction
- group: operate
  title: ''
  type: Support
  url: https://www.deutsche-boerse.com/dbg-en/markets-services/ps-technology/ps-api-platform
- group: start
  title: ''
  type: Login
  url: https://console.developer.deutsche-boerse.com/
- group: auth
  href: https://artifacts.apis.io/deutsche-boerse/security/deutsche-boerse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deutsche-boerse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deutsche-boerse/security/deutsche-boerse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deutsche-boerse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deutsche-boerse/authentication/deutsche-boerse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deutsche-boerse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.deutsche-boerse.com/dbg-en/
- group: start
  title: ''
  type: Portal
  url: https://console.developer.deutsche-boerse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developer.deutsche-boerse.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Deutsche-Boerse
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deutscheboerse
- group: company
  title: ''
  type: Blog
  url: https://docs.developer.deutsche-boerse.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deutsche-boerse.com/dbg-en/meta/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deutsche-boerse.com/dbg-en/meta/disclaimer
- group: commercial
  href: https://artifacts.apis.io/deutsche-boerse/terms/deutsche-boerse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deutsche-boerse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deutsche-boerse/privacy/deutsche-boerse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deutsche-boerse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deutsche-boerse/eligibility/deutsche-boerse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deutsche-boerse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/deutsche-boerse/data-license/deutsche-boerse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deutsche-boerse-data-license.yml
created: '2026-07-21'
description: Deutsche Börse AG is the Frankfurt-based, publicly listed (FWB DB1) exchange organization behind the Frankfurt Stock Exchange and Xetra cash market, the Eurex derivatives exchange, EEX, 360T, Clearstream post-trade services, and the ISS STOXX index and analytics business. Its Market Data + Services arm sells real-time, historical, and reference market data, delivered through a self-serve Group API platform (developer.deutsche-boerse.com, API-key gated REST and GraphQL), the A7 Analytics Platform cloud REST API for nanosecond order-by-order Eurex/Xetra/EEX/CME history, a Cloud Stream WebSocket feed, licensed low-latency feeds, and the Datashop for commercial data purchases.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deutsche-boerse.png
json_schemas:
- name: AlgoConfiguration
  property_count: 0
  slug: deutsche-boerse-algo-configuration
- name: AlgoSourceCode
  property_count: 0
  slug: deutsche-boerse-algo-source-code
- name: AlgosCompact
  property_count: 1
  slug: deutsche-boerse-algos-compact
- name: AlgosDetailed
  property_count: 1
  slug: deutsche-boerse-algos-detailed
- name: assets
  property_count: 1
  slug: deutsche-boerse-assets
- name: auction
  property_count: 13
  slug: deutsche-boerse-auction
- name: auctionType
  property_count: 0
  slug: deutsche-boerse-auction-type
- name: CMEOrderbook
  property_count: 9
  slug: deutsche-boerse-cmeorderbook
- name: CMEOrderbooks
  property_count: 0
  slug: deutsche-boerse-cmeorderbooks
- name: DataJson
  property_count: 2
  slug: deutsche-boerse-data-json
- name: DatasetResults
  property_count: 1
  slug: deutsche-boerse-dataset-results
- name: DatasetResultsWithMeta
  property_count: 2
  slug: deutsche-boerse-dataset-results-with-meta
- name: DatasetSpecs_2
  property_count: 2
  slug: deutsche-boerse-dataset-specs-2
- name: DatasetSpecs
  property_count: 4
  slug: deutsche-boerse-dataset-specs
- name: Datasets_2
  property_count: 1
  slug: deutsche-boerse-datasets-2
- name: dates
  property_count: 1
  slug: deutsche-boerse-dates
- name: exchanges
  property_count: 1
  slug: deutsche-boerse-exchanges
- name: InternalError
  property_count: 2
  slug: deutsche-boerse-internal-error
- name: JobDefinition
  property_count: 4
  slug: deutsche-boerse-job-definition
- name: Jobs
  property_count: 1
  slug: deutsche-boerse-jobs
- name: LatenciesInsightsResultsCsv
  property_count: 0
  slug: deutsche-boerse-latencies-insights-results-csv
- name: LatenciesInsightsResultsJson
  property_count: 1
  slug: deutsche-boerse-latencies-insights-results-json
- name: MarketSegmentDetails
  property_count: 0
  slug: deutsche-boerse-market-segment-details
- name: MarketSegmentsOverview
  property_count: 0
  slug: deutsche-boerse-market-segments-overview
- name: MessageDetails
  property_count: 1
  slug: deutsche-boerse-message-details
- name: Messages
  property_count: 1
  slug: deutsche-boerse-messages
- name: OwnerTablesList
  property_count: 1
  slug: deutsche-boerse-owner-tables-list
- name: Owners
  property_count: 1
  slug: deutsche-boerse-owners
- name: Packets
  property_count: 1
  slug: deutsche-boerse-packets
- name: prices
  property_count: 0
  slug: deutsche-boerse-prices
- name: Results
  property_count: 1
  slug: deutsche-boerse-results
- name: Securities
  property_count: 0
  slug: deutsche-boerse-securities
- name: SecurityDetails
  property_count: 0
  slug: deutsche-boerse-security-details
- name: SecurityIDs
  property_count: 1
  slug: deutsche-boerse-security-ids
- name: SuccessMessage
  property_count: 2
  slug: deutsche-boerse-success-message
- name: T7Orderbook
  property_count: 10
  slug: deutsche-boerse-t7-orderbook
- name: T7Orderbooks
  property_count: 0
  slug: deutsche-boerse-t7-orderbooks
- name: TransactTimes
  property_count: 1
  slug: deutsche-boerse-transact-times
jsonld:
- class_count: 55
  name: Deutsche Boerse Context
  property_count: 84
  slug: deutsche-boerse-context
layout: provider
modified: '2026-07-22'
name: Deutsche Börse
nav: Providers
network: true
overview: 'Deutsche Börse publishes 13 API contracts indexed on the [APIs.io](https://apis.io/) network, including A7 Analytics Platform - Order Book API, A7 Analytics Platform - Market Data API (EOBI), A7 Analytics Platform - CME Market Data API (MDP), and 10 more. Tagged areas include Finance, Market Data, Stocks, Derivatives, and Trading.


  The Deutsche Börse catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Deutsche Börse''s developer surface includes changelog, API reference, getting-started guide, support, authentication, developer portal, documentation, and 40 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Deutsche Börse API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 3
  slug: deutsche-boerse-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.52
  coverage:
    artifact_dirs: 42
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/deutsche-boerse/deutsche-boerse-2026-07-22T202326.png
security:
- kind: authentication
  name: Deutsche Börse Authentication
  slug: deutsche-boerse-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Deutsche Börse Domain Security
  slug: deutsche-boerse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deutsche Börse Vulnerability Disclosure
  slug: deutsche-boerse-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: look-up-a-historical-t7-order-book-on-a7
  slug: deutsche-boerse-a7-orderbook-lookup
  url: https://artifacts.apis.io/deutsche-boerse/skills/deutsche-boerse-a7-orderbook-lookup.md
- name: upload-and-run-a-custom-algo-on-a7
  slug: deutsche-boerse-a7-run-algo
  url: https://artifacts.apis.io/deutsche-boerse/skills/deutsche-boerse-a7-run-algo.md
- name: query-free-eurex-t7-reference-data-over-graphql
  slug: deutsche-boerse-eurex-reference-data-graphql
  url: https://artifacts.apis.io/deutsche-boerse/skills/deutsche-boerse-eurex-reference-data-graphql.md
slug: deutsche-boerse
tags:
- Finance
- Market Data
- Stocks
- Derivatives
- Trading
- Real-Time
- Order Book
- Reference Data
- Exchange
- Analytics
website: https://www.deutsche-boerse.com/dbg-en/
---
