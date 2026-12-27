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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nord Pool Agentic Access
  operation_count: 59
  slug: nordpool-agentic-access
  summary_line: 59 operations
api_count: 2
apis:
- baseURL: https://www.nordpoolgroup.com/en/trading/api/
  baseurl_source: declared
  description: WebSocket API for continuous intraday power trading - clients speak STOMP over secure WebSocket (port 443) to parallel Market Data and Trading services for streaming contracts, order books, and capaci
  name: Nord Pool Intraday Trading API
  slug: nordpool-intraday-trading-api
- description: JSON REST API for day-ahead auction trading - integrated order submission and trade capture across the Nordic and Baltic auctions, CWE auctions, Poland, the GB Half Hourly Auction, and SEM-GB intraday
  name: Nord Pool Auction API
  slug: nordpool-auction-trading-api
- baseURL: https://data-api.nordpoolgroup.com
  baseurl_source: declared
  description: The Auction API from Nord Pool — 14 operation(s) for auction.
  name: Nord Pool Auction API
  phrasing_intents:
  - id: getApiV2AuctionByMarketBidCurvesByRegion
    intent: Get aggregated bidding curves for a region
    question: How do I see supply and demand bid curves that explain a region's spot price?
  - id: getApiV2AuctionCapacitiesByAreas
    intent: Get available transfer capacities between areas
    question: How much power can flow between two areas on a given day?
  - id: getApiV2AuctionCapacitiesYearlyByArea
    intent: Get yearly auction capacities for an area
    question: What were the auction capacities for one area over a full year?
  - id: getApiV2AuctionFlowBasedConstraintsByDomain
    intent: Get flow-based constraints for a domain
    question: What flow-based constraints apply to a region on a given day?
  - id: getApiV2AuctionFlowsByAreas
    intent: Get auction flows between areas
    question: How much power is flowing between specific areas on a given day?
  - id: getApiV2AuctionFlowsYearlyByArea
    intent: Get yearly auction flows for an area
    question: What were the auction flows for one area over a full year?
  - id: getApiV2AuctionPriceIndicesByIndexNames
    intent: Get auction price indices for areas
    question: What are the normalized price indices for a set of areas on a given day?
  - id: getApiV2AuctionPriceIndicesYearlyByIndexName
    intent: Get yearly auction price indices for an area
    question: What were the yearly price indices for one area?
  phrasing_ops: 14
  slug: nordpool-auction-api
- baseURL: https://data-api.nordpoolgroup.com
  baseurl_source: declared
  description: The BalanceMarket API from Nord Pool — 2 operation(s) for balancemarket.
  name: Nord Pool BalanceMarket API
  phrasing_intents:
  - id: getApiV2BalanceMarketManualFrequencyRestorationReservesByAreas
    intent: Get mFRR bids and activation by area
    question: What mFRR bids and activation volumes were accepted in NO1 on a given day?
  - id: getApiV2BalanceMarketManualFrequencyRestorationReservesYearlyByArea
    intent: Get annual mFRR summary for an area
    question: How much mFRR was activated in NO1 over the whole year?
  phrasing_ops: 2
  slug: nordpool-balancemarket-api
- baseURL: https://dataportal-api.nordpoolgroup.com
  baseurl_source: contract
  description: Public day-ahead auction prices and price indices.
  name: Nord Pool Day-Ahead Prices API
  phrasing_intents:
  - id: getDayAheadPrices
    intent: Get day-ahead electricity prices for an area
    question: What were the day-ahead electricity prices in SE3 for a given date?
  - id: getDayAheadPriceIndices
    intent: Get day-ahead price indices for an area
    question: What were the day-ahead price indices for NO2 on a given date?
  phrasing_ops: 2
  slug: nordpool-day-ahead-prices-api
- baseURL: https://data-api.nordpoolgroup.com
  baseurl_source: declared
  description: The Intraday API from Nord Pool — 17 operation(s) for intraday.
  name: Nord Pool Intraday API
  phrasing_intents:
  - id: getApiV2IntradayContractStatisticsByAreas
    intent: Get intraday contract statistics for areas
    question: What volume and value traded in the Nordic intraday market on a given day?
  - id: getApiV2IntradayContractStatisticsTotal
    intent: Get total intraday contract statistics
    question: What is the total intraday volume across all areas for a day?
  - id: getApiV2IntradayContractStatisticsYearlyByArea
    intent: Get yearly intraday contract stats for an area
    question: How did intraday trading volume in NO1 trend over a full year?
  - id: getApiV2IntradayContractStatisticsYearlyTotal
    intent: Get yearly intraday contract stats for all areas
    question: What was the total intraday volume across all areas for a year?
  - id: getApiV2IntradayHourlyStatisticsByAreas
    intent: Get hourly intraday stats for areas
    question: What happened in the intraday market hour by hour for a date?
  - id: getApiV2IntradayHourlyStatisticsTotal
    intent: Get total hourly intraday statistics for a date
    question: How much trading volume happened in the intraday market for each hour on a given day?
  - id: getApiV2IntradayHourlyStatisticsYearlyByArea
    intent: Get yearly hourly stats for an area
    question: How did intraday trading per hour in SE1 look over a year?
  - id: getApiV2IntradayHourlyStatisticsYearlyTotal
    intent: Get yearly total intraday hourly statistics
    question: What were the combined intraday hourly totals across every area for a whole year?
  phrasing_ops: 17
  slug: nordpool-intraday-api
- baseURL: https://data-api.nordpoolgroup.com
  baseurl_source: declared
  description: The PriceCurves API from Nord Pool — 1 operation(s) for pricecurves.
  name: Nord Pool PriceCurves API
  phrasing_intents:
  - id: getApiV2AuctionN2EXDayAheadPriceCurvesUK
    intent: Get UK N2EX day-ahead price curves
    question: What are the aggregated buy and sell curves for the UK N2EX day-ahead auction on a given date?
  phrasing_ops: 1
  slug: nordpool-pricecurves-api
- baseURL: https://data-api.nordpoolgroup.com
  baseurl_source: declared
  description: The System API from Nord Pool — 4 operation(s) for system.
  name: Nord Pool System API
  phrasing_intents:
  - id: getApiV2SystemPrice
    intent: Get the Nordic system price for a day
    question: What is the single Nordic system price for a delivery date?
  - id: getApiV2SystemPriceYearly
    intent: Get the Nordic system price for a year
    question: What single price did the Nordic region clear at each delivery period of 2024?
  - id: getApiV2SystemTurnover
    intent: Get the Nordic system turnover for a day
    question: How much volume traded under the Nordic system price on a day?
  - id: getApiV2SystemTurnoverYearly
    intent: Get Nordic system turnover for a year
    question: How much volume was cleared by the Nordic system price in 2024?
  phrasing_ops: 4
  slug: nordpool-system-api
- baseURL: https://data-api.nordpoolgroup.com
  baseurl_source: declared
  description: The Exchange Rate API from Nord Pool, for exchange rate.
  name: Nord Pool Exchange Rate API
  phrasing_intents:
  - id: getApiV2ExchangeRateDaily
    intent: Get the daily exchange rate for a date
    question: What SEK to EUR exchange rate was used on a specific auction day?
  - id: getApiV2ExchangeRateYearly
    intent: Get yearly exchange rates for a year
    question: What were the yearly exchange rates for a given year?
  phrasing_ops: 2
  slug: nordpool-exchange-rate-api
- baseURL: https://data-api.nordpoolgroup.com
  baseurl_source: declared
  description: The Power System API from Nord Pool, for power system.
  name: Nord Pool Power System API
  phrasing_intents:
  - id: getApiV2CleanHorizonStorageIndexDailyByAreas
    intent: Get daily storage revenue for areas
    question: How much could a 1, 2 or 4-hour storage asset have earned each day in a month?
  - id: getApiV2CleanHorizonStorageIndexMonthlyByAreas
    intent: Get monthly storage revenue for areas
    question: What did the storage index earn per month for a set of areas?
  - id: getApiV2PowerSystemConsumptionForecastsByAreas
    intent: Get electricity consumption forecasts for areas
    question: How much electricity is forecast to be consumed in each area on a given day?
  - id: getApiV2PowerSystemConsumptionForecastsByLocations
    intent: Get daily consumption forecasts by area
    question: What are the electricity consumption forecasts for a location for each delivery period?
  - id: getApiV2PowerSystemConsumptionsByAreas
    intent: Get actual electricity consumption for areas
    question: How much electricity was actually consumed in each area on a given day?
  - id: getApiV2PowerSystemConsumptionsByLocations
    intent: Get actual electricity consumption by area
    question: How much electricity was actually consumed in a country over the day?
  - id: getApiV2PowerSystemConsumptionsYearlyByArea
    intent: Get yearly electricity consumption for an area
    question: What was the total electricity consumption for an area over a year?
  - id: getApiV2PowerSystemConsumptionsYearlyByLocation
    intent: Get yearly electricity consumption for a location
    question: What was the total electricity consumption in a country for the whole year?
  phrasing_ops: 17
  slug: nordpool-power-system-api
artifact_total: 60
asyncapis:
- description: Nord Pool's Intraday Trading API is a genuine WebSocket API. Clients open secure WebSocket connections (port 443) and speak STOMP over them to two web services - a Market Data service (public market d
  name: Nord Pool Intraday Trading API (WebSocket/STOMP)
  slug: nordpool-intraday-asyncapi
- description: ''
  name: Nordpool Webhooks
  slug: nordpool-webhooks
collections:
- collection_type: open
  name: Nord Pool Data Portal API (Public) Auction API
  slug: open-nordpool-auction-api
- collection_type: open
  name: Nord Pool Data Portal API (Public) Auction BalanceMarket API
  slug: open-nordpool-balancemarket-api
- collection_type: open
  name: Nord Pool Data Portal API (Public) Auction Day-Ahead Prices API
  slug: open-nordpool-day-ahead-prices-api
- collection_type: open
  name: Nord Pool Data Portal API (Public) Auction ExchangeRate API
  slug: open-nordpool-exchangerate-api
- collection_type: open
  name: Nord Pool Data Portal API (Public) Auction Intraday API
  slug: open-nordpool-intraday-api
- collection_type: open
  name: Nord Pool Data Portal API (Public) Auction PowerSystem API
  slug: open-nordpool-powersystem-api
- collection_type: open
  name: Nord Pool Data Portal API (Public) Auction PriceCurves API
  slug: open-nordpool-pricecurves-api
- collection_type: open
  name: Nord Pool Data Portal API (Public) Auction System API
  slug: open-nordpool-system-api
- collection_type: open
  name: Nord Pool Market Data API
  slug: open-nordpool
common:
- group: agent
  href: https://artifacts.apis.io/nordpool/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nordpool/rules/nordpool-rules.yml
  title: ''
  type: Spectral
  url: rules/nordpool-rules.yml
- group: design
  href: https://artifacts.apis.io/nordpool/rules/nordpool-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/nordpool-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/nordpool/json-ld/nordpool-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nordpool-context.jsonld
- group: design
  href: https://artifacts.apis.io/nordpool/vocabulary/nordpool-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nordpool-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nordpool/asyncapi/nordpool-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nordpool-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nordpool/data-model/nordpool-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nordpool-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nordpool/security/nordpool-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nordpool-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/nordpool/errors/nordpool-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nordpool-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nordpool/conformance/nordpool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nordpool-conformance.yml
- group: other
  href: https://artifacts.apis.io/nordpool/overlays/nordpool-auction-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nordpool-auction-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nordpool/llms/nordpool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nordpool-llms.txt
- group: auth
  href: https://artifacts.apis.io/nordpool/well-known/nordpool-umm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordpool-umm-security.txt
- group: auth
  href: https://artifacts.apis.io/nordpool/well-known/nordpool-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordpool-security.txt
- group: auth
  href: https://artifacts.apis.io/nordpool/well-known/nordpool-epad-auction-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordpool-epad-auction-api-security.txt
- group: auth
  href: https://artifacts.apis.io/nordpool/well-known/nordpool-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordpool-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/nordpool/well-known/nordpool-dataportal-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordpool-dataportal-api-security.txt
- group: auth
  href: https://artifacts.apis.io/nordpool/well-known/nordpool-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordpool-data-security.txt
- group: auth
  href: https://artifacts.apis.io/nordpool/well-known/nordpool-data-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordpool-data-api-security.txt
- group: auth
  href: https://artifacts.apis.io/nordpool/well-known/nordpool-clearing-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordpool-clearing-security.txt
- group: agent
  href: https://artifacts.apis.io/nordpool/well-known/nordpool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nordpool-well-known.yml
- group: other
  href: https://artifacts.apis.io/nordpool/hosts/nordpool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nordpool-hosts.yml
- group: build
  href: https://artifacts.apis.io/nordpool/integrations/nordpool-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nordpool-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nordpool/vendors/nordpool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nordpool-vendors.yml
- group: build
  href: https://artifacts.apis.io/nordpool/packages/nordpool-packages.yml
  title: ''
  type: SDKs
  url: packages/nordpool-packages.yml
- group: build
  href: https://artifacts.apis.io/nordpool/packages/nordpool-packages.yml
  title: ''
  type: Packages
  url: packages/nordpool-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nordpoolgroup.com/en/About-us/terms-and-conditions-for-useofwebsite/
- group: operate
  title: ''
  type: Support
  url: https://support.nordpoolgroup.com/support/home
- group: company
  title: ''
  type: Newsroom
  url: https://www.nordpoolgroup.com/en/message-center-container/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.nordpoolgroup.com/reference/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://developers.nordpoolgroup.com/reference/welcome
- group: other
  href: https://artifacts.apis.io/nordpool/capabilities/nordpool-capability-edges.yml
  title: Nord Pool Business Capability Map
  type: CapabilityMap
  url: capabilities/nordpool-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nordpool/agentic-access/nordpool-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nordpool-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nordpool/security/nordpool-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nordpool-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nordpool/security/nordpool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nordpool-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nordpool/authentication/nordpool-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nordpool-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nordpool/scopes/nordpool-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nordpool-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.nordpoolgroup.com/
- group: start
  title: ''
  type: Portal
  url: https://developers.nordpoolgroup.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nord-pool
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NordPool
- group: docs
  title: ''
  type: Documentation
  url: https://www.nordpoolgroup.com/en/trading/api/
- group: commercial
  href: https://artifacts.apis.io/nordpool/plans/nordpool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nordpool-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nordpool/rate-limits/nordpool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nordpool-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nordpool/finops/nordpool-finops.yml
  title: ''
  type: FinOps
  url: finops/nordpool-finops.yml
coverage:
  checked: '2026-12-11'
  detail: Access to Nord Pool APIs requires customer membership; documentation states APIs are for members only.
  evidence:
  - status: 200
    url: https://www.nordpoolgroup.com/en/trading/api/
  reason: auth-required
  state: gated
created: '2026-07-11'
description: Nord Pool, part of the Euronext group, operates Europe's leading power exchange, running day-ahead auctions and continuous intraday electricity markets across the Nordics, Baltics, Central Western Europe, and the UK. Its Market Data API delivers day-ahead prices, kWh-level electricity rates by bidding area, volumes, capacities, flows, and power system data, while WebSocket and REST trading APIs serve exchange members.
finops:
- has_sources: true
  method: generated
  name: Nord Pool Finops
  primary_unit: ''
  service_category: Market Data and Financial Services
  slug: nordpool-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nordpool.png
json_schemas:
- name: ApiAuctionCapacity
  property_count: 11
  slug: nordpool-api-auction-capacity
- name: ApiAuctionPriceIndex
  property_count: 16
  slug: nordpool-api-auction-price-index
- name: ApiAuctionPrice
  property_count: 14
  slug: nordpool-api-auction-price
- name: ApiAuctionVolume
  property_count: 14
  slug: nordpool-api-auction-volume
- name: ApiAuctionYearlyPrice
  property_count: 14
  slug: nordpool-api-auction-yearly-price
- name: ApiAuctionYearlyVolume
  property_count: 13
  slug: nordpool-api-auction-yearly-volume
- name: ApiDeliveryAreaMarketHourlyStatistic
  property_count: 7
  slug: nordpool-api-delivery-area-market-hourly-statistic
- name: ApiDeliveryAreaMarketStatistic
  property_count: 7
  slug: nordpool-api-delivery-area-market-statistic
- name: ApiDeliveryAreaMarketYearlyStatistic
  property_count: 7
  slug: nordpool-api-delivery-area-market-yearly-statistic
- name: ApiExchangeRate
  property_count: 4
  slug: nordpool-api-exchange-rate
- name: ApiExchange
  property_count: 10
  slug: nordpool-api-exchange
- name: ApiMfrr
  property_count: 7
  slug: nordpool-api-mfrr
- name: ApiOrderbook
  property_count: 8
  slug: nordpool-api-orderbook
- name: ApiSystemPrice
  property_count: 12
  slug: nordpool-api-system-price
- name: ApiSystemTurnover
  property_count: 12
  slug: nordpool-api-system-turnover
- name: ApiSystemYearlyPrice
  property_count: 12
  slug: nordpool-api-system-yearly-price
- name: ApiSystemYearlyTurnover
  property_count: 11
  slug: nordpool-api-system-yearly-turnover
- name: ApiTotalMarketStatistic
  property_count: 6
  slug: nordpool-api-total-market-statistic
- name: ApiUkPriceCurve
  property_count: 8
  slug: nordpool-api-uk-price-curve
- name: ApiYearlyConsumptionByArea
  property_count: 10
  slug: nordpool-api-yearly-consumption-by-area
- name: ApiYearlyConsumptionByLocation
  property_count: 12
  slug: nordpool-api-yearly-consumption-by-location
- name: ApiYearlyExchangeRate
  property_count: 4
  slug: nordpool-api-yearly-exchange-rate
- name: ApiYearlyExchange
  property_count: 10
  slug: nordpool-api-yearly-exchange
- name: ApiYearlyMfrr
  property_count: 11
  slug: nordpool-api-yearly-mfrr
- name: ApiYearlyProductionByArea
  property_count: 10
  slug: nordpool-api-yearly-production-by-area
- name: ApiYearlyProductionByLocation
  property_count: 12
  slug: nordpool-api-yearly-production-by-location
- name: DayAheadPrices
  property_count: 9
  slug: nordpool-day-ahead-prices
- name: TopLevelPublicIntradayOrderContract
  property_count: 8
  slug: nordpool-top-level-public-intraday-order-contract
jsonld:
- class_count: 120
  name: Nordpool Context
  property_count: 201
  slug: nordpool-context
layout: provider
modified: '2026-07-11'
name: Nord Pool
nav: Providers
network: true
overview: 'Nord Pool publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Intraday Trading API, Auction API, BalanceMarket API, and 7 more. Tagged areas include Day-Ahead Prices, Electricity, Energy Markets, Power Exchange, and Intraday Trading.


  The Nord Pool catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Nord Pool''s developer surface includes support, getting-started guide, API reference, authentication, developer portal, documentation, and 39 more developer resources.'
plans:
- name: Nord Pool Plans Pricing
  plan_count: 5
  slug: nordpool-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Nord Pool Rate Limits
  slug: nordpool-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Nord Pool — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: nordpool-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Nord Pool API Rules
  rule_count: 65
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 8
  slug: nordpool-rules
scopes:
- name: Nord Pool Scopes
  scope_count: 1
  slug: nordpool-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 13.2
      score: 32.4
      weight: 0.15
    base: 50.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.98
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 66.7
    discoverability: 85.7
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 8
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nordpool/nordpool-2026-08-07T185517.png
security:
- kind: authentication
  name: Nord Pool Authentication
  slug: nordpool-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Nord Pool Domain Security
  slug: nordpool-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nord Pool Vulnerability Disclosure
  slug: nordpool-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nordpool
tags:
- Day-Ahead Prices
- Electricity
- Energy Markets
- Power Exchange
- Intraday Trading
- Market Data
- Europe
- Real-Time
website: https://www.nordpoolgroup.com/
---
