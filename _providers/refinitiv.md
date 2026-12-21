---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Refinitiv Agentic Access
  operation_count: 47
  slug: refinitiv-agentic-access
  summary_line: 47 operations · 14 acting
api_count: 5
apis:
- description: Python library providing uniform access to the breadth and depth of financial data and services available on the LSEG Data Platform. It offers ease-of-use interfaces for streaming and non-streaming da
  name: Refinitiv Data Library for Python
  slug: refinitiv-data-library-for-python
- description: .NET library providing uniform access to financial data and services available on the LSEG Data Platform. It supports streaming and non-streaming data retrieval and integrates with LSEG Workspace, the
  name: Refinitiv Data Library for .NET
  slug: refinitiv-data-library-for-net
- description: Suite of ease-of-use libraries and interfaces for Python, TypeScript and JavaScript providing access to streaming and non-streaming data services on the LSEG Data Platform. These libraries have been s
  name: Refinitiv Data Platform Libraries
  slug: refinitiv-data-platform-libraries
- description: Python library providing access to financial data, news, and symbology from within the Refinitiv Eikon or LSEG Workspace desktop application. It enables Eikon end users to access data programmatically
  name: Eikon Data API
  slug: eikon-data-api
- baseURL: wss://api.refinitiv.com
  baseurl_source: declared
  description: Low-latency streaming API for real-time market data using WebSocket connections. It supports the Open Message Model (OMM) and allows applications to connect directly to Refinitiv Real-Time distributio
  name: Refinitiv Real-Time WebSocket API
  slug: refinitiv-real-time-websocket-api
- description: Open source Java SDK for the Refinitiv Real-Time platform, containing the Enterprise Message API (EMA) for ease-of-use rapid development and the Enterprise Transport API (ETA) for low-level, high-perf
  name: Refinitiv Real-Time SDK - Java
  slug: refinitiv-real-time-sdk-java
- description: Open source C/C++ SDK for the Refinitiv Real-Time platform, providing the Enterprise Message API (EMA) and Enterprise Transport API (ETA) for building high-performance, low-latency applications that c
  name: Refinitiv Real-Time SDK - C/C++
  slug: refinitiv-real-time-sdk-cc
- description: Access to comprehensive news content from Refinitiv including real-time and historical news articles, Machine Readable News (MRN), and news analytics delivered through the Refinitiv Data Platform.
  name: Refinitiv News API
  slug: refinitiv-news-api-2
- description: 'Access to environmental, social, and governance (ESG) data, scores, and analytics for sustainable investing. The API provides ESG scores, carbon emissions data, green revenue metrics, and controversy '
  name: Refinitiv ESG API
  slug: refinitiv-esg-api-2
- description: SOAP-based web service API for DataScope Select, providing extraction functionality for global pricing, reference, and historical data. Clients are encouraged to migrate to the REST API for new develo
  name: LSEG DataScope Select - SOAP API
  slug: lseg-datascope-select-soap-api
- description: REST API providing access to historical high-frequency timestamped tick data across all global asset classes dating back to 1996. It supports custom reporting and Venue by Day standard reporting for c
  name: LSEG Tick History REST API
  slug: lseg-tick-history-rest-api
- description: API providing access to Datastream, the world's leading time series database with histories back to the 1900s and over 48 million individual instruments or indicators. Available via SOAP, REST (JSON/X
  name: Datastream Web Service API
  slug: datastream-web-service-api
- description: REST API enabling clients to place orders for LSEG Due Diligence Reports from within their own internal systems and onboarding platforms. It uses OAuth2 for security and follows the OpenAPI 3 standard
  name: LSEG Due Diligence Portal API
  slug: lseg-due-diligence-portal-api
- description: API for wealth management that provides access to Refinitiv hosted content and capabilities. It integrates into advisor solutions, customer-facing investment portals, and online trading platforms thro
  name: Refinitiv Knowledge Direct API (RKD)
  slug: refinitiv-knowledge-direct-api-rkd
- description: Natural language processing API that identifies and tags entities such as companies, people, deals, geographical locations, industries, and events within unstructured text. It maps recognized entities
  name: Intelligent Tagging RESTful API
  slug: intelligent-tagging-restful-api
- description: End-to-end financial application development kit that allows developers to design a GUI, power it with market data, and integrate logic into workflows. It enables creation of web-based financial appli
  name: Workspace SDK
  slug: workspace-sdk
- description: Interoperability API that connects client web applications to LSEG Workspace Web. It allows applications to authenticate, connect to a running Workspace instance in the same browser, and exchange meta
  name: Workspace Web Side by Side API
  slug: workspace-web-side-by-side-api
- description: FIX protocol-based API for electronic FX trading on LSEG Matching venues, supporting spot and forwards currency trading. It uses FIX 5.0 SP2 with a specific set of FIX messages, tags, and workflows fo
  name: FX Trading - Spot and Forwards Matching API
  slug: fx-trading-spot-and-forwards-matching-api
- description: FIX protocol-based API for electronic trading of non-deliverable forwards (NDFs) on LSEG Matching venues. It provides connectivity for trading participants to submit and manage NDF orders.
  name: FX Trading - NDF Matching API
  slug: fx-trading-ndf-matching-api
- description: Point-to-point market data service based on FIX SBE technology, allowing trading participants to receive real-time information for each instrument traded on Primary CLOBs for NDF Matching venues.
  name: FX Market Data - NDF Matching API
  slug: fx-market-data-ndf-matching-api
- description: Service providing reference data for LSEG FX venues, offering instrument and venue configuration data to support FX trading operations on the replatformed spot and forward Matching venues.
  name: FX Reference Data API
  slug: fx-reference-data-api
- description: API providing reporting and analytics for FX trading participants on LSEG venues, enabling access to execution quality metrics and participant insight data.
  name: FX Participant Insight Reporting API
  slug: fx-participant-insight-reporting-api
- baseURL: https://api-worldcheck.refinitiv.com/v2
  baseurl_source: declared
  description: Case creation, screening, retrieval, update, and deletion operations for entity screening against the World-Check database.
  name: Refinitiv Cases API
  slug: refinitiv-cases-api
- baseURL: https://api.globaldatacompany.com
  baseurl_source: declared
  description: Configuration retrieval for country codes, fields, consents, and test entities required for verification requests.
  name: Refinitiv Configuration API
  slug: refinitiv-configuration-api
- baseURL: https://api.globaldatacompany.com
  baseurl_source: declared
  description: Connectivity and authentication testing endpoints.
  name: Refinitiv Connection API
  slug: refinitiv-connection-api
- baseURL: https://api-eit.refinitiv.com/permid
  baseurl_source: declared
  description: Search for organizations, equity instruments, and equity quotes using various identifier types including name, ticker, RIC, LEI, and PermID.
  name: Refinitiv Entity Search API
  slug: refinitiv-entity-search-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Environmental, Social, and Governance data including scores, measures, carbon emissions, and controversy tracking across thousands of companies.
  name: Refinitiv ESG API
  slug: refinitiv-esg-api
- baseURL: https://selectapi.datascope.lseg.com/RestApi/v1
  baseurl_source: declared
  description: On-demand and scheduled data extraction operations for retrieving pricing, reference, corporate actions, and historical data.
  name: Refinitiv Extractions API
  slug: refinitiv-extractions-api
- baseURL: https://api-worldcheck.refinitiv.com/v2
  baseurl_source: declared
  description: Group management operations for organizing cases and configuring screening parameters per group.
  name: Refinitiv Groups API
  slug: refinitiv-groups-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Access to historical interday and intraday pricing data for financial instruments including summaries, events, and time series.
  name: Refinitiv Historical Pricing API
  slug: refinitiv-historical-pricing-api
- baseURL: https://selectapi.datascope.lseg.com/RestApi/v1
  baseurl_source: declared
  description: Instrument search, validation, and instrument list management operations.
  name: Refinitiv Instruments API
  slug: refinitiv-instruments-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Access to real-time and historical news headlines and stories from Reuters and other sources.
  name: Refinitiv News API
  slug: refinitiv-news-api
- baseURL: https://api-worldcheck.refinitiv.com/v2
  baseurl_source: declared
  description: Ongoing screening monitoring for cases that have been flagged for continuous surveillance against the World-Check database.
  name: Refinitiv Ongoing Screening API
  slug: refinitiv-ongoing-screening-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Real-time and delayed snapshot pricing data for financial instruments and pricing chains.
  name: Refinitiv Pricing API
  slug: refinitiv-pricing-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Instrument Pricing Analytics (IPA) service for pricing financial contracts, calculating risk measures, and running quantitative models.
  name: Refinitiv Quantitative Analytics API
  slug: refinitiv-quantitative-analytics-api
- baseURL: https://api-eit.refinitiv.com/permid
  baseurl_source: declared
  description: Match unstructured entity records to PermID identifiers for concordance and entity resolution.
  name: Refinitiv Record Matching API
  slug: refinitiv-record-matching-api
- baseURL: https://api-worldcheck.refinitiv.com/v2
  baseurl_source: declared
  description: Reference data operations for retrieving profile details and resolution toolkit configurations.
  name: Refinitiv Reference API
  slug: refinitiv-reference-api
- baseURL: https://selectapi.datascope.lseg.com/RestApi/v1
  baseurl_source: declared
  description: Schedule management for recurring extraction jobs.
  name: Refinitiv Schedules API
  slug: refinitiv-schedules-api
- baseURL: https://api-worldcheck.refinitiv.com/v2
  baseurl_source: declared
  description: Operations for retrieving and managing screening results including matched profiles and resolution workflows.
  name: Refinitiv Screening Results API
  slug: refinitiv-screening-results-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Discovery and search across organizations, instruments, quotes, and economic indicators.
  name: Refinitiv Search API
  slug: refinitiv-search-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Service discovery for streaming connections to real-time pricing and data services.
  name: Refinitiv Streaming API
  slug: refinitiv-streaming-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: Symbol lookup and conversion between different identifier types including RIC, ISIN, CUSIP, SEDOL, and PermID.
  name: Refinitiv Symbology API
  slug: refinitiv-symbology-api
- baseURL: https://selectapi.datascope.lseg.com/RestApi/v1
  baseurl_source: declared
  description: User account information and preferences management.
  name: Refinitiv Users API
  slug: refinitiv-users-api
- baseURL: https://api.globaldatacompany.com
  baseurl_source: declared
  description: Identity and document verification submission and transaction record retrieval.
  name: Refinitiv Verification API
  slug: refinitiv-verification-api
- baseURL: https://api.refinitiv.com
  baseurl_source: declared
  description: OAuth 2.0 token management for obtaining and refreshing access tokens required by all other API endpoints.
  name: Refinitiv Authentication API
  slug: refinitiv-authentication-api
artifact_total: 127
asyncapis:
- description: Low-latency streaming API for real-time market data using WebSocket connections. It supports the Open Message Model (OMM) and allows applications to connect directly to Refinitiv Real-Time distributio
  name: Refinitiv Real-Time WebSocket API
  slug: refinitiv-real-time-websocket-asyncapi
collections:
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication API
  slug: open-refinitiv-authentication-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Cases API
  slug: open-refinitiv-cases-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Configuration API
  slug: open-refinitiv-configuration-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Connection API
  slug: open-refinitiv-connection-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs
  slug: open-refinitiv-data-platform
- collection_type: open
  name: Refinitiv LSEG DataScope Select REST API
  slug: open-refinitiv-datascope-select
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Entity Search API
  slug: open-refinitiv-entity-search-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication ESG API
  slug: open-refinitiv-esg-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Extractions API
  slug: open-refinitiv-extractions-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Groups API
  slug: open-refinitiv-groups-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Historical Pricing API
  slug: open-refinitiv-historical-pricing-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Instruments API
  slug: open-refinitiv-instruments-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication News API
  slug: open-refinitiv-news-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Ongoing Screening API
  slug: open-refinitiv-ongoing-screening-api
- collection_type: open
  name: Refinitiv PermID Entity Search API
  slug: open-refinitiv-permid-entity-search
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Pricing API
  slug: open-refinitiv-pricing-api
- collection_type: open
  name: Refinitiv Qual-ID API
  slug: open-refinitiv-qual-id
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Quantitative Analytics API
  slug: open-refinitiv-quantitative-analytics-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Record Matching API
  slug: open-refinitiv-record-matching-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Reference API
  slug: open-refinitiv-reference-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Schedules API
  slug: open-refinitiv-schedules-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Screening Results API
  slug: open-refinitiv-screening-results-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Search API
  slug: open-refinitiv-search-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Streaming API
  slug: open-refinitiv-streaming-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Symbology API
  slug: open-refinitiv-symbology-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Users API
  slug: open-refinitiv-users-api
- collection_type: open
  name: Refinitiv Data Platform (RDP) APIs Authentication Verification API
  slug: open-refinitiv-verification-api
- collection_type: open
  name: Refinitiv World-Check One API
  slug: open-refinitiv-world-check-one
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.lseg.com/en/terms-of-use
- group: design
  href: https://artifacts.apis.io/refinitiv/rules/refinitiv-rules.yml
  title: ''
  type: Spectral
  url: rules/refinitiv-rules.yml
- group: design
  href: https://artifacts.apis.io/refinitiv/rules/refinitiv-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/refinitiv-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/refinitiv/rules/refinitiv-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/refinitiv-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/refinitiv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/refinitiv/data-model/refinitiv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/refinitiv-data-model.yml
- group: design
  href: https://artifacts.apis.io/refinitiv/conventions/refinitiv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/refinitiv-conventions.yml
- group: start
  href: https://artifacts.apis.io/refinitiv/sandbox/refinitiv-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/refinitiv-sandbox.yml
- group: design
  href: https://artifacts.apis.io/refinitiv/errors/refinitiv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/refinitiv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/refinitiv/conformance/refinitiv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/refinitiv-conformance.yml
- group: other
  href: https://artifacts.apis.io/refinitiv/hosts/refinitiv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/refinitiv-hosts.yml
- group: build
  href: https://artifacts.apis.io/refinitiv/integrations/refinitiv-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/refinitiv-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/refinitiv/vendors/refinitiv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/refinitiv-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/refinitiv/plans/refinitiv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/refinitiv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/refinitiv/rate-limits/refinitiv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/refinitiv-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/refinitiv/finops/refinitiv-finops.yml
  title: ''
  type: FinOps
  url: finops/refinitiv-finops.yml
- group: other
  href: https://artifacts.apis.io/refinitiv/capabilities/refinitiv-capability-edges.yml
  title: Refinitiv Business Capability Map
  type: CapabilityMap
  url: capabilities/refinitiv-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Refinitiv/Real-Time-SDK/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Refinitiv/Real-Time-SDK/releases
- group: agent
  href: https://artifacts.apis.io/refinitiv/agentic-access/refinitiv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/refinitiv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/refinitiv/security/refinitiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refinitiv-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/refinitiv/authentication/refinitiv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/refinitiv-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/refinitiv
- group: design
  href: https://artifacts.apis.io/refinitiv/json-ld/refinitiv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/refinitiv-context.jsonld
- group: docs
  href: https://artifacts.apis.io/refinitiv/json-schema/refinitiv-instrument-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-instrument-schema.json
- group: docs
  href: https://artifacts.apis.io/refinitiv/json-schema/refinitiv-esg-score-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-esg-score-schema.json
- group: docs
  href: https://artifacts.apis.io/refinitiv/json-schema/refinitiv-screening-case-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-screening-case-schema.json
- group: docs
  href: https://artifacts.apis.io/refinitiv/json-schema/refinitiv-news-article-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-news-article-schema.json
- group: start
  title: ''
  type: Portal
  url: https://developers.lseg.com/en
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lseg.com/en/api-catalog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lseg.com/en/api-catalog
- group: company
  title: ''
  type: Blog
  url: https://developers.lseg.com/en/article-catalog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LSEG-API-Samples
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Refinitiv-API-Samples
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lseg.com/en/policies/privacy-statement
- group: operate
  title: ''
  type: Community
  url: https://community.developers.refinitiv.com/
- group: company
  title: ''
  type: Website
  url: https://www.lseg.com/en
- group: start
  title: ''
  type: Login
  url: https://www.lseg.com/en/product-logins
- group: build
  title: ''
  type: Developer Tools
  url: https://developers.lseg.com/en/tools-catalog
- group: other
  title: ''
  type: Medium
  url: https://medium.com/lseg-developer-community
- group: docs
  href: https://artifacts.apis.io/refinitiv/openapi/_original/refinitiv-data-platform-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/refinitiv-data-platform-openapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv/openapi/_original/refinitiv-datascope-select-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/refinitiv-datascope-select-openapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv/openapi/_original/refinitiv-permid-entity-search-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/refinitiv-permid-entity-search-openapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv/openapi/_original/refinitiv-qual-id-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/refinitiv-qual-id-openapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv/openapi/_original/refinitiv-world-check-one-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/refinitiv-world-check-one-openapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv/asyncapi/refinitiv-real-time-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/refinitiv-real-time-websocket-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/refinitiv/json-schema/refinitiv-instrument-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-instrument-schema.json
- group: docs
  href: https://artifacts.apis.io/refinitiv/json-schema/refinitiv-esg-score-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-esg-score-schema.json
- group: docs
  href: https://artifacts.apis.io/refinitiv/json-schema/refinitiv-news-article-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-news-article-schema.json
- group: docs
  href: https://artifacts.apis.io/refinitiv/json-schema/refinitiv-screening-case-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/refinitiv-screening-case-schema.json
- group: design
  href: https://artifacts.apis.io/refinitiv/json-structure/refinitiv-data-platform-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/refinitiv-data-platform-structure.json
- group: design
  href: https://artifacts.apis.io/refinitiv/json-ld/refinitiv-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/refinitiv-context.jsonld
- group: design
  href: https://artifacts.apis.io/refinitiv/rules/refinitiv-rules.yml
  title: ''
  type: SpectralRules
  url: rules/refinitiv-rules.yml
- group: design
  href: https://artifacts.apis.io/refinitiv/vocabulary/refinitiv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/refinitiv-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/refinitiv/privacy/refinitiv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/refinitiv-privacy-policy.yml
coverage:
  checked: '2026-12-11'
  detail: Developer portal pages are HTML only and do not expose a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://developers.lseg.com/en/api-catalog/eikon/eikon-data-api/documentation
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: Refinitiv, a subsidiary of the London Stock Exchange Group (LSEG), delivers comprehensive financial market data, analytics, and infrastructure solutions to enterprises, financial institutions, and professional traders worldwide. Its platforms enable real‑time data streaming, historical data access, and advanced analytics across multiple asset classes, supporting decision‑making and risk management for global markets.
examples:
- key_count: 2
  name: Refinitiv Get Pricing Snapshots Example
  slug: refinitiv-get-pricing-snapshots-example
- key_count: 2
  name: Refinitiv World Check Screen Entity Example
  slug: refinitiv-world-check-screen-entity-example
finops:
- has_sources: true
  method: derived
  name: Refinitiv Finops
  primary_unit: ''
  service_category: ''
  slug: refinitiv-finops
  template: true
image: https://www.refinitiv.com/etc/designs/refinitiv/images/refinitiv-logo.svg
json_schemas:
- name: Case
  property_count: 8
  slug: refinitiv-case
- name: CaseUpdateRequest
  property_count: 3
  slug: refinitiv-case-update-request
- name: EntityDetail
  property_count: 7
  slug: refinitiv-entity-detail
- name: EsgResponse
  property_count: 2
  slug: refinitiv-esg-response
- name: Refinitiv ESG Score
  property_count: 15
  slug: refinitiv-esg-score
- name: ExtractionRequest
  property_count: 1
  slug: refinitiv-extraction-request
- name: ExtractionResponse
  property_count: 2
  slug: refinitiv-extraction-response
- name: ExtractionWithNotesResponse
  property_count: 2
  slug: refinitiv-extraction-with-notes-response
- name: FinancialContractRequest
  property_count: 3
  slug: refinitiv-financial-contract-request
- name: FinancialContractResponse
  property_count: 2
  slug: refinitiv-financial-contract-response
- name: Group
  property_count: 4
  slug: refinitiv-group
- name: HistoricalPricingResponse
  property_count: 3
  slug: refinitiv-historical-pricing-response
- name: InstrumentList
  property_count: 3
  slug: refinitiv-instrument-list
- name: Refinitiv Financial Instrument
  property_count: 14
  slug: refinitiv-instrument
- name: Refinitiv News Article
  property_count: 13
  slug: refinitiv-news-article
- name: NewsHeadlinesResponse
  property_count: 2
  slug: refinitiv-news-headlines-response
- name: NewsStory
  property_count: 5
  slug: refinitiv-news-story
- name: OngoingScreeningUpdate
  property_count: 4
  slug: refinitiv-ongoing-screening-update
- name: PricingSnapshotResponse
  property_count: 3
  slug: refinitiv-pricing-snapshot-response
- name: Profile
  property_count: 7
  slug: refinitiv-profile
- name: ResolutionRequest
  property_count: 4
  slug: refinitiv-resolution-request
- name: ResolutionToolkit
  property_count: 4
  slug: refinitiv-resolution-toolkit
- name: Schedule
  property_count: 5
  slug: refinitiv-schedule
- name: Refinitiv World-Check Screening Case
  property_count: 11
  slug: refinitiv-screening-case
- name: ScreeningRequest
  property_count: 8
  slug: refinitiv-screening-request
- name: ScreeningResponse
  property_count: 3
  slug: refinitiv-screening-response
- name: ScreeningResultsResponse
  property_count: 1
  slug: refinitiv-screening-results-response
- name: SearchRequest
  property_count: 6
  slug: refinitiv-search-request
- name: SearchResponse
  property_count: 1
  slug: refinitiv-search-response
- name: SymbologyConvertRequest
  property_count: 2
  slug: refinitiv-symbology-convert-request
- name: SymbologyConvertResponse
  property_count: 1
  slug: refinitiv-symbology-convert-response
- name: TaggingResponse
  property_count: 0
  slug: refinitiv-tagging-response
- name: TokenResponse
  property_count: 5
  slug: refinitiv-token-response
- name: User
  property_count: 4
  slug: refinitiv-user
- name: VerificationRequest
  property_count: 7
  slug: refinitiv-verification-request
- name: VerificationResponse
  property_count: 5
  slug: refinitiv-verification-response
json_structures:
- name: Refinitiv Data Platform Structure
  property_count: 0
  slug: refinitiv-data-platform-structure
jsonld:
- class_count: 0
  name: Refinitiv Context
  property_count: 7
  slug: refinitiv-context
layout: provider
modified: '2026-09-16'
name: Refinitiv
nav: Providers
network: true
overview: 'Refinitiv publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Real-Time WebSocket API, Cases API, Configuration API, and 42 more. Tagged areas include Financial Data, Streaming, Trading, News, and Real-Time.


  The Refinitiv catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Refinitiv''s developer surface includes sandbox, authentication, developer portal, getting-started guide, documentation, engineering blog, and 49 more developer resources.'
plans:
- name: Refinitiv Plans Pricing
  plan_count: 0
  slug: refinitiv-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Refinitiv Rate Limits
  slug: refinitiv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Refinitiv — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 5
  slug: refinitiv-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Refinitiv — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: refinitiv-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Refinitiv API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 4
  slug: refinitiv-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.02
      facet: regulatory
      mean: 20.6
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.21
  coverage:
    artifact_dirs: 38
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 71.7
    developer_ergonomics: 52.9
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/refinitiv/refinitiv-2026-06-20T192746.png
security:
- kind: authentication
  name: Refinitiv Authentication
  slug: refinitiv-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Refinitiv Domain Security
  slug: refinitiv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: refinitiv-create-and-retrieve-case
  slug: refinitiv-create-and-retrieve-case
- name: refinitiv-entity-search
  slug: refinitiv-entity-search
- name: refinitiv-extract-data
  slug: refinitiv-extract-data
- name: refinitiv-verify-identity
  slug: refinitiv-verify-identity
slug: refinitiv
tags:
- Financial Data
- Streaming
- Trading
- News
- Real-Time
website: https://www.lseg.com/en
---
