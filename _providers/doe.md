---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: Department of Energy Agentic Access
  operation_count: 288
  slug: doe-agentic-access
  summary_line: 288 operations · 53 acting
api_count: 1
apis:
- description: NREL/NLR Developer Network electricity APIs covering utility rates, electricity costs, generation, transmission, delivery, and monitoring. Includes OpenEI Utility Rates API providing access to utility
  name: NLR Electricity APIs
  slug: nlr-electricity-apis
- description: Solar resource data and analysis APIs from NREL/NLR Developer Network, including NSRDB (National Solar Radiation Database) data access. Sponsored by the U.S. Department of Energy.
  name: NLR Solar Resource APIs
  slug: nlr-solar-apis
- description: Wind resource data and analysis APIs from NREL/NLR Developer Network providing wind speed and direction data for energy planning. Sponsored by the U.S. Department of Energy.
  name: NLR Wind Resource APIs
  slug: nlr-wind-apis
- description: Alternative fuel station locator, alternative fuel vehicles database, EV infrastructure (EVI-Pro Lite), battery policies, transportation laws and incentives, and route energy optimization (RouteE) API
  name: NLR Transportation & Alternative Fuels APIs
  slug: nlr-transportation-apis
- description: APIs for energy efficiency and use of renewable technologies in residential and commercial buildings from NREL/NLR Developer Network. Sponsored by the U.S. Department of Energy.
  name: NLR Buildings Energy APIs
  slug: nlr-buildings-apis
- description: The DOE Data Explorer API allows querying the Department of Energy's repository of research datasets resulting from DOE research funding. Built on REST architecture providing predictable URLs and HTTP
  name: DOE Data Explorer API
  slug: doe-data-explorer-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Annual Energy Outlook Data
  name: Department of Energy AEO API
  phrasing_intents:
  - id: getV2AeoByRoute1
    intent: Get an AEO route
    question: What does the AEO data for a given route look like?
  - id: getV2AeoByRoute1Facet
    intent: List facets of an AEO route
    question: What facets exist under an AEO route?
  - id: getV2AeoByRoute1FacetByFacetId
    intent: Get one facet of an AEO route
    question: Can I fetch a single facet of an AEO route?
  - id: getV2AeoByRoute1Data
    intent: Query AEO data for a route
    question: Can I query AEO data for a route by frequency and date range?
  - id: postV2AeoByRoute1Data
    intent: Post a batch AEO data query
    question: Can I send AEO data filters in a request body instead of query parameters?
  - id: getV2Aeo
    intent: List AEO routes
    question: Which AEO routes are available?
  phrasing_ops: 6
  slug: doe-aeo-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Coal Data
  name: Department of Energy COAL API
  phrasing_intents:
  - id: getV2CoalAggregateProductionFacetByFacetId
    intent: Get a coal aggregate production facet
    question: What does a specific coal aggregate production facet contain?
  - id: getV2CoalConsumptionAndQualityFacetByFacetId
    intent: Get a coal consumption and quality facet
    question: What does a specific coal consumption and quality facet contain?
  - id: getV2CoalExportsImportsQuantityPriceFacetByFacetId
    intent: Get a coal exports and imports facet
    question: What does a specific coal exports and imports facet contain?
  - id: getV2CoalMarketSalesPriceFacetByFacetId
    intent: Get a coal market sales price facet
    question: What does a specific coal market sales price facet contain?
  - id: getV2CoalMineProductionFacetByFacetId
    intent: Get a coal mine production facet
    question: What does a specific coal mine production facet contain?
  - id: getV2CoalPriceByRankFacetByFacetId
    intent: Get a coal price by rank facet
    question: What does a specific coal price by rank facet contain?
  - id: getV2CoalReservesCapacityFacetByFacetId
    intent: Get a coal reserves and capacity facet
    question: What does a specific coal reserves and capacity facet contain?
  - id: getV2CoalShipmentsByMineByPlantFacetByFacetId
    intent: Get a coal shipments facet by mine and plant
    question: What does a specific coal shipments facet by mine and plant contain?
  phrasing_ops: 67
  slug: doe-coal-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Crude Oil Imports Data
  name: Department of Energy CRUD_IMPORTS API
  phrasing_intents:
  - id: getV2CrudeOilImportsFacetByFacetId
    intent: Get one crude oil import facet
    question: What does a single crude oil import facet contain?
  - id: getV2CrudeOilImports
    intent: List crude oil imports
    question: Which crude oil import records are available?
  - id: getV2CrudeOilImportsFacet
    intent: List crude oil import facets
    question: What facets can I break crude oil imports down by?
  - id: getV2CrudeOilImportsData
    intent: Query crude oil imports data
    question: How much crude oil did the US import each month?
  - id: postV2CrudeOilImportsData
    intent: Query crude oil imports with a POST body
    question: Can I send a crude oil imports query in a POST body?
  phrasing_ops: 5
  slug: doe-crud-imports-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Densified Biomass Data
  name: Department of Energy DBF API
  phrasing_intents:
  - id: getV2DensifiedBiomassCapacityByRegionFacetByFacetId
    intent: Get densified biomass capacity by region for a facet
    question: What is the densified biomass capacity by region for a specific facet?
  - id: getV2DensifiedBiomassCharacteristicsByRegionFacetByFacetId
    intent: Get densified biomass characteristics by region for a facet
    question: What are the characteristics of densified biomass by region for a facet?
  - id: getV2DensifiedBiomassExportSalesAndPriceFacetByFacetId
    intent: Get densified biomass export sales and price for a facet
    question: What are the export sales and price of densified biomass for a facet?
  - id: getV2DensifiedBiomassFeedstocksAndCostFacetByFacetId
    intent: Get densified biomass feedstocks and cost for a facet
    question: What feedstocks and costs go into densified biomass for a facet?
  - id: getV2DensifiedBiomassInventoriesByRegionFacetByFacetId
    intent: Get densified biomass inventories by region for a facet
    question: What are the inventories of densified biomass by region for a facet?
  - id: getV2DensifiedBiomassProductionByRegionFacetByFacetId
    intent: Get densified biomass production by region for a facet
    question: What is the production of densified biomass by region for a facet?
  - id: getV2DensifiedBiomassSalesAndPriceByRegionFacetByFacetId
    intent: Get densified biomass sales and price by region for a facet
    question: What are the sales and price of densified biomass by region for a facet?
  - id: getV2DensifiedBiomassWoodPelletPlantsFacetByFacetId
    intent: Get densified biomass wood pellet plants for a facet
    question: Which wood pellet plants produce densified biomass for a facet?
  phrasing_ops: 41
  slug: doe-dbf-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Electricity Data
  name: Department of Energy ELEC API
  phrasing_intents:
  - id: getV2ElectricityFacilityFuelFacetByFacetId
    intent: Get a facility fuel facet
    question: What does a given facility fuel facet contain?
  - id: getV2ElectricityElectricPowerOperationalDataFacetByFacetId
    intent: Get a power operational data facet
    question: What does a given electric power operational data facet contain?
  - id: getV2ElectricityOperatingGeneratorCapacityFacetByFacetId
    intent: Get a generator capacity facet
    question: What does a given operating generator capacity facet contain?
  - id: getV2ElectricityRetailSalesFacetByFacetId
    intent: Get a retail sales facet
    question: What does a given retail electricity sales facet contain?
  - id: getV2Electricity
    intent: List electricity data sets
    question: Which electricity data sets are available?
  - id: getV2ElectricityFacilityFuel
    intent: List facility fuel data
    question: Which fuel types do electricity facilities use?
  - id: getV2ElectricityFacilityFuelFacet
    intent: List facility fuel facets
    question: What facility fuel facets are available?
  - id: getV2ElectricityFacilityFuelData
    intent: Query facility fuel data
    question: How much coal and gas did U.S. plants burn in 2023?
  phrasing_ops: 21
  slug: doe-elec-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to CO2 Emissions Data
  name: Department of Energy EMISS API
  phrasing_intents:
  - id: getV2Co2EmissionsCo2EmissionsAggregatesFacetByFacetId
    intent: Get CO2 emissions by facet
    question: What are the CO2 emissions aggregates for a facility or source facet?
  - id: getV2Co2EmissionsCo2EmissionsAndCarbonCoefficientsFacetByFacetId
    intent: Get CO2 emissions and carbon coefficients by facet
    question: What are the emissions plus carbon coefficients for a specific facet?
  - id: getV2Co2EmissionsCo2EmissionsAggregates
    intent: List CO2 emissions aggregates
    question: What are the CO2 emissions aggregates for all facets?
  - id: getV2Co2EmissionsCo2EmissionsAggregatesFacet
    intent: List facets for CO2 emissions aggregates
    question: Which facets can I break CO2 emissions aggregates down by?
  - id: getV2Co2EmissionsCo2EmissionsAggregatesData
    intent: Query CO2 emissions aggregates data
    question: How much CO2 did I emit in a given period?
  - id: postV2Co2EmissionsCo2EmissionsAggregatesData
    intent: Query CO2 emissions aggregates data with a POST body
    question: Can I send a complex CO2 emissions aggregates query in a POST body?
  - id: getV2Co2EmissionsCo2EmissionsAndCarbonCoefficients
    intent: List CO2 emissions and carbon coefficients
    question: What are the CO2 emissions and carbon coefficients for all facets?
  - id: getV2Co2EmissionsCo2EmissionsAndCarbonCoefficientsFacet
    intent: List facets for CO2 emissions and coefficients
    question: Which facets can I break CO2 emissions and coefficients down by?
  phrasing_ops: 11
  slug: doe-emiss-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to International Energy Outlook Data
  name: Department of Energy IEO API
  phrasing_intents:
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::__construct
    intent: Get the AEO IEO route
    question: What does the AEO IEO route mean for one of the decided values?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::route_facet
    intent: List facets of an IEO route
    question: What facets does an IEO data route support?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::route_facetId
    intent: Get one facet of an IEO route
    question: What does a single facet of an IEO route contain?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::get_data
    intent: Query IEO data with GET
    question: How do I pull IEO data for a frequency and date range?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::post_data
    intent: Query IEO data with POST
    question: Can I send IEO query filters in a POST body?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::ieo
    intent: List all IEO data routes
    question: Which IEO data routes exist across all years?
  phrasing_ops: 6
  slug: doe-ieo-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to International Data
  name: Department of Energy INTL API
  phrasing_intents:
  - id: getV2InternationalFacetByFacetId
    intent: Get one international data facet
    question: How do I look up a single international data facet by its ID?
  - id: getV2International
    intent: List international data facets
    question: Which international data facets are available?
  - id: getV2InternationalFacet
    intent: Get facets for international data
    question: What facets are available for international energy data?
  - id: getV2InternationalData
    intent: Get international energy data
    question: How do I pull international energy data for a country over a date range?
  - id: postV2InternationalData
    intent: Get international energy data
    question: How do I pull global energy production and consumption data?
  phrasing_ops: 5
  slug: doe-intl-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Natural Gas Data
  name: Department of Energy NG API
  phrasing_intents:
  - id: getV2NaturalGasByRoute1ByRoute2
    intent: Get natural gas data for two route levels
    question: Can I pull natural gas data for a specific pair of route levels?
  - id: getV2NaturalGasByRoute1
    intent: Explore a top-level natural gas sub-route
    question: What lives directly under a first-level natural gas route?
  - id: getV2NaturalGasByRoute1ByRoute2FacetByFacetId
    intent: Get natural gas data for a route and facet
    question: How do I get a natural gas data series for one route and one facet?
  - id: getV2NaturalGasByRoute1ByRoute2Facet
    intent: List natural gas facets for a route pair
    question: What facets break down natural gas data for a pair of routes?
  - id: getV2NaturalGasByRoute1ByRoute2Data
    intent: Get natural gas data for a route pair
    question: How do I pull natural gas data for a pair of routes over a date range?
  - id: postV2NaturalGasByRoute1ByRoute2Data
    intent: Query natural gas data with a POST body
    question: How do I query natural gas data for a route pair with a POST body?
  - id: getV2NaturalGas
    intent: List natural gas data routes
    question: What route levels are available for natural gas data?
  phrasing_ops: 7
  slug: doe-ng-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Nuclear Outages Data
  name: Department of Energy NUC_STATUS API
  phrasing_intents:
  - id: getV2NuclearOutagesFacilityNuclearOutagesFacetByFacetId
    intent: Get a facility nuclear outages facet
    question: What does a single facility nuclear outages facet contain?
  - id: getV2NuclearOutagesGeneratorNuclearOutagesFacetByFacetId
    intent: Get a generator nuclear outages facet
    question: What does a single generator nuclear outages facet contain?
  - id: getV2NuclearOutagesUsNuclearOutagesFacetByFacetId
    intent: Get a US nuclear outages facet
    question: What does a single US nuclear outages facet contain?
  - id: getV2NuclearOutagesFacilityNuclearOutages
    intent: List facility nuclear outages
    question: Which US nuclear plants have been out of service?
  - id: getV2NuclearOutagesFacilityNuclearOutagesFacet
    intent: List facility outages facets
    question: What facets can I use to filter facility nuclear outages?
  - id: getV2NuclearOutagesFacilityNuclearOutagesData
    intent: Query facility nuclear outages data
    question: How many US nuclear plants were out of service in 2023?
  - id: postV2NuclearOutagesFacilityNuclearOutagesData
    intent: Get facility-level nuclear outages
    question: Which U.S. nuclear plants were offline in 2022?
  - id: getV2NuclearOutagesGeneratorNuclearOutages
    intent: List generator nuclear outages
    question: Which nuclear generators have been out of service?
  phrasing_ops: 16
  slug: doe-nuc-status-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Available EIA API Datasets
  name: Department of Energy Root API
  phrasing_intents:
  - id: getV2
    intent: Get the EIA APIv2 root
    question: What does the EIA APIv2 root endpoint return?
  phrasing_ops: 1
  slug: doe-root-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Daily Electricity Data
  name: Department of Energy RTO API
  phrasing_intents:
  - id: getV2ElectricityRtoDailyInterchangeDataFacetByFacetId
    intent: Get one daily interchange facet
    question: Can I fetch a single daily interchange facet by its facet ID?
  - id: getV2ElectricityRtoDailyFuelTypeDataFacetByFacetId
    intent: Get one daily fuel-type facet
    question: Can I fetch a single daily fuel-type facet by its facet ID?
  - id: getV2ElectricityRtoDailyRegionSubBaDataFacetByFacetId
    intent: Get one daily region-subba facet
    question: Can I fetch a single daily region-subba facet by its facet ID?
  - id: getV2ElectricityRtoDailyRegionDataFacetByFacetId
    intent: Get daily region data for a facet
    question: How do I get daily region data for one RTO facet?
  - id: getV2ElectricityRtoInterchangeDataFacetByFacetId
    intent: Get interchange data for a facet
    question: How do I get interchange data for a single RTO interchange facet?
  - id: getV2ElectricityRtoFuelTypeDataFacetByFacetId
    intent: Get fuel type data for a facet
    question: How do I get fuel type data for one RTO sub-busbar facet?
  - id: getV2ElectricityRtoRegionSubBaDataFacetByFacetId
    intent: Get one region sub ba facet
    question: Can I fetch a single region sub ba facet by its facet ID?
  - id: getV2ElectricityRtoRegionDataFacetByFacetId
    intent: Get region data for a facet
    question: How do I get region data for a single RTO facility facet?
  phrasing_ops: 41
  slug: doe-rto-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to State Energy Data Systems (SEDS) Data
  name: Department of Energy SEDS API
  phrasing_intents:
  - id: getV2Seds
    intent: List the SEDS data set
    question: What does the SEDS data set contain?
  - id: getV2SedsFacet
    intent: List facets of the SEDS data set
    question: What facets are available in the SEDS data set?
  - id: getV2SedsFacetByFacetId
    intent: Get one SEDS facet
    question: Can I look up a single SEDS facet by its ID?
  - id: getV2SedsData
    intent: Query SEDS data with query parameters
    question: Can I pull SEDS data for a specific frequency and date range?
  - id: postV2SedsData
    intent: Query SEDS data with a request body
    question: Can I send a SEDS data query in a JSON body?
  phrasing_ops: 5
  slug: doe-seds-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to State Electricity Profiles
  name: Department of Energy SEP API
  phrasing_intents:
  - id: getV2ElectricityStateElectricityProfilesCapabilityFacetByFacetId
    intent: Get a state electricity profile capability facet
    question: What does a single capability facet in a state electricity profile contain?
  - id: getV2ElectricityStateElectricityProfilesEmissionsByStateByFuelFacetByFacetId
    intent: Get a state-by-fuel emissions facet
    question: What emissions does a state-by-fuel facet report?
  - id: getV2ElectricityStateElectricityProfilesEnergyEfficiencyFacetByFacetId
    intent: Get a state electricity profile energy efficiency facet
    question: What energy efficiency data does a state electricity profile facet hold?
  - id: getV2ElectricityStateElectricityProfilesMetersFacetByFacetId
    intent: Get a state electricity profile meters facet
    question: What metering data does a state electricity profile facet contain?
  - id: getV2ElectricityStateElectricityProfilesNetMeteringFacetByFacetId
    intent: Get a state electricity profile net metering facet
    question: What net metering data does a state electricity profile facet hold?
  - id: getV2ElectricityStateElectricityProfilesSourceDispositionFacetByFacetId
    intent: Get a state electricity profile source disposition facet
    question: What source disposition data does a state electricity profile facet contain?
  - id: getV2ElectricityStateElectricityProfilesSummaryFacetByFacetId
    intent: Get a state electricity profile summary facet
    question: What summary data does a state electricity profile facet hold?
  - id: getV2ElectricityStateElectricityProfilesCapability
    intent: List state electricity profile capability facets
    question: What capability facets are available for state electricity profiles?
  phrasing_ops: 36
  slug: doe-sep-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Short Term Energy Outlook Data
  name: Department of Energy STEO API
  phrasing_intents:
  - id: getV2Steo
    intent: Get the STEO dataset
    question: What does the STEO dataset contain?
  - id: getV2SteoFacet
    intent: List STEO facets
    question: What facets are available in the STEO dataset?
  - id: getV2SteoFacetByFacetId
    intent: Get one STEO facet
    question: What does a specific STEO facet contain?
  - id: getV2SteoData
    intent: Query STEO data
    question: How do I get STEO data for a given frequency?
  - id: postV2SteoData
    intent: Post a STEO data query
    question: Can I send a STEO data query in a POST body?
  phrasing_ops: 5
  slug: doe-steo-api
- baseURL: https://api.eia.gov
  baseurl_source: contract
  description: Access to Total Energy Data
  name: Department of Energy TOTAL API
  phrasing_intents:
  - id: getV2TotalEnergyFacetByFacetId
    intent: Get a total energy facet
    question: How do I look up one total energy facet by its ID?
  - id: getV2TotalEnergy
    intent: List total energy facets
    question: What total energy facets are available?
  - id: getV2TotalEnergyFacet
    intent: Get total energy facet values
    question: What facet values can I request for total energy?
  - id: getV2TotalEnergyData
    intent: Query total energy data
    question: How do I get total energy data for a frequency and date range?
  - id: postV2TotalEnergyData
    intent: Query total energy data with a POST body
    question: Can I send a POST body to get total energy data?
  phrasing_ops: 5
  slug: doe-total-api
- description: 'The DOE PAGES (Public Access Gateway for Energy and Science) REST API provides programmatic access to publications resulting from DOE-funded research, hosted by the Office of Scientific and Technical '
  name: OSTI DOE PAGES API
  slug: osti-pages-api
- description: The OSTI ELINK API is the Office of Scientific and Technical Information's submission and retrieval interface for DOE research records. It supports submission of metadata and full text by DOE-funded r
  name: OSTI ELINK API
  slug: osti-elink-api
- description: The National Renewable Energy Laboratory (NREL, transitioning to NLR) Developer Network publishes a portfolio of REST APIs covering solar resource and PV simulation, alternative fuels and stations, el
  name: NREL/NLR Developer Network APIs
  slug: nrel-developer-api
- description: The Buildings Performance Database (BPD) is a DOE repository of anonymized empirical performance records for commercial and residential buildings. The BPD API allows partners to query aggregate distri
  name: Buildings Performance Database API
  slug: buildings-performance-database
- description: The DOE participates in Data.gov by publishing thousands of dataset records under the doe-gov organization. These datasets cover energy consumption, generation, environmental impact, R&D, and more, an
  name: Department of Energy Open Data Catalog
  slug: open-data-catalog
- baseURL: https://developer.nlr.gov/api/
  baseurl_source: declared
  description: The Co2 Emissions API from Department of Energy — 1 operation(s) for co2 emissions.
  name: Department of Energy Co2 Emissions API
  phrasing_intents:
  - id: getCo2Emissions
    intent: List energy-related CO2 emissions routes
    question: What CO2 emissions data routes does the EIA energy API offer?
  phrasing_ops: 1
  slug: doe-co2-emissions-api
- baseURL: https://developer.nlr.gov/api/
  baseurl_source: declared
  description: The EIA Open Data API V2 API from Department of Energy — 1 operation(s) for eia open data api v2.
  name: Department of Energy EIA Open Data API V2 API
  phrasing_intents:
  - id: getRoot
    intent: Get the EIA Open Data API root
    question: What top-level routes does the EIA Open Data API v2 expose?
  phrasing_ops: 1
  slug: doe-eia-open-data-api-v2-api
- baseURL: https://developer.nlr.gov/api/
  baseurl_source: declared
  description: The Electricity API from Department of Energy — 2 operation(s) for electricity.
  name: Department of Energy Electricity API
  phrasing_intents:
  - id: getElectricity
    intent: List electricity data routes
    question: What electricity sub-routes does the EIA electricity dataset offer?
  - id: getElectricityRetailSalesData
    intent: Get electricity retail sales data
    question: How much electricity was sold retail in the U.S. each month?
  phrasing_ops: 2
  slug: doe-electricity-api
- baseURL: https://developer.nlr.gov/api/
  baseurl_source: declared
  description: The International API from Department of Energy — 1 operation(s) for international.
  name: Department of Energy International API
  phrasing_intents:
  - id: getInternational
    intent: List international energy data sub-routes
    question: What international energy data sub-routes are available?
  phrasing_ops: 1
  slug: doe-international-api
- baseURL: https://developer.nlr.gov/api/
  baseurl_source: declared
  description: The Natural Gas API from Department of Energy — 1 operation(s) for natural gas.
  name: Department of Energy Natural Gas API
  phrasing_intents:
  - id: getNaturalGas
    intent: List natural gas data routes
    question: What sub-routes does the natural gas dataset offer?
  phrasing_ops: 1
  slug: doe-natural-gas-api
- baseURL: https://developer.nlr.gov/api/
  baseurl_source: declared
  description: The Nuclear Outages API from Department of Energy — 1 operation(s) for nuclear outages.
  name: Department of Energy Nuclear Outages API
  phrasing_intents:
  - id: getNuclearOutages
    intent: Get nuclear outage dataset metadata
    question: What does the nuclear outage dataset include?
  phrasing_ops: 1
  slug: doe-nuclear-outages-api
- baseURL: https://developer.nlr.gov/api/
  baseurl_source: declared
  description: The Petroleum API from Department of Energy — 1 operation(s) for petroleum.
  name: Department of Energy Petroleum API
  phrasing_intents:
  - id: getPetroleum
    intent: Get petroleum dataset metadata
    question: What petroleum data does the EIA API offer?
  phrasing_ops: 1
  slug: doe-petroleum-api
- baseURL: https://developer.nlr.gov/api/
  baseurl_source: declared
  description: The Seriesid API from Department of Energy — 1 operation(s) for seriesid.
  name: Department of Energy Seriesid API
  phrasing_intents:
  - id: getSeriesById
    intent: Look up a series by its legacy ID
    question: How do I get data for a series using its older series ID?
  phrasing_ops: 1
  slug: doe-seriesid-api
- baseURL: https://developer.nlr.gov/api/
  baseurl_source: declared
  description: The Total Energy API from Department of Energy — 1 operation(s) for total energy.
  name: Department of Energy Total Energy API
  phrasing_intents:
  - id: getTotalEnergy
    intent: Get metadata for total energy data
    question: What does the total energy dataset include?
  phrasing_ops: 1
  slug: doe-total-energy-api
artifact_total: 86
collections:
- collection_type: open
  name: EIA APIv2 AEO API
  slug: open-doe-aeo-api
- collection_type: open
  name: EIA APIv2 AEO COAL API
  slug: open-doe-coal-api
- collection_type: open
  name: EIA APIv2 AEO CRUD_IMPORTS API
  slug: open-doe-crud-imports-api
- collection_type: open
  name: EIA APIv2 AEO DBF API
  slug: open-doe-dbf-api
- collection_type: open
  name: EIA APIv2 AEO ELEC API
  slug: open-doe-elec-api
- collection_type: open
  name: EIA APIv2 AEO EMISS API
  slug: open-doe-emiss-api
- collection_type: open
  name: EIA APIv2 AEO IEO API
  slug: open-doe-ieo-api
- collection_type: open
  name: EIA APIv2 AEO INTL API
  slug: open-doe-intl-api
- collection_type: open
  name: EIA APIv2 AEO NG API
  slug: open-doe-ng-api
- collection_type: open
  name: EIA APIv2 AEO NUC_STATUS API
  slug: open-doe-nuc-status-api
- collection_type: open
  name: EIA APIv2 AEO Root API
  slug: open-doe-root-api
- collection_type: open
  name: EIA APIv2 AEO RTO API
  slug: open-doe-rto-api
- collection_type: open
  name: EIA APIv2 AEO SEDS API
  slug: open-doe-seds-api
- collection_type: open
  name: EIA APIv2 AEO SEP API
  slug: open-doe-sep-api
- collection_type: open
  name: EIA APIv2 AEO STEO API
  slug: open-doe-steo-api
- collection_type: open
  name: EIA APIv2 AEO TOTAL API
  slug: open-doe-total-api
common:
- group: design
  href: https://artifacts.apis.io/doe/rules/doe-rules.yml
  title: ''
  type: Spectral
  url: rules/doe-rules.yml
- group: design
  href: https://artifacts.apis.io/doe/rules/doe-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/doe-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/doe/json-ld/doe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doe-context.jsonld
- group: design
  href: https://artifacts.apis.io/doe/vocabulary/doe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/doe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/doe/data-model/doe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doe-data-model.yml
- group: design
  href: https://artifacts.apis.io/doe/errors/doe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doe/conformance/doe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doe-conformance.yml
- group: other
  href: https://artifacts.apis.io/doe/overlays/doe-aeo-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/doe-aeo-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/doe/well-known/doe-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doe-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/doe/well-known/doe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doe-well-known.yml
- group: other
  href: https://artifacts.apis.io/doe/hosts/doe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doe-hosts.yml
- group: other
  href: https://artifacts.apis.io/doe/vendors/doe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doe-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.energy.gov/about-us/web-policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.energy.gov/newsroom
- group: other
  href: https://artifacts.apis.io/doe/capabilities/doe-capability-edges.yml
  title: Department of Energy Business Capability Map
  type: CapabilityMap
  url: capabilities/doe-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/doe/agentic-access/doe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/doe/security/doe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/doe/authentication/doe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doe-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.energy.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eia.gov/opendata/documentation.php
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/doecode
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s--department-of-energy
- group: company
  title: ''
  type: Blog
  url: https://www.energy.gov/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.nlr.gov/docs/rate-limits/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.eia.gov/opendata/
- group: other
  title: ''
  type: X
  url: https://twitter.com/energy
- group: commercial
  href: https://artifacts.apis.io/doe/plans/doe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doe/rate-limits/doe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doe/finops/doe-finops.yml
  title: ''
  type: FinOps
  url: finops/doe-finops.yml
- group: commercial
  href: https://artifacts.apis.io/doe/terms/doe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doe/eligibility/doe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/doe/data-license/doe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doe-data-license.yml
created: '2026-06-13'
description: The U.S. Department of Energy provides REST APIs for energy consumption data, renewable energy statistics, fuel prices, electric vehicle infrastructure data, nuclear facility information, and scientific research publications. Primary API programs include the EIA Open Data API for energy time-series data, the NREL/NLR Developer Network for renewable energy and transportation data, and the OSTI APIs for DOE-funded research records.
examples:
- key_count: 5
  name: Eia Data Response Example
  slug: eia-data-response-example
- key_count: 4
  name: Eia Facet Response Example
  slug: eia-facet-response-example
- key_count: 4
  name: Eia Route Response Example
  slug: eia-route-response-example
finops:
- has_sources: false
  method: generated
  name: Department of Energy Finops
  primary_unit: ''
  service_category: ''
  slug: doe-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doe.png
json_schemas:
- name: DataParams
  property_count: 8
  slug: dataparams
- name: DataResponse
  property_count: 5
  slug: dataresponse
- name: DataResponseContainer
  property_count: 3
  slug: dataresponsecontainer
- name: DataResponse
  property_count: 3
  slug: doe-data-response
- name: RouteResponse
  property_count: 3
  slug: doe-route-response
- name: Facet
  property_count: 3
  slug: facet
- name: FacetDetails
  property_count: 2
  slug: facetdetails
- name: FacetDetailsContainer
  property_count: 3
  slug: facetdetailscontainer
- name: FacetMetaData
  property_count: 2
  slug: facetmetadata
- name: FacetOptionList
  property_count: 2
  slug: facetoptionlist
- name: FacetOptionListContainer
  property_count: 3
  slug: facetoptionlistcontainer
- name: FinalRoute
  property_count: 10
  slug: finalroute
- name: FinalRouteResponse
  property_count: 2
  slug: finalrouteresponse
- name: FinalRouteResponseContainer
  property_count: 3
  slug: finalrouteresponsecontainer
- name: Frequency
  property_count: 4
  slug: frequency
- name: RouteRequest
  property_count: 2
  slug: routerequest
- name: RouteResponse
  property_count: 2
  slug: routeresponse
- name: RouteResponseContainer
  property_count: 3
  slug: routeresponsecontainer
- name: Routes
  property_count: 4
  slug: routes
- name: Sort
  property_count: 2
  slug: sort
jsonld:
- class_count: 19
  name: Doe Context
  property_count: 1
  slug: doe-context
layout: provider
modified: '2026-06-13'
name: Department of Energy
nav: Providers
network: true
overview: 'Department of Energy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including AEO API, COAL API, CRUD_IMPORTS API, and 33 more. Tagged areas include Energy, Government, Renewable Energy, Electricity, and Natural Gas.


  The Department of Energy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Department of Energy''s developer surface includes authentication, documentation, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Department of Energy Plans Pricing
  plan_count: 5
  slug: doe-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Department of Energy Rate Limits
  slug: doe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Department of Energy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: doe-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Department of Energy API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 6
  slug: doe-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 13.2
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.7
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 32.0
    discoverability: 78.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/doe/doe-2026-06-20T180122.png
security:
- kind: authentication
  name: Department of Energy Authentication
  slug: doe-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Department of Energy Domain Security
  slug: doe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: doe-fetch-rto-daily-interchange-data
  slug: doe-fetch-rto-daily-interchange-data
  url: https://artifacts.apis.io/doe/skills/doe-fetch-rto-daily-interchange-data.md
- name: doe-total-energy-retrieval
  slug: doe-total-energy-retrieval
  url: https://artifacts.apis.io/doe/skills/doe-total-energy-retrieval.md
slug: doe
tags:
- Energy
- Government
- Renewable Energy
- Electricity
- Natural Gas
- Petroleum
- Solar
- Wind
- Electric Vehicles
- Alternative Fuels
- Nuclear
- Scientific Research
website: https://www.energy.gov/
---
