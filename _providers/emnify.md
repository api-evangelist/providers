---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 1
  name: emnify Agentic Access
  operation_count: 198
  slug: emnify-agentic-access
  summary_line: 198 operations · 102 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: emnify GraphQL API for flexible, single-request queries against the emnify data model with customizable response shapes. An in-browser GraphiQL IDE supports interactive exploration and testing.
  name: emnify GraphQL API
  slug: emnify-graphql-api
- description: Stream event and usage data to outbound destinations (AWS S3, AWS Kinesis, REST/webhook, Datadog, Salesforce, Keen.io). Supports detailed object schemas for data types, traffic types, tariffs, operato
  name: emnify Data Streamer
  slug: emnify-data-streamer
- description: Public MCP server for emnify documentation. Connect Claude Code, Cursor, or any MCP-aware client to query emnify product, developer, and API reference content directly from your AI assistant.
  name: emnify Documentation MCP Server
  slug: emnify-mcp-server
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Management of application tokens for API access
  name: emnify Application Tokens API
  phrasing_intents:
  - id: applicationTokens_ApplicationTokenGet
    intent: List application tokens (deprecated v1)
    question: How do I list my organisation's application tokens with the older v1 endpoint?
  - id: applicationTokens_ApplicationTokenPost
    intent: Create an application token (deprecated v1)
    question: Can I still create a new application token with the older v1 endpoint?
  - id: applicationTokens_ApplicationTokenByIdPatch
    intent: Rename or revoke a token (deprecated v1)
    question: How do I rename an application token with the older v1 endpoint?
  - id: applicationTokens_ListApplicationTokens
    intent: List application tokens (v2)
    question: Which application tokens does my organisation hold, and which are revoked?
  - id: applicationTokens_CreateApplicationToken
    intent: Create an application token (v2)
    question: How do I create a new application token with a v2 role and expiry?
  - id: applicationTokens_ListApplicationTokenStatuses
    intent: List application token statuses
    question: What statuses can an application token be in?
  - id: applicationTokens_GetApplicationToken
    intent: Get an application token (v2)
    question: How do I retrieve an application token's details by ID?
  - id: applicationTokens_DeleteApplicationToken
    intent: Delete an application token (v2)
    question: How do I delete an application token so it can no longer authenticate?
  phrasing_ops: 9
  slug: emnify-applicationtokens-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Mechanisms for API authentication
  name: emnify Authentication API
  phrasing_intents:
  - id: authentication_Authenticate
    intent: Get an API authentication token
    question: How do I get a JWT token to call the emnify API?
  - id: authentication_postMfa
    intent: Generate and store an MFA key
    question: How do I set up two-factor authentication for my emnify account?
  - id: authentication_UserMfaByIdPatch
    intent: Activate an MFA key
    question: How do I finish setting up MFA after creating a key?
  - id: authentication_UserMfaByUserIdAndKeyIdDelete
    intent: Delete an MFA key
    question: How do I remove a multi-factor authentication key from a user?
  - id: authentication_UserMfaStatusGet
    intent: List MFA key statuses
    question: Which statuses can an MFA key have?
  - id: authentication_UserMfaTypeGet
    intent: List MFA key types
    question: What MFA key types can I choose from?
  - id: authentication_UserMfaTrustedDeviceByUserIdGet
    intent: List a user's trusted devices
    question: Which devices are trusted for a user's MFA?
  - id: authentication_UserMfaTrustedDeviceByUserIdAndDeviceIdDelete
    intent: Remove a trusted device
    question: How do I remove a trusted device from a user?
  phrasing_ops: 8
  slug: emnify-authentication-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Cloud connection services and their configuration
  name: emnify Cloud Connect API
  phrasing_intents:
  - id: cloudConnect_GetCloudConnectAttachments
    intent: List Cloud Connect attachments
    question: Which Cloud Connect attachments does my organization have?
  - id: cloudConnect_GetCloudConnectBreakoutTypes
    intent: List Cloud Connect breakout types
    question: What types of Cloud Connect breakout are available?
  - id: cloudConnect_GetCloudConnectAttachmentById
    intent: View a Cloud Connect attachment
    question: What CIDR blocks and tunnel details does a Cloud Connect attachment have?
  - id: cloudConnect_DeleteCloudConnectAttachment
    intent: Delete a Cloud Connect attachment
    question: How do I delete a Cloud Connect attachment?
  - id: cloudConnect_RetryCloudConnectAttachment
    intent: Retry an expired Transit Gateway breakout
    question: My Transit Gateway Cloud Connect breakout expired; can I retry it?
  - id: cloudConnect_CreateCloudConnectAttachmentTGW
    intent: Create a Cloud Connect Transit Gateway attachment
    question: How do I connect my AWS account to Cloud Connect via Transit Gateway?
  - id: cloudConnect_CreateCloudConnectAttachmentVPN
    intent: Create a Cloud Connect IPSec VPN attachment
    question: How do I connect my on-premises network to Cloud Connect over IPSec VPN?
  - id: cloudConnect_ListCloudConnectCustomPrices
    intent: List Cloud Connect pricing
    question: What are the monthly prices for Cloud Connect breakouts?
  phrasing_ops: 9
  slug: emnify-cloudconnect-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: API endpoints for enterprise resources
  name: emnify Endpoint API
  phrasing_intents:
  - id: endpoint_GetEndpoints
    intent: List endpoints
    question: Which devices are connected to my organization's network?
  - id: endpoint_CreateEndpoint
    intent: Create an endpoint
    question: How do I add a new device to my network with a SIM and service profile?
  - id: endpoint_BulkCreateEndpoint
    intent: Create many endpoints at once
    question: Can I create up to 2,000 endpoints in one request?
  - id: endpoint_BulkDeleteEndpoint
    intent: Delete several endpoints at once
    question: How do I delete many endpoints in one v2 request?
  - id: endpoint_BulkUpdateEndpoint
    intent: Update several endpoints at once
    question: Can I edit multiple endpoints in a single request?
  - id: endpoint_EndpointStatusGet
    intent: List endpoint statuses
    question: What status values can an endpoint have?
  - id: endpoint_EndpointByIdGet
    intent: Get an endpoint's details
    question: What are the details of one endpoint?
  - id: endpoint_EndpointByIdDelete
    intent: Delete one endpoint
    question: How do I delete a single endpoint?
  phrasing_ops: 31
  slug: emnify-endpoint-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Event logging and management
  name: emnify Events API
  phrasing_intents:
  - id: events_GetEvents
    intent: List events
    question: What events have been logged in my emnify account?
  - id: events_EventTypeGet
    intent: List event types
    question: Which event types can I filter events by?
  phrasing_ops: 2
  slug: emnify-events-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Network Flow Log records for device traffic observability
  name: emnify Flow Logs API
  phrasing_intents:
  - id: flowLogs_ListEndpointFlowLogsByDestination
    intent: Summarize an endpoint's traffic by destination
    question: Which destination hosts, IPs and ports has an endpoint been talking to?
  - id: flowLogs_ListEndpointFlowLogsDetail
    intent: List individual flow log rows for an endpoint
    question: What are the individual flow log rows for an endpoint?
  phrasing_ops: 2
  slug: emnify-flowlogs-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Integration of external services and systems
  name: emnify Integrations API
  phrasing_intents:
  - id: integrations_ListDataStreamerV2s
    intent: List data stream configurations
    question: Which data streams are configured in my organization?
  - id: integrations_CreateDataStreamer
    intent: Create a data stream
    question: How do I stream device usage data to an external destination?
  - id: integrations_GetDataStreamerStatuses
    intent: Get data stream statuses
    question: Is my data stream running, paused or in error?
  - id: integrations_GetDataStreamerDataStreamType
    intent: List data stream types
    question: Which data stream types exist?
  - id: integrations_GetDataStreamerEnumFilterFieldType
    intent: List filter fields for data streams
    question: What fields can I filter a data stream on?
  - id: integrations_GetDataStreamerByIdV2
    intent: Get a data stream's configuration
    question: What filters and destination does a specific data stream have?
  - id: integrations_DeleteDataStreamerV2
    intent: Delete a data stream
    question: How do I remove a data stream I no longer use?
  - id: integrations_PatchV2DataStream
    intent: Modify a data stream
    question: Can I change the filters on an existing data stream?
  phrasing_ops: 17
  slug: emnify-integrations-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Management of IP address spaces
  name: emnify Ip Address Spaces API
  phrasing_intents:
  - id: ipAddressSpaces_IpAddressSpaceGet
    intent: List IP address spaces
    question: Which IP address spaces are allocated to my organization?
  - id: ipAddressSpaces_IpAddressSpacePost
    intent: Create an IP address space
    question: How do I allocate a new IP address space to my organization?
  - id: ipAddressSpaces_IpAddressSpaceAvailableByIpAddressVersionGet
    intent: List random available IP address spaces
    question: Can I get a random list of IP address spaces not assigned to anyone?
  - id: ipAddressSpaces_IpAddressSpaceByIdPut
    intent: Assign an address space (deprecated)
    question: Is the deprecated PUT call still the way to assign an address space?
  - id: ipAddressSpaces_IpAddressSpaceByIdDelete
    intent: Release an IP address space
    question: How do I release an IP address space from my organization?
  phrasing_ops: 5
  slug: emnify-ipaddressspaces-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Lookup services for various resources
  name: emnify Lookups API
  phrasing_intents:
  - id: lookups_CountryGet
    intent: List country codes for lookups
    question: Which country codes are available for my SIMs?
  - id: lookups_CurrencyGet
    intent: List currency codes for lookups
    question: What currency codes can I use for billing?
  - id: lookups_DataBlocksizeGet
    intent: List data block sizes for lookups
    question: What data block sizes can I configure for my tariffs?
  - id: lookups_DataThrottleGet
    intent: List data throttles for lookups
    question: What data throttling levels can I set on my tariffs?
  - id: lookups_BreakoutRegionGet
    intent: List breakout regions for lookups
    question: Which breakout regions are available for internet egress?
  - id: lookups_BreakoutIpRangeGet
    intent: List public breakout IP ranges
    question: What public IPv4 ranges are used for internet breakout?
  - id: lookups_EsmeInterfaceTypeGet
    intent: List ESME interface types for lookups
    question: Which ESME interface types can I use for SMS?
  - id: lookups_RatType
    intent: List RAT types for lookups
    question: Which RAT types can I blacklist for coverage data?
  phrasing_ops: 9
  slug: emnify-lookups-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Management of network operators and their data
  name: emnify Operator API
  phrasing_intents:
  - id: operator_OperatorGet
    intent: List mobile network operators
    question: Which mobile network operators are available to my account?
  phrasing_ops: 1
  slug: emnify-operator-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Management of organizations and their data
  name: emnify Organization API
  phrasing_intents:
  - id: organization_StatisticsDailyByIdGet
    intent: Get daily usage and cost stats for the month
    question: How much has my organization used and cost so far this month, per day?
  - id: organization_MyOrganisationGet
    intent: Get my organization's details
    question: What are the details of my own organization?
  - id: organization_OrganisationStatusGet
    intent: List organization statuses
    question: What statuses can an organization be in?
  - id: organization_GetOrganisationMonthlyStats
    intent: Get monthly traffic and cost stats for an org
    question: How much traffic and cost has a child organization used this month?
  - id: organization_GetOrganisationDailyStats
    intent: Get daily traffic and cost stats for an org
    question: How much has a child organization used each day this month?
  - id: organization_GetOrganisationHourlyStats
    intent: Get hourly traffic stats for an org
    question: How much has a child organization used per hour over the last few hours?
  - id: organization_UpdateOrganisationTariff
    intent: Change an organization's tariff
    question: How do I change the tariff assigned to my organization?
  - id: organization_AssignRatezoneInclusiveVolume
    intent: Assign an inclusive volume to an org
    question: How do I give an organization an inclusive data volume?
  phrasing_ops: 9
  slug: emnify-organization-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Password management and activation services
  name: emnify Password Management And Activation API
  phrasing_intents:
  - id: passwordManagementAndActivation_UserV2Invitation
    intent: Invite a user to a workspace
    question: How do I invite a new user to my emnify workspace?
  - id: passwordManagementAndActivation_UserActivationPost
    intent: Activate a user account
    question: How does a new user activate their account?
  - id: passwordManagementAndActivation_UserActivationResendPost
    intent: Resend a user's activation email
    question: Can I resend the activation email to a user?
  - id: passwordManagementAndActivation_UserPasswordPatch
    intent: Change my own password
    question: How do I change my password?
  phrasing_ops: 4
  slug: emnify-passwordmanagementandactivation-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Management of permissions, roles, and role assignments
  name: emnify Permission And Role Management API
  phrasing_intents:
  - id: permissionAndRoleManagement_listOrganisationPermissions
    intent: List the permissions available in a Workspace
    question: Which permissions can I assign to roles in my Workspace?
  - id: permissionAndRoleManagement_listOrganisationRoles
    intent: List roles in a Workspace
    question: What roles exist in my Workspace, and which are custom?
  - id: permissionAndRoleManagement_createCustomRole
    intent: Create a custom role
    question: How do I create a custom role with specific permissions?
  - id: permissionAndRoleManagement_getOrganisationRole
    intent: Get a role with its permissions
    question: What permissions does a particular role grant?
  - id: permissionAndRoleManagement_deleteCustomRole
    intent: Delete a custom role
    question: Can I delete a custom role that is still assigned to users?
  - id: permissionAndRoleManagement_updateCustomRole
    intent: Update a custom role
    question: How do I change the permissions on an existing custom role?
  - id: permissionAndRoleManagement_getUserPermissions
    intent: List the permissions a user holds
    question: Which permissions does the current user have in the Workspace?
  phrasing_ops: 7
  slug: emnify-permissionandrolemanagement-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Lookup and configuration services for API resources
  name: emnify Service Lookups And Configuration API
  phrasing_intents:
  - id: serviceLookupsAndConfiguration_ServiceGet
    intent: List available services
    question: Which services can I configure, like SMS MT or SMS MO?
  - id: serviceLookupsAndConfiguration_ServiceTrafficLimitByIdGet
    intent: Get a service's SMS traffic limit
    question: What is the SMS traffic limit for a given service?
  - id: serviceLookupsAndConfiguration_TrafficLimitGet
    intent: List traffic limits
    question: What traffic limits are available to assign?
  - id: serviceLookupsAndConfiguration_DnsGet
    intent: List DNS configurations
    question: What DNS configurations are available?
  - id: serviceLookupsAndConfiguration_DnsPost
    intent: Create a DNS configuration
    question: How do I set a primary and secondary nameserver for endpoints?
  - id: serviceLookupsAndConfiguration_DnsByIdDelete
    intent: Delete a DNS configuration
    question: Can I delete a DNS config that's still in use?
  phrasing_ops: 6
  slug: emnify-servicelookupsandconfiguration-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Profiles for services and their configuration
  name: emnify Service Profiles API
  phrasing_intents:
  - id: serviceProfiles_ServiceProfileGet
    intent: List service profiles
    question: What service profiles exist in my organization?
  - id: serviceProfiles_ServiceProfilePost
    intent: Create a service profile
    question: How do I create a service profile that allows only LTE-M and NB-IoT?
  - id: serviceProfiles_ServiceProfileByProfileIdGet
    intent: Get a service profile
    question: What services and quotas are on a given service profile?
  - id: serviceProfiles_ServiceProfileByProfileIdDelete
    intent: Delete a service profile
    question: How do I delete a service profile that no endpoint uses?
  - id: serviceProfiles_ServiceProfileByProfileIdPatch
    intent: Update a service profile
    question: How do I rename an existing service profile?
  - id: serviceProfiles_DeleteQuotaByServiceProfileId
    intent: Remove a data or SMS quota from a profile
    question: How do I clear all data quotas set on a service profile?
  - id: serviceProfiles_ServiceProfileServiceByProfileAndServicePut
    intent: Add a service to a service profile
    question: How do I add SMS MT to a service profile?
  - id: serviceProfiles_ServiceProfileServiceByProfileAndServiceDelete
    intent: Remove a service from a profile
    question: Can I take USSD off a service profile without assigned limits?
  phrasing_ops: 16
  slug: emnify-serviceprofiles-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Management of SIM cards and their data
  name: emnify Sim API
  phrasing_intents:
  - id: sim_SimPerPageSortByQAndPageGet
    intent: List SIM cards
    question: Which SIM cards are assigned to a customer or reseller?
  - id: sim_SimStatusGet
    intent: List SIM statuses
    question: What status values can a SIM have?
  - id: sim_SimByIdGet
    intent: Get a SIM card
    question: What are the details of one SIM card?
  - id: sim_SimByIdDelete
    intent: Delete a SIM card
    question: Can I delete a SIM card that is still assigned to an endpoint?
  - id: sim_SimByIdPatch
    intent: Update a SIM card
    question: Can I change a SIM's customer organization?
  - id: sim_SimStatsByIdGet
    intent: Get a SIM's usage and cost
    question: How much data and SMS has a SIM used this month?
  - id: sim_SIMStatisticsDailyByIdGet
    intent: Get daily usage for a SIM
    question: Can I see a SIM's daily data usage for a date range?
  - id: sim_SimEventPagePerPageSortBySimIdAndQGet
    intent: List events for a SIM
    question: What events have happened on a SIM card?
  phrasing_ops: 12
  slug: emnify-sim-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Management of endpoint tags
  name: emnify Tag Management API
  phrasing_intents:
  - id: tagManagement_ListTagColors
    intent: List available tag colors
    question: Which colors can I use for tags?
  - id: tagManagement_ListTags
    intent: List tags
    question: What tags are registered in my organization?
  - id: tagManagement_CreateTag
    intent: Create a tag
    question: How do I create a new tag with a color?
  - id: tagManagement_DeleteTag
    intent: Delete a tag
    question: How do I delete a tag?
  - id: tagManagement_UpdateTag
    intent: Update a tag
    question: Can I rename an existing tag?
  - id: tagManagement_ListEndpointTags
    intent: List tags on an endpoint
    question: Which tags are assigned to a specific endpoint?
  - id: tagManagement_AssignTagToEndpoint
    intent: Assign a tag to an endpoint
    question: How do I tag an endpoint?
  - id: tagManagement_UnassignEndpointTag
    intent: Unassign a tag from an endpoint
    question: How do I remove a tag from an endpoint?
  phrasing_ops: 11
  slug: emnify-tagmanagement-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Management of tariff plans
  name: emnify Tariff Plans API
  phrasing_intents:
  - id: tariffPlans_OrganisationTariffPlanByOrgIdGet
    intent: List tariff plans available to an organisation
    question: Which tariff plans can my organisation choose from?
  - id: tariffPlans_GetActiveTariffPlan
    intent: Get my organisation's active tariff plan
    question: Which tariff plan is my organisation currently on?
  - id: tariffPlans_GetOrganisationActiveTariffPlan
    intent: Get another organisation's active tariff plan
    question: What tariff plan is a child organisation on?
  phrasing_ops: 3
  slug: emnify-tariffplans-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Profiles for tariffs and their configuration
  name: emnify Tariff Profiles API
  phrasing_intents:
  - id: tariffProfiles_TariffProfileGet
    intent: List tariff profiles
    question: Which tariff profiles exist in my organisation?
  - id: tariffProfiles_TariffProfilePost
    intent: Create a tariff profile
    question: How do I create a new tariff profile with a name and tariff?
  - id: tariffProfiles_TariffProfileByIdGet
    intent: Get a tariff profile
    question: What tariff profile is set up for a given profile ID?
  - id: tariffProfiles_TariffProfileByIdDelete
    intent: Delete a tariff profile
    question: Can I delete a tariff profile that endpoints still use?
  - id: tariffProfiles_TariffProfileByIdPatch
    intent: Update a tariff profile
    question: Can I rename a tariff profile or change its tariff?
  - id: tariffProfiles_TariffProfileRatezoneSelectionByTpIdAndRzIdPut
    intent: Assign a ratezone to a tariff profile
    question: How do I assign a specific ratezone to a tariff profile?
  - id: tariffProfiles_TariffProfileRatezoneSelectionByTpIdAndRzIdDelete
    intent: Remove a ratezone from a tariff profile
    question: Can I unselect a ratezone from a tariff profile?
  - id: tariffProfiles_TariffProfileOperatorBlockListOperatorGet
    intent: List blocked operators on a tariff profile
    question: Which mobile operators are blocked for a tariff profile?
  phrasing_ops: 16
  slug: emnify-tariffprofiles-api
- baseURL: https://cdn.emnify.net
  baseurl_source: spec
  description: Management of workspaces and their data
  name: emnify Workspaces API
  phrasing_intents:
  - id: workspaces_AuthenticateWorkspace
    intent: Switch to an assigned Workspace
    question: How do I get an auth token for a Workspace I've been assigned to?
  - id: workspaces_AcceptUserInvitation
    intent: Accept a Workspace invitation
    question: How do I accept an invitation to join a Workspace?
  - id: workspaces_AssignUserRoleById
    intent: Assign a role to a user in a Workspace
    question: How do I give a user a role in a Workspace?
  - id: workspaces_RemoveUserRoleById
    intent: Remove a role from a user in a Workspace
    question: How do I take a role away from a user in a Workspace?
  - id: workspaces_UpdateDefaultWorkspace
    intent: Change a user's default Workspace
    question: How do I make a different Workspace my default?
  - id: workspaces_GetAssignedWorkspaces
    intent: List the Workspaces a user belongs to
    question: Which Workspaces is a user assigned to?
  - id: workspaces_UnassignWorkspaces
    intent: Unassign a Workspace from a user
    question: How do I remove a Workspace from a user?
  - id: workspaces_UpdateWorkspaceUserStatus
    intent: Suspend or reactivate a user in a Workspace
    question: How do I suspend a user in a Workspace?
  phrasing_ops: 9
  slug: emnify-workspaces-api
- baseURL: https://cdn.emnify.net
  baseurl_source: declared
  description: Management of users and their roles
  name: emnify User Management API
  phrasing_intents:
  - id: userManagement_UserPerPageSortByQAndPageGet
    intent: List user accounts
    question: Which users are in my organisation?
  - id: userManagement_UserPerPageSortByQAndPagePost
    intent: Create a user account
    question: How do I add a new user to my organisation?
  - id: userManagement_UserStatusGet
    intent: List user statuses
    question: What statuses can a user account have?
  - id: userManagement_UserRoleGet
    intent: List user roles
    question: What roles can I assign to users?
  - id: userManagement_UserByIdGet
    intent: Get a user account
    question: How do I look up a user by ID or username?
  - id: userManagement_UserByIdDelete
    intent: Delete a user (legacy v1)
    question: Is there an older v1 endpoint for deleting a user?
  - id: userManagement_UserByIdPatch
    intent: Update a user account
    question: How do I change a user's status or name?
  - id: userManagement_UserEventPagePerPageSortByUserIdAndQGet
    intent: List events for a user
    question: What actions have been taken on a user account?
  phrasing_ops: 12
  slug: emnify-user-management-api
arazzos:
- description: Authenticate, list available operators, then add one to an endpoint's blacklist.
  name: emnify Blacklist Operator for Endpoint
  slug: emnify-blacklist-operator-for-endpoint-workflow
- description: Authenticate, read endpoint details, then read its live connectivity status.
  name: emnify Check Endpoint Connectivity
  slug: emnify-check-endpoint-connectivity-workflow
- description: Authenticate, create a tag, create an endpoint, then assign the tag to it.
  name: emnify Create and Tag Endpoint
  slug: emnify-create-and-tag-endpoint-workflow
- description: Authenticate, read the endpoint, suspend its SIM, then delete the endpoint.
  name: emnify Decommission Endpoint
  slug: emnify-decommission-endpoint-workflow
- description: Authenticate, read endpoint connectivity, then grant a temporary traffic limit extension if blocked.
  name: emnify Extend Traffic Limit When Blocked
  slug: emnify-extend-traffic-limit-when-blocked-workflow
- description: Authenticate, find a SIM by ICCID, then create an endpoint bound to that SIM.
  name: emnify Find SIM and Provision Endpoint
  slug: emnify-find-sim-and-provision-endpoint-workflow
- description: Authenticate, confirm the endpoint, then read its usage and daily usage statistics.
  name: emnify Get Endpoint Usage Statistics
  slug: emnify-get-endpoint-usage-stats-workflow
- description: Authenticate, confirm the endpoint, then retrieve its cell-tower-based location.
  name: emnify Locate Endpoint
  slug: emnify-locate-endpoint-workflow
- description: Authenticate, read organization details, then read active inclusive volumes and daily stats.
  name: emnify Organization Volume Report
  slug: emnify-organization-volume-report-workflow
- description: Authenticate, create an endpoint with a SIM, then activate that SIM.
  name: emnify Provision and Activate Endpoint
  slug: emnify-provision-and-activate-endpoint-workflow
- description: Authenticate, validate a SIM batch by its BIC, then register the batch to the workspace.
  name: emnify Register SIM Batch by BIC
  slug: emnify-register-sim-batch-workflow
- description: Authenticate, read connectivity status, then reset connectivity only when the device is stuck.
  name: emnify Reset Endpoint Connectivity When Blocked
  slug: emnify-reset-endpoint-connectivity-when-blocked-workflow
- description: Authenticate, send an SMS to an endpoint, then list the endpoint's SMS to confirm it.
  name: emnify Send SMS and Track Delivery
  slug: emnify-send-sms-and-track-delivery-workflow
- description: Authenticate, confirm the endpoint exists, then send a mobile-terminated SMS to it.
  name: emnify Send SMS to Endpoint
  slug: emnify-send-sms-to-endpoint-workflow
- description: Authenticate, read the current data quota, then set a new data quota on an endpoint.
  name: emnify Set Endpoint Data Quota
  slug: emnify-set-endpoint-data-quota-workflow
- description: Authenticate, read the current SMS quota, then assign a new SMS quota to an endpoint.
  name: emnify Set Endpoint SMS Quota
  slug: emnify-set-endpoint-sms-quota-workflow
- description: Authenticate, read a SIM, and suspend it only when it is currently Activated.
  name: emnify Suspend SIM When Active
  slug: emnify-suspend-sim-when-active-workflow
artifact_total: 128
collections:
- collection_type: postman
  name: emnify REST API
  slug: postman-emnify-api
- collection_type: open
  name: emnify REST API
  slug: open-emnify-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens API
  slug: open-emnify-subpackage-applicationtokens-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_authentication API
  slug: open-emnify-subpackage-authentication-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_automations API
  slug: open-emnify-subpackage-automations-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_cloudConnect API
  slug: open-emnify-subpackage-cloudconnect-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_customEvents API
  slug: open-emnify-subpackage-customevents-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_endpoint API
  slug: open-emnify-subpackage-endpoint-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_euicc API
  slug: open-emnify-subpackage-euicc-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_euiccOperation API
  slug: open-emnify-subpackage-euiccoperation-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_events API
  slug: open-emnify-subpackage-events-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_integrations API
  slug: open-emnify-subpackage-integrations-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_ipAddressSpaces API
  slug: open-emnify-subpackage-ipaddressspaces-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_lookups API
  slug: open-emnify-subpackage-lookups-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_operator API
  slug: open-emnify-subpackage-operator-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_organization API
  slug: open-emnify-subpackage-organization-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_passwordManagementAndActivation API
  slug: open-emnify-subpackage-passwordmanagementandactivation-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_serviceLookupsAndConfiguration API
  slug: open-emnify-subpackage-servicelookupsandconfiguration-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_serviceProfiles API
  slug: open-emnify-subpackage-serviceprofiles-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_sim API
  slug: open-emnify-subpackage-sim-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_simOperation API
  slug: open-emnify-subpackage-simoperation-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_simUnlinkedProductStatistics API
  slug: open-emnify-subpackage-simunlinkedproductstatistics-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_systemEvents API
  slug: open-emnify-subpackage-systemevents-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_tagManagement API
  slug: open-emnify-subpackage-tagmanagement-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_tariffPlans API
  slug: open-emnify-subpackage-tariffplans-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_tariffProfiles API
  slug: open-emnify-subpackage-tariffprofiles-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_userManagement API
  slug: open-emnify-subpackage-usermanagement-api
- collection_type: open
  name: emnify REST subpackage_applicationTokens subpackage_workspaces API
  slug: open-emnify-subpackage-workspaces-api
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emnify.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.emnify.com/blog
- group: design
  href: https://artifacts.apis.io/emnify/rules/emnify-rules.yml
  title: ''
  type: Spectral
  url: rules/emnify-rules.yml
- group: design
  href: https://artifacts.apis.io/emnify/rules/emnify-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/emnify-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/emnify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emnify/data-model/emnify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emnify-data-model.yml
- group: design
  href: https://artifacts.apis.io/emnify/conventions/emnify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emnify-conventions.yml
- group: start
  href: https://artifacts.apis.io/emnify/sandbox/emnify-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/emnify-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.emnify.com/developers/auth/application-tokens-v2-migration
- group: design
  href: https://artifacts.apis.io/emnify/lifecycle/emnify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emnify-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emnify/errors/emnify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emnify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emnify/conformance/emnify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emnify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emnify/llms/emnify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emnify-llms.txt
- group: agent
  href: https://artifacts.apis.io/emnify/mcp/emnify-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emnify-mcp.yml
- group: auth
  href: https://artifacts.apis.io/emnify/well-known/emnify-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emnify-portal-security.txt
- group: auth
  href: https://artifacts.apis.io/emnify/well-known/emnify-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emnify-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/emnify/well-known/emnify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emnify-well-known.yml
- group: other
  href: https://artifacts.apis.io/emnify/hosts/emnify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emnify-hosts.yml
- group: build
  href: https://artifacts.apis.io/emnify/integrations/emnify-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/emnify-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/emnify/vendors/emnify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emnify-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emnify.com/
- group: auth
  title: ''
  type: Security
  url: https://www.emnify.com/product/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.emnify.com/it/settori/media
- group: docs
  title: ''
  type: APIReference
  url: https://docs.emnify.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.emnify.com/
- group: other
  href: https://artifacts.apis.io/emnify/capabilities/emnify-capability-edges.yml
  title: emnify Business Capability Map
  type: CapabilityMap
  url: capabilities/emnify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/emnify/agentic-access/emnify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emnify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emnify/security/emnify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emnify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emnify/authentication/emnify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emnify-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/emnify/overview
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-blacklist-operator-for-endpoint-workflow.yml
  title: emnify Blacklist Operator for Endpoint
  type: Arazzo
  url: arazzo/emnify-blacklist-operator-for-endpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-check-endpoint-connectivity-workflow.yml
  title: emnify Check Endpoint Connectivity
  type: Arazzo
  url: arazzo/emnify-check-endpoint-connectivity-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-create-and-tag-endpoint-workflow.yml
  title: emnify Create and Tag Endpoint
  type: Arazzo
  url: arazzo/emnify-create-and-tag-endpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-decommission-endpoint-workflow.yml
  title: emnify Decommission Endpoint
  type: Arazzo
  url: arazzo/emnify-decommission-endpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-extend-traffic-limit-when-blocked-workflow.yml
  title: emnify Extend Traffic Limit When Blocked
  type: Arazzo
  url: arazzo/emnify-extend-traffic-limit-when-blocked-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-find-sim-and-provision-endpoint-workflow.yml
  title: emnify Find SIM and Provision Endpoint
  type: Arazzo
  url: arazzo/emnify-find-sim-and-provision-endpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-get-endpoint-usage-stats-workflow.yml
  title: emnify Get Endpoint Usage Statistics
  type: Arazzo
  url: arazzo/emnify-get-endpoint-usage-stats-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-locate-endpoint-workflow.yml
  title: emnify Locate Endpoint
  type: Arazzo
  url: arazzo/emnify-locate-endpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-organization-volume-report-workflow.yml
  title: emnify Organization Volume Report
  type: Arazzo
  url: arazzo/emnify-organization-volume-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-provision-and-activate-endpoint-workflow.yml
  title: emnify Provision and Activate Endpoint
  type: Arazzo
  url: arazzo/emnify-provision-and-activate-endpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-register-sim-batch-workflow.yml
  title: emnify Register SIM Batch by BIC
  type: Arazzo
  url: arazzo/emnify-register-sim-batch-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-reset-endpoint-connectivity-when-blocked-workflow.yml
  title: emnify Reset Endpoint Connectivity When Blocked
  type: Arazzo
  url: arazzo/emnify-reset-endpoint-connectivity-when-blocked-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-send-sms-and-track-delivery-workflow.yml
  title: emnify Send SMS and Track Delivery
  type: Arazzo
  url: arazzo/emnify-send-sms-and-track-delivery-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-send-sms-to-endpoint-workflow.yml
  title: emnify Send SMS to Endpoint
  type: Arazzo
  url: arazzo/emnify-send-sms-to-endpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-set-endpoint-data-quota-workflow.yml
  title: emnify Set Endpoint Data Quota
  type: Arazzo
  url: arazzo/emnify-set-endpoint-data-quota-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-set-endpoint-sms-quota-workflow.yml
  title: emnify Set Endpoint SMS Quota
  type: Arazzo
  url: arazzo/emnify-set-endpoint-sms-quota-workflow.yml
- group: design
  href: https://artifacts.apis.io/emnify/arazzo/emnify-suspend-sim-when-active-workflow.yml
  title: emnify Suspend SIM When Active
  type: Arazzo
  url: arazzo/emnify-suspend-sim-when-active-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.emnify.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.emnify.com
- group: docs
  title: Developers Portal
  type: Documentation
  url: https://docs.emnify.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.emnify.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emnify.com/plans-and-packages
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EMnify
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/emnify/emnify-sdk-python
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/emnify/emnify-sdk-java
- group: build
  title: emnify SDK on PyPI
  type: SDKs
  url: https://pypi.org/project/emnify-sdk/
- group: docs
  title: Python SDK API Reference
  type: Documentation
  url: https://emnify.github.io/emnify-sdk-python/autoapi/index.html
- group: docs
  title: emnify SDKs
  type: Documentation
  url: https://docs.emnify.com/developers/sdks
- group: docs
  title: Python SDK Quickstart
  type: Documentation
  url: https://docs.emnify.com/developers/sdks/python/quickstart
- group: docs
  title: Java SDK Quickstart
  type: Documentation
  url: https://docs.emnify.com/developers/sdks/java/quickstart
- group: docs
  title: Application Tokens
  type: Documentation
  url: https://docs.emnify.com/developers/auth/application-tokens
- group: docs
  title: User Credentials
  type: Documentation
  url: https://docs.emnify.com/developers/auth/user-credentials
- group: docs
  title: Multi-factor Authentication
  type: Documentation
  url: https://docs.emnify.com/developers/auth/multi-factor-authentication
- group: docs
  title: JWTs
  type: Documentation
  url: https://docs.emnify.com/developers/auth/jwts
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.emnify.com/developers/api-guidelines/rate-limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.emnify.com/developers/api-guidelines/errors
- group: design
  title: ''
  type: Pagination
  url: https://docs.emnify.com/developers/api-guidelines/collections-pagination
- group: design
  title: ''
  type: Conventions
  url: https://docs.emnify.com/developers/api-guidelines/conventions
- group: operate
  title: ''
  type: Support
  url: https://support.emnify.com/hc/en-us/requests/new
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.emnify.com/iot-security
- group: build
  title: Grafana PCAP Extractor Plugin
  type: Tools
  url: https://github.com/emnify/grafana-pcapextractor-plugin
- group: build
  title: Akamai Insights Grafana Datasource
  type: Tools
  url: https://github.com/emnify/akamai-insights-datasource
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emnify
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/emnify
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/emnify
- group: commercial
  href: https://artifacts.apis.io/emnify/plans/emnify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emnify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emnify/rate-limits/emnify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emnify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emnify/finops/emnify-finops.yml
  title: ''
  type: FinOps
  url: finops/emnify-finops.yml
created: '2026-05-25T00:00:00.000Z'
description: emnify is a cloud-native global IoT cellular connectivity provider operating its own mobile core and SuperNetwork across 540+ MNOs in 190+ countries. emnify supplies SIMs, eUICC-enabled multi-form-factor cards, and Consumer/Advanced eSIM (SGP.32) profiles to enterprise IoT deployments — fleet tracking, EV charging, point-of-sale, smart buildings, micromobility, airline crew tablets, and more. The emnify REST API, GraphQL API, and Data Streamer give programmatic control over SIMs, endpoints, service and tariff profiles, eUICC profile operations, events, SMS, callbacks, and outbound usage/event streaming to S3, Kinesis, and webhooks. NTN-IoT satellite connectivity via Skylo extends coverage beyond terrestrial cellular.
examples:
- key_count: 2
  name: emnify Authenticate Example
  slug: emnify-authenticate-example
- key_count: 2
  name: emnify List Endpoints Example
  slug: emnify-list-endpoints-example
- key_count: 2
  name: emnify List Events Example
  slug: emnify-list-events-example
- key_count: 2
  name: emnify Send Sms Example
  slug: emnify-send-sms-example
features:
- Global cellular IoT connectivity across 540+ MNOs in 190+ countries via the emnify SuperNetwork
- Multi-form-factor SIMs (2FF, 3FF, 4FF, MFF2) all eUICC-enabled by default
- Advanced IoT eSIM (SGP.32) for remote profile management on enterprise devices
- Consumer eSIM profiles deployable via MDM or QR code
- SGP.32 IoT eSIM operations — eUICC management, scheduled profile download/install/enable/disable/delete
- NTN-IoT satellite connectivity via Skylo (NB-IoT over GEO satellite, RAT 17) — SatPlus, SatSolo, CellSolo plans
- REST API with 200+ operations across 150+ paths spanning SIM, Endpoint, eUICC, SMS, Event, Service Profile, Tariff Profile, Organization, User, IP, Tag, Operator, and System resources
- GraphQL API with interactive GraphiQL IDE for flexible single-request queries
- Data Streamer for outbound event/usage streaming to AWS S3, AWS Kinesis, REST/webhook, Datadog, Salesforce, and Keen.io
- API callbacks for asynchronous Data Streamer delivery; SMS callbacks for mobile-originated SMS with JWT auth
- Application token authentication (M2M) plus user-credential auth for cross-workspace operations
- Multi-factor authentication with trusted device fingerprinting (90-day skip window)
- JWT short-lived bearer tokens with refresh-token rotation
- Workspaces — multi-tenant logical containers under one organization for complex business structures
- Single sign-on (SSO) for enterprise user administration
- Service profiles — traffic limits, operator blacklists, IMEI lock, callback configuration per device class
- Tariff profiles — geographic rate plans with per-MB, per-SMS, and per-SIM lifecycle fees
- Device policies — service and coverage policies applied at the fleet level
- Bulk endpoint operations (/api/v2/endpoint/multi) for fleet-scale create/update/delete
- Factory Test Mode (FTM) — 100 KB data and 10 SMS free per SIM for pre-production validation
- Data plans — fixed allowance, pooled allowance, pay-per-use, and volume commitment
- Automations and no-code workflows in the Portal (Zapier, event/SMS/application triggers)
- 30+ Portal reports including CDRs, daily usage, live usage, monthly invoiced SIMs, satellite, network activity, global distribution
- AWS Transit Gateway Cloud Connect for private VPC breakout; VPN breakout option
- LTE-M and NB-IoT LPWAN support with Power Save Mode (PSM) and eDRX
- Two officially supported SDKs (Python and Java) plus public MCP documentation server
- Documentation MCP server at docs.emnify.com/_mcp/server for AI client integration (Claude Code, Cursor)
- Public llms.txt and llms-full.txt feeds with inline OpenAPI fragments for AI-friendly documentation
- Standard, Business, and Enterprise support tiers with 24/7 options
finops:
- has_sources: true
  method: derived
  name: emnify Finops
  primary_unit: ''
  service_category: ''
  slug: emnify-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emnify.png
json_schemas:
- name: ApiV1UserGetResponsesContentApplicationJsonSchemaItems
  property_count: 6
  slug: emnify-api-v1-user-get-responses-content-application-json-schema-items
- name: ApiV1UserRoleGetResponsesContentApplicationJsonSchemaItems
  property_count: 2
  slug: emnify-api-v1-user-role-get-responses-content-application-json-schema-items
- name: ApiV1UserStatusGetResponsesContentApplicationJsonSchemaItems
  property_count: 2
  slug: emnify-api-v1-user-status-get-responses-content-application-json-schema-items
- name: ApiV1UserUserIdEventGetResponsesContentApplicationJsonSchemaItems
  property_count: 9
  slug: emnify-api-v1-user-user-id-event-get-responses-content-application-json-schema-items
- name: emnify Endpoint
  property_count: 15
  slug: emnify-endpoint
- name: emnify Event
  property_count: 12
  slug: emnify-event
- name: emnify SIM
  property_count: 14
  slug: emnify-sim
- name: User management_UserByIdGet_Response_200
  property_count: 8
  slug: emnify-user-management-user-by-id-get-response-200
- name: User management_UserPerPageSortByQAndPagePost_Response_201
  property_count: 0
  slug: emnify-user-management-user-per-page-sort-by-qand-page-post-response-201
json_structures:
- name: emnify Endpoint Structure
  property_count: 12
  slug: emnify-endpoint-structure
- name: emnify Sim Structure
  property_count: 13
  slug: emnify-sim-structure
jsonld:
- class_count: 0
  name: Emnify Context
  property_count: 9
  slug: emnify-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.emnify.com.
  name: emnify MCP Server
  slug: emnify-mcp-yml
modified: '2026-09-16'
name: emnify
nav: Providers
network: true
overview: 'emnify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Application Tokens API, Authentication API, Cloud Connect API, and 21 more. Tagged areas include IoT, Cellular Connectivity, IoT SIM, eSIM, and Consumer eSIM.


  The emnify catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  emnify''s developer surface includes engineering blog, sandbox, API reference, authentication, developer portal, documentation, getting-started guide, and 71 more developer resources.'
plans:
- name: emnify Plans Pricing
  plan_count: 0
  slug: emnify-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: emnify Rate Limits
  slug: emnify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: emnify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: emnify-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: emnify API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 7
  slug: emnify-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.4
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.27
  coverage:
    artifact_dirs: 45
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 81.1
    developer_ergonomics: 82.7
    discoverability: 78.3
    operational_transparency: 42.9
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/emnify/emnify-2026-06-20T180637.png
security:
- kind: authentication
  name: emnify Authentication
  slug: emnify-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: emnify Domain Security
  slug: emnify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: emnify-create-and-manage-data-stream
  slug: emnify-create-and-manage-data-stream
  url: https://artifacts.apis.io/emnify/skills/emnify-create-and-manage-data-stream.md
- name: emnify-create-and-retrieve-endpoint
  slug: emnify-create-and-retrieve-endpoint
  url: https://artifacts.apis.io/emnify/skills/emnify-create-and-retrieve-endpoint.md
- name: emnify-create-tariff-profile-with-ratezone
  slug: emnify-create-tariff-profile-with-ratezone
  url: https://artifacts.apis.io/emnify/skills/emnify-create-tariff-profile-with-ratezone.md
- name: emnify-manage-service-profiles
  slug: emnify-manage-service-profiles
  url: https://artifacts.apis.io/emnify/skills/emnify-manage-service-profiles.md
- name: emnify-sim-list-and-detail
  slug: emnify-sim-list-and-detail
  url: https://artifacts.apis.io/emnify/skills/emnify-sim-list-and-detail.md
slug: emnify
tags:
- IoT
- Cellular Connectivity
- IoT SIM
- eSIM
- Consumer eSIM
- SGP.32
- M2M
- NTN-IoT
- Satellite
- Super Network
- Machine-to-Machine
website: https://www.emnify.com/
---
