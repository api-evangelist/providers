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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
  score: 20.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatically create surveys, launch them to targeted audiences, and export responses.
  name: Chorus Research REST API
  slug: chorus-research-rest-api
- baseURL: https://api.chorusresearch.io
  baseurl_source: declared
  conformant_ops: 1
  description: 'chorusresearch-io API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: chorusresearch-io API
  slug: chorusresearch-io-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/chorusresearch-io/capabilities/chorusresearch-io-capability-edges.yml
  title: chorusresearch-io Business Capability Map
  type: CapabilityMap
  url: capabilities/chorusresearch-io-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/chorusresearch-io/rate-limits/chorusresearch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chorusresearch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chorusresearch-io/plans/chorusresearch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chorusresearch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chorusresearch-io/rules/chorusresearch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chorusresearch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chorusresearch-io/json-ld/chorusresearch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chorusresearch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chorusresearch-io/vocabulary/chorusresearch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chorusresearch-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chorusresearch-io/data-model/chorusresearch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chorusresearch-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/chorusresearch-io/conventions/chorusresearch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chorusresearch-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chorusresearch-io/authentication/chorusresearch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chorusresearch-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/chorusresearch-io/errors/chorusresearch-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chorusresearch-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chorusresearch-io/conformance/chorusresearch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chorusresearch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chorusresearch-io/llms/chorusresearch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chorusresearch-io-llms.txt
- group: other
  href: https://artifacts.apis.io/chorusresearch-io/hosts/chorusresearch-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chorusresearch-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/chorusresearch-io/vendors/chorusresearch-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chorusresearch-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chorusresearch.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chorusresearch.io/legal/privacy
- group: auth
  href: https://artifacts.apis.io/chorusresearch-io/security/chorusresearch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chorusresearch-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://chorusresearch.io/docs/guide
- group: docs
  title: ''
  type: APIReference
  url: https://chorusresearch.io/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.chorusresearch.io
- group: start
  title: ''
  type: GettingStarted
  url: https://chorusresearch.io/docs/guide
- group: company
  title: ''
  type: Blog
  url: https://chorusresearch.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.chorusresearch.io
- group: company
  title: ''
  type: Website
  url: https://chorusresearch.io/
- group: commercial
  href: https://artifacts.apis.io/chorusresearch-io/terms/chorusresearch-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chorusresearch-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chorusresearch-io/privacy/chorusresearch-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chorusresearch-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chorusresearch-io/eligibility/chorusresearch-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chorusresearch-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chorusresearch-io/data-license/chorusresearch-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chorusresearch-io-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: OpenAPI spec at https://api.chorusresearch.io/openapi.json returns 401 Unauthorized, indicating the contract is behind authentication.
  evidence:
  - status: 401
    url: https://api.chorusresearch.io/openapi.json
  reason: auth-required
  state: gated
created: '2026-10-30'
description: Chorus Research is an AI-native survey platform that enables users to create surveys via a conversational AI assistant, launch them to real respondents, and retrieve automated analysis. It provides a Machine-Readable Control Protocol (MCP) and a REST API for programmatic integration, as well as a web app for manual operation, streamlining research workflows for businesses and developers.
image: https://chorusresearch.io/og-default.png
json_schemas:
- name: GetAudiencesIdResponse
  property_count: 9
  slug: chorusresearch-io-get-audiences-id-response
- name: GetSurveysIdResponse
  property_count: 8
  slug: chorusresearch-io-get-surveys-id-response
- name: GetSurveysIdStatusResponse
  property_count: 8
  slug: chorusresearch-io-get-surveys-id-status-response
- name: PostPricingEstimateRequest
  property_count: 3
  slug: chorusresearch-io-post-pricing-estimate-request
- name: PostSurveysIdLaunchConfirmResponse
  property_count: 7
  slug: chorusresearch-io-post-surveys-id-launch-confirm-response
- name: PostSurveysRequest
  property_count: 4
  slug: chorusresearch-io-post-surveys-request
jsonld:
- class_count: 16
  name: Chorusresearch Io Context
  property_count: 42
  slug: chorusresearch-io-context
layout: provider
modified: '2026-10-30'
name: chorusresearch-io
nav: Providers
network: true
overview: 'chorusresearch-io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Surveys, Artificial Intelligence, Research, and MCP.


  The chorusresearch-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  chorusresearch-io''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 22 more developer resources.'
plans:
- name: chorusresearch-io Plans Pricing
  plan_count: 1
  slug: chorusresearch-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: chorusresearch-io Rate Limits
  slug: chorusresearch-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: chorusresearch-io API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: chorusresearch-io-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 37.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.59
  coverage:
    artifact_dirs: 38
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chorusresearch-io/chorusresearch-io-2026-11-03T124115.png
security:
- kind: authentication
  name: chorusresearch-io Authentication
  slug: chorusresearch-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: chorusresearch-io Domain Security
  slug: chorusresearch-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: chorusresearch-io
tags:
- Company
- Surveys
- Artificial Intelligence
- Research
- MCP
- Automation
website: https://chorusresearch.io/
---
