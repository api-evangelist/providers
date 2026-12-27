---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted Model Context Protocol server that lets Claude, ChatGPT and Cursor act on a user's own PlantPredict account — creating and running predictions, importing weather and shade scenes, browsing proj
  name: PlantPredict MCP Connector
  slug: plantpredict-mcp-connector
- description: Terabase Energy's terrain analysis and solar site-planning API, used by the Terrain Pro application for elevation data extraction, layout generation, grading/earthwork solutions, pile binning and reve
  name: Terrain Pro API
  slug: terrain-pro-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: ASHRAE climate station lookup
  name: Terabase Energy ASHRAE API
  phrasing_intents:
  - id: getASHRAE
    intent: Find the nearest ASHRAE weather station
    question: Which ASHRAE station is closest to a given latitude and longitude?
  - id: getASHRAEStation
    intent: Find an ASHRAE station by name near a location
    question: Can I find an ASHRAE station by name within a distance of a point?
  phrasing_ops: 2
  slug: terabase-energy-ashrae-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Company settings and user management
  name: Terabase Energy Company API
  phrasing_intents:
  - id: getCompanyDefaultSettings
    intent: Get company default settings
    question: What default settings are configured for my company?
  - id: updateCompanyDefaultSettings
    intent: Update company default settings
    question: How do I change the default weather API settings for my company?
  - id: addCompanyUser
    intent: Add a user to a company
    question: How do I invite a new user to my company?
  - id: generateAPICredentials
    intent: Generate API credentials for a user
    question: How do I rotate a user's API credentials?
  phrasing_ops: 4
  slug: terabase-energy-company-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  conformant_ops: 1
  description: Reference country data
  name: Terabase Energy Country API
  phrasing_intents:
  - id: listCountries
    intent: List supported countries
    question: Which countries are supported for energy forecasts?
  phrasing_ops: 1
  slug: terabase-energy-country-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Definition API from Terabase Energy — 1 operation(s) for definition.
  name: Terabase Energy Definition API
  phrasing_intents:
  - id: getDefinitions
    intent: List system enumeration definitions
    question: What enumeration definitions are available in PlantPredict?
  phrasing_ops: 1
  slug: terabase-energy-definition-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Enum and model type definitions
  name: Terabase Energy Definitions API
  phrasing_intents:
  - id: getDefinitions
    intent: List model definitions
    question: What model definitions are available for a new project?
  phrasing_ops: 1
  slug: terabase-energy-definitions-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Financial model parameters and cashflow results
  name: Terabase Energy Financial Model API
  phrasing_intents:
  - id: getFinancialModelParameters
    intent: Get a prediction's financial model inputs
    question: What financial model inputs were used for a prediction?
  - id: saveFinancialModelParameters
    intent: Calculate financial model inputs for a prediction
    question: Can I calculate revised financial model inputs for an existing prediction?
  - id: calculateCashflowResults
    intent: Calculate yearly cashflow results for a prediction
    question: What are the yearly cashflow results for a prediction?
  phrasing_ops: 3
  slug: terabase-energy-financialmodel-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Home API from Terabase Energy — 1 operation(s) for home.
  name: Terabase Energy Home API
  phrasing_intents:
  - id: getRoot
    intent: Open the PlantPredict home page
    question: How do I open the PlantPredict home page?
  phrasing_ops: 1
  slug: terabase-energy-home-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Inverter API from Terabase Energy — 8 operation(s) for inverter.
  name: Terabase Energy Inverter API
  phrasing_intents:
  - id: getInverterById
    intent: Get one inverter
    question: What are the rated power and voltage of a specific inverter?
  - id: deleteInverterById
    intent: Delete an inverter
    question: Can I remove an inverter from my account?
  - id: putInverterById
    intent: Update an inverter
    question: How do I change the rated power of an inverter?
  - id: getInverter
    intent: List inverters
    question: Which inverters do I have access to?
  - id: postInverter
    intent: Create an inverter
    question: How do I add a new inverter to my account?
  - id: getInverterInverterOverview
    intent: Get an overview of all inverters
    question: Can I get a summary overview of every inverter in my account?
  - id: postInverterCheckMatch
    intent: Check an inverter for a duplicate
    question: Before saving a new inverter, can I check whether one already exists with the same ratings?
  - id: getInverterByInverterIdKVA
    intent: Get an inverter's kVA rating
    question: What kVA rating does an inverter have at a given elevation and temperature?
  phrasing_ops: 11
  slug: terabase-energy-inverter-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Inverter library management
  name: Terabase Energy Inverters API
  phrasing_intents:
  - id: listInverters
    intent: List all inverters
    question: Which inverters are available in my PlantPredict library?
  - id: createInverter
    intent: Create an inverter
    question: How do I add a new inverter to PlantPredict?
  - id: getInverterOverview
    intent: List inverter overviews
    question: Can I get a lightweight overview of all inverters without their full specs?
  - id: changeInverterStatus
    intent: Change inverter status
    question: How do I change the status of one or more inverters?
  - id: calculateInverterkVA
    intent: Calculate an inverter's kVA at conditions
    question: What kVA rating does an inverter have at a given temperature and elevation?
  - id: parseONDFile
    intent: Parse an OND file into an inverter
    question: How do I turn an OND file into a PlantPredict inverter?
  - id: getInverter
    intent: Get an inverter by ID
    question: How do I look up one inverter by its ID?
  - id: updateInverter
    intent: Update an inverter
    question: How do I edit an existing inverter's name, model and manufacturer?
  phrasing_ops: 10
  slug: terabase-energy-inverters-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Module API from Terabase Energy — 9 operation(s) for module.
  name: Terabase Energy Module API
  phrasing_intents:
  - id: getModuleById
    intent: Get a solar module
    question: How do I look up one solar module's specs by its ID?
  - id: deleteModuleById
    intent: Delete a solar module
    question: How do I delete a solar module I no longer use?
  - id: putModuleById
    intent: Update a solar module
    question: How do I change the manufacturer or efficiency of an existing module?
  - id: getModule
    intent: List solar modules
    question: Which solar modules do I have access to?
  - id: postModule
    intent: Create a solar module
    question: How do I add a new solar module to the library?
  - id: getModuleModuleOverview
    intent: Get an overview of all modules
    question: Can I get an overview of every module I have access to?
  - id: postModuleCheckMatch
    intent: Check a module for a duplicate
    question: Before saving a new module, can I check whether one already exists with the same specs?
  - id: getModuleByModuleIdNote
    intent: Get notes on a module
    question: What notes have been added to a particular module?
  phrasing_ops: 12
  slug: terabase-energy-module-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: PV module library and single-diode parameter generation
  name: Terabase Energy Modules API
  phrasing_intents:
  - id: listModules
    intent: List all solar modules
    question: Which solar modules are available to add to a project?
  - id: createModule
    intent: Add a solar module to the library
    question: How do I add a new solar module to the library?
  - id: getModuleOverview
    intent: List modules with only critical metadata
    question: Can I get just the name, manufacturer and STC power of every module?
  - id: getDefaultIAM
    intent: Get the default incidence-angle modifier curve
    question: What incidence-angle modifier curve does a module get if I don't have measured IAM data?
  - id: importPANFile
    intent: Parse a PVsyst PAN file into module data
    question: Can I convert a PVsyst .PAN file into module data for the library?
  - id: createPANFileModule
    intent: Create a module from parsed PAN file data
    question: Can I create a library module from parsed PVsyst PAN file data?
  - id: generateSingleDiodeDefault
    intent: Generate single-diode parameters from datasheet values
    question: Can I generate a complete single-diode model from just STC power, currents and voltages?
  - id: generateSingleDiodeAdvanced
    intent: Generate single-diode parameters with full module data
    question: Can I override solver constraints like shunt resistance when generating single-diode parameters?
  phrasing_ops: 19
  slug: terabase-energy-modules-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Power plant design (blocks, arrays, inverters, transformers)
  name: Terabase Energy Power Plant API
  phrasing_intents:
  - id: getPowerPlant
    intent: Get a prediction's power plant configuration
    question: What is the current power plant design for a prediction?
  - id: createPowerPlant
    intent: Create a power plant for a prediction
    question: How do I build a new power plant design for a project I'm simulating?
  - id: updatePowerPlant
    intent: Update a prediction's power plant
    question: Is there a way to change the blocks or transformers on a prediction I already built?
  phrasing_ops: 3
  slug: terabase-energy-powerplant-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Energy prediction configuration and execution
  name: Terabase Energy Predictions API
  phrasing_intents:
  - id: listPredictions
    intent: List predictions for a project
    question: Which solar energy predictions exist for a project?
  - id: createPrediction
    intent: Create a prediction
    question: How do I create a new solar prediction for a project?
  - id: updatePrediction
    intent: Update a prediction
    question: Can I change the start and end dates of an existing prediction?
  - id: getPrediction
    intent: Get a prediction
    question: What are the settings of one prediction?
  - id: deletePrediction
    intent: Delete a prediction
    question: Can I delete a prediction I no longer need?
  - id: getPredictionOverview
    intent: Get a prediction summary
    question: Can I get a summary overview of a prediction?
  - id: runPrediction
    intent: Queue a prediction to run
    question: How do I queue a prediction to run?
  - id: cancelPrediction
    intent: Cancel a running or queued prediction
    question: Can I cancel a prediction that is still running or queued?
  phrasing_ops: 13
  slug: terabase-energy-predictions-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Project API from Terabase Energy — 47 operation(s) for project.
  name: Terabase Energy Project API
  phrasing_intents:
  - id: getProjectById
    intent: Get a project by id
    question: How do I look up a project's details from its id?
  - id: deleteProjectById
    intent: Delete a project
    question: How do I delete a project?
  - id: putProjectById
    intent: Update a project's location and elevation
    question: How do I change a project's latitude, longitude and elevation?
  - id: getProjectMy
    intent: List projects I own
    question: Which projects do I own?
  - id: getProjectSearch
    intent: Find projects within a radius
    question: How do I find projects within a certain radius of a location?
  - id: getProjectByProjectIdOverview
    intent: Get a project summary overview
    question: Can I get a summary overview of a project?
  - id: postProject
    intent: Create a project
    question: How do I create a new project?
  - id: postProjectImportPVsyst
    intent: Import a PVsyst project from a ZIP
    question: How do I import a PVsyst project from a ZIP file?
  phrasing_ops: 60
  slug: terabase-energy-project-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Solar project management
  name: Terabase Energy Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects with pagination
    question: How do I page through all projects I have access to?
  - id: createProject
    intent: Create a new project
    question: How do I create a new solar project with its latitude and longitude?
  - id: getMyProjects
    intent: List my own projects
    question: Which projects do I own?
  - id: getMyProjectsAndPredictions
    intent: List my projects with predictions
    question: How do I see my own projects along with their predictions?
  - id: searchProjects
    intent: Find projects within a radius
    question: How do I find projects within a certain radius of a location?
  - id: listProjectsByStatus
    intent: List projects filtered by status
    question: How do I list only the projects that are in a particular status?
  - id: changeProjectStatus
    intent: Change the status of one or more projects
    question: How do I move several projects to a new status at once?
  - id: importPVsystProject
    intent: Import a PVsyst ZIP export
    question: How do I import a PVsyst project export ZIP file?
  phrasing_ops: 16
  slug: terabase-energy-projects-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Report generation and export
  name: Terabase Energy Reports API
  phrasing_intents:
  - id: getReportURL
    intent: Get a prediction report download URL
    question: How do I download the PlantSummary report from a completed prediction?
  - id: getPlantBlockDetails
    intent: Get plant block details for a prediction
    question: What are the block-level details for each inverter in a prediction?
  - id: generateReports
    intent: Queue report generation for a prediction
    question: How do I kick off report generation for a completed prediction?
  - id: cancelReportGeneration
    intent: Cancel report generation for a prediction
    question: Can I cancel report generation that is still queued or running?
  phrasing_ops: 4
  slug: terabase-energy-reports-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Prediction results — summary, details, nodal, average energy
  name: Terabase Energy Results API
  phrasing_intents:
  - id: getResultSummary
    intent: Get a prediction result summary
    question: How do I get the summary results for a completed prediction?
  - id: getResultDetails
    intent: Get detailed energy results
    question: Can I see the granular simulation output for a prediction?
  - id: getAverageEnergy
    intent: Get average energy for a completed prediction
    question: What is the average energy output of a completed prediction?
  - id: getNodalJson
    intent: Get time-series nodal results
    question: Can I get time-series nodal data for a prediction?
  phrasing_ops: 4
  slug: terabase-energy-results-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The ShadeEngine API from Terabase Energy — 14 operation(s) for shadeengine.
  name: Terabase Energy Shade Engine API
  phrasing_intents:
  - id: getProjectByProjectIdPredictionByPredictionIdShadeSceneProcessingStatus
    intent: Check a shade engine run's status
    question: Has the shade engine run finished for my prediction?
  - id: getProjectByProjectIdPredictionByPredictionIdShadeSceneExportPVC
    intent: Download a shade scene as PVC
    question: Can I export a shade scene as a PVC file?
  - id: getProjectByProjectIdPredictionByPredictionIdShadeScenePropertiesByMonth
    intent: Get shade scene input data for a month
    question: What shading object data did the shade engine use for a given month?
  - id: getProjectByProjectIdPredictionByPredictionIdShadeSceneResults
    intent: Download shade engine output data
    question: Where are the shade engine's output results stored?
  - id: postProjectByProjectIdPredictionByPredictionIdShadeSceneResults
    intent: Save shade engine output data
    question: How do I store shade engine results back into a prediction?
  - id: postProjectByProjectIdPredictionByPredictionIdShadeSceneRun
    intent: Run the shade engine on a prediction
    question: How do I trigger the shade engine to calculate shading for a prediction?
  - id: postShadeSceneConvertPVCtoPVJ
    intent: Convert a PVC file to PVJ
    question: How do I turn a PVC shading file into a PVJ scene?
  - id: postShadeSceneConvertSHDtoPVJ
    intent: Convert an SHD file to PVJ
    question: Can I convert an SHD shading file to PVJ?
  phrasing_ops: 17
  slug: terabase-energy-shadeengine-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: 3D shade scene management and calculations
  name: Terabase Energy Shade Scene API
  phrasing_intents:
  - id: convertPVCtoPVJ
    intent: Convert a PV Collada file to PVJ shade scene format
    question: How do I turn a PVC file into the PVJ shade scene format for PlantPredict?
  - id: convertSHDtoPVJ
    intent: Convert an SHD file to PVJ shade scene format
    question: How do I convert a standard SHD shading file into PVJ for PlantPredict?
  - id: createShadeScene
    intent: Create a shade scene from PVJ data
    question: How do I upload a shade scene built from PVJ data into a prediction?
  - id: getShadeSceneProperties
    intent: Get shade scene properties for a DC field
    question: What shading model and rotation are set on a shade scene for a DC field?
  - id: updateShadeSceneProperties
    intent: Update shade scene properties
    question: How do I change the shading model or rotation on a shade scene?
  - id: runTABT
    intent: Queue Terrain Aware Backtracking calculations
    question: How do I start Terrain Aware Backtracking calculations for a prediction?
  - id: getTABTProcessingStatus
    intent: Get Terrain Aware Backtracking processing status
    question: Is Terrain Aware Backtracking finished for my prediction?
  - id: runShadeCalculations
    intent: Queue shading calculations
    question: How do I start shading calculations for a prediction?
  phrasing_ops: 10
  slug: terabase-energy-shadescene-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  conformant_ops: 2
  description: System version and maintenance status
  name: Terabase Energy System API
  phrasing_intents:
  - id: getVersion
    intent: Get the deployed API version
    question: Which version of the API is deployed right now?
  - id: getMaintenanceStatus
    intent: Check whether the system is in maintenance mode
    question: Is the system currently in maintenance mode?
  phrasing_ops: 2
  slug: terabase-energy-system-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The TABTEngine API from Terabase Energy — 7 operation(s) for tabtengine.
  name: Terabase Energy TABT Engine API
  phrasing_intents:
  - id: getProjectByProjectIdPredictionByPredictionIdTABTProcessingStatus
    intent: Check a TABT engine run's status
    question: Has my TABT engine run finished processing yet?
  - id: postProjectByProjectIdPredictionByPredictionIdTABTRun
    intent: Trigger a TABT engine run
    question: How do I kick off the TABT engine to calculate a prediction?
  - id: getProjectByProjectIdPredictionByPredictionIdTerrainAwareEngineInputs
    intent: Get Terrain Aware Engine inputs for a prediction
    question: What Terrain Aware Engine inputs were used for a prediction?
  - id: getProjectByProjectIdPredictionByPredictionIdShadeSceneTableRotation
    intent: Get a site's table rotation schedule
    question: What table rotation schedule is set for my site's shade scene?
  - id: putProjectByProjectIdPredictionByPredictionIdShadeSceneTableRotation
    intent: Upload a site's table rotation schedule
    question: How do I upload a new table rotation schedule for my site?
  - id: deleteProjectByProjectIdPredictionByPredictionIdShadeSceneTableRotation
    intent: Delete a site's table rotation schedule
    question: How do I clear the table rotation schedule from my site?
  - id: getProjectByProjectIdPredictionByPredictionIdShadeSceneTableRotationDownload
    intent: Download a site's table rotation schedule
    question: Can I download the table rotation schedule for my site?
  - id: getProjectByProjectIdPredictionByPredictionIdShadeSceneTranspositionFactors
    intent: Get shade scene transposition factors
    question: What transposition factors are used in my shade scene?
  phrasing_ops: 9
  slug: terabase-energy-tabtengine-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Version API from Terabase Energy — 1 operation(s) for version.
  name: Terabase Energy Version API
  phrasing_intents:
  - id: getVersion
    intent: Get the PlantPredict system version
    question: Which version of PlantPredict is the system running?
  phrasing_ops: 1
  slug: terabase-energy-version-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Weather file import, download, and management
  name: Terabase Energy Weather API
  phrasing_intents:
  - id: createWeather
    intent: Create a weather file from hourly records
    question: How do I upload my own hourly weather data as a weather file?
  - id: getWeather
    intent: Get a weather file's metadata
    question: What provider and time range does a weather file cover?
  - id: exportWeather
    intent: Download a weather file as an artifact
    question: How do I download a weather file so I can inspect it in a spreadsheet?
  - id: updateWeatherTitle
    intent: Rename a weather file
    question: How do I rename a weather file without touching its hourly data?
  - id: getWeatherDetails
    intent: Get a weather file's hourly records
    question: What are the hourly irradiance and temperature values in a weather file?
  - id: updateWeatherDetails
    intent: Replace a weather file's hourly records
    question: How do I overwrite the hourly data in a weather file?
  - id: searchWeather
    intent: Find weather files near a location
    question: Which weather files are within a radius of a project site?
  - id: parseWeather
    intent: Parse a raw weather file upload
    question: How do I parse a CSV or Excel weather file before importing it?
  phrasing_ops: 14
  slug: terabase-energy-weather-api
- baseURL: https://mcp.plantpredict.terabase.energy
  baseurl_source: declared
  description: Custom time series data inputs
  name: Terabase Energy Time Series API
  phrasing_intents:
  - id: listTimeSeries
    intent: List time series data for a prediction
    question: What time series data is already loaded for my prediction?
  - id: createTimeSeries
    intent: Add time series data via JSON
    question: Can I add new time series data as JSON?
  - id: uploadTimeSeriesCSV
    intent: Upload time series data for a prediction
    question: How do I upload a CSV of time series values to a PlantPredict prediction?
  - id: getTimeSeriesTemplate
    intent: Download a time series CSV template
    question: What format does a time series CSV need?
  - id: getTimeSeriesDetails
    intent: Get a time series's properties
    question: What properties does a time series entry have?
  - id: downloadTimeSeriesCSV
    intent: Download a time series as CSV
    question: Can I download a time series as a CSV file?
  - id: deleteTimeSeries
    intent: Delete a time series
    question: Can I delete a time series entry?
  phrasing_ops: 7
  slug: terabase-energy-time-series-api
artifact_total: 64
collections:
- collection_type: open
  name: Terabase Energy ASHRAE API
  slug: open-terabase-energy-ashrae-api
- collection_type: open
  name: PlantPredict Company API
  slug: open-terabase-energy-company-api
- collection_type: open
  name: Terabase Energy Country API
  slug: open-terabase-energy-country-api
- collection_type: open
  name: PlantPredict Definition API
  slug: open-terabase-energy-definition-api
- collection_type: open
  name: PlantPredict Definitions API
  slug: open-terabase-energy-definitions-api
- collection_type: open
  name: PlantPredict Financial Model API
  slug: open-terabase-energy-financialmodel-api
- collection_type: open
  name: PlantPredict Home API
  slug: open-terabase-energy-home-api
- collection_type: open
  name: PlantPredict Inverter API
  slug: open-terabase-energy-inverter-api
- collection_type: open
  name: PlantPredict Inverters API
  slug: open-terabase-energy-inverters-api
- collection_type: open
  name: PlantPredict Module API
  slug: open-terabase-energy-module-api
- collection_type: open
  name: PlantPredict Modules API
  slug: open-terabase-energy-modules-api
- collection_type: open
  name: PlantPredict API
  slug: open-terabase-energy-plantpredict-swagger-v1-original
- collection_type: open
  name: PlantPredict Power Plant API
  slug: open-terabase-energy-powerplant-api
- collection_type: open
  name: PlantPredict Predictions API
  slug: open-terabase-energy-predictions-api
- collection_type: open
  name: PlantPredict Project API
  slug: open-terabase-energy-project-api
- collection_type: open
  name: PlantPredict Projects API
  slug: open-terabase-energy-projects-api
- collection_type: open
  name: PlantPredict Reports API
  slug: open-terabase-energy-reports-api
- collection_type: open
  name: PlantPredict Results API
  slug: open-terabase-energy-results-api
- collection_type: open
  name: PlantPredict Shade Engine API
  slug: open-terabase-energy-shadeengine-api
- collection_type: open
  name: PlantPredict Shade Scene API
  slug: open-terabase-energy-shadescene-api
- collection_type: open
  name: Terabase Energy System API
  slug: open-terabase-energy-system-api
- collection_type: open
  name: PlantPredict TABT Engine API
  slug: open-terabase-energy-tabtengine-api
- collection_type: open
  name: PlantPredict Time Series API
  slug: open-terabase-energy-timeseries-api
- collection_type: open
  name: PlantPredict Version API
  slug: open-terabase-energy-version-api
- collection_type: open
  name: PlantPredict Weather API
  slug: open-terabase-energy-weather-api
common:
- group: commercial
  href: https://artifacts.apis.io/terabase-energy/plans/terabase-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terabase-energy-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.terabase.energy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.plantpredict.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plantpredict.com/api-docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://docs.plantpredict.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.plantpredict.com/api-docs/api_quick_start_guide
- group: operate
  title: ''
  type: Support
  url: https://www.plantpredict.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.terabase.energy/resources-library?cat=insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plantpredict
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plantpredict.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.plantpredict.com/signup
- group: start
  title: ''
  type: Login
  url: https://ui.plantpredict.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.terabase.energy/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.terabase.energy/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/3855302/UVsHUoHa
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.plantpredict.com/release-notes/Current-Version
- group: operate
  href: https://artifacts.apis.io/terabase-energy/changelog/terabase-energy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/terabase-energy-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.plantpredict.com/user-guide/resources/security-compliance
- group: agent
  href: https://artifacts.apis.io/terabase-energy/mcp/terabase-energy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/terabase-energy-mcp.yml
- group: build
  href: https://artifacts.apis.io/terabase-energy/mcp/terabase-energy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/terabase-energy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/terabase-energy/llms/terabase-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terabase-energy-llms.txt
- group: build
  href: https://artifacts.apis.io/terabase-energy/packages/terabase-energy-packages.yml
  title: ''
  type: Packages
  url: packages/terabase-energy-packages.yml
- group: build
  href: https://artifacts.apis.io/terabase-energy/packages/terabase-energy-packages.yml
  title: ''
  type: SDKs
  url: packages/terabase-energy-packages.yml
- group: agent
  href: https://artifacts.apis.io/terabase-energy/well-known/terabase-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terabase-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/terabase-energy/authentication/terabase-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terabase-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/terabase-energy/scopes/terabase-energy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/terabase-energy-scopes.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/conventions/terabase-energy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/terabase-energy-conventions.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/errors/terabase-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/terabase-energy-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/terabase-energy/rate-limits/terabase-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terabase-energy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/lifecycle/terabase-energy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/terabase-energy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/conformance/terabase-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terabase-energy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/terabase-energy/security/terabase-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terabase-energy-domain-security.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/data-model/terabase-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/terabase-energy-data-model.yml
- group: other
  href: https://artifacts.apis.io/terabase-energy/overlays/terabase-energy-plantpredict-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/terabase-energy-plantpredict-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/terabase-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/terabase-energy/a2a/terabase-energy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/terabase-energy-a2a.yml
- group: commercial
  href: https://artifacts.apis.io/terabase-energy/terms/terabase-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terabase-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terabase-energy/privacy/terabase-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terabase-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terabase-energy/eligibility/terabase-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terabase-energy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/terabase-energy/ai-preferences/terabase-energy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/terabase-energy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/terabase-energy/data-license/terabase-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terabase-energy-data-license.yml
created: '2026-08-05'
description: Terabase Energy builds digital and automation technology for the full lifecycle of utility-scale solar power plants — engineering and energy modeling, robotic field construction, and plant operations. Its software portfolio includes PlantPredict, an industry-standard bankable performance-modeling platform for utility-scale PV that predicts energy yield from early-stage prospecting through operational monitoring; Terrain Pro, a terrain analysis, grading and pile-layout engine for site design; Construct, a construction management platform; and Terafab, an automated field-factory system for solar module installation. PlantPredict exposes its entire modeling engine as a documented REST API (OpenAPI 3.1, OAuth 2.0 client-credentials via AWS Cognito), an official Python SDK, a Postman collection, and a hosted, OAuth-protected Model Context Protocol (MCP) connector for Claude, ChatGPT and Cursor.
finops:
- has_sources: true
  method: derived
  name: Terabase Energy Finops
  primary_unit: account
  service_category: ''
  slug: terabase-energy-finops
  template: false
image: https://www.terabase.energy/wp-content/uploads/cropped-favicon-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.plantpredict.terabase.energy over HTTP.
  name: PlantPredict MCP Connector
  slug: plantpredict-mcp-connector
modified: '2026-08-05'
name: Terabase Energy
nav: Providers
network: true
overview: 'Terabase Energy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including ASHRAE API, Company API, Country API, and 23 more. Tagged areas include Solar, Renewable Energy, Energy Modeling, Utility-Scale Solar, and Simulation.


  The Terabase Energy catalog on APIs.io includes 1 Spectral governance ruleset.


  Terabase Energy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Terabase Energy Plans Pricing
  plan_count: 9
  slug: terabase-energy-plans-pricing
- name: Terabase Energy Price Estimates
  plan_count: 0
  slug: terabase-energy-price-estimates
random_paper: 14
rate_limits:
- limit_count: 0
  name: Terabase Energy Rate Limits
  slug: terabase-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Terabase Energy API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 9
  slug: terabase-energy-rules
scopes:
- name: Terabase Energy Scopes
  scope_count: 2
  slug: terabase-energy-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 13.2
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.7
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 63.7
  provenance:
    conformance: first-party
    contracts:
      callable: 66.7
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/terabase-energy/terabase-energy-2026-08-17T082317.png
security:
- kind: authentication
  name: Terabase Energy Authentication
  slug: terabase-energy-authentication
  summary_line: oauth2/http/apiKey · 4 schemes
- kind: domain-security
  name: Terabase Energy Domain Security
  slug: terabase-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Import a PVsyst project into PlantPredict
  slug: terabase-energy-import-pvsyst-project
  url: https://artifacts.apis.io/terabase-energy/skills/terabase-energy-import-pvsyst-project.md
- name: Import a weather file into the PlantPredict library
  slug: terabase-energy-import-weather
  url: https://artifacts.apis.io/terabase-energy/skills/terabase-energy-import-weather.md
- name: Terabaseenergy
  slug: terabase-energy-plantpredict-agent-skill
  url: https://artifacts.apis.io/terabase-energy/skills/terabase-energy-plantpredict-agent-skill.md
- name: Run a PlantPredict energy prediction
  slug: terabase-energy-run-energy-prediction
  url: https://artifacts.apis.io/terabase-energy/skills/terabase-energy-run-energy-prediction.md
slug: terabase-energy
tags:
- Solar
- Renewable Energy
- Energy Modeling
- Utility-Scale Solar
- Simulation
- Photovoltaics
- Construction Technology
- Geospatial
- Terrain Analysis
- Climate Tech
- MCP
- Energy Storage
- A2A
website: https://www.terabase.energy/
---
