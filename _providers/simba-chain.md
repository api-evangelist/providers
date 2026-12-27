---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The SIMBA Build dynamic API generator. When a smart contract is deployed into an application, Blocks auto-generates REST endpoints for every method and public variable of that contract — POST to invok
  name: SIMBA Blocks Platform Service (Dynamic Contract API)
  slug: simba-chain-platform-service-api
- description: A live, unauthenticated remote Model Context Protocol server published on SIMBA's own documentation host. tools/list returns four tools — searchDocumentation, getPage, askQuestion and sendFeedback — t
  name: SIMBA Blocks Documentation MCP Server
  slug: simba-chain-documentation-mcp
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Authentication API from SIMBA Chain — 9 operation(s) for authentication.
  name: SIMBA Chain Authentication API
  phrasing_intents:
  - id: get_jwks_oauth__well_known_jwks_get
    intent: Get the JWKS for token verification
    question: Where do I get the public keys to verify ID tokens?
  - id: authorize_oauth_authorize_get
    intent: Start the OAuth authorization flow
    question: How do I send a user to the login page to get an authorization code?
  - id: authorize_complete_oauth_authorize_complete_get
    intent: Complete the authorization callback
    question: What happens after the user logs in and is sent back to my redirect URI?
  - id: get_access_token_oauth_token_post
    intent: Exchange a code or refresh token for an access token
    question: How do I turn an authorization code into an access token?
  - id: get_vc_secure_session_oauth_vc_secure_session_post
    intent: Start a secure session with a verifiable credential
    question: How do I start a secure session using a verifiable credential?
  - id: validate_external_token_oauth_validate_rest_of_path__head
    intent: Validate a HEAD request against an authenticated user
    question: How do I ensure a HEAD request to a protected path is from an authenticated user?
  - id: validate_external_token_oauth_validate_rest_of_path__patch
    intent: Validate a PATCH request against an authenticated user
    question: How do I ensure a PATCH request to a protected path is from an authenticated user?
  - id: validate_external_token_oauth_validate_rest_of_path__delete
    intent: Validate an authenticated DELETE request
    question: Can I check that a DELETE request to a protected path comes from an authenticated user?
  phrasing_ops: 16
  slug: simba-chain-authentication-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Bulk Users Import Requests API from SIMBA Chain — 2 operation(s) for bulk users import requests.
  name: SIMBA Chain Bulk Users Import Requests API
  phrasing_intents:
  - id: get_bulk_users_import_requests_bulk_users_import_requests__get
    intent: List bulk user import requests
    question: Which bulk user import requests have been submitted?
  - id: create_bulk_users_import_request_bulk_users_import_requests__post
    intent: Import users from a CSV file
    question: How do I bulk import users into organisations with roles from a CSV?
  - id: get_bulk_users_import_request_bulk_users_import_requests__bulk_users_import_request_id__get
    intent: Get a bulk users import request
    question: What is the status of one bulk users import request?
  phrasing_ops: 3
  slug: simba-chain-bulk-users-import-requests-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The DeviceAppAdmin API from SIMBA Chain — 3 operation(s) for deviceappadmin.
  name: SIMBA Chain Device App Admin API
  phrasing_intents:
  - id: get_device_app_organisations__organisation_name__device_apps__device_app_name__get
    intent: Get a device app's roles
    question: Which roles are assigned to a device app?
  - id: get_device_apps_organisations__organisation_name__device_apps__get
    intent: List device apps
    question: What device apps exist in an organisation?
  - id: create_device_app_organisations__organisation_name__device_apps__post
    intent: Create a device app
    question: How do I add a new device app to an organisation?
  - id: update_device_app_roles_organisations__organisation_name__device_apps__device_app_name__roles__put
    intent: Replace a device app's roles
    question: Can I overwrite all roles on a device app?
  - id: remove_device_app_roles_organisations__organisation_name__device_apps__device_app_name__roles__delete
    intent: Remove roles from a device app
    question: Can I revoke roles from a device app?
  - id: add_device_app_roles_organisations__organisation_name__device_apps__device_app_name__roles__post
    intent: Add roles to a device app
    question: How do I grant additional roles to a device app?
  phrasing_ops: 6
  slug: simba-chain-deviceappadmin-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The DeviceAppRegistration API from SIMBA Chain — 2 operation(s) for deviceappregistration.
  name: SIMBA Chain Device App Registration API
  phrasing_intents:
  - id: create_device_app_registration_organisations__organisation_name__device_apps__app_name__registrations__post
    intent: Register a device app
    question: How do I register a new device app for my organisation?
  - id: get_device_app_registrations_organisations__organisation_name__device_apps__app_name__registrations__get
    intent: List device app registrations
    question: Which devices have registered an app in my organisation?
  - id: get_device_app_registration_organisations__organisation_name__device_apps__app_name__registrations__registration_id__get
    intent: Get a device app registration
    question: What status is a particular device app registration in?
  - id: update_device_app_registration_organisations__organisation_name__device_apps__app_name__registrations__registration_id__put
    intent: Update a device app registration
    question: Can I change the status of an existing device app registration?
  phrasing_ops: 4
  slug: simba-chain-deviceappregistration-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Domains API from SIMBA Chain — 4 operation(s) for domains.
  name: SIMBA Chain Domains API
  phrasing_intents:
  - id: get_domains_domains__get
    intent: List domains in a member service
    question: Which domains exist in my member service?
  - id: create_domain_domains__post
    intent: Create a domain
    question: How do I create a new domain for my member service?
  - id: get_domain_by_id_domains__domain_id__get
    intent: Get a domain by ID
    question: What are the details of one domain?
  - id: update_domain_domains__domain_id__put
    intent: Update a domain
    question: How do I rename an existing domain?
  - id: add_domain_organisation_domains__domain_name__organisations__post
    intent: Add an organisation to a domain
    question: How do I add an organisation to a domain?
  - id: remove_domain_organisation_domains__domain_name__organisations__delete
    intent: Remove an organisation from a domain
    question: How do I take an organisation out of a domain?
  - id: check_domain_name_domain_input_checks__post
    intent: Check a domain name is valid
    question: Is a domain name valid before I create it?
  phrasing_ops: 7
  slug: simba-chain-domains-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Events API from SIMBA Chain — 1 operation(s) for events.
  name: SIMBA Chain Events API
  phrasing_intents:
  - id: republish_events_republish_events__post
    intent: Republish events to the event bus
    question: How do I resend events I already published to the event bus?
  phrasing_ops: 1
  slug: simba-chain-events-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Invites API from SIMBA Chain — 8 operation(s) for invites.
  name: SIMBA Chain Invites API
  phrasing_intents:
  - id: reject_organisation_invite_invites__invite_id__reject_put
    intent: Decline an organisation invite
    question: How do I turn down an invite to join an organisation?
  - id: get_user_invites_invites__get
    intent: List my organisation invites
    question: Which organisation invites have I received?
  - id: get_invite_info_invites__invite_id__get
    intent: Get one organisation invite
    question: What roles and status does a specific invite have?
  - id: create_organisation_invite_organisations__organisation_name__invites__post
    intent: Invite users to an organisation
    question: How do I invite several people to an organisation at once?
  - id: get_organisation_invites_organisations__organisation_name__invites__get
    intent: List an organisation's invites
    question: Who has been invited to my organisation?
  - id: resend_user_invite_organisations__organisation_name__invites__invite_id__resend_patch
    intent: Resend an organisation invite
    question: How do I send an organisation invite again?
  - id: get_organisation_invite_organisations__organisation_name__invites__invite_id__get
    intent: Get one invite to an organisation
    question: What are the details of an invite to an organisation?
  - id: revoke_organisation_invite_organisations__organisation_name__invites__invite_id__delete
    intent: Revoke an organisation invite
    question: How do I cancel an invite I sent to an organisation?
  phrasing_ops: 10
  slug: simba-chain-invites-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Organisations API from SIMBA Chain — 4 operation(s) for organisations.
  name: SIMBA Chain Organisations API
  phrasing_intents:
  - id: get_organisations_organisations__get
    intent: List organisations
    question: Which organisations exist in my member service?
  - id: create_organisation_organisations__post
    intent: Create an organisation
    question: How do I create a new organisation?
  - id: get_organisation_by_id_organisations__organisation_id__get
    intent: Get an organisation
    question: What are the details of a particular organisation?
  - id: update_organisation_organisations__organisation_id__put
    intent: Update an organisation
    question: How do I rename an existing organisation?
  - id: remove_user_from_organisation_organisations__organisation_name__users__user_id__delete
    intent: Remove a user from an organisation
    question: How do I remove a user from an organisation?
  - id: check_organisation_name_organisation_input_checks__post
    intent: Check an organisation name
    question: Is a proposed organisation name valid?
  phrasing_ops: 6
  slug: simba-chain-organisations-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Passkeys API from SIMBA Chain — 5 operation(s) for passkeys.
  name: SIMBA Chain Passkeys API
  phrasing_intents:
  - id: list_passkeys_account_security_passkeys_get
    intent: List my passkeys
    question: Which passkeys are registered on my account?
  - id: post_register_options_account_security_passkeys_register_options_post
    intent: Start registering a passkey
    question: How do I begin registering a security key?
  - id: post_register_verify_account_security_passkeys_register_verify_post
    intent: Register a passkey
    question: How do I finish registering a security key?
  - id: post_delete_passkey_account_security_passkeys__credential_pk__delete_post
    intent: Delete a passkey
    question: How do I remove a security key?
  - id: post_rename_passkey_account_security_passkeys__credential_pk__rename_post
    intent: Rename a passkey
    question: Can I rename a registered passkey?
  phrasing_ops: 5
  slug: simba-chain-passkeys-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Permissions API from SIMBA Chain — 5 operation(s) for permissions.
  name: SIMBA Chain Permissions API
  phrasing_intents:
  - id: get_permissions_permissions__get
    intent: List permission definitions
    question: What permissions are defined in Simba Chain?
  - id: get_permission_permissions__permission_id__get
    intent: Get a permission definition
    question: What does a specific permission definition allow?
  - id: get_identity_permissions_by_simba_id_identity__simba_id__permissions__get
    intent: List a user's permissions
    question: What permissions does a given user hold?
  - id: get_identities_permissions_identity_permissions__get
    intent: List a user's permissions across services
    question: Which services does a user have permissions on?
  - id: sync_permission_sync_permissions__post
    intent: Sync a service's permissions and roles
    question: How do I sync the permissions and roles of a service with Simba Chain?
  phrasing_ops: 5
  slug: simba-chain-permissions-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Probes API from SIMBA Chain — 4 operation(s) for probes.
  name: SIMBA Chain Probes API
  phrasing_intents:
  - id: get_version_version_get
    intent: Get the service version
    question: Which version of the service is running?
  - id: health_healthz_get
    intent: Check probe health
    question: Is the probe service healthy right now?
  - id: readiness_readiness_get
    intent: Check probe readiness
    question: Is the probe ready to accept traffic?
  - id: ping_pingz_get
    intent: Ping the probe
    question: Can I ping the probe to confirm it responds?
  phrasing_ops: 4
  slug: simba-chain-probes-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Roles API from SIMBA Chain — 6 operation(s) for roles.
  name: SIMBA Chain Roles API
  phrasing_intents:
  - id: get_roles_roles__get
    intent: List system roles
    question: What system roles exist across all organisations?
  - id: get_role_roles__role_id__get
    intent: Get a system role
    question: What permissions does a specific system role grant?
  - id: create_custom_system_role_custom_system_roles__post
    intent: Create a custom system role
    question: How do I create a custom role that is global and applies across organisations?
  - id: update_custom_system_role_custom_system_roles__role_id__put
    intent: Update a custom system role
    question: Can I rename an existing custom system role?
  - id: delete_custom_system_role_custom_system_roles__role_id__delete
    intent: Delete a custom system role
    question: How do I remove a custom system role I no longer use?
  - id: create_org_scoped_role_organisations__organisation_name__roles__post
    intent: Create an organisation role
    question: How do I create a role scoped to one organisation?
  - id: get_org_scoped_roles_organisations__organisation_name__roles__get
    intent: List an organisation's roles
    question: What roles exist in a particular organisation?
  - id: get_org_scoped_role_organisations__organisation_name__roles__role_id__get
    intent: Get an organisation role
    question: What permissions does a specific organisation role grant?
  phrasing_ops: 10
  slug: simba-chain-roles-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The ServiceAdmin API from SIMBA Chain — 2 operation(s) for serviceadmin.
  name: SIMBA Chain Service Admin API
  phrasing_intents:
  - id: get_generic_configurations_configurations__get
    intent: Get the service-wide generic configuration
    question: What generic configuration is set for the whole service?
  - id: set_generic_configurations_configurations__put
    intent: Set the service-wide generic configuration
    question: How do I change the service-wide generic configuration?
  - id: set_domain_configurations_domains__organisation_name__configurations__put
    intent: Set a domain's configuration
    question: How do I set the configuration for an organisation's domain?
  - id: get_domain_configuration_domains__organisation_name__configurations__get
    intent: Get a domain's configuration
    question: What configuration is set for a specific organisation's domain?
  phrasing_ops: 4
  slug: simba-chain-serviceadmin-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Templates API from SIMBA Chain — 2 operation(s) for templates.
  name: SIMBA Chain Templates API
  phrasing_intents:
  - id: create_template_templates__post
    intent: Create a member service template
    question: How do I create a new member service template?
  - id: get_templates_templates__get
    intent: List member service templates
    question: Which member service templates are available?
  - id: get_template_templates__template_id__get
    intent: Get a member service template
    question: How do I view one member service template?
  - id: update_template_templates__template_id__put
    intent: Update a member service template
    question: How do I change an existing member service template?
  phrasing_ops: 4
  slug: simba-chain-templates-api
- baseURL: https://blocks.simbachain.com/api/member-service
  baseurl_source: declared
  description: The Users API from SIMBA Chain — 11 operation(s) for users.
  name: SIMBA Chain Users API
  phrasing_intents:
  - id: get_user_accounts_user_accounts__get
    intent: List user accounts
    question: How do I list all user accounts in the member service?
  - id: get_user_accounts_summary_user_accounts_summary__get
    intent: Summarize user accounts
    question: Can I get a summary of user accounts instead of the full list?
  - id: get_user_account_user_accounts__user_account_id__get
    intent: Get a user account
    question: How do I look up one user account by ID?
  - id: update_account_user_accounts__user_account_id__put
    intent: Update a user account
    question: Can I change a user's default organisation or password?
  - id: delete_account_user_accounts__user_account_id__delete
    intent: Delete a user account
    question: How do I delete a user account?
  - id: whoami_user_accounts_whoami__get
    intent: Identify the current user
    question: Which user account am I authenticated as?
  - id: get_user_profile_user_accounts__user_account_id__user_profiles__profile_id__get
    intent: Get a user profile
    question: How do I read a user's profile details?
  - id: update_profile_user_accounts__user_account_id__user_profiles__profile_id__put
    intent: Update a user profile
    question: Can I change a user's first and last name?
  phrasing_ops: 15
  slug: simba-chain-users-api
- baseURL: https://blocks.simbachain.com/api/platform-service
  baseurl_source: declared
  description: The Client Credentials API from SIMBA Chain — 10 operation(s) for client credentials.
  name: SIMBA Chain Client Credentials API
  phrasing_intents:
  - id: create_client_credential_organisations__organisation_name__client_credentials__post
    intent: Create a client credential for an organisation
    question: How do I create a client credential for an organisation?
  - id: get_client_credentials_organisations__organisation_name__client_credentials__get
    intent: List an organisation's client credentials
    question: Which client credentials exist for an organisation?
  - id: admin_add_client_credential_to_org_or_domain_organisations__organisation_name__client_credentials__put
    intent: Add a client credential to an organisation
    question: How do I add a new client credential to an organisation?
  - id: get_client_credential_organisations__organisation_name__client_credentials__client_id__get
    intent: Get an organisation client credential
    question: What are the details of one client credential for an organisation?
  - id: update_client_credential_organisations__organisation_name__client_credentials__client_id__put
    intent: Rename an organisation client credential
    question: How do I rename a client credential for an organisation?
  - id: revoke_client_credential_organisations__organisation_name__client_credentials__client_id__delete
    intent: Revoke an organisation client credential
    question: How do I revoke a client credential for an organisation?
  - id: update_client_credential_roles_organisations__organisation_name__client_credentials__client_id__roles__put
    intent: Set roles on an organisation client credential
    question: How do I replace the roles on a client credential for an organisation?
  - id: add_organisation_client_credential_roles_organisations__organisation_name__client_credentials__client_id__roles_add__post
    intent: Add roles to an organisation client credential
    question: How do I add roles to a client credential for an organisation?
  phrasing_ops: 17
  slug: simba-chain-client-credentials-api
- baseURL: https://blocks.simbachain.com/api/platform-service
  baseurl_source: declared
  description: The Two Factor API from SIMBA Chain — 7 operation(s) for two factor.
  name: SIMBA Chain Two Factor API
  phrasing_intents:
  - id: get_status_account_security_2fa_get
    intent: Check my 2FA enrolment status
    question: Is two-factor authentication enabled on my account?
  - id: get_setup_account_security_2fa_setup_get
    intent: Start a new 2FA enrolment
    question: How do I set up two-factor authentication for my account?
  - id: post_setup_verify_account_security_2fa_setup_verify_post
    intent: Verify the first 2FA code
    question: How do I verify the first TOTP code during 2FA setup?
  - id: post_setup_acknowledge_account_security_2fa_setup_acknowledge_post
    intent: Acknowledge recovery codes and enable 2FA
    question: How do I confirm I've saved my recovery codes and turn on 2FA?
  - id: get_recovery_codes_show_account_security_2fa_recovery_codes_show_get
    intent: Show my 2FA recovery codes
    question: Can I still see my 2FA recovery codes after verifying the first code?
  - id: post_disable_account_security_2fa_disable_post
    intent: Disable 2FA with a TOTP code
    question: How do I turn off two-factor authentication?
  - id: post_recovery_codes_regenerate_account_security_2fa_recovery_codes_regenerate_post
    intent: Regenerate 2FA recovery codes
    question: How do I get a new set of 2FA recovery codes?
  phrasing_ops: 7
  slug: simba-chain-two-factor-api
artifact_total: 33
asyncapis:
- description: ''
  name: Simba Chain Subscriptions Webhooks
  slug: simba-chain-subscriptions-webhooks
common:
- group: other
  href: https://artifacts.apis.io/simba-chain/capabilities/simba-chain-capability-edges.yml
  title: SIMBA Chain Business Capability Map
  type: CapabilityMap
  url: capabilities/simba-chain-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/simba-chain/overlays/simba-chain-member-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simba-chain-member-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/simba-chain/overlays/simba-chain-member-service-validator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simba-chain-member-service-validator-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/simba-chain/security/simba-chain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simba-chain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simbachain.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.simbachain.com/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://docs.simbachain.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.simbachain.com/documentation/api-reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.simbachain.com/documentation/getting-started/quickstart-guides/api-quickstart
- group: start
  title: ''
  type: Quickstart
  url: https://docs.simbachain.com/documentation/getting-started/quickstart-guides
- group: start
  title: ''
  type: Login
  url: https://blocks.simbachain.com/
- group: operate
  title: ''
  type: Support
  url: https://simbachain.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://simbachain.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SIMBAChain
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simbachain.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simbachain.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.simbachain.com/documentation/release-notes/release-notes
- group: agent
  href: https://artifacts.apis.io/simba-chain/llms/simba-chain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simba-chain-llms.txt
- group: build
  href: https://artifacts.apis.io/simba-chain/packages/simba-chain-packages.yml
  title: ''
  type: Packages
  url: packages/simba-chain-packages.yml
- group: build
  href: https://artifacts.apis.io/simba-chain/packages/simba-chain-packages.yml
  title: ''
  type: SDKs
  url: packages/simba-chain-packages.yml
- group: build
  href: https://artifacts.apis.io/simba-chain/cli/simba-chain-cli.yml
  title: ''
  type: CLI
  url: cli/simba-chain-cli.yml
- group: agent
  href: https://artifacts.apis.io/simba-chain/mcp/simba-chain-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simba-chain-mcp.yml
- group: build
  href: https://artifacts.apis.io/simba-chain/mcp/simba-chain-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/simba-chain-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/simba-chain/well-known/simba-chain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simba-chain-well-known.yml
- group: auth
  href: https://artifacts.apis.io/simba-chain/authentication/simba-chain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simba-chain-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simba-chain/scopes/simba-chain-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simba-chain-scopes.yml
- group: design
  href: https://artifacts.apis.io/simba-chain/conventions/simba-chain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simba-chain-conventions.yml
- group: design
  href: https://artifacts.apis.io/simba-chain/conformance/simba-chain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simba-chain-conformance.yml
- group: design
  href: https://artifacts.apis.io/simba-chain/errors/simba-chain-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simba-chain-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simba-chain/lifecycle/simba-chain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simba-chain-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/simba-chain/changelog/simba-chain-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simba-chain-changelog.yml
- group: design
  href: https://artifacts.apis.io/simba-chain/data-model/simba-chain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simba-chain-data-model.yml
- group: design
  href: https://artifacts.apis.io/simba-chain/asyncapi/simba-chain-subscriptions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simba-chain-subscriptions-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/simba-chain/plans/simba-chain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simba-chain-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simba-chain/rate-limits/simba-chain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simba-chain-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/simba-chain/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/simba-chain/terms/simba-chain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simba-chain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simba-chain/privacy/simba-chain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simba-chain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simba-chain/eligibility/simba-chain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simba-chain-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/simba-chain/ai-preferences/simba-chain-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/simba-chain-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/simba-chain/data-license/simba-chain-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/simba-chain-data-license.yml
created: '2026-08-27'
description: SIMBA Chain is a South Bend, Indiana enterprise data company spun out of the University of Notre Dame under U.S. Department of Defense research funding. Its platform — marketed today as SIMBA Trace and built on the SIMBA Blocks / Build / Ensure / Insights product suite — turns products, components, assets, credentials and organizations into tamper-evident, cryptographically sealed records on permissioned blockchains (Ethereum, Hyperledger Fabric, Polygon, Quorum) for supply-chain visibility, traceability, digital thread and EU Digital Product Passport compliance. Developers deploy Solidity or Chaincode smart contracts through SIMBA Build, which auto-generates a REST API (OpenAPI + SwaggerUI) per application, plus a GraphQL query surface, event/notification subscriptions, and DID/Verifiable Credential issuance through SIMBA Ensure. Customers include the U.S. Air Force, Boeing, the Defense Logistics Agency and the Australian Defence Force.
finops:
- has_sources: true
  method: derived
  name: SIMBA Chain Finops
  primary_unit: ''
  service_category: ''
  slug: simba-chain-finops
  template: true
image: https://simbachain.com/wp-content/uploads/2024/01/SIMBA-Chain-logo.svg
layout: provider
mcp_servers:
- description: 'SIMBA Chain serves a live, anonymous, remote MCP endpoint from its own documentation host. It is a DOCUMENTATION server, not a platform-control server: the four tools search, fetch, question and repor'
  name: SIMBA Chain MCP Server
  slug: simba-blocks-documentation
modified: '2026-08-27'
name: SIMBA Chain
nav: Providers
network: true
overview: 'SIMBA Chain publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Authentication API, Bulk Users Import Requests API, Device App Admin API, and 16 more. Tagged areas include Company, Blockchain, Supply Chain, Traceability, and Digital Product Passport.


  The SIMBA Chain catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SIMBA Chain''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, engineering blog, changelog, and 34 more developer resources.'
plans:
- name: SIMBA Chain Plans Pricing
  plan_count: 0
  slug: simba-chain-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: SIMBA Chain Rate Limits
  slug: simba-chain-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: SIMBA Chain API Rules
  rule_count: 49
  severity_counts:
    error: 36
    hint: 0
    info: 6
    warn: 7
  slug: simba-chain-rules
scopes:
- name: SIMBA Chain Scopes
  scope_count: 3
  slug: simba-chain-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 13.3
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.06
  coverage:
    artifact_dirs: 39
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 48.9
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 52.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simba-chain/simba-chain-2026-09-02T155524.png
security:
- kind: authentication
  name: SIMBA Chain Authentication
  slug: simba-chain-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: SIMBA Chain Domain Security
  slug: simba-chain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Get a SIMBA access token with client credentials
  slug: simba-chain-authenticate-client-credentials
  url: https://artifacts.apis.io/simba-chain/skills/simba-chain-authenticate-client-credentials.md
- name: Invite a user into a SIMBA organisation
  slug: simba-chain-invite-user-to-organisation
  url: https://artifacts.apis.io/simba-chain/skills/simba-chain-invite-user-to-organisation.md
- name: Provision and rotate an organisation API credential
  slug: simba-chain-provision-api-credential
  url: https://artifacts.apis.io/simba-chain/skills/simba-chain-provision-api-credential.md
- name: Register a device app and issue its DID credential
  slug: simba-chain-register-device-app-did
  url: https://artifacts.apis.io/simba-chain/skills/simba-chain-register-device-app-did.md
- name: Resolve what an identity is actually allowed to do
  slug: simba-chain-resolve-identity-permissions
  url: https://artifacts.apis.io/simba-chain/skills/simba-chain-resolve-identity-permissions.md
slug: simba-chain
tags:
- Company
- Blockchain
- Supply Chain
- Traceability
- Digital Product Passport
- Smart Contracts
- Identity
- Verifiable Credentials
- Defense
- Government
- Data Management
website: https://simbachain.com/
---
