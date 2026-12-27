---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 7
  name: Enphase Energy Agentic Access
  operation_count: 162
  slug: enphase-agentic-access
  summary_line: 162 operations · 39 acting · 7 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Activations API from Enphase Energy — 5 operation(s) for activations.
  name: Enphase Energy Activations API
  phrasing_intents:
  - id: getApiV4ActivationsByActivationIdBatteryMode
    intent: Get a system's battery charge/discharge settings
    question: How do I see the charge and discharge settings on a battery system?
  - id: putApiV4ActivationsByActivationIdBatteryMode
    intent: Set a system's battery charge/discharge settings
    question: How do I allow or disallow battery charging and discharging on a system?
  - id: getApiV4PartnerActivations
    intent: List partner activations
    question: Which solar systems has my installer company activated?
  - id: postApiV4PartnerActivations
    intent: Create a new activation
    question: How do I create a new solar system activation?
  - id: getApiV4PartnerActivationsByActivationId
    intent: Get a partner activation
    question: What are the details of one activation?
  - id: putApiV4PartnerActivationsByActivationId
    intent: Update a partner activation
    question: How do I change the installer or owner on an activation?
  - id: deleteApiV4PartnerActivationsByActivationId
    intent: Delete a partner activation
    question: Can I delete an activation that still has devices on it?
  - id: postApiV4ActivationsByActivationIdUsersByUserId
    intent: Grant a user access to an activation
    question: How do I let a homeowner view a system I activated?
  phrasing_ops: 11
  slug: enphase-activations-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: Applications API
  name: Enphase Energy Applications API
  phrasing_intents:
  - id: getApplicationBySiteId
    intent: Get one program application
    question: What is the status of the application for a given site?
  - id: updateApplication
    intent: Resubmit a rejected application
    question: How do I fix a rejected application and reapply?
  - id: withdrawApplication
    intent: Withdraw an application before approval
    question: Can I pull an application out of a program before it is approved?
  - id: getApplications
    intent: List a program's applications
    question: Which sites have applied to a program?
  - id: createApplication
    intent: Apply a site to a program
    question: How do I enroll a site in a program?
  phrasing_ops: 5
  slug: enphase-applications-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Arrays API from Enphase Energy — 1 operation(s) for arrays.
  name: Enphase Energy Arrays API
  phrasing_intents:
  - id: getApiV4PartnerSystemsBySystemIdArrays
    intent: Get the arrays in a system
    question: What arrays are installed in a given system?
  phrasing_ops: 1
  slug: enphase-arrays-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: Auth Controller
  name: Enphase Energy Auth API
  phrasing_intents:
  - id: getToken
    intent: Get an OAuth 2.0 access token
    question: How do I get an access token for the Enphase API?
  phrasing_ops: 1
  slug: enphase-auth-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Companies API from Enphase Energy — 4 operation(s) for companies.
  name: Enphase Energy Companies API
  phrasing_intents:
  - id: getApiV4CompaniesByCompanyIdUsers
    intent: List users in a company
    question: Who are the users in a particular company?
  - id: postApiV4CompaniesByCompanyIdUsers
    intent: Create a company user
    question: How do I add a new user to a company?
  - id: putApiV4CompaniesByCompanyIdUsersByUserId
    intent: Update a company user
    question: Can I change a user's phone number in a company?
  - id: getApiV4CompaniesSelfBranches
    intent: List my company and its branches
    question: Which branches does my company have?
  - id: getApiV4CompaniesSelfAuthorizedSubcontractors
    intent: List my company's authorized subcontractors
    question: Which subcontractors are authorized under my company?
  phrasing_ops: 5
  slug: enphase-companies-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Device Level Monitoring API from Enphase Energy — 7 operation(s) for device level monitoring.
  name: Enphase Energy Device Level Monitoring API
  phrasing_intents:
  - id: getApiV4SystemsBySystemIdDevicesMicrosTelemetry
    intent: Get micro-inverter telemetry for a system
    question: How much energy have all the micro-inverters in my system produced?
  - id: getApiV4SystemsBySystemIdDevicesMicrosBySerialNoTelemetry
    intent: Get telemetry for a single microinverter
    question: What energy output did a single microinverter report over a chosen time?
  - id: getApiV4SystemsBySystemIdDevicesEnchargesBySerialNoTelemetry
    intent: Get telemetry for a single Encharge
    question: What is the state-of-charge of a single Encharge battery?
  - id: getApiV4SystemsBySystemIdBySerialNoEvseLifetime
    intent: Get daily EVSE charger lifetime data
    question: How many days has my EVSE charger been in use?
  - id: getApiV4SystemsBySystemIdHpLifetime
    intent: Get daily heat pump lifetime data
    question: How many days has my heat pump been running?
  - id: getApiV4SystemsBySystemIdBySerialNoEvseTelemetry
    intent: Get EV charger telemetry at regular intervals
    question: What is my EV charger doing over the course of a day, interval by interval?
  - id: getApiV4SystemsBySystemIdHpTelemetry
    intent: Get heat pump energy consumption intervals
    question: How much energy has my heat pump consumed at regular intervals?
  phrasing_ops: 7
  slug: enphase-device-level-monitoring-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Estimate API from Enphase Energy — 1 operation(s) for estimate.
  name: Enphase Energy Estimate API
  phrasing_intents:
  - id: getApiV4ActivationsByActivationIdEstimate
    intent: Get a system's production estimate
    question: What is the estimated monthly production of a solar system?
  - id: putApiV4ActivationsByActivationIdEstimate
    intent: Update a system's production estimate
    question: How do I set the annual degradation factor for a system's estimate?
  phrasing_ops: 2
  slug: enphase-estimate-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The EV Charger Control API from Enphase Energy — 2 operation(s) for ev charger control.
  name: Enphase Energy EV Charger Control API
  phrasing_intents:
  - id: startCharging
    intent: Start charging an EV charger
    question: How do I start charging an EV charger through the API?
  - id: stopCharging
    intent: Stop charging an EV charger
    question: How do I stop an electric vehicle charger from charging right away?
  phrasing_ops: 2
  slug: enphase-ev-charger-control-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The EV Charger Monitoring API from Enphase Energy — 6 operation(s) for ev charger monitoring.
  name: Enphase Energy EV Charger Monitoring API
  phrasing_intents:
  - id: fetchChargersSummary
    intent: List active EV chargers on a system
    question: Which EV chargers are active on my Enphase energy system?
  - id: fetchEvents
    intent: List events for EV chargers
    question: What events have happened on my EV chargers recently?
  - id: fetchChargerSessionHistory
    intent: Get session history for one EV charger
    question: How do I see past charging sessions for a single EV charger?
  - id: fetchSchedules
    intent: Get EV charger schedules
    question: What charging schedules are set on my EV charger?
  - id: fetchDailyEnergyConsumptionData
    intent: Get daily EV charger energy data
    question: How much energy has my EV charger used each day?
  - id: fetchEnergyConsumptionData
    intent: Get interval EV charger energy telemetry
    question: Can I get EV charger energy data at a finer granularity than daily?
  phrasing_ops: 6
  slug: enphase-ev-charger-monitoring-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: Events API
  name: Enphase Energy Events API
  phrasing_intents:
  - id: getEventDetails
    intent: Get details of a VPP event (v1)
    question: What status and command delivery status does a v1 VPP event have?
  - id: updateEvent
    intent: Change a VPP event's target SOC or rate (v1)
    question: Can I change the target SOC or charge rate of a v1 VPP event?
  - id: cancelEvent
    intent: Cancel or end a VPP event (v1)
    question: Can I cancel a scheduled v1 VPP event or end an ongoing one?
  - id: optOutOptInEvent
    intent: Opt a site out of a VPP event (v1)
    question: Can I opt a site out of a scheduled v1 VPP event?
  - id: getEvents
    intent: List v2 VPP events in a program
    question: Which events are scheduled in a v2 VPP program?
  - id: createEvent
    intent: Create a v2 VPP event
    question: Can I create a v2 VPP event that curtails PV or charges a battery?
  - id: getEvents_1
    intent: List v1 VPP events in a program
    question: What events exist in a v1 VPP program?
  - id: createEvent_1
    intent: Create a v1 VPP event
    question: Can I create a v1 VPP event that charges a battery at a set SOC?
  phrasing_ops: 10
  slug: enphase-events-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: Forecast API (Contact us if you are interested in using this endpoint)
  name: Enphase Energy Forecast API
  phrasing_intents:
  - id: getForecast
    intent: Get energy forecasts for a VPP or sites
    question: Can I forecast solar production, consumption and battery energy for a VPP?
  phrasing_ops: 1
  slug: enphase-forecast-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Grid Profiles API from Enphase Energy — 1 operation(s) for grid profiles.
  name: Enphase Energy Grid Profiles API
  phrasing_intents:
  - id: getApiV4PartnerGridProfiles
    intent: List available grid profiles
    question: Which grid profiles can I commission?
  phrasing_ops: 1
  slug: enphase-grid-profiles-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Home Owner API from Enphase Energy — 1 operation(s) for home owner.
  name: Enphase Energy Home Owner API
  phrasing_intents:
  - id: postApiV4Users
    intent: Create a home owner user
    question: How do I add a homeowner to Enlighten?
  phrasing_ops: 1
  slug: enphase-home-owner-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: Manage VPPs API
  name: Enphase Energy Manage VPPs API
  phrasing_intents:
  - id: getVPPByKey
    intent: Get a virtual power plant
    question: How many systems and how much energy does a VPP have?
  - id: updateVPP
    intent: Update a virtual power plant
    question: Can I change which sites are in a VPP by state or zip code?
  - id: deleteVPPByKey
    intent: Delete a virtual power plant
    question: Can I delete a VPP I no longer need?
  - id: getAllVPPByKey
    intent: List a program's virtual power plants
    question: What VPPs exist in my program?
  - id: createVPP
    intent: Create a virtual power plant
    question: Can I group sites by state or zip code into a VPP?
  phrasing_ops: 5
  slug: enphase-manage-vpps-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Meters API from Enphase Energy — 2 operation(s) for meters.
  name: Enphase Energy Meters API
  phrasing_intents:
  - id: getApiV4SystemsBySystemIdMetersBySerialNumber
    intent: Get a meter's details
    question: What are the details of a specific meter in my system?
  - id: postApiV4ActivationsByActivationIdMetersBySerialNumberMeterControl
    intent: Enable or disable a meter
    question: How do I disable a meter so it stops reporting data?
  phrasing_ops: 2
  slug: enphase-meters-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: Programs API
  name: Enphase Energy Programs API
  phrasing_intents:
  - id: getAllPrograms
    intent: List all programs under an account
    question: Which energy programs are available under my account?
  - id: getProgramByKey
    intent: Get a program's details
    question: What are the details of one program?
  phrasing_ops: 2
  slug: enphase-programs-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The PvManufacturers API from Enphase Energy — 1 operation(s) for pvmanufacturers.
  name: Enphase Energy Pv Manufacturers API
  phrasing_intents:
  - id: getApiV4PvManufacturers
    intent: List PV module manufacturers
    question: Which PV module manufacturers does Enlighten know about?
  phrasing_ops: 1
  slug: enphase-pvmanufacturers-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The PvModels API from Enphase Energy — 1 operation(s) for pvmodels.
  name: Enphase Energy Pv Models API
  phrasing_intents:
  - id: getApiV4PvManufacturersByPvManufacturerIdPvModels
    intent: List PV module models for a manufacturer
    question: Which PV module models are available for a given manufacturer?
  phrasing_ops: 1
  slug: enphase-pvmodels-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Site Level Consumption Monitoring API from Enphase Energy — 11 operation(s) for site level consumption monitoring.
  name: Enphase Energy Site Level Consumption Monitoring API
  phrasing_intents:
  - id: getApiV4SystemsBySystemIdConsumptionMeterReadings
    intent: Get the latest consumption meter reading
    question: What did my consumption meter read last?
  - id: getApiV4SystemsBySystemIdStorageMeterReadings
    intent: Get the latest battery storage meter reading
    question: What is the most recent reading of my battery storage meter?
  - id: getApiV4SystemsBySystemIdConsumptionLifetime
    intent: Get daily consumption over a system's lifetime
    question: How much energy has my system consumed each day since it started?
  - id: getApiV4SystemsBySystemIdBatteryLifetime
    intent: Get daily battery charge and discharge
    question: How much energy has my battery bank charged and discharged each day over its lifetime?
  - id: getApiV4SystemsBySystemIdEnergyImportLifetime
    intent: Get daily energy imported over lifetime
    question: How much energy has my system imported from the grid daily since it started?
  - id: getApiV4SystemsBySystemIdEnergyExportLifetime
    intent: Get daily energy exported over lifetime
    question: How much energy has my solar system exported to the grid each day?
  - id: getApiV4SystemsBySystemIdTelemetryBattery
    intent: Get battery telemetry for a system
    question: Can I get battery telemetry for a system at a given granularity?
  - id: getApiV4SystemsBySystemIdTelemetryConsumptionMeter
    intent: Get consumption meter telemetry for a system
    question: Can I get consumption meter telemetry for a system at a given granularity?
  phrasing_ops: 11
  slug: enphase-site-level-consumption-monitoring-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Site Level Production Monitoring API from Enphase Energy — 5 operation(s) for site level production monitoring.
  name: Enphase Energy Site Level Production Monitoring API
  phrasing_intents:
  - id: getApiV4SystemsBySystemIdProductionMeterReadings
    intent: Get production meter readings for a system
    question: What did each production meter on my system read as of a given time?
  - id: getApiV4SystemsBySystemIdRgmStats
    intent: Get revenue-grade meter performance stats
    question: How much energy has my system generated according to its revenue-grade meters?
  - id: getApiV4SystemsBySystemIdEnergyLifetime
    intent: Get daily energy production over a system's lifetime
    question: How much energy has my system produced each day since it started?
  - id: getApiV4SystemsBySystemIdTelemetryProductionMicro
    intent: Get production micro telemetry
    question: Can I get minute-by-minute telemetry for all production microinverters on a system?
  - id: getApiV4SystemsBySystemIdTelemetryProductionMeter
    intent: Get production meter telemetry
    question: Can I get granular telemetry for the production meters on a system?
  phrasing_ops: 5
  slug: enphase-site-level-production-monitoring-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Streaming APIs API from Enphase Energy — 1 operation(s) for streaming apis.
  name: Enphase Energy Streaming APIs API
  phrasing_intents:
  - id: getLiveData
    intent: Get live power and battery data for a site
    question: How do I see real-time solar production, grid import and battery charge for a site?
  phrasing_ops: 1
  slug: enphase-streaming-apis-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: System and Device Configuration API
  name: Enphase Energy System and Device Configuration API
  phrasing_intents:
  - id: stopStream
    intent: Stop the live stream on a site
    question: How do I stop the live stream on a solar site?
  - id: startStream
    intent: Start the live stream on a site
    question: How do I turn on live streaming for a site?
  - id: getSiteSettings
    intent: Get a site's settings
    question: What settings are configured for my solar site?
  - id: updateSiteSettings
    intent: Update a site's settings
    question: How do I change the VPP event reserve state-of-charge setting?
  - id: registerSiteForLiveStream
    intent: Register a site for live streaming
    question: How do I register a solar site for live streaming?
  - id: generateLocalApiToken
    intent: Generate a local API token for an Envoy gateway
    question: How do I generate a local API token for an Envoy gateway?
  - id: resetEvse
    intent: Reset an EV charger's CSMS connection
    question: How do I reset the communication between an EV charger and the CSMS?
  - id: registerEvse
    intent: Register an EV charger with the CSMS
    question: How do I register an EV charger so it can connect to the CSMS?
  phrasing_ops: 10
  slug: enphase-system-and-device-configuration-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The System Configurations API from Enphase Energy — 4 operation(s) for system configurations.
  name: Enphase Energy System Configurations API
  phrasing_intents:
  - id: getApiV4SystemsConfigBySystemIdBatterySettings
    intent: Get a system's battery settings
    question: What battery mode and reserve SOC is my system currently using?
  - id: putApiV4SystemsConfigBySystemIdBatterySettings
    intent: Change a system's battery settings
    question: How do I switch my system to Self-consumption battery mode?
  - id: getApiV4SystemsConfigBySystemIdStormGuard
    intent: Get a system's storm guard settings
    question: Is storm guard enabled on my system?
  - id: putApiV4SystemsConfigBySystemIdStormGuard
    intent: Turn storm guard on or off
    question: How do I enable storm guard so the battery goes to full backup during storms?
  - id: getApiV4SystemsConfigBySystemIdGridStatus
    intent: Get a system's grid status
    question: Is my system currently on the grid or off-grid?
  - id: getApiV4SystemsConfigBySystemIdLoadControl
    intent: Get a system's load control settings
    question: Which loads are controlled by load control on my system?
  - id: putApiV4SystemsConfigBySystemIdLoadControl
    intent: Control a load on a system
    question: How do I schedule a load to turn on during essential hours?
  phrasing_ops: 7
  slug: enphase-system-configurations-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: System Details And Telemetry API
  name: Enphase Energy System Details And Telemetry API
  phrasing_intents:
  - id: getDeviceLevelEVSETelemetry
    intent: Get EVSE charger telemetry
    question: How often does the EVSE charger report telemetry data?
  - id: getDeviceLevelEVSELifeTimeTelemetry
    intent: Get lifetime EVSE charger data
    question: How much has my EVSE charger produced over its lifetime?
  - id: getProductionMicroTelemetry
    intent: Get production micro telemetry
    question: How much energy have the production micro inverters produced?
  - id: getProductionMeterReadings
    intent: Get the last production meter reading
    question: What was the most recent reading of each production meter?
  - id: getProductionMeterTelemetry
    intent: Get production meter telemetry
    question: How much energy has each production meter produced?
  - id: getImportTelemetry
    intent: Get energy imported from the grid
    question: How much energy has my site imported from the grid?
  - id: getExportTelemetry
    intent: Get energy exported to the grid
    question: How much energy has my site exported to the grid?
  - id: getConsumptionMeterReadings
    intent: Get the last consumption meter reading
    question: What was the most recent reading of each consumption meter?
  phrasing_ops: 32
  slug: enphase-system-details-and-telemetry-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The System Details API from Enphase Energy — 12 operation(s) for system details.
  name: Enphase Energy System Details API
  phrasing_intents:
  - id: getApiV4Systems
    intent: List my solar systems
    question: Which solar systems do I have access to?
  - id: postApiV4SystemsSearch
    intent: Search my solar systems
    question: How do I find a solar system by its serial number?
  - id: getApiV4SystemsBySystemId
    intent: Get a solar system
    question: What details are stored for one solar system?
  - id: getApiV4SystemsBySystemIdSummary
    intent: Get a solar system's summary
    question: What was my solar system's energy production on a past date?
  - id: getApiV4SystemsBySystemIdDevices
    intent: List active devices on a system
    question: Which inverters and meters are active on my solar system?
  - id: getApiV4SystemsRetrieveSystemId
    intent: Find a system by envoy serial number
    question: How do I find the system ID for an envoy serial number?
  - id: getApiV4SystemsBySystemIdEvents
    intent: List events on a solar system
    question: What events have been triggered on my solar system?
  - id: getApiV4SystemsBySystemIdAlarms
    intent: List alarms on a solar system
    question: Which alarms are currently open on my solar system?
  phrasing_ops: 12
  slug: enphase-system-details-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Tariff API from Enphase Energy — 1 operation(s) for tariff.
  name: Enphase Energy Tariff API
  phrasing_intents:
  - id: getApiV4SystemsConfigBySystemIdTariff
    intent: Get a system's tariff settings
    question: What tariff settings are configured for a solar system?
  phrasing_ops: 1
  slug: enphase-tariff-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Users API from Enphase Energy — 4 operation(s) for users.
  name: Enphase Energy Users API
  phrasing_intents:
  - id: getApiV4ActivationsByActivationIdUsersByUserId
    intent: Get a user on an activation
    question: How do I look up a user's details on a specific activation?
  - id: putApiV4ActivationsByActivationIdUsersByUserId
    intent: Update a user on an activation
    question: Can I change a user's email or phone on an activation?
  - id: getApiV4UsersSearch
    intent: Find a user by email
    question: How do I find a user's ID from their email address?
  - id: getApiV4PartnerUsersByUserId
    intent: Get a partner user
    question: How do I look up a partner user's details?
  - id: getApiV4PartnerUsersSelf
    intent: Get the logged-in partner user
    question: What are my own partner user details?
  phrasing_ops: 5
  slug: enphase-users-api
- description: The Commissioning API is the installer-facing companion to the Monitoring API. Available to Partner-plan customers (qualifying installers with 10+ installations), it allows activation creation and upd
  name: Enphase Enlighten Commissioning API
  slug: enphase-enlighten-commissioning-api
- description: The Virtual Power Plant (VPP) API allows energy aggregators and utilities to create and manage VPPs that monitor, forecast, and control large fleets of distributed energy resources (DERs) including PV
  name: Enphase VPP API
  slug: enphase-enlighten-vpp-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Device Level Production Monitoring API from Enphase Energy — 1 operation(s) for device level production monitoring.
  name: Enphase Energy Device Level Production Monitoring API
  phrasing_intents:
  - id: getAcbTelemetry
    intent: Get telemetry for one AC breaker
    question: How much energy has one AC breaker produced?
  phrasing_ops: 1
  slug: enphase-device-level-production-monitoring-api
- baseURL: https://api.enphaseenergy.com/api/v4
  baseurl_source: declared
  description: The Systems API from Enphase Energy — 13 operation(s) for systems.
  name: Enphase Energy Systems API
  phrasing_intents:
  - id: EnergyLifetime
    intent: Get lifetime energy production for a system
    question: How much energy has my solar system produced since it was installed?
  - id: Envoys
    intent: List active Envoys on a system
    question: Which Envoys are deployed on my solar system?
  - id: Systems
    intent: List my solar systems
    question: Which solar systems can I access with my user ID?
  - id: Inventory
    intent: List active devices on a system
    question: What inverters and other devices are installed on my system?
  - id: InvertersSummaryByEnvoyOrSite
    intent: Summarize inverter energy by envoy or site
    question: How much energy have the inverters on my system produced?
  - id: MonthlyProduction
    intent: Get monthly production (deprecated)
    question: How much energy did my system produce last month?
  - id: ProductionMeterReadings
    intent: Get production meter readings
    question: What is the most recent production meter reading on my system?
  - id: RgmStats
    intent: Get revenue-grade meter stats
    question: How much energy has my revenue-grade meter measured?
  phrasing_ops: 13
  slug: enphase-systems-api
artifact_total: 95
asyncapis:
- description: Server-sent event stream of a single Enphase system's real-time power state. Derived by API Evangelist from the published Monitoring API operation getLiveData, which produces text/event-stream and car
  name: Enphase Enlighten Live Status Stream
  slug: enphase-live-status-asyncapi
collections:
- collection_type: open
  name: Commissioning API
  slug: open-enphase-commissioning-api
- collection_type: open
  name: Monitoring API
  slug: open-enphase-monitoring-api
- collection_type: open
  name: API Reference
  slug: open-enphase-vpp-api
common:
- group: commercial
  href: https://artifacts.apis.io/enphase/finops/enphase-finops.yml
  title: ''
  type: FinOps
  url: finops/enphase-finops.yml
- group: commercial
  href: https://artifacts.apis.io/enphase/plans/enphase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enphase-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/enphase/rules/enphase-rules.yml
  title: ''
  type: Spectral
  url: rules/enphase-rules.yml
- group: design
  href: https://artifacts.apis.io/enphase/json-ld/enphase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enphase-context.jsonld
- group: design
  href: https://artifacts.apis.io/enphase/vocabulary/enphase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enphase-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/enphase/hosts/enphase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enphase-hosts.yml
- group: build
  href: https://artifacts.apis.io/enphase/integrations/enphase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/enphase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/enphase/vendors/enphase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enphase-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://enphase.com/installers/news
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/enphase-energy/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://enphase.com/taxonomy/term/105/feed
- group: other
  href: https://artifacts.apis.io/enphase/capabilities/enphase-capability-edges.yml
  title: Enphase Energy Business Capability Map
  type: CapabilityMap
  url: capabilities/enphase-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/enphase/overlays/enphase-monitoring-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/enphase-monitoring-overlay.yaml
- group: other
  href: https://artifacts.apis.io/enphase/overlays/enphase-commissioning-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/enphase-commissioning-overlay.yaml
- group: other
  href: https://artifacts.apis.io/enphase/overlays/enphase-vpp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/enphase-vpp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/enphase/agentic-access/enphase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/enphase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/enphase/security/enphase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enphase-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://enphase.com/cybersecurity
- group: auth
  href: https://artifacts.apis.io/enphase/authentication/enphase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enphase-authentication.yml
- group: design
  href: https://artifacts.apis.io/enphase/conventions/enphase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enphase-conventions.yml
- group: design
  href: https://artifacts.apis.io/enphase/errors/enphase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enphase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/enphase/lifecycle/enphase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/enphase-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer-v4.enphase.com/aboutproduct.html
- group: operate
  href: https://artifacts.apis.io/enphase/changelog/enphase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/enphase-changelog.yml
- group: design
  href: https://artifacts.apis.io/enphase/conformance/enphase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enphase-conformance.yml
- group: design
  href: https://artifacts.apis.io/enphase/data-model/enphase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enphase-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/enphase/plans/enphase-plans.yml
  title: ''
  type: Plans
  url: plans/enphase-plans.yml
- group: agent
  href: https://artifacts.apis.io/enphase/mcp/enphase-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/enphase-mcp.yml
- group: docs
  href: https://artifacts.apis.io/enphase/asyncapi/enphase-live-status-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/enphase-live-status-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/enphase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://enphase.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer-v4.enphase.com
- group: start
  title: ''
  type: SignUp
  url: https://developer-v4.enphase.com/signup
- group: start
  title: ''
  type: Login
  url: https://developer-v4.enphase.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://developer-v4.enphase.com/docs/quickstart.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer-v4.enphase.com/docs/quickstart.html
- group: auth
  title: ''
  type: Authentication
  url: https://developer-v4.enphase.com/docs/quickstart.html
- group: commercial
  title: ''
  type: Plans
  url: https://developer-v4.enphase.com/developer-plans
- group: commercial
  title: ''
  type: Pricing
  url: https://developer-v4.enphase.com/developer-plans
- group: operate
  title: ''
  type: RateLimits
  url: https://developer-v4.enphase.com/developer-plans
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer-v4.enphase.com/docs/release_notes
- group: operate
  title: ''
  type: Support
  url: https://developer-v4.enphase.com/docs/support
- group: operate
  title: ''
  type: Community
  url: https://community.enphase.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enphase.com/legal/terms-of-service
- group: commercial
  title: ''
  type: LicenseAgreement
  url: https://enphase.com/api-license-agreement-v4
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enphase.com/legal/privacy-policy
- group: company
  title: ''
  type: About
  url: https://developer-v4.enphase.com/aboutproduct.html
- group: company
  title: ''
  type: Blog
  url: https://newsroom.enphase.com/newsroom
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.enphase.com/
- group: other
  title: ''
  type: Email
  url: mailto:api@enphaseenergy.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer-v4.enphase.com/docs/monitoring_api
- group: operate
  title: ''
  type: FAQ
  url: https://developer-v4.enphase.com/docs/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enphase
- group: auth
  title: ''
  type: SecurityAdvisories
  url: https://enphase.com/cybersecurity/advisories
- group: company
  title: ''
  type: Blog
  url: https://enphase.com/blog
- group: commercial
  href: https://artifacts.apis.io/enphase/terms/enphase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enphase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enphase/privacy/enphase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enphase-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/enphase/deprecation/enphase-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/enphase-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/enphase/eligibility/enphase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enphase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enphase/ai-preferences/enphase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enphase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/enphase/data-license/enphase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enphase-data-license.yml
created: '2026-07-27'
description: 'Enphase Energy is a Petaluma, California home-energy technology manufacturer and the dominant supplier of solar microinverters in the United States, shipping IQ Microinverters, IQ Batteries, IQ EV Chargers and the Envoy/IQ Gateway that ties them together through the Enlighten cloud. It sits on the DER side of the energy value chain rather than the utility side: it does not own meters, sell electricity, or operate a grid, so no consumer energy data mandate reaches it — there is no Green Button, ESPI or NAESB implementation anywhere in its developer surface, and the United States has no compulsory retail energy data right to designate it under. Its API posture is nevertheless unusually open for this sector. The Enphase Developer Portal at developer-v4.enphase.com is a genuine self-serve 3scale portal where anyone can register, create an application and subscribe to a free Watt plan, and it publishes three complete, anonymously downloadable machine-readable contracts covering
  124 paths and 148 operations. The split that defines Enphase is consumer-data-open, market-data-closed: a third-party developer can retrieve an individual homeowner''s site production, consumption, battery and EV charger telemetry through documented OAuth 2.0 authorization-code flows with the system owner''s explicit approval, but Enphase publishes no open grid, wholesale market or system-wide generation data of any kind. Access is tiered — self-serve for monitoring, application-approval for installer commissioning (10+ installations required), and partner-only for the Virtual Power Plant API, which is the one place a real standard appears: OCPP 1.6 for EV charger control against third-party CSMS platforms.'
finops:
- has_sources: true
  method: derived
  name: Enphase Energy Finops
  primary_unit: hits
  service_category: ''
  slug: enphase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccessTokenResponse
  property_count: 3
  slug: enphase-access-token-response
- name: ChargeSessionDetailsResponse
  property_count: 3
  slug: enphase-charge-session-details-response
- name: ChargerSummaryResponse
  property_count: 4
  slug: enphase-charger-summary-response
- name: DefaultCommandResponse
  property_count: 1
  slug: enphase-default-command-response
- name: DeviceLevelEnchargeTelemetryResponse
  property_count: 12
  slug: enphase-device-level-encharge-telemetry-response
- name: DeviceLevelPVProductionResponse
  property_count: 10
  slug: enphase-device-level-pvproduction-response
- name: EnvoysResponse
  property_count: 2
  slug: enphase-envoys-response
- name: EVEnergyResponse
  property_count: 3
  slug: enphase-evenergy-response
- name: EventCreateRequest
  property_count: 11
  slug: enphase-event-create-request
- name: EventCreateRequestV2
  property_count: 14
  slug: enphase-event-create-request-v2
- name: EventOptoutOptinRequest
  property_count: 2
  slug: enphase-event-optout-optin-request
- name: EventResponse
  property_count: 6
  slug: enphase-event-response
- name: EventUpdateRequest
  property_count: 2
  slug: enphase-event-update-request
- name: EVEventsResponse
  property_count: 3
  slug: enphase-evevents-response
- name: EVIntervalEnergyResponse
  property_count: 7
  slug: enphase-evinterval-energy-response
- name: ForecastRequest
  property_count: 4
  slug: enphase-forecast-request
- name: ForecastResponse
  property_count: 7
  slug: enphase-forecast-response
- name: GsApiApplication
  property_count: 10
  slug: enphase-gs-api-application
- name: GsApiListApplicationResponse
  property_count: 5
  slug: enphase-gs-api-list-application-response
- name: GsApiProgram
  property_count: 16
  slug: enphase-gs-api-program
- name: GsApiVppEventResponse
  property_count: 4
  slug: enphase-gs-api-vpp-event-response
- name: GsApiVPP
  property_count: 12
  slug: enphase-gs-api-vpp
- name: InvertersSummaryByEnvoyOrSiteResponse
  property_count: 2
  slug: enphase-inverters-summary-by-envoy-or-site-response
- name: OCPPConfigurationRequest
  property_count: 3
  slug: enphase-ocppconfiguration-request
- name: OCPPConfigurationStatusResponse
  property_count: 6
  slug: enphase-ocppconfiguration-status-response
- name: ProgramsListResponse
  property_count: 2
  slug: enphase-programs-list-response
- name: RegisterLiveStreamStatusResponse
  property_count: 2
  slug: enphase-register-live-stream-status-response
- name: ReservedSOCUpdateRequest
  property_count: 1
  slug: enphase-reserved-socupdate-request
- name: RgmStatsResponse
  property_count: 5
  slug: enphase-rgm-stats-response
- name: SchedulesBodyResponse
  property_count: 2
  slug: enphase-schedules-body-response
- name: StartChargingRequestBody
  property_count: 2
  slug: enphase-start-charging-request-body
- name: StartStreamResponse
  property_count: 2
  slug: enphase-start-stream-response
- name: StatsResponse
  property_count: 4
  slug: enphase-stats-response
- name: StopStreamResponse
  property_count: 2
  slug: enphase-stop-stream-response
- name: SummaryResponse
  property_count: 12
  slug: enphase-summary-response
- name: SystemSummaryResponse
  property_count: 15
  slug: enphase-system-summary-response
- name: SystemsBatteryLifeTimeResponse
  property_count: 5
  slug: enphase-systems-battery-life-time-response
- name: SystemsBatterySettingsResponse
  property_count: 6
  slug: enphase-systems-battery-settings-response
- name: SystemsResponse
  property_count: 2
  slug: enphase-systems-response
- name: SystemsTelemetryExportResponse
  property_count: 8
  slug: enphase-systems-telemetry-export-response
- name: TelemetryGranularity
  property_count: 0
  slug: enphase-telemetry-granularity
- name: VPPCreateRequest
  property_count: 3
  slug: enphase-vppcreate-request
- name: VPPsListResponse
  property_count: 2
  slug: enphase-vpps-list-response
- name: VPPUpdateRequest
  property_count: 1
  slug: enphase-vppupdate-request
jsonld:
- class_count: 120
  name: Enphase Context
  property_count: 250
  slug: enphase-context
layout: provider
modified: '2026-10-06'
name: Enphase Energy
nav: Providers
network: true
overview: 'Enphase Energy publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Activations API, Applications API, Arrays API, and 28 more. Tagged areas include Energy, United States, Solar, DER, and Renewables.


  The Enphase Energy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Enphase Energy''s developer surface includes authentication, changelog, signup flow, documentation, getting-started guide, pricing, support, and 54 more developer resources.'
plans:
- name: Enphase Energy Plans Pricing
  plan_count: 4
  slug: enphase-plans-pricing
- name: Enphase Energy Plans
  plan_count: 3
  slug: enphase-plans
- name: Enphase Energy Price Estimates
  plan_count: 0
  slug: enphase-price-estimates
random_paper: 20
rate_limits:
- limit_count: 0
  name: Enphase Energy Rate Limits
  slug: enphase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Enphase Energy API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 11
  slug: enphase-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 13.2
      score: 22.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.08
  coverage:
    artifact_dirs: 47
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 71.6
    developer_ergonomics: 61.7
    discoverability: 80.4
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 65.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 27.6
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/enphase/enphase-2026-08-07T164929.png
security:
- kind: authentication
  name: Enphase Energy Authentication
  slug: enphase-authentication
  summary_line: oauth2/apiKey/http · 6 schemes
- kind: domain-security
  name: Enphase Energy Domain Security
  slug: enphase-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Enphase Energy Vulnerability Disclosure
  slug: enphase-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 5
skills:
- name: authorize-a-homeowner-and-read-their-system-energy
  slug: enphase-authorize-and-read-system-energy
  url: https://artifacts.apis.io/enphase/skills/enphase-authorize-and-read-system-energy.md
- name: read-and-change-battery-storm-guard-and-load-control-settings
  slug: enphase-battery-and-load-control
  url: https://artifacts.apis.io/enphase/skills/enphase-battery-and-load-control.md
- name: commission-a-site-as-an-enphase-installer
  slug: enphase-commission-a-site
  url: https://artifacts.apis.io/enphase/skills/enphase-commission-a-site.md
- name: monitor-and-control-an-enphase-iq-ev-charger
  slug: enphase-ev-charger-sessions
  url: https://artifacts.apis.io/enphase/skills/enphase-ev-charger-sessions.md
- name: dispatch-and-manage-a-vpp-demand-response-event
  slug: enphase-vpp-dispatch-event
  url: https://artifacts.apis.io/enphase/skills/enphase-vpp-dispatch-event.md
slug: enphase
tags:
- Energy
- United States
- Solar
- DER
- Renewables
- Battery Storage
- EV Charging
- Demand Response
- Virtual Power Plant
- Grid Services
- Microinverters
- Home Energy Management
- Smart Metering
- Telemetry
- Clean Energy
website: https://enphase.com
---
