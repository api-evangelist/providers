---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: EIA Agentic Access
  operation_count: 278
  slug: eia-agentic-access
  summary_line: 278 operations · 53 acting
api_count: 2
apis:
- description: EIA's bulk data distribution surface, served from the same api.eia.gov host as APIv2 but requiring no API key whatsoever. A single manifest at /bulk/manifest.txt returns a JSON catalog of every bulk d
  name: EIA Bulk Download Facility
  slug: eia-bulk-download-facility
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Annual Energy Outlook Data
  name: EIA AEO API
  phrasing_intents:
  - id: getV2AeoByRoute1
    intent: Get an AEO route
    question: What data does a particular AEO route contain?
  - id: getV2AeoByRoute1Facet
    intent: List facets of an AEO route
    question: What facets are available under an AEO route?
  - id: getV2AeoByRoute1FacetByFacetId
    intent: Get one facet of an AEO route
    question: Can I fetch a single facet under an AEO route?
  - id: getV2AeoByRoute1Data
    intent: Query AEO data for a route
    question: Can I query AEO data for a route by frequency and date range?
  - id: postV2AeoByRoute1Data
    intent: Post a query for AEO data
    question: Can I post a facet and frequency to get AEO data for a route?
  - id: getV2Aeo
    intent: List AEO routes
    question: Which AEO routes are available?
  phrasing_ops: 6
  slug: eia-aeo-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Coal Data
  name: EIA COAL API
  phrasing_intents:
  - id: getV2CoalAggregateProductionFacetByFacetId
    intent: Get a coal aggregate production facet
    question: Can I see the coal aggregate production data for a specific facet?
  - id: getV2CoalConsumptionAndQualityFacetByFacetId
    intent: Get a coal consumption and quality facet
    question: Can I see coal consumption and quality data for one facet?
  - id: getV2CoalExportsImportsQuantityPriceFacetByFacetId
    intent: Get a coal exports, imports, quantity and price facet
    question: Can I see coal exports and imports data for a single facet?
  - id: getV2CoalMarketSalesPriceFacetByFacetId
    intent: Get a coal market sales price facet
    question: Can I see coal market sales prices for one facet?
  - id: getV2CoalMineProductionFacetByFacetId
    intent: Get a coal mine production facet
    question: Can I see coal mine production data for a single facet?
  - id: getV2CoalPriceByRankFacetByFacetId
    intent: Get a coal price by rank facet
    question: Can I see coal prices broken down by rank for one facet?
  - id: getV2CoalReservesCapacityFacetByFacetId
    intent: Get a coal reserves and capacity facet
    question: Can I see coal reserves and capacity data for one facet?
  - id: getV2CoalShipmentsByMineByPlantFacetByFacetId
    intent: Get coal shipments by mine and plant facet
    question: Can I see coal shipments broken down by mine and plant for one facet?
  phrasing_ops: 67
  slug: eia-coal-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Crude Oil Imports Data
  name: EIA CRUD IMPORTS API
  phrasing_intents:
  - id: getV2CrudeOilImportsFacetByFacetId
    intent: Get a crude oil imports facet
    question: What does a specific crude oil imports facet contain?
  - id: getV2CrudeOilImports
    intent: List crude oil imports
    question: Which crude oil imports data is available?
  - id: getV2CrudeOilImportsFacet
    intent: Get the crude oil imports facet
    question: What facets are available for crude oil imports?
  - id: getV2CrudeOilImportsData
    intent: Query crude oil imports data
    question: How much crude oil did the US import each month?
  - id: postV2CrudeOilImportsData
    intent: Query crude oil imports data with a POST body
    question: Can I send a crude oil imports query in a POST body?
  phrasing_ops: 5
  slug: eia-crud-imports-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Densified Biomass Data
  name: EIA DBF API
  phrasing_intents:
  - id: getV2DensifiedBiomassCapacityByRegionFacetByFacetId
    intent: Get densified biomass capacity by region for a facet
    question: How much densified biomass capacity does a particular region facet have?
  - id: getV2DensifiedBiomassCharacteristicsByRegionFacetByFacetId
    intent: Get densified biomass characteristics by region for a facet
    question: What are the characteristics of densified biomass for a region facet?
  - id: getV2DensifiedBiomassExportSalesAndPriceFacetByFacetId
    intent: Get densified biomass export sales and price for a facet
    question: How much are densified biomass exports selling for in a region facet?
  - id: getV2DensifiedBiomassFeedstocksAndCostFacetByFacetId
    intent: Get densified biomass feedstocks and cost for a facet
    question: What feedstocks and costs go into densified biomass for a region facet?
  - id: getV2DensifiedBiomassInventoriesByRegionFacetByFacetId
    intent: Get densified biomass inventories by region for a facet
    question: What inventories of densified biomass are held in a region facet?
  - id: getV2DensifiedBiomassProductionByRegionFacetByFacetId
    intent: Get densified biomass production by region for a facet
    question: How much densified biomass is produced in a region facet?
  - id: getV2DensifiedBiomassSalesAndPriceByRegionFacetByFacetId
    intent: Get densified biomass sales and price by region for a facet
    question: What are densified biomass sales and prices in a region facet?
  - id: getV2DensifiedBiomassWoodPelletPlantsFacetByFacetId
    intent: Get wood pellet plants for a densified biomass facet
    question: Which wood pellet plants are in a region facet?
  phrasing_ops: 41
  slug: eia-dbf-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Electricity Data
  name: EIA ELEC API
  phrasing_intents:
  - id: getV2ElectricityFacilityFuelFacetByFacetId
    intent: Get a facility fuel facet
    question: What does a facility fuel facet contain?
  - id: getV2ElectricityElectricPowerOperationalDataFacetByFacetId
    intent: Get an electric power operational data facet
    question: What does an electric power operational data facet contain?
  - id: getV2ElectricityOperatingGeneratorCapacityFacetByFacetId
    intent: Get an operating generator capacity facet
    question: What does an operating generator capacity facet contain?
  - id: getV2ElectricityRetailSalesFacetByFacetId
    intent: Get a retail sales facet
    question: What does a retail sales facet contain?
  - id: getV2Electricity
    intent: List electricity data sets
    question: What electricity data sets does the API offer?
  - id: getV2ElectricityFacilityFuel
    intent: Get fuel data by electricity facility
    question: What fuel types does each electricity generating facility use?
  - id: getV2ElectricityFacilityFuelFacet
    intent: List facility fuel facets
    question: What facility fuel facets are available?
  - id: getV2ElectricityFacilityFuelData
    intent: Query facility fuel data
    question: How much fuel do facilities use by fuel type?
  phrasing_ops: 21
  slug: eia-elec-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to CO2 Emissions Data
  name: EIA EMISS API
  phrasing_intents:
  - id: getV2Co2EmissionsCo2EmissionsAggregatesFacetByFacetId
    intent: Get CO2 emissions aggregates for a facet
    question: How much CO2 did a single facility emit in a given year?
  - id: getV2Co2EmissionsCo2EmissionsAndCarbonCoefficientsFacetByFacetId
    intent: Get CO2 emissions and carbon coefficients for a facet
    question: What carbon coefficient applies to one facility's emissions?
  - id: getV2Co2EmissionsCo2EmissionsAggregates
    intent: List CO2 emissions aggregates
    question: What are the CO2 emissions aggregates for all facilities?
  - id: getV2Co2EmissionsCo2EmissionsAggregatesFacet
    intent: List facets for CO2 emissions aggregates
    question: Which facets can I group CO2 emissions aggregates by?
  - id: getV2Co2EmissionsCo2EmissionsAggregatesData
    intent: Get CO2 emissions aggregates
    question: What is the total CO2 emissions aggregated over a date range?
  - id: postV2Co2EmissionsCo2EmissionsAggregatesData
    intent: Query CO2 emissions aggregates with a POST body
    question: Can I send a POST body to get CO2 emissions aggregates for a facility?
  - id: getV2Co2EmissionsCo2EmissionsAndCarbonCoefficients
    intent: List CO2 emissions and carbon coefficients
    question: What are the CO2 emissions and carbon coefficients for all facilities?
  - id: getV2Co2EmissionsCo2EmissionsAndCarbonCoefficientsFacet
    intent: List facets for CO2 emissions and coefficients
    question: Which facets can I group CO2 emissions and coefficients by?
  phrasing_ops: 11
  slug: eia-emiss-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to International Energy Outlook Data
  name: EIA IEO API
  phrasing_intents:
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::__construct
    intent: List IEO data routes
    question: Which IEO data routes are available for energy outlooks?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::route_facet
    intent: List facets for an IEO route
    question: What facets can I use to filter IEO data?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::route_facetId
    intent: Get one facet for an IEO route
    question: What does a specific IEO facet contain?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::get_data
    intent: Query IEO data with GET
    question: Can I query IEO data with query parameters?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::post_data
    intent: Query IEO data with a POST body
    question: Can I send IEO query filters in a POST body?
  - id: EIA\API\Controllers\Dataset\AeoIeo\IeoController::ieo
    intent: Get the IEO database
    question: Is there an IEO database with investment estimates by year?
  phrasing_ops: 6
  slug: eia-ieo-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to International Data
  name: EIA INTL API
  phrasing_intents:
  - id: getV2InternationalFacetByFacetId
    intent: Get one international data facet
    question: What does a specific international data facet contain?
  - id: getV2International
    intent: List international data facets
    question: Which facets are available for international data?
  - id: getV2InternationalFacet
    intent: Get the international data facet set
    question: What is the complete set of international data facets?
  - id: getV2InternationalData
    intent: Get international energy data
    question: How much international energy data is available for a frequency and date range?
  - id: postV2InternationalData
    intent: Query international data with a POST body
    question: Can I send an international data query in a POST body?
  phrasing_ops: 5
  slug: eia-intl-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Natural Gas Data
  name: EIA NG API
  phrasing_intents:
  - id: getV2NaturalGasByRoute1ByRoute2
    intent: Get natural gas data for two route levels
    question: Can I pull natural gas data for a specific pair of route levels?
  - id: getV2NaturalGasByRoute1
    intent: Get natural gas data by route
    question: Can I get natural gas prices by route?
  - id: getV2NaturalGasByRoute1ByRoute2FacetByFacetId
    intent: Get a facet of natural gas data
    question: Can I get one specific facet of natural gas data for two route levels?
  - id: getV2NaturalGasByRoute1ByRoute2Facet
    intent: List facets of natural gas data
    question: Which facets exist for natural gas data at two route levels?
  - id: getV2NaturalGasByRoute1ByRoute2Data
    intent: Get natural gas data for two route levels
    question: Can I get natural gas data for two route levels with query filters?
  - id: postV2NaturalGasByRoute1ByRoute2Data
    intent: Post a natural gas data request for two route levels
    question: Can I send a POST request to get natural gas data for two route levels?
  - id: getV2NaturalGas
    intent: List natural gas data routes
    question: What route paths exist for natural gas data?
  phrasing_ops: 7
  slug: eia-ng-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Petroleum Data from the U.S. Energy Information Administration - crude oil and petroleum product supply, refinery inputs, capacity and operations, field production of crude oil, stocks, impo
  name: EIA PET API
  phrasing_intents:
  - id: getV2PetroleumByRoute1ByRoute2
    intent: Get petroleum data for two sub-routes
    question: Can I pull petroleum data for a specific pair of sub-routes?
  - id: getV2PetroleumByRoute1
    intent: Get petroleum data for one sub-route
    question: Can I get petroleum data for a single sub-route?
  - id: getV2PetroleumByRoute1ByRoute2FacetByFacetId
    intent: Get a petroleum facet for two sub-routes
    question: Can I get one specific facet of petroleum data for two sub-routes?
  - id: getV2PetroleumByRoute1ByRoute2Facet
    intent: List petroleum facets for two sub-routes
    question: Which facets are available for petroleum data under two sub-routes?
  - id: getV2PetroleumByRoute1ByRoute2Data
    intent: Get petroleum flow data along a route
    question: How much petroleum comes through a pipeline route each week?
  - id: postV2PetroleumByRoute1ByRoute2Data
    intent: Post a petroleum data request for two sub-routes
    question: Can I send a JSON body to request petroleum data for two sub-routes?
  - id: getV2Petroleum
    intent: List petroleum data routes
    question: What petroleum data routes are available?
  phrasing_ops: 7
  slug: eia-pet-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Nuclear Outages Data
  name: EIA NUC STATUS API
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
    intent: List facility nuclear outages facets
    question: What facet values can I group facility nuclear outages by?
  - id: getV2NuclearOutagesFacilityNuclearOutagesData
    intent: Query facility nuclear outages data
    question: How many US nuclear plants went offline in 2023?
  - id: postV2NuclearOutagesFacilityNuclearOutagesData
    intent: Get nuclear reactor unit outage data
    question: What is the outage history for each nuclear reactor unit?
  - id: getV2NuclearOutagesGeneratorNuclearOutages
    intent: List generator nuclear outages
    question: Which nuclear generators have been offline?
  phrasing_ops: 16
  slug: eia-nuc-status-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Available EIA API Datasets
  name: EIA Root API
  phrasing_intents:
  - id: getV2
    intent: Get the EIA APIv2 root
    question: What does the EIA APIv2 root endpoint return?
  phrasing_ops: 1
  slug: eia-root-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Daily Electricity Data
  name: EIA RTO API
  phrasing_intents:
  - id: getV2ElectricityRtoDailyInterchangeDataFacetByFacetId
    intent: Get daily interchange data for one facet
    question: Can I get daily interchange data for a single RTO interchange facet?
  - id: getV2ElectricityRtoDailyFuelTypeDataFacetByFacetId
    intent: Get daily fuel type data for one facet
    question: Can I get daily fuel type data for a single RTO fuel type facet?
  - id: getV2ElectricityRtoDailyRegionSubBaDataFacetByFacetId
    intent: Get daily region sub-ba data for one facet
    question: Can I get daily region sub-ba data for a single RTO sub-ba facet?
  - id: getV2ElectricityRtoDailyRegionDataFacetByFacetId
    intent: Get daily region data for one facet
    question: Can I get daily region data for a single RTO region facet?
  - id: getV2ElectricityRtoInterchangeDataFacetByFacetId
    intent: Get interchange data for one facet
    question: Can I get interchange data for a single RTO interchange facet?
  - id: getV2ElectricityRtoFuelTypeDataFacetByFacetId
    intent: Get fuel type data for one facet
    question: Can I get fuel type data for a single RTO fuel type facet?
  - id: getV2ElectricityRtoRegionSubBaDataFacetByFacetId
    intent: Get region sub-ba data for one facet
    question: Can I get region sub-ba data for a single RTO sub-ba facet?
  - id: getV2ElectricityRtoRegionDataFacetByFacetId
    intent: Get region data for one facet
    question: Can I get region data for a single RTO region facet?
  phrasing_ops: 41
  slug: eia-rto-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to State Energy Data Systems (SEDS) Data
  name: EIA SEDS API
  phrasing_intents:
  - id: getV2Seds
    intent: List SEDS data sets
    question: Which data sets does SEDS offer?
  - id: getV2SedsFacet
    intent: List SEDS facets
    question: What facets does SEDS support?
  - id: getV2SedsFacetByFacetId
    intent: Get one SEDS facet
    question: What does a specific SEDS facet contain?
  - id: getV2SedsData
    intent: Query SEDS data
    question: How do I get SEDS data for a frequency and date range?
  - id: postV2SedsData
    intent: Submit a SEDS data query
    question: Can I send a SEDS data request in a JSON body?
  phrasing_ops: 5
  slug: eia-seds-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to State Electricity Profiles
  name: EIA SEP API
  phrasing_intents:
  - id: getV2ElectricityStateElectricityProfilesCapabilityFacetByFacetId
    intent: Get one state electricity profile capability facet
    question: What does a single state electricity profile capability facet contain?
  - id: getV2ElectricityStateElectricityProfilesEmissionsByStateByFuelFacetByFacetId
    intent: Get one state-by-fuel emissions facet
    question: What does a single state-by-fuel emissions facet contain?
  - id: getV2ElectricityStateElectricityProfilesEnergyEfficiencyFacetByFacetId
    intent: Get one energy efficiency facet
    question: What does a single energy efficiency facet contain?
  - id: getV2ElectricityStateElectricityProfilesMetersFacetByFacetId
    intent: Get one meters facet
    question: What does a single meters facet contain?
  - id: getV2ElectricityStateElectricityProfilesNetMeteringFacetByFacetId
    intent: Get one net metering facet
    question: What does a single net metering facet contain?
  - id: getV2ElectricityStateElectricityProfilesSourceDispositionFacetByFacetId
    intent: Get one source disposition facet
    question: What does a single source disposition facet contain?
  - id: getV2ElectricityStateElectricityProfilesSummaryFacetByFacetId
    intent: Get one summary facet
    question: What does a single summary facet contain?
  - id: getV2ElectricityStateElectricityProfilesCapability
    intent: List state electricity profile capability facets
    question: Which facets are available for state electricity profile capability?
  phrasing_ops: 36
  slug: eia-sep-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Short Term Energy Outlook Data
  name: EIA STEO API
  phrasing_intents:
  - id: getV2Steo
    intent: Get the STEO dataset
    question: What does the STEO dataset contain?
  - id: getV2SteoFacet
    intent: List STEO facets
    question: What facets are available in STEO?
  - id: getV2SteoFacetByFacetId
    intent: Get one STEO facet
    question: What does a specific STEO facet contain?
  - id: getV2SteoData
    intent: Query STEO data
    question: Can I query STEO data by frequency and date range?
  - id: postV2SteoData
    intent: Post a STEO data query
    question: Can I send a STEO data query in a POST body?
  phrasing_ops: 5
  slug: eia-steo-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Total Energy Data
  name: EIA TOTAL API
  phrasing_intents:
  - id: getV2TotalEnergyFacetByFacetId
    intent: Get a total energy facet
    question: How do I look up one total energy facet by its ID?
  - id: getV2TotalEnergy
    intent: List total energy facets
    question: Which total energy facets are available?
  - id: getV2TotalEnergyFacet
    intent: Get total energy facet metadata
    question: What metadata is available for total energy facets?
  - id: getV2TotalEnergyData
    intent: Query total energy data
    question: How do I get total energy data for a frequency and date range?
  - id: postV2TotalEnergyData
    intent: Submit a total energy data query
    question: Can I send a total energy query in a POST body?
  phrasing_ops: 5
  slug: eia-total-api
artifact_total: 29
collections:
- collection_type: open
  name: EIA APIv2
  slug: open-eia-api-v2
common:
- group: build
  href: https://artifacts.apis.io/eia/packages/eia-packages.yml
  title: ''
  type: SDKs
  url: packages/eia-packages.yml
- group: build
  href: https://artifacts.apis.io/eia/packages/eia-packages.yml
  title: ''
  type: Packages
  url: packages/eia-packages.yml
- group: other
  title: ''
  type: X-Coverage
  url: https://api.eia.gov/openapi.json
- group: design
  href: https://artifacts.apis.io/eia/rules/eia-rules.yml
  title: ''
  type: Spectral
  url: rules/eia-rules.yml
- group: design
  href: https://artifacts.apis.io/eia/json-ld/eia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eia-context.jsonld
- group: design
  href: https://artifacts.apis.io/eia/vocabulary/eia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eia-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eia/mcp/eia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eia-mcp.yml
- group: other
  href: https://artifacts.apis.io/eia/hosts/eia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eia-hosts.yml
- group: other
  href: https://artifacts.apis.io/eia/vendors/eia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eia-vendors.yml
- group: other
  href: https://artifacts.apis.io/eia/capabilities/eia-capability-edges.yml
  title: EIA Business Capability Map
  type: CapabilityMap
  url: capabilities/eia-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eia/agentic-access/eia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eia/security/eia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eia/authentication/eia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eia-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.eia.gov
- group: start
  title: ''
  type: Portal
  url: https://www.eia.gov/opendata/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eia.gov/opendata/documentation.php
- group: start
  title: ''
  type: SignUp
  url: https://www.eia.gov/opendata/register.php
- group: start
  title: ''
  type: Console
  url: https://www.eia.gov/opendata/browser/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eia.gov/about/privacy_security_policy.php
- group: build
  title: EIAgov - a GitHub USER account, not an organization; 4 public repos (NEMS, BlueSky, dash-benchmark, EIAgov). No API client libraries or SDKs published.
  type: GitHubOrganization
  url: https://github.com/EIAgov
- group: other
  title: DOE Project Open Data catalog - 342 of its 483 datasets are published by EIA
  type: DataCatalog
  url: https://www.energy.gov/data.json
- group: build
  title: ''
  type: Tools
  url: https://www.eia.gov/tools/
- group: docs
  title: EIA Excel Add-in - spreadsheet client for APIv2
  type: Documentation
  url: https://www.eia.gov/opendata/excel/
- group: docs
  title: Hourly Electric Grid Monitor - web tool over the /v2/electricity/rto routes
  type: Documentation
  url: https://www.eia.gov/electricity/gridmonitor/
- group: docs
  title: Wholesale Electricity Markets - link hub to the seven ISO/RTO data surfaces, not an EIA API
  type: Documentation
  url: https://www.eia.gov/electricity/wholesalemarkets/
- group: docs
  title: EIA survey forms - the mandatory industry reporting that feeds every API route
  type: Documentation
  url: https://www.eia.gov/survey/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.eia.gov/opendata/
- group: docs
  title: Opendata Query Browser - point-and-click reference over every route
  type: APIReference
  url: https://www.eia.gov/opendata/browser/
- group: start
  title: API Technical Documentation - guided walkthrough from first call to paginated query
  type: GettingStarted
  url: https://www.eia.gov/opendata/documentation.php
- group: operate
  title: Open Data FAQs; developer@eia.gov for key delivery issues
  type: Support
  url: https://www.eia.gov/opendata/faqs.php
- group: operate
  title: EIA Contact Us
  type: HelpCenter
  url: https://www.eia.gov/about/contact/
- group: company
  title: Today in Energy - EIA daily analysis series
  type: Blog
  url: https://www.eia.gov/todayinenergy/
- group: commercial
  title: API Terms of Service Agreement, published inline on the registration form
  type: TermsOfService
  url: https://www.eia.gov/opendata/register.php
- group: other
  title: No first-party SDK on any registry; community Python/R clients and the first-party Excel add-in
  type: Copyright
  url: https://www.eia.gov/about/copyrights_reuse.php
- group: agent
  href: https://artifacts.apis.io/eia/well-known/eia-well-known.yml
  title: Probe record - no /.well-known/ documents are served on either host
  type: WellKnown
  url: well-known/eia-well-known.yml
- group: agent
  href: https://artifacts.apis.io/eia/mcp/eia-mcp.yml
  title: No first-party MCP server; two community stdio servers over APIv2, plus a derived candidate tool set
  type: MCPServer
  url: mcp/eia-mcp.yml
- group: build
  href: https://artifacts.apis.io/eia/mcp/eia-tool-crosswalk.yml
  title: MCP tools bound to backing OpenAPI operations
  type: ToolCrosswalk
  url: mcp/eia-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/eia/overlays/eia-api-v2-overlay.yaml
  title: API Evangelist enhancements over the published OpenAPI
  type: Overlay
  url: overlays/eia-api-v2-overlay.yaml
- group: design
  href: https://artifacts.apis.io/eia/conformance/eia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eia-conformance.yml
- group: design
  href: https://artifacts.apis.io/eia/errors/eia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eia/lifecycle/eia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eia-lifecycle.yml
- group: operate
  title: APIv1 deprecation and migration - communicated in the FAQ and technical documentation; EIA publishes no general deprecation policy and no Sunset headers
  type: Deprecation
  url: https://www.eia.gov/opendata/faqs.php
- group: design
  href: https://artifacts.apis.io/eia/conventions/eia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eia-conventions.yml
- group: operate
  title: APIv2 Patch Notes - dated release notes through v2.1.12 (March 2026)
  type: ChangeLog
  url: https://www.eia.gov/opendata/documentation.php
- group: operate
  href: https://artifacts.apis.io/eia/changelog/eia-changelog.yml
  title: Structured changelog, all 15 published releases
  type: ChangeLog
  url: changelog/eia-changelog.yml
- group: design
  href: https://artifacts.apis.io/eia/components/eia-components.yml
  title: Embeddable chart widget, Excel/Sheets add-ins, hosted query browser
  type: Components
  url: components/eia-components.yml
- group: design
  href: https://artifacts.apis.io/eia/data-model/eia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eia-data-model.yml
- group: build
  href: https://artifacts.apis.io/eia/examples/eia-api-v2-examples.yml
  title: ''
  type: Examples
  url: examples/eia-api-v2-examples.yml
- group: operate
  href: https://artifacts.apis.io/eia/rate-limits/eia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eia-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/eia/security/eia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eia-vulnerability-disclosure.yml
- group: auth
  title: DOE Vulnerability Disclosure Program - DOE O 205.1D Attachment 2, linked from every eia.gov page footer
  type: Security
  url: https://www.energy.gov/cio/articles/vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/eia/skills/_index.yml
  title: Three generated agent skills grounded in verified APIv2 paths
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/eia/terms/eia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eia/privacy/eia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eia-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/eia/deprecation/eia-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/eia-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/eia/eligibility/eia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eia/data-license/eia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eia-data-license.yml
- group: company
  title: ''
  type: Blog
  url: https://www.eia.gov/rss/todayinenergy.xml
- group: docs
  title: EIA Developer Resources
  type: Documentation
  url: https://www.eia.gov/developer/
coverage:
  checked: '2026-11-09'
  detail: API endpoints require an API key which is only obtainable via a registration form.
  evidence:
  - status: 403
    url: https://api.eia.gov/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-27'
description: The U.S. Energy Information Administration (EIA) is the independent statistical and analytical agency within the U.S. Department of Energy, created by the Department of Energy Organization Act of 1977, that collects, analyzes, and disseminates energy information for the United States. EIA sits at the measurement layer of the American energy value chain rather than the operating layer - it does not generate, transmit, distribute, or retail energy, and it does not regulate anyone. Instead it compels the industry to report through mandatory survey forms (EIA-860, EIA-861, EIA-923, EIA-176, EIA-914, EIA-930 and dozens more) and then publishes the result as the reference statistics for electricity, natural gas, petroleum, coal, nuclear, renewables, emissions, and international energy. EIA's API posture is the strongest of any organization in this sector and a genuine benchmark for government data anywhere. The Open Data APIv2 at api.eia.gov/v2 is a fully RESTful, self-documenting,
  hierarchically routed API covering more than two million time series, described by a real downloadable OpenAPI 3.0.0 contract carrying 225 paths and 278 operations, opened by a free API key that is emailed automatically from a public registration form with no review, no accreditation, and no licence to sign. A companion bulk download facility at api.eia.gov/bulk serves the same data as manifest-indexed zip archives and requires no key at all. The split that defines this sector is absolute here. EIA's market, system, and grid data is wide open - hourly balancing-authority demand and interchange, wholesale and spot prices, generator-level capacity and operations - while EIA publishes no consumer energy data API of any kind. There is no Green Button, no ESPI, no Download My Data, no Connect My Data, no consent flow, and no customer usage or billing endpoint, because individual customer data is never collected by EIA in the first place; its surveys arrive already aggregated from utilities
  and are further protected by statutory confidentiality. EIA is therefore the clearest instance of the recurring finding in this series - a federal data agency that publishes a far better documented, far more accessible API than the regulated utilities whose numbers it reports.
image: https://www.eia.gov/global/images/logos/eia_logo_print.png
jsonld:
- class_count: 18
  name: Eia Context
  property_count: 31
  slug: eia-context
layout: provider
modified: '2026-07-27'
name: EIA
nav: Providers
network: true
overview: 'EIA publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including AEO API, COAL API, CRUD IMPORTS API, and 15 more. Tagged areas include Energy, United States, Energy Markets, Electricity, and Natural Gas.


  The EIA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EIA''s developer surface includes authentication, developer portal, documentation, signup flow, developer console, tooling, API reference, and 52 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 3
  name: EIA Rate Limits
  slug: eia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: EIA API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 7
  slug: eia-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 13.2
      score: 27.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.68
  coverage:
    artifact_dirs: 42
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: third-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eia/eia-2026-08-07T164749.png
security:
- kind: authentication
  name: EIA Authentication
  slug: eia-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: EIA Domain Security
  slug: eia-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EIA Vulnerability Disclosure
  slug: eia-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Bulk-download EIA datasets without an API key
  slug: eia-bulk-download
  url: https://artifacts.apis.io/eia/skills/eia-bulk-download.md
- name: discover-and-query-an-eia-dataset
  slug: eia-discover-and-query-a-dataset
  url: https://artifacts.apis.io/eia/skills/eia-discover-and-query-a-dataset.md
- name: pull-hourly-grid-operating-data-from-eia
  slug: eia-hourly-grid-operating-data
  url: https://artifacts.apis.io/eia/skills/eia-hourly-grid-operating-data.md
slug: eia
tags:
- Energy
- United States
- Energy Markets
- Electricity
- Natural Gas
- Petroleum
- Coal
- Nuclear
- Renewables
- Grid
- Emissions
- Government
- Open Data
- Energy Statistics
- Federal Government
- Data
- Statistics
- Power Generation
website: https://www.eia.gov
---
