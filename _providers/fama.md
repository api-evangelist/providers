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
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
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
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Fama Agentic Access
  operation_count: 26
  slug: fama-agentic-access
  summary_line: 26 operations · 2 acting
api_count: 3
apis:
- description: v2 REST API for submitting candidate screening checks and retrieving report findings (person, profiles, posts, web content, summary, and signed PDF). Bearer-token auth; report completion via HTTP call
  name: Fama REST API
  slug: fama-rest-api
- baseURL: https://public-api.fama.io
  baseurl_source: declared
  description: The Public Endpoints API from Fama — 11 operation(s) for public endpoints.
  name: Fama Public Endpoints API
  phrasing_intents:
  - id: get_check_types_api_checkTypes_get
    intent: List check types
    question: What check types can I run on a person?
  - id: get_company_api_company_get
    intent: Look up a company by username
    question: How do I find a company's details from a username?
  - id: get_flag_kit_all_api_flagKits_all_get
    intent: List flag kits for a company
    question: Which flag kits are available for a company?
  - id: create_person_api_person_post
    intent: Create a person record
    question: How do I add a new person to a company's records?
  - id: get_person_api_person__report_id__get
    intent: Get a person's basic record
    question: What basic details are stored for a person?
  - id: get_person_all_api_person__report_id__all_get
    intent: Get a person's full record
    question: Can I see everything on a person's full record?
  - id: get_person_posts_api_person__report_id__post_get
    intent: List a person's posts
    question: Which posts has a person made?
  - id: get_person_profiles_api_person__report_id__profile_get
    intent: List a person's profiles
    question: What profiles exist for a person?
  phrasing_ops: 11
  slug: fama-public-endpoints-api
- baseURL: https://public-api.fama.io
  baseurl_source: declared
  description: endpoints intended for direct use
  name: Fama Public API
  phrasing_intents:
  - id: _get_behavior_kit_behavior_kit__behavior_kit_uuid__get
    intent: Get a behavior kit
    question: What behaviors and keyword groups are in a behavior kit?
  - id: _get_check_type_check_type__check_type_uuid__get
    intent: Get a check type
    question: What SLA and item sources does a check type have?
  - id: _get_company_company__company_uuid__get
    intent: Get a company
    question: What is the parent company of a company?
  - id: _request_check_company__company_uuid__check_post
    intent: Request a check
    question: How do I request a background check on a person?
  - id: _check_status_company__company_uuid__check_get
    intent: List a company's checks
    question: Which checks have I run on a company?
  - id: _get_me_me_get
    intent: Get the authenticated user
    question: Is my bearer token valid and associated with an active user?
  - id: _get_my_behavior_kits_my_behavior_kits_get
    intent: List my behavior kits
    question: Which behavior kits can I use?
  - id: _get_my_check_types_my_check_types_get
    intent: List my check types
    question: Which check types are available to me?
  phrasing_ops: 14
  slug: fama-publicapi-api
- baseURL: https://public-api.fama.io
  baseurl_source: declared
  description: The Report API from Fama — 1 operation(s) for report.
  name: Fama Report API
  phrasing_intents:
  - id: get_my_companies_my_companies_get
    intent: List companies available to my account
    question: Which companies can I report on?
  phrasing_ops: 1
  slug: fama-report-api
artifact_total: 19
asyncapis:
- description: ''
  name: Fama Webhooks
  slug: fama-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/fama/finops/fama-finops.yml
  title: ''
  type: FinOps
  url: finops/fama-finops.yml
- group: other
  href: https://artifacts.apis.io/fama/overlays/fama-public-endpoints-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fama-public-endpoints-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fama/capabilities/fama-capability-edges.yml
  title: Fama Business Capability Map
  type: CapabilityMap
  url: capabilities/fama-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fama/agentic-access/fama-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fama-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fama/rules/fama-rules.yml
  title: ''
  type: Spectral
  url: rules/fama-rules.yml
- group: design
  href: https://artifacts.apis.io/fama/json-ld/fama-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fama-context.jsonld
- group: design
  href: https://artifacts.apis.io/fama/vocabulary/fama-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fama-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fama/errors/fama-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fama-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/fama/well-known/fama-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fama-well-known.yml
- group: other
  href: https://artifacts.apis.io/fama/hosts/fama-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fama-hosts.yml
- group: other
  href: https://artifacts.apis.io/fama/vendors/fama-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fama-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fama.io/terms-and-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://fama.io/press
- group: commercial
  href: https://artifacts.apis.io/fama/plans/fama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fama-plans-pricing.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.fama.io
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fama.io
- group: docs
  title: ''
  type: APIReference
  url: https://developer.fama.io/reference/fama-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fama.io/reference/api-token
- group: operate
  title: ''
  type: Support
  url: https://fama.io/contact
- group: company
  title: ''
  type: Blog
  url: https://fama.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fama.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.fama.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fama.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fama.io
- group: agent
  href: https://artifacts.apis.io/fama/llms/fama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fama-llms.txt
- group: auth
  href: https://artifacts.apis.io/fama/authentication/fama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fama-authentication.yml
- group: operate
  href: https://artifacts.apis.io/fama/rate-limits/fama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fama-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fama/errors/fama-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fama-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fama/conventions/fama-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fama-conventions.yml
- group: design
  href: https://artifacts.apis.io/fama/lifecycle/fama-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fama-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/fama/lifecycle/fama-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fama-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fama/asyncapi/fama-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fama-webhooks.yml
- group: start
  href: https://artifacts.apis.io/fama/sandbox/fama-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fama-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/fama/mcp/fama-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fama-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fama/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fama/data-model/fama-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fama-data-model.yml
- group: design
  href: https://artifacts.apis.io/fama/conformance/fama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fama-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.fama.io/
- group: auth
  href: https://artifacts.apis.io/fama/security/fama-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fama-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fama/security/fama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fama-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fama.io
- group: commercial
  href: https://artifacts.apis.io/fama/terms/fama-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fama-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fama/privacy/fama-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fama-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fama/eligibility/fama-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fama-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fama/data-license/fama-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fama-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: All OpenAPI endpoints return 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://public-api.fama.io/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Fama is an AI-powered social media and online screening platform for employment decisions. Its REST API lets HR platforms and background-screening providers submit candidate checks and retrieve behavioral findings — flagged posts, web content, and social profiles — mapped to workplace-misconduct categories across 30+ languages while filtering out protected-class information for EEOC/FCRA-aligned adjudication. Reports are delivered via completion callbacks or polling as JSON or a signed PDF, powering pre-employment screening (Fama Plus), comprehensive candidate assessment (Fama 360), and ongoing employee monitoring (Fama Pulse).
finops:
- has_sources: true
  method: derived
  name: Fama Finops
  primary_unit: report (1 candidate)
  service_category: ''
  slug: fama-finops
  template: false
image: https://cdn.prod.website-files.com/63ea1ecaf41aeda5d5045103/6622b457a4c9d4fde1e2a424_Fama%20Open%20Graph%20Image%202%201200%20x%20630.svg
json_schemas:
- name: CheckRequest
  property_count: 6
  slug: fama-check-request
- name: CheckResponse
  property_count: 2
  slug: fama-check-response
- name: CheckStatus
  property_count: 10
  slug: fama-check-status
jsonld:
- class_count: 22
  name: Fama Context
  property_count: 63
  slug: fama-context
layout: provider
modified: '2026-07-19'
name: Fama
nav: Providers
network: true
overview: 'Fama publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Public Endpoints API, Public API, Report API, and 1 more. Tagged areas include Company, Employment Screening, Background Checks, Human Resources, and Social Media.


  The Fama catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fama''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Fama Plans Pricing
  plan_count: 2
  slug: fama-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Fama Rate Limits
  slug: fama-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Fama API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: fama-rules
score:
  band: exemplar
  composite: 67.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 18.8
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.45
  coverage:
    artifact_dirs: 46
    catalog_earned: 84.8
    catalog_earned_first_party: 16.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 77.8
    developer_ergonomics: 64.5
    discoverability: 80.4
    operational_transparency: 45.2
  previous_composite: 67.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fama/fama-2026-07-25T214205.png
security:
- kind: authentication
  name: Fama Authentication
  slug: fama-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Fama Domain Security
  slug: fama-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fama Trust Center
  slug: fama-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: review-fama-report-findings
  slug: fama-review-report-findings
  url: https://artifacts.apis.io/fama/skills/fama-review-report-findings.md
- name: run-a-fama-screening-check-and-retrieve-the-report
  slug: fama-run-screening-check
  url: https://artifacts.apis.io/fama/skills/fama-run-screening-check.md
slug: fama
tags:
- Company
- Employment Screening
- Background Checks
- Human Resources
- Social Media
- Risk Management
- Compliance
- Artificial Intelligence
website: https://fama.io
---
