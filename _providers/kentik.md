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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 3
  name: Kentik Agentic Access
  operation_count: 135
  slug: kentik-agentic-access
  summary_line: 135 operations · 69 acting · 3 human-in-the-loop
api_count: 20
apis:
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The AiAdvisorDataService API from Kentik — 2 operation(s) for aiadvisordataservice.
  name: Kentik AiAdvisorDataService API
  phrasing_intents:
  - id: CreateChatSession
    intent: Start a new AI Advisor chat session
    question: How do I start a fresh conversation with AI Advisor?
  - id: UpdateChatSession
    intent: Send a follow-up prompt to an AI Advisor chat
    question: Can I ask AI Advisor a follow-up question in an existing chat session?
  - id: GetChatSession
    intent: Get results of an AI Advisor chat session
    question: Has AI Advisor finished answering my chat session?
  phrasing_ops: 3
  slug: kentik-aiadvisordataservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The AlertService API from Kentik — 7 operation(s) for alertservice.
  name: Kentik AlertService API
  phrasing_intents:
  - id: List
    intent: List alerts
    question: Which alerts are currently firing?
  - id: Clear
    intent: Clear alerts
    question: How do I clear alerts that are no longer relevant?
  - id: ListComments
    intent: List comments on an alert
    question: What comments have been left on an alert?
  - id: AddComment
    intent: Comment on an alert
    question: How do I annotate an alert with a note?
  - id: SetExternalContext
    intent: Add external context to an alert
    question: Can I attach external context to an alert?
  - id: Get
    intent: Get an alert
    question: What is the current state of a specific alert?
  - id: Ack
    intent: Acknowledge an alert
    question: How do I acknowledge an alert?
  - id: UnAck
    intent: Unacknowledge an alert
    question: How do I undo an alert acknowledgement?
  phrasing_ops: 8
  slug: kentik-alertservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The ASGroupService API from Kentik — 2 operation(s) for asgroupservice.
  name: Kentik ASGroupService API
  phrasing_intents:
  - id: ListASGroups
    intent: List AS groups
    question: Which autonomous system groups are configured?
  - id: CreateASGroup
    intent: Create an AS group
    question: How do I group a set of ASNs into an AS group?
  - id: UpdateASGroup
    intent: Update an AS group's configuration
    question: Can I change the ASNs in an existing AS group?
  - id: GetASGroup
    intent: Get an AS group's configuration
    question: What ASNs are in a particular AS group?
  - id: DeleteASGroup
    intent: Delete an AS group
    question: How do I remove an AS group?
  phrasing_ops: 5
  slug: kentik-asgroupservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The BgpMonitoringAdminService API from Kentik — 3 operation(s) for bgpmonitoringadminservice.
  name: Kentik BgpMonitoringAdminService API
  phrasing_intents:
  - id: ListMonitors
    intent: List BGP monitoring monitors
    question: Which BGP monitors are set up in my account?
  - id: CreateMonitor
    intent: Create a BGP monitoring monitor
    question: How do I start monitoring a new BGP peer with a monitor?
  - id: GetMonitor
    intent: Get a BGP monitor's configuration
    question: What configuration does a specific BGP monitor have?
  - id: DeleteMonitor
    intent: Delete a BGP monitor
    question: How do I remove a BGP monitor I no longer need?
  - id: UpdateMonitor
    intent: Update a BGP monitor's configuration
    question: How do I change the settings of an existing BGP monitor?
  - id: SetMonitorStatus
    intent: Pause or resume a BGP monitor
    question: How do I pause a BGP monitor without deleting it?
  phrasing_ops: 6
  slug: kentik-bgpmonitoringadminservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The BgpMonitoringDataService API from Kentik — 2 operation(s) for bgpmonitoringdataservice.
  name: Kentik BgpMonitoringDataService API
  phrasing_intents:
  - id: GetMetricsForTarget
    intent: Get BGP metrics for a prefix
    question: What metrics does Kentik collect for a BGP prefix over a time range?
  - id: GetRoutesForTarget
    intent: Get BGP route info for a prefix at a time
    question: What routes advertised a BGP prefix at a specific moment?
  phrasing_ops: 2
  slug: kentik-bgpmonitoringdataservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The CapacityPlanService API from Kentik — 4 operation(s) for capacityplanservice.
  name: Kentik CapacityPlanService API
  phrasing_intents:
  - id: ListCapacityPlans
    intent: List capacity plans
    question: What capacity plans are configured in my account?
  - id: ListCapacitySummaries
    intent: List capacity summaries
    question: Can I get a summary of each capacity plan?
  - id: GetCapacityPlan
    intent: Retrieve a capacity plan
    question: How do I view the full details of one capacity plan?
  - id: GetCapacitySummary
    intent: Get a capacity plan summary
    question: What does a capacity plan look like when I skip the audits and just see the summary?
  phrasing_ops: 4
  slug: kentik-capacityplanservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The CloudExportAdminService API from Kentik — 2 operation(s) for cloudexportadminservice.
  name: Kentik CloudExportAdminService API
  phrasing_intents:
  - id: ListCloudExports
    intent: List cloud exports
    question: Which cloud exports are configured in my account?
  - id: CreateCloudExport
    intent: Create a cloud export
    question: How do I export flow logs from a cloud provider into Kentik?
  - id: UpdateCloudExport
    intent: Replace a cloud export's configuration
    question: Can I replace the configuration of an existing cloud export?
  - id: GetCloudExport
    intent: Get a cloud export's configuration and status
    question: What configuration and status does a specific cloud export have?
  - id: DeleteCloudExport
    intent: Delete a cloud export
    question: How do I remove a cloud export I no longer need?
  phrasing_ops: 5
  slug: kentik-cloudexportadminservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The CostService API from Kentik — 3 operation(s) for costservice.
  name: Kentik CostService API
  phrasing_intents:
  - id: ListCostProviders
    intent: List cost providers
    question: Which cost providers are configured for connectivity costs?
  - id: ListCostProviderSummaries
    intent: Summarize cost providers
    question: Can I get a summary of each cost provider's configuration?
  - id: GetCostProviderSummary
    intent: Get one cost provider summary
    question: How do I see the summary for a single cost provider?
  phrasing_ops: 3
  slug: kentik-costservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The CustomDimensionService API from Kentik — 6 operation(s) for customdimensionservice.
  name: Kentik CustomDimensionService API
  phrasing_intents:
  - id: ListCustomDimensions
    intent: List custom dimensions
    question: Which custom dimensions have I defined for tagging flows?
  - id: GetCustomDimensionInfo
    intent: Get a custom dimension
    question: What populators are attached to a custom dimension?
  - id: DeleteCustomDimension
    intent: Delete a custom dimension
    question: How do I remove a custom dimension I no longer use?
  - id: UpdateCustomDimension
    intent: Update a custom dimension
    question: Can I rename a custom dimension or change its type?
  - id: CreatePopulator
    intent: Create a populator for a custom dimension
    question: How do I tag flows from a specific IP range into a custom dimension?
  - id: GetPopulator
    intent: Get a populator of a custom dimension
    question: What IP range or ASN does a given populator match?
  - id: DeletePopulator
    intent: Delete a populator from a custom dimension
    question: How do I remove a populator from a custom dimension?
  - id: UpdatePopulator
    intent: Update a populator of a custom dimension
    question: Can I change the IP range a populator matches?
  phrasing_ops: 10
  slug: kentik-customdimensionservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The DeviceService API from Kentik — 7 operation(s) for deviceservice.
  name: Kentik DeviceService API
  phrasing_intents:
  - id: ListDevices
    intent: List configured devices
    question: Which devices are configured in Kentik?
  - id: CreateDevice
    intent: Configure a new device
    question: How do I add a new device to Kentik?
  - id: CreateDevices
    intent: Configure many devices at once
    question: Can I add up to 100 devices in one request?
  - id: DeleteDevices
    intent: Delete configuration of several devices
    question: How do I remove device configurations for a list of IDs?
  - id: UpdateDevices
    intent: Replace the configuration of several devices at once
    question: How do I push the same new configuration to up to 100 devices in one request?
  - id: GetDeviceByName
    intent: Get a device by name
    question: How do I look up a device's configuration by its name?
  - id: UpdateDevice
    intent: Replace a device's configuration
    question: How do I overwrite a single device's configuration?
  - id: GetDevice
    intent: Get a device by ID
    question: How do I fetch one device's configuration by its ID?
  phrasing_ops: 10
  slug: kentik-deviceservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The FlowTagService API from Kentik — 2 operation(s) for flowtagservice.
  name: Kentik FlowTagService API
  phrasing_intents:
  - id: SearchFlowTag
    intent: Search flow tag configurations
    question: How do I find flow tags that match a name?
  - id: CreateFlowTag
    intent: Create a flow tag configuration
    question: How do I create a new flow tag?
  - id: UpdateFlowTag
    intent: Update a flow tag configuration
    question: How do I change an existing flow tag?
  - id: GetFlowTag
    intent: Get a flow tag configuration
    question: What are the settings of a specific flow tag?
  - id: DeleteFlowTag
    intent: Delete a flow tag configuration
    question: How do I delete a flow tag?
  phrasing_ops: 5
  slug: kentik-flowtagservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The KmiService API from Kentik — 5 operation(s) for kmiservice.
  name: Kentik KmiService API
  phrasing_intents:
  - id: GetGlobalInsights
    intent: List global KMI insights
    question: What market insights have been recorded globally in KMI?
  - id: GetASNInsights
    intent: List KMI insights for an AS
    question: Which market entrances or exits has a particular AS had?
  - id: GetASNDetails
    intent: List customers, providers and peers of an AS
    question: Who are the customers, providers and peers of a given AS?
  - id: GetRankings
    intent: List KMI rankings by market and rank type
    question: Which ASes rank highest in a given market by customer base?
  - id: ListMarkets
    intent: List geo markets for KMI
    question: What geo markets does KMI cover?
  phrasing_ops: 5
  slug: kentik-kmiservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The LabelService API from Kentik — 2 operation(s) for labelservice.
  name: Kentik LabelService API
  phrasing_intents:
  - id: ListLabels
    intent: List all labels in the account
    question: Which labels are configured in my Kentik account?
  - id: CreateLabel
    intent: Create a new label
    question: How do I create a label to group devices by region?
  - id: DeleteLabel
    intent: Delete a label
    question: How do I delete a label we no longer use?
  - id: UpdateLabel
    intent: Update an existing label
    question: Can I rename an existing label?
  phrasing_ops: 4
  slug: kentik-labelservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The MitigationsService API from Kentik — 4 operation(s) for mitigationsservice.
  name: Kentik MitigationsService API
  phrasing_intents:
  - id: List
    intent: List mitigations
    question: Which IP ranges are currently being mitigated?
  - id: Create
    intent: Create a manual mitigation
    question: How do I manually block an attacker's IP range from my network?
  - id: AvailableActions
    intent: List actions available for mitigations
    question: What actions can I perform on mitigations, like stop or pause?
  - id: Act
    intent: Perform an action on mitigations
    question: How do I stop several mitigations at once?
  - id: Get
    intent: Get a mitigation
    question: What state is a particular mitigation in?
  - id: AvailableActionsForMitigation
    intent: List actions for one mitigation
    question: What actions can I take on a single mitigation?
  phrasing_ops: 6
  slug: kentik-mitigationsservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The NotificationChannelService API from Kentik — 3 operation(s) for notificationchannelservice.
  name: Kentik NotificationChannelService API
  phrasing_intents:
  - id: ListNotificationChannels
    intent: List notification channels
    question: Which notification channels are configured in my Kentik account?
  - id: SearchNotificationChannels
    intent: Find notification channels by criteria
    question: How do I find the email channel used for critical alerts?
  - id: GetNotificationChannel
    intent: Get a notification channel
    question: What are the details of one notification channel?
  phrasing_ops: 3
  slug: kentik-notificationchannelservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The PackageService API from Kentik — 2 operation(s) for packageservice.
  name: Kentik PackageService API
  phrasing_intents:
  - id: PackageList
    intent: List MKP packages
    question: Which MKP packages are available?
  - id: PackageCreate
    intent: Create an MKP package template
    question: How do I create a new MKP package template?
  - id: PackageGet
    intent: Get an MKP package
    question: What are the details of a specific MKP package?
  - id: PackageDelete
    intent: Delete an MKP package
    question: How do I delete an MKP package template?
  - id: PackageUpdate
    intent: Update an MKP package
    question: Can I change the attributes of an existing MKP package?
  phrasing_ops: 5
  slug: kentik-packageservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The PolicyService API from Kentik — 4 operation(s) for policyservice.
  name: Kentik PolicyService API
  phrasing_intents:
  - id: List
    intent: List alerting policies
    question: Which alerting policies are configured in Kentik?
  - id: Get
    intent: Get an alerting policy
    question: What are the settings of a specific alerting policy?
  - id: Disable
    intent: Disable an alerting policy
    question: How do I turn off an alerting policy without deleting it?
  - id: Enable
    intent: Enable an alerting policy
    question: Can I reactivate a disabled alerting policy?
  phrasing_ops: 4
  slug: kentik-policyservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The SiteService API from Kentik — 4 operation(s) for siteservice.
  name: Kentik SiteService API
  phrasing_intents:
  - id: ListSiteMarkets
    intent: List site markets
    question: Which site markets are configured?
  - id: CreateSiteMarket
    intent: Configure a new site market
    question: How do I add a new site market?
  - id: GetSiteMarket
    intent: Retrieve a site market's configuration
    question: What are the settings of a particular site market?
  - id: DeleteSiteMarket
    intent: Delete a site market
    question: How do I remove a site market?
  - id: UpdateSiteMarket
    intent: Replace a site market's configuration
    question: How do I change an existing site market's settings?
  - id: ListSites
    intent: List sites
    question: Which sites are configured?
  - id: CreateSite
    intent: Configure a new site
    question: How do I create a site for a new location?
  - id: GetSite
    intent: Retrieve a site's configuration
    question: Can I see the configuration of one site?
  phrasing_ops: 10
  slug: kentik-siteservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The SyntheticsAdminService API from Kentik — 7 operation(s) for syntheticsadminservice.
  name: Kentik SyntheticsAdminService API
  phrasing_intents:
  - id: ListAgentAlerts
    intent: List agent alert configurations
    question: Which synthetic agents have alert thresholds configured?
  - id: CreateAgentAlert
    intent: Create an agent alert configuration
    question: How do I alert on synthetic agent failures?
  - id: GetAgentAlert
    intent: Get an agent alert configuration
    question: What threshold and channels does an agent alert use?
  - id: DeleteAgentAlert
    intent: Delete an agent alert configuration
    question: How do I remove an agent alert?
  - id: UpdateAgentAlert
    intent: Update an agent alert configuration
    question: Can I raise the time threshold on an existing agent alert?
  - id: ListAgents
    intent: List synthetic agents
    question: Which synthetic agents are available in my account?
  - id: UpdateAgent
    intent: Update a synthetic agent's configuration
    question: Can I change the configuration of a synthetic agent?
  - id: GetAgent
    intent: Get information about a synthetic agent
    question: What is the status and configuration of a synthetic agent?
  phrasing_ops: 15
  slug: kentik-syntheticsadminservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The SyntheticsDataService API from Kentik — 3 operation(s) for syntheticsdataservice.
  name: Kentik SyntheticsDataService API
  phrasing_intents:
  - id: GetResultsForTests
    intent: Get synthetic test results over a time range
    question: How do I pull probe results for synthetic tests over a period?
  - id: GetResultsForTestsCsv
    intent: Export synthetic test results as CSV
    question: Can I download synthetic test results as a CSV file?
  - id: GetTraceForTest
    intent: Get network trace path for a synthetic test
    question: How do I see the network path a synthetic test took?
  phrasing_ops: 3
  slug: kentik-syntheticsdataservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The TenantService API from Kentik — 2 operation(s) for tenantservice.
  name: Kentik TenantService API
  phrasing_intents:
  - id: TenantList
    intent: List MKP tenants
    question: Which MKP tenants exist in my Kentik account?
  - id: TenantCreate
    intent: Create an MKP tenant
    question: How do I create a new MKP tenant?
  - id: TenantGet
    intent: Get an MKP tenant
    question: What are the details of a specific MKP tenant?
  - id: TenantDelete
    intent: Delete an MKP tenant
    question: How do I delete an MKP tenant?
  - id: TenantUpdate
    intent: Update an MKP tenant
    question: How do I change an existing MKP tenant's attributes?
  phrasing_ops: 5
  slug: kentik-tenantservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The TenantUserService API from Kentik — 2 operation(s) for tenantuserservice.
  name: Kentik TenantUserService API
  phrasing_intents:
  - id: TenantUserList
    intent: List users in a tenant
    question: Which users are associated with my Kentik tenant?
  - id: TenantUserCreate
    intent: Add a user to a tenant
    question: How do I invite a new user to my Kentik tenant?
  - id: TenantUserDelete
    intent: Remove a user from a tenant
    question: How do I remove a user from my Kentik tenant?
  - id: TenantUserUpdate
    intent: Update a tenant user
    question: Can I change the details of a user already in my tenant?
  phrasing_ops: 4
  slug: kentik-tenantuserservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The UserService API from Kentik — 4 operation(s) for userservice.
  name: Kentik UserService API
  phrasing_intents:
  - id: ListUsers
    intent: List all user accounts
    question: Who are all the users in my Kentik organization?
  - id: CreateUser
    intent: Create a new user account
    question: How do I add a new user to my organization?
  - id: GetUser
    intent: Get a user account's attributes
    question: What are the attributes of a specific user account?
  - id: DeleteUser
    intent: Delete a user account
    question: How do I remove a user from my organization?
  - id: UpdateUser
    intent: Replace a user account's attributes
    question: How do I change all the attributes of an existing user account?
  - id: ResetActiveSessions
    intent: End all active sessions for a user
    question: How do I force a user to log out of every active session?
  - id: ResetApiToken
    intent: Reset a user's API token
    question: How do I rotate a user's API token?
  phrasing_ops: 7
  slug: kentik-userservice-api
- baseURL: https://grpc.api.kentik.com
  baseurl_source: declared
  description: The Audit Service API from Kentik — 3 operation(s) for audit service.
  name: Kentik Audit Service API
  phrasing_intents:
  - id: ListAuditEvents
    intent: List audit events
    question: Who changed what in Kentik over a time range?
  - id: GetAuditEvent
    intent: Get an audit event
    question: What did a specific audit event record?
  - id: getAuditV202601EventsByIdByCtime
    intent: Get an audit event by ID and creation time
    question: Can I fetch a single audit event by its ID and creation time?
  phrasing_ops: 3
  slug: kentik-audit-service-api
artifact_total: 61
asyncapis:
- description: ''
  name: Kentik Webhooks
  slug: kentik-webhooks
collections:
- collection_type: open
  name: AI Advisor AiAdvisorDataService API
  slug: open-kentik-aiadvisordataservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService AlertService API
  slug: open-kentik-alertservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService ASGroupService API
  slug: open-kentik-asgroupservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService AuditService API
  slug: open-kentik-auditservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService BgpMonitoringAdminService API
  slug: open-kentik-bgpmonitoringadminservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService BgpMonitoringDataService API
  slug: open-kentik-bgpmonitoringdataservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService CapacityPlanService API
  slug: open-kentik-capacityplanservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService CloudExportAdminService API
  slug: open-kentik-cloudexportadminservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService CostService API
  slug: open-kentik-costservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService CustomDimensionService API
  slug: open-kentik-customdimensionservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService DeviceService API
  slug: open-kentik-deviceservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService FlowTagService API
  slug: open-kentik-flowtagservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService KmiService API
  slug: open-kentik-kmiservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService LabelService API
  slug: open-kentik-labelservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService MitigationsService API
  slug: open-kentik-mitigationsservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService NotificationChannelService API
  slug: open-kentik-notificationchannelservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService PackageService API
  slug: open-kentik-packageservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService PolicyService API
  slug: open-kentik-policyservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService SiteService API
  slug: open-kentik-siteservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService SyntheticsAdminService API
  slug: open-kentik-syntheticsadminservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService SyntheticsDataService API
  slug: open-kentik-syntheticsdataservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService TenantService API
  slug: open-kentik-tenantservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService TenantUserService API
  slug: open-kentik-tenantuserservice-api
- collection_type: open
  name: AI Advisor AiAdvisorDataService UserService API
  slug: open-kentik-userservice-api
common:
- group: commercial
  href: https://artifacts.apis.io/kentik/plans/kentik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kentik-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kentik/overview
- group: other
  href: https://artifacts.apis.io/kentik/capabilities/kentik-capability-edges.yml
  title: Kentik Business Capability Map
  type: CapabilityMap
  url: capabilities/kentik-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.kentik.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kb.kentik.com/docs/apis-overview
- group: docs
  title: ''
  type: APIReference
  url: https://kb.kentik.com/docs/v6-apis
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kb.kentik.com/
- group: start
  title: ''
  type: Portal
  url: https://portal.kentik.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://kb.kentik.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://kb.kentik.com/docs/how-to-submit-a-support-request
- group: company
  title: ''
  type: Blog
  url: https://www.kentik.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kentik
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kentik.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.kentik.com/go/get-started/
- group: start
  title: ''
  type: Login
  url: https://portal.kentik.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kentik.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kentik.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kentik.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://kb.kentik.com/docs/deprecated-features
- group: start
  title: ''
  type: Sandbox
  url: https://portal.kentik.com/v4/core/api-tester
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kentik.com/
- group: agent
  href: https://artifacts.apis.io/kentik/agentic-access/kentik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kentik-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kentik/authentication/kentik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kentik-authentication.yml
- group: agent
  href: https://artifacts.apis.io/kentik/llms/kentik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kentik-llms.txt
- group: build
  href: https://artifacts.apis.io/kentik/packages/kentik-packages.yml
  title: ''
  type: Packages
  url: packages/kentik-packages.yml
- group: build
  href: https://artifacts.apis.io/kentik/packages/kentik-packages.yml
  title: ''
  type: SDKs
  url: packages/kentik-packages.yml
- group: agent
  href: https://artifacts.apis.io/kentik/mcp/kentik-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kentik-mcp.yml
- group: design
  href: https://artifacts.apis.io/kentik/lifecycle/kentik-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kentik-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kentik/changelog/kentik-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kentik-changelog.yml
- group: design
  href: https://artifacts.apis.io/kentik/conventions/kentik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kentik-conventions.yml
- group: design
  href: https://artifacts.apis.io/kentik/errors/kentik-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kentik-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kentik/data-model/kentik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kentik-data-model.yml
- group: design
  href: https://artifacts.apis.io/kentik/conformance/kentik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kentik-conformance.yml
- group: design
  href: https://artifacts.apis.io/kentik/components/kentik-components.yml
  title: ''
  type: Components
  url: components/kentik-components.yml
- group: design
  href: https://artifacts.apis.io/kentik/asyncapi/kentik-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kentik-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kentik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/kentik/overlays/kentik-synthetics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kentik-synthetics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kentik/overlays/kentik-device-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kentik-device-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kentik/overlays/kentik-cloud-export-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kentik-cloud-export-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kentik/overlays/kentik-alerting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kentik-alerting-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/kentik/security/kentik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kentik-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kentik/terms/kentik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kentik-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kentik/privacy/kentik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kentik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kentik/compliance/kentik-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kentik-compliance.yml
- group: other
  href: https://artifacts.apis.io/kentik/eligibility/kentik-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kentik-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kentik/ai-preferences/kentik-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kentik-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kentik/data-license/kentik-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kentik-data-license.yml
created: '2026-07-17'
description: Kentik is a network observability company whose SaaS platform (the Kentik Portal) unifies network flow records, BGP routing, SNMP and streaming telemetry, synthetic tests, and cloud VPC/flow logs into one analytics engine for network performance monitoring, capacity planning, DDoS detection and mitigation, cloud and container visibility, service-provider peering and OTT analytics, and AI-driven network intelligence. The Kentik V6 API is a gRPC-first platform with REST/JSON transcoding that exposes dozens of services — devices, sites, labels, users, alert policies, mitigations, synthetics, cloud export, notification channels, capacity plans, and an AI Advisor MCP server — authenticated with X-CH-Auth-Email plus X-CH-Auth-API-Token headers.
finops:
- has_sources: true
  method: derived
  name: Kentik Finops
  primary_unit: starting price per month, billed annually*
  service_category: ''
  slug: kentik-finops
  template: false
image: https://avatars.githubusercontent.com/u/11130373?v=4
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP.
  name: Kentik AI Advisor MCP Server
  slug: kentik-ai-advisor-mcp-server
modified: '2026-07-19'
name: Kentik
nav: Providers
network: true
overview: 'Kentik publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including AiAdvisorDataService API, AlertService API, ASGroupService API, and 21 more. Tagged areas include Network Observability, Network Monitoring, Flow Analytics, BGP, and Synthetics.


  The Kentik catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kentik''s developer surface includes documentation, API reference, developer portal, getting-started guide, support, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Kentik Plans Pricing
  plan_count: 3
  slug: kentik-plans-pricing
- name: Kentik Price Estimates
  plan_count: 0
  slug: kentik-price-estimates
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Kentik API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 14
  slug: kentik-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.79
  coverage:
    artifact_dirs: 41
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 55.4
    developer_ergonomics: 65.7
    discoverability: 76.7
    operational_transparency: 47.6
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kentik/kentik-2026-07-25T223629.png
security:
- kind: authentication
  name: Kentik Authentication
  slug: kentik-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Kentik Domain Security
  slug: kentik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Onboard a cloud flow-log export
  slug: kentik-cloud-export-onboarding
  url: https://artifacts.apis.io/kentik/skills/kentik-cloud-export-onboarding.md
- name: Create and monitor a synthetic test
  slug: kentik-create-synthetic-test
  url: https://artifacts.apis.io/kentik/skills/kentik-create-synthetic-test.md
- name: Register a device and organize it with sites and labels
  slug: kentik-register-device
  url: https://artifacts.apis.io/kentik/skills/kentik-register-device.md
- name: Triage alerts and start a mitigation
  slug: kentik-triage-alerts-and-mitigate
  url: https://artifacts.apis.io/kentik/skills/kentik-triage-alerts-and-mitigate.md
slug: kentik
tags:
- Network Observability
- Network Monitoring
- Flow Analytics
- BGP
- Synthetics
- DDoS
- Cloud
- Telemetry
- NMS
- gRPC
- AIOps
- Observability
- Monitoring
website: https://www.kentik.com/
---
