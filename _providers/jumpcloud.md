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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 400
  human_in_the_loop: 9
  name: JumpCloud Agentic Access
  operation_count: 1045
  slug: jumpcloud-agentic-access
  summary_line: 1045 operations · 400 acting · 9 human-in-the-loop
api_count: 2
apis:
- description: REST API for managing core directory resources including users, systems, system users, tags, commands, policies, and SSO applications. Uses API key authentication via the x-api-key header.
  name: JumpCloud API V1
  slug: v1-api
- description: REST API V2 for managing groups, group memberships, associations, directory insights, system insights, organizations, and modern policies. Uses API key authentication via the x-api-key header.
  name: JumpCloud API V2
  slug: v2-api
- description: API for managed systems to interact with JumpCloud on their own behalf using HTTP Signatures authentication. Used for system-initiated actions such as user provisioning and event reporting.
  name: JumpCloud System Context API
  slug: system-context-api
- baseURL: https://console.jumpcloud.com/api
  baseurl_source: declared
  description: SSO/SAML application templates available for use.
  name: JumpCloud Application Templates API
  phrasing_intents:
  - id: listApplicationTemplates
    intent: List SSO/SAML application templates
    question: What pre-built SSO and SAML application templates can I choose from?
  - id: getApplicationTemplate
    intent: Get an application template
    question: How do I view the settings of one application template?
  phrasing_ops: 2
  slug: jumpcloud-application-templates-api
- baseURL: https://console.jumpcloud.com/api
  baseurl_source: declared
  description: SSO/SAML applications configured in the organization.
  name: JumpCloud Applications API
  phrasing_intents:
  - id: listApplications
    intent: List SSO/SAML applications
    question: Which SSO and SAML applications are configured in my organization?
  - id: createApplication
    intent: Create an SSO/SAML application
    question: How do I add a new SSO app for single sign-on?
  - id: getApplication
    intent: Get an SSO/SAML application
    question: What are the settings of one SSO app?
  - id: updateApplication
    intent: Update an SSO/SAML application
    question: How do I change the settings of an existing SSO app?
  - id: deleteApplication
    intent: Delete an SSO/SAML application
    question: How do I remove an SSO app I no longer use?
  phrasing_ops: 5
  slug: jumpcloud-applications-api
- baseURL: https://console.jumpcloud.com/api
  baseurl_source: declared
  description: Execution results produced by commands run against systems.
  name: JumpCloud Command Results API
  phrasing_intents:
  - id: listCommandResults
    intent: List command execution results
    question: Which commands have run on my devices and what did they return?
  - id: getCommandResult
    intent: Retrieve one command result
    question: What did a specific command return on a device?
  - id: deleteCommandResult
    intent: Delete a command result
    question: Can I remove an old command result?
  phrasing_ops: 3
  slug: jumpcloud-command-results-api
- baseURL: https://console.jumpcloud.com/api
  baseurl_source: declared
  description: Commands that can be executed across managed systems.
  name: JumpCloud Commands API
  phrasing_intents:
  - id: listCommands
    intent: List commands
    question: Which commands are defined for my organization?
  - id: createCommand
    intent: Create a command
    question: How do I define a new command that can be run on systems?
  - id: triggerCommand
    intent: Trigger a command by its trigger name
    question: How do I run a command on my systems by its trigger name?
  phrasing_ops: 3
  slug: jumpcloud-commands-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Access Requests API from JumpCloud — 13 operation(s) for access requests.
  name: JumpCloud Access Requests API
  phrasing_intents:
  - id: WorkflowAccessRequestApi_UserApprovalRequest
    intent: Approve a user approval access request
    question: How do I approve a user approval access request through the admin portal?
  - id: WorkflowAccessRequestApi_GetAccessRequestApprovalProgressAdminPortal
    intent: Get approval progress of an access request
    question: How far along is a particular access request in its approval flow?
  - id: WorkflowAccessRequestApi_GetAllWorkflowAccessRequests
    intent: List workflow access requests
    question: What workflow access requests have been submitted?
  - id: WorkflowAccessRequestApi_CreateWorkflowAccessRequest
    intent: Request temporary access to a device
    question: How do I request temporary access to a device?
  - id: WorkflowAccessRequestApi_GetWorkflowAccessRequests
    intent: Get a workflow access request
    question: What is the status of a specific workflow access request?
  - id: WorkflowAccessRequestApi_UpdateWorkflowAccessRequests
    intent: Update a workflow access request
    question: How do I change the status of an existing workflow access request?
  - id: AccessWorkflowApi_GetAllAccessWorkFlows
    intent: List access workflows
    question: What access workflows are configured for temporary device access?
  - id: AccessWorkflowApi_CreateAccessWorkflow
    intent: Create an access workflow
    question: How do I create a new workflow for temporary device access?
  phrasing_ops: 20
  slug: jumpcloud-access-requests-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Access Risk Settings API from JumpCloud — 2 operation(s) for access risk settings.
  name: JumpCloud Access Risk Settings API
  phrasing_intents:
  - id: AccessRiskSettingsService_List
    intent: Get access risk detection settings
    question: Is access risk detection enabled for my organization?
  - id: AccessRiskSettingsService_Update
    intent: Update an access risk setting
    question: How do I add trusted IPs to the access risk detection list?
  phrasing_ops: 2
  slug: jumpcloud-access-risk-settings-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Active Directory API from JumpCloud — 14 operation(s) for active directory.
  name: JumpCloud Active Directory API
  phrasing_intents:
  - id: activedirectories_list
    intent: List Active Directory instances
    question: Which Active Directory instances are configured in my JumpCloud organization?
  - id: activedirectories_post
    intent: Create an Active Directory instance
    question: How do I add a new Active Directory instance to JumpCloud?
  - id: activedirectories_agentsList
    intent: List agents for an Active Directory instance
    question: Which agents are registered to a given Active Directory instance?
  - id: activedirectories_agentsPost
    intent: Create an agent for an Active Directory instance
    question: How do I register a new agent with an Active Directory instance?
  - id: activedirectories_agentsDelete
    intent: Delete an agent from an Active Directory instance
    question: How do I remove an agent from an Active Directory instance?
  - id: activedirectories_agentsGet
    intent: Get an agent of an Active Directory instance
    question: What are the details of one agent on an Active Directory instance?
  - id: graph_activeDirectoryAssociationsList
    intent: List associations of an Active Directory instance
    question: Which users and groups are directly associated with an Active Directory instance?
  - id: graph_activeDirectoryAssociationsPost
    intent: Manage associations of an Active Directory instance
    question: How do I add or remove a user from an Active Directory instance?
  phrasing_ops: 23
  slug: jumpcloud-active-directory-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Administrators API from JumpCloud — 3 operation(s) for administrators.
  name: JumpCloud Administrators API
  phrasing_intents:
  - id: administratorOrganizations_listByAdministrator
    intent: List an administrator's organization links
    question: Which organizations is a given administrator linked to?
  - id: administratorOrganizations_createByAdministrator
    intent: Grant an administrator access to an organization
    question: How do I give an administrator access to an organization?
  - id: administratorOrganizations_removeByAdministrator
    intent: Revoke an administrator's access to an organization
    question: How do I take an administrator's access away from an organization?
  - id: administratorOrganizations_listByOrganization
    intent: List administrators linked to an organization
    question: Which administrators have access to a given organization?
  phrasing_ops: 4
  slug: jumpcloud-administrators-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: Use the Agent Groups API to create and manage agent groups in your organization. Agent groups organize agents and provide a reusable way to assign applications to multiple agents. Add or remove agents
  name: JumpCloud Agent Groups API
  phrasing_intents:
  - id: groups_agent_list
    intent: List agent groups
    question: Which agent groups exist in my organization?
  - id: groups_agent_post
    intent: Create an agent group
    question: How do I create a new group of managed agents?
  - id: graph_agentGroupAssociationsList
    intent: List applications assigned to an agent group
    question: Which applications are assigned to a given agent group?
  - id: graph_agentGroupAssociationsPost
    intent: Add or remove applications from an agent group
    question: How do I assign an application to an agent group?
  - id: graph_agentGroupMembersList
    intent: List agents in an agent group
    question: Which agents are directly assigned to an agent group?
  - id: graph_agentGroupMembersPost
    intent: Add or remove agents from an agent group
    question: How do I add a computer to an agent group?
  - id: groups_agent_delete
    intent: Delete an agent group
    question: How do I permanently delete an agent group?
  - id: groups_agent_get
    intent: Retrieve an agent group
    question: What are the details of one agent group?
  phrasing_ops: 9
  slug: jumpcloud-agent-groups-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: Use the Agents API to register and manage AI agents in your organization. An AI agent is a non-human identity with its own owner, credentials, group memberships, resource assignments, and lifecycle. N
  name: JumpCloud Agents API
  phrasing_intents:
  - id: getApiV2Agents
    intent: List agents in the organization
    question: Which agents are registered in my organization?
  - id: postApiV2Agents
    intent: Register a new agent identity
    question: How do I register a new agent identity in my organization?
  - id: getApiV2AgentsById
    intent: Retrieve an agent
    question: What details are stored for one agent?
  - id: patchApiV2AgentsById
    intent: Update an agent
    question: Can I rename an existing agent?
  - id: deleteApiV2AgentsById
    intent: Delete an agent
    question: How do I permanently remove an agent from my organization?
  - id: postApiV2AgentsByIdSuspend
    intent: Suspend an agent
    question: How do I block an agent from accessing resources?
  - id: postApiV2AgentsByIdActivate
    intent: Activate a suspended agent
    question: Can I reactivate an agent I suspended?
  - id: getApiV2AgentsByIdCredentials
    intent: List an agent's inbound credentials
    question: Which inbound credentials does an agent have?
  phrasing_ops: 13
  slug: jumpcloud-agents-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Aggregated Policy Stats API from JumpCloud — 1 operation(s) for aggregated policy stats.
  name: JumpCloud Aggregated Policy Stats API
  phrasing_intents:
  - id: AggregatedPolicyResults_Get
    intent: Get aggregated policy stats for a system
    question: How many policies have run on a specific system, and how did each one fare?
  phrasing_ops: 1
  slug: jumpcloud-aggregated-policy-stats-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The App Catalog API from JumpCloud — 2 operation(s) for app catalog.
  name: JumpCloud App Catalog API
  phrasing_intents:
  - id: AppCatalog_ListAppCatalogItems
    intent: List the App Catalog
    question: Which software apps are available in the JumpCloud App Catalog?
  - id: AppCatalog_GetAppCatalogItem
    intent: Get an App Catalog item
    question: How do I look up one app in the App Catalog by its ID?
  phrasing_ops: 2
  slug: jumpcloud-app-catalog-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Apple MDM API from JumpCloud — 19 operation(s) for apple mdm.
  name: JumpCloud Apple MDM API
  phrasing_intents:
  - id: applemdms_list
    intent: List Apple MDM configurations
    question: What Apple MDM configurations exist in my organization?
  - id: applemdms_delete
    intent: Delete an Apple MDM configuration
    question: How do I remove Apple MDM from my organization?
  - id: applemdms_put
    intent: Set up or update Apple MDM
    question: How do I finish setting up Apple MDM by uploading the signed certificate?
  - id: applemdms_csrget
    intent: Get the Apple MDM CSR plist
    question: Where do I get the CSR plist to send to Apple for signing?
  - id: applemdms_depkeyget
    intent: Get the Apple MDM DEP public key
    question: What public key do I need to register my MDM with Apple Business Manager?
  - id: applemdms_enrollmentprofileslist
    intent: List enrollment profiles for Apple MDM
    question: Which enrollment profiles are configured for my Apple MDM?
  - id: applemdms_enrollmentprofilesget
    intent: Get an Apple MDM enrollment profile
    question: How do I download the mobileconfig enrollment profile?
  - id: applemdms_refreshdepdevices
    intent: Refresh the DEP device list
    question: How do I sync the devices I added to Apple Business Manager with JumpCloud?
  phrasing_ops: 21
  slug: jumpcloud-apple-mdm-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: Operations related to Assets
  name: JumpCloud Assets API
  phrasing_intents:
  - id: listFieldConfigurations
    intent: List asset field configurations
    question: What field configurations are available for asset data?
  - id: getFieldConfigSelectOptions
    intent: List select options for a field
    question: What values can I pick for a given asset field?
  - id: getDeviceAsset
    intent: Get a device asset
    question: How do I look up a device asset by its ID?
  - id: updateDeviceAsset
    intent: Update a device asset
    question: How do I change an existing device asset's fields?
  - id: deleteDeviceAsset
    intent: Delete a device asset
    question: How do I delete a device asset?
  - id: listDeviceAssets
    intent: List device assets
    question: Which devices are in my asset inventory?
  - id: createDeviceAsset
    intent: Create a device asset
    question: How do I add a new device to my asset inventory?
  - id: batchUpdateDeviceAssets
    intent: Update many devices with one field value
    question: How do I change the same field on several devices at once?
  phrasing_ops: 27
  slug: jumpcloud-assets-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Authentication Policies API from JumpCloud — 5 operation(s) for authentication policies.
  name: JumpCloud Authentication Policies API
  phrasing_intents:
  - id: authnpolicyanalytics_summary
    intent: Summarize Conditional Access policy evaluations
    question: How many Conditional Access policy evaluations happened in a time range?
  - id: authnpolicyanalytics_options
    intent: List filter options for policy evaluations
    question: Which filter values can I use for Conditional Access policy evaluation events?
  - id: authnpolicyanalytics_details
    intent: List detailed Conditional Access policy evaluations
    question: Which Conditional Access policy evaluations failed in a time range?
  - id: authnpolicies_list
    intent: List authentication policies
    question: What authentication policies are configured in my organization?
  - id: authnpolicies_post
    intent: Create an authentication policy
    question: How do I create a new authentication policy?
  - id: authnpolicies_get
    intent: Get an authentication policy
    question: How do I view one authentication policy's conditions and targets?
  - id: authnpolicies_delete
    intent: Delete an authentication policy
    question: How do I delete an authentication policy?
  - id: authnpolicies_patch
    intent: Update an authentication policy
    question: How do I disable an existing authentication policy?
  phrasing_ops: 8
  slug: jumpcloud-authentication-policies-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Bulk Job Requests API from JumpCloud — 7 operation(s) for bulk job requests.
  name: JumpCloud Bulk Job Requests API
  phrasing_intents:
  - id: bulk_usersUpdate
    intent: Update users in bulk
    question: How do I change department or cost center for many users at once?
  - id: bulk_usersCreate
    intent: Create users in bulk
    question: How do I import a batch of new users into JumpCloud?
  - id: bulk_userExpires
    intent: Expire users in bulk
    question: How do I expire a batch of users?
  - id: bulk_userUnlocks
    intent: Unlock users in bulk
    question: How do I unlock many locked users at once?
  - id: bulk_usersCreateResults
    intent: Get results of a bulk user job
    question: Did my bulk user import succeed?
  - id: bulk_userStatesList
    intent: List scheduled user state change jobs
    question: Which users have scheduled state changes?
  - id: bulk_userStatesCreate
    intent: Schedule a bulk user state change
    question: How do I schedule users to be suspended on a future date?
  - id: bulk_userStatesDelete
    intent: Delete a scheduled user state job
    question: How do I cancel a scheduled user suspension?
  phrasing_ops: 9
  slug: jumpcloud-bulk-job-requests-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Custom Emails API from JumpCloud — 3 operation(s) for custom emails.
  name: JumpCloud Custom Emails API
  phrasing_intents:
  - id: customEmails_create
    intent: Create a custom email template
    question: How do I create a custom email template for password reset or enrollment?
  - id: customEmails_update
    intent: Update a custom email template
    question: How do I change the subject of an existing custom email template?
  - id: customEmails_read
    intent: Get a custom email template
    question: What subject and body does a custom email template use?
  - id: customEmails_destroy
    intent: Delete a custom email template
    question: How do I delete a custom email template?
  - id: customEmails_getTemplates
    intent: List custom email templates
    question: Which custom email templates are available for my organization?
  phrasing_ops: 5
  slug: jumpcloud-custom-emails-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Directories API from JumpCloud — 1 operation(s) for directories.
  name: JumpCloud Directories API
  phrasing_intents:
  - id: directories_list
    intent: List connected directories
    question: Which LDAP and cloud directories are connected to my JumpCloud organization?
  phrasing_ops: 1
  slug: jumpcloud-directories-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Directory Insights API from JumpCloud — 5 operation(s) for directory insights.
  name: JumpCloud Directory Insights API
  phrasing_intents:
  - id: providers_directoryInsightsOrganizationsGet
    intent: List organizations for the Directory Insights org picker
    question: Which organizations can I pick from in the Directory Insights org filter?
  - id: providers_directoryInsightsEventsPost
    intent: Query converged audit events
    question: How do I pull converged audit events from Directory Insights?
  - id: providers_directoryInsightsEventsDistinctPost
    intent: Get distinct event field values
    question: What distinct values can I get for an event field in Directory Insights?
  - id: providers_directoryInsightsEventsCountPost
    intent: Count converged audit events
    question: How many converged Directory Insights events match a query?
  - id: providers_directoryInsightsEventsIntervalPost
    intent: Get event counts over time intervals
    question: How are Directory Insights events distributed over time intervals?
  phrasing_ops: 5
  slug: jumpcloud-directory-insights-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Duo API from JumpCloud — 4 operation(s) for duo.
  name: JumpCloud Duo API
  phrasing_intents:
  - id: duo_accountList
    intent: List Duo accounts
    question: Which Duo accounts exist in my organization?
  - id: duo_accountPost
    intent: Create a Duo account
    question: How do I register a Duo account for my organization?
  - id: duo_applicationList
    intent: List Duo applications for an account
    question: What Duo applications are configured for a particular Duo account?
  - id: duo_applicationPost
    intent: Create a Duo application
    question: How do I add a Duo application to my organization?
  - id: duo_applicationDelete
    intent: Delete a Duo application
    question: How do I remove a Duo application from my organization?
  - id: duo_applicationGet
    intent: Get a Duo application
    question: How do I look up one Duo application on a Duo account?
  - id: duo_applicationUpdate
    intent: Update a Duo application
    question: How do I change the API host or integration key of an existing Duo application?
  - id: duo_accountDelete
    intent: Delete a Duo account
    question: How do I remove a Duo account from my organization?
  phrasing_ops: 9
  slug: jumpcloud-duo-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Email Subscriptions API from JumpCloud — 1 operation(s) for email subscriptions.
  name: JumpCloud Email Subscriptions API
  phrasing_intents:
  - id: EmailSubscriptionsService_ListEmailSubscriptions
    intent: List my email notification preferences
    question: Which email notifications am I subscribed to?
  - id: EmailSubscriptionsService_UpdateEmailSubscriptions
    intent: Update my email notification preferences
    question: How do I stop receiving a particular email notification?
  phrasing_ops: 2
  slug: jumpcloud-email-subscriptions-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The fde API from JumpCloud — 1 operation(s) for fde.
  name: JumpCloud Fde API
  phrasing_intents:
  - id: systems_getFDEKey
    intent: Get a system's FileVault FDE key
    question: What is the FileVault recovery key saved for a Mac system?
  phrasing_ops: 1
  slug: jumpcloud-fde-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The FeatureTrials API from JumpCloud — 1 operation(s) for featuretrials.
  name: JumpCloud Feature Trials API
  phrasing_intents:
  - id: featureTrials_getFeatureTrials
    intent: Check a feature trial's usage
    question: Is a particular feature trial still active for my organization?
  phrasing_ops: 1
  slug: jumpcloud-featuretrials-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The G Suite API from JumpCloud — 14 operation(s) for g suite.
  name: JumpCloud G Suite API
  phrasing_intents:
  - id: graph_gSuiteAssociationsList
    intent: List direct associations of a G Suite instance
    question: Which users and groups are directly associated with my G Suite instance?
  - id: graph_gSuiteAssociationsPost
    intent: Add or remove direct associations on a G Suite instance
    question: How do I add a group to my G Suite instance?
  - id: translationRules_gSuiteList
    intent: List translation rules for a G Suite instance
    question: What attributes are mapped between JumpCloud and my G Suite account?
  - id: translationRules_gSuitePost
    intent: Create a translation rule for a G Suite instance
    question: How do I map a JumpCloud attribute to a G Suite attribute?
  - id: translationRules_gSuiteDelete
    intent: Delete a translation rule from a G Suite instance
    question: How do I stop mapping an attribute by deleting its translation rule?
  - id: translationRules_gSuiteGet
    intent: Get one translation rule for a G Suite instance
    question: What does a specific G Suite translation rule do?
  - id: graph_gSuiteTraverseUserGroup
    intent: List users groups bound to a G Suite instance
    question: Which user groups are provisioned to my G Suite instance?
  - id: graph_gSuiteTraverseUser
    intent: List users bound to a G Suite instance
    question: Which users are provisioned to my G Suite instance?
  phrasing_ops: 22
  slug: jumpcloud-g-suite-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The GCEP API from JumpCloud — 2 operation(s) for gcep.
  name: JumpCloud GCEP API
  phrasing_intents:
  - id: GoogleChromeEnterprisePremiumService_GetConfiguration
    intent: Get the GCEP integration configuration
    question: What GCEP integration configuration is set up for my organization?
  - id: GoogleChromeEnterprisePremiumService_SetConfiguration
    intent: Set the GCEP integration configuration
    question: How do I connect my organization to Chrome Enterprise Premium?
  - id: GoogleChromeEnterprisePremiumService_DeleteConfiguration
    intent: Delete the GCEP integration configuration
    question: How do I remove the GCEP integration configuration for my organization?
  - id: GoogleChromeEnterprisePremiumService_GetDeviceState
    intent: Check a device's GCEP trust state
    question: Is a specific device trusted by Chrome Enterprise Premium?
  phrasing_ops: 4
  slug: jumpcloud-gcep-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Google EMM API from JumpCloud — 17 operation(s) for google emm.
  name: JumpCloud Google EMM API
  phrasing_intents:
  - id: Devices_GetDevice
    intent: Get a Google EMM enrolled device
    question: What are the details of a device enrolled in Google EMM?
  - id: Devices_LockDevice
    intent: Lock a Google EMM enrolled device
    question: Can I lock a device enrolled in Google EMM remotely?
  - id: Devices_ResetPassword
    intent: Reset a Google EMM enrolled device's user password
    question: How do I reset the user password on a device enrolled in Google EMM?
  - id: Enterprises_ListEnterprises
    intent: List Google EMM enterprises
    question: Which Google EMM enterprise is my organization connected to?
  - id: Enterprises_CreateEnterprise
    intent: Create a Google EMM enterprise
    question: How do I connect my organization to a Google EMM enterprise?
  - id: Enterprises_DeleteEnterprise
    intent: Remove a Google EMM enterprise
    question: What happens to devices and apps when I remove a Google EMM enterprise?
  - id: Enterprises_PatchEnterprise
    intent: Update a Google EMM enterprise
    question: Can I stop device enrollment on a Google EMM enterprise?
  - id: SignupURLs_Create
    intent: Get a signup URL for Google EMM enrollment
    question: How do I get a signup URL to enroll my organization into Google EMM?
  phrasing_ops: 21
  slug: jumpcloud-google-emm-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Graph API from JumpCloud — 87 operation(s) for graph.
  name: JumpCloud Graph API
  slug: jumpcloud-graph-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Groups API from JumpCloud — 4 operation(s) for groups.
  name: JumpCloud Groups API
  phrasing_intents:
  - id: groups_list
    intent: List user groups
    question: Which user groups exist in my organization?
  - id: providers_userGroupsManageAssociations
    intent: Share a user group with an organization
    question: How do I share a user group with another organization?
  - id: providers_systemGroupsManageAssociations
    intent: Share a system group with an organization
    question: How do I share a system group with another organization?
  - id: providers_policyGroupsManageAssociations
    intent: Share a policy group with an organization
    question: How do I share a policy group with another organization?
  phrasing_ops: 4
  slug: jumpcloud-groups-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Identity Risk API from JumpCloud — 10 operation(s) for identity risk.
  name: JumpCloud Identity Risk API
  phrasing_intents:
  - id: RiskStatsService_GetRiskyAccessGeolocation
    intent: Show where risky logins happened
    question: Where in the world did risky logins originate?
  - id: RiskEventsService_ListRiskEvents
    intent: List identity risk events
    question: Which risky logins happened in my organization?
  - id: RiskEventsService_GetRiskEvent
    intent: Get an identity risk event
    question: What happened in a specific risk event?
  - id: RiskEventsService_ResolveRiskEvent
    intent: Resolve an identity risk event
    question: How do I mark a risky login as resolved?
  - id: RiskStatsService_GetTimeline
    intent: Chart identity risk detections over time
    question: How have identity risk detections trended day by day?
  - id: RiskStatsService_GetRiskyIdentities
    intent: List identities with the most risk
    question: Which identities have the most identity risk detections?
  - id: RiskProfileService_GetProfile
    intent: Get an identity's risk profile
    question: What is the typical behavior baseline for a user?
  - id: RiskProfileService_GetTrend
    intent: Show an identity's risk trend over time
    question: Has a user's risk score gone up or down over time?
  phrasing_ops: 10
  slug: jumpcloud-identity-risk-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Image API from JumpCloud — 1 operation(s) for image.
  name: JumpCloud Image API
  phrasing_intents:
  - id: applications_deleteLogo
    intent: Remove an application's logo image
    question: How do I remove the logo image from an application?
  phrasing_ops: 1
  slug: jumpcloud-image-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Ip Lists API from JumpCloud — 2 operation(s) for ip lists.
  name: JumpCloud Ip Lists API
  phrasing_intents:
  - id: iplists_list
    intent: List IP lists
    question: Which IP lists have I defined for my organization?
  - id: iplists_post
    intent: Create an IP list
    question: How do I create a list of IP addresses for firewall rules?
  - id: iplists_get
    intent: Get an IP list
    question: What IPs are in one of my IP lists?
  - id: iplists_patch
    intent: Update an IP list
    question: Can I rename an IP list without touching its IPs?
  - id: iplists_put
    intent: Replace an IP list
    question: How do I overwrite all the IPs in a list at once?
  - id: iplists_delete
    intent: Delete an IP list
    question: How do I remove an IP list I no longer use?
  phrasing_ops: 6
  slug: jumpcloud-ip-lists-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The LDAP Servers API from JumpCloud — 2 operation(s) for ldap servers.
  name: JumpCloud LDAP Servers API
  phrasing_intents:
  - id: ldapservers_list
    intent: List LDAP servers
    question: Which LDAP servers are configured in my organization?
  - id: ldapservers_get
    intent: Get an LDAP server
    question: What are the details of one LDAP server?
  - id: ldapservers_patch
    intent: Update LDAP server settings
    question: How do I change what happens to a user when their password expires?
  phrasing_ops: 3
  slug: jumpcloud-ldap-servers-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Logos API from JumpCloud — 1 operation(s) for logos.
  name: JumpCloud Logos API
  phrasing_intents:
  - id: logos_get
    intent: Get a logo by id
    question: How do I fetch the logo image for a given id?
  phrasing_ops: 1
  slug: jumpcloud-logos-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Managed Service Provider API from JumpCloud — 14 operation(s) for managed service provider.
  name: JumpCloud Managed Service Provider API
  phrasing_intents:
  - id: providers_providerListCase
    intent: List a provider's support cases
    question: What support tickets or feature requests does my provider have open?
  - id: organizations_casesMetadata
    intent: Get metadata for cases
    question: What fields can I filter or sort cases on?
  - id: providers_getProviders
    intent: List my providers
    question: Which providers do I have access to as an MSP?
  - id: providers_listAdministrators
    intent: List a provider's administrators
    question: Who are the administrators set up for my provider?
  - id: providers_postAdmins
    intent: Add an administrator to a provider
    question: How do I add a new admin to my provider with a role?
  - id: providers_retrieveInvoices
    intent: List a provider's invoices
    question: What invoices has my provider issued?
  - id: providers_retrieveInvoice
    intent: Download a provider's invoice
    question: How do I download a specific invoice for my provider?
  - id: policyGroupTemplates_getConfiguredPolicyTemplate
    intent: Get a configured policy template
    question: What settings does a configured policy template have?
  phrasing_ops: 18
  slug: jumpcloud-managed-service-provider-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The mdm API from JumpCloud — 21 operation(s) for mdm.
  name: JumpCloud Mdm API
  phrasing_intents:
  - id: Devices_LostMode
    intent: Put a device into Lost Mode
    question: How do I trigger Lost Mode on a stolen iPhone from the MDM?
  - id: EnrollmentProfiles_GetAdueRedirect
    intent: Get the ADUE redirect URL
    question: Where does the Account-Driven Enrollment redirect URL point to?
  - id: EnrollmentProfiles_GetAdueConfig
    intent: Get the ADUE configuration
    question: What settings does the ADUE enrollment configuration use?
  - id: DeviceManagers_ListABMDevices
    intent: List devices enrolled in Apple Business Manager
    question: Which devices are enrolled in Apple Business Manager for my device manager?
  - id: BackgroundTasks_List
    intent: List background tasks on a device
    question: What background tasks are running on a device?
  - id: EnrollmentProfiles_UpdateServiceDiscoveryURL
    intent: Set the service discovery URL for ADUE
    question: How do I point ADUE to my MDM's service discovery URL?
  - id: EnrollmentProfiles_DeleteServiceDiscoveryURL
    intent: Remove the ADUE service discovery URL
    question: Can I clear the service discovery URL so ADUE stops using it?
  - id: EnrollmentProfiles_ValidateServiceDiscoveryURL
    intent: Validate the ADUE service discovery URL
    question: Is the service discovery URL I set for ADUE reachable?
  phrasing_ops: 24
  slug: jumpcloud-mdm-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Microsoft MDM API from JumpCloud — 1 operation(s) for microsoft mdm.
  name: JumpCloud Microsoft MDM API
  phrasing_intents:
  - id: Enrollments_DownloadConfigFiles
    intent: Download Microsoft MDM configuration files
    question: Where do I get the configuration files for Microsoft Intune MDM enrollment?
  phrasing_ops: 1
  slug: jumpcloud-microsoft-mdm-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Monitoring and Alerting API from JumpCloud — 14 operation(s) for monitoring and alerting.
  name: JumpCloud Monitoring and Alerting API
  phrasing_intents:
  - id: RulesService_ListRules
    intent: List health monitoring rules
    question: Which health monitoring rules are configured for my devices?
  - id: RulesService_CreateRule
    intent: Create a health monitoring rule
    question: How do I set up monitoring for certificate expiry or device policy issues?
  - id: RulesService_GetRule
    intent: Get a health monitoring rule
    question: What does one health monitoring rule check for?
  - id: RulesService_DeleteRule
    intent: Delete a health monitoring rule
    question: How do I remove a health monitoring rule?
  - id: RulesService_UpdateRule
    intent: Update a health monitoring rule
    question: Can I change the settings of an existing health monitoring rule?
  - id: RuleTemplatesService_ListRuleTemplates
    intent: List health monitoring rule templates
    question: What rule templates are available for health monitoring?
  - id: RuleTemplatesService_GetRuleTemplate
    intent: Get a health monitoring rule template
    question: What does a particular health monitoring rule template include?
  - id: AlertsService_ListAlerts
    intent: List all alerts
    question: What alerts are currently open?
  phrasing_ops: 19
  slug: jumpcloud-monitoring-and-alerting-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Notifications Channels API from JumpCloud — 3 operation(s) for notifications channels.
  name: JumpCloud Notifications Channels API
  phrasing_intents:
  - id: NotificationsChannelsService_ListChannels
    intent: List notification channels
    question: Which notification channels are configured in JumpCloud?
  - id: NotificationsChannelsService_CreateChannel
    intent: Create a notification channel
    question: How do I create a new email notification channel?
  - id: NotificationsChannelsService_GetChannel
    intent: Get a notification channel
    question: What type and settings does a specific notification channel have?
  - id: NotificationsChannelsService_DeleteChannel
    intent: Delete a notification channel
    question: How do I remove a notification channel I no longer use?
  - id: NotificationsChannelsService_UpdateChannel
    intent: Update a notification channel
    question: Can I change the settings of an existing notification channel?
  - id: NotificationsChannelsService_DeleteSlackChannel
    intent: Delete a Slack notification channel
    question: How do I disconnect a Slack team from JumpCloud notifications?
  phrasing_ops: 6
  slug: jumpcloud-notifications-channels-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Object Storage API from JumpCloud — 2 operation(s) for object storage.
  name: JumpCloud Object Storage API
  phrasing_intents:
  - id: ObjectStorage_ListObjectStorageItemsPublic
    intent: List items stored in object storage
    question: Which files are currently stored in my organization's object storage?
  - id: ObjectStorage_GetStatus
    intent: Check object storage status
    question: Is object storage currently available for my organization?
  phrasing_ops: 2
  slug: jumpcloud-object-storage-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Office 365 API from JumpCloud — 9 operation(s) for office 365.
  name: JumpCloud Office 365 API
  phrasing_intents:
  - id: office365s_get
    intent: Get an Office 365 integration instance
    question: How do I look up the settings of one Office 365 integration?
  - id: office365s_patch
    intent: Update an Office 365 integration instance
    question: Can I change the user lockout action on an Office 365 integration?
  - id: translationRules_office365List
    intent: List Office 365 attribute translation rules
    question: Which attributes does JumpCloud map to Microsoft Graph attributes for my Office 365 instance?
  - id: translationRules_office365Post
    intent: Create an Office 365 attribute translation rule
    question: How do I map a JumpCloud attribute to a Microsoft Graph attribute for Office 365?
  - id: translationRules_office365Delete
    intent: Delete an Office 365 translation rule
    question: How do I remove an attribute mapping from my Office 365 integration?
  - id: translationRules_office365Get
    intent: Get one Office 365 translation rule
    question: How do I see the details of a single Office 365 translation rule?
  - id: office365s_listImportUsers
    intent: List Office 365 users available for import
    question: Which users in my Office 365 tenant can I import into JumpCloud?
  - id: Domains_List
    intent: List domains configured for an Office 365 instance
    question: What domains are configured on my Office 365 integration?
  phrasing_ops: 13
  slug: jumpcloud-office-365-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Organization Feature Settings API from JumpCloud — 2 operation(s) for organization feature settings.
  name: JumpCloud Organization Feature Settings API
  phrasing_intents:
  - id: OrganizationFeatureSettingsService_List
    intent: List organization feature settings
    question: Which organization features are enabled and what are their settings?
  - id: OrganizationFeatureSettingsService_Update
    intent: Update an organization feature setting
    question: How do I turn on a feature for the whole organization?
  phrasing_ops: 2
  slug: jumpcloud-organization-feature-settings-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Organizations API from JumpCloud — 1 operation(s) for organizations.
  name: JumpCloud Organizations API
  phrasing_intents:
  - id: organizations_orgListCases
    intent: List support and feature requests
    question: What support tickets or feature requests does my organization have?
  phrasing_ops: 1
  slug: jumpcloud-organizations-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Password Manager API from JumpCloud — 32 operation(s) for password manager.
  name: JumpCloud Password Manager API
  phrasing_intents:
  - id: CompanyService_DeleteCompany
    intent: Deactivate Password Manager
    question: How do I turn off Password Manager for my tenant?
  - id: OverviewService_GetAppVersionsList
    intent: List Password Manager app versions
    question: Which versions of the Password Manager app are in use?
  - id: ItemMetadataService_GetMetadata
    intent: List Password Manager items
    question: What items are stored in Password Manager?
  - id: OverviewService_MainOverview
    intent: Get Password Manager overview stats
    question: What are the overall stats for Password Manager?
  - id: SharedFolderService_GetSharedFolders
    intent: List shared folders
    question: Which shared folders exist in Password Manager?
  - id: SharedFolderService_CreateSharedFolder
    intent: Create a shared folder
    question: How do I create a shared folder for my team?
  - id: SharedFolderService_BatchDeleteSharedFolders
    intent: Delete shared folders
    question: How do I delete several shared folders at once?
  - id: SharedFolderService_GetSharedFolder
    intent: Get a shared folder's details
    question: What are the details of one shared folder?
  phrasing_ops: 40
  slug: jumpcloud-password-manager-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Password Policy API from JumpCloud — 6 operation(s) for password policy.
  name: JumpCloud Password Policy API
  phrasing_intents:
  - id: Policy_Insert
    intent: Create a password policy
    question: How do I set a new password policy for my organization?
  - id: Policy_BatchDelete
    intent: Delete several password policies
    question: How do I remove multiple password policies at once?
  - id: Policy_GetByID
    intent: Get a password policy by ID
    question: What does a specific password policy contain?
  - id: Policy_Update
    intent: Update a password policy
    question: How do I change an existing password policy?
  - id: Policy_Delete
    intent: Delete a password policy
    question: How do I remove one password policy?
  - id: Policy_UpdatePolicyPrecedence
    intent: Set the order of password policies
    question: How do I make one password policy take precedence over others?
  - id: Policy_Get
    intent: Get the password policy a user falls under
    question: Which password policy applies to a particular user?
  - id: Policy_GetByUserGroup
    intent: Get the password policy for a user group
    question: What password policy is applied to a given user group?
  phrasing_ops: 10
  slug: jumpcloud-password-policy-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Password Vault API from JumpCloud — 59 operation(s) for password vault.
  name: JumpCloud Password Vault API
  phrasing_intents:
  - id: CredentialsService_List
    intent: List password vault credentials
    question: Which passwords are stored in the password vault?
  - id: CredentialsService_Upsert
    intent: Create or update a vault credential
    question: How do I add a new password to the vault?
  - id: CredentialsService_Get
    intent: Get a vault credential
    question: What are the details of one vault credential?
  - id: CredentialsService_Delete
    intent: Delete a vault credential
    question: How do I remove a password from the vault?
  - id: CredentialsService_GetActivities
    intent: List a credential's activity
    question: Who accessed a credential and when?
  - id: CredentialsService_TakeoverByAdmin
    intent: Admin takeover of a credential session
    question: How can an admin take over a user's vault session?
  - id: CredentialsService_Duplicate
    intent: Duplicate a vault credential
    question: How do I copy a credential to a new name?
  - id: CredentialsService_GetHistory
    intent: List a credential's history
    question: What changes have been made to a credential over time?
  phrasing_ops: 69
  slug: jumpcloud-password-vault-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Policies API from JumpCloud — 8 operation(s) for policies.
  name: JumpCloud Policies API
  phrasing_intents:
  - id: policies_list
    intent: List all policies
    question: Which policies are configured in my organization?
  - id: policies_post
    intent: Create a policy from a template
    question: How do I create a new policy from a template?
  - id: policies_delete
    intent: Delete a policy
    question: How do I delete a policy?
  - id: policies_get
    intent: Get a policy
    question: What template and values does a specific policy use?
  - id: policies_put
    intent: Update a policy's values
    question: How do I change the values on an existing policy?
  - id: policyresults_list
    intent: List all results of a policy
    question: What is the history of a policy's results?
  - id: policystatuses_policiesList
    intent: Get the latest results of a policy
    question: What is the most recent result of a policy?
  - id: policyresults_org_list
    intent: List all policy results in the org
    question: Which policies have run across my whole organization?
  phrasing_ops: 11
  slug: jumpcloud-policies-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Policy Groups API from JumpCloud — 2 operation(s) for policy groups.
  name: JumpCloud Policy Groups API
  phrasing_intents:
  - id: groups_policy_list
    intent: List policy groups
    question: Which policy groups exist in my organization?
  - id: groups_policy_post
    intent: Create a policy group
    question: How do I create a new policy group?
  - id: groups_policy_delete
    intent: Delete a policy group
    question: How do I delete a policy group?
  - id: groups_policy_get
    intent: View a policy group
    question: What are the details of one policy group?
  - id: groups_policy_put
    intent: Rename a policy group
    question: How do I rename an existing policy group?
  phrasing_ops: 5
  slug: jumpcloud-policy-groups-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Privileged Access API from JumpCloud — 21 operation(s) for privileged access.
  name: JumpCloud Privileged Access API
  phrasing_intents:
  - id: PrivilegedAccessService_Activate
    intent: Activate privileged access for the tenant
    question: How do I turn on privileged access for my tenant?
  - id: PrivilegedAccessService_GetPasswordVaultStatus
    intent: Check the password vault status
    question: Is the password vault activated for my organization?
  - id: credentialImports_extractExcelColumns
    intent: Extract column headers from a credential import Excel file
    question: What column headers does my credential import Excel file need?
  - id: credentialImports_importCustomExcel
    intent: Import credentials from a custom-mapped Excel file
    question: How do I import credentials from an Excel file with my own column mapping?
  - id: credentialImports_importExcel
    intent: Import credentials from the standard Excel template
    question: How do I import credentials from the standard Excel template?
  - id: TagsService_ListPrivilegedAccessTags
    intent: List privileged access tags
    question: Which tags are used on privileged access resources?
  - id: UsersService_GetSelfUser
    intent: Get the current privileged access user
    question: Who am I logged in as in privileged access?
  - id: GroupsService_ListPrivilegedAccessAssignableResources
    intent: List resources assignable to a privileged access group
    question: Which resources can I assign to a privileged access group?
  phrasing_ops: 26
  slug: jumpcloud-privileged-access-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Providers API from JumpCloud — 39 operation(s) for providers.
  name: JumpCloud Providers API
  phrasing_intents:
  - id: providerApplications_editAssociations
    intent: Associate a SSO application with an organization
    question: How do I connect a SSO application to an organization?
  - id: providers_removeAdministrator
    intent: Remove an administrator from a provider
    question: How do I take away a provider administrator's access?
  - id: providers_retrieveIntegrations
    intent: List integrations configured on a provider
    question: Which integrations are set up on my provider?
  - id: connectwise_createConfiguration
    intent: Create a ConnectWise integration
    question: How do I connect JumpCloud to ConnectWise?
  - id: mtpIntegration_retrieveSyncErrors
    intent: Get recent sync errors for an integration
    question: Why is my integration failing to sync?
  - id: connectwise_getConfiguration
    intent: Get a ConnectWise integration's configuration
    question: What URL and company does a ConnectWise integration use?
  - id: connectwise_deleteConfiguration
    intent: Delete a ConnectWise integration
    question: How do I disconnect ConnectWise from JumpCloud?
  - id: connectwise_updateConfiguration
    intent: Update a ConnectWise integration's configuration
    question: Can I change the URL or company on an existing ConnectWise integration?
  phrasing_ops: 51
  slug: jumpcloud-providers-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Push Verification API from JumpCloud — 2 operation(s) for push verification.
  name: JumpCloud Push Verification API
  phrasing_intents:
  - id: PushVerifications_Get
    intent: Check a push verification status
    question: Has the user responded to a push verification I sent?
  - id: PushVerifications_Start
    intent: Send a push verification to a user
    question: How do I send a push verification to a user's device?
  phrasing_ops: 2
  slug: jumpcloud-push-verification-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Reports API from JumpCloud — 15 operation(s) for reports.
  name: JumpCloud Reports API
  phrasing_intents:
  - id: Reports_ListReportViews
    intent: List custom reports
    question: Which custom reports have I saved in JumpCloud?
  - id: Reports_CreateReportView
    intent: Create a custom report
    question: How do I save a custom report?
  - id: Reports_GetReportView
    intent: Get a custom report
    question: What does one of my custom reports contain?
  - id: Reports_UpdateReportView
    intent: Update a custom report
    question: Can I edit a custom report I already saved?
  - id: Reports_DeleteReportView
    intent: Delete a custom report
    question: How do I delete a custom report?
  - id: Reports_ListReportTemplates
    intent: List JumpCloud reports
    question: What built-in JumpCloud reports are available?
  - id: Reports_GetReportTemplate
    intent: Get a JumpCloud report template
    question: What does one built-in JumpCloud report template look like?
  - id: Reports_ExportReport
    intent: Export a report
    question: How do I export a report to a file?
  phrasing_ops: 25
  slug: jumpcloud-reports-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Roles API from JumpCloud — 2 operation(s) for roles.
  name: JumpCloud Roles API
  phrasing_intents:
  - id: roles_list
    intent: List custom roles
    question: Which custom roles are defined in my organization?
  - id: roles_create
    intent: Create a custom role
    question: How do I create a role with specific permissions?
  - id: roles_get
    intent: Get a role
    question: What scopes does a particular role have?
  - id: roles_update
    intent: Update a role's scopes
    question: Can I change the permissions on an existing role?
  - id: roles_delete
    intent: Delete a role
    question: How do I delete a custom role?
  phrasing_ops: 5
  slug: jumpcloud-roles-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: Operations related to SaaS App Management
  name: JumpCloud SaaS App Management API
  phrasing_intents:
  - id: listCatalogApplications
    intent: List SaaS applications in the catalog
    question: Which SaaS applications are in the JumpCloud application catalog?
  - id: getCatalogApplication
    intent: Get one catalog application
    question: What are the details of a specific catalog application?
  - id: listApplications
    intent: List SaaS applications in my organization
    question: Which SaaS applications have I added to my organization?
  - id: createApplication
    intent: Add a SaaS application to my organization
    question: How do I add a new SaaS app to my organization?
  - id: getApplication
    intent: Get one SaaS application
    question: What status is a particular SaaS application in?
  - id: updateApplication
    intent: Update a SaaS application
    question: How do I change the status of an app I already added?
  - id: deleteApplication
    intent: Delete a SaaS application
    question: How do I remove a SaaS app from my organization?
  - id: getApplicationUsage
    intent: Get SaaS app usage over a period
    question: How many users have used a SaaS app over the last 30 days?
  phrasing_ops: 13
  slug: jumpcloud-saas-app-management-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Samba Domains API from JumpCloud — 2 operation(s) for samba domains.
  name: JumpCloud Samba Domains API
  phrasing_intents:
  - id: ldapservers_sambaDomainsList
    intent: List Samba domains on an LDAP server
    question: Which Samba domains are configured on my LDAP server?
  - id: ldapservers_sambaDomainsPost
    intent: Create a Samba domain on an LDAP server
    question: How do I add a Samba domain to an LDAP server?
  - id: ldapservers_sambaDomainsDelete
    intent: Delete a Samba domain from an LDAP server
    question: How do I remove a Samba domain from an LDAP server?
  - id: ldapservers_sambaDomainsGet
    intent: Get a Samba domain on an LDAP server
    question: What SID and workgroup name does one Samba domain on my LDAP server have?
  - id: ldapservers_sambaDomainsPut
    intent: Update a Samba domain on an LDAP server
    question: Can I change the workgroup name of a Samba domain on an LDAP server?
  phrasing_ops: 5
  slug: jumpcloud-samba-domains-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Sample Data API from JumpCloud — 1 operation(s) for sample data.
  name: JumpCloud Sample Data API
  phrasing_intents:
  - id: sampleData_post
    intent: Create sample data for a trial org
    question: How do I seed a trial organization with sample users and groups?
  phrasing_ops: 1
  slug: jumpcloud-sample-data-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Saved Views API from JumpCloud — 3 operation(s) for saved views.
  name: JumpCloud Saved Views API
  phrasing_intents:
  - id: SavedViewsService_List
    intent: List shared saved views
    question: Which saved views has my organization stored?
  - id: SavedViewsService_Create
    intent: Create a saved view for a source
    question: How do I create a saved view tied to a specific source?
  - id: SavedViewsService_Delete
    intent: Delete a saved view
    question: How do I remove a saved view?
  - id: SavedViewsService_Update
    intent: Update a saved view
    question: Can I rename or reconfigure an existing saved view?
  - id: SavedViews_List
    intent: List saved views for a user
    question: Which saved views does a particular user have?
  - id: SavedViews_Create
    intent: Create a saved view
    question: How do I save a filtered list of systems as a view?
  phrasing_ops: 6
  slug: jumpcloud-saved-views-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The SCIM Import API from JumpCloud — 1 operation(s) for scim import.
  name: JumpCloud SCIM Import API
  phrasing_intents:
  - id: import_users
    intent: List users to import into an application
    question: Which users are waiting to be imported into my JumpCloud application?
  phrasing_ops: 1
  slug: jumpcloud-scim-import-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Scope Groups API from JumpCloud — 1 operation(s) for scope groups.
  name: JumpCloud Scope Groups API
  phrasing_intents:
  - id: scopegroups_list
    intent: List scope groups for custom roles
    question: What scope groups exist for custom role creation?
  phrasing_ops: 1
  slug: jumpcloud-scope-groups-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Service Accounts API from JumpCloud — 4 operation(s) for service accounts.
  name: JumpCloud Service Accounts API
  phrasing_intents:
  - id: ServiceAccounts_ListServiceAccounts
    intent: List service accounts
    question: Which service accounts are set up in my organization?
  - id: ServiceAccounts_CreateServiceAccount
    intent: Create a service account
    question: How do I create a service account for an app to authenticate?
  - id: ServiceAccounts_GetServiceAccount
    intent: Get a service account
    question: What role and expiry does a service account have?
  - id: ServiceAccounts_DeleteServiceAccount
    intent: Delete a service account
    question: How do I remove a service account I no longer use?
  - id: ServiceAccounts_CreateServiceAccountAuthConfig
    intent: Add an auth config to a service account
    question: How do I set up a password or key for a service account?
  - id: ServiceAccounts_DeleteServiceAccountAuthConfig
    intent: Remove an auth config from a service account
    question: How do I revoke one credential from a service account?
  phrasing_ops: 6
  slug: jumpcloud-service-accounts-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Slack Notifications API from JumpCloud — 1 operation(s) for slack notifications.
  name: JumpCloud Slack Notifications API
  phrasing_intents:
  - id: NotificationsChannelsService_TestSlack
    intent: Test a Slack notification
    question: How do I check that a Slack notification is working?
  phrasing_ops: 1
  slug: jumpcloud-slack-notifications-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Software Apps API from JumpCloud — 6 operation(s) for software apps.
  name: JumpCloud Software Apps API
  phrasing_intents:
  - id: softwareApps_list
    intent: List software apps JumpCloud manages
    question: Which software applications are configured for management on my systems?
  - id: softwareApps_post
    intent: Create a managed software app
    question: How do I add a new software application for JumpCloud to manage?
  - id: softwareApps_delete
    intent: Delete a software app
    question: How do I stop JumpCloud from managing a software application?
  - id: softwareApps_update
    intent: Update a software app's configuration
    question: How do I change the display name of a software app?
  - id: softwareApps_get
    intent: Get a software app's configuration
    question: What settings are configured on a particular software app?
  - id: softwareApps_prepareStoredPackageUpload
    intent: Prepare a stored package version upload
    question: How do I upload a new version of a software package?
  - id: softwareApps_reclaimLicenses
    intent: Reclaim licenses from deleted devices
    question: How do I recover licenses for software apps on devices that were deleted?
  - id: softwareApps_retryInstallation
    intent: Retry installing a software app on systems
    question: How do I retry installing an Apple VPP app on specific systems?
  phrasing_ops: 9
  slug: jumpcloud-software-apps-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Subscriptions API from JumpCloud — 1 operation(s) for subscriptions.
  name: JumpCloud Subscriptions API
  phrasing_intents:
  - id: subscriptions_get
    intent: List pricing & packaging subscriptions
    question: Which pricing and packaging subscriptions does my account have?
  phrasing_ops: 1
  slug: jumpcloud-subscriptions-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The System Groups API from JumpCloud — 3 operation(s) for system groups.
  name: JumpCloud System Groups API
  phrasing_intents:
  - id: groups_system_list
    intent: List system groups
    question: Which system groups exist in my JumpCloud organization?
  - id: groups_system_post
    intent: Create a system group
    question: How do I create a new system group for my servers?
  - id: groups_system_delete
    intent: Delete a system group
    question: How do I delete a system group?
  - id: groups_system_get
    intent: View a system group
    question: What are the details of one system group?
  - id: groups_system_put
    intent: Update a system group
    question: How do I rename an existing system group?
  - id: groups_system_suggestions_get
    intent: List membership suggestions for a system group
    question: Which devices are suggested for a dynamic system group?
  - id: groups_system_suggestions_post
    intent: Apply membership suggestions to a system group
    question: How do I accept suggested members into a system group?
  phrasing_ops: 7
  slug: jumpcloud-system-groups-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The System Insights API from JumpCloud — 60 operation(s) for system insights.
  name: JumpCloud System Insights API
  phrasing_intents:
  - id: systeminsights_list_alf
    intent: List ALF records for a device
    question: Which Apple FileVault records exist for a Mac device?
  - id: systeminsights_list_alf_exceptions
    intent: List ALF exceptions for a device
    question: What are the exceptions to the Apple FileVault rules on a device?
  - id: systeminsights_list_alf_explicit_auths
    intent: List ALF explicit authentications for a device
    question: Which processes on a device have explicit ALF rules?
  - id: systeminsights_list_appcompat_shims
    intent: List application compatibility shims
    question: Which application compatibility shims are enabled on a device?
  - id: systeminsights_list_apps
    intent: List apps on a macOS device
    question: What apps are installed on a macOS device?
  - id: systeminsights_list_authorized_keys
    intent: List SSH authorized keys on a device
    question: Which SSH keys are authorized on a device?
  - id: systeminsights_list_battery
    intent: Get battery info for a device
    question: What is the battery health of a device?
  - id: systeminsights_list_bitlocker_info
    intent: Get BitLocker info for a Windows device
    question: Is BitLocker enabled on a Windows device?
  phrasing_ops: 60
  slug: jumpcloud-system-insights-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Systems API from JumpCloud — 4 operation(s) for systems.
  name: JumpCloud Systems API
  phrasing_intents:
  - id: systems_ListSoftwareAppsWithStatuses
    intent: List software application statuses for a system
    question: Which software applications are installed and how are they doing on a particular system?
  - id: AccessRequestApi_CreateAccessRequest
    intent: Request access to an application
    question: How do I request access to an application for a user?
  - id: AccessRequestApi_GetAccessRequest
    intent: Get an access request
    question: What are the details of a specific access request?
  - id: AccessRequestApi_UpdateAccessRequest
    intent: Update an access request
    question: Can I extend the expiry of an existing access request?
  - id: AccessRequestApi_RevokeAccessRequest
    intent: Revoke an access request
    question: How do I cancel an access request before it is granted?
  phrasing_ops: 5
  slug: jumpcloud-systems-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Systems Organization Settings API from JumpCloud — 4 operation(s) for systems organization settings.
  name: JumpCloud Systems Organization Settings API
  phrasing_intents:
  - id: SystemsOrgSettings_GetSignInWithJumpCloudSettings
    intent: Get Sign In with JumpCloud settings
    question: Is Sign In with JumpCloud enabled for my organization?
  - id: SystemsOrgSettings_SetSignInWithJumpCloudSettings
    intent: Set Sign In with JumpCloud settings
    question: How do I turn on Sign In with JumpCloud for Windows devices?
  - id: SystemsOrgSettings_GetDefaultPasswordSyncSettings
    intent: Get default password sync settings
    question: Is default password sync turned on for my organization?
  - id: SystemsOrgSettings_SetDefaultPasswordSyncSettings
    intent: Set default password sync settings
    question: How do I enable default password sync for all devices?
  - id: SystemsOrgSettings_GetSsaoDevicesSettings
    intent: Get SSAO device settings
    question: Are server-side app orchestration (SSAO) settings enabled for my organization?
  - id: SystemsOrgSettings_SetSsaoDevicesSettings
    intent: Set SSAO device settings
    question: How do I enable SSAO for Windows devices?
  - id: SystemsOrgSettings_GetAzureAdUserManagementSettings
    intent: Get Azure AD user management setting
    question: Is Azure AD user management enabled for my organization?
  - id: SystemsOrgSettings_SetAzureAdUserManagementSettings
    intent: Enable Azure AD user management
    question: How do I turn on Azure AD user management for my organization?
  phrasing_ops: 8
  slug: jumpcloud-systems-organization-settings-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The User Groups API from JumpCloud — 3 operation(s) for user groups.
  name: JumpCloud User Groups API
  phrasing_intents:
  - id: groups_user_list
    intent: List user groups
    question: Which user groups exist in my JumpCloud organization?
  - id: groups_user_post
    intent: Create a user group
    question: How do I create a static user group for a team?
  - id: groups_user_suggestions_get
    intent: List membership suggestions for a group
    question: Who is suggested as a member of a user group?
  - id: groups_user_suggestions_post
    intent: Apply membership suggestions to a group
    question: How do I add the suggested users to a user group?
  - id: groups_user_delete
    intent: Delete a user group
    question: How do I delete a user group?
  - id: groups_user_get
    intent: View a user group
    question: What are the details of one user group?
  - id: groups_user_put
    intent: Update a user group
    question: How do I rename an existing user group?
  phrasing_ops: 7
  slug: jumpcloud-user-groups-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Users API from JumpCloud — 2 operation(s) for users.
  name: JumpCloud Users API
  phrasing_intents:
  - id: pushEndpoints_list
    intent: List a user's push endpoints
    question: Which push endpoints are registered for a user?
  - id: pushEndpoints_get
    intent: Get one push endpoint for a user
    question: How do I look up a single push endpoint on a user?
  - id: pushEndpoints_delete
    intent: Remove a push endpoint from a user
    question: How do I revoke a user's push endpoint?
  - id: pushEndpoints_patch
    intent: Update a user's push endpoint
    question: Can I rename a push endpoint a user has enrolled?
  phrasing_ops: 4
  slug: jumpcloud-users-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Webhook Notifications API from JumpCloud — 1 operation(s) for webhook notifications.
  name: JumpCloud Webhook Notifications API
  phrasing_intents:
  - id: NotificationsChannelsService_TestWebhook
    intent: Test a webhook before saving
    question: How do I check that a webhook URL will receive events before I save it?
  phrasing_ops: 1
  slug: jumpcloud-webhook-notifications-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Webhook Notifications Channels API from JumpCloud — 1 operation(s) for webhook notifications channels.
  name: JumpCloud Webhook Notifications Channels API
  phrasing_intents:
  - id: NotificationsChannelsService_ListWebhookChannels
    intent: List webhook notification channels
    question: Which webhook notification channels have I set up?
  phrasing_ops: 1
  slug: jumpcloud-webhook-notifications-channels-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Workday Import API from JumpCloud — 6 operation(s) for workday import.
  name: JumpCloud Workday Import API
  phrasing_intents:
  - id: workdays_list
    intent: List Workday import instances
    question: Which Workday import instances are configured in my JumpCloud organization?
  - id: workdays_post
    intent: Create a Workday import instance
    question: How do I set up a new Workday import instance?
  - id: workdays_get
    intent: Get a Workday import instance
    question: What are the details of one Workday import instance?
  - id: workdays_put
    intent: Update a Workday import instance
    question: Can I change the name or custom report URL of a Workday import instance?
  - id: workdays_importresults
    intent: List results of a Workday import job
    question: What did a specific Workday import job bring into JumpCloud?
  - id: workdays_deauthorize
    intent: Deauthorize a Workday import instance
    question: How do I remove the credentials from a Workday import instance?
  - id: workdays_authorize
    intent: Authorize a Workday import instance
    question: How do I authorize a Workday import instance with Basic Auth?
  - id: workdays_import
    intent: Run a Workday import job
    question: How do I start a Workday import job?
  phrasing_ops: 9
  slug: jumpcloud-workday-import-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: Operations related to public workflows
  name: JumpCloud Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List workflows
    question: What workflows are available in my JumpCloud tenant?
  - id: createWorkflow
    intent: Create a workflow from a DSL
    question: How do I create a new workflow from a JSON definition?
  - id: getWorkflow
    intent: Get a workflow
    question: How do I see the DSL of one workflow?
  - id: updateWorkflow
    intent: Update a workflow's DSL
    question: Can I change the JSON definition of an existing workflow?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow I no longer need?
  - id: triggerWorkflow
    intent: Manually run a workflow
    question: Can I trigger a workflow on demand instead of waiting for its trigger?
  - id: listWorkflowRuns
    intent: List workflow runs
    question: Which runs of a workflow have completed?
  - id: getWorkflowRun
    intent: Get a workflow run
    question: How do I see the output of a specific workflow run?
  phrasing_ops: 10
  slug: jumpcloud-workflows-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: Create and manage access certification campaigns, review user access, remediate revoked access, and download compliance audit reports.
  name: JumpCloud Access Certification API
  slug: jumpcloud-access-certification-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Durt API from JumpCloud, for durt.
  name: JumpCloud Durt API
  slug: jumpcloud-durt-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The G Suite Import API from JumpCloud, for g suite import.
  name: JumpCloud G Suite Import API
  phrasing_intents:
  - id: gsuites_listImportUsers
    intent: List G Suite users available for import
    question: Which users in my G Suite account are waiting to be imported into JumpCloud?
  - id: gsuites_listImportJumpcloudUsers
    intent: List G Suite users translated for import
    question: How do I see the G Suite users JumpCloud would create when importing?
  phrasing_ops: 2
  slug: jumpcloud-g-suite-import-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Go API from JumpCloud, for go.
  name: JumpCloud Go API
  slug: jumpcloud-go-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Identity Providers API from JumpCloud, for identity providers.
  name: JumpCloud Identity Providers API
  phrasing_intents:
  - id: graph_idpRoutingPolicyAssociationsList
    intent: List direct associations of a routing policy
    question: Which user groups are directly attached to an identity provider routing policy?
  - id: graph_idpRoutingPolicyAssociationsPost
    intent: Add or remove direct associations on an IDP routing policy
    question: How do I add users to an identity provider routing policy?
  - id: graph_idpRoutingPolicyTraverseUserGroup
    intent: List user groups bound to an IDP routing policy
    question: Which user groups are bound to an identity provider routing policy, directly or indirectly?
  - id: graph_idpRoutingPolicyTraverseUser
    intent: Find users bound to an IDP routing policy through the graph
    question: How do I find every user that would be affected by an identity provider routing policy, no matter how indirectly?
  phrasing_ops: 4
  slug: jumpcloud-identity-providers-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Office 365 Import API from JumpCloud, for office 365 import.
  name: JumpCloud Office 365 Import API
  phrasing_intents:
  - id: office365s_listImportUsers
    intent: List users available to import from Office 365
    question: Which users in my Office 365 tenant are available to import into JumpCloud?
  phrasing_ops: 1
  slug: jumpcloud-office-365-import-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The PasswordManagerItem API from JumpCloud, for passwordmanageritem.
  name: JumpCloud Password Manager Item API
  phrasing_intents:
  - id: graph_passwordManagerItemAssociationsPost
    intent: Add or remove direct associations of a password item
    question: How do I share a password item with a user or group?
  - id: graph_passwordManagerItemAssociationsList
    intent: List direct associations of a password manager item
    question: Which users and groups are directly linked to a password manager item?
  - id: graph_passwordManagerItemTraverseUser
    intent: List users bound to a password item
    question: Which users have access to a password manager item, directly or indirectly?
  - id: graph_passwordManagerItemTraverseUserGroup
    intent: List user groups bound to a password item
    question: Which user groups have access to a password manager item?
  phrasing_ops: 4
  slug: jumpcloud-passwordmanageritem-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Policy Group Associations API from JumpCloud, for policy group associations.
  name: JumpCloud Policy Group Associations API
  phrasing_intents:
  - id: graph_policyGroupAssociationsList
    intent: List direct associations of a policy group
    question: Which policies and other objects are directly associated with a policy group?
  - id: graph_policyGroupAssociationsPost
    intent: Add or remove direct associations of a policy group
    question: How do I attach a system to a policy group?
  - id: graph_policyGroupTraverseSystemGroup
    intent: List system groups bound to a policy group
    question: Which system groups are bound to a policy group, directly or indirectly?
  - id: graph_policyGroupTraverseSystem
    intent: List systems bound to a policy group
    question: Which systems are bound to a policy group, directly or indirectly?
  - id: graph_policyGroupTraverseUser
    intent: List users bound to a policy group
    question: Which users belong to a policy group by direct or indirect policy assignments?
  - id: graph_policyGroupTraverseUserGroup
    intent: List user groups bound to a policy group
    question: Which user groups are bound to a policy group, directly or indirectly?
  phrasing_ops: 6
  slug: jumpcloud-policy-group-associations-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Policy Group Members & Membership API from JumpCloud, for policy group members & membership.
  name: JumpCloud Policy Group Members & Membership API
  phrasing_intents:
  - id: graph_policyGroupMembersList
    intent: List the members of a policy group
    question: Which policies are members of a given policy group?
  - id: graph_policyGroupMembersPost
    intent: Add or remove policies from a policy group
    question: How do I add a policy to a policy group?
  - id: graph_policyGroupMembership
    intent: List who belongs to a policy group
    question: Who is a member of a particular policy group?
  phrasing_ops: 3
  slug: jumpcloud-policy-group-members-membership-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Policy Group Templates API from JumpCloud, for policy group templates.
  name: JumpCloud Policy Group Templates API
  phrasing_intents:
  - id: policyGroupTemplates_getConfiguredPolicyTemplate
    intent: Get a configured policy template
    question: How do I read one configured policy template for a provider?
  - id: policyGroupTemplates_listConfiguredPolicyTemplates
    intent: List configured policy templates
    question: Which configured policy templates exist for a provider?
  - id: policyGroupTemplates_list
    intent: List policy group templates
    question: What policy group templates are available for a provider?
  - id: policyGroupTemplates_get
    intent: Get a policy group template
    question: How do I fetch a single policy group template?
  - id: policyGroupTemplates_delete
    intent: Delete a policy group template
    question: How do I delete a policy group template?
  - id: policyGroupTemplates_listMembers
    intent: List members of a policy group template
    question: Who are the members of a policy group template?
  phrasing_ops: 6
  slug: jumpcloud-policy-group-templates-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Policytemplates API from JumpCloud, for policytemplates.
  name: JumpCloud Policytemplates API
  phrasing_intents:
  - id: policytemplates_list
    intent: List policy templates
    question: What policy templates are available to write policies against?
  - id: policytemplates_get
    intent: Get a policy template
    question: What does a specific policy template contain?
  phrasing_ops: 2
  slug: jumpcloud-policytemplates-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The RADIUS Servers API from JumpCloud, for radius servers.
  name: JumpCloud RADIUS Servers API
  phrasing_intents:
  - id: graph_radiusServerAssociationsList
    intent: List direct associations of a RADIUS server
    question: Which users and user groups are directly associated with a RADIUS server?
  - id: graph_radiusServerAssociationsPost
    intent: Add or remove direct associations on a RADIUS server
    question: How do I add a user to a RADIUS server?
  - id: graph_radiusServerTraverseUserGroup
    intent: List user groups bound to a RADIUS server
    question: Which user groups can a RADIUS server authenticate?
  - id: graph_radiusServerTraverseSystemGroup
    intent: List system groups bound to a RADIUS server
    question: Which system groups are bound to a RADIUS server?
  - id: graph_radiusServerTraverseUser
    intent: List users bound to a RADIUS server
    question: Which users can a RADIUS server authenticate?
  phrasing_ops: 5
  slug: jumpcloud-radius-servers-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Rules API from JumpCloud, for rules.
  name: JumpCloud Rules API
  phrasing_intents:
  - id: graph_ruleAssociationsList
    intent: List a health rule's direct associations
    question: Which system groups are directly associated with a health monitoring rule?
  - id: graph_ruleAssociationsPost
    intent: Add or remove a health rule's direct associations
    question: How do I add a system group to a health monitoring rule?
  - id: graph_ruleTraverseSystemGroup
    intent: List system groups bound to a health rule
    question: Which system groups are bound to a health monitoring rule, directly or indirectly?
  phrasing_ops: 3
  slug: jumpcloud-rules-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Search API from JumpCloud, for search.
  name: JumpCloud Search API
  slug: jumpcloud-search-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The System Group Associations API from JumpCloud, for system group associations.
  name: JumpCloud System Group Associations API
  phrasing_intents:
  - id: graph_systemGroupAssociationsList
    intent: List a system group's direct associations
    question: Which users and other objects are directly associated with a system group?
  - id: graph_systemGroupAssociationsPost
    intent: Manage a system group's direct associations
    question: How do I add a user to a system group through its direct associations?
  - id: graph_systemGroupTraverseCommand
    intent: List commands bound to a system group
    question: Which commands are bound to a system group, directly or indirectly?
  - id: graph_systemGroupTraversePolicyGroup
    intent: List policy groups bound to a system group
    question: Which policy groups are bound to a system group, directly or indirectly?
  - id: graph_systemGroupTraversePolicy
    intent: List policies bound to a system group
    question: Which policies are bound to a system group, directly or indirectly?
  - id: graph_systemGroupTraverseUserGroup
    intent: List user groups bound to a system group
    question: Which user groups are bound to a system group, directly or indirectly?
  - id: graph_systemGroupTraverseUser
    intent: List users bound to a system group
    question: Which users are bound to a system group, directly or indirectly?
  phrasing_ops: 7
  slug: jumpcloud-system-group-associations-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The System Group Members & Membership API from JumpCloud, for system group members & membership.
  name: JumpCloud System Group Members & Membership API
  phrasing_intents:
  - id: graph_systemGroupMembersList
    intent: List the members of a system group
    question: Which users and systems are members of a particular system group?
  - id: graph_systemGroupMembersPost
    intent: Add or remove systems from a system group
    question: How do I add a system to a system group?
  - id: graph_systemGroupMembership
    intent: List systems in a system group
    question: Which systems belong to a given system group?
  phrasing_ops: 3
  slug: jumpcloud-system-group-members-membership-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The Translation Rules API from JumpCloud, for translation rules.
  name: JumpCloud Translation Rules API
  phrasing_intents:
  - id: activedirectoriesTranslationRules_bulk
    intent: Apply many Active Directory translation rules at once
    question: Can I insert, update and delete several Active Directory translation rules in one request?
  - id: activedirectoriesTranslationRules_list
    intent: List translation rules for an AD instance
    question: Which attribute mappings are set up for my Active Directory instance?
  - id: activedirectoriesTranslationRules_post
    intent: Create a translation rule for an AD instance
    question: How do I map an Active Directory attribute to a JumpCloud user field?
  - id: activedirectoriesTranslationRules_recommendations
    intent: See recommended translation rules for an AD domain
    question: Which Active Directory translation rules does JumpCloud recommend for my domain?
  - id: activedirectoriesTranslationRules_update
    intent: Update an AD translation rule
    question: How do I change the source or destination of an existing translation rule?
  - id: activedirectoriesTranslationRules_delete
    intent: Delete an AD translation rule
    question: How do I remove an attribute mapping from my Active Directory instance?
  - id: activedirectoriesTranslationRules_preview
    intent: Preview how translation rules would map a user
    question: What would a user's attributes look like after applying my translation rules?
  phrasing_ops: 7
  slug: jumpcloud-translation-rules-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The User Group Associations API from JumpCloud, for user group associations.
  name: JumpCloud User Group Associations API
  phrasing_intents:
  - id: graph_userGroupTraverseActiveDirectory
    intent: List Active Directory instances bound to a user group
    question: Which Active Directory instances does a user group have access to?
  - id: graph_userGroupTraverseApplication
    intent: List applications bound to a user group
    question: Which applications are assigned to a user group?
  - id: graph_userGroupAssociationsList
    intent: List a user group's direct associations
    question: What does a user group directly associate with?
  - id: graph_userGroupAssociationsPost
    intent: Add or remove a user group's direct associations
    question: How do I add a system to a user group?
  - id: graph_userGroupTraverseDirectory
    intent: List Directories bound to a user group
    question: Which directories are bound to a user group, directly or indirectly?
  - id: graph_userGroupTraverseGSuite
    intent: List G Suite instances bound to a user group
    question: Which G Suite instances are assigned to a user group?
  - id: graph_userGroupTraverseLdapServer
    intent: List LDAP servers bound to a user group
    question: Which LDAP servers does a user group have access to?
  - id: graph_userGroupTraverseOffice365
    intent: List Office 365 instances bound to a user group
    question: Which Office 365 instances are assigned to a user group?
  phrasing_ops: 13
  slug: jumpcloud-user-group-associations-api
- baseURL: https://console.jumpcloud.com/api/v2
  baseurl_source: declared
  description: The User Group Members & Membership API from JumpCloud, for user group members & membership.
  name: JumpCloud User Group Members & Membership API
  phrasing_intents:
  - id: graph_userGroupMembersList
    intent: List the members of a user group
    question: Who are the users in a particular user group?
  - id: graph_userGroupMembersPost
    intent: Add or remove users from a user group
    question: How do I add a user to a user group?
  - id: graph_userGroupMembership
    intent: List all members of a user group
    question: Which users belong to a user group, regardless of how they were added?
  phrasing_ops: 3
  slug: jumpcloud-user-group-members-membership-api
artifact_total: 331
asyncapis:
- description: ''
  name: Jumpcloud Webhooks
  slug: jumpcloud-webhooks
collections:
- collection_type: open
  name: JumpCloud API V1 Application Templates API
  slug: open-jumpcloud-application-templates-api
- collection_type: open
  name: JumpCloud API V1 Application Templates Applications API
  slug: open-jumpcloud-applications-api
- collection_type: open
  name: JumpCloud API V1 Application Templates Command Results API
  slug: open-jumpcloud-command-results-api
- collection_type: open
  name: JumpCloud API V1 Application Templates Commands API
  slug: open-jumpcloud-commands-api
- collection_type: open
  name: JumpCloud API V1
  slug: open-jumpcloud
common:
- group: commercial
  href: https://artifacts.apis.io/jumpcloud/plans/jumpcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jumpcloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jumpcloud/rules/jumpcloud-rules.yml
  title: ''
  type: Spectral
  url: rules/jumpcloud-rules.yml
- group: design
  href: https://artifacts.apis.io/jumpcloud/json-ld/jumpcloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jumpcloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/jumpcloud/vocabulary/jumpcloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jumpcloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jumpcloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jumpcloud/asyncapi/jumpcloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jumpcloud-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jumpcloud/data-model/jumpcloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jumpcloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/jumpcloud/errors/jumpcloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jumpcloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jumpcloud/conformance/jumpcloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jumpcloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/jumpcloud/overlays/jumpcloud-access-requests-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jumpcloud-access-requests-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jumpcloud/llms/jumpcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jumpcloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/jumpcloud/well-known/jumpcloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jumpcloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/jumpcloud/hosts/jumpcloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jumpcloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/jumpcloud/integrations/jumpcloud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jumpcloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jumpcloud/vendors/jumpcloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jumpcloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/jumpcloud/packages/jumpcloud-packages.yml
  title: ''
  type: SDKs
  url: packages/jumpcloud-packages.yml
- group: build
  href: https://artifacts.apis.io/jumpcloud/packages/jumpcloud-packages.yml
  title: ''
  type: Packages
  url: packages/jumpcloud-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://jumpcloud.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jumpcloud.com/i-make-work-happen/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jumpcloud.com/
- group: auth
  title: ''
  type: Security
  url: https://jumpcloud.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://jumpcloud.com/press
- group: start
  title: ''
  type: Login
  url: https://console.jumpcloud.com/login/admin
- group: other
  title: ''
  type: Leadership
  url: https://jumpcloud.com/about-us/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://jumpcloud.com/get-started
- group: other
  href: https://artifacts.apis.io/jumpcloud/capabilities/jumpcloud-capability-edges.yml
  title: JumpCloud Business Capability Map
  type: CapabilityMap
  url: capabilities/jumpcloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jumpcloud/agentic-access/jumpcloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jumpcloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jumpcloud/security/jumpcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jumpcloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jumpcloud/authentication/jumpcloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jumpcloud-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jumpcloud
- group: company
  title: ''
  type: Website
  url: https://jumpcloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jumpcloud.com
- group: operate
  title: ''
  type: Support
  url: https://jumpcloud.com/support
- group: start
  title: ''
  type: Signup
  url: https://console.jumpcloud.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://jumpcloud.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheJumpCloud
- group: agent
  title: ''
  type: LlmsText
  url: https://jumpcloud.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://jumpcloud.com/blog/feed
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thejumpcloud/jumpcloud-admin-agent-plugin
created: '2026-05-11'
description: JumpCloud is an open directory platform that unifies identity, access, and device management across users, devices, networks, and SaaS applications. Its cloud directory supports SSO, MFA, device management (MDM), conditional access policies, RADIUS, LDAP, and HR system integration. JumpCloud's REST APIs (V1 and V2) provide programmatic access to users, groups, systems, policies, applications, and directory insights for IT automation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jumpcloud.png
json_schemas:
- name: ActiveDirectoriesTranslationRulesPreviewRequest
  property_count: 3
  slug: jumpcloud-active-directories-translation-rules-preview-request
- name: Active Directory Agent Get
  property_count: 9
  slug: jumpcloud-active-directory-agent-get
- name: Active Directory Agent List
  property_count: 10
  slug: jumpcloud-active-directory-agent-list
- name: Active Directory
  property_count: 11
  slug: jumpcloud-active-directory
- name: AdministratorOrganizationLinkReq
  property_count: 1
  slug: jumpcloud-administrator-organization-link-req
- name: AdministratorOrganizationLink
  property_count: 2
  slug: jumpcloud-administrator-organization-link
- name: Administrator
  property_count: 15
  slug: jumpcloud-administrator
- name: AgentCreateRequest
  property_count: 4
  slug: jumpcloud-agent-create-request
- name: AgentGroup
  property_count: 6
  slug: jumpcloud-agent-group
- name: AgentInboundCredential
  property_count: 7
  slug: jumpcloud-agent-inbound-credential
- name: AgentInboundCredentialWithSecret
  property_count: 4
  slug: jumpcloud-agent-inbound-credential-with-secret
- name: Agent
  property_count: 7
  slug: jumpcloud-agent
- name: AgentUpdateRequest
  property_count: 4
  slug: jumpcloud-agent-update-request
- name: Apple MDM Device
  property_count: 12
  slug: jumpcloud-apple-mdm-device
- name: Apple MDM Patch
  property_count: 9
  slug: jumpcloud-apple-mdm-patch
- name: Apple MDM Public Key Certificate
  property_count: 0
  slug: jumpcloud-apple-mdm-public-key-cert
- name: AppleMDM
  property_count: 15
  slug: jumpcloud-apple-mdm
- name: Apple MDM Signed CSR PList
  property_count: 0
  slug: jumpcloud-apple-mdm-signed-csr-plist
- name: ApplicationAssociationRequest
  property_count: 2
  slug: jumpcloud-application-association-request
- name: Application
  property_count: 14
  slug: jumpcloud-application
- name: AuthnPolicyEvaluationsDetailsRequest
  property_count: 4
  slug: jumpcloud-authn-policy-evaluations-details-request
- name: AuthnPolicyEvaluationsDetailsResponse
  property_count: 4
  slug: jumpcloud-authn-policy-evaluations-details-response
- name: AuthnPolicyEvaluationsFilterOptionsRequest
  property_count: 3
  slug: jumpcloud-authn-policy-evaluations-filter-options-request
- name: AuthnPolicyEvaluationsOptionsResponse
  property_count: 7
  slug: jumpcloud-authn-policy-evaluations-options-response
- name: AuthnPolicyEvaluationsSummaryResponse
  property_count: 2
  slug: jumpcloud-authn-policy-evaluations-summary-response
- name: AuthnPolicy
  property_count: 12
  slug: jumpcloud-authn-policy
- name: AutotaskTicketingAlertConfigurationRequest
  property_count: 8
  slug: jumpcloud-autotask-ticketing-alert-configuration-request
- name: AutotaskTicketingAlertConfiguration
  property_count: 12
  slug: jumpcloud-autotask-ticketing-alert-configuration
- name: Bulk Schedule User State Change Create
  property_count: 5
  slug: jumpcloud-bulk-scheduled-statechange-create
- name: Bulk User Expire
  property_count: 3
  slug: jumpcloud-bulk-user-expire
- name: Bulk User Unlock
  property_count: 3
  slug: jumpcloud-bulk-user-unlock
- name: Bulk User Update
  property_count: 7
  slug: jumpcloud-bulk-user-update
- name: CasesMetadataResponse
  property_count: 1
  slug: jumpcloud-cases-metadata-response
- name: CasesResponse
  property_count: 2
  slug: jumpcloud-cases-response
- name: commandsGraphObjectWithPaths
  property_count: 13
  slug: jumpcloud-commands-graph-object-with-paths
- name: ConnectWiseMappingRequest
  property_count: 1
  slug: jumpcloud-connect-wise-mapping-request
- name: CustomEmail
  property_count: 8
  slug: jumpcloud-custom-email
- name: CustomEmailTemplate
  property_count: 5
  slug: jumpcloud-custom-email-template
- name: devices.AggregatedPolicyResultResponse
  property_count: 3
  slug: jumpcloud-devices-aggregated-policy-result-response
- name: devices.AppCatalogItem
  property_count: 6
  slug: jumpcloud-devices-app-catalog-item
- name: devices.GetSignInWithJumpCloudSettingsResponse
  property_count: 2
  slug: jumpcloud-devices-get-sign-in-with-jump-cloud-settings-response
- name: devices.GetSsaoDevicesSettingsResponse
  property_count: 2
  slug: jumpcloud-devices-get-ssao-devices-settings-response
- name: devices.ObjectStorageItemPublic
  property_count: 2
  slug: jumpcloud-devices-object-storage-item-public
- name: devices.ObjectStorageStatusResponse
  property_count: 2
  slug: jumpcloud-devices-object-storage-status-response
- name: devices.SavedViewCreateRequest
  property_count: 8
  slug: jumpcloud-devices-saved-view-create-request
- name: devices.SavedView
  property_count: 8
  slug: jumpcloud-devices-saved-view
- name: devices.SetAzureAdUserManagementSettingsRequest
  property_count: 2
  slug: jumpcloud-devices-set-azure-ad-user-management-settings-request
- name: devices.SetDefaultPasswordSyncSettingsRequest
  property_count: 2
  slug: jumpcloud-devices-set-default-password-sync-settings-request
- name: devices.SetSignInWithJumpCloudSettingsRequest
  property_count: 2
  slug: jumpcloud-devices-set-sign-in-with-jump-cloud-settings-request
- name: devices.SetSsaoDevicesSettingsRequest
  property_count: 2
  slug: jumpcloud-devices-set-ssao-devices-settings-request
- name: Directory
  property_count: 7
  slug: jumpcloud-directory
- name: DuoAccount
  property_count: 3
  slug: jumpcloud-duo-account
- name: DuoApplicationReq
  property_count: 4
  slug: jumpcloud-duo-application-req
- name: DuoApplication
  property_count: 5
  slug: jumpcloud-duo-application
- name: DuoApplicationUpdateReq
  property_count: 4
  slug: jumpcloud-duo-application-update-req
- name: FeatureTrials
  property_count: 2
  slug: jumpcloud-feature-trial-data
- name: GraphConnection
  property_count: 3
  slug: jumpcloud-graph-connection
- name: GraphObjectWithPaths
  property_count: 6
  slug: jumpcloud-graph-object-with-paths
- name: GraphOperation (AgentGroup-Member)
  property_count: 3
  slug: jumpcloud-graph-operation-agent-group-member
- name: GraphOperation (AgentGroup)
  property_count: 3
  slug: jumpcloud-graph-operation-agent-group
- name: GraphOperation (Application)
  property_count: 4
  slug: jumpcloud-graph-operation-application
- name: GraphOperation (Command)
  property_count: 4
  slug: jumpcloud-graph-operation-command
- name: GraphOperation (GSuite)
  property_count: 4
  slug: jumpcloud-graph-operation-gsuite
- name: GraphOperation (Office365)
  property_count: 4
  slug: jumpcloud-graph-operation-office365
- name: GraphOperation (PolicyGroup-Member)
  property_count: 4
  slug: jumpcloud-graph-operation-policy-group-member
- name: GraphOperation (PolicyGroup)
  property_count: 4
  slug: jumpcloud-graph-operation-policy-group
- name: GraphOperation (SystemGroup-Member)
  property_count: 4
  slug: jumpcloud-graph-operation-system-group-member
- name: GraphOperation (SystemGroup)
  property_count: 4
  slug: jumpcloud-graph-operation-system-group
- name: GraphOperation (System)
  property_count: 4
  slug: jumpcloud-graph-operation-system
- name: GraphOperation (UserGroup-Owner)
  property_count: 3
  slug: jumpcloud-graph-operation-user-group-owner
- name: GraphOperation (UserGroup)
  property_count: 4
  slug: jumpcloud-graph-operation-user-group
- name: GraphOperation (User)
  property_count: 4
  slug: jumpcloud-graph-operation-user
- name: Group
  property_count: 8
  slug: jumpcloud-group
- name: GSuite
  property_count: 8
  slug: jumpcloud-gsuite
- name: ImportUsersRequest
  property_count: 3
  slug: jumpcloud-import-users-request
- name: Import Users Response
  property_count: 4
  slug: jumpcloud-import-users-response
- name: IPList
  property_count: 5
  slug: jumpcloud-iplist
- name: Job WorkResult
  property_count: 7
  slug: jumpcloud-job-workresult
- name: jumpcloud.alerts.BulkDeleteRequest
  property_count: 2
  slug: jumpcloud-jumpcloud-alerts-bulk-delete-request
- name: jumpcloud.alerts.BulkUpdateRequest
  property_count: 4
  slug: jumpcloud-jumpcloud-alerts-bulk-update-request
- name: jumpcloud.alerts.ListAlertOccurrencesResponse
  property_count: 2
  slug: jumpcloud-jumpcloud-alerts-list-alert-occurrences-response
- name: jumpcloud.apple_mdm.ADESettingPatchMask
  property_count: 1
  slug: jumpcloud-jumpcloud-apple-mdm-adesetting-patch-mask
- name: jumpcloud.apple_mdm.EnableLostMode
  property_count: 3
  slug: jumpcloud-jumpcloud-apple-mdm-enable-lost-mode
- name: jumpcloud.apple_mdm.EnrollmentProfilesGetAdueConfigResponse
  property_count: 1
  slug: jumpcloud-jumpcloud-apple-mdm-enrollment-profiles-get-adue-config-response
- name: jumpcloud.apple_mdm.EnrollmentProfilesGetRedirectResponse
  property_count: 1
  slug: jumpcloud-jumpcloud-apple-mdm-enrollment-profiles-get-redirect-response
- name: jumpcloud.apple_mdm.SetupAssistantOption
  property_count: 0
  slug: jumpcloud-jumpcloud-apple-mdm-setup-assistant-option
- name: jumpcloud.apple_mdm.WelcomeScreen
  property_count: 3
  slug: jumpcloud-jumpcloud-apple-mdm-welcome-screen
- name: jumpcloud.auth.PushVerification
  property_count: 8
  slug: jumpcloud-jumpcloud-auth-push-verification
- name: 'Controls whether personal usage is allowed on a device provisioned

    Refer https://developers.google.com/android/management/reference/rest/v1/enterprises.enrollmentTokens'
  property_count: 0
  slug: jumpcloud-jumpcloud-google-emm-allow-personal-usage
- name: jumpcloud.google_emm.CreateEnterpriseRequest
  property_count: 2
  slug: jumpcloud-jumpcloud-google-emm-create-enterprise-request
- name: jumpcloud.google_emm.EnrollmentToken
  property_count: 13
  slug: jumpcloud-jumpcloud-google-emm-enrollment-token
- name: jumpcloud.google_emm.Enterprise
  property_count: 10
  slug: jumpcloud-jumpcloud-google-emm-enterprise
- name: jumpcloud.google_emm.ProvisioningExtras
  property_count: 11
  slug: jumpcloud-jumpcloud-google-emm-provisioning-extras
- name: jumpcloud.google_emm.SignupURL
  property_count: 2
  slug: jumpcloud-jumpcloud-google-emm-signup-url
- name: jumpcloud.healthmonitoring.ListRulesResponse
  property_count: 2
  slug: jumpcloud-jumpcloud-healthmonitoring-list-rules-response
- name: jumpcloud.healthmonitoring.Rule
  property_count: 35
  slug: jumpcloud-jumpcloud-healthmonitoring-rule
- name: jumpcloud.healthmonitoring.RuleStatus
  property_count: 0
  slug: jumpcloud-jumpcloud-healthmonitoring-rule-status
- name: jumpcloud.http.assets.AssetHistoryEvent
  property_count: 6
  slug: jumpcloud-jumpcloud-http-assets-asset-history-event
- name: jumpcloud.http.assets.AssetListResponse
  property_count: 2
  slug: jumpcloud-jumpcloud-http-assets-asset-list-response
- name: jumpcloud.http.assets.Asset
  property_count: 3
  slug: jumpcloud-jumpcloud-http-assets-asset
- name: jumpcloud.http.assets.BatchUpdateAccessoryAssetsRequest
  property_count: 3
  slug: jumpcloud-jumpcloud-http-assets-batch-update-accessory-assets-request
- name: jumpcloud.http.assets.CreateAssetRequest
  property_count: 1
  slug: jumpcloud-jumpcloud-http-assets-create-asset-request
- name: jumpcloud.http.assets.DeviceAssetByJCSystemID
  property_count: 7
  slug: jumpcloud-jumpcloud-http-assets-device-asset-by-jcsystem-id
- name: jumpcloud.http.saas_app_management.PublicAPIApplication
  property_count: 12
  slug: jumpcloud-jumpcloud-http-saas-app-management-public-apiapplication
- name: jumpcloud.http.saas_app_management.PublicAPICatalogApplication
  property_count: 5
  slug: jumpcloud-jumpcloud-http-saas-app-management-public-apicatalog-application
- name: jumpcloud.http.saas_app_management.PublicAPICreateApplicationRequest
  property_count: 11
  slug: jumpcloud-jumpcloud-http-saas-app-management-public-apicreate-application-request
- name: jumpcloud.http.saas_app_management.PublicAPIListApplicationLicensesResponse
  property_count: 3
  slug: jumpcloud-jumpcloud-http-saas-app-management-public-apilist-application-licenses-response
- name: jumpcloud.http.saas_app_management.PublicAPIListCatalogApplicationsResponse
  property_count: 2
  slug: jumpcloud-jumpcloud-http-saas-app-management-public-apilist-catalog-applications-response
- name: jumpcloud.http.saas_app_management.PublicAPIUpdateApplicationRequest
  property_count: 10
  slug: jumpcloud-jumpcloud-http-saas-app-management-public-apiupdate-application-request
- name: jumpcloud.identity_risk.GetRiskyIdentitiesResponse
  property_count: 3
  slug: jumpcloud-jumpcloud-identity-risk-get-risky-identities-response
- name: jumpcloud.identity_risk.IdentityRiskStats
  property_count: 9
  slug: jumpcloud-jumpcloud-identity-risk-identity-risk-stats
- name: jumpcloud.identity_risk.ListRiskEventsResponse
  property_count: 2
  slug: jumpcloud-jumpcloud-identity-risk-list-risk-events-response
- name: jumpcloud.identity_risk.Profile
  property_count: 13
  slug: jumpcloud-jumpcloud-identity-risk-profile
- name: jumpcloud.identity_risk.RiskEvent
  property_count: 38
  slug: jumpcloud-jumpcloud-identity-risk-risk-event
- name: jumpcloud.identity_risk.RiskResolutionStatus
  property_count: 0
  slug: jumpcloud-jumpcloud-identity-risk-risk-resolution-status
- name: 'NOTE: Do not use the same name for an RPC wrapper message and a nested message.

    Previously, both the wrapper and nested messages were named TranslationRulesUpdateRequest.

    This caused dynamic-gateway to misinterpret field mappings.

    As a workaround, the nested message was renamed to IdmTranslationRulesUpdateRequest in IDM,

    instead of changing the RPC wrapper message in SCIM. If dynamic-gateway is fixed, this may be reverted.

    See Slack: https://thejumpcloud.slack.com/archives/C03LAL5MCEL/p1749447300486039'
  property_count: 4
  slug: jumpcloud-jumpcloud-idm-idm-translation-rules-update-request
- name: jumpcloud.ingresso.AccessWorkflow
  property_count: 24
  slug: jumpcloud-jumpcloud-ingresso-access-workflow
- name: jumpcloud.ingresso.AccessWorkflowSettings
  property_count: 9
  slug: jumpcloud-jumpcloud-ingresso-access-workflow-settings
- name: jumpcloud.ingresso.CreateAccessRequestsRequest
  property_count: 9
  slug: jumpcloud-jumpcloud-ingresso-create-access-requests-request
- name: jumpcloud.ingresso.CreateAccessWorkflowRequest
  property_count: 22
  slug: jumpcloud-jumpcloud-ingresso-create-access-workflow-request
- name: jumpcloud.ingresso.GetAccessRequestResponse
  property_count: 20
  slug: jumpcloud-jumpcloud-ingresso-get-access-request-response
- name: jumpcloud.ingresso.GetMaxApprovedEndTimeRequest
  property_count: 3
  slug: jumpcloud-jumpcloud-ingresso-get-max-approved-end-time-request
- name: jumpcloud.ingresso.GetMaxApprovedEndTimeResponse
  property_count: 3
  slug: jumpcloud-jumpcloud-ingresso-get-max-approved-end-time-response
- name: jumpcloud.ingresso.GetWorkflowAccessRequestResponse
  property_count: 34
  slug: jumpcloud-jumpcloud-ingresso-get-workflow-access-request-response
- name: jumpcloud.insights.CustomReport
  property_count: 12
  slug: jumpcloud-jumpcloud-insights-custom-report
- name: jumpcloud.insights.ReportView
  property_count: 11
  slug: jumpcloud-jumpcloud-insights-report-view
- name: jumpcloud.insights.ScheduledReportRun
  property_count: 13
  slug: jumpcloud-jumpcloud-insights-scheduled-report-run
- name: jumpcloud.insights.ScheduledReport
  property_count: 20
  slug: jumpcloud-jumpcloud-insights-scheduled-report
- name: jumpcloud.microsoft_mdm.DownloadConfigFilesRequest
  property_count: 0
  slug: jumpcloud-jumpcloud-microsoft-mdm-download-config-files-request
- name: jumpcloud.notifications.Channel
  property_count: 11
  slug: jumpcloud-jumpcloud-notifications-channel
- name: jumpcloud.notifications.CreateChannelRequest
  property_count: 1
  slug: jumpcloud-jumpcloud-notifications-create-channel-request
- name: jumpcloud.notifications.CreateChannelResponse
  property_count: 1
  slug: jumpcloud-jumpcloud-notifications-create-channel-response
- name: jumpcloud.notifications.GetChannelResponse
  property_count: 1
  slug: jumpcloud-jumpcloud-notifications-get-channel-response
- name: jumpcloud.notifications.ListChannelsResponse
  property_count: 2
  slug: jumpcloud-jumpcloud-notifications-list-channels-response
- name: jumpcloud.notifications.SlackTestRequest
  property_count: 3
  slug: jumpcloud-jumpcloud-notifications-slack-test-request
- name: jumpcloud.notifications.SlackTestResponse
  property_count: 2
  slug: jumpcloud-jumpcloud-notifications-slack-test-response
- name: jumpcloud.notifications.UpdateChannelResponse
  property_count: 1
  slug: jumpcloud-jumpcloud-notifications-update-channel-response
- name: jumpcloud.notifications.UpdateEmailSubscriptionsRequest
  property_count: 1
  slug: jumpcloud-jumpcloud-notifications-update-email-subscriptions-request
- name: jumpcloud.organization_settings.ListFeatureSettingsResponse
  property_count: 1
  slug: jumpcloud-jumpcloud-organization-settings-list-feature-settings-response
- name: jumpcloud.organization_settings.SavedViewCreateRequest
  property_count: 7
  slug: jumpcloud-jumpcloud-organization-settings-saved-view-create-request
- name: jumpcloud.organization_settings.SavedView
  property_count: 8
  slug: jumpcloud-jumpcloud-organization-settings-saved-view
- name: jumpcloud.organization_settings.SavedViewsResponse
  property_count: 2
  slug: jumpcloud-jumpcloud-organization-settings-saved-views-response
- name: jumpcloud.organization_settings.Setting
  property_count: 2
  slug: jumpcloud-jumpcloud-organization-settings-setting
- name: jumpcloud.partners.CommandResponse
  property_count: 0
  slug: jumpcloud-jumpcloud-partners-command-response
- name: jumpcloud.partners.GetConfigurationResponse
  property_count: 10
  slug: jumpcloud-jumpcloud-partners-get-configuration-response
- name: jumpcloud.partners.GetDeviceStateResponse
  property_count: 3
  slug: jumpcloud-jumpcloud-partners-get-device-state-response
- name: jumpcloud.partners.SetConfigurationRequest
  property_count: 4
  slug: jumpcloud-jumpcloud-partners-set-configuration-request
- name: jumpcloud.password.BatchDeleteRequest
  property_count: 2
  slug: jumpcloud-jumpcloud-password-batch-delete-request
- name: jumpcloud.password.CustomBannedKeywordsResponse
  property_count: 3
  slug: jumpcloud-jumpcloud-password-custom-banned-keywords-response
- name: jumpcloud.password.InsertRequest
  property_count: 3
  slug: jumpcloud-jumpcloud-password-insert-request
- name: jumpcloud.password.PasswordPolicy
  property_count: 39
  slug: jumpcloud-jumpcloud-password-password-policy
- name: jumpcloud.password.PutCustomBannedKeywordsRequest
  property_count: 2
  slug: jumpcloud-jumpcloud-password-put-custom-banned-keywords-request
- name: jumpcloud.password.Response
  property_count: 5
  slug: jumpcloud-jumpcloud-password-response
- name: jumpcloud.privileged_access.ExportDatabasesExcelRequest
  property_count: 16
  slug: jumpcloud-jumpcloud-privileged-access-export-databases-excel-request
- name: jumpcloud.privileged_access.ExportServersExcelRequest
  property_count: 17
  slug: jumpcloud-jumpcloud-privileged-access-export-servers-excel-request
- name: jumpcloud.privileged_access.GetConnectionsToExcelRequest
  property_count: 13
  slug: jumpcloud-jumpcloud-privileged-access-get-connections-to-excel-request
- name: jumpcloud.privileged_access.GetCredentialWithSecretReply
  property_count: 10
  slug: jumpcloud-jumpcloud-privileged-access-get-credential-with-secret-reply
- name: jumpcloud.privileged_access.GetDashboardOverviewReply
  property_count: 10
  slug: jumpcloud-jumpcloud-privileged-access-get-dashboard-overview-reply
- name: jumpcloud.privileged_access.GetFolderLinkClosureReply
  property_count: 4
  slug: jumpcloud-jumpcloud-privileged-access-get-folder-link-closure-reply
- name: jumpcloud.privileged_access.GetFolderLinkClosureRequest
  property_count: 5
  slug: jumpcloud-jumpcloud-privileged-access-get-folder-link-closure-request
- name: jumpcloud.privileged_access.GetPamDashboardOverviewReply
  property_count: 9
  slug: jumpcloud-jumpcloud-privileged-access-get-pam-dashboard-overview-reply
- name: jumpcloud.privileged_access.GetPasswordVaultStatusResponse
  property_count: 8
  slug: jumpcloud-jumpcloud-privileged-access-get-password-vault-status-response
- name: jumpcloud.privileged_access.GetSelfUserReply
  property_count: 12
  slug: jumpcloud-jumpcloud-privileged-access-get-self-user-reply
- name: jumpcloud.privileged_access.GetUserReply
  property_count: 12
  slug: jumpcloud-jumpcloud-privileged-access-get-user-reply
- name: jumpcloud.privileged_access.ImportCredentialsCustomExcelInit
  property_count: 8
  slug: jumpcloud-jumpcloud-privileged-access-import-credentials-custom-excel-init
- name: jumpcloud.pwm.BackupKey
  property_count: 8
  slug: jumpcloud-jumpcloud-pwm-backup-key
- name: jumpcloud.pwm.Backup
  property_count: 9
  slug: jumpcloud-jumpcloud-pwm-backup
- name: jumpcloud.pwm.Folder
  property_count: 14
  slug: jumpcloud-jumpcloud-pwm-folder
- name: jumpcloud.pwm.GetUserDetailsByIdResponse
  property_count: 19
  slug: jumpcloud-jumpcloud-pwm-get-user-details-by-id-response
- name: jumpcloud.pwm.MainOverviewResponse
  property_count: 10
  slug: jumpcloud-jumpcloud-pwm-main-overview-response
- name: jumpcloud.pwm.SharedFolderPermission
  property_count: 3
  slug: jumpcloud-jumpcloud-pwm-shared-folder-permission
- name: jumpcloud.service_accounts.AuthConfigParameter
  property_count: 3
  slug: jumpcloud-jumpcloud-service-accounts-auth-config-parameter
- name: contains auth config response
  property_count: 1
  slug: jumpcloud-jumpcloud-service-accounts-create-auth-config-response
- name: contains the new service account information
  property_count: 4
  slug: jumpcloud-jumpcloud-service-accounts-create-service-account-request
- name: contains the response for creating a service account
  property_count: 1
  slug: jumpcloud-jumpcloud-service-accounts-create-service-account-response
- name: contains the list of accounts for a given org / provider with pagination metadata
  property_count: 2
  slug: jumpcloud-jumpcloud-service-accounts-list-service-accounts-response
- name: the service account object
  property_count: 12
  slug: jumpcloud-jumpcloud-service-accounts-service-account
- name: LDAP Server Action
  property_count: 0
  slug: jumpcloud-ldap-server-action
- name: LDAP Server
  property_count: 4
  slug: jumpcloud-ldap-server
- name: ManageAssociations (GSuites)
  property_count: 4
  slug: jumpcloud-manage-associations-gsuite-account
- name: ManageAssociations (Office365)
  property_count: 4
  slug: jumpcloud-manage-associations-office365-account
- name: o365.ResourcesInsertByTenantIDRequest
  property_count: 6
  slug: jumpcloud-o365-resources-insert-by-tenant-idrequest
- name: Office 365
  property_count: 7
  slug: jumpcloud-office365
- name: Organization
  property_count: 3
  slug: jumpcloud-organization
- name: PolicyCreateRequest
  property_count: 4
  slug: jumpcloud-policy-create-request
- name: PolicyGroup
  property_count: 7
  slug: jumpcloud-policy-group
- name: PolicyResult
  property_count: 12
  slug: jumpcloud-policy-result
- name: PolicyTemplate
  property_count: 12
  slug: jumpcloud-policy-template
- name: PolicyTemplateWithDetails
  property_count: 9
  slug: jumpcloud-policy-template-with-details
- name: PolicyWithDetails
  property_count: 6
  slug: jumpcloud-policy-with-details
- name: ProviderAdminReq
  property_count: 11
  slug: jumpcloud-provider-admin-req
- name: ProviderContactPut
  property_count: 2
  slug: jumpcloud-provider-contact-put
- name: ProviderDirectoryInsightsOrganizationsResponse
  property_count: 2
  slug: jumpcloud-provider-directory-insights-organizations-response
- name: Provider
  property_count: 6
  slug: jumpcloud-provider
- name: PushEndpointResponse
  property_count: 6
  slug: jumpcloud-push-endpoint-response
- name: QueuedCommandList
  property_count: 2
  slug: jumpcloud-queued-command-list
- name: RoleCreate
  property_count: 5
  slug: jumpcloud-role-create
- name: RoleList
  property_count: 2
  slug: jumpcloud-role-list
- name: Role
  property_count: 10
  slug: jumpcloud-role
- name: RoleUpdate
  property_count: 6
  slug: jumpcloud-role-update
- name: Samba Domain
  property_count: 3
  slug: jumpcloud-samba-domain
- name: ScheduleOSUpdate
  property_count: 3
  slug: jumpcloud-schedule-osupdate
- name: Scheduled Userstate Result
  property_count: 4
  slug: jumpcloud-scheduled-userstate-result
- name: ScopeGroup
  property_count: 9
  slug: jumpcloud-scope-group
- name: SoftwareApplicationCreate
  property_count: 7
  slug: jumpcloud-software-app-create
- name: Software Application Package
  property_count: 6
  slug: jumpcloud-software-app
- name: softwareAppStoredPackageVersionRequest
  property_count: 3
  slug: jumpcloud-software-app-stored-package-version-request
- name: softwareAppStoredPackageVersionResponse
  property_count: 3
  slug: jumpcloud-software-app-stored-package-version-response
- name: Subscription
  property_count: 6
  slug: jumpcloud-subscription
- name: SyncroMappingRequest
  property_count: 1
  slug: jumpcloud-syncro-mapping-request
- name: SystemGroupPost
  property_count: 8
  slug: jumpcloud-system-group-post
- name: SystemGroup
  property_count: 12
  slug: jumpcloud-system-group
- name: System Insights Apps
  property_count: 21
  slug: jumpcloud-system-insights-apps
- name: System Insights Battery
  property_count: 20
  slug: jumpcloud-system-insights-battery
- name: System Insights Chrome Extensions
  property_count: 13
  slug: jumpcloud-system-insights-chrome-extensions
- name: system-insights-interface-details
  property_count: 36
  slug: jumpcloud-system-insights-interface-details
- name: System Insights System Info
  property_count: 17
  slug: jumpcloud-system-insights-system-info
- name: System Insights Users
  property_count: 18
  slug: jumpcloud-system-insights-users
- name: SystemFDEKey
  property_count: 1
  slug: jumpcloud-systemfdekey
- name: UserGroupPut
  property_count: 8
  slug: jumpcloud-user-group-put
- name: UserGroup
  property_count: 13
  slug: jumpcloud-user-group
- name: User
  property_count: 13
  slug: jumpcloud-user
jsonld:
- class_count: 120
  name: Jumpcloud Context
  property_count: 333
  slug: jumpcloud-context
layout: provider
modified: '2026-09-16'
name: JumpCloud
nav: Providers
network: true
overview: 'JumpCloud publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 94 APIs, including Application Templates API, Applications API, Command Results API, and 91 more. Tagged areas include Identity, Directory Services, SSO, MFA, and Device Management.


  The JumpCloud catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  JumpCloud''s developer surface includes getting-started guide, authentication, documentation, support, signup flow, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: JumpCloud Plans Pricing
  plan_count: 6
  slug: jumpcloud-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: JumpCloud API Rules
  rule_count: 61
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 24
  slug: jumpcloud-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 58.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.98
  coverage:
    artifact_dirs: 32
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 82.9
    developer_ergonomics: 48.3
    discoverability: 76.8
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 96.7
      total: 91
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/jumpcloud/jumpcloud-2026-06-20T183831.png
security:
- kind: authentication
  name: JumpCloud Authentication
  slug: jumpcloud-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: JumpCloud Domain Security
  slug: jumpcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: jumpcloud-application-crud
  slug: jumpcloud-application-crud
  url: https://artifacts.apis.io/jumpcloud/skills/jumpcloud-application-crud.md
- name: jumpcloud-bulk-create-users
  slug: jumpcloud-bulk-create-users
  url: https://artifacts.apis.io/jumpcloud/skills/jumpcloud-bulk-create-users.md
- name: jumpcloud-saved-views-manage
  slug: jumpcloud-saved-views-manage
  url: https://artifacts.apis.io/jumpcloud/skills/jumpcloud-saved-views-manage.md
slug: jumpcloud
tags:
- Identity
- Directory Services
- SSO
- MFA
- Device Management
- MDM
- IT Operations
- Zero Trust
- Identity Federation
- Identity and Access Management
website: https://jumpcloud.com
---
