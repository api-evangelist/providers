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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 170
  human_in_the_loop: 4
  name: Armor Agentic Access
  operation_count: 444
  slug: armor-agentic-access
  summary_line: 444 operations · 170 acting · 4 human-in-the-loop
api_count: 17
apis:
- baseURL: https://api.logs.armor.com
  baseurl_source: contract
  description: Operations for managing ACLs (deprecated)
  name: Armor Access Control Lists API
  phrasing_intents:
  - id: getLogAcls
    intent: List log endpoint access control lists
    question: Which IP networks are allowed to send logs to my log endpoints?
  - id: createLogAcl
    intent: Create a log ACL
    question: How do I allow specific networks to send logs to Armor?
  - id: updateLogAcl
    intent: Update a log endpoint access control list
    question: How do I change the networks allowed on an existing log ACL?
  phrasing_ops: 3
  slug: armor-access-control-lists-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Account management operations
  name: Armor Account API
  phrasing_intents:
  - id: getAccountDetails
    intent: Get container security subscription details
    question: What subscription details does my container security account have?
  - id: createSubscription
    intent: Subscribe an account to container security
    question: How do I subscribe my account to container security?
  phrasing_ops: 2
  slug: armor-account-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Account Management API from Armor — 47 operation(s) for account management.
  name: Armor Account Management API
  phrasing_intents:
  - id: Notes_GetNoteAsync
    intent: List notes on an entity
    question: What notes have been added to an application or account?
  - id: Notes_UpdateNoteAsync
    intent: Add or update notes on an entity
    question: How do I add a note to an application or account?
  - id: Notes_DeleteNoteAsync
    intent: Delete notes on an entity
    question: How do I remove all notes from an application or account?
  - id: Tags_GetTagsAsync
    intent: List tags on an entity
    question: Which tags are applied to an application or account?
  - id: Tags_AddTagAsync
    intent: Add tags to an entity
    question: How do I tag an application or account?
  - id: Tags_DeleteTagAsync
    intent: Remove tags from an entity
    question: How do I remove tags from an application or account?
  - id: AccountHistory_GetAccountActivityHistory
    intent: List my account activity history
    question: What actions have been logged on my Armor account recently?
  - id: ChildAccounts_GetAllChildAccounts
    intent: List child accounts under my parent account
    question: Which child accounts are linked to my parent account?
  phrasing_ops: 62
  slug: armor-account-management-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The AccountPrimaryBilling API from Armor — 1 operation(s) for accountprimarybilling.
  name: Armor Account Primary Billing API
  phrasing_intents:
  - id: AccountPrimaryBilling_GetAccountPrimaryBillingContact
    intent: Get an account's primary billing contact
    question: Who is the primary billing contact on an account?
  - id: AccountPrimaryBilling_UpdateAccountPrimaryBillingContact
    intent: Update an account's primary billing contact
    question: How do I change who is the primary billing contact on an account?
  phrasing_ops: 2
  slug: armor-accountprimarybilling-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The ActiveResponse API from Armor — 1 operation(s) for activeresponse.
  name: Armor Active Response API
  phrasing_intents:
  - id: ActiveResponse_GetActiveResponse
    intent: Get the active response
    question: What is the current active response?
  phrasing_ops: 1
  slug: armor-activeresponse-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Advanced Backup API from Armor — 38 operation(s) for advanced backup.
  name: Armor Advanced Backup API
  phrasing_intents:
  - id: AdvancedBackup_GetActivityLogList
    intent: List file restore activity logs
    question: Which file restore jobs succeeded recently?
  - id: AdvancedBackup_GetDownloadRubrikAgentBaseUrl
    intent: Get the Rubrik agent download URL
    question: Where do I download the Rubrik agent for backup?
  - id: AdvancedBackup_GetActiveRubrikLocations
    intent: List active backup locations
    question: Which Rubrik backup locations are currently active?
  - id: AdvancedBackup_GetExternalSlaDomainList
    intent: List external backup policies
    question: What external SLA policies are configured for backup?
  - id: Fileset_BrowseFilesetFiles
    intent: Browse files in a fileset snapshot
    question: What files are in a fileset snapshot?
  - id: Fileset_RestoreFilesetFiles
    intent: Restore files from a fileset snapshot
    question: How do I restore files from a fileset snapshot?
  - id: Host_CreateFileSet
    intent: Create a fileset for a host
    question: How do I create a fileset for a VM?
  - id: Host_UpdateHostFileSetById
    intent: Update a fileset on a host
    question: How do I change the policy on an existing fileset?
  phrasing_ops: 47
  slug: armor-advanced-backup-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Threat intelligence data for security entities
  name: Armor AIP - Entity Intelligence API
  phrasing_intents:
  - id: fetchEntityForIncident
    intent: Get threat intelligence for an entity in an incident
    question: Is this IP address or domain involved in a particular incident?
  phrasing_ops: 1
  slug: armor-aip-entity-intelligence-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: AI-processed incident data and analytics
  name: Armor AIP - Incident Data API
  phrasing_intents:
  - id: getIncidentAipData
    intent: Get AI analysis for an incident
    question: What threat indicators and similar incidents does AI find for a Jira security incident?
  phrasing_ops: 1
  slug: armor-aip-incident-data-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: Assessment account management
  name: Armor Assessments API
  phrasing_intents:
  - id: getAssessmentAccounts
    intent: List accounts set up for assessments
    question: Which accounts have assessments configured?
  - id: createAssessmentAccount
    intent: Create an assessment account
    question: How do I add a new account to be assessed?
  - id: updateAssessmentAccount
    intent: Update an assessment account
    question: How do I change the status of an assessment account?
  - id: deleteAssessmentAccount
    intent: Cancel an assessment account
    question: How do I cancel an assessment account?
  phrasing_ops: 4
  slug: armor-assessments-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: 'FH-AUTH authentication flow endpoints. ## Flow Overview 1. POST `/auth/authorize` with credentials → receive authorization code 2. POST `/auth/token` with code → receive access token 3. Use `Authoriza'
  name: Armor Authentication API
  phrasing_intents:
  - id: TenantOAuth_AuthorizeAsync
    intent: Get an authorization code for the API
    question: How do I get a temporary code to authenticate against the Armor API?
  - id: TenantOAuth_RemoveTokenAsync
    intent: Remove the cached authentication token
    question: How do I clear my cached API token?
  - id: TenantOAuth_TokenAsync
    intent: Exchange an authorization code for an access token
    question: How do I turn an authorization code into an access token?
  - id: TenantOAuth_ReissueAsync
    intent: Reissue a new access token for the current user
    question: How do I get a fresh access token without logging in again?
  - id: Me_GetMeAsync
    intent: Get information about the current user
    question: Who am I logged in as on the API?
  - id: Me_GetMeUserAsync
    intent: Get the current user's user object
    question: What user object belongs to the user I'm logged in as?
  phrasing_ops: 6
  slug: armor-authentication-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Cloud connection management operations
  name: Armor Cloud Connections API
  phrasing_intents:
  - id: getCloudConnectionsByAccountId
    intent: List cloud connections for an account
    question: Which cloud connections are configured on my account?
  - id: getConnectionServiceTypes
    intent: List cloud connection service types
    question: What service types can I connect to, like AWS or Azure?
  - id: getCloudConnectionDetail
    intent: Get a cloud connection's details
    question: How do I view the details of one cloud connection?
  phrasing_ops: 3
  slug: armor-cloud-connections-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Connector management operations
  name: Armor Connector API
  phrasing_intents:
  - id: getAwsBaseConfig
    intent: Get AWS IAM config for ECR connectors
    question: What IAM values do I need before configuring an AWS ECR connector?
  - id: getAllConnectors
    intent: List all container security connectors
    question: Which cloud and registry connectors are configured in my account?
  - id: createConnector
    intent: Create a container security connector
    question: How do I connect my AWS ECR registry to container security?
  - id: getConnectorDetail
    intent: Get a container security connector
    question: What are the details of one specific connector?
  - id: deleteConnector
    intent: Delete a container security connector
    question: How do I remove a registry connector I no longer use?
  phrasing_ops: 5
  slug: armor-connector-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: Cloud Security Posture Management cloud connectors
  name: Armor CSPM Connector API
  phrasing_intents:
  - id: listCloudConnectors
    intent: List CSPM cloud connectors
    question: Which cloud connectors are connected to my CSPM account?
  - id: createCloudConnector
    intent: Connect a cloud account to CSPM
    question: How do I connect my AWS account to CSPM?
  - id: getCloudConnectorById
    intent: Get a CSPM cloud connector
    question: What provider and ARN does a specific cloud connector use?
  - id: deleteCloudConnector
    intent: Disconnect a cloud connector
    question: How do I disconnect a cloud connector from CSPM?
  phrasing_ops: 4
  slug: armor-cspm-connector-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: CSPM control remediation information
  name: Armor CSPM Control Remediation API
  phrasing_intents:
  - id: getCspmControlRemediation
    intent: Get remediation steps for a CSPM control
    question: What remediation steps are recommended for a specific cloud security control?
  phrasing_ops: 1
  slug: armor-cspm-control-remediation-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: CSPM policy management
  name: Armor CSPM Policies API
  phrasing_intents:
  - id: getCspmPolicies
    intent: List CSPM policies
    question: What cloud security posture management policies are configured?
  phrasing_ops: 1
  slug: armor-cspm-policies-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: CSPM policy controls management
  name: Armor CSPM Policy Controls API
  phrasing_intents:
  - id: getCspmPolicyControls
    intent: Get CSPM policy controls
    question: Which controls are in a given CSPM policy?
  phrasing_ops: 1
  slug: armor-cspm-policy-controls-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: CSPM report operations
  name: Armor CSPM Report API
  phrasing_intents:
  - id: listCspmReports
    intent: List CSPM compliance reports
    question: What compliance reports have been generated for my cloud environment?
  - id: runCspmReport
    intent: Run a CSPM report configuration
    question: How do I trigger a compliance report from a saved configuration?
  - id: getCspmReportById
    intent: Get a CSPM report
    question: What does one CSPM report contain?
  - id: deleteCspmReport
    intent: Delete a CSPM report configuration
    question: How do I delete a CSPM report configuration?
  - id: getCspmReportControlResources
    intent: List resources failing a CSPM control
    question: Which resources fail a particular control in my CSPM report?
  phrasing_ops: 5
  slug: armor-cspm-report-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: CSPM report configuration management
  name: Armor CSPM Report Configuration API
  phrasing_intents:
  - id: getCspmReportConfiguration
    intent: Get Cloud Security Posture Management report settings
    question: Which Cloud Security Posture Management reports are configured for one cloud provider?
  - id: createCspmReportConfiguration
    intent: Create a CSPM report configuration
    question: How do I schedule a CSPM report for my cloud connectors?
  phrasing_ops: 2
  slug: armor-cspm-report-configuration-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: CSPM resource management
  name: Armor CSPM Resources API
  phrasing_intents:
  - id: listCspmResources
    intent: List CSPM resources
    question: Which cloud resources does CSPM monitor?
  - id: getCspmResourceById
    intent: Get a CSPM resource
    question: What details are available for one CSPM resource?
  phrasing_ops: 2
  slug: armor-cspm-resources-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: CSPM cloud connector summary
  name: Armor CSPM Summary API
  phrasing_intents:
  - id: getCspmSummary
    intent: Get the CSPM CloudConnector summary
    question: How do I get the CloudConnector summary for CSPM?
  phrasing_ops: 1
  slug: armor-cspm-summary-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: CSPM cloud connector usage
  name: Armor CSPM Usage API
  phrasing_intents:
  - id: getCspmUsage
    intent: Get CSPM CloudConnector usage
    question: How many CloudConnectors did my CSPM account use last month?
  phrasing_ops: 1
  slug: armor-cspm-usage-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Investigation package and live response operations
  name: Armor Defender - Investigation API
  phrasing_intents:
  - id: getPackageUri
    intent: Get a Defender investigation package download link
    question: How do I download the investigation package collected from a machine?
  - id: getLiveResponseResult
    intent: Get a live response command's results download link
    question: How do I download the results of a live response command?
  phrasing_ops: 2
  slug: armor-defender-investigation-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Execute and manage actions on Microsoft Defender machines
  name: Armor Defender - Machine Actions API
  phrasing_intents:
  - id: getMachineActions
    intent: List Defender machine actions
    question: Which Defender machine actions have been run across my machines?
  - id: getMachineAction
    intent: Get one Defender machine action
    question: What details are recorded for a specific Defender machine action?
  - id: executeMachineAction
    intent: Run a Defender action on a machine
    question: How do I isolate a machine in Defender?
  phrasing_ops: 3
  slug: armor-defender-machine-actions-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Microsoft Defender machine/device management
  name: Armor Defender - Machines API
  phrasing_intents:
  - id: getMachines
    intent: List machines in Defender for Endpoint
    question: Which devices are registered in Defender for Endpoint for my customer account?
  phrasing_ops: 1
  slug: armor-defender-machines-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Operations for retrieving and managing detection rules
  name: Armor Detection Rules API
  phrasing_intents:
  - id: getRulesForCustomer
    intent: List Microsoft Sentinel detection rules
    question: Which Microsoft Sentinel detection rules are deployed in my subscriptions?
  phrasing_ops: 1
  slug: armor-detection-rules-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The detection resource enables an API customer to build a webhook detection configuration.
  name: Armor Detections API
  phrasing_intents:
  - id: getDetectionConfiguration
    intent: Get the account's detection configuration
    question: What detection configuration is my account using?
  - id: createDetectionConfiguration
    intent: Create a detection configuration
    question: How do I set up a new detection configuration for events?
  - id: updateDetectionConfiguration
    intent: Update a detection configuration
    question: Can I change the events or format of an existing detection config?
  - id: deleteDetectionConfiguration
    intent: Delete a detection configuration
    question: How do I remove a detection configuration?
  phrasing_ops: 4
  slug: armor-detections-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Endpoint Detection and Response operations
  name: Armor EDR API
  phrasing_intents:
  - id: getEdrUninstallCode
    intent: Get an EDR uninstall code for a core instance
    question: How do I get the uninstall code for an Armor EDR agent on a core instance?
  - id: getEdrSignUp
    intent: Get EDR sign-up details and provision status
    question: What EDR plan and license count have we signed up for?
  - id: createEdrSignUp
    intent: Sign up for EDR and choose a plan and licenses
    question: How do I sign up for EDR and choose how many licenses?
  - id: getEdrConfiguration
    intent: Get EDR configuration for Carbon Black Cloud
    question: What configuration is needed to set up EDR in Carbon Black Cloud?
  - id: createEdrConfiguration
    intent: Configure EDR in Carbon Black Cloud
    question: How do I set up EDR configuration in Carbon Black Cloud for my organization?
  - id: getEdrEventForwarder
    intent: List EDR event forwarders in Carbon Black Cloud
    question: Which event forwarders are configured for EDR in Carbon Black Cloud?
  - id: getEdrUsage
    intent: Get EDR license usage details
    question: How many EDR licenses are in use?
  phrasing_ops: 7
  slug: armor-edr-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The event-type resource enables an API user to maintain the event types.
  name: Armor Events API
  phrasing_intents:
  - id: getEventTypes
    intent: List event types for webhooks
    question: Which event types can I subscribe to for detections and incidents?
  phrasing_ops: 1
  slug: armor-events-api
- baseURL: https://api.logs.armor.com
  baseurl_source: contract
  description: Operations for managing flow sources
  name: Armor Flow Sources API
  phrasing_intents:
  - id: getFlowSources
    intent: List flow sources
    question: Which flow sources are available to collect network flow data?
  - id: createFlowSource
    intent: Add a flow source
    question: How do I add a new flow source for network flow data?
  - id: updateFlowSource
    intent: Update a flow source
    question: How do I change the port a flow source listens on?
  - id: getFlowCollectors
    intent: List flow collectors
    question: Which flow collectors are provisioned for network flow collection?
  - id: allocateFlowSource
    intent: Allocate a flow source
    question: How do I enable network flow collection by allocating a flow source?
  phrasing_ops: 5
  slug: armor-flow-sources-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Service health and monitoring endpoints
  name: Armor Health API
  phrasing_intents:
  - id: aipHealthCheck
    intent: Check the AI Platform service health
    question: Is the AI Platform Middleware up and responding?
  - id: defenderHealthCheck
    intent: Check the Defender Middleware health
    question: Is the Defender Middleware service running?
  - id: rulesHealthCheck
    intent: Check the detection rules service health
    question: Is the Detection Middleware service up?
  - id: jsmHealthCheck
    intent: Check the JSM Middleware health
    question: Is the JSM Middleware service running?
  - id: reportsHealthCheck
    intent: Check the Reports service health
    question: Is the Reports service up?
  - id: tiHealthCheck
    intent: Check the threat intelligence middleware health
    question: Is the Threat Intelligence Middleware service up?
  phrasing_ops: 6
  slug: armor-health-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Health monitoring status operations
  name: Armor Health Monitoring Status API
  phrasing_intents:
  - id: getHealthMonitoringStatus
    intent: List health statuses of core instances
    question: Which of my core instances are currently reporting health issues?
  - id: getHealthMonitoringStatusByCoreInstanceId
    intent: Get health status of one core instance
    question: What is the current health status of a specific core instance?
  phrasing_ops: 2
  slug: armor-health-monitoring-status-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Image management operations
  name: Armor Image API
  phrasing_intents:
  - id: getAllImages
    intent: List container images
    question: Which container images are registered in my account?
  - id: getImageDetail
    intent: Get a container image's details
    question: What are the details of one specific container image?
  phrasing_ops: 2
  slug: armor-image-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Infrastructure API from Armor — 35 operation(s) for infrastructure.
  name: Armor Infrastructure API
  phrasing_intents:
  - id: Task_GetList
    intent: List scheduled events for an entity
    question: What scheduled events are set up on one of my workloads?
  - id: Task_CancelTask
    intent: Cancel a scheduled event on an entity
    question: How do I cancel a scheduled event on a workload?
  - id: Task_GetTaskList
    intent: List scheduled events across all accounts
    question: Which scheduled events exist across every account?
  - id: App_GetAppList
    intent: List workloads on my account
    question: What workloads are associated with my account?
  - id: Tier_GetAppTiers
    intent: List tiers on a workload
    question: Which tiers are on a particular workload?
  - id: Tier_AddTier
    intent: Add a tier to a workload
    question: How do I group servers into a new tier on a workload?
  - id: Tier_Get
    intent: Get a tier on a workload
    question: What are the details of one tier on a workload?
  - id: Tier_UpdateTier
    intent: Update a tier on a workload
    question: Can I rename or change an existing tier on a workload?
  phrasing_ops: 45
  slug: armor-infrastructure-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Security incident management
  name: Armor JSM - Incidents API
  phrasing_intents:
  - id: listIncidents
    intent: List security incidents
    question: Which security incidents are open in Jira Service Management?
  - id: getIncidentDetails
    intent: Get a security incident
    question: What alerts and evidence are attached to a specific incident?
  - id: addIncidentComment
    intent: Comment on a security incident
    question: How do I add a comment to a JSM incident?
  - id: getCommentAttachments
    intent: Get attachments on an incident comment
    question: Where do I download the files attached to an incident comment?
  phrasing_ops: 4
  slug: armor-jsm-incidents-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Metrics aggregation and reporting
  name: Armor JSM - Metrics API
  phrasing_intents:
  - id: getIncidentMetrics
    intent: Get incident summary metrics
    question: What is the event-to-incident ratio trend over time?
  - id: getThreatIntelUpdates
    intent: Get threat intelligence updates
    question: What threat feeds and vulnerability summaries have been ingested?
  - id: getDataIngestionMetrics
    intent: Get data ingestion metrics
    question: How much data has been ingested into DynamoDB for my customer?
  phrasing_ops: 3
  slug: armor-jsm-metrics-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: JSM organization management
  name: Armor JSM - Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: List Jira Service Management organizations I can access
    question: Which Jira Service Management organizations can I see?
  phrasing_ops: 1
  slug: armor-jsm-organizations-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Service request management
  name: Armor JSM - Service Requests API
  phrasing_intents:
  - id: listServiceRequests
    intent: List service requests
    question: What service requests have been raised in Service Management?
  phrasing_ops: 1
  slug: armor-jsm-service-requests-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Keys API from Armor — 2 operation(s) for keys.
  name: Armor Keys API
  phrasing_intents:
  - id: Keys_GetApiTokenList
    intent: List a user's API keys
    question: Which API keys does a user have?
  - id: Keys_RenameAPIKey
    intent: Rename an API key
    question: Can I rename an API key I created?
  - id: Keys_CreateAPIKey
    intent: Create an API key
    question: How do I generate a new API key for a user?
  - id: Keys_DeleteApiKey
    intent: Delete an API key
    question: Can I revoke an API key?
  phrasing_ops: 4
  slug: armor-keys-api
- baseURL: https://api.logs.armor.com
  baseurl_source: contract
  description: Operations for managing log endpoints
  name: Armor Log Endpoints API
  phrasing_intents:
  - id: getLogEndpoints
    intent: List log endpoints
    question: Which log endpoints are configured for my organization?
  - id: allocateLogEndpoint
    intent: Allocate a log endpoint
    question: How do I get a managed endpoint to send logs to?
  phrasing_ops: 2
  slug: armor-log-endpoints-api
- baseURL: https://api.logs.armor.com
  baseurl_source: contract
  description: Operations for managing log groups
  name: Armor Log Groups API
  phrasing_intents:
  - id: getLogGroups
    intent: List log groups
    question: Which log groups are configured for log forwarding?
  phrasing_ops: 1
  slug: armor-log-groups-api
- baseURL: https://api.logs.armor.com
  baseurl_source: contract
  description: Operations for managing log sources
  name: Armor Log Sources API
  phrasing_intents:
  - id: getLogSources
    intent: List configured log sources
    question: Which log sources are configured for log ingestion?
  - id: createLogSource
    intent: Create a log source
    question: How do I start ingesting logs from a new server?
  - id: deleteLogSource
    intent: Delete a log source
    question: How do I stop log ingestion from a server?
  - id: updateLogSource
    intent: Update a log source
    question: How do I change the configuration of an existing log source?
  phrasing_ops: 4
  slug: armor-log-sources-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Malware configuration APIs. These APIs are only available for specific partners.
  name: Armor Malware Configuration API
  phrasing_intents:
  - id: getExclusionLists
    intent: List malware exclusion lists
    question: Which files, extensions or directories are excluded from malware scans?
  - id: createExclusionList
    intent: Create a malware exclusion list
    question: How do I add a file extension to the malware exclusion list?
  - id: updateExclusionList
    intent: Update an exclusion list
    question: How do I change the items in an existing exclusion list?
  - id: deleteExclusionList
    intent: Delete an exclusion list
    question: How do I remove a file extension from the malware exclusion list?
  - id: getMalwareExclusionConfigs
    intent: List malware exclusion configurations
    question: What malware exclusion configurations are set up for my account?
  - id: createMalwareExclusionConfig
    intent: Create a malware exclusion configuration
    question: How do I create a malware exclusion config that skips certain directories?
  - id: updateMalwareExclusionConfig
    intent: Update a malware exclusion configuration
    question: How do I change which files are excluded from malware scans?
  - id: deleteMalwareExclusionConfig
    intent: Delete a malware exclusion configuration
    question: How do I remove a malware exclusion config?
  phrasing_ops: 9
  slug: armor-malware-configuration-api
- baseURL: https://api.logs.armor.com
  baseurl_source: contract
  description: Meta resources and utility operations
  name: Armor Meta API
  phrasing_intents:
  - id: checkHostnameAvailability
    intent: Check whether a log source hostname is available
    question: Is a hostname already taken by another log source?
  - id: getLogSourceTypes
    intent: List log source types and their protocols
    question: Which log source types exist and what protocols do they support?
  phrasing_ops: 2
  slug: armor-meta-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Network Services API from Armor — 23 operation(s) for network services.
  name: Armor Network Services API
  phrasing_intents:
  - id: Groups_GetGroups
    intent: List firewall groups on a device
    question: Which firewall groups exist on my organization vDC?
  - id: Groups_CreateGroup
    intent: Create a firewall group
    question: How do I create a new firewall group on a device?
  - id: Groups_GetGroup
    intent: Get a firewall group
    question: What are the details of one firewall group?
  - id: Groups_UpdateGroup
    intent: Update a firewall group
    question: How do I rename or redescribe a firewall group?
  - id: Groups_DeleteGroup
    intent: Delete a firewall group
    question: How do I remove a firewall group?
  - id: Firewall_CreateIndividualRule
    intent: Create a firewall rule on a device
    question: How do I add a single firewall rule to a device?
  - id: Firewall_GetFirewallRuleById
    intent: Get a firewall rule
    question: What does one firewall rule contain?
  - id: Firewall_UpdateIndividualRule
    intent: Update a firewall rule
    question: How do I change an existing firewall rule?
  phrasing_ops: 39
  slug: armor-network-services-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The notification resource enables an API customer to build a webhook notification configuration.
  name: Armor Notifications API
  phrasing_intents:
  - id: getNotificationConfigurations
    intent: List notification configurations
    question: Which events am I currently notified about?
  - id: createNotificationConfiguration
    intent: Create a notification configuration
    question: How do I get notified by email when a new event happens?
  - id: getNotificationConfigurationById
    intent: Get a notification configuration
    question: What events does a specific notification configuration cover?
  - id: updateNotificationConfiguration
    intent: Update a notification configuration
    question: How do I change the email on an existing notification configuration?
  - id: deleteNotificationConfiguration
    intent: Delete a notification configuration
    question: How do I stop notifications by deleting a config?
  phrasing_ops: 5
  slug: armor-notifications-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Preferences resource describes a list of user-level preferences.
  name: Armor Preferences API
  phrasing_intents:
  - id: getUserPreferences
    intent: Get my notification preferences
    question: How do I see which notifications I'm receiving?
  - id: createOrUpdateUserPreferences
    intent: Update a logged-in user's notification preference
    question: How do I turn off email notifications for a user?
  - id: listPreferencesForOrg
    intent: List notification preferences across an organization
    question: Which users in my organization have which preferences set?
  phrasing_ops: 3
  slug: armor-preferences-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Registry management operations
  name: Armor Registry API
  phrasing_intents:
  - id: getAllRegistries
    intent: List container registries
    question: Which container registries are connected to my account?
  - id: createRegistry
    intent: Connect a container registry
    question: How do I connect my own container registry to Armor?
  - id: getRegistryDetail
    intent: Get a container registry's details
    question: What repositories and regions does a specific registry cover?
  - id: deleteRegistry
    intent: Delete a container registry
    question: How do I disconnect and remove a registry?
  - id: getVendorTypes
    intent: List cloud registries Armor supports
    question: Which public cloud container registries can I connect to Armor?
  phrasing_ops: 5
  slug: armor-registry-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Monthly Security Report file management and retrieval
  name: Armor Reports - MSR API
  phrasing_intents:
  - id: listMSRFiles
    intent: List monthly security reports
    question: Which monthly security reports are available for my account?
  - id: getMSRFile
    intent: Download a monthly security report
    question: How do I download a specific monthly security report?
  phrasing_ops: 2
  slug: armor-reports-msr-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The tasks resource enables an API customer to schedule, cancel and view agent CLI operations.
  name: Armor Scheduled Tasks API
  phrasing_intents:
  - id: getCliResultsByCoreInstanceId
    intent: List CLI command results for a core instance
    question: What CLI commands have run on a particular core instance?
  - id: getProducts
    intent: List agent products and commands
    question: Which products and CLI commands does the agent support?
  - id: getScheduledTasks
    intent: List scheduled tasks
    question: Which tasks are scheduled to run on my VMs?
  - id: scheduleTask
    intent: Schedule a CLI task on VMs
    question: How do I run a CLI command on several VMs at once?
  - id: getScheduledTasksPaginated
    intent: Paginate scheduled tasks
    question: Can I page through scheduled tasks with a top and skip?
  - id: getTaskDetails
    intent: Get a scheduled task
    question: What is the status of one scheduled task?
  - id: updateTask
    intent: Cancel or update a scheduled task
    question: How do I cancel a scheduled task?
  phrasing_ops: 7
  slug: armor-scheduled-tasks-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The secure notes resource allows users to securely store and manage sensitive information such as passwords, credentials, and other confidential data.
  name: Armor Secure Notes API
  phrasing_intents:
  - id: getAllSecureNotes
    intent: List secure notes
    question: What secure notes exist in my account?
  - id: createSecureNote
    intent: Create a secure note
    question: How do I create a new encrypted note for my account?
  - id: getSecureNoteById
    intent: Get a secure note's summary
    question: Can I read a secure note without revealing its encrypted content?
  - id: updateSecureNote
    intent: Update a secure note
    question: How do I rename an existing secure note?
  - id: deleteSecureNote
    intent: Delete a secure note
    question: How do I permanently remove a secure note?
  - id: revealSecureNoteContent
    intent: Reveal a secure note's content
    question: How do I read the encrypted content of a secure note?
  phrasing_ops: 6
  slug: armor-secure-notes-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Security Analytics API from Armor — 2 operation(s) for security analytics.
  name: Armor Security Analytics API
  phrasing_intents:
  - id: SecurityAnalytics_SecurityAnalyticsOverview
    intent: Get the security analytics overview
    question: What does the security analytics overview show?
  - id: SecurityResource_GetSecurityResources
    intent: List security resources
    question: Which security resources are available?
  phrasing_ops: 2
  slug: armor-security-analytics-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Security API from Armor — 29 operation(s) for security.
  name: Armor Security API
  phrasing_intents:
  - id: Trend_GetCoreInstanceTrendSecurityDetails
    intent: Get anti-malware scan data for a host
    question: How do I see the anti-malware scan results for one specific host?
  - id: Trend_GetAvamScanResults
    intent: List anti-malware status by host
    question: Which of my hosts have anti-malware issues?
  - id: Trend_GetAvamOverAllStatus
    intent: Get aggregate anti-malware status
    question: What is the overall anti-malware status across all hosts?
  - id: Trend_GetFimResults
    intent: List file integrity monitoring status by host
    question: Which hosts have file integrity monitoring alerts?
  - id: Trend_GetFimOverAllStatus
    intent: Get aggregate file integrity monitoring status
    question: What is the overall file integrity monitoring status across all hosts?
  - id: TrendManualScan_StartManualScan
    intent: Start a manual malware scan on a server
    question: How do I trigger a manual Trend malware scan on a server?
  - id: TrendManualScan_GetCurrentAndPastScan
    intent: List current and past manual malware scans
    question: What manual malware scans are currently running or have run?
  - id: Packages_GetDevicePackages
    intent: Get OS patching status for a VM
    question: How up to date are the OS patches on a specific VM?
  phrasing_ops: 30
  slug: armor-security-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Security detection event operations
  name: Armor Security Detection Events API
  phrasing_intents:
  - id: listDetectionEvents
    intent: List events for a security detection
    question: What happened during a particular security detection?
  phrasing_ops: 1
  slug: armor-security-detection-events-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Security detection operations
  name: Armor Security Detections API
  phrasing_intents:
  - id: getDetectionDetail
    intent: Get a security detection
    question: What happened in a specific security detection?
  - id: listDetections
    intent: List security detections (legacy)
    question: Which security detections have been raised?
  - id: listDetectionsV2
    intent: List detections with pagination
    question: Can I page through detections with a pagination token?
  - id: listParentCustomerDetections
    intent: List detections for a parent customer
    question: What detections are raised for a parent customer?
  - id: listParentCustomerDetectionsV2
    intent: List parent customer detections with pagination
    question: Can I page through a parent customer's detections?
  phrasing_ops: 5
  slug: armor-security-detections-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Security detections overview operations
  name: Armor Security Detections Overview API
  phrasing_intents:
  - id: getSecurityDetectionsOverview
    intent: Get the security detections overview
    question: What security detections are showing up across my account?
  phrasing_ops: 1
  slug: armor-security-detections-overview-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Security Incidents API from Armor — 2 operation(s) for security incidents.
  name: Armor Security Incidents API
  phrasing_intents:
  - id: SecurityIncidents_GetSecurityIncidents
    intent: List security incidents
    question: What security incidents have been recorded?
  - id: SecurityIncidents_GetSecurityIncidentsSeverityCount
    intent: Count security incidents by severity
    question: How many security incidents are at each severity level?
  phrasing_ops: 2
  slug: armor-security-incidents-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Sensor management operations
  name: Armor Sensor API
  phrasing_intents:
  - id: getAllSensors
    intent: List installed container sensors
    question: Which container sensors are installed in my account?
  phrasing_ops: 1
  slug: armor-sensor-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Support API from Armor — 16 operation(s) for support.
  name: Armor Support API
  phrasing_intents:
  - id: Tickets_GetTicketComments
    intent: List comments on a support ticket
    question: What have been said on a support ticket so far?
  - id: Tickets_CreateTicketComment
    intent: Comment on a JSD ticket
    question: How do I add a note to a Jira Service Desk ticket?
  - id: Tickets_GetIssueDetails
    intent: Get a support ticket's details
    question: What are the details of a support ticket?
  - id: Tickets_GetAvailableIssueStatuses
    intent: List status transitions for a ticket
    question: Which statuses can a ticket be moved to?
  - id: Tickets_TransitionIssueStatus
    intent: Change a ticket's status
    question: How do I move a ticket to a new status?
  - id: Tickets_GetTicket
    intent: Retrieve an archived support ticket
    question: Can I look up a ticket by its number in the archive?
  - id: Tickets_GetAttachment
    intent: Download an attachment from a ticket
    question: How do I download a file attached to a support ticket?
  - id: Tickets_GetPagedTicketsCount
    intent: Count all support tickets
    question: How many support tickets are on my account?
  phrasing_ops: 18
  slug: armor-support-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Tag management operations
  name: Armor Tags API
  phrasing_intents:
  - id: getAllTags
    intent: List all tags on the account
    question: What tags are defined across my whole account?
  - id: getResourcesByTag
    intent: Find resources tagged with a given tag
    question: Which resources carry a particular tag?
  - id: getTagsByResource
    intent: List tags on a resource
    question: What tags are applied to a specific resource?
  - id: createTag
    intent: Tag a resource
    question: How do I tag a resource with a new tag?
  - id: createLockedTag
    intent: Lock tags on a resource
    question: How do I lock tags on a resource so they can't be removed?
  - id: deleteLockedTag
    intent: Unlock tags on a resource
    question: How do I unlock tags on a resource?
  - id: deleteAllTagsByResourceId
    intent: Remove all tags from a resource
    question: How do I clear every tag off a resource?
  - id: deleteTag
    intent: Remove tags from a resource
    question: How do I remove specific tags from a resource?
  phrasing_ops: 8
  slug: armor-tags-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Customer-specific threat intelligence
  name: Armor TI - Customer Intelligence API
  phrasing_intents:
  - id: getCustomerTI
    intent: Get threat intelligence for a customer
    question: What threat intelligence is available for my customer?
  phrasing_ops: 1
  slug: armor-ti-customer-intelligence-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Proxy endpoint for OpenCTI GraphQL queries
  name: Armor TI - GraphQL API
  phrasing_intents:
  - id: proxyGraphQL
    intent: Run OpenCTI GraphQL queries
    question: How do I run a GraphQL query against OpenCTI through Armor?
  phrasing_ops: 1
  slug: armor-ti-graphql-api
- baseURL: https://mdr.api.secure-prod.services
  baseurl_source: contract
  description: Retrieve threat actor intelligence data
  name: Armor TI - Threat Actors API
  phrasing_intents:
  - id: getAllThreatActors
    intent: List all threat actors
    question: Which threat actors are tracked in Armor Threat Intelligence?
  - id: getThreatActorsByCountry
    intent: List threat actors by country
    question: Which threat actors originate from or operate out of a given country?
  - id: getThreatActorById
    intent: Get a threat actor profile
    question: What are the TTPs and history of a specific threat actor?
  phrasing_ops: 3
  slug: armor-ti-threat-actors-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Infrastructure management toolbox operations
  name: Armor Toolbox API
  phrasing_intents:
  - id: getVirtualMachines
    intent: List virtual machines
    question: Which virtual machines are running in my account?
  - id: getOperatingSystems
    intent: List operating systems
    question: What operating systems can I install on virtual machines?
  phrasing_ops: 2
  slug: armor-toolbox-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The tours resource describes a list of UI tours that help users learn about features in the ARMOR Management Portal. The preferences stored in this resource aid the portal in determining which tours s
  name: Armor Tours API
  phrasing_intents:
  - id: getTourPreferences
    intent: Get a user's onboarding tour preferences
    question: Which onboarding tours has a user completed?
  - id: updateTourPreferences
    intent: Update a user's onboarding tour preferences
    question: How do I mark an onboarding tour as completed for a user?
  phrasing_ops: 2
  slug: armor-tours-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: Trend AV report operations
  name: Armor Trend API
  phrasing_intents:
  - id: getTrendAvReport
    intent: Get Trend AV report details
    question: How do I get the details of a Trend AV report?
  phrasing_ops: 1
  slug: armor-trend-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Utilization API from Armor — 2 operation(s) for utilization.
  name: Armor Utilization API
  phrasing_intents:
  - id: Utilization_GetUtilization
    intent: Get utilization for an account
    question: How much of my account's utilization was used over a period?
  - id: Utilization_GetUsagePerCoreInstance
    intent: Get utilization per core instance
    question: How do I break down utilization by core instance?
  phrasing_ops: 2
  slug: armor-utilization-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: Vulnerability scan exclusions management
  name: Armor VS Exclusions API
  phrasing_intents:
  - id: listVsExclusions
    intent: List vulnerability scan exclusions
    question: Which vulnerabilities are currently excluded from vulnerability scans?
  - id: createVsExclusion
    intent: Exclude a vulnerability from scans
    question: How do I exclude a known vulnerability from future vulnerability scans?
  - id: deleteVsExclusion
    intent: Remove a vulnerability scan exclusion
    question: How do I stop excluding a vulnerability from scans?
  - id: getExcludedAssets
    intent: List assets excluded for a vulnerability
    question: Which assets are excluded for a particular vulnerability exclusion?
  phrasing_ops: 4
  slug: armor-vs-exclusions-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: Vulnerability scan reports
  name: Armor VS Reports API
  phrasing_intents:
  - id: generateVulnerabilityReport
    intent: Import a vulnerability scan report
    question: How do I import a scan report into Armor?
  - id: listVsSummaryReports
    intent: List vulnerability scan summary reports
    question: Which vulnerability scan summary reports have been generated?
  - id: generateDetailedVsReport
    intent: Generate a detailed vulnerability scan report
    question: How do I generate a detailed report of my vulnerabilities?
  - id: getVsExportData
    intent: Get vulnerability scan data for CSV export
    question: How do I export my vulnerability scan results as CSV?
  phrasing_ops: 4
  slug: armor-vs-reports-api
- baseURL: https://compliance.api.secure-prod.services
  baseurl_source: contract
  description: Vulnerability scanning operations
  name: Armor Vulnerability Scanning API
  phrasing_intents:
  - id: getVsAssetVulnerabilities
    intent: List vulnerabilities found on an asset
    question: Which vulnerabilities were found on a specific asset in a vulnerability scan?
  - id: getAssetVulnerabilitiesPaged
    intent: List asset vulnerabilities with pagination
    question: Can I page through the vulnerabilities found on an asset?
  - id: getCurrentVulnerabilities
    intent: List current vulnerabilities across all assets
    question: What vulnerabilities are currently open across my assets?
  - id: getCurrentVulnerabilityDetail
    intent: Get details of one current vulnerability
    question: What does a specific current vulnerability report say?
  - id: getVmsByScanId
    intent: List VMs found in a vulnerability scan
    question: Which virtual machines did a vulnerability scan find?
  - id: getVulnerabilitiesByScanId
    intent: List vulnerabilities found in a scan
    question: What vulnerabilities did a particular scan report find?
  - id: getVulnerabilitiesWithAssetsCount
    intent: List scan vulnerabilities with affected assets count
    question: Can I see how many assets each vulnerability affects?
  - id: getVulnerabilityDetailByScanId
    intent: Get a vulnerability's details from a scan
    question: What does a specific vulnerability report say in a given scan?
  phrasing_ops: 8
  slug: armor-vulnerability-scanning-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The ContextSensitiveHelp API from Armor — 1 operation(s) for contextsensitivehelp.
  name: Armor Context Sensitive Help API
  phrasing_intents:
  - id: ContextSensitiveHelp_GetHelpDocumentLinkByRoute
    intent: Get a help document link for a route
    question: How do I get the help document link for a given route in Armor?
  phrasing_ops: 1
  slug: armor-contextsensitivehelp-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The EdrHealth API from Armor — 1 operation(s) for edrhealth.
  name: Armor Edr Health API
  phrasing_intents:
  - id: EdrHealth_GetEdrHealthDetails
    intent: Get EDR health details for a core instance
    question: Is the EDR service healthy on a particular core instance?
  phrasing_ops: 1
  slug: armor-edrhealth-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Health Monitoring API from Armor — 8 operation(s) for health monitoring.
  name: Armor Health Monitoring API
  phrasing_intents:
  - id: ServiceHealth_GetOverallServiceHealth
    intent: Get overall service health
    question: Is the core service up and healthy right now?
  - id: ServiceHealth_GetCurrentCoreAgentVersion
    intent: Get the core agent version
    question: Which version of the core agent is running?
  - id: ServiceHealth_HealthStatusCore
    intent: Get core instance health status
    question: Is a specific core instance healthy?
  - id: ServiceHealth_HealthStatusCorePublic
    intent: Check public health status of a core instance
    question: What does the public health endpoint report for a core instance?
  - id: ServiceHealth_GetLogHealthStatusForVm
    intent: Get log health status for a core instance
    question: What is the log health status for a core instance?
  - id: ServiceHealth_GetCurrentLogVersion
    intent: Get the current log version for an OS provider
    question: Which log version is current for a given OS provider?
  - id: ServiceHealth_OnDemandTrendStatusCoreInstance
    intent: Request on-demand trend status for a core instance
    question: Can I trigger a trend status check for a core instance on demand?
  - id: ServiceHealth_GetServiceHealth
    intent: Get service health statistics
    question: What are the overall service health statistics?
  phrasing_ops: 8
  slug: armor-health-monitoring-api
- baseURL: https://api.armor.com
  baseurl_source: declared
  description: The Security Services API from Armor — 8 operation(s) for security services.
  name: Armor Security Services API
  phrasing_intents:
  - id: IprmCustomList_CreateCustomListEntryAsync
    intent: Add an IP to a custom block list
    question: How do I block a suspicious IP address with a custom rule?
  - id: IprmCustomList_DeleteCustomListEntryAsync
    intent: Remove an IP from a custom block list
    question: How do I unblock an IP I added to a custom list?
  - id: IprmEvents_GetIprmEventsAsync
    intent: List IP threat lookup events
    question: Which IPs did my account look up for threats recently?
  - id: IprmDetection_LookupIpFromIprmAsync
    intent: Look up an IP for threat intelligence
    question: How do I check whether an IP is malicious?
  - id: IprmEvents_GetIprmEventsOverview
    intent: Get an overview of IP threat lookup events
    question: What does the overall IP threat lookup activity look like for my account?
  - id: IprmEvents_GetIprmEventsTotalAndLookupTypeAsync
    intent: Get total threat lookup events and lookup types
    question: How many threat lookup events has my account had, and by lookup type?
  - id: IprmEvents_GetIprmEventsUsageHistory
    intent: Get IP threat lookup usage history
    question: How has my IP threat lookup usage changed over time?
  - id: IprmUsers_GetTopIprmUsersAsync
    intent: List the top threat lookup users
    question: Who are the top users of IP threat lookup in my account?
  phrasing_ops: 8
  slug: armor-security-services-api
artifact_total: 162
asyncapis:
- description: ''
  name: Armor Webhooks Events
  slug: armor-webhooks-events
collections:
- collection_type: open
  name: Armor Log Management Access Control Lists API
  slug: open-armor-access-control-lists-api
- collection_type: open
  name: Container Security Account API
  slug: open-armor-account-api
- collection_type: open
  name: Armor Services Account Management API
  slug: open-armor-account-management-api
- collection_type: open
  name: Armor Services Account Primary Billing API
  slug: open-armor-accountprimarybilling-api
- collection_type: open
  name: Armor Services Active Response API
  slug: open-armor-activeresponse-api
- collection_type: open
  name: Armor Services Advanced Backup API
  slug: open-armor-advanced-backup-api
- collection_type: open
  name: MDR Public AIP - Entity Intelligence API
  slug: open-armor-aip-entity-intelligence-api
- collection_type: open
  name: MDR Public AIP - Incident Data API
  slug: open-armor-aip-incident-data-api
- collection_type: open
  name: Armor Compliance Assessments API
  slug: open-armor-assessments-api
- collection_type: open
  name: Armor FH-AUTH Security Authentication API
  slug: open-armor-authentication-api
- collection_type: open
  name: Accounts Cloud Connections API
  slug: open-armor-cloud-connections-api
- collection_type: open
  name: Container Security Connector API
  slug: open-armor-connector-api
- collection_type: open
  name: Armor Compliance CSPM Connector API
  slug: open-armor-cspm-connector-api
- collection_type: open
  name: Armor Compliance CSPM Control Remediation API
  slug: open-armor-cspm-control-remediation-api
- collection_type: open
  name: Armor Compliance CSPM Policies API
  slug: open-armor-cspm-policies-api
- collection_type: open
  name: Armor Compliance CSPM Policy Controls API
  slug: open-armor-cspm-policy-controls-api
- collection_type: open
  name: Armor Compliance CSPM Report API
  slug: open-armor-cspm-report-api
- collection_type: open
  name: Armor Compliance CSPM Report Configuration API
  slug: open-armor-cspm-report-configuration-api
- collection_type: open
  name: Armor Compliance CSPM Resources API
  slug: open-armor-cspm-resources-api
- collection_type: open
  name: Armor Compliance CSPM Summary API
  slug: open-armor-cspm-summary-api
- collection_type: open
  name: Armor Compliance CSPM Usage API
  slug: open-armor-cspm-usage-api
- collection_type: open
  name: MDR Public Defender - Investigation API
  slug: open-armor-defender-investigation-api
- collection_type: open
  name: MDR Public Defender - Machine Actions API
  slug: open-armor-defender-machine-actions-api
- collection_type: open
  name: MDR Public Defender - Machines API
  slug: open-armor-defender-machines-api
- collection_type: open
  name: MDR Public Detection Rules API
  slug: open-armor-detection-rules-api
- collection_type: open
  name: Armor Webhooks Detections API
  slug: open-armor-detections-api
- collection_type: open
  name: Incident Management EDR API
  slug: open-armor-edr-api
- collection_type: open
  name: Armor Webhooks Events API
  slug: open-armor-events-api
- collection_type: open
  name: Armor Log Management Flow Sources API
  slug: open-armor-flow-sources-api
- collection_type: open
  name: MDR Public Health API
  slug: open-armor-health-api
- collection_type: open
  name: Agent Management Health Monitoring Status API
  slug: open-armor-health-monitoring-status-api
- collection_type: open
  name: Container Security Image API
  slug: open-armor-image-api
- collection_type: open
  name: Armor Services Infrastructure API
  slug: open-armor-infrastructure-api
- collection_type: open
  name: MDR Public JSM - Incidents API
  slug: open-armor-jsm-incidents-api
- collection_type: open
  name: MDR Public JSM - Metrics API
  slug: open-armor-jsm-metrics-api
- collection_type: open
  name: MDR Public JSM - Organizations API
  slug: open-armor-jsm-organizations-api
- collection_type: open
  name: MDR Public JSM - Service Requests API
  slug: open-armor-jsm-service-requests-api
- collection_type: open
  name: Armor Services Keys API
  slug: open-armor-keys-api
- collection_type: open
  name: Armor Log Management Log Endpoints API
  slug: open-armor-log-endpoints-api
- collection_type: open
  name: Armor Log Management Log Groups API
  slug: open-armor-log-groups-api
- collection_type: open
  name: Armor Log Management Log Sources API
  slug: open-armor-log-sources-api
- collection_type: open
  name: Agent Management Malware Configuration API
  slug: open-armor-malware-configuration-api
- collection_type: open
  name: Armor Log Management Meta API
  slug: open-armor-meta-api
- collection_type: open
  name: Armor Services Network Services API
  slug: open-armor-network-services-api
- collection_type: open
  name: Armor Webhooks Notifications API
  slug: open-armor-notifications-api
- collection_type: open
  name: Notifications Preferences API
  slug: open-armor-preferences-api
- collection_type: open
  name: Container Security Registry API
  slug: open-armor-registry-api
- collection_type: open
  name: MDR Public Reports - MSR API
  slug: open-armor-reports-msr-api
- collection_type: open
  name: Agent Management Scheduled Tasks API
  slug: open-armor-scheduled-tasks-api
- collection_type: open
  name: Accounts Secure Notes API
  slug: open-armor-secure-notes-api
- collection_type: open
  name: Armor Services Security Analytics API
  slug: open-armor-security-analytics-api
- collection_type: open
  name: Armor Services Security API
  slug: open-armor-security-api
- collection_type: open
  name: Incident Management Security Detection Events API
  slug: open-armor-security-detection-events-api
- collection_type: open
  name: Incident Management Security Detections API
  slug: open-armor-security-detections-api
- collection_type: open
  name: Incident Management Security Detections Overview API
  slug: open-armor-security-detections-overview-api
- collection_type: open
  name: Armor Services Security Incidents API
  slug: open-armor-security-incidents-api
- collection_type: open
  name: Container Security Sensor API
  slug: open-armor-sensor-api
- collection_type: open
  name: Armor Services Support API
  slug: open-armor-support-api
- collection_type: open
  name: Agent Management Tags API
  slug: open-armor-tags-api
- collection_type: open
  name: MDR Public TI - Customer Intelligence API
  slug: open-armor-ti-customer-intelligence-api
- collection_type: open
  name: MDR Public TI - GraphQL API
  slug: open-armor-ti-graphql-api
- collection_type: open
  name: MDR Public TI - Threat Actors API
  slug: open-armor-ti-threat-actors-api
- collection_type: open
  name: Infrastructure Management Toolbox API
  slug: open-armor-toolbox-api
- collection_type: open
  name: Accounts Tours API
  slug: open-armor-tours-api
- collection_type: open
  name: Incident Management Trend API
  slug: open-armor-trend-api
- collection_type: open
  name: Armor User API
  slug: open-armor-user-api
- collection_type: open
  name: Armor Services Utilization API
  slug: open-armor-utilization-api
- collection_type: open
  name: Armor Compliance VS Exclusions API
  slug: open-armor-vs-exclusions-api
- collection_type: open
  name: Armor Compliance VS Reports API
  slug: open-armor-vs-reports-api
- collection_type: open
  name: Armor Compliance Vulnerability Scanning API
  slug: open-armor-vulnerability-scanning-api
common:
- group: commercial
  href: https://artifacts.apis.io/armor/plans/armor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/armor-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/armor/capabilities/armor-capability-edges.yml
  title: Armor Business Capability Map
  type: CapabilityMap
  url: capabilities/armor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/armor/mcp/armor-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/armor-mcp.yml
- group: other
  href: https://artifacts.apis.io/armor/overlays/armor-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/armor-accounts-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/armor/agentic-access/armor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/armor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/armor/security/armor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/armor/scopes/armor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/armor-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.armor.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.armor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.armor.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.armor.com/
- group: company
  title: ''
  type: Blog
  url: https://res.armor.com/resources/?fwp_type=blog&_type=blog
- group: operate
  title: ''
  type: Support
  url: https://www.armor.com/forms/under-attack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/armor
- group: commercial
  title: ''
  type: Pricing
  url: https://www.armor.com/solutions/pricing
- group: start
  title: ''
  type: SignUp
  url: https://amp.armor.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://armor.pub/docs/Armor-General-Terms-of-Service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.armor.com/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.armor.com/why-armor/trusted-expertise
- group: operate
  title: ''
  type: StatusPage
  url: https://status.armor.com/
- group: agent
  href: https://artifacts.apis.io/armor/llms/armor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armor-llms.txt
- group: auth
  href: https://artifacts.apis.io/armor/authentication/armor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/armor-authentication.yml
- group: build
  href: https://artifacts.apis.io/armor/packages/armor-packages.yml
  title: ''
  type: Packages
  url: packages/armor-packages.yml
- group: build
  href: https://artifacts.apis.io/armor/packages/armor-packages.yml
  title: ''
  type: SDKs
  url: packages/armor-packages.yml
- group: design
  href: https://artifacts.apis.io/armor/conventions/armor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/armor-conventions.yml
- group: design
  href: https://artifacts.apis.io/armor/errors/armor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/armor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/armor/lifecycle/armor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/armor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/armor/conformance/armor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/armor-conformance.yml
- group: design
  href: https://artifacts.apis.io/armor/data-model/armor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/armor-data-model.yml
- group: design
  href: https://artifacts.apis.io/armor/asyncapi/armor-webhooks-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/armor-webhooks-events.yml
- group: agent
  href: https://artifacts.apis.io/armor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/armor/terms/armor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/armor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/armor/privacy/armor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/armor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/armor/eligibility/armor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/armor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/armor/data-license/armor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/armor-data-license.yml
created: '2026-08-06'
description: 'Armor (legal name Armor Defense Inc.) is a cybersecurity company headquartered in Plano, Texas, founded as FireHost in 2009 by Chris Drake and rebranded as Armor as its portfolio expanded from secure cloud hosting into managed security. Armor sells vendor-agnostic, cloud-native managed detection and response (Armor MDR), compliant managed private cloud (Armor Enterprise Cloud), the Armor Agent workload protection agent (formerly Armor Anywhere), and compliance and offensive-security professional services, to more than 1,700 organizations across 40 countries with a 24/7 follow-the-sun SOC operating from Plano, London, Singapore and Pune. Armor publishes a public developer portal at developer.armor.com that serves sixteen machine-readable contracts through ReDoc: four Swagger 2.0 documents for the original v1 Armor Services API on api.armor.com (account management, infrastructure, security and support, 254 operations) and twelve OpenAPI 3.0.3 documents for the v2 platform on
  *.api.secure-prod.services (accounts, agent management, compliance and CSPM, container security, incident management, infrastructure management, log management, notifications, webhooks, the unified MDR public API, and the ARMOR-PSK and FH-AUTH authentication contracts). Armor also publishes a detailed first-party llms.txt at armor.com/llms.txt and holds SOC 2 Type II, HITRUST CSF, PCI DSS Level 1 Service Provider, ISO 27001, TX-RAMP Level 2, HIPAA and Data Privacy Framework attestations.'
finops:
- has_sources: true
  method: derived
  name: Armor Finops
  primary_unit: endpoint
  service_category: ''
  slug: armor-finops
  template: false
image: https://framerusercontent.com/images/iwYUUtUgg7arqxZ6LH5PMsmFouE.png
layout: provider
modified: '2026-08-06'
name: Armor
nav: Providers
network: true
overview: 'Armor publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 73 APIs, including Access Control Lists API, Account API, Account Management API, and 70 more. Tagged areas include Company, Cybersecurity, Managed Detection and Response, Cloud Security, and Compliance.


  The Armor catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Armor''s developer surface includes documentation, API reference, engineering blog, support, pricing, signup flow, authentication, and 28 more developer resources.'
plans:
- name: Armor Plans Pricing
  plan_count: 4
  slug: armor-plans-pricing
- name: Armor Price Estimates
  plan_count: 0
  slug: armor-price-estimates
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Armor API Rules
  rule_count: 60
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 17
  slug: armor-rules
scopes:
- name: Armor Scopes
  scope_count: 4
  slug: armor-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.92
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 59.8
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 24.7
      total: 73
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/armor/armor-2026-08-07T161726.png
security:
- kind: authentication
  name: Armor Authentication
  slug: armor-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Armor Domain Security
  slug: armor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 10
skills:
- name: Contain a machine through Microsoft Defender
  slug: armor-contain-defender-machine
  url: https://artifacts.apis.io/armor/skills/armor-contain-defender-machine.md
- name: Manage the Armor Agent fleet
  slug: armor-manage-agent-fleet
  url: https://artifacts.apis.io/armor/skills/armor-manage-agent-fleet.md
- name: Retrieve the Armor monthly security report and metrics
  slug: armor-monthly-security-report
  url: https://artifacts.apis.io/armor/skills/armor-monthly-security-report.md
- name: Onboard a log source into Armor SIEM
  slug: armor-onboard-log-source
  url: https://artifacts.apis.io/armor/skills/armor-onboard-log-source.md
- name: Run a CSPM report and remediate a failing control
  slug: armor-run-cspm-report
  url: https://artifacts.apis.io/armor/skills/armor-run-cspm-report.md
- name: Connect a container registry to Armor container security
  slug: armor-secure-container-registry
  url: https://artifacts.apis.io/armor/skills/armor-secure-container-registry.md
- name: Subscribe to Armor security detections over webhooks
  slug: armor-subscribe-detection-webhook
  url: https://artifacts.apis.io/armor/skills/armor-subscribe-detection-webhook.md
- name: Pull Armor threat intelligence
  slug: armor-threat-intelligence
  url: https://artifacts.apis.io/armor/skills/armor-threat-intelligence.md
- name: Triage an Armor MDR incident
  slug: armor-triage-mdr-incident
  url: https://artifacts.apis.io/armor/skills/armor-triage-mdr-incident.md
- name: Review and exclude vulnerability-scan findings
  slug: armor-triage-vulnerabilities
  url: https://artifacts.apis.io/armor/skills/armor-triage-vulnerabilities.md
slug: armor
tags:
- Company
- Cybersecurity
- Managed Detection and Response
- Cloud Security
- Compliance
- SIEM
- Vulnerability Management
- Endpoint Security
- Threat Intelligence
- Managed Private Cloud
- CSPM
- Container Security
website: https://www.armor.com/
---
