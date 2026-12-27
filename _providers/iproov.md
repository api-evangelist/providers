---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: iProov Agentic Access
  operation_count: 12
  slug: iproov-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 1
apis:
- description: 'Machine-to-machine management API for iPortal: a service account exchanges its key and secret (HTTP Basic) at POST /auth/token for a 15-minute JWT, then creates service providers (POST /service-provid'
  name: iPortal API
  slug: iportal-api
- baseURL: https://eu.rp.secure.iproov.me/api/v2
  baseurl_source: declared
  description: Enrol a user with iProov.
  name: iProov Enrol API
  phrasing_intents:
  - id: userEnrolServerToken
    intent: Generate an enrolment token for a new user
    question: How do I get a token for a new user to enrol with my service provider?
  - id: userEnrolImage
    intent: Enrol a user with a trusted photo
    question: Can I enrol a user in the service by uploading a photo they trust?
  - id: userEnrolValidate
    intent: Activate a user after enrolment
    question: How do I activate a user once enrolment is complete?
  phrasing_ops: 3
  slug: iproov-enrol-api
- baseURL: https://eu.rp.secure.iproov.me/api/v2
  baseurl_source: declared
  description: Management
  name: iProov Management API
  phrasing_intents:
  - id: platformAvailable
    intent: Check whether the platform is available
    question: Is the Iproov platform up and responding right now?
  - id: invalidateToken
    intent: Invalidate a claim token
    question: How do I invalidate a claim token so the user can't continue?
  - id: generateToken
    intent: Get an OAuth bearer token for the app
    question: How does my registered application get an OAuth bearer token to call the API without a user?
  phrasing_ops: 3
  slug: iproov-management-api
- baseURL: https://eu.rp.secure.iproov.me/api/v2
  baseurl_source: declared
  description: iProov user management APIs.
  name: iProov User API
  phrasing_intents:
  - id: userGet
    intent: Get a user's persona for a service provider
    question: How do I look up a user's persona for a service provider?
  - id: userUpdate
    intent: Update a user's identifier for a service provider
    question: How do I change a user's identifier for a service provider?
  - id: userDelete
    intent: Delete a user's persona from a service provider
    question: How do I delete a user's persona from a service provider?
  phrasing_ops: 3
  slug: iproov-user-api
- baseURL: https://eu.rp.secure.iproov.me/api/v2
  baseurl_source: declared
  description: Verify an enrolled user with iProov.
  name: iProov Verify API
  phrasing_intents:
  - id: userVerifyServerToken
    intent: Generate a verification token for a user
    question: How do I get a token so a user can verify with my service?
  - id: userVerifyValidate
    intent: Validate a completed verification
    question: How do I confirm a user's verification was successful?
  - id: userVerifyImage
    intent: Verify a user with a trusted photo
    question: Can I verify a user by uploading a photo trusted by my service?
  phrasing_ops: 3
  slug: iproov-verify-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/iproov/capabilities/iproov-capability-edges.yml
  title: iProov Business Capability Map
  type: CapabilityMap
  url: capabilities/iproov-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/iproov/agentic-access/iproov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iproov-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/iproov/rate-limits/iproov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iproov-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/iproov/rules/iproov-rules.yml
  title: ''
  type: Spectral
  url: rules/iproov-rules.yml
- group: design
  href: https://artifacts.apis.io/iproov/json-ld/iproov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iproov-context.jsonld
- group: design
  href: https://artifacts.apis.io/iproov/vocabulary/iproov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iproov-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/iproov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/iproov/data-model/iproov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iproov-data-model.yml
- group: design
  href: https://artifacts.apis.io/iproov/components/iproov-components.yml
  title: ''
  type: Components
  url: components/iproov-components.yml
- group: operate
  href: https://artifacts.apis.io/iproov/changelog/iproov-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/iproov-changelog.yml
- group: design
  href: https://artifacts.apis.io/iproov/conventions/iproov-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iproov-conventions.yml
- group: operate
  href: https://artifacts.apis.io/iproov/lifecycle/iproov-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/iproov-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/iproov/lifecycle/iproov-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/iproov-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/iproov/errors/iproov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iproov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/iproov/conformance/iproov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iproov-conformance.yml
- group: other
  href: https://artifacts.apis.io/iproov/overlays/iproov-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/iproov-rest-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/iproov/llms/iproov-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iproov-llms.txt
- group: agent
  href: https://artifacts.apis.io/iproov/well-known/iproov-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iproov-well-known.yml
- group: other
  href: https://artifacts.apis.io/iproov/hosts/iproov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iproov-hosts.yml
- group: build
  href: https://artifacts.apis.io/iproov/integrations/iproov-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/iproov-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/iproov/vendors/iproov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iproov-vendors.yml
- group: build
  href: https://artifacts.apis.io/iproov/packages/iproov-packages.yml
  title: ''
  type: SDKs
  url: packages/iproov-packages.yml
- group: build
  href: https://artifacts.apis.io/iproov/packages/iproov-packages.yml
  title: ''
  type: Packages
  url: packages/iproov-packages.yml
- group: auth
  href: https://artifacts.apis.io/iproov/authentication/iproov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iproov-authentication.yml
- group: auth
  href: https://artifacts.apis.io/iproov/scopes/iproov-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/iproov-scopes.yml
- group: auth
  href: https://artifacts.apis.io/iproov/security/iproov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iproov-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iproov.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iproov.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.iproov.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://eu.rp.secure.iproov.me/docs.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.iproov.com/
- group: start
  title: ''
  type: Login
  url: https://portal.iproov.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.iproov.com/getting-started/support
- group: design
  title: ''
  type: Lifecycle
  url: https://docs.iproov.com/getting-started/sdk-lifecycle
- group: company
  title: ''
  type: Blog
  url: https://www.iproov.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.iproov.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.iproov.com/leadership
- group: operate
  title: ''
  type: Contact
  url: https://www.iproov.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iProov
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iproov.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iproov.com/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/iproov
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iproov/
- group: commercial
  href: https://artifacts.apis.io/iproov/terms/iproov-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iproov-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iproov/privacy/iproov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iproov-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/iproov/ai-preferences/iproov-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/iproov-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/iproov/data-license/iproov-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iproov-data-license.yml
created: '2026-10-18'
description: 'iProov is a biometric identity verification, onboarding, and authentication company that uses science-based facial liveness detection to protect organizations from deepfakes, identity fraud, and AI-generated attacks. It provides biometric capture, matching, and liveness capabilities for remote onboarding and authentication, delivered through a server REST API and client SDKs for iOS, Android, Web, Flutter, React Native and .NET MAUI, with the iPortal customer portal for configuration. Legal entity: iProov Ltd.'
image: https://www.iproov.com/wp-content/uploads/2024/01/iProov-Approved-Logo-v1.svg
json_schemas:
- name: AuthTokenResponse
  property_count: 4
  slug: iproov-auth-token-response
- name: AvailabilityResponse
  property_count: 1
  slug: iproov-availability-response
- name: ClaimResponse
  property_count: 6
  slug: iproov-claim-response
- name: ClaimValidateRequest
  property_count: 5
  slug: iproov-claim-validate-request
- name: ClaimValidateResponse
  property_count: 10
  slug: iproov-claim-validate-response
- name: EnrolValidateRequest
  property_count: 6
  slug: iproov-enrol-validate-request
- name: InvalidateClaimRequest
  property_count: 1
  slug: iproov-invalidate-claim-request
- name: InvalidateClaimResponse
  property_count: 2
  slug: iproov-invalidate-claim-response
- name: ServerClaimRequest
  property_count: 5
  slug: iproov-server-claim-request
- name: UpdateUserRequest
  property_count: 2
  slug: iproov-update-user-request
- name: UserResponse
  property_count: 5
  slug: iproov-user-response
- name: VerifyResponse
  property_count: 6
  slug: iproov-verify-response
jsonld:
- class_count: 21
  name: Iproov Context
  property_count: 36
  slug: iproov-context
layout: provider
modified: '2026-10-18'
name: iProov
nav: Providers
network: true
overview: 'iProov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Enrol API, Management API, User API, and 2 more. Tagged areas include Company, Biometrics, Identity Verification, Authentication, and Liveness Detection.


  The iProov catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iProov''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, support, engineering blog, and 40 more developer resources.'
plans:
- name: iProov Plans Pricing
  plan_count: 0
  slug: iproov-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: iProov Rate Limits
  slug: iproov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: iProov API Rules
  rule_count: 15
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 0
  slug: iproov-rules
scopes:
- name: iProov Scopes
  scope_count: 2
  slug: iproov-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 17.9
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.79
  coverage:
    artifact_dirs: 42
    catalog_earned: 70.0
    catalog_earned_first_party: 8.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 33.3
    contract_quality: 73.7
    developer_ergonomics: 55.2
    discoverability: 76.8
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/iproov/iproov-2026-11-03T134037.png
security:
- kind: authentication
  name: iProov Authentication
  slug: iproov-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: iProov Domain Security
  slug: iproov-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: iproov-enrol-user
  slug: iproov-enrol-user
  url: https://artifacts.apis.io/iproov/skills/iproov-enrol-user.md
- name: iproov-manage-users
  slug: iproov-manage-users
  url: https://artifacts.apis.io/iproov/skills/iproov-manage-users.md
- name: iproov-trusted-photo
  slug: iproov-trusted-photo
  url: https://artifacts.apis.io/iproov/skills/iproov-trusted-photo.md
- name: iproov-verify-user
  slug: iproov-verify-user
  url: https://artifacts.apis.io/iproov/skills/iproov-verify-user.md
slug: iproov
tags:
- Company
- Biometrics
- Identity Verification
- Authentication
- Liveness Detection
- Face Verification
- Fraud Prevention
- Deepfake Detection
website: https://www.iproov.com
---
