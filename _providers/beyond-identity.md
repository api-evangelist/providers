---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: partial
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 4
  name: Beyond Identity Agentic Access
  operation_count: 150
  slug: beyond-identity-agentic-access
  summary_line: 150 operations · 81 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: The Next Generation Beyond Identity API provides the latest version of the platform's REST endpoints including updated identity management, credential binding, continuous risk assessment, and policy e
  name: Beyond Identity Next Generation API
  slug: beyond-identity-next-gen-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: An application represents a client application that uses Beyond Identity for authentication. This could be a native app, a single-page application, regular web application, or machine-to-machine appli
  name: Beyond Identity Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create an application in a realm
    question: How do I register a new client application in a realm?
  - id: ListApplications
    intent: List applications in a realm
    question: Which applications are registered in my realm?
  - id: GetApplication
    intent: Retrieve an application
    question: What are the details of one application in my realm?
  - id: UpdateApplication
    intent: Update an application
    question: Can I change an application's settings without recreating it?
  - id: DeleteApplication
    intent: Delete an application
    question: How do I remove an application from a realm?
  phrasing_ops: 5
  slug: beyond-identity-applications-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: 'A authenticator configuration prescribes how an end user may authenticate themselves to Beyond Identity. Beyond Identity provides a Hosted Web Authenticator which will work out-of-the-box, as well as '
  name: Beyond Identity Authenticator Configurations API
  phrasing_intents:
  - id: CreateAuthenticatorConfig
    intent: Create an authenticator configuration
    question: How do I add a new authenticator configuration to a realm?
  - id: ListAuthenticatorConfigs
    intent: List authenticator configurations for a realm
    question: Which authenticator configurations are set up for a realm?
  - id: GetAuthenticatorConfig
    intent: Get an authenticator configuration
    question: How do I view one authenticator configuration in a realm?
  - id: UpdateAuthenticatorConfig
    intent: Update an authenticator configuration
    question: Can I change an existing authenticator configuration without recreating it?
  - id: DeleteAuthenticatorConfig
    intent: Delete an authenticator configuration
    question: How do I remove an authenticator configuration from a realm?
  phrasing_ops: 5
  slug: beyond-identity-authenticator-configurations-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: A credential binding job defines the state of binding a new credential to an identity. The state includes creation of the credential binding job to delivery of the credential binding method to complet
  name: Beyond Identity Credential Binding Jobs API
  phrasing_intents:
  - id: CreateCredentialBindingJob
    intent: Start a credential binding job for an identity
    question: How do I start enrolling a new credential for a user?
  - id: ListCredentialBindingJobs
    intent: List credential binding jobs for an identity
    question: Which credential binding jobs are pending for a user?
  - id: GetCredentialBindingJob
    intent: Retrieve a credential binding job
    question: What state is a specific credential binding job in?
  - id: SetCredentialBindingJobRevoked
    intent: Revoke a pending credential binding job
    question: How do I stop a credential from being enrolled for a user?
  - id: CreateBatchCredentialBindingJob
    intent: Enroll many users in one batch
    question: Can I enroll a large number of users in a single batch?
  - id: GetBatchCredentialBindingJob
    intent: Retrieve a batch credential binding job
    question: Has my batch credential binding job finished?
  - id: ListBatchCredentialBindingJobResults
    intent: List results of a batch credential binding job
    question: Which identities succeeded or failed in my batch credential binding job?
  phrasing_ops: 7
  slug: beyond-identity-credential-binding-jobs-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: A credential is also known as a passkey. This is the public-private key pair that belongs to an identity.
  name: Beyond Identity Credentials API
  phrasing_intents:
  - id: ListCredentials
    intent: List an identity's credentials
    question: What credentials are registered for a user?
  - id: GetCredential
    intent: Retrieve one credential
    question: How do I look up a single credential by ID?
  - id: RevokeCredential
    intent: Revoke a credential
    question: How do I disable a credential a user no longer needs?
  phrasing_ops: 3
  slug: beyond-identity-credentials-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: A group is a logical collection of identities. Groups are commonly used as a predicate in a policy rule.
  name: Beyond Identity Groups API
  phrasing_intents:
  - id: CreateGroup
    intent: Create a group
    question: How do I create a group to hold identities?
  - id: ListGroups
    intent: List groups in a realm
    question: What groups exist in my realm?
  - id: GetGroup
    intent: Retrieve a group
    question: How do I look up one group by its ID?
  - id: UpdateGroup
    intent: Patch a group's attributes
    question: How do I rename a group or change its description?
  - id: DeleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: AddGroupMembers
    intent: Add identities to a group
    question: How do I add several identities to a group at once?
  - id: DeleteGroupMembers
    intent: Remove identities from a group
    question: How do I remove identities from a group?
  - id: ListGroupMembers
    intent: List the identities in a group
    question: Who are the identities in a particular group?
  phrasing_ops: 9
  slug: beyond-identity-groups-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: An identity is a unique identifier that may be used by an end-user to gain access governed by Beyond Identity.
  name: Beyond Identity Identities API
  phrasing_intents:
  - id: CreateIdentity
    intent: Create an identity
    question: How do I add a new user identity to a realm?
  - id: ListIdentities
    intent: List identities in a realm
    question: Which users exist in my realm?
  - id: BatchDeleteIdentities
    intent: Delete many identities at once
    question: Can I remove a batch of identities in one request?
  - id: GetIdentity
    intent: Get an identity
    question: What traits does a specific identity have?
  - id: UpdateIdentity
    intent: Update an identity's traits
    question: Can I change an existing identity's traits without recreating it?
  - id: DeleteIdentity
    intent: Delete an identity
    question: How do I permanently remove a single user identity?
  - id: ListIdentityGroups
    intent: List groups an identity belongs to
    question: Which groups is a particular identity a member of?
  - id: ListIdentityRoles
    intent: List roles assigned to an identity
    question: Which roles has a given identity been assigned?
  phrasing_ops: 8
  slug: beyond-identity-identities-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: Identity providers enable integration with external systems to support IdP-authorized workflows, such as passkey enrollment. They serve as the counterpart to SSO applications, focusing on initiating a
  name: Beyond Identity Provider API
  phrasing_intents:
  - id: listIdentityProviders
    intent: List identity providers in a realm
    question: Which identity providers are configured in my realm?
  - id: createIdentityProvider
    intent: Add an identity provider to a realm
    question: How do I add an SSO identity provider to a realm?
  - id: updateIdentityProvider
    intent: Update an identity provider
    question: Can I change the protocol config of an existing identity provider?
  - id: getIdentityProvider
    intent: Get an identity provider
    question: What protocol config does a given identity provider use?
  - id: deleteIdentityProvider
    intent: Delete an identity provider
    question: How do I remove an identity provider from a realm?
  phrasing_ops: 5
  slug: beyond-identity-identity-provider-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: 'Launch mechanisms, or flow type configurations, define which authentication launch mechanisms are enabled and valid for different platforms (Android, iOS, macOS, Windows, Web, Linux, ChromeOS) within '
  name: Beyond Identity Launch Mechanisms API
  phrasing_intents:
  - id: GetFlowTypeConfig
    intent: Get a realm's flow type configuration
    question: What flow type configuration is set for my realm?
  - id: UpdateFlowTypeConfig
    intent: Update a tenant's flow type configuration
    question: How do I change the default flow type settings for a tenant?
  phrasing_ops: 2
  slug: beyond-identity-launch-mechanisms-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: A realm is a unique administrative domain within a tenant. Realms may be used to define multiple development environments or for isolated administrative domains.
  name: Beyond Identity Realms API
  phrasing_intents:
  - id: CreateRealm
    intent: Create a realm in a tenant
    question: How do I create a new realm for a tenant?
  - id: ListRealms
    intent: List a tenant's realms
    question: Which realms exist in my tenant?
  - id: GetRealm
    intent: Retrieve a realm
    question: How do I look up one realm by ID?
  - id: UpdateRealm
    intent: Update a realm
    question: Can I rename an existing realm?
  - id: DeleteRealm
    intent: Delete a realm
    question: How do I delete a realm?
  phrasing_ops: 5
  slug: beyond-identity-realms-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: A resource server represents an API server that hosts a set of protected resources and is capable of accepting and responding to protected resource requests using access tokens. Clients can enable the
  name: Beyond Identity Resource Servers API
  phrasing_intents:
  - id: CreateResourceServer
    intent: Create a resource server
    question: How do I register a new API resource server?
  - id: ListResourceServers
    intent: List resource servers in a realm
    question: Which resource servers exist in my realm?
  - id: GetResourceServer
    intent: Retrieve a resource server
    question: What are the details of one resource server?
  - id: UpdateResourceServer
    intent: Update a resource server
    question: Can I rename an existing resource server?
  - id: DeleteResourceServer
    intent: Delete a resource server
    question: How do I remove a resource server?
  phrasing_ops: 5
  slug: beyond-identity-resource-servers-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: The Roles API from Beyond Identity — 8 operation(s) for roles.
  name: Beyond Identity Roles API
  phrasing_intents:
  - id: CreateRole
    intent: Create a role on a resource server
    question: How do I create a new role for a resource server?
  - id: ListRoles
    intent: List roles on a resource server
    question: What roles are defined on my resource server?
  - id: GetRole
    intent: Retrieve a role on a resource server
    question: What scopes and members does a particular role have?
  - id: UpdateRole
    intent: Patch an existing role
    question: Can I rename an existing role or change its description?
  - id: DeleteRole
    intent: Delete a role from a resource server
    question: Can I delete a role that still has members or scopes?
  - id: AddRoleMembers
    intent: Assign members to a role
    question: How do I add users or groups to a role?
  - id: DeleteRoleMembers
    intent: Unassign members from a role
    question: Can I remove users or groups from a role?
  - id: ListRoleMembers
    intent: List members of a role
    question: Who are the users and groups assigned to a role?
  phrasing_ops: 11
  slug: beyond-identity-roles-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: The SCIM API from Beyond Identity — 7 operation(s) for scim.
  name: Beyond Identity SCIM API
  phrasing_intents:
  - id: SCIMCreateUser
    intent: Create a user in a realm
    question: How do I provision a new user into a realm?
  - id: SCIMListUsers
    intent: List users in a realm
    question: How do I list all users in a realm?
  - id: SCIMGetUser
    intent: Get a user in a realm
    question: How do I look up one user's details in a realm?
  - id: SCIMUpdateUser
    intent: Patch a user's attributes
    question: How do I change just some attributes of an existing user?
  - id: SCIMReplaceUser
    intent: Replace a user's attributes
    question: How do I overwrite all attributes of an existing user?
  - id: SCIMDeleteUser
    intent: Delete a user from a realm
    question: How do I remove a user from a realm?
  - id: SCIMCreateGroup
    intent: Create a group in a realm
    question: How do I create a group to collect users in a realm?
  - id: SCIMListGroups
    intent: List groups in a realm
    question: How do I list all groups in a realm?
  phrasing_ops: 14
  slug: beyond-identity-scim-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: An SSO configuration defines how end users interact with supported SSO protocols and related services. Each configuration type represents a protocol or integration (e.g., SAML, WS-Federation, OIDC, SC
  name: Beyond Identity SSO Configs API
  phrasing_intents:
  - id: CreateSsoConfig
    intent: Create an SSO config
    question: How do I set up a new SSO config for a realm?
  - id: listSsoConfigs
    intent: List SSO configs for a realm
    question: Which SSO configs are set up for a realm?
  - id: GetSsoConfig
    intent: Get an SSO config
    question: How do I look up one SSO config by ID?
  - id: UpdateSsoConfig
    intent: Update an SSO config
    question: How do I change the settings of an existing SSO config?
  - id: DeleteSsoConfig
    intent: Delete an SSO config
    question: How do I remove an SSO config from a realm?
  - id: AddIdentitiesToSsoConfig
    intent: Add identities to an SSO config
    question: How do I assign existing identities to an SSO config?
  - id: DeleteIdentitiesFromSsoConfig
    intent: Remove identities from an SSO config
    question: How do I unassign identities from an SSO config?
  - id: ListIdentitiesForSsoConfig
    intent: List identities assigned to an SSO config
    question: Which identities are assigned to an SSO config?
  phrasing_ops: 17
  slug: beyond-identity-sso-configs-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: A tenant represents an organization in the Beyond Identity Cloud. Tenants contain all data necessary for that organization to operate.
  name: Beyond Identity Tenants API
  phrasing_intents:
  - id: GetTenant
    intent: Get a tenant
    question: How do I look up a tenant's details by ID?
  - id: UpdateTenant
    intent: Update a tenant
    question: Can I change a tenant's settings?
  phrasing_ops: 2
  slug: beyond-identity-tenants-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: A theme is a collection of configurable assets that unifies the end user login experience with your brand and products. It is primarily used to change the styling of the credential binding email.
  name: Beyond Identity Themes API
  phrasing_intents:
  - id: CreateTheme
    intent: Create a login theme
    question: How do I brand the login screen with my own colors and logo?
  - id: GetActiveTheme
    intent: Get the active login theme
    question: Which theme is currently active on my realm?
  - id: GetTheme
    intent: Retrieve a login theme
    question: Can I fetch one theme by its ID?
  - id: UpdateTheme
    intent: Patch a login theme
    question: Can I change just the logo on an existing theme?
  phrasing_ops: 4
  slug: beyond-identity-themes-api
- baseURL: https://api-us.beyondidentity.com
  baseurl_source: declared
  description: The Tokens API from Beyond Identity — 2 operation(s) for tokens.
  name: Beyond Identity Tokens API
  phrasing_intents:
  - id: ListTokens
    intent: List tokens issued by an application
    question: Which tokens has my application issued?
  - id: RevokeToken
    intent: Revoke a token
    question: How do I revoke a leaked access token?
  phrasing_ops: 2
  slug: beyond-identity-tokens-api
artifact_total: 86
collections:
- collection_type: postman
  name: Beyond Identity Secure Access Applications API
  slug: postman-beyond-identity-applications-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Authenticator Configurations API
  slug: postman-beyond-identity-authenticator-configurations-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Credential Binding Jobs API
  slug: postman-beyond-identity-credential-binding-jobs-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Credentials API
  slug: postman-beyond-identity-credentials-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Groups API
  slug: postman-beyond-identity-groups-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Identities API
  slug: postman-beyond-identity-identities-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Identity Provider API
  slug: postman-beyond-identity-identity-provider-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Launch Mechanisms API
  slug: postman-beyond-identity-launch-mechanisms-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Realms API
  slug: postman-beyond-identity-realms-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Resource Servers API
  slug: postman-beyond-identity-resource-servers-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Roles API
  slug: postman-beyond-identity-roles-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications SCIM API
  slug: postman-beyond-identity-scim-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications SSO Configs API
  slug: postman-beyond-identity-sso-configs-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Tenants API
  slug: postman-beyond-identity-tenants-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Themes API
  slug: postman-beyond-identity-themes-api
- collection_type: postman
  name: Beyond Identity Secure Access Applications Tokens API
  slug: postman-beyond-identity-tokens-api
- collection_type: open
  name: Beyond Identity Secure Access Applications API
  slug: open-beyond-identity-applications-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Authenticator Configurations API
  slug: open-beyond-identity-authenticator-configurations-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Credential Binding Jobs API
  slug: open-beyond-identity-credential-binding-jobs-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Credentials API
  slug: open-beyond-identity-credentials-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Groups API
  slug: open-beyond-identity-groups-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Identities API
  slug: open-beyond-identity-identities-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Identity Provider API
  slug: open-beyond-identity-identity-provider-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Launch Mechanisms API
  slug: open-beyond-identity-launch-mechanisms-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Realms API
  slug: open-beyond-identity-realms-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Resource Servers API
  slug: open-beyond-identity-resource-servers-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Roles API
  slug: open-beyond-identity-roles-api
- collection_type: open
  name: Beyond Identity Secure Access Applications SCIM API
  slug: open-beyond-identity-scim-api
- collection_type: open
  name: Beyond Identity Secure Access Applications SSO Configs API
  slug: open-beyond-identity-sso-configs-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Tenants API
  slug: open-beyond-identity-tenants-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Themes API
  slug: open-beyond-identity-themes-api
- collection_type: open
  name: Beyond Identity Secure Access Applications Tokens API
  slug: open-beyond-identity-tokens-api
common:
- group: other
  href: https://artifacts.apis.io/beyond-identity/capabilities/beyond-identity-capability-edges.yml
  title: Beyond Identity Business Capability Map
  type: CapabilityMap
  url: capabilities/beyond-identity-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/beyond-identity/overview
- group: agent
  href: https://artifacts.apis.io/beyond-identity/agentic-access/beyond-identity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beyond-identity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beyond-identity/security/beyond-identity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/beyond-identity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/beyond-identity/security/beyond-identity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyond-identity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beyond-identity/authentication/beyond-identity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beyond-identity-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.beyondidentity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.beyondidentity.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gobeyondidentity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beyond-identity-inc
- group: other
  title: ''
  type: X
  url: https://twitter.com/beyondidentity
- group: company
  title: ''
  type: Blog
  url: https://www.beyondidentity.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.beyondidentity.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.beyondidentity.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.beyondidentity.com/docs/release-notes/release-notes-changelog
- group: operate
  title: ''
  type: Support
  url: https://support.beyondidentity.com/
- group: commercial
  href: https://artifacts.apis.io/beyond-identity/plans/beyond-identity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beyond-identity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beyond-identity/rate-limits/beyond-identity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beyond-identity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beyond-identity/finops/beyond-identity-finops.yml
  title: ''
  type: FinOps
  url: finops/beyond-identity-finops.yml
- group: design
  href: https://artifacts.apis.io/beyond-identity/vocabulary/beyond-identity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beyond-identity-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/beyond-identity/json-ld/beyond-identity-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/beyond-identity-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gobeyondidentity/bi-mcp
created: '2026-06-12'
description: Beyond Identity is a zero-trust passwordless authentication platform that eliminates passwords by binding credentials to physical devices using platform authenticators and cryptographic passkeys. The platform provides REST APIs for managing tenants, realms, identities, and device-bound credentials across workforce and customer identity use cases. Beyond Identity supports continuous risk assessment with device security signals, policy enforcement, and just-in-time access controls. The platform integrates with SCIM, OIDC, and OAuth 2.0 standards and offers multi-region deployment including US, EU, and FedRAMP environments.
examples:
- key_count: 5
  name: Beyond Identity Create Identity Example
  slug: beyond-identity-create-identity-example
- key_count: 5
  name: Beyond Identity Credential Binding Job Example
  slug: beyond-identity-credential-binding-job-example
finops:
- has_sources: true
  method: derived
  name: Beyond Identity Finops
  primary_unit: ''
  service_category: ''
  slug: beyond-identity-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beyond-identity.png
json_schemas:
- name: Application
  property_count: 8
  slug: beyond-identity-application
- name: Authenticator Configuration
  property_count: 5
  slug: beyond-identity-authenticator-config
- name: CredentialBindingJob
  property_count: 14
  slug: beyond-identity-credential-binding-job
- name: Credential
  property_count: 9
  slug: beyond-identity-credential
- name: FlowTypeConfig
  property_count: 6
  slug: beyond-identity-flow-type-config
- name: IdentityProviderListResponse
  property_count: 3
  slug: beyond-identity-identity-provider-list-response
- name: IdentityProviderProtocolConfigResponse
  property_count: 0
  slug: beyond-identity-identity-provider-protocol-config-response
- name: IdentityProviderProtocolConfig
  property_count: 0
  slug: beyond-identity-identity-provider-protocol-config
- name: IdentityProviderResponse
  property_count: 5
  slug: beyond-identity-identity-provider-response
- name: IdentityProviderUpdate
  property_count: 1
  slug: beyond-identity-identity-provider-update
- name: Identity
  property_count: 9
  slug: beyond-identity-identity
- name: List Applications Response
  property_count: 3
  slug: beyond-identity-list-applications-response
- name: List Authenticator Configurations Response
  property_count: 3
  slug: beyond-identity-list-authenticator-configs-response
- name: List Credential Binding Jobs Response
  property_count: 3
  slug: beyond-identity-list-credential-binding-jobs-response
- name: List Realms Response
  property_count: 3
  slug: beyond-identity-list-realms-response
- name: List Resource Servers Response
  property_count: 3
  slug: beyond-identity-list-resource-servers-response
- name: Realm
  property_count: 6
  slug: beyond-identity-realm
- name: Resource Server
  property_count: 7
  slug: beyond-identity-resource-server
- name: Group
  property_count: 4
  slug: beyond-identity-scimgroup
- name: ResourceType
  property_count: 7
  slug: beyond-identity-scimresource-type
- name: Schema
  property_count: 4
  slug: beyond-identity-scimschema
- name: ServiceProviderConfig
  property_count: 9
  slug: beyond-identity-scimservice-provider-config
- name: User
  property_count: 10
  slug: beyond-identity-scimuser
- name: Tenant
  property_count: 4
  slug: beyond-identity-tenant
- name: Theme
  property_count: 11
  slug: beyond-identity-theme
- name: UpdatePlatformFlowTypeConfig
  property_count: 8
  slug: beyond-identity-update-platform-flow-type-config
jsonld:
- class_count: 13
  name: Beyond Identity Context
  property_count: 24
  slug: beyond-identity-context
layout: provider
modified: '2026-09-16'
name: Beyond Identity
nav: Providers
network: true
overview: 'Beyond Identity publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Applications API, Authenticator Configurations API, Credential Binding Jobs API, and 14 more. Tagged areas include Authentication, Passwordless, Zero Trust, Identity, and Passkeys.


  The Beyond Identity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Beyond Identity''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, support, and 16 more developer resources.'
plans:
- name: Beyond Identity Plans Pricing
  plan_count: 3
  slug: beyond-identity-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Beyond Identity Rate Limits
  slug: beyond-identity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Beyond Identity — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: beyond-identity-jsonschema-spectral-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.55
  coverage:
    artifact_dirs: 28
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 23.5
    contract_quality: 85.6
    developer_ergonomics: 35.3
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/beyond-identity/beyond-identity-2026-06-20T173212.png
security:
- kind: authentication
  name: Beyond Identity Authentication
  slug: beyond-identity-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Beyond Identity Domain Security
  slug: beyond-identity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Beyond Identity Trust Center
  slug: beyond-identity-trust-center
  summary_line: SOC 2
slug: beyond-identity
tags:
- Authentication
- Passwordless
- Zero Trust
- Identity
- Passkeys
- MFA
- Device Security
- OAuth
- OpenID Connect
- SCIM
- Identity Federation
website: https://www.beyondidentity.com/
---
