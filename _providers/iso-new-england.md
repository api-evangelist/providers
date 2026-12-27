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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ISO New England Agentic Access
  operation_count: 489
  slug: iso-new-england-agentic-access
  summary_line: 489 operations
api_count: 1
apis:
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /actualinterchange in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Actualinterchange API
  phrasing_intents:
  - id: getActualinterchange
    intent: Get the default actual interchange resource
    question: Where do I start to get actual interchange data?
  - id: getActualinterchangeCurrent
    intent: Get current actual interchange for all locations
    question: What is the current actual interchange across all locations right now?
  - id: getActualinterchangeDayByDay
    intent: Get actual interchange for a day
    question: What was the actual interchange for a specific day?
  - id: getActualinterchangeInfo
    intent: Get actual interchange service info
    question: What does the actual interchange service offer?
  phrasing_ops: 4
  slug: iso-new-england-actualinterchange-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /ams in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Ams API
  phrasing_intents:
  - id: getAms
    intent: Get the AMS service info
    question: What does the AMS service info contain?
  - id: getAmsCurrent
    intent: Get today's AMS data
    question: What regulation offers were posted today?
  - id: getAmsDayByDay
    intent: Get a day's AMS offers
    question: What regulation offers were posted on a specific day?
  - id: getAmsInfo
    intent: Get AMS web service metadata
    question: What metadata does the AMS web service publish about itself?
  phrasing_ops: 4
  slug: iso-new-england-ams-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /capacityscarcitycondition in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Capacityscarcitycondition API
  phrasing_intents:
  - id: getCapacityscarcitycondition
    intent: Get the default capacity scarcity condition resource
    question: Which endpoint gives me the default capacity scarcity condition resource?
  - id: getCapacityscarcityconditionCurrent
    intent: Get today's capacity scarcity condition report
    question: What is the current capacity scarcity condition report?
  - id: getCapacityscarcityconditionDayByDay
    intent: Get capacity scarcity conditions for one day
    question: What capacity scarcity conditions were in effect on a specific day?
  - id: getCapacityscarcityconditionInfo
    intent: Get service info for the capacity scarcity condition report
    question: Where can I find the service info for the capacity scarcity condition report?
  - id: getCapacityscarcityconditionMonthByMonth
    intent: Get a month of capacity scarcity conditions
    question: Which capacity scarcity conditions occurred across a whole month in New England?
  - id: getCapacityscarcityconditionYearByYear
    intent: Get a year of capacity scarcity conditions
    question: Which capacity scarcity conditions occurred across an entire calendar year?
  phrasing_ops: 6
  slug: iso-new-england-capacityscarcitycondition-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /combinedhourlydemand in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Combinedhourlydemand API
  phrasing_intents:
  - id: getCombinedhourlydemand
    intent: Get the default hourly demand resource
    question: What does the default hourly demand endpoint return?
  - id: getCombinedhourlydemandDayByDayLocationByLocationId
    intent: Get hourly demand for a location on a day
    question: What were the hourly demand values for a location on a specific day?
  - id: getCombinedhourlydemandInfo
    intent: Get service info for hourly demand
    question: What is the service info for Day Ahead Hourly Demand?
  phrasing_ops: 3
  slug: iso-new-england-combinedhourlydemand-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /daasreservedata in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Daasreservedata API
  phrasing_intents:
  - id: getDaasreservedataCurrent
    intent: Get the current five-minute zonal load
    question: What is the current five-minute estimated zonal load?
  - id: getDaasreservedataDayByDay
    intent: Get zonal load for a day
    question: What was the zonal load for a given day?
  - id: getDaasreservedataInfo
    intent: Get zonal load data information
    question: What does the zonal load data contain?
  phrasing_ops: 3
  slug: iso-new-england-daasreservedata-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /daasstrikeprices in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Daasstrikeprices API
  phrasing_intents:
  - id: getDaasstrikepricesCurrent
    intent: Get the current DAAS striking prices
    question: What are the current DAAS striking prices for the New England grid?
  - id: getDaasstrikepricesDayByDay
    intent: Get DAAS striking prices for a day
    question: What were the DAAS striking prices for a specific day?
  - id: getDaasstrikepricesInfo
    intent: Get DAAS striking prices metadata
    question: What does the DAAS striking prices data include?
  phrasing_ops: 3
  slug: iso-new-england-daasstrikeprices-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /dailyofferthreshprice in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Dailyofferthreshprice API
  phrasing_intents:
  - id: getDailyofferthreshprice
    intent: Get the daily offer threshold price info
    question: What does the daily offer threshold price service return?
  - id: getDailyofferthreshpriceCurrent
    intent: Get today's daily offer threshold prices
    question: What are the current daily offer threshold prices for hubs, load zones and external nodes?
  - id: getDailyofferthreshpriceDayByDay
    intent: Get daily offer threshold prices for one day
    question: What were the daily offer threshold prices for a specific day?
  - id: getDailyofferthreshpriceInfo
    intent: Get DailyOfferThreshPrice service info
    question: What metadata does the DailyOfferThreshPrice service info endpoint describe?
  - id: getDailyofferthreshpriceMonthByMonth
    intent: Get a month of DailyOfferThreshPrices
    question: Can I pull a whole month of DailyOfferThreshPrices at once?
  phrasing_ops: 5
  slug: iso-new-england-dailyofferthreshprice-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /dayaheadconstraints in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Dayaheadconstraints API
  phrasing_intents:
  - id: getDayaheadconstraints
    intent: Get the default Day Ahead Constraints feed
    question: Where is the default feed for Day Ahead Constraints?
  - id: getDayaheadconstraintsCurrent
    intent: Get today's Day Ahead Constraints
    question: What are the Day Ahead Constraints for today?
  - id: getDayaheadconstraintsDayByDay
    intent: Get Day Ahead Constraints for a day
    question: What were the Day Ahead Constraints on a specific day?
  - id: getDayaheadconstraintsInfo
    intent: Get Day Ahead Constraints service info
    question: What does the Day Ahead Constraints service document say?
  phrasing_ops: 4
  slug: iso-new-england-dayaheadconstraints-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /dayaheadhourlydemand in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Dayaheadhourlydemand API
  phrasing_intents:
  - id: getDayaheadhourlydemand
    intent: Get the default day-ahead hourly demand
    question: Where do I get the default day-ahead hourly demand forecast?
  - id: getDayaheadhourlydemandCurrent
    intent: Get today's day-ahead hourly demand
    question: What is the day-ahead hourly demand for today?
  - id: getDayaheadhourlydemandCurrentLocationByLocationId
    intent: Get today's hourly demand for a location
    question: What is the day-ahead hourly demand at a specific location today?
  - id: getDayaheadhourlydemandCurrentLocationTypeByLocationType
    intent: Get today's hourly demand by location type
    question: What is the day-ahead hourly demand for a location type today?
  - id: getDayaheadhourlydemandDayByDayLocationByLocationId
    intent: Get a day's hourly demand for a location
    question: What was the day-ahead hourly demand for a location on a past day?
  - id: getDayaheadhourlydemandInfo
    intent: Get day-ahead hourly demand service info
    question: What does the day-ahead hourly demand service offer?
  phrasing_ops: 6
  slug: iso-new-england-dayaheadhourlydemand-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /dayaheadhourlyoperatingreserve in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Dayaheadhourlyoperatingreserve API
  phrasing_intents:
  - id: getDayaheadhourlyoperatingreserve
    intent: Get the default hourly operating reserve
    question: What are the current hourly operating reserves for the day ahead?
  - id: getDayaheadhourlyoperatingreserveCurrentAll
    intent: Get current hourly operating reserves
    question: What are the current hourly operating reserves across all locations?
  - id: getDayaheadhourlyoperatingreserveCurrentLocationByLocationId
    intent: Get hourly operating reserve for a location
    question: What are the current hourly operating reserves for a specific location?
  - id: getDayaheadhourlyoperatingreserveCurrentLocationTypeByLocationType
    intent: Get hourly operating reserve by location type
    question: What are the current hourly operating reserves for a given location type?
  - id: getDayaheadhourlyoperatingreserveDayByDayLocationByLocationId
    intent: Get a day's hourly operating reserve for a location
    question: What were the hourly operating reserves for a location on a past day?
  - id: getDayaheadhourlyoperatingreserveInfo
    intent: Get hourly operating reserve service info
    question: What does the hourly operating reserve service document say?
  phrasing_ops: 6
  slug: iso-new-england-dayaheadhourlyoperatingreserve-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /dayaheadlmpavgcongestion in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Dayaheadlmpavgcongestion API
  phrasing_intents:
  - id: getDayaheadlmpavgcongestion
    intent: Get the default day-ahead LMP congestion
    question: What does the default day-ahead LMP congestion endpoint return?
  - id: getDayaheadlmpavgcongestionCurrent
    intent: Get current day-ahead congestion
    question: What is the congestion level for the next day ahead?
  - id: getDayaheadlmpavgcongestionInfo
    intent: Get day-ahead congestion service info
    question: What does the day-ahead congestion service document say?
  - id: getDayaheadlmpavgcongestionMonthByMonth
    intent: Get month's day-ahead congestion
    question: What was the average congestion for a given month?
  - id: getDayaheadlmpavgcongestionMonthByMonthLocationByLocationId
    intent: Get congestion for one location in a month
    question: What was the congestion at a specific location in a month?
  phrasing_ops: 5
  slug: iso-new-england-dayaheadlmpavgcongestion-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /dayaheadprdclearing in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Dayaheadprdclearing API
  phrasing_intents:
  - id: getDayaheadprdclearing
    intent: Get the Day-Ahead PRD clearing default
    question: Where do I get the default Day-Ahead PRD clearing data?
  - id: getDayaheadprdclearingCurrent
    intent: Get the current Day-Ahead PRD clearing
    question: What is the most recently published Day-Ahead PRD clearing?
  - id: getDayaheadprdclearingInfo
    intent: Get Day-Ahead PRD clearing service info
    question: What does the Day-Ahead PRD clearing service document say?
  - id: getDayaheadprdclearingMonthByMonth
    intent: Get Day-Ahead PRD clearing for a month
    question: What were the Day-Ahead PRD clearing prices for a given month?
  - id: getDayaheadprdclearingMonthByMonthLocationByLocationId
    intent: Get Day-Ahead PRD clearing for a location and month
    question: What were the Day-Ahead PRD clearing prices at a specific location for a month?
  phrasing_ops: 5
  slug: iso-new-england-dayaheadprdclearing-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /dayaheadvirtualproxy in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Dayaheadvirtualproxy API
  phrasing_intents:
  - id: getDayaheadvirtualproxy
    intent: Get the default Day-Ahead Virtual Bid proxy
    question: Where do I start to get Day-Ahead Virtual Bid Financial Assurance Proxy data?
  - id: getDayaheadvirtualproxyCurrent
    intent: Get the current Day-Ahead Virtual Bid proxy
    question: What is the most recent Day-Ahead Virtual Bid Financial Assurance Proxy value?
  - id: getDayaheadvirtualproxyCurrentLocationByLocationId
    intent: Get the current Day-Ahead Virtual Bid proxy for a location
    question: What is the current Day-Ahead Virtual Bid proxy value for a specific location?
  - id: getDayaheadvirtualproxyInfo
    intent: Get service info for the Day-Ahead Virtual Bid proxy
    question: What service info is available for the Day-Ahead Virtual Bid Financial Assurance Proxy?
  - id: getDayaheadvirtualproxyMonthByMonth
    intent: Get the Day-Ahead Virtual Bid proxy for a month
    question: What was the Day-Ahead Virtual Bid proxy value for a given month?
  - id: getDayaheadvirtualproxyMonthByMonthLocationByLocationId
    intent: Get Day-Ahead virtual proxy financial assurance
    question: How do I get the Day-Ahead virtual bid financial assurance proxy for a location and month?
  phrasing_ops: 6
  slug: iso-new-england-dayaheadvirtualproxy-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /drdispatch in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Drdispatch API
  phrasing_intents:
  - id: getDrdispatch
    intent: Get DR dispatch default
    question: What does the DR dispatch default resource return?
  - id: getDrdispatchCurrent
    intent: Get current DR dispatches
    question: What demand response dispatches are in effect right now?
  - id: getDrdispatchCurrentLocationByLocationId
    intent: Get current DR dispatches for a zone
    question: What DR dispatches are in effect right now for a specific dispatch zone?
  - id: getDrdispatchDayByDay
    intent: Get DR dispatches for a day
    question: What were the DR dispatches for a given day?
  - id: getDrdispatchDayByDayLocationByLocationId
    intent: Get DR dispatches for a zone on a day
    question: What DR dispatches happened in a zone on a specific day?
  - id: getDrdispatchInfo
    intent: Get DR dispatch service info
    question: What does the DR dispatch service report about itself?
  phrasing_ops: 6
  slug: iso-new-england-drdispatch-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /drtp in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Drtp API
  phrasing_intents:
  - id: getDrtp
    intent: Get the default DRTP resource
    question: Where do I start to read DRTP data?
  - id: getDrtpCurrent
    intent: Get the current DRTP
    question: What is the DRTP for today?
  - id: getDrtpDayByDay
    intent: Get DRTP for a day
    question: How do I get DRTP for a specific day?
  - id: getDrtpDetailDayByDay
    intent: Get supply curve pairs for a day
    question: Where can I get supply curve pairs for a day?
  - id: getDrtpInfo
    intent: Get DRTP service info
    question: What does the DRTP service report?
  phrasing_ops: 5
  slug: iso-new-england-drtp-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /fcmabp in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fcmabp API
  phrasing_intents:
  - id: getFcmabpCpByCp
    intent: Get FCMABP for a control path
    question: What is the FCMABP value for a given control path?
  - id: getFcmabpCpByCpArabpByArabp
    intent: Get FCMABP for a control path and area
    question: What is the FCMABP value for a control path and area?
  - id: getFcmabpCurrent
    intent: Get the current FCMABP value
    question: What is the current FCMABP value?
  - id: getFcmabpInfo
    intent: Get FCMABP service info
    question: What does the FCMABP service report about itself?
  phrasing_ops: 4
  slug: iso-new-england-fcmabp-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /fcmara in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fcmara API
  phrasing_intents:
  - id: getFcmaraCpByCp
    intent: Get a capacity price for a control path
    question: What is the capacity price for a control path?
  - id: getFcmaraCpByCpAraByAra
    intent: Get a capacity price for a control path and area
    question: What is the capacity price for a control path within an area?
  - id: getFcmaraCurrent
    intent: Get the current FCMARA capacity price
    question: What is the current FCMARA capacity price?
  - id: getFcmaraInfo
    intent: Get FCMARA service information
    question: What does the FCMARA service report about itself?
  phrasing_ops: 4
  slug: iso-new-england-fcmara-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /fcmmbp in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fcmmbp API
  phrasing_intents:
  - id: getFcmmbpCpByCp
    intent: Get a capacity price for a control path
    question: What is the capacity price for a control path?
  - id: getFcmmbpCpByCpMonthByMonth
    intent: Get FCMMBP by contract period and month
    question: Can I get FCMMBP for a contract period in a specific month?
  - id: getFcmmbpCurrent
    intent: Get the current FCMMBP value
    question: What is the current FCMMBP value?
  - id: getFcmmbpInfo
    intent: Get FCMMBP metadata
    question: What does FCMMBP stand for and how is it calculated?
  phrasing_ops: 4
  slug: iso-new-england-fcmmbp-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /fcmmra in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fcmmra API
  phrasing_intents:
  - id: getFcmmraCpByCp
    intent: Get a control area's FCMMA data
    question: What are the FCMMA values for a control area?
  - id: getFcmmraCpByCpMonthByMonth
    intent: Get a control area's FCMMA for a month
    question: What was a control area's FCMMA for a given month?
  - id: getFcmmraCurrent
    intent: Get current FCMMA values
    question: What are the current FCMMA values?
  - id: getFcmmraInfo
    intent: Get FCMMA service info
    question: What does the FCMMA service report?
  phrasing_ops: 4
  slug: iso-new-england-fcmmra-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /fifteenminuteconstraints in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fifteenminuteconstraints API
  phrasing_intents:
  - id: getFifteenminuteconstraintsByType
    intent: Get fifteen-minute binding constraints
    question: Where can I get the fifteen-minute binding constraints for a type?
  - id: getFifteenminuteconstraintsByTypeCurrent
    intent: Get the current fifteen-minute binding constraint
    question: What is the binding constraint for a type right now?
  - id: getFifteenminuteconstraintsByTypeDayByDay
    intent: Get a day of 15-minute binding constraints
    question: What were the 15-minute binding constraints on a specific day?
  - id: getFifteenminuteconstraintsByTypeInfo
    intent: Get info about fifteen-minute binding constraints
    question: What does the fifteen-minute binding constraint service report?
  - id: getFifteenminuteconstraintsByTypeMonthByMonth
    intent: Get 15-minute binding constraints for a month
    question: What was the binding constraint schedule for an entire month?
  phrasing_ops: 5
  slug: iso-new-england-fifteenminuteconstraints-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /fifteenminuteinterchange in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fifteenminuteinterchange API
  phrasing_intents:
  - id: getFifteenminuteinterchange
    intent: Get fifteen-minute actual interchange data
    question: What is the fifteen-minute actual interchange for a given location?
  - id: getFifteenminuteinterchangeCurrent
    intent: Get today's fifteen-minute interchange
    question: What is the current fifteen-minute interchange for today?
  - id: getFifteenminuteinterchangeCurrentLocationByLocationId
    intent: Get today's fifteen-minute interchange for a location
    question: What is the current fifteen-minute interchange at a specific location?
  - id: getFifteenminuteinterchangeDayByDay
    intent: Get a day's fifteen-minute interchange
    question: What were the fifteen-minute interchange values for a whole day?
  - id: getFifteenminuteinterchangeDayByDayLocationByLocationId
    intent: Get a day's fifteen-minute interchange for a location
    question: What was the fifteen-minute interchange at a location for a given day?
  - id: getFifteenminuteinterchangeInfo
    intent: Get fifteen-minute interchange service info
    question: What does the fifteen-minute interchange service report?
  phrasing_ops: 6
  slug: iso-new-england-fifteenminuteinterchange-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /fifteenminutelmp in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fifteenminutelmp API
  phrasing_intents:
  - id: getFifteenminutelmpByType
    intent: Get fifteen-minute LMPs for a type
    question: Where can I get the fifteen-minute locational marginal prices for a region?
  - id: getFifteenminutelmpByTypeCurrent
    intent: Get the current 15-minute locational marginal price
    question: What is the current 15-minute locational marginal price for a node?
  - id: getFifteenminutelmpByTypeCurrentLocationByLocationId
    intent: Get current fifteen-minute LMPs for a location
    question: What are the current fifteen-minute LMPs at a specific location?
  - id: getFifteenminutelmpByTypeDayByDayLocationByLocationId
    intent: Get a day's fifteen-minute LMPs for a location
    question: Can I get every fifteen-minute LMP for a location for a past day?
  - id: getFifteenminutelmpByTypeInfo
    intent: Get service info for fifteen-minute LMPs
    question: What does the fifteen-minute LMP service document say?
  phrasing_ops: 5
  slug: iso-new-england-fifteenminutelmp-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /fiveminuteconstraints in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fiveminuteconstraints API
  phrasing_intents:
  - id: getFiveminuteconstraintsByTypeCurrent
    intent: Get current real-time constraints
    question: What are the current real-time constraints for a given type?
  - id: getFiveminuteconstraintsByTypeCurrentHour
    intent: Get hourly real-time constraints
    question: Can I get real-time constraints for the current hour?
  - id: getFiveminuteconstraintsByTypeDayByDay
    intent: Get real-time constraints for a day
    question: What were the real-time constraints for a specific day?
  - id: getFiveminuteconstraintsByTypeInfo
    intent: Get service info for real-time constraints
    question: What does the real-time constraints service report about itself?
  phrasing_ops: 4
  slug: iso-new-england-fiveminuteconstraints-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /fiveminuteestimatedzonalload in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fiveminuteestimatedzonalload API
  phrasing_intents:
  - id: getFiveminuteestimatedzonalloadCurrent
    intent: Get the current five-minute zonal load
    question: What is the current five-minute estimated zonal load for the whole region?
  - id: getFiveminuteestimatedzonalloadCurrentLoadzoneByLoadZoneId
    intent: Get the current zonal load for one load zone
    question: What is the current five-minute zonal load for a specific load zone?
  - id: getFiveminuteestimatedzonalloadDayByDay
    intent: Get zonal load estimates for a day
    question: What were the five-minute zonal load estimates for a given day?
  - id: getFiveminuteestimatedzonalloadDayByDayLoadzoneByLoadZoneId
    intent: Get zonal load for a day and load zone
    question: What was the zonal load for one load zone on a specific day?
  - id: getFiveminuteestimatedzonalloadInfo
    intent: Get zonal load data information
    question: What load zones are available for zonal load estimates?
  phrasing_ops: 5
  slug: iso-new-england-fiveminuteestimatedzonalload-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 7 path template(s) under /fiveminuteexternalflow in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fiveminuteexternalflow API
  phrasing_intents:
  - id: getFiveminuteexternalflow
    intent: Get the default five-minute external flow resource
    question: Where do I start to get five-minute external flow data?
  - id: getFiveminuteexternalflowCurrent
    intent: Get current five-minute external flows for all locations
    question: What are the five-minute external flows for every location right now?
  - id: getFiveminuteexternalflowCurrentLocationByLocationId
    intent: Get current five-minute external flows for one location
    question: What are the five-minute external flows for a single location right now?
  - id: getFiveminuteexternalflowCurrentLocationTypeByLocationType
    intent: Get current five-minute external flows for a location type
    question: What are the five-minute external flows for a given location type right now?
  - id: getFiveminuteexternalflowDayByDay
    intent: Get a day's five-minute external flows for all locations
    question: What were the five-minute external flows for every location on a given day?
  - id: getFiveminuteexternalflowDayByDayLocationByLocationId
    intent: Get five-minute external flows for a day and location
    question: How do I get five-minute external flow data for a location on a given day?
  - id: getFiveminuteexternalflowInfo
    intent: Get five-minute external flow service info
    question: What does the five-minute external flow service report about itself?
  phrasing_ops: 7
  slug: iso-new-england-fiveminuteexternalflow-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 14 path template(s) under /fiveminutelmp in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fiveminutelmp API
  phrasing_intents:
  - id: getFiveminutelmp
    intent: Get the default Five Minute LMP info
    question: What does the default Five Minute LMP endpoint return?
  - id: getFiveminutelmpCurrent
    intent: Get current Five Minute LMPs for all locations
    question: What is the current five-minute locational marginal price across the whole New England grid?
  - id: getFiveminutelmpCurrentAll
    intent: Get current LMPs for every location type
    question: Can I see every location type's current LMPs in one call?
  - id: getFiveminutelmpCurrentLocationByLocationId
    intent: Get current LMPs for one location
    question: What is the current five-minute LMP at a specific location?
  - id: getFiveminutelmpCurrentLocationTypeByLocationType
    intent: Get current LMPs for a location type
    question: What are the current LMPs for a given location type, like load zones?
  - id: getFiveminutelmpDayByDayLocationByLocationId
    intent: Get a full day of LMPs for one location
    question: What did the five-minute LMP look like for one location over a whole day?
  - id: getFiveminutelmpInfo
    intent: Get service info for Five Minute LMPs
    question: What does the Five Minute LMP service info tell me?
  - id: getFiveminutelmpByTypeCurrent
    intent: Get current LMPs for a location type
    question: Can I get current LMPs for a specific location type, like hubs?
  phrasing_ops: 14
  slug: iso-new-england-fiveminutelmp-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 7 path template(s) under /fiveminutercp in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fiveminutercp API
  phrasing_intents:
  - id: getFiveminutercp
    intent: Get the default five-minute RCP endpoint
    question: Which endpoint used to redirect to five-minute regulation clearing prices?
  - id: getFiveminutercpCurrent
    intent: Get today's five-minute RCP
    question: What is the current five-minute regulation clearing price?
  - id: getFiveminutercpDayByDay
    intent: Get five-minute RCP for a day
    question: Can I get every five-minute RCP for a past day?
  - id: getFiveminutercpInfo
    intent: Get five-minute RCP service info
    question: What does the five-minute RCP service document say?
  - id: getFiveminutercpByTypeCurrent
    intent: Get current five-minute RCP for a type
    question: Can I get the current five-minute RCP for a specific type?
  - id: getFiveminutercpByTypeDayByDay
    intent: Get a day of five-minute RCP by type
    question: Can I download all of one day's five-minute RCP values for a particular type from ISO New England?
  - id: getFiveminutercpByTypeInfo
    intent: Get five-minute RCP type info
    question: What does the five-minute RCP type info endpoint return?
  phrasing_ops: 7
  slug: iso-new-england-fiveminutercp-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 13 path template(s) under /fiveminutereserveprice in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fiveminutereserveprice API
  phrasing_intents:
  - id: getFiveminutereserveprice
    intent: Get the default Five Minute Reserve Price
    question: What is the default Five Minute Reserve Price endpoint?
  - id: getFiveminutereservepriceCurrent
    intent: Get current Five Minute Reserve Prices for all locations
    question: What are the current Five Minute Reserve Prices across every location?
  - id: getFiveminutereservepriceCurrentLocationTypeByLocationType
    intent: Get current reserve prices for a location type
    question: What are the current Five Minute Reserve Prices for a given location type?
  - id: getFiveminutereservepriceCurrentReserveZoneByReserveZoneId
    intent: Get current reserve prices for a reserve zone
    question: What is the current Five Minute Reserve Price for a specific reserve zone?
  - id: getFiveminutereservepriceDayByDay
    intent: Get a day's reserve prices for all locations
    question: What were the Five Minute Reserve Prices for every location on a given day?
  - id: getFiveminutereservepriceDayByDayReserveZoneByReserveZoneId
    intent: Get a reserve zone's five-minute prices for a day
    question: Can I see how reserve prices for a zone traded over every five-minute period on one day?
  - id: getFiveminutereservepriceInfo
    intent: Get Five Minute Reserve Price service info
    question: What service info is available for the Five Minute Reserve Price feed?
  - id: getFiveminutereservepriceByTypeCurrent
    intent: Get current reserve prices for a reserve type
    question: What are the current Five Minute Reserve Prices for a given reserve type?
  phrasing_ops: 13
  slug: iso-new-england-fiveminutereserveprice-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /fiveminutesystemload in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fiveminutesystemload API
  phrasing_intents:
  - id: getFiveminutesystemload
    intent: Get the default five-minute system load
    question: What is the default endpoint for five-minute system load data?
  - id: getFiveminutesystemloadCurrent
    intent: Get the current five-minute system load
    question: What is the current five-minute system load across all locations?
  - id: getFiveminutesystemloadDayByDay
    intent: Get five-minute system load for a day
    question: How do I get every five-minute system load for a whole day?
  - id: getFiveminutesystemloadInfo
    intent: Get five-minute system load service info
    question: What does the five-minute system load service report?
  phrasing_ops: 4
  slug: iso-new-england-fiveminutesystemload-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /fiveminutezonalloadforecast in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Fiveminutezonalloadforecast API
  phrasing_intents:
  - id: getFiveminutezonalloadforecastCurrent
    intent: Get the five-minute zonal load forecast
    question: What is the current five-minute zonal load forecast for the region?
  - id: getFiveminutezonalloadforecastCurrentLoadzoneByLoadZoneId
    intent: Get the five-minute zonal load forecast for one zone
    question: What is the current five-minute load forecast for a specific load zone?
  - id: getFiveminutezonalloadforecastInfo
    intent: Get information about the zonal load forecast
    question: What is the current five-minute zonal load forecast?
  phrasing_ops: 3
  slug: iso-new-england-fiveminutezonalloadforecast-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /forecastcapacity in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Forecastcapacity API
  phrasing_intents:
  - id: getForecastcapacity
    intent: Get the default forecast capacity resource
    question: Where is the default forecast capacity endpoint?
  - id: getForecastcapacityCurrent
    intent: Get current forecast capacity
    question: What is the current forecast capacity?
  - id: getForecastcapacityDayByDay
    intent: Get forecast capacity for a day
    question: What forecast capacity was planned for a specific day?
  - id: getForecastcapacityDayByDayAll
    intent: Get all forecast capacity for a day
    question: Can I get every forecast capacity type for one day?
  - id: getForecastcapacityDayByDayReportTypeByReportType
    intent: Get forecast capacity for a day and report type
    question: What forecast capacity was planned for a specific day and report type?
  - id: getForecastcapacityInfo
    intent: Get forecast capacity service info
    question: What does the forecast capacity service document say?
  phrasing_ops: 6
  slug: iso-new-england-forecastcapacity-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /frmdtp in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Frmdtp API
  phrasing_intents:
  - id: getFrmdtp
    intent: Get the default FRMDTP resource
    question: Where do I start to get forward reserve marked threshold price data?
  - id: getFrmdtpCurrent
    intent: Get today's forward reserve marked threshold price
    question: What is the current forward reserve marked threshold price?
  - id: getFrmdtpDayByDay
    intent: Get FRMDTP for a specific day
    question: What were the forward reserve marked threshold prices for a past day?
  - id: getFrmdtpInfo
    intent: Get FRMDTP service information
    question: What does the daily forward reserve marked threshold price service report?
  - id: getFrmdtpMonthByMonth
    intent: Get a month of FRMDTP data
    question: Can I get a full month of FRMDTP data for a single day?
  phrasing_ops: 5
  slug: iso-new-england-frmdtp-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /ftrauctionclearingprices in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Ftrauctionclearingprices API
  phrasing_intents:
  - id: getFtrauctionclearingpricesByTypeCurrent
    intent: Get current FTR auction clearing prices
    question: What are the latest FTR auction clearing prices for a given type?
  - id: getFtrauctionclearingpricesByTypeInfo
    intent: Get FTR auction clearing prices service info
    question: What does the FTR auction clearing prices service document say?
  - id: getFtrauctionclearingpricesByTypeMonthByMonth
    intent: Get FTR auction prices for a month
    question: What were the FTR auction clearing prices for a whole month?
  - id: getFtrauctionclearingpricesByTypeYearByYear
    intent: Get annual FTR auction clearing prices
    question: What was the year-ahead FTR auction clearing price in New England?
  phrasing_ops: 4
  slug: iso-new-england-ftrauctionclearingprices-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /ftrauctionresults in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Ftrauctionresults API
  phrasing_intents:
  - id: getFtrauctionresultsByTypeCurrent
    intent: Get the current FTR auction results
    question: What were the latest FTR auction results?
  - id: getFtrauctionresultsByTypeInfo
    intent: Get FTR auction results service info
    question: What does the FTR auction results service return?
  - id: getFtrauctionresultsByTypeMonthByMonth
    intent: Get FTR auction results for a month
    question: What were the FTR auction results for a whole month?
  - id: getFtrauctionresultsByTypeYearByYear
    intent: Get annual FTR auction clearing prices
    question: What were the annual FTR auction clearing prices for a type?
  phrasing_ops: 4
  slug: iso-new-england-ftrauctionresults-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /genfuelmix in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Genfuelmix API
  phrasing_intents:
  - id: getGenfuelmix
    intent: Get the default gen fuel mix
    question: What does the gen fuel mix default endpoint return?
  - id: getGenfuelmixCurrent
    intent: Get the current gen fuel mix
    question: What is the current fuel mix across all categories right now?
  - id: getGenfuelmixCurrentFuelCategoryRollupByFuelCategoryRollup
    intent: Get the current gen fuel mix for a category
    question: What is the current fuel mix for a single fuel category?
  - id: getGenfuelmixDayByDay
    intent: Get gen fuel mix for a past day
    question: What was the gen fuel mix on a specific past day?
  - id: getGenfuelmixDayByDayFuelCategoryRollupByFuelCategoryRollup
    intent: Get gen fuel mix for a past day and category
    question: What was the gen fuel mix for one category on a past day?
  - id: getGenfuelmixInfo
    intent: Get gen fuel mix service info
    question: What does the gen fuel mix service document say?
  phrasing_ops: 6
  slug: iso-new-england-genfuelmix-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbannualftrauction in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbannualftrauction API
  phrasing_intents:
  - id: getHbannualftrauction
    intent: Get the annual FTR auction service info
    question: What does the default annual FTR auction resource return?
  - id: getHbannualftrauctionCurrent
    intent: Get the current year's FTR auction
    question: What are the current year's FTR auction results?
  - id: getHbannualftrauctionInfo
    intent: Get the annual FTR auction service info
    question: What is the service info for the annual FTR auction?
  - id: getHbannualftrauctionYearByYear
    intent: Get annual FTR auction data for a year
    question: What were the annual FTR auction results for a given year?
  phrasing_ops: 4
  slug: iso-new-england-hbannualftrauction-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /hbdaasardoffer in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbdaasardoffer API
  phrasing_intents:
  - id: getHbdaasardofferCurrent
    intent: Get the current five-minute zonal load
    question: What is the current five-minute estimated zonal load?
  - id: getHbdaasardofferDayByDay
    intent: Get the five-minute zonal load for a day
    question: What was the five-minute zonal load for a specific day?
  - id: getHbdaasardofferInfo
    intent: Get information about the zonal load offer
    question: What does the zonal load offer service provide?
  phrasing_ops: 3
  slug: iso-new-england-hbdaasardoffer-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /hbdaasdrroffer in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbdaasdrroffer API
  phrasing_intents:
  - id: getHbdaasdrrofferCurrent
    intent: Get the current five-minute zonal load
    question: What is the current five-minute estimated zonal load?
  - id: getHbdaasdrrofferDayByDay
    intent: Get zonal load for a day
    question: What was the zonal load for a specific day?
  - id: getHbdaasdrrofferInfo
    intent: Get zonal load data info
    question: What does the zonal load data offer cover?
  phrasing_ops: 3
  slug: iso-new-england-hbdaasdrroffer-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /hbdaasenergyoffer in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbdaasenergyoffer API
  phrasing_intents:
  - id: getHbdaasenergyofferCurrent
    intent: Get the current five-minute zonal load
    question: What is the current five-minute estimated zonal load?
  - id: getHbdaasenergyofferDayByDay
    intent: Get the zonal load for a day
    question: What was the zonal load for a specific day?
  - id: getHbdaasenergyofferInfo
    intent: Get zonal load data information
    question: What does the zonal load data offer include?
  phrasing_ops: 3
  slug: iso-new-england-hbdaasenergyoffer-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbdayaheadardbid in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbdayaheadardbid API
  phrasing_intents:
  - id: getHbdayaheadardbid
    intent: Get the default bid resource
    question: What does the default HbDayAheadArdBid endpoint return?
  - id: getHbdayaheadardbidCurrent
    intent: Get today's day-ahead offers
    question: What are the current day-ahead energy offers?
  - id: getHbdayaheadardbidDayByDay
    intent: Get day-ahead offers for one day
    question: What energy offers were submitted for a specific day?
  - id: getHbdayaheadardbidInfo
    intent: Get the bid service info
    question: What does the HbDayAheadArdBid service document say?
  phrasing_ops: 4
  slug: iso-new-england-hbdayaheadardbid-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /hbdayaheaddemandbid in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbdayaheaddemandbid API
  phrasing_intents:
  - id: getHbdayaheaddemandbid
    intent: Get the default day-ahead demand bid
    question: Where do I get the default day-ahead demand bid?
  - id: getHbdayaheaddemandbidCurrent
    intent: Get current day-ahead demand bids
    question: What are the current day-ahead demand bids for hubs, load zones and external nodes?
  - id: getHbdayaheaddemandbidDayByDay
    intent: Get day-ahead demand bids for a day
    question: What were the day-ahead demand bids for a specific day?
  - id: getHbdayaheaddemandbidDayByDayBidTypeByBidType
    intent: Get day-ahead demand bids by bid type
    question: How do I get the day-ahead demand bids for a day, broken out by bid type?
  - id: getHbdayaheaddemandbidDayByDayLocationTypeByLocationType
    intent: Get day-ahead demand bids by location type
    question: How do I get the day-ahead demand bids for a given day, filtered to one location type?
  - id: getHbdayaheaddemandbidInfo
    intent: Get day-ahead demand bid service info
    question: What does the day-ahead demand bid service document say?
  phrasing_ops: 6
  slug: iso-new-england-hbdayaheaddemandbid-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /hbdayaheaddrrbid in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbdayaheaddrrbid API
  phrasing_intents:
  - id: getHbdayaheaddrrbidCurrent
    intent: Get current Day-Ahead DRR bids
    question: What are the Day-Ahead DRR bids right now?
  - id: getHbdayaheaddrrbidDayByDay
    intent: Get Day-Ahead DRR bids for a day
    question: What were the Day-Ahead DRR bids for a specific day?
  - id: getHbdayaheaddrrbidInfo
    intent: Get Day-Ahead DRR bid service info
    question: What does the Day-Ahead DRR bid service report about itself?
  phrasing_ops: 3
  slug: iso-new-england-hbdayaheaddrrbid-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbdayaheadenergyoffer in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbdayaheadenergyoffer API
  phrasing_intents:
  - id: getHbdayaheadenergyoffer
    intent: Get the default day-ahead energy offer
    question: What does the default day-ahead energy offer endpoint return?
  - id: getHbdayaheadenergyofferCurrent
    intent: Get today's current energy offers
    question: What are the current day-ahead energy offers for the hub and load zones?
  - id: getHbdayaheadenergyofferDayByDay
    intent: Get a day's energy offers
    question: How do I get energy offers for a specific day?
  - id: getHbdayaheadenergyofferInfo
    intent: Get energy offers service info
    question: What does the energy offers service info tell me?
  phrasing_ops: 4
  slug: iso-new-england-hbdayaheadenergyoffer-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbdayaheadloadresponseoffer in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbdayaheadloadresponseoffer API
  phrasing_intents:
  - id: getHbdayaheadloadresponseoffer
    intent: Get the default load response offer
    question: What does the default load response offer endpoint return?
  - id: getHbdayaheadloadresponseofferCurrent
    intent: Get the current load response offer
    question: What is the load response offer for the current day?
  - id: getHbdayaheadloadresponseofferInfo
    intent: Get load response offer service info
    question: What service info does the load response offer accessor provide?
  - id: getHbdayaheadloadresponseofferMonthByMonth
    intent: Get a month of load response offers
    question: Can I pull a whole month of load response offers at once?
  phrasing_ops: 4
  slug: iso-new-england-hbdayaheadloadresponseoffer-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /hbfcmara in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbfcmara API
  phrasing_intents:
  - id: getHbfcmara
    intent: Get the default FCM annual reconfiguration auction bids
    question: Where do I start to get historical bids for the FCM annual reconfiguration auction?
  - id: getHbfcmaraCpByCp
    intent: Get FCM annual reconfiguration auction bids for one day
    question: How do I get historical bids for a single day of the FCM annual reconfiguration auction?
  - id: getHbfcmaraCpByCpAraByAra
    intent: Get historical bids for a reconfiguration auction
    question: Can I get the full day of annual reconfiguration auction bids for a single load-serving entity?
  - id: getHbfcmaraCurrent
    intent: Get current FCM annual reconfiguration auction bids
    question: What are the current FCM annual reconfiguration auction bids for hub, load zones and external nodes?
  - id: getHbfcmaraInfo
    intent: Get service info for FCM annual reconfiguration auction bids
    question: What does the service info for FCM annual reconfiguration auction bids say?
  phrasing_ops: 5
  slug: iso-new-england-hbfcmara-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbfcmmra in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbfcmmra API
  phrasing_intents:
  - id: getHbfcmmra
    intent: Get the default Monthly Reconfiguration Auction bids
    question: Where do I start to get historical bids for the Monthly Reconfiguration Auction?
  - id: getHbfcmmraCurrent
    intent: Get the current Monthly Reconfiguration Auction bids
    question: What bids were submitted in the most recent Monthly Reconfiguration Auction?
  - id: getHbfcmmraInfo
    intent: Get service info for Monthly Reconfiguration Auction bids
    question: What does the Monthly Reconfiguration Auction historical bids service report?
  - id: getHbfcmmraMonthByMonth
    intent: Get Monthly Reconfiguration Auction bids for a month
    question: What bids were submitted in a past Monthly Reconfiguration Auction month?
  phrasing_ops: 4
  slug: iso-new-england-hbfcmmra-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /hbforwardreserveauctionoffer in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbforwardreserveauctionoffer API
  phrasing_intents:
  - id: getHbforwardreserveauctionoffer
    intent: Get forward reserve auction offers for a season
    question: Can I get forward reserve auction offers for a season?
  - id: getHbforwardreserveauctionofferInfo
    intent: Get forward reserve auction offer service info
    question: What does the forward reserve auction offer service info describe?
  - id: getHbforwardreserveauctionofferSeasonByMonth
    intent: Get forward reserve offers for a month
    question: What were forward reserve auction offers in a given month?
  phrasing_ops: 3
  slug: iso-new-england-hbforwardreserveauctionoffer-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbimportexport in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbimportexport API
  phrasing_intents:
  - id: getHbimportexport
    intent: Get the HbImportExport service info
    question: What does the HbImportExport service provide?
  - id: getHbimportexportInfo
    intent: Get HbImportExport service info
    question: What does the HbImportExport service offer?
  - id: getHbimportexportMarketTypeByMarketTypeCurrent
    intent: Get current HbImportExport data for a market type
    question: What HbImportExport data is current for a market type?
  - id: getHbimportexportMarketTypeByMarketTypeDayByDay
    intent: Get HbImportExport data for a day
    question: What HbImportExport data was recorded on a given day?
  phrasing_ops: 4
  slug: iso-new-england-hbimportexport-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbmonthlyftrauction in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbmonthlyftrauction API
  phrasing_intents:
  - id: getHbmonthlyftrauction
    intent: Get the monthly forward auction service info
    question: What does the monthly forward auction service info contain?
  - id: getHbmonthlyftrauctionCurrent
    intent: Get the current month's forward auction
    question: What were the results of the most recent forward auction?
  - id: getHbmonthlyftrauctionInfo
    intent: Get the forward auction service info
    question: What service info is available for the forward auction?
  - id: getHbmonthlyftrauctionMonthByMonth
    intent: Get a month's forward auction results
    question: What were the forward auction results for a specific month?
  phrasing_ops: 4
  slug: iso-new-england-hbmonthlyftrauction-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbrealtimeardbid in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbrealtimeardbid API
  phrasing_intents:
  - id: getHbrealtimeardbid
    intent: Get the real-time ARD bid info endpoint
    question: Which endpoint returns the default real-time ARD bid resource?
  - id: getHbrealtimeardbidCurrent
    intent: Get today's real-time ARD bids
    question: What are the real-time ARD bids for today?
  - id: getHbrealtimeardbidDayByDay
    intent: Get real-time ARD bids for a day
    question: Can I pull real-time ARD bid offers for a specific day?
  - id: getHbrealtimeardbidInfo
    intent: Get real-time ARD bid service info
    question: What does the real-time ARD bid service offer?
  phrasing_ops: 4
  slug: iso-new-england-hbrealtimeardbid-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /hbrealtimedrrbid in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbrealtimedrrbid API
  phrasing_intents:
  - id: getHbrealtimedrrbidCurrent
    intent: Get current Real Time DRR bids
    question: What Real Time Demand Response bids are on the market right now?
  - id: getHbrealtimedrrbidDayByDay
    intent: Get Real Time DRR bids for a day
    question: What Real Time DRR bids were submitted for a given day?
  - id: getHbrealtimedrrbidInfo
    intent: Get Real Time DRR bid service info
    question: What does the Real Time DRR bid service document say?
  phrasing_ops: 3
  slug: iso-new-england-hbrealtimedrrbid-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbrealtimeenergyoffer in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbrealtimeenergyoffer API
  phrasing_intents:
  - id: getHbrealtimeenergyoffer
    intent: Get the default energy offer resource
    question: Which endpoint does the hbrealtimeenergyoffer path redirect to?
  - id: getHbrealtimeenergyofferCurrent
    intent: Get today's hourly energy offers
    question: What hourly energy offers are posted right now?
  - id: getHbrealtimeenergyofferDayByDay
    intent: Get hourly energy offers for a day
    question: What hourly energy offers were posted on a specific day?
  - id: getHbrealtimeenergyofferInfo
    intent: Get hourly energy offers service info
    question: What does the HbRealTimeEnergyOffers service document say?
  phrasing_ops: 4
  slug: iso-new-england-hbrealtimeenergyoffer-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hbregulationoffer in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hbregulationoffer API
  phrasing_intents:
  - id: getHbregulationoffer
    intent: Get the default HbRegulationOffer resource
    question: What does the default HbRegulationOffer endpoint return?
  - id: getHbregulationofferCurrent
    intent: Get today's HbRegulationOffer
    question: What regulation offers are current today?
  - id: getHbregulationofferDayByDay
    intent: Get HbRegulationOffer for a day
    question: What regulation offers were submitted for a given day?
  - id: getHbregulationofferInfo
    intent: Get HbRegulationOffer service info
    question: What does the HbRegulationOffer service document?
  phrasing_ops: 4
  slug: iso-new-england-hbregulationoffer-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hourlybainterchange in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hourlybainterchange API
  phrasing_intents:
  - id: getHourlybainterchange
    intent: Get hourly actual interchange data
    question: Can I get hourly actual interchange data for a date range?
  - id: getHourlybainterchangeCurrent
    intent: Get today's actual interchange
    question: What is the actual interchange for today?
  - id: getHourlybainterchangeDayByDay
    intent: Get hourly interchange for a day
    question: How do I get hourly interchange for a specific day?
  - id: getHourlybainterchangeInfo
    intent: Get actual interchange service info
    question: What does the actual interchange service offer?
  phrasing_ops: 4
  slug: iso-new-england-hourlybainterchange-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 7 path template(s) under /hourlyfinalreserveprice in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hourlyfinalreserveprice API
  phrasing_intents:
  - id: getHourlyfinalreserveprice
    intent: Get the hourly final reserve price
    question: What is the hourly final reserve price for a given day?
  - id: getHourlyfinalreservepriceCurrent
    intent: Get current hourly final reserve prices
    question: What are the current hourly final reserve prices for all locations?
  - id: getHourlyfinalreservepriceCurrentLocationTypeByLocationType
    intent: Get current reserve prices by location type
    question: What are the current reserve prices for a given location type?
  - id: getHourlyfinalreservepriceCurrentReserveZoneByReserveZoneId
    intent: Get current hourly reserve prices for a location
    question: What is the current hourly final reserve price for a New England reserve zone?
  - id: getHourlyfinalreservepriceDayByDay
    intent: Get a day's reserve prices
    question: What were the hourly final reserve prices for a given day?
  - id: getHourlyfinalreservepriceDayByDayReserveZoneByReserveZoneId
    intent: Get a day's reserve prices for one location
    question: What were the hourly reserve prices for one location on a given day?
  - id: getHourlyfinalreservepriceInfo
    intent: Get hourly final reserve price service info
    question: What is the service info for the hourly final reserve price?
  phrasing_ops: 7
  slug: iso-new-england-hourlyfinalreserveprice-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 24 path template(s) under /hourlylmp in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hourlylmp API
  phrasing_intents:
  - id: getHourlylmpDaFinal
    intent: Get the default final day-ahead LMP endpoint
    question: Which endpoint redirects to the final day-ahead LMP info?
  - id: getHourlylmpDaFinalCurrent
    intent: Get current final day-ahead LMPs for all locations
    question: What are the final day-ahead LMPs for every hub and load zone right now?
  - id: getHourlylmpDaFinalCurrentAll
    intent: Get final day-ahead hourly LMPs for all nodes
    question: What is the final day-ahead hourly LMP at every node right now?
  - id: getHourlylmpDaFinalCurrentLocationByLocationId
    intent: Get current final day-ahead LMPs for one location
    question: What are the final day-ahead LMPs for a specific location right now?
  - id: getHourlylmpDaFinalDayLatest
    intent: Get the latest day's final day-ahead LMPs
    question: What were the final day-ahead LMPs for the latest published day?
  - id: getHourlylmpDaFinalDayByDay
    intent: Get final day-ahead LMPs for a day
    question: Can I get final day-ahead LMPs for a specific day?
  - id: getHourlylmpDaFinalDayByDayHourBySh
    intent: Get final day-ahead LMPs for a day and hour
    question: What were final day-ahead LMPs for a specific hour of a day?
  - id: getHourlylmpDaFinalDayByDayLocationByLocationId
    intent: Get final day-ahead LMPs for a location on a day
    question: What were final day-ahead LMPs for a location on a specific day?
  phrasing_ops: 24
  slug: iso-new-england-hourlylmp-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /hourlyloadforecast in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hourlyloadforecast API
  phrasing_intents:
  - id: getHourlyloadforecast
    intent: Get the hourly load forecast
    question: What does ISO New England forecast for hourly energy demand?
  - id: getHourlyloadforecastAllDayByDay
    intent: Get the full-day hourly load forecast for a day
    question: How do I get the hourly load forecast for every hour of a day?
  - id: getHourlyloadforecastCurrent
    intent: Get the current hourly load forecast
    question: What is the current hourly load forecast?
  - id: getHourlyloadforecastDayByDay
    intent: Get the hourly load forecast for a day
    question: Can I get the hourly load forecast for a single day?
  - id: getHourlyloadforecastInfo
    intent: Get the hourly load forecast service info
    question: What does the hourly load forecast service document?
  phrasing_ops: 5
  slug: iso-new-england-hourlyloadforecast-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /hourlyloadgeninterchange in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hourlyloadgeninterchange API
  phrasing_intents:
  - id: getHourlyloadgeninterchange
    intent: Get the default hourly load and interchange
    question: Where do I start to get hourly load and interchange data?
  - id: getHourlyloadgeninterchangeCurrent
    intent: Get today's hourly system load
    question: What is the current system load for ISO New England?
  - id: getHourlyloadgeninterchangeDayByDay
    intent: Get hourly load for a day
    question: How do I get hourly load data for a past day?
  - id: getHourlyloadgeninterchangeInfo
    intent: Get hourly load service info
    question: What does the hourly load service support?
  phrasing_ops: 4
  slug: iso-new-england-hourlyloadgeninterchange-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /hourlyper in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hourlyper API
  phrasing_intents:
  - id: getHourlyper
    intent: Get the default HourlyPER resource
    question: What does the default HourlyPER endpoint return?
  - id: getHourlyperCurrent
    intent: Get the current HourlyPER
    question: What is the latest HourlyPER value?
  - id: getHourlyperInfo
    intent: Get HourlyPER service info
    question: What does the HourlyPER service offer?
  - id: getHourlyperMonthByMonth
    intent: Get HourlyPER for a month
    question: Can I get HourlyPER for an entire month?
  - id: getHourlyperMonthByMonthCapacityZoneByCapacityZoneId
    intent: Get HourlyPER for a capacity zone
    question: Can I get HourlyPER for one capacity zone?
  phrasing_ops: 5
  slug: iso-new-england-hourlyper-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 7 path template(s) under /hourlyprelimreserveprice in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hourlyprelimreserveprice API
  phrasing_intents:
  - id: getHourlyprelimreserveprice
    intent: Get the default hourly preliminary reserve price
    question: What are the default hourly preliminary reserve prices?
  - id: getHourlyprelimreservepriceCurrent
    intent: Get current preliminary reserve prices for all locations
    question: What are the current preliminary reserve prices across all locations?
  - id: getHourlyprelimreservepriceCurrentLocationTypeByLocationType
    intent: Get current preliminary reserve prices for a location type
    question: What are the current preliminary reserve prices for a given location type?
  - id: getHourlyprelimreservepriceCurrentReserveZoneByReserveZoneId
    intent: Get current preliminary reserve prices for a reserve zone
    question: What are the current preliminary reserve prices for one reserve zone?
  - id: getHourlyprelimreservepriceDayByDay
    intent: Get a day's preliminary reserve prices for all locations
    question: What were the hourly preliminary reserve prices for all locations on a given day?
  - id: getHourlyprelimreservepriceDayByDayReserveZoneByReserveZoneId
    intent: Get hourly preliminary reserve price for a zone
    question: What is the preliminary reserve price for each hour in a reserve zone on a day?
  - id: getHourlyprelimreservepriceInfo
    intent: Get service info for preliminary reserve prices
    question: What does the preliminary reserve price service report?
  phrasing_ops: 7
  slug: iso-new-england-hourlyprelimreserveprice-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 8 path template(s) under /hourlyrcp in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hourlyrcp API
  phrasing_intents:
  - id: getHourlyrcpFinal
    intent: Get final hourly regulation clearing prices
    question: What were the final hourly RCPs for each zone last week?
  - id: getHourlyrcpFinalCurrent
    intent: Get today's final hourly RCPs
    question: What are the latest final hourly regulation clearing prices?
  - id: getHourlyrcpFinalDayByDay
    intent: Get final hourly RCPs for a day
    question: Can I pull the full day of final hourly RCPs for a past date?
  - id: getHourlyrcpFinalInfo
    intent: Get info about final hourly RCPs
    question: What does the service info say about final hourly regulation clearing prices?
  - id: getHourlyrcpPrelim
    intent: Get preliminary hourly regulation clearing prices
    question: Is there a preliminary RCP report I can get before the final numbers?
  - id: getHourlyrcpPrelimCurrent
    intent: Get today's preliminary hourly RCPs
    question: What are the latest preliminary hourly regulation clearing prices?
  - id: getHourlyrcpPrelimDayByDay
    intent: Get preliminary hourly RCPs for a day
    question: Can I pull the full day of preliminary hourly RCPs for a past date?
  - id: getHourlyrcpPrelimInfo
    intent: Get info about preliminary hourly RCPs
    question: What does the service info say about preliminary hourly regulation clearing prices?
  phrasing_ops: 8
  slug: iso-new-england-hourlyrcp-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 8 path template(s) under /hourlysysload in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Hourlysysload API
  phrasing_intents:
  - id: getHourlysysload
    intent: Get the hourly system load service info
    question: Where is the hourly system load service info?
  - id: getHourlysysloadCurrent
    intent: Get the current hourly system load
    question: What is the system load right now?
  - id: getHourlysysloadCurrentLocationByLocationId
    intent: Get the current hourly load for a location
    question: What is the current hourly load at a specific location?
  - id: getHourlysysloadCurrentLocationTypeByLocationType
    intent: Get the current hourly load by location type
    question: What is the current hourly load for a location type like zone or region?
  - id: getHourlysysloadDayByDay
    intent: Get hourly load for a day
    question: What was the hourly system load on a given day?
  - id: getHourlysysloadDayByDayHourBySh
    intent: Get hourly load for a specific hour of a day
    question: What was the hourly load at a particular hour of a day?
  - id: getHourlysysloadDayByDayLocationByLocationId
    intent: Get a day's hourly load for a location
    question: What did the hourly load look like for one location over a whole day?
  - id: getHourlysysloadInfo
    intent: Get metadata about the Hourly Sys Load service
    question: What metadata does the Hourly Sys Load service info endpoint provide?
  phrasing_ops: 8
  slug: iso-new-england-hourlysysload-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 12 path template(s) under /lmpIndex in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Lmp Index API
  phrasing_intents:
  - id: getLmpIndexMonthly
    intent: Get the monthly LMP index
    question: Can I get the locational marginal price index for a whole month?
  - id: getLmpIndexMonthlyDaCurrentLocationByLocationId
    intent: Get the current day-ahead LMP index
    question: What is the current day-ahead LMP index at a location?
  - id: getLmpIndexMonthlyDaYearByYearLocationByLocationId
    intent: Get the day-ahead LMP index for a year
    question: What was the day-ahead LMP index at a location in a given year?
  - id: getLmpIndexMonthlyInfo
    intent: Get monthly LMP index service info
    question: What does the monthly LMP index service document say?
  - id: getLmpIndexMonthlyRtCurrentLocationByLocationId
    intent: Get the current real-time LMP index
    question: What is the current real-time LMP index at a location?
  - id: getLmpIndexMonthlyRtYearByYearLocationByLocationId
    intent: Get the real-time LMP index for a year
    question: What was the real-time LMP index at a location in a given year?
  - id: getLmpIndexWeekly
    intent: Get the weekly LMP index
    question: What does the weekly LMP index show?
  - id: getLmpIndexWeeklyDaCurrentLocationByLocationId
    intent: Get the current day-ahead LMP index (weekly)
    question: What is the current day-ahead LMP index at a location on a weekly basis?
  phrasing_ops: 12
  slug: iso-new-england-lmpindex-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /loadzonencpc in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Loadzonencpc API
  phrasing_intents:
  - id: getLoadzonencpc
    intent: Get LoadZoneNCPC info
    question: What does LoadZoneNCPC mean?
  - id: getLoadzonencpcCurrent
    intent: Get today's LoadZoneNCPC
    question: What is the LoadZoneNCPC for today?
  - id: getLoadzonencpcCurrentLocationByLocationId
    intent: Get today's LoadZoneNCPC for a location
    question: What is the LoadZoneNCPC for a specific location today?
  - id: getLoadzonencpcDayByDay
    intent: Get LoadZoneNCPC for a day
    question: What were LoadZoneNCPC values for a given day?
  - id: getLoadzonencpcDayByDayLocationByLocationId
    intent: Get LoadZoneNCPC for a location on a day
    question: What was the LoadZoneNCPC for a location on a specific day?
  - id: getLoadzonencpcInfo
    intent: Get LoadZoneNCPC service info
    question: What is the LoadZoneNCPC service?
  phrasing_ops: 6
  slug: iso-new-england-loadzonencpc-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /locations in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Locations API
  phrasing_intents:
  - id: getLocations
    intent: List core locations
    question: What are the hubs, load zones and external nodes in the ISO New England grid?
  - id: getLocationsAll
    intent: List all locations
    question: Can I get every location, including those not in the core list?
  - id: getLocationsByLocationId
    intent: Get a location by ID
    question: How do I look up one location by its location ID?
  phrasing_ops: 3
  slug: iso-new-england-locations-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /monthlyassetncpc in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Monthlyassetncpc API
  phrasing_intents:
  - id: getMonthlyassetncpc
    intent: Get monthly asset ncpc data
    question: Where is the monthly asset ncpc data?
  - id: getMonthlyassetncpcCurrent
    intent: Get the current NCPC monthly asset
    question: What is the most recent NCPC monthly asset data?
  - id: getMonthlyassetncpcInfo
    intent: Get service info for NCPC monthly asset
    question: Where can I read the service info for the NCPC monthly asset?
  - id: getMonthlyassetncpcMonthByMonth
    intent: Get a full month of NCPC asset data
    question: Can I pull every NCPCMonthlyAsset entry for one specific month?
  phrasing_ops: 4
  slug: iso-new-england-monthlyassetncpc-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /monthlylmpindex in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Monthlylmpindex API
  phrasing_intents:
  - id: getMonthlylmpindex
    intent: Get the monthly LMP index service
    question: What does the monthly LMP index service return?
  - id: getMonthlylmpindexCurrent
    intent: Get current monthly LMP indexes
    question: What are the current monthly LMP indexes for a service type?
  - id: getMonthlylmpindexInfo
    intent: Get monthly LMP index service info
    question: What does the monthly LMP index service document?
  - id: getMonthlylmpindexYearByYear
    intent: Get monthly LMP indexes for a year
    question: How do I get all monthly LMP indexes for a year?
  phrasing_ops: 4
  slug: iso-new-england-monthlylmpindex-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /monthlyper in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Monthlyper API
  phrasing_intents:
  - id: getMonthlyper
    intent: Get the MonthlyPER service info
    question: What does the MonthlyPER service offer?
  - id: getMonthlyperCurrent
    intent: Get the current MonthlyPER
    question: What is the current MonthlyPER?
  - id: getMonthlyperInfo
    intent: Get MonthlyPER service info
    question: What is the MonthlyPER service description?
  - id: getMonthlyperMonthByMonth
    intent: Get MonthlyPER for a month
    question: What MonthlyPER data is available for a given month?
  - id: getMonthlyperMonthByMonthCapacityZoneByCapacityZoneId
    intent: Get HourlyPER for a capacity zone
    question: What hourly capacity data is available for a capacity zone?
  phrasing_ops: 5
  slug: iso-new-england-monthlyper-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /morningreport in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Morningreport API
  phrasing_intents:
  - id: getMorningreport
    intent: Get the default Morning Report
    question: What does the default Morning Report endpoint return?
  - id: getMorningreportCurrent
    intent: Get today's Morning Report
    question: What is the most recent Morning Report for today?
  - id: getMorningreportDayByDay
    intent: Get the Morning Report for a day
    question: Where is the Morning Report for a specific day?
  - id: getMorningreportDayByDayAll
    intent: Get all Morning Report data for a day
    question: Can I get every report type for one day in one call?
  - id: getMorningreportDayByDayReportTypeByReportType
    intent: Get one Morning Report type for a day
    question: Can I fetch just one report type for a day?
  - id: getMorningreportInfo
    intent: Get Morning Report service info
    question: What does the Morning Report service document say?
  phrasing_ops: 6
  slug: iso-new-england-morningreport-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /ncpc in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Ncpc API
  phrasing_intents:
  - id: getNcpcByNCPCType
    intent: Get NCPC service info
    question: What does each NCPC type cover?
  - id: getNcpcByNCPCTypeCurrent
    intent: Get today's NCPC values
    question: What are the current NCPC values for a type?
  - id: getNcpcByNCPCTypeDayByDay
    intent: Get NCPC values for a day
    question: Can I pull all NCPC values for one day?
  - id: getNcpcByNCPCTypeInfo
    intent: Get NCPC service info
    question: What is the description of an NCPC type?
  - id: getNcpcByNCPCTypeMonthByMonth
    intent: Get NCPC values for a month
    question: Can I get a month of NCPC values?
  phrasing_ops: 5
  slug: iso-new-england-ncpc-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /networkload in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Networkload API
  phrasing_intents:
  - id: getNetworkload
    intent: Get the default regional network load
    question: What does the default regional network load endpoint return?
  - id: getNetworkloadCurrent
    intent: Get the current regional network load
    question: What is the current regional network load for ISO New England?
  - id: getNetworkloadInfo
    intent: Get regional network load service info
    question: What service info is available for regional network load?
  - id: getNetworkloadMonthByMonth
    intent: Get a full month of regional network load
    question: Can I get a whole month of regional network load data?
  phrasing_ops: 4
  slug: iso-new-england-networkload-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /nextdayoperationalcapacityreport in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Nextdayoperationalcapacityreport API
  phrasing_intents:
  - id: getNextdayoperationalcapacityreport
    intent: Get the default next-day capacity report
    question: Where is the default next-day operational capacity report?
  - id: getNextdayoperationalcapacityreportCurrent
    intent: Get the current next-day capacity report
    question: What is the most recently published next-day capacity report?
  - id: getNextdayoperationalcapacityreportDayByDay
    intent: Get next-day capacity for a date
    question: What is the next-day operational capacity for a specific day?
  - id: getNextdayoperationalcapacityreportInfo
    intent: Get next-day capacity service info
    question: What does the next-day capacity report service document say?
  phrasing_ops: 4
  slug: iso-new-england-nextdayoperationalcapacityreport-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 3 path template(s) under /nodalloadstat in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Nodalloadstat API
  phrasing_intents:
  - id: getNodalloadstat
    intent: Get nodal load statistics
    question: What is the current nodal load across the ISO New England grid?
  - id: getNodalloadstatInfo
    intent: Get nodal load statistics info
    question: What does the nodal load statistics data contain?
  - id: getNodalloadstatMonthByMonth
    intent: Get nodal load statistics for a month
    question: What were the nodal load statistics for a given month?
  phrasing_ops: 3
  slug: iso-new-england-nodalloadstat-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /nodalloadweight in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Nodalloadweight API
  phrasing_intents:
  - id: getNodalloadweight
    intent: Get nodal load weights for all load zones
    question: What are the nodal load weights across all load zones?
  - id: getNodalloadweightCurrentLoadzoneByLoadZoneId
    intent: Get current nodal load weight for a load zone
    question: What is the current nodal load weight for a load zone?
  - id: getNodalloadweightCurrentLocationByLocationId
    intent: Get current nodal load weight for a location
    question: What is the current nodal load weight at a specific location?
  - id: getNodalloadweightInfo
    intent: Get nodal load weight information
    question: What information is available about nodal load weights?
  - id: getNodalloadweightMonthByMonthLoadzoneByLoadZoneId
    intent: Get nodal load weights for a load zone by month
    question: What were the nodal load weights for a load zone in a given month?
  - id: getNodalloadweightMonthByMonthLocationByLocationId
    intent: Get nodal load weights for a location by month
    question: What were the nodal load weights at a location in a given month?
  phrasing_ops: 6
  slug: iso-new-england-nodalloadweight-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 20 path template(s) under /outages in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Outages API
  phrasing_intents:
  - id: getOutages
    intent: List current outages
    question: What outages are currently in progress?
  - id: getOutagesCurrentOutageTypeByOutageType
    intent: List current outages of one type
    question: Which outages of a given type are currently active?
  - id: getOutagesCurrentOutageTypeByOutageTypeCompanyByCompany
    intent: List current outages for a company
    question: Which outages are affecting a particular company right now?
  - id: getOutagesCurrentOutageTypeByOutageTypeEquipTypeByEquipType
    intent: List current outages by equipment type
    question: Which outages are on a specific type of equipment?
  - id: getOutagesCurrentOutageTypeByOutageTypeFlagsByFlags
    intent: List current outages with flags
    question: Which outages carry a given flag?
  - id: getOutagesCurrentOutageTypeByOutageTypePlannedDayByPlannedDay
    intent: List outages planned for a day
    question: Which outages are planned for a specific day?
  - id: getOutagesCurrentOutageTypeByOutageTypeRequestTypeByRequestType
    intent: List current outages by request type
    question: Which outages were requested in a certain way?
  - id: getOutagesCurrentOutageTypeByOutageTypeStationByStation
    intent: List current outages at a station
    question: Which outages are affecting a specific station?
  phrasing_ops: 20
  slug: iso-new-england-outages-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /performancescore in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Performancescore API
  phrasing_intents:
  - id: getPerformancescoreByType
    intent: Get a Performance Score type
    question: What does the default Performance Score resource return?
  - id: getPerformancescoreByTypeCurrent
    intent: Get the current Performance Score
    question: What is the latest Performance Score for a type?
  - id: getPerformancescoreByTypeInfo
    intent: Get Performance Score service info
    question: What service info is available for Performance Score?
  - id: getPerformancescoreByTypeMonthByMonth
    intent: Get Performance Scores for a month
    question: What Performance Scores were recorded in a given month?
  phrasing_ops: 4
  slug: iso-new-england-performancescore-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /powersystemconditions in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Powersystemconditions API
  phrasing_intents:
  - id: getPowersystemconditionsCurrent
    intent: Get current power system conditions
    question: What are the current power system conditions for the New England grid?
  - id: getPowersystemconditionsRange
    intent: Get power system conditions for a date range
    question: Can I pull system conditions for a specific start and end date?
  - id: getPowersystemconditionsYearByYear
    intent: Get power system conditions for one year
    question: What were the system conditions for a single year?
  - id: getPowersystemconditionsYears
    intent: List years with power system conditions data
    question: Which years have power system conditions data available?
  phrasing_ops: 4
  slug: iso-new-england-powersystemconditions-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /pricerespevent in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Pricerespevent API
  phrasing_intents:
  - id: getPricerespevent
    intent: Get the price response event service info
    question: What does the price response event service info include?
  - id: getPricerespeventCurrent
    intent: Get current price response events
    question: What price response events are active right now?
  - id: getPricerespeventInfo
    intent: Get Price Resp Event service metadata
    question: What metadata does the Price Resp Event web service publish about itself?
  - id: getPricerespeventMonthByMonth
    intent: Get price response events for a month
    question: What price response events happened in a given month?
  - id: getPricerespeventMonthByMonthLocationByLocation
    intent: Get price response events for a location
    question: What price response events happened at a specific location in a month?
  phrasing_ops: 5
  slug: iso-new-england-pricerespevent-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 9 path template(s) under /realtimeconstraints in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Realtimeconstraints API
  phrasing_intents:
  - id: getRealtimeconstraints
    intent: Get the default real-time constraints
    question: What does the default real-time constraints endpoint return?
  - id: getRealtimeconstraintsCurrent
    intent: Get today's real-time constraints
    question: What real-time constraints are in effect right now?
  - id: getRealtimeconstraintsCurrentHour
    intent: Get real-time constraints for the current hour
    question: What are the real-time constraints for the current hour?
  - id: getRealtimeconstraintsDayByDay
    intent: Get real-time constraints for a day
    question: What real-time constraints were in place on a given day?
  - id: getRealtimeconstraintsFinal
    intent: Get service info for final real-time constraints
    question: What does the final real-time constraints service info say?
  - id: getRealtimeconstraintsFinalCurrent
    intent: Get today's final real-time constraints
    question: What are the final real-time constraints for today?
  - id: getRealtimeconstraintsFinalDayByDay
    intent: Get final real-time constraints for a day
    question: Which transmission constraints were in effect during real time today?
  - id: getRealtimeconstraintsFinalInfo
    intent: Get info about the final RT constraints service
    question: What is the final real-time constraints web service and what does it cover?
  phrasing_ops: 9
  slug: iso-new-england-realtimeconstraints-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /realtimehourlydemand in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Realtimehourlydemand API
  phrasing_intents:
  - id: getRealtimehourlydemand
    intent: Get the default Real Time Hourly Demand
    question: Where do I get the Real Time Hourly Demand service info?
  - id: getRealtimehourlydemandCurrent
    intent: Get the current Real Time Hourly Demand
    question: What is the current Real Time Hourly Demand?
  - id: getRealtimehourlydemandCurrentLocationByLocationId
    intent: Get Real Time Hourly Demand for a location
    question: What is the Real Time Hourly Demand for a specific location?
  - id: getRealtimehourlydemandCurrentLocationTypeByLocationType
    intent: Get Real Time Hourly Demand by location type
    question: What is the Real Time Hourly Demand for a location type?
  - id: getRealtimehourlydemandDayByDayLocationByLocationId
    intent: Get hourly real-time demand for a location
    question: What hourly demand did New England grid demand report for a location yesterday?
  - id: getRealtimehourlydemandInfo
    intent: Get real-time hourly demand service info
    question: What locations and days does the hourly demand service cover?
  phrasing_ops: 6
  slug: iso-new-england-realtimehourlydemand-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /realtimehourlyoperatingreserve in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Realtimehourlyoperatingreserve API
  phrasing_intents:
  - id: getRealtimehourlyoperatingreserve
    intent: Get the Real Time Hourly Operating Reserve service
    question: What does the Real Time Hourly Operating Reserve service provide?
  - id: getRealtimehourlyoperatingreserveCurrentAll
    intent: Get current operating reserve for all locations
    question: What is the current Real Time Hourly Operating Reserve across all locations?
  - id: getRealtimehourlyoperatingreserveCurrentLocationByLocationId
    intent: Get current operating reserve for one location
    question: What is the current Real Time Hourly Operating Reserve at a specific location?
  - id: getRealtimehourlyoperatingreserveCurrentLocationTypeByLocationType
    intent: Get current operating reserve by location type
    question: What is the current operating reserve for a given location type?
  - id: getRealtimehourlyoperatingreserveDayByDayLocationByLocationId
    intent: Get a day's operating reserve for one location
    question: What was the Real Time Hourly Operating Reserve for a location each hour on a given day?
  - id: getRealtimehourlyoperatingreserveInfo
    intent: Get hourly operating reserve service info
    question: What service info is available for hourly operating reserve data?
  phrasing_ops: 6
  slug: iso-new-england-realtimehourlyoperatingreserve-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /reliabilityregionloadforecast in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Reliabilityregionloadforecast API
  phrasing_intents:
  - id: getReliabilityregionloadforecast
    intent: Get the default reliability region load forecast
    question: Where is the default reliability region load forecast endpoint?
  - id: getReliabilityregionloadforecastCurrent
    intent: Get the current reliability region load forecast
    question: What is the current reliability region load forecast?
  - id: getReliabilityregionloadforecastDayByDay
    intent: Get reliability region load forecast for a day
    question: What is the forecasted load for each reliability region on a given day?
  - id: getReliabilityregionloadforecastDayByDayAll
    intent: Get every entry of a day's regional load forecast
    question: Can I pull the entire set of RRFL entries published for one specific date?
  - id: getReliabilityregionloadforecastInfo
    intent: Get reliability region load forecast service info
    question: What service info is available for the reliability region load forecast?
  phrasing_ops: 5
  slug: iso-new-england-reliabilityregionloadforecast-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /schedule2varstatus in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Schedule2varstatus API
  phrasing_intents:
  - id: getSchedule2varstatus
    intent: Get Schedule2VarStatus info
    question: What does the Schedule2VarStatus service provide?
  - id: getSchedule2varstatusCurrent
    intent: Get the current Schedule 2 variation status
    question: What does the Schedule 2 variation status say about the electric grid right now?
  - id: getSchedule2varstatusInfo
    intent: Get Schedule2VarStatus service info
    question: What is the Schedule2VarStatus service?
  - id: getSchedule2varstatusMonthByMonth
    intent: Get Schedule2VarStatus for a month
    question: What were the Schedule2VarStatus values for a whole month?
  phrasing_ops: 4
  slug: iso-new-england-schedule2varstatus-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /seasonalpeakhourdata in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Seasonalpeakhourdata API
  phrasing_intents:
  - id: getSeasonalpeakhourdata
    intent: Get the seasonal peak hour data service info
    question: What does the seasonal peak hour data service offer?
  - id: getSeasonalpeakhourdataCurrent
    intent: Get the current seasonal peak hour data
    question: What are the seasonal peak hours for the current month?
  - id: getSeasonalpeakhourdataInfo
    intent: Get seasonal peak hour data service info
    question: Which endpoints and details does ISO New England publish about its SeasonalPeakHourData service?
  - id: getSeasonalpeakhourdataMonthByMonth
    intent: Get seasonal peak hour data for a month
    question: What were the seasonal peak hours for a given month?
  phrasing_ops: 4
  slug: iso-new-england-seasonalpeakhourdata-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /sevendayforecast in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Sevendayforecast API
  phrasing_intents:
  - id: getSevendayforecast
    intent: Get the default seven-day forecast
    question: Where do I start to get the seven-day forecast?
  - id: getSevendayforecastCurrent
    intent: Get the current seven-day forecast
    question: What is the most recent seven-day forecast?
  - id: getSevendayforecastDayByDay
    intent: Get the most recent seven-day forecast for a day
    question: Can I get the most recent seven-day forecast for a specific day?
  - id: getSevendayforecastDayByDayAll
    intent: Get the full seven-day forecast for a day
    question: Can I get every field of the seven-day forecast for a day?
  - id: getSevendayforecastInfo
    intent: Get seven-day forecast service info
    question: What does the seven-day forecast service offer?
  phrasing_ops: 5
  slug: iso-new-england-sevendayforecast-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /sevendaywindpowerforecast in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Sevendaywindpowerforecast API
  phrasing_intents:
  - id: getSevendaywindpowerforecast
    intent: Get the default wind power forecast
    question: Where is the default seven-day wind power forecast?
  - id: getSevendaywindpowerforecastCurrent
    intent: Get the current wind power forecast
    question: What is the current seven-day wind power forecast?
  - id: getSevendaywindpowerforecastDayByDay
    intent: Get the wind power forecast for a day
    question: What wind power forecast is available for a specific day?
  - id: getSevendaywindpowerforecastInfo
    intent: Get wind power forecast service info
    question: What is the service info for the wind power forecast?
  phrasing_ops: 4
  slug: iso-new-england-sevendaywindpowerforecast-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 6 path template(s) under /singlesrccontingencylimits in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Singlesrccontingencylimits API
  phrasing_intents:
  - id: getSinglesrccontingencylimits
    intent: Get the default Single Source contingency limits
    question: What does the default Single Source Contingency Limits endpoint return?
  - id: getSinglesrccontingencylimitsCurrent
    intent: Get today's Single Source contingency limits
    question: What is the Single Source contingency limit for today?
  - id: getSinglesrccontingencylimitsCurrentInterfaceByInterfaceName
    intent: Get current contingency limits for an interface
    question: What is the current Single Source contingency limit for a specific transmission interface?
  - id: getSinglesrccontingencylimitsDayByDay
    intent: Get Single Source contingency limits for a day
    question: What were the Single Source contingency limits for a past day?
  - id: getSinglesrccontingencylimitsDayByDayInterfaceByInterfaceName
    intent: Get a day of contingency limits for an interface
    question: What were the Single Source limits for one interface throughout a particular day?
  - id: getSinglesrccontingencylimitsInfo
    intent: Get Single Source contingency limits service info
    question: What does the Single Source contingency limits service report?
  phrasing_ops: 6
  slug: iso-new-england-singlesrccontingencylimits-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 5 path template(s) under /totaltransfercapability in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Totaltransfercapability API
  phrasing_intents:
  - id: getTotaltransfercapability
    intent: Get the default total transfer capability
    question: Where is the default TTC endpoint?
  - id: getTotaltransfercapabilityCurrent
    intent: Get the current total transfer capability
    question: What is the total transfer capability right now?
  - id: getTotaltransfercapabilityDayByDay
    intent: Get TTC for a whole month
    question: What is the total transfer capability for every day of a month?
  - id: getTotaltransfercapabilityForecast
    intent: Get the forecast total transfer capability
    question: What does the forecast say about total transfer capability?
  - id: getTotaltransfercapabilityInfo
    intent: Get TTC service information
    question: What does the TTC service information say?
  phrasing_ops: 5
  slug: iso-new-england-totaltransfercapability-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 4 path template(s) under /weeklylmpindex in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Weeklylmpindex API
  phrasing_intents:
  - id: getWeeklylmpindex
    intent: Get the weekly LMP index service
    question: What does the weekly LMP index service provide?
  - id: getWeeklylmpindexCurrent
    intent: Get the current weekly LMP index
    question: What is the latest weekly LMP index for a service type?
  - id: getWeeklylmpindexInfo
    intent: Get metadata about the Weekly LMP Index service
    question: What metadata does the Weekly LMP Index web service publish about itself?
  - id: getWeeklylmpindexYearByYear
    intent: Get weekly LMP index for a year
    question: What were the weekly LMP index values for a given year?
  phrasing_ops: 4
  slug: iso-new-england-weeklylmpindex-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 8 path template(s) under /whlsecost in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Whlsecost API
  phrasing_intents:
  - id: getWhlsecost
    intent: Get the WhlseCost service info
    question: What does the WhlseCost service offer?
  - id: getWhlsecostHourlyCurrentLocationByLocation
    intent: Get current hourly WhlseCost for a location
    question: What are the current hourly wholesale electricity costs at a location?
  - id: getWhlsecostHourlyMonthByMonthLocationByLocation
    intent: Get hourly WhlseCost for a month and location
    question: What were the hourly wholesale prices at a location last month?
  - id: getWhlsecostInfo
    intent: Get wholesale electricity cost service info
    question: What does the wholesale electricity cost service provide?
  - id: getWhlsecostMonthlyCurrentLocationByLocation
    intent: Get current monthly WhlseCost for a location
    question: What are the current monthly wholesale electricity costs at a location?
  - id: getWhlsecostMonthlyMonthByMonthLocationByLocation
    intent: Get monthly WhlseCost for a month and location
    question: What were the monthly wholesale prices at a location last month?
  - id: getWhlsecostYearlyCurrentLocationByLocation
    intent: Get current yearly WhlseCost for a location
    question: What are the current yearly wholesale electricity costs at a location?
  - id: getWhlsecostYearlyYearByYearLocationByLocation
    intent: Get yearly WhlseCost for a year and location
    question: What were the yearly wholesale prices at a location in a given year?
  phrasing_ops: 8
  slug: iso-new-england-whlsecost-api
- baseURL: https://webservices.iso-ne.com/api/v1.1
  baseurl_source: declared
  description: 2 path template(s) under /powersystem in the published ISO New England Web Services API v1.1 documentation.
  name: ISO New England Power System API
  phrasing_intents:
  - id: getPowersystem
    intent: Get the default power system resource
    question: What does the default power system resource return?
  - id: getPowersystemStatus
    intent: Get the power system regional status and OP4 alerts
    question: What is the current power system regional status?
  phrasing_ops: 2
  slug: iso-new-england-power-system-api
arazzos:
- description: Build a complete current picture of the New England power system - resolve the location registry, check feed freshness, then pull system load, generation fuel mix, Hub price and the hourly load foreca
  name: ISO New England grid snapshot
  slug: iso-new-england-grid-snapshot
- description: 'Explain a price event on a past operating day: pull the day-ahead hourly prices, the day''s transmission constraints, the fuel mix and the demand-response dispatch, then correlate the congestion compon'
  name: ISO New England price spike diagnosis
  slug: iso-new-england-price-spike-diagnosis
artifact_total: 117
collections:
- collection_type: open
  name: ISO New England Web Services API v1.1
  slug: open-iso-new-england-web-services
common:
- group: other
  href: https://artifacts.apis.io/iso-new-england/capabilities/iso-new-england-capability-edges.yml
  title: ISO New England Business Capability Map
  type: CapabilityMap
  url: capabilities/iso-new-england-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/iso-new-england/agentic-access/iso-new-england-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iso-new-england-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/iso-new-england/security/iso-new-england-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iso-new-england-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/iso-new-england/authentication/iso-new-england-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iso-new-england-authentication.yml
- group: docs
  href: https://artifacts.apis.io/iso-new-england/openapi/_original/iso-new-england-web-services-openapi.yml
  title: ISO New England Web Services API v1.1 (derived)
  type: OpenAPI
  url: openapi/_original/iso-new-england-web-services-openapi.yml
- group: docs
  href: https://artifacts.apis.io/iso-new-england/json-schema/iso-new-england-web-services-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/iso-new-england-web-services-schemas.json
- group: build
  href: https://artifacts.apis.io/iso-new-england/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/iso-new-england/vocabulary/iso-new-england-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iso-new-england-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iso-new-england/conventions/iso-new-england-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iso-new-england-conventions.yml
- group: design
  href: https://artifacts.apis.io/iso-new-england/errors/iso-new-england-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iso-new-england-problem-types.yml
- group: design
  href: https://artifacts.apis.io/iso-new-england/lifecycle/iso-new-england-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/iso-new-england-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/iso-new-england/changelog/iso-new-england-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/iso-new-england-changelog.yml
- group: design
  href: https://artifacts.apis.io/iso-new-england/conformance/iso-new-england-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iso-new-england-conformance.yml
- group: auth
  title: NERC and NPCC Compliance (mandatory reliability standards - no infosec certification is published)
  type: Compliance
  url: https://www.iso-ne.com/participate/rules-procedures/nerc-npcc
- group: build
  href: https://artifacts.apis.io/iso-new-england/packages/iso-new-england-packages.yml
  title: ''
  type: Packages
  url: packages/iso-new-england-packages.yml
- group: agent
  href: https://artifacts.apis.io/iso-new-england/well-known/iso-new-england-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iso-new-england-well-known.yml
- group: agent
  href: https://artifacts.apis.io/iso-new-england/mcp/iso-new-england-mcp.yml
  title: Candidate MCP tool set derived from the OpenAPI (no server is published by ISO New England)
  type: X-MCPServerCandidate
  url: mcp/iso-new-england-mcp.yml
- group: design
  href: https://artifacts.apis.io/iso-new-england/data-model/iso-new-england-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iso-new-england-data-model.yml
- group: other
  href: https://artifacts.apis.io/iso-new-england/overlays/iso-new-england-web-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/iso-new-england-web-services-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/iso-new-england/llms/iso-new-england-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iso-new-england-llms.txt
- group: agent
  href: https://artifacts.apis.io/iso-new-england/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/iso-new-england/arazzo/iso-new-england-grid-snapshot.yml
  title: ISO New England grid snapshot
  type: Arazzo
  url: arazzo/iso-new-england-grid-snapshot.yml
- group: design
  href: https://artifacts.apis.io/iso-new-england/arazzo/iso-new-england-price-spike-diagnosis.yml
  title: ISO New England price spike diagnosis
  type: Arazzo
  url: arazzo/iso-new-england-price-spike-diagnosis.yml
- group: company
  title: ''
  type: Website
  url: https://www.iso-ne.com/
- group: start
  title: ''
  type: Portal
  url: https://www.iso-ne.com/isoexpress/
- group: docs
  title: ''
  type: APIReference
  url: https://webservices.iso-ne.com/docs/v1.1/
- group: docs
  title: ''
  type: Documentation
  url: https://www.iso-ne.com/participate/support/web-services-data
- group: start
  title: ''
  type: SignUp
  url: https://www.iso-ne.com/signup
- group: docs
  title: ''
  type: Documentation
  url: https://www.iso-ne.com/markets-operations/iso-express
- group: other
  title: ''
  type: Regulation
  url: https://www.iso-ne.com/markets-operations/transmission-operations-services/oasis
- group: company
  title: ''
  type: Blog
  url: https://isonewswire.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://isonewswire.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iso-new-england/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/isonewengland
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@isonewengland
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iso-ne
- group: operate
  title: ''
  type: Support
  url: https://askiso.iso-ne.com/s/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.iso-ne.com/participate/support/web-services-data
- group: start
  title: Requests to Access Software and Systems - the data-feeds access rule
  type: GettingStarted
  url: https://www.iso-ne.com/participate/applications-status-changes/access-software-systems#data-feeds
- group: operate
  title: ''
  type: FAQ
  url: https://www.iso-ne.com/participate/support/faq
- group: other
  title: ''
  type: Glossary
  url: https://www.iso-ne.com/participate/support/glossary-acronyms
- group: operate
  title: Key Projects - the ISO's published forward work programme
  type: Roadmap
  url: https://www.iso-ne.com/committees/key-projects/
- group: commercial
  title: Legal and Privacy (terms of use and website conditions)
  type: TermsOfService
  url: https://www.iso-ne.com/legal-privacy
- group: commercial
  title: Legal and Privacy (cookies and website data collection)
  type: PrivacyPolicy
  url: https://www.iso-ne.com/legal-privacy
- group: commercial
  href: https://artifacts.apis.io/iso-new-england/terms/iso-new-england-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iso-new-england-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iso-new-england/privacy/iso-new-england-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iso-new-england-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iso-new-england/eligibility/iso-new-england-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iso-new-england-eligibility.yml
created: '2026-07-27'
description: ISO New England Inc. is the independent, nonprofit regional transmission organization authorized by the Federal Energy Regulatory Commission to operate the high-voltage power system, administer the wholesale electricity markets, and plan the power system for Connecticut, Rhode Island, Massachusetts, Vermont, New Hampshire, and most of Maine. Home market is the United States. It sits at the wholesale layer of the value chain, between generators, transmission owners, interconnections with New York and Canada, and the load-serving entities that resell power to retail customers - and it states on its own site that handling retail electricity is something it does not do. Its API posture is the sector's classic split, read from the wholesale end. Market and system data is genuinely open, so open that the ISO Express portal serves full nodal day-ahead LMP files as anonymous CSV and the public dashboards are backed by an anonymous JSON feed. Consumer data does not exist here at all,
  and cannot, because ISO New England holds no retail customer relationships and no Green Button, ESPI, or consumer data-portability mandate reaches it. The one documented programmatic contract, the Web Services API v1.1, is a real, richly documented RESTful surface of 477 path templates across 90 market and operations resources, but it answers 401 to anonymous callers - a developer must first create a free, self-serve ISO Express account, which the ISO says automatically grants access to the data feeds, and then authenticate with HTTP Basic over SSL.
examples:
- key_count: 1
  name: ISO New England Actualinterchange_Current
  slug: iso-new-england-actualinterchange_current
- key_count: 1
  name: ISO New England Dayaheadconstraints_Current
  slug: iso-new-england-dayaheadconstraints_current
- key_count: 1
  name: ISO New England Dayaheadhourlydemand_Current
  slug: iso-new-england-dayaheadhourlydemand_current
- key_count: 1
  name: ISO New England Fifteenminutelmp_Final_Current
  slug: iso-new-england-fifteenminutelmp_final_current
- key_count: 1
  name: ISO New England Fiveminutelmp_Current
  slug: iso-new-england-fiveminutelmp_current
- key_count: 1
  name: ISO New England Fiveminutelmp_Info
  slug: iso-new-england-fiveminutelmp_info
- key_count: 1
  name: ISO New England Fiveminutesystemload_Current
  slug: iso-new-england-fiveminutesystemload_current
- key_count: 1
  name: ISO New England Genfuelmix_Current
  slug: iso-new-england-genfuelmix_current
- key_count: 1
  name: ISO New England Genfuelmix_Info
  slug: iso-new-england-genfuelmix_info
- key_count: 1
  name: ISO New England Hourlyloadforecast_Current
  slug: iso-new-england-hourlyloadforecast_current
- key_count: 1
  name: ISO New England Locations_All
  slug: iso-new-england-locations_all
- key_count: 1
  name: ISO New England Morningreport_Current
  slug: iso-new-england-morningreport_current
- key_count: 1
  name: ISO New England Realtimehourlydemand_Current
  slug: iso-new-england-realtimehourlydemand_current
- key_count: 1
  name: ISO New England Sevendayforecast_Current
  slug: iso-new-england-sevendayforecast_current
json_schemas:
- name: ISO New England Web Services API v1.1 data model
  property_count: 0
  slug: iso-new-england-web-services-schemas
layout: provider
modified: '2026-09-16'
name: ISO New England
nav: Providers
network: true
overview: 'ISO New England publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 91 APIs, including Actualinterchange API, Ams API, Capacityscarcitycondition API, and 88 more. Tagged areas include Energy, United States, Electricity, Energy Markets, and Grid.


  The ISO New England catalog on APIs.io includes 1 Spectral governance ruleset.


  ISO New England''s developer surface includes authentication, code examples, changelog, developer portal, API reference, documentation, signup flow, and 40 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: ISO New England API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: iso-new-england-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 13.2
      score: 21.6
      weight: 0.15
    base: 51.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.17
  coverage:
    artifact_dirs: 35
    catalog_earned: 46.0
    catalog_earned_first_party: 5.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 33.3
    contract_quality: 69.6
    developer_ergonomics: 57.6
    discoverability: 69.6
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 91
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/iso-new-england/iso-new-england-2026-08-07T170922.png
security:
- kind: authentication
  name: ISO New England Authentication
  slug: iso-new-england-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ISO New England Domain Security
  slug: iso-new-england-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Read ISO New England capacity market results and system forecasts
  slug: iso-new-england-capacity-and-forecast
  url: https://artifacts.apis.io/iso-new-england/skills/iso-new-england-capacity-and-forecast.md
- name: Track ISO New England demand response and operating reserves
  slug: iso-new-england-demand-response-and-reserves
  url: https://artifacts.apis.io/iso-new-england/skills/iso-new-england-demand-response-and-reserves.md
- name: Pull historical ISO New England locational marginal prices
  slug: iso-new-england-historical-lmp-pull
  url: https://artifacts.apis.io/iso-new-england/skills/iso-new-england-historical-lmp-pull.md
- name: ISO New England real-time grid snapshot
  slug: iso-new-england-realtime-grid-snapshot
  url: https://artifacts.apis.io/iso-new-england/skills/iso-new-england-realtime-grid-snapshot.md
slug: iso-new-england
tags:
- Energy
- United States
- Electricity
- Energy Markets
- Grid
- Open Data
- Wholesale Markets
- Demand Response
- Renewables
- New England
website: https://www.iso-ne.com/
---
