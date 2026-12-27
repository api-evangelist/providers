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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 96
  human_in_the_loop: 5
  name: WorkOS Agentic Access
  operation_count: 172
  slug: workos-agentic-access
  summary_line: 172 operations · 96 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Endpoints for the Admin Portal API.
  name: WorkOS Admin Portal API
  phrasing_intents:
  - id: PortalSessionsController_create
    intent: Generate an Admin Portal link
    question: How do I give an admin a link to set up SSO in the Admin Portal?
  phrasing_ops: 1
  slug: workos-admin-portal-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage API keys for environments.
  name: WorkOS API Keys API
  phrasing_intents:
  - id: ApiKeysController_validateApiKey
    intent: Validate an API key value
    question: How do I check whether an API key value is valid?
  - id: ApiKeysController_delete
    intent: Delete an API key
    question: How do I permanently revoke an API key?
  - id: UserApiKeysController_list
    intent: List API keys owned by a user
    question: Which API keys does a particular user own?
  - id: UserApiKeysController_create
    intent: Create an API key for a user
    question: How do I generate a new API key for a user?
  phrasing_ops: 4
  slug: workos-api-keys-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage client secrets for Connect Applications.
  name: WorkOS Application.client Secrets API
  phrasing_intents:
  - id: ApplicationCredentialsController_list
    intent: List a Connect app's client secrets
    question: Which client secrets have been issued for my Connect application?
  - id: ApplicationCredentialsController_create
    intent: Create a client secret for a Connect app
    question: How do I generate a new client secret for my Connect application?
  - id: ApplicationCredentialsController_delete
    intent: Revoke a Connect client secret
    question: How do I revoke a leaked client secret for my Connect app?
  phrasing_ops: 3
  slug: workos-application-client-secrets-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage Connect Applications.
  name: WorkOS Applications API
  phrasing_intents:
  - id: ApplicationsController_list
    intent: List Connect applications
    question: Which OAuth and M2M applications exist in my organization?
  - id: ApplicationsController_create
    intent: Create a Connect application
    question: How do I create an OAuth application for my SaaS?
  - id: ApplicationsController_find
    intent: Get a Connect application
    question: What redirect URIs and scopes does a specific Connect application have?
  - id: ApplicationsController_update
    intent: Update a Connect application
    question: How do I change the redirect URIs of an OAuth application?
  - id: ApplicationsController_delete
    intent: Delete a Connect application
    question: How do I remove a Connect application I no longer use?
  phrasing_ops: 5
  slug: workos-applications-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Create and query audit log events.
  name: WorkOS Audit Logs API
  phrasing_intents:
  - id: AuditLogValidatorsController_list
    intent: List audit log actions
    question: Which actions are audited in my environment?
  - id: AuditLogValidatorVersionsController_create
    intent: Create an audit log schema
    question: How do I validate incoming audit events for a new action?
  - id: AuditLogValidatorVersionsController_schemas
    intent: List schemas for an audit action
    question: What schema is used to validate events for a given audit action?
  - id: AuditLogEventsController_create
    intent: Record an audit log event
    question: How do I record a login or change as an audit event?
  - id: AuditLogExportsController_exports
    intent: Export audit log events
    question: How do I export audit logs for a date range?
  - id: AuditLogExportsController_export
    intent: Get an audit log export
    question: Where do I download an audit log export?
  - id: AuditLogsRetentionController_auditLogsRetention
    intent: Get audit log retention
    question: How long are audit log events kept?
  - id: AuditLogsRetentionController_updateAuditLogsRetention
    intent: Set audit log retention
    question: How long should audit log events be retained?
  phrasing_ops: 8
  slug: workos-audit-logs-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Authorization and access control.
  name: WorkOS Authorization API
  phrasing_intents:
  - id: AuthorizationController_check
    intent: Check whether a user has a permission
    question: Can I check if a user has a given permission on a resource?
  - id: AuthorizationController_listResourcesForMembership
    intent: List resources a membership can access
    question: What projects can a user access in a workspace?
  - id: AuthorizationController_listEffectivePermissions
    intent: List a membership's effective permissions on a resource
    question: What permissions does a membership have on a resource, including inherited ones?
  - id: AuthorizationController_listEffectivePermissionsByExternalId
    intent: List effective permissions on a resource
    question: Which permissions does a membership have on a resource, including inherited ones?
  - id: AuthorizationRoleAssignmentsController_listRoleAssignments
    intent: List role assignments for a membership
    question: Which roles have been assigned to a user across the organization?
  - id: AuthorizationRoleAssignmentsController_assignRole
    intent: Assign a role to a membership on a resource
    question: How do I give a user a role on a specific resource?
  - id: AuthorizationRoleAssignmentsController_removeRoleByCriteria
    intent: Remove a role assignment by role slug and resource
    question: How do I revoke a role from a membership on a specific resource?
  - id: AuthorizationRoleAssignmentsController_removeRoleById
    intent: Remove a role assignment by ID
    question: How do I remove a specific role assignment by its ID?
  phrasing_ops: 34
  slug: workos-authorization-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage SSO connections.
  name: WorkOS Connections API
  phrasing_intents:
  - id: ConnectionsController_list
    intent: List SSO connections
    question: Which SSO connections have I set up?
  - id: ConnectionsController_find
    intent: Get an SSO connection
    question: What are the details of one SSO connection?
  - id: ConnectionsController_delete
    intent: Delete an SSO connection
    question: Can I permanently delete an SSO connection?
  phrasing_ops: 3
  slug: workos-connections-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage directories.
  name: WorkOS Directories API
  phrasing_intents:
  - id: DirectoriesController_list
    intent: List directories
    question: Which directories are set up in my organization?
  - id: DirectoriesController_find
    intent: Get a directory
    question: What are the details of one directory?
  - id: DirectoriesController_deleteDirectory
    intent: Delete a directory
    question: How do I permanently delete a directory?
  phrasing_ops: 3
  slug: workos-directories-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage directory groups.
  name: WorkOS Directory Groups API
  phrasing_intents:
  - id: DirectoryGroupsController_list
    intent: List directory groups
    question: Which groups exist in a directory?
  - id: DirectoryGroupsController_find
    intent: Get a directory group
    question: What are the details of one directory group?
  phrasing_ops: 2
  slug: workos-directory-groups-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage directory users.
  name: WorkOS Directory Users API
  phrasing_intents:
  - id: DirectoryUsersController_list
    intent: List users in a directory
    question: Which users exist in a WorkOS directory?
  - id: DirectoryUsersController_find
    intent: Get a directory user
    question: What are the details of one directory user?
  phrasing_ops: 2
  slug: workos-directory-users-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Query events and event streams.
  name: WorkOS Events API
  phrasing_intents:
  - id: EventsController_list
    intent: List directory sync events
    question: Which directory sync events have been fired in my tenant?
  phrasing_ops: 1
  slug: workos-events-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage feature flags.
  name: WorkOS Feature Flags API
  phrasing_intents:
  - id: FeatureFlagsController_list
    intent: List feature flags
    question: Which feature flags are currently enabled in my environment?
  - id: FeatureFlagsController_findBySlug
    intent: Get a feature flag by slug
    question: How do I check the status of one feature flag?
  - id: FeatureFlagsController_disableFlag
    intent: Disable a feature flag
    question: How do I turn off a feature flag in production?
  - id: FeatureFlagsController_enableFlag
    intent: Enable a feature flag
    question: How do I turn a feature flag back on?
  phrasing_ops: 4
  slug: workos-feature-flags-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage feature flag targets.
  name: WorkOS Feature Flags.targets API
  phrasing_intents:
  - id: FlagTargetsController_createTarget
    intent: Enable a feature flag for a user or org
    question: How do I turn on a feature flag for one user or organization?
  - id: FlagTargetsController_deleteTarget
    intent: Remove a user or org from a feature flag
    question: How do I stop a feature flag from applying to one user or organization?
  phrasing_ops: 2
  slug: workos-feature-flags-targets-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Organize and manage user groups within organizations.
  name: WorkOS Groups API
  phrasing_intents:
  - id: GroupsController_create
    intent: Create a group
    question: How do I create a group for a set of users?
  - id: GroupsController_list
    intent: List groups in an organization
    question: Which groups exist in my organization?
  - id: GroupsController_get
    intent: Get a group
    question: What are the details of one group?
  - id: GroupsController_update
    intent: Update a group
    question: Can I rename an existing group?
  - id: GroupsController_delete
    intent: Delete a group
    question: How do I delete a group?
  - id: GroupMembershipsController_addMember
    intent: Add a member to a group
    question: How do I add a user to a group?
  - id: GroupMembershipsController_listMembers
    intent: List members of a group
    question: Who belongs to a particular group?
  - id: GroupMembershipsController_removeMember
    intent: Remove a member from a group
    question: How do I take a user out of a group?
  phrasing_ops: 8
  slug: workos-groups-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Multi-factor authentication factor management.
  name: WorkOS Multi Factor Auth API
  phrasing_intents:
  - id: AuthenticationFactorsController_create
    intent: Enroll an authentication factor
    question: How do I enroll a user's phone number for SMS two-factor?
  - id: AuthenticationFactorsController_get
    intent: Get an authentication factor
    question: What type and status does a given authentication factor have?
  - id: AuthenticationFactorsController_delete
    intent: Delete an authentication factor
    question: How do I permanently remove a user's authentication factor?
  - id: AuthenticationFactorsController_challenge
    intent: Challenge an authentication factor
    question: How do I send a verification code to a user's enrolled factor?
  phrasing_ops: 4
  slug: workos-multi-factor-auth-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Multi-factor authentication challenge verification.
  name: WorkOS Multi Factor Auth.challenges API
  phrasing_intents:
  - id: AuthenticationChallengesController_verify
    intent: Verify an authentication challenge
    question: How do I confirm the one-time code a user typed in for MFA?
  phrasing_ops: 1
  slug: workos-multi-factor-auth-challenges-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage organization domains.
  name: WorkOS Organization Domains API
  phrasing_intents:
  - id: OrganizationDomainsController_create
    intent: Add a domain to an organization
    question: How do I add a company domain to an organization?
  - id: OrganizationDomainsController_get
    intent: Get an organization domain
    question: What are the details of an organization domain?
  - id: OrganizationDomainsController_delete
    intent: Delete an organization domain
    question: How do I remove a domain from an organization?
  - id: OrganizationDomainsController_verify
    intent: Verify an organization domain
    question: How do I verify a domain an organization owns?
  phrasing_ops: 4
  slug: workos-organization-domains-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage organization-scoped API keys.
  name: WorkOS Organizations.api Keys API
  phrasing_intents:
  - id: OrganizationApiKeysController_list
    intent: List an organization's API keys
    question: Which API keys exist for my organization?
  - id: OrganizationApiKeysController_create
    intent: Create an API key for an organization
    question: How do I generate a new API key for my organization?
  phrasing_ops: 2
  slug: workos-organizations-api-keys-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage organizations.
  name: WorkOS Organizations API
  phrasing_intents:
  - id: OrganizationsController_list
    intent: List organizations
    question: Which organizations exist in my WorkOS environment?
  - id: OrganizationsController_create
    intent: Create an organization
    question: How do I create a new organization?
  - id: OrganizationsController_getByExternalId
    intent: Get an organization by external ID
    question: Can I look up an organization using an external ID?
  - id: OrganizationsController_find
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: OrganizationsController_updateOrganization
    intent: Update an organization
    question: How do I rename an organization or change its domains?
  - id: OrganizationsController_deleteOrganization
    intent: Delete an organization
    question: Can I permanently delete an organization?
  - id: OrganizationsController_getAuditLogConfiguration
    intent: Get an organization's audit log configuration
    question: How do I see the audit log stream configuration for an organization?
  phrasing_ops: 7
  slug: workos-organizations-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage organization-scoped feature flags.
  name: WorkOS Organizations.feature Flags API
  phrasing_intents:
  - id: OrganizationFeatureFlagsController_list
    intent: List an organization's enabled feature flags
    question: Which feature flags are turned on for my organization?
  phrasing_ops: 1
  slug: workos-organizations-feature-flags-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage permissions.
  name: WorkOS Permissions API
  phrasing_intents:
  - id: AuthorizationPermissionsController_list
    intent: List SSO permissions
    question: Which permissions are available to SSO users?
  - id: AuthorizationPermissionsController_create
    intent: Create an authorization permission
    question: How do I define a new permission that roles can be assigned to?
  - id: AuthorizationPermissionsController_find
    intent: Get an authorization permission
    question: What is the name and description of a permission?
  - id: AuthorizationPermissionsController_update
    intent: Update an authorization permission
    question: Can I rename an existing permission?
  - id: AuthorizationPermissionsController_delete
    intent: Delete an authorization permission
    question: Can I delete a permission I no longer need?
  phrasing_ops: 5
  slug: workos-permissions-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Data integration endpoints.
  name: WorkOS Pipes API
  phrasing_intents:
  - id: DataIntegrationsController_getDataIntegrationAuthorizeUrl
    intent: Get an OAuth URL to connect a user
    question: How do I start an OAuth connection for a user to a data integration?
  - id: DataIntegrationsController_getUserlandUserToken
    intent: Get a user's connected account token
    question: How do I get a valid access token for a connected account?
  phrasing_ops: 2
  slug: workos-pipes-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Radar fraud detection.
  name: WorkOS Radar API
  phrasing_intents:
  - id: RadarStandaloneController_assess
    intent: Assess a request for risk
    question: How do I get a risk verdict on a login attempt?
  - id: RadarStandaloneController_updateRadarAttempt
    intent: Mark a Radar attempt as successful
    question: How do I tell Radar a challenge was completed?
  - id: RadarStandaloneController_updateRadarList
    intent: Add an entry to a Radar list
    question: How do I block an IP address on Radar?
  - id: RadarStandaloneController_deleteRadarListEntry
    intent: Remove an entry from a Radar list
    question: How do I unblock an IP address on Radar?
  phrasing_ops: 4
  slug: workos-radar-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Single Sign-On endpoints.
  name: WorkOS SSO API
  phrasing_intents:
  - id: SsoController_authorize
    intent: Start a single sign-on login
    question: How do I send a user to their identity provider to log in?
  - id: SsoController_logout
    intent: Log a user out of SSO
    question: How do I sign a user out of my app and their identity provider?
  - id: SsoController_logoutAuthorize
    intent: Generate a logout token
    question: How do I create a short-lived token for a user's SSO logout?
  - id: SsoController_getProfile
    intent: Get a user's profile from an access token
    question: How do I get the user's name and email from an access token?
  - id: SsoController_token
    intent: Exchange an authorization code for a token and profile
    question: How do I turn the authorization code from the redirect URI into an access token?
  phrasing_ops: 5
  slug: workos-sso-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: User authentication endpoints.
  name: WorkOS User Management.authentication API
  phrasing_intents:
  - id: UserlandSessionsController_authenticate[0]
    intent: Authenticate a user with an authentication method
    question: How do I authenticate a user with a specific authentication method?
  - id: UserlandSsoController_authorize
    intent: Get an OAuth authorization URL for SSO
    question: How do I get an authorization URL for a user to sign in with SSO?
  - id: UserlandSsoController_deviceAuthorization
    intent: Start the device authorization flow
    question: How do I start the device authorization flow for a CLI app?
  - id: UserlandSessionsController_logout
    intent: Log a user out of their session
    question: How do I log a user out of their current session?
  - id: UserlandSessionsController_revokeSession
    intent: Revoke a user session
    question: How do I revoke a user session programmatically?
  phrasing_ops: 5
  slug: workos-user-management-authentication-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage CORS origins for user management.
  name: WorkOS User Management.cors Origins API
  phrasing_intents:
  - id: CorsOriginsController_createCorsOrigin
    intent: Allow a CORS origin
    question: How do I let a browser app make WorkOS API requests from a given origin?
  phrasing_ops: 1
  slug: workos-user-management-cors-origins-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage data providers.
  name: WorkOS User Management.data Providers API
  phrasing_intents:
  - id: DataIntegrationsUserManagementController_getUserDataInstallation
    intent: Get a user's connected account
    question: How do I see which GitHub account a user is connected to?
  - id: DataIntegrationsUserManagementController_deleteUserDataInstallation
    intent: Disconnect a user's connected account
    question: How do I disconnect a user's GitHub account from WorkOS?
  - id: DataIntegrationsUserManagementController_getUserDataIntegrations
    intent: List a user's connected accounts
    question: Which data providers is a user connected to?
  phrasing_ops: 3
  slug: workos-user-management-data-providers-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage user invitations.
  name: WorkOS User Management.invitations API
  phrasing_intents:
  - id: UserlandUserInvitesController_list
    intent: List pending user invitations
    question: Which pending user invitations have been sent to a particular email?
  - id: UserlandUserInvitesController_create
    intent: Send a user invitation
    question: How do I invite a new user to my organization?
  - id: UserlandUserInvitesController_getByToken
    intent: Look up an invitation by its token
    question: How do I find an invitation when I only have its token?
  - id: UserlandUserInvitesController_get
    intent: Get an invitation's details
    question: What are the details of a specific invitation?
  - id: UserlandUserInvitesController_accept
    intent: Accept a user invitation
    question: How does a new user accept an invitation to join?
  - id: UserlandUserInvitesController_resend
    intent: Resend a pending user invitation
    question: How do I resend an invitation that was never accepted?
  - id: UserlandUserInvitesController_revoke
    intent: Revoke a user invitation
    question: How do I cancel an invitation before it is accepted?
  phrasing_ops: 7
  slug: workos-user-management-invitations-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage JWT templates.
  name: WorkOS User Management.jwt Template API
  phrasing_intents:
  - id: JwtTemplatesController_getJwtTemplate
    intent: Get the JWT template
    question: What does my current JWT template look like?
  - id: JwtTemplatesController_updateJwtTemplate
    intent: Update the JWT template
    question: How do I change the JWT template for user tokens?
  phrasing_ops: 2
  slug: workos-user-management-jwt-template-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Magic auth endpoints.
  name: WorkOS User Management.magic Auth API
  phrasing_intents:
  - id: UserlandMagicAuthController_sendMagicAuthCodeAndReturn
    intent: Send a magic sign-in code to an email
    question: How do I send a one-time login code to a user's email?
  - id: UserlandMagicAuthController_get
    intent: Get a magic auth code
    question: What are the details of a magic auth code I already sent?
  phrasing_ops: 2
  slug: workos-user-management-magic-auth-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Multi-factor authentication endpoints.
  name: WorkOS User Management.multi Factor Authentication API
  phrasing_intents:
  - id: UserlandUserAuthenticationFactorsController_create[0]
    intent: Enroll a user in a new factor
    question: How do I enroll a user in a new two-factor factor?
  - id: UserlandUserAuthenticationFactorsController_list[0]
    intent: List a user's authentication factors
    question: Which two-factor authentication factors are enrolled on a user's account?
  phrasing_ops: 2
  slug: workos-user-management-multi-factor-authentication-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage user organization memberships.
  name: WorkOS User Management.organization Membership API
  phrasing_intents:
  - id: UserlandUserOrganizationMembershipsController_list
    intent: List organization memberships
    question: Which users belong to a particular organization?
  - id: UserlandUserOrganizationMembershipsController_create
    intent: Add a user to an organization
    question: How do I invite a user to join my organization?
  - id: UserlandUserOrganizationMembershipsController_get
    intent: Get an organization membership
    question: What role does a specific user hold in an organization?
  - id: UserlandUserOrganizationMembershipsController_delete
    intent: Delete an organization membership
    question: How do I permanently remove a user from an organization?
  - id: UserlandUserOrganizationMembershipsController_update
    intent: Update an organization membership
    question: Can I change a user's role in an organization?
  - id: UserlandUserOrganizationMembershipsController_deactivate
    intent: Deactivate an organization membership
    question: How do I remove a user from an organization without deleting the membership?
  - id: UserlandUserOrganizationMembershipsController_reactivate
    intent: Reactivate an organization membership
    question: How do I bring back a deactivated user to an organization?
  phrasing_ops: 7
  slug: workos-user-management-organization-membership-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage groups for a user organization membership.
  name: WorkOS User Management.organization Membership.groups API
  phrasing_intents:
  - id: OrganizationMembershipGroupsController_listGroups
    intent: List groups an organization membership belongs to
    question: Which groups does a particular organization membership belong to?
  phrasing_ops: 1
  slug: workos-user-management-organization-membership-groups-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage redirect URIs.
  name: WorkOS User Management.redirect Uris API
  phrasing_intents:
  - id: RedirectUrisController_create
    intent: Add a redirect URI to an environment
    question: How do I register a new redirect URL for my environment?
  phrasing_ops: 1
  slug: workos-user-management-redirect-uris-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Session token verification keys.
  name: WorkOS User Management.session Tokens API
  phrasing_intents:
  - id: SsoController_jsonWebKeySet
    intent: Get the JWKS for SSO access tokens
    question: Where do I get the public keys to verify SSO access tokens?
  phrasing_ops: 1
  slug: workos-user-management-session-tokens-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage users.
  name: WorkOS User Management.users API
  phrasing_intents:
  - id: UserlandUsersController_getEmailVerification
    intent: Get an email verification code
    question: How do I get the one-time code sent to a user's email for verification?
  - id: UserlandUsersController_createPasswordResetToken
    intent: Send a password reset link
    question: How do I send a user a link to reset their password?
  - id: UserlandUsersController_resetPassword[0]
    intent: Reset a user's password
    question: How do I set a new password using the token from the reset link?
  - id: UserlandUsersController_getPasswordReset
    intent: Get a password reset token
    question: How do I look up a password reset token by its ID?
  - id: UserlandUsersController_list[0]
    intent: List users
    question: Which users exist in my organization?
  - id: UserlandUsersController_create[0]
    intent: Create a user
    question: How do I add a new user to my organization?
  - id: UserlandUsersController_getByExternalId
    intent: Get a user by external ID
    question: How do I find a user using an external identifier?
  - id: UserlandUsersController_update[0]
    intent: Update a user
    question: How do I change a user's email or name?
  phrasing_ops: 16
  slug: workos-user-management-users-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage authorized applications for users.
  name: WorkOS User Management.users.authorized Applications API
  phrasing_intents:
  - id: AuthorizedApplicationsController_list
    intent: List the apps a user has authorized
    question: Which Connect applications has a particular user authorized?
  - id: AuthorizedApplicationsController_delete
    intent: Revoke an authorized app for a user
    question: How do I revoke a user's consent for an app they authorized?
  phrasing_ops: 2
  slug: workos-user-management-users-authorized-applications-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage user-scoped feature flags.
  name: WorkOS User Management.users.feature Flags API
  phrasing_intents:
  - id: UserlandUserFeatureFlagsController_list
    intent: List a user's enabled feature flags
    question: Which feature flags are enabled for a given user?
  phrasing_ops: 1
  slug: workos-user-management-users-feature-flags-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage webhooks.
  name: WorkOS Webhooks API
  phrasing_intents:
  - id: WebhookEndpointsController_list
    intent: List webhook endpoints
    question: Which webhook endpoints have I set up to receive events?
  - id: WebhookEndpointsController_create
    intent: Create a webhook endpoint
    question: How do I receive event notifications by posting to a URL?
  - id: WebhookEndpointsController_update
    intent: Update a webhook endpoint
    question: Can I change the URL a webhook endpoint posts to?
  - id: WebhookEndpointsController_delete
    intent: Delete a webhook endpoint
    question: How do I stop a webhook endpoint from receiving events?
  phrasing_ops: 4
  slug: workos-webhooks-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Widget endpoints.
  name: WorkOS Widgets API
  phrasing_intents:
  - id: WidgetsPublicController_issueWidgetSessionToken
    intent: Generate a widget session token
    question: How do I issue a widget session token for a user?
  phrasing_ops: 1
  slug: workos-widgets-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: A unified interface that simplifies authentication and authorization across customers, partners, and external SaaS tools.
  name: WorkOS-connect API
  phrasing_intents:
  - id: ExternalAuthController_completeLogin
    intent: Complete an external auth flow
    question: How do I finish an external auth flow with my own login page?
  phrasing_ops: 1
  slug: workos-workos-connect-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage agent blueprints.
  name: WorkOS Agents.blueprints API
  slug: workos-agents-blueprints-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Mint and validate agent access tokens.
  name: WorkOS Agents.blueprints.tokens API
  slug: workos-agents-blueprints-tokens-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage agent instances.
  name: WorkOS Agents.instances API
  slug: workos-agents-instances-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Register agents and validate agent credentials.
  name: WorkOS Agents.registrations API
  slug: workos-agents-registrations-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage agent instance sessions.
  name: WorkOS Agents.sessions API
  slug: workos-agents-sessions-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Widgets API token management.
  name: WorkOS Client API
  slug: workos-client-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage authorized applications for organizations.
  name: WorkOS Organizations.authorized Applications API
  slug: workos-organizations-authorized-applications-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage organization-owned data providers and connected accounts.
  name: WorkOS Organizations.data Providers API
  slug: workos-organizations-data-providers-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage the issuers an organization trusts.
  name: WorkOS Organizations.issuer Trusts API
  slug: workos-organizations-issuer-trusts-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage IT contacts for organizations.
  name: WorkOS Organizations.it Contacts API
  slug: workos-organizations-it-contacts-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage teams for platforms.
  name: WorkOS Platform.teams API
  slug: workos-platform-teams-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage the resources that agents and clients are granted access to.
  name: WorkOS Protected Resources API
  slug: workos-protected-resources-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage MCP resource indicators (RFC 8707).
  name: WorkOS User Management.authkit OAUTH Resources API
  slug: workos-user-management-authkit-oauth-resources-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage logout URIs.
  name: WorkOS User Management.logout Uris API
  slug: workos-user-management-logout-uris-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage waitlists and waitlist entries.
  name: WorkOS User Management.waitlists API
  slug: workos-user-management-waitlists-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Vault data encryption endpoints.
  name: WorkOS Vault API
  slug: workos-vault-api
artifact_total: 502
asyncapis:
- description: ''
  name: Workos Webhooks
  slug: workos-webhooks
collections:
- collection_type: postman
  name: WorkOS admin-portal API
  slug: postman-workos-admin-portal-api
- collection_type: postman
  name: WorkOS admin-portal api_keys API
  slug: postman-workos-api-keys-api
- collection_type: postman
  name: WorkOS admin-portal application.client-secrets API
  slug: postman-workos-application-client-secrets-api
- collection_type: postman
  name: WorkOS admin-portal applications API
  slug: postman-workos-applications-api
- collection_type: postman
  name: WorkOS admin-portal audit-logs API
  slug: postman-workos-audit-logs-api
- collection_type: postman
  name: WorkOS admin-portal authorization API
  slug: postman-workos-authorization-api
- collection_type: postman
  name: WorkOS admin-portal connections API
  slug: postman-workos-connections-api
- collection_type: postman
  name: WorkOS admin-portal directories API
  slug: postman-workos-directories-api
- collection_type: postman
  name: WorkOS admin-portal directory-groups API
  slug: postman-workos-directory-groups-api
- collection_type: postman
  name: WorkOS admin-portal directory-users API
  slug: postman-workos-directory-users-api
- collection_type: postman
  name: WorkOS admin-portal events API
  slug: postman-workos-events-api
- collection_type: postman
  name: WorkOS admin-portal feature-flags API
  slug: postman-workos-feature-flags-api
- collection_type: postman
  name: WorkOS admin-portal feature-flags.targets API
  slug: postman-workos-feature-flags-targets-api
- collection_type: postman
  name: WorkOS admin-portal groups API
  slug: postman-workos-groups-api
- collection_type: postman
  name: WorkOS admin-portal multi-factor-auth API
  slug: postman-workos-multi-factor-auth-api
- collection_type: postman
  name: WorkOS admin-portal multi-factor-auth.challenges API
  slug: postman-workos-multi-factor-auth-challenges-api
- collection_type: postman
  name: WorkOS admin-portal organization-domains API
  slug: postman-workos-organization-domains-api
- collection_type: postman
  name: WorkOS admin-portal organizations.api_keys API
  slug: postman-workos-organizations-api-keys-api
- collection_type: postman
  name: WorkOS admin-portal organizations API
  slug: postman-workos-organizations-api
- collection_type: postman
  name: WorkOS admin-portal organizations.feature-flags API
  slug: postman-workos-organizations-feature-flags-api
- collection_type: postman
  name: WorkOS admin-portal permissions API
  slug: postman-workos-permissions-api
- collection_type: postman
  name: WorkOS admin-portal pipes API
  slug: postman-workos-pipes-api
- collection_type: postman
  name: WorkOS admin-portal radar API
  slug: postman-workos-radar-api
- collection_type: postman
  name: WorkOS admin-portal sso API
  slug: postman-workos-sso-api
- collection_type: postman
  name: WorkOS admin-portal user-management.authentication API
  slug: postman-workos-user-management-authentication-api
- collection_type: postman
  name: WorkOS admin-portal user-management.cors-origins API
  slug: postman-workos-user-management-cors-origins-api
- collection_type: postman
  name: WorkOS admin-portal user-management.data-providers API
  slug: postman-workos-user-management-data-providers-api
- collection_type: postman
  name: WorkOS admin-portal user-management.invitations API
  slug: postman-workos-user-management-invitations-api
- collection_type: postman
  name: WorkOS admin-portal user-management.jwt-template API
  slug: postman-workos-user-management-jwt-template-api
- collection_type: postman
  name: WorkOS admin-portal user-management.magic-auth API
  slug: postman-workos-user-management-magic-auth-api
- collection_type: postman
  name: WorkOS admin-portal user-management.multi-factor-authentication API
  slug: postman-workos-user-management-multi-factor-authentication-api
- collection_type: postman
  name: WorkOS admin-portal user-management.organization-membership API
  slug: postman-workos-user-management-organization-membership-api
- collection_type: postman
  name: WorkOS admin-portal user-management.organization-membership.groups API
  slug: postman-workos-user-management-organization-membership-groups-api
- collection_type: postman
  name: WorkOS admin-portal user-management.redirect-uris API
  slug: postman-workos-user-management-redirect-uris-api
- collection_type: postman
  name: WorkOS admin-portal user-management.session-tokens API
  slug: postman-workos-user-management-session-tokens-api
- collection_type: postman
  name: WorkOS admin-portal user-management.users API
  slug: postman-workos-user-management-users-api
- collection_type: postman
  name: WorkOS admin-portal user-management.users.authorized-applications API
  slug: postman-workos-user-management-users-authorized-applications-api
- collection_type: postman
  name: WorkOS admin-portal user-management.users.feature-flags API
  slug: postman-workos-user-management-users-feature-flags-api
- collection_type: postman
  name: WorkOS admin-portal webhooks API
  slug: postman-workos-webhooks-api
- collection_type: postman
  name: WorkOS admin-portal widgets API
  slug: postman-workos-widgets-api
- collection_type: postman
  name: WorkOS admin-portal workos-connect API
  slug: postman-workos-workos-connect-api
- collection_type: open
  name: WorkOS admin-portal API
  slug: open-workos-admin-portal-api
- collection_type: open
  name: WorkOS admin-portal api_keys API
  slug: open-workos-api-keys-api
- collection_type: open
  name: WorkOS admin-portal application.client-secrets API
  slug: open-workos-application-client-secrets-api
- collection_type: open
  name: WorkOS admin-portal applications API
  slug: open-workos-applications-api
- collection_type: open
  name: WorkOS admin-portal audit-logs API
  slug: open-workos-audit-logs-api
- collection_type: open
  name: WorkOS admin-portal authorization API
  slug: open-workos-authorization-api
- collection_type: open
  name: WorkOS admin-portal connections API
  slug: open-workos-connections-api
- collection_type: open
  name: WorkOS admin-portal directories API
  slug: open-workos-directories-api
- collection_type: open
  name: WorkOS admin-portal directory-groups API
  slug: open-workos-directory-groups-api
- collection_type: open
  name: WorkOS admin-portal directory-users API
  slug: open-workos-directory-users-api
- collection_type: open
  name: WorkOS admin-portal events API
  slug: open-workos-events-api
- collection_type: open
  name: WorkOS admin-portal feature-flags API
  slug: open-workos-feature-flags-api
- collection_type: open
  name: WorkOS admin-portal feature-flags.targets API
  slug: open-workos-feature-flags-targets-api
- collection_type: open
  name: WorkOS admin-portal groups API
  slug: open-workos-groups-api
- collection_type: open
  name: WorkOS admin-portal multi-factor-auth API
  slug: open-workos-multi-factor-auth-api
- collection_type: open
  name: WorkOS admin-portal multi-factor-auth.challenges API
  slug: open-workos-multi-factor-auth-challenges-api
- collection_type: open
  name: WorkOS admin-portal organization-domains API
  slug: open-workos-organization-domains-api
- collection_type: open
  name: WorkOS admin-portal organizations.api_keys API
  slug: open-workos-organizations-api-keys-api
- collection_type: open
  name: WorkOS admin-portal organizations API
  slug: open-workos-organizations-api
- collection_type: open
  name: WorkOS admin-portal organizations.feature-flags API
  slug: open-workos-organizations-feature-flags-api
- collection_type: open
  name: WorkOS admin-portal permissions API
  slug: open-workos-permissions-api
- collection_type: open
  name: WorkOS admin-portal pipes API
  slug: open-workos-pipes-api
- collection_type: open
  name: WorkOS admin-portal radar API
  slug: open-workos-radar-api
- collection_type: open
  name: WorkOS admin-portal sso API
  slug: open-workos-sso-api
- collection_type: open
  name: WorkOS admin-portal user-management.authentication API
  slug: open-workos-user-management-authentication-api
- collection_type: open
  name: WorkOS admin-portal user-management.cors-origins API
  slug: open-workos-user-management-cors-origins-api
- collection_type: open
  name: WorkOS admin-portal user-management.data-providers API
  slug: open-workos-user-management-data-providers-api
- collection_type: open
  name: WorkOS admin-portal user-management.invitations API
  slug: open-workos-user-management-invitations-api
- collection_type: open
  name: WorkOS admin-portal user-management.jwt-template API
  slug: open-workos-user-management-jwt-template-api
- collection_type: open
  name: WorkOS admin-portal user-management.magic-auth API
  slug: open-workos-user-management-magic-auth-api
- collection_type: open
  name: WorkOS admin-portal user-management.multi-factor-authentication API
  slug: open-workos-user-management-multi-factor-authentication-api
- collection_type: open
  name: WorkOS admin-portal user-management.organization-membership API
  slug: open-workos-user-management-organization-membership-api
- collection_type: open
  name: WorkOS admin-portal user-management.organization-membership.groups API
  slug: open-workos-user-management-organization-membership-groups-api
- collection_type: open
  name: WorkOS admin-portal user-management.redirect-uris API
  slug: open-workos-user-management-redirect-uris-api
- collection_type: open
  name: WorkOS admin-portal user-management.session-tokens API
  slug: open-workos-user-management-session-tokens-api
- collection_type: open
  name: WorkOS admin-portal user-management.users API
  slug: open-workos-user-management-users-api
- collection_type: open
  name: WorkOS admin-portal user-management.users.authorized-applications API
  slug: open-workos-user-management-users-authorized-applications-api
- collection_type: open
  name: WorkOS admin-portal user-management.users.feature-flags API
  slug: open-workos-user-management-users-feature-flags-api
- collection_type: open
  name: WorkOS admin-portal webhooks API
  slug: open-workos-webhooks-api
- collection_type: open
  name: WorkOS admin-portal widgets API
  slug: open-workos-widgets-api
- collection_type: open
  name: WorkOS admin-portal workos-connect API
  slug: open-workos-workos-connect-api
- collection_type: open
  name: WorkOS
  slug: open-workos
common:
- group: operate
  title: ''
  type: Deprecation
  url: https://workos.com/docs/deprecation-policy.md
- group: design
  href: https://artifacts.apis.io/workos/lifecycle/workos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workos-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/workos/finops/workos-finops.yml
  title: ''
  type: FinOps
  url: finops/workos-finops.yml
- group: operate
  href: https://artifacts.apis.io/workos/rate-limits/workos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workos/plans/workos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workos-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/workos/rules/workos-rules.yml
  title: ''
  type: Spectral
  url: rules/workos-rules.yml
- group: design
  href: https://artifacts.apis.io/workos/rules/workos-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workos-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workos/json-ld/workos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workos-context.jsonld
- group: design
  href: https://artifacts.apis.io/workos/vocabulary/workos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workos/asyncapi/workos-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/workos-webhooks.yml
- group: design
  href: https://artifacts.apis.io/workos/data-model/workos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workos-data-model.yml
- group: build
  href: https://artifacts.apis.io/workos/cli/workos-cli.yml
  title: ''
  type: CLI
  url: cli/workos-cli.yml
- group: design
  href: https://artifacts.apis.io/workos/conventions/workos-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/workos-conventions.yml
- group: design
  href: https://artifacts.apis.io/workos/conventions/workos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workos-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://workos.com/security
- group: design
  href: https://artifacts.apis.io/workos/errors/workos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workos/conformance/workos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workos-conformance.yml
- group: other
  href: https://artifacts.apis.io/workos/overlays/workos-admin-portal-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workos-admin-portal-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/workos/llms/workos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workos-llms.txt
- group: agent
  href: https://artifacts.apis.io/workos/well-known/workos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workos-well-known.yml
- group: other
  href: https://artifacts.apis.io/workos/hosts/workos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workos-hosts.yml
- group: build
  href: https://artifacts.apis.io/workos/integrations/workos-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/workos-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workos/vendors/workos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workos-vendors.yml
- group: build
  href: https://artifacts.apis.io/workos/packages/workos-packages.yml
  title: ''
  type: Packages
  url: packages/workos-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workos.com/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://workos.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workos.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://workos.com/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://workos.com/SKILL
- group: other
  href: https://artifacts.apis.io/workos/vendor-facets/workos-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/workos-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/workos/capabilities/workos-capability-edges.yml
  title: WorkOS Business Capability Map
  type: CapabilityMap
  url: capabilities/workos-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/workos/openapi-spec/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/workos/openapi-spec/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/workos/openapi-spec/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workos/overview
- group: agent
  href: https://artifacts.apis.io/workos/agentic-access/workos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workos/security/workos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workos-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workos/security/workos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workos/security/workos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workos/authentication/workos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://workos.com
- group: docs
  title: ''
  type: Documentation
  url: https://workos.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://workos.com/docs/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workos
- group: company
  title: ''
  type: Blog
  url: https://workos.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://workos.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workos.com
- group: commercial
  title: ''
  type: Pricing
  url: https://workos.com/pricing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workos-inc
- group: docs
  title: WorkOS REST API
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/openapi/workos-openapi.yml
- group: other
  title: WorkOS Capabilities
  type: Capabilities
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/capabilities/shared/workos.yaml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/vocabulary/workos-vocabulary.yml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/json-ld/workos-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/rules/workos-rules.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/plans/workos-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/rate-limits/workos-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/finops/workos-finops.yml
- group: build
  title: Node SDK
  type: SDKs
  url: https://github.com/workos/workos-node
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/workos/workos-python
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/workos/workos-ruby
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/workos/workos-go
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/workos/workos-php
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/workos/workos-dotnet
- group: build
  title: Kotlin SDK
  type: SDKs
  url: https://github.com/workos/workos-kotlin
- group: build
  title: Rust SDK
  type: SDKs
  url: https://github.com/workos/workos-rust
- group: build
  title: Elixir SDK (experimental)
  type: SDKs
  url: https://github.com/workos/workos-elixir
- group: build
  title: PHP Laravel SDK
  type: SDKs
  url: https://github.com/workos/workos-php-laravel
- group: build
  title: AuthKit (Radix-powered login box)
  type: SDKs
  url: https://github.com/workos/authkit
- group: build
  title: AuthKit for Next.js
  type: SDKs
  url: https://github.com/workos/authkit-nextjs
- group: build
  title: AuthKit for React
  type: SDKs
  url: https://github.com/workos/authkit-react
- group: build
  title: AuthKit for Remix
  type: SDKs
  url: https://github.com/workos/authkit-remix
- group: build
  title: AuthKit for React Router
  type: SDKs
  url: https://github.com/workos/authkit-react-router
- group: build
  title: AuthKit for SvelteKit
  type: SDKs
  url: https://github.com/workos/authkit-sveltekit
- group: build
  title: AuthKit for TanStack Start
  type: SDKs
  url: https://github.com/workos/authkit-tanstack-start
- group: build
  title: AuthKit JS (vanilla)
  type: SDKs
  url: https://github.com/workos/authkit-js
- group: build
  title: AuthKit Session
  type: SDKs
  url: https://github.com/workos/authkit-session
- group: build
  title: AuthKit XMCP
  type: SDKs
  url: https://github.com/workos/authkit-xmcp
- group: build
  title: WorkOS CLI (AI-powered AuthKit wizard)
  type: CLI
  url: https://github.com/workos/cli
- group: build
  title: WorkOS CLI GitHub Action
  type: Tools
  url: https://github.com/workos/cli-action
- group: build
  title: Homebrew Tap
  type: Tools
  url: https://github.com/workos/homebrew-tap
- group: agent
  title: Pipes MCP Server
  type: MCPServer
  url: https://github.com/workos/pipes-mcp
- group: build
  title: mcp.shop (MCP Night demo)
  type: Tools
  url: https://github.com/workos/mcp.shop
- group: build
  title: mcp-shop-cloudflare
  type: Tools
  url: https://github.com/workos/mcp-shop-cloudflare
- group: build
  title: Vercel MCP Example
  type: Tools
  url: https://github.com/workos/vercel-mcp-example
- group: other
  title: auth.md (open protocol for agent service registration)
  type: Standards
  url: https://github.com/workos/auth.md
- group: agent
  title: Agent Skills (WorkOS Skills repo)
  type: AgentSkills
  url: https://github.com/workos/skills
- group: build
  title: Warrant Edge Agent
  type: Tools
  url: https://github.com/workos/edge-agent
- group: build
  title: FGA Postgres Row-Level Access Example
  type: Examples
  url: https://github.com/workos/fga-row-level-access-control-postgres
- group: other
  title: B2B Next.js Starter Kit
  type: StarterKit
  url: https://github.com/workos/next-b2b-starter-kit
- group: build
  title: Migrate Clerk Users
  type: Tools
  url: https://github.com/workos/migrate-clerk-users
- group: build
  title: Migrate Auth0 Users
  type: Tools
  url: https://github.com/workos/migrate-auth0-users
- group: build
  title: WorkOS Migrations
  type: Tools
  url: https://github.com/workos/workos-migrations
- group: build
  title: oagen (OpenAPI SDK generator framework)
  type: Tools
  url: https://github.com/workos/oagen
- group: build
  title: oagen-emitters
  type: Tools
  url: https://github.com/workos/oagen-emitters
- group: build
  title: Next.js AuthKit Example
  type: Examples
  url: https://github.com/workos/next-authkit-example
- group: build
  title: React AuthKit Example
  type: Examples
  url: https://github.com/workos/react-authkit-example
- group: build
  title: Remix AuthKit Example
  type: Examples
  url: https://github.com/workos/remix-authkit-example
- group: build
  title: Electron AuthKit Example
  type: Examples
  url: https://github.com/workos/electron-authkit-example
- group: build
  title: Expo AuthKit Example
  type: Examples
  url: https://github.com/workos/expo-authkit-example
- group: build
  title: Python AuthKit Example
  type: Examples
  url: https://github.com/workos/python-authkit-example
- group: build
  title: Ruby AuthKit Example
  type: Examples
  url: https://github.com/workos/ruby-authkit-example
- group: build
  title: Custom UI AuthKit Example
  type: Examples
  url: https://github.com/workos/workos-custom-ui-authkit-example
- group: build
  title: Go Example Applications
  type: Examples
  url: https://github.com/workos/go-example-applications
- group: build
  title: PHP Example Applications
  type: Examples
  url: https://github.com/workos/php-example-applications
- group: build
  title: Python Django Example Applications
  type: Examples
  url: https://github.com/workos/python-django-example-applications
- group: build
  title: .NET Example Applications
  type: Examples
  url: https://github.com/workos/dotnet-example-applications
- group: build
  title: Widgets Examples
  type: Examples
  url: https://github.com/workos/widgets-examples
- group: other
  href: https://artifacts.apis.io/workos/compliance/workos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workos-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/workos/aie-europe-skills-at-scale
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/workos/beyond-done
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/workos/aie-ai-native-workshop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/workos/workos-audit-harness
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://workos.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-12'
  detail: WorkOS docs are heavily JavaScript‑rendered, preventing easy machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://workos.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-25'
description: WorkOS is the "Enterprise Ready" identity platform for B2B SaaS — providing AuthKit user management, enterprise SSO (SAML/OIDC), Directory Sync (SCIM 2.0), Multi-Factor Authentication, Audit Logs, Admin Portal, Fine-Grained Authorization (FGA, formerly Warrant), Radar bot/fraud protection, and an emerging suite of agent-oriented surfaces (Pipes, MCP Auth, auth.md).
examples:
- key_count: 6
  name: WorkOS Auditlogeventscontroller Create Example
  slug: workos-auditlogeventscontroller-create-example
- key_count: 6
  name: WorkOS Auditlogexportscontroller Export Example
  slug: workos-auditlogexportscontroller-export-example
- key_count: 6
  name: WorkOS Auditlogexportscontroller Exports Example
  slug: workos-auditlogexportscontroller-exports-example
- key_count: 6
  name: WorkOS Authenticationfactorscontroller Get Example
  slug: workos-authenticationfactorscontroller-get-example
- key_count: 6
  name: WorkOS Authorizationroleassignmentscontroller Assignrole Example
  slug: workos-authorizationroleassignmentscontroller-assignrole-example
- key_count: 6
  name: WorkOS Create Organization Example
  slug: workos-create-organization-example
- key_count: 6
  name: WorkOS Fga Check Example
  slug: workos-fga-check-example
- key_count: 6
  name: WorkOS Get User Example
  slug: workos-get-user-example
- key_count: 6
  name: WorkOS List Connections Example
  slug: workos-list-connections-example
- key_count: 6
  name: WorkOS List Directories Example
  slug: workos-list-directories-example
- key_count: 6
  name: WorkOS List Directory Groups Example
  slug: workos-list-directory-groups-example
- key_count: 6
  name: WorkOS List Directory Users Example
  slug: workos-list-directory-users-example
- key_count: 6
  name: WorkOS List Events Example
  slug: workos-list-events-example
- key_count: 6
  name: WorkOS List Feature Flags Example
  slug: workos-list-feature-flags-example
- key_count: 6
  name: WorkOS List Organization Memberships Example
  slug: workos-list-organization-memberships-example
- key_count: 6
  name: WorkOS List Organizations Example
  slug: workos-list-organizations-example
- key_count: 6
  name: WorkOS Organizationscontroller Create Example
  slug: workos-organizationscontroller-create-example
- key_count: 6
  name: WorkOS Organizationscontroller Updateorganization Example
  slug: workos-organizationscontroller-updateorganization-example
- key_count: 6
  name: WorkOS Redirecturiscontroller Create Example
  slug: workos-redirecturiscontroller-create-example
- key_count: 6
  name: WorkOS Send Magic Auth Example
  slug: workos-send-magic-auth-example
- key_count: 6
  name: WorkOS Validate Api Key Example
  slug: workos-validate-api-key-example
features:
- 'Tagline: "Your app, Enterprise Ready."'
- 'AuthKit: free up to 1M MAU, then $2,500/mo per additional 1M'
- 'Single Sign-On: tiered $50-$125 per active SAML/OIDC connection (1-200+ tiers)'
- 'Directory Sync (SCIM): tiered $50-$125 per connection mirroring SSO'
- 'Audit Logs: $125/mo per SIEM destination + $99/mo per 1M events retained'
- 'Radar: 1,000 checks free, then $100/mo per 50K checks'
- 'Custom Domain: $99/mo'
- 'Scale Support: $1,000/mo; Enterprise custom'
- 'REST base URL: https://api.workos.com (staging: api.workos-test.com)'
- 'Default rate limit: 600 req/min; auth 60 req/min; Directory Sync 10/sec'
- 50+ identity provider integrations (Okta, Entra, Google Workspace, JumpCloud, OneLogin, PingFederate, etc.)
- 'SCIM 2.0 directory providers: Azure SCIM, Okta SCIM, BambooHR, Workday, HiBob, Rippling, JumpCloud, OneLogin, PingFederate, S/FTP, generic SCIM 2.0'
- Bearer token auth (sk_test_*/sk_live_*); supports organization-scoped and user-scoped API keys
- Sealed sessions, magic auth, passkeys, social, password, enterprise SSO
- 'FGA (formerly Warrant): relationship-based authorization, custom roles, edge agent'
- Audit Logs stream to Splunk, Datadog, Elastic and other SIEMs
- MCP Auth + Resource Indicators (RFC 8707) for per-server scoping
- 'Pipes: human-approved, provider-scoped credentials for AI agents'
- 'auth.md open protocol: agents register for services via Markdown at a domain'
- Self-service Admin Portal (white-label) for IT admins
- SOC 2 Type 2, GDPR, HIPAA-eligible
finops:
- has_sources: true
  method: derived
  name: WorkOS Finops
  primary_unit: connection
  service_category: ''
  slug: workos-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workos.png
json_schemas:
- name: AddRolePermissionDto
  property_count: 1
  slug: workos-addrolepermissiondto
- name: AgentBlueprint
  property_count: 13
  slug: workos-agent-blueprint
- name: AgentCredentialValidation
  property_count: 3
  slug: workos-agent-credential-validation
- name: AgentInstance
  property_count: 8
  slug: workos-agent-instance
- name: AgentInstanceSession
  property_count: 8
  slug: workos-agent-instance-session
- name: AgentRegistration
  property_count: 9
  slug: workos-agent-registration
- name: AgentToken
  property_count: 8
  slug: workos-agent-token
- name: AgentTokenValidation
  property_count: 9
  slug: workos-agent-token-validation
- name: ApiKeyValidationResponse
  property_count: 1
  slug: workos-api-key-validation-response
- name: ApiKey
  property_count: 9
  slug: workos-apikey
- name: ApiKeyValidationResponse
  property_count: 1
  slug: workos-apikeyvalidationresponse
- name: AssignRoleDto
  property_count: 1
  slug: workos-assignroledto
- name: WorkOS Audit Log Event
  property_count: 9
  slug: workos-audit-event
- name: AuditLogActionJson
  property_count: 5
  slug: workos-audit-log-action-json
- name: AuditLogConfiguration
  property_count: 4
  slug: workos-audit-log-configuration
- name: AuditLogEventIngestionDto
  property_count: 2
  slug: workos-audit-log-event-ingestion-dto
- name: AuditLogExportCreationDto
  property_count: 8
  slug: workos-audit-log-export-creation-dto
- name: AuditLogExportJson
  property_count: 6
  slug: workos-audit-log-export-json
- name: AuditLogSchemaDto
  property_count: 3
  slug: workos-audit-log-schema-dto
- name: AuditLogSchemaJson
  property_count: 6
  slug: workos-audit-log-schema-json
- name: AuditLogActionJson
  property_count: 5
  slug: workos-auditlogactionjson
- name: AuditLogConfiguration
  property_count: 4
  slug: workos-auditlogconfiguration
- name: AuditLogEventActorDto
  property_count: 4
  slug: workos-auditlogeventactordto
- name: AuditLogEventContextDto
  property_count: 2
  slug: workos-auditlogeventcontextdto
- name: AuditLogEventCreateResponse
  property_count: 1
  slug: workos-auditlogeventcreateresponse
- name: AuditLogEventDto
  property_count: 7
  slug: workos-auditlogeventdto
- name: AuditLogEventIngestionDto
  property_count: 2
  slug: workos-auditlogeventingestiondto
- name: AuditLogEventTargetDto
  property_count: 4
  slug: workos-auditlogeventtargetdto
- name: AuditLogExportCreationDto
  property_count: 8
  slug: workos-auditlogexportcreationdto
- name: AuditLogExportJson
  property_count: 6
  slug: workos-auditlogexportjson
- name: AuditLogSchemaActorDto
  property_count: 1
  slug: workos-auditlogschemaactordto
- name: AuditLogSchemaDto
  property_count: 3
  slug: workos-auditlogschemadto
- name: AuditLogSchemaJson
  property_count: 6
  slug: workos-auditlogschemajson
- name: AuditLogSchemaTargetDto
  property_count: 2
  slug: workos-auditlogschematargetdto
- name: AuditLogsRetentionJson
  property_count: 1
  slug: workos-auditlogsretentionjson
- name: AuthenticationChallenge
  property_count: 7
  slug: workos-authentication-challenge
- name: AuthenticationChallengeVerifyResponse
  property_count: 2
  slug: workos-authentication-challenge-verify-response
- name: AuthenticationFactorEnrolled
  property_count: 8
  slug: workos-authentication-factor-enrolled
- name: AuthenticationFactor
  property_count: 8
  slug: workos-authentication-factor
- name: AuthenticationChallenge
  property_count: 7
  slug: workos-authenticationchallenge
- name: AuthenticationChallengeVerifyResponse
  property_count: 2
  slug: workos-authenticationchallengeverifyresponse
- name: AuthenticationFactor
  property_count: 8
  slug: workos-authenticationfactor
- name: AuthenticationFactorEnrolled
  property_count: 8
  slug: workos-authenticationfactorenrolled
- name: AuthkitOauthResource
  property_count: 6
  slug: workos-authkit-oauth-resource
- name: AuthorizationPermissionList
  property_count: 3
  slug: workos-authorization-permission-list
- name: AuthorizationPermission
  property_count: 9
  slug: workos-authorization-permission
- name: AuthorizationResource
  property_count: 10
  slug: workos-authorization-resource
- name: AuthorizationCheck
  property_count: 1
  slug: workos-authorizationcheck
- name: AuthorizationPermission
  property_count: 9
  slug: workos-authorizationpermission
- name: AuthorizationPermissionList
  property_count: 3
  slug: workos-authorizationpermissionlist
- name: AuthorizationResource
  property_count: 10
  slug: workos-authorizationresource
- name: AuthorizationResourceList
  property_count: 3
  slug: workos-authorizationresourcelist
- name: AuthorizedConnectApplicationList
  property_count: 3
  slug: workos-authorized-connect-application-list
- name: AuthorizedConnectApplicationList
  property_count: 3
  slug: workos-authorizedconnectapplicationlist
- name: ChallengeAuthenticationFactorDto
  property_count: 1
  slug: workos-challenge-authentication-factor-dto
- name: ChallengeAuthenticationFactorDto
  property_count: 1
  slug: workos-challengeauthenticationfactordto
- name: CheckAuthorizationDto
  property_count: 1
  slug: workos-check-authorization-dto
- name: CheckAuthorizationDto
  property_count: 1
  slug: workos-checkauthorizationdto
- name: ClaimViewResponse
  property_count: 8
  slug: workos-claim-view-response
- name: ClientApiTokenDto
  property_count: 2
  slug: workos-client-api-token-dto
- name: ClientApiTokenResponse
  property_count: 1
  slug: workos-client-api-token-response
- name: ConfirmEmailChangeDto
  property_count: 1
  slug: workos-confirmemailchangedto
- name: ConnectApplicationList
  property_count: 3
  slug: workos-connect-application-list
- name: ConnectApplication
  property_count: 8
  slug: workos-connect-application
- name: ConnectApplication
  property_count: 8
  slug: workos-connectapplication
- name: ConnectApplicationList
  property_count: 3
  slug: workos-connectapplicationlist
- name: ConnectedAccount
  property_count: 8
  slug: workos-connected-account
- name: ConnectedAccount
  property_count: 8
  slug: workos-connectedaccount
- name: ConnectionList
  property_count: 3
  slug: workos-connection-list
- name: WorkOS SSO Connection
  property_count: 10
  slug: workos-connection
- name: ConnectionList
  property_count: 3
  slug: workos-connectionlist
- name: CorsOriginResponse
  property_count: 5
  slug: workos-cors-origin-response
- name: CorsOriginResponse
  property_count: 5
  slug: workos-corsoriginresponse
- name: CreateApplicationSecretDto
  property_count: 0
  slug: workos-create-application-secret-dto
- name: CreateAuthkitOauthResourceDto
  property_count: 2
  slug: workos-create-authkit-oauth-resource-dto
- name: CreateAuthorizationResourceDto
  property_count: 5
  slug: workos-create-authorization-resource-dto
- name: CreateCorsOriginDto
  property_count: 1
  slug: workos-create-cors-origin-dto
- name: CreateDataKeyResponse
  property_count: 4
  slug: workos-create-data-key-response
- name: CreateGroupDto
  property_count: 2
  slug: workos-create-group-dto
- name: CreateGroupMembershipDto
  property_count: 1
  slug: workos-create-group-membership-dto
- name: CreateItContactDto
  property_count: 1
  slug: workos-create-it-contact-dto
- name: CreateM2MApplicationDto
  property_count: 5
  slug: workos-create-m2-mapplication-dto
- name: CreateOAuthApplicationDto
  property_count: 8
  slug: workos-create-oauth-application-dto
- name: CreateObjectRequest
  property_count: 3
  slug: workos-create-object-request
- name: CreateOrganizationApiKeyDto
  property_count: 2
  slug: workos-create-organization-api-key-dto
- name: CreateOrganizationConnectedAccountDto
  property_count: 11
  slug: workos-create-organization-connected-account-dto
- name: CreateOrganizationDomainDto
  property_count: 2
  slug: workos-create-organization-domain-dto
- name: CreateRedirectUriDto
  property_count: 1
  slug: workos-create-redirect-uri-dto
- name: CreateTeamDto
  property_count: 2
  slug: workos-create-team-dto
- name: CreateUserApiKeyDto
  property_count: 3
  slug: workos-create-user-api-key-dto
- name: CreateUserlandMagicCodeAndReturnDto
  property_count: 2
  slug: workos-create-userland-magic-code-and-return-dto
- name: CreateUserlandUserDto
  property_count: 6
  slug: workos-create-userland-user-dto
- name: CreateUserlandUserInviteOptionsDto
  property_count: 6
  slug: workos-create-userland-user-invite-options-dto
- name: CreateUserlandUserOrganizationMembershipDto
  property_count: 2
  slug: workos-create-userland-user-organization-membership-dto
- name: CreateWaitlistEntryDto
  property_count: 3
  slug: workos-create-waitlist-entry-dto
- name: CreateWebhookEndpointDto
  property_count: 2
  slug: workos-create-webhook-endpoint-dto
- name: CreateApplicationSecretDto
  property_count: 0
  slug: workos-createapplicationsecretdto
- name: CreateAuthorizationPermissionDto
  property_count: 4
  slug: workos-createauthorizationpermissiondto
- name: CreateAuthorizationResourceDto
  property_count: 5
  slug: workos-createauthorizationresourcedto
- name: CreateCorsOriginDto
  property_count: 1
  slug: workos-createcorsorigindto
- name: CreateGroupDto
  property_count: 2
  slug: workos-creategroupdto
- name: CreateGroupMembershipDto
  property_count: 1
  slug: workos-creategroupmembershipdto
- name: CreateM2MApplicationDto
  property_count: 5
  slug: workos-createm2mapplicationdto
- name: CreateOAuthApplicationDto
  property_count: 8
  slug: workos-createoauthapplicationdto
- name: CreateOrganizationApiKeyDto
  property_count: 2
  slug: workos-createorganizationapikeydto
- name: CreateOrganizationDomainDto
  property_count: 2
  slug: workos-createorganizationdomaindto
- name: CreateOrganizationRoleDto
  property_count: 4
  slug: workos-createorganizationroledto
- name: CreatePasswordResetDto
  property_count: 2
  slug: workos-createpasswordresetdto
- name: CreatePasswordResetTokenDto
  property_count: 1
  slug: workos-createpasswordresettokendto
- name: CreateRedirectUriDto
  property_count: 1
  slug: workos-createredirecturidto
- name: CreateRoleDto
  property_count: 4
  slug: workos-createroledto
- name: CreateUserApiKeyDto
  property_count: 3
  slug: workos-createuserapikeydto
- name: CreateUserlandMagicCodeAndReturnDto
  property_count: 2
  slug: workos-createuserlandmagiccodeandreturndto
- name: CreateUserlandUserDto
  property_count: 6
  slug: workos-createuserlanduserdto
- name: CreateUserlandUserInviteOptionsDto
  property_count: 6
  slug: workos-createuserlanduserinviteoptionsdto
- name: CreateUserlandUserOrganizationMembershipDto
  property_count: 2
  slug: workos-createuserlanduserorganizationmembershipdto
- name: CreateWebhookEndpointDto
  property_count: 2
  slug: workos-createwebhookendpointdto
- name: DataIntegrationAccessTokenResponse
  property_count: 0
  slug: workos-data-integration-access-token-response
- name: DataIntegrationAuthorizeUrlResponse
  property_count: 1
  slug: workos-data-integration-authorize-url-response
- name: DataIntegrationsListResponse
  property_count: 2
  slug: workos-data-integrations-list-response
- name: DataIntegrationAccessTokenResponse
  property_count: 0
  slug: workos-dataintegrationaccesstokenresponse
- name: DataIntegrationAuthorizeUrlResponse
  property_count: 1
  slug: workos-dataintegrationauthorizeurlresponse
- name: DataIntegrationsListResponse
  property_count: 2
  slug: workos-dataintegrationslistresponse
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: workos-device-authorization-response
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: workos-deviceauthorizationresponse
- name: DirectoryGroupList
  property_count: 3
  slug: workos-directory-group-list
- name: DirectoryGroup
  property_count: 9
  slug: workos-directory-group
- name: DirectoryList
  property_count: 3
  slug: workos-directory-list
- name: WorkOS Directory
  property_count: 9
  slug: workos-directory
- name: DirectoryUserList
  property_count: 3
  slug: workos-directory-user-list
- name: DirectoryUserWithGroups
  property_count: 20
  slug: workos-directory-user-with-groups
- name: DirectoryGroup
  property_count: 9
  slug: workos-directorygroup
- name: DirectoryGroupList
  property_count: 3
  slug: workos-directorygrouplist
- name: DirectoryList
  property_count: 3
  slug: workos-directorylist
- name: DirectoryUser
  property_count: 19
  slug: workos-directoryuser
- name: DirectoryUserList
  property_count: 3
  slug: workos-directoryuserlist
- name: DirectoryUserWithGroups
  property_count: 20
  slug: workos-directoryuserwithgroups
- name: DomainVerificationIntentOptions
  property_count: 1
  slug: workos-domainverificationintentoptions
- name: EmailVerification
  property_count: 8
  slug: workos-email-verification
- name: EmailChange
  property_count: 5
  slug: workos-emailchange
- name: EmailVerification
  property_count: 8
  slug: workos-emailverification
- name: EnrollUserlandUserAuthenticationFactorDto
  property_count: 4
  slug: workos-enroll-userland-user-authentication-factor-dto
- name: EnrollUserlandUserAuthenticationFactorDto
  property_count: 4
  slug: workos-enrolluserlanduserauthenticationfactordto
- name: EventList
  property_count: 3
  slug: workos-event-list
- name: EventContextActorDto
  property_count: 3
  slug: workos-eventcontextactordto
- name: EventContextDto
  property_count: 6
  slug: workos-eventcontextdto
- name: EventList
  property_count: 3
  slug: workos-eventlist
- name: EventSchema
  property_count: 6
  slug: workos-eventschema
- name: ExternalAuthCompleteResponse
  property_count: 1
  slug: workos-external-auth-complete-response
- name: ExternalAuthCompleteResponse
  property_count: 1
  slug: workos-externalauthcompleteresponse
- name: WorkOS FGA Authorization Check
  property_count: 3
  slug: workos-fga-check
- name: FlagList
  property_count: 3
  slug: workos-flag-list
- name: Flag
  property_count: 11
  slug: workos-flag
- name: FlagList
  property_count: 3
  slug: workos-flaglist
- name: GenerateLinkDto
  property_count: 6
  slug: workos-generate-link-dto
- name: GenerateLinkDto
  property_count: 6
  slug: workos-generatelinkdto
- name: GroupList
  property_count: 3
  slug: workos-group-list
- name: Group
  property_count: 7
  slug: workos-group
- name: GroupList
  property_count: 3
  slug: workos-grouplist
- name: IntentOptions
  property_count: 2
  slug: workos-intentoptions
- name: InviteItContactDto
  property_count: 1
  slug: workos-invite-it-contact-dto
- name: IssuerTrustList
  property_count: 3
  slug: workos-issuer-trust-list
- name: IssuerTrust
  property_count: 8
  slug: workos-issuer-trust
- name: ItContactList
  property_count: 3
  slug: workos-it-contact-list
- name: ItContact
  property_count: 5
  slug: workos-it-contact
- name: JwksResponse
  property_count: 1
  slug: workos-jwks-response
- name: JwksResponse
  property_count: 1
  slug: workos-jwksresponse
- name: JwtTemplate
  property_count: 4
  slug: workos-jwt-template
- name: JwtTemplate
  property_count: 4
  slug: workos-jwttemplate
- name: LogoutUri
  property_count: 6
  slug: workos-logout-uri
- name: MagicAuth
  property_count: 8
  slug: workos-magic-auth
- name: MagicAuth
  property_count: 8
  slug: workos-magicauth
- name: NewConnectApplicationSecret
  property_count: 7
  slug: workos-new-connect-application-secret
- name: NewConnectApplicationSecret
  property_count: 7
  slug: workos-newconnectapplicationsecret
- name: ObjectMetadata
  property_count: 7
  slug: workos-object-metadata
- name: OrganizationApiKeyList
  property_count: 3
  slug: workos-organization-api-key-list
- name: OrganizationApiKeyWithValue
  property_count: 10
  slug: workos-organization-api-key-with-value
- name: OrganizationAuthorizedConnectApplicationList
  property_count: 3
  slug: workos-organization-authorized-connect-application-list
- name: OrganizationConnectedAccountDto
  property_count: 9
  slug: workos-organization-connected-account-dto
- name: OrganizationDomainStandAlone
  property_count: 10
  slug: workos-organization-domain-stand-alone
- name: OrganizationDto
  property_count: 6
  slug: workos-organization-dto
- name: OrganizationList
  property_count: 3
  slug: workos-organization-list
- name: WorkOS Organization
  property_count: 8
  slug: workos-organization
- name: OrganizationApiKey
  property_count: 9
  slug: workos-organizationapikey
- name: OrganizationApiKeyList
  property_count: 3
  slug: workos-organizationapikeylist
- name: OrganizationApiKeyWithValue
  property_count: 10
  slug: workos-organizationapikeywithvalue
- name: OrganizationDomainDataDto
  property_count: 2
  slug: workos-organizationdomaindatadto
- name: OrganizationDomainStandAlone
  property_count: 10
  slug: workos-organizationdomainstandalone
- name: OrganizationDto
  property_count: 6
  slug: workos-organizationdto
- name: OrganizationList
  property_count: 3
  slug: workos-organizationlist
- name: PaginationOrder
  property_count: 0
  slug: workos-paginationorder
- name: PasswordReset
  property_count: 8
  slug: workos-password-reset
- name: PasswordReset
  property_count: 8
  slug: workos-passwordreset
- name: PortalLinkResponse
  property_count: 1
  slug: workos-portal-link-response
- name: PortalLinkResponse
  property_count: 1
  slug: workos-portallinkresponse
- name: Profile
  property_count: 15
  slug: workos-profile
- name: ProtectedResourceList
  property_count: 3
  slug: workos-protected-resource-list
- name: ProtectedResourcePermissionList
  property_count: 3
  slug: workos-protected-resource-permission-list
- name: ProtectedResource
  property_count: 7
  slug: workos-protected-resource
- name: RadarListEntryAlreadyPresentResponse
  property_count: 1
  slug: workos-radar-list-entry-already-present-response
- name: RadarStandaloneResponse
  property_count: 5
  slug: workos-radar-standalone-response
- name: RadarListEntryAlreadyPresentResponse
  property_count: 1
  slug: workos-radarlistentryalreadypresentresponse
- name: RadarStandaloneResponse
  property_count: 5
  slug: workos-radarstandaloneresponse
- name: RedirectUri
  property_count: 6
  slug: workos-redirect-uri
- name: RedirectUri
  property_count: 6
  slug: workos-redirecturi
- name: RedirectUriDto
  property_count: 2
  slug: workos-redirecturidto
- name: RekeyRequest
  property_count: 2
  slug: workos-rekey-request
- name: RemoveRoleDto
  property_count: 1
  slug: workos-removeroledto
- name: ResendUserlandUserInviteOptionsDto
  property_count: 1
  slug: workos-resend-userland-user-invite-options-dto
- name: ResendUserlandUserInviteOptionsDto
  property_count: 1
  slug: workos-resenduserlanduserinviteoptionsdto
- name: ResetPasswordResponse
  property_count: 1
  slug: workos-resetpasswordresponse
- name: Role
  property_count: 10
  slug: workos-role
- name: RoleList
  property_count: 2
  slug: workos-rolelist
- name: SendEmailChangeDto
  property_count: 1
  slug: workos-sendemailchangedto
- name: SendVerificationEmailResponse
  property_count: 1
  slug: workos-sendverificationemailresponse
- name: SetRolePermissionsDto
  property_count: 1
  slug: workos-setrolepermissionsdto
- name: SlimRole
  property_count: 1
  slug: workos-slim-role
- name: SlimRole
  property_count: 1
  slug: workos-slimrole
- name: SsoAuthorizeUrlResponse
  property_count: 1
  slug: workos-sso-authorize-url-response
- name: SsoLogoutAuthorizeResponse
  property_count: 2
  slug: workos-sso-logout-authorize-response
- name: SsoTokenResponse
  property_count: 5
  slug: workos-sso-token-response
- name: SsoAuthorizeUrlResponse
  property_count: 1
  slug: workos-ssoauthorizeurlresponse
- name: SsoIntentOptions
  property_count: 2
  slug: workos-ssointentoptions
- name: SsoLogoutAuthorizeResponse
  property_count: 2
  slug: workos-ssologoutauthorizeresponse
- name: SsoTokenResponse
  property_count: 5
  slug: workos-ssotokenresponse
- name: Team
  property_count: 7
  slug: workos-team
- name: TokenQueryDto
  property_count: 4
  slug: workos-token-query-dto
- name: TokenQueryDto
  property_count: 4
  slug: workos-tokenquerydto
- name: UpdateAuthorizationResourceDto
  property_count: 2
  slug: workos-update-authorization-resource-dto
- name: UpdateGroupDto
  property_count: 2
  slug: workos-update-group-dto
- name: UpdateJwtTemplateDto
  property_count: 1
  slug: workos-update-jwt-template-dto
- name: UpdateOAuthApplicationDto
  property_count: 4
  slug: workos-update-oauth-application-dto
- name: UpdateOrganizationDto
  property_count: 7
  slug: workos-update-organization-dto
- name: UpdateUserlandUserDto
  property_count: 7
  slug: workos-update-userland-user-dto
- name: UpdateUserlandUserOrganizationMembershipDto
  property_count: 0
  slug: workos-update-userland-user-organization-membership-dto
- name: UpdateWebhookEndpointDto
  property_count: 3
  slug: workos-update-webhook-endpoint-dto
- name: UpdateAuditLogsRetentionDto
  property_count: 1
  slug: workos-updateauditlogsretentiondto
- name: UpdateAuthorizationPermissionDto
  property_count: 2
  slug: workos-updateauthorizationpermissiondto
- name: UpdateAuthorizationResourceDto
  property_count: 2
  slug: workos-updateauthorizationresourcedto
- name: UpdateGroupDto
  property_count: 2
  slug: workos-updategroupdto
- name: UpdateJwtTemplateDto
  property_count: 1
  slug: workos-updatejwttemplatedto
- name: UpdateOAuthApplicationDto
  property_count: 4
  slug: workos-updateoauthapplicationdto
- name: UpdateOrganizationDto
  property_count: 7
  slug: workos-updateorganizationdto
- name: UpdateOrganizationRoleDto
  property_count: 2
  slug: workos-updateorganizationroledto
- name: UpdateRoleDto
  property_count: 2
  slug: workos-updateroledto
- name: UpdateUserlandUserDto
  property_count: 7
  slug: workos-updateuserlanduserdto
- name: UpdateUserlandUserOrganizationMembershipDto
  property_count: 0
  slug: workos-updateuserlanduserorganizationmembershipdto
- name: UpdateWebhookEndpointDto
  property_count: 3
  slug: workos-updatewebhookendpointdto
- name: UserApiKeyList
  property_count: 3
  slug: workos-user-api-key-list
- name: UserApiKeyWithValue
  property_count: 10
  slug: workos-user-api-key-with-value
- name: UserManagementLoginRequest
  property_count: 3
  slug: workos-user-management-login-request
- name: UserRoleAssignment
  property_count: 7
  slug: workos-user-role-assignment
- name: WorkOS User
  property_count: 12
  slug: workos-user
- name: UserApiKey
  property_count: 9
  slug: workos-userapikey
- name: UserApiKeyList
  property_count: 3
  slug: workos-userapikeylist
- name: UserApiKeyWithValue
  property_count: 10
  slug: workos-userapikeywithvalue
- name: UserConsentOption
  property_count: 4
  slug: workos-userconsentoption
- name: UserlandAuthenticateResponse
  property_count: 8
  slug: workos-userland-authenticate-response
- name: UserlandRevokeSessionDto
  property_count: 2
  slug: workos-userland-revoke-session-dto
- name: UserlandUserAuthenticationFactorEnrollResponse
  property_count: 2
  slug: workos-userland-user-authentication-factor-enroll-response
- name: UserlandUserAuthenticationFactorList
  property_count: 3
  slug: workos-userland-user-authentication-factor-list
- name: UserlandUserInvite
  property_count: 15
  slug: workos-userland-user-invite
- name: UserlandUserList
  property_count: 3
  slug: workos-userland-user-list
- name: UserlandUserOrganizationMembershipBaseList
  property_count: 3
  slug: workos-userland-user-organization-membership-base-list
- name: UserlandUserOrganizationMembership
  property_count: 12
  slug: workos-userland-user-organization-membership
- name: UserlandUser
  property_count: 13
  slug: workos-userland-user
- name: UserlandAuthenticateResponse
  property_count: 8
  slug: workos-userlandauthenticateresponse
- name: UserlandRevokeSessionDto
  property_count: 2
  slug: workos-userlandrevokesessiondto
- name: UserlandUser
  property_count: 13
  slug: workos-userlanduser
- name: UserlandUserAuthenticationFactorEnrollResponse
  property_count: 2
  slug: workos-userlanduserauthenticationfactorenrollresponse
- name: UserlandUserAuthenticationFactorList
  property_count: 3
  slug: workos-userlanduserauthenticationfactorlist
- name: UserlandUserInvite
  property_count: 15
  slug: workos-userlanduserinvite
- name: UserlandUserList
  property_count: 3
  slug: workos-userlanduserlist
- name: UserlandUserOrganizationMembership
  property_count: 12
  slug: workos-userlanduserorganizationmembership
- name: UserlandUserOrganizationMembershipBaseList
  property_count: 3
  slug: workos-userlanduserorganizationmembershipbaselist
- name: UserlandUserOrganizationMembershipBaseWithUser
  property_count: 11
  slug: workos-userlanduserorganizationmembershipbasewithuser
- name: UserlandUserOrganizationMembershipBaseWithUserList
  property_count: 3
  slug: workos-userlanduserorganizationmembershipbasewithuserlist
- name: UserManagementLoginRequest
  property_count: 3
  slug: workos-usermanagementloginrequest
- name: UserObject
  property_count: 5
  slug: workos-userobject
- name: UserRoleAssignment
  property_count: 7
  slug: workos-userroleassignment
- name: UserRoleAssignmentList
  property_count: 3
  slug: workos-userroleassignmentlist
- name: ValidateApiKeyDto
  property_count: 1
  slug: workos-validate-api-key-dto
- name: ValidateApiKeyDto
  property_count: 1
  slug: workos-validateapikeydto
- name: VaultKeyMetadataResponse
  property_count: 0
  slug: workos-vault-key-metadata-response
- name: VaultKey
  property_count: 11
  slug: workos-vault-key
- name: VaultByokKeyProvider
  property_count: 0
  slug: workos-vaultbyokkeyprovider
- name: VerifyEmailAddressDto
  property_count: 1
  slug: workos-verifyemailaddressdto
- name: VerifyEmailResponse
  property_count: 1
  slug: workos-verifyemailresponse
- name: WaitlistEntry
  property_count: 9
  slug: workos-waitlist-entry
- name: Waitlist
  property_count: 4
  slug: workos-waitlist
- name: WaitlistUser
  property_count: 7
  slug: workos-waitlistuser
- name: WebhookEndpointJson
  property_count: 8
  slug: workos-webhook-endpoint-json
- name: WebhookEndpointList
  property_count: 3
  slug: workos-webhook-endpoint-list
- name: WebhookEndpointJson
  property_count: 8
  slug: workos-webhookendpointjson
- name: WebhookEndpointList
  property_count: 3
  slug: workos-webhookendpointlist
- name: WidgetSessionTokenDto
  property_count: 3
  slug: workos-widget-session-token-dto
- name: WidgetSessionTokenResponse
  property_count: 1
  slug: workos-widget-session-token-response
- name: WidgetSessionTokenDto
  property_count: 3
  slug: workos-widgetsessiontokendto
- name: WidgetSessionTokenResponse
  property_count: 1
  slug: workos-widgetsessiontokenresponse
json_structures:
- name: WorkOS Audit Event Structure
  property_count: 0
  slug: workos-audit-event-structure
- name: WorkOS Organization Structure
  property_count: 0
  slug: workos-organization-structure
- name: WorkOS Structure
  property_count: 0
  slug: workos-structure
- name: WorkOS User Structure
  property_count: 0
  slug: workos-user-structure
jsonld:
- class_count: 18
  name: Workos Context
  property_count: 5
  slug: workos-context
layout: provider
mcp_servers:
- description: ''
  name: Pipes MCP Server
  slug: pipes-mcp-server
- description: Remote MCP server at mcp.workos.com over HTTP.
  name: WorkOS MCP Server
  slug: workos
modified: '2026-09-16'
name: WorkOS
nav: Providers
network: true
overview: 'WorkOS publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Admin Portal API, API Keys API, Application.client Secrets API, and 54 more. Tagged areas include Authentication, Identity Provider, SSO, SAML, and OpenID Connect.


  The WorkOS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  WorkOS''s developer surface includes CLI, getting-started guide, authentication, documentation, API reference, engineering blog, changelog, and 107 more developer resources.'
plans:
- name: WorkOS Plans Pricing
  plan_count: 8
  slug: workos-plans-pricing
- name: WorkOS Price Estimates
  plan_count: 0
  slug: workos-price-estimates
random_paper: 37
rate_limits:
- limit_count: 15
  name: WorkOS Rate Limits
  slug: workos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WorkOS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: workos-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: WorkOS API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 6
  slug: workos-rules
score:
  band: exemplar
  composite: 78.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: base
      contribution: -2.18
      facet: open_source
      score: 50.5
      weight: 0.1
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 72.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.56
  coverage:
    artifact_dirs: 50
    catalog_earned: 85.5
    catalog_earned_first_party: 24.0
    catalog_gap: 29.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 81.4
    developer_ergonomics: 70.3
    discoverability: 75.0
    operational_transparency: 85.7
  open_source:
    applies: true
    score: 50.5
  previous_composite: 78.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/workos/workos-2026-06-20T201614.png
security:
- kind: authentication
  name: WorkOS Authentication
  slug: workos-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WorkOS Domain Security
  slug: workos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WorkOS Vulnerability Disclosure
  slug: workos-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: WorkOS Trust Center
  slug: workos-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: workos-widgets
  slug: workos-widgets
- name: workos
  slug: workos
slug: workos
tags:
- Authentication
- Identity Provider
- SSO
- SAML
- OpenID Connect
- SCIM
- Directory Sync
- Authorization
- FGA
- Audit Logs
- MFA
- B2B SaaS
- Agents
- MCP
- Identity Federation
website: https://workos.com
---
