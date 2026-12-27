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
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 1
  name: gridX Agentic Access
  operation_count: 157
  slug: gridx-ai-agentic-access
  summary_line: 157 operations · 78 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Account API from gridX — 7 operation(s) for account.
  name: gridX Account API
  phrasing_intents:
  - id: getAuthenticatedAccount
    intent: Get the logged-in account
    question: Which account is currently logged in?
  - id: updateAuthenticatedAccount
    intent: Update my own account details
    question: How do I change the name or email on my own account?
  - id: listAccounts
    intent: List accounts I can access
    question: Which accounts can I see as the logged-in user?
  - id: createAccount
    intent: Create a child account under my account
    question: How do I create a new child account under my own account?
  - id: getAccount
    intent: Get an account by ID
    question: What are the details of a specific account?
  - id: updateAccount
    intent: Update an account's details
    question: How do I change the name or email on another account?
  - id: deleteAccount
    intent: Delete an account
    question: How do I delete an account?
  - id: listChildAccounts
    intent: List the direct child accounts of an account
    question: Which accounts sit directly under a given account?
  phrasing_ops: 12
  slug: gridx-ai-account-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Appliance API from gridX — 5 operation(s) for appliance.
  name: gridX Appliance API
  phrasing_intents:
  - id: getSystemRawMeasurements
    intent: List an appliance's raw measurements
    question: How do I get raw measurements from an inverter or EV charger over a time interval?
  - id: getSystemCombinedMeasurements
    intent: List combined raw and EMS measurements
    question: Can I get raw appliance measurements and energy management measurements together in one call?
  - id: getSystemEnergyManagementMeasurements
    intent: List an appliance's energy management measurements
    question: How do I read the energy management system's measurements for an appliance?
  - id: listGatewayAppliances
    intent: List appliances on a gateway
    question: Which appliances are connected to a gateway?
  - id: getGatewayAppliance
    intent: Get an appliance's details
    question: What type and settings does a specific appliance have?
  - id: updateGatewayAppliance
    intent: Update an appliance's settings
    question: How do I rename an appliance or change its room?
  - id: deleteGatewayAppliance
    intent: Delete an appliance
    question: How do I remove an appliance from a gateway?
  phrasing_ops: 7
  slug: gridx-ai-appliance-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Asset API from gridX — 2 operation(s) for asset.
  name: gridX Asset API
  phrasing_intents:
  - id: listSystemAsset
    intent: List assets on a system
    question: Which solar panels and inverters are on a given energy system?
  - id: getSystemAsset
    intent: Get one asset on a system
    question: What type and status is a specific asset on my system?
  - id: updateSystemAsset
    intent: Update an asset on a system
    question: Can I change the type of an existing asset on a system?
  - id: deleteSystemAsset
    intent: Delete an asset from a system
    question: How do I remove a decommissioned inverter from a system?
  phrasing_ops: 4
  slug: gridx-ai-asset-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Cluster API from gridX — 1 operation(s) for cluster.
  name: gridX Cluster API
  phrasing_intents:
  - id: getLatestCurtailmentClusterLiveMeasurement
    intent: Get a curtailment cluster's latest measurement
    question: What is the most recent aggregated measurement for a curtailment cluster?
  phrasing_ops: 1
  slug: gridx-ai-cluster-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Customer API from gridX — 3 operation(s) for customer.
  name: gridX Customer API
  phrasing_intents:
  - id: listCustomers
    intent: List all customers
    question: Which customers are in my gridX account?
  - id: getCustomer
    intent: Get one customer
    question: How do I look up a single customer by ID?
  - id: updateCustomer
    intent: Edit a customer
    question: How do I change a customer's name or email?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from my account?
  - id: listUsersOfCustomer
    intent: List users of a customer
    question: Who are the users of a given customer?
  phrasing_ops: 5
  slug: gridx-ai-customer-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: API that is being evaluated, may change on short notice.
  name: gridX Draft API
  phrasing_intents:
  - id: findAssetInAccount
    intent: Find an asset in my account
    question: How do I find an EV charging station in my account by EVSE ID?
  phrasing_ops: 1
  slug: gridx-ai-draft-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: Manages the Time of Use implementation for eMobility.
  name: gridX Emobility Time Of Use API
  phrasing_intents:
  - id: getEmobilityTimeOfUseSettings
    intent: Get a system's eMobility time-of-use settings
    question: What time-of-use settings are configured for an EV charging system?
  - id: postEmobilityTimeOfUseSettings
    intent: Set eMobility time-of-use settings
    question: How do I turn on time-of-use charging for an EV system?
  - id: patchEmobilityTimeOfUseSettings
    intent: Update a system's eMobility time-of-use settings
    question: Can I switch off time-of-use charging for a system without deleting the settings?
  - id: deleteEmobilityTimeOfUseSettings
    intent: Delete a system's eMobility time-of-use settings
    question: Can I remove the time-of-use settings from an EV system?
  phrasing_ops: 4
  slug: gridx-ai-emobility-time-of-use-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The EV Charging Schedule API from gridX — 1 operation(s) for ev charging schedule.
  name: gridX EV Charging Schedule API
  phrasing_intents:
  - id: listSystemEVChargingSchedules
    intent: List a system's EV charging schedules
    question: Which EV charging schedules are active on a system right now?
  - id: createSystemEVChargingSchedule
    intent: Create an EV charging schedule
    question: How do I schedule EV charging for a system?
  phrasing_ops: 2
  slug: gridx-ai-ev-charging-schedule-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The EV Configuration API from gridX — 1 operation(s) for ev configuration.
  name: gridX EV Configuration API
  phrasing_intents:
  - id: getGatewayApplianceEVConfiguration
    intent: Get an EV charging station's configuration
    question: What are the charging settings of an EV station?
  - id: createGatewayApplianceEVConfiguration
    intent: Create an EV charging station configuration
    question: How do I set up charging settings for an EV station?
  - id: updateGatewayApplianceEVConfiguration
    intent: Update an EV charging station configuration
    question: Can I change the charging settings of an EV station?
  - id: deleteGatewayApplianceEVConfiguration
    intent: Delete an EV charging station configuration
    question: Can I remove the EV charging station settings?
  phrasing_ops: 4
  slug: gridx-ai-ev-configuration-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The EV Profile API from gridX — 2 operation(s) for ev profile.
  name: gridX EV Profile API
  phrasing_intents:
  - id: listSystemEVProfiles
    intent: List EV profiles for a system
    question: Which EV profiles are available for a charging system?
  - id: createSystemEVProfile
    intent: Create an EV charging profile for a system
    question: How do I set up a charging profile for an electric vehicle on a storage system?
  - id: getSystemEVProfile
    intent: Get an EV profile
    question: What battery capacity and consumption does a specific EV profile have?
  - id: updateSystemEVProfile
    intent: Update an EV profile
    question: Can I change the color or manufacturer of an EV profile?
  - id: deleteSystemEVProfile
    intent: Delete an EV profile
    question: How do I remove an electric vehicle profile from a system?
  phrasing_ops: 5
  slug: gridx-ai-ev-profile-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: Manages temporary priority per EV supply equipment / charging station.
  name: gridX Evcs User Prioritization API
  phrasing_intents:
  - id: getPriorities
    intent: List EV charging session priorities
    question: What priority does each EV charging session have on my system?
  - id: resetAllUserPriorities
    intent: Reset all EV charging session priorities
    question: How do I clear every charging session priority on a system?
  - id: putUserPriority
    intent: Set a temporary priority for an EVSE
    question: How do I temporarily boost one EV charging session's priority?
  phrasing_ops: 3
  slug: gridx-ai-evcs-user-prioritization-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Export Power Limit API from gridX — 1 operation(s) for export power limit.
  name: gridX Export Power Limit API
  phrasing_intents:
  - id: getSystemGatewayExportPowerLimit
    intent: Get a gateway's export power limit
    question: What is the maximum power my gateway is allowed to export?
  - id: setSystemGatewayExportPowerLimit
    intent: Set a gateway's export power limit
    question: How do I cap how much power my gateway exports?
  - id: deleteSystemGatewayExportPowerLimit
    intent: Remove a gateway's export power limit
    question: How do I remove the export cap on a gateway?
  phrasing_ops: 3
  slug: gridx-ai-export-power-limit-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Gateway API from gridX — 4 operation(s) for gateway.
  name: gridX Gateway API
  phrasing_intents:
  - id: listGateways
    intent: List gateways
    question: Which gateways can I access?
  - id: getGateway
    intent: Get a gateway's details
    question: What are the details of one gateway?
  - id: deleteGateway
    intent: Delete a gateway
    question: How do I delete a gateway?
  - id: getGatewayFirmware
    intent: Get a gateway's firmware
    question: Which firmware is a gateway running?
  - id: createSystemGateway
    intent: Register a gateway to a system
    question: How do I register a new gateway to a system?
  phrasing_ops: 5
  slug: gridx-ai-gateway-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Health Checks API from gridX — 1 operation(s) for health checks.
  name: gridX Health Checks API
  phrasing_intents:
  - id: runHealthChecks
    intent: Run health checks on systems
    question: How do I run a set of health checks on my energy systems?
  - id: listHealthChecks
    intent: List available health checks
    question: Which health checks can I run on my energy systems?
  phrasing_ops: 2
  slug: gridx-ai-health-checks-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Import Power Limit API from gridX — 2 operation(s) for import power limit.
  name: gridX Import Power Limit API
  phrasing_intents:
  - id: getSystemGatewayImportPowerLimit
    intent: Get a gateway's import power limit
    question: What is the maximum power a gateway is allowed to import?
  - id: setSystemGatewayImportPowerLimit
    intent: Set a gateway's import power limit
    question: How do I cap how much power a gateway can import?
  - id: deleteSystemGatewayImportPowerLimit
    intent: Remove a gateway's import power limit
    question: How do I remove the import power limit on a gateway?
  - id: getSystemImportPowerLimitSchedule
    intent: Get the system's import power limit schedule
    question: What import power limits apply at different times of day?
  - id: createSystemImportPowerLimitScheduleToU
    intent: Create a time-of-use import power limit schedule
    question: How do I set a different import power limit for each time of day?
  - id: updateSystemImportPowerLimitSchedule
    intent: Replace a system's import power limit schedule
    question: How do I change the existing import power limit schedule?
  - id: deleteSystemImportPowerLimitSchedule
    intent: Delete the system's import power limit schedule
    question: How do I remove the time-of-use import power limit schedule?
  phrasing_ops: 7
  slug: gridx-ai-import-power-limit-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Intent API from gridX — 2 operation(s) for intent.
  name: gridX Intent API
  phrasing_intents:
  - id: getAssetIntentCurrent
    intent: Get an asset's current intent and modifiers
    question: What intent is my asset currently reporting?
  - id: getAssetIntentHistory
    intent: Get an asset's intent and modifier history
    question: When did an asset's intent change over a time range?
  phrasing_ops: 2
  slug: gridx-ai-intent-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Job API from gridX — 3 operation(s) for job.
  name: gridX Job API
  phrasing_intents:
  - id: listGatewayJobs
    intent: List a gateway's jobs
    question: Which jobs are queued or finished on a gateway?
  - id: createJob
    intent: Create a job on a gateway
    question: How do I trigger a scan or reset on a gateway?
  - id: createGatewayJob
    intent: Create a job of a given type (deprecated)
    question: Is there an older endpoint that takes the job type in the path?
  - id: getGatewayJob
    intent: Get a gateway job
    question: What is the status of a specific job on a gateway?
  - id: cancelGatewayJob
    intent: Cancel a gateway job
    question: How do I cancel a job that is still running on a gateway?
  phrasing_ops: 5
  slug: gridx-ai-job-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The KPIs API from gridX — 1 operation(s) for kpis.
  name: gridX KPIs API
  phrasing_intents:
  - id: getCostsKpiForSystem
    intent: Get a system's historical costs KPI
    question: How has a system's energy cost trended over a custom period?
  phrasing_ops: 1
  slug: gridx-ai-kpis-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Market Prices API from gridX — 1 operation(s) for market prices.
  name: gridX Market Prices API
  phrasing_intents:
  - id: listMarketPrices
    intent: Get energy market prices for an interval
    question: What were the energy market prices for the last two days?
  phrasing_ops: 1
  slug: gridx-ai-market-prices-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Measurements API from gridX — 1 operation(s) for measurements.
  name: gridX Measurements API
  phrasing_intents:
  - id: getAssetMeasurements
    intent: List an asset's measurements over time
    question: How do I get an asset's energy measurements for a period?
  phrasing_ops: 1
  slug: gridx-ai-measurements-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Power Limit Schedule API from gridX — 3 operation(s) for power limit schedule.
  name: gridX Power Limit Schedule API
  phrasing_intents:
  - id: listSystemPowerLimitSchedules
    intent: List a system's power limit schedules
    question: What power limit schedules are set on my energy system?
  - id: createSystemPowerLimitSchedule
    intent: Create a power limit schedule
    question: How do I set a new power limit schedule on a system?
  - id: getSystemPowerLimitSchedule
    intent: Get a power limit schedule
    question: What are the details of one power limit schedule?
  - id: updateSystemPowerLimitSchedule
    intent: Update a power limit schedule
    question: Can I change an existing power limit schedule?
  - id: deleteSystemPowerLimitSchedule
    intent: Delete a power limit schedule
    question: How do I remove a power limit schedule?
  - id: listSystemPowerLimitScheduleIntervals
    intent: List scheduled power limit intervals
    question: Which power limit intervals apply to my system over a time range?
  phrasing_ops: 6
  slug: gridx-ai-power-limit-schedule-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Product Functionality API from gridX — 2 operation(s) for product functionality.
  name: gridX Product Functionality API
  phrasing_intents:
  - id: listProductFunctionalities
    intent: List product functionalities
    question: Which product functionalities are available for my energy applications?
  - id: getProductFunctionality
    intent: Get one product functionality
    question: What does a single product functionality include?
  phrasing_ops: 2
  slug: gridx-ai-product-functionality-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Product Option API from gridX — 1 operation(s) for product option.
  name: gridX Product Option API
  phrasing_intents:
  - id: listAccountProductOptions
    intent: List product options for an account
    question: Which product options has my account created?
  phrasing_ops: 1
  slug: gridx-ai-product-option-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Scan API from gridX — 1 operation(s) for scan.
  name: gridX Scan API
  phrasing_intents:
  - id: listGatewayScans
    intent: List a gateway's scans over a time interval
    question: What scans has a gateway run in a given time period?
  phrasing_ops: 1
  slug: gridx-ai-scan-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Scan Configuration API from gridX — 1 operation(s) for scan configuration.
  name: gridX Scan Configuration API
  phrasing_intents:
  - id: getScanConfiguration
    intent: Get an account's scan configuration
    question: Which scanners are configured for my account?
  - id: createScanConfiguration
    intent: Create a scan configuration for an account
    question: How do I set up a new scan configuration for an account?
  - id: updateScanConfiguration
    intent: Update an account's scan configuration
    question: How do I change which scanners are in an account's configuration?
  - id: deleteScanConfiguration
    intent: Delete an account's scan configuration
    question: Can I remove the scan configuration from an account?
  phrasing_ops: 4
  slug: gridx-ai-scan-configuration-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Star API from gridX — 4 operation(s) for star.
  name: gridX Star API
  phrasing_intents:
  - id: listStarredAccounts
    intent: List accounts I've starred
    question: Which accounts have I marked as favorites?
  - id: starAccount
    intent: Star an account as a favorite
    question: How do I mark an account as a favorite?
  - id: unstarAccount
    intent: Unstar an account
    question: How do I remove an account from my favorites?
  - id: listStarredSystems
    intent: List systems I've starred
    question: Which energy systems have I starred?
  - id: starSystem
    intent: Star a system as a favorite
    question: How do I star a system so it shows up in my favorites?
  - id: unstarSystem
    intent: Unstar a system
    question: How do I remove a system from my favorites?
  phrasing_ops: 6
  slug: gridx-ai-star-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The System API from gridX — 6 operation(s) for system.
  name: gridX System API
  phrasing_intents:
  - id: getSystemLiveMeasurements
    intent: Get a system's latest aggregated measurement
    question: What is the most recent aggregated measurement for my energy system?
  - id: getSystemHistoricalMeasurements
    intent: List a system's historical measurements
    question: How has my energy system performed over a time period?
  - id: listAccountSystems
    intent: List the systems assigned to an account
    question: Which energy systems are assigned to a given account?
  - id: assignSystemToAccount
    intent: Assign systems to an account
    question: How do I give an account access to a set of energy systems?
  - id: unassignSystemFromAccount
    intent: Unassign systems from an account
    question: How do I revoke an account's access to energy systems?
  - id: listSystems
    intent: List systems accessible to the user
    question: Which energy systems can the authenticated user see?
  - id: createSystem
    intent: Create an energy system
    question: How do I create a new energy system?
  - id: getSystemsList
    intent: List systems with the list endpoint
    question: Is there a list endpoint that returns all systems I can access?
  phrasing_ops: 11
  slug: gridx-ai-system-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Tag API from gridX — 2 operation(s) for tag.
  name: gridX Tag API
  phrasing_intents:
  - id: setSystemTags
    intent: Replace all tags on a system
    question: How do I overwrite every tag on an energy system at once?
  - id: partialSetSystemTags
    intent: Update or create tags on a system
    question: Can I add a new tag to an energy system without touching the others?
  - id: listSystemTags
    intent: List tags on an energy system
    question: What tags are attached to a specific energy system?
  - id: setSystemTag
    intent: Create or update one tag on a system
    question: How do I set the value of a single tag on an energy system?
  - id: deleteSystemTag
    intent: Delete a tag from a system
    question: How do I remove a tag from an energy system?
  phrasing_ops: 5
  slug: gridx-ai-tag-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The TariffV2 API from gridX — 3 operation(s) for tariffv2.
  name: gridX Tariff V2 API
  phrasing_intents:
  - id: getSystemTariff
    intent: Get a system's tariff v2
    question: What tariff settings does a solar system currently use?
  - id: setSystemTariff
    intent: Set a system's tariff v2
    question: How do I set the tariff v2 on a system for the first time?
  - id: updateSystemTariff
    intent: Update a system's tariff v2
    question: Can I change the tariff settings of a system that already has one?
  - id: deleteSystemTariff
    intent: Remove a system's tariff
    question: How do I clear the tariff from a system?
  - id: listSystemTariffPrices
    intent: Get a system's end-price tariff
    question: What are the end prices a customer would be billed for on a system?
  - id: setSystemTariffPrices
    intent: Set a system's external tariff prices
    question: How do I upload my own end prices for a system?
  - id: listSystemGridFees
    intent: Get a system's grid fees
    question: What grid fees apply to a system with a dynamic tariff?
  phrasing_ops: 7
  slug: gridx-ai-tariffv2-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The TimeOfUse API from gridX — 9 operation(s) for timeofuse.
  name: gridX Time Of Use API
  phrasing_intents:
  - id: getSystemTimeOfUseDecisions
    intent: Get a system's ToU optimization decisions
    question: What decisions did the ToU optimizer make for my system over a time interval?
  - id: getSystemTimeOfUseSettings
    intent: Get a system's ToU optimization settings
    question: What ToU settings are currently enabled for my system?
  - id: setSystemTimeOfUseSettings
    intent: Replace a system's ToU settings
    question: How do I overwrite all ToU settings on a system at once?
  - id: updateSystemTimeOfUseSettings
    intent: Update a system's ToU settings
    question: Can I turn on ToU optimization for a system without replacing its settings?
  - id: listSystemTimeOfUseForecasts
    intent: Get ToU forecasts for a system's grid connection
    question: What does the ToU optimizer forecast for my system's grid connection over a time window?
  - id: getSystemTimeOfUseForecastLastUpdated
    intent: Get when ToU forecasts were last updated
    question: When were the ToU forecasts for my system last updated?
  - id: getSystemTimeOfUseForecastPv
    intent: Get a system's PV export forecast
    question: What does the ToU optimizer forecast for my system's solar generation?
  - id: listHistoricalSystemTimeOfUseStatus
    intent: Get historical ToU service status
    question: Was the ToU service running for my system over a past time interval?
  phrasing_ops: 11
  slug: gridx-ai-timeofuse-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Token API from gridX — 5 operation(s) for token.
  name: gridX Token API
  phrasing_intents:
  - id: listOrganizationalApiTokens
    intent: List organizational API tokens
    question: Which API tokens does my organization have?
  - id: createOrganizationalApiToken
    intent: Create an organizational API token
    question: How do I create a token for a custom application?
  - id: getOrganizationalApiToken
    intent: Get an organizational API token
    question: What are the details of one organizational token?
  - id: updateOrganizationalApiToken
    intent: Partially update an organizational token
    question: Can I rename an organizational API token?
  - id: deleteOrganizationalApiToken
    intent: Delete an organizational API token
    question: How do I revoke an organizational token?
  - id: rotateOrganizationalApiToken
    intent: Rotate an organizational API token
    question: How do I rotate an organizational token so it keeps the same permissions?
  - id: listAuthenticatedUserTokens
    intent: List my user API tokens
    question: Which API tokens do I have as a user?
  - id: createUserToken
    intent: Create a personal API token
    question: How do I create a personal API token that expires?
  phrasing_ops: 11
  slug: gridx-ai-token-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The User API from gridX — 4 operation(s) for user.
  name: gridX User API
  phrasing_intents:
  - id: getAuthenticatedUser
    intent: Get the signed-in user
    question: Who am I logged in as?
  - id: updateAuthenticatedUser
    intent: Update my own user profile
    question: How do I change my own email or password?
  - id: listAuthenticatedUserLogins
    intent: List my login history
    question: When did I last sign in?
  - id: listUsersForAccount
    intent: List users in an account
    question: Which users belong to my account?
  - id: createUserForAccount
    intent: Add a user to an account
    question: How do I invite a new user to my account?
  - id: getUserForAccount
    intent: Get a user in an account
    question: What are the details of a specific user in my account?
  - id: deleteUser
    intent: Delete a user from an account
    question: How do I remove a user from my account?
  - id: updateAccountUser
    intent: Update a user in an account
    question: How do I change another user's email or password?
  phrasing_ops: 8
  slug: gridx-ai-user-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Users API from gridX — 1 operation(s) for users.
  name: gridX Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user by ID
    question: How do I look up a user's details from their user ID?
  phrasing_ops: 1
  slug: gridx-ai-users-api
- baseURL: https://api.gridx.de
  baseurl_source: declared
  description: The Webhook API from gridX — 4 operation(s) for webhook.
  name: gridX Webhook API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for my account?
  - id: createWebhookSubscription
    intent: Create a webhook subscription
    question: How do I get events from my account sent to a URL?
  - id: getWebhookSubscription
    intent: Get a webhook subscription
    question: What URL and event types does a specific webhook subscription use?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription from receiving events permanently?
  - id: updateWebhookSubscription
    intent: Update a webhook subscription
    question: Can I change the URL a webhook subscription sends to?
  - id: pingWebhookSubscription
    intent: Send a ping to a webhook subscription
    question: Can I test that my webhook subscription's URL is reachable?
  - id: rotateWebhookSubscriptionSecret
    intent: Rotate a webhook subscription's HMAC secret
    question: How do I rotate a webhook subscription's HMAC secret?
  - id: updateWebhookSubscriptionSecret
    intent: Set a webhook subscription's HMAC secret
    question: Can I replace a webhook subscription's HMAC secret with my own?
  phrasing_ops: 8
  slug: gridx-ai-webhook-api
artifact_total: 49
asyncapis:
- description: ''
  name: Gridx Ai Webhooks
  slug: gridx-ai-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/gridx-ai/well-known/gridx-ai-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gridx-ai-status-security.txt
- group: other
  href: https://artifacts.apis.io/gridx-ai/capabilities/gridx-ai-capability-edges.yml
  title: gridX Business Capability Map
  type: CapabilityMap
  url: capabilities/gridx-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gridx-ai/agentic-access/gridx-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gridx-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gridx-ai/rules/gridx-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gridx-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gridx-ai/rules/gridx-ai-api-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gridx-ai-api-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gridx-ai/json-ld/gridx-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gridx-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gridx-ai/vocabulary/gridx-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gridx-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gridx-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gridx-ai/asyncapi/gridx-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gridx-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gridx-ai/data-model/gridx-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gridx-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gridx-ai/changelog/gridx-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gridx-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/gridx-ai/conventions/gridx-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gridx-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://security.gridx.ai/?itemUid=e7fc67f3-bf2e-41ea-9c2e-858120482222
- group: operate
  title: ''
  type: Deprecation
  url: https://community.developer.gridx.de/t/update-api-stability-levels/585
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gridx.de/
- group: design
  href: https://artifacts.apis.io/gridx-ai/lifecycle/gridx-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gridx-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gridx-ai/errors/gridx-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gridx-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gridx-ai/conformance/gridx-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gridx-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/gridx-ai/overlays/gridx-ai-gridx-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gridx-ai-gridx-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gridx-ai/llms/gridx-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridx-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/gridx-ai/well-known/gridx-ai-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gridx-ai-support-security.txt
- group: auth
  href: https://artifacts.apis.io/gridx-ai/well-known/gridx-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gridx-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/gridx-ai/well-known/gridx-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gridx-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gridx-ai/hosts/gridx-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridx-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gridx-ai/vendors/gridx-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gridx-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gridx-ai/authentication/gridx-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gridx-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gridx-ai/security/gridx-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gridx-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gridx-ai/security/gridx-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridx-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gridx.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://community.developer.gridx.de/
- group: docs
  title: ''
  type: Documentation
  url: https://community.developer.gridx.de/t/gridx-api-documentation/213
- group: start
  title: ''
  type: GettingStarted
  url: https://community.developer.gridx.de/c/getting-started/16
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.developer.gridx.de/t/gridx-api-changelog/324
- group: operate
  title: ''
  type: Forum
  url: https://community.developer.gridx.de/
- group: operate
  title: ''
  type: Support
  url: https://support.gridx.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://www.gridx.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.gridx.ai/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grid-x
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gridx.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gridx.ai/privacy-notice
- group: company
  title: ''
  type: Careers
  url: https://www.gridx.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.gridx.ai/contact/demo
- group: company
  title: ''
  type: About
  url: https://www.gridx.ai/about
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/grid-x/api/blob/53b0e020cbab3807cb17a77d611023900d964628/style/spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/gridx-ai/terms/gridx-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gridx-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gridx-ai/privacy/gridx-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gridx-ai-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/gridx-ai/deprecation/gridx-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/gridx-ai-deprecation-policy.yml
created: '2026-10-09'
description: 'gridX (gridX GmbH, Aachen, Germany) provides XENON, a white-label connectivity and flexibility platform for distributed energy resources. It covers home energy management systems (HEMS) and EV charging infrastructure: connecting PV, batteries, heat pumps and AC/DC chargers via the gridBox gateway or cloud connectivity, controlling and optimizing energy flows with dynamic tariffs, peak shaving and dynamic load management, and aggregating asset flexibility for energy-market trading. The gridX API exposes live and historic system and asset data and webhooks, documented in its developer community.'
image: https://cdn.prod.website-files.com/65b3e159d25a6097b6ca5812/6a350d3fca34a7520d4ed3a5_OG%20Image%20Front%20Page.png
jsonld:
- class_count: 120
  name: Gridx Ai Context
  property_count: 376
  slug: gridx-ai-context
layout: provider
modified: '2026-10-09'
name: gridX
nav: Providers
network: true
overview: 'gridX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account API, Appliance API, Asset API, and 31 more. Tagged areas include Company, Energy, Energy Management, EV Charging, and Distributed Energy Resources.


  The gridX catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  gridX''s developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, and 41 more developer resources.'
plans:
- name: gridX Plans Pricing
  plan_count: 0
  slug: gridx-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: gridX Rate Limits
  slug: gridx-ai-rate-limits
rules:
- authorship: provider
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: gridX — api rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 3
    info: 0
    warn: 5
  slug: gridx-ai-api-spectral-rules
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: gridX API Rules
  rule_count: 78
  severity_counts:
    error: 60
    hint: 0
    info: 6
    warn: 12
  slug: gridx-ai-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 13.2
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.35
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 50.6
    discoverability: 85.7
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 56.4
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
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/gridx-ai/gridx-ai-2026-10-11T105027.png
security:
- kind: authentication
  name: gridX Authentication
  slug: gridx-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: gridX Domain Security
  slug: gridx-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: gridX Vulnerability Disclosure
  slug: gridx-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: gridx-ai-configure-dynamic-tariff
  slug: gridx-ai-configure-dynamic-tariff
  url: https://artifacts.apis.io/gridx-ai/skills/gridx-ai-configure-dynamic-tariff.md
- name: gridx-ai-limit-grid-power
  slug: gridx-ai-limit-grid-power
  url: https://artifacts.apis.io/gridx-ai/skills/gridx-ai-limit-grid-power.md
- name: gridx-ai-manage-ev-charging
  slug: gridx-ai-manage-ev-charging
  url: https://artifacts.apis.io/gridx-ai/skills/gridx-ai-manage-ev-charging.md
- name: gridx-ai-monitor-system-energy
  slug: gridx-ai-monitor-system-energy
  url: https://artifacts.apis.io/gridx-ai/skills/gridx-ai-monitor-system-energy.md
- name: gridx-ai-subscribe-webhooks
  slug: gridx-ai-subscribe-webhooks
  url: https://artifacts.apis.io/gridx-ai/skills/gridx-ai-subscribe-webhooks.md
slug: gridx-ai
tags:
- Company
- Energy
- Energy Management
- EV Charging
- Distributed Energy Resources
- Flexibility
- IoT
- Webhook
website: https://www.gridx.ai/
---
