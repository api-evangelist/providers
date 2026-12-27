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
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FXMacroData Agentic Access
  operation_count: 37
  slug: fxmacrodata-agentic-access
  summary_line: 37 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Primary product: macroeconomic announcement time series.'
  name: FXMacroData Announcements API
  phrasing_intents:
  - id: research_panel_v1_research_panel_post
    intent: Build a panel of values known at each decision time
    question: How do I get the values of several indicators as they were known at each decision time?
  - id: get_currency_latest_indicator_values_v1_announcements__currency__latest_get
    intent: Get the latest values for all indicators in a currency
    question: What is the most recent value for every indicator in a currency?
  - id: get_indicator_data_v1_announcements__currency___indicator__get
    intent: Get historical data for a macroeconomic indicator
    question: How do I pull historical data for an indicator like inflation or GDP?
  - id: get_announcement_changes_v1_announcements_changes_get
    intent: Poll recent live announcement changes
    question: How do I poll for new economic data releases without a persistent SSE connection?
  - id: stream_events_v1_stream_events_get
    intent: Subscribe to real-time announcement events
    question: How do I get economic data releases pushed to me as they happen?
  phrasing_ops: 5
  slug: fxmacrodata-announcements-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  description: Standalone economic and policy release calendar endpoint spanning announcements and central-bank decision timing.
  name: FXMacroData Calendar API
  phrasing_intents:
  - id: get_release_calendar_v1_calendar__currency__get
    intent: Get upcoming economic release dates
    question: When are the next economic data releases for a currency?
  - id: get_calendar_snapshot_v1_calendar__currency__snapshot_get
    intent: Get the economic calendar as known at a past time
    question: What did the economic calendar look like on a given date?
  - id: get_calendar_versions_v1_calendar__currency__events__archive_event_id__versions_get
    intent: Get immutable versions of an event
    question: Which versions of a scheduled event were accepted?
  - id: get_calendar_archive_coverage_v1_calendar__currency__coverage_get
    intent: Check calendar archive coverage
    question: Which economic events are missing from the calendar archive?
  phrasing_ops: 4
  slug: fxmacrodata-calendar-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  description: Commodity and energy datasets, including OPEC and planned commodity price endpoints.
  name: FXMacroData Commodities API
  phrasing_intents:
  - id: get_all_commodity_latest_values_v1_commodities_latest_get
    intent: Get the latest values for all commodities
    question: What is the most recent crude oil, gold and natural gas price?
  - id: get_commodity_indicator_data_v1_commodities__indicator__get
    intent: Get commodity price data for an indicator
    question: What is the latest WTI crude oil price?
  phrasing_ops: 2
  slug: fxmacrodata-commodities-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  description: Cross-domain metadata index for available indicators.
  name: FXMacroData Data Catalogue API
  phrasing_intents:
  - id: get_data_catalogue_v1_data_catalogue__currency__get
    intent: List available macro indicators for a currency
    question: Which macro indicators are currently available for the euro?
  phrasing_ops: 1
  slug: fxmacrodata-data-catalogue-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  description: The factors API from FXMacroData — 1 operation(s) for factors.
  name: FXMacroData Factors API
  phrasing_intents:
  - id: get_currency_factor_v1_factors__currency___factor__get
    intent: Get a precomputed FX factor for one currency
    question: What is the latest monetary stance factor for the euro?
  phrasing_ops: 1
  slug: fxmacrodata-factors-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  conformant_ops: 5
  description: FX market-state datasets including spot FX, market sessions, risk sentiment, and COT positioning.
  name: FXMacroData Fx Markets API
  phrasing_intents:
  - id: forex_v1_forex__base___quote__get
    intent: Get official daily FX spot rates
    question: What was the official FX spot rate between two currencies over a date range?
  - id: reference_rates_v1_fx_reference_rates__base___quote__get
    intent: Get official daily FX reference rates
    question: Which source published the official rate fixing for a currency pair?
  - id: intraday_reference_rates_v1_fx_intraday_reference_rates__base___quote__get
    intent: Get subscriber intraday FX reference rates
    question: When did each FX reference source fix intraday?
  - id: session_rates_v1_fx_session_rates__base___quote__get
    intent: Get official FX session-close rates
    question: What was the official FX rate for a currency pair at Sydney close?
  - id: fx_sources_v1_fx_sources_get
    intent: List official FX reference-rate sources
    question: Which central bank or exchange publishes official FX reference rates?
  - id: fx_source_universe_v1_fx_source_universe_get
    intent: List the FX reference-rate pair universe
    question: Which FX reference-rate pairs can I request?
  - id: get_market_sessions_v1_market_sessions_get
    intent: Check FX market session times
    question: When is the London FX session open today?
  - id: get_rate_differentials_v1_rate_differentials__base___quote__get
    intent: Get currency rate differentials
    question: What is the interest-rate differential between two currencies?
  phrasing_ops: 12
  slug: fxmacrodata-fx-markets-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  conformant_ops: 2
  description: Service health status endpoint.
  name: FXMacroData Health API
  phrasing_intents:
  - id: ping_v1_health_get
    intent: Check the API is up
    question: Is the FX Macrodata API up and responding?
  - id: ping_v1_ping_get
    intent: Ping the API with a simple ping
    question: Can I send a basic ping to the API to test connectivity?
  phrasing_ops: 2
  slug: fxmacrodata-health-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  description: The monetary_policy API from FXMacroData — 1 operation(s) for monetary_policy.
  name: FXMacroData Monetary Policy API
  phrasing_intents:
  - id: get_financial_prices_v1_financial_prices__currency__get
    intent: Get official financial prices and yield curves
    question: What are the official government and central-bank yield curves for a currency?
  phrasing_ops: 1
  slug: fxmacrodata-monetary-policy-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  conformant_ops: 0
  description: Forecasts/predictions for macroeconomic announcements, linked to the unique announcement they target via ``announcement_id``. Covers market consensus, central-bank forecasts, IMF WEO, and professional
  name: FXMacroData Predictions API
  phrasing_intents:
  - id: get_prediction_coverage_index_v1_predictions_coverage_get
    intent: List which publishers cover which currencies
    question: Which forecast publishers cover each currency, and is there a genuine consensus source?
  - id: get_prediction_coverage_for_currency_v1_predictions_coverage__currency__get
    intent: List forecast coverage for one currency
    question: Which publishers cover each indicator for a single currency?
  - id: get_predictions_missing_indicator_v1_predictions__currency__get
    intent: Page a publisher's native forecast history
    question: Can I read one publisher's native forecast history for a currency?
  - id: get_indicator_predictions_v1_predictions__currency___indicator__get
    intent: List predictions for one indicator
    question: What are the predictions for a specific indicator of a currency?
  phrasing_ops: 4
  slug: fxmacrodata-predictions-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  description: Official central-bank press-release archive endpoints.
  name: FXMacroData Press Releases API
  phrasing_intents:
  - id: get_press_releases_v1_press_releases__currency__get
    intent: Get recent central bank press releases for a currency
    question: What did the central bank say in its latest press release for a currency?
  phrasing_ops: 1
  slug: fxmacrodata-press-releases-api
- baseURL: https://api.fxmacrodata.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'Settlement records for event contracts on official macro releases: first-print value, latest value, release timing (scheduled, actual release window, ingested, latency from the actual release) and the'
  name: FXMacroData Settlement API
  phrasing_intents:
  - id: list_settlement_contracts_v1_settlement_contracts_get
    intent: List settlement contract templates
    question: Which contract templates exist for settling event contracts on official releases?
  - id: settlement_keys_v1_settlement_keys_get
    intent: Get public keys for settlement records
    question: Where do I get the public keys to verify signed settlement records?
  - id: settle_contract_v1_settlement_contracts__contract_id__get
    intent: Settle a contract template for one release
    question: How do I settle a contract template for a single release of an event?
  - id: settle_series_v1_settlement__currency___indicator__get
    intent: Settle one release of an announcement series
    question: How do I settle a single release of an announcement series?
  phrasing_ops: 4
  slug: fxmacrodata-settlement-api
artifact_total: 36
asyncapis:
- description: ''
  name: Fxmacrodata Webhooks
  slug: fxmacrodata-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fxmacrodata/agentic-access/fxmacrodata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fxmacrodata-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fxmacrodata/plans/fxmacrodata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fxmacrodata-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fxmacrodata/rules/fxmacrodata-rules.yml
  title: ''
  type: Spectral
  url: rules/fxmacrodata-rules.yml
- group: design
  href: https://artifacts.apis.io/fxmacrodata/json-ld/fxmacrodata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fxmacrodata-context.jsonld
- group: design
  href: https://artifacts.apis.io/fxmacrodata/vocabulary/fxmacrodata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fxmacrodata-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fxmacrodata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fxmacrodata/asyncapi/fxmacrodata-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fxmacrodata-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fxmacrodata/data-model/fxmacrodata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fxmacrodata-data-model.yml
- group: build
  href: https://artifacts.apis.io/fxmacrodata/cli/fxmacrodata-cli.yml
  title: ''
  type: CLI
  url: cli/fxmacrodata-cli.yml
- group: operate
  href: https://artifacts.apis.io/fxmacrodata/changelog/fxmacrodata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fxmacrodata-changelog.yml
- group: design
  href: https://artifacts.apis.io/fxmacrodata/conventions/fxmacrodata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fxmacrodata-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fxmacrodata/security/fxmacrodata-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fxmacrodata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fxmacrodata/authentication/fxmacrodata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fxmacrodata-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://fxmacrodata.com/documentation/deprecation-policy
- group: design
  href: https://artifacts.apis.io/fxmacrodata/lifecycle/fxmacrodata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fxmacrodata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fxmacrodata/errors/fxmacrodata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fxmacrodata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fxmacrodata/conformance/fxmacrodata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fxmacrodata-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fxmacrodata/llms/fxmacrodata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fxmacrodata-llms.txt
- group: other
  href: https://artifacts.apis.io/fxmacrodata/a2a/fxmacrodata-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fxmacrodata-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fxmacrodata/mcp/fxmacrodata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fxmacrodata-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fxmacrodata/well-known/fxmacrodata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fxmacrodata-security.txt
- group: agent
  href: https://artifacts.apis.io/fxmacrodata/well-known/fxmacrodata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fxmacrodata-well-known.yml
- group: other
  href: https://artifacts.apis.io/fxmacrodata/hosts/fxmacrodata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fxmacrodata-hosts.yml
- group: other
  href: https://artifacts.apis.io/fxmacrodata/vendors/fxmacrodata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fxmacrodata-vendors.yml
- group: build
  href: https://artifacts.apis.io/fxmacrodata/packages/fxmacrodata-packages.yml
  title: ''
  type: SDKs
  url: packages/fxmacrodata-packages.yml
- group: build
  href: https://artifacts.apis.io/fxmacrodata/packages/fxmacrodata-packages.yml
  title: ''
  type: Packages
  url: packages/fxmacrodata-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://fxmacrodata.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://fxmacrodata.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fxmacrodata.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://fxmacrodata.com/documentation/changelog
- group: auth
  href: https://artifacts.apis.io/fxmacrodata/security/fxmacrodata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fxmacrodata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fxmacrodata/security/fxmacrodata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fxmacrodata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fxmacrodata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fxmacrodata.com/documentation/reference
- group: docs
  title: ''
  type: APIReference
  url: https://fxmacrodata.com/documentation/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://fxmacrodata.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://fxmacrodata.com/subscribe
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fxmacrodata.com/terms
created: '2026-10-17'
description: FXMacroData provides real-time macroeconomic data APIs for foreign exchange (FX) and quantitative research. Their platform offers extensive coverage of FX pairs, commodities, bond yields, and macro indicators, delivering data via REST, WebSocket, and streaming endpoints. Users can access dashboards, backtesting tools, and AI-driven insights, with options for CSV/JSON export, widgets, and integration with popular platforms. The service targets traders, analysts, and developers needing up-to-date market data for building trading models and research applications.
finops:
- has_sources: true
  method: derived
  name: FXMacroData Finops
  primary_unit: seat
  service_category: ''
  slug: fxmacrodata-finops
  template: false
image: https://fxmacrodata.com/card.png
json_schemas:
- name: AnnouncementResponse
  property_count: 44
  slug: fxmacrodata-announcement-response
- name: CalendarResponse
  property_count: 11
  slug: fxmacrodata-calendar-response
- name: CalendarSnapshot
  property_count: 7
  slug: fxmacrodata-calendar-snapshot
- name: CalendarVersions
  property_count: 5
  slug: fxmacrodata-calendar-versions
- name: CommodityResponse
  property_count: 13
  slug: fxmacrodata-commodity-response
- name: COTResponse
  property_count: 34
  slug: fxmacrodata-cotresponse
- name: DataCatalogueResponse
  property_count: 0
  slug: fxmacrodata-data-catalogue-response
- name: FactorResponse
  property_count: 18
  slug: fxmacrodata-factor-response
- name: FinancialPriceResponse
  property_count: 7
  slug: fxmacrodata-financial-price-response
- name: ForexResponse
  property_count: 15
  slug: fxmacrodata-forex-response
- name: PredictionsResponse
  property_count: 25
  slug: fxmacrodata-predictions-response
- name: PressReleasesResponse
  property_count: 8
  slug: fxmacrodata-press-releases-response
- name: RateDifferentialResponse
  property_count: 27
  slug: fxmacrodata-rate-differential-response
- name: ServiceStatusResponse
  property_count: 2
  slug: fxmacrodata-service-status-response
jsonld:
- class_count: 97
  name: Fxmacrodata Context
  property_count: 813
  slug: fxmacrodata-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fxmacrodata.com requiring OAuth.
  name: FXMacroData MCP Server
  slug: fxmacrodata-mcp-yml
modified: '2026-10-17'
name: FXMacroData
nav: Providers
network: true
overview: 'FXMacroData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Announcements API, Calendar API, Commodities API, and 8 more. Tagged areas include Company, Finance, Data, and Foreign Exchange.


  The FXMacroData catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FXMacroData''s developer surface includes CLI, changelog, authentication, support, documentation, API reference, getting-started guide, and 31 more developer resources.'
plans:
- name: FXMacroData Plans Pricing
  plan_count: 3
  slug: fxmacrodata-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: FXMacroData API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: fxmacrodata-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.54
  coverage:
    artifact_dirs: 36
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 62.2
    discoverability: 76.7
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 36.4
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fxmacrodata/fxmacrodata-2026-11-03T132417.png
security:
- kind: authentication
  name: FXMacroData Authentication
  slug: fxmacrodata-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FXMacroData Domain Security
  slug: fxmacrodata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FXMacroData Vulnerability Disclosure
  slug: fxmacrodata-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: fxmacrodata-fetch-announcement-data
  slug: fxmacrodata-fetch-announcement-data
  url: https://artifacts.apis.io/fxmacrodata/skills/fxmacrodata-fetch-announcement-data.md
slug: fxmacrodata
tags:
- Company
- Finance
- Data
- Foreign Exchange
website: https://fxmacrodata.com/
---
