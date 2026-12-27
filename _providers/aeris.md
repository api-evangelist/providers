---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
api_count: 29
apis:
- description: The legacy SOAP/WSDL service portal API of the IoT Accelerator platform, covering subscription management, trigger and bundle package management, aggregated and subscription traffic, usage data downlo
  name: Aeris IoT Accelerator SOAP API
  slug: aeris-iot-accelerator-soap-api
- description: The Aeris-native SOAP web service used to provision, activate, suspend, cancel, retire and re-provision devices on the Aeris network, change rate plans and service profiles, update device attributes a
  name: Aeris AerAdmin Device Management API
  slug: aeris-aeradmin-device-management-api
- description: 'RESTful SMS and device-control API on the Aeris network: send mobile-terminated SMS, receive delivery notifications, receive and acknowledge mobile-originated SMS, reset network registration, retrieve'
  name: Aeris AerFrame Device Communication and Control API
  slug: aeris-aerframe-device-communication-and-control-api
- description: 'Web service interface for retrieving device traffic and billing data from the Aeris AerTraffic system: create online and scheduled report templates, poll report status, download online, scheduled and '
  name: Aeris AerTraffic Reports API
  slug: aeris-aertraffic-reports-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Get triggered actions filtered list, details and summary
  name: Aeris Actions API
  phrasing_intents:
  - id: listTriggeredActions
    intent: List actions triggered by rulesets
    question: Which actions were created by my business rulesets?
  - id: getTriggeredActionDetails
    intent: Get details of a triggered action
    question: What happened when a particular rule was triggered?
  - id: getTriggeredActionSummary
    intent: Summarize triggered actions over time
    question: How have my triggered actions trended in the last 24 hours?
  - id: AllSharedBundleConsumptionGet
    intent: List shared bundles
    question: Which shared bundles do I have access to?
  - id: SingleSharedBundleConsumptionGet
    intent: Get a shared bundle's details
    question: What are the details of one shared bundle?
  phrasing_ops: 5
  slug: aeris-actions-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Consumer and IoT profile activation code management
  name: Aeris Activation codes API
  phrasing_intents:
  - id: storeActivationCodes
    intent: Store activation codes for a locale
    question: How do I store activation codes for a specific locale?
  - id: listActivationCodes
    intent: List stored activation codes
    question: Which activation codes are stored for my organization?
  - id: getActivationCode
    intent: Get an activation code by entity ID
    question: How do I look up one activation code when I have its assigned entity ID?
  - id: deleteActivationCode
    intent: Delete an activation code
    question: How do I remove an activation code I no longer need?
  - id: updateActivationCode
    intent: Update an activation code
    question: Can I change the state of an activation code after it is stored?
  - id: listActivationCodesByJobId
    intent: List activation codes from a subscription request
    question: Which activation codes were created or used by a subscription request?
  - id: exportActivationCodes
    intent: Export activation codes with filters
    question: Can I export activation codes matching certain filters?
  - id: importActivationCodes
    intent: Import activation codes from a CSV
    question: How do I bulk import activation codes from a CSV file?
  phrasing_ops: 11
  slug: aeris-activation-codes-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Activities API from Aeris — 2 operation(s) for activities.
  name: Aeris Activities API
  phrasing_intents:
  - id: createIncidentActivity
    intent: Add an activity to an incident
    question: How do I log a new activity on an incident?
  - id: getIncidentActivityStatus
    intent: Get an activity's status
    question: What status is a specific activity on an incident in?
  - id: updateIncidentActivityStatus
    intent: Change an activity's status
    question: How do I move an activity on an incident to CREATED?
  phrasing_ops: 3
  slug: aeris-activities-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for Activity Logs
  name: Aeris Activity Logs API
  phrasing_intents:
  - id: getActivityLogsDeviceGroups
    intent: Search device group activity logs
    question: Who changed device group membership in my account last week?
  - id: getActivityLogsEvents
    intent: Search device event activity logs
    question: What lifecycle events happened on my devices recently?
  - id: getActivityLogsEventConfigs
    intent: Search event configuration activity logs
    question: Who changed event configurations in my account?
  - id: getActivityLogsEventPolicies
    intent: Search event policy activity logs
    question: Who changed event policies in my account?
  - id: exportActivityLogsEventPolicies
    intent: Export event policy activity logs as CSV
    question: Can I export event policy activity logs to a CSV file?
  - id: getActivityLogsApplications
    intent: Search application activity logs
    question: Who changed application activity logs in my account?
  - id: getActivityLogsProtectionPolicies
    intent: Search protection policy activity logs
    question: Who changed protection policies in my account?
  - id: getActivityLogsEnforcementRules
    intent: Search enforcement rule activity logs
    question: Who changed enforcement rules in my account?
  phrasing_ops: 10
  slug: aeris-activity-logs-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Aggregated traffics API from Aeris — 1 operation(s) for aggregated traffics.
  name: Aeris Aggregated traffics API
  phrasing_intents:
  - id: TopUsageSubscriptions
    intent: List subscriptions with the most traffic
    question: Which of my subscriptions used the most traffic over a period?
  phrasing_ops: 1
  slug: aeris-aggregated-traffics-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for Enforcement Applications
  name: Aeris Applications API
  phrasing_intents:
  - id: createApplication
    intent: Create an application
    question: How do I register a new application with Watchtower?
  - id: searchApplications
    intent: Search applications
    question: Which applications were created between two timestamps?
  - id: getApplication
    intent: Get an application
    question: What protocols and ports does a given application use?
  - id: updateApplication
    intent: Update an application
    question: How do I change the ports an application uses?
  - id: deleteApplication
    intent: Delete an application
    question: How do I remove an application?
  phrasing_ops: 5
  slug: aeris-applications-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Attachments API from Aeris — 4 operation(s) for attachments.
  name: Aeris Attachments API
  phrasing_intents:
  - id: getIncidentAttachments
    intent: List attachments on an incident
    question: What files were attached to an incident when it was created?
  - id: uploadIncidentAttachment
    intent: Attach a file to an incident
    question: How do I attach a file to an incident?
  - id: getIncidentAttachment
    intent: Download an incident attachment
    question: How do I download a file attached to an incident?
  - id: uploadIncidentActivityAttachment
    intent: Attach a file to an incident activity
    question: Can I attach a file to a specific activity on an incident?
  - id: getIncidentActivityAttachment
    intent: Download a file attached to an incident activity
    question: How do I download a file that was attached to a specific activity on an incident?
  phrasing_ops: 5
  slug: aeris-attachments-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for authentication and authorization.
  name: Aeris Auth API
  phrasing_intents:
  - id: postToken
    intent: Get a JWT access token
    question: How do I get an access token for the Aeris API?
  - id: getCerts
    intent: Get the signing public keys
    question: Where do I get the public keys to verify JWT signatures?
  phrasing_ops: 2
  slug: aeris-auth-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Cell Global Identities API from Aeris — 1 operation(s) for cell global identities.
  name: Aeris Cell Global Identities API
  phrasing_intents:
  - id: get-cell-global-identity-of-subscription
    intent: Get a subscription's cell global identity
    question: Which cell global identity is my subscription currently using?
  phrasing_ops: 1
  slug: aeris-cell-global-identities-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Data balances API from Aeris — 1 operation(s) for data balances.
  name: Aeris Data balances API
  phrasing_intents:
  - id: getDataBalanceBySubscription
    intent: Get a subscription's data balance
    question: How much data is left on a customer's mobile plan?
  phrasing_ops: 1
  slug: aeris-data-balances-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Device API
  name: Aeris Device API
  phrasing_intents:
  - id: listdevices
    intent: List devices in an organization
    question: Which devices are mapped to my organization?
  - id: deviceDetails
    intent: Get SIM and subscription details for a device
    question: What subscription and network session details does a device have?
  phrasing_ops: 2
  slug: aeris-device-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for Device Groups
  name: Aeris Device Groups API
  phrasing_intents:
  - id: createDeviceGroup
    intent: Create a device group
    question: How do I group together devices by manufacturer or model number?
  - id: getDeviceGroups
    intent: Search device groups
    question: Which device groups were created in a time window?
  - id: getDeviceGroup
    intent: Get a device group
    question: What devices are in a given device group?
  - id: updateDeviceGroup
    intent: Update a device group
    question: How do I change the devices in an existing group?
  - id: deleteDeviceGroup
    intent: Delete a device group
    question: How do I remove a device group?
  - id: exportDeviceGroups
    intent: Export device groups as CSV
    question: Can I download all device groups as a CSV?
  - id: exportDeviceGroupDevices
    intent: Export devices in a group as CSV
    question: Can I export the devices inside one device group to a CSV?
  phrasing_ops: 7
  slug: aeris-device-groups-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Device Reconnect API from Aeris — 1 operation(s) for device reconnect.
  name: Aeris Device Reconnect API
  phrasing_intents:
  - id: postDeviceReconnect
    intent: Request a subscription device reconnect
    question: How do I get a subscription's device reconnected?
  phrasing_ops: 1
  slug: aeris-device-reconnect-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: 'Endpoints for Devices (IMEI changes) and per-device deep forensics analytics: Data Transactions, Data Volume, DNS Queries, Destination Endpoints, IP Flow Metrics.'
  name: Aeris Devices API
  phrasing_intents:
  - id: getDevicesChanges
    intent: List IMEI changes across all devices
    question: Which devices changed their IMEI within a time range?
  - id: getDeviceChanges
    intent: Get one device's IMEI change history
    question: When did a specific device last change its IMEI?
  - id: getDeviceFlowAggregatesMetrics
    intent: Get hourly device network metrics over a time range
    question: Can I chart a device's data volume over the last 24 hours?
  - id: getDeviceFlowAggregatesTable
    intent: Break down a device's network flows
    question: Which servers did a device connect to most, and how much data did it send?
  - id: getDeviceDnsQueriesTable
    intent: List a device's DNS queries
    question: Which DNS servers did a device query, and were they public or private?
  - id: getDeviceIpFlows
    intent: Search a device's raw IP flows
    question: What were the source and destination IPs and ports of a device's network flows?
  phrasing_ops: 6
  slug: aeris-devices-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: eCO eIM order operations and job status
  name: Aeris Eim Eco Operation API
  phrasing_intents:
  - id: createAddEimOrder
    intent: Add an eSIM to an eIM
    question: How do I add an eSIM to an eIM?
  - id: createUpdateEimOrder
    intent: Update an eIM
    question: How do I update an eIM?
  - id: createDeleteEimOrder
    intent: Delete an eIM
    question: How do I delete an eIM?
  - id: createListEimOrder
    intent: List eIM orders
    question: Which eIM orders exist for an eSIM?
  - id: getEimEcoJobStatus
    intent: Check an eCO job's status
    question: Has my eCO job finished?
  phrasing_ops: 5
  slug: aeris-eimecooperation-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: eIM information
  name: Aeris Eim Info API
  phrasing_intents:
  - id: listEimInfos
    intent: List eIM information records
    question: What eIM information records are stored in the eIM info service?
  - id: getEimInfo
    intent: Get one eIM info record
    question: How do I fetch a single eIM info record by its entity ID?
  - id: getEuiccEims
    intent: List eIMs mapped to an eUICC
    question: Which eIMs are mapped to a given eUICC?
  phrasing_ops: 3
  slug: aeris-eiminfo-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for Enforcement Rules
  name: Aeris Enforcement Rules API
  phrasing_intents:
  - id: createEnforcementRule
    intent: Create an enforcement rule
    question: How do I create a rule that kills devices with malware?
  - id: searchEnforcementRules
    intent: Search enforcement rules
    question: Which enforcement rules were created in a time window?
  - id: getEnforcementRule
    intent: Get an enforcement rule
    question: What applications and malware protection does a given enforcement rule cover?
  - id: updateEnforcementRule
    intent: Update an enforcement rule
    question: How do I change the applications covered by an existing enforcement rule?
  - id: deleteEnforcementRule
    intent: Delete an enforcement rule
    question: How do I remove an enforcement rule?
  - id: activateEnforcementRule
    intent: Activate an enforcement rule
    question: How do I turn on an enforcement rule so it starts killing devices?
  - id: deactivateEnforcementRule
    intent: Deactivate an enforcement rule
    question: How do I pause an enforcement rule without deleting it?
  phrasing_ops: 7
  slug: aeris-enforcement-rules-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Enterprise API from Aeris — 6 operation(s) for enterprise.
  name: Aeris Enterprise API
  phrasing_intents:
  - id: getEnterprises
    intent: List my enterprises
    question: Which enterprises do I have in my account?
  - id: createEnterprise
    intent: Create an enterprise
    question: How do I create a new enterprise under a parent organization?
  - id: getEnterpriseDetails
    intent: Get an enterprise's details
    question: What are the details of a specific enterprise?
  - id: updateEnterprise
    intent: Update an enterprise
    question: How do I change an existing enterprise's details?
  - id: changeEnterpriseStatus
    intent: Provision an enterprise
    question: How do I move an enterprise from draft to ready?
  - id: getEnterpriseSubscriptionPackages
    intent: List an enterprise's subscription packages
    question: Which subscription packages belong to my enterprise?
  - id: createSubscriptionPackage
    intent: Create a subscription package for an enterprise
    question: How do I create a subscription package for an enterprise?
  - id: getEnterpriseOffers
    intent: List offers assigned to an enterprise
    question: Which offers are assigned to a parent enterprise?
  phrasing_ops: 9
  slug: aeris-enterprise-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The EnterpriseGroup API from Aeris — 1 operation(s) for enterprisegroup.
  name: Aeris Enterprise Group API
  phrasing_intents:
  - id: getEnterpriseGroupDetails
    intent: Get an enterprise group's details
    question: Which companies belong to a given enterprise group?
  - id: updateEnterpriseGroup
    intent: Replace an enterprise group's companies
    question: How do I change which companies are in an enterprise group?
  phrasing_ops: 2
  slug: aeris-enterprisegroup-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: eUICC Agreement
  name: Aeris Euicc Agreement API
  phrasing_intents:
  - id: storeEuiccAgreement_2
    intent: Create an eUICC agreement
    question: How do I create a new eUICC agreement for my organization?
  - id: listEuiccAgreements_2
    intent: List eUICC agreements
    question: Which eUICC agreements exist for my organization?
  - id: updateEuiccAgreement_2
    intent: Update an eUICC agreement
    question: How do I change the state of an existing eUICC agreement?
  - id: deleteEuiccAgreement_1
    intent: Delete an eUICC agreement
    question: How do I delete an eUICC agreement?
  - id: agreementWithDetails_2
    intent: Get an eUICC agreement
    question: What details are stored on a specific eUICC agreement?
  phrasing_ops: 5
  slug: aeris-euiccagreement-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for Awareness Event Policies
  name: Aeris Event Policies API
  phrasing_intents:
  - id: createEventPolicy
    intent: Create an event policy
    question: How do I watch certain alert types on a group of devices?
  - id: searchEventPolicies
    intent: Search event policies
    question: Which event policies watch a given alert type?
  - id: getEventPolicy
    intent: Get an event policy
    question: What device groups and event types does a policy cover?
  - id: updateEventPolicy
    intent: Update an event policy
    question: How do I change which alert types a policy watches?
  - id: deleteEventPolicy
    intent: Delete an event policy
    question: How do I stop watching alert types on a group of devices?
  - id: exportEventPolicies
    intent: Export event policies as CSV
    question: Can I export all event policies to a CSV file?
  phrasing_ops: 6
  slug: aeris-event-policies-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Signalling events for subscriptions.
  name: Aeris Events API
  phrasing_intents:
  - id: listSubscriptionEvents
    intent: List signalling events for IMSIs
    question: Which signalling events were raised for a given IMSI in the last day?
  - id: getSubscriptionEventDetails
    intent: Get a signalling event
    question: What triggered a particular signalling event for an IMSI?
  - id: updateEvents
    intent: Update statuses of several Watchtower events
    question: Can I close or reopen multiple Watchtower events at once?
  - id: getEvents
    intent: Search Watchtower events
    question: Which Watchtower events happened between two timestamps?
  - id: getEvent
    intent: Get a Watchtower event
    question: What details are recorded for one Watchtower event?
  - id: updateEvent
    intent: Update a Watchtower event
    question: Can I change the status of one Watchtower event?
  - id: exportEvents
    intent: Export Watchtower events as CSV
    question: Can I download Watchtower events as a CSV report?
  - id: getEventsMetrics
    intent: Get Watchtower event metrics
    question: How many Watchtower events happened per day or per threat level?
  phrasing_ops: 9
  slug: aeris-events-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for configuring Security Events
  name: Aeris Events Configuration API
  phrasing_intents:
  - id: getEventConfigs
    intent: List event configuration rules
    question: What event configuration rules are enabled on my account?
  - id: createEventSuppressionConfig
    intent: Create an event suppression config
    question: How do I stop Watchtower from alerting on an event type for a while?
  - id: getEventSuppressionConfigs
    intent: Get an event suppression config
    question: What period and devices does a specific event suppression config cover?
  - id: updateEventSuppressionConfigs
    intent: Update an event suppression config
    question: Can I change the period of an existing event suppression config?
  - id: deleteEventSuppressionConfigs
    intent: Delete an event suppression config
    question: How do I remove an event suppression config?
  phrasing_ops: 5
  slug: aeris-events-configuration-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: File Shares APIs are for user to get necessary file share info for creating or modifying a specification
  name: Aeris File Shares API
  phrasing_intents:
  - id: listFileShares
    intent: List file shares in an organization
    question: Which file shares exist in my organization?
  - id: getFileShare
    intent: Get a file share
    question: How do I look up one file share by ID?
  phrasing_ops: 2
  slug: aeris-file-shares-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for flows - IP flows/Blocked flows/Allowed traffic
  name: Aeris Flows API
  phrasing_intents:
  - id: getIPFlows
    intent: Search IP flows across the account
    question: Can I get an account-wide list of IP flows with enforcement policy context?
  - id: exportIPFlows
    intent: Export account IP flows as a scheduled report
    question: How do I export all IP flows across my account as a scheduled report?
  - id: searchBlockedFlows
    intent: Search blocked IP flows
    question: Which IP flows were blocked by a rule on my devices?
  - id: exportBlockedFlows
    intent: Export blocked IP flows as a CSV report
    question: How do I export blocked IP flows as a CSV report?
  - id: searchAllowedTraffic
    intent: Search allowed IP traffic
    question: Which IP traffic was allowed on my devices?
  - id: exportAllowedTraffic
    intent: Export allowed IP traffic as a CSV report
    question: How do I export allowed IP traffic as a CSV report?
  - id: getFlowAggregatesMetrics
    intent: Get daily aggregated security metrics
    question: What are my daily aggregated security metrics for a date range?
  phrasing_ops: 7
  slug: aeris-flows-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Watchtower Configuration APIs for Gateway management
  name: Aeris Gateway API
  phrasing_intents:
  - id: listGateways
    intent: List gateways for a company
    question: Which gateways are provisioned for my company?
  - id: provisionGateway
    intent: Provision a new gateway
    question: How do I add a new gateway to Watchtower?
  - id: getGateway
    intent: Get a gateway's details
    question: What are the details of a specific gateway?
  - id: updateGateway
    intent: Update a gateway's fields
    question: How do I change a gateway's firmware version?
  - id: deprovisionGateway
    intent: Deprovision a gateway
    question: How do I remove a gateway from Watchtower?
  - id: getGatewayHistory
    intent: Get a gateway's state-change history
    question: What state changes has a gateway gone through?
  - id: batchProvisionGateways
    intent: Provision many gateways at once
    question: Can I add a batch of gateways in one request?
  - id: batchDeprovisionGateways
    intent: Deprovision many gateways at once
    question: Can I remove several gateways in one request?
  phrasing_ops: 8
  slug: aeris-gateway-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: IMSI Range API
  name: Aeris Imsi Range API
  phrasing_intents:
  - id: listImsiRanges
    intent: List IMSI ranges for a scheme
    question: Which IMSI ranges are mapped to my scheme?
  - id: getImsiInfo
    intent: Get details of an IMSI range
    question: What does a particular IMSI range cover?
  phrasing_ops: 2
  slug: aeris-imsirange-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Incidents API from Aeris — 5 operation(s) for incidents.
  name: Aeris Incidents API
  phrasing_intents:
  - id: searchIncidents
    intent: Search recent incidents
    question: How do I find recent incidents in a time range?
  - id: listIncidents
    intent: List up to 200 recent incidents
    question: What are the most recent incidents in my organization?
  - id: createIncident
    intent: Create an incident in Ticketing Service
    question: How do I log a new incident in the ticketing system?
  - id: getIncident
    intent: Get an incident with its activities
    question: What are all the activities and attachments on a specific incident?
  - id: getIncidentStatus
    intent: Get an incident's current status
    question: What is the current status of a given incident?
  - id: updateIncidentStatus
    intent: Change an incident's status
    question: How do I mark an incident as resolved?
  - id: getVIPIncidentCount
    intent: Count VIP incidents for an organization
    question: How many VIP incidents has my organization had this month?
  phrasing_ops: 7
  slug: aeris-incidents-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Invoices API from Aeris — 2 operation(s) for invoices.
  name: Aeris Invoices API
  phrasing_intents:
  - id: QueryInvoices
    intent: List invoice data files
    question: Which invoice data files are available to download?
  - id: DeleteInvoice
    intent: Delete an invoice data file
    question: How do I delete an invoice data file by name?
  - id: DownloadInvoice
    intent: Download an invoice data file
    question: How do I download an invoice data file by id?
  phrasing_ops: 3
  slug: aeris-invoices-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Locale
  name: Aeris Locale API
  phrasing_intents:
  - id: getLocale
    intent: Get a locale in a localization table
    question: What language and region settings does a specific locale use?
  - id: deleteLocalizationTableItem_1
    intent: Delete a locale from a localization table
    question: How do I remove a language locale from a localization table?
  - id: updateLocalizationTableItem_1
    intent: Update a locale in a localization table
    question: How do I change the language name or features of a locale?
  - id: addLocalizationTableItems_1
    intent: Add locales to a localization table
    question: How do I add new language locales to a localization table?
  - id: listLocalizationTableItem
    intent: List locales in a localization table
    question: Which locales are defined in a localization table?
  phrasing_ops: 5
  slug: aeris-locale-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Localization API from Aeris — 19 operation(s) for localization.
  name: Aeris Localization API
  phrasing_intents:
  - id: allocateProfilesV1
    intent: Allocate a subscription profile to an eUICC
    question: How do I allocate a subscription profile to an M2M eUICC for a locale?
  - id: prepareEsimProfileV1
    intent: Prepare consumer or IoT eSIM profiles
    question: How do I prepare consumer or IoT eSIM profiles for an eUICC agreement?
  - id: getEuiccV1
    intent: Get an eUICC's details
    question: What are the basic details of a given eUICC?
  - id: prepareUnlinkedEsimProfileV1
    intent: Prepare unlinked consumer eSIM profiles
    question: How do I prepare unlinked consumer eSIM profiles for an eUICC agreement?
  - id: getEuiccExtendedV1
    intent: Get extended details for an eUICC
    question: Can I get extended details for an eUICC, like its service contract?
  - id: getListLocaleV1
    intent: List locales in a localization table
    question: Which locales are available in a localization table?
  - id: localizeV1
    intent: Localize an eUICC to a locale
    question: How do I localize an eUICC to a specific locale?
  - id: delocalizeV1
    intent: Delocalize an eUICC
    question: How do I delocalize an eUICC so it can be used elsewhere?
  phrasing_ops: 19
  slug: aeris-localization-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Localization table
  name: Aeris Localization Table API
  phrasing_intents:
  - id: storeLocalizationTable_1
    intent: Create a localization table
    question: How do I add a new eUICC charging table to an organization?
  - id: listLocalizationTables_1
    intent: List an organization's localization tables
    question: Which eUICC charging tables exist for my organization?
  - id: deleteLocalizationTable_1
    intent: Delete a localization table
    question: How do I remove an eUICC charging table?
  - id: getLocalizationTable_1
    intent: Get a localization table
    question: What charging type does a specific localization table use?
  - id: updateLocalizationTable_1
    intent: Update a localization table's name and charging type
    question: Can I rename an existing localization table?
  phrasing_ops: 5
  slug: aeris-localizationtable-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for Location Lists
  name: Aeris Location Lists API
  phrasing_intents:
  - id: createLocationList
    intent: Create a location list
    question: How do I create a list of locations for a device group?
  - id: searchLocationLists
    intent: Search location lists
    question: Which location lists exist for my device groups?
  - id: suggestLocationListEntries
    intent: Suggest locations for a list
    question: How can I suggest locations for a device group list?
  - id: getLocationList
    intent: Get a location list
    question: What entries are in a location list?
  - id: updateLocationList
    intent: Update a location list
    question: Can I change the entries in an existing location list?
  - id: deleteLocationList
    intent: Delete a location list
    question: How do I delete a location list?
  phrasing_ops: 6
  slug: aeris-location-lists-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Login API from Aeris — 3 operation(s) for login.
  name: Aeris Login API
  phrasing_intents:
  - id: reissueToken
    intent: Reissue an expired access token
    question: How do I get a fresh access token after mine expired?
  - id: formLoginV1
    intent: Sign in with username and password
    question: How do I authenticate a user with a username and password?
  - id: formLoginV1_1
    intent: Sign in to the API
    question: How do I authenticate a user with email and password?
  phrasing_ops: 3
  slug: aeris-login-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Manage rulesets and its life-cycle status
  name: Aeris Management API
  phrasing_intents:
  - id: createRuleset
    intent: Create a ruleset
    question: How do I create a new ruleset for my subscriptions?
  - id: listRuleSets
    intent: List rulesets
    question: Which rulesets are defined in my Aeris account?
  - id: getRuleSetDetails
    intent: Get a ruleset's details
    question: What conditions and targets does a particular ruleset use?
  - id: updateRuleset
    intent: Update an enabled ruleset
    question: Can I change the rule definitions on a ruleset that is already enabled?
  - id: deleteRuleset
    intent: Delete a ruleset
    question: How do I delete a ruleset I no longer use?
  - id: saveAsDraftRuleSet
    intent: Save a ruleset as a draft
    question: Can I save a ruleset as a draft before publishing it?
  - id: updateRulesetStatus
    intent: Enable, disable or draft a ruleset
    question: How do I disable a ruleset without deleting it?
  phrasing_ops: 7
  slug: aeris-management-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Monitoring API from Aeris — 1 operation(s) for monitoring.
  name: Aeris Monitoring API
  phrasing_intents:
  - id: echo
    intent: Echo a message back to test connectivity
    question: Is the monitoring API up and responding right now?
  phrasing_ops: 1
  slug: aeris-monitoring-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: MSISDN Pool API
  name: Aeris Msisdn Pool API
  phrasing_intents:
  - id: listMsisdnPools
    intent: List MSISDN pools for a scheme
    question: Which MSISDN pools are mapped to a scheme ID?
  - id: getMsisdnPool
    intent: Get an MSISDN pool
    question: What numbers are in a particular MSISDN pool?
  phrasing_ops: 2
  slug: aeris-msisdnpool-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: MSISDN Range API
  name: Aeris Msisdn Range API
  phrasing_intents:
  - id: listMsisdnRanges
    intent: List MSISDN ranges for a pool
    question: Which MSISDN ranges are assigned to a number pool?
  - id: getMsisdnRangeInfo
    intent: Get details of an MSISDN range
    question: What numbers are in a specific MSISDN range?
  phrasing_ops: 2
  slug: aeris-msisdnrange-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Network group API from Aeris — 1 operation(s) for network group.
  name: Aeris Network group API
  phrasing_intents:
  - id: getNetworkGroups
    intent: List network groups
    question: Which network groups exist in my enterprise?
  phrasing_ops: 1
  slug: aeris-network-group-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Number scheme API
  name: Aeris Number Scheme API
  phrasing_intents:
  - id: listNumberSchemes
    intent: List number schemes
    question: Which number schemes are mapped to my organization?
  - id: getNumberSchemeInfo
    intent: Get a number scheme's details
    question: What does a specific number scheme contain?
  phrasing_ops: 2
  slug: aeris-numberscheme-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Operator network nodes API from Aeris — 1 operation(s) for operator network nodes.
  name: Aeris Operator network nodes API
  phrasing_intents:
  - id: getNetworkNodes
    intent: List network nodes grouped by geo-redundancy
    question: Which network nodes are configured with ICR for active-active mode?
  phrasing_ops: 1
  slug: aeris-operator-network-nodes-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Operator networks API from Aeris — 1 operation(s) for operator networks.
  name: Aeris Operator networks API
  phrasing_intents:
  - id: listOperatorNetworks
    intent: List operator networks
    question: Which operator networks can I use with my token?
  phrasing_ops: 1
  slug: aeris-operator-networks-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Order API from Aeris — 11 operation(s) for order.
  name: Aeris Order API
  phrasing_intents:
  - id: euiccOrder
    intent: Order eUICC subscriptions
    question: How do I order eUICC subscriptions for my organization?
  - id: simStockOrder
    intent: Order SIM stock
    question: How do I order a stock shipment of SIM cards?
  - id: euiccStockOrder
    intent: Order eUICC stock
    question: How do I order eUICC stock for an operator?
  - id: rejectOrder
    intent: Reject a pending order
    question: How do I reject an order that is still waiting for approval?
  - id: approveOrder
    intent: Approve a pending order
    question: How do I approve an order that is pending approval?
  - id: getPendingOrderApprovals
    intent: List orders pending approval
    question: Which subscription orders are waiting for my approval?
  - id: simStockOrderMetaData
    intent: Get metadata for SIM stock orders
    question: What values can I pick for a SIM stock order?
  - id: simOrderMetaData
    intent: Get metadata for SIM orders
    question: What service contracts and SIM specifications can I order?
  phrasing_ops: 11
  slug: aeris-order-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Order management APIs.
  name: Aeris Order management API
  phrasing_intents:
  - id: getOrderList
    intent: List orders
    question: What orders have I placed?
  - id: postOrder
    intent: Create an order
    question: How do I order a new network resource?
  - id: getOrderById
    intent: Get an order
    question: What are the details of one order?
  - id: deleteOrderById
    intent: Delete a draft or canceled order
    question: Can I delete an order that is still a draft?
  - id: patchOrderById
    intent: Update an unfilled order
    question: Can I partially update an order that hasn't been fulfilled?
  - id: postOrderActionById
    intent: Submit, approve or cancel an order
    question: How do I submit an order for approval?
  - id: getApprovalList
    intent: List orders awaiting approval
    question: Which orders are waiting for approval?
  - id: getRevisionList
    intent: List order revisions
    question: What revisions have been made to my orders?
  phrasing_ops: 9
  slug: aeris-order-management-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Organization Signaling Aggregations APIs.
  name: Aeris Organization Signaling Reports API
  phrasing_intents:
  - id: QueryTrafficUsages
    intent: Get aggregated signaling traffic usage
    question: How much signaling traffic did my organization use today?
  phrasing_ops: 1
  slug: aeris-organization-signaling-reports-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Products API from Aeris — 4 operation(s) for products.
  name: Aeris Products API
  phrasing_intents:
  - id: updateProduct
    intent: Update a company's product
    question: How do I change the price of a product for a company?
  - id: createProduct
    intent: Create a product for a company
    question: How do I add a new product to a company?
  - id: getProductsByCompany
    intent: List a company's products
    question: What products does a company offer?
  - id: getProductById
    intent: Get one product of a company
    question: Can I fetch a single product by its ID for a company?
  - id: getProductPropertyValues
    intent: List valid product property values
    question: What property values can I set on a company's products?
  phrasing_ops: 5
  slug: aeris-products-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for Enforcement Protection Policies
  name: Aeris Protection Policies API
  phrasing_intents:
  - id: createProtectionPolicy
    intent: Create a protection policy
    question: How do I block traffic to a set of endpoints with a new protection policy?
  - id: searchProtectionPolicies
    intent: Search protection policies
    question: Which protection policies blocked traffic to a domain between two times?
  - id: getProtectionPolicy
    intent: Get a protection policy
    question: What endpoints and ports does a given protection policy cover?
  - id: updateProtectionPolicy
    intent: Update a protection policy
    question: How do I change the enforcement type of an existing protection policy?
  - id: deleteProtectionPolicy
    intent: Delete a protection policy
    question: How do I remove a protection policy?
  phrasing_ops: 5
  slug: aeris-protection-policies-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Purchases API from Aeris — 5 operation(s) for purchases.
  name: Aeris Purchases API
  phrasing_intents:
  - id: getPurchase
    intent: Get one purchase of a subscription
    question: How do I look up a single purchase on a subscription?
  - id: purchaseFree
    intent: Purchase a free product
    question: How do I give a customer a free product?
  - id: refundPurchase
    intent: Refund a subscription purchase
    question: How do I refund a purchase on a subscription?
  - id: deleteBucket
    intent: Delete a purchase bucket
    question: How do I delete a bucket of purchases on a subscription?
  - id: getPurchasesBySubscription
    intent: List purchases of a subscription
    question: What purchases have been made on a subscription?
  - id: purchase
    intent: Purchase a product
    question: How do I buy a product for a subscription?
  phrasing_ops: 6
  slug: aeris-purchases-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The querySMS API from Aeris — 1 operation(s) for querysms.
  name: Aeris Query SMS API
  phrasing_intents:
  - id: querySMS
    intent: Check the delivery status of an SMS
    question: Has my SMS been delivered to the recipient?
  phrasing_ops: 1
  slug: aeris-querysms-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for Rate Limiters
  name: Aeris Rate Limiters API
  phrasing_intents:
  - id: createRateLimiter
    intent: Create rate limiter definitions
    question: How do I define a new rate limiter for my account?
  - id: searchRateLimiters
    intent: Search rate limiters
    question: Which rate limiters exist for my account?
  - id: getRateLimiter
    intent: Get a rate limiter by ID
    question: What upstream and downstream rates does a rate limiter have?
  - id: updateRateLimiter
    intent: Update a rate limiter
    question: How do I change the upstream or downstream rate of a limiter?
  - id: deleteRateLimiter
    intent: Delete a rate limiter
    question: How do I remove a rate limiter I no longer need?
  phrasing_ops: 5
  slug: aeris-rate-limiters-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Recurring purchases API from Aeris — 4 operation(s) for recurring purchases.
  name: Aeris Recurring purchases API
  phrasing_intents:
  - id: pauseRecurringPurchase
    intent: Pause or resume a subscription's recurring purchases
    question: How do I pause a subscription's recurring purchases?
  - id: freeRecurringPurchases
    intent: Make a subscription's recurring purchases free
    question: How do I make a subscription's recurring purchases free?
  - id: getRecurringPurchasesBySubscription
    intent: List a subscription's active recurring purchases
    question: What recurring purchases are still active on a subscription?
  - id: deleteRecurringPurchase
    intent: Cancel a recurring purchase
    question: How do I cancel one recurring purchase of a subscription?
  phrasing_ops: 4
  slug: aeris-recurring-purchases-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Reports API from Aeris — 4 operation(s) for reports.
  name: Aeris Reports API
  phrasing_intents:
  - id: QueryReports
    intent: List data usage reports
    question: Which data usage reports are available for my customer?
  - id: DownloadReport
    intent: Download a data usage report
    question: How do I download a data usage report file?
  - id: getAllDataUsageReports
    intent: Get aggregated data usage reports
    question: How much data has each of my IMSIs used?
  - id: getAllSmsUsageReports
    intent: Get aggregated SMS usage reports
    question: How many SMS messages has each of my IMSIs sent?
  phrasing_ops: 4
  slug: aeris-reports-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Requests API from Aeris — 2 operation(s) for requests.
  name: Aeris Requests API
  phrasing_intents:
  - id: create-subscriptions-history-request
    intent: Request subscription change history
    question: How do I get the change history for a batch of subscriptions?
  - id: get-subscriptions-history
    intent: Get subscription change history results
    question: Where do I fetch the subscription change history results once my request is ready?
  phrasing_ops: 2
  slug: aeris-requests-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Inventory queries for network resources
  name: Aeris Resource Inventory API
  phrasing_intents:
  - id: getESMProfileListArray
    intent: List ESM profiles
    question: Which ESM profiles are configured for my network?
  - id: getESMProfile
    intent: Get an ESM profile
    question: What settings does a particular ESM profile contain?
  - id: getESMContextListArray
    intent: List ESM contexts
    question: Which ESM contexts exist for my network?
  - id: getESMContext
    intent: Get an ESM context
    question: What does a specific ESM context define for my network?
  - id: getPDPContextListArray
    intent: List PDP context profiles
    question: Which PDP context profiles are available?
  - id: getPDPContextProfiles
    intent: Get a PDP context profile
    question: What settings does a given PDP context profile have?
  - id: getESMContextQOSListArray
    intent: List ESM context QoS profiles
    question: Which QoS profiles apply to ESM contexts?
  - id: getEsmContextQos
    intent: Get an ESM context QoS profile
    question: What QoS settings apply to a specific ESM context?
  phrasing_ops: 28
  slug: aeris-resource-inventory-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The retrieveSMS API from Aeris — 1 operation(s) for retrievesms.
  name: Aeris Retrieve SMS API
  phrasing_intents:
  - id: retrieveSMS
    intent: Retrieve SMS messages sent to a web app
    question: How do I read SMS messages sent to my web application?
  phrasing_ops: 1
  slug: aeris-retrievesms-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for downloading Scheduled Reports
  name: Aeris Scheduled Reports API
  phrasing_intents:
  - id: getScheduledReport
    intent: Check a scheduled report's status
    question: Has my scheduled report finished processing?
  phrasing_ops: 1
  slug: aeris-scheduled-reports-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoints for Security Reports
  name: Aeris Security Report API
  phrasing_intents:
  - id: getSecurityReportPDF
    intent: Download the monthly security report as PDF
    question: Can I download the full Watchtower security report for a month as a PDF?
  - id: getSecurityReportSummary
    intent: Get the summary of the monthly security report
    question: What does the summary section of my monthly security report say?
  - id: getSecurityReportDetail
    intent: Get the details of the monthly security report
    question: What are the detailed findings in my monthly security report?
  - id: getSecurityReportDevice
    intent: Get device location tables from the security report
    question: Which devices were found in which locations in my monthly report?
  - id: getSecurityReportEndpoint
    intent: Get endpoint location tables from the security report
    question: Which endpoints were found in which locations in my monthly report?
  - id: getSecurityReportAppendix
    intent: Search the security report appendix
    question: Can I search the security report appendix for a specific device or protocol?
  - id: exportSecurityReportAppendix
    intent: Export the security report appendix
    question: Can I export the security report appendix for a month to a file?
  phrasing_ops: 7
  slug: aeris-security-report-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The SIM specification API from Aeris — 1 operation(s) for sim specification.
  name: Aeris SIM specification API
  phrasing_intents:
  - id: getSimSpecifications
    intent: List SIM specifications
    question: Which SIM specifications are available to my enterprise?
  phrasing_ops: 1
  slug: aeris-sim-specification-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Specification Management APIs are for user to get specifications info
  name: Aeris Specifications API
  phrasing_intents:
  - id: listSpecifications
    intent: List DCP specifications
    question: Which DCP specifications are available?
  - id: getSpecificationDetails
    intent: Get a DCP specification
    question: How do I view the details of one DCP specification?
  phrasing_ops: 2
  slug: aeris-specifications-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: 'Custom fields are user-defined key-value pairs. They can be used for advanced filtering capabilities on single subscriptions as well as batch jobs. Custom fields can be created, modified and attached '
  name: Aeris Subscription Custom Fields API
  phrasing_intents:
  - id: create-custom-field
    intent: Create a subscription custom field
    question: How do I add a custom field to subscriptions?
  - id: get-custom-fields
    intent: List subscription custom fields
    question: Which custom fields are defined for subscriptions?
  - id: update-custom-field
    intent: Update a custom field's predefined values
    question: How do I change the allowed values of an existing custom field?
  - id: delete-custom-field
    intent: Delete a custom field
    question: How do I remove a custom field from subscriptions?
  - id: request-custom-field-update
    intent: Update custom field values across subscriptions
    question: How do I change a custom field value on many subscriptions at once?
  phrasing_ops: 5
  slug: aeris-subscription-custom-fields-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Subscription management - additional functions API from Aeris — 12 operation(s) for subscription management - additional functions.
  name: Aeris Subscription management - additional functions API
  phrasing_intents:
  - id: SubscriptionOwnerChange
    intent: Request a change of subscription owner
    question: How do I transfer ownership of a subscription to another customer?
  - id: SubscriptionPackageChange
    intent: Request a change of subscription package
    question: How do I upgrade or downgrade a subscription's package?
  - id: SubscriptionStateChange
    intent: Request a change of subscription state
    question: How do I suspend or reactivate a subscription?
  - id: SubscriptionRegionChange
    intent: Request a change of subscription region
    question: How do I move a subscription to a different region?
  - id: SubscriptionArpChange
    intent: Change a subscription's alternative roaming provider
    question: How do I change which alternative roaming provider a subscription uses?
  - id: AvailableRegionsQuery
    intent: List regions a subscription can be moved to
    question: Which regions can I move a subscription to?
  - id: getSimsById
    intent: Look up SIMs by IMSI, MSISDN, IMEI or ICC
    question: How do I find SIMs by IMSI or MSISDN?
  - id: getSims
    intent: List SIMs by customer label
    question: Which SIMs belong to a customer label?
  phrasing_ops: 12
  slug: aeris-subscription-management-additional-functions-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Subscription Search API API from Aeris — 1 operation(s) for subscription search api.
  name: Aeris Subscription Search API
  phrasing_intents:
  - id: postDetails
    intent: Search subscriptions by identifier
    question: How do I find subscriptions by IMSI, ICC or MSISDN?
  - id: getDetails
    intent: Search subscriptions by label or company
    question: How do I find subscriptions by label?
  phrasing_ops: 2
  slug: aeris-subscription-search-api-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The SubscriptionInventory API from Aeris — 12 operation(s) for subscriptioninventory .
  name: Aeris Subscription Inventory API
  phrasing_intents:
  - id: getSubscriptionRequest
    intent: Get one subscription request
    question: What are the details of a single subscription request?
  - id: getSubscriptionRequestIds
    intent: Find subscription request IDs
    question: How do I find subscription request IDs matching certain states?
  - id: getSubscriptionDetailsBySecondarykey
    intent: Get subscription details by secondary key (deprecated)
    question: Can I still look up a subscription by its company ID using the older endpoint?
  - id: fetchReturnedMsisdnRanges
    intent: Query returned MSISDN ranges
    question: Which MSISDN ranges were returned by an operator in a date range?
  - id: disabledSubscriptionApns
    intent: Disable APNs for subscriptions
    question: How do I disable certain APNs for a set of subscriptions?
  - id: activateSubscription
    intent: Activate a subscription
    question: How do I activate a subscription with a new MSISDN?
  - id: suspendSubscription
    intent: Suspend a subscription
    question: How do I suspend a subscription so it gets a longer grace period?
  - id: reassignMsisdn
    intent: Reassign a number into a paused subscription
    question: How do I move a mobile number from one subscription to a new paused one?
  phrasing_ops: 12
  slug: aeris-subscriptioninventory-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Subscriptions API from Aeris — 2 operation(s) for subscriptions.
  name: Aeris Subscriptions API
  phrasing_intents:
  - id: getSubscription
    intent: Get a subscription
    question: How do I look up a subscription by its ID?
  - id: resetSubscription
    intent: Reset a subscription
    question: How do I reset a subscription back to its initial state?
  phrasing_ops: 2
  slug: aeris-subscriptions-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The TAC Codes API from Aeris — 2 operation(s) for tac codes.
  name: Aeris TAC Codes API
  phrasing_intents:
  - id: searchTACCodes
    intent: Search TAC codes across devices
    question: How many devices use a particular TAC code?
  - id: getTACCodesSummary
    intent: Summarise TAC code distributions
    question: What percentage of my devices have known TAC codes?
  phrasing_ops: 2
  slug: aeris-tac-codes-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: Endpoint to Acquire and Revoke Token
  name: Aeris Token API
  phrasing_intents:
  - id: getToken
    intent: Get an access token for Watchtower
    question: How do I get an access token for the Watchtower API?
  - id: getAuthorizedAccounts
    intent: List managed enterprise accounts
    question: Which managed enterprise accounts does my partner account have access to?
  phrasing_ops: 2
  slug: aeris-token-api
- baseURL: https://iot-api.aeris.com
  baseurl_source: declared
  description: The Usages API from Aeris — 2 operation(s) for usages.
  name: Aeris Usages API
  phrasing_intents:
  - id: QueryUsage
    intent: List usage data files
    question: Which usage data files are available to download?
  - id: DownloadUsage
    intent: Download a usage data file
    question: How do I download the usage data file for a customer?
  phrasing_ops: 2
  slug: aeris-usages-api
- baseURL: https://iot-api.aeris.net
  baseurl_source: declared
  description: The Send SMS API from Aeris — 1 operation(s) for send sms.
  name: Aeris Send SMS API
  phrasing_intents:
  - id: sendSMS
    intent: Send an SMS to one or more devices
    question: How do I send an SMS to a device from my IoT accelerator?
  phrasing_ops: 1
  slug: aeris-send-sms-api
artifact_total: 87
asyncapis:
- description: ''
  name: Aeris Stomp Notifications
  slug: aeris-stomp-notifications
common:
- group: operate
  href: https://artifacts.apis.io/aeris/rate-limits/aeris-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aeris-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/aeris/capabilities/aeris-capability-edges.yml
  title: Aeris Business Capability Map
  type: CapabilityMap
  url: capabilities/aeris-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/aeris/overlays/aeris-iot-accelerator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeris-iot-accelerator-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.aeris.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://iotdeveloper.aeris.net/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://iotdeveloper.aeris.net/hc/en-us/articles/25348533091228-IoT-Accelerator-REST-API
- group: docs
  title: ''
  type: APIReference
  url: https://iotdeveloper.aeris.net/hc/en-us/sections/25346615432988-IoT-Accelerator-APIs
- group: start
  title: ''
  type: GettingStarted
  url: https://iotdeveloper.aeris.net/hc/en-us/articles/25348523998748-API-Quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://support.aeris.net/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.aeris.com/resource-library/?_types=blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aeristhings
- group: start
  title: ''
  type: SignUp
  url: https://iot.aeris.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aeris.com/legal/services-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aeris.com/legal/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://storage.googleapis.com/iota_devportal/assets/dev_app_pmcoll_iota_rest_api.zip
- group: auth
  title: ''
  type: Compliance
  url: https://www.aeris.com/trust-center/aeris-certifications/
- group: auth
  href: https://artifacts.apis.io/aeris/security/aeris-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aeris-trust-center.yml
- group: build
  href: https://artifacts.apis.io/aeris/packages/aeris-packages.yml
  title: ''
  type: Packages
  url: packages/aeris-packages.yml
- group: build
  href: https://artifacts.apis.io/aeris/packages/aeris-packages.yml
  title: ''
  type: SDKs
  url: packages/aeris-packages.yml
- group: design
  href: https://artifacts.apis.io/aeris/conformance/aeris-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aeris-conformance.yml
- group: design
  href: https://artifacts.apis.io/aeris/lifecycle/aeris-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aeris-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aeris/lifecycle/aeris-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aeris-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/aeris/llms/aeris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeris-llms.txt
- group: agent
  href: https://artifacts.apis.io/aeris/mcp/aeris-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aeris-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/aeris/plans/aeris-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aeris-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aeris/security/aeris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeris-domain-security.yml
- group: design
  href: https://artifacts.apis.io/aeris/asyncapi/aeris-stomp-notifications.yml
  title: ''
  type: Webhooks
  url: asyncapi/aeris-stomp-notifications.yml
- group: agent
  href: https://artifacts.apis.io/aeris/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/aeris/terms/aeris-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aeris-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aeris/privacy/aeris-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aeris-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aeris/compliance/aeris-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aeris-compliance.yml
- group: other
  href: https://artifacts.apis.io/aeris/eligibility/aeris-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aeris-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aeris/ai-preferences/aeris-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aeris-ai-preferences.yml
created: '2026-09-10'
description: Aeris is a cellular IoT connectivity company, founded in 1992 and headquartered in San Jose, California, that operates a global network and connectivity management platform purpose-built for machines rather than phones. Aeris provides SIM and eSIM/eUICC lifecycle management, device provisioning and activation, rate-plan and bundle management, usage and signalling analytics, SMS messaging, and IoT security monitoring to automotive, utilities, logistics, medical-device and industrial customers. In February 2023 Aeris acquired Ericsson's IoT Accelerator and Connected Vehicle Cloud businesses, and the IoT Accelerator platform now runs under the Aeris name and serves the bulk of its published API surface alongside the older Aeris-native AerAdmin, AerFrame and AerTraffic connectivity APIs and the Aeris IoT Watchtower security API.
finops:
- has_sources: true
  method: derived
  name: Aeris Finops
  primary_unit: ''
  service_category: ''
  slug: aeris-finops
  template: true
image: https://www.aeris.com/wp-content/uploads/cropped-Favicon-16x16-1-192x192.png
layout: provider
mcp_servers:
- description: MCP server; 10 tools listed. A candidate, not confirmed as published by the provider.
  name: Aeris MCP Server
  slug: aeris-mcp-yml
modified: '2026-09-16'
name: Aeris
nav: Providers
network: true
overview: 'Aeris publishes 29 API contracts, indexed on the [APIs.io](https://apis.io/) network as 72 APIs, including Actions API, Activation codes API, Activities API, and 69 more. Tagged areas include IoT, Cellular Connectivity, M2M, eSIM, and SIM Management.


  The Aeris catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Aeris'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 27 more developer resources.'
plans:
- name: Aeris Plans Pricing
  plan_count: 0
  slug: aeris-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 44
  name: Aeris Rate Limits
  slug: aeris-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Aeris API Rules
  rule_count: 64
  severity_counts:
    error: 39
    hint: 0
    info: 9
    warn: 16
  slug: aeris-rules
scopes:
- name: Aeris Scopes
  scope_count: 71
  slug: aeris-scopes
  summary_line: 71 scopes · password/clientCredentials
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.4
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 56.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.93
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 57.8
    developer_ergonomics: 69.2
    discoverability: 71.4
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.9
  provenance:
    conformance: first-party
    contracts:
      callable: 97.1
      derived: 0
      marker_coverage: 0.0
      total: 68
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/aeris/aeris-2026-10-11T092925.png
security:
- kind: authentication
  name: Aeris Authentication
  slug: aeris-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Aeris Domain Security
  slug: aeris-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Aeris Trust Center
  slug: aeris-trust-center
  summary_line: ISO/IEC 27001:2022, ISO 9001:2015, M2M Service Provider Registration
skill_count: 5
skills:
- name: aeris-authenticate-to-the-iot-accelerator-api
  slug: aeris-authenticate-to-the-iot-accelerator-api
  url: https://artifacts.apis.io/aeris/skills/aeris-authenticate-to-the-iot-accelerator-api.md
- name: aeris-investigate-a-device-connectivity-problem
  slug: aeris-investigate-a-device-connectivity-problem
  url: https://artifacts.apis.io/aeris/skills/aeris-investigate-a-device-connectivity-problem.md
- name: aeris-order-and-activate-a-subscription
  slug: aeris-order-and-activate-a-subscription
  url: https://artifacts.apis.io/aeris/skills/aeris-order-and-activate-a-subscription.md
- name: aeris-retrieve-usage-reports-and-invoices
  slug: aeris-retrieve-usage-reports-and-invoices
  url: https://artifacts.apis.io/aeris/skills/aeris-retrieve-usage-reports-and-invoices.md
- name: aeris-send-sms-to-a-device
  slug: aeris-send-sms-to-a-device
  url: https://artifacts.apis.io/aeris/skills/aeris-send-sms-to-a-device.md
slug: aeris
tags:
- IoT
- Cellular Connectivity
- M2M
- eSIM
- SIM Management
- Telecommunications
- Device Management
- IoT Security
- Connectivity Management Platform
- SMS Messaging
- eUICC
- Fleet Telematics
- Machine-to-Machine
website: https://www.aeris.com/
---
