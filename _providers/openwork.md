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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Administrative reporting routes.
  name: Openwork Admin API
  phrasing_intents:
  - id: deleteV1AdminUsersByUserId
    intent: Delete an admin user
    question: How do I remove an admin user from Den?
  - id: patchV1AdminOrganizationsByOrganizationIdPlan
    intent: Change an organization's plan
    question: How do I upgrade an organization to a new plan?
  - id: patchV1AdminOrganizationsByOrganizationIdFreeSeats
    intent: Add free seats to an organization
    question: How do I give an organization more free seats?
  - id: getV1AdminOrganizationsByOrganizationIdCapabilities
    intent: Get an organization's capabilities
    question: What capabilities does an organization have?
  - id: putV1AdminOrganizationsByOrganizationIdCapabilities
    intent: Replace an organization's capabilities
    question: How do I change which capabilities an organization has in Den?
  - id: getV1AdminUsers
    intent: List admin users
    question: Who are the admin users in Den?
  - id: getV1AdminOrganizations
    intent: List organizations
    question: Which organizations are in Den?
  - id: getV1AdminMetrics
    intent: Load deferred admin analytics
    question: What are the deferred admin analytics like verified users and worker totals?
  phrasing_ops: 9
  slug: openwork-admin-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Organization API key management routes.
  name: Openwork API Keys API
  phrasing_intents:
  - id: getV1ApiKeys
    intent: List organization API keys
    question: Which API keys exist for my organization?
  phrasing_ops: 1
  slug: openwork-api-keys-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Auth API from Openwork — 11 operation(s) for auth.
  name: Openwork Auth API
  phrasing_intents:
  - id: getApiAuthScimV2Schemas
    intent: Get SCIM v2 schema definitions
    question: What SCIM v2 schemas does the user provisioning API support?
  - id: getApiAuthScimV2ResourceTypesGroup
    intent: Get the SCIM v2 group resource type
    question: What does the SCIM v2 group resource type look like?
  - id: getApiAuthScimV2ResourceTypes
    intent: List SCIM v2 resource types
    question: Which resource types does SCIM v2 support?
  - id: getApiAuthScimV2Groups
    intent: List SCIM v2 groups
    question: How do I list groups provisioned through SCIM v2?
  - id: postApiAuthScimV2Groups
    intent: Create a SCIM v2 group
    question: How do I create a group through SCIM v2?
  - id: getApiAuthScimV2GroupsByGroupId
    intent: Get a SCIM v2 group
    question: How do I read one group provisioned through SCIM v2?
  - id: putApiAuthScimV2GroupsByGroupId
    intent: Replace a SCIM v2 group
    question: How do I overwrite a group's display name and members in SCIM v2?
  - id: patchApiAuthScimV2GroupsByGroupId
    intent: Update a SCIM v2 group
    question: How do I change a group's name or members in SCIM v2?
  phrasing_ops: 16
  slug: openwork-auth-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Authentication API from Openwork — 19 operation(s) for authentication.
  name: Openwork Authentication API
  phrasing_intents:
  - id: getV1AuthLoginOptions
    intent: Find the next login step for an email
    question: What SSO and password options does an email address have for logging in?
  - id: postV1OauthProvidersByProviderIdClient
    intent: Save an org's own OAuth client for a provider
    question: How do I bring my own Google Workspace OAuth client instead of using OpenWork's?
  - id: getV1OauthProvidersByProviderIdClient
    intent: Get an org's OAuth client config for a provider
    question: Which OAuth client ID and redirect URI does my org use for a given provider?
  - id: getV1OauthProvidersByProviderIdConnectStart
    intent: Start connecting a member's account to a provider
    question: How do I start connecting my own account to a provider like Google Workspace?
  - id: getV1McpConnectionsGoogleWorkspaceConnectStart
    intent: Start connecting to Google Workspace
    question: How do I connect my account to Google Workspace through OpenWork?
  - id: getV1McpConnectionsMicrosoft365ConnectStart
    intent: Start connecting to Microsoft 365
    question: How do I connect my account to Microsoft 365?
  - id: getV1OauthProvidersByProviderIdConnectCallback
    intent: Handle a provider OAuth callback
    question: What does the provider redirect to after I consent to a connection?
  - id: postV1McpConnectionsDiscover
    intent: Discover requirements for an external connection URL
    question: What does an external connection URL require before I can add it?
  phrasing_ops: 23
  slug: openwork-authentication-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Agent-first provisional workspace setup routes.
  name: Openwork Bootstrap API
  phrasing_intents:
  - id: postV1BootstrapWorkspace
    intent: Create a provisional workspace for setup
    question: How do I create a workspace without an email account first?
  - id: postV1BootstrapClaimsAccept
    intent: Claim a provisional workspace
    question: How does a human claim ownership of a provisional workspace?
  phrasing_ops: 2
  slug: openwork-bootstrap-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Capability Sources API from Openwork — 25 operation(s) for capability sources.
  name: Openwork Capability Sources API
  phrasing_intents:
  - id: getV1OauthProvidersByProviderIdStatus
    intent: Check whether I'm connected to a provider
    question: Have I connected my Google Workspace account yet?
  - id: postV1OauthProvidersByProviderIdDisconnect
    intent: Disconnect my account from a provider
    question: How do I disconnect my Google Workspace account from OpenWork?
  - id: getV1CapabilitiesGoogleWorkspaceGmailMessages
    intent: Search my Gmail inbox
    question: Can I search my Gmail inbox for a keyword?
  - id: getV1CapabilitiesGoogleWorkspaceGmailMessageByMessageId
    intent: Read a Gmail message body
    question: How do I read the plain-text body of one Gmail message?
  - id: getV1CapabilitiesGoogleWorkspaceGmailAttachmentByMessageIdByAttachmentId
    intent: Download a Gmail attachment
    question: How do I download the bytes of an attachment from a Gmail message?
  - id: getV1CapabilitiesGoogleWorkspaceCalendarEvents
    intent: List my Google Calendar events
    question: What events are on my Google Calendar this week?
  - id: postV1CapabilitiesGoogleWorkspaceCalendarEvents
    intent: Create a Google Calendar event
    question: How do I schedule a meeting on my Google Calendar?
  - id: patchV1CapabilitiesGoogleWorkspaceCalendarEventByEventId
    intent: Add a Google Meet link to a calendar event
    question: How do I add a Google Meet link to an existing calendar event?
  phrasing_ops: 31
  slug: openwork-capability-sources-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Config Objects API from Openwork — 12 operation(s) for config objects.
  name: Openwork Config Objects API
  phrasing_intents:
  - id: getV1ConfigObjects
    intent: List config objects
    question: Which config objects does my organization have?
  - id: postV1ConfigObjects
    intent: Create a config object
    question: How do I create a new config object?
  - id: getV1ConfigObjectsByConfigObjectId
    intent: Get a config object
    question: What is stored in a config object?
  - id: postV1ConfigObjectsByConfigObjectIdVersions
    intent: Create a config object version
    question: How do I add a new version to a config object?
  - id: getV1ConfigObjectsByConfigObjectIdVersions
    intent: List a config object's versions
    question: Which versions exist for a config object?
  - id: getV1ConfigObjectsByConfigObjectIdVersionsByVersionId
    intent: Get a config object version
    question: What did a specific config object version contain?
  - id: getV1ConfigObjectsByConfigObjectIdVersionsLatest
    intent: Get the latest config object version
    question: What is the newest version of a config object?
  - id: postV1ConfigObjectsByConfigObjectIdArchive
    intent: Archive a config object
    question: How do I archive a config object without deleting it?
  phrasing_ops: 16
  slug: openwork-config-objects-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Connectors API from Openwork — 21 operation(s) for connectors.
  name: Openwork Connectors API
  phrasing_intents:
  - id: getV1ConnectorAccounts
    intent: List connector accounts
    question: Which connector accounts are set up for my organization?
  - id: postV1ConnectorAccounts
    intent: Create a connector account
    question: How do I install a GitHub App for my organization?
  - id: getV1ConnectorAccountsByConnectorAccountId
    intent: Get a connector account
    question: What type and status is a particular connector account?
  - id: postV1ConnectorAccountsByConnectorAccountIdDisconnect
    intent: Disconnect a connector account
    question: How do I disconnect a connector account and clean up its records?
  - id: getV1ConnectorInstances
    intent: List connector instances
    question: Which connector instances are set up for a plugin or connector account?
  - id: postV1ConnectorInstances
    intent: Create a connector instance
    question: How do I create a new connector instance for a connector account?
  - id: getV1ConnectorInstancesByConnectorInstanceId
    intent: Get a connector instance
    question: What is the current status and configuration of a connector instance?
  - id: patchV1ConnectorInstancesByConnectorInstanceId
    intent: Update a connector instance
    question: How do I rename a connector instance?
  phrasing_ops: 29
  slug: openwork-connectors-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Desktop Policies API from Openwork — 2 operation(s) for desktop policies.
  name: Openwork Desktop Policies API
  phrasing_intents:
  - id: getV1DesktopPolicies
    intent: List desktop policies
    question: Which desktop policies are configured for my organization?
  - id: postV1DesktopPolicies
    intent: Create a desktop policy
    question: How do I create a new desktop policy?
  - id: patchV1DesktopPoliciesByDesktopPolicyId
    intent: Update a desktop policy
    question: How do I change the policy settings of an existing desktop policy?
  - id: deleteV1DesktopPoliciesByDesktopPolicyId
    intent: Delete a desktop policy
    question: How do I delete a desktop policy?
  phrasing_ops: 4
  slug: openwork-desktop-policies-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Dev API from Openwork — 2 operation(s) for dev.
  name: Openwork Dev API
  phrasing_intents:
  - id: getV1DevEmails
    intent: List emails sent to V1Dev
    question: Which emails has V1Dev sent?
  - id: getV1DevEmailsLast
    intent: Get the most recent V1Dev email
    question: What was the latest email V1Dev sent?
  phrasing_ops: 2
  slug: openwork-dev-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Diagnostics API from Openwork — 2 operation(s) for diagnostics.
  name: Openwork Diagnostics API
  phrasing_intents:
  - id: getV1DiagnosticsEgress
    intent: Check the egress diagnostic target
    question: Is the operator-configured egress diagnostic target reachable?
  - id: postV1DiagnosticsEgress
    intent: Run the egress diagnostic probes
    question: Can Den reach the Diagnostics origin through HTTP, redirects and OAuth?
  - id: putV1DiagnosticsEgressToken
    intent: Set the egress diagnostic bearer token
    question: How do I store the synthetic Diagnostics bearer token?
  phrasing_ops: 3
  slug: openwork-diagnostics-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The GitHub API from Openwork — 11 operation(s) for github.
  name: Openwork GitHub API
  phrasing_intents:
  - id: postV1ConnectorsGithubInstallStart
    intent: Start a GitHub App installation
    question: How do I install a GitHub App for my organization?
  - id: postV1ConnectorsGithubInstallComplete
    intent: Complete a GitHub App installation
    question: How do I finish installing a GitHub App after the redirect?
  - id: postV1PluginsImportMcpsFromGithubUrlPreview
    intent: Preview a GitHub plugin marketplace import
    question: What skills and MCP servers would a public GitHub plugin URL bring into my marketplace?
  - id: postV1PluginsImportMcpsFromGithubUrl
    intent: Create a plugin from a GitHub URL
    question: How do I create a marketplace plugin from a public GitHub plugin URL?
  - id: getV1ConnectorInstancesByConnectorInstanceIdDiscovery
    intent: Analyze a GitHub connector target
    question: What plugin candidates does a GitHub connector target have?
  - id: getV1ConnectorInstancesByConnectorInstanceIdDiscoveryTree
    intent: List GitHub discovery tree entries
    question: What normalized folder tree does GitHub discovery use?
  - id: postV1ConnectorInstancesByConnectorInstanceIdDiscoveryApply
    intent: Apply GitHub discovery selections
    question: How do I create plugins and mappings from selected GitHub discovery candidates?
  - id: postV1ConnectorsGithubAccounts
    intent: Persist a GitHub App installation as a connector account
    question: How do I save a GitHub App installation as a connector account?
  phrasing_ops: 11
  slug: openwork-github-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Inference API from Openwork — 1 operation(s) for inference.
  name: Openwork Inference API
  phrasing_intents:
  - id: getV1Inference
    intent: Get OpenWork Models settings
    question: Are OpenWork Models enabled for my organization?
  - id: patchV1Inference
    intent: Enable or change OpenWork Models
    question: Can I turn OpenWork Models on or off for my organization?
  phrasing_ops: 2
  slug: openwork-inference-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Invitation preview, acceptance, creation, and cancellation routes.
  name: Openwork Invitations API
  phrasing_intents:
  - id: getV1OrgsInvitationsPreview
    intent: Preview an organization invitation
    question: What does an organization invitation look like before I accept it?
  - id: postV1OrgsInvitationsAccept
    intent: Accept an organization invitation
    question: How do I accept an organization invitation and switch to that workspace?
  - id: postV1Invitations
    intent: Invite someone to an organization
    question: How do I invite a teammate to my organization by email?
  - id: postV1InvitationsByInvitationIdCancel
    intent: Cancel an organization invitation
    question: How do I revoke an invitation that hasn't been accepted yet?
  phrasing_ops: 4
  slug: openwork-invitations-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Organization LLM provider catalog, configuration, and access routes.
  name: Openwork LLM Providers API
  phrasing_intents:
  - id: postV1LlmProvidersTestConnection
    intent: Test a custom LLM provider endpoint
    question: How do I check that my custom OpenAI-compatible endpoint actually serves models?
  - id: getV1LlmProviderCatalog
    intent: Browse the LLM provider catalog
    question: Which LLM providers can I configure in Den?
  - id: getV1LlmProviderCatalogByProviderId
    intent: Get one LLM provider catalog entry
    question: What models does a specific provider in the catalog support?
  - id: getV1LlmProviders
    intent: List organization LLM providers
    question: Which LLM providers are configured in my organization?
  - id: postV1LlmProviders
    intent: Create an organization LLM provider
    question: How do I add a new LLM provider to my organization?
  - id: getV1LlmProvidersByLlmProviderIdConnect
    intent: Get connect details for an LLM provider
    question: What model configuration do I need to connect to a configured LLM provider?
  - id: patchV1LlmProvidersByLlmProviderId
    intent: Update an organization LLM provider
    question: How do I change the models or API key on an existing LLM provider?
  - id: deleteV1LlmProvidersByLlmProviderId
    intent: Delete an organization LLM provider
    question: How do I remove an LLM provider from my organization?
  phrasing_ops: 9
  slug: openwork-llm-providers-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Marketplaces API from Openwork — 9 operation(s) for marketplaces.
  name: Openwork Marketplaces API
  phrasing_intents:
  - id: getV1Marketplaces
    intent: List private marketplaces
    question: Which private marketplaces does my organization have access to?
  - id: postV1Marketplaces
    intent: Create a private marketplace
    question: How do I create a private marketplace for my organization?
  - id: getV1MarketplacesByMarketplaceId
    intent: Get a private marketplace
    question: What are the details of one private marketplace I can view?
  - id: patchV1MarketplacesByMarketplaceId
    intent: Update a private marketplace
    question: How do I rename or relabel a private marketplace?
  - id: postV1MarketplacesByMarketplaceIdArchive
    intent: Archive a private marketplace
    question: How do I archive a private marketplace without touching membership history?
  - id: postV1MarketplacesByMarketplaceIdRestore
    intent: Restore an archived private marketplace
    question: How do I restore an archived marketplace?
  - id: getV1MarketplacesByMarketplaceIdPlugins
    intent: List a marketplace's plugins
    question: Which plugins are installed on a private marketplace?
  - id: postV1MarketplacesByMarketplaceIdPlugins
    intent: Add a plugin to a marketplace
    question: How do I add a plugin to a private marketplace?
  phrasing_ops: 13
  slug: openwork-marketplaces-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Openwork — 3 operation(s) for mcp.
  name: Openwork Mcp API
  phrasing_intents:
  - id: getMcpWellKnownOauthProtectedResource
    intent: Get the MCP OAuth protected resource
    question: Where is the well-known OAuth configuration for the MCP server?
  - id: getMcpAgentWellKnownOauthProtectedResource
    intent: Get the agent OAuth protected resource
    question: Where is the agent's .well-known OAuth protected resource?
  - id: getMcpAdminWellKnownOauthProtectedResource
    intent: Get the admin OAuth protected resource
    question: Where is the admin's .well-known OAuth protected resource?
  phrasing_ops: 3
  slug: openwork-mcp-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Organization member management routes.
  name: Openwork Members API
  phrasing_intents:
  - id: postV1MembersByMemberIdRole
    intent: Change a member's role
    question: How do I promote a member to admin?
  - id: postV1MembersByMemberIdTransferOwnership
    intent: Transfer workspace ownership
    question: How do I hand over workspace ownership to another member?
  - id: deleteV1MembersByMemberId
    intent: Remove an organization member
    question: How do I remove a member from the organization?
  phrasing_ops: 3
  slug: openwork-members-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Memory API from Openwork — 3 operation(s) for memory.
  name: Openwork Memory API
  phrasing_intents:
  - id: postV1Memory
    intent: Save a human-confirmed memory
    question: How do I save a memory I confirmed with a colleague?
  - id: getV1Memory
    intent: List my saved memories with provenance
    question: Which memories have I saved and where did each one come from?
  - id: getV1MemorySearch
    intent: Search my memories by keyword
    question: Can I search my memories with a natural-language query?
  - id: deleteV1MemoryById
    intent: Delete one of my memories
    question: How do I delete a memory I saved by mistake?
  phrasing_ops: 4
  slug: openwork-memory-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Top-level organization creation and context routes.
  name: Openwork Organizations API
  phrasing_intents:
  - id: patchV1Org
    intent: Update organization settings
    question: How do I change the allowed desktop versions for my organization?
  - id: getV1Org
    intent: Get my active organization
    question: Which organization is my session signed into?
  - id: getV1BrandAssetsByOrganizationIdByKindByVersion
    intent: Get an organization brand asset
    question: Where can I download my organization's logo?
  - id: postV1OrgBrandAssets
    intent: Upload the organization's wordmark and app icon
    question: Can I upload my organization's wordmark and app icon to Den?
  - id: postV1OrgsByOrganizationIdInstallLinks
    intent: Create an organization install link
    question: How do I generate a shareable desktop install link for my organization?
  - id: getV1InstallConfig
    intent: Resolve install-link configuration
    question: What setup details come with a valid install link token?
  - id: postV1InstallConnectPreview
    intent: Preview a desktop connection
    question: Can I check a connection code without using it?
  - id: postV1InstallConnectExchange
    intent: Accept a desktop connection
    question: How do I accept a desktop connection code?
  phrasing_ops: 9
  slug: openwork-organizations-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Plugins API from Openwork — 10 operation(s) for plugins.
  name: Openwork Plugins API
  phrasing_intents:
  - id: getV1Plugins
    intent: List plugins
    question: Which plugins can I see in my organization?
  - id: postV1Plugins
    intent: Create a plugin
    question: How do I create a plugin and publish it to the marketplace in one request?
  - id: getV1PluginsByPluginId
    intent: Get a plugin
    question: What metadata does a plugin have?
  - id: patchV1PluginsByPluginId
    intent: Update a plugin's metadata
    question: Can I rename a plugin or change its description?
  - id: postV1PluginsByPluginIdArchive
    intent: Archive a plugin
    question: How do I archive a plugin without touching its memberships?
  - id: postV1PluginsByPluginIdRestore
    intent: Restore an archived plugin
    question: Can I restore a plugin I archived?
  - id: getV1PluginsByPluginIdConfigObjects
    intent: List a plugin's config objects
    question: Which config objects are members of a plugin?
  - id: postV1PluginsByPluginIdConfigObjects
    intent: Add a config object to a plugin
    question: How do I add a config object to a plugin?
  phrasing_ops: 14
  slug: openwork-plugins-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Register API from Openwork — 1 operation(s) for register.
  name: Openwork Register API
  phrasing_intents:
  - id: postRegister
    intent: Register a new Den user
    question: How do I sign up a new user for Den?
  phrasing_ops: 1
  slug: openwork-register-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Resources API from Openwork — 1 operation(s) for resources.
  name: Openwork Resources API
  phrasing_intents:
  - id: getV1Resources
    intent: Get a snapshot of accessible cloud resources
    question: Which cloud resources can my organization see?
  phrasing_ops: 1
  slug: openwork-resources-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Organization custom role management routes.
  name: Openwork Roles API
  phrasing_intents:
  - id: postV1Roles
    intent: Create a custom organization role
    question: How do I define a new role with a custom permission map for my organization?
  - id: patchV1RolesByRoleId
    intent: Update a custom organization role
    question: Can I rename a role and have the change apply to everyone who holds it?
  - id: deleteV1RolesByRoleId
    intent: Delete a custom organization role
    question: How do I remove a role that no one is using anymore?
  phrasing_ops: 3
  slug: openwork-roles-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Organization SCIM connector management routes.
  name: Openwork SCIM API
  phrasing_intents:
  - id: getV1Scim
    intent: Get the organization's SCIM connection
    question: What SCIM base URL and group-to-team mapping does my organization use?
  - id: patchV1Scim
    intent: Change how SCIM groups map to teams
    question: Can I make provisioned SCIM groups create their own teams instead of just storing metadata?
  - id: deleteV1Scim
    intent: Delete the organization's SCIM connection
    question: How do I disconnect SCIM provisioning for my organization?
  - id: postV1ScimReconcile
    intent: Reconcile SCIM-managed identities
    question: How do I check for drift between SCIM-managed identities and organization membership?
  phrasing_ops: 4
  slug: openwork-scim-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Organization skill hub management and access routes.
  name: Openwork Skill Hubs API
  phrasing_intents:
  - id: postV1SkillHubs
    intent: Create a skill hub
    question: How do I group skills into a hub?
  - id: getV1SkillHubs
    intent: List skill hubs
    question: Which skill hubs can I access?
  - id: patchV1SkillHubsBySkillHubId
    intent: Rename or redescribe a skill hub
    question: Can I rename an existing skill hub?
  - id: deleteV1SkillHubsBySkillHubId
    intent: Delete a skill hub
    question: How do I delete a skill hub?
  - id: postV1SkillHubsBySkillHubIdSkills
    intent: Add a skill to a hub
    question: How do I make an existing skill discoverable in a hub?
  - id: deleteV1SkillHubsBySkillHubIdSkillsBySkillId
    intent: Remove a skill from a hub
    question: How do I take a skill out of a hub?
  - id: postV1SkillHubsBySkillHubIdAccess
    intent: Grant a member or team access to a hub
    question: How do I give a team access to a skill hub?
  - id: deleteV1SkillHubsBySkillHubIdAccessByAccessId
    intent: Revoke a hub access entry
    question: How do I revoke one person's access to a hub?
  phrasing_ops: 8
  slug: openwork-skill-hubs-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Organization skill authoring and sharing routes.
  name: Openwork Skills API
  phrasing_intents:
  - id: postV1Skills
    intent: Create a skill
    question: How do I add a new skill from markdown?
  - id: getV1Skills
    intent: List skills
    question: Which skills can I view in Den?
  - id: deleteV1SkillsBySkillId
    intent: Delete a skill
    question: How do I delete a skill I no longer need?
  - id: patchV1SkillsBySkillId
    intent: Update a skill
    question: How do I edit the markdown of an existing skill?
  phrasing_ops: 4
  slug: openwork-skills-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Organization single sign-on connector management routes.
  name: Openwork SSO API
  phrasing_intents:
  - id: getV1Sso
    intent: Get the organization's SSO connection
    question: What SSO connection is set up for my organization?
  - id: deleteV1Sso
    intent: Remove the organization's SSO connection
    question: How do I turn off SSO for my organization?
  - id: postV1SsoSaml
    intent: Register a SAML SSO provider
    question: How do I set up SAML single sign-on for my organization?
  - id: postV1SsoOidc
    intent: Register an OIDC SSO provider
    question: How do I connect an OIDC identity provider for SSO?
  - id: getV1SsoMetadata
    intent: Get SAML service provider metadata
    question: Where do I get the SAML SP metadata for my organization?
  - id: postV1SsoRequestDomainVerification
    intent: Request an SSO domain verification token
    question: How do I verify my domain for SSO?
  - id: postV1SsoVerifyDomain
    intent: Verify the SSO domain
    question: How do I confirm my domain is verified for SSO?
  phrasing_ops: 7
  slug: openwork-sso-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Service health and operational routes.
  name: Openwork System API
  phrasing_intents:
  - id: getHealth
    intent: Check the den-api health
    question: Is the den-api up and responding?
  - id: getReady
    intent: Check den-api readiness
    question: Is the den-api ready to serve requests?
  - id: getV1AppVersion
    intent: Get supported desktop app versions
    question: Which desktop app versions does the API support?
  phrasing_ops: 3
  slug: openwork-system-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Organization team management routes.
  name: Openwork Teams API
  phrasing_intents:
  - id: postV1Teams
    intent: Create a team
    question: How do I create a team inside an organization?
  - id: patchV1TeamsByTeamId
    intent: Rename or reassign team members
    question: How do I rename an existing team?
  - id: deleteV1TeamsByTeamId
    intent: Delete a team
    question: How do I delete a team and remove its hub-access records?
  phrasing_ops: 3
  slug: openwork-teams-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Telemetry event ingestion and adoption analytics.
  name: Openwork Telemetry API
  phrasing_intents:
  - id: postV1TelemetryIngest
    intent: Send telemetry events from the app or workers
    question: How do I send telemetry events from my OpenWork app or workers?
  - id: getV1TelemetryDimensions
    intent: List unique values for a telemetry dimension
    question: What project labels are available for the project selector?
  - id: getV1TelemetryAdoption
    intent: Get org adoption metrics
    question: How many members does my organization have, and how many invites are pending?
  - id: getV1TelemetryAnalytics
    intent: Get Layer 1 and Layer 2 usage analytics
    question: How many members are using AI in my org, and how often?
  phrasing_ops: 4
  slug: openwork-telemetry-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Current user and membership routes.
  name: Openwork Users API
  phrasing_intents:
  - id: getV1Me
    intent: Get the current user
    question: Who am I signed in as?
  - id: getV1MeOrgs
    intent: List organizations I belong to
    question: Which organizations can I see?
  - id: postV1MeSendDownloadLink
    intent: Email me the desktop app download link
    question: Can I get a link to download the OpenWork desktop app?
  - id: patchV1MeProfile
    intent: Update my display name
    question: How do I change my display name?
  - id: getV1MeDesktopConfig
    intent: Get desktop app restrictions
    question: What desktop app restrictions apply to me?
  phrasing_ops: 5
  slug: openwork-users-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The Webhooks API from Openwork — 2 operation(s) for webhooks.
  name: Openwork Webhooks API
  phrasing_intents:
  - id: postV1WebhooksConnectorsGithub
    intent: Receive GitHub App webhook payloads
    question: How does Den verify a GitHub App webhook signature?
  - id: postV1WebhooksTelegramByConnectionId
    intent: Receive Telegram bot webhook updates
    question: How does Den verify Telegram bot webhook updates?
  phrasing_ops: 2
  slug: openwork-webhooks-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: The .well Known API from Openwork — 8 operation(s) for .well known.
  name: Openwork .well Known API
  phrasing_intents:
  - id: getWellKnownOauthAuthorizationServerApiAuth
    intent: Get the OAuth authorization server URL for API auth
    question: Where is the OAuth authorization server for API authentication?
  - id: getWellKnownOpenidConfigurationApiAuth
    intent: Get the OpenID configuration for API auth
    question: Where can I find the OpenID configuration for API authentication?
  - id: getWellKnownOauthAuthorizationServer
    intent: Get the OAuth authorization server URL
    question: Where is the OAuth authorization server for the Den platform?
  - id: getWellKnownOpenidConfiguration
    intent: Get the OpenID configuration
    question: Where is the OpenID configuration document?
  - id: getWellKnownOauthProtectedResource
    intent: Get the OAuth protected resource URL
    question: Which resource URL should my client protect with an access token?
  - id: getWellKnownOauthProtectedResourceMcp
    intent: Get the MCP protected resource URL
    question: Where is the protected resource for MCP agents?
  - id: getWellKnownOauthProtectedResourceMcpAgent
    intent: Discover the OAuth protected resource for MCP agents
    question: Where can an MCP agent find its OAuth protected resource metadata?
  - id: getWellKnownOauthProtectedResourceMcpAdmin
    intent: Get the well-known endpoint for MCP admins
    question: Where should an MCP admin discover the protected resource path?
  phrasing_ops: 8
  slug: openwork-well-known-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Worker heartbeat and activity reporting routes.
  name: Openwork Worker Activity API
  phrasing_intents:
  - id: postV1WorkersByIdActivityHeartbeat
    intent: Record a worker's heartbeat
    question: How does a worker report its health to Den?
  phrasing_ops: 1
  slug: openwork-worker-activity-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Worker runtime inspection and upgrade routes.
  name: Openwork Worker Runtime API
  phrasing_intents:
  - id: getV1WorkersByIdRuntime
    intent: Get a worker's runtime status
    question: Is my worker running the latest runtime version?
  - id: postV1WorkersByIdRuntimeUpgrade
    intent: Upgrade a worker's runtime
    question: How do I upgrade a worker to the latest runtime?
  phrasing_ops: 2
  slug: openwork-worker-runtime-api
- baseURL: https://api.openworklabs.com
  baseurl_source: declared
  description: Worker lifecycle, billing, and runtime routes.
  name: Openwork Workers API
  phrasing_intents:
  - id: postV1WorkersByIdActivityHeartbeat
    intent: Send a worker heartbeat
    question: How does a worker report its health to Den?
  - id: getV1Workers
    intent: List workers
    question: Which workers belong to my organization?
  - id: postV1Workers
    intent: Create a worker
    question: How do I create a local or cloud worker?
  - id: getV1WorkersById
    intent: Get a worker
    question: What state is a specific worker in?
  - id: patchV1WorkersById
    intent: Rename a worker
    question: Can I rename a worker I created?
  - id: deleteV1WorkersById
    intent: Delete a worker
    question: How do I delete a worker and clean up its tokens?
  - id: postV1WorkersByIdTokens
    intent: Get connection tokens for a worker
    question: How do I connect to an existing worker?
  - id: getV1WorkersByIdRuntime
    intent: Get a worker's runtime status
    question: What runtime version and status does a worker report?
  phrasing_ops: 9
  slug: openwork-workers-api
artifact_total: 86
asyncapis:
- description: ''
  name: Openwork Webhooks
  slug: openwork-webhooks
collections:
- collection_type: open
  name: Den Admin API
  slug: open-openwork-admin-api
- collection_type: open
  name: Den Admin API Keys API
  slug: open-openwork-api-keys-api
- collection_type: open
  name: Den Admin Auth API
  slug: open-openwork-auth-api
- collection_type: open
  name: Den Admin Authentication API
  slug: open-openwork-authentication-api
- collection_type: open
  name: Den Admin Bootstrap API
  slug: open-openwork-bootstrap-api
- collection_type: open
  name: Den Admin Capability Sources API
  slug: open-openwork-capability-sources-api
- collection_type: open
  name: Den Admin Config Objects API
  slug: open-openwork-config-objects-api
- collection_type: open
  name: Den Admin Connectors API
  slug: open-openwork-connectors-api
- collection_type: open
  name: Den Admin Desktop Policies API
  slug: open-openwork-desktop-policies-api
- collection_type: open
  name: Den Admin Dev API
  slug: open-openwork-dev-api
- collection_type: open
  name: Den Admin Diagnostics API
  slug: open-openwork-diagnostics-api
- collection_type: open
  name: Den Admin GitHub API
  slug: open-openwork-github-api
- collection_type: open
  name: Den Admin Inference API
  slug: open-openwork-inference-api
- collection_type: open
  name: Den Admin Invitations API
  slug: open-openwork-invitations-api
- collection_type: open
  name: Den Admin LLM Providers API
  slug: open-openwork-llm-providers-api
- collection_type: open
  name: Den Admin Marketplaces API
  slug: open-openwork-marketplaces-api
- collection_type: open
  name: Den Admin Mcp API
  slug: open-openwork-mcp-api
- collection_type: open
  name: Den Admin Members API
  slug: open-openwork-members-api
- collection_type: open
  name: Den Admin Memory API
  slug: open-openwork-memory-api
- collection_type: open
  name: Den Admin Organizations API
  slug: open-openwork-organizations-api
- collection_type: open
  name: Den Admin Plugins API
  slug: open-openwork-plugins-api
- collection_type: open
  name: Den Admin Register API
  slug: open-openwork-register-api
- collection_type: open
  name: Den Admin Resources API
  slug: open-openwork-resources-api
- collection_type: open
  name: Den Admin Roles API
  slug: open-openwork-roles-api
- collection_type: open
  name: Den Admin SCIM API
  slug: open-openwork-scim-api
- collection_type: open
  name: Den Admin Skill Hubs API
  slug: open-openwork-skill-hubs-api
- collection_type: open
  name: Den Admin Skills API
  slug: open-openwork-skills-api
- collection_type: open
  name: Den Admin SSO API
  slug: open-openwork-sso-api
- collection_type: open
  name: Den Admin System API
  slug: open-openwork-system-api
- collection_type: open
  name: Den Admin Teams API
  slug: open-openwork-teams-api
- collection_type: open
  name: Den Admin Telemetry API
  slug: open-openwork-telemetry-api
- collection_type: open
  name: Den Admin Users API
  slug: open-openwork-users-api
- collection_type: open
  name: Den Admin Webhooks API
  slug: open-openwork-webhooks-api
- collection_type: open
  name: Den Admin .well Known API
  slug: open-openwork-well-known-api
- collection_type: open
  name: Den Admin Worker Activity API
  slug: open-openwork-worker-activity-api
- collection_type: open
  name: Den Admin Worker Runtime API
  slug: open-openwork-worker-runtime-api
- collection_type: open
  name: Den Admin Workers API
  slug: open-openwork-workers-api
common:
- group: commercial
  href: https://artifacts.apis.io/openwork/plans/openwork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openwork-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/openwork/capabilities/openwork-capability-edges.yml
  title: Openwork Business Capability Map
  type: CapabilityMap
  url: capabilities/openwork-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/different-ai/openwork/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/different-ai/openwork/blob/dev/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/different-ai/openwork/blob/dev/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/different-ai/openwork/blob/dev/CONTRIBUTING.md
- group: other
  href: https://artifacts.apis.io/openwork/overlays/openwork-den-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openwork-den-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/openwork/security/openwork-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openwork-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openwork/security/openwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwork-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openwork/authentication/openwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openwork-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://openworklabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://openworklabs.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://openworklabs.com/docs/api-reference
- group: start
  title: ''
  type: SignUp
  url: https://app.openworklabs.com
- group: commercial
  title: ''
  type: Pricing
  url: https://openworklabs.com/pricing
- group: other
  title: ''
  type: Download
  url: https://openworklabs.com/download
- group: other
  title: ''
  type: Enterprise
  url: https://openworklabs.com/enterprise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openworklabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openworklabs.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/different-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/different-ai/openwork
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/different-ai/openwork/releases
- group: agent
  href: https://artifacts.apis.io/openwork/llms/openwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openwork-llms.txt
- group: agent
  href: https://artifacts.apis.io/openwork/well-known/openwork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openwork-well-known.yml
- group: auth
  href: https://artifacts.apis.io/openwork/scopes/openwork-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openwork-scopes.yml
- group: agent
  href: https://artifacts.apis.io/openwork/mcp/openwork-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openwork-mcp.yml
- group: design
  href: https://artifacts.apis.io/openwork/conformance/openwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openwork-conformance.yml
- group: auth
  href: https://artifacts.apis.io/openwork/security/openwork-trust-center.yml
  title: ''
  type: Compliance
  url: security/openwork-trust-center.yml
- group: design
  href: https://artifacts.apis.io/openwork/errors/openwork-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openwork-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openwork/lifecycle/openwork-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openwork-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openwork/conventions/openwork-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openwork-conventions.yml
- group: design
  href: https://artifacts.apis.io/openwork/data-model/openwork-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openwork-data-model.yml
- group: build
  href: https://artifacts.apis.io/openwork/packages/openwork-packages.yml
  title: ''
  type: Packages
  url: packages/openwork-packages.yml
- group: build
  href: https://artifacts.apis.io/openwork/packages/openwork-packages.yml
  title: ''
  type: SDKs
  url: packages/openwork-packages.yml
- group: operate
  href: https://artifacts.apis.io/openwork/changelog/openwork-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openwork-changelog.yml
- group: design
  href: https://artifacts.apis.io/openwork/asyncapi/openwork-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openwork-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/openwork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/different-ai/openwork/blob/70c948c2abfc9b875c2971c6306c1603ac62f587/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/openwork/terms/openwork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openwork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openwork/privacy/openwork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openwork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openwork/compliance/openwork-compliance.yml
  title: ''
  type: Attestations
  url: compliance/openwork-compliance.yml
- group: other
  href: https://artifacts.apis.io/openwork/eligibility/openwork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openwork-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openwork/ai-preferences/openwork-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openwork-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openwork/data-license/openwork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openwork-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://openworklabs.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: OpenWork is an open-source, enterprise-ready alternative to Claude Cowork — a desktop application and agent runtime, built as a GUI for OpenCode, that lets people work on their local files with AI agents using any of 50+ model providers and their own keys. Teams package skills, MCP servers, plugins, and configs into shareable one-click setups, and administer rollout, SSO, audit, and policy through OpenWork Den, the cloud control plane. The Den API (OpenAPI 3.1, 214 operations) exposes organizations, members, roles, SSO and SCIM provisioning, connectors, capability sources, LLM providers, workers, marketplaces, plugins, and MCP connections, secured by session bearer tokens and organization API keys with an OAuth 2.0 / OIDC authorization server.
finops:
- has_sources: true
  method: derived
  name: Openwork Finops
  primary_unit: up to 5 users
  service_category: ''
  slug: openwork-finops
  template: false
image: https://openworklabs.com/og-image-clean.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.openworklabs.com.
  name: OpenWork MCP
  slug: openwork-mcp
modified: '2026-07-20'
name: Openwork
nav: Providers
network: true
overview: 'Openwork publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Admin API, API Keys API, Auth API, and 34 more. Tagged areas include Company, AI Agents, Open Source, Desktop, and Agent Runtime.


  The Openwork catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Openwork''s developer surface includes authentication, documentation, API reference, signup flow, pricing, changelog, and 39 more developer resources.'
plans:
- name: Openwork Plans Pricing
  plan_count: 3
  slug: openwork-plans-pricing
- name: Openwork Price Estimates
  plan_count: 0
  slug: openwork-price-estimates
random_paper: 5
rules:
- authorship: provider
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Openwork — openwork rules
  rule_count: 5
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 6
  slug: openwork-openwork-spectral-rules
scopes:
- name: Openwork Scopes
  scope_count: 6
  slug: openwork-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.95
  coverage:
    artifact_dirs: 38
    catalog_earned: 67.0
    catalog_earned_first_party: 27.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 50.0
    contract_quality: 60.7
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 65.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/openwork/openwork-2026-08-17T124245.png
security:
- kind: authentication
  name: Openwork Authentication
  slug: openwork-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Openwork Domain Security
  slug: openwork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Openwork Trust Center
  slug: openwork-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: openwork-connect-external-mcp
  slug: openwork-connect-external-mcp
  url: https://artifacts.apis.io/openwork/skills/openwork-connect-external-mcp.md
- name: openwork-manage-org-members
  slug: openwork-manage-org-members
  url: https://artifacts.apis.io/openwork/skills/openwork-manage-org-members.md
slug: openwork
tags:
- Company
- AI Agents
- Open Source
- Desktop
- Agent Runtime
- MCP
- Control Plane
- SSO
- SCIM
- Developer Tools
website: https://openworklabs.com
---
