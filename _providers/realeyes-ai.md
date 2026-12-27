---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://verifeye-face-api-eu.realeyes.ai
  baseurl_source: declared
  description: 'Realeyes API as documented publicly: 30 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Realeyes API
  slug: realeyes-ai-api
artifact_total: 13
asyncapis:
- description: ''
  name: Realeyes Ai Webhooks
  slug: realeyes-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/realeyes-ai/capabilities/realeyes-ai-capability-edges.yml
  title: Realeyes Business Capability Map
  type: CapabilityMap
  url: capabilities/realeyes-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/realeyes-ai/rules/realeyes-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/realeyes-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/realeyes-ai/json-ld/realeyes-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/realeyes-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/realeyes-ai/vocabulary/realeyes-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/realeyes-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/realeyes-ai/asyncapi/realeyes-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/realeyes-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/realeyes-ai/data-model/realeyes-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/realeyes-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://realeyes.ai/security/
- group: auth
  href: https://artifacts.apis.io/realeyes-ai/authentication/realeyes-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realeyes-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/realeyes-ai/conformance/realeyes-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realeyes-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/realeyes-ai/llms/realeyes-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realeyes-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/realeyes-ai/a2a/realeyes-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/realeyes-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/realeyes-ai/well-known/realeyes-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realeyes-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/realeyes-ai/hosts/realeyes-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realeyes-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/realeyes-ai/vendors/realeyes-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realeyes-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://realeyes.ai/blog/sign-up-with-liveness-detection/
- group: auth
  title: ''
  type: Security
  url: https://realeyes.ai/security/
- group: auth
  href: https://artifacts.apis.io/realeyes-ai/security/realeyes-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/realeyes-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/realeyes-ai/security/realeyes-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realeyes-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realeyes.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://verifeye-docs.realeyes.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://verifeye-docs.realeyes.ai/verifeye-apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://realeyes.ai/platform/
- group: operate
  title: ''
  type: Support
  url: https://realeyes.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://realeyes.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realeyes.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realeyes.ai/terms-for-customers/
created: '2026-11-22'
description: Realeyes provides human verification technology that distinguishes real humans from bots, deepfakes, and synthetic accounts. Their VerifEye platform offers APIs and SDKs to integrate human validation into financial services, social platforms, and other online applications, helping reduce fraud, improve security, and ensure authentic user interactions. The company emphasizes privacy, data licensing, and ethical AI, offering region‑specific endpoints and a developer console for API key management.
image: https://realeyes.ai/wp-content/uploads/2025/11/Verify_Age-art2.jpg
json_schemas:
- name: DeleteV1VerificationDeleteResponse
  property_count: 5
  slug: realeyes-ai-delete-v1-verification-delete-response
- name: PostV1VerificationCreateOrUpdateRequest
  property_count: 2
  slug: realeyes-ai-post-v1-verification-create-or-update-request
- name: PostV1VerificationCreateRequest
  property_count: 2
  slug: realeyes-ai-post-v1-verification-create-request
- name: PostV1VerificationCreateSessionResponse
  property_count: 23
  slug: realeyes-ai-post-v1-verification-create-session-response
- name: PutV1VerificationUpdateRequest
  property_count: 3
  slug: realeyes-ai-put-v1-verification-update-request
- name: PutV1VerificationUpdateResponse
  property_count: 5
  slug: realeyes-ai-put-v1-verification-update-response
jsonld:
- class_count: 35
  name: Realeyes Ai Context
  property_count: 52
  slug: realeyes-ai-context
layout: provider
modified: '2026-11-22'
name: Realeyes
nav: Providers
network: true
overview: 'Realeyes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Human Verification, Artificial Intelligence, Fraud Prevention, API Platform, and Realeyes.


  The Realeyes catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Realeyes'' developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, support, engineering blog, and 19 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Realeyes API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: realeyes-ai-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 40.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Realeyes Authentication
  slug: realeyes-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Realeyes Domain Security
  slug: realeyes-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Realeyes Trust Center
  slug: realeyes-ai-trust-center
  summary_line: SOC 2, GDPR
slug: realeyes-ai
tags:
- Human Verification
- Artificial Intelligence
- Fraud Prevention
- API Platform
- Realeyes
website: https://realeyes.ai/
---
