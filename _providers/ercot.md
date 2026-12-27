---
access_model:
  confidence: high
  label: Free · Self-serve registration
  onboarding: self-serve
  pricing: free
  public: true
  source:
  - authentication
  - documentation
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Energy Storage Resource public data, launched May 29, 2025 per the ERCOT Public Data API release notes, beginning with four-second ESR charging MW telemetry (GET /rptesr-m/4_sec_esr_charging_mw). Docu
  name: ERCOT ESR Public Data API
  slug: ercot-esr-public-data-api
- description: ERCOT's SOAP web-services estate for Nodal market participants — the Market Information Service, Market Transaction Service (bid and offer submission via BidSet), Resource Parameter Transaction Servic
  name: ERCOT Web Services (EWS)
  slug: ercot-web-services
- description: SOAP API over MarkeTrak, ERCOT's retail-market issue tracking system, supporting QueryList, QueryDetail, Update, and Submit operations against retail transaction issues. Applications must pass ERCOT c
  name: ERCOT MarkeTrak API
  slug: ercot-marketrak-api
- description: 'SOAP web service supporting Texas Standard Electronic Transactions (TX SET) between ERCOT, Transmission and Distribution Service Providers, and Retail Electric Providers — the machinery behind retail '
  name: ERCOT Retail API
  slug: ercot-retail-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: The EMIL Products API from ERCOT — 3 operation(s) for emil products.
  name: ERCOT EMIL Products API
  phrasing_intents:
  - id: getProduct
    intent: List report artifacts for an EMIL product
    question: What report files are available for a given EMIL product?
  - id: getProductHistory
    intent: List archived reports for an EMIL product
    question: Where can I find past archived reports for an EMIL product?
  - id: getListForProducts
    intent: List all EMIL products
    question: Which EMIL products are currently active and public?
  phrasing_ops: 3
  slug: ercot-emil-products-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Hourly Resource Outage Capacity</b><br/><br/>This report includes all approved and accepted Planned, Forced and Maintenance Resource outages EXCEPT Resource outages for retirement of old equipment,
  name: ERCOT NP3 233 CD API
  phrasing_intents:
  - id: getData_101
    intent: Get hourly resource outage capacity
    question: How much generation capacity is out of service by zone for each hour?
  phrasing_ops: 1
  slug: ercot-np3-233-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Seven-Day Load Forecast by Model and Weather Zone</b><br/><br/>Hourly system-wide Mid-Term Load Forecasts (MTLFs) for all forecast models with an indicator for which forecast was in use by ERCOT at
  name: ERCOT NP3 565 CD API
  phrasing_intents:
  - id: getData_100
    intent: Get seven-day load forecasts by weather zone
    question: What does the seven-day load forecast look like for each ERCOT weather zone?
  phrasing_ops: 1
  slug: ercot-np3-565-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Seven-Day Load Forecast by Model and Study Area</b><br/><br/>Forecasted hourly demands by Study Area, for the current day plus the next seven days.
  name: ERCOT NP3 566 CD API
  phrasing_intents:
  - id: getData_99
    intent: Get seven-day load forecasts by model and study area
    question: What is the seven-day load forecast for a study area using a particular model?
  phrasing_ops: 1
  slug: ercot-np3-566-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>2-Day Real Time Gen and Load Data Reports</b><br/><br/>This report will contain all 48 Hour disclosure data related to Real Time. The following individual files are included in the report:NP3-919-E
  name: ERCOT NP3 910 ER API
  phrasing_intents:
  - id: getData_83
    intent: Get 2-day west output schedule
    question: What is the 2-day-ahead west output schedule for a given day?
  - id: getData_84
    intent: Get 2-day south output schedule
    question: What does the 2-day-ahead south output schedule look like?
  - id: getData_85
    intent: Get 2-day north output schedule
    question: What is the 2-day-ahead north output schedule?
  - id: getData_86
    intent: Get 2-day Houston output schedule
    question: What does the 2-day-ahead Houston output schedule show?
  - id: getData_87
    intent: Get the 2-day aggregated output schedule
    question: What is the overall 2-day-ahead aggregated output schedule?
  - id: getData_88
    intent: Get 2-day west load summary
    question: What is the 2-day-ahead west load summary?
  - id: getData_89
    intent: Get 2-day south load summary
    question: What does the 2-day-ahead south load summary show?
  - id: getData_90
    intent: Get 2-day north load summary
    question: What is the 2-day-ahead north load summary?
  phrasing_ops: 16
  slug: ercot-np3-910-er-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>2-Day Ancillary Services Reports</b><br/><br/>This report will contain all 48 Hour disclosure data related to DAM. The following individual files are included in the report:NP3-959-EX 48-hour Aggre
  name: ERCOT NP3 911 ER API
  phrasing_intents:
  - id: getData_57
    intent: Get 2-day self-arranged RRSUFR
    question: Can I see self-arranged upward regulation for two days ahead?
  - id: getData_58
    intent: Get 2-day self-arranged RRSPFR
    question: Can I see self-arranged spinning reserve for two days ahead?
  - id: getData_59
    intent: Get 2-day self-arranged RRSFFR
    question: Can I see self-arranged frequency response for two days ahead?
  - id: getData_60
    intent: Get 2-day self-arranged REGUP ancillary service data
    question: What was the 2-day self-arranged reserve up offer price for a day?
  - id: getData_61
    intent: Get 2-day self-arranged REGDN
    question: Can I see self-arranged downward regulation for two days ahead?
  - id: getData_62
    intent: Get 2-day self-arranged NSPNM ancillary service data
    question: What was the 2-day self-arranged network spinning reserve net market offer price?
  - id: getData_63
    intent: Get 2-day self-arranged NSPIN ancillary service data
    question: What was the 2-day self-arranged network spinning reserve in offer price?
  - id: getData_64
    intent: Get 2-day self-arranged ECRSS
    question: Can I see self-arranged emergency capacity for two days ahead?
  phrasing_ops: 26
  slug: ercot-np3-911-er-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: '<b>60-Day SCED Disclosure Reports</b><br/><br/>This report will contain all 60 day disclosure data related to SCED. The following individual files are included in the report: NP3-967-EX 61-day QSE-spe'
  name: ERCOT NP3 965 ER API
  phrasing_intents:
  - id: getData_51
    intent: Get 60-day SCED net energy for generators
    question: How much net energy did a generation resource deliver over the last 60 SCED intervals?
  - id: getData_52
    intent: Get 60-day QSE self-arranged ancillary service bids
    question: What ancillary service bids did a QSE self-arrange in SCED over 60 days?
  - id: getData_53
    intent: Get 60-day SCED generation resource data
    question: Can I pull the 60-day SCED generation resource data for a specific resource?
  - id: getData_54
    intent: Get 60-day SCED demand-side resources load data
    question: What was the total demand-side resources load in the 60-day SCED data?
  - id: getData_55
    intent: Get 60-day load resource data in SCED
    question: What were the SCED bid curves for a load resource over the last 60 days?
  - id: getData_56
    intent: Summarize HDL and LDL manual overrides
    question: Which participants manually overrode their HDL and LDL values?
  phrasing_ops: 6
  slug: ercot-np3-965-er-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: '<b>60-Day DAM Disclosure Reports</b><br/><br/>This report will contain all 60 day disclosure data related to DAM. The following individual files are included in the report: NP3-974-EX 61-day QSE-speci'
  name: ERCOT NP3 966 ER API
  phrasing_intents:
  - id: getData_38
    intent: Get a QSE's self-arranged ancillary service data
    question: How much ancillary service did a QSE self-arrange for a given day?
  - id: getData_39
    intent: List PTP obligation option awards
    question: Which QSEs won PTP obligation option awards?
  - id: getData_40
    intent: List PTP obligation options
    question: What PTP obligation options were submitted by a QSE?
  - id: getData_41
    intent: List PTP obligation bids
    question: Which QSEs bid on PTP obligation?
  - id: getData_42
    intent: List PTP obligation bid awards
    question: Which PTP obligation bids were awarded?
  - id: getData_43
    intent: Get 60-day DAM load resource data
    question: What load resource data is available for a given date?
  - id: getData_44
    intent: Get 60-day DAM load resource AS offers
    question: What ancillary service offers did load resources submit?
  - id: getData_45
    intent: Get 60-day DAM generation resource data
    question: What generation resource data is available for a given date?
  phrasing_ops: 13
  slug: ercot-np3-966-er-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>60-Day SASM Disclosure Reports</b><br/><br/>This report will contain all 60 day disclosure data related to SASM for Generation and Load Resources. The following individual files are included in the
  name: ERCOT NP3 990 EX API
  phrasing_intents:
  - id: getData_34
    intent: List 60-day load resource offers
    question: What load resources were offered in the 60-day SASM?
  - id: getData_35
    intent: List 60-day load offer awards
    question: Which load offers were awarded in the 60-day SASM?
  - id: getData_36
    intent: List 60-day generation resource offers
    question: What generation resources were offered in the 60-day SASM?
  - id: getData_37
    intent: List 60-day generation offer awards
    question: Which generation offers were awarded in the 60-day SASM?
  phrasing_ops: 4
  slug: ercot-np3-990-ex-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>60-Day COP All Updates</b><br/><br/>This report will contain all iterative Current Operating Plan (COP) submissions where a change has occurred for the operating day. Previously named 60-Day Curren
  name: ERCOT NP3 991 EX API
  phrasing_intents:
  - id: getData_33
    intent: List 60-day capacity offers
    question: What 60-day capacity offers were submitted by a QSE?
  phrasing_ops: 1
  slug: ercot-np3-991-ex-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Load Distribution Factors</b><br/><br/>Load forecast distribution factors from which Market Participants can calculate Load at the Electrical Bus level by hour for the next seven days.
  name: ERCOT NP4 159 CD API
  phrasing_intents:
  - id: getData_32
    intent: Get load distribution factors
    question: What load distribution factors were posted for a substation on a given day?
  phrasing_ops: 1
  slug: ercot-np4-159-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: '<b>Total Ancillary Service Offers</b><br/><br/>The total quantity in MW of Offers per Ancillary Service per hour from the Day-Ahead Market for the last thirty days on a daily basis which includes the '
  name: ERCOT NP4 179 CD API
  phrasing_intents:
  - id: getData_31
    intent: Get total ancillary service offers
    question: What total ancillary service offers were submitted for a delivery date?
  phrasing_ops: 1
  slug: ercot-np4-179-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>DAM Hourly LMPs</b><br/><br/>The Hourly Locational Marginal Prices per electrical bus from the Day-Ahead Market for the last thirty days on a daily basis.
  name: ERCOT NP4 183 CD API
  phrasing_intents:
  - id: getData_30
    intent: Get day-ahead hourly locational marginal prices
    question: What were the hourly locational marginal prices for a bus on a given day?
  phrasing_ops: 1
  slug: ercot-np4-183-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>DAM Clearing Prices for Capacity</b><br/><br/>The Market Clearing Prices for Capacity for all Ancillary Services from the Day-Ahead Market for the last thirty days on a daily basis.
  name: ERCOT NP4 188 CD API
  phrasing_intents:
  - id: getData_29
    intent: Get day-ahead capacity clearing prices
    question: What were the day-ahead market capacity clearing prices for a given hour?
  phrasing_ops: 1
  slug: ercot-np4-188-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>DAM Settlement Point Prices</b><br/><br/>The Settlement Point Prices for all Resource Nodes, Load Zones, and Trading Hubs from the Day-Ahead Market for the last thirty days on a daily basis.
  name: ERCOT NP4 190 CD API
  phrasing_intents:
  - id: getData_28
    intent: Get day-ahead market settlement point prices
    question: What were the day-ahead market prices at a settlement point for a given hour?
  phrasing_ops: 1
  slug: ercot-np4-190-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>DAM Shadow Prices</b><br/><br/>The active and binding constraints as well as the associated shadow prices from the Day-Ahead Market for the last thirty days on a daily basis.
  name: ERCOT NP4 191 CD API
  phrasing_intents:
  - id: getData_27
    intent: Get day-ahead market shadow prices
    question: What shadow price did a transmission constraint carry in the day-ahead market?
  phrasing_ops: 1
  slug: ercot-np4-191-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>DAM Price Corrections</b><br/><br/>Day-Ahead Market price corrections.
  name: ERCOT NP4 196 M API
  phrasing_intents:
  - id: getData_24
    intent: List day-ahead market price corrections for SPP
    question: Which energy nodes had day-ahead spot price corrections?
  - id: getData_25
    intent: List day-ahead market price corrections for MCPC
    question: What were the day-ahead market price corrections for the energy imbalance price?
  - id: getData_26
    intent: List day-ahead market price corrections for EBLMP
    question: Which bus-level energy imbalance price corrections were issued?
  phrasing_ops: 3
  slug: ercot-np4-196-m-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>RTM Price Corrections</b><br/><br/>Real-Time Market price corrections.
  name: ERCOT NP4 197 M API
  phrasing_intents:
  - id: getData_18
    intent: List real-time SPP price corrections
    question: Which real-time locational marginal price corrections were issued for a settlement point?
  - id: getData_19
    intent: List real-time SP LMP price corrections
    question: What were the corrected real-time nodal LMPs for a settlement point?
  - id: getData_20
    intent: List real-time SOG price corrections
    question: Which real-time SOG prices were corrected for a resource?
  - id: getData_21
    intent: List real-time LMP price corrections
    question: Which RTU prices were corrected on a particular meter?
  - id: getData_22
    intent: List real-time shadow price corrections
    question: Which real-time shadow prices were corrected for a transmission constraint?
  - id: getData_23
    intent: List real-time EB LMP price corrections
    question: What were the corrected real-time energy bus LMPs?
  phrasing_ops: 6
  slug: ercot-np4-197-m-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>DAM Ancillary Service Plan</b><br/><br/>Ancillary Service requirements by type and quantity for each hour of the current day plus the next 6 days.
  name: ERCOT NP4 33 CD API
  phrasing_intents:
  - id: getData_17
    intent: Get the day-ahead ancillary service plan
    question: What was the day-ahead ancillary service plan for a given hour?
  phrasing_ops: 1
  slug: ercot-np4-33-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>DAM System Lambda</b><br/><br/>System lambda of each successful DAM.
  name: ERCOT NP4 523 CD API
  phrasing_intents:
  - id: getData_16
    intent: Get day-ahead system lambda values
    question: What is the system lambda for each hour of a day-ahead auction?
  phrasing_ops: 1
  slug: ercot-np4-523-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Wind Power Production - Hourly Averaged Actual and Forecasted Values</b><br/><br/>This report is posted every hour and includes System-wide and Regional actual hourly averaged wind power production
  name: ERCOT NP4 732 CD API
  phrasing_intents:
  - id: getData_15
    intent: Get hourly wind power actuals and forecasts
    question: What was the actual wind power generation in ERCOT hourly?
  phrasing_ops: 1
  slug: ercot-np4-732-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Wind Power Production - Actual 5-Minute Averaged Values</b><br/><br/>This report is posted every 5 minutes and includes System-wide and Regional actual 5-min averaged wind power production for a ro
  name: ERCOT NP4 733 CD API
  phrasing_intents:
  - id: getData_14
    intent: Get wind power production values
    question: What wind generation was recorded in each load zone over a period?
  phrasing_ops: 1
  slug: ercot-np4-733-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Solar Power Production - Hourly Averaged Actual and Forecasted Values</b><br/><br/>This report includes System-wide actual hourly averaged solar power production, STPPF, PVGRPP, and COP HSLs for On
  name: ERCOT NP4 737 CD API
  phrasing_intents:
  - id: getData_13
    intent: Get hourly solar power actual and forecast values
    question: What was the actual solar generation in ERCOT for a given day?
  phrasing_ops: 1
  slug: ercot-np4-737-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Solar Power Production - Actual 5-Minute Averaged Values</b><br/><br/>This report is posted every 5 minutes and includes System-wide actual 5-minute averaged solar power production for On-Line PVGR
  name: ERCOT NP4 738 CD API
  phrasing_intents:
  - id: getData_12
    intent: Get actual solar power production values
    question: What was the actual solar generation across ERCOT this morning?
  phrasing_ops: 1
  slug: ercot-np4-738-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Wind Power Production - Hourly Averaged Actual and Forecasted Values by Geographical Region</b><br/><br/>This report is posted every hour and includes System-wide and Geographic Regional actual hou
  name: ERCOT NP4 742 CD API
  phrasing_intents:
  - id: getData_11
    intent: Get forecast and actual wind power by region
    question: What did wind power production actually look like versus forecasted by ERCOT region?
  phrasing_ops: 1
  slug: ercot-np4-742-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Wind Power Production - Actual 5-Minute Averaged Values by Geographical Region</b><br/><br/>This report is posted every 5 minutes and includes System-wide and Geographic Regional actual 5-minute av
  name: ERCOT NP4 743 CD API
  phrasing_intents:
  - id: getData_10
    intent: Get wind power production by region
    question: What wind power was produced across ERCOT regions in the past hour?
  phrasing_ops: 1
  slug: ercot-np4-743-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Solar Power Production - Hourly Averaged Actual and Forecasted Values by Geographical Region</b><br/><br/>This report is posted every hour and includes System-wide and geographic regional hourly av
  name: ERCOT NP4 745 CD API
  phrasing_intents:
  - id: getData_9
    intent: Get hourly solar generation by region
    question: How much solar power was generated hourly across ERCOT regions?
  phrasing_ops: 1
  slug: ercot-np4-745-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Solar Power Production - Actual 5-Minute Averaged Values by Geographical Region</b><br/><br/>This report is posted every 5 minutes and includes system-wide and geographic regional 5-minute averaged
  name: ERCOT NP4 746 CD API
  phrasing_intents:
  - id: getData_8
    intent: Get actual solar generation by region
    question: How much solar power is being generated across ERCOT regions right now?
  phrasing_ops: 1
  slug: ercot-np4-746-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>SCED System Lambda</b><br/><br/>System lambda of each successful SCED.
  name: ERCOT NP6 322 CD API
  phrasing_intents:
  - id: getData_7
    intent: Get SCED system lambda values
    question: What is the system lambda at each SCED timepoint?
  phrasing_ops: 1
  slug: ercot-np6-322-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Actual System Load by Weather Zone</b><br/><br/>Report of Actual hourly load data by weather zone and ERCOT total.
  name: ERCOT NP6 345 CD API
  phrasing_intents:
  - id: getData_6
    intent: Get actual system load by weather zone
    question: What was the actual system load in each ERCOT weather zone for a given day?
  phrasing_ops: 1
  slug: ercot-np6-345-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Actual System Load by Forecast Zone</b><br/><br/>A daily report of Actual System Load by Forecast Zone for each hour of the previous operating day.
  name: ERCOT NP6 346 CD API
  phrasing_intents:
  - id: getData_5
    intent: Get actual system load by forecast zone
    question: What is the actual system load for each ERCOT forecast zone?
  phrasing_ops: 1
  slug: ercot-np6-346-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>LMPs by Electrical Bus</b><br/><br/>The Locational Marginal Price for each Electrical Bus, normally produced by SCED every five minutes.
  name: ERCOT NP6 787 CD API
  phrasing_intents:
  - id: getData_4
    intent: Get locational marginal prices by electrical bus
    question: What is the locational marginal price at a specific bus?
  phrasing_ops: 1
  slug: ercot-np6-787-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>LMPs by Resource Nodes, Load Zones and Trading Hubs</b><br/><br/>The Locational Marginal Price for each Settlement Point, normally produced by SCED every five minutes.
  name: ERCOT NP6 788 CD API
  phrasing_intents:
  - id: getData_3
    intent: Get locational marginal prices by node or hub
    question: What are the locational marginal prices for a trading hub?
  phrasing_ops: 1
  slug: ercot-np6-788-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: '<b>SCED Shadow Prices and Binding Transmission Constraints</b><br/><br/>The report for Shadow Prices of binding/violated constraints in SCED. The report shows the contingency name, overloaded element '
  name: ERCOT NP6 86 CD API
  phrasing_intents:
  - id: getData_2
    intent: Get SCED shadow prices and binding constraints
    question: What are the shadow prices and binding transmission constraints for a given time?
  phrasing_ops: 1
  slug: ercot-np6-86-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>Settlement Point Prices at Resource Nodes, Hubs and Load Zones</b><br/><br/>Settlement Point Price for each Settlement Point, produced from SCED LMPs every 15 minutes.
  name: ERCOT NP6 905 CD API
  phrasing_intents:
  - id: getData_1
    intent: Get nodal and hub prices
    question: What were the settlement point prices at a hub or load zone?
  phrasing_ops: 1
  slug: ercot-np6-905-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: <b>RTD Indicative LMPs by Resource Nodes, Load Zones and Hubs</b><br/><br/>This report is posted after every Look Ahead RTD run and includes indicative LMPs at Resource Nodes, Hub LMPs and Load Zone f
  name: ERCOT NP6 970 CD API
  phrasing_intents:
  - id: getData
    intent: Get real-time indicative LMPs by node or hub
    question: What is the real-time indicative LMP for a node or hub?
  phrasing_ops: 1
  slug: ercot-np6-970-cd-api
- baseURL: https://api.ercot.com/api/public-reports
  baseurl_source: declared
  description: The Versioning API from ERCOT — 1 operation(s) for versioning.
  name: ERCOT Versioning API
  phrasing_intents:
  - id: getVersion
    intent: Get the current public API version
    question: Which version of the ERCOT Public API is currently live?
  phrasing_ops: 1
  slug: ercot-versioning-api
artifact_total: 52
asyncapis:
- description: ''
  name: Ercot Ews Notifications
  slug: ercot-ews-notifications
collections:
- collection_type: open
  name: ERCOT Public API Client/Developer Documentation
  slug: open-ercot-public-data-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ercot.com/news
- group: other
  href: https://artifacts.apis.io/ercot/capabilities/ercot-capability-edges.yml
  title: ERCOT Business Capability Map
  type: CapabilityMap
  url: capabilities/ercot-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ercot/overlays/ercot-public-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ercot-public-data-api-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ercot/ews-client/issues
- group: auth
  href: https://artifacts.apis.io/ercot/security/ercot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ercot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ercot/authentication/ercot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ercot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ercot/scopes/ercot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ercot-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ercot/well-known/ercot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ercot-well-known.yml
- group: other
  href: https://artifacts.apis.io/ercot/well-known/ercot-openid-configuration.json
  title: ''
  type: OpenIDConfiguration
  url: well-known/ercot-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/ercot/conventions/ercot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ercot-conventions.yml
- group: design
  href: https://artifacts.apis.io/ercot/errors/ercot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ercot-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/ercot/rate-limits/ercot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ercot-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ercot/lifecycle/ercot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ercot-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.ercot.com/applications/pubapi/deprecation-notices/
- group: operate
  href: https://artifacts.apis.io/ercot/changelog/ercot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ercot-changelog.yml
- group: design
  href: https://artifacts.apis.io/ercot/conformance/ercot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ercot-conformance.yml
- group: design
  href: https://artifacts.apis.io/ercot/data-model/ercot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ercot-data-model.yml
- group: build
  href: https://artifacts.apis.io/ercot/packages/ercot-packages.yml
  title: ''
  type: Packages
  url: packages/ercot-packages.yml
- group: agent
  href: https://artifacts.apis.io/ercot/mcp/ercot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ercot-mcp.yml
- group: build
  href: https://artifacts.apis.io/ercot/mcp/ercot-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ercot-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/ercot/asyncapi/ercot-ews-notifications.yml
  title: ''
  type: Webhooks
  url: asyncapi/ercot-ews-notifications.yml
- group: agent
  href: https://artifacts.apis.io/ercot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ercot/llms/ercot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ercot-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.ercot.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ercot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ercot.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apiexplorer.ercot.com/api-details#api=pubapi-apim-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ercot.com/applications/pubapi/user-guide/registration-and-authentication/
- group: other
  title: ''
  type: APIExplorer
  url: https://apiexplorer.ercot.com/
- group: start
  title: ''
  type: SignUp
  url: https://apiexplorer.ercot.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.ercot.com/support/support/
- group: operate
  title: ''
  type: Community
  url: https://developer.ercot.com/discussion_forums/discussion/
- group: commercial
  title: ''
  type: Plans
  url: https://apiexplorer.ercot.com/products
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ercot.com/help/terms/data-portal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ercot.com/help/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ercot
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ercot/api-specs
- group: other
  title: ''
  type: OpenData
  url: https://data.ercot.com/
- group: other
  title: ''
  type: OpenData
  url: https://www.ercot.com/mp/data-products
- group: operate
  title: ''
  type: Issues
  url: https://github.com/ercot/api-specs/issues
- group: other
  href: https://artifacts.apis.io/ercot/privacy/ercot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ercot-privacy-policy.yml
created: '2026-07-27'
description: 'The Electric Reliability Council of Texas (ERCOT) is the independent system operator that manages the flow of electric power to roughly 27 million Texas customers on the ERCOT Interconnection, running the wholesale Day-Ahead and Real-Time energy markets, ancillary services, congestion revenue rights, and retail switching for the competitive Texas market. Its home market is the United States (Texas). ERCOT sits at the wholesale/system-operator layer of the energy value chain, upstream of the transmission and distribution utilities (Oncor, CenterPoint, AEP Texas, TNMP) and the retail electric providers that serve end customers. Its API posture is a clean split: market and grid data are genuinely open — ERCOT publishes a real, versioned OpenAPI 3.0 for the Public Data API covering 106 EMIL data-product endpoints (locational marginal prices, settlement point prices, system load, wind and solar production, ancillary services, outage capacity), and the Market Information System still
  serves public report archives anonymously with no account at all. Consumer energy data is a different story: ERCOT operates no consumer usage API and implements no Green Button / ESPI surface. Texas residential interval data lives in Smart Meter Texas, which is operated by the joint Transmission and Distribution Utilities under PUCT oversight, not by ERCOT. The market-participant SOAP estate (ERCOT Web Services, MarkeTrak, Retail API) is documented publicly on GitHub but reachable only by certified market participants.'
layout: provider
modified: '2026-10-06'
name: ERCOT
nav: Providers
network: true
overview: 'ERCOT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including EMIL Products API, NP3 233 CD API, NP3 565 CD API, and 38 more. Tagged areas include Energy, United States, Electricity, Energy Markets, and Grid.


  The ERCOT catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ERCOT''s developer surface includes engineering blog, authentication, changelog, documentation, API reference, getting-started guide, signup flow, and 34 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 2
  name: ERCOT Rate Limits
  slug: ercot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ERCOT API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 7
  slug: ercot-rules
scopes:
- name: ERCOT Scopes
  scope_count: 3
  slug: ercot-scopes
  summary_line: 3 scopes · password
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 47.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.66
  coverage:
    artifact_dirs: 31
    catalog_earned: 42.5
    catalog_earned_first_party: 8.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 59.4
    developer_ergonomics: 57.6
    discoverability: 60.7
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ercot/ercot-2026-08-07T164957.png
security:
- kind: authentication
  name: ERCOT Authentication
  slug: ercot-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: ERCOT Domain Security
  slug: ercot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Authenticate to the ERCOT Public Data API and discover data products
  slug: ercot-authenticate-and-discover
  url: https://artifacts.apis.io/ercot/skills/ercot-authenticate-and-discover.md
- name: Harvest ERCOT 60-day SCED and DAM disclosure reports and historic archives
  slug: ercot-harvest-60-day-disclosures
  url: https://artifacts.apis.io/ercot/skills/ercot-harvest-60-day-disclosures.md
- name: Query ERCOT day-ahead and real-time market prices
  slug: ercot-query-market-prices
  url: https://artifacts.apis.io/ercot/skills/ercot-query-market-prices.md
- name: Track ERCOT system load, wind and solar production, and outage capacity
  slug: ercot-track-load-and-renewables
  url: https://artifacts.apis.io/ercot/skills/ercot-track-load-and-renewables.md
slug: ercot
tags:
- Energy
- United States
- Electricity
- Energy Markets
- Grid
- System Operator
- Texas
- Renewables
- Demand Response
- Open Data
- ERCOT
website: https://www.ercot.com/
---
