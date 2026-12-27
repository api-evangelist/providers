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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Login.gov Agentic Access
  operation_count: 9
  slug: login-gov-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 2
apis:
- baseURL: https://secure.login.gov
  baseurl_source: declared
  description: SAML SSO request endpoint.
  name: Login.gov Authentication API
  phrasing_intents:
  - id: samlSso
    intent: Start a SAML SSO login
    question: How do I send a user to Login.gov to log in with SAML?
  phrasing_ops: 1
  slug: login-gov-authentication-api
- baseURL: https://secure.login.gov
  baseurl_source: declared
  description: OAuth 2.0 authorization endpoint where the user authenticates.
  name: Login.gov Authorization API
  phrasing_intents:
  - id: authorize
    intent: Start the OIDC authorization code flow
    question: How does a relying party begin the OpenID Connect authorization code flow?
  phrasing_ops: 1
  slug: login-gov-authorization-api
- baseURL: https://secure.login.gov
  baseurl_source: declared
  conformant_ops: 2
  description: OIDC discovery and public key endpoints.
  name: Login.gov Discovery API
  phrasing_intents:
  - id: getOpenidConfiguration
    intent: Get the OpenID Connect discovery document
    question: Where are the OpenID Connect endpoints, scopes and claims supported by Login.gov?
  - id: getJwks
    intent: Get the public signing keys for OpenID Connect
    question: Where do I get the public keys to verify Login.gov ID tokens?
  phrasing_ops: 2
  slug: login-gov-discovery-api
- baseURL: https://secure.login.gov
  baseurl_source: declared
  description: RP-initiated logout and session termination.
  name: Login.gov Logout API
  phrasing_intents:
  - id: logout
    intent: End the user's Login.gov session
    question: How do I log a user out of Login.gov from my relying party?
  - id: samlSlo
    intent: End the user's session from a SAML logout request
    question: How do I send a SAML logout request to end a user's session?
  phrasing_ops: 2
  slug: login-gov-logout-api
- baseURL: https://secure.login.gov
  baseurl_source: declared
  description: SAML 2.0 IdP metadata.
  name: Login.gov Metadata API
  phrasing_intents:
  - id: getSamlMetadata
    intent: Get the SAML 2.0 identity provider metadata
    question: Where do I get the SAML 2.0 metadata for Login.gov?
  phrasing_ops: 1
  slug: login-gov-metadata-api
- baseURL: https://secure.login.gov
  baseurl_source: declared
  description: Token exchange using private_key_jwt or PKCE.
  name: Login.gov Token API
  phrasing_intents:
  - id: exchangeToken
    intent: Exchange an authorization code for tokens
    question: How does a web app turn an authorization code into an access and ID token?
  phrasing_ops: 1
  slug: login-gov-token-api
- baseURL: https://secure.login.gov
  baseurl_source: declared
  description: User attribute retrieval with a bearer access token.
  name: Login.gov User Info API
  phrasing_intents:
  - id: getUserInfo
    intent: Get attributes of the signed-in user
    question: What attributes did the user consent to share during login?
  phrasing_ops: 1
  slug: login-gov-user-info-api
artifact_total: 44
collections:
- collection_type: open
  name: Login.gov OpenID Connect Authentication API
  slug: open-login-gov-authentication-api
- collection_type: open
  name: Login.gov OpenID Connect Authentication Authorization API
  slug: open-login-gov-authorization-api
- collection_type: open
  name: Login.gov OpenID Connect Authentication Discovery API
  slug: open-login-gov-discovery-api
- collection_type: open
  name: Login.gov OpenID Connect Authentication Logout API
  slug: open-login-gov-logout-api
- collection_type: open
  name: Login.gov OpenID Connect Authentication Metadata API
  slug: open-login-gov-metadata-api
- collection_type: open
  name: Login.gov OpenID Connect API
  slug: open-login-gov-oidc
- collection_type: open
  name: Login.gov SAML 2.0 API
  slug: open-login-gov-saml
- collection_type: open
  name: Login.gov OpenID Connect Authentication Token API
  slug: open-login-gov-token-api
- collection_type: open
  name: Login.gov OpenID Connect Authentication UserInfo API
  slug: open-login-gov-userinfo-api
common:
- group: other
  href: https://artifacts.apis.io/login-gov/capabilities/login-gov-capability-edges.yml
  title: Login.gov Business Capability Map
  type: CapabilityMap
  url: capabilities/login-gov-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/18F/identity-idp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/18F/identity-idp/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/18F/identity-idp/blob/main/docs/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/18F/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/18F/identity-idp/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/login-gov/agentic-access/login-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/login-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/login-gov/security/login-gov-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/login-gov-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/login-gov/security/login-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/login-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/login-gov/authentication/login-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/login-gov-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.login.gov
- group: start
  title: ''
  type: Portal
  url: https://www.login.gov/partners
- group: docs
  title: ''
  type: Documentation
  url: https://developers.login.gov
- group: start
  title: ''
  type: Signup
  url: https://www.login.gov/partners/get-started/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.login.gov/oidc/getting-started/
- group: start
  title: ''
  type: Sandbox
  url: https://portal.int.identitysandbox.gov
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/18F
- group: build
  title: identity-idp
  type: GitHubRepository
  url: https://github.com/18F/identity-idp
- group: build
  title: identity-oidc-sinatra (sample relying party)
  type: GitHubRepository
  url: https://github.com/18F/identity-oidc-sinatra
- group: build
  title: identity-saml-sinatra (sample relying party)
  type: GitHubRepository
  url: https://github.com/18F/identity-saml-sinatra
- group: operate
  title: ''
  type: StatusPage
  url: https://status.login.gov
- group: company
  title: ''
  type: Blog
  url: https://www.login.gov/about/news/
- group: operate
  title: ''
  type: Contact
  url: https://www.login.gov/contact/
- group: other
  title: ''
  type: BusinessInquiries
  url: https://www.login.gov/partners/business-inquiries/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.login.gov/policy/
- group: other
  title: ''
  type: Accessibility
  url: https://www.login.gov/accessibility/
- group: commercial
  href: https://artifacts.apis.io/login-gov/plans/login-gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/login-gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/login-gov/rate-limits/login-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/login-gov-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/login-gov/vocabulary/login-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/login-gov-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/login-gov/privacy/login-gov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/login-gov-privacy-policy.yml
created: '2026-05-25'
description: Login.gov is the U.S. federal government's secure single sign-on and identity verification service for the public, operated by the General Services Administration's Technology Transformation Services (GSA TTS). Relying parties — federal, and in some cases state and local — federate user authentication to Login.gov via OpenID Connect (iGov profile) or SAML 2.0, with support for IAL1 (auth-only) and IAL2 (identity-verified) assurance and AAL2 multi-factor authentication including phishing-resistant and PIV/CAC authenticators.
examples:
- key_count: 2
  name: Login.gov Token Exchange Example
  slug: login-gov-token-exchange-example
- key_count: 9
  name: Login.gov Userinfo Ial1 Example
  slug: login-gov-userinfo-ial1-example
- key_count: 16
  name: Login.gov Userinfo Ial2 Example
  slug: login-gov-userinfo-ial2-example
features:
- Single account for the public to access participating federal services
- OpenID Connect (iGov profile) and SAML 2.0 federation
- Authorization code flow with private_key_jwt or PKCE; implicit flow not supported
- IAL1 (authentication only) and IAL2 (identity-verified) assurance levels
- AAL2 with TOTP, SMS/voice, push, security keys, PIV/CAC, and platform passkeys
- Phishing-resistant AAL2 variant and HSPD-12 (PIV/CAC) AAL2 variant
- Identity proofing with optional facial-match step
- Self-service Partner Portal (sandbox and production) for client registration and scope/cert management
- JWKS endpoint with at-least-annual key rotation; SAML certs rotated yearly with year-versioned endpoints
- User attributes scoped per OIDC scope/SAML attribute: email, all_emails, name, address, birthdate, phone, SSN, verified_at, locale, x509 subject/issuer/presented
- Built and operated in the open: identity-idp (Ruby on Rails) and sample SP apps published under github.com/18F
- English, Spanish, and French locales
- Section 508 accessibility commitment; published privacy policy and PIA
- Cost-recoverable funding model via Interagency Agreement (IAA); no public rate card
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/login-gov.png
json_schemas:
- name: Login.gov ID Token Claims
  property_count: 11
  slug: login-gov-id-token
- name: Login.gov UserInfo
  property_count: 19
  slug: login-gov-userinfo
jsonld:
- class_count: 29
  name: Login Gov Context
  property_count: 4
  slug: login-gov-context
layout: provider
modified: '2026-09-16'
name: Login.gov
nav: Providers
network: true
overview: 'Login.gov publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Authorization API, Discovery API, and 4 more. Tagged areas include Government, Federal, GSA, Identity, and Authentication.


  The Login.gov catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Login.gov''s developer surface includes authentication, developer portal, documentation, signup flow, getting-started guide, sandbox, engineering blog, and 23 more developer resources.'
plans:
- name: Login.gov Plans Pricing
  plan_count: 2
  slug: login-gov-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Login.gov Rate Limits
  slug: login-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Login.gov — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: login-gov-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Login.gov API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: login-gov-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.6
      facet: regulatory
      mean: 13.3
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.49
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 27.3
    contract_quality: 64.9
    developer_ergonomics: 48.8
    discoverability: 66.1
    operational_transparency: 47.6
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/login-gov/login-gov-2026-06-20T184653.png
security:
- kind: authentication
  name: Login.gov Authentication
  slug: login-gov-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Login.gov Domain Security
  slug: login-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Login.gov Vulnerability Disclosure
  slug: login-gov-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: login-gov
tags:
- Government
- Federal
- GSA
- Identity
- Authentication
- SSO
- OpenID Connect
- SAML
- IAL2
- AAL2
- Identity Federation
website: https://www.login.gov
---
