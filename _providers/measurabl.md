---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
api_count: 10
apis:
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Buildings API from Measurabl — 6 operation(s) for buildings.
  name: Measurabl Buildings API
  phrasing_intents:
  - id: postCoreV0PortfoliosByPortfolioIdBuildings
    intent: Add a building to a portfolio
    question: How do I add a new building to a portfolio?
  - id: getCoreV0PortfoliosByPortfolioIdBuildings
    intent: List buildings in a portfolio
    question: Which buildings belong to a portfolio?
  - id: deleteCoreV0PortfoliosByPortfolioIdBuildingsByBuildingId
    intent: Remove a building from a portfolio
    question: How do I take a building out of a portfolio?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingId
    intent: Get a building in a portfolio
    question: What are the details of one building in a portfolio?
  - id: patchCoreV0PortfoliosByPortfolioIdBuildingsByBuildingId
    intent: Update a building in a portfolio
    question: How do I change a building's details in a portfolio?
  - id: postInsightsV0Buildings
    intent: Create a building record
    question: How do I create a new building record?
  - id: getInsightsV0Buildings
    intent: List all buildings in the app
    question: What buildings exist across my whole app?
  - id: postInsightsV0BuildingsExport
    intent: Export all buildings as CSV
    question: Can I download every building in my app as a CSV?
  phrasing_ops: 10
  slug: measurabl-buildings-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Carbon Estimates API from Measurabl — 7 operation(s) for carbon estimates.
  name: Measurabl Carbon Estimates API
  phrasing_intents:
  - id: getInsightsV0CarbonEstimateBatches
    intent: List carbon estimate batches
    question: Which carbon estimate batches have been processed?
  - id: getInsightsV0CarbonEstimateBatchesByIdCarbonEstimates
    intent: List carbon estimates in a batch
    question: What carbon estimates are in a given batch?
  - id: postInsightsV0CarbonEstimateBatchesExport
    intent: Export carbon estimate batches to CSV
    question: Can I download carbon estimate batches as a CSV?
  - id: getInsightsV0CarbonEstimateBatchesById
    intent: Get a carbon estimate batch
    question: What is the status of one carbon estimate batch?
  - id: postInsightsV0CarbonEstimateBatchesUpload
    intent: Upload buildings for carbon estimates
    question: How do I upload a file of buildings to get carbon estimates?
  - id: getInsightsV0CarbonEstimates
    intent: List carbon estimates
    question: Which buildings have carbon estimates?
  - id: postInsightsV0CarbonEstimates
    intent: Create carbon estimates for buildings
    question: Can I create carbon estimates for buildings in a time period?
  - id: getInsightsV0CarbonEstimatesById
    intent: Get a carbon estimate
    question: What is the carbon estimate for one building?
  phrasing_ops: 8
  slug: measurabl-carbon-estimates-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Certification Lookups API from Measurabl — 7 operation(s) for certification lookups.
  name: Measurabl Certification Lookups API
  phrasing_intents:
  - id: getInsightsV0CertificationLookupBatches
    intent: List certification lookup batches
    question: Which certification lookup batches have I created?
  - id: getInsightsV0CertificationLookupBatchesByIdCertificationLookups
    intent: List certification lookups in a batch
    question: What buildings were processed in a particular certification lookup batch?
  - id: postInsightsV0CertificationLookupBatchesExport
    intent: Export certification lookup batches to CSV
    question: How do I download the results of several certification lookup batches as a CSV?
  - id: getInsightsV0CertificationLookupBatchesById
    intent: Get a certification lookup batch
    question: What is the status of one certification lookup batch?
  - id: postInsightsV0CertificationLookupBatchesUpload
    intent: Upload a file of buildings for certification lookups
    question: How do I upload a spreadsheet of buildings to get their certification lookups?
  - id: postInsightsV0CertificationLookups
    intent: Create certification lookup records
    question: How do I request certification lookups for a batch of buildings?
  - id: getInsightsV0CertificationLookups
    intent: List certification lookups
    question: Which buildings have I already requested certification lookups for?
  - id: getInsightsV0CertificationLookupsById
    intent: Get a certification lookup
    question: What certification result came back for one building?
  phrasing_ops: 8
  slug: measurabl-certification-lookups-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Certification Types API from Measurabl — 1 operation(s) for certification types.
  name: Measurabl Certification Types API
  phrasing_intents:
  - id: getCoreV0PortfoliosByPortfolioIdCertificationTypes
    intent: List certifications relevant to a portfolio
    question: Which certifications apply to a portfolio?
  phrasing_ops: 1
  slug: measurabl-certification-types-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Certifications API from Measurabl — 3 operation(s) for certifications.
  name: Measurabl Certifications API
  phrasing_intents:
  - id: postCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdCertifications
    intent: Add a certification to a building
    question: How do I record a new certification for a building?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdCertifications
    intent: List a building's certifications
    question: What certifications has a specific building earned?
  - id: deleteCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdCertificationsByCertificationId
    intent: Delete a certification from a building
    question: How do I remove a certification from a building?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdCertificationsByCertificationId
    intent: Get one certification for a building
    question: What are the details of a single certification on a building?
  - id: patchCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdCertificationsByCertificationId
    intent: Update a certification on a building
    question: How do I edit an existing certification on a building?
  - id: getCoreV0PortfoliosByPortfolioIdCertifications
    intent: List a portfolio's certifications
    question: Which certifications does an entire portfolio hold?
  phrasing_ops: 6
  slug: measurabl-certifications-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Energy and Water Meter Bills API from Measurabl — 1 operation(s) for energy and water meter bills.
  name: Measurabl Energy and Water Meter Bills API
  phrasing_intents:
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterIdReadingsByMeterReadingIdBill
    intent: Get a utility bill for a meter reading
    question: Is there a utility bill attached to a specific meter reading?
  phrasing_ops: 1
  slug: measurabl-energy-and-water-meter-bills-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Energy and Water Meter Readings API from Measurabl — 2 operation(s) for energy and water meter readings.
  name: Measurabl Energy and Water Meter Readings API
  phrasing_intents:
  - id: postCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterIdReadings
    intent: Record a meter reading
    question: How do I add a new energy or water reading to a meter?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterIdReadings
    intent: List meter readings for a meter
    question: What readings have been recorded on a water or energy meter?
  - id: deleteCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterIdReadingsByMeterReadingId
    intent: Delete a meter reading
    question: How do I remove a meter reading?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterIdReadingsByMeterReadingId
    intent: Get one meter reading
    question: What value is on a specific meter reading?
  - id: patchCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterIdReadingsByMeterReadingId
    intent: Update a meter reading
    question: How do I correct a meter reading?
  phrasing_ops: 5
  slug: measurabl-energy-and-water-meter-readings-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Energy and Water Meter Spaces API from Measurabl — 2 operation(s) for energy and water meter spaces.
  name: Measurabl Energy and Water Meter Spaces API
  phrasing_intents:
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterIdSpaces
    intent: List spaces served by a meter
    question: Which spaces does a given energy or water meter serve?
  - id: patchCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterIdRelationships
    intent: Assign a meter to spaces
    question: How do I assign an existing meter to a space?
  phrasing_ops: 2
  slug: measurabl-energy-and-water-meter-spaces-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Energy and Water Meters API from Measurabl — 3 operation(s) for energy and water meters.
  name: Measurabl Energy and Water Meters API
  phrasing_intents:
  - id: postCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMeters
    intent: Add an energy or water meter to a building
    question: How do I add a new electricity or water meter to a building?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMeters
    intent: List a building's energy and water meters
    question: Which energy and water meters are installed in a specific building?
  - id: deleteCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterId
    intent: Delete a building meter
    question: How do I remove a water or electricity meter from a building?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterId
    intent: Get one building meter
    question: What type and settings does a specific meter in a building have?
  - id: patchCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdMetersByMeterId
    intent: Update a building meter
    question: Can I change the settings of a meter already installed in a building?
  - id: getCoreV0PortfoliosByPortfolioIdMeters
    intent: List a portfolio's energy and water meters
    question: Which meters exist across every building in a portfolio?
  phrasing_ops: 6
  slug: measurabl-energy-and-water-meters-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Energy Estimates API from Measurabl — 7 operation(s) for energy estimates.
  name: Measurabl Energy Estimates API
  phrasing_intents:
  - id: getInsightsV0EnergyEstimateBatches
    intent: List energy estimate batches
    question: Which energy estimate batches have been created?
  - id: getInsightsV0EnergyEstimateBatchesByIdEnergyEstimates
    intent: List energy estimates in a batch
    question: What energy estimates were generated in a completed batch?
  - id: postInsightsV0EnergyEstimateBatchesExport
    intent: Export energy estimate batches to CSV
    question: How do I download energy estimates as a CSV file?
  - id: getInsightsV0EnergyEstimateBatchesById
    intent: Get an energy estimate batch
    question: What is the status of a specific energy estimate batch?
  - id: postInsightsV0EnergyEstimateBatchesUpload
    intent: Upload buildings for energy estimates
    question: How do I upload a file of buildings to get energy estimates?
  - id: getInsightsV0EnergyEstimates
    intent: List energy estimates
    question: Which buildings have energy estimates?
  - id: postInsightsV0EnergyEstimates
    intent: Create energy estimates for buildings
    question: How do I create energy estimates for a batch of buildings?
  - id: getInsightsV0EnergyEstimatesById
    intent: Retrieve a single energy estimate
    question: Has my individual energy estimate finished processing yet?
  phrasing_ops: 8
  slug: measurabl-energy-estimates-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Exports API from Measurabl — 3 operation(s) for exports.
  name: Measurabl Exports API
  phrasing_intents:
  - id: getInsightsV0ExportsByIdDownload
    intent: Download an ordinance lookup export
    question: Where do I download the CSV file from an ordinance lookup export?
  - id: getInsightsV0Exports
    intent: List ordinance lookup exports
    question: Which ordinance lookup exports have I run?
  - id: getInsightsV0ExportsById
    intent: Check an ordinance lookup export's status
    question: Has my ordinance lookup export finished processing?
  phrasing_ops: 3
  slug: measurabl-exports-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Funds API from Measurabl — 2 operation(s) for funds.
  name: Measurabl Funds API
  phrasing_intents:
  - id: postCoreV0PortfoliosByPortfolioIdFunds
    intent: Add a fund to a portfolio
    question: How do I add a new fund to a portfolio?
  - id: getCoreV0PortfoliosByPortfolioIdFunds
    intent: List the funds in a portfolio
    question: Which funds are in a portfolio?
  - id: deleteCoreV0PortfoliosByPortfolioIdFundsByFundId
    intent: Remove a fund from a portfolio
    question: How do I remove a fund from a portfolio?
  - id: getCoreV0PortfoliosByPortfolioIdFundsByFundId
    intent: Get a fund in a portfolio
    question: What are the details of one fund in a portfolio?
  phrasing_ops: 4
  slug: measurabl-funds-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Funds Buildings API from Measurabl — 1 operation(s) for funds buildings.
  name: Measurabl Funds Buildings API
  phrasing_intents:
  - id: patchCoreV0PortfoliosByPortfolioIdFundsByFundIdRelationships
    intent: Assign buildings to a fund in a portfolio
    question: How do I assign existing buildings to a fund in a portfolio?
  phrasing_ops: 1
  slug: measurabl-funds-buildings-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Listed Real Estate Compliance Files API from Measurabl — 3 operation(s) for listed real estate compliance files.
  name: Measurabl Listed Real Estate Compliance Files API
  phrasing_intents:
  - id: getInsightsV0ListedRealEstateComplianceFilesByIdDownload
    intent: Download a listed real estate compliance file
    question: How do I download a published listed real estate compliance file?
  - id: getInsightsV0ListedRealEstateComplianceFiles
    intent: List published listed real estate compliance files
    question: Which published compliance files are available for listed real estate?
  - id: getInsightsV0ListedRealEstateComplianceFilesById
    intent: Get metadata for a listed real estate compliance file
    question: What is the checksum of a listed real estate compliance file?
  phrasing_ops: 3
  slug: measurabl-listed-real-estate-compliance-files-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Listed Real Estate Reports API from Measurabl — 8 operation(s) for listed real estate reports.
  name: Measurabl Listed Real Estate Reports API
  phrasing_intents:
  - id: getInsightsV0ListedRealEstateReportsByIdBuildingLevelByDataSetDownload
    intent: Download a listed real estate building-level report
    question: How do I download the building-level carbon estimates for a listed real estate report?
  - id: getInsightsV0ListedRealEstateReportsByIdBuildingLevel
    intent: List building-level data sets for a report
    question: Which building-level data sets are available for a listed real estate report?
  - id: getInsightsV0ListedRealEstateReportsByIdBuildingLevelByDataSet
    intent: Get a listed real estate building-level data set
    question: What does one building-level data set in a listed real estate report contain?
  - id: getInsightsV0ListedRealEstateReportsByIdCompanyLevelByDataSetDownload
    intent: Download a listed real estate company-level report
    question: How do I download the company-level ESG report for a listed real estate report?
  - id: getInsightsV0ListedRealEstateReportsByIdCompanyLevel
    intent: List company-level data sets for a report
    question: Which company-level data sets are available for a listed real estate report?
  - id: getInsightsV0ListedRealEstateReportsByIdCompanyLevelByDataSet
    intent: Get a listed real estate company-level data set
    question: What does one company-level data set in a listed real estate report contain?
  - id: getInsightsV0ListedRealEstateReports
    intent: List listed real estate reports
    question: What listed real estate ESG reports are available?
  - id: getInsightsV0ListedRealEstateReportsById
    intent: Get a listed real estate report
    question: How do I view the data for one listed real estate report?
  phrasing_ops: 8
  slug: measurabl-listed-real-estate-reports-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Ordinance Lookups API from Measurabl — 7 operation(s) for ordinance lookups.
  name: Measurabl Ordinance Lookups API
  phrasing_intents:
  - id: getInsightsV0OrdinanceLookupBatches
    intent: List ordinance lookup batches
    question: Which ordinance lookup batches have I created?
  - id: postInsightsV0OrdinanceLookupBatchesExport
    intent: Export ordinance lookup batches to CSV
    question: How do I download the results of several ordinance lookup batches as a CSV?
  - id: getInsightsV0OrdinanceLookupBatchesByIdOrdinanceLookups
    intent: List ordinance lookups in a batch
    question: What did each building in an ordinance lookup batch get scored against?
  - id: getInsightsV0OrdinanceLookupBatchesById
    intent: Get an ordinance lookup batch
    question: Has my ordinance lookup batch finished processing?
  - id: postInsightsV0OrdinanceLookupBatchesUpload
    intent: Upload a file of buildings for ordinance lookups
    question: How do I upload an Excel file of buildings to get ordinance lookups for?
  - id: postInsightsV0OrdinanceLookups
    intent: Create ordinance lookup records
    question: How do I create ordinance lookup records for a batch of buildings?
  - id: getInsightsV0OrdinanceLookups
    intent: List ordinance lookups
    question: Which buildings have I already requested ordinance lookups for?
  - id: getInsightsV0OrdinanceLookupsById
    intent: Get an ordinance lookup
    question: What did a specific ordinance lookup return for one building?
  phrasing_ops: 8
  slug: measurabl-ordinance-lookups-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Ordinances API from Measurabl — 1 operation(s) for ordinances.
  name: Measurabl Ordinances API
  phrasing_intents:
  - id: getInsightsV0Ordinances
    intent: List building energy ordinances
    question: What energy efficiency ordinances apply to buildings in the US and Canada?
  phrasing_ops: 1
  slug: measurabl-ordinances-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Portfolios API from Measurabl — 3 operation(s) for portfolios.
  name: Measurabl Portfolios API
  phrasing_intents:
  - id: postCoreV0Portfolios
    intent: Create a portfolio for my account
    question: How do I create a new portfolio for my account?
  - id: getCoreV0Portfolios
    intent: List my account's portfolios
    question: Which portfolios belong to my account?
  - id: patchCoreV0PortfoliosByPortfolioId
    intent: Rename a portfolio
    question: Can I rename a portfolio I already created?
  - id: getPartnersV0Portfolios
    intent: List portfolios a partner can access
    question: What portfolios can a partner see?
  phrasing_ops: 4
  slug: measurabl-portfolios-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Ratings API from Measurabl — 3 operation(s) for ratings.
  name: Measurabl Ratings API
  phrasing_intents:
  - id: getCoreV0PortfoliosByPortfolioIdRatings
    intent: List ratings for a portfolio
    question: What ratings have been assigned across a whole portfolio?
  - id: deleteCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdRatingsByRatingId
    intent: Delete a building rating
    question: How do I remove a rating from a building?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdRatingsByRatingId
    intent: Get one rating for a building
    question: What does a specific rating on a building say?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdRatings
    intent: List ratings for a building
    question: What ratings exist for a single building?
  phrasing_ops: 4
  slug: measurabl-ratings-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Space Certifications API from Measurabl — 2 operation(s) for space certifications.
  name: Measurabl Space Certifications API
  phrasing_intents:
  - id: patchCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdCertificationsByCertificationIdRelationships
    intent: Assign a certification to a space
    question: How do I give one space a specific certification?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdSpacesBySpaceIdCertifications
    intent: List a space's certifications
    question: Which certifications has a particular space been awarded?
  phrasing_ops: 2
  slug: measurabl-space-certifications-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Space Ratings API from Measurabl — 1 operation(s) for space ratings.
  name: Measurabl Space Ratings API
  phrasing_intents:
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdSpacesBySpaceIdRatings
    intent: Get a space's ratings
    question: What ratings has a space received?
  phrasing_ops: 1
  slug: measurabl-space-ratings-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Spaces API from Measurabl — 2 operation(s) for spaces.
  name: Measurabl Spaces API
  phrasing_intents:
  - id: postCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdSpaces
    intent: Create a space in a building
    question: How do I add a new space to a building?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdSpaces
    intent: List spaces in a building
    question: What spaces are in a particular building?
  - id: deleteCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdSpacesBySpaceId
    intent: Delete a space from a building
    question: How do I remove a space from a building?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdSpacesBySpaceId
    intent: Get a space in a building
    question: What are the details of one space in a building?
  - id: patchCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdSpacesBySpaceId
    intent: Update a space in a building
    question: How do I rename or reconfigure a space?
  phrasing_ops: 5
  slug: measurabl-spaces-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Waste Meter Readings API from Measurabl — 2 operation(s) for waste meter readings.
  name: Measurabl Waste Meter Readings API
  phrasing_intents:
  - id: postCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMetersByWasteMeterIdReadings
    intent: Record a waste meter reading
    question: How do I record a waste pickup reading for a waste meter?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMetersByWasteMeterIdReadings
    intent: List waste meter readings for a meter
    question: What waste readings have been recorded for a waste meter at a building?
  - id: deleteCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMetersByWasteMeterIdReadingsByWasteMeterReadingId
    intent: Delete a waste meter reading
    question: How do I delete a waste reading from a meter?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMetersByWasteMeterIdReadingsByWasteMeterReadingId
    intent: Get one waste meter reading
    question: What details are stored for one waste meter reading?
  - id: patchCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMetersByWasteMeterIdReadingsByWasteMeterReadingId
    intent: Update a waste meter reading
    question: How do I correct a mistake in a waste reading?
  phrasing_ops: 5
  slug: measurabl-waste-meter-readings-api
- baseURL: https://api.measurabl.com/core/v0
  baseurl_source: declared
  description: The Waste Meters API from Measurabl — 3 operation(s) for waste meters.
  name: Measurabl Waste Meters API
  phrasing_intents:
  - id: getCoreV0PortfoliosByPortfolioIdWasteMeters
    intent: List waste meters in a portfolio
    question: What waste meters are set up across my whole portfolio?
  - id: postCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMeters
    intent: Add a waste meter to a building
    question: How do I add a new waste meter to a building?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMeters
    intent: List waste meters in a building
    question: Which waste meters are installed in a specific building?
  - id: deleteCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMetersByWasteMeterId
    intent: Delete a waste meter from a building
    question: How do I remove a waste meter from a building?
  - id: getCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMetersByWasteMeterId
    intent: Get a waste meter in a building
    question: What type and capacity does one waste meter in a building have?
  - id: patchCoreV0PortfoliosByPortfolioIdBuildingsByBuildingIdWasteMetersByWasteMeterId
    intent: Update a waste meter in a building
    question: Can I change the type or capacity of an existing waste meter?
  phrasing_ops: 6
  slug: measurabl-waste-meters-api
artifact_total: 40
collections:
- collection_type: open
  name: Measurabl Core API
  slug: open-measurabl-core
- collection_type: open
  name: ESGx Buildings API
  slug: open-measurabl-esgx-buildings
- collection_type: open
  name: ESGx Securities Compliance Files API
  slug: open-measurabl-esgx-securities-compliance-files
- collection_type: open
  name: ESGx Securities API
  slug: open-measurabl-esgx-securities
- collection_type: open
  name: Partner API V0
  slug: open-measurabl-partners
common:
- group: other
  href: https://artifacts.apis.io/measurabl/capabilities/measurabl-capability-edges.yml
  title: Measurabl Business Capability Map
  type: CapabilityMap
  url: capabilities/measurabl-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/measurabl/overlays/measurabl-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/measurabl-core-overlay.yaml
- group: other
  href: https://artifacts.apis.io/measurabl/overlays/measurabl-esgx-buildings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/measurabl-esgx-buildings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/measurabl/overlays/measurabl-esgx-securities-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/measurabl-esgx-securities-overlay.yaml
- group: other
  href: https://artifacts.apis.io/measurabl/overlays/measurabl-esgx-securities-compliance-files-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/measurabl-esgx-securities-compliance-files-overlay.yaml
- group: other
  href: https://artifacts.apis.io/measurabl/overlays/measurabl-partners-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/measurabl-partners-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/measurabl/mcp/measurabl-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/measurabl-mcp.yml
- group: auth
  href: https://artifacts.apis.io/measurabl/security/measurabl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/measurabl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/measurabl/scopes/measurabl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/measurabl-scopes.yml
- group: auth
  href: https://artifacts.apis.io/measurabl/authentication/measurabl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/measurabl-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.measurabl.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.measurabl.com/api-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://api.measurabl.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.measurabl.com/api-docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://support.measurabl.com/hc/en-us/articles/34695708902541-Measurabl-API-Getting-Started-Guide
- group: operate
  title: ''
  type: Support
  url: https://support.measurabl.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.measurabl.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.measurabl.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Measurabl
- group: start
  title: ''
  type: SignUp
  url: https://app.measurabl.com/users/auth/identities?screen_hint=signup
- group: start
  title: ''
  type: Login
  url: https://app.measurabl.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.measurabl.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.measurabl.com/release_notes
- group: operate
  title: ''
  type: FAQ
  url: https://www.measurabl.com/measurabl-api-faq/
- group: build
  title: ''
  type: CodeSamples
  url: https://github.com/Measurabl/measurabl_api_code_samples
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/measurabl-api/measurabl-core-api/overview
- group: auth
  title: ''
  type: Compliance
  url: https://www.measurabl.com/security/
- group: auth
  href: https://artifacts.apis.io/measurabl/security/measurabl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/measurabl-trust-center.yml
- group: design
  href: https://artifacts.apis.io/measurabl/conformance/measurabl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/measurabl-conformance.yml
- group: design
  href: https://artifacts.apis.io/measurabl/conventions/measurabl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/measurabl-conventions.yml
- group: design
  href: https://artifacts.apis.io/measurabl/errors/measurabl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/measurabl-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/measurabl/rate-limits/measurabl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/measurabl-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/measurabl/data-model/measurabl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/measurabl-data-model.yml
- group: design
  href: https://artifacts.apis.io/measurabl/lifecycle/measurabl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/measurabl-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/measurabl/changelog/measurabl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/measurabl-changelog.yml
- group: build
  href: https://artifacts.apis.io/measurabl/packages/measurabl-packages.yml
  title: ''
  type: Packages
  url: packages/measurabl-packages.yml
- group: agent
  href: https://artifacts.apis.io/measurabl/llms/measurabl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/measurabl-llms.txt
- group: agent
  href: https://artifacts.apis.io/measurabl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/measurabl/privacy/measurabl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/measurabl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/measurabl/compliance/measurabl-compliance.yml
  title: ''
  type: Attestations
  url: compliance/measurabl-compliance.yml
created: '2026-08-01'
description: 'Measurabl is an ESG (environmental, social and governance) data and sustainability management platform for commercial real estate, used by owners, investors, asset managers and capital-markets participants to measure, manage, report and act on building performance data. The platform covers utility and waste data collection, carbon accounting, green building certifications and ratings, local performance ordinance compliance, CRREM transition-risk analysis, and portfolio and fund-level ESG reporting. Measurabl exposes this through a REST API surface documented in Swagger UI at api.measurabl.com: a Core API for reading and writing portfolios, buildings, spaces, funds, energy/water meters and readings, waste meters, certifications and ratings; an ESGx Buildings (Insights) API for asset-level energy and carbon estimates, certification and ordinance lookups, CRREM lookups and bulk exports; ESGx Securities and ESGx Securities Compliance Files APIs for listed real estate company-level
  and building-level datasets; and a Partner API for partner-side portfolio, building and monthly utility data access. Every API is OpenAPI 3.0.1, secured with OAuth 2.0 client credentials, and returns JSON:API (application/vnd.api+json) documents.'
image: https://www.measurabl.com/wp-content/uploads/2019/06/cropped-measurabl_icon-1-192x192.png
layout: provider
modified: '2026-08-01'
name: Measurabl
nav: Providers
network: true
overview: 'Measurabl publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Buildings API, Carbon Estimates API, Certification Lookups API, and 21 more. Tagged areas include ESG, Real Estate, Sustainability, Carbon Accounting, and Energy Management.


  The Measurabl catalog on APIs.io includes 1 Spectral governance ruleset.


  Measurabl''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 33 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 3
  name: Measurabl Rate Limits
  slug: measurabl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Measurabl API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 14
  slug: measurabl-rules
scopes:
- name: Measurabl Scopes
  scope_count: 0
  slug: measurabl-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 13.2
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.8
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 52.4
    developer_ergonomics: 59.9
    discoverability: 71.4
    operational_transparency: 33.3
  previous_composite: 45.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 91.7
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/measurabl/measurabl-2026-08-07T172304.png
security:
- kind: authentication
  name: Measurabl Authentication
  slug: measurabl-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Measurabl Domain Security
  slug: measurabl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Measurabl Vulnerability Disclosure
  slug: measurabl-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Measurabl Trust Center
  slug: measurabl-trust-center
  summary_line: SOC 2 Type 2, ISO 27001:2013, GDPR, Privacy Shield
skill_count: 4
skills:
- name: Ingest utility meter data into a Measurabl building
  slug: measurabl-ingest-utility-meter-data
  url: https://artifacts.apis.io/measurabl/skills/measurabl-ingest-utility-meter-data.md
- name: Pull listed real estate ESG datasets and compliance files
  slug: measurabl-pull-esgx-securities-datasets
  url: https://artifacts.apis.io/measurabl/skills/measurabl-pull-esgx-securities-datasets.md
- name: Run ESGx energy and carbon estimates for a set of buildings
  slug: measurabl-run-esgx-building-estimates
  url: https://artifacts.apis.io/measurabl/skills/measurabl-run-esgx-building-estimates.md
- name: Track green building certifications and ratings across a portfolio
  slug: measurabl-track-certifications-and-ratings
  url: https://artifacts.apis.io/measurabl/skills/measurabl-track-certifications-and-ratings.md
slug: measurabl
tags:
- ESG
- Real Estate
- Sustainability
- Carbon Accounting
- Energy Management
- Building Performance
- Climate Risk
- Benchmarking
- Compliance
- PropTech
- Utility Data
- Capital Markets
website: https://www.measurabl.com/
---
