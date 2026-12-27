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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: n0t1fy-dev Agentic Access
  operation_count: 14
  slug: n0t1fy-dev-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.n0t1fy.dev
  baseurl_source: declared
  description: The health API from n0t1fy-dev — 2 operation(s) for health.
  name: n0t1fy-dev Health API
  phrasing_intents:
  - id: healthz_healthz_get
    intent: Check liveness of the service
    question: Is the service up and running right now?
  - id: readyz_readyz_get
    intent: Check readiness of the service
    question: Is the service ready to accept traffic?
  phrasing_ops: 2
  slug: n0t1fy-dev-health-api
- baseURL: https://api.n0t1fy.dev
  baseurl_source: declared
  description: The keys API from n0t1fy-dev — 1 operation(s) for keys.
  name: n0t1fy-dev Keys API
  phrasing_intents:
  - id: create_test_key_v1_test_keys_post
    intent: Get a test API key without signing in
    question: Can I get a test API key right away without creating an account?
  phrasing_ops: 1
  slug: n0t1fy-dev-keys-api
- baseURL: https://api.n0t1fy.dev
  baseurl_source: declared
  description: The messages API from n0t1fy-dev — 2 operation(s) for messages.
  name: n0t1fy-dev Messages API
  phrasing_intents:
  - id: create_message_route_v1_messages_post
    intent: Send a transactional SMS
    question: How do I send a one-time verification code by SMS?
  - id: get_message_route_v1_messages__message_id__get
    intent: Check an SMS delivery status
    question: Has the verification code I sent been delivered?
  phrasing_ops: 2
  slug: n0t1fy-dev-messages-api
- baseURL: https://api.n0t1fy.dev
  baseurl_source: declared
  description: The verifications API from n0t1fy-dev — 2 operation(s) for verifications.
  name: n0t1fy-dev Verifications API
  phrasing_intents:
  - id: start_verification_route_v1_verifications_post
    intent: Start a phone number verification by SMS
    question: How do I send a six-digit code to a user's phone for verification?
  - id: check_verification_route_v1_verifications__verification_id__check_post
    intent: Check a user's verification code
    question: How do I confirm the code a user typed matches the one they were sent?
  phrasing_ops: 2
  slug: n0t1fy-dev-verifications-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/n0t1fy-dev/capabilities/n0t1fy-dev-capability-edges.yml
  title: n0t1fy-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/n0t1fy-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/n0t1fy-dev/agentic-access/n0t1fy-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/n0t1fy-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/n0t1fy-dev/plans/n0t1fy-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/n0t1fy-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/n0t1fy-dev/rules/n0t1fy-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/n0t1fy-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/n0t1fy-dev/json-ld/n0t1fy-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/n0t1fy-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/n0t1fy-dev/vocabulary/n0t1fy-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/n0t1fy-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/n0t1fy-dev/data-model/n0t1fy-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/n0t1fy-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/n0t1fy-dev/conventions/n0t1fy-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/n0t1fy-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/n0t1fy-dev/conventions/n0t1fy-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/n0t1fy-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/n0t1fy-dev/errors/n0t1fy-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/n0t1fy-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/n0t1fy-dev/conformance/n0t1fy-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/n0t1fy-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/n0t1fy-dev/llms/n0t1fy-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/n0t1fy-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/n0t1fy-dev/hosts/n0t1fy-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/n0t1fy-dev-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://n0t1fy.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://n0t1fy.dev/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/n0t1fy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.n0t1fy.dev`
- group: auth
  href: https://artifacts.apis.io/n0t1fy-dev/authentication/n0t1fy-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/n0t1fy-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/n0t1fy-dev/security/n0t1fy-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/n0t1fy-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://n0t1fy.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://n0t1fy.dev/api
- group: docs
  title: ''
  type: APIReference
  url: https://n0t1fy.dev/api.md
- group: commercial
  title: ''
  type: Pricing
  url: https://n0t1fy.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://n0t1fy.dev/terms
- group: commercial
  href: https://artifacts.apis.io/n0t1fy-dev/terms/n0t1fy-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/n0t1fy-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/n0t1fy-dev/privacy/n0t1fy-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/n0t1fy-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/n0t1fy-dev/eligibility/n0t1fy-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/n0t1fy-dev-eligibility.yml
created: '2026-10-30'
description: Notify (n0t1fy.dev) provides a developer-first transactional SMS API tailored for the Georgian market. It enables sending verification, sign-in, password-reset, and custom messages in both Georgian and English, with honest delivery status reporting and Unicode support. The platform focuses on simplicity, reliability, and compliance, offering clear documentation and transparent pricing for developers building authentication flows and user communications in Georgia.
json_schemas:
- name: ApprovedVerificationResponse
  property_count: 13
  slug: n0t1fy-dev-approved-verification-response
- name: CreateMessageRequest
  property_count: 4
  slug: n0t1fy-dev-create-message-request
- name: HealthResponse
  property_count: 1
  slug: n0t1fy-dev-health-response
- name: MessageResponse
  property_count: 8
  slug: n0t1fy-dev-message-response
- name: ReadinessResponse
  property_count: 2
  slug: n0t1fy-dev-readiness-response
- name: StartVerificationRequest
  property_count: 3
  slug: n0t1fy-dev-start-verification-request
- name: TestKeyResponse
  property_count: 6
  slug: n0t1fy-dev-test-key-response
- name: VerificationResponse
  property_count: 13
  slug: n0t1fy-dev-verification-response
jsonld:
- class_count: 13
  name: N0T1Fy Dev Context
  property_count: 24
  slug: n0t1fy-dev-context
layout: provider
modified: '2026-10-30'
name: n0t1fy-dev
nav: Providers
network: true
overview: 'n0t1fy-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, Keys API, Messages API, and 1 more. Tagged areas include Company, SMS, Georgia, and Transactional.


  The n0t1fy-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  n0t1fy-dev''s developer surface includes authentication, documentation, API reference, pricing, and 23 more developer resources.'
plans:
- name: n0t1fy-dev Plans Pricing
  plan_count: 3
  slug: n0t1fy-dev-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: n0t1fy-dev API Rules
  rule_count: 10
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 0
  slug: n0t1fy-dev-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.0
    catalog_earned_first_party: 12.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 19.7
    contract_quality: 65.1
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/n0t1fy-dev/n0t1fy-dev-2026-11-03T135949.png
security:
- kind: authentication
  name: n0t1fy-dev Authentication
  slug: n0t1fy-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: n0t1fy-dev Domain Security
  slug: n0t1fy-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: n0t1fy-dev
tags:
- Company
- SMS
- Georgia
- Transactional
website: https://n0t1fy.dev/
---
