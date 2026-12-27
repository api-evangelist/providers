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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: 1NCE Agentic Access
  operation_count: 115
  slug: 1nce-agentic-access
  summary_line: 115 operations · 57 acting · 2 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: 1NCE OS Administration Logs
  name: 1NCE Administration Logs API
  phrasing_intents:
  - id: getV1AdministrationLogs
    intent: List administration logs
    question: Who changed settings in my organization recently?
  - id: getV1AdministrationLogsStats
    intent: Get administration log statistics
    question: How many administration log entries exist for each category?
  - id: getV1AdministrationLogsByAdminLogIdPayload
    intent: Get an administration log's payload
    question: Where can I download the full payload of an administration log?
  phrasing_ops: 3
  slug: 1nce-administration-logs-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: 1NCE OS Agreements
  name: 1NCE Agreements API
  phrasing_intents:
  - id: postV1Agreements1nceos
    intent: Accept the 1NCE OS agreements
    question: How do I accept the 1NCE OS Terms of Use and Data Processing agreements?
  phrasing_ops: 1
  slug: 1nce-agreements-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Obtain Bearer Token
  name: 1NCE Bearer Authorization API
  phrasing_intents:
  - id: postAccessTokenPOST
    intent: Get an access token for the 1NCE API
    question: How do I get an access token to call the 1NCE API?
  phrasing_ops: 1
  slug: 1nce-bearer-authorization-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Connectivty Management
  name: 1NCE Connectivity API
  phrasing_intents:
  - id: getConnectivityInfoForSimUsingGET
    intent: Get a SIM's connectivity and cell tower
    question: Which cell tower is my SIM attached to?
  - id: resetConnectivityUsingPOST
    intent: Reset a SIM's connectivity (v1)
    question: How do I restart a SIM's network connection?
  - id: postV2SimsByIccidReset
    intent: Reset a SIM's connectivity (v2)
    question: Can I trigger a SIM connectivity reset through the v2 API?
  phrasing_ops: 3
  slug: 1nce-connectivity-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Inspect details of the devices
  name: 1NCE Device Inspector API
  phrasing_intents:
  - id: getV1InspectDevices
    intent: List all devices in the inspector
    question: Which devices does my organisation have registered in the 1NCE OS inspector?
  - id: getV1InspectDevicesByDeviceId
    intent: Get one device's inspector metadata
    question: What metadata does the inspector hold for a single device?
  - id: getV1InspectDevicesByDeviceIdTelemetry
    intent: Get a device's last telemetry state
    question: What is the most recent telemetry state reported by a device?
  - id: getV1InspectDevicesByDeviceIdHistory
    intent: Get a device's historic messages
    question: What historic messages has one device sent over a time range?
  - id: getV1InspectDevicesHistory
    intent: Get historic messages across devices
    question: Which historic messages have any of my devices sent?
  - id: getV1InspectDevicesByDeviceIdHistoryInsights
    intent: Get historian insights for a device
    question: What insights does the historian give for one device?
  - id: getV1InspectDevicesHistoryInsights
    intent: Get historian insights across devices
    question: What insights does the historian give across all my devices?
  phrasing_ops: 7
  slug: 1nce-device-inspector-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Get device positions and manage geofences
  name: 1NCE Device Locator API
  phrasing_intents:
  - id: getV1LocateDevicesByDeviceIdPositions
    intent: Get a device's position history
    question: Where has a specific device been over the last seven days?
  - id: getV1LocatePositionsLatest
    intent: Get the latest position of each device
    question: What is the most recent position of every device in my account?
  - id: getV1LocateDevicesByDeviceIdActivity
    intent: Get a device's celltower location history
    question: How has a device's celltower location changed over time?
  - id: getV1LocateGeofences
    intent: List geofences
    question: Which geofences have I set up?
  - id: postV1LocateGeofences
    intent: Create a geofence
    question: How do I create a geofence around a location?
  - id: deleteV1LocateGeofencesByGeofenceId
    intent: Delete a geofence
    question: How do I remove a geofence I no longer need?
  - id: getV1LocateGeofencesByGeofenceId
    intent: Get a geofence
    question: What are the details of one geofence?
  - id: patchV1LocateGeofencesByGeofenceId
    intent: Update a geofence
    question: Can I change the event types a geofence fires?
  phrasing_ops: 8
  slug: 1nce-device-locator-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Device Management
  name: 1NCE Devices API
  phrasing_intents:
  - id: postV1DevicesByDeviceIdActions
    intent: Send an LwM2M action to a device
    question: How do I read a resource on an LwM2M device?
  - id: getV1DevicesStats
    intent: Get device statistics
    question: What are my devices' statistics?
  phrasing_ops: 2
  slug: 1nce-devices-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: General SIM Management
  name: 1NCE General SIMs API
  phrasing_intents:
  - id: getSimsUsingGET
    intent: List SIMs (v1)
    question: Which SIMs are on my account?
  - id: updateSimsUsingPOST
    intent: Queue bulk SIM changes (v1)
    question: How do I activate or deactivate many SIMs at once?
  - id: getSimUsingGET
    intent: Get a SIM (v1)
    question: What status and label does a specific SIM have?
  - id: updateSimUsingPUT
    intent: Activate, deactivate or relabel a SIM (v1)
    question: How do I deactivate a single SIM?
  - id: getStatusForSimUsingGET
    intent: Check a SIM's status (v1)
    question: Is a particular SIM attached, online or offline?
  - id: simTransferUsingPOST
    intent: Transfer SIMs to another customer
    question: How do I move SIMs from one customer to another?
  - id: getV2Sims
    intent: List SIMs (v2)
    question: Which SIMs are on my account in the v2 API?
  - id: getV2SimsByIccid
    intent: Get a SIM (v2)
    question: What status and label does a specific SIM have in v2?
  phrasing_ops: 12
  slug: 1nce-general-sims-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Integrate Devices and Clouds
  name: 1NCE IoT Integrator API
  phrasing_intents:
  - id: getV1IntegrateDevicesEndpoints
    intent: List device integration endpoints
    question: Which LWM2M, UDP and COAP endpoints does my IoT device integrate with?
  - id: getV1IntegrateDevicesEndpointsByProtocol
    intent: Get one device endpoint
    question: What settings does a single LWM2M, UDP or COAP endpoint have?
  - id: patchV1IntegrateDevicesEndpointsByProtocol
    intent: Update a device endpoint's settings
    question: Can I change the settings of one LWM2M, UDP or COAP endpoint?
  - id: getV1IntegrateDevicesActionsRequests
    intent: List device action requests
    question: Which LwM2M, UDP or COAP action requests have been sent to my devices in the last 7 days?
  - id: getV1IntegrateDevicesActionsRequestsActive
    intent: List active device action requests
    question: What LwM2M, UDP or COAP action requests are still pending for my devices?
  - id: getV1IntegrateDevicesActionsRequestsArchived
    intent: List archived device action requests
    question: Which LwM2M, UDP or COAP action requests have been completed and archived?
  - id: deleteV1IntegrateDevicesByDeviceIdActionsRequests
    intent: Cancel all action requests for a device
    question: Can I cancel every LwM2M, UDP or COAP action request sent to one device?
  - id: deleteV1IntegrateDevicesActionsRequestsByRequestId
    intent: Cancel one device action request
    question: Can I cancel a single LwM2M, UDP or COAP action request?
  phrasing_ops: 35
  slug: 1nce-iot-integrator-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Optimize energy consumption
  name: 1NCE Optimizer API
  phrasing_intents:
  - id: postV1OptimizeMessagesTest
    intent: Test a message translation template
    question: How do I test a template against a sample message before saving it?
  - id: getV1OptimizeSavings
    intent: Get optimizer savings statistics
    question: How much data and cost savings has the optimizer delivered?
  - id: getV1OptimizeTemplates
    intent: List message translation templates
    question: What translation templates are available for my organization?
  - id: postV1OptimizeTemplates
    intent: Create a message translation template
    question: How do I create a new template to translate UDP messages?
  - id: deleteV1OptimizeTemplatesByTemplateId
    intent: Delete a message translation template
    question: How do I remove an old translation template?
  - id: patchV1OptimizeTemplatesByTemplateId
    intent: Update a message translation template
    question: Can I rename an existing translation template?
  phrasing_ops: 6
  slug: 1nce-optimizer-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Order Management
  name: 1NCE Orders API
  phrasing_intents:
  - id: getOrdersUsingGET
    intent: List all orders
    question: Which orders have I placed on my account?
  - id: postOrderUsingPOST
    intent: Place an order
    question: How do I order a new SIM or device?
  - id: getOrderUsingGET
    intent: Get one order
    question: What is the status of a specific order?
  phrasing_ops: 3
  slug: 1nce-orders-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: 1NCE OS Plugin System
  name: 1NCE Plugin system API
  phrasing_intents:
  - id: postV1PartnersDATACAKEPlugins
    intent: Install the Datacake plugin for 1NCE OS
    question: How do I send 1NCE OS device data to my Datacake workspace?
  - id: postV1PartnersMENDERPlugins
    intent: Install the Mender plugin for 1NCE OS
    question: How do I manage firmware updates for my devices over CoAP with Mender?
  - id: postV1PartnersTARTABITPlugins
    intent: Install the Tartabit plugin for 1NCE OS
    question: How do I connect my 1NCE OS devices to Azure, OCI or Google Cloud?
  - id: postV1PartnersMEMFAULTPlugins
    intent: Install the Memfault plugin for 1NCE OS
    question: How do I enable device debugging over CoAP with Memfault?
  - id: deleteV1PartnersPluginsByPluginId
    intent: Uninstall a plugin by ID
    question: How do I remove a plugin from 1NCE OS by its installation ID?
  - id: getV1PartnersPluginsByPluginId
    intent: Get a plugin installation
    question: What are the details of a specific 1NCE OS plugin installation?
  - id: postV1PartnersPluginsByPluginIdRestart
    intent: Restart a failed plugin
    question: My plugin is in a failed state; can I restart it?
  - id: getV1PartnersPlugins
    intent: List installed plugins
    question: Which plugins are installed on my 1NCE OS devices?
  phrasing_ops: 8
  slug: 1nce-plugin-system-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Product Information
  name: 1NCE Products API
  phrasing_intents:
  - id: getProductsUsingGET
    intent: List all available products
    question: Which products are available to buy?
  phrasing_ops: 1
  slug: 1nce-products-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Support Management
  name: 1NCE Service Requests API
  phrasing_intents:
  - id: getServiceRequestsUsingGET
    intent: List support service requests
    question: What support tickets have I opened with 1NCE?
  - id: createServiceRequestUsingPOST
    intent: Open a support ticket
    question: How do I contact 1NCE Support about a problem?
  phrasing_ops: 2
  slug: 1nce-service-requests-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: 1NCE OS Settings
  name: 1NCE Settings API
  phrasing_intents:
  - id: patchV1Settings1nceosByName
    intent: Enable or disable a 1NCE OS setting
    question: How do I turn on a feature for my 1NCE OS integration?
  - id: getV1Settings1nceos
    intent: List 1NCE OS settings
    question: What settings are configured for my 1NCE OS integration?
  phrasing_ops: 2
  slug: 1nce-settings-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Event Management
  name: 1NCE SIM Events API
  phrasing_intents:
  - id: getEventsForSimUsingGET
    intent: List v1 SIM events
    question: How do I see diagnostic events for an older v1 SIM card?
  - id: getV2SimsByIccidEvents
    intent: List v2 SIM events
    question: What diagnostic events has my v2 SIM card reported?
  phrasing_ops: 2
  slug: 1nce-sim-events-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: SIM Extension Management
  name: 1NCE SIM Extension API
  phrasing_intents:
  - id: extendSimsUsingPOST
    intent: Extend SIM activation and quota
    question: How do I keep my SIM cards active for longer and renew their data and SMS quota?
  phrasing_ops: 1
  slug: 1nce-sim-extension-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Usage Management
  name: 1NCE SIM Usage API
  phrasing_intents:
  - id: getUsageForSimUsingGET
    intent: Get a SIM's data and SMS usage
    question: How much data and SMS has my IoT SIM used over a period?
  - id: getDataQuotaForSimUsingGET
    intent: Get a SIM's data quota
    question: What is the current data quota of my SIM?
  - id: getSmsQuotaForSimUsingGET
    intent: Get a SIM's SMS quota
    question: What is the current SMS quota of my SIM?
  phrasing_ops: 3
  slug: 1nce-sim-usage-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: SMS Management
  name: 1NCE SMS API
  phrasing_intents:
  - id: getSmsForSimUsingGET
    intent: List SMS for a SIM (v1)
    question: How do I see all SMS sent and received by a SIM card on the older v1 API?
  - id: sendSmsToSimUsingPOST
    intent: Send an SMS to a SIM (v1)
    question: How do I send an SMS to a device with a 1NCE SIM on v1?
  - id: getSmsOfSimUsingGET
    intent: Get one SMS on a SIM (v1)
    question: How do I look up a single SMS message on a SIM with the v1 API?
  - id: cancelSmsForSimUsingDELETE
    intent: Cancel an undelivered SMS (v1)
    question: How do I cancel an SMS that is still buffered on a SIM but not delivered yet on v1?
  - id: postV2SimsByIccidSms
    intent: Send an SMS to a SIM (v2)
    question: How do I send an SMS to a device with a 1NCE SIM on v2?
  - id: getV2SimsByIccidSms
    intent: List SMS for a SIM (v2)
    question: How do I list SMS for a SIM on the v2 API?
  - id: getV2SimsByIccidSmsById
    intent: Get one SMS on a SIM (v2)
    question: How do I look up a single SMS message on a SIM with the v2 API?
  phrasing_ops: 7
  slug: 1nce-sms-api
- baseURL: https://api.1nce.com/management-api/
  baseurl_source: spec
  description: The SMS by ICCID API from 1NCE — 1 operation(s) for sms by iccid.
  name: 1NCE SMS by ICCID API
  phrasing_intents:
  - id: cancelSmsOfSimUsingDELETE
    intent: Cancel a buffered SMS to a SIM
    question: How do I cancel an SMS that is still waiting to be delivered to a device?
  phrasing_ops: 1
  slug: 1nce-sms-by-iccid-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Limit Management
  name: 1NCE Volume Limits API
  phrasing_intents:
  - id: getLimitsUsingGET
    intent: Get the monthly data and SMS limits
    question: What monthly data and SMS limits have I set for all my SIMs?
  - id: setLimitsUsingPOST
    intent: Set monthly limits for all SIMs
    question: How do I cap data and SMS usage across every SIM?
  - id: getSelectableLimitsUsingGET
    intent: List limits available for a SIM service
    question: Which data limits can I choose for my SIMs?
  phrasing_ops: 3
  slug: 1nce-volume-limits-api
- baseURL: https://api.1nce.com/management-api
  baseurl_source: spec
  description: Top Up Management
  name: 1NCE Volume Top Up API
  phrasing_intents:
  - id: topUpUsingPOST
    intent: Top up one SIM's data or SMS volume
    question: How do I add data volume to a single SIM?
  - id: topUpMultipleUsingPOST
    intent: Top up several SIMs' data or SMS volume
    question: Can I add data volume to many SIMs in one request?
  - id: autoTopupUsingPOST
    intent: Enable or disable auto top up for SIMs
    question: How do I turn on auto top up for my SIMs?
  - id: postV2SimsByIccidTopup
    intent: Top up one SIM's data or SMS volume (v2)
    question: Can I top up a single SIM's data volume through the v2 endpoint?
  phrasing_ops: 4
  slug: 1nce-volume-top-up-api
artifact_total: 109
asyncapis:
- description: ''
  name: 1Nce Webhooks
  slug: 1nce-webhooks
collections:
- collection_type: postman
  name: Authorization Administration Logs API
  slug: postman-1nce-administration-logs-api
- collection_type: postman
  name: Authorization Administration Logs Agreements API
  slug: postman-1nce-agreements-api
- collection_type: postman
  name: Authorization Administration Logs Bearer Authorization API
  slug: postman-1nce-bearer-authorization-api
- collection_type: postman
  name: Authorization Administration Logs Connectivity API
  slug: postman-1nce-connectivity-api
- collection_type: postman
  name: Authorization Administration Logs Device Inspector API
  slug: postman-1nce-device-inspector-api
- collection_type: postman
  name: Authorization Administration Logs Device Locator API
  slug: postman-1nce-device-locator-api
- collection_type: postman
  name: Authorization Administration Logs Devices API
  slug: postman-1nce-devices-api
- collection_type: postman
  name: Authorization Administration Logs General SIMs API
  slug: postman-1nce-general-sims-api
- collection_type: postman
  name: Authorization Administration Logs IoT Integrator API
  slug: postman-1nce-iot-integrator-api
- collection_type: postman
  name: Authorization Administration Logs Optimizer API
  slug: postman-1nce-optimizer-api
- collection_type: postman
  name: Authorization Administration Logs Orders API
  slug: postman-1nce-orders-api
- collection_type: postman
  name: Authorization Administration Logs Plugin system API
  slug: postman-1nce-plugin-system-api
- collection_type: postman
  name: Authorization Administration Logs Products API
  slug: postman-1nce-products-api
- collection_type: postman
  name: Authorization Administration Logs Service Requests API
  slug: postman-1nce-service-requests-api
- collection_type: postman
  name: Authorization Administration Logs Settings API
  slug: postman-1nce-settings-api
- collection_type: postman
  name: Authorization Administration Logs SIM Events API
  slug: postman-1nce-sim-events-api
- collection_type: postman
  name: Authorization Administration Logs SIM Extension API
  slug: postman-1nce-sim-extension-api
- collection_type: postman
  name: Authorization Administration Logs SIM Usage API
  slug: postman-1nce-sim-usage-api
- collection_type: postman
  name: Authorization Administration Logs SMS API
  slug: postman-1nce-sms-api
- collection_type: postman
  name: Authorization Administration Logs SMS by ICCID API
  slug: postman-1nce-sms-by-iccid-api
- collection_type: postman
  name: Authorization Administration Logs Volume Limits API
  slug: postman-1nce-volume-limits-api
- collection_type: postman
  name: Authorization Administration Logs Volume Top Up API
  slug: postman-1nce-volume-top-up-api
- collection_type: open
  name: Authorization Administration Logs API
  slug: open-1nce-administration-logs-api
- collection_type: open
  name: Authorization Administration Logs Agreements API
  slug: open-1nce-agreements-api
- collection_type: open
  name: Authorization
  slug: open-1nce-authorization-v2
- collection_type: open
  name: Authorization
  slug: open-1nce-authorization
- collection_type: open
  name: Authorization Administration Logs Bearer Authorization API
  slug: open-1nce-bearer-authorization-api
- collection_type: open
  name: Authorization Administration Logs Connectivity API
  slug: open-1nce-connectivity-api
- collection_type: open
  name: Authorization Administration Logs Device Inspector API
  slug: open-1nce-device-inspector-api
- collection_type: open
  name: Authorization Administration Logs Device Locator API
  slug: open-1nce-device-locator-api
- collection_type: open
  name: Authorization Administration Logs Devices API
  slug: open-1nce-devices-api
- collection_type: open
  name: Authorization Administration Logs General SIMs API
  slug: open-1nce-general-sims-api
- collection_type: open
  name: Authorization Administration Logs IoT Integrator API
  slug: open-1nce-iot-integrator-api
- collection_type: open
  name: Authorization Administration Logs Optimizer API
  slug: open-1nce-optimizer-api
- collection_type: open
  name: Order Management
  slug: open-1nce-order-management
- collection_type: open
  name: Authorization Administration Logs Orders API
  slug: open-1nce-orders-api
- collection_type: open
  name: 1NCE OS
  slug: open-1nce-os
- collection_type: open
  name: Authorization Administration Logs Plugin system API
  slug: open-1nce-plugin-system-api
- collection_type: open
  name: Product Information
  slug: open-1nce-product-information
- collection_type: open
  name: Authorization Administration Logs Products API
  slug: open-1nce-products-api
- collection_type: open
  name: Authorization Administration Logs Service Requests API
  slug: open-1nce-service-requests-api
- collection_type: open
  name: Authorization Administration Logs Settings API
  slug: open-1nce-settings-api
- collection_type: open
  name: Authorization Administration Logs SIM Events API
  slug: open-1nce-sim-events-api
- collection_type: open
  name: Authorization Administration Logs SIM Extension API
  slug: open-1nce-sim-extension-api
- collection_type: open
  name: SIM Management
  slug: open-1nce-sim-management-v2
- collection_type: open
  name: SIM Management
  slug: open-1nce-sim-management
- collection_type: open
  name: Authorization Administration Logs SIM Usage API
  slug: open-1nce-sim-usage-api
- collection_type: open
  name: Authorization Administration Logs SMS API
  slug: open-1nce-sms-api
- collection_type: open
  name: Authorization Administration Logs SMS by ICCID API
  slug: open-1nce-sms-by-iccid-api
- collection_type: open
  name: Support Management
  slug: open-1nce-support-management
- collection_type: open
  name: Authorization Administration Logs Volume Limits API
  slug: open-1nce-volume-limits-api
- collection_type: open
  name: Authorization Administration Logs Volume Top Up API
  slug: open-1nce-volume-top-up-api
common:
- group: build
  href: https://artifacts.apis.io/1nce/packages/1nce-packages.yml
  title: ''
  type: Packages
  url: packages/1nce-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.1nce.com/docs/connectivity-services/connectivity-services-data-services/data-services-apn
- group: design
  href: https://artifacts.apis.io/1nce/rules/1nce-rules.yml
  title: ''
  type: Spectral
  url: rules/1nce-rules.yml
- group: design
  href: https://artifacts.apis.io/1nce/rules/1nce-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/1nce-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/1nce/vocabulary/1nce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/1nce-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/1nce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/1nce/asyncapi/1nce-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/1nce-webhooks.yml
- group: design
  href: https://artifacts.apis.io/1nce/data-model/1nce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1nce-data-model.yml
- group: auth
  href: https://artifacts.apis.io/1nce/security/1nce-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/1nce-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/1nce/errors/1nce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1nce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1nce/conformance/1nce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1nce-conformance.yml
- group: agent
  href: https://artifacts.apis.io/1nce/llms/1nce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1nce-llms.txt
- group: auth
  href: https://artifacts.apis.io/1nce/well-known/1nce-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1nce-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/1nce/well-known/1nce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1nce-well-known.yml
- group: other
  href: https://artifacts.apis.io/1nce/hosts/1nce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/1nce-hosts.yml
- group: build
  href: https://artifacts.apis.io/1nce/integrations/1nce-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/1nce-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/1nce/vendors/1nce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/1nce-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.1nce.com/en-us/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.1nce.com/en-us/1nce-connect/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.1nce.com/en-us/resources/news
- group: company
  title: ''
  type: Website
  url: https://www.1nce.com/
- group: other
  href: https://artifacts.apis.io/1nce/capabilities/1nce-capability-edges.yml
  title: 1NCE Business Capability Map
  type: CapabilityMap
  url: capabilities/1nce-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/1nce/overview
- group: agent
  href: https://artifacts.apis.io/1nce/agentic-access/1nce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1nce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/1nce/security/1nce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/1nce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/1nce/security/1nce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1nce-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/1nce/authentication/1nce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1nce-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.1nce.com/en-us/
- group: docs
  title: ''
  type: Documentation
  url: https://help.1nce.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://help.1nce.com/dev-hub/reference/api-welcome
- group: docs
  title: ''
  type: Documentation
  url: https://help.1nce.com/dev-hub/reference/api-best-practices
- group: start
  title: 1NCE API Explorer v2
  type: Sandbox
  url: https://help.1nce.com/api/v2/
- group: docs
  title: 1NCE API Catalog (RFC 9727)
  type: Documentation
  url: https://help.1nce.com/.well-known/api-catalog
- group: start
  title: 1NCE Customer Portal
  type: Portal
  url: https://portal.1nce.com/
- group: start
  title: ''
  type: Signup
  url: https://portal.1nce.com/portal/customer/registration
- group: docs
  title: 1NCE REST API Feature
  type: Documentation
  url: https://www.1nce.com/en-us/1nce-connect/features/rest-api
- group: start
  title: 1NCE Connect
  type: Portal
  url: https://www.1nce.com/en-us/1nce-connect
- group: start
  title: 1NCE OS
  type: Portal
  url: https://www.1nce.com/en-us/1nce-os
- group: build
  title: IoT Cookbook
  type: CodeExamples
  url: https://www.1nce.com/en-us/resources/news/blog/iot-cookbook
- group: company
  title: ''
  type: Blog
  url: https://www.1nce.com/en-us/resources/news/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1NCE-GmbH
- group: build
  title: 1NCE IoT C SDK
  type: SDKs
  url: https://github.com/1NCE-GmbH/1nce-iot-c-sdk
- group: build
  title: FreeRTOS Blueprint
  type: CodeExamples
  url: https://github.com/1NCE-GmbH/blueprint-freertos
- group: build
  title: Zephyr RTOS Blueprint
  type: CodeExamples
  url: https://github.com/1NCE-GmbH/blueprint-zephyr
- group: build
  title: Arduino Blueprint
  type: CodeExamples
  url: https://github.com/1NCE-GmbH/blueprint-arduino
- group: build
  title: AWS IoT Core Device Onboarding
  type: CodeExamples
  url: https://github.com/1NCE-GmbH/1nce-iot-device-onboarding
- group: build
  title: CloudFormation Templates
  type: CodeExamples
  url: https://github.com/1NCE-GmbH/cfn-templates
- group: build
  title: 1NCE MCP Server
  type: Tools
  url: https://github.com/1NCE-GmbH/1nce-mcp-server
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/1nce-gmbh
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/1nce_iot
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@1nce_iot
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.1nce.com/en-us/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.1nce.com/en-us/legal/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.1nce.com/en-us/legal/imprint
- group: operate
  title: ''
  type: ContactForm
  url: https://www.1nce.com/en-us/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.1nce.com/en-us/support/faq
- group: docs
  title: API Best Practices
  type: Documentation
  url: https://help.1nce.com/dev-hub/reference/api-best-practices
- group: commercial
  href: https://artifacts.apis.io/1nce/plans/1nce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1nce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/1nce/rate-limits/1nce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1nce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1nce/finops/1nce-finops.yml
  title: ''
  type: FinOps
  url: finops/1nce-finops.yml
created: '2026-05-25T00:00:00.000Z'
description: 1NCE is a Cologne-headquartered global IoT connectivity provider best known for the IoT Lifetime Flat — a single one-time fee that bundles a multi-network SIM with 500 MB of data and 250 SMS over a 10-year subscription. The 1NCE Management API on api.1nce.com/management-api exposes the same surface as the customer portal across six product areas — Authorization, SIM Management (v1 and v2), Order Management, Product Information, Support Management, and 1NCE OS — with OAuth 2.0 bearer-token security and a public api-catalog document. 1NCE OS layers integration, device locator, inspector, optimizer, and partner-plugin services on top of the connectivity bundle, while the company's GitHub organization publishes the 1NCE IoT C SDK, FreeRTOS / Zephyr / Arduino blueprints, AWS IoT onboarding tooling, CloudFormation templates, and an MCP server for AI agent integration.
features:
- IoT Lifetime Flat — 500 MB data and 250 SMS over a 10-year subscription bundled with the SIM at a single one-time price (USD 14 per SIM under the standard tariff)
- Three SIM form factors — Business SIM (non-eUICC, USD 1), Industrial SIM (eUICC-capable, USD 2), and Industrial SIM Chip (eUICC, solderable, USD 2.50)
- Coverage in 170+ countries across 2G, 3G, 4G/LTE-M, and NB-IoT through Tier-1 partners including Deutsche Telekom, SoftBank, and China Telecom
- 1NCE Management API on api.1nce.com/management-api covering Authorization, SIM Management v1 and v2, Order Management, Product Information, Support Management, and 1NCE OS
- OAuth 2.0 client-credentials authorization via /oauth/token with bearer tokens for subsequent calls
- SIM lifecycle operations — list, retrieve, modify, transfer, status, connectivity info, connectivity reset, events, usage, data and SMS quotas, top-ups, auto-topup, volume limits, and extension
- SMS API for MT (mobile-terminated) and MO (mobile-originated) messages on each SIM with cancellation and delivery detail lookup
- 1NCE OS bundled platform — IoT Integrator (CoAP, UDP, LwM2M endpoints + PSK provisioning), Device Locator (positions, geofences), Device Inspector (device stats), Optimizer (payload compression and savings reporting), and Plugin system
- First-party AWS IoT Core integration with managed cloud parameters, restart, and test operations and the 1nce-iot-device-onboarding TypeScript project
- Ecosystem plugins for Datacake, Memfault, Mender, and Tartabit exposed through the 1NCE OS Plugin system
- Open-source 1NCE IoT C SDK with CoAP authentication, energy saver, and DTLS PSK helpers under MIT license
- Reference blueprints for FreeRTOS, Zephyr RTOS, and Arduino integrating the 1NCE SDK on constrained devices
- 1NCE MCP Server (Python) exposes the 1NCE Management API to LLM agents over Model Context Protocol
- CloudFormation templates for AWS deployments and public api-catalog discovery document under /.well-known/api-catalog (RFC 9727)
- 1NCE Customer Portal at portal.1nce.com with the same management surface available through the REST API
- High Data IoT add-on for fleets exceeding the Lifetime Flat allowance, 1NCE Fixers managed-support service, and 1NCE Premium Service
- Freedom to Switch (eUICC remote SIM provisioning) on Industrial SIMs allowing customers to change carrier profiles
- Self-service registration and provisioning workflow for new IoT projects with no monthly fee and a single upfront payment for the full subscription window
finops:
- has_sources: true
  method: derived
  name: 1NCE Finops
  primary_unit: sim
  service_category: ''
  slug: 1nce-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/1nce.png
json_schemas:
- name: 1NCE Device
  property_count: 5
  slug: 1nce-device
- name: 1NCE SIM
  property_count: 16
  slug: 1nce-sim
jsonld:
- class_count: 0
  name: 1Nce Context
  property_count: 11
  slug: 1nce-context
layout: provider
modified: '2026-05-25'
name: 1NCE
nav: Providers
network: true
overview: '1NCE publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Administration Logs API, Agreements API, Bearer Authorization API, and 19 more. Tagged areas include IoT, Connectivity, SIM, Cellular, and NB-IoT.


  The 1NCE catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  1NCE''s developer surface includes getting-started guide, support, pricing, authentication, developer portal, documentation, sandbox, and 53 more developer resources.'
plans:
- name: 1NCE Plans Pricing
  plan_count: 10
  slug: 1nce-plans-pricing
- name: 1NCE Price Estimates
  plan_count: 0
  slug: 1nce-price-estimates
random_paper: 39
rate_limits:
- limit_count: 3
  name: 1NCE Rate Limits
  slug: 1nce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: 1NCE — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: 1nce-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: 1NCE API Rules
  rule_count: 72
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 18
  slug: 1nce-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 20.4
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.19
  coverage:
    artifact_dirs: 37
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 54.1
    discoverability: 82.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 72.7
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/1nce/1nce-2026-06-20T162509.png
security:
- kind: authentication
  name: 1NCE Authentication
  slug: 1nce-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: 1NCE Domain Security
  slug: 1nce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 1NCE Vulnerability Disclosure
  slug: 1nce-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: 1nce-connectivity-reset-and-check
  slug: 1nce-connectivity-reset-and-check
  url: https://artifacts.apis.io/1nce/skills/1nce-connectivity-reset-and-check.md
- name: 1nce-create-lwm2m-action-and-check-status
  slug: 1nce-create-lwm2m-action-and-check-status
  url: https://artifacts.apis.io/1nce/skills/1nce-create-lwm2m-action-and-check-status.md
- name: 1nce-orders-create-and-retrieve
  slug: 1nce-orders-create-and-retrieve
  url: https://artifacts.apis.io/1nce/skills/1nce-orders-create-and-retrieve.md
slug: 1nce
tags:
- IoT
- Connectivity
- SIM
- Cellular
- NB-IoT
- LTE-M
- eUICC
- Edge
- Embedded
- Global Roaming
website: https://www.1nce.com/
---
