---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Doximity Agentic Access
  operation_count: 10
  slug: doximity-agentic-access
  summary_line: 10 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://auth.doximity.com
  baseurl_source: declared
  conformant_ops: 0
  description: Identity and discovery endpoints
  name: Doximity OpenID Connect API
  phrasing_intents:
  - id: userinfo
    intent: Get the signed-in member's identity claims
    question: How do I get the authenticated member's name and email from the access token?
  - id: logout
    intent: End the Doximity session
    question: How do I log a member out of the app?
  - id: sessionState
    intent: Check the OP session state
    question: How do I tell whether the member's session is still active?
  - id: openidConfiguration
    intent: Get the OpenID Connect discovery document
    question: Where are the OAuth and OpenID Connect endpoints?
  - id: jwks
    intent: Get the JWKS for id_token signatures
    question: Where do I get the keys to verify id_token signatures?
  phrasing_ops: 5
  slug: doximity-openid-connect-api
- baseURL: https://auth.doximity.com
  baseurl_source: declared
  conformant_ops: 0
  description: OAuth 2.0 authorization and token endpoints
  name: Doximity O Auth API
  phrasing_intents:
  - id: authorize
    intent: Start the authorization code flow with PKCE
    question: How do I begin the authorization code grant with PKCE for a medical professional?
  - id: token
    intent: Exchange an authorization code for tokens
    question: How do I trade an authorization code for access and refresh tokens?
  - id: revoke
    intent: Revoke an access or refresh token
    question: How do I invalidate a medical professional's access token?
  - id: getRateLimit
    intent: Check the current rate-limit status
    question: What are my current rate-limit limits and remaining calls?
  - id: oauthAuthorizationServer
    intent: Get the OAuth 2.0 authorization server metadata
    question: Where can I find the OAuth 2.0 authorization server metadata for PKCE and device code?
  phrasing_ops: 5
  slug: doximity-oauth-api
artifact_total: 14
collections:
- collection_type: open
  name: Doximity 2.0 & OpenID Connect OAuth API
  slug: open-doximity-oauth-api
- collection_type: open
  name: Doximity 2.0 & OAuth OpenID Connect API
  slug: open-doximity-openid-connect-api
common:
- group: company
  title: ''
  type: Blog
  url: https://blog.doximity.com/updates
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.doximity.com/feed
- group: company
  title: ''
  type: Website
  url: https://www.doximity.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.doximity.com/developers/home
- group: docs
  title: ''
  type: Documentation
  url: https://www.doximity.com/developers/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.doximity.com/developers/documentation
- group: start
  title: ''
  type: SignUp
  url: https://www.doximity.com/developers/api_signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doximity
- group: operate
  title: ''
  type: Support
  url: https://support.doximity.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doximity.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doximity.com/clinicians/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.doximity.com/about/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.doximity.com/about/security
- group: docs
  href: https://artifacts.apis.io/doximity/openapi/_original/doximity-oauth-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/doximity-oauth-openapi.yml
- group: auth
  href: https://artifacts.apis.io/doximity/authentication/doximity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doximity-authentication.yml
- group: auth
  href: https://artifacts.apis.io/doximity/scopes/doximity-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/doximity-scopes.yml
- group: agent
  href: https://artifacts.apis.io/doximity/well-known/doximity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doximity-well-known.yml
- group: auth
  href: https://artifacts.apis.io/doximity/well-known/doximity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doximity-security.txt
- group: build
  href: https://artifacts.apis.io/doximity/packages/doximity-packages.yml
  title: ''
  type: Packages
  url: packages/doximity-packages.yml
- group: build
  href: https://artifacts.apis.io/doximity/packages/doximity-packages.yml
  title: ''
  type: SDKs
  url: packages/doximity-packages.yml
- group: agent
  href: https://artifacts.apis.io/doximity/mcp/doximity-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/doximity-mcp.yml
- group: agent
  href: https://artifacts.apis.io/doximity/llms/doximity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doximity-llms.txt
- group: other
  href: https://artifacts.apis.io/doximity/overlays/doximity-oauth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/doximity-oauth-overlay.yaml
- group: design
  href: https://artifacts.apis.io/doximity/conformance/doximity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doximity-conformance.yml
- group: design
  href: https://artifacts.apis.io/doximity/errors/doximity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doximity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doximity/lifecycle/doximity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/doximity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/doximity/conventions/doximity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doximity-conventions.yml
- group: design
  href: https://artifacts.apis.io/doximity/data-model/doximity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doximity-data-model.yml
- group: operate
  href: https://artifacts.apis.io/doximity/rate-limits/doximity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doximity-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/doximity/security/doximity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doximity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/doximity/security/doximity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/doximity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/doximity/security/doximity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doximity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/doximity/agentic-access/doximity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doximity-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/doximity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/doximity/terms/doximity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doximity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doximity/privacy/doximity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doximity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doximity/compliance/doximity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/doximity-compliance.yml
- group: other
  href: https://artifacts.apis.io/doximity/eligibility/doximity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doximity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doximity/ai-preferences/doximity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doximity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doximity/data-license/doximity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doximity-data-license.yml
created: '2026-07-17'
description: Doximity is the leading digital platform for U.S. medical professionals, used by the majority of physicians and a large share of nurse practitioners and physician assistants. Its public developer surface is an OAuth 2.0 and OpenID Connect identity API hosted at auth.doximity.com that lets third-party applications verify and identify Doximity members against the Doximity medical database, request a curated set of profile claims (name, credentials, specialty, email, office, and more), and reduce registration friction. Doximity also ships the Doximity Dialer SDKs for iOS and Android so partner apps can place HIPAA-secure calls that mask the caller's personal number, plus a Share Button and Registration integration. Authentication uses the Authorization Code grant with mandatory PKCE, refresh tokens, and device_code, and the platform is SOC 2 Type 2 and HIPAA/HITECH certified. This profile was enriched by the API Evangelist pipeline from Doximity's public developer documentation
  and OpenID Connect discovery metadata.
image: https://www.doximity.com/img/logos/doximity-logo.png
layout: provider
modified: '2026-10-06'
name: Doximity
nav: Providers
network: true
overview: 'Doximity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: OpenID Connect API and O Auth API. Tagged areas include Company, Health Tech, Identity, OAuth, and OpenID Connect.


  The Doximity catalog on APIs.io includes 1 Spectral governance ruleset.


  Doximity''s developer surface includes engineering blog, documentation, getting-started guide, signup flow, support, authentication, and 34 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 1
  name: Doximity Rate Limits
  slug: doximity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Doximity API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: doximity-rules
scopes:
- name: Doximity Scopes
  scope_count: 21
  slug: doximity-scopes
  summary_line: 21 scopes · authorizationCode
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 12.1
      score: 37.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.14
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 48.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 37.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/doximity/doximity-2026-07-25T212328.png
security:
- kind: authentication
  name: Doximity Authentication
  slug: doximity-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Doximity Domain Security
  slug: doximity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Doximity Vulnerability Disclosure
  slug: doximity-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Doximity Trust Center
  slug: doximity-trust-center
  summary_line: SOC 2 Type 2, SOC 3, HIPAA, HITECH
skill_count: 2
skills:
- name: Refresh and revoke a Doximity session
  slug: doximity-refresh-and-revoke
  url: https://artifacts.apis.io/doximity/skills/doximity-refresh-and-revoke.md
- name: Verify and identify a Doximity member
  slug: doximity-verify-member
  url: https://artifacts.apis.io/doximity/skills/doximity-verify-member.md
slug: doximity
tags:
- Company
- Health Tech
- Identity
- OAuth
- OpenID Connect
- Authentication
- Physician Network
- Healthcare
- SSO
- Verification
website: https://www.doximity.com
---
