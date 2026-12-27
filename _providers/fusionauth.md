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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 217
  human_in_the_loop: 9
  name: FusionAuth Agentic Access
  operation_count: 322
  slug: fusionauth-agentic-access
  summary_line: 322 operations · 217 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Api Key API from FusionAuth — 2 operation(s) for api key.
  name: FusionAuth Api Key API
  phrasing_intents:
  - id: createAPIKey
    intent: Create an API key
    question: How do I generate a new API key for my FusionAuth tenant?
  - id: createAPIKeyWithId
    intent: Create an API key with a given ID
    question: Can I create an API key and choose its ID myself?
  - id: deleteAPIKeyWithId
    intent: Delete an API key
    question: How do I revoke an API key I no longer need?
  - id: patchAPIKeyWithId
    intent: Partially update an API key
    question: Can I change just the name or description of an API key?
  - id: retrieveAPIKeyWithId
    intent: Get an API key
    question: What are the details of a particular API key?
  - id: updateAPIKeyWithId
    intent: Replace an API key's details
    question: How do I overwrite the details of an existing API key?
  phrasing_ops: 6
  slug: fusionauth-api-key-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Application API from FusionAuth — 8 operation(s) for application.
  name: FusionAuth Application API
  phrasing_intents:
  - id: createApplication
    intent: Create an application
    question: How do I create a new application for my tenant?
  - id: retrieveApplication
    intent: List inactive applications
    question: Which of my applications are currently inactive?
  - id: searchApplicationsWithId
    intent: Search applications
    question: Can I search applications by criteria and page through the results?
  - id: createApplicationWithId
    intent: Create an application with a given Id
    question: Can I create an application and choose its Id myself?
  - id: deleteApplicationWithId
    intent: Delete or deactivate an application
    question: How do I permanently delete an application?
  - id: patchApplicationWithId
    intent: Patch an application
    question: Can I partially update an application's settings with a PATCH request?
  - id: updateApplicationWithId
    intent: Update an application
    question: How do I change an application's settings?
  - id: retrieveApplicationWithId
    intent: Get an application
    question: How do I look up one application by its Id?
  phrasing_ops: 20
  slug: fusionauth-application-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Connector API from FusionAuth — 2 operation(s) for connector.
  name: FusionAuth Connector API
  phrasing_intents:
  - id: createConnector
    intent: Create a connector
    question: How do I create a connector for a social login provider?
  - id: createConnectorWithId
    intent: Create a connector with a chosen Id
    question: Can I create a connector and pick its Id myself?
  - id: deleteConnectorWithId
    intent: Delete a connector
    question: How do I delete a connector?
  - id: patchConnectorWithId
    intent: Patch a connector's settings
    question: Can I change just the callback URL of a connector?
  - id: retrieveConnectorWithId
    intent: Get a connector
    question: What type and settings does a given connector have?
  - id: updateConnectorWithId
    intent: Replace a connector
    question: How do I overwrite a connector's settings completely?
  phrasing_ops: 6
  slug: fusionauth-connector-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Consent API from FusionAuth — 3 operation(s) for consent.
  name: FusionAuth Consent API
  phrasing_intents:
  - id: createConsent
    intent: Create a consent type
    question: How do I add a new user consent type?
  - id: searchConsentsWithId
    intent: Search consent types
    question: Which consent types exist in my FusionAuth tenant?
  - id: createConsentWithId
    intent: Create a user consent type
    question: How do I define a new consent type that users can accept?
  - id: deleteConsentWithId
    intent: Delete a consent type
    question: How do I remove a consent type I no longer use?
  - id: patchConsentWithId
    intent: Patch a consent type
    question: Can I change just the description of an existing consent type?
  - id: retrieveConsentWithId
    intent: Get a consent type
    question: What are the details of one consent type?
  - id: updateConsentWithId
    intent: Replace a consent type
    question: How do I overwrite a consent type's name and description?
  phrasing_ops: 7
  slug: fusionauth-consent-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Email API from FusionAuth — 5 operation(s) for email.
  name: FusionAuth Email API
  phrasing_intents:
  - id: sendEmailWithId
    intent: Send a tenant email using a template
    question: How do I send a welcome email to a user with a template?
  - id: createEmailTemplate
    intent: Create an email template
    question: How do I create a new email template?
  - id: retrieveEmailTemplate
    intent: List all email templates
    question: What email templates are available for my tenant?
  - id: retrieveEmailTemplatePreviewWithId
    intent: Preview an unsaved email template
    question: Can I preview an email template before saving it?
  - id: searchEmailTemplatesWithId
    intent: Search email templates
    question: How do I find email templates by name or subject?
  - id: createEmailTemplateWithId
    intent: Create an email template with a given ID
    question: How do I create a template with a specific ID?
  - id: deleteEmailTemplateWithId
    intent: Delete an email template
    question: How do I delete an email template?
  - id: patchEmailTemplateWithId
    intent: Patch an email template
    question: How do I change just the subject of an email template?
  phrasing_ops: 10
  slug: fusionauth-email-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Entity API from FusionAuth — 10 operation(s) for entity.
  name: FusionAuth Entity API
  phrasing_intents:
  - id: createEntity
    intent: Create an entity
    question: How do I create a new entity like a team or group?
  - id: searchEntityGrantsWithId
    intent: Search entity grants
    question: Which entities have been granted to which users?
  - id: searchEntitiesWithId
    intent: Search entities
    question: How do I search entities with a search body?
  - id: searchEntitiesByIdsWithId
    intent: Get entities by ID
    question: How do I fetch several entities at once by their IDs?
  - id: createEntityType
    intent: Create an entity type
    question: How do I create a new entity type like a department or role?
  - id: searchEntityTypesWithId
    intent: Search entity types
    question: How do I search entity types with a search body?
  - id: createEntityTypeWithId
    intent: Create an entity type with a chosen ID
    question: How can I register a new entity type under an ID I pick myself?
  - id: deleteEntityTypeWithId
    intent: Delete an entity type
    question: How do I delete an entity type?
  phrasing_ops: 24
  slug: fusionauth-entity-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Form API from FusionAuth — 4 operation(s) for form.
  name: FusionAuth Form API
  phrasing_intents:
  - id: createForm
    intent: Create a form with a form definition
    question: How do I set up a new web form in FusionAuth?
  - id: createFormField
    intent: Create a form field
    question: How do I add a single field to a form?
  - id: createFormFieldWithId
    intent: Create a form field with a given id
    question: How do I create a form field using a specific id?
  - id: deleteFormFieldWithId
    intent: Delete a form field
    question: How do I remove a field from a form?
  - id: patchFormFieldWithId
    intent: Patch a form field
    question: How do I change just the label of a form field?
  - id: retrieveFormFieldWithId
    intent: Get a form field
    question: What type and options does a particular form field have?
  - id: updateFormFieldWithId
    intent: Replace a form field
    question: How do I overwrite a form field's type and options?
  - id: createFormWithId
    intent: Create a form with a given id
    question: How do I create a form with a specific id?
  phrasing_ops: 12
  slug: fusionauth-form-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Group API from FusionAuth — 5 operation(s) for group.
  name: FusionAuth Group API
  phrasing_intents:
  - id: createGroup
    intent: Create a group
    question: How do I create a new group for my users?
  - id: createGroupMembersWithId
    intent: Add users to a group
    question: How do I add a user to a group?
  - id: deleteGroupMembersWithId
    intent: Remove users from a group
    question: How do I remove users from a group?
  - id: updateGroupMembersWithId
    intent: Add users to a group
    question: How do I add several users to a group at once?
  - id: searchGroupMembersWithId
    intent: Search group members
    question: Which users are members of a particular group?
  - id: searchGroupsWithId
    intent: Search groups
    question: What groups exist in my FusionAuth tenant?
  - id: createGroupWithId
    intent: Create a group with a specific id
    question: How do I create a group with a known id instead of a random one?
  - id: deleteGroupWithId
    intent: Delete a group
    question: How do I delete a group?
  phrasing_ops: 11
  slug: fusionauth-group-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Health API from FusionAuth — 1 operation(s) for health.
  name: FusionAuth Health API
  phrasing_intents:
  - id: retrieveSystemHealthWithId
    intent: Check FusionAuth system health
    question: Is my FusionAuth instance up and healthy?
  phrasing_ops: 1
  slug: fusionauth-health-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Identity API from FusionAuth — 4 operation(s) for identity.
  name: FusionAuth Identity API
  phrasing_intents:
  - id: verifyIdentityWithId
    intent: Verify a user's identity
    question: How do I mark a user as identity verified through the API?
  - id: completeVerifyIdentityWithId
    intent: Complete an identity verification
    question: How do I finish verifying a user's identity with a one-time code?
  - id: sendVerifyIdentityWithId
    intent: Send a verification code to an identity
    question: How do I send a verification code to a user's email or phone?
  - id: startVerifyIdentityWithId
    intent: Start verifying an identity
    question: How do I generate a verification code for a user's identity?
  phrasing_ops: 4
  slug: fusionauth-identity-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Identity Provider API from FusionAuth — 9 operation(s) for identity provider.
  name: FusionAuth Identity Provider API
  phrasing_intents:
  - id: createIdentityProvider
    intent: Create an identity provider
    question: How do I add a new social login identity provider?
  - id: retrieveIdentityProviderByTypeWithId
    intent: Get an identity provider for a login type
    question: Is there an existing social login configured for Google?
  - id: createUserLinkWithId
    intent: Link an account to a social login user
    question: How do I connect a user's Google account to their FusionAuth account?
  - id: deleteUserLinkWithId
    intent: Unlink an external identity provider account
    question: How do I unlink a social account from a user?
  - id: retrieveIdentityProviderLink
    intent: List a user's linked identity provider accounts
    question: Which social accounts is a user linked to?
  - id: retrievePendingLinkWithId
    intent: Check a pending identity provider link
    question: Is a pending identity provider link valid?
  - id: identityProviderLoginWithId
    intent: Handle a third-party login
    question: How do I log in a user who signed in with a social provider?
  - id: retrieveIdentityProviderLookup
    intent: Find which identity provider manages a domain
    question: Which identity provider manages a given domain?
  phrasing_ops: 17
  slug: fusionauth-identity-provider-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Integration API from FusionAuth — 1 operation(s) for integration.
  name: FusionAuth Integration API
  phrasing_intents:
  - id: patchIntegrationsWithId
    intent: Patch the available integrations
    question: Can I add or change just some integrations without resending the whole list?
  - id: updateIntegrationsWithId
    intent: Replace the available integrations
    question: How do I overwrite the integrations configured on FusionAuth?
  phrasing_ops: 2
  slug: fusionauth-integration-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Ip Acl API from FusionAuth — 4 operation(s) for ip acl.
  name: FusionAuth Ip Acl API
  phrasing_intents:
  - id: createIPAccessControlList
    intent: Create an IP access control list
    question: How do I block certain IP ranges from my FusionAuth instance?
  - id: searchIPAccessControlListsWithId
    intent: Search IP access control lists
    question: Which IP access control lists are configured on my instance?
  - id: createIPAccessControlListWithId
    intent: Create an IP access control list with a given id
    question: Can I create an IP access control list and choose its id myself?
  - id: patchIPAccessControlListWithId
    intent: Patch an IP access control list
    question: Can I change just one field of an IP access control list?
  - id: updateIPAccessControlListWithId
    intent: Replace an IP access control list
    question: How do I overwrite all the settings of an existing IP ACL?
  - id: deleteIPAccessControlListWithId
    intent: Delete an IP access control list
    question: How do I remove an IP access control list?
  - id: retrieveIPAccessControlListWithId
    intent: Get an IP access control list
    question: What IP ranges does a particular IP access control list cover?
  phrasing_ops: 7
  slug: fusionauth-ip-acl-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Jwt API from FusionAuth — 7 operation(s) for jwt.
  name: FusionAuth Jwt API
  phrasing_intents:
  - id: issueJWTWithId
    intent: Issue a JWT for an application
    question: How do I get a new access token for an application after I have a valid JWT?
  - id: retrieveJwtPublicKey
    intent: Get the public key for verifying JWTs
    question: What public key do I use to verify JWTs issued by a given application?
  - id: reconcileJWTWithId
    intent: Reconcile a user from a JWT of another identity provider
    question: How do I bring a user into FusionAuth using a JWT from another identity provider?
  - id: exchangeRefreshTokenForJWTWithId
    intent: Exchange a refresh token for a JWT
    question: How do I trade a refresh token for a new access token?
  - id: retrieveRefreshTokensWithId
    intent: List a user's refresh tokens
    question: Which refresh tokens belong to a particular user?
  - id: deleteJwtRefresh
    intent: Revoke refresh tokens
    question: How do I revoke a refresh token so it can no longer be used?
  - id: retrieveRefreshTokenByIdWithId
    intent: Look up a refresh token by its ID
    question: How do I inspect a single refresh token using its unique ID?
  - id: revokeRefreshTokenByIdWithId
    intent: Revoke a single refresh token by its unique ID
    question: How can I delete one specific refresh token using its unique ID?
  phrasing_ops: 10
  slug: fusionauth-jwt-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Key API from FusionAuth — 7 operation(s) for key.
  name: FusionAuth Key API
  phrasing_intents:
  - id: retrieveKeysWithId
    intent: List all keys
    question: Which keys are stored in my FusionAuth instance?
  - id: generateKey
    intent: Generate a new key
    question: How do I generate a new RSA key pair for JWT signing?
  - id: generateKeyWithId
    intent: Generate a key with a given id
    question: Can I generate a key and give it my own id?
  - id: importKey
    intent: Import an existing key
    question: How do I import my own RSA key into FusionAuth?
  - id: importKeyWithId
    intent: Import an existing key with a given id
    question: Can I import an existing key and set its id myself?
  - id: searchKeysWithId
    intent: Search keys
    question: How do I find keys that match certain criteria?
  - id: deleteKeyWithId
    intent: Delete a key
    question: How do I delete a key I no longer use?
  - id: retrieveKeyWithId
    intent: Get a key by id
    question: What are the details of one key?
  phrasing_ops: 9
  slug: fusionauth-key-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Lambda API from FusionAuth — 3 operation(s) for lambda.
  name: FusionAuth Lambda API
  phrasing_intents:
  - id: createLambda
    intent: Create a JavaScript lambda
    question: How do I add a new JavaScript lambda to FusionAuth?
  - id: retrieveLambdasByTypeWithId
    intent: List JavaScript lambdas by type
    question: Which JavaScript lambdas are of a given type?
  - id: searchLambdasWithId
    intent: Search JavaScript lambdas
    question: Can I search JavaScript lambdas by criteria?
  - id: createLambdaWithId
    intent: Create a JavaScript lambda with an ID
    question: Can I create a JavaScript lambda and choose its ID?
  - id: deleteLambdaWithId
    intent: Delete a JavaScript lambda
    question: How do I remove a JavaScript lambda?
  - id: patchLambdaWithId
    intent: Patch a JavaScript lambda
    question: Can I change part of an existing JavaScript lambda's code?
  - id: retrieveLambdaWithId
    intent: Get a JavaScript lambda
    question: What code does a specific JavaScript lambda contain?
  - id: updateLambdaWithId
    intent: Replace a JavaScript lambda
    question: How do I overwrite an existing JavaScript lambda's code?
  phrasing_ops: 8
  slug: fusionauth-lambda-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Login API from FusionAuth — 2 operation(s) for login.
  name: FusionAuth Login API
  phrasing_intents:
  - id: loginWithId
    intent: Log a user in to FusionAuth
    question: How do I authenticate a user against FusionAuth?
  - id: loginPingWithRequestWithId
    intent: Ping a login from a request
    question: How do I tell FusionAuth a user logged in to an app through a request?
  - id: loginPingWithId
    intent: Ping a login for a user and app
    question: How do I track a user's login to an application?
  phrasing_ops: 3
  slug: fusionauth-login-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Logout API from FusionAuth — 1 operation(s) for logout.
  name: FusionAuth Logout API
  phrasing_intents:
  - id: createLogout
    intent: Log a user out and revoke their refresh token
    question: How do I log a user out and revoke their refresh token?
  phrasing_ops: 1
  slug: fusionauth-logout-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Message API from FusionAuth — 3 operation(s) for message.
  name: FusionAuth Message API
  phrasing_intents:
  - id: createMessageTemplate
    intent: Create a message template
    question: How do I create a new email template for password resets?
  - id: retrieveMessageTemplate
    intent: List all message templates
    question: What message templates are available for sending emails?
  - id: retrieveMessageTemplatePreviewWithId
    intent: Preview a message template in a locale
    question: Can I preview how a message template will look in another language?
  - id: createMessageTemplateWithId
    intent: Create a message template with an ID
    question: Can I create a message template and choose its ID myself?
  - id: deleteMessageTemplateWithId
    intent: Delete a message template
    question: How do I delete an email template?
  - id: patchMessageTemplateWithId
    intent: Patch a message template
    question: Can I change just the subject of an existing message template?
  - id: retrieveMessageTemplateWithId
    intent: Get a message template
    question: How do I fetch one message template by its ID?
  - id: updateMessageTemplateWithId
    intent: Replace a message template
    question: How do I overwrite an existing message template?
  phrasing_ops: 8
  slug: fusionauth-message-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Messenger API from FusionAuth — 2 operation(s) for messenger.
  name: FusionAuth Messenger API
  phrasing_intents:
  - id: createMessenger
    intent: Create a messenger
    question: How do I create a messenger for sending messages?
  - id: createMessengerWithId
    intent: Create a messenger with a chosen Id
    question: Can I create a messenger and pick its Id myself?
  - id: deleteMessengerWithId
    intent: Delete a messenger
    question: How do I delete a messenger?
  - id: patchMessengerWithId
    intent: Patch a messenger's settings
    question: Can I change just one setting of a messenger?
  - id: retrieveMessengerWithId
    intent: Get a messenger
    question: What settings does a particular messenger have?
  - id: updateMessengerWithId
    intent: Replace a messenger's settings
    question: How do I overwrite all settings of a messenger?
  phrasing_ops: 6
  slug: fusionauth-messenger-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Passwordless API from FusionAuth — 3 operation(s) for passwordless.
  name: FusionAuth Passwordless API
  phrasing_intents:
  - id: passwordlessLoginWithId
    intent: Complete a passwordless login with a code
    question: How does a user finish a login with a one-time code sent to their email?
  - id: sendPasswordlessCodeWithId
    intent: Send a passwordless code by email
    question: How do I email a one-time code for passwordless login?
  - id: startPasswordlessLoginWithId
    intent: Start a passwordless login request
    question: How do I generate a passwordless code before sending it?
  phrasing_ops: 3
  slug: fusionauth-passwordless-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Reactor API from FusionAuth — 2 operation(s) for reactor.
  name: FusionAuth Reactor API
  phrasing_intents:
  - id: activateReactorWithId
    intent: Activate the FusionAuth Reactor
    question: How do I activate the FusionAuth Reactor with a license ID?
  - id: retrieveReactorMetricsWithId
    intent: Get FusionAuth Reactor metrics
    question: What metrics does the FusionAuth Reactor report?
  phrasing_ops: 2
  slug: fusionauth-reactor-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Report API from FusionAuth — 5 operation(s) for report.
  name: FusionAuth Report API
  phrasing_intents:
  - id: retrieveDailyActiveReportWithId
    intent: Get daily active users
    question: How many daily active users did my app have last month?
  - id: retrieveReportLogin
    intent: Get login counts for a user
    question: How many times has a particular user logged in?
  - id: retrieveMonthlyActiveReportWithId
    intent: Get monthly active users
    question: How many monthly active users did my app have?
  - id: retrieveRegistrationReportWithId
    intent: Get registration counts
    question: How many new registrations did my app get?
  - id: retrieveTotalReportWithExcludesWithId
    intent: Get totals excluding application totals
    question: Can I get the overall totals without application totals?
  phrasing_ops: 5
  slug: fusionauth-report-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Status API from FusionAuth — 1 operation(s) for status.
  name: FusionAuth Status API
  phrasing_intents:
  - id: retrieveStatus
    intent: Check FusionAuth system status
    question: Is FusionAuth up and running?
  phrasing_ops: 1
  slug: fusionauth-status-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The System API from FusionAuth — 11 operation(s) for system.
  name: FusionAuth System API
  phrasing_intents:
  - id: createAuditLogWithId
    intent: Write an audit log entry
    question: How do I log a change to the FusionAuth database myself?
  - id: searchAuditLogsWithId
    intent: Search audit logs
    question: Who changed what in FusionAuth and when?
  - id: retrieveAuditLogWithId
    intent: Get one audit log entry
    question: What did a specific audit log entry say?
  - id: searchEventLogsWithId
    intent: Search event logs
    question: Where can I see the event log for a user?
  - id: retrieveEventLogWithId
    intent: Get one event log entry
    question: What happened in a specific event log entry?
  - id: searchLoginRecordsWithId
    intent: Search login records
    question: Which users logged in from which IP addresses?
  - id: reindexWithId
    intent: Rebuild the Elasticsearch index
    question: How do I rebuild the Elasticsearch index for users?
  - id: retrieveVersionWithId
    intent: Get the FusionAuth version
    question: Which version of FusionAuth is running?
  phrasing_ops: 11
  slug: fusionauth-system-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The System Configuration API from FusionAuth — 1 operation(s) for system configuration.
  name: FusionAuth System Configuration API
  phrasing_intents:
  - id: patchSystemConfigurationWithId
    intent: Patch the system configuration
    question: Can I change just one system configuration value without resending the rest?
  - id: updateSystemConfigurationWithId
    intent: Replace the system configuration
    question: How do I overwrite the entire system configuration in FusionAuth?
  phrasing_ops: 2
  slug: fusionauth-system-configuration-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Tenant API from FusionAuth — 5 operation(s) for tenant.
  name: FusionAuth Tenant API
  phrasing_intents:
  - id: createTenant
    intent: Create a tenant
    question: How do I create a new tenant in FusionAuth?
  - id: retrievePasswordValidationRulesWithId
    intent: Get a tenant's password rules
    question: What password rules apply to a tenant?
  - id: retrievePasswordValidationRulesWithTenantIdWithId
    intent: Get a tenant's password rules by ID
    question: How do I fetch password rules for a specific tenant by its ID?
  - id: searchTenantsWithId
    intent: Search tenants
    question: How do I find tenants that match certain criteria?
  - id: createTenantWithId
    intent: Create a tenant with a given ID
    question: Can I create a tenant and give it my own ID?
  - id: deleteTenantWithId
    intent: Delete a tenant
    question: How do I permanently delete a tenant and everything under it?
  - id: patchTenantWithId
    intent: Patch a tenant's settings
    question: How do I change just a few settings on a tenant?
  - id: retrieveTenantWithId
    intent: Get a tenant
    question: How do I look up a single tenant by its ID?
  phrasing_ops: 9
  slug: fusionauth-tenant-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Tenant Manager API from FusionAuth — 2 operation(s) for tenant manager.
  name: FusionAuth Tenant Manager API
  phrasing_intents:
  - id: patchTenantManagerConfigurationWithId
    intent: Patch the tenant manager configuration
    question: Can I change just a few settings of the tenant manager config?
  - id: updateTenantManagerConfigurationWithId
    intent: Replace the tenant manager configuration
    question: How do I replace the tenant manager configuration for my FusionAuth instance?
  - id: createTenantManagerIdentityProviderTypeConfigurationWithId
    intent: Create a tenant manager identity provider type config
    question: How do I add a new identity provider type to the tenant manager?
  - id: deleteTenantManagerIdentityProviderTypeConfigurationWithId
    intent: Delete a tenant manager identity provider type config
    question: How do I stop the tenant manager from allowing a given identity provider type?
  - id: patchTenantManagerIdentityProviderTypeConfigurationWithId
    intent: Patch the tenant manager config of an identity provider type
    question: Can I partially update the tenant manager config for an identity provider type?
  - id: updateTenantManagerIdentityProviderTypeConfigurationWithId
    intent: Update a tenant manager identity provider type config
    question: How do I update the tenant manager settings for one identity provider type?
  phrasing_ops: 6
  slug: fusionauth-tenant-manager-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Theme API from FusionAuth — 3 operation(s) for theme.
  name: FusionAuth Theme API
  phrasing_intents:
  - id: createTheme
    intent: Create a theme from scratch
    question: How do I create a new theme for my FusionAuth tenant?
  - id: searchThemesWithId
    intent: Search themes
    question: Which themes are defined in my FusionAuth tenant?
  - id: createThemeWithId
    intent: Create a theme with a given id
    question: How do I create a theme and give it my own id?
  - id: deleteThemeWithId
    intent: Delete a theme
    question: How do I delete a theme?
  - id: patchThemeWithId
    intent: Patch a theme's settings
    question: How do I change just one setting on a theme?
  - id: retrieveThemeWithId
    intent: Get a theme
    question: How do I view the settings of one theme?
  - id: updateThemeWithId
    intent: Replace a theme's settings
    question: How do I overwrite a theme's settings entirely?
  phrasing_ops: 7
  slug: fusionauth-theme-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Two Factor API from FusionAuth — 7 operation(s) for two factor.
  name: FusionAuth Two Factor API
  phrasing_intents:
  - id: twoFactorLoginWithId
    intent: Complete a login with a 2FA code
    question: How do I finish a login after a user enters their 2FA code?
  - id: generateTwoFactorSecretUsingJWTWithId
    intent: Generate a two-factor secret
    question: How do I get a secret for a user to set up two-factor authentication?
  - id: sendTwoFactorCodeForEnableDisableWithId
    intent: Send a 2FA code to set up or disable 2FA
    question: How do I send a 2FA code to help a user turn on two-factor?
  - id: sendTwoFactorCodeForLoginUsingMethodWithId
    intent: Send a 2FA code to complete login
    question: How do I resend the one-time code for a user's 2FA login?
  - id: startTwoFactorLoginWithId
    intent: Start a login with a 2FA identifier
    question: How do I begin a 2FA login without going through the normal login flow?
  - id: retrieveTwoFactorStatusWithRequestWithId
    intent: Check a user's 2FA status
    question: Will a user need to complete 2FA to log in?
  - id: retrieveTwoFactorStatusWithId
    intent: Check a user's two-factor login status
    question: Does a user still have to enter a two-factor code to sign in?
  phrasing_ops: 7
  slug: fusionauth-two-factor-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The User Action API from FusionAuth — 2 operation(s) for user action.
  name: FusionAuth User Action API
  phrasing_intents:
  - id: createUserAction
    intent: Create a user action
    question: How do I define a new user action like a reward or discipline?
  - id: retrieveUserAction
    intent: List user actions
    question: Which user actions are defined in FusionAuth?
  - id: createUserActionWithId
    intent: Create a user action with a given ID
    question: Can I create a user action and choose its ID myself?
  - id: deleteUserActionWithId
    intent: Delete or deactivate a user action
    question: How do I permanently delete a user action?
  - id: patchUserActionWithId
    intent: Patch a user action
    question: Can I partially update an existing user action?
  - id: updateUserActionWithId
    intent: Update a user action
    question: How do I change an existing user action?
  - id: retrieveUserActionWithId
    intent: Get a user action
    question: What are the details of one user action?
  phrasing_ops: 7
  slug: fusionauth-user-action-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The User Action Reason API from FusionAuth — 2 operation(s) for user action reason.
  name: FusionAuth User Action Reason API
  phrasing_intents:
  - id: createUserActionReason
    intent: Create a user action reason
    question: How do I add a new reason users can be actioned for?
  - id: retrieveUserActionReason
    intent: List user action reasons
    question: What user action reasons are configured in FusionAuth?
  - id: createUserActionReasonWithId
    intent: Create a user action reason with an id
    question: Can I assign my own id to a user action reason?
  - id: deleteUserActionReasonWithId
    intent: Delete a user action reason
    question: How do I remove a user action reason?
  - id: patchUserActionReasonWithId
    intent: Patch a user action reason
    question: Can I change just the description of a user action reason?
  - id: retrieveUserActionReasonWithId
    intent: Get a user action reason by id
    question: What does a specific user action reason say?
  - id: updateUserActionReasonWithId
    intent: Replace a user action reason
    question: How do I overwrite a user action reason's description?
  phrasing_ops: 7
  slug: fusionauth-user-action-reason-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The User API from FusionAuth — 29 operation(s) for user.
  name: FusionAuth User API
  phrasing_intents:
  - id: createUser
    intent: Create a user account
    question: How do I create a new user account through the API?
  - id: retrieveUser
    intent: Find a user by verificationId, username or email
    question: How do I look up a user's account using the verificationId from a forgot-password email?
  - id: actionUserWithId
    intent: Take an action on a user
    question: How do I apply a moderation action to a user, such as a warning or suspension?
  - id: retrieveUserActioning
    intent: List a user's actions
    question: What actions are currently active on a user's account?
  - id: cancelActionWithId
    intent: Cancel a user action
    question: How do I cancel a user action before it expires?
  - id: modifyActionWithId
    intent: Extend or comment on a user action
    question: How do I extend the expiration of a user action?
  - id: retrieveActionWithId
    intent: Get a user action log
    question: How do I read the log of a single action taken on a user?
  - id: deleteUserBulk
    intent: Delete or deactivate users
    question: How do I permanently delete several users at once?
  phrasing_ops: 55
  slug: fusionauth-user-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Webauthn API from FusionAuth — 8 operation(s) for webauthn.
  name: FusionAuth Webauthn API
  phrasing_intents:
  - id: deleteWebAuthnCredentialsForUserWithId
    intent: Delete all WebAuthn credentials for a user
    question: How do I remove every WebAuthn credential from a user?
  - id: retrieveWebAuthnCredentialsForUserWithId
    intent: List a user's WebAuthn credentials
    question: Which WebAuthn passkeys are registered for a user?
  - id: completeWebAuthnAssertionWithId
    intent: Verify a WebAuthn signature without logging in
    question: Can I validate a WebAuthn signature without logging the user in?
  - id: importWebAuthnCredentialWithId
    intent: Import a WebAuthn credential
    question: How do I import an existing WebAuthn credential into FusionAuth?
  - id: completeWebAuthnLoginWithId
    intent: Complete a WebAuthn login and get a JWT
    question: How does a user finish a WebAuthn login after inserting their security key?
  - id: completeWebAuthnRegistrationWithId
    intent: Complete a WebAuthn registration
    question: How do I finish registering a new WebAuthn credential?
  - id: startWebAuthnRegistrationWithId
    intent: Start a WebAuthn registration
    question: How do I begin enrolling a WebAuthn credential for a user?
  - id: startWebAuthnLoginWithId
    intent: Start a WebAuthn login
    question: How do I begin authenticating a user with a WebAuthn credential?
  phrasing_ops: 10
  slug: fusionauth-webauthn-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Webhook API from FusionAuth — 3 operation(s) for webhook.
  name: FusionAuth Webhook API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I register a URL to receive user action events?
  - id: retrieveWebhook
    intent: List all webhooks
    question: Which webhooks are configured in FusionAuth?
  - id: searchWebhooksWithId
    intent: Search webhooks
    question: Which webhooks match a given search?
  - id: createWebhookWithId
    intent: Create a webhook with a given ID
    question: Can I create a webhook with a specific ID instead of a random one?
  - id: deleteWebhookWithId
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: patchWebhookWithId
    intent: Patch a webhook
    question: Can I change just the URL of an existing webhook?
  - id: retrieveWebhookWithId
    intent: Get a webhook by ID
    question: What URL and settings does a specific webhook have?
  - id: updateWebhookWithId
    intent: Replace a webhook
    question: How do I overwrite a webhook's URL and settings?
  phrasing_ops: 8
  slug: fusionauth-webhook-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The .well Known API from FusionAuth — 2 operation(s) for .well known.
  name: FusionAuth .well Known API
  phrasing_intents:
  - id: retrieveJsonWebKeySetWithId
    intent: Get the public keys for JWT verification
    question: Where can I get the public keys to verify FusionAuth JWTs?
  - id: retrieveOpenIdConfigurationWithId
    intent: Get the OpenID configuration
    question: Where is the OpenID configuration document for FusionAuth?
  phrasing_ops: 2
  slug: fusionauth-well-known-api
- baseURL: https://sandbox.fusionauth.io
  baseurl_source: declared
  description: The Oauth2 API from FusionAuth — 7 operation(s) for oauth2.
  name: FusionAuth Oauth2 API
  phrasing_intents:
  - id: createDeviceApprove
    intent: Approve a device grant
    question: How do I approve a device authorization grant once the user enters the code?
  - id: retrieveDeviceUserCode
    intent: Get a device user code
    question: What user code do I need for a device authorization grant?
  - id: createDeviceUserCode
    intent: Start a device authorization grant
    question: How do I start the device authorization flow?
  - id: retrieveDeviceValidate
    intent: Validate a device user code
    question: How do I check that a user-entered device code is valid?
  - id: createDevice_authorize
    intent: Start device authorization
    question: How do I start the device authorization flow with a request body?
  - id: createIntrospect
    intent: Inspect an access token
    question: Can I check whether an access token is valid and who it was issued to?
  - id: createToken
    intent: Exchange credentials for a token
    question: How do I exchange a user's email and password for an access token?
  - id: retrieveUserInfoFromAccessTokenWithId
    intent: Get user claims from a token
    question: How do I get the user's claims from an access token?
  phrasing_ops: 8
  slug: fusionauth-oauth2-api
artifact_total: 99
collections:
- collection_type: open
  name: FusionAuth Api Key API
  slug: open-fusionauth-api-key-api
- collection_type: open
  name: FusionAuth Api Key Application API
  slug: open-fusionauth-application-api
- collection_type: open
  name: FusionAuth Api Key Connector API
  slug: open-fusionauth-connector-api
- collection_type: open
  name: FusionAuth Api Key Consent API
  slug: open-fusionauth-consent-api
- collection_type: open
  name: FusionAuth Api Key Email API
  slug: open-fusionauth-email-api
- collection_type: open
  name: FusionAuth Api Key Entity API
  slug: open-fusionauth-entity-api
- collection_type: open
  name: FusionAuth Api Key Form API
  slug: open-fusionauth-form-api
- collection_type: open
  name: FusionAuth Api Key Group API
  slug: open-fusionauth-group-api
- collection_type: open
  name: FusionAuth Api Key Health API
  slug: open-fusionauth-health-api
- collection_type: open
  name: FusionAuth Api Key Identity API
  slug: open-fusionauth-identity-api
- collection_type: open
  name: FusionAuth Api Key Identity Provider API
  slug: open-fusionauth-identity-provider-api
- collection_type: open
  name: FusionAuth Api Key Integration API
  slug: open-fusionauth-integration-api
- collection_type: open
  name: FusionAuth Api Key Ip Acl API
  slug: open-fusionauth-ip-acl-api
- collection_type: open
  name: FusionAuth Api Key Jwt API
  slug: open-fusionauth-jwt-api
- collection_type: open
  name: FusionAuth Api Key API
  slug: open-fusionauth-key-api
- collection_type: open
  name: FusionAuth Api Key Lambda API
  slug: open-fusionauth-lambda-api
- collection_type: open
  name: FusionAuth Api Key Login API
  slug: open-fusionauth-login-api
- collection_type: open
  name: FusionAuth Api Key Logout API
  slug: open-fusionauth-logout-api
- collection_type: open
  name: FusionAuth Api Key Message API
  slug: open-fusionauth-message-api
- collection_type: open
  name: FusionAuth Api Key Messenger API
  slug: open-fusionauth-messenger-api
- collection_type: open
  name: FusionAuth Api Key Oauth2 API
  slug: open-fusionauth-oauth2-api
- collection_type: open
  name: FusionAuth Api Key Passwordless API
  slug: open-fusionauth-passwordless-api
- collection_type: open
  name: FusionAuth Api Key Reactor API
  slug: open-fusionauth-reactor-api
- collection_type: open
  name: FusionAuth Api Key Report API
  slug: open-fusionauth-report-api
- collection_type: open
  name: FusionAuth Api Key Status API
  slug: open-fusionauth-status-api
- collection_type: open
  name: FusionAuth Api Key System API
  slug: open-fusionauth-system-api
- collection_type: open
  name: FusionAuth Api Key System Configuration API
  slug: open-fusionauth-system-configuration-api
- collection_type: open
  name: FusionAuth Api Key Tenant API
  slug: open-fusionauth-tenant-api
- collection_type: open
  name: FusionAuth Api Key Tenant Manager API
  slug: open-fusionauth-tenant-manager-api
- collection_type: open
  name: FusionAuth Api Key Theme API
  slug: open-fusionauth-theme-api
- collection_type: open
  name: FusionAuth Api Key Two Factor API
  slug: open-fusionauth-two-factor-api
- collection_type: open
  name: FusionAuth Api Key User Action API
  slug: open-fusionauth-user-action-api
- collection_type: open
  name: FusionAuth Api Key User Action Reason API
  slug: open-fusionauth-user-action-reason-api
- collection_type: open
  name: FusionAuth Api Key User API
  slug: open-fusionauth-user-api
- collection_type: open
  name: FusionAuth Api Key Webauthn API
  slug: open-fusionauth-webauthn-api
- collection_type: open
  name: FusionAuth Api Key Webhook API
  slug: open-fusionauth-webhook-api
- collection_type: open
  name: FusionAuth Api Key .well Known API
  slug: open-fusionauth-well-known-api
common:
- group: commercial
  href: https://artifacts.apis.io/fusionauth/finops/fusionauth-finops.yml
  title: ''
  type: FinOps
  url: finops/fusionauth-finops.yml
- group: other
  href: https://artifacts.apis.io/fusionauth/vendor-facets/fusionauth-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/fusionauth-vendor-facets.yml
- group: operate
  href: https://artifacts.apis.io/fusionauth/rate-limits/fusionauth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fusionauth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fusionauth/plans/fusionauth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fusionauth-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.fusionauth.io/
- group: other
  href: https://artifacts.apis.io/fusionauth/capabilities/fusionauth-capability-edges.yml
  title: FusionAuth Business Capability Map
  type: CapabilityMap
  url: capabilities/fusionauth-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fusionauth/agentic-access/fusionauth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fusionauth-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fusionauth/security/fusionauth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fusionauth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fusionauth/security/fusionauth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fusionauth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fusionauth/security/fusionauth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fusionauth-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fusionauth/authentication/fusionauth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fusionauth-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fusionauth
- group: start
  title: ''
  type: GettingStarted
  url: https://fusionauth.io/docs/get-started/
- group: build
  title: ''
  type: SDKs
  url: https://fusionauth.io/docs/sdks/
- group: operate
  title: ''
  type: ChangeLog
  url: https://fusionauth.io/docs/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://fusionauth.io/blog/
- group: start
  title: ''
  type: Login
  url: https://login.fusionauth.io/oauth2/authorize
- group: start
  title: ''
  type: Signup
  url: https://login.fusionauth.io/oauth2/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fusionauth.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fusionauth
- group: commercial
  title: ''
  type: Pricing
  url: https://fusionauth.io/pricing
- group: build
  title: ''
  type: Integrations
  url: https://fusionauth.io/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/FusionAuth/fusionauth-mcp-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/FusionAuth/webhook-skills
- group: agent
  title: ''
  type: LlmsText
  url: https://fusionauth.io/llms.txt
- group: other
  href: https://artifacts.apis.io/fusionauth/privacy/fusionauth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fusionauth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fusionauth/compliance/fusionauth-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fusionauth-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fusionauth/fusionauth-skills
created: '2024-09-26'
description: FusionAuth is a developer-focused customer identity and access management (CIAM) platform that delivers authentication, authorization, registration, multi-factor authentication, single sign-on, OAuth2 and OpenID Connect, and user management capabilities through a comprehensive REST API and self-hostable identity service.
finops:
- has_sources: true
  method: derived
  name: FusionAuth Finops
  primary_unit: subscription
  service_category: ''
  slug: fusionauth-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fusionauth.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-25'
name: FusionAuth
nav: Providers
network: true
overview: 'FusionAuth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Api Key API, Application API, Connector API, and 34 more. Tagged areas include Authentication, Authorization, Identity, CIAM, and OAuth.


  The FusionAuth catalog on APIs.io includes 1 Spectral governance ruleset.


  FusionAuth''s developer surface includes authentication, getting-started guide, changelog, engineering blog, signup flow, pricing, and 22 more developer resources.'
plans:
- name: FusionAuth Plans Pricing
  plan_count: 4
  slug: fusionauth-plans-pricing
- name: FusionAuth Price Estimates
  plan_count: 0
  slug: fusionauth-price-estimates
random_paper: 14
rate_limits:
- limit_count: 1
  name: FusionAuth Rate Limits
  slug: fusionauth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: FusionAuth API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 12
  slug: fusionauth-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 27
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 13.6
    contract_quality: 59.4
    developer_ergonomics: 48.1
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/fusionauth/fusionauth-2026-06-20T181624.png
security:
- kind: authentication
  name: FusionAuth Authentication
  slug: fusionauth-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FusionAuth Domain Security
  slug: fusionauth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FusionAuth Vulnerability Disclosure
  slug: fusionauth-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FusionAuth Trust Center
  slug: fusionauth-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
skill_count: 14
skills:
- name: chargebee-webhooks
  slug: chargebee-webhooks
- name: clerk-webhooks
  slug: clerk-webhooks
- name: deepgram-webhooks
  slug: deepgram-webhooks
- name: elevenlabs-webhooks
  slug: elevenlabs-webhooks
- name: fusionauth-webhooks
  slug: fusionauth-webhooks
- name: github-webhooks
  slug: github-webhooks
- name: hookdeck-event-gateway
  slug: hookdeck-event-gateway
- name: openai-webhooks
  slug: openai-webhooks
- name: paddle-webhooks
  slug: paddle-webhooks
- name: resend-webhooks
  slug: resend-webhooks
- name: sendgrid-webhooks
  slug: sendgrid-webhooks
- name: shopify-webhooks
  slug: shopify-webhooks
- name: stripe-webhooks
  slug: stripe-webhooks
- name: webhook-handler-patterns
  slug: webhook-handler-patterns
slug: fusionauth
tags:
- Authentication
- Authorization
- Identity
- CIAM
- OAuth
- OpenID Connect
- SSO
- Multi-Factor Authentication
- Identity Federation
website: https://www.fusionauth.io/
---
