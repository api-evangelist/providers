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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 348
  human_in_the_loop: 7
  name: Descope Agentic Access
  operation_count: 459
  slug: descope-agentic-access
  summary_line: 459 operations · 348 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Apps API from Descope — 4 operation(s) for apps.
  name: Descope Apps API
  phrasing_intents:
  - id: GetAgenticThirdPartyAppsWellKnownConfigurationAuthServer
    intent: Get the OAuth well-known config for an MCP server
    question: Where is the OAuth authorization server URL for an MCP server in my project?
  - id: GetAgenticThirdPartyAppsWellKnownConfigurationOpenID
    intent: Get the OpenID well-known config for an MCP server
    question: Where is the OpenID discovery document for an MCP server?
  - id: GetThirdPartyAppsWellKnownConfigurationAuthServer
    intent: Get the OAuth well-known config for a project
    question: Where is the OAuth authorization server URL for my project?
  - id: GetThirdPartyAppsWellKnownConfigurationOpenID
    intent: Get the OpenID well-known config for a project
    question: Where is the OpenID discovery document for my project?
  phrasing_ops: 4
  slug: descope-apps-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Auth API from Descope — 52 operation(s) for auth.
  name: Descope Auth API
  phrasing_intents:
  - id: SAMLIDPInitiateHTTPRedirectBinding
    intent: Start SAML login via redirect
    question: How do I send a user to the SAML identity provider with a redirect binding?
  - id: SAMLIDPInitiateHTTPPostBinding
    intent: Start SAML login via POST binding
    question: Can I start a SAML login flow by posting the SAML request to the identity provider?
  - id: SAMLIDPHTTPRedirectBinding
    intent: Handle a SAML redirect binding response
    question: How do I process a SAML response sent back to my app after a redirect binding login?
  - id: SAMLIDPHTTPPostBinding
    intent: SAML sign-in with HTTP POST binding
    question: How does SAML sign-in work when the IDP uses HTTP POST binding?
  - id: SAMLIDPFinishEndpoint
    intent: Complete a SAML login
    question: How do I finish a SAML login and get the user's session?
  - id: WSFedIDPInitiateGet
    intent: Start WS-Fed login via GET
    question: How do I start a WS-Fed login with a GET request?
  - id: WSFedIDPInitiatePost
    intent: Start WS-Fed login via POST
    question: Can I start a WS-Fed login by posting the request body?
  - id: WSFedIDPPassiveGet
    intent: Handle WS-Fed passive login via GET
    question: How do I process a WS-Fed passive sign-in request sent back to my app?
  phrasing_ops: 68
  slug: descope-auth-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Custom Attributes API from Descope — 3 operation(s) for custom attributes.
  name: Descope Custom Attributes API
  phrasing_intents:
  - id: UserCustomAttributes
    intent: List custom attributes available on users
    question: Which custom attributes can I attach to users in my project?
  - id: CreateUserCustomAttribute
    intent: Create a custom attribute for users
    question: How do I add a new custom attribute that I can store on users?
  - id: DeleteUserCustomAttribute
    intent: Delete a custom attribute from users
    question: How do I remove a custom attribute users can no longer have?
  phrasing_ops: 3
  slug: descope-custom-attributes-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Email API from Descope — 10 operation(s) for email.
  name: Descope Email API
  phrasing_intents:
  - id: SignUpMagicLinkEmail
    intent: Send a magic link to sign up a new user
    question: How do I send a magic link to a new user to sign up?
  - id: SignInMagicLinkEmail
    intent: Send a magic link to sign in an existing user
    question: How do I send a magic link to an existing user to sign them in?
  - id: SignUpOrInMagicLinkEmail
    intent: Send a magic link that signs in or signs up
    question: How do I send one magic link that signs in an existing user or signs up a new one?
  - id: UpdateUserEmailMagicLink
    intent: Send a magic link to change an end user's email
    question: How do I get an end user to verify a new email address with a magic link?
  - id: UserSignupOtpEmail
    intent: Send a sign-up OTP to a new user's email
    question: How do I sign up a new end user by email with a one-time code?
  - id: UserSigninOtpEmail
    intent: Send a sign-in OTP to an existing user's email
    question: How do I send a one-time code to an existing user's email to sign them in?
  - id: UserSignUpInOtpEmail
    intent: Send an email OTP that signs up or signs in the user
    question: Can I send one email code that signs up a new user or signs in an existing one?
  - id: VerifyOtpEmail
    intent: Verify an OTP code sent by email
    question: How do I verify the OTP code a user entered after an email OTP?
  phrasing_ops: 10
  slug: descope-email-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Embedded Link API from Descope — 1 operation(s) for embedded link.
  name: Descope Embedded Link API
  phrasing_intents:
  - id: EmbeddedLinkSignin
    intent: Generate an embedded link for a user
    question: How do I send a magic link to an existing user without a password?
  phrasing_ops: 1
  slug: descope-embedded-link-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Fedcm API from Descope — 2 operation(s) for fedcm.
  name: Descope Fedcm API
  phrasing_intents:
  - id: GetFedCMClientMetadata
    intent: Get federated credential metadata
    question: What client metadata does my project need for federated credential management?
  - id: GetFedCMConfig
    intent: Get federated CM configuration
    question: What federated credential management configuration does my project have?
  phrasing_ops: 2
  slug: descope-fedcm-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Instant Message (IM) API from Descope — 5 operation(s) for instant message (im).
  name: Descope Instant Message (IM) API
  phrasing_intents:
  - id: SignUpOTPInstantMessage
    intent: Send an instant message to sign up a user
    question: How do I send an SMS to a user's phone to sign them up?
  - id: SignInOTPInstantMessage
    intent: Send an instant message to sign in a user
    question: Can I send an SMS to a user's phone to log them in?
  - id: SignUpOrInOTPInstantMessage
    intent: Sign in or auto-sign up a user with an instant message
    question: Can I send an SMS to a phone number and create the user if they don't exist?
  - id: VerifyCodeIM
    intent: Verify an instant message code
    question: How do I verify the SMS code a user received?
  - id: UpdateUserPhoneOTPIM
    intent: Change a user's phone with an instant message
    question: Can I change a user's phone number and verify it by SMS?
  phrasing_ops: 5
  slug: descope-instant-message-im-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Keys API from Descope — 2 operation(s) for keys.
  name: Descope Keys API
  phrasing_intents:
  - id: GetKeys
    intent: Get the V1 public key for session tokens
    question: Where do I get the public key to validate session tokens with the older V1 endpoint?
  - id: GetKeysV2
    intent: Get the V2 public key for session tokens
    question: What does the V2 endpoint return for session token public keys?
  phrasing_ops: 2
  slug: descope-keys-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Mgmt API from Descope — 276 operation(s) for mgmt.
  name: Descope Mgmt API
  slug: descope-mgmt-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Scim API from Descope — 6 operation(s) for scim.
  name: Descope Scim API
  phrasing_intents:
  - id: SearchSCIMGroups
    intent: Search SCIM groups
    question: How do I find SCIM groups provisioned to my Descope tenant?
  - id: CreateSCIMGroup
    intent: Create a SCIM group
    question: How do I create a SCIM group for provisioning users?
  - id: LoadSCIMGroup
    intent: Load a SCIM group
    question: How do I look up one SCIM group by its ID?
  - id: UpdateSCIMGroup
    intent: Update a SCIM group
    question: How do I rename an existing SCIM group?
  - id: DeleteSCIMGroup
    intent: Delete a SCIM group
    question: How do I delete a SCIM group?
  - id: PatchSCIMGroup
    intent: Patch a SCIM group
    question: How do I add a single user to a SCIM group?
  - id: SearchSCIMUsers
    intent: Search SCIM users
    question: How do I find SCIM users provisioned to my tenant?
  - id: LoadSCIMUser
    intent: Get a SCIM user
    question: How do I look up a user provisioned through SCIM?
  phrasing_ops: 13
  slug: descope-scim-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Text Message (SMS) API from Descope — 9 operation(s) for text message (sms).
  name: Descope Text Message (SMS) API
  phrasing_intents:
  - id: SignUpMagicLinkSMS
    intent: Send a magic link to sign up a new user by SMS
    question: How do I send a magic link to a new user's phone number to sign them up?
  - id: SignInMagicLinkSMS
    intent: Send a magic link to sign in an existing user by SMS
    question: How do I send a magic link to an existing user's phone so they can sign in?
  - id: SignUpOrInMagicLinkSMS
    intent: Send a magic link that signs up or signs in by SMS
    question: How do I send a magic link that signs up a new user or signs in an existing one by SMS?
  - id: UpdateUserPhoneMagicLinkSMS
    intent: Send a magic link to change a user's phone number by SMS
    question: How do I send a magic link to a new phone number so a user can change it by SMS?
  - id: SignUpOtpSMS
    intent: Send an OTP code to sign up a new user by SMS
    question: How do I send a one-time password to a new user's phone for sign-up?
  - id: SignInOTPSMS
    intent: Send an OTP code to sign in an existing user by SMS
    question: How do I send a one-time password to an existing user's phone to sign them in?
  - id: SignUpOrInOTPSMS
    intent: Send an OTP code that signs up or signs in by SMS
    question: How do I send an SMS OTP that signs up a new user or signs in an existing one?
  - id: VerifyCodeSMS
    intent: Verify an OTP code sent by SMS
    question: How do I verify the one-time password a user typed in after receiving an SMS OTP?
  phrasing_ops: 9
  slug: descope-text-message-sms-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Verification API from Descope — 1 operation(s) for verification.
  name: Descope Verification API
  phrasing_intents:
  - id: VerifyMagicLink
    intent: Verify a magic link token
    question: How do I complete the magic link sign-up or sign-in flow?
  phrasing_ops: 1
  slug: descope-verification-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Voice Message (Phone) API from Descope — 5 operation(s) for voice message (phone).
  name: Descope Voice Message (Phone) API
  phrasing_intents:
  - id: SignUpOtpVoice
    intent: Send a voice OTP for sign-up
    question: How do I send a voice call with a one-time code to a new user signing up?
  - id: SignInOTPVoice
    intent: Send a voice OTP for sign-in
    question: How do I send a voice call with a one-time code to an existing user logging in?
  - id: SignUpOrInOTPVoice
    intent: Send a voice OTP for sign-in with auto sign-up
    question: Can I send a voice OTP that signs up a new user or logs in an existing one in one step?
  - id: VerifyCodeVoice
    intent: Verify a voice OTP code
    question: How do I verify the one-time code a user received by voice?
  - id: UpdateUserPhoneOTPVoice
    intent: Send a voice OTP to change a user's phone number
    question: How do I change an existing user's phone number by sending a voice OTP to the new number?
  phrasing_ops: 5
  slug: descope-voice-message-phone-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The .well Known API from Descope — 6 operation(s) for .well known.
  name: Descope .well Known API
  phrasing_intents:
  - id: GetWellKnownConfigurationAuthServerProjectSuffix
    intent: Get the OAuth authorization server URL for a project
    question: Where is the OAuth authorization server URL for my project?
  - id: GetWellKnownJWKS
    intent: Get the JWKS public keys for JWT validation
    question: Where do I get the public keys to validate JWTs for my project?
  - id: GetWellKnownConfigurationAuthServer
    intent: Get an OAuth well-known configuration
    question: Where is the OAuth issuer URI for a Descope project?
  - id: GetWellKnownConfigurationOpenID
    intent: Get the OpenID configuration for a project
    question: Where is the OpenID discovery document for my project?
  - id: GetSSOAppWellKnownConfigurationOpenID
    intent: Get the OpenID configuration for an SSO app
    question: Where is the OpenID configuration for a single SSO app?
  - id: GetWellKnownProjectConfiguration
    intent: Get general project configuration
    question: What general configuration does my project expose?
  phrasing_ops: 6
  slug: descope-well-known-api
- baseURL: https://api.descope.com
  baseurl_source: declared
  description: The Oauth2 API from Descope — 30 operation(s) for oauth2.
  name: Descope Oauth2 API
  phrasing_intents:
  - id: ThirdPartyApplicationAuthorizeGetByMcpServerID
    intent: Get an authorization URL for an MCP server app
    question: How do I get an authorization URL for an application hosted on an MCP server?
  - id: ThirdPartyApplicationAuthorizePOSTByMcpServerID
    intent: Submit an authorization request to an MCP server app
    question: Can I post an authorization request to an application hosted on an MCP server?
  - id: ThirdPartyApplicationTokenEndpointByMcpServerID
    intent: Exchange an authorization code for tokens from an MCP server
    question: How do I exchange an authorization code for an access token when my client is an MCP server?
  - id: ThirdPartyApplicationAuthorizeGet
    intent: Get an authorization URL for a project app
    question: How do I get an authorization URL for an application in my Descope project?
  - id: ThirdPartyApplicationAuthorize
    intent: Submit an authorization request to a project app
    question: Can I post an authorization request to an application in my Descope project?
  - id: ThirdPartyApplicationCIBAEndpoint
    intent: Start backchannel authentication for a project app
    question: How do I start backchannel authentication for an application in my project?
  - id: ThirdPartyApplicationDeviceEndpoint
    intent: Start device authorization for a project app
    question: How do I start device authorization for an application in my project?
  - id: ThirdPartyApplicationFinish
    intent: Finish the authorization for a third-party app
    question: How do I finish an authorization started by a third-party app?
  phrasing_ops: 42
  slug: descope-oauth2-api
artifact_total: 86
collections:
- collection_type: open
  name: Descope Apps API
  slug: open-descope-apps-api
- collection_type: open
  name: Descope Apps Auth API
  slug: open-descope-auth-api
- collection_type: open
  name: Descope Apps Custom Attributes API
  slug: open-descope-custom-attributes-api
- collection_type: open
  name: Descope Apps  API
  slug: open-descope-default-api
- collection_type: open
  name: Descope Apps Email API
  slug: open-descope-email-api
- collection_type: open
  name: Descope Apps Embedded Link API
  slug: open-descope-embedded-link-api
- collection_type: open
  name: Descope Apps Fedcm API
  slug: open-descope-fedcm-api
- collection_type: open
  name: Descope Apps Instant Message (IM) API
  slug: open-descope-instant-message-im-api
- collection_type: open
  name: Descope Apps Keys API
  slug: open-descope-keys-api
- collection_type: open
  name: Descope Apps Mgmt API
  slug: open-descope-mgmt-api
- collection_type: open
  name: Descope Apps Oauth2 API
  slug: open-descope-oauth2-api
- collection_type: open
  name: Descope Apps Scim API
  slug: open-descope-scim-api
- collection_type: open
  name: Descope Apps Text Message (SMS) API
  slug: open-descope-text-message-sms-api
- collection_type: open
  name: Descope Apps Verification API
  slug: open-descope-verification-api
- collection_type: open
  name: Descope Apps Voice Message (Phone) API
  slug: open-descope-voice-message-phone-api
- collection_type: open
  name: Descope Apps .well Known API
  slug: open-descope-well-known-api
- collection_type: open
  name: Descope API
  slug: open-descope
common:
- group: commercial
  href: https://artifacts.apis.io/descope/plans/descope-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/descope-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/descope/capabilities/descope-capability-edges.yml
  title: Descope Business Capability Map
  type: CapabilityMap
  url: capabilities/descope-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/descope/vendor-facets/descope-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/descope-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://www.descope.com/
- group: agent
  href: https://artifacts.apis.io/descope/agentic-access/descope-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/descope-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/descope/security/descope-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/descope-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/descope/security/descope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/descope-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/descope/authentication/descope-authentication.yml
  title: ''
  type: Authentication
  url: authentication/descope-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.descope.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.descope.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.descope.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.descope.com/api/openapi-spec
- group: start
  title: ''
  type: Console
  url: https://app.descope.com
- group: start
  title: ''
  type: Signup
  url: https://www.descope.com/sign-up
- group: commercial
  title: Plans
  type: Plans
  url: https://www.descope.com/pricing
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.descope.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.descope.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.descope.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://descopestatus.com
- group: company
  title: ''
  type: Blog
  url: https://www.descope.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.descope.com/contact
- group: other
  title: ''
  type: CaseStudies
  url: https://www.descope.com/customers
- group: learn
  title: Learning Center
  type: Training
  url: https://www.descope.com/learn
- group: docs
  title: Agentic Identity Hub
  type: Documentation
  url: https://www.descope.com/learn/post/agentic-identity-hub
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/descope
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/descope/node-sdk
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/descope/python-sdk
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/descope/go-sdk
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/descope/descope-java
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/descope/descope-dotnet
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/descope/descope-php
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/descope/descope-ruby-sdk
- group: build
  title: Swift (iOS) SDK
  type: SDKs
  url: https://github.com/descope/descope-swift
- group: build
  title: Kotlin (Android) SDK
  type: SDKs
  url: https://github.com/descope/descope-kotlin
- group: build
  title: React Native SDK
  type: SDKs
  url: https://github.com/descope/descope-react-native
- group: build
  title: Flutter SDK
  type: SDKs
  url: https://github.com/descope/descope-flutter
- group: build
  title: JavaScript / React / Next.js / Vue / Angular / Web Components
  type: SDKs
  url: https://github.com/descope/descope-js
- group: build
  title: Django Plugin
  type: SDKs
  url: https://github.com/descope/django-descope
- group: build
  title: Passport.js Strategy
  type: SDKs
  url: https://github.com/descope/passport-descope
- group: build
  title: WordPress Plugin
  type: Plugins
  url: https://github.com/descope/descope-wordpress
- group: build
  title: descopecli
  type: CLI
  url: https://github.com/descope/descopecli
- group: build
  title: Terraform Provider
  type: Tools
  url: https://github.com/descope/terraform-provider-descope
- group: build
  title: Pulumi Provider
  type: Tools
  url: https://github.com/descope/pulumi-descope
- group: build
  title: Auth Hosting (self-hostable Flows UI)
  type: Tools
  url: https://github.com/descope/auth-hosting
- group: build
  title: VirtualWebAuthn (WebAuthn test tool)
  type: Tools
  url: https://github.com/descope/virtualwebauthn
- group: build
  title: MCP Express
  type: Tools
  url: https://github.com/descope/mcp-express
- group: build
  title: MCP Go
  type: Tools
  url: https://github.com/descope/mcp-go
- group: build
  title: Descope MCP SDKs
  type: Tools
  url: https://github.com/descope/descope-mcp
- group: build
  title: Descope Authentication Skills for AI Agents
  type: Tools
  url: https://github.com/descope/skills
- group: build
  title: Descope Official AI Repository
  type: Tools
  url: https://github.com/descope/ai
- group: build
  title: Generic Migration Tool
  type: Tools
  url: https://github.com/descope/descope-migration
- group: build
  title: Auth0 Migration Tool
  type: Tools
  url: https://github.com/descope/descope-auth0-migration
- group: build
  title: Amazon Cognito Migration Tool
  type: Tools
  url: https://github.com/descope/descope-cognito-migration
- group: build
  title: Firebase Migration Tool
  type: Tools
  url: https://github.com/descope/descope-firebase-migration
- group: build
  title: Keycloak Migration Tool
  type: Tools
  url: https://github.com/descope/descope-keycloak-migration
- group: build
  title: Project CI/CD Template (GitHub Actions)
  type: Tools
  url: https://github.com/descope/project-cicd-template
- group: build
  title: Project CI/CD Template (GitLab)
  type: Tools
  url: https://github.com/descope/project-gitlab-cicd-pipeline
- group: build
  title: AWS SaaS Builder Toolkit Integration
  type: Tools
  url: https://github.com/descope/sbt-aws-descope
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/descope
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/descopeinc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@descopeinc
- group: operate
  title: AuthTown Community
  type: Forums
  url: https://authtown.unstructured.chat
- group: start
  title: ''
  type: Portal
  url: https://www.descope.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.descope.com
- group: commercial
  href: https://artifacts.apis.io/descope/terms/descope-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/descope-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/descope/privacy/descope-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/descope-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/descope/eligibility/descope-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/descope-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/descope/ai-preferences/descope-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/descope-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.descope.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://descope.com/.well-known/agent-skills/index.json
created: '2026-05-25T00:00:00.000Z'
description: Descope is a customer and agentic identity access management (CIAM) platform founded in 2022 by veterans of Sentrigo and Demisto (acquired by Palo Alto Networks). Its signature is drag-and-drop Descope Flows — a visual authentication-flow builder — paired with passwordless methods (passkeys, magic link, OTP, social, biometric), risk-based MFA, SSO/SAML/SCIM, fine-grained authorization, and a growing Agentic Identity Hub that issues scoped OAuth tokens to AI agents and MCP servers. Descope ships SDKs for every mainstream language and framework, a CLI, Terraform/Pulumi providers, self-hostable hosted-auth app, and prebuilt migration tools from Auth0, Cognito, Firebase, and Keycloak. Free tier covers 7,500 MAUs forever; paid tiers start at $249/month.
features:
- Drag-and-drop Descope Flows for designing authentication, signup, MFA, step-up, and account-recovery journeys with no code
- Passwordless authentication — magic links, enchanted links, passkeys/WebAuthn, OTP (email/SMS/voice/IM), nOTP push, TOTP authenticator apps, and Google One Tap
- Social login and OIDC federation with 30+ providers
- SAML 2.0 inbound and outbound SSO with self-service IdP configuration for B2B customers
- WS-Federation IdP support for Microsoft enterprise tenants
- SCIM 2.0 user and group provisioning
- Fine-grained authorization (FGA / ReBAC) modeled after Google Zanzibar with schema, relation, and policy APIs
- Role-based access control with company/project/tag-scoped management keys
- Multi-tenant architecture with delegated admin widgets for B2B customer self-service
- Risk-based / adaptive MFA via flow conditional logic and connectors (reCAPTCHA, Fingerprint, ipQualityScore)
- Step-up authentication for sensitive transactions
- 50+ outbound connectors (HTTP, audit, AWS, Segment, Salesforce, HubSpot, Twilio, SendGrid, Slack, etc.)
- Inbound third-party app OAuth — Descope as an OIDC/OAuth 2.1 authorization server
- Agentic Identity Hub with MCP server registration, per-agent OAuth scopes, and token vaulting for AI agents (Claude, ChatGPT, Cursor, etc.)
- OAuth 2.1, PKCE, JAR (RFC 9101), DPoP, CIBA, and device authorization flows
- Anonymous-to-known user merging
- Account takeover prevention with disposable-email/burner detection (go-free-email-providers)
- Custom domains for hosted authentication pages
- Hosted Flow app (React) with full source available for self-hosting
- Terraform and Pulumi providers for declarative project management
- CLI (`descopecli`) for project snapshot, import, export, and CI/CD pipelines
- Audit log API and analytics API
- Free 7,500 MAU forever tier
finops:
- has_sources: true
  method: derived
  name: Descope Finops
  primary_unit: subscription
  service_category: ''
  slug: descope-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/descope.png
integrations:
- description: SaaS Builder Toolkit integration, Cognito migration, and IAM role assumption from GCP via OIDC GitHub Action.
  name: AWS
- description: Workers-based redirect worker for tenant-level SSO migration.
  name: Cloudflare
- description: Official `terraform-provider-descope` for managing projects, flows, tenants, and SSO declaratively.
  name: Terraform
- description: Official `pulumi-descope` provider.
  name: Pulumi
- description: Descope auth plugin replacing native WordPress login.
  name: WordPress
- description: '`django-descope` plugin for first-class Django auth integration.'
  name: Django
- description: '`passport-descope` strategy for Node.js apps using Passport.'
  name: Passport.js
- description: Client SDKs and Flow web components shipped under `descope-js`.
  name: Next.js / React / Vue / Angular / SvelteKit
- description: 50+ outbound connectors invoked from inside Flows to enrich users, send messages, and stream events.
  name: Salesforce / HubSpot / Segment / Twilio / SendGrid / Slack / S3 / Snowflake
- description: Agentic Identity Hub issues short-lived, scoped tokens to AI agents via MCP server registration and per-agent OAuth.
  name: Anthropic Claude / OpenAI / Cursor / MCP Clients
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.descope.com over HTTP.
  name: Descope MCP Server
  slug: descope
modified: '2026-09-16'
name: Descope
nav: Providers
network: true
overview: 'Descope publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Apps API, Auth API, Custom Attributes API, and 12 more. Tagged areas include Authentication, Identity, CIAM, Passwordless, and Passkeys.


  The Descope catalog on APIs.io includes 1 Spectral governance ruleset.


  Descope''s developer surface includes authentication, developer portal, documentation, getting-started guide, API reference, developer console, signup flow, and 63 more developer resources.'
plans:
- name: Descope Plans Pricing
  plan_count: 4
  slug: descope-plans-pricing
- name: Descope Price Estimates
  plan_count: 0
  slug: descope-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Descope API Rules
  rule_count: 63
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 16
  slug: descope-rules
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.67
  coverage:
    artifact_dirs: 29
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 94.7
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/descope/descope-2026-06-20T175937.png
security:
- kind: authentication
  name: Descope Authentication
  slug: descope-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Descope Domain Security
  slug: descope-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Descope Trust Center
  slug: descope-trust-center
  summary_line: SOC 2, ISO 27001
slug: descope
solutions:
- description: Drop-in B2C authentication with Flows, passwordless methods, and progressive profiling.
  name: Customer Identity (CIAM)
- description: SAML SSO, SCIM, delegated admin, and tenant management for SaaS vendors selling to enterprises.
  name: Workforce-Adjacent B2B Identity
- description: OAuth issuance, MCP server registration, and credential vaulting for AI agents and autonomous workflows.
  name: Agentic Identity
- description: Tooling to lift users off legacy IdPs (Auth0, Cognito, Firebase, Keycloak) onto a modern, passwordless-first platform.
  name: Migration & Modernization
tags:
- Authentication
- Identity
- CIAM
- Passwordless
- Passkeys
- MFA
- SSO
- OAuth
- OpenID Connect
- SAML
- SCIM
- Authorization
- FGA
- Agentic Identity
- MCP
- Identity Federation
use_cases:
- description: Add passwordless sign-up/sign-in (passkeys, magic link, social) to consumer apps with adaptive MFA and account-takeover protection.
  name: B2C Customer Authentication
- description: Let business customers self-serve SAML/OIDC SSO and SCIM provisioning without per-tenant engineering work, using delegated admin widgets.
  name: B2B Enterprise SSO
- description: Migrate users from Auth0, Cognito, Firebase, Keycloak, and other IdPs with prebuilt Python-based migration tools that preserve password hashes where possible.
  name: Auth Migration
- description: Issue scoped OAuth tokens to AI agents and MCP servers using progressive scoping, token vaulting, and per-agent audit trails via the Agentic Identity Hub.
  name: Agentic Identity for AI Agents
- description: Model tenant hierarchies, delegated admin, per-tenant SSO, and tenant-scoped RBAC/FGA from a single Descope project.
  name: Multi-Tenant SaaS
- description: Replace homegrown permission systems with a Zanzibar-style schema, relations, and policies via the FGA Management API.
  name: Fine-Grained Authorization
- description: Native passkey, biometric, and social login in iOS, Android, React Native, and Flutter apps using Descope's mobile SDKs.
  name: Mobile Authentication
- description: Use audit logs, custom message templates, MFA enforcement, and SOC 2 / GDPR controls to satisfy regulated-industry requirements.
  name: Compliance-Driven Auth
website: https://www.descope.com/
---
