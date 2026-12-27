---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: disease.sh Agentic Access
  operation_count: 41
  slug: disease-sh-agentic-access
  summary_line: 41 operations
api_count: 1
apis:
- baseURL: https://disease.sh/v3
  baseurl_source: declared
  description: (COVID-19 related mobility trend data from Apple, updated every 24 hours)
  name: 'disease.sh COVID-19: Apple API'
  phrasing_intents:
  - id: getV3Covid19AppleCountries
    intent: List countries with Apple mobility data
    question: Which countries have Apple mobility data available?
  - id: getV3Covid19AppleCountriesByCountry
    intent: List subregions of a country with Apple mobility data
    question: Which subregions in a country have Apple mobility data?
  - id: getV3Covid19AppleCountriesByCountryBySubregions
    intent: Get Apple mobility data for a country's subregions
    question: How much has driving, transit and walking changed in a region since January 13?
  phrasing_ops: 3
  slug: disease-sh-covid-19-apple-api
- baseURL: https://disease.sh/v3
  baseurl_source: declared
  description: (COVID-19 individual government reported data, updated every 24 hours)
  name: 'disease.sh COVID-19: Government API'
  phrasing_intents:
  - id: getV3Covid19Gov
    intent: List countries with government data
    question: Which countries have government-reported COVID-19 data?
  - id: getV3Covid19GovByCountry
    intent: Get government COVID-19 data for a country
    question: How many cases and deaths has a government reported for a country?
  phrasing_ops: 2
  slug: disease-sh-covid-19-government-api
- baseURL: https://disease.sh/v3
  baseurl_source: declared
  description: (COVID-19 data sourced from Johns Hopkins University, updated every 10 minutes)
  name: 'disease.sh COVID-19: JHUCSSE API'
  phrasing_intents:
  - id: getV3Covid19Jhucsse
    intent: Get global COVID-19 totals by country and province
    question: What are the world's total confirmed and death cases by country and province?
  - id: getV3Covid19JhucsseCounties
    intent: Get COVID-19 totals for all US counties
    question: What are the latest confirmed and death cases for every US county?
  - id: getV3Covid19JhucsseCountiesByCounty
    intent: Get COVID-19 totals for one US county
    question: What are the confirmed and death cases for a specific US county?
  - id: getV3Covid19Historical
    intent: Get global COVID-19 time series data
    question: Can I get daily global COVID-19 case counts over time?
  - id: getV3Covid19HistoricalAll
    intent: Get global accumulated COVID-19 time series
    question: What is the full global accumulated time series of COVID-19 cases?
  - id: getV3Covid19HistoricalByCountry
    intent: Get a country's COVID-19 time series
    question: Can I get daily case counts for one country over time?
  - id: getV3Covid19HistoricalByCountries
    intent: Get country-by-country COVID-19 time series
    question: How are confirmed cases and deaths trending over time in several countries?
  - id: getV3Covid19HistoricalByCountryByProvince
    intent: Get COVID-19 history for one province
    question: What is the daily case and death history for a single province within a country?
  phrasing_ops: 11
  slug: disease-sh-covid-19-jhucsse-api
- baseURL: https://disease.sh/v3
  baseurl_source: declared
  description: (COVID-19 data sourced from the New York Times, updated every 24 hours)
  name: 'disease.sh COVID-19: NYT API'
  phrasing_intents:
  - id: getV3Covid19NytStates
    intent: Get state-level US COVID-19 time series data
    question: How has the US pandemic trended state by state?
  - id: getV3Covid19NytStatesByState
    intent: Get COVID-19 time series for specific states
    question: How do I pull daily case counts for Illinois and California?
  - id: getV3Covid19NytCounties
    intent: Get county-level US COVID-19 time series data
    question: Which US counties have the most cases?
  - id: getV3Covid19NytCountiesByCounty
    intent: Get county COVID-19 time series data
    question: How many total cases did Alameda and Humboldt counties report over the last week?
  - id: getV3Covid19NytUsa
    intent: Get USA-wide COVID-19 time series data
    question: What's the daily USA-wide case and death total from the New York Times data?
  phrasing_ops: 5
  slug: disease-sh-covid-19-nyt-api
- baseURL: https://disease.sh/v3
  baseurl_source: declared
  description: (COVID-19 therapeutic trial data from raps.org, updated every 24 hours)
  name: 'disease.sh COVID-19: Therapeutics API'
  phrasing_intents:
  - id: getV3Covid19Therapeutics
    intent: Get COVID-19 therapeutics trial data
    question: Which drugs are in clinical trials for treating COVID-19?
  phrasing_ops: 1
  slug: disease-sh-covid-19-therapeutics-api
- baseURL: https://disease.sh/v3
  baseurl_source: declared
  description: (COVID-19 vaccine trial data from raps.org, updated every 24 hours)
  name: 'disease.sh COVID-19: Vaccine API'
  phrasing_intents:
  - id: getV3Covid19Vaccine
    intent: Get global COVID-19 vaccine trial data
    question: What vaccine trials are underway for COVID-19?
  - id: getV3Covid19VaccineCoverage
    intent: Get total global vaccine doses administered
    question: How many COVID-19 vaccine doses have been given worldwide?
  - id: getV3Covid19VaccineCoverageCountries
    intent: Get vaccine doses by country
    question: Which countries have reported COVID-19 vaccine doses?
  - id: getV3Covid19VaccineCoverageCountriesByCountry
    intent: Get a country's vaccine doses administered
    question: How many COVID-19 vaccine doses has a specific country given?
  - id: getV3Covid19VaccineCoverageStates
    intent: Get vaccine doses by U.S. state
    question: How many COVID-19 vaccine doses have been given in U.S. states?
  - id: getV3Covid19VaccineCoverageStatesByState
    intent: Get COVID-19 vaccine doses for one US state
    question: How many COVID-19 vaccine doses has California administered so far?
  phrasing_ops: 6
  slug: disease-sh-covid-19-vaccine-api
- baseURL: https://disease.sh/v3
  baseurl_source: declared
  description: (COVID-19 data from The European Surveillance System -TESSy, provided by [Austria, Belgium, Bulgaria, Croatia, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Iceland, Ir
  name: 'disease.sh COVID-19: Variants API'
  phrasing_intents:
  - id: getV3Covid19VariantsCountries
    intent: List countries with ECDC variant data
    question: Which countries does ECDC variant data cover?
  - id: getV3Covid19VariantsCountriesByCountry
    intent: Get ECDC variant data for a country
    question: How many cases of each COVID-19 variant are reported in a country?
  phrasing_ops: 2
  slug: disease-sh-covid-19-variants-api
- baseURL: https://disease.sh/v3
  baseurl_source: declared
  description: (COVID-19 data sourced from Worldometers, updated every 10 minutes)
  name: 'disease.sh COVID-19: Worldometers API'
  phrasing_intents:
  - id: getV3Covid19All
    intent: Get global COVID-19 totals
    question: What are the world's total COVID-19 cases, deaths and recoveries today?
  - id: getV3Covid19States
    intent: Get US state COVID-19 totals
    question: How many cases and deaths does each US state have?
  - id: getV3Covid19StatesByStates
    intent: Get COVID-19 totals for US states
    question: What are the case totals for California and Texas?
  - id: getV3Covid19Continents
    intent: Get continent COVID-19 totals
    question: How are the continents doing with COVID-19 cases and deaths?
  - id: getV3Covid19ContinentsByContinent
    intent: Get COVID-19 totals for one continent
    question: How are cases and deaths in Europe today compared with yesterday?
  - id: getV3Covid19Countries
    intent: Get country COVID-19 totals
    question: What are the world's country totals for cases and deaths?
  - id: getV3Covid19CountriesByCountry
    intent: Get COVID-19 totals for one country
    question: What are the latest COVID-19 cases and deaths for France?
  - id: getV3Covid19CountriesByCountries
    intent: Compare COVID-19 totals for a list of countries
    question: How do I compare COVID-19 figures across a comma-separated list of countries in one call?
  phrasing_ops: 8
  slug: disease-sh-covid-19-worldometers-api
- baseURL: https://disease.sh/v3
  baseurl_source: declared
  description: (Influenza data reported by the United States CDC, updated every 24 hours)
  name: 'disease.sh Influenza: CDC API'
  phrasing_intents:
  - id: getV3InfluenzaCdcILINet
    intent: Get ILI data for the 2019 and 2020 outbreaks
    question: What percent of doctor visits were for influenza-like illness in the 2019 and 2020 outbreaks?
  - id: getV3InfluenzaCdcUSCL
    intent: Get USCL influenza report data for 2019 and 2020
    question: What does the USCL influenza report say about the 2019 and 2020 outbreaks?
  - id: getV3InfluenzaCdcUSPHL
    intent: Get USPHL influenza report data for 2019 and 2020
    question: What does the USPHL influenza report say about the 2019 and 2020 outbreaks?
  phrasing_ops: 3
  slug: disease-sh-influenza-cdc-api
artifact_total: 116
collections:
- collection_type: open
  name: 'disease.sh Docs - An open API for disease-related statistics COVID-19: Apple API'
  slug: open-disease-sh-covid-19-apple-api
- collection_type: open
  name: 'disease.sh Docs - An open API for disease-related statistics COVID-19: Apple COVID-19: Government API'
  slug: open-disease-sh-covid-19-government-api
- collection_type: open
  name: 'disease.sh Docs - An open API for disease-related statistics COVID-19: Apple COVID-19: JHUCSSE API'
  slug: open-disease-sh-covid-19-jhucsse-api
- collection_type: open
  name: 'disease.sh Docs - An open API for disease-related statistics COVID-19: Apple COVID-19: NYT API'
  slug: open-disease-sh-covid-19-nyt-api
- collection_type: open
  name: 'disease.sh Docs - An open API for disease-related statistics COVID-19: Apple COVID-19: Therapeutics API'
  slug: open-disease-sh-covid-19-therapeutics-api
- collection_type: open
  name: 'disease.sh Docs - An open API for disease-related statistics COVID-19: Apple COVID-19: Vaccine API'
  slug: open-disease-sh-covid-19-vaccine-api
- collection_type: open
  name: 'disease.sh Docs - An open API for disease-related statistics COVID-19: Apple COVID-19: Variants API'
  slug: open-disease-sh-covid-19-variants-api
- collection_type: open
  name: 'disease.sh Docs - An open API for disease-related statistics COVID-19: Apple COVID-19: Worldometers API'
  slug: open-disease-sh-covid-19-worldometers-api
- collection_type: open
  name: 'disease.sh Docs - An open API for disease-related statistics COVID-19: Apple Influenza: CDC API'
  slug: open-disease-sh-influenza-cdc-api
common:
- group: design
  href: https://artifacts.apis.io/disease-sh/rules/disease-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/disease-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/disease-sh/rules/disease-sh-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/disease-sh-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/disease-sh/json-ld/disease-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/disease-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/disease-sh/vocabulary/disease-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/disease-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/disease-sh/data-model/disease-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/disease-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/disease-sh/conformance/disease-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disease-sh-conformance.yml
- group: other
  href: https://artifacts.apis.io/disease-sh/overlays/disease-sh-covid-19-apple-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/disease-sh-covid-19-apple-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/disease-sh/hosts/disease-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/disease-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/disease-sh/vendors/disease-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/disease-sh-vendors.yml
- group: other
  href: https://artifacts.apis.io/disease-sh/capabilities/disease-sh-capability-edges.yml
  title: disease.sh Business Capability Map
  type: CapabilityMap
  url: capabilities/disease-sh-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/disease-sh/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: commercial
  href: https://artifacts.apis.io/disease-sh/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://disease.sh/
- group: agent
  href: https://artifacts.apis.io/disease-sh/agentic-access/disease-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/disease-sh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/disease-sh/security/disease-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disease-sh-domain-security.yml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/disease-sh
- group: docs
  title: ''
  type: Documentation
  url: https://disease.sh/docs/
created: '2026-06-13'
description: disease.sh is an open API providing reliable global disease statistics, including COVID-19 worldwide and country-level data, US state breakdowns, historical case counts, vaccine and therapeutic coverage, influenza outbreak data from the CDC, and mobility metrics from Apple and government sources. The API is completely free to use, requires no authentication, and supports CORS for browser-based integrations.
examples:
- key_count: 3
  name: Countriesfullvaccinetimeline
  slug: countriesFullVaccineTimeline
- key_count: 3
  name: Countriessimplevaccinetimeline
  slug: countriesSimpleVaccineTimeline
- key_count: 3
  name: Countryfullvaccinetimeline
  slug: countryFullVaccineTimeline
- key_count: 3
  name: Countrysimplevaccinetimeline
  slug: countrySimpleVaccineTimeline
- key_count: 3
  name: Fullvaccinetimeline
  slug: fullVaccineTimeline
- key_count: 7
  name: Get_Fulltimeline_200
  slug: get_fullTimeline_200
- key_count: 7
  name: Get_Simpletimeline_200
  slug: get_simpleTimeline_200
- key_count: 3
  name: Simplevaccinetimeline
  slug: simpleVaccineTimeline
- key_count: 3
  name: Statefullvaccinetimeline
  slug: stateFullVaccineTimeline
- key_count: 3
  name: Statesimplevaccinetimeline
  slug: stateSimpleVaccineTimeline
- key_count: 3
  name: Statesfullvaccinetimeline
  slug: statesFullVaccineTimeline
- key_count: 3
  name: Statessimplevaccinetimeline
  slug: statesSimpleVaccineTimeline
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/disease-sh.png
json_schemas:
- name: ILINet
  property_count: 9
  slug: ILINet
- name: USCL
  property_count: 7
  slug: USCL
- name: USPHL
  property_count: 9
  slug: USPHL
- name: covidAll
  property_count: 20
  slug: covidAll
- name: covidAppleCountries
  property_count: 0
  slug: covidAppleCountries
- name: covidAppleData
  property_count: 3
  slug: covidAppleData
- name: covidAppleSubregions
  property_count: 2
  slug: covidAppleSubregions
- name: covidContinent
  property_count: 20
  slug: covidContinent
- name: covidContinents
  property_count: 0
  slug: covidContinents
- name: covidCountries
  property_count: 0
  slug: covidCountries
- name: covidCountry
  property_count: 23
  slug: covidCountry
- name: covidGov
  property_count: 0
  slug: covidGov
- name: covidHistorical
  property_count: 0
  slug: covidHistorical
- name: covidHistoricalAll
  property_count: 3
  slug: covidHistoricalAll
- name: covidHistoricalCountries
  property_count: 0
  slug: covidHistoricalCountries
- name: covidHistoricalCountry
  property_count: 3
  slug: covidHistoricalCountry
- name: covidHistoricalProvince
  property_count: 3
  slug: covidHistoricalProvince
- name: covidHistoricalProvinces
  property_count: 0
  slug: covidHistoricalProvinces
- name: covidHistoricalUSCounties
  property_count: 0
  slug: covidHistoricalUSCounties
- name: covidHistoricalUSCounty
  property_count: 0
  slug: covidHistoricalUSCounty
- name: covidJHUCounties
  property_count: 0
  slug: covidJHUCounties
- name: covidJHUCountries
  property_count: 6
  slug: covidJHUCountries
- name: covidJHUCounty
  property_count: 6
  slug: covidJHUCounty
- name: covidNYTCounty
  property_count: 0
  slug: covidNYTCounty
- name: covidNYTState
  property_count: 0
  slug: covidNYTState
- name: covidNYTUSA
  property_count: 0
  slug: covidNYTUSA
- name: covidState
  property_count: 12
  slug: covidState
- name: covidStates
  property_count: 0
  slug: covidStates
- name: covidAll
  property_count: 20
  slug: disease-sh-covid-all
- name: covidAppleCountries
  property_count: 0
  slug: disease-sh-covid-apple-countries
- name: covidAppleData
  property_count: 3
  slug: disease-sh-covid-apple-data
- name: covidAppleSubregions
  property_count: 2
  slug: disease-sh-covid-apple-subregions
- name: covidContinent
  property_count: 20
  slug: disease-sh-covid-continent
- name: covidContinents
  property_count: 0
  slug: disease-sh-covid-continents
- name: covidCountries
  property_count: 0
  slug: disease-sh-covid-countries
- name: covidCountry
  property_count: 23
  slug: disease-sh-covid-country
- name: covidGov
  property_count: 0
  slug: disease-sh-covid-gov
- name: covidHistoricalAll
  property_count: 3
  slug: disease-sh-covid-historical-all
- name: covidHistoricalCountry
  property_count: 3
  slug: disease-sh-covid-historical-country
- name: covidHistoricalProvince
  property_count: 3
  slug: disease-sh-covid-historical-province
- name: covidHistorical
  property_count: 0
  slug: disease-sh-covid-historical
- name: covidHistoricalUSCounty
  property_count: 0
  slug: disease-sh-covid-historical-uscounty
- name: covidJHUCountries
  property_count: 6
  slug: disease-sh-covid-jhucountries
- name: covidNYTCounty
  property_count: 0
  slug: disease-sh-covid-nytcounty
- name: covidNYTState
  property_count: 0
  slug: disease-sh-covid-nytstate
- name: covidNYTUSA
  property_count: 0
  slug: disease-sh-covid-nytusa
- name: covidState
  property_count: 12
  slug: disease-sh-covid-state
- name: influenzaILINet
  property_count: 3
  slug: disease-sh-influenza-ilinet
- name: influenzaUSCL
  property_count: 3
  slug: disease-sh-influenza-uscl
- name: influenzaUSPHL
  property_count: 3
  slug: disease-sh-influenza-usphl
- name: therapeutics
  property_count: 4
  slug: disease-sh-therapeutics
- name: vaccineCountriesCoverage
  property_count: 0
  slug: disease-sh-vaccine-countries-coverage
- name: vaccineCountryCoverage
  property_count: 2
  slug: disease-sh-vaccine-country-coverage
- name: vaccineCoverage
  property_count: 0
  slug: disease-sh-vaccine-coverage
- name: vaccineStateCoverage
  property_count: 2
  slug: disease-sh-vaccine-state-coverage
- name: vaccineStatesCoverage
  property_count: 0
  slug: disease-sh-vaccine-states-coverage
- name: vaccines
  property_count: 4
  slug: disease-sh-vaccines
- name: variantsCountriesECDC
  property_count: 0
  slug: disease-sh-variants-countries-ecdc
- name: variantsECDC
  property_count: 0
  slug: disease-sh-variants-ecdc
- name: fullVaccineTimeline
  property_count: 0
  slug: fullVaccineTimeline
- name: influenzaILINet
  property_count: 3
  slug: influenzaILINet
- name: influenzaUSCL
  property_count: 3
  slug: influenzaUSCL
- name: influenzaUSPHL
  property_count: 3
  slug: influenzaUSPHL
- name: phases
  property_count: 2
  slug: phases
- name: simpleVaccineTimeline
  property_count: 1
  slug: simpleVaccineTimeline
- name: therapeutic
  property_count: 7
  slug: therapeutic
- name: therapeutics
  property_count: 4
  slug: therapeutics
- name: vaccine
  property_count: 6
  slug: vaccine
- name: vaccineCountriesCoverage
  property_count: 0
  slug: vaccineCountriesCoverage
- name: vaccineCountryCoverage
  property_count: 2
  slug: vaccineCountryCoverage
- name: vaccineCoverage
  property_count: 0
  slug: vaccineCoverage
- name: vaccineStateCoverage
  property_count: 2
  slug: vaccineStateCoverage
- name: vaccineStatesCoverage
  property_count: 0
  slug: vaccineStatesCoverage
- name: vaccines
  property_count: 4
  slug: vaccines
- name: variantsCountriesECDC
  property_count: 0
  slug: variantsCountriesECDC
- name: variantsECDC
  property_count: 0
  slug: variantsECDC
jsonld:
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
- class_count: 0
  name: context Context
  property_count: 18
  slug: context
- class_count: 25
  name: Disease Sh Context
  property_count: 64
  slug: disease-sh-context
layout: provider
modified: '2026-06-13'
name: disease.sh
nav: Providers
network: true
overview: 'disease.sh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including COVID-19: Apple API, COVID-19: Government API, COVID-19: JHUCSSE API, and 6 more. Tagged areas include COVID-19, Disease, Health, Epidemiology, and Influenza.


  The disease.sh catalog on APIs.io includes 3 JSON-LD contexts and 2 Spectral governance rulesets.


  disease.sh''s developer surface includes GitHub presence, documentation, and 15 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 38
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: disease.sh — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: disease-sh-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: disease.sh API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: disease-sh-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 27.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.75
  coverage:
    artifact_dirs: 28
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/disease-sh/disease-sh-2026-06-20T180044.png
security:
- kind: domain-security
  name: disease.sh Domain Security
  slug: disease-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: disease-sh
tags:
- COVID-19
- Disease
- Health
- Epidemiology
- Influenza
- Vaccines
- Open Data
- Public Health
- Public APIs
website: https://disease.sh/
---
