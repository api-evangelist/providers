---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 923
  human_in_the_loop: 33
  name: Cisco Secure Firewall Agentic Access
  operation_count: 1833
  slug: cisco-secure-firewall-agentic-access
  summary_line: 1833 operations · 923 acting · 33 human-in-the-loop
api_count: 14
apis:
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Access Groups API from Cisco Secure Firewall — 2 operation(s) for access groups.
  name: Cisco Secure Firewall Access Groups API
  phrasing_intents:
  - id: listAccessGroups
    intent: List ASA access groups
    question: Which ASA access groups exist in my tenant?
  - id: createAccessGroup
    intent: Create an ASA access group
    question: How do I create an access group for a device?
  - id: deleteAccessGroup
    intent: Delete an ASA access group
    question: How do I remove an access group I no longer use?
  - id: fetchAccessGroup
    intent: Get an ASA access group
    question: What resources does a specific access group cover?
  - id: patchAccessGroup
    intent: Modify an ASA access group
    question: Can I rename an existing access group?
  phrasing_ops: 5
  slug: cisco-secure-firewall-access-groups-api
- baseURL: https://api.int.security.cisco.com/v1/api/applications
  baseurl_source: contract
  description: The Access Token API from Cisco Secure Firewall — 1 operation(s) for access token.
  name: Cisco Secure Firewall Access Token API
  phrasing_intents:
  - id: generateCUIToken
    intent: Generate a CUI access token from a refresh token
    question: How do I get a new access token for the CUI API using my refresh token?
  phrasing_ops: 1
  slug: cisco-secure-firewall-access-token-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Action APIs
  name: Cisco Secure Firewall Action API
  phrasing_intents:
  - id: listActionSteps
    intent: List the steps of an action
    question: What steps does a particular action consist of?
  - id: getAction
    intent: Get an action's details
    question: What is the status and description of an action?
  - id: updateAction
    intent: Update an action's status
    question: How do I mark an action as completed or failed?
  - id: invokeAction
    intent: Invoke an action
    question: How do I run an action in a conversation?
  - id: getActionStatus
    intent: Check an action's execution status
    question: Has an invoked action finished yet?
  - id: validateAction
    intent: Validate an action's details
    question: Can I check an action's details before invoking it?
  - id: listConversationActions
    intent: List actions triggered by a message
    question: Which actions were triggered by a particular message?
  phrasing_ops: 7
  slug: cisco-secure-firewall-action-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Adjacent Zone API from Cisco Secure Firewall — 4 operation(s) for adjacent zone.
  name: Cisco Secure Firewall Adjacent Zone API
  phrasing_intents:
  - id: deleteAdjacentZoneToGwSet
    intent: Remove a device set between adjacent zones
    question: How do I disconnect two zones by removing their gateway set?
  - id: addAdjacentZonesToGwSets
    intent: Add a device set between adjacent zones
    question: How do I connect two zones with a device set?
  - id: addAdjacentZones
    intent: Add adjacent zones
    question: How do I declare two zones as adjacent?
  - id: getAdjacentZonesWithGWSet
    intent: List adjacent zones with their gateway sets
    question: Which gateway sets sit between the zones adjacent to a given zone?
  - id: getAdjacentZones
    intent: List adjacent zones
    question: Which zones are adjacent to a given zone?
  phrasing_ops: 5
  slug: cisco-secure-firewall-adjacent-zone-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The AI Assistant API from Cisco Secure Firewall — 3 operation(s) for ai assistant.
  name: Cisco Secure Firewall AI Assistant API
  phrasing_intents:
  - id: getConversations
    intent: List AI Assistant conversations
    question: What conversations have I had with the AI Assistant?
  - id: askAiAssistantInNewConversation
    intent: Start a new AI Assistant conversation
    question: How do I ask the AI Assistant a question from scratch?
  - id: getConversation
    intent: Get an AI Assistant conversation
    question: Can I look up one AI Assistant conversation by its UID?
  - id: askAiAssistantInExistingConversation
    intent: Ask the AI Assistant in an existing conversation
    question: Can I keep a conversation going with the AI Assistant?
  - id: getAiAssistantConversationMessages
    intent: List messages in an AI Assistant conversation
    question: What messages are in one AI Assistant conversation?
  phrasing_ops: 5
  slug: cisco-secure-firewall-ai-assistant-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Analysis API from Cisco Secure Firewall — 3 operation(s) for analysis.
  name: Cisco Secure Firewall Analysis API
  phrasing_intents:
  - id: deleteMultipleActiveSession
    intent: Log out several active user sessions
    question: How do I kick several logged-in users off the firewall admin console?
  - id: getAllActiveSession
    intent: List active user sessions
    question: Which users are currently logged in to the firewall?
  - id: deleteMultipleIdentifiedUser
    intent: Delete identified users
    question: How do I remove users the firewall has identified?
  - id: getAllIdentifiedUser
    intent: List identified users
    question: Who are the users the firewall has identified?
  - id: deleteMultipleUserActivity
    intent: Delete user activity events
    question: How do I clear user activity events from the firewall?
  - id: getAllUserActivity
    intent: List user activity events
    question: What activities have identified users performed?
  phrasing_ops: 6
  slug: cisco-secure-firewall-analysis-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The API Entitlement API from Cisco Secure Firewall — 5 operation(s) for api entitlement.
  name: Cisco Secure Firewall API Entitlement API
  phrasing_intents:
  - id: getAllRoleAssignments
    intent: List all user role assignments
    question: Which users have which roles assigned in the entitlement system?
  - id: addRoleAdmin
    intent: Make a user an admin
    question: How do I give a user admin privileges in the entitlement system?
  - id: getUsersInRole
    intent: List users in a role
    question: Who are the users assigned to a particular role?
  - id: getUserRoles
    intent: Get the roles of a user
    question: What roles does a given user hold?
  - id: deleteUserFromRole
    intent: Remove a user's role
    question: How do I take a user's entitlement role away?
  - id: addUserToRole
    intent: Assign a role to a user
    question: How do I give a user a specific entitlement role?
  phrasing_ops: 6
  slug: cisco-secure-firewall-api-entitlement-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The App Group API from Cisco Secure Firewall — 3 operation(s) for app group.
  name: Cisco Secure Firewall App Group API
  phrasing_intents:
  - id: getAppGroup1
    intent: Get an application group
    question: What applications and groups are in a given app group?
  - id: createAppGroup
    intent: Create an application group
    question: How do I create a new app group for grouping applications?
  - id: getAppGroupReferences
    intent: List references to an app group
    question: Which rules and other app groups point to a given app group?
  - id: deleteAppGroup
    intent: Delete an application group
    question: What happens to rules that reference an app group I delete?
  - id: updateAppGroup
    intent: Update an application group
    question: How do I change the members of an existing app group?
  phrasing_ops: 5
  slug: cisco-secure-firewall-app-group-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The ASA Access Rules API from Cisco Secure Firewall — 2 operation(s) for asa access rules.
  name: Cisco Secure Firewall ASA Access Rules API
  phrasing_intents:
  - id: listAccessRules
    intent: List ASA access rules
    question: What access rules are configured on my ASA firewall?
  - id: createAccessRule
    intent: Create an ASA access rule
    question: How do I allow traffic from a source network to a destination port on my ASA firewall?
  - id: deleteAccessRule
    intent: Delete an ASA access rule
    question: How do I remove an outdated access rule from my ASA firewall?
  - id: fetchAccessRule
    intent: Get an ASA access rule
    question: What does a specific ASA access rule allow or deny?
  - id: modifyAccessRule
    intent: Modify an ASA access rule
    question: How do I change the action of an existing ASA access rule?
  phrasing_ops: 5
  slug: cisco-secure-firewall-asa-access-rules-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Audit API from Cisco Secure Firewall — 3 operation(s) for audit.
  name: Cisco Secure Firewall Audit API
  phrasing_intents:
  - id: getAllAuditModel
    intent: List audit records in a domain
    question: What changes were made to the firewall configuration in my domain?
  - id: getAuditModel
    intent: Get one audit record
    question: What happened in a single audit record?
  - id: getAuditConfigChanges
    intent: List config changes from an audit snapshot
    question: Which configuration changes were made between two audit snapshots?
  phrasing_ops: 3
  slug: cisco-secure-firewall-audit-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Audit Logs API from Cisco Secure Firewall — 1 operation(s) for audit logs.
  name: Cisco Secure Firewall Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List firewall audit logs
    question: Who changed firewall rules in the last 24 hours?
  phrasing_ops: 1
  slug: cisco-secure-firewall-audit-logs-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Authentication API from Cisco Secure Firewall — 5 operation(s) for authentication.
  name: Cisco Secure Firewall Authentication API
  phrasing_intents:
  - id: decodePinaclToken
    intent: Decode a PINACL token
    question: How do I decode a PINACL token to read its claims?
  - id: cdoAuthToPinaclToken
    intent: Exchange a CDO token for a PINACL token
    question: How do I turn a CDO authentication token into a PINACL token?
  - id: clientCredentialTokenToPinaclToken
    intent: Exchange a client credential token for a PINACL token
    question: How do I get a PINACL token from a client credential token?
  - id: idTokenToPinaclToken
    intent: Exchange an ID token for a PINACL token
    question: How do I exchange an ID token for a PINACL token?
  - id: piamTokenToPinaclToken
    intent: Exchange a PIAM token for a PINACL token
    question: How do I exchange a PIAM token for a PINACL token?
  phrasing_ops: 5
  slug: cisco-secure-firewall-authentication-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The AWS Client Credentials API from Cisco Secure Firewall — 1 operation(s) for aws client credentials.
  name: Cisco Secure Firewall AWS Client Credentials API
  phrasing_intents:
  - id: getSecretFromAWS
    intent: Get the client credential secret from AWS
    question: Where is the client credential secret stored in AWS?
  - id: updateSecretToAWS
    intent: Update the client credential secret in AWS
    question: How do I rotate the client credential secret in AWS?
  phrasing_ops: 2
  slug: cisco-secure-firewall-aws-client-credentials-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Backup API from Cisco Secure Firewall — 4 operation(s) for backup.
  name: Cisco Secure Firewall Backup API
  phrasing_intents:
  - id: getAllBackupRecord
    intent: List configuration backup records
    question: What configuration backups exist for a domain?
  - id: getBackupRecord
    intent: Get a configuration backup record
    question: How do I see the details of one configuration backup?
  - id: createDeviceBackup
    intent: Create a configuration backup
    question: How do I back up the configuration of my devices?
  - id: getFetchBackupURL
    intent: Get a download URL for a backup
    question: How do I download a configuration backup from the cloud?
  phrasing_ops: 4
  slug: cisco-secure-firewall-backup-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Change Management API from Cisco Secure Firewall — 4 operation(s) for change management.
  name: Cisco Secure Firewall Change Management API
  phrasing_intents:
  - id: getAllTicket
    intent: List change management tickets
    question: Which change management tickets have I raised?
  - id: createTicket
    intent: Open a change management ticket
    question: How do I raise a change management ticket for a firewall change?
  - id: getTicketPreviewChange
    intent: Preview changes in a ticket
    question: What changes will a change ticket make before I submit it?
  - id: getTicketValidationResult
    intent: Check a ticket's validation results
    question: Did my change ticket pass validation?
  - id: getTicket
    intent: Get a change management ticket
    question: What is the status of a specific change ticket?
  - id: updateTicket
    intent: Update a change management ticket
    question: How do I change the status of an existing change ticket?
  phrasing_ops: 6
  slug: cisco-secure-firewall-change-management-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Change Requests API from Cisco Secure Firewall — 2 operation(s) for change requests.
  name: Cisco Secure Firewall Change Requests API
  phrasing_intents:
  - id: getChangeRequests
    intent: List change requests
    question: Which firewall change requests are waiting in Security Cloud Control?
  - id: createChangeRequest
    intent: Create a change request
    question: How do I submit a firewall change request?
  - id: deleteChangeRequest
    intent: Delete a change request
    question: Can I cancel a change request I no longer need?
  - id: getChangeRequest
    intent: Get a change request
    question: What is the status of a specific change request?
  phrasing_ops: 4
  slug: cisco-secure-firewall-change-requests-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Changelogs API from Cisco Secure Firewall — 2 operation(s) for changelogs.
  name: Cisco Secure Firewall Changelogs API
  phrasing_intents:
  - id: getChangelogs
    intent: List change logs
    question: What changes have been made to my firewall configuration?
  - id: getChangelog
    intent: Get one change log
    question: What exactly changed in a specific change log?
  phrasing_ops: 2
  slug: cisco-secure-firewall-changelogs-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Chassis API from Cisco Secure Firewall — 32 operation(s) for chassis.
  name: Cisco Secure Firewall Chassis API
  phrasing_intents:
  - id: getAllFMCManagedChassis
    intent: List chassis managed by the FMC
    question: Which chassis devices are managed by my Firewall Management Center?
  - id: getChassisAppInfo
    intent: List image versions available for a chassis
    question: What image versions can I create instances from on a chassis?
  - id: getChassisInterfaceEvent
    intent: List NetMod events on a chassis
    question: What NetMod events have happened on a chassis?
  - id: createChassisInterfaceEvent
    intent: Create a NetMod event on a chassis
    question: How do I record a NetMod change on a chassis?
  - id: getAllChassisInterface
    intent: List deprecated chassis interfaces
    question: Can I still list chassis interfaces with the deprecated endpoint?
  - id: getChassisInterface
    intent: Get one deprecated chassis interface
    question: Can I fetch a single chassis interface with the deprecated endpoint?
  - id: getEvaluateChassisOperation
    intent: Validate a chassis interface operation
    question: Can I check whether joining or breaking out a chassis interface is valid?
  - id: getAllEtherChannelInterface
    intent: List Ethernet channel interfaces on a chassis
    question: Which Ethernet channel interfaces are configured on my managed firewall chassis?
  phrasing_ops: 43
  slug: cisco-secure-firewall-chassis-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Child Zone API from Cisco Secure Firewall — 2 operation(s) for child zone.
  name: Cisco Secure Firewall Child Zone API
  phrasing_intents:
  - id: getAdjacentParentChildZonePairsForGatewaySet
    intent: List parent-child zone pairs for a gateway set
    question: Which parent zones are adjacent to the child zones of a gateway set?
  - id: getGatewaySetsForChildZones
    intent: Find gateway sets that contain child zones
    question: Which gateway sets contain a given set of child zones?
  phrasing_ops: 2
  slug: cisco-secure-firewall-child-zone-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The Claim Code API from Cisco Secure Firewall — 3 operation(s) for claim code.
  name: Cisco Secure Firewall Claim Code API
  phrasing_intents:
  - id: claim-code-subscription
    intent: Claim a subscription entitlement with a code
    question: How do I activate a subscription for my enterprise using a claim code?
  - id: get-product-instances-by-claim-code
    intent: List product instances tied to a claim code
    question: Which product instances were provisioned under a claim code?
  - id: msp-claim-code-subscription
    intent: Claim an MSP subscription with a code
    question: How do I provision subscriptions for managed service provider customers with a claim code?
  phrasing_ops: 3
  slug: cisco-secure-firewall-claim-code-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Command Line Interface API from Cisco Secure Firewall — 6 operation(s) for command line interface.
  name: Cisco Secure Firewall Command Line Interface API
  phrasing_intents:
  - id: getCliMacros
    intent: List CLI macros
    question: What CLI macros are available to run on my ASA devices?
  - id: createCliMacro
    intent: Create a CLI macro
    question: How do I save a long CLI command as a reusable macro?
  - id: deleteCliMacro
    intent: Delete a CLI macro
    question: How do I remove a CLI macro I no longer use?
  - id: getCliMacro
    intent: Get a CLI macro
    question: What script does a particular CLI macro contain?
  - id: modifyCliMacro
    intent: Edit a CLI macro
    question: Can I change the script inside an existing CLI macro?
  - id: getCliResults
    intent: List CLI command results
    question: Which CLI commands have been run on my ASA devices and what did they return?
  - id: getCliResult
    intent: Get a CLI command result
    question: What output did a specific CLI command return?
  - id: executeCliCommand
    intent: Run a CLI command on ASA devices
    question: How do I run a raw CLI command on several ASA devices at once?
  phrasing_ops: 9
  slug: cisco-secure-firewall-command-line-interface-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Commands API from Cisco Secure Firewall — 3 operation(s) for commands.
  name: Cisco Secure Firewall Commands API
  phrasing_intents:
  - id: executeDeviceCommand
    intent: Send a command to a registered device
    question: How do I send a raw command to a registered device through Security Cloud Control?
  - id: getDeviceCommandResponse
    intent: Get a device's response to a command
    question: How do I fetch the result of a command I sent to a device?
  - id: getDeviceCommands
    intent: List supported device command patterns
    question: Which command patterns does the device command gateway support?
  phrasing_ops: 3
  slug: cisco-secure-firewall-commands-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Configuration APIs
  name: Cisco Secure Firewall Config API
  phrasing_intents:
  - id: getConfig
    intent: Get the AI Assistant user config
    question: What user configuration does the AI Assistant use?
  - id: updateUserStateConfig
    intent: Update the AI Assistant user state config
    question: How do I change the AI Assistant's user state?
  phrasing_ops: 2
  slug: cisco-secure-firewall-config-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Connectors API from Cisco Secure Firewall — 2 operation(s) for connectors.
  name: Cisco Secure Firewall Connectors API
  phrasing_intents:
  - id: getSdcs
    intent: List on-prem SDCs
    question: Which on-prem SDCs are connected to my Security Cloud Control tenant?
  - id: createSdc
    intent: Create an on-prem SDC
    question: How do I connect an on-prem SDC to Security Cloud Control?
  - id: deleteSdc
    intent: Delete an on-prem SDC
    question: How do I disconnect an on-prem SDC from Security Cloud Control?
  - id: getSdc
    intent: Get an on-prem SDC
    question: What are the details of one on-prem SDC?
  - id: modifySdc
    intent: Rename an on-prem SDC
    question: Can I rename an existing on-prem SDC?
  phrasing_ops: 5
  slug: cisco-secure-firewall-connectors-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Conversation APIs
  name: Cisco Secure Firewall Conversation API
  phrasing_intents:
  - id: listConversations
    intent: List my AI Assistant conversations
    question: Which AI Assistant conversations have I had?
  - id: createConversation
    intent: Start a new AI Assistant conversation
    question: How do I start a new conversation with the AI Assistant?
  - id: deleteConversation
    intent: Delete an AI Assistant conversation
    question: How do I delete an AI Assistant conversation?
  - id: getConversation
    intent: Get an AI Assistant conversation
    question: What are the details of one AI Assistant conversation?
  - id: addLabel
    intent: Label an AI Assistant conversation
    question: Can I tag an AI Assistant conversation with labels for filtering?
  - id: updateConversationDescription
    intent: Update an AI Assistant conversation's description
    question: Can I change the description of an AI Assistant conversation?
  - id: listHistory
    intent: Get a conversation's message history
    question: What is the full message history of an AI Assistant conversation?
  - id: listMessages
    intent: List the messages in a conversation
    question: Can I read the messages from an AI Assistant conversation?
  phrasing_ops: 16
  slug: cisco-secure-firewall-conversation-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Deployment API from Cisco Secure Firewall — 10 operation(s) for deployment.
  name: Cisco Secure Firewall Deployment API
  phrasing_intents:
  - id: getDeployableDevice
    intent: List devices ready to deploy
    question: Which devices have configuration changes waiting to be deployed?
  - id: getDeploymentDetail
    intent: Get deployment history for a device
    question: What was the outcome of a specific deployment on a device?
  - id: getPendingChanges
    intent: List pending policy and object changes
    question: What policy and object changes are waiting to be deployed?
  - id: createDeploymentRequest
    intent: Deploy configuration changes to devices
    question: How do I deploy pending configuration changes to my devices?
  - id: getAllJobHistory
    intent: List all deployment jobs
    question: What deployment jobs have run in my domain?
  - id: getDownloadReport
    intent: Download a deployment job report
    question: Where do I download the report for a completed deployment?
  - id: createEmailReport
    intent: Email a deployment job report
    question: How do I email the report of a completed deployment to my team?
  - id: getJobHistory
    intent: Get one deployment job
    question: What is the status of a specific deployment job?
  phrasing_ops: 11
  slug: cisco-secure-firewall-deployment-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device Clusters API from Cisco Secure Firewall — 5 operation(s) for device clusters.
  name: Cisco Secure Firewall Device Clusters API
  phrasing_intents:
  - id: createFTDClusterDeviceCommandContainer
    intent: Run a command on an FTD cluster
    question: How do I enable or disable a command on a Firewall Threat Defense cluster?
  - id: createFTDClusterDeviceReadinessContainer
    intent: Check FTD cluster device readiness
    question: Can I check whether a cluster and its data devices are ready to become a control before bootstrapping?
  - id: getAllRestFTDClusterDeviceContainer
    intent: List FTD clusters
    question: Which Firewall Threat Defense clusters exist in my domain?
  - id: createRestFTDClusterDeviceContainer
    intent: Create an FTD cluster
    question: How do I create a Firewall Threat Defense cluster with a control and data devices?
  - id: getClusterHealthMonitorSettingsModel
    intent: Get FTD cluster health monitor settings
    question: What health check settings does my FTD cluster use?
  - id: updateClusterHealthMonitorSettingsModel
    intent: Update health monitor settings of a cluster
    question: How do I turn health checks on or off for a Firewall Threat Defense cluster?
  - id: deleteRestFTDClusterDeviceContainer
    intent: Delete an FTD cluster
    question: How do I remove a Firewall Threat Defense cluster?
  - id: getRestFTDClusterDeviceContainer
    intent: Get an FTD cluster
    question: What devices are in a particular FTD cluster?
  phrasing_ops: 9
  slug: cisco-secure-firewall-device-clusters-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device Groups API from Cisco Secure Firewall — 2 operation(s) for device groups.
  name: Cisco Secure Firewall Device Groups API
  phrasing_intents:
  - id: getAllDeviceGroup
    intent: List device groups in a domain
    question: Which device groups exist in my domain?
  - id: createDeviceGroup
    intent: Create a device group
    question: How do I group several firewalls together?
  - id: deleteDeviceGroup
    intent: Delete a device group
    question: How do I remove a device group?
  - id: getDeviceGroup
    intent: Get a device group
    question: What devices are in a particular device group?
  - id: updateDeviceGroup
    intent: Update a device group
    question: How do I rename an existing device group?
  phrasing_ops: 5
  slug: cisco-secure-firewall-device-groups-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device HA Pairs API from Cisco Secure Firewall — 6 operation(s) for device ha pairs.
  name: Cisco Secure Firewall Device HA Pairs API
  phrasing_intents:
  - id: getAllFTDHADeviceContainer
    intent: List FTD High Availability pairs
    question: Which Firewall Threat Defense HA pairs are configured in my domain?
  - id: createFTDHADeviceContainer
    intent: Create a Threat Defense HA pair
    question: How do I create a Threat Defense High Availability pair from two devices?
  - id: getAllFTDHAInterfaceMACAddresses
    intent: List FTD HA failover interface MAC addresses
    question: What failover MAC addresses are set on my FTD HA pair?
  - id: createFTDHAInterfaceMACAddresses
    intent: Set failover MAC addresses on an FTD HA interface
    question: How do I assign a failover active MAC address to an interface on an FTD HA pair?
  - id: deleteFTDHAInterfaceMACAddresses
    intent: Delete an FTD HA failover MAC address record
    question: How do I remove a failover MAC address record from an FTD HA interface?
  - id: getFTDHAInterfaceMACAddresses
    intent: Get a failover interface MAC address record
    question: What are the MAC addresses in one specific failover interface MAC record of an FTD HA pair?
  - id: updateFTDHAInterfaceMACAddresses
    intent: Update an FTD HA failover MAC address record
    question: How do I change the active MAC address on an FTD HA interface?
  - id: getAllFTDHAMonitoredInterfaces
    intent: List FTD HA monitored interfaces
    question: Which interfaces are monitored for failover on my FTD HA pair?
  phrasing_ops: 13
  slug: cisco-secure-firewall-device-ha-pairs-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device Health API from Cisco Secure Firewall — 2 operation(s) for device health.
  name: Cisco Secure Firewall Device Health API
  phrasing_intents:
  - id: getAsaInterfaceHealthMetrics
    intent: Get interface health metrics for an ASA
    question: How do I see link status and overruns on an ASA interface over time?
  - id: optOutOfAsaHealthMetrics
    intent: Opt out of ASA health metrics
    question: How do I stop receiving ASA health metrics?
  - id: getAsaHealthMetrics
    intent: Get CPU, memory and disk metrics for ASAs
    question: How do I check CPU and memory usage across my ASAs?
  - id: optInToAsaHealthMetrics
    intent: Opt in to ASA health metrics
    question: How do I start receiving CPU and memory metrics for my ASAs?
  phrasing_ops: 4
  slug: cisco-secure-firewall-device-health-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device Upgrades API from Cisco Secure Firewall — 7 operation(s) for device upgrades.
  name: Cisco Secure Firewall Device Upgrades API
  phrasing_intents:
  - id: upgradeAsaDevice
    intent: Upgrade ASA firmware and ASDM
    question: How do I upgrade the ASA firmware and ASDM software on a firewall?
  - id: getAsaUpgradeVersions
    intent: List upgrade versions for an ASA
    question: Which ASA firmware and ASDM versions can I upgrade an ASA to?
  - id: upgradeFtdDevice
    intent: Upgrade one FTD with a package
    question: How do I upgrade a single FTD device using an upgrade package?
  - id: getCompatibleFtdVersions
    intent: List upgrade versions for an FTD
    question: Which FTD software versions can I upgrade a single FTD to?
  - id: updateFtdUpgradePackagesCache
    intent: Refresh the FTD upgrade package cache
    question: How do I refresh the cached list of upgrade packages for all FTDs?
  - id: upgradeFtdDevices
    intent: Upgrade many FTDs at once
    question: Can I upgrade up to 50 FTDs with one package?
  - id: getCompatibleFtdVersionsForMultipleFtds
    intent: List upgrade versions for several FTDs
    question: Which FTD software versions are compatible with a list of FTD devices?
  phrasing_ops: 7
  slug: cisco-secure-firewall-device-upgrades-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Devices API from Cisco Secure Firewall — 108 operation(s) for devices.
  name: Cisco Secure Firewall Devices API
  phrasing_intents:
  - id: getDeviceCertificateModel
    intent: List certificates enrolled on devices
    question: Which certificates are enrolled on my FTD devices?
  - id: getDeviceCertificateExportData
    intent: Download an exported device certificate
    question: How do I download a certificate I exported for a device?
  - id: createDeviceCopyConfigRequest
    intent: Copy configuration from one device to another
    question: How do I copy the configuration of one FTD device onto another?
  - id: getAllDevice
    intent: List all device records
    question: What devices are registered in my domain?
  - id: getAllFTDBridgeGroupInterface
    intent: List bridge group interfaces on an NGFW
    question: What bridge group interfaces does my NGFW have?
  - id: createFTDBridgeGroupInterface
    intent: Create a bridge group interface
    question: How do I create a bridge group interface on an NGFW?
  - id: deleteFTDBridgeGroupInterface
    intent: Delete a bridge group interface
    question: How do I remove a bridge group interface from an NGFW?
  - id: getFTDBridgeGroupInterface
    intent: Get one bridge group interface
    question: What MTU and security zone does a specific bridge group interface have?
  phrasing_ops: 223
  slug: cisco-secure-firewall-devices-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The Domains and Identity providers API from Cisco Secure Firewall — 4 operation(s) for domains and identity providers.
  name: Cisco Secure Firewall Domains and Identity providers API
  phrasing_intents:
  - id: verifyPendingEnterpriseDomain
    intent: Verify a pending enterprise domain
    question: How do I confirm a domain I added to my enterprise hasn't been spoofed?
  - id: getEnterpriseDomains
    intent: List verified and pending enterprise domains
    question: Which domains are verified for my enterprise?
  - id: initiatePendingEnterpriseDomain
    intent: Start verification for an enterprise domain
    question: How do I begin verifying a new domain for my enterprise?
  - id: createIdpGroupMapping
    intent: Map IDP groups to enterprise groups
    question: How do I sync my identity provider groups with enterprise groups?
  - id: listExternalIdp
    intent: List authorized external identity providers
    question: Which external identity providers are authorized for my enterprise?
  - id: addExternalIdp
    intent: Authorize an external identity provider
    question: How do I connect an external identity provider to my enterprise?
  phrasing_ops: 6
  slug: cisco-secure-firewall-domains-and-identity-providers-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Dynamic Group API from Cisco Secure Firewall — 2 operation(s) for dynamic group.
  name: Cisco Secure Firewall Dynamic Group API
  phrasing_intents:
  - id: getMpmDynamicGroupMpmRuleList
    intent: List dynamic groups used in MPM rules
    question: Which dynamic groups are referenced by MPM rules?
  - id: getRelationsForDynamicGroup
    intent: List managers, policies and rules for a dynamic group
    question: Which managers, policies and rules reference a given dynamic group?
  phrasing_ops: 2
  slug: cisco-secure-firewall-dynamic-group-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Endpoint Group API from Cisco Secure Firewall — 6 operation(s) for endpoint group.
  name: Cisco Secure Firewall Endpoint Group API
  phrasing_intents:
  - id: getAllEndpointGroups
    intent: List all endpoint groups
    question: What endpoint groups exist in the policy engine?
  - id: getExistingAndMissingEndpointGroupsByIdsInBulk
    intent: Find which endpoint groups exist by id
    question: Which of these endpoint group ids actually exist?
  - id: getEndpointGroupsByIdPrefix
    intent: Find endpoint groups by id prefix
    question: Which endpoint groups start with a given prefix?
  - id: getEndpointGroup1
    intent: Get an endpoint group
    question: What members and description does an endpoint group have?
  - id: createEndpointGroup
    intent: Create an endpoint group
    question: How do I create a new endpoint group?
  - id: getEndpointGroupReferences
    intent: List what references an endpoint group
    question: Which rules and endpoint groups reference this endpoint group?
  - id: deleteEndpointGroup
    intent: Delete an endpoint group
    question: How do I delete an endpoint group?
  - id: updateEndpointGroup
    intent: Update an endpoint group
    question: How do I change the members of an existing endpoint group?
  phrasing_ops: 9
  slug: cisco-secure-firewall-endpoint-group-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The Enterprise API from Cisco Secure Firewall — 4 operation(s) for enterprise.
  name: Cisco Secure Firewall Enterprise API
  phrasing_intents:
  - id: GetCustomerProductInstances
    intent: List a customer's active product instances
    question: Which product instances are active for my enterprise?
  - id: GetEnterpriseRegionHierarchy
    intent: Get the enterprise's regional hierarchy
    question: What is the regional hierarchy of my enterprise?
  - id: get-product-instances-for-enterprise
    intent: List product instances for an enterprise
    question: Which products has an enterprise been provisioned with?
  - id: PostPlatformRoute
    intent: Provision a platform bootstrap subscription
    question: How do I bootstrap a new enterprise with platform products?
  phrasing_ops: 4
  slug: cisco-secure-firewall-enterprise-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Feedback APIs
  name: Cisco Secure Firewall Feedback API
  phrasing_intents:
  - id: listQuickPicks
    intent: List quick pick feedback options
    question: What quick pick feedback options are available for my integration?
  phrasing_ops: 1
  slug: cisco-secure-firewall-feedback-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Gateway API from Cisco Secure Firewall — 4 operation(s) for gateway.
  name: Cisco Secure Firewall Gateway API
  phrasing_intents:
  - id: getGatewaySets
    intent: List gateway sets
    question: Which firewall gateway sets exist in my topology?
  - id: getGatewaySetsByStatus
    intent: List gateway sets in a status
    question: Which firewalls are in a particular status?
  - id: deleteGatewaySet
    intent: Delete a gateway set
    question: How do I delete a firewall gateway set?
  - id: getGatewaySet
    intent: Get a gateway set
    question: What devices are in a specific gateway set?
  - id: createGatewaySet
    intent: Create a gateway set
    question: How do I add a new firewall gateway set?
  - id: updateGatewaySet
    intent: Update a gateway set
    question: How do I change the devices or status of a gateway set?
  - id: updateCredentialName
    intent: Change a gateway set's credential name
    question: How do I rename the credential used by a gateway set?
  phrasing_ops: 7
  slug: cisco-secure-firewall-gateway-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Gateway Policy Optimization API from Cisco Secure Firewall — 2 operation(s) for gateway policy optimization.
  name: Cisco Secure Firewall Gateway Policy Optimization API
  phrasing_intents:
  - id: disableUseBuckets
    intent: Stop using gateway use buckets
    question: How do I stop a gateway set from using use buckets?
  - id: enableUseBuckets
    intent: Start using gateway use buckets
    question: How do I start using use buckets on a gateway set?
  phrasing_ops: 2
  slug: cisco-secure-firewall-gateway-policy-optimization-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Gateway Status API from Cisco Secure Firewall — 4 operation(s) for gateway status.
  name: Cisco Secure Firewall Gateway Status API
  phrasing_intents:
  - id: activate
    intent: Activate a gateway set
    question: How do I bring a gateway set into ACTIVE status?
  - id: decommission
    intent: Decommission a gateway set
    question: How do I decommission a gateway set?
  - id: maintenanceForFwSet
    intent: Put a gateway set into maintenance
    question: How do I put a gateway set into HELD status for maintenance?
  - id: unmanaged
    intent: Mark a gateway set as unmanaged
    question: How do I mark a gateway set as UNMANAGED?
  phrasing_ops: 4
  slug: cisco-secure-firewall-gateway-status-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Health API from Cisco Secure Firewall — 12 operation(s) for health.
  name: Cisco Secure Firewall Health API
  phrasing_intents:
  - id: getAggregateMetrics
    intent: Get aggregate health metrics for a domain
    question: How healthy are the devices and interfaces in my domain right now?
  - id: getHealthAlertModel
    intent: List health alerts
    question: What health alerts are raised in my domain?
  - id: getHealthEventModel
    intent: List health events
    question: What health events have happened in my domain?
  - id: getHealthMetric
    intent: Get HealthMonitor metrics for a device
    question: What HealthMonitor metrics are available for my devices?
  - id: getAllPathMonitoredInterface
    intent: List path-monitored interfaces
    question: Which interfaces are path monitored in my domain?
  - id: getRaVpnGateway
    intent: Get Remote Access VPN gateway details
    question: When do the Remote Access VPN certificates expire?
  - id: createTerminateRAVPNSession
    intent: Terminate Remote Access VPN sessions
    question: How do I kick users off a Remote Access VPN?
  - id: getAllTunnelStatus
    intent: Get Site-to-Site VPN tunnel status for all devices
    question: Are my Site-to-Site VPN tunnels up across all managed devices?
  phrasing_ops: 12
  slug: cisco-secure-firewall-health-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Install Target API from Cisco Secure Firewall — 2 operation(s) for install target.
  name: Cisco Secure Firewall Install Target API
  phrasing_intents:
  - id: getInstallTargetsByIds
    intent: Get install targets for a revision
    question: How do I fetch the install targets a revision is targeting?
  - id: getInstallTargets
    intent: List install targets for a revision
    question: Which install targets are configured for a given revision?
  phrasing_ops: 2
  slug: cisco-secure-firewall-install-target-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Integration API from Cisco Secure Firewall — 21 operation(s) for integration.
  name: Cisco Secure Firewall Integration API
  phrasing_intents:
  - id: getAiOpsModel
    intent: Get the AI Operations model configuration
    question: What AI Operations model is configured for my domain?
  - id: createAiOpsModel
    intent: Configure the AI Operations model
    question: How do I enable AI Operations for a domain?
  - id: createPrometheusTSDBUpload
    intent: Upload Prometheus TSDB data
    question: How do I upload Prometheus time-series data for AI Ops?
  - id: getPrometheusTSDBUpload
    intent: Check Prometheus TSDB upload status
    question: Has my Prometheus TSDB upload finished?
  - id: getAllCloudEvents
    intent: List cloud event configurations
    question: Which cloud event configurations exist in my domain?
  - id: getCloudEvents
    intent: Get a cloud event configuration
    question: What events does a specific cloud event configuration send?
  - id: updateCloudEvents
    intent: Update a cloud event configuration
    question: How do I stop sending intrusion events to the cloud?
  - id: getAllCloudIntegrationStatus
    intent: List cloud integration statuses
    question: Which cloud integrations are connected in my domain?
  phrasing_ops: 29
  slug: cisco-secure-firewall-integration-api
- baseURL: https://api.security.cisco.com/context/integrations/v1
  baseurl_source: contract
  description: The Integration Health API from Cisco Secure Firewall — 1 operation(s) for integration health.
  name: Cisco Secure Firewall Integration Health API
  phrasing_intents:
  - id: fetchHealth
    intent: Check the health of an ISE integration
    question: Is the ISE integration connector and adapter healthy?
  phrasing_ops: 1
  slug: cisco-secure-firewall-integration-health-api
- baseURL: https://api.security.cisco.com/context/integrations/v1
  baseurl_source: contract
  description: The Integrations API from Cisco Secure Firewall — 7 operation(s) for integrations.
  name: Cisco Secure Firewall Integrations API
  phrasing_intents:
  - id: getIntegrationDetails
    intent: Get ISE integration details
    question: What does the ISE integration description page show?
  - id: getIntegrationInstructions
    intent: Get ISE integration setup instructions
    question: How do I set up a new ISE integration?
  - id: getIntegrationsHubData
    intent: Get the integrations hub page data
    question: What static data loads the integrations hub page?
  - id: getISEIntegrationIcon
    intent: Get an integration icon
    question: Can I get the logo for an integration type?
  - id: getAllEnterprisesIntegration
    intent: List integrations for an enterprise
    question: Which integrations are part of my enterprise?
  - id: getAllIntegrations
    intent: List all ISE integrations
    question: What ISE integrations exist across my tenant?
  - id: createIntegrations
    intent: Create an ISE integration
    question: How do I create a new ISE integration?
  - id: deleteIntegration
    intent: Delete an ISE integration
    question: How do I remove an ISE integration?
  phrasing_ops: 10
  slug: cisco-secure-firewall-integrations-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Intelligence API from Cisco Secure Firewall — 13 operation(s) for intelligence.
  name: Cisco Secure Firewall Intelligence API
  phrasing_intents:
  - id: createRESTTaxiiCollection
    intent: Create a TAXII collection for threat intelligence
    question: How do I create a TAXII collection to pull threat intelligence feeds?
  - id: createRESTDiscoveryInfo
    intent: Create discovery info for a TAXII collection
    question: How do I store discovery information for a TAXII collection?
  - id: getAllRESTElement
    intent: List threat intelligence elements
    question: What threat intelligence elements are in my domain?
  - id: getRESTElement
    intent: Get a threat intelligence element
    question: What details are stored for one threat intelligence element?
  - id: getAllRESTIncident
    intent: List threat intelligence incidents
    question: Which threat intelligence incidents have been recorded?
  - id: deleteRESTIncident
    intent: Delete a threat intelligence incident
    question: How do I remove a threat intelligence incident?
  - id: getRESTIncident
    intent: Get a threat intelligence incident
    question: What happened in one threat intelligence incident?
  - id: updateRESTIncident
    intent: Update a threat intelligence incident
    question: How do I mark a threat intelligence incident as resolved?
  phrasing_ops: 21
  slug: cisco-secure-firewall-intelligence-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Intermediary Manager API from Cisco Secure Firewall — 47 operation(s) for intermediary manager.
  name: Cisco Secure Firewall Intermediary Manager API
  phrasing_intents:
  - id: getIntermediaryManagerIds
    intent: List CDO intermediary managers
    question: Which CDO intermediary managers are configured?
  - id: updateIntermediaryManagerHosts
    intent: Update CDO intermediary manager hosts
    question: Can I change the host details of an existing CDO manager?
  - id: createCdoManager
    intent: Add a CDO intermediary manager
    question: How do I register a new CDO intermediary manager?
  - id: createAsaGatewaySetForCdoManager
    intent: Create a gateway set for CDO ASA
    question: How do I create a gateway set for CDO ASA?
  - id: getIntermediaryManagerIdForGatewaySet
    intent: Find the CDO manager for a gateway set
    question: Which CDO intermediary manager owns a given gateway set?
  - id: deleteIntermediaryManager
    intent: Delete a CDO intermediary manager
    question: How do I remove a CDO intermediary manager?
  - id: updateIntermediaryManagerCredentialName
    intent: Change a CDO manager's credential name
    question: Can I rename the credential a CDO manager uses?
  - id: getGatewaySetsForIntermediaryManager
    intent: List gateway sets for an Intermediary manager
    question: Which gateway sets belong to an Intermediary manager?
  phrasing_ops: 63
  slug: cisco-secure-firewall-intermediary-manager-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Inventory API from Cisco Secure Firewall — 26 operation(s) for inventory.
  name: Cisco Secure Firewall Inventory API
  phrasing_intents:
  - id: getDevices
    intent: List devices in the tenant
    question: Which devices are in my Security Cloud Control tenant?
  - id: deleteDevice
    intent: Delete a device from the tenant
    question: Can I delete a device from the tenant?
  - id: getDevice
    intent: Get a device by UID
    question: How do I look up one device's details by its UID?
  - id: modifyDevice
    intent: Rename or relabel a device
    question: Can I change a device's name or labels?
  - id: onboardAsaDevice
    intent: Onboard an ASA to the tenant
    question: How do I onboard an ASA firewall to Security Cloud Control?
  - id: getAsaConfiguration
    intent: Get an ASA's device and cloud configs
    question: What does the ASA currently have on-device versus in the cloud?
  - id: deployAsaDeviceChanges
    intent: Deploy ASA config changes to the device
    question: How do I push changes made in the cloud back to an ASA?
  - id: readAsaDeviceConfiguration
    intent: Read an ASA's live config into the cloud
    question: How do I pull the latest config from an ASA into Security Cloud Control?
  phrasing_ops: 34
  slug: cisco-secure-firewall-inventory-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The License API from Cisco Secure Firewall — 3 operation(s) for license.
  name: Cisco Secure Firewall License API
  phrasing_intents:
  - id: getAllDeviceLicense
    intent: List device licenses
    question: Which device licenses are registered on my cloud-delivered firewall?
  - id: updateMultipleDeviceLicense
    intent: Update many device licenses at once
    question: Can I change the license type of several devices in one request?
  - id: getDeviceLicense
    intent: Get a device license
    question: What license type and performance tier does a specific device license have?
  - id: updateDeviceLicense
    intent: Update a device license
    question: How do I change the performance tier of one device license?
  - id: getSmartLicense
    intent: List Smart Licenses
    question: What Smart Licenses are registered in Smart Software Manager?
  - id: createSmartLicense
    intent: Register a Smart License
    question: How do I register a new Smart License using a token?
  phrasing_ops: 6
  slug: cisco-secure-firewall-license-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The ManageEntitlements API from Cisco Secure Firewall — 1 operation(s) for manageentitlements.
  name: Cisco Secure Firewall Manage Entitlements API
  phrasing_intents:
  - id: getOrganizationsByManagerIdManagedByManagedIdEntitlements
    intent: List entitlements between manager and managed org
    question: Which active entitlements exist between a manager and managed organization?
  - id: patchOrganizationsByManagerIdManagedByManagedIdEntitlements
    intent: Change entitlement quantities between orgs
    question: How do I increase the number of licenses a managed organization shares with its manager?
  phrasing_ops: 2
  slug: cisco-secure-firewall-manageentitlements-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The Management Relationships API from Cisco Secure Firewall — 5 operation(s) for management relationships.
  name: Cisco Secure Firewall Management Relationships API
  phrasing_intents:
  - id: addEnterpriseManagementRelationship
    intent: Add existing organizations to management
    question: How do I put existing organizations under my management?
  - id: createEnterpriseManagementRelationship
    intent: Create a managed organization
    question: How do I create a new organization under my management?
  - id: getEnterpriseManagementRelationshipManaged
    intent: List organizations managed by an enterprise
    question: Which organizations does a given enterprise manage?
  - id: getEnterpriseManagementRelationshipManager
    intent: List enterprises that manage an organization
    question: Which enterprises manage a given organization?
  - id: getEnterpriseManagementRelationshipManagerDetails
    intent: Get a managed-to-manager relationship
    question: What manager is a specific organization under?
  phrasing_ops: 5
  slug: cisco-secure-firewall-management-relationships-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Meta API from Cisco Secure Firewall — 3 operation(s) for meta.
  name: Cisco Secure Firewall Meta API
  phrasing_intents:
  - id: getJwks
    intent: Get the JWKS for JWT verification
    question: Where do I get the public keys to verify a JWT issued by Security Cloud Control?
  - id: getMeta
    intent: Get Security Cloud Control service IPs
    question: Which IP addresses do the Security Cloud Control services use?
  - id: getRegions
    intent: List Security Cloud Control regions
    question: In which regions is Security Cloud Control deployed?
  phrasing_ops: 3
  slug: cisco-secure-firewall-meta-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM App API from Cisco Secure Firewall — 7 operation(s) for mpm app.
  name: Cisco Secure Firewall MPM App API
  phrasing_intents:
  - id: getAppProtocols
    intent: List application protocol mappings
    question: Which IANA protocol numbers map to application protocols?
  - id: getApp
    intent: Get one app at a revision
    question: How do I read a single application at a specific revision?
  - id: getAppsByIdsInBulk
    intent: Get apps by ID at a revision
    question: Can I fetch several apps by their IDs at a revision in one call?
  - id: getAppsByNamesInBulk
    intent: Get apps by name at a revision
    question: Can I fetch apps by name at a revision in bulk?
  - id: getApps
    intent: List apps at a revision
    question: Which applications exist in a manager at a given revision?
  - id: getRelationsForApp
    intent: List policies, rules and app groups for an app
    question: Which policies, rules and app groups reference a given application?
  - id: getSearchCriteria
    intent: List the search criteria values
    question: What values can I use to search MPM apps?
  phrasing_ops: 7
  slug: cisco-secure-firewall-mpm-app-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM App Group API from Cisco Secure Firewall — 5 operation(s) for mpm app group.
  name: Cisco Secure Firewall MPM App Group API
  phrasing_intents:
  - id: getAppGroup
    intent: Get one app group at a revision
    question: What does a single app group look like at a given revision?
  - id: getAppGroupsByIdsInBulk
    intent: Look up several app groups by ID at a revision
    question: How do I fetch several app groups at once by their IDs at a given revision?
  - id: getAppGroupsByNamesInBulk
    intent: Look up several app groups by name at a revision
    question: Can I resolve a list of app group names to their groups at a revision?
  - id: getAppGroups
    intent: List app groups at a revision
    question: Which app groups exist in a manager at a given revision?
  - id: getRelationsForAppGroup
    intent: List policies, rules and app groups related to an app group
    question: Which policies and rules reference a given app group?
  phrasing_ops: 5
  slug: cisco-secure-firewall-mpm-app-group-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Changeset API from Cisco Secure Firewall — 5 operation(s) for mpm changeset.
  name: Cisco Secure Firewall MPM Changeset API
  phrasing_intents:
  - id: createChangeset
    intent: Create an MPM changeset
    question: How do I create a changeset to hold MPM changes?
  - id: createChangesetWithContent
    intent: Create a changeset with content and an action
    question: How do I create a changeset that already contains its content and applies an action in one call?
  - id: deleteChangeset
    intent: Delete an MPM changeset
    question: How do I delete a changeset I no longer need?
  - id: getChangeset
    intent: Get an MPM changeset
    question: How do I view the content of one changeset?
  - id: updateChangesetContent
    intent: Update a changeset's managers and external IDs
    question: How do I change the managers of an existing changeset?
  - id: changesetAction
    intent: Perform an action on an MPM changeset
    question: How do I approve or discard a changeset?
  - id: getChangesets
    intent: List MPM changesets
    question: Which MPM changesets exist?
  phrasing_ops: 7
  slug: cisco-secure-firewall-mpm-changeset-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Changeset Rebase API from Cisco Secure Firewall — 1 operation(s) for mpm changeset rebase.
  name: Cisco Secure Firewall MPM Changeset Rebase API
  phrasing_intents:
  - id: getChangesetConflict
    intent: Check a changeset for conflicts
    question: Is there a conflict in my changeset?
  - id: updateChangesetConflict
    intent: Resolve a changeset conflict
    question: How do I resolve a conflict in a changeset?
  phrasing_ops: 2
  slug: cisco-secure-firewall-mpm-changeset-rebase-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Changeset Validation API from Cisco Secure Firewall — 1 operation(s) for mpm changeset validation.
  name: Cisco Secure Firewall MPM Changeset Validation API
  phrasing_intents:
  - id: getChangesetError
    intent: Get the error on an MPM changeset
    question: What error is blocking a changeset in the Mesh Policy Manager?
  - id: updateChangesetError
    intent: Update a changeset's error object
    question: Can I clear or correct the error on a changeset?
  phrasing_ops: 2
  slug: cisco-secure-firewall-mpm-changeset-validation-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Endpoint API from Cisco Secure Firewall — 5 operation(s) for mpm endpoint.
  name: Cisco Secure Firewall MPM Endpoint API
  phrasing_intents:
  - id: getEndpoint
    intent: Get one endpoint at a revision
    question: What does a single endpoint look like in a manager at a given revision?
  - id: getEndpointsByIdsInBulk
    intent: Look up endpoints by id at a manager revision
    question: How do I fetch several endpoints from a manager based on their IDs?
  - id: getEndpointsByNamesInBulk
    intent: Look up endpoints by name at a manager revision
    question: How do I fetch endpoints from a manager using their names?
  - id: getEndpoints
    intent: List endpoints in a manager at a revision
    question: Which endpoints exist in a manager at a given revision?
  - id: getRelationsForEndpoint
    intent: List policies, rules and groups an endpoint belongs to
    question: Which policies, rules and endpoint groups reference a given endpoint?
  phrasing_ops: 5
  slug: cisco-secure-firewall-mpm-endpoint-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Endpoint Group API from Cisco Secure Firewall — 5 operation(s) for mpm endpoint group.
  name: Cisco Secure Firewall MPM Endpoint Group API
  phrasing_intents:
  - id: getEndpointGroup
    intent: Get one endpoint group at a revision
    question: What does one endpoint group look like at a given revision?
  - id: getEndpointGroupsByIdsInBulk
    intent: Get several endpoint groups by ID at a revision
    question: How do I fetch several endpoint groups at once using their IDs from a manager?
  - id: getEndpointGroupsByNamesInBulk
    intent: Get several endpoint groups by name at a revision
    question: What's the way to retrieve multiple endpoint groups by their names in one call?
  - id: getEndpointGroups
    intent: List endpoint groups in a manager at a revision
    question: Which endpoint groups exist in a manager at a given revision?
  - id: getRelationsForEndpointGroup
    intent: List policies, rules and groups related to an endpoint group
    question: Which policies and rules reference a given endpoint group?
  phrasing_ops: 5
  slug: cisco-secure-firewall-mpm-endpoint-group-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Entities Revision Diff API from Cisco Secure Firewall — 5 operation(s) for mpm entities revision diff.
  name: Cisco Secure Firewall MPM Entities Revision Diff API
  phrasing_intents:
  - id: getAppGroupChangesBetweenRevisions
    intent: Diff an application group between revisions
    question: What changed in an application group between two revisions?
  - id: getAppChangesBetweenRevisions
    intent: Get the diff of an application between two MPM revisions
    question: What has changed in my application policy between two MPM revisions?
  - id: getEndpointGroupDiffBetweenRevisions
    intent: Diff an endpoint group between revisions
    question: What changed in an endpoint group between two revisions?
  - id: getEndpointDiffBetweenRevisions
    intent: Get the diff of an endpoint between two revisions
    question: What changed in an endpoint's configuration between two MPM revisions?
  - id: getPolicyDiffBetweenRevisions
    intent: Diff a policy between revisions
    question: What changed in a policy between two revisions?
  phrasing_ops: 5
  slug: cisco-secure-firewall-mpm-entities-revision-diff-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Manager API from Cisco Secure Firewall — 5 operation(s) for mpm manager.
  name: Cisco Secure Firewall MPM Manager API
  phrasing_intents:
  - id: getManager
    intent: Get one MPM manager at a revision
    question: What does a specific MPM manager look like at a given revision?
  - id: getManagersByIdsInBulk
    intent: Get several MPM managers by ID at a revision
    question: Can I fetch a batch of managers by their IDs at a revision?
  - id: getManagersByNamesInBulk
    intent: Get several MPM managers by name at a revision
    question: Can I fetch managers by name at a revision in bulk?
  - id: getManagers
    intent: List MPM managers at a revision
    question: Which MPM managers exist at a given revision?
  - id: getManagersByNamePrefix
    intent: Find MPM managers by name prefix at a revision
    question: Can I find managers whose name starts with a prefix at a revision?
  phrasing_ops: 5
  slug: cisco-secure-firewall-mpm-manager-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Policy API from Cisco Secure Firewall — 4 operation(s) for mpm policy.
  name: Cisco Secure Firewall MPM Policy API
  phrasing_intents:
  - id: getPoliciesByIdsInBulk
    intent: Look up MPM policies at a revision
    question: Can I fetch several MPM policies by their IDs in one call?
  - id: getPoliciesByNamesInBulk
    intent: Look up MPM policies by name at a revision
    question: Can I fetch several MPM policies by their names in one call?
  - id: getPolicies
    intent: List MPM policies at a revision
    question: What policies are in a manager at a given revision?
  - id: getPolicy
    intent: Get one MPM policy at a revision
    question: How do I read a single MPM policy at a revision?
  phrasing_ops: 4
  slug: cisco-secure-firewall-mpm-policy-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Policy Push API from Cisco Secure Firewall — 3 operation(s) for mpm policy push.
  name: Cisco Secure Firewall MPM Policy Push API
  phrasing_intents:
  - id: createMultiPolicyPushRequest
    intent: Request a multi-policy push
    question: How do I push several MPM policies to a gateway set at once?
  - id: createPolicyPushRequest
    intent: Request a policy push to a manager
    question: How do I push one MPM policy to a manager?
  - id: getPolicyPushRequests
    intent: List policy push requests for a manager
    question: Which policy push requests have been sent to a particular manager?
  phrasing_ops: 3
  slug: cisco-secure-firewall-mpm-policy-push-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Revision API from Cisco Secure Firewall — 2 operation(s) for mpm revision.
  name: Cisco Secure Firewall MPM Revision API
  phrasing_intents:
  - id: getHeadRevision
    intent: Get the head revision of the MPM
    question: What is the latest revision of the Mesh Policy Engine?
  - id: getRevisionById
    intent: Get a Mesh Policy Engine revision
    question: How do I fetch a specific MPM revision by its ID?
  phrasing_ops: 2
  slug: cisco-secure-firewall-mpm-revision-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Rule API from Cisco Secure Firewall — 2 operation(s) for mpm rule.
  name: Cisco Secure Firewall MPM Rule API
  phrasing_intents:
  - id: getMpmRulesByPagination
    intent: List all MPM rules for a policy revision
    question: How do I page through every rule in an MPM policy revision?
  - id: getRules
    intent: Fetch MPM rules by rule IDs
    question: How do I fetch specific MPM rules by their IDs?
  - id: getRulesDeprecated
    intent: Get MPM policy rule objects
    question: How do I fetch the rule objects for an MPM policy revision?
  phrasing_ops: 3
  slug: cisco-secure-firewall-mpm-rule-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Search API from Cisco Secure Firewall — 8 operation(s) for mpm search.
  name: Cisco Secure Firewall MPM Search API
  phrasing_intents:
  - id: getAppGroupsByAppGroupNamePrefix
    intent: Find app groups by prefix
    question: Which app groups in a manager at a revision start with a given prefix?
  - id: getAppsByAppNamePrefix
    intent: Find apps by prefix
    question: Which apps in a manager at a revision start with a given prefix?
  - id: getAppsAndAppGroupsResultByAppValue
    intent: Find apps and app groups by app value
    question: Which apps and app groups in a manager at a revision carry a given app value?
  - id: getEndpointGroupsByEndpointGroupNamePrefix
    intent: Find endpoint groups by prefix
    question: Which endpoint groups in a manager at a revision start with a given prefix?
  - id: getEndpointsByEndpointNamePrefix
    intent: Find endpoints by prefix
    question: Which endpoints in a manager at a revision start with a given prefix?
  - id: getEndpointsAndEndpointGroupsByEndpointValue
    intent: Find endpoints and endpoint groups by value
    question: Which endpoints and endpoint groups in a manager at a revision carry a given value?
  - id: getPoliciesByPolicyNamePrefix
    intent: Find policies by prefix
    question: Which policies in a manager at a revision start with a given prefix?
  - id: searchRules
    intent: Search policy rules by source, destination or app
    question: Which rules in a policy at a revision allow traffic from a source IP?
  phrasing_ops: 8
  slug: cisco-secure-firewall-mpm-search-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The MSP API from Cisco Secure Firewall — 28 operation(s) for msp.
  name: Cisco Secure Firewall MSP API
  phrasing_intents:
  - id: getMspManagedDevices
    intent: List devices managed by the MSP portal
    question: Which firewalls and devices across all tenants does my MSP portal manage?
  - id: getMspManagedDevice
    intent: Get one managed device by UID
    question: What is the configuration of a specific managed device?
  - id: getMspManagedDevicesAttributeValues
    intent: List distinct attribute values across managed devices
    question: What values are used for fields across all managed devices?
  - id: exportMspManagedDevices
    intent: Export managed devices to CSV
    question: Can I export all managed devices as a CSV file?
  - id: getFtdUpgradeVersions
    intent: List upgrade versions for managed firewalls
    question: Which firmware versions can I upgrade my managed firewalls to?
  - id: getMspManagedDeviceManagers
    intent: List device managers across all tenants
    question: Which device managers are managed by the MSP portal across every tenant?
  - id: getMspManagedDeviceManager
    intent: Get one device manager by UID
    question: What is the status of a specific device manager?
  - id: getMspManagedDeviceManagersAttributeValues
    intent: List distinct attribute values across device managers
    question: What values are used for fields across all device managers?
  phrasing_ops: 33
  slug: cisco-secure-firewall-msp-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The MSP Entitlements Management API from Cisco Secure Firewall — 2 operation(s) for msp entitlements management.
  name: Cisco Secure Firewall MSP Entitlements Management API
  phrasing_intents:
  - id: GetOrgEntitlements
    intent: List a manager's organization entitlements
    question: What entitlements does my manager organization have, and can I page through them?
  - id: get-managed-entitlements
    intent: List active entitlements between orgs
    question: Which SKUs are active between a manager and managed org?
  - id: delete-managed-entitlements
    intent: Revoke all entitlements to an org
    question: How do I revoke every entitlement shared with a managed org?
  - id: update-managed-entitlements
    intent: Change entitlement quantities between orgs
    question: Can I increase the number of licenses shared with a managed org?
  phrasing_ops: 4
  slug: cisco-secure-firewall-msp-entitlements-management-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The MSP Organizations Management API from Cisco Secure Firewall — 1 operation(s) for msp organizations management.
  name: Cisco Secure Firewall MSP Organizations Management API
  phrasing_intents:
  - id: HandleMspRevokedManagedOrgsInfo
    intent: Get revoked managed orgs info for an MSP
    question: Which managed organizations did my MSP revoke?
  phrasing_ops: 1
  slug: cisco-secure-firewall-msp-organizations-management-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Network Map API from Cisco Secure Firewall — 4 operation(s) for network map.
  name: Cisco Secure Firewall Network Map API
  phrasing_intents:
  - id: deleteMultipleNetmapHost
    intent: Delete hosts from the network map
    question: How do I remove several hosts from the network map at once?
  - id: getAllNetmapHost
    intent: List hosts in the network map
    question: Which hosts are showing up in my network map?
  - id: createMultipleNetmapHost
    intent: Add hosts to the network map
    question: How do I add a new host to the network map?
  - id: deleteNetmapHost
    intent: Delete a network map host
    question: How do I remove one host from the network map?
  - id: getNetmapHost
    intent: Get a network map host
    question: What operating system and services does a specific network map host run?
  - id: deleteMultipleNetmapVuln
    intent: Delete vulnerabilities from the network map
    question: How do I remove all vulnerabilities from the network map?
  - id: getAllNetmapVuln
    intent: List vulnerabilities in the network map
    question: Which vulnerabilities are detected in my network map?
  - id: createMultipleNetmapVuln
    intent: Add a vulnerability to the network map
    question: How do I add a CVE vulnerability to the network map?
  phrasing_ops: 10
  slug: cisco-secure-firewall-network-map-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Notification APIs
  name: Cisco Secure Firewall Notification API
  phrasing_intents:
  - id: listNotifications
    intent: List my notifications
    question: What notifications has the AI Assistant sent me?
  - id: bulkDeleteNotifications
    intent: Delete several AI Assistant notifications at once
    question: Can I clear a batch of AI Assistant notifications in one call?
  - id: deleteNotification
    intent: Delete one AI Assistant notification
    question: How do I dismiss a single notification from the AI Assistant?
  - id: updateNotificationStatus
    intent: Mark AI Assistant notifications as read
    question: Can I mark several AI Assistant notifications as read?
  - id: getNotificationCount
    intent: Count my unread notifications
    question: How many unread notifications do I have?
  phrasing_ops: 5
  slug: cisco-secure-firewall-notification-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Object API from Cisco Secure Firewall — 262 operation(s) for object.
  name: Cisco Secure Firewall Object API
  slug: cisco-secure-firewall-object-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Object Management API from Cisco Secure Firewall — 7 operation(s) for object management.
  name: Cisco Secure Firewall Object Management API
  phrasing_intents:
  - id: getObjects
    intent: Search network objects and groups
    question: How do I search network objects and groups by name or value?
  - id: createObject
    intent: Create a network object
    question: How do I create a network object like a host or range?
  - id: deleteObject
    intent: Delete a network object
    question: How do I delete a network object?
  - id: getObject
    intent: Get a network object
    question: What value does a network object hold?
  - id: modifyObject
    intent: Update a network object
    question: How do I change the value of an existing network object?
  - id: getDuplicateObjects
    intent: Find duplicate objects
    question: Which objects are duplicates of a given object?
  - id: deleteTargets
    intent: Detach targets from a network object
    question: How do I detach a device or service from a network object?
  - id: getTargets
    intent: List targets a network object is attached to
    question: Which devices or services use a given network object?
  phrasing_ops: 12
  slug: cisco-secure-firewall-object-management-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The Org creation API from Cisco Secure Firewall — 5 operation(s) for org creation.
  name: Cisco Secure Firewall Org creation API
  phrasing_intents:
  - id: getEnterprises
    intent: List my enterprises
    question: Which enterprises am I an administrator of?
  - id: createEnterprise
    intent: Create an enterprise from scratch
    question: How do I create a new enterprise with its own domain and region?
  - id: createEnterpriseFromDomain
    intent: Create an enterprise from a claimed domain
    question: Can I create an enterprise by claiming a domain I've already verified?
  - id: createEnterpriseFromUser
    intent: Create an enterprise from the signed-in user
    question: How do I create an enterprise using the user attached to my token?
  - id: getEnterprise
    intent: Get an enterprise
    question: What are the details of one enterprise?
  - id: updateEnterprise
    intent: Update an enterprise's details
    question: Can I change an enterprise's name or region?
  - id: getEnterpriseSupportAccess
    intent: Check an enterprise's support access status
    question: Is support access enabled on an enterprise?
  - id: updateEnterpriseSupportAccess
    intent: Grant or extend support access on an enterprise
    question: Can I give a partner temporary support access to an enterprise?
  phrasing_ops: 8
  slug: cisco-secure-firewall-org-creation-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Policy API from Cisco Secure Firewall — 164 operation(s) for policy.
  name: Cisco Secure Firewall Policy API
  phrasing_intents:
  - id: getAllAccessPolicy
    intent: List access control policies
    question: What access control policies exist in my domain?
  - id: createAccessPolicy
    intent: Create an access control policy
    question: How do I create a new access control policy?
  - id: deleteMultipleAccessRule
    intent: Delete many rules from an access policy
    question: How do I delete several rules from an access control policy at once?
  - id: getAllAccessRule
    intent: List the rules of an access policy
    question: What rules are in a given access control policy?
  - id: createMultipleAccessRule
    intent: Add several rules to an access policy
    question: How do I add many new rules to an access control policy in one call?
  - id: updateMultipleAccessRule
    intent: Replace all rules of an access policy
    question: How do I replace every rule in an access control policy at once?
  - id: deleteAccessRule
    intent: Delete one rule from an access policy
    question: How do I remove a single rule from an access control policy?
  - id: getAccessRule
    intent: Get one rule from an access policy
    question: What are the source, destination and action of a single access rule?
  phrasing_ops: 332
  slug: cisco-secure-firewall-policy-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Policy Assignments API from Cisco Secure Firewall — 2 operation(s) for policy assignments.
  name: Cisco Secure Firewall Policy Assignments API
  phrasing_intents:
  - id: getAllPolicyAssignment
    intent: List policy assignments to targets
    question: Which policies are assigned to my target devices?
  - id: createPolicyAssignment
    intent: Assign a policy to target devices
    question: How do I push a policy to a group of target devices?
  - id: getPolicyAssignment
    intent: Get a policy assignment
    question: Which policy is assigned to a given object?
  - id: updatePolicyAssignment
    intent: Change a policy assignment
    question: Can I reassign a policy to different targets?
  phrasing_ops: 4
  slug: cisco-secure-firewall-policy-assignments-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Policy Based Access Control Privilege API from Cisco Secure Firewall — 6 operation(s) for policy based access control privilege.
  name: Cisco Secure Firewall Policy Based Access Control Privilege API
  phrasing_intents:
  - id: createPrivileges
    intent: Add privileges to a role
    question: How do I give a role access to new entities?
  - id: deletePrivileges
    intent: Remove privileges from a role
    question: How do I take away a role's access to entities?
  - id: getPrivilegesForEntity
    intent: List privileges held by a role on an entity
    question: Which role privileges apply to a particular entity?
  - id: getPrivilegesForRole
    intent: List privileges held by a role
    question: What privileges does a role have?
  - id: getPrivilegesForUserForEntityType
    intent: Get a user's privileges for an entity type
    question: Which privileges does a given user hold for a specific type of entity?
  - id: getPrivilegesForUserForEntity
    intent: List privileges a user holds on one entity
    question: Which role privileges apply to a user on a specific entity?
  phrasing_ops: 6
  slug: cisco-secure-firewall-policy-based-access-control-privilege-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Policy Based Access Control Role API from Cisco Secure Firewall — 2 operation(s) for policy based access control role.
  name: Cisco Secure Firewall Policy Based Access Control Role API
  phrasing_intents:
  - id: getAllRoles
    intent: List policy roles
    question: Which policy-based access control roles exist?
  - id: createRole
    intent: Create a policy role
    question: How do I create a new policy-based access control role?
  - id: deleteRole
    intent: Delete a policy role
    question: How do I remove a policy-based access control role?
  - id: getRole
    intent: Get a policy role
    question: What does a particular policy role allow?
  phrasing_ops: 4
  slug: cisco-secure-firewall-policy-based-access-control-role-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Policy Based Access Control User API from Cisco Secure Firewall — 4 operation(s) for policy based access control user.
  name: Cisco Secure Firewall Policy Based Access Control User API
  phrasing_intents:
  - id: createUserToRoles
    intent: Assign roles to a user
    question: How do I give a user a role in policy-based access control?
  - id: deleteUserToRoles
    intent: Remove roles from a user
    question: How do I take a role away from a user?
  - id: getUsersForRole
    intent: List users with a role
    question: Who has a given role in policy-based access control?
  - id: getRolesForUser
    intent: List roles a user has
    question: What roles does a specific user hold?
  phrasing_ops: 4
  slug: cisco-secure-firewall-policy-based-access-control-user-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Policy Import Service API from Cisco Secure Firewall — 2 operation(s) for policy import service.
  name: Cisco Secure Firewall Policy Import Service API
  phrasing_intents:
  - id: importPolicy
    intent: Import a policy into a manager
    question: How do I import a policy into a Secure Firewall manager?
  - id: getImportRequestStatus
    intent: Check a policy import request
    question: Has my policy import request finished?
  phrasing_ops: 2
  slug: cisco-secure-firewall-policy-import-service-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The Product Instance API from Cisco Secure Firewall — 3 operation(s) for product instance.
  name: Cisco Secure Firewall Product Instance API
  phrasing_intents:
  - id: provision-product-instance
    intent: Provision a product instance
    question: How do I activate a new product instance?
  - id: apply-product-instance-licenses
    intent: Apply licenses from one product instance to another
    question: How do I move licenses from a source product instance to a target instance?
  - id: reset-product-instance
    intent: Reset a product instance
    question: How do I clear provisioning data from a product instance?
  phrasing_ops: 3
  slug: cisco-secure-firewall-product-instance-api
- baseURL: https://api.security.cisco.com/context/provision/v1
  baseurl_source: contract
  description: The Provision API from Cisco Secure Firewall — 2 operation(s) for provision.
  name: Cisco Secure Firewall Provision API
  phrasing_intents:
  - id: createTenant
    intent: Create a Context Service tenant
    question: How do I provision a new tenant for Context Service?
  - id: updateTenant
    intent: Update a Context Service tenant
    question: How do I change the entitlements on an existing tenant?
  phrasing_ops: 2
  slug: cisco-secure-firewall-provision-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The RBAC API from Cisco Secure Firewall — 3 operation(s) for rbac.
  name: Cisco Secure Firewall RBAC API
  phrasing_intents:
  - id: listRBACUserRolesAssignments
    intent: List a user's RBAC role assignments
    question: Which roles has a particular user been assigned in my enterprise?
  - id: createRBACUserRoleAssignment
    intent: Assign a role to a user
    question: How do I give a user a role in my enterprise?
  - id: DeleteRBACUserDirectRolesAssignmentsForProduct
    intent: Revoke a user's product role
    question: How do I take a user's direct role for one product?
  - id: listRBACGroupRolesAssignments
    intent: List a group's RBAC role assignments
    question: Which roles has a particular group been assigned in my enterprise?
  - id: createRBACGroupRoleAssignment
    intent: Assign a role to a group
    question: How do I give a group a role in my enterprise?
  - id: deleteCustomRole
    intent: Delete a custom role
    question: How do I remove a custom role from my enterprise?
  - id: updateCustomRole
    intent: Update a custom role
    question: How do I change the permissions of a custom role?
  phrasing_ops: 7
  slug: cisco-secure-firewall-rbac-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Remote Access Monitoring API from Cisco Secure Firewall — 7 operation(s) for remote access monitoring.
  name: Cisco Secure Firewall Remote Access Monitoring API
  phrasing_intents:
  - id: getMfaEvents
    intent: List multi-factor authentication events
    question: Which users had MFA challenges in the last 24 hours?
  - id: getMfaEvent
    intent: Get one multi-factor authentication event
    question: What happened in a specific MFA challenge?
  - id: getRaVpnSessions
    intent: List remote access VPN sessions
    question: Who is connected to the remote access VPN right now?
  - id: terminateRaVpnSessionsByDevice
    intent: Terminate all RA VPN sessions on a device
    question: How do I cut off every remote access VPN session on a device?
  - id: terminateRaVpnSessionsByDeviceAndUserName
    intent: Terminate one user's RA VPN sessions on a device
    question: Can I kick a single user off the remote access VPN on a device?
  - id: getRaVpnSession
    intent: Get one remote access VPN session
    question: What are the details of a specific remote access VPN session?
  - id: refreshRaVpnSessionsByDevice
    intent: Refresh RA VPN sessions for devices
    question: How do I force remote access VPN sessions to refresh on several devices?
  phrasing_ops: 7
  slug: cisco-secure-firewall-remote-access-monitoring-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Request API from Cisco Secure Firewall — 12 operation(s) for request.
  name: Cisco Secure Firewall Request API
  phrasing_intents:
  - id: getRequest
    intent: Get a Mesh Policy Manager request
    question: What does a Mesh Policy Manager request contain?
  - id: getRequestStatus
    intent: Get a Mesh Policy Manager request's status
    question: Is my Mesh Policy Manager request approved?
  - id: getRequestAndChildrenStatuses
    intent: Get a PCM request and its child requests' status
    question: What is the status of a PCM request and all of its child requests?
  - id: getPcmRequestStatusesBulk
    intent: Get PCM request statuses by ID
    question: Can I check the status of several PCM requests in one call?
  - id: getRequest_1
    intent: Get a PCM request
    question: What does a PCM request contain?
  - id: completePcmManualRequestStatus
    intent: Complete a PCM manual request's status
    question: How do I mark a PCM manual request as complete?
  - id: getRequestStatus_1
    intent: Get a PCM request's status
    question: Is my PCM request approved?
  - id: completePcmRequestStatus
    intent: Mark a PCM request as complete
    question: Can I close a PCM request that is still open?
  phrasing_ops: 12
  slug: cisco-secure-firewall-request-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Search API from Cisco Secure Firewall — 6 operation(s) for search.
  name: Cisco Secure Firewall Search API
  phrasing_intents:
  - id: getGlobalDeviceSearch
    intent: Search devices in a domain
    question: How do I find devices in a domain by name?
  - id: getGlobalSearch
    intent: Search all objects and policies
    question: How do I search for objects, networks and policies by text?
  - id: getGlobalObjectSearch
    intent: Search objects in a domain
    question: How do I search for networks, hosts or services in a domain?
  - id: getGlobalPolicySearch
    intent: Search policies in a domain
    question: How do I search policies by text?
  - id: search
    intent: Search across the Security Cloud Control tenant
    question: How do I search devices, services and managers across the whole tenant?
  - id: initiateFullIndexing
    intent: Rebuild the Security Cloud Control search index
    question: How do I force a full search index rebuild?
  phrasing_ops: 6
  slug: cisco-secure-firewall-search-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Status API from Cisco Secure Firewall — 3 operation(s) for status.
  name: Cisco Secure Firewall Status API
  phrasing_intents:
  - id: getAllTaskStatus
    intent: List pending configuration tasks
    question: Which configuration tasks are still pending in my domain?
  - id: getTaskStatus
    intent: Get a pending task's status
    question: Has a specific pending task finished yet?
  - id: getTaskDownloadReport
    intent: Download reports from a completed task
    question: Where do I download the reports generated by a completed task?
  phrasing_ops: 3
  slug: cisco-secure-firewall-status-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Support API from Cisco Secure Firewall — 14 operation(s) for support.
  name: Cisco Secure Firewall Support API
  phrasing_intents:
  - id: clearGwSetPolicyResults
    intent: Delete all gateway set policies
    question: How do I clear every candidate policy for a gateway set?
  - id: resetLockCounterForGatewaySet
    intent: Reset a gateway set's lock counter
    question: A gateway set is locked and won't accept policy pushes; how do I reset its lock counter?
  - id: updatePriorityForSubRequestsByGatewaySetId
    intent: Change sub-request priority for a gateway set
    question: How do I bump up the priority of sub-requests for a gateway set?
  - id: retrieveLatestPolicyByGwSetId
    intent: Get the latest policy for a gateway set
    question: What is the latest policy candidate for a gateway set?
  - id: pushGatewaySet
    intent: Push the latest policy to a gateway set
    question: How do I push the latest policy to a gateway set?
  - id: getRequests
    intent: List support requests
    question: Which support requests are open or failed?
  - id: getRequest2
    intent: Get a support request
    question: What is the status of a specific support request?
  - id: completeSubRequestStatus
    intent: Mark a gateway set's sub-request as complete
    question: How do I mark a sub-request of a support request as complete?
  phrasing_ops: 14
  slug: cisco-secure-firewall-support-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The System Configuration API from Cisco Secure Firewall — 2 operation(s) for system configuration.
  name: Cisco Secure Firewall System Configuration API
  phrasing_intents:
  - id: getAllChangeManagementSystemConfig
    intent: List change management system configs
    question: What change management system configurations are set up on my firewall management center?
  - id: getChangeManagementSystemConfig
    intent: Get one change management config
    question: How do I view the change management configuration for a specific ID?
  - id: updateChangeManagementSystemConfig
    intent: Update a change management config
    question: How do I turn on the change management workflow for a config?
  phrasing_ops: 3
  slug: cisco-secure-firewall-system-configuration-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The System Info API from Cisco Secure Firewall — 2 operation(s) for system info.
  name: Cisco Secure Firewall System Info API
  phrasing_intents:
  - id: getPinaclBackendVersion
    intent: Get the backend version
    question: Which version of the backend is running?
  - id: getPinaclFrontendVersion
    intent: Get the frontend version
    question: Which version of the frontend is deployed?
  phrasing_ops: 2
  slug: cisco-secure-firewall-system-info-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The System Information API from Cisco Secure Firewall — 4 operation(s) for system information.
  name: Cisco Secure Firewall System Information API
  phrasing_intents:
  - id: getAllDomain
    intent: List all domains
    question: Which domains exist in my Cloud-delivered Firewall Management Center?
  - id: getDomain
    intent: Get a domain's version info
    question: What version information does a specific domain report?
  - id: getAllServerVersion
    intent: List all server versions
    question: Which servers are running in my Management Center?
  - id: getServerVersion
    intent: Get a server's version info
    question: What version does a particular server report?
  phrasing_ops: 4
  slug: cisco-secure-firewall-system-information-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Templates API from Cisco Secure Firewall — 17 operation(s) for templates.
  name: Cisco Secure Firewall Templates API
  phrasing_intents:
  - id: getAllDeviceTemplates
    intent: List device templates in a domain
    question: What device templates are available in my domain?
  - id: createDeviceTemplates
    intent: Create a device template
    question: How do I create a new device template for a firewall mode?
  - id: deleteDeviceTemplates
    intent: Delete a device template
    question: How do I delete a device template I no longer use?
  - id: getDeviceTemplates
    intent: Get a device template
    question: What firewall mode and initial config does a device template have?
  - id: updateDeviceTemplates
    intent: Update a device template
    question: How do I change the initial configuration of an existing device template?
  - id: getDeviceTemplateAssociation
    intent: List devices using a template
    question: Which devices are currently using a given device template?
  - id: deleteDeviceTemplateAssociation
    intent: Unassign a device from a template
    question: How do I detach a device from its device template?
  - id: getDeviceTemplateDefaultModelMapping
    intent: Get a template's default model mapping
    question: What default interface mapping does a device template use for a given model?
  phrasing_ops: 29
  slug: cisco-secure-firewall-templates-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Tenant Management API from Cisco Secure Firewall — 4 operation(s) for tenant management.
  name: Cisco Secure Firewall Tenant Management API
  phrasing_intents:
  - id: getFeatureFlags
    intent: Check which feature flags are enabled
    question: Which feature flags are turned on for my tenant?
  - id: getTenantSettings
    intent: Get the tenant's current settings
    question: What settings are configured for my Security Cloud Control tenant?
  - id: modifyTenantSettings
    intent: Change tenant settings
    question: How do I turn on scheduled deployments for my tenant?
  - id: getTenants
    intent: List the tenants I belong to
    question: Which tenants is my Security Cloud Control user associated with?
  - id: getTenant
    intent: Fetch a tenant by UID
    question: How do I look up a tenant when I know its UID?
  phrasing_ops: 5
  slug: cisco-secure-firewall-tenant-management-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Terminal Zone API from Cisco Secure Firewall — 2 operation(s) for terminal zone.
  name: Cisco Secure Firewall Terminal Zone API
  phrasing_intents:
  - id: getTerminalZonesForGatewaySet
    intent: List terminal zones for a gateway set
    question: Which terminal zones are configured on a gateway set?
  - id: getGatewaySetsForTerminalZonePairs
    intent: Find gateway sets for terminal zone pairs
    question: Which gateway sets use a given terminal zone pair?
  phrasing_ops: 2
  slug: cisco-secure-firewall-terminal-zone-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Topology Tag API from Cisco Secure Firewall — 1 operation(s) for topology tag.
  name: Cisco Secure Firewall Topology Tag API
  phrasing_intents:
  - id: upsertTopologyTags
    intent: Create or update topology tags
    question: How do I tag a topology element for a policy?
  phrasing_ops: 1
  slug: cisco-secure-firewall-topology-tag-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Topology Tag Key API from Cisco Secure Firewall — 1 operation(s) for topology tag key.
  name: Cisco Secure Firewall Topology Tag Key API
  phrasing_intents:
  - id: getTopologyTagKeys
    intent: List topology tag keys
    question: What tag keys are defined in the topology?
  - id: upsertTopologyTagKeys
    intent: Create or update topology tag keys
    question: How do I add a new tag key to the topology?
  phrasing_ops: 2
  slug: cisco-secure-firewall-topology-tag-key-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Transactions API from Cisco Secure Firewall — 1 operation(s) for transactions.
  name: Cisco Secure Firewall Transactions API
  phrasing_intents:
  - id: getTransaction
    intent: Check progress of a long-running CDO transaction
    question: Has my long-running operation finished yet?
  phrasing_ops: 1
  slug: cisco-secure-firewall-transactions-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Troubleshoot API from Cisco Secure Firewall — 12 operation(s) for troubleshoot.
  name: Cisco Secure Firewall Troubleshoot API
  phrasing_intents:
  - id: getAllCPUProfiler
    intent: List CPU profiler data for a Snort3 module
    question: How do I see CPU profiling data for a Snort3 module on a device?
  - id: createCPUProfiler
    intent: Start CPU profiling on a Snort3 module
    question: How do I collect CPU profiler data for a Snort3 module?
  - id: getCPUProfiler
    intent: Get CPU profiler data for a Snort3 module
    question: How do I read the CPU profiler output for a Snort3 module?
  - id: deleteMultiplePacketTracerPCAPFiles
    intent: Delete several PCAP files from Packet Tracer
    question: How do I bulk delete PCAP files from Packet Tracer?
  - id: getAllPacketTracerPCAPFiles
    intent: List PCAP files from Packet Tracer
    question: Which PCAP files have been uploaded to Packet Tracer?
  - id: createPacketTracerPCAPFiles
    intent: Upload a PCAP file to Packet Tracer
    question: How do I upload a PCAP file so Packet Tracer can analyze it?
  - id: deletePacketTracerPCAPFiles
    intent: Delete one PCAP file from Packet Tracer
    question: How do I remove a single PCAP file from Packet Tracer?
  - id: getPacketTracerPCAPFiles
    intent: Get a PCAP file from Packet Tracer
    question: How do I download a PCAP file that Packet Tracer analyzed?
  phrasing_ops: 18
  slug: cisco-secure-firewall-troubleshoot-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Updates API from Cisco Secure Firewall — 7 operation(s) for updates.
  name: Cisco Secure Firewall Updates API
  phrasing_intents:
  - id: createCancelUpgrade
    intent: Cancel a failed upgrade
    question: How do I cancel an upgrade that failed on my FTD devices?
  - id: createRetryUpgrade
    intent: Retry a failed upgrade
    question: How do I retry a failed upgrade on my FTD devices?
  - id: createRevertUpgrade
    intent: Revert an upgrade
    question: How do I roll back an upgrade that went wrong?
  - id: getAllUpgradePackage
    intent: List upgrade packages
    question: Which firmware upgrade packages are available for my FTD devices?
  - id: getAllApplicableDevice
    intent: List devices eligible for an upgrade package
    question: Which devices can receive a particular upgrade package?
  - id: deleteUpgradePackage
    intent: Delete an upgrade package
    question: How do I delete an upgrade package I no longer need?
  - id: getUpgradePackage
    intent: Get an upgrade package
    question: What version and details does a specific upgrade package have?
  - id: createUpgrade
    intent: Upgrade or readiness-check FTD devices
    question: How do I push a firmware upgrade to my FTD devices?
  phrasing_ops: 8
  slug: cisco-secure-firewall-updates-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Usage APIs
  name: Cisco Secure Firewall Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get current AI Assistant usage
    question: How much AI Assistant usage has my product had today?
  - id: getUsageHistory
    intent: Get historical AI Assistant usage
    question: How has AI Assistant usage trended over time?
  phrasing_ops: 2
  slug: cisco-secure-firewall-usage-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The User group management API from Cisco Secure Firewall — 4 operation(s) for user group management.
  name: Cisco Secure Firewall User group management API
  phrasing_intents:
  - id: listRBACUserGroups
    intent: List RBAC user groups
    question: Which RBAC user groups exist in my enterprise?
  - id: createRBACUserGroup
    intent: Create an RBAC user group
    question: How do I create a new role-based group for my enterprise?
  - id: updateRBACUserGroup
    intent: Update an RBAC user group
    question: How do I rename an existing role-based group?
  - id: deleteRBACUserGroup
    intent: Delete an RBAC user group
    question: How do I remove a role-based group from my enterprise?
  - id: listRBACUserGroupAssignments
    intent: List RBAC group assignments for a user
    question: Which RBAC groups is a particular user assigned to?
  - id: createRBACUserGroupAssignment
    intent: Assign a user to an RBAC group
    question: How do I give a user a role-based group?
  - id: deleteRBACUserGroupAssignment
    intent: Remove a user from an RBAC group
    question: How do I take a user out of a role-based group?
  phrasing_ops: 7
  slug: cisco-secure-firewall-user-group-management-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The User Management API from Cisco Secure Firewall — 3 operation(s) for user management.
  name: Cisco Secure Firewall User Management API
  phrasing_intents:
  - id: listEnterpriseUsers
    intent: List users in an enterprise
    question: Which users belong to my enterprise?
  - id: addEnterpriseUser
    intent: Add a user to an enterprise
    question: How do I add an existing user to my enterprise?
  - id: updateEnterpriseUser
    intent: Update an enterprise user
    question: Can I change a user's name or email in my enterprise?
  - id: removeEnterpriseUser
    intent: Remove a user from an enterprise
    question: How do I remove a user from my enterprise?
  - id: enableEnterpriseUser
    intent: Re-enable an enterprise user
    question: How do I re-enable a disabled enterprise user?
  phrasing_ops: 5
  slug: cisco-secure-firewall-user-management-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Users API from Cisco Secure Firewall — 13 operation(s) for users.
  name: Cisco Secure Firewall Users API
  phrasing_intents:
  - id: getAllFMCUser
    intent: List users on the FMC domain
    question: Who are the users configured on my FMC domain?
  - id: getFMCUser
    intent: Get an FMC user
    question: What role does a particular user have on the FMC?
  - id: getToken
    intent: Get the current token's user and tenant
    question: Which user and tenant is my current token tied to?
  - id: revokeToken
    intent: Revoke the current token
    question: How do I invalidate my current Security Cloud Control token?
  - id: getUsers
    intent: List human users in the SCC Firewall Manager tenant
    question: Which human users have access to the Firewall Manager in my SCC tenant?
  - id: createUser
    intent: Create a human user in the SCC Firewall Manager tenant
    question: How do I add a human user to the Firewall Manager in my SCC tenant?
  - id: generateApiToken
    intent: Generate an API token for an API-only user
    question: How do I generate an API token for an API-only user?
  - id: revokeApiToken
    intent: Revoke an API-only user's token
    question: How do I revoke the API token of an API-only user?
  phrasing_ops: 18
  slug: cisco-secure-firewall-users-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Zone Address API from Cisco Secure Firewall — 2 operation(s) for zone address.
  name: Cisco Secure Firewall Zone Address API
  phrasing_intents:
  - id: getZonesByAddressWithTags
    intent: Find zones that contain given addresses
    question: Which zones contain a set of IP addresses I provide?
  - id: deleteAllAddressesFromZone
    intent: Remove all addresses from a zone
    question: Can I clear every address out of a zone?
  - id: getAllAddressesForZone
    intent: List all addresses in a zone
    question: What IP addresses are in a given zone?
  - id: deleteAddressesFromZone
    intent: Remove specific addresses from a zone
    question: How do I remove certain IP addresses from a zone?
  - id: addAddressesToZone
    intent: Add IP addresses to a zone
    question: How do I add IP addresses to a zone?
  phrasing_ops: 5
  slug: cisco-secure-firewall-zone-address-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Zone API from Cisco Secure Firewall — 5 operation(s) for zone.
  name: Cisco Secure Firewall Zone API
  phrasing_intents:
  - id: getDefaultParentZone
    intent: Get the default parent zone
    question: Which zone is set as the default parent zone?
  - id: createDefaultParentZone
    intent: Create a default parent zone
    question: How do I create a new default parent zone?
  - id: updateDefaultParentZone
    intent: Change the default parent zone
    question: How do I make a different zone the default parent zone?
  - id: createZones
    intent: Create zones
    question: How do I create several zones at once?
  - id: getZoneIds
    intent: List zone ids
    question: What zone ids exist in the topology?
  - id: deleteZone
    intent: Delete a zone
    question: How do I delete a zone?
  - id: getZone
    intent: Get a zone
    question: How do I look up one zone by id?
  phrasing_ops: 7
  slug: cisco-secure-firewall-zone-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Zone Path API from Cisco Secure Firewall — 5 operation(s) for zone path.
  name: Cisco Secure Firewall Zone Path API
  phrasing_intents:
  - id: getZonePathsForTerminalZonePair
    intent: Find zone paths between two zones
    question: What zone paths exist between two terminal zones?
  - id: addZonePath
    intent: Add a zone path
    question: How do I add a new zone path to the topology?
  - id: getZonePathsForGatewaySet
    intent: List zone paths for a gateway set
    question: Which zone paths use a particular gateway set?
  - id: getZonePathsForTerminalZone
    intent: List zone paths for a terminal zone
    question: What zone paths go through a given terminal zone?
  - id: getZonePathWithGatewaySets
    intent: Get a zone path with its gateway sets
    question: Can I see the device-sets a zone path uses?
  - id: deleteZonePath
    intent: Delete a zone path
    question: How do I remove a zone path from the topology?
  - id: getZonePath
    intent: Get a zone path
    question: Can I look up one zone path by id?
  phrasing_ops: 7
  slug: cisco-secure-firewall-zone-path-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Zone Tag API from Cisco Secure Firewall — 2 operation(s) for zone tag.
  name: Cisco Secure Firewall Zone Tag API
  phrasing_intents:
  - id: deleteTagFromZone
    intent: Remove one tag from a zone
    question: How do I remove a single tag from a zone?
  - id: deleteAllTagsFromZone
    intent: Remove all tags from a zone
    question: How do I clear every tag off a zone?
  - id: getAllTagsForZone
    intent: List all tags on a zone
    question: Which tags are applied to a zone?
  - id: addTagsToZone
    intent: Add tags to a zone
    question: How do I tag a zone with a key-value pair?
  phrasing_ops: 4
  slug: cisco-secure-firewall-zone-tag-api
- baseURL: https://api.int.security.cisco.com/v1/api/applications
  baseurl_source: contract
  description: The API Keys API from Cisco Secure Firewall — 2 operation(s) for api keys.
  name: Cisco Secure Firewall API Keys API
  phrasing_intents:
  - id: getApiKeys
    intent: List API keys
    question: Which API keys exist for my enterprise?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my enterprise?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: cisco-secure-firewall-api-keys-api
artifact_total: 359
common:
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: other
  href: https://artifacts.apis.io/cisco-secure-firewall/capabilities/cisco-secure-firewall-capability-edges.yml
  title: Cisco Secure Firewall Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-secure-firewall-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/authentication/cisco-secure-firewall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-secure-firewall-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/security/cisco-secure-firewall-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-secure-firewall-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/security/cisco-secure-firewall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-secure-firewall-domain-security.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/secure-firewall/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/cisco-security-cloud-control-firewall-manager/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/cisco-security-cloud-control-firewall-manager/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/cisco-security-cloud-control-firewall-manager/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/tag/cisco-secure-firewall
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: operate
  title: ''
  type: Support
  url: https://mycase.cloudapps.cisco.com/
- group: start
  title: ''
  type: SignUp
  url: https://us.manage.security.cisco.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software/end_user_license_agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: build
  title: ''
  type: Postman
  url: https://github.com/CiscoDevNet/scc-public-api-docs/blob/main/cdo/postman-collection.json
- group: other
  title: ''
  type: Ansible
  url: https://github.com/CiscoDevNet/FMCAnsible
- group: other
  title: ''
  type: Terraform
  url: https://registry.terraform.io/providers/CiscoDevNet/fmc/latest
- group: build
  href: https://artifacts.apis.io/cisco-secure-firewall/packages/cisco-secure-firewall-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-secure-firewall-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-secure-firewall/packages/cisco-secure-firewall-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-secure-firewall-packages.yml
- group: build
  title: ''
  type: Python SDK
  url: https://pypi.org/project/scc-firewall-manager-sdk/
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/well-known/cisco-secure-firewall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-secure-firewall-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/well-known/cisco-secure-firewall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-secure-firewall-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/mcp/cisco-secure-firewall-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-secure-firewall-mcp.yml
- group: build
  href: https://artifacts.apis.io/cisco-secure-firewall/mcp/cisco-secure-firewall-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-secure-firewall-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/llms/cisco-secure-firewall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-secure-firewall-llms.txt
- group: other
  href: https://artifacts.apis.io/cisco-secure-firewall/overlays/cisco-secure-firewall-cdfmc-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-secure-firewall-cdfmc-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-secure-firewall/overlays/cisco-secure-firewall-scc-firewall-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-secure-firewall-scc-firewall-manager-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/conformance/cisco-secure-firewall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-secure-firewall-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/conformance/cisco-secure-firewall-conformance.yml
  title: ''
  type: Compliance
  url: conformance/cisco-secure-firewall-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/errors/cisco-secure-firewall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-secure-firewall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/lifecycle/cisco-secure-firewall-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-secure-firewall-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.security.cisco.com/
- group: operate
  href: https://artifacts.apis.io/cisco-secure-firewall/lifecycle/cisco-secure-firewall-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cisco-secure-firewall-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/security/cisco-secure-firewall-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cisco-secure-firewall-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/security/cisco-secure-firewall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-secure-firewall-trust-center.yml
- group: start
  href: https://artifacts.apis.io/cisco-secure-firewall/sandbox/cisco-secure-firewall-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-secure-firewall-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/conventions/cisco-secure-firewall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-secure-firewall-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cisco-secure-firewall/changelog/cisco-secure-firewall-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-secure-firewall-changelog.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/data-model/cisco-secure-firewall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-secure-firewall-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/agentic-access/cisco-secure-firewall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-secure-firewall-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-secure-firewall/plans/cisco-secure-firewall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-secure-firewall-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-secure-firewall/rate-limits/cisco-secure-firewall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-secure-firewall-rate-limits.yml
created: '2026-08-19'
description: 'Cisco Secure Firewall is the product line built on the Sourcefire technology Cisco acquired in 2013 — the Firepower/Secure Firewall appliances and Threat Defense (FTD) software, the Secure Firewall Management Center (FMC), the on-box device manager (FDM), and the cloud-delivered Firewall Management Center (cdFMC) operated under Cisco Security Cloud Control. Programmatic management runs through two published REST contracts: the cdFMC API (1,311 operations across 706 paths, covering devices, policy, objects, deployment, health, licensing and analysis) and the Security Cloud Control Firewall Manager API (160 operations covering inventory, connectors, transactions, changelogs, search and remote-access VPN monitoring). Both are bearer-JWT authenticated, region-scoped across US/EU/APJ/AU/IN, and published first-party by Cisco in the CiscoDevNet scc-public-api-docs repository that backs developer.cisco.com. Automation is further supported by a Python SDK, an Ansible collection, a
  Terraform provider, Postman collections and community MCP servers.'
finops:
- has_sources: true
  method: derived
  name: Cisco Secure Firewall Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-secure-firewall-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccessGroupCreateInput
  property_count: 5
  slug: cisco-secure-firewall-access-group-create-input
- name: AccessGroupPage
  property_count: 4
  slug: cisco-secure-firewall-access-group-page
- name: AccessGroup
  property_count: 9
  slug: cisco-secure-firewall-access-group
- name: AccessGroupUpdateInput
  property_count: 4
  slug: cisco-secure-firewall-access-group-update-input
- name: AccessRuleCreateInput
  property_count: 15
  slug: cisco-secure-firewall-access-rule-create-input
- name: AccessRulePage
  property_count: 4
  slug: cisco-secure-firewall-access-rule-page
- name: AccessRule
  property_count: 24
  slug: cisco-secure-firewall-access-rule
- name: AccessRuleUpdateInput
  property_count: 14
  slug: cisco-secure-firewall-access-rule-update-input
- name: actionGetResponse
  property_count: 12
  slug: cisco-secure-firewall-action-get-response
- name: actionInvokeResponse
  property_count: 4
  slug: cisco-secure-firewall-action-invoke-response
- name: actionUpdateRequest
  property_count: 3
  slug: cisco-secure-firewall-action-update-request
- name: actionValidateResponse
  property_count: 3
  slug: cisco-secure-firewall-action-validate-response
- name: ActiveSessionListContainer
  property_count: 3
  slug: cisco-secure-firewall-active-session-list-container
- name: ActiveSession
  property_count: 32
  slug: cisco-secure-firewall-active-session
- name: AdjacentZones
  property_count: 1
  slug: cisco-secure-firewall-adjacent-zones
- name: AdjacentZonesToGatewaySets
  property_count: 1
  slug: cisco-secure-firewall-adjacent-zones-to-gateway-sets
- name: AggregateMetricsListContainer
  property_count: 3
  slug: cisco-secure-firewall-aggregate-metrics-list-container
- name: AiAssistantConversationPage
  property_count: 4
  slug: cisco-secure-firewall-ai-assistant-conversation-page
- name: AiConversation
  property_count: 5
  slug: cisco-secure-firewall-ai-conversation
- name: AiMessage
  property_count: 5
  slug: cisco-secure-firewall-ai-message
- name: AiQuestion
  property_count: 1
  slug: cisco-secure-firewall-ai-question
- name: AppGroupApi
  property_count: 5
  slug: cisco-secure-firewall-app-group-api
- name: AppGroupUserApi
  property_count: 3
  slug: cisco-secure-firewall-app-group-user-api
- name: ApplicationProtocolEnumObj
  property_count: 2
  slug: cisco-secure-firewall-application-protocol-enum-obj
- name: AsaCompatibleVersionsResponse
  property_count: 2
  slug: cisco-secure-firewall-asa-compatible-versions-response
- name: AsaCreateOrUpdateInput
  property_count: 8
  slug: cisco-secure-firewall-asa-create-or-update-input
- name: AuditConfigChangesListContainer
  property_count: 3
  slug: cisco-secure-firewall-audit-config-changes-list-container
- name: AuditLogPage
  property_count: 4
  slug: cisco-secure-firewall-audit-log-page
- name: AuditModelListContainer
  property_count: 3
  slug: cisco-secure-firewall-audit-model-list-container
- name: AuditModel
  property_count: 17
  slug: cisco-secure-firewall-audit-model
- name: BackupRecordListContainer
  property_count: 3
  slug: cisco-secure-firewall-backup-record-list-container
- name: BackupRecord
  property_count: 15
  slug: cisco-secure-firewall-backup-record
- name: BGPGeneralSettingModel
  property_count: 25
  slug: cisco-secure-firewall-bgpgeneral-setting-model
- name: CdoCliMacroPage
  property_count: 4
  slug: cisco-secure-firewall-cdo-cli-macro-page
- name: CdoCliMacro
  property_count: 6
  slug: cisco-secure-firewall-cdo-cli-macro
- name: CdoCliResultPage
  property_count: 4
  slug: cisco-secure-firewall-cdo-cli-result-page
- name: CdoCliResult
  property_count: 6
  slug: cisco-secure-firewall-cdo-cli-result
- name: CdoManagerRequest
  property_count: 6
  slug: cisco-secure-firewall-cdo-manager-request
- name: CdoRegionList
  property_count: 1
  slug: cisco-secure-firewall-cdo-region-list
- name: CdoTransaction
  property_count: 12
  slug: cisco-secure-firewall-cdo-transaction
- name: ChangeRequestCreateInput
  property_count: 2
  slug: cisco-secure-firewall-change-request-create-input
- name: ChangeRequestPage
  property_count: 4
  slug: cisco-secure-firewall-change-request-page
- name: ChangeRequest
  property_count: 3
  slug: cisco-secure-firewall-change-request
- name: ChangelogPage
  property_count: 4
  slug: cisco-secure-firewall-changelog-page
- name: Changelog
  property_count: 6
  slug: cisco-secure-firewall-changelog
- name: ChassisInterface
  property_count: 14
  slug: cisco-secure-firewall-chassis-interface
- name: ChassisSnmpSettings
  property_count: 8
  slug: cisco-secure-firewall-chassis-snmp-settings
- name: CliMacroCreateInput
  property_count: 4
  slug: cisco-secure-firewall-cli-macro-create-input
- name: ClientCredentials
  property_count: 1
  slug: cisco-secure-firewall-client-credentials
- name: CloudEvents
  property_count: 14
  slug: cisco-secure-firewall-cloud-events
- name: CloudRegion
  property_count: 9
  slug: cisco-secure-firewall-cloud-region
- name: ClusterHealthMonitorSettingsModel
  property_count: 10
  slug: cisco-secure-firewall-cluster-health-monitor-settings-model
- name: CommandResponse
  property_count: 5
  slug: cisco-secure-firewall-command-response
- name: configUserResponse
  property_count: 7
  slug: cisco-secure-firewall-config-user-response
- name: conversationListResponse
  property_count: 2
  slug: cisco-secure-firewall-conversation-list-response
- name: createConversationRequest
  property_count: 3
  slug: cisco-secure-firewall-create-conversation-request
- name: CreateIntegrationDetails
  property_count: 2
  slug: cisco-secure-firewall-create-integration-details
- name: CreateIntegrationReq
  property_count: 3
  slug: cisco-secure-firewall-create-integration-req
- name: CredentialNameRequest
  property_count: 1
  slug: cisco-secure-firewall-credential-name-request
- name: DeployableDeviceListContainer
  property_count: 3
  slug: cisco-secure-firewall-deployable-device-list-container
- name: DeploymentRequest
  property_count: 14
  slug: cisco-secure-firewall-deployment-request
- name: DeviceBackup
  property_count: 10
  slug: cisco-secure-firewall-device-backup
- name: DeviceGatewayApiRequest
  property_count: 2
  slug: cisco-secure-firewall-device-gateway-api-request
- name: DeviceGroupListContainer
  property_count: 3
  slug: cisco-secure-firewall-device-group-list-container
- name: DeviceGroup
  property_count: 8
  slug: cisco-secure-firewall-device-group
- name: DeviceLicenseListContainer
  property_count: 3
  slug: cisco-secure-firewall-device-license-list-container
- name: DeviceLicense
  property_count: 10
  slug: cisco-secure-firewall-device-license
- name: Device
  property_count: 43
  slug: cisco-secure-firewall-device
- name: Domain
  property_count: 2
  slug: cisco-secure-firewall-domain
- name: EmailReport
  property_count: 1
  slug: cisco-secure-firewall-email-report
- name: EndpointGroupApi
  property_count: 5
  slug: cisco-secure-firewall-endpoint-group-api
- name: EndpointGroupIdPageApi
  property_count: 2
  slug: cisco-secure-firewall-endpoint-group-id-page-api
- name: EndpointGroupPageApi
  property_count: 2
  slug: cisco-secure-firewall-endpoint-group-page-api
- name: EndpointGroupUserApi
  property_count: 3
  slug: cisco-secure-firewall-endpoint-group-user-api
- name: EntitlementShareRequest
  property_count: 1
  slug: cisco-secure-firewall-entitlement-share-request
- name: EtherChannelInterface
  property_count: 14
  slug: cisco-secure-firewall-ether-channel-interface
- name: ExistingAndMissingEndpointGroupsApi
  property_count: 2
  slug: cisco-secure-firewall-existing-and-missing-endpoint-groups-api
- name: ExternalIdpGroupMappingCreateResponse
  property_count: 3
  slug: cisco-secure-firewall-external-idp-group-mapping-create-response
- name: ExternalIdpGroupMappingListResponse
  property_count: 4
  slug: cisco-secure-firewall-external-idp-group-mapping-list-response
- name: ExternalStorage
  property_count: 24
  slug: cisco-secure-firewall-external-storage
- name: FetchBackupURLListContainer
  property_count: 3
  slug: cisco-secure-firewall-fetch-backup-urllist-container
- name: FmcHealthMetrics
  property_count: 12
  slug: cisco-secure-firewall-fmc-health-metrics
- name: FMCManagedChassis
  property_count: 17
  slug: cisco-secure-firewall-fmcmanaged-chassis
- name: FtdCreateOrUpdateInput
  property_count: 7
  slug: cisco-secure-firewall-ftd-create-or-update-input
- name: FtdVersionsResponse
  property_count: 2
  slug: cisco-secure-firewall-ftd-versions-response
- name: FTDClusterDeviceCommandContainer
  property_count: 7
  slug: cisco-secure-firewall-ftdcluster-device-command-container
- name: FTDClusterDeviceReadinessContainer
  property_count: 7
  slug: cisco-secure-firewall-ftdcluster-device-readiness-container
- name: FTDEtherChannelInterface
  property_count: 42
  slug: cisco-secure-firewall-ftdether-channel-interface
- name: FTDHADeviceContainerListContainer
  property_count: 3
  slug: cisco-secure-firewall-ftdhadevice-container-list-container
- name: FTDHADeviceContainer
  property_count: 27
  slug: cisco-secure-firewall-ftdhadevice-container
- name: FTDHAInterfaceMACAddressesListContainer
  property_count: 3
  slug: cisco-secure-firewall-ftdhainterface-macaddresses-list-container
- name: FTDHAInterfaceMACAddresses
  property_count: 10
  slug: cisco-secure-firewall-ftdhainterface-macaddresses
- name: FTDHAMonitoredInterfacesListContainer
  property_count: 3
  slug: cisco-secure-firewall-ftdhamonitored-interfaces-list-container
- name: FTDHAMonitoredInterfaces
  property_count: 10
  slug: cisco-secure-firewall-ftdhamonitored-interfaces
- name: FTDLoopbackInterface
  property_count: 31
  slug: cisco-secure-firewall-ftdloopback-interface
- name: FTDPhysicalInterface
  property_count: 40
  slug: cisco-secure-firewall-ftdphysical-interface
- name: FTDVNIInterface
  property_count: 40
  slug: cisco-secure-firewall-ftdvniinterface
- name: GatewaySetApi
  property_count: 6
  slug: cisco-secure-firewall-gateway-set-api
- name: GatewaySetRespPage
  property_count: 2
  slug: cisco-secure-firewall-gateway-set-resp-page
- name: GatewaySetResp
  property_count: 7
  slug: cisco-secure-firewall-gateway-set-resp
- name: GroupReferences
  property_count: 2
  slug: cisco-secure-firewall-group-references
- name: HealthAlertModelListContainer
  property_count: 3
  slug: cisco-secure-firewall-health-alert-model-list-container
- name: HealthEventModelListContainer
  property_count: 3
  slug: cisco-secure-firewall-health-event-model-list-container
- name: IdentifiedUserListContainer
  property_count: 3
  slug: cisco-secure-firewall-identified-user-list-container
- name: IdentifiedUser
  property_count: 20
  slug: cisco-secure-firewall-identified-user
- name: IDPGroupMappingInput
  property_count: 1
  slug: cisco-secure-firewall-idpgroup-mapping-input
- name: IntegrationDetails
  property_count: 5
  slug: cisco-secure-firewall-integration-details
- name: IntegrationHealth
  property_count: 2
  slug: cisco-secure-firewall-integration-health
- name: IntegrationHub
  property_count: 1
  slug: cisco-secure-firewall-integration-hub
- name: IntegrationList
  property_count: 4
  slug: cisco-secure-firewall-integration-list
- name: Integration
  property_count: 10
  slug: cisco-secure-firewall-integration
- name: JobHistory
  property_count: 10
  slug: cisco-secure-firewall-job-history
- name: JwkSet
  property_count: 1
  slug: cisco-secure-firewall-jwk-set
- name: listActionStepResponse
  property_count: 1
  slug: cisco-secure-firewall-list-action-step-response
- name: LogicalDevice
  property_count: 15
  slug: cisco-secure-firewall-logical-device
- name: messageResponseGet
  property_count: 2
  slug: cisco-secure-firewall-message-response-get
- name: Meta
  property_count: 1
  slug: cisco-secure-firewall-meta
- name: MetricsResponse
  property_count: 4
  slug: cisco-secure-firewall-metrics-response
- name: model.ClaimCodeReadRequest
  property_count: 2
  slug: cisco-secure-firewall-model-claim-code-read-request
- name: model.ClaimSubscription
  property_count: 6
  slug: cisco-secure-firewall-model-claim-subscription
- name: model.EnterpriseProductInstances
  property_count: 3
  slug: cisco-secure-firewall-model-enterprise-product-instances
- name: model.MspRevokedManagedOrgsInfo
  property_count: 1
  slug: cisco-secure-firewall-model-msp-revoked-managed-orgs-info
- name: model.OrgEntitlements
  property_count: 2
  slug: cisco-secure-firewall-model-org-entitlements
- name: model.ProductInstanceWithMetadata
  property_count: 4
  slug: cisco-secure-firewall-model-product-instance-with-metadata
- name: model.ProductInstancesAndRegionsAndServices
  property_count: 3
  slug: cisco-secure-firewall-model-product-instances-and-regions-and-services
- name: model.RegionalHierarchy
  property_count: 6
  slug: cisco-secure-firewall-model-regional-hierarchy
- name: model.RevokeAPIResponse
  property_count: 1
  slug: cisco-secure-firewall-model-revoke-apiresponse
- name: model.UpdateEntitlementResponse
  property_count: 5
  slug: cisco-secure-firewall-model-update-entitlement-response
- name: model.UpdateEntitlementsRequest
  property_count: 1
  slug: cisco-secure-firewall-model-update-entitlements-request
- name: MpmAppGroupObj
  property_count: 4
  slug: cisco-secure-firewall-mpm-app-group-obj
- name: MpmAppGroupRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-app-group-revision-diff
- name: MpmAppGroupsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-app-groups-page
- name: MpmAppObj
  property_count: 12
  slug: cisco-secure-firewall-mpm-app-obj
- name: MpmAppRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-app-revision-diff
- name: MpmAppsAndAppGroupsResult
  property_count: 2
  slug: cisco-secure-firewall-mpm-apps-and-app-groups-result
- name: MpmAppsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-apps-page
- name: MpmChangesetContentError
  property_count: 1
  slug: cisco-secure-firewall-mpm-changeset-content-error
- name: MpmChangesetContent
  property_count: 2
  slug: cisco-secure-firewall-mpm-changeset-content
- name: MpmChangesetErrorUpdate
  property_count: 2
  slug: cisco-secure-firewall-mpm-changeset-error-update
- name: MpmChangeset
  property_count: 12
  slug: cisco-secure-firewall-mpm-changeset
- name: MpmChangesetUserApi
  property_count: 2
  slug: cisco-secure-firewall-mpm-changeset-user-api
- name: MpmChangesetsPage
  property_count: 3
  slug: cisco-secure-firewall-mpm-changesets-page
- name: MpmConflict
  property_count: 1
  slug: cisco-secure-firewall-mpm-conflict
- name: MpmConflictUpdate
  property_count: 2
  slug: cisco-secure-firewall-mpm-conflict-update
- name: MpmCreateChangesetWithContentApi
  property_count: 3
  slug: cisco-secure-firewall-mpm-create-changeset-with-content-api
- name: MpmDynamicGroupMpmRulesPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-dynamic-group-mpm-rules-page
- name: MpmDynamicGroupRelations
  property_count: 2
  slug: cisco-secure-firewall-mpm-dynamic-group-relations
- name: MpmEndpointGroupObj
  property_count: 5
  slug: cisco-secure-firewall-mpm-endpoint-group-obj
- name: MpmEndpointGroupRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-endpoint-group-revision-diff
- name: MpmEndpointGroupsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-endpoint-groups-page
- name: MpmEndpointObj
  property_count: 6
  slug: cisco-secure-firewall-mpm-endpoint-obj
- name: MpmEndpointRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-endpoint-revision-diff
- name: MpmEndpointsAndEndpointGroupsResult
  property_count: 2
  slug: cisco-secure-firewall-mpm-endpoints-and-endpoint-groups-result
- name: MpmEndpointsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-endpoints-page
- name: MpmEntityRelations
  property_count: 3
  slug: cisco-secure-firewall-mpm-entity-relations
- name: MpmGatewaySetResp
  property_count: 7
  slug: cisco-secure-firewall-mpm-gateway-set-resp
- name: MpmGatewaySetsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-gateway-sets-page
- name: MpmManagerObj
  property_count: 3
  slug: cisco-secure-firewall-mpm-manager-obj
- name: MpmManagersPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-managers-page
- name: MpmMultiPolicyPushRequestApi
  property_count: 2
  slug: cisco-secure-firewall-mpm-multi-policy-push-request-api
- name: MpmPoliciesPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-policies-page
- name: MpmPolicyObj
  property_count: 7
  slug: cisco-secure-firewall-mpm-policy-obj
- name: MpmPolicyPushRequestApi
  property_count: 5
  slug: cisco-secure-firewall-mpm-policy-push-request-api
- name: MpmPolicyPushRequestsPage
  property_count: 4
  slug: cisco-secure-firewall-mpm-policy-push-requests-page
- name: MpmPolicyRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-policy-revision-diff
- name: MpmPolicyWithoutRulesObj
  property_count: 5
  slug: cisco-secure-firewall-mpm-policy-without-rules-obj
- name: MpmRevision
  property_count: 4
  slug: cisco-secure-firewall-mpm-revision
- name: MpmRuleObj
  property_count: 16
  slug: cisco-secure-firewall-mpm-rule-obj
- name: MpmRuleResp
  property_count: 2
  slug: cisco-secure-firewall-mpm-rule-resp
- name: MpmRuleSearchResults
  property_count: 7
  slug: cisco-secure-firewall-mpm-rule-search-results
- name: MpmRulesPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-rules-page
- name: MpmSearchCriteriaResp
  property_count: 1
  slug: cisco-secure-firewall-mpm-search-criteria-resp
- name: MspManagedCloudService
  property_count: 12
  slug: cisco-secure-firewall-msp-managed-cloud-service
- name: MspManagedDeviceDistinctAttributeValues
  property_count: 7
  slug: cisco-secure-firewall-msp-managed-device-distinct-attribute-values
- name: MspManagedDeviceManager
  property_count: 12
  slug: cisco-secure-firewall-msp-managed-device-manager
- name: MspManagedDevice
  property_count: 19
  slug: cisco-secure-firewall-msp-managed-device
- name: MspManagedTemplate
  property_count: 10
  slug: cisco-secure-firewall-msp-managed-template
- name: NetmapHostListContainer
  property_count: 3
  slug: cisco-secure-firewall-netmap-host-list-container
- name: NetmapHost
  property_count: 21
  slug: cisco-secure-firewall-netmap-host
- name: NetmapVuln
  property_count: 12
  slug: cisco-secure-firewall-netmap-vuln
- name: NetworkModule
  property_count: 13
  slug: cisco-secure-firewall-network-module
- name: organizationsRelationship
  property_count: 6
  slug: cisco-secure-firewall-organizations-relationship
- name: ParentChildZonePairs
  property_count: 1
  slug: cisco-secure-firewall-parent-child-zone-pairs
- name: patchConfigUserState
  property_count: 1
  slug: cisco-secure-firewall-patch-config-user-state
- name: PathMonitoredInterfaceListContainer
  property_count: 3
  slug: cisco-secure-firewall-path-monitored-interface-list-container
- name: PendingChangesRequest
  property_count: 9
  slug: cisco-secure-firewall-pending-changes-request
- name: PendingDomain
  property_count: 7
  slug: cisco-secure-firewall-pending-domain
- name: PensandoDscManagerApi
  property_count: 6
  slug: cisco-secure-firewall-pensando-dsc-manager-api
- name: PensandoDscPdtManagerApi
  property_count: 6
  slug: cisco-secure-firewall-pensando-dsc-pdt-manager-api
- name: PensandoDssManagerApi
  property_count: 5
  slug: cisco-secure-firewall-pensando-dss-manager-api
- name: pollActionExecutionStatusResponse
  property_count: 2
  slug: cisco-secure-firewall-poll-action-execution-status-response
- name: PostManagedRelationshipResponse
  property_count: 3
  slug: cisco-secure-firewall-post-managed-relationship-response
- name: postMessageRequest
  property_count: 4
  slug: cisco-secure-firewall-post-message-request
- name: postMessageResponse
  property_count: 3
  slug: cisco-secure-firewall-post-message-response
- name: postMessageSseResponse
  property_count: 3
  slug: cisco-secure-firewall-post-message-sse-response
- name: PsmPdtAddAddressResponse
  property_count: 3
  slug: cisco-secure-firewall-psm-pdt-add-address-response
- name: PsmPdtRetireZoneResponse
  property_count: 4
  slug: cisco-secure-firewall-psm-pdt-retire-zone-response
- name: quickPicks
  property_count: 1
  slug: cisco-secure-firewall-quick-picks
- name: RefreshTokenFormRequest
  property_count: 3
  slug: cisco-secure-firewall-refresh-token-form-request
- name: RefreshTokenResponse
  property_count: 2
  slug: cisco-secure-firewall-refresh-token-response
- name: RestFTDClusterDeviceContainerListContainer
  property_count: 3
  slug: cisco-secure-firewall-rest-ftdcluster-device-container-list-container
- name: RestFTDClusterDeviceContainer
  property_count: 10
  slug: cisco-secure-firewall-rest-ftdcluster-device-container
- name: RESTDiscoveryInfo
  property_count: 43
  slug: cisco-secure-firewall-restdiscovery-info
- name: RESTIncident
  property_count: 20
  slug: cisco-secure-firewall-restincident
- name: RESTIndicator
  property_count: 25
  slug: cisco-secure-firewall-restindicator
- name: RESTObservable
  property_count: 15
  slug: cisco-secure-firewall-restobservable
- name: RESTTaxiiCollection
  property_count: 43
  slug: cisco-secure-firewall-resttaxii-collection
- name: RESTTidSource
  property_count: 43
  slug: cisco-secure-firewall-resttid-source
- name: RollbackRequest
  property_count: 3
  slug: cisco-secure-firewall-rollback-request
- name: routes.PlatformBootstrapRequest
  property_count: 2
  slug: cisco-secure-firewall-routes-platform-bootstrap-request
- name: SdcCreateInput
  property_count: 1
  slug: cisco-secure-firewall-sdc-create-input
- name: SdcPage
  property_count: 4
  slug: cisco-secure-firewall-sdc-page
- name: SdcPatchInput
  property_count: 1
  slug: cisco-secure-firewall-sdc-patch-input
- name: Sdc
  property_count: 8
  slug: cisco-secure-firewall-sdc
- name: SecurexConfigRefresh
  property_count: 8
  slug: cisco-secure-firewall-securex-config-refresh
- name: SmartLicenseListContainer
  property_count: 3
  slug: cisco-secure-firewall-smart-license-list-container
- name: SmartLicense
  property_count: 10
  slug: cisco-secure-firewall-smart-license
- name: TerminateRAVPNSession
  property_count: 11
  slug: cisco-secure-firewall-terminate-ravpnsession
- name: TicketListContainer
  property_count: 3
  slug: cisco-secure-firewall-ticket-list-container
- name: TicketPreviewChangeListContainer
  property_count: 3
  slug: cisco-secure-firewall-ticket-preview-change-list-container
- name: Ticket
  property_count: 12
  slug: cisco-secure-firewall-ticket
- name: TicketValidationResultListContainer
  property_count: 3
  slug: cisco-secure-firewall-ticket-validation-result-list-container
- name: TopologyRequestResponse
  property_count: 1
  slug: cisco-secure-firewall-topology-request-response
- name: TopologyRequestsResponse
  property_count: 1
  slug: cisco-secure-firewall-topology-requests-response
- name: TunnelStatus
  property_count: 13
  slug: cisco-secure-firewall-tunnel-status
- name: UmbrellaConnection
  property_count: 12
  slug: cisco-secure-firewall-umbrella-connection
- name: UmbrellaDeploymentData
  property_count: 14
  slug: cisco-secure-firewall-umbrella-deployment-data
- name: UpdatedIDPGroupMapping
  property_count: 2
  slug: cisco-secure-firewall-updated-idpgroup-mapping
- name: UpgradeAsaDeviceInput
  property_count: 2
  slug: cisco-secure-firewall-upgrade-asa-device-input
- name: UpgradeFtdDeviceInput
  property_count: 1
  slug: cisco-secure-firewall-upgrade-ftd-device-input
- name: UpgradeFtdDevicesInput
  property_count: 2
  slug: cisco-secure-firewall-upgrade-ftd-devices-input
- name: UserActivityListContainer
  property_count: 3
  slug: cisco-secure-firewall-user-activity-list-container
- name: UserActivity
  property_count: 30
  slug: cisco-secure-firewall-user-activity
- name: UserToRole
  property_count: 4
  slug: cisco-secure-firewall-user-to-role
- name: ZtpOnboardingInput
  property_count: 7
  slug: cisco-secure-firewall-ztp-onboarding-input
jsonld:
- class_count: 120
  name: Cisco Secure Firewall Context
  property_count: 281
  slug: cisco-secure-firewall-context
layout: provider
mcp_servers:
- description: ''
  name: Cisco Secure Firewall MCP Server
  slug: cisco-secure-firewall-mcp-yml
modified: '2026-08-19'
name: Cisco Secure Firewall
nav: Providers
network: true
overview: 'Cisco Secure Firewall publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 108 APIs, including Access Groups API, Access Token API, Action API, and 105 more. Tagged areas include Security, Firewall, Network Security, Threat Defense, and Policy.


  The Cisco Secure Firewall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cisco Secure Firewall''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, engineering blog, support, and 39 more developer resources.'
plans:
- name: Cisco Secure Firewall Plans Pricing
  plan_count: 0
  slug: cisco-secure-firewall-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Cisco Secure Firewall Rate Limits
  slug: cisco-secure-firewall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Cisco Secure Firewall API Rules
  rule_count: 66
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 21
  slug: cisco-secure-firewall-rules
scopes:
- name: Cisco Secure Firewall Scopes
  scope_count: 20
  slug: cisco-secure-firewall-scopes
  summary_line: 20 scopes · clientCredentials
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 56.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.61
  coverage:
    artifact_dirs: 40
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 68.7
    developer_ergonomics: 76.2
    discoverability: 76.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 108
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cisco-secure-firewall/cisco-secure-firewall-2026-09-02T145045.png
security:
- kind: authentication
  name: Cisco Secure Firewall Authentication
  slug: cisco-secure-firewall-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cisco Secure Firewall Domain Security
  slug: cisco-secure-firewall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Secure Firewall Vulnerability Disclosure
  slug: cisco-secure-firewall-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Cisco Secure Firewall Trust Center
  slug: cisco-secure-firewall-trust-center
  summary_line: FedRAMP
skill_count: 4
skills:
- name: cisco-secure-firewall-audit-access-policy
  slug: cisco-secure-firewall-audit-access-policy
  url: https://artifacts.apis.io/cisco-secure-firewall/skills/cisco-secure-firewall-audit-access-policy.md
- name: cisco-secure-firewall-deploy-pending-changes
  slug: cisco-secure-firewall-deploy-pending-changes
  url: https://artifacts.apis.io/cisco-secure-firewall/skills/cisco-secure-firewall-deploy-pending-changes.md
- name: cisco-secure-firewall-inventory-fleet
  slug: cisco-secure-firewall-inventory-fleet
  url: https://artifacts.apis.io/cisco-secure-firewall/skills/cisco-secure-firewall-inventory-fleet.md
- name: cisco-secure-firewall-upgrade-ftd
  slug: cisco-secure-firewall-upgrade-ftd
  url: https://artifacts.apis.io/cisco-secure-firewall/skills/cisco-secure-firewall-upgrade-ftd.md
slug: cisco-secure-firewall
tags:
- Security
- Firewall
- Network Security
- Threat Defense
- Policy
- Enterprise
- Firewall Management
- Cloud Security
- Networking
- Automation
website: https://www.cisco.com/
---
