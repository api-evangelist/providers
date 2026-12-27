---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.secondfactor.ai
  baseurl_source: declared
  description: 'SecondFactor OTP Delivery & Verification API: create verification services, send one-time codes by SMS, WhatsApp, Viber or RCS, verify the code a user typed, read verification status, and run hosted v'
  name: SecondFactor API
  slug: secondfactor-api
artifact_total: 15
asyncapis:
- description: ''
  name: Secondfactor Webhooks
  slug: secondfactor-webhooks
common:
- group: other
  href: https://artifacts.apis.io/secondfactor/capabilities/secondfactor-capability-edges.yml
  title: SecondFactor Business Capability Map
  type: CapabilityMap
  url: capabilities/secondfactor-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/secondfactor/rate-limits/secondfactor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/secondfactor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/secondfactor/plans/secondfactor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secondfactor-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/secondfactor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/secondfactor/rules/secondfactor-rules.yml
  title: ''
  type: Spectral
  url: rules/secondfactor-rules.yml
- group: design
  href: https://artifacts.apis.io/secondfactor/json-ld/secondfactor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/secondfactor-context.jsonld
- group: design
  href: https://artifacts.apis.io/secondfactor/vocabulary/secondfactor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/secondfactor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/secondfactor/data-model/secondfactor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/secondfactor-data-model.yml
- group: design
  href: https://artifacts.apis.io/secondfactor/conventions/secondfactor-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/secondfactor-conventions.yml
- group: design
  href: https://artifacts.apis.io/secondfactor/conventions/secondfactor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/secondfactor-conventions.yml
- group: design
  href: https://artifacts.apis.io/secondfactor/conformance/secondfactor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secondfactor-conformance.yml
- group: build
  href: https://artifacts.apis.io/secondfactor/integrations/secondfactor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/secondfactor-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.secondfactor.ai/
- group: design
  href: https://artifacts.apis.io/secondfactor/asyncapi/secondfactor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/secondfactor-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/secondfactor/authentication/secondfactor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/secondfactor-authentication.yml
- group: design
  href: https://artifacts.apis.io/secondfactor/errors/secondfactor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/secondfactor-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/secondfactor/llms/secondfactor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secondfactor-llms.txt
- group: other
  href: https://artifacts.apis.io/secondfactor/hosts/secondfactor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secondfactor-hosts.yml
- group: other
  href: https://artifacts.apis.io/secondfactor/vendors/secondfactor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/secondfactor-vendors.yml
- group: build
  href: https://artifacts.apis.io/secondfactor/packages/secondfactor-packages.yml
  title: ''
  type: SDKs
  url: packages/secondfactor-packages.yml
- group: build
  href: https://artifacts.apis.io/secondfactor/packages/secondfactor-packages.yml
  title: ''
  type: Packages
  url: packages/secondfactor-packages.yml
- group: auth
  href: https://artifacts.apis.io/secondfactor/security/secondfactor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secondfactor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secondfactor.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.secondfactor.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.secondfactor.ai
- group: operate
  title: ''
  type: Support
  url: https://secondfactor.ai/support
- group: company
  title: ''
  type: Blog
  url: https://secondfactor.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://secondfactor.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.secondfactor.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secondfactor.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secondfactor.ai/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.secondfactor.ai
- group: commercial
  href: https://artifacts.apis.io/secondfactor/terms/secondfactor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/secondfactor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/secondfactor/privacy/secondfactor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/secondfactor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/secondfactor/eligibility/secondfactor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/secondfactor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/secondfactor/data-license/secondfactor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/secondfactor-data-license.yml
created: '2026-10-27'
description: SecondFactor provides an OTP Delivery & Verification API that enables developers to send one‑time passwords via SMS, WhatsApp, Viber, and RCS. The platform intelligently routes messages to the lowest‑cost channel, offers automatic fallback, delivery logs, template management, and a pricing calculator. It aims to reduce authentication costs and improve user experience with a single, multi‑channel API. Documentation, pricing, and support are available online, and the service is trusted by global companies for secure, fast, and affordable OTP delivery.
image: https://secondfactor.ai/assets/og-default.png
json_schemas:
- name: GetV2ServicesServicesidVerificationsVerificationsidResponse
  property_count: 10
  slug: secondfactor-get-v2-services-servicesid-verifications-verificationsid-response
- name: PostV2ServicesResponse
  property_count: 7
  slug: secondfactor-post-v2-services-response
- name: PostV2ServicesServicesidVerificationcheckRequest
  property_count: 2
  slug: secondfactor-post-v2-services-servicesid-verificationcheck-request
- name: PostV2ServicesServicesidVerificationcheckResponse
  property_count: 5
  slug: secondfactor-post-v2-services-servicesid-verificationcheck-response
- name: PostV2ServicesServicesidVerificationsRequest
  property_count: 3
  slug: secondfactor-post-v2-services-servicesid-verifications-request
- name: PostV2ServicesServicesidVerificationsResponse
  property_count: 10
  slug: secondfactor-post-v2-services-servicesid-verifications-response
jsonld:
- class_count: 7
  name: Secondfactor Context
  property_count: 19
  slug: secondfactor-context
layout: provider
modified: '2026-12-03'
name: SecondFactor
nav: Providers
network: true
overview: 'SecondFactor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, OTP, Authentication, Multi-Channel, and Messaging.


  The SecondFactor catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SecondFactor''s developer surface includes getting-started guide, authentication, documentation, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: SecondFactor Plans Pricing
  plan_count: 2
  slug: secondfactor-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: SecondFactor Rate Limits
  slug: secondfactor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: SecondFactor API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: secondfactor-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 47.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.65
  coverage:
    artifact_dirs: 33
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/secondfactor/secondfactor-2026-11-03T142933.png
security:
- kind: authentication
  name: SecondFactor Authentication
  slug: secondfactor-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SecondFactor Domain Security
  slug: secondfactor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: verification
  slug: secondfactor-verification
  url: https://artifacts.apis.io/secondfactor/skills/secondfactor-verification.md
slug: secondfactor
tags:
- Company
- OTP
- Authentication
- Multi-Channel
- Messaging
website: https://secondfactor.ai
---
