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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 173
  human_in_the_loop: 3
  name: Keycloak Agentic Access
  operation_count: 337
  slug: keycloak-agentic-access
  summary_line: 337 operations · 173 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL_template: https://{host}/admin/realms
  baseurl_source: spec_template
  description: Manage OAuth/OIDC clients within a realm
  name: Keycloak Clients API
  phrasing_intents:
  - id: getAdminRealmsByRealmClients
    intent: List clients in a realm
    question: Which OAuth clients are registered in my Keycloak realm?
  - id: postAdminRealmsByRealmClients
    intent: Create a client in a realm
    question: How do I register a new OAuth client in a realm?
  - id: getAdminRealmsByRealmClientsByClientUuid
    intent: Get a client's representation
    question: What settings does a particular client have in my realm?
  - id: putAdminRealmsByRealmClientsByClientUuid
    intent: Update a client
    question: How do I change a client's redirect URIs or secret?
  - id: deleteAdminRealmsByRealmClientsByClientUuid
    intent: Delete a client
    question: How do I remove an OAuth client from a realm?
  - id: getAdminRealmsByRealmClientsByClientUuidClientSecret
    intent: Get a client's secret
    question: Where do I find the current client secret for a client?
  - id: postAdminRealmsByRealmClientsByClientUuidClientSecret
    intent: Rotate a client's secret
    question: How do I rotate a client's secret?
  - id: getAdminRealmsByRealmClientsByClientUuidClientSecretRotated
    intent: Get the rotated client secret
    question: What is the rotated secret of a client?
  phrasing_ops: 35
  slug: keycloak-clients-api
- baseURL_template: https://{host}/admin/realms
  baseurl_source: spec_template
  description: Manage user groups within a realm
  name: Keycloak Groups API
  phrasing_intents:
  - id: getAdminRealmsByRealmGroups
    intent: List a realm's group hierarchy
    question: What groups exist in my Keycloak realm?
  - id: postAdminRealmsByRealmGroups
    intent: Create a top-level realm group
    question: How do I create a new top-level group in a realm?
  - id: getAdminRealmsByRealmGroupsCount
    intent: Count the groups in a realm
    question: How many groups are in my realm?
  - id: getAdminRealmsByRealmGroupsByGroupId
    intent: Get a group by ID
    question: What are the details of one group?
  - id: putAdminRealmsByRealmGroupsByGroupId
    intent: Update a group
    question: How do I rename an existing group?
  - id: deleteAdminRealmsByRealmGroupsByGroupId
    intent: Delete a group
    question: How do I delete a group?
  - id: getAdminRealmsByRealmGroupsByGroupIdChildren
    intent: List a group's subgroups
    question: Which groups are subgroups of a given group?
  - id: postAdminRealmsByRealmGroupsByGroupIdChildren
    intent: Add a subgroup to a group
    question: How do I add a subgroup under an existing group?
  phrasing_ops: 11
  slug: keycloak-groups-api
- baseURL_template: https://{host}/admin/realms
  baseurl_source: spec_template
  description: Manage identity providers for federated authentication
  name: Keycloak Identity Providers API
  phrasing_intents:
  - id: postAdminRealmsByRealmIdentityProviderImportConfig
    intent: Import an identity provider from JSON
    question: How do I import an identity provider configuration from a JSON file?
  - id: getAdminRealmsByRealmIdentityProviderInstances
    intent: List identity providers in a realm
    question: Which identity providers are configured in my realm?
  - id: postAdminRealmsByRealmIdentityProviderInstances
    intent: Create an identity provider
    question: How do I add a new identity provider to a realm?
  - id: getAdminRealmsByRealmIdentityProviderInstancesByAlias
    intent: Get an identity provider
    question: What configuration does a particular identity provider have?
  - id: putAdminRealmsByRealmIdentityProviderInstancesByAlias
    intent: Update an identity provider
    question: How do I change the configuration of an existing identity provider?
  - id: deleteAdminRealmsByRealmIdentityProviderInstancesByAlias
    intent: Delete an identity provider
    question: How do I remove an identity provider from a realm?
  - id: getAdminRealmsByRealmIdentityProviderInstancesByAliasExport
    intent: Export an identity provider's public broker config
    question: How do I export the public broker configuration of an identity provider?
  - id: getAdminRealmsByRealmIdentityProviderInstancesByAliasManagementPermissions
    intent: Get an identity provider's client management permissions
    question: Are client authorization permissions enabled for an identity provider?
  phrasing_ops: 17
  slug: keycloak-identity-providers-api
- baseURL_template: https://{host}/admin/realms
  baseurl_source: spec_template
  description: Manage realm-level and client-level roles
  name: Keycloak Roles API
  phrasing_intents:
  - id: getAdminRealmsByRealmClientsByClientUuidRoles
    intent: List roles of a client
    question: What roles are defined for a particular client in my realm?
  - id: postAdminRealmsByRealmClientsByClientUuidRoles
    intent: Create a role on a client
    question: How do I add a new role to a client?
  - id: getAdminRealmsByRealmClientsByClientUuidRolesByRoleName
    intent: Get a client role
    question: What does a specific role on a client look like?
  - id: putAdminRealmsByRealmClientsByClientUuidRolesByRoleName
    intent: Update a client role
    question: How do I rename or change a role on a client?
  - id: deleteAdminRealmsByRealmClientsByClientUuidRolesByRoleName
    intent: Delete a client role
    question: How do I remove a role from a client?
  - id: getAdminRealmsByRealmClientsByClientUuidRolesByRoleNameComposites
    intent: List roles a client role inherits
    question: Which roles does a client role inherit?
  - id: postAdminRealmsByRealmClientsByClientUuidRolesByRoleNameComposites
    intent: Add roles to a client role's composites
    question: How do I make a client role inherit other roles?
  - id: deleteAdminRealmsByRealmClientsByClientUuidRolesByRoleNameComposites
    intent: Remove roles from a client role's composites
    question: How do I stop a client role from inheriting certain roles?
  phrasing_ops: 28
  slug: keycloak-roles-api
- baseURL_template: https://{host}/admin/realms
  baseurl_source: spec_template
  description: Manage users within a realm
  name: Keycloak Users API
  phrasing_intents:
  - id: getAdminRealmsByRealmUsers
    intent: List users in a realm
    question: How do I list all users in a Keycloak realm?
  - id: postAdminRealmsByRealmUsers
    intent: Create a user in a realm
    question: How do I create a new user in a realm?
  - id: getAdminRealmsByRealmUsersCount
    intent: Count users in a realm
    question: How many users are in a realm?
  - id: getAdminRealmsByRealmUsersProfile
    intent: Get the user profile configuration
    question: What attributes are included in the user profile?
  - id: putAdminRealmsByRealmUsersProfile
    intent: Set the user profile configuration
    question: How do I change which attributes are on the user profile?
  - id: getAdminRealmsByRealmUsersProfileMetadata
    intent: Get user profile metadata
    question: What does the user profile metadata contain?
  - id: getAdminRealmsByRealmUsersByUserId
    intent: Get a user's profile
    question: How do I read one user's profile?
  - id: putAdminRealmsByRealmUsersByUserId
    intent: Update a user's profile
    question: How do I update a user's email or name?
  phrasing_ops: 34
  slug: keycloak-users-api
- description: The Admin API from Keycloak — 22 operation(s) for admin.
  name: Keycloak Admin API
  phrasing_intents:
  - id: getAdminRealmsByRealmClientsByClientUuidAuthzResourceServer
    intent: Get a client's authorization resource server
    question: How do I see the authorization resource server settings for a client?
  - id: putAdminRealmsByRealmClientsByClientUuidAuthzResourceServer
    intent: Replace a client's authorization resource server
    question: How do I change the authorization resource server settings for a client?
  - id: postAdminRealmsByRealmClientsByClientUuidAuthzResourceServerImport
    intent: Import a client's authorization resource server from a file
    question: How do I import authorization resource server settings into a client?
  - id: getAdminRealmsByRealmClientsByClientUuidAuthzResourceServerPermission
    intent: List a client's authorization permissions
    question: Which permissions are defined on a client's authorization resource server?
  - id: postAdminRealmsByRealmClientsByClientUuidAuthzResourceServerPermission
    intent: Create an authorization permission for a client
    question: How do I create a new permission on a client's authorization resource server?
  - id: postAdminRealmsByRealmClientsByClientUuidAuthzResourceServerPermissionEvaluate
    intent: Evaluate permissions for a user on a client
    question: Can I test what permissions a user would get on a client?
  - id: getAdminRealmsByRealmClientsByClientUuidAuthzResourceServerPermissionProviders
    intent: List providers of a client's authorization permissions
    question: Which permission providers are configured on a client's resource server?
  - id: getAdminRealmsByRealmClientsByClientUuidAuthzResourceServerPermissionSearch
    intent: Search a client's authorization permissions
    question: How do I search a client's authorization permissions by name?
  phrasing_ops: 31
  slug: keycloak-admin-api
- description: The Attack Detection API from Keycloak — 2 operation(s) for attack detection.
  name: Keycloak Attack Detection API
  phrasing_intents:
  - id: deleteAdminRealmsByRealmAttackDetectionBruteForceUsers
    intent: Clear login failure counts for all users
    question: How do I clear the brute-force login failure counts for every user in a realm?
  - id: getAdminRealmsByRealmAttackDetectionBruteForceUsersByUserId
    intent: Check a user's brute-force status
    question: Is a particular username currently blocked by brute-force protection?
  - id: deleteAdminRealmsByRealmAttackDetectionBruteForceUsersByUserId
    intent: Clear login failures for one user
    question: How do I release a single user from temporary lockout by clearing their login failures?
  phrasing_ops: 3
  slug: keycloak-attack-detection-api
- description: The Authentication Management API from Keycloak — 28 operation(s) for authentication management.
  name: Keycloak Authentication Management API
  phrasing_intents:
  - id: getAdminRealmsByRealmAuthenticationAuthenticatorProviders
    intent: List the authenticator providers available
    question: Which authenticator providers can I attach to a flow?
  - id: getAdminRealmsByRealmAuthenticationClientAuthenticatorProviders
    intent: List client authenticator providers
    question: Which client authenticator providers are available?
  - id: postAdminRealmsByRealmAuthenticationConfig
    intent: Create an authenticator configuration
    question: How do I create a new configuration for an authenticator provider?
  - id: getAdminRealmsByRealmAuthenticationConfigDescriptionByProviderId
    intent: Get an authenticator provider's config description
    question: What fields does a given authenticator provider expect in its configuration?
  - id: getAdminRealmsByRealmAuthenticationConfigById
    intent: Get an authenticator configuration
    question: How do I read one authenticator configuration by its ID?
  - id: putAdminRealmsByRealmAuthenticationConfigById
    intent: Update an authenticator configuration
    question: How do I change the settings of an existing authenticator configuration?
  - id: deleteAdminRealmsByRealmAuthenticationConfigById
    intent: Delete an authenticator configuration
    question: How do I remove an authenticator configuration?
  - id: postAdminRealmsByRealmAuthenticationExecutions
    intent: Add an authentication execution to a flow
    question: How do I add a step to an authentication flow?
  phrasing_ops: 39
  slug: keycloak-authentication-management-api
- description: The Client Attribute Certificate API from Keycloak — 7 operation(s) for client attribute certificate.
  name: Keycloak Client Attribute Certificate API
  phrasing_intents:
  - id: getAdminRealmsByRealmClientsByClientUuidCertificatesByAttr
    intent: Get a client certificate
    question: How do I fetch the public certificate stored for a client?
  - id: postAdminRealmsByRealmClientsByClientUuidCertificatesByAttrDownload
    intent: Download a client keystore with its certificate
    question: How do I download a keystore containing a client's public certificate?
  - id: postAdminRealmsByRealmClientsByClientUuidCertificatesByAttrGenerate
    intent: Generate a new client certificate and key pair
    question: How do I generate a fresh key pair and certificate for a client?
  - id: postAdminRealmsByRealmClientsByClientUuidCertificatesByAttrGenerateAndDownload
    intent: Generate and download a client private key
    question: How do I generate a new key pair and download the private key file?
  - id: postAdminRealmsByRealmClientsByClientUuidCertificatesByAttrUpload
    intent: Upload a client certificate without the private key
    question: How do I upload only the public certificate of a client?
  - id: postAdminRealmsByRealmClientsByClientUuidCertificatesByAttrUploadCertificate
    intent: Upload a client certificate (no private key)
    question: Can I upload just a client's certificate and not its private key?
  - id: postAdminRealmsByRealmIdentityProviderUploadCertificate
    intent: Upload an identity provider certificate
    question: How do I upload a certificate for an identity provider?
  phrasing_ops: 7
  slug: keycloak-client-attribute-certificate-api
- description: The Client Initial Access API from Keycloak — 2 operation(s) for client initial access.
  name: Keycloak Client Initial Access API
  phrasing_intents:
  - id: getAdminRealmsByRealmClientsInitialAccess
    intent: List initial access tokens
    question: Which initial access tokens exist for a client?
  - id: postAdminRealmsByRealmClientsInitialAccess
    intent: Create an initial access token
    question: How do I generate an initial access token for a client?
  - id: deleteAdminRealmsByRealmClientsInitialAccessById
    intent: Revoke an initial access token
    question: How do I revoke an initial access token?
  phrasing_ops: 3
  slug: keycloak-client-initial-access-api
- description: The Client Registration Policy API from Keycloak — 1 operation(s) for client registration policy.
  name: Keycloak Client Registration Policy API
  phrasing_intents:
  - id: getAdminRealmsByRealmClientRegistrationPolicyProviders
    intent: List client registration policy providers
    question: Which client registration policy providers are available in a realm?
  phrasing_ops: 1
  slug: keycloak-client-registration-policy-api
- description: The Client Role Mappings API from Keycloak — 9 operation(s) for client role mappings.
  name: Keycloak Client Role Mappings API
  phrasing_intents:
  - id: getAdminRealmsByRealmGroupsByGroupIdRoleMappingsClientsByClientId
    intent: List a group's client-level role mappings
    question: Which roles are mapped to a particular group on a client?
  - id: postAdminRealmsByRealmGroupsByGroupIdRoleMappingsClientsByClientId
    intent: Map client-level roles to a group
    question: How do I give a group roles on a client?
  - id: deleteAdminRealmsByRealmGroupsByGroupIdRoleMappingsClientsByClientId
    intent: Unmap client-level roles from a group
    question: How do I remove roles from a group on a client?
  - id: getAdminRealmsByRealmGroupsByGroupIdRoleMappingsClientsByClientIdAvailable
    intent: List roles available to a group on a client
    question: What roles can I map to a group on a client?
  - id: getAdminRealmsByRealmGroupsByGroupIdRoleMappingsClientsByClientIdComposite
    intent: List a group's effective client-level roles
    question: What roles does a group actually have on a client, including composites?
  - id: getAdminRealmsByRealmOrganizationsByOrgIdGroupsByGroupIdRoleMappingsClientsByClientId
    intent: List a group's client-level role mappings in an organization
    question: Which roles are mapped to a group in an organization on a client?
  - id: postAdminRealmsByRealmOrganizationsByOrgIdGroupsByGroupIdRoleMappingsClientsByClientId
    intent: Assign client roles to an organization group
    question: How do I give an organization group a role in a client?
  - id: deleteAdminRealmsByRealmOrganizationsByOrgIdGroupsByGroupIdRoleMappingsClientsByClientId
    intent: Remove client roles from an organization group
    question: How do I revoke a client role from an organization group?
  phrasing_ops: 15
  slug: keycloak-client-role-mappings-api
- description: The Client Scopes API from Keycloak — 4 operation(s) for client scopes.
  name: Keycloak Client Scopes API
  phrasing_intents:
  - id: getAdminRealmsByRealmClientScopes
    intent: List realm client scopes
    question: Which client scopes are defined in my realm?
  - id: postAdminRealmsByRealmClientScopes
    intent: Create a realm client scope
    question: How do I define a new client scope in a realm?
  - id: getAdminRealmsByRealmClientScopesByClientScopeId
    intent: Get a realm client scope
    question: What protocol and mappers does a realm client scope have?
  - id: putAdminRealmsByRealmClientScopesByClientScopeId
    intent: Update a realm client scope
    question: Can I change the protocol mappers on a realm client scope?
  - id: deleteAdminRealmsByRealmClientScopesByClientScopeId
    intent: Delete a realm client scope
    question: Can I remove a client scope from a realm?
  - id: getAdminRealmsByRealmClientTemplates
    intent: List client templates
    question: Which client templates are available for clients?
  - id: postAdminRealmsByRealmClientTemplates
    intent: Create a client template
    question: How do I define a reusable client template?
  - id: getAdminRealmsByRealmClientTemplatesByClientScopeId
    intent: Get a client template
    question: What attributes and mappers does a client template have?
  phrasing_ops: 10
  slug: keycloak-client-scopes-api
- description: The Component API from Keycloak — 3 operation(s) for component.
  name: Keycloak Component API
  phrasing_intents:
  - id: getAdminRealmsByRealmComponents
    intent: List components in a realm
    question: What components are configured in my realm?
  - id: postAdminRealmsByRealmComponents
    intent: Create a realm component
    question: How do I add a new component to a realm?
  - id: getAdminRealmsByRealmComponentsById
    intent: Get a realm component
    question: What type and config does a realm component have?
  - id: putAdminRealmsByRealmComponentsById
    intent: Replace a realm component
    question: How do I overwrite a realm component's configuration?
  - id: deleteAdminRealmsByRealmComponentsById
    intent: Delete a realm component
    question: How do I remove a component from a realm?
  - id: getAdminRealmsByRealmComponentsByIdSubComponentTypes
    intent: List sub-component types for a component
    question: Which sub-components can be configured on a given component?
  phrasing_ops: 6
  slug: keycloak-component-api
- description: The Key API from Keycloak — 1 operation(s) for key.
  name: Keycloak Key API
  phrasing_intents:
  - id: getAdminRealmsByRealmKeys
    intent: Get a realm's public keys
    question: Where can I get the public keys a realm uses to sign tokens?
  phrasing_ops: 1
  slug: keycloak-key-api
- description: The Organizations API from Keycloak — 24 operation(s) for organizations.
  name: Keycloak Organizations API
  phrasing_intents:
  - id: getAdminRealmsByRealmOrganizations
    intent: List organizations in a realm
    question: Which organizations exist in my Keycloak realm?
  - id: postAdminRealmsByRealmOrganizations
    intent: Create an organization
    question: How do I create a new organization for my realm?
  - id: getAdminRealmsByRealmOrganizationsCount
    intent: Count organizations in a realm
    question: How many organizations are in my realm?
  - id: getAdminRealmsByRealmOrganizationsMembersByMemberIdOrganizations
    intent: List organizations a user belongs to
    question: Which organizations is a given user a member of?
  - id: getAdminRealmsByRealmOrganizationsByOrgId
    intent: Get an organization
    question: What are the details of one organization?
  - id: putAdminRealmsByRealmOrganizationsByOrgId
    intent: Update an organization
    question: How do I rename or disable an existing organization?
  - id: deleteAdminRealmsByRealmOrganizationsByOrgId
    intent: Delete an organization
    question: How do I delete an organization from my realm?
  - id: getAdminRealmsByRealmOrganizationsByOrgIdGroups
    intent: List an organization's groups
    question: What groups are defined in an organization?
  phrasing_ops: 38
  slug: keycloak-organizations-api
- description: The Protocol Mappers API from Keycloak — 12 operation(s) for protocol mappers.
  name: Keycloak Protocol Mappers API
  phrasing_intents:
  - id: postAdminRealmsByRealmClientScopesByClientScopeIdProtocolMappersAddModels
    intent: Create several mappers on a client scope
    question: How do I bulk-add protocol mappers to a client scope?
  - id: getAdminRealmsByRealmClientScopesByClientScopeIdProtocolMappersModels
    intent: List mappers on a client scope
    question: What protocol mappers are attached to a client scope?
  - id: postAdminRealmsByRealmClientScopesByClientScopeIdProtocolMappersModels
    intent: Create a mapper on a client scope
    question: How do I add a single protocol mapper to a client scope?
  - id: getAdminRealmsByRealmClientScopesByClientScopeIdProtocolMappersModelsById
    intent: Get a mapper on a client scope
    question: How do I read one protocol mapper from a client scope?
  - id: putAdminRealmsByRealmClientScopesByClientScopeIdProtocolMappersModelsById
    intent: Update a mapper on a client scope
    question: How do I change the config of a mapper on a client scope?
  - id: deleteAdminRealmsByRealmClientScopesByClientScopeIdProtocolMappersModelsById
    intent: Delete a mapper from a client scope
    question: How do I remove a protocol mapper from a client scope?
  - id: getAdminRealmsByRealmClientScopesByClientScopeIdProtocolMappersProtocolByProtocol
    intent: List a client scope's protocol mappers
    question: Which protocol mappers are configured on a client scope?
  - id: postAdminRealmsByRealmClientTemplatesByClientScopeIdProtocolMappersAddModels
    intent: Create several mappers on a client template
    question: How do I bulk-add protocol mappers to a client template?
  phrasing_ops: 21
  slug: keycloak-protocol-mappers-api
- description: The Realms Admin API from Keycloak — 28 operation(s) for realms admin.
  name: Keycloak Realms Admin API
  phrasing_intents:
  - id: getAdminRealms
    intent: List accessible realms
    question: Which Keycloak realms can I administer?
  - id: postAdminRealms
    intent: Import a realm
    question: How do I import a realm from a full representation?
  - id: getAdminRealmsByRealm
    intent: Get a realm's top-level representation
    question: What top-level settings does a realm have?
  - id: putAdminRealmsByRealm
    intent: Update a realm's top-level settings
    question: How do I change a realm's session timeouts or password policy?
  - id: deleteAdminRealmsByRealm
    intent: Delete a realm
    question: How do I delete a realm?
  - id: getAdminRealmsByRealmAdminEvents
    intent: List a realm's admin events
    question: Who changed what in my realm recently?
  - id: deleteAdminRealmsByRealmAdminEvents
    intent: Clear a realm's admin events
    question: How do I clear all admin events from a realm?
  - id: postAdminRealmsByRealmClientDescriptionConverter
    intent: Convert client descriptions for a realm
    question: How do I convert client descriptions into a format a realm can import?
  phrasing_ops: 45
  slug: keycloak-realms-admin-api
- description: The Role Mapper API from Keycloak — 12 operation(s) for role mapper.
  name: Keycloak Role Mapper API
  phrasing_intents:
  - id: getAdminRealmsByRealmGroupsByGroupIdRoleMappings
    intent: List a group's role mappings
    question: Which roles are mapped to a particular group?
  - id: getAdminRealmsByRealmGroupsByGroupIdRoleMappingsRealm
    intent: Get realm roles for a group
    question: Which roles are assigned to a group in my realm?
  - id: postAdminRealmsByRealmGroupsByGroupIdRoleMappingsRealm
    intent: Add realm roles to a group
    question: How do I give a group a realm role?
  - id: deleteAdminRealmsByRealmGroupsByGroupIdRoleMappingsRealm
    intent: Remove realm roles from a group
    question: How do I take a realm role away from a group?
  - id: getAdminRealmsByRealmGroupsByGroupIdRoleMappingsRealmAvailable
    intent: List realm roles available to a group
    question: Which realm roles can I map to a group?
  - id: getAdminRealmsByRealmGroupsByGroupIdRoleMappingsRealmComposite
    intent: Get effective realm roles for a group
    question: Taking a group's composite roles into account, what roles does it have?
  - id: getAdminRealmsByRealmOrganizationsByOrgIdGroupsByGroupIdRoleMappings
    intent: Get all role mappings for a group
    question: What roles are mapped on a group across realms and client scopes?
  - id: getAdminRealmsByRealmOrganizationsByOrgIdGroupsByGroupIdRoleMappingsRealm
    intent: Get realm roles for a group
    question: Which realm roles are assigned to a group in an organization?
  phrasing_ops: 18
  slug: keycloak-role-mapper-api
- description: The Roles (by ID) API from Keycloak — 5 operation(s) for roles (by id).
  name: Keycloak Roles (by ID) API
  phrasing_intents:
  - id: getAdminRealmsByRealmRolesByIdByRoleId
    intent: Get a role's representation
    question: What does a specific role in my realm look like?
  - id: putAdminRealmsByRealmRolesByIdByRoleId
    intent: Update a role's attributes
    question: How do I rename a role or change its description?
  - id: deleteAdminRealmsByRealmRolesByIdByRoleId
    intent: Delete a role
    question: How do I remove a role I no longer need?
  - id: getAdminRealmsByRealmRolesByIdByRoleIdComposites
    intent: List a role's child roles
    question: Which roles are children of a given role?
  - id: postAdminRealmsByRealmRolesByIdByRoleIdComposites
    intent: Make a role a composite role
    question: How do I make a role a composite role?
  - id: deleteAdminRealmsByRealmRolesByIdByRoleIdComposites
    intent: Remove child roles from a composite
    question: How do I take child roles out of a composite role?
  - id: getAdminRealmsByRealmRolesByIdByRoleIdCompositesClientsByClientUuid
    intent: List client-level roles in a composite
    question: Which client-level roles are in a composite role?
  - id: getAdminRealmsByRealmRolesByIdByRoleIdCompositesRealm
    intent: List realm-level roles in a composite
    question: Which realm-level roles are in a composite role?
  phrasing_ops: 10
  slug: keycloak-roles-by-id-api
- description: The Scope Mappings API from Keycloak — 21 operation(s) for scope mappings.
  name: Keycloak Scope Mappings API
  phrasing_intents:
  - id: getAdminRealmsByRealmClientScopesByClientScopeIdScopeMappings
    intent: List a client scope's scope mappings
    question: Which roles and scopes are mapped to a client scope?
  - id: getAdminRealmsByRealmClientScopesByClientScopeIdScopeMappingsClientsByClient
    intent: List a client's mapped roles for a client scope
    question: Which roles are mapped to a client through a client scope?
  - id: postAdminRealmsByRealmClientScopesByClientScopeIdScopeMappingsClientsByClient
    intent: Add client-level roles to a client scope
    question: How do I add roles to a client scope for a client?
  - id: deleteAdminRealmsByRealmClientScopesByClientScopeIdScopeMappingsClientsByClient
    intent: Remove client-level roles from a client scope
    question: How do I remove roles from a client scope for a client?
  - id: getAdminRealmsByRealmClientScopesByClientScopeIdScopeMappingsClientsByClientAvailable
    intent: List roles available to a client on a client scope
    question: Which roles can I attach to a client through a client scope?
  - id: getAdminRealmsByRealmClientScopesByClientScopeIdScopeMappingsClientsByClientComposite
    intent: Get effective roles a client gets from a client scope
    question: What roles does a client actually get from a client scope, including composites?
  - id: getAdminRealmsByRealmClientScopesByClientScopeIdScopeMappingsRealm
    intent: List realm-level roles on a client scope
    question: Which realm roles are mapped to a client scope?
  - id: postAdminRealmsByRealmClientScopesByClientScopeIdScopeMappingsRealm
    intent: Add realm roles to a client scope
    question: How do I let a client scope include realm-level roles in its scope mappings?
  phrasing_ops: 33
  slug: keycloak-scope-mappings-api
- description: The Workflows API from Keycloak — 6 operation(s) for workflows.
  name: Keycloak Workflows API
  phrasing_intents:
  - id: getAdminRealmsByRealmWorkflows
    intent: List scheduled workflows in a realm
    question: Which workflows are scheduled in my realm?
  - id: postAdminRealmsByRealmWorkflows
    intent: Create a scheduled workflow
    question: How do I schedule a new workflow in a realm?
  - id: postAdminRealmsByRealmWorkflowsMigrate
    intent: Migrate scheduled resources between workflow steps
    question: How do I move scheduled resources from one workflow step to another?
  - id: getAdminRealmsByRealmWorkflowsScheduledByResourceId
    intent: List workflows scheduled for a resource
    question: Which workflows are scheduled for a particular user or client?
  - id: getAdminRealmsByRealmWorkflowsById
    intent: Get a scheduled workflow
    question: What is the schedule and steps of a specific workflow?
  - id: putAdminRealmsByRealmWorkflowsById
    intent: Update a scheduled workflow
    question: How do I change the schedule of an existing workflow?
  - id: deleteAdminRealmsByRealmWorkflowsById
    intent: Delete a scheduled workflow
    question: How do I remove a workflow I no longer need?
  - id: postAdminRealmsByRealmWorkflowsByIdActivateByTypeByResourceId
    intent: Activate a workflow for a resource
    question: How do I kick off a workflow for a user or client?
  phrasing_ops: 9
  slug: keycloak-workflows-api
- description: The Clients (v2) API from Keycloak, for clients (v2).
  name: Keycloak Clients (v2) API
  slug: keycloak-clients-v2-api
- baseURL_template: https://{host}/admin/realms
  baseurl_source: spec_template
  description: Manage Keycloak realms
  name: Keycloak Realms API
  phrasing_intents:
  - id: getRealms
    intent: List all realms
    question: Which Keycloak realms exist in my deployment?
  - id: getRealm
    intent: Get a realm's configuration
    question: What are the settings of one specific realm?
  - id: updateRealm
    intent: Update a realm's settings
    question: How do I disable registration on a realm?
  - id: deleteRealm
    intent: Delete a realm and its data
    question: Can I permanently delete a realm and everything in it?
  phrasing_ops: 4
  slug: keycloak-realms-api
arazzos:
- description: Resolve a user and a group by name, add the membership, and verify it landed.
  name: Keycloak Assign a User to a Group
  slug: keycloak-assign-user-to-group-workflow
- description: Resolve a group by name, read its roles and roster, and spot-check the effective roles of a member.
  name: Keycloak Audit Group Membership
  slug: keycloak-audit-group-membership-workflow
- description: Resolve a user by username and assemble their profile, realm role mappings, and group membership.
  name: Keycloak Audit a User's Effective Access
  slug: keycloak-audit-user-access-workflow
- description: Snapshot a client registration, disable it, and optionally delete it after a soak period.
  name: Keycloak Decommission a Client
  slug: keycloak-decommission-client-workflow
- description: Upsert an OIDC or SAML identity provider by alias and verify the stored configuration.
  name: Keycloak Federate an Identity Provider
  slug: keycloak-federate-identity-provider-workflow
- description: Capture a realm's current settings, apply brute force protection and session hardening, and verify the result.
  name: Keycloak Apply a Realm Security Baseline
  slug: keycloak-harden-realm-workflow
- description: Discover available realms and assemble a full read-only inventory of one realm's clients, roles, groups, and identity providers.
  name: Keycloak Inventory a Realm
  slug: keycloak-inventory-realm-workflow
- description: Disable a user, strip realm role mappings and group membership, and optionally delete the account.
  name: Keycloak Offboard a User
  slug: keycloak-offboard-user-workflow
- description: Provision a realm user, set an initial password, and grant a realm-level role.
  name: Keycloak Onboard a User
  slug: keycloak-onboard-user-workflow
- description: Create a top-level group, resolve its id, nest a child group beneath it, and read back the hierarchy.
  name: Keycloak Provision a Group Hierarchy
  slug: keycloak-provision-group-hierarchy-workflow
- description: Register an OpenID Connect client in a realm, resolve its internal UUID, and retrieve its generated secret.
  name: Keycloak Register a Confidential OIDC Client
  slug: keycloak-register-oidc-client-workflow
- description: Resolve a client by clientId, capture the outgoing secret, regenerate it, and verify the new value.
  name: Keycloak Rotate a Client Secret
  slug: keycloak-rotate-client-secret-workflow
- description: Create a realm-level role if it is missing, update it if it already exists, then read it back.
  name: Keycloak Upsert a Realm Role
  slug: keycloak-upsert-realm-role-workflow
artifact_total: 61
collections:
- collection_type: open
  name: Keycloak Admin REST API
  slug: open-keycloak-admin-rest-api
- collection_type: open
  name: Keycloak Admin REST Clients API
  slug: open-keycloak-clients-api
- collection_type: open
  name: Keycloak Admin REST Clients Groups API
  slug: open-keycloak-groups-api
- collection_type: open
  name: Keycloak Admin REST Clients Identity Providers API
  slug: open-keycloak-identity-providers-api
- collection_type: open
  name: Keycloak Admin REST Clients Realms API
  slug: open-keycloak-realms-api
- collection_type: open
  name: Keycloak Admin REST Clients Roles API
  slug: open-keycloak-roles-api
- collection_type: open
  name: Keycloak Admin REST Clients Users API
  slug: open-keycloak-users-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.keycloak.org/2017/03/how-to-setup-ms-ad-fs-30-as-brokered
- group: design
  href: https://artifacts.apis.io/keycloak/rules/keycloak-rules.yml
  title: ''
  type: Spectral
  url: rules/keycloak-rules.yml
- group: design
  href: https://artifacts.apis.io/keycloak/rules/keycloak-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/keycloak-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/keycloak/json-ld/keycloak-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keycloak-context.jsonld
- group: design
  href: https://artifacts.apis.io/keycloak/vocabulary/keycloak-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keycloak-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/keycloak/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.keycloak.org/docs/latest/upgrading/
- group: other
  href: https://artifacts.apis.io/keycloak/hosts/keycloak-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keycloak-hosts.yml
- group: build
  href: https://artifacts.apis.io/keycloak/integrations/keycloak-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/keycloak-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/keycloak/vendors/keycloak-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keycloak-vendors.yml
- group: build
  href: https://artifacts.apis.io/keycloak/packages/keycloak-packages.yml
  title: ''
  type: SDKs
  url: packages/keycloak-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.keycloak.org/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.keycloak.org/server/logging/console
- group: commercial
  href: https://artifacts.apis.io/keycloak/plans/keycloak-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keycloak-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keycloak/rate-limits/keycloak-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keycloak-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keycloak/finops/keycloak-finops.yml
  title: ''
  type: FinOps
  url: finops/keycloak-finops.yml
- group: other
  href: https://artifacts.apis.io/keycloak/capabilities/keycloak-capability-edges.yml
  title: Keycloak Business Capability Map
  type: CapabilityMap
  url: capabilities/keycloak-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/keycloak/vendor-facets/keycloak-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/keycloak-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/keycloak/mcp/keycloak-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/keycloak-mcp.yml
- group: other
  href: https://artifacts.apis.io/keycloak/overlays/keycloak-admin-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keycloak-admin-rest-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-onboard-user-workflow.yml
  title: Keycloak Onboard a User
  type: Arazzo
  url: arazzo/keycloak-onboard-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-offboard-user-workflow.yml
  title: Keycloak Offboard a User
  type: Arazzo
  url: arazzo/keycloak-offboard-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-audit-user-access-workflow.yml
  title: Keycloak Audit a User's Effective Access
  type: Arazzo
  url: arazzo/keycloak-audit-user-access-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-register-oidc-client-workflow.yml
  title: Keycloak Register a Confidential OIDC Client
  type: Arazzo
  url: arazzo/keycloak-register-oidc-client-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-rotate-client-secret-workflow.yml
  title: Keycloak Rotate a Client Secret
  type: Arazzo
  url: arazzo/keycloak-rotate-client-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-decommission-client-workflow.yml
  title: Keycloak Decommission a Client
  type: Arazzo
  url: arazzo/keycloak-decommission-client-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-upsert-realm-role-workflow.yml
  title: Keycloak Upsert a Realm Role
  type: Arazzo
  url: arazzo/keycloak-upsert-realm-role-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-provision-group-hierarchy-workflow.yml
  title: Keycloak Provision a Group Hierarchy
  type: Arazzo
  url: arazzo/keycloak-provision-group-hierarchy-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-assign-user-to-group-workflow.yml
  title: Keycloak Assign a User to a Group
  type: Arazzo
  url: arazzo/keycloak-assign-user-to-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-audit-group-membership-workflow.yml
  title: Keycloak Audit Group Membership
  type: Arazzo
  url: arazzo/keycloak-audit-group-membership-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-federate-identity-provider-workflow.yml
  title: Keycloak Federate an Identity Provider
  type: Arazzo
  url: arazzo/keycloak-federate-identity-provider-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-harden-realm-workflow.yml
  title: Keycloak Apply a Realm Security Baseline
  type: Arazzo
  url: arazzo/keycloak-harden-realm-workflow.yml
- group: design
  href: https://artifacts.apis.io/keycloak/arazzo/keycloak-inventory-realm-workflow.yml
  title: Keycloak Inventory a Realm
  type: Arazzo
  url: arazzo/keycloak-inventory-realm-workflow.yml
- group: agent
  href: https://artifacts.apis.io/keycloak/agentic-access/keycloak-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keycloak-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/keycloak/packages/keycloak-packages.yml
  title: ''
  type: Packages
  url: packages/keycloak-packages.yml
- group: agent
  href: https://artifacts.apis.io/keycloak/well-known/keycloak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keycloak-well-known.yml
- group: auth
  href: https://artifacts.apis.io/keycloak/well-known/keycloak-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keycloak-security.txt
- group: design
  href: https://artifacts.apis.io/keycloak/conformance/keycloak-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keycloak-conformance.yml
- group: design
  href: https://artifacts.apis.io/keycloak/lifecycle/keycloak-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/keycloak-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/keycloak/conventions/keycloak-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keycloak-conventions.yml
- group: operate
  href: https://artifacts.apis.io/keycloak/changelog/keycloak-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keycloak-changelog.yml
- group: build
  href: https://artifacts.apis.io/keycloak/cli/keycloak-cli.yml
  title: ''
  type: CLI
  url: cli/keycloak-cli.yml
- group: auth
  href: https://artifacts.apis.io/keycloak/security/keycloak-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keycloak-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keycloak/security/keycloak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keycloak-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keycloak/authentication/keycloak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keycloak-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.keycloak.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.keycloak.org/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keycloak/keycloak
- group: company
  title: ''
  type: Blog
  url: https://www.keycloak.org/blog
- group: operate
  title: ''
  type: Community
  url: https://www.keycloak.org/community
created: '2025-01-01'
description: Keycloak is an open source identity and access management platform that enables organizations to secure applications and services with modern authentication protocols. It offers single sign‑on, identity brokering, user federation across LDAP and Active Directory, and fine‑grained authorization using OAuth 2.0, OpenID Connect, SAML, and Kerberos. The solution is cloud‑native, extensible via custom providers, and supports multi‑realm deployments, making it suitable for enterprises, SaaS providers, and developers seeking a flexible IAM foundation.
finops:
- has_sources: false
  method: generated
  name: Keycloak Finops
  primary_unit: request
  service_category: API
  slug: keycloak-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keycloak.png
json_schemas:
- name: BaseClientRepresentation
  property_count: 11
  slug: keycloak-base-client-representation
- name: RealmRepresentation
  property_count: 55
  slug: keycloak-realm-representation
jsonld:
- class_count: 120
  name: Keycloak Context
  property_count: 521
  slug: keycloak-context
layout: provider
modified: '2026-06-20'
name: Keycloak
nav: Providers
network: true
overview: 'Keycloak publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Clients API, Groups API, Identity Providers API, and 21 more. Tagged areas include Authentication, Authorization, Identity and Access Management, OAuth, and OpenID Connect.


  The Keycloak catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Keycloak''s developer surface includes getting-started guide, sandbox, changelog, CLI, authentication, documentation, engineering blog, and 43 more developer resources.'
plans:
- name: Keycloak Plans Pricing
  plan_count: 3
  slug: keycloak-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Keycloak Rate Limits
  slug: keycloak-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Keycloak — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: keycloak-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Keycloak API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 10
  slug: keycloak-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 45.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.37
  coverage:
    artifact_dirs: 38
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 6.4
    contract_governance: 35.6
    contract_quality: 64.6
    developer_ergonomics: 59.9
    discoverability: 62.5
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 75.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/keycloak/keycloak-2026-06-20T184004.png
security:
- kind: authentication
  name: Keycloak Authentication
  slug: keycloak-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Keycloak Domain Security
  slug: keycloak-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Keycloak Vulnerability Disclosure
  slug: keycloak-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: keycloak-create-and-retrieve-realm
  slug: keycloak-create-and-retrieve-realm
  url: https://artifacts.apis.io/keycloak/skills/keycloak-create-and-retrieve-realm.md
- name: keycloak-create-and-retrieve-user
  slug: keycloak-create-and-retrieve-user
  url: https://artifacts.apis.io/keycloak/skills/keycloak-create-and-retrieve-user.md
- name: keycloak-create-client-and-retrieve-secret
  slug: keycloak-create-client-and-retrieve-secret
  url: https://artifacts.apis.io/keycloak/skills/keycloak-create-client-and-retrieve-secret.md
- name: keycloak-create-realm-role-with-composites
  slug: keycloak-create-realm-role-with-composites
  url: https://artifacts.apis.io/keycloak/skills/keycloak-create-realm-role-with-composites.md
- name: keycloak-groups-create-and-manage
  slug: keycloak-groups-create-and-manage
  url: https://artifacts.apis.io/keycloak/skills/keycloak-groups-create-and-manage.md
slug: keycloak
tags:
- Authentication
- Authorization
- Identity and Access Management
- OAuth
- OpenID Connect
- Security
- SSO
- Identity Federation
website: https://www.keycloak.org/
---
