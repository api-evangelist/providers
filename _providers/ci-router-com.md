---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.ci-router.com
  baseurl_source: declared
  description: CI Router API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: CI Router API
  slug: ci-router-com-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/ci-router-com/plans/ci-router-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ci-router-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ci-router-com/rules/ci-router-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ci-router-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ci-router-com/json-ld/ci-router-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ci-router-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ci-router-com/vocabulary/ci-router-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ci-router-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ci-router-com/data-model/ci-router-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ci-router-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ci-router-com/conformance/ci-router-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ci-router-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ci-router-com/llms/ci-router-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ci-router-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ci-router-com/hosts/ci-router-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ci-router-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ci-router-com/vendors/ci-router-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ci-router-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ci-router.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ci-router.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://ci-router.com/dashboard/login
- group: start
  title: ''
  type: GettingStarted
  url: https://ci-router.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://ci-router.com/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/ci-router-com/security/ci-router-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ci-router-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ci-router.com
- group: docs
  title: ''
  type: Documentation
  url: https://ci-router.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://ci-router.com/pricing
created: '2026-12-12'
description: CI Router provides a platform that enables running GitHub Actions jobs across multiple compute providers using a single runs-on label. It offers price comparison, benchmark data, and usage tracking on a unified bill, helping developers choose optimal providers and manage CI costs efficiently. The service aims to simplify multi-cloud CI workflows and improve visibility into performance and expenses.
image: https://ci-router.com/home/image?v=4d66fee304
json_schemas:
- name: GetV1BillingResponse
  property_count: 6
  slug: ci-router-com-get-v1-billing-response
- name: GetV1CacheUsageResponse
  property_count: 10
  slug: ci-router-com-get-v1-cache-usage-response
- name: PostV1BillingKeepPlanResponse
  property_count: 11
  slug: ci-router-com-post-v1-billing-keep-plan-response
- name: PostV1BillingPlanChangeResponse
  property_count: 11
  slug: ci-router-com-post-v1-billing-plan-change-response
- name: PostV1BillingTopupRequest
  property_count: 2
  slug: ci-router-com-post-v1-billing-topup-request
- name: PutV1BillingAutoTopupRequest
  property_count: 4
  slug: ci-router-com-put-v1-billing-auto-topup-request
jsonld:
- class_count: 60
  name: Ci Router Com Context
  property_count: 94
  slug: ci-router-com-context
layout: provider
modified: '2026-12-12'
name: CI Router
nav: Providers
network: true
overview: 'CI Router is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CI, DevOps, CI/CD, GitHub Actions, and Multi-Cloud.


  The CI Router catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CI Router''s developer surface includes getting-started guide, API reference, documentation, pricing, and 14 more developer resources.'
plans:
- name: CI Router Plans Pricing
  plan_count: 2
  slug: ci-router-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: CI Router API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: ci-router-com-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 35.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CI Router Domain Security
  slug: ci-router-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ci-router-com
tags:
- CI
- DevOps
- CI/CD
- GitHub Actions
- Multi-Cloud
website: https://ci-router.com
---
