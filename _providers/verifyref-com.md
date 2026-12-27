---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Verify Ref Agentic Access
  operation_count: 28
  slug: verifyref-com-agentic-access
  summary_line: 28 operations · 15 acting
api_count: 1
apis:
- baseURL: https://verifyref.com/api/v1
  baseurl_source: declared
  description: The Account API from Verify Ref, for account.
  name: Verify Ref Account API
  slug: verifyref-com-account-api
- baseURL: https://verifyref.com/api/v1
  baseurl_source: declared
  description: The Checks API from Verify Ref, for checks.
  name: Verify Ref Checks API
  slug: verifyref-com-checks-api
- baseURL: https://verifyref.com/api/v1
  baseurl_source: declared
  description: The Credits API from Verify Ref, for credits.
  name: Verify Ref Credits API
  slug: verifyref-com-credits-api
- baseURL: https://verifyref.com/api/v1
  baseurl_source: declared
  description: The Jobs API from Verify Ref, for jobs.
  name: Verify Ref Jobs API
  slug: verifyref-com-jobs-api
- baseURL: https://verifyref.com/api/v1
  baseurl_source: declared
  description: The Surveys API from Verify Ref, for surveys.
  name: Verify Ref Surveys API
  slug: verifyref-com-surveys-api
- baseURL: https://verifyref.com/api/v1
  baseurl_source: declared
  description: The Talent pool API from Verify Ref, for talent pool.
  name: Verify Ref Talent pool API
  slug: verifyref-com-talent-pool-api
- baseURL: https://verifyref.com/api/v1
  baseurl_source: declared
  description: The Templates API from Verify Ref, for templates.
  name: Verify Ref Templates API
  slug: verifyref-com-templates-api
- baseURL: https://verifyref.com/api/v1
  baseurl_source: declared
  description: The Video interviews API from Verify Ref, for video interviews.
  name: Verify Ref Video interviews API
  slug: verifyref-com-video-interviews-api
- baseURL: https://verifyref.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Verify Ref, for webhooks.
  name: Verify Ref Webhooks API
  slug: verifyref-com-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Verifyref Com Webhooks
  slug: verifyref-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/verifyref-com/capabilities/verifyref-com-capability-edges.yml
  title: Verify Ref Business Capability Map
  type: CapabilityMap
  url: capabilities/verifyref-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/verifyref-com/agentic-access/verifyref-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verifyref-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/verifyref-com/plans/verifyref-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verifyref-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/verifyref-com/rules/verifyref-com-rules.yml
  title: ''
  type: Spectral
  url: rules/verifyref-com-rules.yml
- group: design
  href: https://artifacts.apis.io/verifyref-com/json-ld/verifyref-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verifyref-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/verifyref-com/vocabulary/verifyref-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verifyref-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/verifyref-com/asyncapi/verifyref-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/verifyref-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/verifyref-com/data-model/verifyref-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verifyref-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/verifyref-com/conventions/verifyref-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/verifyref-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/verifyref-com/conventions/verifyref-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verifyref-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/verifyref-com/errors/verifyref-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verifyref-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verifyref-com/conformance/verifyref-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifyref-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verifyref-com/llms/verifyref-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifyref-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/verifyref-com/well-known/verifyref-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verifyref-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/verifyref-com/hosts/verifyref-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifyref-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/verifyref-com/vendors/verifyref-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verifyref-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verifyref.com/terms
- group: operate
  title: ''
  type: Support
  url: https://verifyref.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verifyref.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://verifyref.com/pricing
- group: start
  title: ''
  type: Login
  url: https://verifyref.com/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://verifyref.com/team/api
- group: company
  title: ''
  type: Blog
  url: https://verifyref.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://verifyref.com/docs/api
- group: auth
  href: https://artifacts.apis.io/verifyref-com/authentication/verifyref-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verifyref-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/verifyref-com/security/verifyref-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifyref-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifyref.com/
created: '2026-11-27'
description: Verify Ref provides automated reference checking software for HR and recruiters. It enables email questionnaires, AI sentiment analysis, video interviews, talent pools, and employee surveys, offering credit‑based pricing with no subscription lock‑in. The platform helps companies streamline hiring decisions with high response rates and comprehensive reference data.
image: https://verifyref.com/images/VerifyRefOG.png
json_schemas:
- name: CheckDetailResponse
  property_count: 1
  slug: verifyref-com-check-detail-response
- name: CreateCheckRequest
  property_count: 15
  slug: verifyref-com-create-check-request
- name: CreateSurveyRequest
  property_count: 5
  slug: verifyref-com-create-survey-request
- name: CreateVideoInterviewRequest
  property_count: 5
  slug: verifyref-com-create-video-interview-request
- name: CreateWebhookResponse
  property_count: 2
  slug: verifyref-com-create-webhook-response
- name: PatchCandidateRequest
  property_count: 8
  slug: verifyref-com-patch-candidate-request
jsonld:
- class_count: 21
  name: Verifyref Com Context
  property_count: 53
  slug: verifyref-com-context
layout: provider
modified: '2026-11-27'
name: Verify Ref
nav: Providers
network: true
overview: 'Verify Ref publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Checks API, Credits API, and 6 more. Tagged areas include Reference Checking, Talent Pool, AI Video Interviews, Employee Surveys, and HR Software.


  The Verify Ref catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Verify Ref''s developer surface includes support, pricing, engineering blog, API reference, authentication, and 22 more developer resources.'
plans:
- name: Verify Ref Plans Pricing
  plan_count: 4
  slug: verifyref-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Verify Ref API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: verifyref-com-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.05
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Verify Ref Authentication
  slug: verifyref-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Verify Ref Domain Security
  slug: verifyref-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verifyref-com
tags:
- Reference Checking
- Talent Pool
- AI Video Interviews
- Employee Surveys
- HR Software
- Recruitment Agencies
website: https://verifyref.com/
---
