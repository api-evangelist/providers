---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 4
  name: Authelia Agentic Access
  operation_count: 111
  slug: authelia-agentic-access
  summary_line: 111 operations · 71 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Authelia acts as an OpenID Certified OpenID Connect 1.0 Provider supporting Authorization Code, Implicit, and Hybrid flows with PKCE, PAR, and various token endpoint authentication methods.
  name: Authelia OpenID Connect 1.0 Provider
  slug: authelia-oidc-provider
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: Authentication endpoints
  name: Authelia Authentication API
  phrasing_intents:
  - id: postFirstFactor
    intent: Log in with username and password
    question: How do I log in to Authelia with a username and password?
  - id: postFirstFactorReauthenticate
    intent: Reauthenticate a user without a username
    question: How do I ask a logged-in user to prove they still know their password?
  - id: getFirstFactorPasskey
    intent: Start passkey first factor
    question: How do I start passkey authentication for the first factor?
  - id: postFirstFactorPasskey
    intent: Complete passkey first factor
    question: How do I finish passkey login with the FIDO2 assertion?
  - id: postLogout
    intent: Log out and destroy the session
    question: How do I log out and clear my session?
  - id: getSecondFactorTOTPRegistration
    intent: Get TOTP registration details
    question: What does a user need to set up TOTP two-factor authentication?
  - id: putSecondFactorTOTPRegistration
    intent: Create a temporary TOTP configuration
    question: How do I generate a temporary TOTP configuration before validating it?
  - id: postSecondFactorTOTPRegistration
    intent: Validate a TOTP setup token
    question: How do I confirm the TOTP token I generated?
  phrasing_ops: 25
  slug: authelia-authentication-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: Authorization endpoints
  name: Authelia Authorization API
  phrasing_intents:
  - id: getAuthzAuthRequest
    intent: Check authz for HAProxy/NGINX proxy
    question: Can I verify a user's permissions against the HAProxy or NGINX authz endpoint?
  - id: headAuthzAuthRequest
    intent: Check authz for HAProxy/NGINX proxy (HEAD)
    question: Can I HEAD a resource through the HAProxy authz endpoint?
  - id: getAuthzExtAuthz
    intent: Check ExtAuthz authorization
    question: How do I verify the user's permissions through Envoy ext-authz?
  - id: headAuthzExtAuthz
    intent: Check ExtAuthz authorization (HEAD)
    question: Can I check the ext-authz state with a HEAD request?
  - id: optionsAuthzExtAuthz
    intent: Check authz for Envoy proxy (OPTIONS)
    question: Can I OPTIONS a resource through the Envoy authz endpoint?
  - id: postAuthzExtAuthz
    intent: Check authz for Envoy proxy (POST)
    question: Can I POST a resource through the Envoy authz endpoint?
  - id: putAuthzExtAuthz
    intent: Check authz for Envoy proxy (PUT)
    question: Can I PUT a resource through the Envoy authz endpoint?
  - id: patchAuthzExtAuthz
    intent: Check authz for Envoy proxy (PATCH)
    question: Can I PATCH a resource through the Envoy authz endpoint?
  phrasing_ops: 18
  slug: authelia-authorization-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: First Factor Authentication
  name: Authelia First Factor API
  phrasing_intents:
  - id: postFirstFactor
    intent: Log in with username and password
    question: How do I log in to Authelia with my username and password?
  - id: postFirstFactorReauthenticate
    intent: Reconfirm a logged-in user's password
    question: After a user logs in, how do I ask them to retype their password without entering a username?
  - id: getFirstFactorPasskey
    intent: Start passkey first factor authentication
    question: How do I begin first factor authentication with a passkey?
  - id: postFirstFactorPasskey
    intent: Complete passkey first factor authentication
    question: How do I finish first factor authentication with a passkey?
  phrasing_ops: 4
  slug: authelia-first-factor-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: OAuth 2.0 Endpoints
  name: Authelia OAuth 2.0 API
  phrasing_intents:
  - id: getOAuth2AuthorizationServerMetadata
    intent: Get OAuth 2.0 authorization server metadata
    question: Where is the OAuth 2.0 authorization server metadata document for discovery?
  - id: getOpenIDConnectJSONWebKeySet
    intent: Get the OpenID Connect JWKS
    question: Where do I get the public keys to verify ID tokens?
  - id: getOpenIDConnectAuthorization
    intent: Start an OpenID Connect authorization request
    question: How do I send a user to the login page for an OpenID Connect client?
  - id: postOpenIDConnectAuthorization
    intent: Submit an OpenID Connect authorization request
    question: Can I submit an OpenID Connect authorization request in a form body?
  - id: postOAuth2DeviceAuthorization
    intent: Start an OAuth 2.0 device authorization
    question: How do I start an OAuth 2.0 Device Authorization Flow for a device app?
  - id: putOAuth2DeviceAuthorization
    intent: Complete the device authorization flow
    question: How do I finish the device authorization flow with a user code?
  - id: postOAuth2PushedAuthorizationRequest
    intent: Submit a pushed authorization request
    question: Can I send an authorization request to the pushed authorization endpoint?
  - id: postOpenIDConnectToken
    intent: Exchange an authorization code for tokens
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 12
  slug: authelia-oauth-2-0-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: OpenID Connect 1.0 Endpoints
  name: Authelia OpenID Connect 1.0 API
  phrasing_intents:
  - id: getOpenIDConnectConfiguration
    intent: Get the OpenID Connect discovery document
    question: Where is the OpenID Connect discovery document for my client?
  - id: getOpenIDConnectJSONWebKeySet
    intent: Get the OpenID Connect signing keys
    question: Which public keys does the OpenID Provider use to sign tokens?
  - id: getOpenIDConnectAuthorization
    intent: Start an OpenID Connect authorization request
    question: How do I send a user to the OpenID Provider for login?
  - id: postOpenIDConnectAuthorization
    intent: Submit an OpenID Connect authorization request
    question: Can I send an OpenID Connect authorization request in a form body instead of a query string?
  - id: postOAuth2DeviceAuthorization
    intent: Start the client side of device authorization
    question: How does the client start the device authorization flow?
  - id: putOAuth2DeviceAuthorization
    intent: Complete the user interaction for device authorization
    question: How does the user finish the device authorization flow with their code?
  - id: postOAuth2PushedAuthorizationRequest
    intent: Submit a pushed authorization request
    question: Can I push an authorization request to the OpenID Provider before the user logs in?
  - id: postOpenIDConnectToken
    intent: Exchange an authorization code for tokens
    question: How do I get an access token after the user authorizes?
  phrasing_ops: 14
  slug: authelia-openid-connect-1-0-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: Password change endpoint
  name: Authelia Password Change API
  phrasing_intents:
  - id: postChangePassword
    intent: Change a user's password
    question: How do I change a user's password through the Authelia API?
  phrasing_ops: 1
  slug: authelia-password-change-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: Password reset endpoints
  name: Authelia Password Reset API
  phrasing_intents:
  - id: postResetPasswordIdentityStart
    intent: Start a password reset by email
    question: How do I kick off a password reset for a user?
  - id: postResetPasswordIdentityFinish
    intent: Verify the password reset token
    question: How do I confirm the reset token from the email?
  - id: postResetPassword
    intent: Set a new password
    question: How do I set a new password after verifying the token?
  - id: deleteResetPassword
    intent: Revoke a password reset token
    question: How do I invalidate a password reset token?
  phrasing_ops: 4
  slug: authelia-password-reset-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: TOTP, WebAuthn and Duo endpoints
  name: Authelia Second Factor API
  phrasing_intents:
  - id: getSecondFactorTOTPRegistration
    intent: Get TOTP setup details
    question: How do I get the TOTP secret and QR code for two-factor registration?
  - id: putSecondFactorTOTPRegistration
    intent: Generate a temporary TOTP configuration
    question: Can I choose the TOTP token length and period before registering?
  - id: postSecondFactorTOTPRegistration
    intent: Validate a TOTP token
    question: How do I confirm the TOTP token my authenticator generated?
  - id: deleteSecondFactorTOTPRegistration
    intent: Discard a temporary TOTP setup
    question: Can I clear the TOTP setup I started but didn't validate?
  - id: getSecondFactorTOTPConfiguration
    intent: Get TOTP settings for the UI
    question: How many digits and how often does my TOTP token change?
  - id: postSecondFactorTOTP
    intent: Submit a TOTP token for 2FA
    question: How do I pass my TOTP code to complete two-factor authentication?
  - id: deleteSecondFactorTOTP
    intent: Remove my TOTP configuration
    question: How do I remove TOTP from my account?
  - id: getSecondFactorWebAuthn
    intent: Start WebAuthn 2FA
    question: How do I begin signing in with a security key?
  phrasing_ops: 20
  slug: authelia-second-factor-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: Configuration, health and state endpoints
  name: Authelia State API
  phrasing_intents:
  - id: getConfiguration
    intent: Get the application configuration
    question: Which second factor methods are available in my Authelia setup?
  - id: getPasswordPolicyConfiguration
    intent: Get the password reset policy
    question: What password policy applies when a user resets their password?
  - id: headHealth
    intent: Check Authelia health with a HEAD request
    question: Can I check Authelia's health with a HEAD request?
  - id: getHealth
    intent: Check Authelia's health
    question: Is Authelia up and responding?
  - id: getState
    intent: Get the user's application state
    question: What is my current authentication level in Authelia?
  phrasing_ops: 5
  slug: authelia-state-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: User session elevation endpoints
  name: Authelia User Elevation API
  phrasing_intents:
  - id: getUserSessionElevation
    intent: Check whether my session is elevated
    question: Is my current session elevated after verifying my identity?
  - id: postUserSessionElevation
    intent: Request a one-time code to elevate my session
    question: How do I get a one-time code to elevate my session?
  - id: putUserSessionElevation
    intent: Confirm a one-time code to elevate my session
    question: How do I confirm the one-time code to elevate my session?
  - id: deleteUserSessionElevation
    intent: Cancel a pending one-time code
    question: How do I cancel a pending session elevation code?
  phrasing_ops: 4
  slug: authelia-user-elevation-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: User configuration endpoints
  name: Authelia User Information API
  phrasing_intents:
  - id: getUserInfo
    intent: Get my user profile and 2FA settings
    question: What display name and preferred second factor method do I have set?
  - id: postUserInfo
    intent: Save my user profile settings
    question: How do I save my user configuration settings?
  - id: postUserInfoSecondFactorMethod
    intent: Set my preferred second factor method
    question: How do I change which second factor method I prefer?
  phrasing_ops: 3
  slug: authelia-user-information-api
- baseURL: https://auth.example.com
  baseurl_source: declared
  description: General utilities used in several operations
  name: Authelia Utilities API
  phrasing_intents:
  - id: postCheckSafeRedirection
    intent: Check a URL for safe redirection
    question: Is a given URL safe to redirect to after login?
  phrasing_ops: 1
  slug: authelia-utilities-api
artifact_total: 51
collections:
- collection_type: open
  name: Authelia OpenID Connect 1.0 Endpoints Discovery API
  slug: open-authelia-discovery-api
- collection_type: open
  name: Authelia OpenID Connect 1.0 Endpoints Discovery OIDC API
  slug: open-authelia-oidc-api
- collection_type: open
  name: Authelia OpenID Connect 1.0 Endpoints
  slug: open-authelia
common:
- group: commercial
  href: https://artifacts.apis.io/authelia/finops/authelia-finops.yml
  title: ''
  type: FinOps
  url: finops/authelia-finops.yml
- group: other
  href: https://artifacts.apis.io/authelia/capabilities/authelia-capability-edges.yml
  title: Authelia Business Capability Map
  type: CapabilityMap
  url: capabilities/authelia-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/authelia/overlays/authelia-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/authelia-api-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/authelia/authelia/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/authelia/authelia/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/authelia/authelia/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/authelia/authelia/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/authelia/authelia/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/authelia/agentic-access/authelia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/authelia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/authelia/security/authelia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authelia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/authelia/authentication/authelia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/authelia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/authelia/scopes/authelia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/authelia-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.authelia.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.authelia.com/configuration/prologue/introduction/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/authelia
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/authelia/authelia
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/authelia/authelia/releases
- group: operate
  title: ''
  type: Support
  url: https://github.com/authelia/authelia/discussions
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/authelia
- group: build
  href: https://artifacts.apis.io/authelia/packages/authelia-packages.yml
  title: ''
  type: Packages
  url: packages/authelia-packages.yml
- group: agent
  href: https://artifacts.apis.io/authelia/llms/authelia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/authelia-llms.txt
- group: agent
  href: https://artifacts.apis.io/authelia/mcp/authelia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/authelia-mcp.yml
- group: design
  href: https://artifacts.apis.io/authelia/conformance/authelia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/authelia-conformance.yml
- group: design
  href: https://artifacts.apis.io/authelia/errors/authelia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/authelia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/authelia/lifecycle/authelia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/authelia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/authelia/lifecycle/authelia-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/authelia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/authelia/conventions/authelia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/authelia-conventions.yml
- group: operate
  href: https://artifacts.apis.io/authelia/changelog/authelia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/authelia-changelog.yml
- group: build
  href: https://artifacts.apis.io/authelia/cli/authelia-cli.yml
  title: ''
  type: CLI
  url: cli/authelia-cli.yml
- group: design
  href: https://artifacts.apis.io/authelia/data-model/authelia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/authelia-data-model.yml
- group: agent
  href: https://artifacts.apis.io/authelia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/authelia/plans/authelia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/authelia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/authelia/rate-limits/authelia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/authelia-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/authelia/security/authelia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/authelia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/authelia/security/authelia-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/authelia-vulnerability-disclosure.yml
- group: docs
  href: https://artifacts.apis.io/authelia/json-schema/authelia-configuration.schema.json
  title: Authelia Configuration
  type: JSONSchema
  url: json-schema/authelia-configuration.schema.json
- group: docs
  href: https://artifacts.apis.io/authelia/json-schema/authelia-user-database.schema.json
  title: Authelia User Database
  type: JSONSchema
  url: json-schema/authelia-user-database.schema.json
- group: docs
  href: https://artifacts.apis.io/authelia/json-schema/authelia-exports.identifiers.schema.json
  title: Authelia Identifiers Export
  type: JSONSchema
  url: json-schema/authelia-exports.identifiers.schema.json
- group: docs
  href: https://artifacts.apis.io/authelia/json-schema/authelia-exports.totp.schema.json
  title: Authelia TOTP Export
  type: JSONSchema
  url: json-schema/authelia-exports.totp.schema.json
- group: docs
  href: https://artifacts.apis.io/authelia/json-schema/authelia-exports.webauthn.schema.json
  title: Authelia WebAuthn Export
  type: JSONSchema
  url: json-schema/authelia-exports.webauthn.schema.json
- group: docs
  title: ''
  type: APIReference
  url: https://www.authelia.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.authelia.com/integration/prologue/get-started/
- group: company
  title: ''
  type: Blog
  url: https://www.authelia.com/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.authelia.com/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.authelia.com/policies/privacy/
- group: auth
  title: Authelia Security Policy
  type: SecurityPolicy
  url: https://www.authelia.com/policies/security/
- group: design
  title: ''
  type: Versioning
  url: https://www.authelia.com/policies/versioning/
- group: commercial
  href: https://artifacts.apis.io/authelia/terms/authelia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/authelia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/authelia/privacy/authelia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/authelia-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/authelia/data-license/authelia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/authelia-data-license.yml
created: '2026-03-25'
description: Authelia is an open source authentication and authorization server providing multi-factor authentication and single sign-on for applications behind a reverse proxy. It supports OpenID Connect 1.0, OAuth 2.0, TOTP, WebAuthn, and Duo Push as authentication methods. Authelia exposes a REST API documented with an OpenAPI specification and integrates with nginx, Traefik, Caddy, and other reverse proxies.
features:
- description: Supports TOTP, WebAuthn/FIDO2, Duo Push, and mobile authenticator apps as second factors.
  name: Multi-Factor Authentication
- description: OpenID Certified identity provider supporting Authorization Code, Implicit, and Hybrid flows.
  name: OpenID Connect 1.0 Provider
- description: Session-based SSO across all applications behind the reverse proxy with configurable session lifetime.
  name: Single Sign-On
- description: User authentication against LDAP, Active Directory, and OpenLDAP directories with group-based access control.
  name: LDAP/Active Directory Integration
- description: Fine-grained access control policies based on domain, path, user, group, and network for precise authorization.
  name: Access Control Rules
- description: Native integration with nginx, Traefik, Caddy, HAProxy, Envoy, and Skipper via forward-auth and ExtAuthz endpoints.
  name: Reverse Proxy Integration
- description: Support for WebAuthn/FIDO2 passwordless login using hardware security keys and platform authenticators.
  name: Passwordless Authentication
finops:
- has_sources: true
  method: derived
  name: Authelia Finops
  primary_unit: ''
  service_category: ''
  slug: authelia-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/authelia.png
integrations:
- description: Integration with nginx-based proxies including nginx, nginx-proxy-manager, and Swag via auth_request module.
  name: Nginx
- description: Native Traefik middleware integration via ForwardAuth for seamless authentication in Docker and Kubernetes environments.
  name: Traefik
- description: Caddy forward-auth integration for protecting applications behind the Caddy web server.
  name: Caddy
- description: User directory integration with LDAP, Active Directory, and FreeIPA for enterprise user management.
  name: LDAP/Active Directory
- description: Official Helm chart available at the authelia/chartrepo GitHub repository for Kubernetes deployment.
  name: Helm
json_schemas:
- name: Authelia Configuration.Schema
  property_count: 22
  slug: authelia-configuration.schema
- name: Authelia Exports.Identifiers.Schema
  property_count: 1
  slug: authelia-exports.identifiers.schema
- name: Authelia Exports.Totp.Schema
  property_count: 1
  slug: authelia-exports.totp.schema
- name: Authelia Exports.Webauthn.Schema
  property_count: 1
  slug: authelia-exports.webauthn.schema
- name: Authelia User Database.Schema
  property_count: 1
  slug: authelia-user-database.schema
layout: provider
modified: '2026-09-06'
name: Authelia
nav: Providers
network: true
overview: 'Authelia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Authentication API, Authorization API, First Factor API, and 10 more. Tagged areas include Authentication, Authorization, LDAP, MFA, and Open Source.


  The Authelia catalog on APIs.io includes 1 Spectral governance ruleset.


  Authelia''s developer surface includes authentication, documentation, changelog, support, CLI, API reference, getting-started guide, and 43 more developer resources.'
plans:
- name: Authelia Plans Pricing
  plan_count: 0
  slug: authelia-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 11
  name: Authelia Rate Limits
  slug: authelia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Authelia API Rules
  rule_count: 70
  severity_counts:
    error: 55
    hint: 0
    info: 5
    warn: 10
  slug: authelia-rules
scopes:
- name: Authelia Scopes
  scope_count: 9
  slug: authelia-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.54
      facet: regulatory
      mean: 15.1
      score: 38.7
      weight: 0.15
    - against: base
      contribution: 4.89
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.87
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 31.8
    contract_quality: 62.8
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 69.0
  open_source:
    applies: true
    score: 100.0
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/authelia/authelia-2026-06-20T172602.png
security:
- kind: authentication
  name: Authelia Authentication
  slug: authelia-authentication
  summary_line: apiKey/openIdConnect · 2 schemes
- kind: domain-security
  name: Authelia Domain Security
  slug: authelia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Authelia Vulnerability Disclosure
  slug: authelia-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: authelia-manage-second-factor-credentials
  slug: authelia-manage-second-factor-credentials
  url: https://artifacts.apis.io/authelia/skills/authelia-manage-second-factor-credentials.md
- name: authelia-oauth2-token-lifecycle
  slug: authelia-oauth2-token-lifecycle
  url: https://artifacts.apis.io/authelia/skills/authelia-oauth2-token-lifecycle.md
- name: authelia-verify-deployment-state
  slug: authelia-verify-deployment-state
  url: https://artifacts.apis.io/authelia/skills/authelia-verify-deployment-state.md
slug: authelia
solutions:
- description: Complete self-hosted identity and access management solution for privacy-conscious deployments.
  name: Self-Hosted Identity
- description: Enforce zero trust network access policies for internal applications with per-request authentication verification.
  name: Zero Trust Security
tags:
- Authentication
- Authorization
- LDAP
- MFA
- Open Source
- OpenID Connect
- Self-Hosted
- SSO
- Identity Federation
use_cases:
- description: Deploy a self-hosted SSO solution for internal web applications and services without relying on cloud identity providers.
  name: Self-Hosted SSO
- description: Protect self-hosted homelab applications with MFA and access control without exposing them to the internet unprotected.
  name: Homelab Security
- description: Provide centralized authentication for small business web applications using LDAP and access control policies.
  name: Small Business Identity
- description: Act as an OpenID Connect provider for applications requiring OAuth 2.0 and OIDC-based authentication flows.
  name: OIDC Provider
website: https://www.authelia.com
---
