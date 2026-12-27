---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 1
  name: Authlete Agentic Access
  operation_count: 86
  slug: authlete-agentic-access
  summary_line: 86 operations · 63 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for retrieving audit logs, hosted on the Authlete IdP server.
  name: Authlete Audit Logs API
  slug: authlete-audit-logs-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing OAuth 2.0 Authorization Endpoint.
  name: Authlete Authorization Endpoint API
  phrasing_intents:
  - id: auth_authorization_api
    intent: Process an OAuth 2.0 authorization request
    question: How does the authorization server parse an OAuth 2.0 authorization request?
  - id: auth_authorization_fail_api
    intent: Fail an authorization request with a reason
    question: How do I reject an OAuth 2.0 authorization request with a custom error?
  - id: auth_authorization_issue_api
    intent: Issue an authorization response after consent
    question: How does the authorization server issue tokens after the user consents?
  - id: getAuthorizationTicketInfo
    intent: Get information about an authorization ticket
    question: What details were recorded on an authorization request ticket?
  - id: updateAuthorizationTicket
    intent: Update an authorization ticket
    question: Can I change the information stored on an authorization request ticket?
  phrasing_ops: 5
  slug: authlete-authorization-endpoint-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: The Back-Channel Logout API from Authlete, for back-channel logout.
  name: Authlete Back-Channel Logout API
  slug: authlete-back-channel-logout-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing Client-Initiated Backchannel Authentication (CIBA).
  name: Authlete CIBA API
  phrasing_intents:
  - id: backchannel_authentication_api
    intent: Process a backchannel authentication request
    question: How does an authorization server parse a backchannel authentication request from a client?
  - id: backchannel_authentication_issue_api
    intent: Issue a backchannel authentication response
    question: How do I return the auth_req_id to a client that sent a backchannel authentication request?
  - id: backchannel_authentication_fail_api
    intent: Fail a backchannel authentication request
    question: How do I reject a backchannel authentication request with a reason?
  - id: backchannel_authentication_complete_api
    intent: Complete a backchannel authentication response
    question: What does the authorization server say after the user approves a backchannel login?
  phrasing_ops: 4
  slug: authlete-ciba-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for managing OAuth clients, including creation, update, and deletion of clients.
  name: Authlete Client Management API
  phrasing_intents:
  - id: client_get_api
    intent: Get a client
    question: How do I look up one client application by its ID?
  - id: client_get_list_api
    intent: List clients on a service
    question: Which client applications exist on a service?
  - id: client_create_api
    intent: Create a client application
    question: How do I register a new OAuth client application?
  - id: client_update_api
    intent: Update a client application's metadata
    question: Can I change the redirect URIs or grant types of an OAuth client?
  - id: client_delete_api
    intent: Delete a client application
    question: How do I remove a client application from my service?
  - id: client_flag_update_api
    intent: Lock or unlock a client
    question: Can I temporarily lock a client so it can't issue tokens?
  - id: client_secret_refresh_api
    intent: Rotate a client's secret
    question: How do I rotate the client secret of a registered client?
  - id: client_secret_update_api
    intent: Set a client's secret to a custom value
    question: Can I supply my own client secret instead of letting Authlete generate it?
  phrasing_ops: 24
  slug: authlete-client-management-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing OAuth 2.0 Device Flow
  name: Authlete Device Flow API
  phrasing_intents:
  - id: device_authorization_api
    intent: Start a device authorization request
    question: How do I begin the device flow when the user is on a device without a keyboard?
  - id: device_verification_api
    intent: Look up a user code
    question: What does the device know once the user enters their user code?
  - id: device_complete_api
    intent: Complete the device authorization
    question: How do I tell the authorization server whether the user approved the device flow?
  phrasing_ops: 3
  slug: authlete-device-flow-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing OAuth 2.0 Dynamic Client Registration.
  name: Authlete Dynamic Client Registration API
  phrasing_intents:
  - id: client_registration_api
    intent: Register a dynamically registered client
    question: How do I register a new OAuth client through dynamic client registration?
  - id: client_registration_get_api
    intent: Get a dynamically registered client
    question: How do I look up a client I registered dynamically?
  - id: client_registration_update_api
    intent: Update a dynamically registered client
    question: How do I change the redirect URIs of a client I registered dynamically?
  - id: client_registration_delete_api
    intent: Delete a dynamically registered client
    question: How do I unregister a client I registered dynamically?
  phrasing_ops: 4
  slug: authlete-dynamic-client-registration-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing OpenID Federation using Authlete.
  name: Authlete Federation Endpoint API
  phrasing_intents:
  - id: federation_configuration_api
    intent: Get a service's federation configuration
    question: What federation configuration does a service use?
  - id: federation_registration_api
    intent: Register a relying party in the federation
    question: How do I register a relying party with an entity statement?
  phrasing_ops: 2
  slug: authlete-federation-endpoint-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoint for implementing OAuth 2.0 grants, including grant management actions like updating and revoking grants.
  name: Authlete Grant Management Endpoint API
  phrasing_intents:
  - id: grant_m_api
    intent: Process a grant management request
    question: How does a device authorization grant get processed?
  phrasing_ops: 1
  slug: authlete-grant-management-endpoint-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for managing hardware security keys (HSK).
  name: Authlete Hardware Security Key API
  phrasing_intents:
  - id: hsk_create_api
    intent: Create a hardware security key
    question: How do I create a hardware security key on my service?
  - id: hsk_delete_api
    intent: Delete a hardware security key
    question: How do I delete a hardware security key from my service?
  - id: hsk_get_api
    intent: Get a hardware security key
    question: How do I look up one hardware security key by its handle?
  - id: hsk_get_list_api
    intent: List hardware security keys
    question: Which hardware security keys are registered on my service?
  phrasing_ops: 4
  slug: authlete-hardware-security-key-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing OAuth 2.0 Introspection Endpoint.
  name: Authlete Introspection Endpoint API
  phrasing_intents:
  - id: auth_introspection_api
    intent: Introspect an access token
    question: How do I check whether an access token is valid and what scopes it has?
  - id: auth_introspection_standard_api
    intent: Introspect a token per RFC 7662
    question: How do I implement an introspection endpoint that complies with RFC 7662?
  phrasing_ops: 2
  slug: authlete-introspection-endpoint-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for JOSE objects.
  name: Authlete Jose Object API
  phrasing_intents:
  - id: jose_verify_api
    intent: Verify a JOSE object
    question: How do I verify a JWT or JWE object?
  phrasing_ops: 1
  slug: authlete-jose-object-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for to generate JSON Web Key Set (JWKS) for a service.
  name: Authlete JWK Set Endpoint API
  phrasing_intents:
  - id: service_jwks_get_api
    intent: Get a service's JWK Set
    question: Where can client applications get the public keys a service uses to sign tokens?
  phrasing_ops: 1
  slug: authlete-jwk-set-endpoint-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: The Lifecycle API from Authlete, for lifecycle.
  name: Authlete Lifecycle API
  phrasing_intents:
  - id: getApiLifecycleHealthcheck
    intent: Check the server's health
    question: Is the Authlete server up and responding?
  phrasing_ops: 1
  slug: authlete-lifecycle-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for Native SSO
  name: Authlete Native SSO API
  phrasing_intents:
  - id: native_sso_api
    intent: Issue an ID token for native SSO
    question: How does a mobile app get an ID token when the token endpoint returns NATIVE_SSO?
  - id: native_sso_logout_api
    intent: Log a user out of all apps via native SSO
    question: How do I log a user out of every app at once with native SSO?
  phrasing_ops: 2
  slug: authlete-native-sso-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing OAuth 2.0 Pushed Authorization Requests (PAR).
  name: Authlete Pushed Authorization Endpoint API
  phrasing_intents:
  - id: pushed_auth_req_api
    intent: Create a pushed authorization request
    question: How does an authorization server create a pushed authorization request for a client?
  phrasing_ops: 1
  slug: authlete-pushed-authorization-endpoint-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoint for implementing OAuth 2.0 Revocation Endpoint.
  name: Authlete Revocation Endpoint API
  phrasing_intents:
  - id: auth_revocation_api
    intent: Revoke an access or refresh token
    question: How do I revoke an access token through the authorization server?
  phrasing_ops: 1
  slug: authlete-revocation-endpoint-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for managing services, including creation, update, and deletion of services.
  name: Authlete Service Management API
  phrasing_intents:
  - id: service_get_api
    intent: Get a service
    question: How do I look up one service by its ID?
  - id: service_get_list_api
    intent: List services
    question: Which services exist on my Authlete instance?
  - id: service_create_api
    intent: Create an OAuth 2.0 and OpenID Connect service
    question: How do I register a new OAuth service with Authlete?
  - id: service_update_api
    intent: Update an OAuth service
    question: How do I change the issuer URL of an OAuth service?
  - id: service_delete_api
    intent: Delete a service
    question: How do I delete a service I no longer use?
  - id: service_configuration_api
    intent: Get a service's OpenID Connect configuration
    question: Where can I get the OpenID Connect discovery document for a service?
  phrasing_ops: 6
  slug: authlete-service-management-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing OAuth 2.0 Token Endpoint.
  name: Authlete Token Endpoint API
  phrasing_intents:
  - id: auth_token_api
    intent: Parse and validate an OAuth 2.0 token request
    question: How does an authorization server parse the parameters of a client's token request?
  - id: auth_token_fail_api
    intent: Fail a token request with an error response
    question: How do I return an error response to a client that sent a bad token request?
  - id: auth_token_issue_api
    intent: Issue a successful token response
    question: How do I issue an access token and refresh token to a client?
  - id: idtoken_reissue_api
    intent: Reissue an ID token with a new access token
    question: How do I issue a new ID token along with a new access token?
  phrasing_ops: 4
  slug: authlete-token-endpoint-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for various token related operations, including creating, revoking and deleting access_tokens with specified scopes.
  name: Authlete Token Operations API
  phrasing_intents:
  - id: auth_token_get_list_api
    intent: List issued access tokens
    question: Which access tokens has my service issued?
  - id: auth_token_create_api
    intent: Create an access token
    question: How do I issue a new access token for a user?
  - id: auth_token_update_api
    intent: Update an access token
    question: Can I extend the expiry of an existing access token?
  - id: auth_token_delete_api
    intent: Delete an access token
    question: How do I delete an access token by its identifier?
  - id: auth_token_revoke_api
    intent: Revoke an access token
    question: How do I revoke an access token so it can no longer be used?
  phrasing_ops: 5
  slug: authlete-token-operations-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing OpenID Connect UserInfo Endpoint.
  name: Authlete UserInfo Endpoint API
  phrasing_intents:
  - id: auth_userinfo_api
    intent: Process a user info request
    question: How does Authlete verify a client's userinfo request?
  - id: auth_userinfo_issue_api
    intent: Issue a user info response
    question: How do I generate an ID token from a userinfo request?
  phrasing_ops: 2
  slug: authlete-userinfo-endpoint-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  conformant_ops: 1
  description: API endpoints for various utility operations.
  name: Authlete Utility Endpoints API
  phrasing_intents:
  - id: info_api
    intent: Get server version and enabled features
    question: Which version of the Authlete server is running?
  - id: misc_echo_api
    intent: Echo path parameters back
    question: Can I test how path parameters are returned by echoing them?
  phrasing_ops: 2
  slug: authlete-utility-endpoints-api
- baseURL: https://us.authlete.com
  baseurl_source: declared
  description: API endpoints for implementing and running a Verifiable Credential Issuer (VCI).
  name: Authlete Verifiable Credential Issuer API
  phrasing_intents:
  - id: vci_metadata_api
    intent: Get verifiable credential issuer metadata
    question: Where can I get the issuer metadata for verifiable credentials?
  - id: vci_jwtissuer_api
    intent: Get JWT issuer information for VCI
    question: What JWT issuer information does the verifiable credential issuer publish?
  - id: vci_jwks_api
    intent: Get the JSON Web Key Set for VCI
    question: Where do I find the public keys for verifying verifiable credential signatures?
  - id: vci_offer_create_api
    intent: Create a verifiable credential offer
    question: How do I issue a verifiable credential offer to a holder?
  - id: vci_offer_info_api
    intent: Get information about a credential offer
    question: What state is a verifiable credential offer in?
  - id: vci_single_parse_api
    intent: Parse a single verifiable credential
    question: How do I validate one verifiable credential from a holder?
  - id: vci_single_issue_api
    intent: Issue a single verifiable credential
    question: How do I issue one verifiable credential to a holder?
  - id: vci_batch_parse_api
    intent: Parse multiple verifiable credentials in batch
    question: Can I validate a batch of verifiable credentials at once?
  phrasing_ops: 11
  slug: authlete-verifiable-credential-issuer-api
artifact_total: 106
collections:
- collection_type: open
  name: Authlete Authorization Endpoint API
  slug: open-authlete-authorization-endpoint-api
- collection_type: open
  name: Authlete Authorization Endpoint CIBA API
  slug: open-authlete-ciba-api
- collection_type: open
  name: Authlete Authorization Endpoint Client Management API
  slug: open-authlete-client-management-api
- collection_type: open
  name: Authlete Authorization Endpoint Device Flow API
  slug: open-authlete-device-flow-api
- collection_type: open
  name: Authlete Authorization Endpoint Dynamic Client Registration API
  slug: open-authlete-dynamic-client-registration-api
- collection_type: open
  name: Authlete Authorization Endpoint Federation Endpoint API
  slug: open-authlete-federation-endpoint-api
- collection_type: open
  name: Authlete Authorization Endpoint Grant Management Endpoint API
  slug: open-authlete-grant-management-endpoint-api
- collection_type: open
  name: Authlete Authorization Endpoint Hardware Security Key API
  slug: open-authlete-hardware-security-key-api
- collection_type: open
  name: Authlete Authorization Endpoint Introspection Endpoint API
  slug: open-authlete-introspection-endpoint-api
- collection_type: open
  name: Authlete Authorization Endpoint Jose Object API
  slug: open-authlete-jose-object-api
- collection_type: open
  name: Authlete Authorization Endpoint JWK Set Endpoint API
  slug: open-authlete-jwk-set-endpoint-api
- collection_type: open
  name: Authlete Authorization Endpoint Lifecycle API
  slug: open-authlete-lifecycle-api
- collection_type: open
  name: Authlete Authorization Endpoint Native SSO API
  slug: open-authlete-native-sso-api
- collection_type: open
  name: Authlete Authorization Endpoint Pushed Authorization Endpoint API
  slug: open-authlete-pushed-authorization-endpoint-api
- collection_type: open
  name: Authlete Authorization Endpoint Revocation Endpoint API
  slug: open-authlete-revocation-endpoint-api
- collection_type: open
  name: Authlete Authorization Endpoint Service Management API
  slug: open-authlete-service-management-api
- collection_type: open
  name: Authlete Authorization Endpoint Token Endpoint API
  slug: open-authlete-token-endpoint-api
- collection_type: open
  name: Authlete Authorization Endpoint Token Operations API
  slug: open-authlete-token-operations-api
- collection_type: open
  name: Authlete Authorization Endpoint UserInfo Endpoint API
  slug: open-authlete-userinfo-endpoint-api
- collection_type: open
  name: Authlete Authorization Endpoint Utility Endpoints API
  slug: open-authlete-utility-endpoints-api
- collection_type: open
  name: Authlete Authorization Endpoint Verifiable Credential Issuer API
  slug: open-authlete-verifiable-credential-issuer-api
common:
- group: commercial
  href: https://artifacts.apis.io/authlete/finops/authlete-finops.yml
  title: ''
  type: FinOps
  url: finops/authlete-finops.yml
- group: operate
  href: https://artifacts.apis.io/authlete/rate-limits/authlete-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/authlete-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/authlete/rules/authlete-rules.yml
  title: ''
  type: Spectral
  url: rules/authlete-rules.yml
- group: design
  href: https://artifacts.apis.io/authlete/json-ld/authlete-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/authlete-context.jsonld
- group: design
  href: https://artifacts.apis.io/authlete/vocabulary/authlete-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/authlete-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/authlete/changelog/authlete-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/authlete-changelog.yml
- group: other
  href: https://artifacts.apis.io/authlete/a2a/authlete-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/authlete-a2a.yml
- group: other
  href: https://artifacts.apis.io/authlete/hosts/authlete-hosts.yml
  title: ''
  type: Hosts
  url: hosts/authlete-hosts.yml
- group: build
  href: https://artifacts.apis.io/authlete/integrations/authlete-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/authlete-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/authlete/vendors/authlete-vendors.yml
  title: ''
  type: Vendors
  url: vendors/authlete-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.authlete.com/news/20190514-mdi
- group: other
  title: ''
  type: Leadership
  url: https://www.authlete.com/team/ali-adnan
- group: commercial
  href: https://artifacts.apis.io/authlete/plans/authlete-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/authlete-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/authlete/capabilities/authlete-capability-edges.yml
  title: Authlete Business Capability Map
  type: CapabilityMap
  url: capabilities/authlete-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.authlete.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.authlete.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.authlete.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.authlete.com/developers/getting_started/
- group: operate
  title: ''
  type: Support
  url: https://www.authlete.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.authlete.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/authlete
- group: commercial
  title: ''
  type: Pricing
  url: https://www.authlete.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.authlete.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.authlete.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.authlete.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.authlete.com/service-status
- group: operate
  title: ''
  type: Deprecation
  url: https://www.authlete.com/developers/lts_policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.authlete.com/developers/relnotes/
- group: build
  href: https://artifacts.apis.io/authlete/packages/authlete-packages.yml
  title: ''
  type: Packages
  url: packages/authlete-packages.yml
- group: build
  href: https://artifacts.apis.io/authlete/packages/authlete-packages.yml
  title: ''
  type: SDKs
  url: packages/authlete-packages.yml
- group: build
  href: https://artifacts.apis.io/authlete/cli/authlete-cli.yml
  title: ''
  type: CLI
  url: cli/authlete-cli.yml
- group: design
  href: https://artifacts.apis.io/authlete/components/authlete-components.yml
  title: ''
  type: Components
  url: components/authlete-components.yml
- group: agent
  href: https://artifacts.apis.io/authlete/mcp/authlete-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/authlete-mcp.yml
- group: agent
  href: https://artifacts.apis.io/authlete/llms/authlete-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/authlete-llms.txt
- group: other
  href: https://artifacts.apis.io/authlete/overlays/authlete-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/authlete-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/authlete/conformance/authlete-conformance.yml
  title: ''
  type: Conformance
  url: conformance/authlete-conformance.yml
- group: design
  href: https://artifacts.apis.io/authlete/errors/authlete-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/authlete-problem-types.yml
- group: design
  href: https://artifacts.apis.io/authlete/lifecycle/authlete-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/authlete-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/authlete/conventions/authlete-conventions.yml
  title: ''
  type: Conventions
  url: conventions/authlete-conventions.yml
- group: design
  href: https://artifacts.apis.io/authlete/data-model/authlete-data-model.yml
  title: ''
  type: DataModel
  url: data-model/authlete-data-model.yml
- group: agent
  href: https://artifacts.apis.io/authlete/well-known/authlete-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/authlete-well-known.yml
- group: auth
  href: https://artifacts.apis.io/authlete/well-known/authlete-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/authlete-security.txt
- group: agent
  href: https://artifacts.apis.io/authlete/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/authlete/agentic-access/authlete-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/authlete-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/authlete/authentication/authlete-authentication.yml
  title: ''
  type: Authentication
  url: authentication/authlete-authentication.yml
- group: auth
  href: https://artifacts.apis.io/authlete/security/authlete-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/authlete-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.authlete.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/authlete/security/authlete-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authlete-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://authlete.com
- group: commercial
  href: https://artifacts.apis.io/authlete/terms/authlete-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/authlete-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/authlete/privacy/authlete-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/authlete-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/authlete/deprecation/authlete-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/authlete-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/authlete/eligibility/authlete-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/authlete-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/authlete/authlete-skills
created: '2026-07-17'
description: Authlete is an API-first OAuth 2.0 and OpenID Connect backend service that provides a headless authorization-server engine. It handles the OAuth/OIDC protocol logic and token management so organizations can stand up standards-compliant authorization servers and verifiable-credential issuers without building the protocol layer themselves. Authlete separates the Management APIs (configure services and clients) from the Runtime APIs (power authorization, token, introspection, CIBA, device-flow, federation, and OID4VCI endpoints), and offers managed shared cloud, dedicated cloud, and self-managed deployment across US, Japan, Europe, and Brazil regional clusters. It supports advanced profiles including FAPI / FAPI 2.0, CIBA, PAR, Grant Management, OpenID Federation, Native SSO, and OpenID for Verifiable Credential Issuance, plus regional open-banking standards (Brazil Open Banking, Australia CDR). Backed by 500 Global.
finops:
- has_sources: true
  method: derived
  name: Authlete Finops
  primary_unit: subscription
  service_category: ''
  slug: authlete-finops
  template: false
image: https://avatars.githubusercontent.com/u/8684109?v=4
json_schemas:
- name: audit_entries_get_response
  property_count: 3
  slug: authlete-audit-entries-get-response
- name: authorization_response
  property_count: 40
  slug: authlete-authorization-response
- name: backchannel_authentication_response
  property_count: 37
  slug: authlete-backchannel-authentication-response
- name: backchannel_logout_token_request
  property_count: 3
  slug: authlete-backchannel-logout-token-request
- name: backchannel_logout_token_response
  property_count: 5
  slug: authlete-backchannel-logout-token-response
- name: client
  property_count: 109
  slug: authlete-client
- name: device_authorization_request
  property_count: 8
  slug: authlete-device-authorization-request
- name: device_authorization_response
  property_count: 32
  slug: authlete-device-authorization-response
- name: device_complete_request
  property_count: 17
  slug: authlete-device-complete-request
- name: device_complete_response
  property_count: 3
  slug: authlete-device-complete-response
- name: device_verification_request
  property_count: 1
  slug: authlete-device-verification-request
- name: device_verification_response
  property_count: 24
  slug: authlete-device-verification-response
- name: g_m_request
  property_count: 8
  slug: authlete-g-m-request
- name: g_m_response
  property_count: 5
  slug: authlete-g-m-response
- name: hsk_create_request
  property_count: 5
  slug: authlete-hsk-create-request
- name: hsk_create_response
  property_count: 4
  slug: authlete-hsk-create-response
- name: hsk_delete_response
  property_count: 4
  slug: authlete-hsk-delete-response
- name: hsk_get_list_response
  property_count: 4
  slug: authlete-hsk-get-list-response
- name: hsk_get_response
  property_count: 4
  slug: authlete-hsk-get-response
- name: info_response
  property_count: 4
  slug: authlete-info-response
- name: introspection_request
  property_count: 17
  slug: authlete-introspection-request
- name: introspection_response
  property_count: 39
  slug: authlete-introspection-response
- name: jose_verify_request
  property_count: 5
  slug: authlete-jose-verify-request
- name: jose_verify_response
  property_count: 7
  slug: authlete-jose-verify-response
- name: native_sso_logout_request
  property_count: 1
  slug: authlete-native-sso-logout-request
- name: native_sso_logout_response
  property_count: 4
  slug: authlete-native-sso-logout-response
- name: native_sso_request
  property_count: 8
  slug: authlete-native-sso-request
- name: native_sso_response
  property_count: 5
  slug: authlete-native-sso-response
- name: pushed_authorization_request
  property_count: 11
  slug: authlete-pushed-authorization-request
- name: pushed_authorization_response
  property_count: 7
  slug: authlete-pushed-authorization-response
- name: revocation_request
  property_count: 7
  slug: authlete-revocation-request
- name: revocation_response
  property_count: 4
  slug: authlete-revocation-response
- name: service_jwks_get_response
  property_count: 1
  slug: authlete-service-jwks-get-response
- name: service
  property_count: 199
  slug: authlete-service
- name: standard_introspection_request
  property_count: 10
  slug: authlete-standard-introspection-request
- name: standard_introspection_response
  property_count: 4
  slug: authlete-standard-introspection-response
- name: token_create_request
  property_count: 23
  slug: authlete-token-create-request
- name: token_response
  property_count: 53
  slug: authlete-token-response
- name: userinfo_issue_request
  property_count: 7
  slug: authlete-userinfo-issue-request
- name: userinfo_issue_response
  property_count: 7
  slug: authlete-userinfo-issue-response
- name: userinfo_request
  property_count: 11
  slug: authlete-userinfo-request
- name: userinfo_response
  property_count: 24
  slug: authlete-userinfo-response
- name: vci_batch_parse_response
  property_count: 5
  slug: authlete-vci-batch-parse-response
- name: vci_deferred_parse_response
  property_count: 5
  slug: authlete-vci-deferred-parse-response
- name: vci_jwtissuer_response
  property_count: 4
  slug: authlete-vci-jwtissuer-response
- name: vci_metadata_response
  property_count: 4
  slug: authlete-vci-metadata-response
- name: vci_offer_create_request
  property_count: 14
  slug: authlete-vci-offer-create-request
- name: vci_single_issue_response
  property_count: 5
  slug: authlete-vci-single-issue-response
jsonld:
- class_count: 120
  name: Authlete Context
  property_count: 308
  slug: authlete-context
layout: provider
modified: '2026-07-18'
name: Authlete
nav: Providers
network: true
overview: 'Authlete publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Audit Logs API, Authorization Endpoint API, Back-Channel Logout API, and 20 more. Tagged areas include Company, OAuth, OpenID Connect, Authentication, and Authorization.


  The Authlete catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Authlete''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 47 more developer resources.'
plans:
- name: Authlete Plans Pricing
  plan_count: 4
  slug: authlete-plans-pricing
- name: Authlete Price Estimates
  plan_count: 0
  slug: authlete-price-estimates
random_paper: 20
rate_limits:
- limit_count: 6
  name: Authlete Rate Limits
  slug: authlete-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Authlete API Rules
  rule_count: 67
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 21
  slug: authlete-rules
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.8
  coverage:
    artifact_dirs: 47
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 88.1
  previous_composite: 70.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/authlete/authlete-2026-07-25T201804.png
security:
- kind: authentication
  name: Authlete Authentication
  slug: authlete-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Authlete Domain Security
  slug: authlete-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Authlete Vulnerability Disclosure
  slug: authlete-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: drive-an-authorization-code-flow-at-the-runtime-endpoints
  slug: authlete-authorization-code-flow
  url: https://artifacts.apis.io/authlete/skills/authlete-authorization-code-flow.md
- name: issue-a-verifiable-credential-oid4vci
  slug: authlete-issue-verifiable-credential
  url: https://artifacts.apis.io/authlete/skills/authlete-issue-verifiable-credential.md
- name: provision-a-service-and-register-a-client
  slug: authlete-provision-service-and-client
  url: https://artifacts.apis.io/authlete/skills/authlete-provision-service-and-client.md
- name: service-list
  slug: authlete-service-list-skill
  url: https://artifacts.apis.io/authlete/skills/authlete-service-list-skill.md
slug: authlete
tags:
- Company
- OAuth
- OpenID Connect
- Authentication
- Authorization
- Identity
- API Security
- FAPI
- Verifiable Credentials
- CIBA
website: https://authlete.com
---
