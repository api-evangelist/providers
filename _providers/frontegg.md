---
access_model:
  confidence: medium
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 362
  human_in_the_loop: 20
  name: Frontegg Agentic Access
  operation_count: 532
  slug: frontegg-agentic-access
  summary_line: 532 operations · 362 acting · 20 human-in-the-loop
api_count: 3
apis:
- description: Frontegg Customer Identity and Access Management (CIAM) API as documented in the developer portal. Provides authentication, user, tenant, and entitlement management.
  name: Frontegg CIAM API
  slug: frontegg-api
- baseURL: https://api.frontegg.com
  baseurl_source: declared
  description: AsyncAPI 2.6 description of Frontegg's outbound webhook surface. Covers authentication, MFA, user lifecycle, tenant lifecycle, group, application, plan, API token, account security, and SCIM provision
  name: Frontegg Webhooks
  slug: frontegg-webhooks
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Invitations API from Frontegg — 4 operation(s) for account invitations.
  name: Frontegg Account Invitations API
  phrasing_intents:
  - id: TenantInvitesController_getTenantInviteForUser
    intent: Get a user's tenant invite
    question: Has the user I invited to my account already accepted the tenant invite?
  - id: TenantInvitesController_createTenantInviteForUser
    intent: Invite a user to a tenant
    question: How do I invite a specific user to join my account?
  - id: TenantInvitesController_deleteTenantInviteForUser
    intent: Revoke a user's tenant invite
    question: Can I cancel a tenant invite sent to a user?
  - id: TenantInvitesController_updateTenantInviteForUser
    intent: Extend or resend a user's tenant invite
    question: Can I extend the expiry of a user's tenant invite?
  - id: TenantInvitesController_verifyTenantInvite
    intent: Accept a tenant invite
    question: How does a user accept an invitation to join an account?
  - id: getInvitationConfiguration
    intent: Check tenant invitation settings
    question: Are account invitations enabled in my environment?
  - id: TenantInvitesV2Controller_createTenantInviteForUser
    intent: Invite a user to a tenant with roles
    question: Can I assign roles when inviting a user to an account?
  phrasing_ops: 7
  slug: frontegg-account-invitations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Invitations Settings API from Frontegg — 5 operation(s) for account invitations settings.
  name: Frontegg Account Invitations Settings API
  phrasing_intents:
  - id: TenantInvitesController_createTenantInvite
    intent: Create an account invite
    question: How do I send an invitation to a user in my account?
  - id: TenantInvitesController_getAllInvites
    intent: List all account invites
    question: Which account invite tokens exist across all my tenants?
  - id: TenantInvitesController_deleteTenantInvite
    intent: Revoke an account invite
    question: How do I cancel an account invite?
  - id: ActivationStrategyControllerV1_getActivationStrategy
    intent: Get the activation strategy
    question: What activation strategy is configured for my account?
  - id: ActivationStrategyControllerV1_createOrUpdateActivationStrategy
    intent: Set the activation strategy
    question: How do I change the activation code expiry?
  - id: InvitationStrategyControllerV1_getInvitationStrategy
    intent: Get the invitation strategy
    question: What invitation strategy is configured for my account?
  - id: InvitationStrategyControllerV1_createOrUpdateInvitationStrategy
    intent: Set the expiration of invitation codes
    question: How long do invite codes stay valid?
  phrasing_ops: 7
  slug: frontegg-account-invitations-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Migration API from Frontegg — 2 operation(s) for account migration.
  name: Frontegg Account Migration API
  phrasing_intents:
  - id: MigrationControllerV1_migrateTenants
    intent: Migrate existing accounts into the current environment
    question: How do I move my existing accounts into the current environment?
  - id: MigrationControllerV1_getMigrateTenantsStatus
    intent: Check the status of a tenant migration
    question: Has my tenant migration finished?
  phrasing_ops: 2
  slug: frontegg-account-migration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Roles API from Frontegg — 3 operation(s) for account roles.
  name: Frontegg Account Roles API
  phrasing_intents:
  - id: PermissionsControllerV2_getAllRoles
    intent: List roles in the environment
    question: What roles exist in my environment?
  - id: RolesControllerV2_addRole
    intent: Create a role
    question: How do I create a role with specific permissions?
  - id: RolesControllerV2_getDistinctLevels
    intent: List role levels
    question: What role levels are defined in the environment?
  - id: RolesControllerV2_getDistinctTenants
    intent: List accounts roles are assigned to
    question: Which accounts have roles assigned?
  phrasing_ops: 4
  slug: frontegg-account-roles-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Settings API from Frontegg — 2 operation(s) for account settings.
  name: Frontegg Account Settings API
  phrasing_intents:
  - id: AccountSettingsControllerV1_getSettings
    intent: Get an account's settings
    question: How do I read the account-level settings for my tenant?
  - id: AccountSettingsControllerV1_updateSettings
    intent: Update an account's settings
    question: How do I change an account's settings?
  - id: AccountSettingsControllerV1_getPublicSettings
    intent: Get an account's public settings
    question: How do I read the public settings of a tenant?
  phrasing_ops: 3
  slug: frontegg-account-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Accounts API from Frontegg — 6 operation(s) for accounts.
  name: Frontegg Accounts API
  phrasing_intents:
  - id: TenantControllerV1_getTenant
    intent: Get a tenant (account) by ID
    question: How do I look up a tenant's details using its ID?
  - id: TenantControllerV1_updateTenant
    intent: Update a tenant (account) via V1
    question: Can I update an account's name through the V1 endpoint?
  - id: TenantControllerV1_deleteTenant
    intent: Delete a tenant (account) via V1
    question: How do I delete a tenant and move its sub-accounts to the parent?
  - id: TenantControllerV1_createTenant
    intent: Create a tenant (account) via V1
    question: How do I create a new account with a custom ID?
  - id: TenantControllerV1_deleteCurrentTenant
    intent: Delete the current tenant (account)
    question: How do I delete the account I'm signed in to?
  - id: TenantControllerV1_lockTenants
    intent: Lock tenants in bulk
    question: How do I lock several tenants at once?
  - id: TenantControllerV1_unlockTenants
    intent: Unlock tenants in bulk
    question: How do I unlock a batch of tenants?
  - id: TenantControllerV1_addTenantMetadata
    intent: Add metadata to a tenant
    question: How do I attach custom metadata to an account?
  phrasing_ops: 12
  slug: frontegg-accounts-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The API Access Control API from Frontegg — 4 operation(s) for api access control.
  name: Frontegg API Access Control API
  phrasing_intents:
  - id: RoutesControllerV1_getMany
    intent: List configured access control routes
    question: Which routes are configured for access control and feature gating?
  - id: RoutesControllerV1_create
    intent: Create an access control route
    question: How do I protect a new endpoint with a policy?
  - id: RoutesControllerV1_getSingle
    intent: Get an access control route
    question: What policy and rules apply to one route?
  - id: RoutesControllerV1_delete
    intent: Delete an access control route
    question: How do I remove a route from access control?
  - id: RoutesControllerV1_update
    intent: Update an access control route
    question: Can I change the method or path of an existing route?
  - id: RoutesControllerV1_importOpenApi
    intent: Import routes from an OpenAPI spec
    question: Can I auto-create routes from an OpenAPI JSON file?
  - id: RoutesControllerV1_replaceRules
    intent: Set or replace a route's rules
    question: How do I define who can access a route with feature flags?
  phrasing_ops: 7
  slug: frontegg-api-access-control-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The API Access Control Configurations API from Frontegg — 1 operation(s) for api access control configurations.
  name: Frontegg API Access Control Configurations API
  phrasing_intents:
  - id: RoutesConfigurationsControllerV1_getRoutesConfiguration
    intent: Get the routes access control configuration
    question: What access control mode is set on my routes?
  - id: RoutesConfigurationsControllerV1_updateRoutesConfiguration
    intent: Update the routes access control configuration
    question: How do I change the access control mode on my routes?
  phrasing_ops: 2
  slug: frontegg-api-access-control-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The API Token API from Frontegg — 2 operation(s) for api token.
  name: Frontegg API Token API
  phrasing_intents:
  - id: AuthenticationApiTokenControllerV2_authApiToken
    intent: Authenticate a service with an API token
    question: How do I authenticate a back-end service using an API token from the Admin Portal?
  - id: AuthenticationApiTokenControllerV2_refreshToken
    intent: Refresh an API token session
    question: How do I renew a JWT access token using a refresh token?
  phrasing_ops: 2
  slug: frontegg-api-token-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The API Tokens API from Frontegg — 5 operation(s) for api tokens.
  name: Frontegg API Tokens API
  phrasing_intents:
  - id: TenantAccessTokensV1Controller_createTenantAccessToken
    intent: Create a tenant access token
    question: How do I issue a new access token for my tenant?
  - id: TenantAccessTokensV1Controller_getTenantAccessTokens
    intent: List a tenant's access tokens
    question: Which access tokens are issued to my tenant?
  - id: TenantAccessTokensV1Controller_deleteTenantAccessToken
    intent: Revoke a tenant access token
    question: How do I revoke an access token my tenant issued?
  - id: TenantApiTokensV1Controller_createTenantApiToken
    intent: Create a tenant API token (legacy v1)
    question: Is the older v1 route still used to create tenant API tokens?
  - id: TenantApiTokensV1Controller_getTenantsApiTokens
    intent: List a tenant's API tokens
    question: What client credentials tokens exist for my tenant?
  - id: TenantApiTokensV1Controller_deleteTenantApiToken
    intent: Revoke a tenant API token
    question: How do I revoke a client credentials token my tenant issued?
  - id: TenantApiTokensV1Controller_updateTenantApiToken
    intent: Update a tenant API token
    question: Can I rotate the roles on an existing tenant API token?
  - id: TenantApiTokenPublicKeysV1Controller_createPublicKey
    intent: Add a public key to a tenant API token
    question: How do I upload a public key so my tenant can authenticate with private_key_jwt?
  phrasing_ops: 13
  slug: frontegg-api-tokens-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Applications Settings API from Frontegg — 13 operation(s) for applications settings.
  name: Frontegg Applications Settings API
  phrasing_intents:
  - id: getApplications
    intent: List applications in the environment
    question: Which applications are configured in my environment?
  - id: createApplication
    intent: Create an application
    question: How do I add a new application with its URLs and access type?
  - id: getDefaultApplication
    intent: Get the default application
    question: What is the default application in my environment?
  - id: getApplicationById
    intent: Get an application's details
    question: How do I see the configuration of one application?
  - id: updateApplication
    intent: Update an application's configuration
    question: How do I change an application's login URL or frontend stack?
  - id: deleteApplication
    intent: Delete an application
    question: How do I remove an application from my environment?
  - id: getApplicationsTenantsAssignments
    intent: List tenant assignments for applications
    question: Which accounts have access to each application?
  - id: getApplicationTenantsAssignmentsByAppId
    intent: List accounts assigned to an application
    question: Which accounts have been assigned to a particular application?
  phrasing_ops: 20
  slug: frontegg-applications-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Core Settings API from Frontegg — 7 operation(s) for core settings.
  name: Frontegg Core Settings API
  phrasing_intents:
  - id: VendorConfigController_addOrUpdateConfig
    intent: Update the identity management configuration
    question: How do I change the default token expiration or refresh token settings?
  - id: VendorConfigController_getVendorConfig
    intent: Get the identity management configuration
    question: What identity management settings are configured in my environment?
  - id: CaptchaPolicyController_createCaptchaPolicy
    intent: Create a CAPTCHA policy
    question: How do I enable CAPTCHA for my environment with a new site key?
  - id: CaptchaPolicyController_updateCaptchaPolicy
    intent: Update the CAPTCHA policy
    question: How do I change the reCAPTCHA site key or secret key?
  - id: CaptchaPolicyController_getCaptchaPolicy
    intent: Get the CAPTCHA policy
    question: What CAPTCHA settings are configured for my environment?
  - id: JwtTemplateTargetingControllerV1_getJwtTemplateTargeting
    intent: Get JWT template targeting rules
    question: Which JWT template targeting rules are configured in my environment?
  - id: JwtTemplateTargetingControllerV1_createJwtTemplateTargeting
    intent: Create JWT template targeting rules
    question: How do I create JWT template targeting rules for my environment?
  - id: JwtTemplateTargetingControllerV1_updateJwtTemplateTargeting
    intent: Update JWT template targeting rules
    question: How do I change the JWT template targeting rules?
  phrasing_ops: 16
  slug: frontegg-core-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Custom Social OAuth Provider API from Frontegg — 2 operation(s) for custom social oauth provider.
  name: Frontegg Custom Social OAuth Provider API
  phrasing_intents:
  - id: CustomSsoV1Controller_createSsoProvider
    intent: Create a custom social login provider
    question: How do I let my users log in with a new social identity provider?
  - id: SsoV2Controller_getSsoProviders
    intent: List custom social login providers
    question: Which OAuth social login providers are configured in my environment?
  - id: CustomSsoV1Controller_updateSsoProvider
    intent: Update a custom social login provider
    question: How do I change the OAuth settings of an existing custom social login provider?
  - id: CustomSsoV1Controller_deleteCustomSsoConfig
    intent: Delete a custom social login provider
    question: How do I remove a custom social login provider from my environment?
  phrasing_ops: 4
  slug: frontegg-custom-social-oauth-provider-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Data Migration API from Frontegg — 5 operation(s) for data migration.
  name: Frontegg Data Migration API
  phrasing_intents:
  - id: UsersControllerV1_migrateUserFromAuth0
    intent: Migrate users from Auth0
    question: How do I bring my Auth0 users into a Frontegg tenant?
  - id: UsersControllerV1_migrateUserForVendor
    intent: Migrate one user into a tenant
    question: How do I import a single user into my tenant?
  - id: UsersControllerV1_bulkMigrateUserForVendor
    intent: Migrate users in bulk (v1)
    question: How do I bulk import users from a legacy system?
  - id: UsersControllerV1_checkBulkMigrationStatus
    intent: Check a bulk migration's status
    question: Has my bulk user migration finished?
  - id: UsersControllerV1_retriggerBulkMigration
    intent: Re-trigger a stuck bulk migration
    question: My bulk migration is stuck, can I restart it?
  - id: UsersControllerV2_bulkMigrateUserForVendor
    intent: Migrate vendor users in bulk (v2)
    question: Can I migrate vendor users in bulk with the v2 endpoint?
  phrasing_ops: 6
  slug: frontegg-data-migration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Delegation API from Frontegg — 1 operation(s) for delegation.
  name: Frontegg Delegation API
  phrasing_intents:
  - id: DelegationConfigurationControllerV1_getDelegationConfiguration
    intent: Get the delegation configuration
    question: Is delegation enabled for my environment's token exchange?
  - id: DelegationConfigurationControllerV1_createOrUpdateDelegationConfiguration
    intent: Enable or disable delegation
    question: How do I turn delegation on or off for the token exchange flow?
  phrasing_ops: 2
  slug: frontegg-delegation-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Domain Restrictions API from Frontegg — 4 operation(s) for domain restrictions.
  name: Frontegg Domain Restrictions API
  phrasing_intents:
  - id: DomainRestrictionsController_createDomainRestriction
    intent: Block an email domain
    question: How do I block signups from a specific email domain?
  - id: DomainRestrictionsController_getDomainRestrictions
    intent: List email domain restrictions
    question: Which email domains are restricted for my tenant?
  - id: DomainRestrictionsController_getDomainRestrictionsConfig
    intent: Get email domain restriction settings
    question: Is the email domain restriction check turned on?
  - id: DomainRestrictionsController_updateDomainRestrictionsConfig
    intent: Turn email domain restrictions on or off
    question: Can I temporarily turn off email domain restrictions?
  - id: DomainRestrictionsController_deleteDomainRestriction
    intent: Remove an email domain restriction
    question: How do I unblock a single email domain?
  - id: DomainRestrictionsController_createBulkDomainsRestriction
    intent: Replace all email domain restrictions
    question: Can I replace the whole email domain block list at once?
  phrasing_ops: 6
  slug: frontegg-domain-restrictions-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Email Configuration API from Frontegg — 2 operation(s) for email configuration.
  name: Frontegg Email Configuration API
  phrasing_intents:
  - id: MailConfigController_createOrUpdateMailConfig
    intent: Configure email settings using the v1 endpoint
    question: How do I set up SendGrid email sending for my environment with the v1 endpoint?
  - id: MailConfigController_getMailConfig
    intent: Get the email configuration
    question: What email settings are configured for my environment?
  - id: MailConfigController_deleteMailConfig
    intent: Delete the email configuration
    question: How do I remove the email configuration from my environment?
  - id: MailConfigController_createOrUpdateMailConfigV2
    intent: Configure email settings with the v2 endpoint
    question: How do I configure email for my environment with the v2 endpoint?
  phrasing_ops: 4
  slug: frontegg-email-configuration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Email Templates API from Frontegg — 3 operation(s) for email templates.
  name: Frontegg Email Templates API
  phrasing_intents:
  - id: MailV1Controller_addOrUpdateTemplate
    intent: Create or update an email template
    question: How do I customize the reset password email template?
  - id: MailV1Controller_getTemplateConfiguration
    intent: List email templates
    question: Which email templates are configured for my environment?
  - id: MailV1Controller_deleteTemplate
    intent: Delete an email template
    question: How do I remove an email template I no longer use?
  - id: MailV1Controller_getDefaultTemplateConfiguration
    intent: Get a default email template
    question: What does the default activation email template look like?
  phrasing_ops: 4
  slug: frontegg-email-templates-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Entitlements API from Frontegg — 3 operation(s) for entitlements.
  name: Frontegg Entitlements API
  phrasing_intents:
  - id: EntitlementsControllerV2_getEntitlements
    intent: List entitlements
    question: Which users have a given plan's entitlement?
  - id: EntitlementsControllerV2_createEntitlement
    intent: Grant a plan to a user or account
    question: How do I give a user a plan's entitlement?
  - id: EntitlementsControllerV2_createBatchEntitlements
    intent: Bulk grant plans to users or accounts
    question: Can I attach several plans to users in one call?
  - id: EntitlementsControllerV2_updateBatchEntitlements
    intent: Bulk update entitlements
    question: Can I change the expiration dates of many entitlements in one call?
  - id: EntitlementsControllerV2_deleteBatchEntitlements
    intent: Bulk revoke entitlements
    question: Can I revoke several entitlements at once?
  - id: EntitlementsControllerV2_getSingleEntitlement
    intent: Get one entitlement
    question: What plan and expiration does a specific entitlement have?
  - id: EntitlementsControllerV2_updateEntitlement
    intent: Change an entitlement's expiration
    question: Can I extend the expiration of an existing entitlement?
  - id: EntitlementsControllerV2_deleteEntitlement
    intent: Revoke an entitlement
    question: How do I remove a user's entitlement?
  phrasing_ops: 8
  slug: frontegg-entitlements-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Entitlements Check API from Frontegg — 3 operation(s) for entitlements check.
  name: Frontegg Entitlements Check API
  phrasing_intents:
  - id: OpenApiPDPController_isEntitledToFeature
    intent: Check if a user or tenant has a feature
    question: Can I check whether a user is entitled to a specific feature?
  - id: OpenApiPDPController_isEntitledToPermission
    intent: Check if a user has a permission
    question: Can I verify a user's entitlement to a permission before they access a route?
  - id: OpenApiPDPController_isEntitledToRoute
    intent: Check if a user can access a route
    question: Can I check whether a user is allowed to access a specific route before sending them there?
  phrasing_ops: 3
  slug: frontegg-entitlements-check-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Feature Flags API from Frontegg — 2 operation(s) for feature flags.
  name: Frontegg Feature Flags API
  phrasing_intents:
  - id: FeatureFlagsControllerV1_getFeatureFlags
    intent: List feature flags
    question: Which feature flags are configured in my product?
  - id: FeatureFlagsControllerV1_createFeatureFlag
    intent: Create a feature flag
    question: How do I turn a new feature on or off for users with a feature flag?
  - id: FeatureFlagsControllerV1_getSingleFeatureFlag
    intent: Get a feature flag
    question: What configuration does a specific feature flag have?
  - id: FeatureFlagsControllerV1_updateFeatureFlag
    intent: Update a feature flag
    question: How do I change the on/off state of an existing feature flag?
  - id: FeatureFlagsControllerV1_deleteFeatureFlag
    intent: Delete a feature flag
    question: How do I permanently remove a feature flag?
  phrasing_ops: 5
  slug: frontegg-feature-flags-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Features API from Frontegg — 4 operation(s) for features.
  name: Frontegg Features API
  phrasing_intents:
  - id: FeaturesControllerV1_getFeatures
    intent: List features with filtering and sorting
    question: Which features are enabled in my product?
  - id: FeaturesControllerV1_createFeature
    intent: Create a feature with permissions
    question: How do I add a new feature to my product?
  - id: FeaturesControllerV1_updateFeature
    intent: Update a feature's name, key or permissions
    question: Can I rename an existing feature?
  - id: FeaturesControllerV1_deleteFeature
    intent: Delete a feature
    question: How do I remove a feature I no longer need?
  - id: FeaturesControllerV2_create
    intent: Create a feature with metadata
    question: Can I attach custom metadata to a feature when I create it?
  - id: FeaturesControllerV2_update
    intent: Update a feature's metadata
    question: Can I add or change the metadata on an existing feature?
  phrasing_ops: 6
  slug: frontegg-features-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The General API from Frontegg — 5 operation(s) for general.
  name: Frontegg General API
  phrasing_intents:
  - id: AuthenticatioAuthenticationControllerV1_authenticateLocalUser
    intent: Log in a user with email and password
    question: How do I authenticate a user with their email and password?
  - id: AuthenticatioAuthenticationControllerV1_refreshToken
    intent: Refresh a user's JWT token
    question: How do I get a new JWT when the old one expires?
  - id: AuthenticatioAuthenticationControllerV1_logout
    intent: Log out a user
    question: How do I sign a user out by invalidating their refresh token?
  - id: UsersControllerV1_signUpUser
    intent: Sign up a new user and create a tenant
    question: How do I sign up a new user and create a new account at the same time?
  - id: UsersSignUpControllerV1_signUpUserUsername
    intent: Sign up a user by username
    question: How do I sign up a user using their username instead of an email?
  phrasing_ops: 5
  slug: frontegg-general-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The IP Restrictions API from Frontegg — 5 operation(s) for ip restrictions.
  name: Frontegg IP Restrictions API
  phrasing_intents:
  - id: IPRestrictionsControllerV1_createDomainRestriction
    intent: Set the account's IP allow/block strategy
    question: How do I change the IP restriction strategy for my account?
  - id: IPRestrictionsControllerV1_getIpRestrictionConfig
    intent: Get the account's IP allow/block setting
    question: Is my account set to allow or block IPs?
  - id: IPRestrictionsControllerV1_getAllIpRestrictions
    intent: List all IP restrictions
    question: Which IPs are currently allowed or blocked?
  - id: IPRestrictionsControllerV1_createIpRestriction
    intent: Add an IP to the allow or block list
    question: How do I allow a specific IP address?
  - id: IPRestrictionsControllerV1_testCurrentIp
    intent: Check my current IP against restrictions
    question: Is my current IP allowed by the IP restriction rules?
  - id: testCurrentIpInAllowList
    intent: Check my IP is in the allow list
    question: Is my current IP on the allow list?
  - id: IPRestrictionsControllerV1_deleteIpRestrictionById
    intent: Remove an IP restriction
    question: How do I remove an IP from the allow or block list?
  phrasing_ops: 7
  slug: frontegg-ip-restrictions-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Lockout Policy API from Frontegg — 1 operation(s) for lockout policy.
  name: Frontegg Lockout Policy API
  phrasing_intents:
  - id: LockoutPolicyController_createLockoutPolicy
    intent: Create a lockout policy
    question: How do I lock out users after a set number of failed logins?
  - id: LockoutPolicyController_updateLockoutPolicy
    intent: Update a lockout policy
    question: Can I raise the number of failed login attempts before lockout?
  - id: LockoutPolicyController_getLockoutPolicy
    intent: Get the account lockout policy
    question: How many failed login attempts are allowed before a user is locked out?
  phrasing_ops: 3
  slug: frontegg-lockout-policy-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The M2M Tokens API from Frontegg — 3 operation(s) for m2m tokens.
  name: Frontegg M2M Tokens API
  phrasing_intents:
  - id: VendorOnlyUserAccessTokensV1Controller_getActiveAccessTokens
    intent: List active user access tokens
    question: Which user access tokens are currently active for my account?
  - id: VendorOnlyUserAccessTokensV1Controller_getUserAccessTokenData
    intent: Get a user access token
    question: What are the details of one user access token?
  - id: VendorOnlyTenantAccessTokensV1Controller_getTenantAccessTokenData
    intent: Get an account access token
    question: What are the details of an account (tenant) access token?
  phrasing_ops: 3
  slug: frontegg-m2m-tokens-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Main API from Frontegg — 6 operation(s) for main.
  name: Frontegg Main API
  phrasing_intents:
  - id: AuditsController_getAudits
    intent: List audit logs for a vendor
    question: How do I see the audit trail for a vendor account?
  - id: AuditsController_addAudits
    intent: Log a custom audit event
    question: Can I add my own audit entry with a severity level?
  - id: AuditsController_getAuditsStats
    intent: Get audit statistics
    question: What do audit statistics look like for my tenant?
  - id: AuditsController_exportCsv
    intent: Export audit logs as CSV
    question: How do I export audit logs as a CSV file?
  - id: AuditsController_exportCsvToStream
    intent: Stream audit CSV with V2 filtering
    question: Can I stream a filtered audit CSV with the V2 export?
  - id: AuditsController_V2_getAudits
    intent: List audit logs (V2)
    question: Can I filter audit logs by user or email with the V2 endpoint?
  - id: AuditsController_V2_exportCsvToStream
    intent: Export audit logs as a CSV stream
    question: Can I download tenant audit logs as a CSV for compliance reporting?
  phrasing_ops: 7
  slug: frontegg-main-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Metrics API from Frontegg — 1 operation(s) for metrics.
  name: Frontegg Metrics API
  phrasing_intents:
  - id: MetricsController_getMetrics
    intent: Get audit metrics for entitlement usage
    question: How many audit events happened in my environment over a time range?
  phrasing_ops: 1
  slug: frontegg-metrics-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The MFA API from Frontegg — 26 operation(s) for mfa.
  name: Frontegg MFA API
  phrasing_intents:
  - id: AuthenticationMFAControllerV1_recoverMfa
    intent: Recover MFA with a backup code
    question: How do I let a user who lost their MFA device sign in with a backup recovery code?
  - id: UsersMfaControllerV1_disableAuthAppMfa
    intent: Disable MFA for a logged-in user
    question: How do I turn off multi-factor authentication for a user who is already logged in?
  - id: UsersMfaControllerV1_disableAuthenticatorMfa
    intent: Disable authenticator app MFA for a device
    question: How do I remove MFA from a specific authenticator app device?
  - id: UsersMfaControllerV1_preDisableSMSMfa
    intent: Pre-disable SMS MFA for a device
    question: How do I start removing SMS-based MFA from a device before the final step?
  - id: UsersMfaControllerV1_disableSMSMfa
    intent: Complete disabling SMS MFA for a device
    question: How do I finish removing SMS MFA from a device after the pre-disable step?
  - id: AuthenticationMFAControllerV1_verifyAuthenticatorMfaCode
    intent: Verify an authenticator app MFA code
    question: How do I validate the one-time code from a user's authenticator app during login?
  - id: AuthenticationMFAControllerV1_preVerifyEmailOtcMfa
    intent: Send an email MFA code to a user
    question: How do I send a one-time code to a user's email for MFA verification?
  - id: AuthenticationMFAControllerV1_verifyEmailOtcMfa
    intent: Verify an email MFA code
    question: How do I confirm the email code a user received for MFA?
  phrasing_ops: 26
  slug: frontegg-mfa-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The MFA Configuration API from Frontegg — 1 operation(s) for mfa configuration.
  name: Frontegg MFA Configuration API
  phrasing_intents:
  - id: MfaController_upsertMfaConfig
    intent: Update the MFA configuration
    question: How do I turn on SMS or email multi-factor authentication?
  - id: MfaController_getMfaConfig
    intent: Get the MFA configuration
    question: What MFA settings are enabled in my environment?
  phrasing_ops: 2
  slug: frontegg-mfa-configuration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The MFA Settings API from Frontegg — 2 operation(s) for mfa settings.
  name: Frontegg MFA Settings API
  phrasing_intents:
  - id: SecurityPolicyController_createMfaPolicy
    intent: Create a global MFA policy
    question: Can I create a new MFA policy that applies to all tenants?
  - id: SecurityPolicyController_updateSecurityPolicy
    intent: Update the global MFA policy
    question: How do I change the MFA policy for all tenants?
  - id: SecurityPolicyController_upsertSecurityPolicy
    intent: Create or update the global MFA policy
    question: How do I enforce MFA for every tenant at once?
  - id: SecurityPolicyController_getSecurityPolicy
    intent: Get the global MFA policy
    question: What MFA policy is enforced across all my tenants?
  - id: MFAStrategiesControllerV1_getMFAStrategies
    intent: List MFA strategies
    question: Which MFA strategies are configured in my environment?
  - id: MFAStrategiesControllerV1_createOrUpdateMFAStrategy
    intent: Create or update an MFA strategy
    question: How do I add a new MFA strategy?
  phrasing_ops: 6
  slug: frontegg-mfa-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The OIDC Configurations API from Frontegg — 1 operation(s) for oidc configurations.
  name: Frontegg OIDC Configurations API
  phrasing_intents:
  - id: OidcControllerV1_getOidcConifguration
    intent: Get the OIDC configuration
    question: Where can I find the OpenID Connect configuration for my environment?
  phrasing_ops: 1
  slug: frontegg-oidc-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Password Settings API from Frontegg — 11 operation(s) for password settings.
  name: Frontegg Password Settings API
  phrasing_intents:
  - id: PasswordPolicyController_addOrUpdatePasswordConfig
    intent: Set the environment-wide password policy
    question: How do I require a minimum password length across my whole environment?
  - id: PasswordPolicyController_getPasswordConfig
    intent: Get the password policy
    question: What is the minimum password length across all tenants?
  - id: PasswordHistoryPolicyController_createPolicy
    intent: Enable password history
    question: How do I stop users from reusing old passwords?
  - id: PasswordHistoryPolicyController_updatePolicy
    intent: Change the password history policy
    question: Can I turn off password history for a tenant?
  - id: PasswordHistoryPolicyController_getPolicy
    intent: Get the password history policy
    question: How many past passwords does each user have to avoid reusing?
  - id: UsersPasswordControllerV1_resetPassword
    intent: Send a password reset email
    question: How do I send a password reset email to a user?
  - id: UsersPasswordControllerV1_verifyResetPassword
    intent: Complete a password reset with a token
    question: How do I set a new password after receiving a reset token?
  - id: UsersPasswordControllerV1_changePassword
    intent: Change a logged-in user's password
    question: How do I change my own password?
  phrasing_ops: 15
  slug: frontegg-password-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Passwordless API from Frontegg — 6 operation(s) for passwordless.
  name: Frontegg Passwordless API
  phrasing_intents:
  - id: AuthenticationPasswordlessControllerV1_smsCodePreLogin
    intent: Send an SMS one-time code for passwordless login
    question: How do I send a one-time code to a user's phone for passwordless login?
  - id: AuthenticationPasswordlessControllerV1_smsCodePostLogin
    intent: Complete login with an SMS one-time code
    question: How do I finish passwordless login after the user enters the SMS code?
  - id: AuthenticationPasswordlessControllerV1_magicLinkPrelogin
    intent: Send a magic link to the user's email
    question: How do I send a magic link to a user's email for passwordless login?
  - id: AuthenticationPasswordlessControllerV1_magicLinkPostLogin
    intent: Complete login with a magic link
    question: How do I finish passwordless login after the user clicks the magic link?
  - id: AuthenticationPasswordlessControllerV1_emailCodePrelogin
    intent: Start email OTC sign-in
    question: How do I email a one-time code to a user so they can sign in without a password?
  - id: AuthenticationPasswordlessControllerV1_emailCodePostLogin
    intent: Complete login with an email one-time code
    question: How do I finish passwordless login after the user enters the email code?
  phrasing_ops: 6
  slug: frontegg-passwordless-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Permissions API from Frontegg — 4 operation(s) for permissions.
  name: Frontegg Permissions API
  phrasing_intents:
  - id: PermissionsControllerV1_getAllPermissions
    intent: List all permissions
    question: Which permissions are configured in my environment?
  - id: PermissionsControllerV1_addPermissions
    intent: Create a permission
    question: How do I add a new permission?
  - id: PermissionsControllerV1_deletePermission
    intent: Delete a permission
    question: How do I remove a permission?
  - id: PermissionsControllerV1_updatePermission
    intent: Update a permission
    question: Can I rename or re-describe an existing permission?
  - id: PermissionsControllerV1_setRolesToPermission
    intent: Assign a permission to roles
    question: How do I give a permission to several roles at once?
  - id: PermissionsControllerV1_updatePermissionsAssignmentType
    intent: Classify permissions for self-service
    question: How do I mark permissions as self-service?
  phrasing_ops: 6
  slug: frontegg-permissions-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Permissions Categories API from Frontegg — 2 operation(s) for permissions categories.
  name: Frontegg Permissions Categories API
  phrasing_intents:
  - id: PermissionsCategoriesController_getAllCategoriesWithPermissions
    intent: List permission categories
    question: What permission categories exist in my environment?
  - id: PermissionsCategoriesController_createPermissionCategory
    intent: Create a permission category
    question: How do I group permissions into a new category?
  - id: PermissionsCategoriesController_updateCategory
    intent: Update a permission category
    question: Can I rename or redescribe an existing permission category?
  - id: PermissionsCategoriesController_deleteCategory
    intent: Delete a permission category
    question: How do I remove a permission category?
  phrasing_ops: 4
  slug: frontegg-permissions-categories-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Personal Tokens API from Frontegg — 4 operation(s) for personal tokens.
  name: Frontegg Personal Tokens API
  phrasing_intents:
  - id: UserAccessTokensV1Controller_createUserAccessToken
    intent: Create an access token for a user
    question: How do I generate a new access token for a user?
  - id: UserAccessTokensV1Controller_getUserAccessTokens
    intent: List a user's access tokens
    question: Which access tokens exist for a given user?
  - id: UserAccessTokensV1Controller_deleteUserAccessToken
    intent: Revoke a user's access token
    question: How do I revoke an access token I issued to a user?
  - id: UserApiTokensV1Controller_createApiToken
    intent: Create an API token for a user
    question: How do I generate a client credentials token for a user?
  - id: UserApiTokensV1Controller_getApiTokens
    intent: List a user's API tokens
    question: What API tokens have been issued to a user?
  - id: UserApiTokensV1Controller_deleteApiToken
    intent: Revoke a user's API token
    question: How do I revoke a client credentials token I gave a user?
  phrasing_ops: 6
  slug: frontegg-personal-tokens-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Plans API from Frontegg — 6 operation(s) for plans.
  name: Frontegg Plans API
  phrasing_intents:
  - id: PlansControllerV1_getTenantPlans
    intent: List plans for a tenant
    question: Which plans are available to a specific account?
  - id: PlansControllerV1_getPlans
    intent: List all plans
    question: What plans exist across all accounts?
  - id: PlansControllerV1_createPlan
    intent: Create a plan
    question: How do I create a new plan with features and rules?
  - id: PlansControllerV1_getSinglePlan
    intent: Get a plan
    question: What features and entitlements does a plan include?
  - id: PlansControllerV1_updatePlan
    intent: Update a plan
    question: Can I change the features or rules on an existing plan?
  - id: PlansControllerV1_deletePlan
    intent: Delete a plan
    question: How do I delete a plan I no longer offer?
  - id: PlansControllerV1_getPlanFeatures
    intent: List a plan's features
    question: Which features are included in a given plan?
  - id: PlansControllerV1_linkFeaturesToPlan
    intent: Add features to a plan
    question: How do I attach new features to an existing plan?
  phrasing_ops: 9
  slug: frontegg-plans-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The ReBAC API from Frontegg — 9 operation(s) for rebac.
  name: Frontegg ReBAC API
  phrasing_intents:
  - id: EntityTypesV1Controller_getEntityTypes
    intent: List entity types in the schema
    question: What entity types are defined in my schema?
  - id: EntityTypesV1Controller_createEntityType
    intent: Create an entity type
    question: How do I define a new object type like document or folder?
  - id: EntityTypesV1Controller_getEntityType
    intent: Get an entity type
    question: What relations and actions does a given entity type have?
  - id: EntityTypesV1Controller_updateEntityType
    intent: Update an entity type
    question: Can I rename an existing entity type?
  - id: EntityTypesV1Controller_deleteEntityType
    intent: Delete an entity type
    question: How do I remove an entity type and its schema?
  - id: EntityTypesActionsV1Controller_createEntityTypeActions
    intent: Add actions to an entity type
    question: How do I define an action like edit or delete on an entity type?
  - id: EntityTypesActionsV1Controller_updateEntityTypeAction
    intent: Update an action's relation mappings
    question: Can I change which relations grant an action?
  - id: EntityTypesActionsV1Controller_deleteEntityTypeAction
    intent: Remove an action from an entity type
    question: How do I take away an action from an entity type?
  phrasing_ops: 14
  slug: frontegg-rebac-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Roles API from Frontegg — 4 operation(s) for roles.
  name: Frontegg Roles API
  phrasing_intents:
  - id: PermissionsControllerV1_getAllRoles
    intent: List all roles across accounts
    question: What roles exist across every account?
  - id: PermissionsControllerV1_addRoles
    intent: Create a role across all tenants
    question: How do I add a new role in Frontegg that applies to every account?
  - id: PermissionsControllerV1_deleteRole
    intent: Delete a role
    question: How do I remove a role?
  - id: PermissionsControllerV1_updateRole
    intent: Update a role's details
    question: Can I rename a role or change its description?
  - id: PermissionsControllerV1_setPermissionsToRole
    intent: Assign permissions to a role
    question: How do I give a role specific permissions?
  - id: PermissionsControllerV1_updateRoleTenant
    intent: Move a role to another account
    question: Can I change which account a role belongs to?
  phrasing_ops: 6
  slug: frontegg-roles-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SAML Configurations API from Frontegg — 2 operation(s) for saml configurations.
  name: Frontegg SAML Configurations API
  phrasing_intents:
  - id: SamlControllerV1_getVendorSamlConfig
    intent: Get the environment's SAML identity provider settings
    question: What SAML identity provider settings are configured for my environment?
  - id: SamlControllerV1_getSpCertificate
    intent: Get the service provider certificate
    question: What certificate does the service provider use for SAML authentication?
  phrasing_ops: 2
  slug: frontegg-saml-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SCIM Configurations API from Frontegg — 2 operation(s) for scim configurations.
  name: Frontegg SCIM Configurations API
  phrasing_intents:
  - id: Scim2ConnectionConfigController_create
    intent: Create a SCIM provisioning configuration
    question: How do I set up provisioning to a SaaS app using SCIM?
  - id: Scim2ConnectionConfigController_fetchAll
    intent: List SCIM provisioning configurations
    question: Which provisioning configurations are set up for SCIM in my environment?
  - id: Scim2ConnectionConfigController_fetchById
    intent: Get a SCIM provisioning configuration
    question: What are the settings of one SCIM configuration?
  - id: Scim2ConnectionConfigController_partialUpdate
    intent: Update a SCIM provisioning configuration
    question: How do I turn SCIM sync on or off for a configuration?
  - id: Scim2ConnectionConfigController_deleteById
    intent: Delete a SCIM provisioning configuration
    question: How do I remove a provisioning configuration?
  phrasing_ops: 5
  slug: frontegg-scim-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SCIM Settings API from Frontegg — 1 operation(s) for scim settings.
  name: Frontegg SCIM Settings API
  phrasing_intents:
  - id: Scim2ConnectionConfigController_fetchAll
    intent: List SCIM provisioning configurations
    question: Which SCIM provisioning configurations exist in my environment?
  phrasing_ops: 1
  slug: frontegg-scim-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Sessions Configuration API from Frontegg — 1 operation(s) for sessions configuration.
  name: Frontegg Sessions Configuration API
  phrasing_intents:
  - id: SessionConfigurationControllerV1_getVendorSessionConfiguration
    intent: Get the environment's session configuration
    question: What session configuration is my environment using?
  phrasing_ops: 1
  slug: frontegg-sessions-configuration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Sessions Management API from Frontegg — 1 operation(s) for sessions management.
  name: Frontegg Sessions Management API
  phrasing_intents:
  - id: SessionConfigurationControllerV1_getSessionConfiguration
    intent: Get the session configuration
    question: What is the current session idle and timeout configuration for my tenant?
  - id: SessionConfigurationControllerV1_createSessionConfiguration
    intent: Set the session configuration
    question: How do I change how long a session stays idle before it expires?
  phrasing_ops: 2
  slug: frontegg-sessions-management-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SMS API from Frontegg — 7 operation(s) for sms.
  name: Frontegg SMS API
  phrasing_intents:
  - id: UserPhoneNumbersControllerV1_getAllPhoneNumbers
    intent: List all user phone numbers (v1)
    question: Which phone numbers are registered across my environment?
  - id: UserPhoneNumbersControllerV1_createUserPhoneNumber
    intent: Set a user's phone number
    question: How do I add a phone number to a user's account?
  - id: UserPhoneNumbersControllerV1_preVerifyUserPhoneNumber
    intent: Send a verification code to a phone number
    question: How do I send a one-time code to a phone number before linking it to a user?
  - id: UserPhoneNumbersControllerV1_verifyCreateUserPhoneNumber
    intent: Confirm a phone number using a verification code
    question: How do I confirm a user's phone number with the one-time code they received?
  - id: UserPhoneNumbersControllerV1_deleteUserPhoneNumber
    intent: Start removing a user's phone number
    question: How do I begin removing a phone number from a user's account?
  - id: UserPhoneNumbersControllerV1_verifyDeleteUserPhoneNumber
    intent: Confirm removing a user's phone number
    question: How do I confirm the removal of a user's phone number?
  - id: UserPhoneNumbersControllerV1_getUserOwnPhoneNumbers
    intent: List my own phone numbers
    question: Which phone numbers are registered to my user account?
  - id: UserPhoneNumbersControllerV2_getAllPhoneNumbers
    intent: List all user phone numbers (v2)
    question: Which phone numbers are registered across my environment using the v2 endpoint?
  phrasing_ops: 8
  slug: frontegg-sms-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SMS Configuration API from Frontegg — 1 operation(s) for sms configuration.
  name: Frontegg SMS Configuration API
  phrasing_intents:
  - id: VendorSmsController_createSmsVendorConfig
    intent: Set or update the SMS configuration
    question: How do I set up SMS sending for my environment?
  - id: VendorSmsController_deleteSmsVendorConfig
    intent: Delete the SMS configuration
    question: How do I remove the SMS configuration?
  - id: VendorSmsController_getSmsVendorConfig
    intent: Get the SMS configuration
    question: What SMS configuration is set up for my environment?
  phrasing_ops: 3
  slug: frontegg-sms-configuration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SMS Templates API from Frontegg — 4 operation(s) for sms templates.
  name: Frontegg SMS Templates API
  phrasing_intents:
  - id: VendorSmsController_getAllSmsTemplates
    intent: List SMS templates
    question: Which SMS templates are configured for my environment?
  - id: VendorSmsController_getSmsTemplate
    intent: Get an SMS template by type
    question: How do I read one SMS template by its type?
  - id: VendorSmsController_deleteSmsTemplate
    intent: Delete an SMS template
    question: How do I remove an SMS template?
  - id: VendorSmsController_createSmsTemplate
    intent: Create or update an SMS template
    question: How do I set the text of a SMS template?
  - id: VendorSmsController_getSmsDefaultTemplate
    intent: Get a vendor's default SMS template
    question: What text does my vendor's default SMS template use?
  - id: VendorSmsController_getAllSmsDefaultTemplates
    intent: List all default SMS templates
    question: Which default SMS templates exist?
  phrasing_ops: 6
  slug: frontegg-sms-templates-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SSO Configurations API from Frontegg — 12 operation(s) for sso configurations.
  name: Frontegg SSO Configurations API
  phrasing_intents:
  - id: SsoConfigurationControllerV1_createSsoConfiguration
    intent: Create an IDP SSO configuration
    question: How do I set up single sign-on for my account with an IDP endpoint?
  - id: SsoConfigurationControllerV1_getSsoConfigurations
    intent: List SSO configurations
    question: Which SSO configurations are set up for my tenant?
  - id: SsoConfigurationControllerV1_deleteSsoConfiguration
    intent: Delete an SSO configuration
    question: How do I remove an SSO configuration from my tenant?
  - id: SsoConfigurationControllerV1_updateSsoConfiguration
    intent: Update an IDP SSO configuration
    question: How do I change the settings of an existing SSO configuration?
  - id: SsoConfigurationControllerV1_createSsoConfigurationByMetadata
    intent: Create SSO from identity provider metadata
    question: Can I import an SSO configuration from an identity provider's metadata file?
  - id: SsoConfigurationControllerV1_updateSsoConfigurationByMetadata
    intent: Update SSO from identity provider metadata
    question: Can I refresh an existing SSO configuration with new identity provider metadata?
  - id: SsoDomainControllerV1_createSsoDomain
    intent: Add a domain to an SSO configuration
    question: How do I add a new domain to an existing SSO configuration?
  - id: SsoDomainControllerV1_deleteSsoDomain
    intent: Remove a domain from an SSO configuration
    question: How do I remove a domain from an SSO configuration?
  phrasing_ops: 18
  slug: frontegg-sso-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SSO Settings API from Frontegg — 6 operation(s) for sso settings.
  name: Frontegg SSO Settings API
  phrasing_intents:
  - id: SamlControllerV1_getSpMetadata
    intent: Get the SSO service provider metadata
    question: Where do I get the service provider metadata for SSO?
  - id: ExcludeEmailsFromSSOV1_excludeSSOEmail
    intent: Exclude an email from SSO
    question: How do I let a specific email address bypass single sign-on?
  - id: ExcludeEmailsFromSSOV1_getSSOExcludedEmails
    intent: List emails excluded from SSO
    question: Which email addresses are excluded from single sign-on enforcement?
  - id: ExcludeEmailsFromSSOV1_deleteSSOExcludedEmail
    intent: Remove an email from SSO exclusions
    question: How do I stop excluding an email address from SSO?
  - id: VendorOnlySsoConfigurationControllerV1_forceSsoDomainValidation
    intent: Force SSO domain validation
    question: Can I force a domain to validate its SSO configuration?
  - id: SsoPerTenantControllerV1_getSSOPerTenantConfig
    intent: Get SSO per-tenant configuration
    question: What SSO settings are configured for my account?
  - id: SsoPerTenantControllerV1_createOrUpdateSSOPerTenantConfig
    intent: Set per-tenant SSO settings
    question: How do I configure single sign-on for each tenant separately?
  - id: OidcControllerV1_configureOidc
    intent: Configure an OpenID Connect identity provider
    question: How do I set up an OpenID Connect identity provider?
  phrasing_ops: 8
  slug: frontegg-sso-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Sub-accounts and Hierarchy API from Frontegg — 1 operation(s) for sub-accounts and hierarchy.
  name: Frontegg Sub-accounts and Hierarchy API
  phrasing_intents:
  - id: TenantHierarchyControllerV1_createSubTenants
    intent: Add a sub-account to the hierarchy
    question: How do I make an existing account a sub-account of another account?
  - id: TenantHierarchyControllerV1_deleteSubTenant
    intent: Delete a sub-account from the hierarchy
    question: How do I remove a sub-account from the tenant hierarchy?
  phrasing_ops: 2
  slug: frontegg-sub-accounts-and-hierarchy-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Tenants_other API from Frontegg — 1 operation(s) for tenants_other.
  name: Frontegg Tenants_other API
  phrasing_intents:
  - id: TenantControllerV2_getTenantByAlias
    intent: Look up a tenant by its alias
    question: How do I find a tenant when I only have its alias?
  phrasing_ops: 1
  slug: frontegg-tenants-other-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Emails Policy API from Frontegg — 1 operation(s) for user emails policy.
  name: Frontegg User Emails Policy API
  phrasing_intents:
  - id: UserEmailsPolicyControllerV1_getUserEmailsPolicy
    intent: Get the user email change policy
    question: Can users change their own email address right now?
  - id: UserEmailsPolicyControllerV1_createOrUpdateUserEmailsPolicy
    intent: Allow or disallow users changing their email
    question: How do I stop users from changing their own email address?
  phrasing_ops: 2
  slug: frontegg-user-emails-policy-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Groups API from Frontegg — 7 operation(s) for user groups.
  name: Frontegg User Groups API
  phrasing_intents:
  - id: GroupsControllerV1_getAllGroups
    intent: List all user groups
    question: What user groups exist in my account?
  - id: GroupsControllerV1_createGroup
    intent: Create a user group
    question: How do I create a new group of users?
  - id: GroupsControllerV1_getGroupsByIds
    intent: Look up user groups by ID
    question: Can I fetch several groups by their IDs in one call?
  - id: GroupsControllerV1_updateGroup
    intent: Update a user group
    question: Can I rename an existing group?
  - id: GroupsControllerV1_deleteGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: GroupsControllerV1_getGroupById
    intent: Get a user group
    question: How do I look up one group by its ID?
  - id: GroupsControllerV1_getGroupsConfiguration
    intent: Get user group settings
    question: Are user groups enabled in my environment?
  - id: GroupsControllerV1_createOrUpdateGroupsConfiguration
    intent: Enable or disable user groups
    question: How do I turn user groups on or off?
  phrasing_ops: 13
  slug: frontegg-user-groups-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Management API from Frontegg — 42 operation(s) for user management.
  name: Frontegg User Management API
  phrasing_intents:
  - id: UsersTenantsControllerV1_disableUserTenant
    intent: Disable a user in a tenant
    question: How do I lock out a user from a tenant account?
  - id: UsersTenantsControllerV1_enableUserTenant
    intent: Enable a disabled user in a tenant
    question: How do I unlock a user who was disabled in a tenant?
  - id: TenantUserStatsControllerV1_getTenantUserStats
    intent: Get stats for users in a tenant
    question: How many users exist in my tenant?
  - id: TemporaryUsersV1Controller_editTimeLimit
    intent: Set a temporary user's expiration
    question: How do I set a temporary user to expire after a number of seconds?
  - id: TemporaryUsersV1Controller_setUserPermanent
    intent: Make a temporary user permanent
    question: How do I make a temporary user a permanent user?
  - id: TemporaryUsersV1Controller_getConfiguration
    intent: Get temporary user settings
    question: Is the temporary user policy enabled in my environment?
  - id: UserEmailsControllerV1_getAllEmails
    intent: List all user emails
    question: Which email addresses are registered for users in my environment?
  - id: UserEmailsControllerV1_createUserEmail
    intent: Add a user email
    question: How do I add a new email address for a user?
  phrasing_ops: 50
  slug: frontegg-user-management-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Pools API from Frontegg — 15 operation(s) for user pools.
  name: Frontegg User Pools API
  phrasing_intents:
  - id: UserSourcesControllerV1_getUserSources
    intent: List user sources in the environment
    question: Which user sources are configured in my environment?
  - id: UserSourcesControllerV1_getUserSource
    intent: Get a user source by ID
    question: How do I look up one user source by its ID?
  - id: UserSourcesControllerV1_deleteUserSource
    intent: Delete a user source
    question: How do I remove a user source from my environment?
  - id: UserSourcesControllerV1_createAuth0ExternalUserSource
    intent: Create an Auth0 external user source
    question: How do I connect my Auth0 tenant as an external user source?
  - id: UserSourcesControllerV1_createCognitoExternalUserSource
    intent: Create a Cognito external user source
    question: How do I connect my Cognito user pool as an external user source?
  - id: UserSourcesControllerV1_createFirebaseExternalUserSource
    intent: Create a Firebase external user source
    question: How do I connect my Firebase project as an external user source?
  - id: UserSourcesControllerV1_createCustomCodeExternalUserSource
    intent: Create a custom-code external user source
    question: How do I add a custom-code user source that fetches users from my own endpoint?
  - id: UserSourcesControllerV1_createFederationUserSource
    intent: Create a federation user source
    question: How do I create a federation user source to combine several identity sources?
  phrasing_ops: 18
  slug: frontegg-user-pools-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Sessions API from Frontegg — 3 operation(s) for user sessions.
  name: Frontegg User Sessions API
  phrasing_intents:
  - id: UserSessionsControllerV1_deleteAllUserActiveSessions
    intent: End all of a user's active sessions
    question: How do I sign a user out of every device at once?
  - id: UserSessionsControllerV1_deleteUserSession
    intent: End one of a user's active sessions
    question: How do I revoke just one active session for a user?
  - id: UserSessionsControllerV1_getActiveSessions
    intent: List a user's active sessions
    question: Which devices is a user signed in from right now?
  phrasing_ops: 3
  slug: frontegg-user-sessions-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Users API from Frontegg — 25 operation(s) for users.
  name: Frontegg Users API
  phrasing_intents:
  - id: TemporaryUsersV1Controller_updateConfiguration
    intent: Enable or disable temporary users
    question: Can I turn on temporary users for my environment?
  - id: UsersControllerV1_updateUserForVendor
    intent: Update a user's profile
    question: How do I change a user's phone number or profile picture?
  - id: VendorOnlyUsers_getUserById
    intent: Look up a user across all tenants
    question: Can I fetch a user record without knowing which tenant it belongs to?
  - id: VendorOnlyUsers_MFAUnenroll
    intent: Unenroll a user from MFA across tenants
    question: How do I remove MFA from a user no matter which tenant they are in?
  - id: VendorOnlyUsers_verifyUserPassword
    intent: Verify a user's password
    question: Can I check whether a user's email and password are correct?
  - id: VendorOnlyUsers_createUser
    intent: Create a user for management testing
    question: How do I create a test user with MFA bypassed?
  - id: UsersTenantsControllerV1_getUserTenantsStatuses
    intent: Check account statuses of vendor users
    question: Which of my vendor users are active, suspended or deleted?
  - id: UserPhoneNumbersControllerV1_createUserPhoneNumberVendor
    intent: Add a verified phone number to a user
    question: How do I add a phone number to a user so it is verified by default?
  phrasing_ops: 26
  slug: frontegg-users-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Users-applications Management API from Frontegg — 4 operation(s) for users-applications management.
  name: Frontegg Users-applications Management API
  phrasing_intents:
  - id: ApplicationsControllerV1_getUsersForApplication
    intent: List users assigned to an application
    question: Which users have access to a given application?
  - id: ApplicationsControllerV1_getApplicationsForUser
    intent: List applications a user has access to
    question: What applications can a particular user access?
  - id: ApplicationsControllerV1_assignUsersToApplication
    intent: Assign users to an application
    question: How do I give several users access to an application?
  - id: ApplicationsControllerV1_unassignUsersFromApplication
    intent: Remove users from an application
    question: How do I revoke a user's access to an application?
  - id: ApplicationsActiveUserTenantsControllerV1_getUserApplicationActiveTenants
    intent: List the active tenants a user has in an application
    question: Which active tenants does a given user belong to in an application?
  - id: ApplicationsActiveUserTenantsControllerV1_switchUserApplicationActiveTenant
    intent: Switch a user's active tenant in an application
    question: How do I switch a user's active tenant account in an application?
  phrasing_ops: 6
  slug: frontegg-users-applications-management-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Account Hierarchy API from Frontegg, for account hierarchy.
  name: Frontegg Account Hierarchy API
  phrasing_intents:
  - id: TenantHierarchyControllerV1_createSubTenants
    intent: Add a sub-tenant to a parent
    question: How do I put an existing tenant under a parent tenant in the hierarchy?
  - id: TenantHierarchyControllerV1_deleteSubTenant
    intent: Remove a sub-tenant from the hierarchy
    question: How do I take a sub-tenant out of the hierarchy?
  phrasing_ops: 2
  slug: frontegg-account-hierarchy-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Accounts Settings API from Frontegg, for accounts settings.
  name: Frontegg Accounts Settings API
  phrasing_intents:
  - id: AccountSettingsControllerV1_getSettings
    intent: Get a tenant's account settings
    question: How do I read the account settings for a tenant?
  - id: AccountSettingsControllerV1_updateSettings
    intent: Update a tenant's account settings
    question: How do I change the account settings of a tenant?
  - id: AccountSettingsControllerV1_getPublicSettings
    intent: Get a tenant's public account settings
    question: What public account settings does my tenant have?
  phrasing_ops: 3
  slug: frontegg-accounts-settings-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The API (tenant) tokens API from Frontegg, for api (tenant) tokens.
  name: Frontegg API (tenant) tokens API
  phrasing_intents:
  - id: TenantAccessTokensV1Controller_createTenantAccessToken
    intent: Create a tenant access token
    question: How do I issue a new access token for a tenant?
  - id: TenantAccessTokensV1Controller_getTenantAccessTokens
    intent: List a tenant's access tokens
    question: Which access tokens are issued to my tenant?
  - id: TenantAccessTokensV1Controller_deleteTenantAccessToken
    intent: Revoke a tenant access token
    question: How do I revoke an access token issued to a tenant?
  - id: TenantApiTokensV1Controller_createTenantApiToken
    intent: Create a tenant client credentials token (v1)
    question: Can I still create a tenant API token with the older v1 route?
  - id: TenantApiTokensV1Controller_getTenantsApiTokens
    intent: List a tenant's client credentials tokens
    question: What client credentials tokens exist for my tenant?
  - id: TenantApiTokensV1Controller_deleteTenantApiToken
    intent: Delete a tenant client credentials token
    question: How do I delete a tenant API token?
  - id: TenantApiTokensV1Controller_updateTenantApiToken
    intent: Update a tenant client credentials token (v1)
    question: Can I rename or re-role an existing tenant API token?
  - id: TenantApiTokensV2Controller_createTenantApiToken
    intent: Create a tenant client credentials token (v2)
    question: What does the v2 route for tenant API tokens accept?
  phrasing_ops: 8
  slug: frontegg-api-tenant-tokens-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The env-auth_other API from Frontegg, for env-auth_other.
  name: Frontegg Env Auth Other API
  phrasing_intents:
  - id: authenticate_vendor
    intent: Authenticate an environment to get a management token
    question: How do I get a management token for my environment using the client ID and secret?
  phrasing_ops: 1
  slug: frontegg-env-auth-other-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The M2M API from Frontegg, for m2m.
  name: Frontegg M2M API
  phrasing_intents:
  - id: VendorOnlyUserAccessTokensV1Controller_getActiveAccessTokens
    intent: List active user access tokens
    question: Which user access tokens are currently active?
  - id: VendorOnlyUserAccessTokensV1Controller_getUserAccessTokenData
    intent: Get a user access token
    question: What are the details of one user access token?
  - id: VendorOnlyTenantAccessTokensV1Controller_getTenantAccessTokenData
    intent: Get a tenant access token
    question: What are the details of one tenant access token?
  phrasing_ops: 3
  slug: frontegg-m2m-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The OIDC Configurations Details API from Frontegg, for oidc configurations details.
  name: Frontegg OIDC Configurations Details API
  phrasing_intents:
  - id: OidcControllerV1_getOidcConifguration
    intent: Get the OIDC configuration
    question: What OIDC configuration does my SSO setup use?
  phrasing_ops: 1
  slug: frontegg-oidc-configurations-details-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Permission categories API from Frontegg, for permission categories.
  name: Frontegg Permission categories API
  phrasing_intents:
  - id: PermissionsCategoriesController_getAllCategoriesWithPermissions
    intent: List permission categories
    question: What permission categories exist in my vendor?
  - id: PermissionsCategoriesController_createPermissionCategory
    intent: Create a permission category
    question: How do I add a new category for grouping permissions?
  - id: PermissionsCategoriesController_updateCategory
    intent: Update a permission category
    question: Can I rename an existing permission category?
  - id: PermissionsCategoriesController_deleteCategory
    intent: Delete a permission category
    question: How do I remove a permission category?
  phrasing_ops: 4
  slug: frontegg-permission-categories-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Plans (Formerly Bundles) API from Frontegg, for plans (formerly bundles).
  name: Frontegg Plans (Formerly Bundles) API
  phrasing_intents:
  - id: PlansControllerV1_getPlans
    intent: List feature plans
    question: Which feature plans are available in my product?
  - id: PlansControllerV1_createPlan
    intent: Create a feature plan
    question: How do I create a new feature plan?
  - id: PlansControllerV1_getSinglePlan
    intent: Get a feature plan
    question: What features are included in a particular plan?
  - id: PlansControllerV1_updatePlan
    intent: Update a feature plan
    question: Can I rename an existing feature plan?
  - id: PlansControllerV1_deletePlan
    intent: Delete a feature plan
    question: How do I delete a feature plan?
  - id: PlansControllerV1_getPlanFeatures
    intent: List features in a plan
    question: Which features belong to a given plan?
  - id: PlansControllerV1_linkFeaturesToPlan
    intent: Add features to a plan
    question: How do I attach features to a plan?
  - id: PlansControllerV1_unlinkFeaturesFromPlan
    intent: Remove features from a plan
    question: Can I detach features from a plan?
  phrasing_ops: 8
  slug: frontegg-plans-formerly-bundles-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The SAML Configurations Details API from Frontegg, for saml configurations details.
  name: Frontegg SAML Configurations Details API
  phrasing_intents:
  - id: SamlControllerV1_getVendorSamlConfig
    intent: Get the SSO SAML configuration
    question: What SAML configuration does my SSO service provider use?
  - id: SamlControllerV1_getSpCertificate
    intent: Get the service provider certificate
    question: Where do I get the service provider certificate for SSO?
  phrasing_ops: 2
  slug: frontegg-saml-configurations-details-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The SCIM Setup API from Frontegg, for scim setup.
  name: Frontegg SCIM Setup API
  phrasing_intents:
  - id: Scim2ConnectionConfigController_create
    intent: Create a SCIM provisioning configuration
    question: How do I set up provisioning for my identity provider with SCIM?
  - id: Scim2ConnectionConfigController_fetchById
    intent: Get a SCIM configuration
    question: What source and sync settings does a SCIM configuration have?
  - id: Scim2ConnectionConfigController_partialUpdate
    intent: Update a SCIM configuration
    question: Can I turn off provisioning sync on an existing SCIM configuration?
  - id: Scim2ConnectionConfigController_deleteById
    intent: Delete a SCIM configuration
    question: How do I remove a provisioning configuration?
  phrasing_ops: 4
  slug: frontegg-scim-setup-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Tenants (Accounts) API from Frontegg, for tenants (accounts).
  name: Frontegg Tenants (Accounts) API
  phrasing_intents:
  - id: TenantControllerV1_getTenant
    intent: Get a tenant by ID (legacy v1)
    question: How do I look up a tenant's details with the older v1 route?
  - id: TenantControllerV1_updateTenant
    intent: Update a tenant (legacy v1)
    question: Can I update a tenant's details with the older v1 route?
  - id: TenantControllerV1_deleteTenant
    intent: Delete a tenant (legacy v1)
    question: How do I delete a tenant and its users with the older v1 route?
  - id: TenantControllerV1_createTenant
    intent: Create a tenant (legacy v1)
    question: How do I create a new tenant with the older v1 route?
  - id: TenantControllerV1_deleteCurrentTenant
    intent: Delete my current tenant and its users
    question: How do I permanently remove the tenant my user token belongs to?
  - id: TenantControllerV1_addTenantMetadata
    intent: Add metadata to a tenant (legacy v1)
    question: How do I attach custom metadata to a tenant with the older v1 route?
  - id: TenantControllerV1_deleteTenantMetadata
    intent: Remove a metadata key from a tenant (legacy v1)
    question: How do I remove a custom metadata key from a tenant with the older v1 route?
  - id: TenantControllerV2_getTenants
    intent: List all tenants (v2)
    question: How do I list every tenant in my account with the v2 route?
  phrasing_ops: 10
  slug: frontegg-tenants-accounts-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Tenants migration API from Frontegg, for tenants migration.
  name: Frontegg Tenants migration API
  phrasing_intents:
  - id: MigrationControllerV1_migrateTenants
    intent: Migrate tenants to the new entitlements system
    question: How do I move my tenants to the new entitlements platform?
  - id: MigrationControllerV1_getMigrateTenantsStatus
    intent: Check a tenant migration's status
    question: Has my tenant migration finished?
  phrasing_ops: 2
  slug: frontegg-tenants-migration-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The User management (multi-app) API from Frontegg, for user management (multi-app).
  name: Frontegg User management (multi-app) API
  phrasing_intents:
  - id: ApplicationsControllerV1_getUsersForApplication
    intent: List users of an application
    question: Which users have access to a given application?
  - id: ApplicationsControllerV1_getApplicationsForUser
    intent: List applications a user belongs to
    question: What applications is a particular user assigned to?
  - id: ApplicationsControllerV1_getApplicationsForMultipleUsers
    intent: List applications for several users
    question: Can I get the applications assigned to a list of users at once?
  - id: ApplicationsControllerV1_getUsersForMultipleApplications
    intent: List users of several applications
    question: Can I find all users of a batch of applications in one call?
  - id: ApplicationsControllerV1_assignUsersToApplication
    intent: Assign users to an application
    question: How do I give several users access to an application?
  - id: ApplicationsControllerV1_unassignUsersFromApplication
    intent: Remove users from an application
    question: Can I revoke access for several users from an application?
  - id: ApplicationsControllerV1_assignUserToMultipleApplications
    intent: Assign a user to several applications
    question: Can I give one user access to multiple applications at once?
  - id: ApplicationsControllerV1_unassignUserFromMultipleApplications
    intent: Remove a user from several applications
    question: Can I revoke a user's access to many applications in one call?
  phrasing_ops: 10
  slug: frontegg-user-management-multi-app-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The User Phone Numbers API from Frontegg, for user phone numbers.
  name: Frontegg User Phone Numbers API
  phrasing_intents:
  - id: UserPhoneNumbersControllerV1_getAllPhoneNumbers
    intent: List all user phone numbers
    question: Which phone numbers are on file for my users?
  - id: UserPhoneNumbersControllerV1_createUserPhoneNumber
    intent: Add a phone number to a user
    question: How do I add a phone number to a user's account?
  - id: UserPhoneNumbersControllerV1_preVerifyUserPhoneNumber
    intent: Send a verification code to a phone number
    question: How do I send a one-time code to a user's phone number before adding it?
  - id: UserPhoneNumbersControllerV1_verifyCreateUserPhoneNumber
    intent: Verify a phone number during creation
    question: How do I verify a new user's phone number with the code I sent them?
  - id: UserPhoneNumbersControllerV1_deleteUserPhoneNumber
    intent: Remove a phone number from a user
    question: How do I remove a phone number from a user's account?
  - id: UserPhoneNumbersControllerV1_verifyDeleteUserPhoneNumber
    intent: Confirm removing a user's phone number
    question: How do I confirm the removal of a user's phone number with the code I sent?
  - id: UserPhoneNumbersControllerV1_createUserPhoneNumberVendor
    intent: Add a phone number to a user as a vendor
    question: How does a vendor add a phone number to a user's account?
  - id: UserPhoneNumbersControllerV1_deleteUserPhoneNumberVendor
    intent: Delete a user's phone number as a vendor
    question: How does a vendor remove a phone number from a user without verification?
  phrasing_ops: 8
  slug: frontegg-user-phone-numbers-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The User sources (pools) API from Frontegg, for user sources (pools).
  name: Frontegg User sources (pools) API
  phrasing_intents:
  - id: UserSourcesControllerV1_getUserSources
    intent: List user sources
    question: Which user sources exist for my vendor?
  - id: UserSourcesControllerV1_getUserSource
    intent: Get a user source
    question: What configuration does one user source have?
  - id: UserSourcesControllerV1_deleteUserSource
    intent: Delete a user source
    question: How do I remove a user source?
  - id: UserSourcesControllerV1_createAuth0ExternalUserSource
    intent: Create an Auth0 user source
    question: How do I connect my Auth0 tenant as a user source?
  - id: UserSourcesControllerV1_createCognitoExternalUserSource
    intent: Create a Cognito user source
    question: Can I add a Cognito user source for my federated users?
  - id: UserSourcesControllerV1_createFirebaseExternalUserSource
    intent: Create a Firebase user source
    question: How do I federate Firebase users into my product?
  - id: UserSourcesControllerV1_createCustomCodeExternalUserSource
    intent: Create a custom-code user source
    question: Can I federate users from my own code-based user source?
  - id: UserSourcesControllerV1_createFederationUserSource
    intent: Create a federation user source
    question: How do I federate users from an identity provider?
  phrasing_ops: 16
  slug: frontegg-user-sources-pools-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Vendor-only user management API from Frontegg, for vendor-only user management.
  name: Frontegg Vendor-only user management API
  phrasing_intents:
  - id: UserPhoneNumbersControllerV1_createUserPhoneNumberVendor
    intent: Add a verified phone number to a user
    question: How do I add a phone number to a user's profile as a vendor?
  - id: UserPhoneNumbersControllerV1_deleteUserPhoneNumberVendor
    intent: Remove a user's phone number
    question: Can a vendor remove a phone number from a user's profile?
  phrasing_ops: 2
  slug: frontegg-vendor-only-user-management-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Subaccounts API from Frontegg, for subaccounts.
  name: Frontegg Subaccounts API
  phrasing_intents:
  - id: SubTenantControllerV1_createSubTenant
    intent: Create a sub-account
    question: How do I create a sub-account under a parent account?
  - id: SubTenantControllerV1_updateSubTenantManagement
    intent: Make a sub-account a reseller
    question: How do I give a sub-account multi-seller management?
  - id: SubTenantControllerV1_updateSubTenantHierarchySettings
    intent: Set sub-account access defaults
    question: How do I force sub-account access on all users?
  - id: SubTenantControllerV1_deleteSubTenant
    intent: Delete a sub-account
    question: How do I delete a sub-account?
  - id: TenantHierarchyControllerV1_getSubTenants
    intent: List sub-accounts
    question: Which sub-accounts exist under my account?
  - id: TenantHierarchyControllerV1_getParentTenants
    intent: List parent accounts
    question: Which parent accounts are in the hierarchy?
  - id: TenantHierarchyControllerV1_getSubTenantsTree
    intent: Get the sub-account hierarchy tree
    question: Can I get the sub-account hierarchy as a tree?
  phrasing_ops: 7
  slug: frontegg-subaccounts-api
artifact_total: 451
asyncapis:
- description: AsyncAPI 2.6 description of Frontegg's outbound webhook surface. Frontegg signs each delivery with an `x-webhook-secret` header containing the configured signing secret, and treats any 2XX HTTP respon
  name: Frontegg Webhooks
  slug: frontegg-webhooks-asyncapi
- description: ''
  name: Frontegg Webhooks
  slug: frontegg-webhooks
collections:
- collection_type: open
  name: Multi-Apps Overview Account Invitations API
  slug: open-frontegg-account-invitations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Account Invitations Settings API
  slug: open-frontegg-account-invitations-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Account Migration API
  slug: open-frontegg-account-migration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Account Roles API
  slug: open-frontegg-account-roles-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Account Settings API
  slug: open-frontegg-account-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Accounts API
  slug: open-frontegg-accounts-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations API Access Control API
  slug: open-frontegg-api-access-control-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations API Access Control Configurations API
  slug: open-frontegg-api-access-control-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations API Token API
  slug: open-frontegg-api-token-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations API Tokens API
  slug: open-frontegg-api-tokens-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Applications Settings API
  slug: open-frontegg-applications-settings-api
- collection_type: open
  name: Multi-Apps Overview
  slug: open-frontegg-applications
- collection_type: open
  name: Multi-Apps Overview Account Invitations Approval Flows API
  slug: open-frontegg-approval-flows-api
- collection_type: open
  name: Audits Overview
  slug: open-frontegg-audits
- collection_type: open
  name: Multi-Apps Overview Account Invitations Authenticate With Env Credentials API
  slug: open-frontegg-authenticate-with-env-credentials-api
- collection_type: open
  name: Entitlements Agent (PDP)
  slug: open-frontegg-combined
- collection_type: open
  name: Multi-Apps Overview Account Invitations Core Settings API
  slug: open-frontegg-core-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Custom Social OAuth Provider API
  slug: open-frontegg-custom-social-oauth-provider-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Data Migration API
  slug: open-frontegg-data-migration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Delegation API
  slug: open-frontegg-delegation-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Domain Restrictions API
  slug: open-frontegg-domain-restrictions-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Email Configuration API
  slug: open-frontegg-email-configuration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Email Templates API
  slug: open-frontegg-email-templates-api
- collection_type: open
  name: Entitlements Agent (PDP)
  slug: open-frontegg-entitlements-agent
- collection_type: open
  name: Multi-Apps Overview Account Invitations Entitlements API
  slug: open-frontegg-entitlements-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Entitlements Check API
  slug: open-frontegg-entitlements-check-api
- collection_type: open
  name: Entitlements Overview
  slug: open-frontegg-entitlements
- collection_type: open
  name: Authenticate with env credentials
  slug: open-frontegg-env-auth
- collection_type: open
  name: Multi-Apps Overview Account Invitations Feature Flags API
  slug: open-frontegg-feature-flags-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Features API
  slug: open-frontegg-features-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations General API
  slug: open-frontegg-general-api
- collection_type: open
  name: Authentication and Identity Management
  slug: open-frontegg-identity
- collection_type: open
  name: Multi-Apps Overview Account Invitations IP Restrictions API
  slug: open-frontegg-ip-restrictions-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Lockout Policy API
  slug: open-frontegg-lockout-policy-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations M2M Tokens API
  slug: open-frontegg-m2m-tokens-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Main API
  slug: open-frontegg-main-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Metrics API
  slug: open-frontegg-metrics-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations MFA API
  slug: open-frontegg-mfa-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations MFA Configuration API
  slug: open-frontegg-mfa-configuration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations MFA Settings API
  slug: open-frontegg-mfa-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations OIDC Configurations API
  slug: open-frontegg-oidc-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Password Settings API
  slug: open-frontegg-password-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Passwordless API
  slug: open-frontegg-passwordless-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Permissions API
  slug: open-frontegg-permissions-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Permissions Categories API
  slug: open-frontegg-permissions-categories-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Personal Tokens API
  slug: open-frontegg-personal-tokens-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Plans API
  slug: open-frontegg-plans-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations ReBAC API
  slug: open-frontegg-rebac-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Resources API
  slug: open-frontegg-resources-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Roles API
  slug: open-frontegg-roles-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SAML Configurations API
  slug: open-frontegg-saml-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SCIM Configurations API
  slug: open-frontegg-scim-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SCIM Settings API
  slug: open-frontegg-scim-settings-api
- collection_type: open
  name: SCIM Provisioning Overview
  slug: open-frontegg-scim
- collection_type: open
  name: Multi-Apps Overview Account Invitations Sessions Configuration API
  slug: open-frontegg-sessions-configuration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Sessions Management API
  slug: open-frontegg-sessions-management-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SMS API
  slug: open-frontegg-sms-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SMS Configuration API
  slug: open-frontegg-sms-configuration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SMS Templates API
  slug: open-frontegg-sms-templates-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SSO Configurations API
  slug: open-frontegg-sso-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SSO Settings API
  slug: open-frontegg-sso-settings-api
- collection_type: open
  name: Single Sign-On Overview
  slug: open-frontegg-sso
- collection_type: open
  name: Multi-Apps Overview Account Invitations Sub-accounts and Hierarchy API
  slug: open-frontegg-sub-accounts-and-hierarchy-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Sub-accounts API
  slug: open-frontegg-sub-accounts-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Tenants_other API
  slug: open-frontegg-tenants-other-api
- collection_type: open
  name: Account Management Overview
  slug: open-frontegg-tenants
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Emails Policy API
  slug: open-frontegg-user-emails-policy-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Groups API
  slug: open-frontegg-user-groups-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Management API
  slug: open-frontegg-user-management-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Pools API
  slug: open-frontegg-user-pools-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Sessions API
  slug: open-frontegg-user-sessions-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Users API
  slug: open-frontegg-users-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Users-applications Management API
  slug: open-frontegg-users-applications-management-api
common:
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-tenants-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-tenants-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-sso-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-sso-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-scim-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-scim-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-identity-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-identity-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-env-auth-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-env-auth-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-entitlements-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-entitlements-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-entitlements-agent-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-entitlements-agent-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-audits-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-audits-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/rules/frontegg-applications-rules.yml
  title: ''
  type: Spectral
  url: rules/frontegg-applications-rules.yml
- group: design
  href: https://artifacts.apis.io/frontegg/json-ld/frontegg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frontegg-context.jsonld
- group: agent
  href: https://artifacts.apis.io/frontegg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frontegg/asyncapi/frontegg-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/frontegg-webhooks.yml
- group: design
  href: https://artifacts.apis.io/frontegg/asyncapi/frontegg-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/frontegg-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/frontegg/data-model/frontegg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frontegg-data-model.yml
- group: design
  href: https://artifacts.apis.io/frontegg/errors/frontegg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frontegg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/frontegg/conformance/frontegg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontegg-conformance.yml
- group: other
  href: https://artifacts.apis.io/frontegg/overlays/frontegg-applications-settings-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/frontegg-applications-settings-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/frontegg/llms/frontegg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontegg-llms.txt
- group: other
  href: https://artifacts.apis.io/frontegg/a2a/frontegg-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/frontegg-a2a.yml
- group: agent
  href: https://artifacts.apis.io/frontegg/well-known/frontegg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frontegg-well-known.yml
- group: other
  href: https://artifacts.apis.io/frontegg/hosts/frontegg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontegg-hosts.yml
- group: build
  href: https://artifacts.apis.io/frontegg/integrations/frontegg-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/frontegg-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/frontegg/vendors/frontegg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontegg-vendors.yml
- group: build
  href: https://artifacts.apis.io/frontegg/packages/frontegg-packages.yml
  title: ''
  type: Packages
  url: packages/frontegg-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://frontegg.com/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frontegg.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frontegg.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://frontegg.com/news
- group: start
  title: ''
  type: Login
  url: https://frontegg-prod.frontegg.com/oauth/account/login
- group: company
  title: ''
  type: Website
  url: https://www.frontegg.com/
- group: other
  href: https://artifacts.apis.io/frontegg/capabilities/frontegg-capability-edges.yml
  title: Frontegg Business Capability Map
  type: CapabilityMap
  url: capabilities/frontegg-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/frontegg/openapi-public/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/frontegg/openapi-public/releases
- group: agent
  href: https://artifacts.apis.io/frontegg/agentic-access/frontegg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frontegg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/frontegg/security/frontegg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontegg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/frontegg/authentication/frontegg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frontegg-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://frontegg.com
- group: start
  title: ''
  type: Signup
  url: https://frontegg-prod.us.frontegg.com/oauth/account/sign-up
- group: docs
  title: ''
  type: Documentation
  url: https://developers.frontegg.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.frontegg.com/ciam/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.frontegg.com/guides/getting-started/home
- group: commercial
  title: ''
  type: Pricing
  url: https://frontegg.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://frontegg.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.frontegg.com
- group: operate
  title: ''
  type: StatusAtom
  url: https://status.frontegg.com/history.atom
- group: operate
  title: ''
  type: StatusRSS
  url: https://status.frontegg.com/history.rss
- group: build
  title: ''
  type: GitHub
  url: https://github.com/frontegg
- group: docs
  title: ''
  type: OpenAPIRepository
  url: https://github.com/frontegg/openapi-public
- group: build
  title: React SDK
  type: SDKs
  url: https://github.com/frontegg/frontegg-react
- group: build
  title: Next.js SDK
  type: SDKs
  url: https://github.com/frontegg/frontegg-nextjs
- group: build
  title: Angular SDK
  type: SDKs
  url: https://github.com/frontegg/frontegg-angular
- group: build
  title: Vue.js SDK
  type: SDKs
  url: https://github.com/frontegg/frontegg-vue
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/frontegg/nodejs-sdk
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/frontegg/python-sdk
- group: build
  title: Flutter SDK
  type: SDKs
  url: https://github.com/frontegg/frontegg-flutter
- group: build
  title: iOS Swift SDK
  type: SDKs
  url: https://github.com/frontegg/frontegg-ios-swift
- group: build
  title: Android Kotlin SDK
  type: SDKs
  url: https://github.com/frontegg/frontegg-android-kotlin
- group: build
  title: Ionic Capacitor SDK
  type: SDKs
  url: https://github.com/frontegg/frontegg-ionic-capacitor
- group: build
  title: Terraform Provider
  type: Tools
  url: https://github.com/frontegg/terraform-provider-frontegg
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/frontegg/frontegg-mcp-server
- group: build
  title: Harmor (data masking)
  type: Tools
  url: https://github.com/frontegg/harmor
- group: commercial
  href: https://artifacts.apis.io/frontegg/plans/frontegg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frontegg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/frontegg/rate-limits/frontegg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/frontegg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/frontegg/finops/frontegg-finops.yml
  title: ''
  type: FinOps
  url: finops/frontegg-finops.yml
- group: design
  href: https://artifacts.apis.io/frontegg/vocabulary/frontegg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frontegg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/frontegg/json-ld/frontegg-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/frontegg-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.frontegg.com/llms.txt
coverage:
  checked: '2026-12-09'
  detail: API documentation is served as HTML pages rendered by JavaScript, with no publicly available OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://developers.frontegg.com/ciam/api/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-22'
description: Frontegg is a customer identity and access management (CIAM) platform for B2B SaaS. It provides self-serve authentication, multi-tenancy, role-based access control, single sign-on, SCIM provisioning, entitlements, and an admin portal that ships with the product. Frontegg publishes OpenAPI specifications for its Authentication and Identity, Account Management, Single Sign-On, SCIM Provisioning, Applications, Audits, Entitlements, Entitlements Agent (PDP), and Environment Authentication APIs, all served from regional gateway endpoints (api.frontegg.com, api.us.frontegg.com, api.au.frontegg.com, api.ca.frontegg.com).
examples:
- key_count: 7
  name: Frontegg Application Example
  slug: frontegg-application-example
- key_count: 9
  name: Frontegg Audit Event Example
  slug: frontegg-audit-event-example
- key_count: 4
  name: Frontegg Entitlement Check Request Example
  slug: frontegg-entitlement-check-request-example
- key_count: 4
  name: Frontegg Entitlement Check Response Example
  slug: frontegg-entitlement-check-response-example
- key_count: 6
  name: Frontegg Feature Flag Example
  slug: frontegg-feature-flag-example
- key_count: 4
  name: Frontegg Invite User Example
  slug: frontegg-invite-user-example
- key_count: 3
  name: Frontegg Login Request Example
  slug: frontegg-login-request-example
- key_count: 4
  name: Frontegg Login Response Example
  slug: frontegg-login-response-example
- key_count: 4
  name: Frontegg Mfa Enroll Example
  slug: frontegg-mfa-enroll-example
- key_count: 5
  name: Frontegg Permission Example
  slug: frontegg-permission-example
- key_count: 5
  name: Frontegg Plan Example
  slug: frontegg-plan-example
- key_count: 7
  name: Frontegg Role Example
  slug: frontegg-role-example
- key_count: 6
  name: Frontegg Scim Config Example
  slug: frontegg-scim-config-example
- key_count: 6
  name: Frontegg Sso Config Example
  slug: frontegg-sso-config-example
- key_count: 6
  name: Frontegg Tenant Example
  slug: frontegg-tenant-example
- key_count: 10
  name: Frontegg User Example
  slug: frontegg-user-example
- key_count: 3
  name: Frontegg Vendor Auth Example
  slug: frontegg-vendor-auth-example
finops:
- has_sources: true
  method: derived
  name: Frontegg Finops
  primary_unit: monthly active users
  service_category: ''
  slug: frontegg-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frontegg.png
json_schemas:
- name: AccountSettingsUpdateRequest
  property_count: 0
  slug: frontegg-account-settings-update-request
- name: ActivationStrategyResponse
  property_count: 2
  slug: frontegg-activation-strategy-response
- name: AddPermissionRequest
  property_count: 5
  slug: frontegg-add-permission-request
- name: AddPermissionToRoleRequest
  property_count: 1
  slug: frontegg-add-permission-to-role-request
- name: AddRoleRequest
  property_count: 7
  slug: frontegg-add-role-request
- name: AddRoleWithPermissionsRequest
  property_count: 6
  slug: frontegg-add-role-with-permissions-request
- name: AddRoleWithPermissionsResponse
  property_count: 8
  slug: frontegg-add-role-with-permissions-response
- name: AddRolesToPermissionRequest
  property_count: 1
  slug: frontegg-add-roles-to-permission-request
- name: AddTenantMetadataRequest
  property_count: 1
  slug: frontegg-add-tenant-metadata-request
- name: ApiTokenAuthV2Response
  property_count: 4
  slug: frontegg-api-token-auth-v2-response
- name: ApplicationClientResponseDto
  property_count: 9
  slug: frontegg-application-client-response-dto
- name: ApplicationUserTenantsResponseDto
  property_count: 3
  slug: frontegg-application-user-tenants-response-dto
- name: ApplicationsResponse
  property_count: 18
  slug: frontegg-applications-applicationsresponse
- name: ApplicationsTenantAssignmentResponseV1
  property_count: 2
  slug: frontegg-applications-applicationstenantassignmentresponsev1
- name: ApplicationsResponse
  property_count: 20
  slug: frontegg-applications-response
- name: AssignUserToMultipleApplicationsRequestDto
  property_count: 3
  slug: frontegg-assign-user-to-multiple-applications-request-dto
- name: AssignUsersToAppRequestDto
  property_count: 3
  slug: frontegg-assign-users-to-app-request-dto
- name: AuditRequest
  property_count: 1
  slug: frontegg-audit-request
- name: AuditRequest
  property_count: 1
  slug: frontegg-audits-auditrequest
- name: AuthApiTokenDto
  property_count: 2
  slug: frontegg-auth-api-token-dto
- name: AuthTenantAccessTokenResponse
  property_count: 5
  slug: frontegg-auth-tenant-access-token-response
- name: AuthUserAccessTokenResponse
  property_count: 6
  slug: frontegg-auth-user-access-token-response
- name: Auth0Configuration
  property_count: 5
  slug: frontegg-auth0-configuration
- name: AuthenticateUserPasswordDto
  property_count: 5
  slug: frontegg-authenticate-user-password-dto
- name: AuthenticateUserPasswordlessDto
  property_count: 3
  slug: frontegg-authenticate-user-passwordless-dto
- name: AuthenticationResponseDto
  property_count: 20
  slug: frontegg-authentication-response-dto
- name: BulkRolesTaskStatusResponseDto
  property_count: 8
  slug: frontegg-bulk-roles-task-status-response-dto
- name: CaptchaPolicyResponse
  property_count: 8
  slug: frontegg-captcha-policy-response
- name: ClassifyPermissionsDto
  property_count: 2
  slug: frontegg-classify-permissions-dto
- name: ConfigureOidcRequest
  property_count: 2
  slug: frontegg-configure-oidc-request
- name: ConfigureOidcResponse
  property_count: 0
  slug: frontegg-configure-oidc-response
- name: CoreUserDto
  property_count: 24
  slug: frontegg-core-user-dto
- name: CreateApplicationClientRequestDto
  property_count: 4
  slug: frontegg-create-application-client-request-dto
- name: CreateApplicationRequest
  property_count: 14
  slug: frontegg-create-application-request
- name: CreateAuth0ExternalUserSourceRequestDTO
  property_count: 5
  slug: frontegg-create-auth0-external-user-source-request-dto
- name: CreateCategoryDto
  property_count: 3
  slug: frontegg-create-category-dto
- name: CreateCognitoExternalUserSourceRequestDTO
  property_count: 5
  slug: frontegg-create-cognito-external-user-source-request-dto
- name: CreateCustomCodeExternalUserSourceRequestDTO
  property_count: 5
  slug: frontegg-create-custom-code-external-user-source-request-dto
- name: CreateCustomSsoRequestDto
  property_count: 11
  slug: frontegg-create-custom-sso-request-dto
- name: CreateDelegationConfigurationRequestDto
  property_count: 1
  slug: frontegg-create-delegation-configuration-request-dto
- name: CreateEntitlementDto
  property_count: 4
  slug: frontegg-create-entitlement-dto
- name: CreateFeatureDto
  property_count: 4
  slug: frontegg-create-feature-dto
- name: CreateFeatureDtoV2
  property_count: 5
  slug: frontegg-create-feature-dto-v2
- name: CreateFeatureFlagDto
  property_count: 8
  slug: frontegg-create-feature-flag-dto
- name: CreateFederationUserSourceRequestDTO
  property_count: 5
  slug: frontegg-create-federation-user-source-request-dto
- name: CreateFirebaseExternalUserSourceRequestDTO
  property_count: 5
  slug: frontegg-create-firebase-external-user-source-request-dto
- name: CreateGroupDto
  property_count: 4
  slug: frontegg-create-group-dto
- name: CreateInviteTokenRequestForUser
  property_count: 2
  slug: frontegg-create-invite-token-request-for-user
- name: CreateInviteTokenRequestForUserV2
  property_count: 3
  slug: frontegg-create-invite-token-request-for-user-v2
- name: CreateInviteTokenRequest
  property_count: 5
  slug: frontegg-create-invite-token-request
- name: CreateJwtTemplateDto
  property_count: 6
  slug: frontegg-create-jwt-template-dto
- name: CreateManyEntitlementsDto
  property_count: 1
  slug: frontegg-create-many-entitlements-dto
- name: CreateOrUpdateActivationStrategyRequest
  property_count: 2
  slug: frontegg-create-or-update-activation-strategy-request
- name: CreateOrUpdateGroupConfigurationDto
  property_count: 2
  slug: frontegg-create-or-update-group-configuration-dto
- name: CreateOrUpdateInvitationStrategyRequest
  property_count: 1
  slug: frontegg-create-or-update-invitation-strategy-request
- name: CreateOrUpdateIpRestrictionConfigDto
  property_count: 2
  slug: frontegg-create-or-update-ip-restriction-config-dto
- name: CreateOrUpdateIpRestrictionDto
  property_count: 4
  slug: frontegg-create-or-update-ip-restriction-dto
- name: CreateOrUpdateMailConfigRequestDto
  property_count: 1
  slug: frontegg-create-or-update-mail-config-request-dto
- name: CreateOrUpdateMFAStrategyRequest
  property_count: 2
  slug: frontegg-create-or-update-mfastrategy-request
- name: CreateOrUpdatePasswordRotationDto
  property_count: 3
  slug: frontegg-create-or-update-password-rotation-dto
- name: CreatePlanDto
  property_count: 8
  slug: frontegg-create-plan-dto
- name: CreateRouteDto
  property_count: 4
  slug: frontegg-create-route-dto
- name: CreateSamlFederationUserSourceRequestDTO
  property_count: 5
  slug: frontegg-create-saml-federation-user-source-request-dto
- name: CreateSessionConfigurationRequest
  property_count: 3
  slug: frontegg-create-session-configuration-request
- name: CreateSmsTemplateRequest
  property_count: 1
  slug: frontegg-create-sms-template-request
- name: CreateSmsVendorConfigRequest
  property_count: 6
  slug: frontegg-create-sms-vendor-config-request
- name: CreateSSOConfigurationRequestDto
  property_count: 14
  slug: frontegg-create-ssoconfiguration-request-dto
- name: CreateSSODomainConfigurationRequest
  property_count: 3
  slug: frontegg-create-ssodomain-configuration-request
- name: CreateSSOGroupRequestDto
  property_count: 2
  slug: frontegg-create-ssogroup-request-dto
- name: CreateSSOPerTenantConfigRequest
  property_count: 3
  slug: frontegg-create-ssoper-tenant-config-request
- name: CreateSubTenantRequestDto
  property_count: 2
  slug: frontegg-create-sub-tenant-request-dto
- name: CreateSubTenantRequest
  property_count: 9
  slug: frontegg-create-sub-tenant-request
- name: CreateTemplateDto
  property_count: 8
  slug: frontegg-create-template-dto
- name: CreateTenantAccessTokenRequest
  property_count: 3
  slug: frontegg-create-tenant-access-token-request
- name: CreateTenantApiTokenDto
  property_count: 5
  slug: frontegg-create-tenant-api-token-dto
- name: CreateTenantApiTokenResponseDto
  property_count: 10
  slug: frontegg-create-tenant-api-token-response-dto
- name: CreateTenantRequest
  property_count: 14
  slug: frontegg-create-tenant-request
- name: CreateUserAccessTokenRequest
  property_count: 2
  slug: frontegg-create-user-access-token-request
- name: CreateUserApiTokenDto
  property_count: 3
  slug: frontegg-create-user-api-token-dto
- name: CreateUserApiTokenResponseDto
  property_count: 6
  slug: frontegg-create-user-api-token-response-dto
- name: CreateUserDto
  property_count: 12
  slug: frontegg-create-user-dto
- name: CreateUserDtoVendorOnly
  property_count: 12
  slug: frontegg-create-user-dto-vendor-only
- name: CreateUserEmailsPolicyRequestDto
  property_count: 1
  slug: frontegg-create-user-emails-policy-request-dto
- name: CreateUserPhoneNumberRequestDto
  property_count: 2
  slug: frontegg-create-user-phone-number-request-dto
- name: DeleteSubTenantRequestDto
  property_count: 0
  slug: frontegg-delete-sub-tenant-request-dto
- name: DomainRestrictionsBulkRequestRequest
  property_count: 2
  slug: frontegg-domain-restrictions-bulk-request-request
- name: DomainRestrictionsConfigResponse
  property_count: 3
  slug: frontegg-domain-restrictions-config-response
- name: DomainRestrictionsConfigUpdateRequest
  property_count: 3
  slug: frontegg-domain-restrictions-config-update-request
- name: DomainRestrictionsCreateRequest
  property_count: 2
  slug: frontegg-domain-restrictions-create-request
- name: DomainRestrictionsResponse
  property_count: 3
  slug: frontegg-domain-restrictions-response
- name: EntitlementDto
  property_count: 8
  slug: frontegg-entitlement-dto
- name: EntitlementIdsDto
  property_count: 1
  slug: frontegg-entitlement-ids-dto
- name: EntitlementPlan
  property_count: 7
  slug: frontegg-entitlements-entitlementplan
- name: FeatureFlagDtoThin
  property_count: 8
  slug: frontegg-entitlements-featureflagdtothin
- name: PlanFeatureDto
  property_count: 4
  slug: frontegg-entitlements-planfeaturedto
- name: EntityTypeActionUpdateRequest
  property_count: 2
  slug: frontegg-entity-type-action-update-request
- name: EntityTypeActionsResponse
  property_count: 4
  slug: frontegg-entity-type-actions-response
- name: EntityTypeOneResponse
  property_count: 5
  slug: frontegg-entity-type-one-response
- name: EntityTypeRelationResponse
  property_count: 4
  slug: frontegg-entity-type-relation-response
- name: EntityTypeResponse
  property_count: 3
  slug: frontegg-entity-type-response
- name: ExcludeEmailFromSSORequestDto
  property_count: 1
  slug: frontegg-exclude-email-from-ssorequest-dto
- name: ExportCSV
  property_count: 1
  slug: frontegg-export-csv
- name: FeatureDto
  property_count: 10
  slug: frontegg-feature-dto
- name: FeatureFlagDto
  property_count: 11
  slug: frontegg-feature-flag-dto
- name: ForceValidateDomainRequestDto
  property_count: 0
  slug: frontegg-force-validate-domain-request-dto
- name: FronteggPaginationLinks
  property_count: 4
  slug: frontegg-frontegg-pagination-links
- name: FronteggPaginationMetadata
  property_count: 2
  slug: frontegg-frontegg-pagination-metadata
- name: FronteggPaginationWrapper
  property_count: 0
  slug: frontegg-frontegg-pagination-wrapper
- name: GetActiveSessionsResponse
  property_count: 0
  slug: frontegg-get-active-sessions-response
- name: GetDelegationConfigurationResponseDto
  property_count: 1
  slug: frontegg-get-delegation-configuration-response-dto
- name: GetIpRestrictionResponse
  property_count: 0
  slug: frontegg-get-ip-restriction-response
- name: GetMailConfigResponseDto
  property_count: 5
  slug: frontegg-get-mail-config-response-dto
- name: GetSessionConfigurationResponse
  property_count: 3
  slug: frontegg-get-session-configuration-response
- name: GetTemplateResponseDto
  property_count: 10
  slug: frontegg-get-template-response-dto
- name: GetTenantApiTokensResponse
  property_count: 9
  slug: frontegg-get-tenant-api-tokens-response
- name: GetUserAccessTokensResponse
  property_count: 1
  slug: frontegg-get-user-access-tokens-response
- name: GetUserApiTokensResponseDto
  property_count: 5
  slug: frontegg-get-user-api-tokens-response-dto
- name: GetUserEmailsPolicyResponseDto
  property_count: 1
  slug: frontegg-get-user-emails-policy-response-dto
- name: GetUserSourceExtendedResponseDTO
  property_count: 8
  slug: frontegg-get-user-source-extended-response-dto
- name: GroupResponse
  property_count: 10
  slug: frontegg-group-response
- name: AddRolesToPermissionRequest
  property_count: 1
  slug: frontegg-identity-addrolestopermissionrequest
- name: CreateUserAccessTokenRequest
  property_count: 2
  slug: frontegg-identity-createuseraccesstokenrequest
- name: PasswordlessAuthenticationSmsOTCPreloginResponseDto
  property_count: 2
  slug: frontegg-identity-passwordlessauthenticationsmsotcpreloginresponsedto
- name: PermissionResponse
  property_count: 9
  slug: frontegg-identity-permissionresponse
- name: InvitationConfigurationResponse
  property_count: 2
  slug: frontegg-invitation-configuration-response
- name: InvitationStrategyResponse
  property_count: 2
  slug: frontegg-invitation-strategy-response
- name: InviteTokenDto
  property_count: 9
  slug: frontegg-invite-token-dto
- name: IsEntitledToFeatureDto
  property_count: 1
  slug: frontegg-is-entitled-to-feature-dto
- name: IsEntitledToPermissionDto
  property_count: 1
  slug: frontegg-is-entitled-to-permission-dto
- name: IsEntitledToRouteDto
  property_count: 2
  slug: frontegg-is-entitled-to-route-dto
- name: JwtTemplateResponseDto
  property_count: 10
  slug: frontegg-jwt-template-response-dto
- name: LinkFeaturesDto
  property_count: 1
  slug: frontegg-link-features-dto
- name: LockTenantsRequest
  property_count: 1
  slug: frontegg-lock-tenants-request
- name: LockoutPolicyRequest
  property_count: 2
  slug: frontegg-lockout-policy-request
- name: LockoutPolicyResponse
  property_count: 5
  slug: frontegg-lockout-policy-response
- name: MailgunDto
  property_count: 4
  slug: frontegg-mailgun-dto
- name: MetricsResponseDto
  property_count: 3
  slug: frontegg-metrics-response-dto
- name: MfaConfigResponse
  property_count: 3
  slug: frontegg-mfa-config-response
- name: MfaPolicyRequest
  property_count: 3
  slug: frontegg-mfa-policy-request
- name: MfaPolicyResponse
  property_count: 6
  slug: frontegg-mfa-policy-response
- name: MFAStrategiesResponse
  property_count: 1
  slug: frontegg-mfastrategies-response
- name: MigrateTenantsRequest
  property_count: 1
  slug: frontegg-migrate-tenants-request
- name: MigrateUserRequestV1
  property_count: 17
  slug: frontegg-migrate-user-request-v1
- name: MigrateUsersRequestV1
  property_count: 1
  slug: frontegg-migrate-users-request-v1
- name: MigrateUsersRequestV2
  property_count: 1
  slug: frontegg-migrate-users-request-v2
- name: PageDto
  property_count: 0
  slug: frontegg-page-dto
- name: PasswordConfigRequest
  property_count: 8
  slug: frontegg-password-config-request
- name: PasswordConfigResponse
  property_count: 8
  slug: frontegg-password-config-response
- name: PasswordHistoryPolicyRequest
  property_count: 2
  slug: frontegg-password-history-policy-request
- name: PasswordRotationConfigurationResponse
  property_count: 6
  slug: frontegg-password-rotation-configuration-response
- name: PasswordlessAuthenticationPreloginDto
  property_count: 5
  slug: frontegg-passwordless-authentication-prelogin-dto
- name: PasswordlessAuthenticationSmsOtcPreloginDto
  property_count: 6
  slug: frontegg-passwordless-authentication-sms-otc-prelogin-dto
- name: PasswordlessAuthenticationSmsOTCPreloginResponseDto
  property_count: 2
  slug: frontegg-passwordless-authentication-sms-otcprelogin-response-dto
- name: PDPResponse
  property_count: 3
  slug: frontegg-pdpresponse
- name: PermissionCategoryResponseDto
  property_count: 5
  slug: frontegg-permission-category-response-dto
- name: PermissionResponse
  property_count: 9
  slug: frontegg-permission-response
- name: PlanDto
  property_count: 13
  slug: frontegg-plan-dto
- name: PlanFeatureDto
  property_count: 4
  slug: frontegg-plan-feature-dto
- name: PreVerifyUserPhoneNumberRequestDto
  property_count: 1
  slug: frontegg-pre-verify-user-phone-number-request-dto
- name: RefreshApiTokenDto
  property_count: 1
  slug: frontegg-refresh-api-token-dto
- name: RefreshTokenDto
  property_count: 0
  slug: frontegg-refresh-token-dto
- name: RelationAssignmentDto
  property_count: 7
  slug: frontegg-relation-assignment-dto
- name: ReplaceRouteRulesDto
  property_count: 1
  slug: frontegg-replace-route-rules-dto
- name: RequestEnrollMFASMSResponse
  property_count: 2
  slug: frontegg-request-enroll-mfasmsresponse
- name: RequestVerifyMFASMSResponse
  property_count: 2
  slug: frontegg-request-verify-mfasmsresponse
- name: ResetPasswordDto
  property_count: 3
  slug: frontegg-reset-password-dto
- name: RoleResponse
  property_count: 12
  slug: frontegg-role-response
- name: RouteDto
  property_count: 7
  slug: frontegg-route-dto
- name: RouteRuleDto
  property_count: 4
  slug: frontegg-route-rule-dto
- name: RoutesConfigurationDto
  property_count: 3
  slug: frontegg-routes-configuration-dto
- name: Scim2ConnectionConfigResponse_2
  property_count: 7
  slug: frontegg-scim2-connection-config-response-2
- name: Scim2ConnectionConfigResponse
  property_count: 8
  slug: frontegg-scim2-connection-config-response
- name: Scim2CreateConnectionConfigRequest
  property_count: 4
  slug: frontegg-scim2-create-connection-config-request
- name: Scim2CreateConnectionConfigResponse
  property_count: 3
  slug: frontegg-scim2-create-connection-config-response
- name: Scim2DeleteConnectionConfigRequest
  property_count: 1
  slug: frontegg-scim2-delete-connection-config-request
- name: Scim2PatchConnectionConfigRequest
  property_count: 2
  slug: frontegg-scim2-patch-connection-config-request
- name: SendGridDto
  property_count: 2
  slug: frontegg-send-grid-dto
- name: SesDto
  property_count: 4
  slug: frontegg-ses-dto
- name: SesRoleDto
  property_count: 3
  slug: frontegg-ses-role-dto
- name: SetSSODefaultRoles
  property_count: 1
  slug: frontegg-set-ssodefault-roles
- name: SignUpResponseDto
  property_count: 5
  slug: frontegg-sign-up-response-dto
- name: SignUpUserDto
  property_count: 13
  slug: frontegg-sign-up-user-dto
- name: SignUpUserEmailDto
  property_count: 14
  slug: frontegg-sign-up-user-email-dto
- name: SignUpUserUsernameDto
  property_count: 14
  slug: frontegg-sign-up-user-username-dto
- name: SmsTemplateResponse
  property_count: 0
  slug: frontegg-sms-template-response
- name: SmsVendorConfigResponse
  property_count: 0
  slug: frontegg-sms-vendor-config-response
- name: CreateSSOConfigurationRequestDto
  property_count: 14
  slug: frontegg-sso-createssoconfigurationrequestdto
- name: VendorSamlConfigurationResponse
  property_count: 0
  slug: frontegg-sso-vendorsamlconfigurationresponse
- name: SubjectContext
  property_count: 4
  slug: frontegg-subject-context
- name: SwitchApplicationActiveUserTenantsRequestDto
  property_count: 1
  slug: frontegg-switch-application-active-user-tenants-request-dto
- name: TenantAccessTokenResponse
  property_count: 7
  slug: frontegg-tenant-access-token-response
- name: TenantApiTokenPublicKeyListItemResponseDto
  property_count: 11
  slug: frontegg-tenant-api-token-public-key-list-item-response-dto
- name: TenantApiTokenPublicKeyResponseDto
  property_count: 12
  slug: frontegg-tenant-api-token-public-key-response-dto
- name: CreateTenantRequest
  property_count: 14
  slug: frontegg-tenants-createtenantrequest
- name: UpdateSubTenantHierarchySettingsRequest
  property_count: 0
  slug: frontegg-tenants-updatesubtenanthierarchysettingsrequest
- name: UpdateTenantRequest
  property_count: 0
  slug: frontegg-tenants-updatetenantrequest
- name: UnassignUserFromMultipleAppsRequestDto
  property_count: 3
  slug: frontegg-unassign-user-from-multiple-apps-request-dto
- name: UnassignUsersFromAppRequestDto
  property_count: 3
  slug: frontegg-unassign-users-from-app-request-dto
- name: UnlinkFeaturesDto
  property_count: 1
  slug: frontegg-unlink-features-dto
- name: UnlockTenantsRequest
  property_count: 1
  slug: frontegg-unlock-tenants-request
- name: UpdateApplicationClientRequestDto
  property_count: 3
  slug: frontegg-update-application-client-request-dto
- name: UpdateApplicationRequest
  property_count: 15
  slug: frontegg-update-application-request
- name: UpdateCategoryDto
  property_count: 2
  slug: frontegg-update-category-dto
- name: UpdateCustomSsoRequestDto
  property_count: 11
  slug: frontegg-update-custom-sso-request-dto
- name: UpdateEntitlementDto
  property_count: 1
  slug: frontegg-update-entitlement-dto
- name: UpdateFeatureDto
  property_count: 4
  slug: frontegg-update-feature-dto
- name: UpdateFeatureDtoV2
  property_count: 5
  slug: frontegg-update-feature-dto-v2
- name: UpdateFeatureFlagDto
  property_count: 8
  slug: frontegg-update-feature-flag-dto
- name: UpdateGroupDto
  property_count: 4
  slug: frontegg-update-group-dto
- name: UpdateInviteTokenRequest
  property_count: 2
  slug: frontegg-update-invite-token-request
- name: UpdateJwtTemplateDto
  property_count: 6
  slug: frontegg-update-jwt-template-dto
- name: UpdateManyEntitlementsDto
  property_count: 1
  slug: frontegg-update-many-entitlements-dto
- name: UpdatePermissionRequest
  property_count: 4
  slug: frontegg-update-permission-request
- name: UpdatePlanDto
  property_count: 8
  slug: frontegg-update-plan-dto
- name: UpdateRoleRequest
  property_count: 7
  slug: frontegg-update-role-request
- name: UpdateRoleTenantRequest
  property_count: 1
  slug: frontegg-update-role-tenant-request
- name: UpdateRolesOnGroupDto
  property_count: 1
  slug: frontegg-update-roles-on-group-dto
- name: UpdateRouteDto
  property_count: 4
  slug: frontegg-update-route-dto
- name: UpdateRoutesConfigurationDto
  property_count: 1
  slug: frontegg-update-routes-configuration-dto
- name: UpdateSSOConfigurationByMetadataRequestDto
  property_count: 1
  slug: frontegg-update-ssoconfiguration-by-metadata-request-dto
- name: UpdateSSOGroupRequestDto
  property_count: 2
  slug: frontegg-update-ssogroup-request-dto
- name: UpdateSubTenantHierarchySettingsRequest
  property_count: 0
  slug: frontegg-update-sub-tenant-hierarchy-settings-request
- name: UpdateSubTenantManagementRequest
  property_count: 0
  slug: frontegg-update-sub-tenant-management-request
- name: UpdateTenantApiTokenResponseDto
  property_count: 9
  slug: frontegg-update-tenant-api-token-response-dto
- name: UpdateTenantRequest
  property_count: 0
  slug: frontegg-update-tenant-request
- name: UpdateTenantRequestV2
  property_count: 0
  slug: frontegg-update-tenant-request-v2
- name: UpdateUsersOnGroupDto
  property_count: 1
  slug: frontegg-update-users-on-group-dto
- name: UpdateVendorUserDto
  property_count: 7
  slug: frontegg-update-vendor-user-dto
- name: UserAccessTokenResponse
  property_count: 5
  slug: frontegg-user-access-token-response
- name: UserApplicationActiveTenantsResponseDto
  property_count: 1
  slug: frontegg-user-application-active-tenants-response-dto
- name: UserCreatedResponse
  property_count: 12
  slug: frontegg-user-created-response
- name: UserDto
  property_count: 27
  slug: frontegg-user-dto
- name: UserPhoneNumberCreatedResponseDto
  property_count: 0
  slug: frontegg-user-phone-number-created-response-dto
- name: UserPhoneNumberDeleteCodeResponseDto
  property_count: 0
  slug: frontegg-user-phone-number-delete-code-response-dto
- name: UserPhoneNumberResponseDto
  property_count: 6
  slug: frontegg-user-phone-number-response-dto
- name: UserV3Dto
  property_count: 24
  slug: frontegg-user-v3-dto
- name: UsersBulkInviteTaskStatusDto
  property_count: 5
  slug: frontegg-users-bulk-invite-task-status-dto
- name: VendorAuthenticationRequest
  property_count: 2
  slug: frontegg-vendor-authentication-request
- name: VendorAuthenticationResponse
  property_count: 2
  slug: frontegg-vendor-authentication-response
- name: VendorConfigRequest
  property_count: 22
  slug: frontegg-vendor-config-request
- name: VendorConfigResponse
  property_count: 25
  slug: frontegg-vendor-config-response
- name: VendorSamlConfigurationResponse
  property_count: 0
  slug: frontegg-vendor-saml-configuration-response
- name: VerifyEnrollMFAWebAuthnRequest
  property_count: 5
  slug: frontegg-verify-enroll-mfaweb-authn-request
- name: VerifyInviteTokenRequest
  property_count: 1
  slug: frontegg-verify-invite-token-request
- name: VerifyMFAEmailOTCRequest
  property_count: 4
  slug: frontegg-verify-mfaemail-otcrequest
- name: VerifyMFAWebAuthnRequest
  property_count: 4
  slug: frontegg-verify-mfaweb-authn-request
- name: VerifyPhoneNumberOTCRequestDto
  property_count: 2
  slug: frontegg-verify-phone-number-otcrequest-dto
json_structures:
- name: Frontegg Application Structure
  property_count: 8
  slug: frontegg-application-structure
- name: Frontegg Audit Event Structure
  property_count: 10
  slug: frontegg-audit-event-structure
- name: Frontegg Entitlement Structure
  property_count: 7
  slug: frontegg-entitlement-structure
- name: Frontegg Permission Structure
  property_count: 6
  slug: frontegg-permission-structure
- name: Frontegg Plan Structure
  property_count: 7
  slug: frontegg-plan-structure
- name: Frontegg Role Structure
  property_count: 7
  slug: frontegg-role-structure
- name: Frontegg Scim Config Structure
  property_count: 6
  slug: frontegg-scim-config-structure
- name: Frontegg Sso Config Structure
  property_count: 7
  slug: frontegg-sso-config-structure
- name: Frontegg Tenant Structure
  property_count: 8
  slug: frontegg-tenant-structure
- name: Frontegg User Structure
  property_count: 12
  slug: frontegg-user-structure
- name: Frontegg Vendor Token Structure
  property_count: 3
  slug: frontegg-vendor-token-structure
jsonld:
- class_count: 34
  name: Frontegg Context
  property_count: 34
  slug: frontegg-context
layout: provider
modified: '2026-09-16'
name: Frontegg
nav: Providers
network: true
overview: 'Frontegg publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Webhooks, Account Invitations API, Account Invitations Settings API, and 75 more. Tagged areas include Authentication, Authorization, Identity and Access Management, CIAM, and B2B SaaS.


  The Frontegg catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 12 Spectral governance rulesets.


  Frontegg''s developer surface includes authentication, developer portal, signup flow, documentation, API reference, getting-started guide, pricing, and 63 more developer resources.'
plans:
- name: Frontegg Plans Pricing
  plan_count: 2
  slug: frontegg-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 8
  name: Frontegg Rate Limits
  slug: frontegg-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — applications rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-applications-rules
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Frontegg — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: frontegg-asyncapi-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — audits rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-audits-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — entitlements agent rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-entitlements-agent-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — entitlements rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-entitlements-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — env auth rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-env-auth-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — identity rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-identity-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Frontegg — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: frontegg-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Frontegg API Rules
  rule_count: 51
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 16
  slug: frontegg-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — scim rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-scim-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — sso rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-sso-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — tenants rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-tenants-rules
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 62.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.58
  coverage:
    artifact_dirs: 43
    catalog_earned: 83.0
    catalog_earned_first_party: 8.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 69.9
    developer_ergonomics: 69.2
    discoverability: 80.4
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 100.0
      total: 76
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/frontegg/frontegg-2026-08-17T083542.png
security:
- kind: authentication
  name: Frontegg Authentication
  slug: frontegg-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Frontegg Domain Security
  slug: frontegg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: frontegg-create-and-configure-route
  slug: frontegg-create-and-configure-route
  url: https://artifacts.apis.io/frontegg/skills/frontegg-create-and-configure-route.md
- name: frontegg-create-and-list-tenant-access-tokens
  slug: frontegg-create-and-list-tenant-access-tokens
  url: https://artifacts.apis.io/frontegg/skills/frontegg-create-and-list-tenant-access-tokens.md
- name: frontegg-create-and-retrieve-account
  slug: frontegg-create-and-retrieve-account
  url: https://artifacts.apis.io/frontegg/skills/frontegg-create-and-retrieve-account.md
- name: frontegg-sub-accounts-create-and-list
  slug: frontegg-sub-accounts-create-and-list
  url: https://artifacts.apis.io/frontegg/skills/frontegg-sub-accounts-create-and-list.md
slug: frontegg
tags:
- Authentication
- Authorization
- Identity and Access Management
- CIAM
- B2B SaaS
- Multi-Tenancy
- RBAC
- SSO
- SCIM
- Entitlements
- OAuth
- OpenID Connect
- Identity Federation
website: https://www.frontegg.com/
---
