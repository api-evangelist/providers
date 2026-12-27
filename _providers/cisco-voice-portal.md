---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Cisco Voice Portal Agentic Access
  operation_count: 67
  slug: cisco-voice-portal-agentic-access
  summary_line: 67 operations · 24 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: tcp://cvp-callserver.example.com:61616
  baseurl_source: declared
  description: Event-driven interface for consuming real-time CVP call lifecycle events, system alerts, device status changes, and operational notifications via JMS messaging and syslog.
  name: Cisco Voice Portal Call Events API
  slug: cisco-voice-portal-call-events-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Configure VXML application runtime settings
  name: Cisco Voice Portal Application Configuration API
  phrasing_intents:
  - id: getApplicationConfig
    intent: Get a VXML application's runtime config
    question: What runtime parameters are set on my VXML application?
  - id: updateApplicationConfig
    intent: Update a VXML application's runtime config
    question: How do I change the default language of a VXML app?
  - id: listApplicationElements
    intent: List the call flow elements of a VXML app
    question: Which voice, action and decision elements make up my VXML application?
  phrasing_ops: 3
  slug: cisco-voice-portal-application-configuration-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Access and query call detail records
  name: Cisco Voice Portal Call Detail Records API
  phrasing_intents:
  - id: getCallDetailRecords
    intent: Query call detail records
    question: How do I pull call detail records for a time range?
  - id: getCallDetailRecord
    intent: Get one call detail record
    question: How do I see the full call detail record for a call?
  - id: getCallLegs
    intent: List the legs of a call
    question: How do I see the separate legs of a transferred or conference call?
  phrasing_ops: 3
  slug: cisco-voice-portal-call-detail-records-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Manage and control active calls
  name: Cisco Voice Portal Call Management API
  phrasing_intents:
  - id: listActiveCalls
    intent: List active calls on the call server
    question: Which calls are currently active on my CVP call server?
  - id: getCallDetails
    intent: Get details of an active call
    question: What state is a specific call in and what SIP session is it on?
  - id: transferCall
    intent: Transfer an active call
    question: How do I transfer a caller to an agent or another number?
  - id: terminateCall
    intent: Terminate an active call
    question: How do I hang up a caller on the call server?
  - id: getCallVariables
    intent: Get a call's ECC and peripheral variables
    question: What expanded call context variables are set on a call?
  - id: setCallVariables
    intent: Set or update a call's variables
    question: How do I set a variable on a call so the VXML app can use it?
  phrasing_ops: 6
  slug: cisco-voice-portal-call-management-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Call routing lookup and testing
  name: Cisco Voice Portal Call Routing API
  phrasing_intents:
  - id: routingLookup
    intent: Look up call routing for a number
    question: Which treatment will a dialed number get in my CVP deployment?
  phrasing_ops: 1
  slug: cisco-voice-portal-call-routing-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Configure and manage CVP Call Servers
  name: Cisco Voice Portal Call Server Management API
  phrasing_intents:
  - id: listCallServers
    intent: List call servers
    question: Which call servers are managed by my OAMP server?
  - id: getCallServerConfig
    intent: Get a call server's configuration
    question: What SIP and ICM settings does a call server have?
  - id: updateCallServerConfig
    intent: Update a call server's configuration
    question: Can I change the SIP settings on a call server?
  phrasing_ops: 3
  slug: cisco-voice-portal-call-server-management-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Deploy configuration to managed devices
  name: Cisco Voice Portal Deployment API
  phrasing_intents:
  - id: deployConfiguration
    intent: Deploy the OAMP configuration to devices
    question: How do I push the current configuration to all Voice Portal devices?
  - id: getDeploymentStatus
    intent: Check a configuration deployment operation
    question: Has my configuration deployment finished?
  phrasing_ops: 2
  slug: cisco-voice-portal-deployment-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Manage CVP devices (Call Servers, VXML Servers, Reporting Servers)
  name: Cisco Voice Portal Device Management API
  phrasing_intents:
  - id: listDevices
    intent: List all managed devices
    question: Which devices are registered with the CVP OAMP server?
  - id: addDevice
    intent: Register a new device with OAMP
    question: How do I register a new call server with the OAMP server?
  - id: getDevice
    intent: Get a managed device's details
    question: What configuration and status does a specific device have?
  - id: updateDevice
    intent: Update a managed device's configuration
    question: Can I change the IP address of a device that is already managed?
  - id: deleteDevice
    intent: Remove a device from OAMP management
    question: How do I stop managing a device without uninstalling it?
  - id: getDeviceStatus
    intent: Check a device's operational status
    question: Is a managed device up and connected?
  - id: restartDevice
    intent: Restart a device's service
    question: Can I restart the CVP service on a device remotely?
  phrasing_ops: 7
  slug: cisco-voice-portal-device-management-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Manage call routing dialed number patterns
  name: Cisco Voice Portal Dialed Number Patterns API
  phrasing_intents:
  - id: listDialedNumberPatterns
    intent: List dialed number patterns
    question: Which dialed number patterns are configured to route incoming calls?
  - id: createDialedNumberPattern
    intent: Create a dialed number pattern
    question: How do I route incoming calls to an application by pattern?
  - id: getDialedNumberPattern
    intent: Get a dialed number pattern
    question: What pattern and call type does a specific dialed number pattern have?
  - id: updateDialedNumberPattern
    intent: Update a dialed number pattern
    question: How do I change the application an existing dialed number pattern routes to?
  - id: deleteDialedNumberPattern
    intent: Delete a dialed number pattern
    question: How do I remove a dialed number pattern?
  phrasing_ops: 5
  slug: cisco-voice-portal-dialed-number-patterns-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Manage speech recognition grammar files
  name: Cisco Voice Portal Grammar Management API
  phrasing_intents:
  - id: listGrammarFiles
    intent: List speech recognition grammar files
    question: Which GRXML and GSL grammar files are available on the VXML Server?
  phrasing_ops: 1
  slug: cisco-voice-portal-grammar-management-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Call Server health and connectivity status
  name: Cisco Voice Portal Health API
  phrasing_intents:
  - id: getCallServerHealth
    intent: Check the Call Server health
    question: Is the Call Server up and how many calls are active?
  - id: getConnectivityStatus
    intent: Check upstream component connectivity
    question: Are the ICM, CUCM and VXML Servers reachable?
  phrasing_ops: 2
  slug: cisco-voice-portal-health-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Aggregated historical reporting data
  name: Cisco Voice Portal Historical Reports API
  phrasing_intents:
  - id: getCallSummaryStatistics
    intent: Get call summary statistics for a period
    question: How many calls were handled and what was the average handle time for a time period?
  - id: getApplicationStatistics
    intent: Get VXML application usage statistics
    question: How many times has a VXML application been invoked and what was its completion rate?
  - id: getServerStatistics
    intent: Get per-server call processing stats
    question: How much call processing is each CVP server doing?
  phrasing_ops: 3
  slug: cisco-voice-portal-historical-reports-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Manage audio media files and prompts
  name: Cisco Voice Portal Media Management API
  phrasing_intents:
  - id: listMediaFiles
    intent: List media files on the VXML Server
    question: Which audio prompts are available on the VXML Server?
  - id: uploadMediaFile
    intent: Upload an audio prompt to the VXML Server
    question: How do I upload a WAV prompt for my IVR?
  phrasing_ops: 2
  slug: cisco-voice-portal-media-management-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Manage built-in CVP micro-applications
  name: Cisco Voice Portal Micro-Applications API
  phrasing_intents:
  - id: listMicroApplications
    intent: List built-in VXML micro-applications
    question: Which built-in micro-applications are available for ICM scripting?
  - id: getMicroAppConfig
    intent: Get a micro-application's configuration
    question: What does the configuration of the GetDigits micro-application look like?
  phrasing_ops: 2
  slug: cisco-voice-portal-micro-applications-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Current call processing statistics
  name: Cisco Voice Portal Real-Time Statistics API
  phrasing_intents:
  - id: getRealtimeStatistics
    intent: Get real-time call statistics
    question: How many active calls are there across my CVP deployment right now?
  phrasing_ops: 1
  slug: cisco-voice-portal-real-time-statistics-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Execute pre-defined report templates
  name: Cisco Voice Portal Report Templates API
  phrasing_intents:
  - id: listReportTemplates
    intent: List CVP report templates
    question: Which standard CVP reports can I run?
  - id: executeReport
    intent: Run a CVP report template
    question: How do I run a standard CVP report?
  - id: getReportResult
    intent: Get a report's execution result
    question: Where do I download the results of a report I ran?
  phrasing_ops: 3
  slug: cisco-voice-portal-report-templates-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: VXML Server status and monitoring
  name: Cisco Voice Portal Server Status API
  phrasing_intents:
  - id: getVxmlServerStatus
    intent: Get the VXML server's operational status
    question: Is the VXML server up and how many active sessions does it have?
  - id: getServerLogs
    intent: Get recent VXML server log entries
    question: Can I see the VXML server's recent log entries?
  phrasing_ops: 2
  slug: cisco-voice-portal-server-status-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Monitor active VXML call sessions
  name: Cisco Voice Portal Session Monitoring API
  phrasing_intents:
  - id: listApplicationSessions
    intent: List active sessions of a VXML app
    question: Which calls is my VoiceXML application currently handling?
  - id: getSessionDetails
    intent: Get details of a VXML session
    question: What element is a VXML session currently executing?
  phrasing_ops: 2
  slug: cisco-voice-portal-session-monitoring-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Configure SIP server groups and settings
  name: Cisco Voice Portal SIP Configuration API
  phrasing_intents:
  - id: listSipServers
    intent: List SIP server groups for call routing
    question: Which SIP server groups are configured for call routing?
  - id: createSipServerGroup
    intent: Create a SIP server group for call routing
    question: How do I group SIP endpoints for load balancing and failover?
  phrasing_ops: 2
  slug: cisco-voice-portal-sip-configuration-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Monitor SIP session details
  name: Cisco Voice Portal SIP Sessions API
  phrasing_intents:
  - id: listSipSessions
    intent: List active SIP sessions
    question: Which SIP sessions are active on the Call Server right now?
  - id: getSipSession
    intent: Get a SIP session's details
    question: What SIP headers and dialog state does a specific SIP session have?
  phrasing_ops: 2
  slug: cisco-voice-portal-sip-sessions-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Global system settings and licensing
  name: Cisco Voice Portal System Configuration API
  phrasing_intents:
  - id: getSystemConfig
    intent: Get Voice Portal system-wide settings
    question: What logging and security settings are configured on my Voice Portal?
  - id: updateSystemConfig
    intent: Update Voice Portal system-wide settings
    question: How do I change the logging level on Voice Portal?
  - id: getLicenseInfo
    intent: Get Voice Portal licensing information
    question: Which features are licensed on my Voice Portal?
  phrasing_ops: 3
  slug: cisco-voice-portal-system-configuration-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Manage OAMP user accounts
  name: Cisco Voice Portal User Management API
  phrasing_intents:
  - id: listUsers
    intent: List users with OAMP access
    question: Which users have access to the CVP OAMP management interface?
  - id: createUser
    intent: Create an OAMP user
    question: How do I add a new user with a role to the CVP OAMP interface?
  phrasing_ops: 2
  slug: cisco-voice-portal-user-management-api
- baseURL: https://cvp-callserver.example.com:8000/cvp/rest
  baseurl_source: declared
  description: Configure and manage CVP VXML Servers
  name: Cisco Voice Portal VXML Server Management API
  phrasing_intents:
  - id: listVxmlServers
    intent: List VoiceXML servers
    question: Which VoiceXML servers host my IVR applications?
  - id: getVxmlServerConfig
    intent: Get a VoiceXML server's configuration
    question: What application and thread pool settings does a VXML server have?
  - id: updateVxmlServerConfig
    intent: Update a VoiceXML server's configuration
    question: How do I change the HTTP or logging settings on a VXML server?
  phrasing_ops: 3
  slug: cisco-voice-portal-vxml-server-management-api
- baseURL: tcp://cvp-callserver.example.com:61616
  baseurl_source: declared
  description: Deploy and manage VXML and Call Studio applications
  name: Cisco Voice Portal Application Management API
  phrasing_intents:
  - id: listApplications
    intent: List deployed Voice Portal applications
    question: Which VXML and Call Studio applications are deployed across my Voice Portal?
  - id: deployApplication
    intent: Deploy a new Voice Portal application
    question: How do I deploy a VXML or Call Studio application to my Voice Portal servers?
  - id: getApplication
    intent: Get details of a deployed application
    question: What is the deployment status of a particular Voice Portal application?
  - id: undeployApplication
    intent: Undeploy a Voice Portal application
    question: How do I remove an application from all my Voice Portal servers?
  - id: getApplicationDetails
    intent: Get VXML application details
    question: What configuration and call flow elements does a deployed VXML application have?
  - id: activateApplication
    intent: Activate a VXML application
    question: How do I make a deployed VXML application handle incoming calls?
  - id: deactivateApplication
    intent: Deactivate a VXML application
    question: How do I stop new calls from being routed to a VXML application?
  phrasing_ops: 7
  slug: cisco-voice-portal-application-management-api
artifact_total: 318
asyncapis:
- description: The Cisco Unified Customer Voice Portal (CVP) generates real-time events during call processing that can be consumed for monitoring, analytics, and integration purposes. CVP publishes call lifecycle e
  name: Cisco Voice Portal Call Events API
  slug: cisco-voice-portal-call-events-asyncapi
collections:
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration API
  slug: postman-cisco-voice-portal-application-configuration-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Application Management API
  slug: postman-cisco-voice-portal-application-management-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Call Detail Records API
  slug: postman-cisco-voice-portal-call-detail-records-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Call Management API
  slug: postman-cisco-voice-portal-call-management-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Call Routing API
  slug: postman-cisco-voice-portal-call-routing-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Call Server Management API
  slug: postman-cisco-voice-portal-call-server-management-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Deployment API
  slug: postman-cisco-voice-portal-deployment-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Device Management API
  slug: postman-cisco-voice-portal-device-management-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Dialed Number Patterns API
  slug: postman-cisco-voice-portal-dialed-number-patterns-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Grammar Management API
  slug: postman-cisco-voice-portal-grammar-management-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Health API
  slug: postman-cisco-voice-portal-health-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Historical Reports API
  slug: postman-cisco-voice-portal-historical-reports-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Media Management API
  slug: postman-cisco-voice-portal-media-management-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Micro-Applications API
  slug: postman-cisco-voice-portal-micro-applications-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Real-Time Statistics API
  slug: postman-cisco-voice-portal-real-time-statistics-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Report Templates API
  slug: postman-cisco-voice-portal-report-templates-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Server Status API
  slug: postman-cisco-voice-portal-server-status-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration Session Monitoring API
  slug: postman-cisco-voice-portal-session-monitoring-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration SIP Configuration API
  slug: postman-cisco-voice-portal-sip-configuration-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration SIP Sessions API
  slug: postman-cisco-voice-portal-sip-sessions-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration System Configuration API
  slug: postman-cisco-voice-portal-system-configuration-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration User Management API
  slug: postman-cisco-voice-portal-user-management-api
- collection_type: postman
  name: Cisco Voice Portal Administration Application Configuration VXML Server Management API
  slug: postman-cisco-voice-portal-vxml-server-management-api
- collection_type: open
  name: Cisco Voice Portal Administration API
  slug: open-cisco-voice-portal-administration
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration API
  slug: open-cisco-voice-portal-application-configuration-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Application Management API
  slug: open-cisco-voice-portal-application-management-api
- collection_type: open
  name: Cisco Voice Portal Call Control API
  slug: open-cisco-voice-portal-call-control
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Call Detail Records API
  slug: open-cisco-voice-portal-call-detail-records-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Call Management API
  slug: open-cisco-voice-portal-call-management-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Call Routing API
  slug: open-cisco-voice-portal-call-routing-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Call Server Management API
  slug: open-cisco-voice-portal-call-server-management-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Deployment API
  slug: open-cisco-voice-portal-deployment-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Device Management API
  slug: open-cisco-voice-portal-device-management-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Dialed Number Patterns API
  slug: open-cisco-voice-portal-dialed-number-patterns-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Grammar Management API
  slug: open-cisco-voice-portal-grammar-management-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Health API
  slug: open-cisco-voice-portal-health-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Historical Reports API
  slug: open-cisco-voice-portal-historical-reports-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Media Management API
  slug: open-cisco-voice-portal-media-management-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Micro-Applications API
  slug: open-cisco-voice-portal-micro-applications-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Real-Time Statistics API
  slug: open-cisco-voice-portal-real-time-statistics-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Report Templates API
  slug: open-cisco-voice-portal-report-templates-api
- collection_type: open
  name: Cisco Voice Portal Reporting API
  slug: open-cisco-voice-portal-reporting
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Server Status API
  slug: open-cisco-voice-portal-server-status-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration Session Monitoring API
  slug: open-cisco-voice-portal-session-monitoring-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration SIP Configuration API
  slug: open-cisco-voice-portal-sip-configuration-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration SIP Sessions API
  slug: open-cisco-voice-portal-sip-sessions-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration System Configuration API
  slug: open-cisco-voice-portal-system-configuration-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration User Management API
  slug: open-cisco-voice-portal-user-management-api
- collection_type: open
  name: Cisco Voice Portal Administration Application Configuration VXML Server Management API
  slug: open-cisco-voice-portal-vxml-server-management-api
- collection_type: open
  name: Cisco Voice Portal VXML Services API
  slug: open-cisco-voice-portal-vxml-services
common:
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/rules/cisco-voice-portal-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-voice-portal-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/rules/cisco-voice-portal-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-voice-portal-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/rules/cisco-voice-portal-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-voice-portal-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/rules/cisco-voice-portal-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-voice-portal-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/json-ld/cisco-voice-portal-vxml-services-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-voice-portal-vxml-services-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/json-ld/cisco-voice-portal-reporting-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-voice-portal-reporting-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/json-ld/cisco-voice-portal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-voice-portal-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/json-ld/cisco-voice-portal-call-control-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-voice-portal-call-control-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/json-ld/cisco-voice-portal-administration-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-voice-portal-administration-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/vocabulary/cisco-voice-portal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-voice-portal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/data-model/cisco-voice-portal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-voice-portal-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/errors/cisco-voice-portal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-voice-portal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-voice-portal/conformance/cisco-voice-portal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-voice-portal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cisco-voice-portal/llms/cisco-voice-portal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-voice-portal-llms.txt
- group: auth
  href: https://artifacts.apis.io/cisco-voice-portal/well-known/cisco-voice-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-voice-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-voice-portal/well-known/cisco-voice-portal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-voice-portal-well-known.yml
- group: other
  href: https://artifacts.apis.io/cisco-voice-portal/hosts/cisco-voice-portal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-voice-portal-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-voice-portal/vendors/cisco-voice-portal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-voice-portal-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-voice-portal/plans/cisco-voice-portal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-voice-portal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-voice-portal/rate-limits/cisco-voice-portal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-voice-portal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-voice-portal/finops/cisco-voice-portal-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-voice-portal-finops.yml
- group: other
  href: https://artifacts.apis.io/cisco-voice-portal/capabilities/cisco-voice-portal-capability-edges.yml
  title: Cisco Voice Portal Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-voice-portal-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/c/en/us/support/customer-collaboration/unified-customer-voice-portal/series.html
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cisco-voice-portal/overview
- group: agent
  href: https://artifacts.apis.io/cisco-voice-portal/agentic-access/cisco-voice-portal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-voice-portal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cisco-voice-portal/security/cisco-voice-portal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-voice-portal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-voice-portal/security/cisco-voice-portal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-voice-portal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-voice-portal/authentication/cisco-voice-portal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-voice-portal-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cisco.com/
- group: operate
  title: ''
  type: Support
  url: https://www.cisco.com/c/en/us/support/customer-collaboration/unified-customer-voice-portal/series.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/terms-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.cisco.com/c/en/us/support/customer-collaboration/unified-customer-voice-portal/series.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/developer
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: start
  title: ''
  type: Signup
  url: https://developer.cisco.com/join/devnet
- group: docs
  href: https://artifacts.apis.io/cisco-voice-portal/json-schema/cisco-voice-portal-call-detail-record.json
  title: ''
  type: JSONSchema
  url: json-schema/cisco-voice-portal-call-detail-record.json
- group: docs
  href: https://artifacts.apis.io/cisco-voice-portal/json-schema/cisco-voice-portal-device.json
  title: ''
  type: JSONSchema
  url: json-schema/cisco-voice-portal-device.json
- group: docs
  href: https://artifacts.apis.io/cisco-voice-portal/json-schema/cisco-voice-portal-application.json
  title: ''
  type: JSONSchema
  url: json-schema/cisco-voice-portal-application.json
- group: docs
  href: https://artifacts.apis.io/cisco-voice-portal/json-schema/cisco-voice-portal-dialed-number-pattern.json
  title: ''
  type: JSONSchema
  url: json-schema/cisco-voice-portal-dialed-number-pattern.json
- group: commercial
  href: https://artifacts.apis.io/cisco-voice-portal/terms/cisco-voice-portal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cisco-voice-portal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cisco-voice-portal/privacy/cisco-voice-portal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-voice-portal-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/cisco-voice-portal/ai-preferences/cisco-voice-portal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cisco-voice-portal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-voice-portal/data-license/cisco-voice-portal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cisco-voice-portal-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: Cisco publishes no public CVP API reference or contract; developer.cisco.com/docs/voice-portal/ and the old voice-portal product and programming-guide pages return 404, leaving only the Unified CVP support series page.
  evidence:
  - status: 404
    url: https://developer.cisco.com/docs/voice-portal/
  - status: 404
    url: https://www.cisco.com/c/en/us/support/customer-collaboration/voice-portal/products-programming-reference-guides-list.html
  - status: 200
    url: https://www.cisco.com/c/en/us/support/customer-collaboration/unified-customer-voice-portal/series.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2024'
description: Cisco Voice Portal (CVP) is an enterprise-class Voice XML (VXML) browser and call control platform that enables self-service applications for voice, video, and multimodal interactions.
examples:
- key_count: 8
  name: Cisco Voice Portal Administration Application Example
  slug: cisco-voice-portal-administration-application-example
- key_count: 4
  name: Cisco Voice Portal Administration Call Server Config Example
  slug: cisco-voice-portal-administration-call-server-config-example
- key_count: 7
  name: Cisco Voice Portal Administration Call Server Example
  slug: cisco-voice-portal-administration-call-server-example
- key_count: 5
  name: Cisco Voice Portal Administration Device Create Request Example
  slug: cisco-voice-portal-administration-device-create-request-example
- key_count: 8
  name: Cisco Voice Portal Administration Device Example
  slug: cisco-voice-portal-administration-device-example
- key_count: 7
  name: Cisco Voice Portal Administration Device Status Example
  slug: cisco-voice-portal-administration-device-status-example
- key_count: 3
  name: Cisco Voice Portal Administration Device Update Request Example
  slug: cisco-voice-portal-administration-device-update-request-example
- key_count: 5
  name: Cisco Voice Portal Administration Dialed Number Pattern Create Example
  slug: cisco-voice-portal-administration-dialed-number-pattern-create-example
- key_count: 6
  name: Cisco Voice Portal Administration Dialed Number Pattern Example
  slug: cisco-voice-portal-administration-dialed-number-pattern-example
- key_count: 4
  name: Cisco Voice Portal Administration Error Example
  slug: cisco-voice-portal-administration-error-example
- key_count: 6
  name: Cisco Voice Portal Administration License Info Example
  slug: cisco-voice-portal-administration-license-info-example
- key_count: 6
  name: Cisco Voice Portal Administration Operation Status Example
  slug: cisco-voice-portal-administration-operation-status-example
- key_count: 4
  name: Cisco Voice Portal Administration Sip Server Group Create Example
  slug: cisco-voice-portal-administration-sip-server-group-create-example
- key_count: 5
  name: Cisco Voice Portal Administration Sip Server Group Example
  slug: cisco-voice-portal-administration-sip-server-group-example
- key_count: 3
  name: Cisco Voice Portal Administration System Config Example
  slug: cisco-voice-portal-administration-system-config-example
- key_count: 4
  name: Cisco Voice Portal Administration User Create Example
  slug: cisco-voice-portal-administration-user-create-example
- key_count: 6
  name: Cisco Voice Portal Administration User Example
  slug: cisco-voice-portal-administration-user-example
- key_count: 5
  name: Cisco Voice Portal Administration Vxml Server Config Example
  slug: cisco-voice-portal-administration-vxml-server-config-example
- key_count: 7
  name: Cisco Voice Portal Administration Vxml Server Example
  slug: cisco-voice-portal-administration-vxml-server-example
- key_count: 14
  name: Cisco Voice Portal Call Control Active Call Detail Example
  slug: cisco-voice-portal-call-control-active-call-detail-example
- key_count: 7
  name: Cisco Voice Portal Call Control Active Call Example
  slug: cisco-voice-portal-call-control-active-call-example
- key_count: 5
  name: Cisco Voice Portal Call Control Call Operation Result Example
  slug: cisco-voice-portal-call-control-call-operation-result-example
- key_count: 4
  name: Cisco Voice Portal Call Control Call Variables Example
  slug: cisco-voice-portal-call-control-call-variables-example
- key_count: 3
  name: Cisco Voice Portal Call Control Call Variables Update Example
  slug: cisco-voice-portal-call-control-call-variables-update-example
- key_count: 2
  name: Cisco Voice Portal Call Control Connectivity Status Example
  slug: cisco-voice-portal-call-control-connectivity-status-example
- key_count: 4
  name: Cisco Voice Portal Call Control Error Example
  slug: cisco-voice-portal-call-control-error-example
- key_count: 10
  name: Cisco Voice Portal Call Control Health Status Example
  slug: cisco-voice-portal-call-control-health-status-example
- key_count: 6
  name: Cisco Voice Portal Call Control Routing Result Example
  slug: cisco-voice-portal-call-control-routing-result-example
- key_count: 14
  name: Cisco Voice Portal Call Control Sip Session Detail Example
  slug: cisco-voice-portal-call-control-sip-session-detail-example
- key_count: 8
  name: Cisco Voice Portal Call Control Sip Session Example
  slug: cisco-voice-portal-call-control-sip-session-example
- key_count: 4
  name: Cisco Voice Portal Call Control Transfer Request Example
  slug: cisco-voice-portal-call-control-transfer-request-example
- key_count: 3
  name: Cisco Voice Portal Reporting Application Statistics Example
  slug: cisco-voice-portal-reporting-application-statistics-example
- key_count: 17
  name: Cisco Voice Portal Reporting Call Detail Record Example
  slug: cisco-voice-portal-reporting-call-detail-record-example
- key_count: 10
  name: Cisco Voice Portal Reporting Call Leg Example
  slug: cisco-voice-portal-reporting-call-leg-example
- key_count: 4
  name: Cisco Voice Portal Reporting Call Summary Statistics Example
  slug: cisco-voice-portal-reporting-call-summary-statistics-example
- key_count: 4
  name: Cisco Voice Portal Reporting Cdr Query Result Example
  slug: cisco-voice-portal-reporting-cdr-query-result-example
- key_count: 4
  name: Cisco Voice Portal Reporting Error Example
  slug: cisco-voice-portal-reporting-error-example
- key_count: 6
  name: Cisco Voice Portal Reporting Realtime Statistics Example
  slug: cisco-voice-portal-reporting-realtime-statistics-example
- key_count: 3
  name: Cisco Voice Portal Reporting Report Execution Request Example
  slug: cisco-voice-portal-reporting-report-execution-request-example
- key_count: 9
  name: Cisco Voice Portal Reporting Report Result Example
  slug: cisco-voice-portal-reporting-report-result-example
- key_count: 5
  name: Cisco Voice Portal Reporting Report Template Example
  slug: cisco-voice-portal-reporting-report-template-example
- key_count: 3
  name: Cisco Voice Portal Reporting Server Statistics Example
  slug: cisco-voice-portal-reporting-server-statistics-example
- key_count: 7
  name: Cisco Voice Portal Vxml Services Application Config Example
  slug: cisco-voice-portal-vxml-services-application-config-example
- key_count: 6
  name: Cisco Voice Portal Vxml Services Application Config Update Example
  slug: cisco-voice-portal-vxml-services-application-config-update-example
- key_count: 6
  name: Cisco Voice Portal Vxml Services Call Flow Element Example
  slug: cisco-voice-portal-vxml-services-call-flow-element-example
- key_count: 4
  name: Cisco Voice Portal Vxml Services Error Example
  slug: cisco-voice-portal-vxml-services-error-example
- key_count: 6
  name: Cisco Voice Portal Vxml Services Grammar File Example
  slug: cisco-voice-portal-vxml-services-grammar-file-example
- key_count: 6
  name: Cisco Voice Portal Vxml Services Log Entry Example
  slug: cisco-voice-portal-vxml-services-log-entry-example
- key_count: 6
  name: Cisco Voice Portal Vxml Services Media File Example
  slug: cisco-voice-portal-vxml-services-media-file-example
- key_count: 3
  name: Cisco Voice Portal Vxml Services Micro App Config Example
  slug: cisco-voice-portal-vxml-services-micro-app-config-example
- key_count: 4
  name: Cisco Voice Portal Vxml Services Micro Application Example
  slug: cisco-voice-portal-vxml-services-micro-application-example
- key_count: 3
  name: Cisco Voice Portal Vxml Services Operation Result Example
  slug: cisco-voice-portal-vxml-services-operation-result-example
- key_count: 12
  name: Cisco Voice Portal Vxml Services Vxml Application Detail Example
  slug: cisco-voice-portal-vxml-services-vxml-application-detail-example
- key_count: 6
  name: Cisco Voice Portal Vxml Services Vxml Application Example
  slug: cisco-voice-portal-vxml-services-vxml-application-example
- key_count: 11
  name: Cisco Voice Portal Vxml Services Vxml Server Status Example
  slug: cisco-voice-portal-vxml-services-vxml-server-status-example
- key_count: 11
  name: Cisco Voice Portal Vxml Services Vxml Session Detail Example
  slug: cisco-voice-portal-vxml-services-vxml-session-detail-example
- key_count: 8
  name: Cisco Voice Portal Vxml Services Vxml Session Example
  slug: cisco-voice-portal-vxml-services-vxml-session-example
finops:
- has_sources: true
  method: generated
  name: Cisco Voice Portal Finops
  primary_unit: ''
  service_category: Contact Center
  slug: cisco-voice-portal-finops
  template: false
image: https://www.cisco.com/c/en/us/products/customer-collaboration/unified-contact-center-enterprise/index.html
json_schemas:
- name: ActiveCallDetail
  property_count: 14
  slug: cisco-voice-portal-active-call-detail
- name: ActiveCall
  property_count: 7
  slug: cisco-voice-portal-active-call
- name: Application
  property_count: 8
  slug: cisco-voice-portal-administration-application
- name: CallServerConfig
  property_count: 4
  slug: cisco-voice-portal-administration-call-server-config
- name: CallServer
  property_count: 7
  slug: cisco-voice-portal-administration-call-server
- name: DeviceCreateRequest
  property_count: 5
  slug: cisco-voice-portal-administration-device-create-request
- name: Device
  property_count: 8
  slug: cisco-voice-portal-administration-device
- name: DeviceStatus
  property_count: 7
  slug: cisco-voice-portal-administration-device-status
- name: DeviceUpdateRequest
  property_count: 3
  slug: cisco-voice-portal-administration-device-update-request
- name: DialedNumberPatternCreate
  property_count: 5
  slug: cisco-voice-portal-administration-dialed-number-pattern-create
- name: DialedNumberPattern
  property_count: 6
  slug: cisco-voice-portal-administration-dialed-number-pattern
- name: Error
  property_count: 4
  slug: cisco-voice-portal-administration-error
- name: LicenseInfo
  property_count: 6
  slug: cisco-voice-portal-administration-license-info
- name: OperationStatus
  property_count: 6
  slug: cisco-voice-portal-administration-operation-status
- name: SipServerGroupCreate
  property_count: 4
  slug: cisco-voice-portal-administration-sip-server-group-create
- name: SipServerGroup
  property_count: 5
  slug: cisco-voice-portal-administration-sip-server-group
- name: SystemConfig
  property_count: 3
  slug: cisco-voice-portal-administration-system-config
- name: UserCreate
  property_count: 4
  slug: cisco-voice-portal-administration-user-create
- name: User
  property_count: 6
  slug: cisco-voice-portal-administration-user
- name: VxmlServerConfig
  property_count: 5
  slug: cisco-voice-portal-administration-vxml-server-config
- name: VxmlServer
  property_count: 7
  slug: cisco-voice-portal-administration-vxml-server
- name: ApplicationConfig
  property_count: 7
  slug: cisco-voice-portal-application-config
- name: ApplicationConfigUpdate
  property_count: 6
  slug: cisco-voice-portal-application-config-update
- name: Application
  property_count: 8
  slug: cisco-voice-portal-application
- name: ApplicationStatistics
  property_count: 3
  slug: cisco-voice-portal-application-statistics
- name: Cisco Voice Portal Application
  property_count: 16
  slug: cisco-voice-portal-application
- name: ActiveCallDetail
  property_count: 14
  slug: cisco-voice-portal-call-control-active-call-detail
- name: ActiveCall
  property_count: 7
  slug: cisco-voice-portal-call-control-active-call
- name: CallOperationResult
  property_count: 5
  slug: cisco-voice-portal-call-control-call-operation-result
- name: CallVariables
  property_count: 4
  slug: cisco-voice-portal-call-control-call-variables
- name: CallVariablesUpdate
  property_count: 3
  slug: cisco-voice-portal-call-control-call-variables-update
- name: ConnectivityStatus
  property_count: 2
  slug: cisco-voice-portal-call-control-connectivity-status
- name: Error
  property_count: 4
  slug: cisco-voice-portal-call-control-error
- name: HealthStatus
  property_count: 10
  slug: cisco-voice-portal-call-control-health-status
- name: RoutingResult
  property_count: 6
  slug: cisco-voice-portal-call-control-routing-result
- name: SipSessionDetail
  property_count: 14
  slug: cisco-voice-portal-call-control-sip-session-detail
- name: SipSession
  property_count: 8
  slug: cisco-voice-portal-call-control-sip-session
- name: TransferRequest
  property_count: 4
  slug: cisco-voice-portal-call-control-transfer-request
- name: CallDetailRecord
  property_count: 17
  slug: cisco-voice-portal-call-detail-record
- name: Cisco Voice Portal Call Detail Record
  property_count: 20
  slug: cisco-voice-portal-call-detail-record
- name: CallFlowElement
  property_count: 6
  slug: cisco-voice-portal-call-flow-element
- name: CallLeg
  property_count: 10
  slug: cisco-voice-portal-call-leg
- name: CallOperationResult
  property_count: 5
  slug: cisco-voice-portal-call-operation-result
- name: CallServerConfig
  property_count: 4
  slug: cisco-voice-portal-call-server-config
- name: CallServer
  property_count: 7
  slug: cisco-voice-portal-call-server
- name: CallSummaryStatistics
  property_count: 4
  slug: cisco-voice-portal-call-summary-statistics
- name: CallVariables
  property_count: 4
  slug: cisco-voice-portal-call-variables
- name: CallVariablesUpdate
  property_count: 3
  slug: cisco-voice-portal-call-variables-update
- name: CdrQueryResult
  property_count: 4
  slug: cisco-voice-portal-cdr-query-result
- name: ConnectivityStatus
  property_count: 2
  slug: cisco-voice-portal-connectivity-status
- name: DeviceCreateRequest
  property_count: 5
  slug: cisco-voice-portal-device-create-request
- name: Device
  property_count: 8
  slug: cisco-voice-portal-device
- name: DeviceStatus
  property_count: 7
  slug: cisco-voice-portal-device-status
- name: DeviceUpdateRequest
  property_count: 3
  slug: cisco-voice-portal-device-update-request
- name: Cisco Voice Portal Device
  property_count: 10
  slug: cisco-voice-portal-device
- name: DialedNumberPatternCreate
  property_count: 5
  slug: cisco-voice-portal-dialed-number-pattern-create
- name: DialedNumberPattern
  property_count: 6
  slug: cisco-voice-portal-dialed-number-pattern
- name: Cisco Voice Portal Dialed Number Pattern
  property_count: 11
  slug: cisco-voice-portal-dialed-number-pattern
- name: GrammarFile
  property_count: 6
  slug: cisco-voice-portal-grammar-file
- name: HealthStatus
  property_count: 10
  slug: cisco-voice-portal-health-status
- name: LicenseInfo
  property_count: 6
  slug: cisco-voice-portal-license-info
- name: LogEntry
  property_count: 6
  slug: cisco-voice-portal-log-entry
- name: MediaFile
  property_count: 6
  slug: cisco-voice-portal-media-file
- name: MicroAppConfig
  property_count: 3
  slug: cisco-voice-portal-micro-app-config
- name: MicroApplication
  property_count: 4
  slug: cisco-voice-portal-micro-application
- name: OperationResult
  property_count: 3
  slug: cisco-voice-portal-operation-result
- name: OperationStatus
  property_count: 6
  slug: cisco-voice-portal-operation-status
- name: RealtimeStatistics
  property_count: 6
  slug: cisco-voice-portal-realtime-statistics
- name: ReportExecutionRequest
  property_count: 3
  slug: cisco-voice-portal-report-execution-request
- name: ReportResult
  property_count: 9
  slug: cisco-voice-portal-report-result
- name: ReportTemplate
  property_count: 5
  slug: cisco-voice-portal-report-template
- name: ApplicationStatistics
  property_count: 3
  slug: cisco-voice-portal-reporting-application-statistics
- name: CallDetailRecord
  property_count: 17
  slug: cisco-voice-portal-reporting-call-detail-record
- name: CallLeg
  property_count: 10
  slug: cisco-voice-portal-reporting-call-leg
- name: CallSummaryStatistics
  property_count: 4
  slug: cisco-voice-portal-reporting-call-summary-statistics
- name: CdrQueryResult
  property_count: 4
  slug: cisco-voice-portal-reporting-cdr-query-result
- name: Error
  property_count: 4
  slug: cisco-voice-portal-reporting-error
- name: RealtimeStatistics
  property_count: 6
  slug: cisco-voice-portal-reporting-realtime-statistics
- name: ReportExecutionRequest
  property_count: 3
  slug: cisco-voice-portal-reporting-report-execution-request
- name: ReportResult
  property_count: 9
  slug: cisco-voice-portal-reporting-report-result
- name: ReportTemplate
  property_count: 5
  slug: cisco-voice-portal-reporting-report-template
- name: ServerStatistics
  property_count: 3
  slug: cisco-voice-portal-reporting-server-statistics
- name: RoutingResult
  property_count: 6
  slug: cisco-voice-portal-routing-result
- name: ServerStatistics
  property_count: 3
  slug: cisco-voice-portal-server-statistics
- name: SipServerGroupCreate
  property_count: 4
  slug: cisco-voice-portal-sip-server-group-create
- name: SipServerGroup
  property_count: 5
  slug: cisco-voice-portal-sip-server-group
- name: SipSessionDetail
  property_count: 14
  slug: cisco-voice-portal-sip-session-detail
- name: SipSession
  property_count: 8
  slug: cisco-voice-portal-sip-session
- name: SystemConfig
  property_count: 3
  slug: cisco-voice-portal-system-config
- name: TransferRequest
  property_count: 4
  slug: cisco-voice-portal-transfer-request
- name: UserCreate
  property_count: 4
  slug: cisco-voice-portal-user-create
- name: User
  property_count: 6
  slug: cisco-voice-portal-user
- name: VxmlApplicationDetail
  property_count: 12
  slug: cisco-voice-portal-vxml-application-detail
- name: VxmlServerConfig
  property_count: 5
  slug: cisco-voice-portal-vxml-server-config
- name: VxmlServer
  property_count: 7
  slug: cisco-voice-portal-vxml-server
- name: VxmlServerStatus
  property_count: 11
  slug: cisco-voice-portal-vxml-server-status
- name: ApplicationConfig
  property_count: 7
  slug: cisco-voice-portal-vxml-services-application-config
- name: ApplicationConfigUpdate
  property_count: 6
  slug: cisco-voice-portal-vxml-services-application-config-update
- name: CallFlowElement
  property_count: 6
  slug: cisco-voice-portal-vxml-services-call-flow-element
- name: Error
  property_count: 4
  slug: cisco-voice-portal-vxml-services-error
- name: GrammarFile
  property_count: 6
  slug: cisco-voice-portal-vxml-services-grammar-file
- name: LogEntry
  property_count: 6
  slug: cisco-voice-portal-vxml-services-log-entry
- name: MediaFile
  property_count: 6
  slug: cisco-voice-portal-vxml-services-media-file
- name: MicroAppConfig
  property_count: 3
  slug: cisco-voice-portal-vxml-services-micro-app-config
- name: MicroApplication
  property_count: 4
  slug: cisco-voice-portal-vxml-services-micro-application
- name: OperationResult
  property_count: 3
  slug: cisco-voice-portal-vxml-services-operation-result
- name: VxmlApplicationDetail
  property_count: 12
  slug: cisco-voice-portal-vxml-services-vxml-application-detail
- name: VxmlApplication
  property_count: 6
  slug: cisco-voice-portal-vxml-services-vxml-application
- name: VxmlServerStatus
  property_count: 11
  slug: cisco-voice-portal-vxml-services-vxml-server-status
- name: VxmlSessionDetail
  property_count: 11
  slug: cisco-voice-portal-vxml-services-vxml-session-detail
- name: VxmlSession
  property_count: 8
  slug: cisco-voice-portal-vxml-services-vxml-session
- name: VxmlSessionDetail
  property_count: 11
  slug: cisco-voice-portal-vxml-session-detail
- name: VxmlSession
  property_count: 8
  slug: cisco-voice-portal-vxml-session
json_structures:
- name: Cisco Voice Portal Administration Application Structure
  property_count: 8
  slug: cisco-voice-portal-administration-application-structure
- name: Cisco Voice Portal Administration Call Server Config Structure
  property_count: 4
  slug: cisco-voice-portal-administration-call-server-config-structure
- name: Cisco Voice Portal Administration Call Server Structure
  property_count: 7
  slug: cisco-voice-portal-administration-call-server-structure
- name: Cisco Voice Portal Administration Device Create Request Structure
  property_count: 5
  slug: cisco-voice-portal-administration-device-create-request-structure
- name: Cisco Voice Portal Administration Device Status Structure
  property_count: 7
  slug: cisco-voice-portal-administration-device-status-structure
- name: Cisco Voice Portal Administration Device Structure
  property_count: 8
  slug: cisco-voice-portal-administration-device-structure
- name: Cisco Voice Portal Administration Device Update Request Structure
  property_count: 3
  slug: cisco-voice-portal-administration-device-update-request-structure
- name: Cisco Voice Portal Administration Dialed Number Pattern Create Structure
  property_count: 5
  slug: cisco-voice-portal-administration-dialed-number-pattern-create-structure
- name: Cisco Voice Portal Administration Dialed Number Pattern Structure
  property_count: 6
  slug: cisco-voice-portal-administration-dialed-number-pattern-structure
- name: Cisco Voice Portal Administration Error Structure
  property_count: 4
  slug: cisco-voice-portal-administration-error-structure
- name: Cisco Voice Portal Administration License Info Structure
  property_count: 6
  slug: cisco-voice-portal-administration-license-info-structure
- name: Cisco Voice Portal Administration Operation Status Structure
  property_count: 6
  slug: cisco-voice-portal-administration-operation-status-structure
- name: Cisco Voice Portal Administration Sip Server Group Create Structure
  property_count: 4
  slug: cisco-voice-portal-administration-sip-server-group-create-structure
- name: Cisco Voice Portal Administration Sip Server Group Structure
  property_count: 5
  slug: cisco-voice-portal-administration-sip-server-group-structure
- name: Cisco Voice Portal Administration System Config Structure
  property_count: 3
  slug: cisco-voice-portal-administration-system-config-structure
- name: Cisco Voice Portal Administration User Create Structure
  property_count: 4
  slug: cisco-voice-portal-administration-user-create-structure
- name: Cisco Voice Portal Administration User Structure
  property_count: 6
  slug: cisco-voice-portal-administration-user-structure
- name: Cisco Voice Portal Administration Vxml Server Config Structure
  property_count: 5
  slug: cisco-voice-portal-administration-vxml-server-config-structure
- name: Cisco Voice Portal Administration Vxml Server Structure
  property_count: 7
  slug: cisco-voice-portal-administration-vxml-server-structure
- name: Cisco Voice Portal Call Control Active Call Detail Structure
  property_count: 14
  slug: cisco-voice-portal-call-control-active-call-detail-structure
- name: Cisco Voice Portal Call Control Active Call Structure
  property_count: 7
  slug: cisco-voice-portal-call-control-active-call-structure
- name: Cisco Voice Portal Call Control Call Operation Result Structure
  property_count: 5
  slug: cisco-voice-portal-call-control-call-operation-result-structure
- name: Cisco Voice Portal Call Control Call Variables Structure
  property_count: 4
  slug: cisco-voice-portal-call-control-call-variables-structure
- name: Cisco Voice Portal Call Control Call Variables Update Structure
  property_count: 3
  slug: cisco-voice-portal-call-control-call-variables-update-structure
- name: Cisco Voice Portal Call Control Connectivity Status Structure
  property_count: 2
  slug: cisco-voice-portal-call-control-connectivity-status-structure
- name: Cisco Voice Portal Call Control Error Structure
  property_count: 4
  slug: cisco-voice-portal-call-control-error-structure
- name: Cisco Voice Portal Call Control Health Status Structure
  property_count: 10
  slug: cisco-voice-portal-call-control-health-status-structure
- name: Cisco Voice Portal Call Control Routing Result Structure
  property_count: 6
  slug: cisco-voice-portal-call-control-routing-result-structure
- name: Cisco Voice Portal Call Control Sip Session Detail Structure
  property_count: 14
  slug: cisco-voice-portal-call-control-sip-session-detail-structure
- name: Cisco Voice Portal Call Control Sip Session Structure
  property_count: 8
  slug: cisco-voice-portal-call-control-sip-session-structure
- name: Cisco Voice Portal Call Control Transfer Request Structure
  property_count: 4
  slug: cisco-voice-portal-call-control-transfer-request-structure
- name: Cisco Voice Portal Reporting Application Statistics Structure
  property_count: 3
  slug: cisco-voice-portal-reporting-application-statistics-structure
- name: Cisco Voice Portal Reporting Call Detail Record Structure
  property_count: 17
  slug: cisco-voice-portal-reporting-call-detail-record-structure
- name: Cisco Voice Portal Reporting Call Leg Structure
  property_count: 10
  slug: cisco-voice-portal-reporting-call-leg-structure
- name: Cisco Voice Portal Reporting Call Summary Statistics Structure
  property_count: 4
  slug: cisco-voice-portal-reporting-call-summary-statistics-structure
- name: Cisco Voice Portal Reporting Cdr Query Result Structure
  property_count: 4
  slug: cisco-voice-portal-reporting-cdr-query-result-structure
- name: Cisco Voice Portal Reporting Error Structure
  property_count: 4
  slug: cisco-voice-portal-reporting-error-structure
- name: Cisco Voice Portal Reporting Realtime Statistics Structure
  property_count: 6
  slug: cisco-voice-portal-reporting-realtime-statistics-structure
- name: Cisco Voice Portal Reporting Report Execution Request Structure
  property_count: 3
  slug: cisco-voice-portal-reporting-report-execution-request-structure
- name: Cisco Voice Portal Reporting Report Result Structure
  property_count: 9
  slug: cisco-voice-portal-reporting-report-result-structure
- name: Cisco Voice Portal Reporting Report Template Structure
  property_count: 5
  slug: cisco-voice-portal-reporting-report-template-structure
- name: Cisco Voice Portal Reporting Server Statistics Structure
  property_count: 3
  slug: cisco-voice-portal-reporting-server-statistics-structure
- name: Cisco Voice Portal Vxml Services Application Config Structure
  property_count: 7
  slug: cisco-voice-portal-vxml-services-application-config-structure
- name: Cisco Voice Portal Vxml Services Application Config Update Structure
  property_count: 6
  slug: cisco-voice-portal-vxml-services-application-config-update-structure
- name: Cisco Voice Portal Vxml Services Call Flow Element Structure
  property_count: 6
  slug: cisco-voice-portal-vxml-services-call-flow-element-structure
- name: Cisco Voice Portal Vxml Services Error Structure
  property_count: 4
  slug: cisco-voice-portal-vxml-services-error-structure
- name: Cisco Voice Portal Vxml Services Grammar File Structure
  property_count: 6
  slug: cisco-voice-portal-vxml-services-grammar-file-structure
- name: Cisco Voice Portal Vxml Services Log Entry Structure
  property_count: 6
  slug: cisco-voice-portal-vxml-services-log-entry-structure
- name: Cisco Voice Portal Vxml Services Media File Structure
  property_count: 6
  slug: cisco-voice-portal-vxml-services-media-file-structure
- name: Cisco Voice Portal Vxml Services Micro App Config Structure
  property_count: 3
  slug: cisco-voice-portal-vxml-services-micro-app-config-structure
- name: Cisco Voice Portal Vxml Services Micro Application Structure
  property_count: 4
  slug: cisco-voice-portal-vxml-services-micro-application-structure
- name: Cisco Voice Portal Vxml Services Operation Result Structure
  property_count: 3
  slug: cisco-voice-portal-vxml-services-operation-result-structure
- name: Cisco Voice Portal Vxml Services Vxml Application Detail Structure
  property_count: 12
  slug: cisco-voice-portal-vxml-services-vxml-application-detail-structure
- name: Cisco Voice Portal Vxml Services Vxml Application Structure
  property_count: 6
  slug: cisco-voice-portal-vxml-services-vxml-application-structure
- name: Cisco Voice Portal Vxml Services Vxml Server Status Structure
  property_count: 11
  slug: cisco-voice-portal-vxml-services-vxml-server-status-structure
- name: Cisco Voice Portal Vxml Services Vxml Session Detail Structure
  property_count: 11
  slug: cisco-voice-portal-vxml-services-vxml-session-detail-structure
- name: Cisco Voice Portal Vxml Services Vxml Session Structure
  property_count: 8
  slug: cisco-voice-portal-vxml-services-vxml-session-structure
jsonld:
- class_count: 0
  name: Cisco Voice Portal Administration Context
  property_count: 0
  slug: cisco-voice-portal-administration-context
- class_count: 0
  name: Cisco Voice Portal Call Control Context
  property_count: 0
  slug: cisco-voice-portal-call-control-context
- class_count: 54
  name: Cisco Voice Portal Context
  property_count: 170
  slug: cisco-voice-portal-context
- class_count: 0
  name: Cisco Voice Portal Reporting Context
  property_count: 0
  slug: cisco-voice-portal-reporting-context
- class_count: 0
  name: Cisco Voice Portal Vxml Services Context
  property_count: 0
  slug: cisco-voice-portal-vxml-services-context
layout: provider
modified: '2026-08-19'
name: Cisco Voice Portal
nav: Providers
network: true
overview: 'Cisco Voice Portal publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Call Events API, Application Configuration API, Call Detail Records API, and 21 more. Tagged areas include Contact Center, IVR, Telephony, Voice, and VXML.


  The Cisco Voice Portal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 5 JSON-LD contexts, and 4 Spectral governance rulesets.


  Cisco Voice Portal''s developer surface includes authentication, support, documentation, engineering blog, signup flow, and 42 more developer resources.'
plans:
- name: Cisco Voice Portal Plans Pricing
  plan_count: 1
  slug: cisco-voice-portal-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Cisco Voice Portal Rate Limits
  slug: cisco-voice-portal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Cisco Voice Portal — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: cisco-voice-portal-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Cisco Voice Portal — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: cisco-voice-portal-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Cisco Voice Portal API Rules
  rule_count: 68
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 12
  slug: cisco-voice-portal-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Cisco Voice Portal API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 7
  slug: cisco-voice-portal-spectral-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.84
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 72.4
    developer_ergonomics: 38.4
    discoverability: 80.4
    operational_transparency: 33.3
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cisco-voice-portal/cisco-voice-portal-2026-06-20T174408.png
security:
- kind: authentication
  name: Cisco Voice Portal Authentication
  slug: cisco-voice-portal-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cisco Voice Portal Domain Security
  slug: cisco-voice-portal-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cisco Voice Portal Vulnerability Disclosure
  slug: cisco-voice-portal-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cisco-voice-portal
tags:
- Contact Center
- IVR
- Telephony
- Voice
- VXML
- Real-Time
website: https://www.cisco.com/c/en/us/support/customer-collaboration/unified-customer-voice-portal/series.html
---
