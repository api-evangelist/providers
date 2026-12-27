---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.typingdna.com
  baseurl_source: declared
  description: Advanced routes for customisation
  name: TypingDNA Advanced API
  phrasing_intents:
  - id: postSaveById
    intent: Save a user's typing pattern
    question: How do I enroll a new user's typing pattern for authentication?
  - id: postVerifyById
    intent: Verify a user by typing pattern
    question: How do I authenticate a user against their saved typing pattern?
  phrasing_ops: 2
  slug: typingdna-advanced-api
- baseURL: https://api.typingdna.com
  baseurl_source: declared
  description: Optional routes
  name: TypingDNA Optional API
  phrasing_intents:
  - id: postChangeuserById
    intent: Change a user's identifier
    question: How do I rename a user's identifier after they've been created?
  - id: postUserResetProfile
    intent: Reset a user's typing profile
    question: How do I delete a user's typing patterns and reset their profile?
  - id: postOtpSend
    intent: Send a verification code to a user
    question: How do I send a verification code to a user's email or phone without typing verification?
  phrasing_ops: 3
  slug: typingdna-optional-api
- baseURL: https://api.typingdna.com
  baseurl_source: declared
  description: Main routes
  name: TypingDNA Standard API
  phrasing_intents:
  - id: postAutoById
    intent: Enroll or verify a user's typing pattern
    question: How do I enroll a user's typing pattern with TypingDNA?
  - id: getUserById
    intent: Check a user's typing pattern count
    question: How many typing patterns are saved for a user?
  - id: deleteUserById
    intent: Delete a user's typing patterns
    question: How do I remove a user's saved typing patterns?
  - id: postOtpValidate
    intent: Validate a user's one-time code
    question: How do I validate the one-time code a user submitted?
  phrasing_ops: 4
  slug: typingdna-standard-api
artifact_total: 16
collections:
- collection_type: open
  name: TypingDNA - Authentication API Documentation advanced API
  slug: open-typingdna-advanced-api
- collection_type: open
  name: TypingDNA - Authentication API Documentation advanced optional API
  slug: open-typingdna-optional-api
- collection_type: open
  name: TypingDNA - Authentication API Documentation advanced standard API
  slug: open-typingdna-standard-api
common:
- group: commercial
  href: https://artifacts.apis.io/typingdna/plans/typingdna-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/typingdna-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/typingdna/capabilities/typingdna-capability-edges.yml
  title: TypingDNA Business Capability Map
  type: CapabilityMap
  url: capabilities/typingdna-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/typingdna/overlays/typingdna-authentication-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/typingdna-authentication-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/typingdna/security/typingdna-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/typingdna-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/typingdna/security/typingdna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typingdna-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/typingdna/authentication/typingdna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/typingdna-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://typingdna.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.typingdna.com/clients/login
- group: docs
  title: ''
  type: Documentation
  url: https://api.typingdna.com/docs/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.typingdna.com/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.typingdna.com/docs/tutorials.html
- group: operate
  title: ''
  type: Support
  url: https://www.typingdna.com/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.typingdna.com
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.typingdna.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TypingDNA
- group: commercial
  title: ''
  type: Pricing
  url: https://www.typingdna.com/pricing/auth-api
- group: start
  title: ''
  type: SignUp
  url: https://www.typingdna.com/clients/signup
- group: start
  title: ''
  type: Login
  url: https://www.typingdna.com/clients/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.typingdna.com/legal/authentication-API-standard-service-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.typingdna.com/legal/website-privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.typingdna.com
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/collections/48c757074b638c64b350
- group: auth
  title: ''
  type: Compliance
  url: https://www.typingdna.com/pricing/auth-api
- group: build
  href: https://artifacts.apis.io/typingdna/packages/typingdna-packages.yml
  title: ''
  type: Packages
  url: packages/typingdna-packages.yml
- group: build
  href: https://artifacts.apis.io/typingdna/packages/typingdna-packages.yml
  title: ''
  type: SDKs
  url: packages/typingdna-packages.yml
- group: agent
  href: https://artifacts.apis.io/typingdna/well-known/typingdna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/typingdna-well-known.yml
- group: other
  href: https://artifacts.apis.io/typingdna/well-known/typingdna-verify-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/typingdna-verify-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/typingdna/mcp/typingdna-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/typingdna-mcp.yml
- group: agent
  href: https://artifacts.apis.io/typingdna/llms/typingdna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typingdna-llms.txt
- group: design
  href: https://artifacts.apis.io/typingdna/conformance/typingdna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/typingdna-conformance.yml
- group: design
  href: https://artifacts.apis.io/typingdna/errors/typingdna-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/typingdna-problem-types.yml
- group: design
  href: https://artifacts.apis.io/typingdna/lifecycle/typingdna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/typingdna-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/typingdna/scopes/typingdna-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/typingdna-scopes.yml
- group: start
  href: https://artifacts.apis.io/typingdna/sandbox/typingdna-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/typingdna-sandbox.yml
- group: design
  href: https://artifacts.apis.io/typingdna/conventions/typingdna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/typingdna-conventions.yml
- group: design
  href: https://artifacts.apis.io/typingdna/components/typingdna-components.yml
  title: ''
  type: Components
  url: components/typingdna-components.yml
- group: design
  href: https://artifacts.apis.io/typingdna/data-model/typingdna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/typingdna-data-model.yml
- group: agent
  href: https://artifacts.apis.io/typingdna/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/typingdna/compliance/typingdna-compliance.yml
  title: ''
  type: Attestations
  url: compliance/typingdna-compliance.yml
created: '2026-07-17'
description: TypingDNA provides AI-based typing biometrics authentication, recognizing people by how they type on desktop and mobile keyboards. Its RESTful Authentication API enrolls and verifies typing patterns for fraud prevention, account-sharing detection and passwordless second factors, while Verify 2FA replaces SMS/email one-time codes with typing verification — standalone or as an OIDC authentication method for Okta, Ping Identity and Microsoft Entra ID. TypingDNA is certified for ISO 27001, ISO 27017 and ISO 27018.
finops:
- has_sources: true
  method: derived
  name: TypingDNA Finops
  primary_unit: user
  service_category: ''
  slug: typingdna-finops
  template: false
image: https://www.typingdna.com/assets/images/default-meta-image.jpg
layout: provider
modified: '2026-07-21'
name: TypingDNA
nav: Providers
network: true
overview: 'TypingDNA publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: Advanced API, Optional API, and Standard API. Tagged areas include Company, Authentication, Biometrics, Typing Biometrics, and Two-Factor Authentication.


  The TypingDNA catalog on APIs.io includes 1 Spectral governance ruleset.


  TypingDNA''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: TypingDNA Plans Pricing
  plan_count: 3
  slug: typingdna-plans-pricing
- name: TypingDNA Price Estimates
  plan_count: 0
  slug: typingdna-price-estimates
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: TypingDNA API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 4
  slug: typingdna-rules
scopes:
- name: TypingDNA Scopes
  scope_count: 3
  slug: typingdna-scopes
  summary_line: 3 scopes · authorizationCode/refreshToken/deviceCode/jwtBearer
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 17.9
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.59
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 58.8
    developer_ergonomics: 76.2
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 62.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/typingdna/typingdna-2026-08-17T082510.png
security:
- kind: authentication
  name: TypingDNA Authentication
  slug: typingdna-authentication
  summary_line: apiKey/http/openIdConnect · 4 schemes
- kind: domain-security
  name: TypingDNA Domain Security
  slug: typingdna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TypingDNA Trust Center
  slug: typingdna-trust-center
  summary_line: ISO 27001, ISO 27017, ISO 27018
skill_count: 2
skills:
- name: Enroll a user and verify their typing pattern
  slug: typingdna-enroll-and-verify
  url: https://artifacts.apis.io/typingdna/skills/typingdna-enroll-and-verify.md
- name: Add Verify 2FA typing verification to a login
  slug: typingdna-verify-2fa-flow
  url: https://artifacts.apis.io/typingdna/skills/typingdna-verify-2fa-flow.md
slug: typingdna
tags:
- Company
- Authentication
- Biometrics
- Typing Biometrics
- Two-Factor Authentication
- Identity
- Security
- Fraud Prevention
website: https://typingdna.com/
---
