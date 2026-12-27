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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 23.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Jobven provides a REST API for accessing real-time job posting data as described in the documentation.
  name: Jobven API
  slug: api
- description: 'Jobven API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Jobven API
  slug: jobven-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Jobven Com Webhooks
  slug: jobven-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/jobven-com/capabilities/jobven-com-capability-edges.yml
  title: Jobven Business Capability Map
  type: CapabilityMap
  url: capabilities/jobven-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/jobven-com/rate-limits/jobven-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jobven-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jobven-com/plans/jobven-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobven-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jobven-com/rules/jobven-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jobven-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jobven-com/json-ld/jobven-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jobven-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jobven-com/vocabulary/jobven-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobven-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jobven-com/asyncapi/jobven-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jobven-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jobven-com/data-model/jobven-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jobven-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/jobven-com/changelog/jobven-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jobven-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/jobven-com/conventions/jobven-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jobven-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jobven-com/authentication/jobven-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobven-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/jobven-com/lifecycle/jobven-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/jobven-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jobven-com/lifecycle/jobven-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jobven-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jobven-com/conformance/jobven-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobven-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobven-com/llms/jobven-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobven-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jobven-com/hosts/jobven-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobven-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobven-com/vendors/jobven-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobven-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://jobven.com/blog/webhooks
- group: docs
  title: ''
  type: APIReference
  url: https://jobven.com/docs/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://jobven.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/jobven-com/security/jobven-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobven-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobven.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jobven.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://jobven.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://jobven.com/blog
- group: operate
  title: ''
  type: Changelog
  url: https://jobven.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://jobven.com/signup
- group: start
  title: ''
  type: Login
  url: https://jobven.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobven.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobven.com/terms
coverage:
  checked: '2026-11-13'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing API host and docs pages.
  evidence:
  - status: 404
    url: https://api.jobven.com/openapi.json
  - status: 404
    url: https://api.jobven.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Jobven provides fresh, structured job postings sourced directly from employer career pages worldwide. By continuously monitoring employer sites, Jobven delivers real-time, AI‑enriched job data that is clean, trustworthy, and ready for integration into job boards, recruiting platforms, analytics tools, and automation workflows. No stale listings, no repost networks – just authentic, up‑to‑date opportunities with rich metadata such as location, salary, skills, and visa sponsorship.
image: https://jobven.com/__og-image__/static/og.png
json_schemas:
- name: GetResponse
  property_count: 2
  slug: jobven-com-get-response
- name: GetV1PublicCompaniesResponse
  property_count: 2
  slug: jobven-com-get-v1-public-companies-response
- name: GetV1PublicCompanyProfilesIdResponse
  property_count: 2
  slug: jobven-com-get-v1-public-company-profiles-id-response
- name: GetV1PublicCompanyProfilesResponse
  property_count: 2
  slug: jobven-com-get-v1-public-company-profiles-response
- name: GetV1PublicJobsIdResponse
  property_count: 1
  slug: jobven-com-get-v1-public-jobs-id-response
- name: PostYourWebhookPathRequest
  property_count: 7
  slug: jobven-com-post-your-webhook-path-request
jsonld:
- class_count: 7
  name: Jobven Com Context
  property_count: 7
  slug: jobven-com-context
layout: provider
modified: '2026-11-13'
name: Jobven
nav: Providers
network: true
overview: 'Jobven is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Job Data, AI Enriched, Real-Time, and Employment.


  The Jobven catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Jobven''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Jobven Plans Pricing
  plan_count: 1
  slug: jobven-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Jobven Rate Limits
  slug: jobven-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Jobven API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: jobven-com-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 18.8
      score: 20.9
      weight: 0.15
    base: 41.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.43
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 16.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 30.9
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 47.6
  previous_composite: 41.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobven-com/jobven-com-2026-12-08T221926.png
security:
- kind: authentication
  name: Jobven Authentication
  slug: jobven-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Jobven Domain Security
  slug: jobven-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jobven-com
tags:
- Job Data
- AI Enriched
- Real-Time
- Employment
website: https://jobven.com/
---
