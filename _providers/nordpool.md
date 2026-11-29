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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-11-28'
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
- baseURL: https://www.nordpoolgroup.com/en/trading/api/
  baseurl_source: declared
  description: The Exchange Rate API from Nord Pool — 2 operation(s) for exchange rate.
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
- baseURL: https://www.nordpoolgroup.com/en/trading/api/
  baseurl_source: declared
  description: The Power System API from Nord Pool — 17 operation(s) for power system.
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
artifact_total: 29
asyncapis:
- description: Nord Pool's Intraday Trading API is a genuine WebSocket API. Clients open secure WebSocket connections (port 443) and speak STOMP over them to two web services - a Market Data service (public market d
  name: Nord Pool Intraday Trading API (WebSocket/STOMP)
  slug: nordpool-intraday-asyncapi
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
- group: other
  href: https://artifacts.apis.io/nordpool/capabilities/nordpool-capability-edges.yml
  title: ''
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
layout: provider
modified: '2026-07-11'
name: Nord Pool
nav: Providers
network: true
overview: 'Nord Pool publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Intraday Trading API, Auction API, BalanceMarket API, and 7 more. Tagged areas include Day-Ahead Prices, Electricity, Energy Markets, Power Exchange, and Intraday Trading.


  The Nord Pool catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nord Pool''s developer surface includes authentication, developer portal, documentation, and 11 more developer resources.'
plans:
- name: Nord Pool Plans Pricing
  plan_count: 5
  slug: nordpool-plans-pricing
random_paper: 19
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
scopes:
- name: Nord Pool Scopes
  scope_count: 1
  slug: nordpool-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.32
      facet: regulatory
      mean: 13.2
      score: 28.7
      weight: 0.15
    base: 35.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 63.5
    developer_ergonomics: 38.1
    discoverability: 66.1
    operational_transparency: 21.4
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
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
