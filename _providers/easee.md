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
    agent_skills: platform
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
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 97
  human_in_the_loop: 11
  name: Easee Agentic Access
  operation_count: 175
  slug: easee-agentic-access
  summary_line: 175 operations · 97 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Sign in, refresh tokens and manage the logged-in account.
  name: Easee Account API
  phrasing_intents:
  - id: Account_GetChargerFavorites
    intent: List chargers on my account
    question: Which chargers are on my account?
  - id: Account_AddChargerFavoriteByPin
    intent: Add a charger to favorites with a PIN
    question: How do I favorite a charger I don't know the serial number of?
  - id: Account_RemoveChargerFavorite
    intent: Remove a charger from favorites
    question: How do I remove a charger from my favorites?
  - id: Account_GetFavorites
    intent: List charger products on my account
    question: Which charger products are on my account?
  - id: Account_Authenticate
    intent: Log in and get an access token
    question: How do I log in to my account and get an access token?
  - id: Account_GetProductFavorites
    intent: List favorite products
    question: Which chargers and equalizers are my favorites?
  - id: Account_GetProfile
    intent: Get my account profile
    question: What profile information is on my account?
  - id: Account_RefreshToken
    intent: Refresh my access token
    question: How do I get a new access token when mine expires?
  phrasing_ops: 9
  slug: easee-account-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Start charging on a charger.
  name: Easee Authorize Charging API
  phrasing_intents:
  - id: AuthorizeCharging_StartCharging
    intent: Start charging on a charger
    question: How do I start charging on a charger that needs authorization?
  phrasing_ops: 1
  slug: easee-authorizecharging-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Latest, ongoing and historical charging sessions for a charger.
  name: Easee Charge Session API
  phrasing_intents:
  - id: Chargers_GetLastUpdatedChargeSession
    intent: Get a charger's latest session
    question: What was the most recent charging session on a charger?
  - id: Chargers_GetOngoingSessionDetails
    intent: Get a charger's current session
    question: Is there a charging session in progress on my charger right now?
  - id: Chargers_DeleteChargingSession
    intent: Permanently delete a charging session
    question: Can I delete a charging session from a charger?
  - id: ChargingSessionsCharger_GetDailySummaryByCharger
    intent: Get a charger's daily charging sessions
    question: What did my charger charge each day this month?
  - id: ChargingSessionsCharger_GetHourlySummaryByCharger
    intent: Get a charger's hourly charging sessions
    question: How much did my charger charge each hour?
  - id: ChargingSessionsCharger_GetMonthlySummaryByCharger
    intent: Get a charger's monthly charging sessions
    question: What is my charger's monthly charging history?
  - id: ChargingSessionsCharger_GetLimitChargerSessionsbycharger
    intent: Get the latest charging sessions for a charger
    question: What are the most recent charging sessions on my charger?
  - id: ChargingSessionsCharger_GetChargerSessionsbycharger
    intent: Get a charger's sessions in a date range
    question: Which sessions happened on my charger between two dates?
  phrasing_ops: 16
  slug: easee-charge-session-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Read, configure and control chargers.
  name: Easee Charger API
  phrasing_intents:
  - id: Charger_GetAll
    intent: List my chargers
    question: Which EV chargers are connected to my account?
  - id: Charger_GetChargerById
    intent: Get a charger's details
    question: What is the current status of one of my chargers?
  - id: Charger_SetChargerAccessLevel
    intent: Set a charger's access level
    question: How do I change who has access to a charger?
  - id: Charger_LinkCharger
    intent: Revoke a charger's access
    question: How do I remove a user's access to a charger?
  - id: Charger_GetChargePlan
    intent: Get a charger's basic charge plan
    question: What basic charge plan is set on a charger?
  - id: Charger_AddChargePlan
    intent: Set a charger's basic charge plan
    question: How do I set a charger to start and stop charging at certain times?
  - id: Charger_DeleteChargePlan
    intent: Delete a charger's basic charge plan
    question: How do I remove the basic charge plan from a charger?
  - id: Charger_SetChargeScheduleFeatures
    intent: Turn on or off charge schedule features
    question: How do I enable or disable features of a charger's charge schedule?
  phrasing_ops: 42
  slug: easee-charger-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Configure Cloud OCPP settings and custom endpoints for operators.
  name: Easee Cloud OCPP API
  phrasing_intents:
  - id: Partners_GetOcppConfig
    intent: Get an operator's OCPP config
    question: What OCPP settings does a partner operator have configured?
  - id: Partners_SaveOcppConfig
    intent: Save an operator's OCPP config
    question: How do I set the WebSocket URL and basic auth for an operator's OCPP config?
  - id: Partners_GetAllCustomEndpoints
    intent: List all OCPP custom endpoints for an operator
    question: Which custom endpoints are configured for an operator across all sites?
  - id: Partners_GetCustomEndpointsOnSite
    intent: List OCPP custom endpoints on one site
    question: What custom endpoints are set on a single site for an operator?
  - id: Partners_SetCustomEndpoint
    intent: Create or update OCPP custom endpoints on a site
    question: How do I add or change the custom endpoints for a site?
  - id: Partners_DeleteCustomEndpoint
    intent: Delete OCPP custom endpoints on a site
    question: How do I remove custom endpoints from a site?
  phrasing_ops: 6
  slug: easee-cloud-ocpp-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Charge at the same times every day.
  name: Easee Daily schedule API
  phrasing_intents:
  - id: PostChargersSchedulesDaily
    intent: Create a charger's daily schedule
    question: How do I set a daily charging schedule on a charger?
  - id: GetChargersSchedulesDaily
    intent: Get a charger's daily schedule
    question: What times does my charger charge each day?
  - id: DeleteChargersSchedulesDaily
    intent: Delete a charger's daily schedule
    question: How do I remove the daily schedule from a charger?
  - id: PostChargersSchedulesDailyDisable
    intent: Disable a charger's daily schedule
    question: How do I temporarily turn off a charger's daily schedule?
  - id: PostChargersSchedulesDailyEnable
    intent: Enable a charger's daily schedule
    question: How do I turn a charger's daily schedule back on?
  phrasing_ops: 5
  slug: easee-daily-schedule-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Start charging after a delay.
  name: Easee Delayed schedule API
  phrasing_intents:
  - id: PostChargersSchedulesDelayed
    intent: Create a delayed charging schedule
    question: How do I delay charging on a charger until a certain time?
  - id: GetChargersSchedulesDelayed
    intent: Get a charger's delayed schedule
    question: What time does a charger's delayed charging schedule start?
  - id: DeleteChargersSchedulesDelayed
    intent: Delete a charger's delayed schedule
    question: How do I remove a delayed schedule from a charger?
  - id: PostChargersSchedulesDelayedDisable
    intent: Disable a charger's delayed schedule
    question: How do I turn off a charger's delayed schedule without deleting it?
  - id: PostChargersSchedulesDelayedEnable
    intent: Enable a charger's delayed schedule
    question: How do I turn a disabled delayed schedule back on?
  phrasing_ops: 5
  slug: easee-delayed-schedule-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Operators manage direct OCPP connections on their chargers and sites.
  name: Easee Direct OCPP - For Operators API
  phrasing_intents:
  - id: GetOperatorConnectionDetailsEndpoint
    intent: Get an operator's OCPP connection settings
    question: What OCPP settings are stored for my operator?
  - id: PostOperatorConnectionDetailsEndpoint
    intent: Set OCPP settings for all new chargers
    question: How do I set the default OCPP connection settings for every new charger?
  - id: GetChargerConnectionDetailsEndpoint
    intent: Get a charger's OCPP connection settings
    question: What OCPP settings are stored for a specific charger?
  - id: PostChargerConnectionDetailsEndpoint
    intent: Save OCPP settings for one charger
    question: How do I set custom OCPP settings for a single charger?
  - id: ApplyOcppForChargerEndpoint
    intent: Apply an OCPP configuration to a charger
    question: How do I push a saved OCPP configuration version to a charger?
  - id: DisableOcppForChargerEndpoint
    intent: Disable direct OCPP on a charger
    question: How do I stop a charger from connecting over OCPP?
  - id: ApplyOcppForSiteEndpoint
    intent: Provision OCPP settings across a site
    question: How do I push OCPP settings to every charger on a site at once?
  - id: GetWorkflowResultsEndpoint
    intent: Get OCPP provisioning updates for an operator
    question: Where do I see the progress of OCPP provisioning for all chargers on a site?
  phrasing_ops: 9
  slug: easee-direct-ocpp-for-operators-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Users manage direct OCPP on their own chargers.
  name: Easee Direct OCPP - For Users API
  phrasing_intents:
  - id: GetUserChargerConnectionDetailsEndpoint
    intent: Get a charger's OCPP connection settings
    question: What OCPP settings are stored for my charger?
  - id: PostUserChargerConnectionDetailsEndpoint
    intent: Save OCPP settings for a charger
    question: How do I set up direct OCPP for my charger?
  - id: ApplyOcppForUserChargerEndpoint
    intent: Apply an OCPP configuration version to a charger
    question: How do I push a saved OCPP configuration to my charger?
  - id: DisableOcppForUserChargerEndpoint
    intent: Disable direct OCPP on a charger
    question: Can I turn off direct OCPP on my charger but keep the settings?
  phrasing_ops: 4
  slug: easee-direct-ocpp-for-users-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Manage Easee keys linked to an account.
  name: Easee Easee Keys API
  phrasing_intents:
  - id: EaseeKeys_GetEaseeKeys
    intent: List my Easee Keys
    question: Which Easee Keys are registered to my account?
  - id: EaseeKeys_AddEaseeKey
    intent: Add an Easee Key
    question: How do I add a new Easee Key to my account?
  - id: EaseeKeys_UpdateEaseeKey
    intent: Rename or reassign an Easee Key
    question: Can I change the owner name of an Easee Key?
  - id: EaseeKeys_DeleteEaseeKey
    intent: Remove an Easee Key
    question: How do I remove an Easee Key from my account?
  phrasing_ops: 4
  slug: easee-easeekeys-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Lifetime energy measurements for chargers, hourly to yearly.
  name: Easee Energy Reporting API
  phrasing_intents:
  - id: LifetimeEnergyReporting_GetChargerById
    intent: Get all lifetime energy measurements for a charger
    question: How much total energy has a charger delivered since it was installed?
  - id: LifetimeEnergyReporting_Configure
    intent: Configure energy measurements for a charger
    question: How do I set how often a charger reports its energy usage?
  - id: LifetimeEnergyReporting_GetDailyForPeriod
    intent: Get daily energy measurements for a period
    question: How much energy did a charger deliver each day over a date range?
  - id: LifetimeEnergyReporting_GetHourlyForPeriod
    intent: Get hourly energy measurements for a period
    question: How much energy did a charger deliver each hour over a date range?
  - id: LifetimeEnergyReporting_GetMonthlyForPeriod
    intent: Get monthly energy measurements for a period
    question: How much energy did a charger deliver each month over a date range?
  - id: LifetimeEnergyReporting_GetYearlyForPeriod
    intent: Get yearly energy measurements for a period
    question: How much energy did a charger deliver each year over a date range?
  phrasing_ops: 6
  slug: easee-energy-reporting-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Read and manage equalizers.
  name: Easee Equalizer API
  phrasing_intents:
  - id: Equalizer_GetEqualizer
    intent: Get an equalizer's basic details
    question: What is the basic configuration of an equalizer?
  - id: Equalizer_ConfigureAllocatedCurrent
    intent: Set the max current an equalizer can allocate
    question: How do I cap the maximum current an equalizer installation can draw?
  - id: Equalizer_ConfigureMeterType
    intent: Change an equalizer's meter type
    question: How do I switch an equalizer from P1/HAN to Modbus metering?
  - id: Equalizer_Reboot
    intent: Reboot an equalizer
    question: Can I reboot an equalizer remotely?
  - id: Equalizer_UpdateFirmware
    intent: Update an equalizer's firmware
    question: How do I upgrade an equalizer to the latest firmware?
  - id: Equalizer_GeEqualizerConfig
    intent: Get an equalizer's configuration
    question: What configuration settings does an equalizer have?
  - id: Equalizer_GetDetailedEqualizer
    intent: Get detailed equalizer status and readings
    question: What are the current readings and status of an equalizer?
  - id: Equalizer_GetEqualizerSite
    intent: Get the site an equalizer is installed at
    question: Which site is an equalizer installed at?
  phrasing_ops: 8
  slug: easee-equalizer-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Observations reported by devices.
  name: Easee Observations API
  phrasing_intents:
  - id: getobservations
    intent: Get a device's last reported observations
    question: How do I read the latest values for specific charger observations?
  phrasing_ops: 1
  slug: easee-observations-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  conformant_ops: 4
  description: Reference data such as countries and currencies.
  name: Easee Resources API
  phrasing_intents:
  - id: Resources_GetAllCountries
    intent: List all countries
    question: Which countries are available for charging?
  - id: Resources_GetActiveCountries
    intent: List active countries
    question: Which countries are currently active?
  - id: Resources_GetCurrencies
    intent: List currencies
    question: Which currencies are supported?
  - id: Resources_GetObservationProperties
    intent: List observation properties
    question: What observation properties can I use?
  phrasing_ops: 4
  slug: easee-resources-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Read and manage sites.
  name: Easee Site API
  slug: easee-site-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Energy usage, cost and sessions for a site.
  name: Easee Site Charge Session API
  phrasing_intents:
  - id: ChargeSession_ExportConsumption
    intent: Export site charge session data
    question: Can I export all charge sessions from a site for a date range?
  - id: ChargingSessionsSite_GetChargeSessionBreakdownByUser
    intent: Break down site usage by user
    question: How much power and cost did each user draw at my site?
  - id: ChargingSessionsSite_GetDailySummaryBySite
    intent: Get daily site usage and cost
    question: What was my site's daily power usage and cost last month?
  - id: ChargingSessionsSite_GetMonthlySummaryBySite
    intent: Get monthly site usage and cost
    question: How much did my site cost to charge over the last year?
  - id: ChargingSessionsSite_GetWeeklySummaryBySite
    intent: Get weekly site usage and cost
    question: What was my site's weekly charging cost?
  - id: ChargingSessionsSite_GetYearlySummaryBySite
    intent: Get yearly site usage and cost
    question: What was my site's total yearly charging cost?
  phrasing_ops: 6
  slug: easee-site-charge-session-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Read the active scheduling state of a charger.
  name: Easee State API
  phrasing_intents:
  - id: GetChargersSchedules
    intent: Get a charger's scheduling state
    question: What charging schedules are set on a charger?
  phrasing_ops: 1
  slug: easee-state-api
- baseURL: https://api.easee.com
  baseurl_source: declared
  description: Charge at set times for each day of the week.
  name: Easee Weekly schedule API
  phrasing_intents:
  - id: PostChargersSchedulesWeekly
    intent: Create a charger's weekly schedule
    question: How do I set a weekly charging schedule on a charger?
  - id: GetChargersSchedulesWeekly
    intent: Get a charger's weekly schedule
    question: What time periods does my charger charge automatically each week?
  - id: DeleteChargersSchedulesWeekly
    intent: Delete a charger's weekly schedule
    question: How do I remove the weekly schedule from a charger?
  - id: PostChargersSchedulesWeeklyDisable
    intent: Disable a charger's weekly schedule
    question: How do I stop a charger from using its weekly schedule?
  - id: PostChargersSchedulesWeeklyEnable
    intent: Enable a charger's weekly schedule
    question: How do I turn on a charger's weekly schedule?
  phrasing_ops: 5
  slug: easee-weekly-schedule-api
artifact_total: 88
common:
- group: other
  href: https://artifacts.apis.io/easee/capabilities/easee-capability-edges.yml
  title: Easee Business Capability Map
  type: CapabilityMap
  url: capabilities/easee-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/easee/well-known/easee-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/easee-status-security.txt
- group: agent
  href: https://artifacts.apis.io/easee/agentic-access/easee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/easee-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/easee/rules/easee-rules.yml
  title: ''
  type: Spectral
  url: rules/easee-rules.yml
- group: design
  href: https://artifacts.apis.io/easee/json-ld/easee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/easee-context.jsonld
- group: design
  href: https://artifacts.apis.io/easee/vocabulary/easee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/easee-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/easee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/easee/data-model/easee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/easee-data-model.yml
- group: auth
  href: https://artifacts.apis.io/easee/authentication/easee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easee-authentication.yml
- group: design
  href: https://artifacts.apis.io/easee/errors/easee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/easee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/easee/conformance/easee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/easee/llms/easee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easee-llms.txt
- group: agent
  href: https://artifacts.apis.io/easee/well-known/easee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easee-well-known.yml
- group: other
  href: https://artifacts.apis.io/easee/hosts/easee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easee-hosts.yml
- group: other
  href: https://artifacts.apis.io/easee/vendors/easee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/easee-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easee.com/en/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.easee.com/hc/en-gb
- group: operate
  title: ''
  type: StatusPage
  url: https://status.easee.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easee.com/en/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://easee.com/sv/om-oss/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.easee.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.easee.com/docs/onboarding-introduction
- group: docs
  title: ''
  type: Documentation
  url: https://developer.easee.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.easee.com/reference/open-api-specification.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/easee
- group: auth
  href: https://artifacts.apis.io/easee/security/easee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easee.com/
- group: commercial
  href: https://artifacts.apis.io/easee/terms/easee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/easee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/easee/privacy/easee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/easee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/easee/eligibility/easee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/easee-eligibility.yml
created: '2026-10-27'
description: Easee provides smart electric vehicle (EV) charging solutions, offering Wi‑Fi‑enabled, app‑controlled home and commercial chargers that optimize charging speed, energy usage, and integration with renewable sources. Their platform includes a cloud‑based dashboard for monitoring, scheduling, and firmware updates, as well as APIs for third‑party integration, enabling developers to retrieve charger status, control charging sessions, and manage user access across multiple locations.
image: https://easee.com/wp-content/uploads/2026/03/mnmt_15_plugged-e1773234476872.webp
json_schemas:
- name: Access_Control_API_Login
  property_count: 2
  slug: easee-access-control-api-login
- name: Access_Control_API_PartnerDetailedDTO
  property_count: 29
  slug: easee-access-control-api-partner-detailed-dto
- name: Access_Control_API_ProductPinDTO
  property_count: 2
  slug: easee-access-control-api-product-pin-dto
- name: Access_Control_API_ProfileDTO
  property_count: 14
  slug: easee-access-control-api-profile-dto
- name: Access_Control_API_RefreshTokenDTO
  property_count: 1
  slug: easee-access-control-api-refresh-token-dto
- name: Access_Control_API_SiteDTO
  property_count: 15
  slug: easee-access-control-api-site-dto
- name: Access_Control_API_UserToken
  property_count: 5
  slug: easee-access-control-api-user-token
- name: Current_Device_State_API_MultiObservationResponse
  property_count: 1
  slug: easee-current-device-state-api-multi-observation-response
- name: Easee.ChargeAuthorization.ExternalWebApi_EaseeKeyDTO
  property_count: 2
  slug: easee-easee-charge-authorization-external-web-api-easee-key-dto
- name: Easee.ChargeSessionTracking.WebApi_ChargeSessionDTO
  property_count: 18
  slug: easee-easee-charge-session-tracking-web-api-charge-session-dto
- name: Easee.ChargeSessionTracking.WebApi_ChargingSessionDetailDTO
  property_count: 5
  slug: easee-easee-charge-session-tracking-web-api-charging-session-detail-dto
- name: Easee.ChargeSessionTracking.WebApi_DailySummaryDTO
  property_count: 7
  slug: easee-easee-charge-session-tracking-web-api-daily-summary-dto
- name: Easee.ChargeSessionTracking.WebApi_MonthlySummaryDTO
  property_count: 6
  slug: easee-easee-charge-session-tracking-web-api-monthly-summary-dto
- name: Easee.ChargeSessionTracking.WebApi_UsageStatisticsDTO
  property_count: 17
  slug: easee-easee-charge-session-tracking-web-api-usage-statistics-dto
- name: Easee.ChargeSessionTracking.WebApi_WeeklySummaryDTO
  property_count: 7
  slug: easee-easee-charge-session-tracking-web-api-weekly-summary-dto
- name: Easee.ChargeSessionTracking.WebApi_YearlySummaryDTO
  property_count: 5
  slug: easee-easee-charge-session-tracking-web-api-yearly-summary-dto
- name: Easee_Cloud_API_AggregatedLifetimeEnergy
  property_count: 6
  slug: easee-easee-cloud-api-aggregated-lifetime-energy
- name: Easee_Cloud_API_BasicSiteDTO
  property_count: 7
  slug: easee-easee-cloud-api-basic-site-dto
- name: Easee_Cloud_API_ChargerConfigurationDTO
  property_count: 25
  slug: easee-easee-cloud-api-charger-configuration-dto
- name: Easee_Cloud_API_ChargerDTO
  property_count: 8
  slug: easee-easee-cloud-api-charger-dto
- name: Easee_Cloud_API_ChargerDTO2
  property_count: 10
  slug: easee-easee-cloud-api-charger-dto2
- name: Easee_Cloud_API_ChargerSettingDTO
  property_count: 17
  slug: easee-easee-cloud-api-charger-setting-dto
- name: Easee_Cloud_API_CircuitDTO2
  property_count: 11
  slug: easee-easee-cloud-api-circuit-dto2
- name: Easee_Cloud_API_CircuitSettingsDTO
  property_count: 11
  slug: easee-easee-cloud-api-circuit-settings-dto
- name: Easee_Cloud_API_CommandDto
  property_count: 3
  slug: easee-easee-cloud-api-command-dto
- name: Easee_Cloud_API_CountryDTO2
  property_count: 3
  slug: easee-easee-cloud-api-country-dto2
- name: Easee_Cloud_API_Currency
  property_count: 3
  slug: easee-easee-cloud-api-currency
- name: Easee_Cloud_API_DetailedEqualizerDTO
  property_count: 5
  slug: easee-easee-cloud-api-detailed-equalizer-dto
- name: Easee_Cloud_API_EqualizerConfigurationDTO
  property_count: 12
  slug: easee-easee-cloud-api-equalizer-configuration-dto
- name: Easee_Cloud_API_EqualizerDTO2
  property_count: 4
  slug: easee-easee-cloud-api-equalizer-dto2
- name: Easee_Cloud_API_GetAllMeasurementsResponse
  property_count: 1
  slug: easee-easee-cloud-api-get-all-measurements-response
- name: Easee_Cloud_API_LifetimeEnergyMeasurementSettingsRequest
  property_count: 2
  slug: easee-easee-cloud-api-lifetime-energy-measurement-settings-request
- name: Easee_Cloud_API_MeterSettingsDTO
  property_count: 2
  slug: easee-easee-cloud-api-meter-settings-dto
- name: Easee_Cloud_API_ObservationPropertyDTO
  property_count: 3
  slug: easee-easee-cloud-api-observation-property-dto
- name: Easee_Cloud_API_SiteCostDTO
  property_count: 4
  slug: easee-easee-cloud-api-site-cost-dto
- name: Easee_Cloud_API_SiteDTO
  property_count: 34
  slug: easee-easee-cloud-api-site-dto
- name: Easee_Cloud_API_SiteDTO2
  property_count: 31
  slug: easee-easee-cloud-api-site-dto2
- name: Easee_Cloud_Ocpp_Api_SaveOcppConfigRequest
  property_count: 9
  slug: easee-easee-cloud-ocpp-api-save-ocpp-config-request
- name: Easee_Cloud_Ocpp_Api_SetCustomEndpointRequest
  property_count: 1
  slug: easee-easee-cloud-ocpp-api-set-custom-endpoint-request
- name: Easee_Command_API_Command
  property_count: 14
  slug: easee-easee-command-api-command
- name: Easee_OCPP_Configuration_API_ApplyOcppForChargerRequest
  property_count: 1
  slug: easee-easee-ocpp-configuration-api-apply-ocpp-for-charger-request
- name: Easee_OCPP_Configuration_API_ApplyOcppForSiteResult
  property_count: 1
  slug: easee-easee-ocpp-configuration-api-apply-ocpp-for-site-result
- name: Easee_OCPP_Configuration_API_ApplyOcppForUserChargerRequest
  property_count: 1
  slug: easee-easee-ocpp-configuration-api-apply-ocpp-for-user-charger-request
- name: Easee_OCPP_Configuration_API_ConnectionDetailsDto
  property_count: 4
  slug: easee-easee-ocpp-configuration-api-connection-details-dto
- name: Easee_OCPP_Configuration_API_EmptyResponse
  property_count: 0
  slug: easee-easee-ocpp-configuration-api-empty-response
- name: Easee_OCPP_Configuration_API_OperatorConnectionDetailsDto
  property_count: 5
  slug: easee-easee-ocpp-configuration-api-operator-connection-details-dto
- name: Easee_OCPP_Configuration_API_PostChargerConnectionDetailsRequest
  property_count: 4
  slug: easee-easee-ocpp-configuration-api-post-charger-connection-details-request
- name: Easee_OCPP_Configuration_API_PostOperatorConnectionDetailsRequest
  property_count: 4
  slug: easee-easee-ocpp-configuration-api-post-operator-connection-details-request
- name: Easee_OCPP_Configuration_API_PostUserChargerConnectionDetailsRequest
  property_count: 4
  slug: easee-easee-ocpp-configuration-api-post-user-charger-connection-details-request
- name: Easee_OCPP_Configuration_API_PostUserChargerConnectionDetailsResponse
  property_count: 1
  slug: easee-easee-ocpp-configuration-api-post-user-charger-connection-details-response
- name: Scheduled_charging_CreateDailyScheduleRequest
  property_count: 3
  slug: easee-scheduled-charging-create-daily-schedule-request
- name: Scheduled_charging_CreateDailyScheduleResponse
  property_count: 3
  slug: easee-scheduled-charging-create-daily-schedule-response
- name: Scheduled_charging_CreateDelayedScheduleRequest
  property_count: 4
  slug: easee-scheduled-charging-create-delayed-schedule-request
- name: Scheduled_charging_CreateDelayedScheduleResponse
  property_count: 4
  slug: easee-scheduled-charging-create-delayed-schedule-response
- name: Scheduled_charging_CreateWeeklyScheduleRequest
  property_count: 3
  slug: easee-scheduled-charging-create-weekly-schedule-request
- name: Scheduled_charging_CreateWeeklyScheduleResponse
  property_count: 3
  slug: easee-scheduled-charging-create-weekly-schedule-response
- name: Scheduled_charging_GetDailyScheduleResponse
  property_count: 3
  slug: easee-scheduled-charging-get-daily-schedule-response
- name: Scheduled_charging_GetDelayedScheduleResponse
  property_count: 4
  slug: easee-scheduled-charging-get-delayed-schedule-response
- name: Scheduled_charging_GetScheduleStateResponse
  property_count: 6
  slug: easee-scheduled-charging-get-schedule-state-response
- name: Scheduled_charging_GetWeeklyScheduleResponse
  property_count: 3
  slug: easee-scheduled-charging-get-weekly-schedule-response
jsonld:
- class_count: 120
  name: Easee Context
  property_count: 260
  slug: easee-context
layout: provider
modified: '2026-10-27'
name: Easee
nav: Providers
network: true
overview: 'Easee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Authorize Charging API, Charge Session API, and 15 more. Tagged areas include Company, EV Charging, Smart Home, IoT, and Energy.


  The Easee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Easee''s developer surface includes authentication, support, changelog, getting-started guide, documentation, API reference, and 24 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Easee API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 12
  slug: easee-rules
score:
  band: developing
  composite: 46.5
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
    base: 45.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.49
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 32.0
    discoverability: 76.8
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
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
screenshot: https://apis.io/screenshots/easee/easee-2026-11-03T131425.png
security:
- kind: authentication
  name: Easee Authentication
  slug: easee-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Easee Domain Security
  slug: easee-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: easee-apply-ocpp-connection-to-charger
  slug: easee-apply-ocpp-connection-to-charger
  url: https://artifacts.apis.io/easee/skills/easee-apply-ocpp-connection-to-charger.md
- name: easee-get-charger-info
  slug: easee-get-charger-info
  url: https://artifacts.apis.io/easee/skills/easee-get-charger-info.md
- name: easee-get-site-chargers
  slug: easee-get-site-chargers
  url: https://artifacts.apis.io/easee/skills/easee-get-site-chargers.md
- name: easee-manage-charger-favorites
  slug: easee-manage-charger-favorites
  url: https://artifacts.apis.io/easee/skills/easee-manage-charger-favorites.md
- name: easee-manage-direct-ocpp-connection
  slug: easee-manage-direct-ocpp-connection
  url: https://artifacts.apis.io/easee/skills/easee-manage-direct-ocpp-connection.md
slug: easee
tags:
- Company
- EV Charging
- Smart Home
- IoT
- Energy
website: https://easee.com/
---
