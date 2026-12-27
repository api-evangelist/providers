---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Statistics Poland (GUS) Agentic Access
  operation_count: 321
  slug: stat-gov-pl-agentic-access
  summary_line: 321 operations
api_count: 12
apis:
- description: SOAP web service exposing the TERYT national territorial register (TERC, SIMC, ULIC, WMRODZ, NTS) as XML; free, registration required.
  name: TERYT ws1 API
  slug: teryt
- description: SOAP web service (BIR1, Baza Internetowa REGON) for searching the REGON business register by REGON, NIP or KRS; free, user key issued by email.
  name: REGON BIR1 API
  slug: regon
- baseURL: https://api.smup.gov.pl
  baseurl_source: declared
  description: The _1Obszary API from Statistics Poland (GUS) — 1 operation(s) for _1obszary.
  name: Statistics Poland (GUS) 1 Obszary API
  slug: stat-gov-pl-1obszary-api
- baseURL: https://api-sdp.stat.gov.pl
  baseurl_source: declared
  description: The _1Variable API from Statistics Poland (GUS) — 4 operation(s) for _1variable.
  name: Statistics Poland (GUS) 1 Variable API
  slug: stat-gov-pl-1variable-api
- baseURL: https://api-sdp.stat.gov.pl
  baseurl_source: declared
  description: The _2Indicator API from Statistics Poland (GUS) — 5 operation(s) for _2indicator.
  name: Statistics Poland (GUS) 2 Indicator API
  slug: stat-gov-pl-2indicator-api
- baseURL: https://api.smup.gov.pl
  baseurl_source: declared
  description: The _2Uslugi API from Statistics Poland (GUS) — 2 operation(s) for _2uslugi.
  name: Statistics Poland (GUS) 2 Uslugi API
  slug: stat-gov-pl-2uslugi-api
- baseURL: https://api-sdp.stat.gov.pl
  baseurl_source: declared
  description: The _3Dictionaries API from Statistics Poland (GUS) — 7 operation(s) for _3dictionaries.
  name: Statistics Poland (GUS) 3 Dictionaries API
  slug: stat-gov-pl-3dictionaries-api
- baseURL: https://api.smup.gov.pl
  baseurl_source: declared
  description: The _3Slowniki API from Statistics Poland (GUS) — 3 operation(s) for _3slowniki.
  name: Statistics Poland (GUS) 3 Slowniki API
  slug: stat-gov-pl-3slowniki-api
- baseURL: https://api-sdp.stat.gov.pl
  baseurl_source: declared
  description: The _4AreaSDP API from Statistics Poland (GUS) — 2 operation(s) for _4areasdp.
  name: Statistics Poland (GUS) 4 Area SDP API
  slug: stat-gov-pl-4areasdp-api
- baseURL: https://api.smup.gov.pl
  baseurl_source: declared
  description: The _4Wskazniki API from Statistics Poland (GUS) — 3 operation(s) for _4wskazniki.
  name: Statistics Poland (GUS) 4 Wskazniki API
  slug: stat-gov-pl-4wskazniki-api
- baseURL: https://api-sdp.stat.gov.pl
  baseurl_source: declared
  description: The _5ProductSDP API from Statistics Poland (GUS) — 3 operation(s) for _5productsdp.
  name: Statistics Poland (GUS) 5 Product SDP API
  slug: stat-gov-pl-5productsdp-api
- baseURL: https://api.smup.gov.pl
  baseurl_source: declared
  description: The _5Wersje API from Statistics Poland (GUS) — 1 operation(s) for _5wersje.
  name: Statistics Poland (GUS) 5 Wersje API
  slug: stat-gov-pl-5wersje-api
- baseURL: https://api-sdp.stat.gov.pl
  baseurl_source: declared
  description: The _7Version API from Statistics Poland (GUS) — 1 operation(s) for _7version.
  name: Statistics Poland (GUS) 7 Version API
  slug: stat-gov-pl-7version-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Aggregates API from Statistics Poland (GUS) — 3 operation(s) for aggregates.
  name: Statistics Poland (GUS) Aggregates API
  slug: stat-gov-pl-aggregates-api
- baseURL: https://api-dbw.stat.gov.pl
  baseurl_source: declared
  description: The AreaDBW API from Statistics Poland (GUS) — 2 operation(s) for areadbw.
  name: Statistics Poland (GUS) Area DBW API
  slug: stat-gov-pl-areadbw-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Attributes API from Statistics Poland (GUS) — 3 operation(s) for attributes.
  name: Statistics Poland (GUS) Attributes API
  slug: stat-gov-pl-attributes-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: Indicator # Name: List of indicators with description Notes: List of indicators with description'
  name: Statistics Poland (GUS) C000 Indicatore API
  slug: stat-gov-pl-c000indicatore-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-1 # Name: Number of ships in seaports (daily) Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not elsewhere specif'
  name: Statistics Poland (GUS) C001 M Ind111e API
  slug: stat-gov-pl-c001mind111e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-2 # Name: Number of ships in seaports (daily) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not els'
  name: Statistics Poland (GUS) C002 M Ind112e API
  slug: stat-gov-pl-c002mind112e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-3 # Name: Number of specific type of ships across various ports (daily) Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others '
  name: Statistics Poland (GUS) C003 M Ind113e API
  slug: stat-gov-pl-c003mind113e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-4 # Name: Number of ships in seaports (yearly) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not el'
  name: Statistics Poland (GUS) C004 M Ind114e API
  slug: stat-gov-pl-c004mind114e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-5 # Name: Number of ships in seaports (monthly) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not e'
  name: Statistics Poland (GUS) C005 M Ind115e API
  slug: stat-gov-pl-c005mind115e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-6 # Name: Number of calls/departures by ships to/from seaport (monthly) Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others '
  name: Statistics Poland (GUS) C006 M Ind116e API
  slug: stat-gov-pl-c006mind116e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-7 # Name: Number of calls/departures by ships to/from seaport (daily) Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e'
  name: Statistics Poland (GUS) C007 M Ind117e API
  slug: stat-gov-pl-c007mind117e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-8 # Name: Number of calls by ships at seaports (daily) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g'
  name: Statistics Poland (GUS) C008 M Ind118e API
  slug: stat-gov-pl-c008mind118e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-9 # Name: Number of departures by ships from seaports (daily) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as othe'
  name: Statistics Poland (GUS) C009 M Ind119e API
  slug: stat-gov-pl-c009mind119e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-10 # Name: Number of calls by ships at seaports (yearly) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e'
  name: Statistics Poland (GUS) C010 M Ind1110e API
  slug: stat-gov-pl-c010mind1110e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-11 # Name: Number of departures by ships from seaports (yearly) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as ot'
  name: Statistics Poland (GUS) C011 M Ind1111e API
  slug: stat-gov-pl-c011mind1111e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-12 # Name: Number of calls by ships at seaports (yearly) by country of origin and ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships c'
  name: Statistics Poland (GUS) C012 M Ind1112e API
  slug: stat-gov-pl-c012mind1112e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-1-13 # Name: Number of departures by ships from seaports (yearly) by country of origin and ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and '
  name: Statistics Poland (GUS) C013 M Ind1113e API
  slug: stat-gov-pl-c013mind1113e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-2-1 # Name: Cargo transport performance in relation to seaport in a given period of time (monthly) (import/export) Notes: Monthly data for the current and preceding (n-1) years are prelimi'
  name: Statistics Poland (GUS) C014 M Ind121e API
  slug: stat-gov-pl-c014mind121e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-2-2 # Name: Cargo transport performance in relation to seaport (yearly) by country of loading/unloading - TOP 5 Notes: Yearly data for the current and preceding (n-1) years are preliminary'
  name: Statistics Poland (GUS) C015 M Ind122e API
  slug: stat-gov-pl-c015mind122e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-2-3 # Name: Transport performance in relation to seaport (quarterly) by cargo category Notes: Quarterly data for the current and preceding (n-1) years are preliminary and might be revised.'
  name: Statistics Poland (GUS) C016 M Ind123e API
  slug: stat-gov-pl-c016mind123e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-2-4 # Name: Transport performance in relation to seaport (quarterly) by ship type Notes: Quarterly data for the current and preceding (n-1) years are preliminary and might be revised.'
  name: Statistics Poland (GUS) C017 M Ind124e API
  slug: stat-gov-pl-c017mind124e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-2-5 # Name: Avarage transport distance for 1 tonne of cargo in kilometers (monthly) Notes: Monthly data for the current and preceding (n-1) years are preliminary and might be revised.'
  name: Statistics Poland (GUS) C018 M Ind125e API
  slug: stat-gov-pl-c018mind125e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-2-6 # Name: Passengers transport performance in relation to seaport in a given period of time (quarterly) (received/shipped) Notes: Quarterly data for the current and preceding (n-1) years'
  name: Statistics Poland (GUS) C019 M Ind126e API
  slug: stat-gov-pl-c019mind126e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-2-7 # Name: Number of passengers on a cruise passenger excursion (quarterly) Notes: Quarterly data for the current and preceding (n-1) years are preliminary and might be revised.'
  name: Statistics Poland (GUS) C020 M Ind127e API
  slug: stat-gov-pl-c020mind127e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-2-8 # Name: Avarage transport distance for 1 passenger in kilometers (quarterly) Notes: Quarterly data for the current and preceding (n-1) years are preliminary and might be revised.'
  name: Statistics Poland (GUS) C021 M Ind128e API
  slug: stat-gov-pl-c021mind128e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-1 # Name: Emissions of pollutants in seaports (daily) by pollution category Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as oth'
  name: Statistics Poland (GUS) C022 M Ind131e API
  slug: stat-gov-pl-c022mind131e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-2 # Name: CO₂ emissions in seaports (monthly) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not els'
  name: Statistics Poland (GUS) C023 M Ind132e API
  slug: stat-gov-pl-c023mind132e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-3 # Name: SOₓ emissions in seaports (monthly) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not els'
  name: Statistics Poland (GUS) C024 M Ind133e API
  slug: stat-gov-pl-c024mind133e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-4 # Name: NOₓ emissions in seaports (monthly) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not els'
  name: Statistics Poland (GUS) C025 M Ind134e API
  slug: stat-gov-pl-c025mind134e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-5 # Name: PM emissions in seaports (monthly) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not else'
  name: Statistics Poland (GUS) C026 M Ind135e API
  slug: stat-gov-pl-c026mind135e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-6 # Name: CO₂ emissions in seaports (daily) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not elsew'
  name: Statistics Poland (GUS) C027 M Ind136e API
  slug: stat-gov-pl-c027mind136e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-7 # Name: SOₓ emissions in seaports (daily) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not elsew'
  name: Statistics Poland (GUS) C028 M Ind137e API
  slug: stat-gov-pl-c028mind137e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-8 # Name: NOₓ emissions in seaports (daily) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not elsew'
  name: Statistics Poland (GUS) C029 M Ind138e API
  slug: stat-gov-pl-c029mind138e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-9 # Name: PM emissions in seaports (daily) by ship type Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships classified as others (e.g. not elsewh'
  name: Statistics Poland (GUS) C030 M Ind139e API
  slug: stat-gov-pl-c030mind139e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 1-3-10 # Name: Emissions of pollutants by pollution category across various seaports (daily) Notes: Presented data apply only to cargo-carrying ships, passenger ships, tankers and ships clas'
  name: Statistics Poland (GUS) C031 M Ind1310e API
  slug: stat-gov-pl-c031mind1310e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-1 # Name: Number of transactions (daily) by vehicle type Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C032 D Ind211e API
  slug: stat-gov-pl-c032dind211e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-2 # Name: Number of transactions (daily) by Euro emission class Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C033 D Ind212e API
  slug: stat-gov-pl-c033dind212e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-3 # Name: Number of transactions (daily) by road number Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C034 D Ind213e API
  slug: stat-gov-pl-c034dind213e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-4 # Name: Number of transactions (monthly) by vehicle type Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C035 D Ind214e API
  slug: stat-gov-pl-c035dind214e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-5 # Name: Number of transactions (monthly) by Euro emission class Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C036 D Ind215e API
  slug: stat-gov-pl-c036dind215e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-6 # Name: Number of transactions (monthly) by road number Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C037 D Ind216e API
  slug: stat-gov-pl-c037dind216e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-11 # Name: Number of vehicles (daily) by vehicle type Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C038 D Ind2111e API
  slug: stat-gov-pl-c038dind2111e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-12 # Name: Number of vehicles (daily) by Euro emission class Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C039 D Ind2112e API
  slug: stat-gov-pl-c039dind2112e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-13 # Name: Number of vehicles (daily) by road number Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C040 D Ind2113e API
  slug: stat-gov-pl-c040dind2113e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-14 # Name: Number of vehicles (monthly) by vehicle type Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C041 D Ind2114e API
  slug: stat-gov-pl-c041dind2114e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-15 # Name: Number of vehicles (monthly) by Euro emission class Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C042 D Ind2115e API
  slug: stat-gov-pl-c042dind2115e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-1-16 # Name: Number of vehicles (monthly) by road number Notes: Data are preliminary and might be revised'
  name: Statistics Poland (GUS) C043 D Ind2116e API
  slug: stat-gov-pl-c043dind2116e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-1 # Name: Number of vehicles by vehicle type Notes: CEPiK: number of vehicles. Quarterly data were used for road tractors and lorries. Annual data were used for urban buses. Only vehicle'
  name: Statistics Poland (GUS) C044 D Ind231e API
  slug: stat-gov-pl-c044dind231e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-2 # Name: NMVOC emission by vehicle type Notes: NMVOCE - non-methane volatile organic compoundEmission was determined using the COPERT V calculator with the following data range applied:'
  name: Statistics Poland (GUS) C045 D Ind232e API
  slug: stat-gov-pl-c045dind232e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-3 # Name: PM2.5 emission by vehicle type Notes: PM2.5 - particulate matter 2.5Emission was determined using the COPERT V calculator with the following data range applied:CEPiK: number of'
  name: Statistics Poland (GUS) C046 D Ind233e API
  slug: stat-gov-pl-c046dind233e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-4 # Name: NOx emission by vehicle type Notes: NOx - nitrogen oxidesEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: number of vehicles. '
  name: Statistics Poland (GUS) C047 D Ind234e API
  slug: stat-gov-pl-c047dind234e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-5 # Name: CH4 emission by vehicle type Notes: CH4 - methaneEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: number of vehicles. Quarterl'
  name: Statistics Poland (GUS) C048 D Ind235e API
  slug: stat-gov-pl-c048dind235e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-6 # Name: CO2 emission by vehicle type Notes: CO2 - carbon dioxideEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: number of vehicles. Q'
  name: Statistics Poland (GUS) C049 D Ind236e API
  slug: stat-gov-pl-c049dind236e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-7 # Name: N2O emission by vehicle type Notes: N2O - nitrous oxideEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: number of vehicles. Qu'
  name: Statistics Poland (GUS) C050 D Ind237e API
  slug: stat-gov-pl-c050dind237e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-8 # Name: NMVOC emission by vehicles permissible gross weight Notes: NMVOC - non-methane volatile organic compoundEmission was determined using the COPERT V calculator with the following'
  name: Statistics Poland (GUS) C051 D Ind238e API
  slug: stat-gov-pl-c051dind238e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-9 # Name: PM 2.5 emission by vehicles permissible gross weight Notes: Local Time PLNotes PM 2.5 - particulate matter 2.5Emission was determined using the COPERT V calculator with the fol'
  name: Statistics Poland (GUS) C052 D Ind239e API
  slug: stat-gov-pl-c052dind239e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-10 # Name: NOx emission by vehicles permissible gross weight Notes: NOx - nitrogen oxidesEmission was determined using the COPERT V calculator with the following data range applied:CEPiK'
  name: Statistics Poland (GUS) C053 D Ind2310e API
  slug: stat-gov-pl-c053dind2310e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-11 # Name: CH4 emission by vehicles permissible gross weight Notes: CH4 - methaneEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: number'
  name: Statistics Poland (GUS) C054 D Ind2311e API
  slug: stat-gov-pl-c054dind2311e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-12 # Name: CO2 emission by vehicles permissible gross weight Notes: CO2 - carbon dioxideEmission was determined using the COPERT V calculator with the following data range applied:CEPiK:'
  name: Statistics Poland (GUS) C055 D Ind2312e API
  slug: stat-gov-pl-c055dind2312e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-13 # Name: N2O emission by vehicles permissible gross weight Notes: N2O - nitrous oxideEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: '
  name: Statistics Poland (GUS) C056 D Ind2313e API
  slug: stat-gov-pl-c056dind2313e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-14 # Name: NMVOC emission by Euro emission class Notes: NMVOC - non-methane volatile organic compoundEmission was determined using the COPERT V calculator with the following data range a'
  name: Statistics Poland (GUS) C057 D Ind2314e API
  slug: stat-gov-pl-c057dind2314e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-15 # Name: PM 2.5 emission by Euro emission class Notes: PM 2.5 - particulate matter 2.5Emission was determined using the COPERT V calculator with the following data range applied:CEPiK:'
  name: Statistics Poland (GUS) C058 D Ind2315e API
  slug: stat-gov-pl-c058dind2315e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-16 # Name: NOx emission by Euro emission class Notes: NOx - nitrogen oxidesEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: number of ve'
  name: Statistics Poland (GUS) C059 D Ind2316e API
  slug: stat-gov-pl-c059dind2316e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-17 # Name: CH4 emission by Euro emission class Notes: CH4 - methaneEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: number of vehicles. '
  name: Statistics Poland (GUS) C060 D Ind2317e API
  slug: stat-gov-pl-c060dind2317e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-18 # Name: CO2 emission by Euro emission class Notes: CO2 - carbon dioxideEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: number of veh'
  name: Statistics Poland (GUS) C061 D Ind2318e API
  slug: stat-gov-pl-c061dind2318e-api
- baseURL: https://api-transtat.stat.gov.pl
  baseurl_source: declared
  description: '# Symbol: 2-3-19 # Name: N2O emissionby by Euro emission class Notes: N2O - nitrous oxideEmission was determined using the COPERT V calculator with the following data range applied:CEPiK: number of ve'
  name: Statistics Poland (GUS) C062 D Ind2319e API
  slug: stat-gov-pl-c062dind2319e-api
- baseURL: https://strateg.stat.gov.pl
  baseurl_source: declared
  description: The Cohesion policies API from Statistics Poland (GUS) — 2 operation(s) for cohesion policies.
  name: Statistics Poland (GUS) Cohesion policies API
  slug: stat-gov-pl-cohesion-policies-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Data API from Statistics Poland (GUS) — 5 operation(s) for data.
  name: Statistics Poland (GUS) Data API
  slug: stat-gov-pl-data-api
- baseURL: https://api-dbw.stat.gov.pl
  baseurl_source: declared
  description: The Dictionaries API from Statistics Poland (GUS) — 6 operation(s) for dictionaries.
  name: Statistics Poland (GUS) Dictionaries API
  slug: stat-gov-pl-dictionaries-api
- baseURL: https://strateg.stat.gov.pl
  baseurl_source: declared
  description: The Indicators API from Statistics Poland (GUS) — 4 operation(s) for indicators.
  name: Statistics Poland (GUS) Indicators API
  slug: stat-gov-pl-indicators-api
- baseURL: https://strateg.stat.gov.pl
  baseurl_source: declared
  description: The Indicators metrics API from Statistics Poland (GUS) — 1 operation(s) for indicators metrics.
  name: Statistics Poland (GUS) Indicators metrics API
  slug: stat-gov-pl-indicators-metrics-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Levels API from Statistics Poland (GUS) — 3 operation(s) for levels.
  name: Statistics Poland (GUS) Levels API
  slug: stat-gov-pl-levels-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Measures API from Statistics Poland (GUS) — 3 operation(s) for measures.
  name: Statistics Poland (GUS) Measures API
  slug: stat-gov-pl-measures-api
- baseURL: https://strateg.stat.gov.pl
  baseurl_source: declared
  description: The Statistics by theme API from Statistics Poland (GUS) — 2 operation(s) for statistics by theme.
  name: Statistics Poland (GUS) Statistics by theme API
  slug: stat-gov-pl-statistics-by-theme-api
- baseURL: https://strateg.stat.gov.pl
  baseurl_source: declared
  description: The Strategies and programmes API from Statistics Poland (GUS) — 3 operation(s) for strategies and programmes.
  name: Statistics Poland (GUS) Strategies and programmes API
  slug: stat-gov-pl-strategies-and-programmes-api
- baseURL: https://strateg.stat.gov.pl
  baseurl_source: declared
  description: The Strategies and programmes coordinators API from Statistics Poland (GUS) — 1 operation(s) for strategies and programmes coordinators.
  name: Statistics Poland (GUS) Strategies and programmes coordinators API
  slug: stat-gov-pl-strategies-and-programmes-coordinators-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Subjects API from Statistics Poland (GUS) — 4 operation(s) for subjects.
  name: Statistics Poland (GUS) Subjects API
  slug: stat-gov-pl-subjects-api
- baseURL: https://strateg.stat.gov.pl
  baseurl_source: declared
  description: The Territorial data API from Statistics Poland (GUS) — 2 operation(s) for territorial data.
  name: Statistics Poland (GUS) Territorial data API
  slug: stat-gov-pl-territorial-data-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Units API from Statistics Poland (GUS) — 7 operation(s) for units.
  name: Statistics Poland (GUS) Units API
  slug: stat-gov-pl-units-api
- baseURL: https://api-dbw.stat.gov.pl
  baseurl_source: declared
  description: The Variable API from Statistics Poland (GUS) — 4 operation(s) for variable.
  name: Statistics Poland (GUS) Variable API
  slug: stat-gov-pl-variable-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Variables API from Statistics Poland (GUS) — 4 operation(s) for variables.
  name: Statistics Poland (GUS) Variables API
  slug: stat-gov-pl-variables-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Version API from Statistics Poland (GUS) — 2 operation(s) for version.
  name: Statistics Poland (GUS) Version API
  slug: stat-gov-pl-version-api
- baseURL: https://bdl.stat.gov.pl/api/v1
  baseurl_source: declared
  description: The Years API from Statistics Poland (GUS) — 3 operation(s) for years.
  name: Statistics Poland (GUS) Years API
  slug: stat-gov-pl-years-api
artifact_total: 138
common:
- group: other
  href: https://artifacts.apis.io/stat-gov-pl/capabilities/stat-gov-pl-capability-edges.yml
  title: Statistics Poland (GUS) Business Capability Map
  type: CapabilityMap
  url: capabilities/stat-gov-pl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stat-gov-pl/agentic-access/stat-gov-pl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stat-gov-pl-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stat-gov-pl/rate-limits/stat-gov-pl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stat-gov-pl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stat-gov-pl/plans/stat-gov-pl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stat-gov-pl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stat-gov-pl/rules/stat-gov-pl-rules.yml
  title: ''
  type: Spectral
  url: rules/stat-gov-pl-rules.yml
- group: design
  href: https://artifacts.apis.io/stat-gov-pl/json-ld/stat-gov-pl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stat-gov-pl-context.jsonld
- group: design
  href: https://artifacts.apis.io/stat-gov-pl/vocabulary/stat-gov-pl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stat-gov-pl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stat-gov-pl/data-model/stat-gov-pl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stat-gov-pl-data-model.yml
- group: design
  href: https://artifacts.apis.io/stat-gov-pl/conventions/stat-gov-pl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stat-gov-pl-conventions.yml
- group: design
  href: https://artifacts.apis.io/stat-gov-pl/errors/stat-gov-pl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stat-gov-pl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stat-gov-pl/conformance/stat-gov-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stat-gov-pl-conformance.yml
- group: other
  href: https://artifacts.apis.io/stat-gov-pl/hosts/stat-gov-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stat-gov-pl-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stat-gov-pl/authentication/stat-gov-pl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stat-gov-pl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stat-gov-pl/security/stat-gov-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stat-gov-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stat.gov.pl
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.stat.gov.pl
- group: docs
  title: ''
  type: Documentation
  url: https://api.stat.gov.pl/Home/BdlApi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.stat.gov.pl/Home/PolitykaPrywatnosci
- group: start
  title: ''
  type: Login
  url: https://dashboard.stat.gov.pl/
- group: commercial
  title: ''
  type: Pricing
  url: https://api.stat.gov.pl/Home/RegonApi
created: '2026-11-11'
description: 'Statistics Poland (Główny Urząd Statystyczny, GUS) is the Polish central statistical office. Through the API GUS portal (api.stat.gov.pl) it publishes free public APIs: BDL (Local Data Bank), SDP (Dissemination Knowledge Base), DBW (Knowledge Databases), TranStat (transport statistics), STRATEG (development strategy monitoring), SMUP (public services monitoring), and SOAP services for the TERYT territorial register and the REGON business register (BIR1).'
json_schemas:
- name: brak-wartosci-page
  property_count: 4
  slug: stat-gov-pl-brak-wartosci-page
- name: CohesionPolicy-data
  property_count: 0
  slug: stat-gov-pl-cohesion-policy-data
- name: dane
  property_count: 6
  slug: stat-gov-pl-dane
- name: dane-wskaznik
  property_count: 41
  slug: stat-gov-pl-dane-wskaznik
- name: data-page
  property_count: 4
  slug: stat-gov-pl-data-page
- name: DInd2116
  property_count: 45
  slug: stat-gov-pl-dind2116
- name: DInd216
  property_count: 45
  slug: stat-gov-pl-dind216
- name: DInd2314
  property_count: 14
  slug: stat-gov-pl-dind2314
- name: DInd2315
  property_count: 14
  slug: stat-gov-pl-dind2315
- name: DInd2316
  property_count: 14
  slug: stat-gov-pl-dind2316
- name: DInd2317
  property_count: 14
  slug: stat-gov-pl-dind2317
- name: element
  property_count: 6
  slug: stat-gov-pl-element
- name: flaga-page
  property_count: 4
  slug: stat-gov-pl-flaga-page
- name: flaga-pages
  property_count: 4
  slug: stat-gov-pl-flaga-pages
- name: Indicator-availableDimensions
  property_count: 10
  slug: stat-gov-pl-indicator-available-dimensions
- name: Indicator-generalData
  property_count: 7
  slug: stat-gov-pl-indicator-general-data
- name: jednostki-terytorialne-page
  property_count: 4
  slug: stat-gov-pl-jednostki-terytorialne-page
- name: lista-wskaznikow
  property_count: 6
  slug: stat-gov-pl-lista-wskaznikow
- name: Metadata
  property_count: 11
  slug: stat-gov-pl-metadata
- name: Metrics-data
  property_count: 14
  slug: stat-gov-pl-metrics-data
- name: metryczka
  property_count: 13
  slug: stat-gov-pl-metryczka
- name: obszar-1-1-0
  property_count: 6
  slug: stat-gov-pl-obszar-1-1-0
- name: SingleUnitData
  property_count: 11
  slug: stat-gov-pl-single-unit-data
- name: SingleVariableData
  property_count: 12
  slug: stat-gov-pl-single-variable-data
- name: sposob-prezentacji-miara-page-1.1.0
  property_count: 4
  slug: stat-gov-pl-sposob-prezentacji-miara-page-1-1-0
- name: StrategiesProgrammes-data
  property_count: 5
  slug: stat-gov-pl-strategies-programmes-data
- name: SubjectDetails
  property_count: 13
  slug: stat-gov-pl-subject-details
- name: tajnosc-page
  property_count: 4
  slug: stat-gov-pl-tajnosc-page
- name: TerritorialDataSummary
  property_count: 1
  slug: stat-gov-pl-territorial-data-summary
- name: UnitDetails
  property_count: 10
  slug: stat-gov-pl-unit-details
- name: VariableDetails
  property_count: 14
  slug: stat-gov-pl-variable-details
- name: wskaznik-produkt
  property_count: 10
  slug: stat-gov-pl-wskaznik-produkt
- name: wskaznik
  property_count: 6
  slug: stat-gov-pl-wskaznik
- name: wskaznik-usluga
  property_count: 5
  slug: stat-gov-pl-wskaznik-usluga
- name: wymiar-pozycja-wskaznik-1-1-0
  property_count: 8
  slug: stat-gov-pl-wymiar-pozycja-wskaznik-1-1-0
jsonld:
- class_count: 120
  name: Stat Gov Pl Context
  property_count: 274
  slug: stat-gov-pl-context
layout: provider
modified: '2026-11-11'
name: Statistics Poland (GUS)
nav: Providers
network: true
overview: 'Statistics Poland (GUS) publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 96 APIs, including 1 Obszary API, 1 Variable API, 2 Indicator API, and 93 more. Tagged areas include Government, Statistics, Open Data, Poland, and Public Sector.


  The Statistics Poland (GUS) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Statistics Poland (GUS)''s developer surface includes authentication, documentation, pricing, and 17 more developer resources.'
plans:
- name: Statistics Poland (GUS) Plans Pricing
  plan_count: 1
  slug: stat-gov-pl-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 8
  name: Statistics Poland (GUS) Rate Limits
  slug: stat-gov-pl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Statistics Poland (GUS) API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 10
  slug: stat-gov-pl-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 13.3
      score: 18.3
      weight: 0.15
    base: 43.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.65
  coverage:
    artifact_dirs: 22
    catalog_earned: 83.8
    catalog_earned_first_party: 20.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 63.1
    developer_ergonomics: 30.2
    discoverability: 67.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 94
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Statistics Poland (GUS) Authentication
  slug: stat-gov-pl-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Statistics Poland (GUS) Domain Security
  slug: stat-gov-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stat-gov-pl
tags:
- Government
- Statistics
- Open Data
- Poland
- Public Sector
- Business Register
- Geography
website: https://stat.gov.pl
---
