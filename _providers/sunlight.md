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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Sunlight''s REST/JSON:API for managing education-spending groups: create groups, invite registered and unregistered users, edit individual member budgets (credits/transactions), list orders, and read t'
  name: Sunlight API
  slug: sunlight-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://sunlight.is
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sunlight.is/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sunlight.is/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sunlight.is/
- group: auth
  href: https://artifacts.apis.io/sunlight/authentication/sunlight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sunlight-authentication.yml
- group: design
  href: https://artifacts.apis.io/sunlight/conventions/sunlight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sunlight-conventions.yml
- group: design
  href: https://artifacts.apis.io/sunlight/errors/sunlight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sunlight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sunlight/data-model/sunlight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sunlight-data-model.yml
- group: design
  href: https://artifacts.apis.io/sunlight/conformance/sunlight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunlight-conformance.yml
- group: design
  href: https://artifacts.apis.io/sunlight/lifecycle/sunlight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sunlight-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sunlight/security/sunlight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunlight-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sunlight/llms/sunlight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunlight-llms.txt
created: '2026-07-17'
description: Sunlight is an educational-spending platform that lets organizations fund learning for their people. Administrators create groups, invite registered or unregistered members, allocate a per-user education budget ("sunlight"), and let members place orders for courses, books and subscriptions from providers such as Amazon and Platzi, while an activity feed tracks what members join and buy. Its REST API is built on the JSON:API specification (media type application/vnd.api+json) with Bearer-token authentication, and exposes groups, group membership and invitations, per-user credit/budget transactions, orders, and activities. Sunlight was backed by Seedcamp and Speedinvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunlight.png
layout: provider
modified: '2026-07-21'
name: Sunlight
nav: Providers
network: true
overview: 'Sunlight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Learning, and Budgeting.


  Sunlight''s developer surface includes documentation, API reference, authentication, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 18.4
      score: 11.3
      weight: 0.15
    base: 16.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 15.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunlight/sunlight-2026-09-02T161141.png
security:
- kind: authentication
  name: Sunlight Authentication
  slug: sunlight-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sunlight Domain Security
  slug: sunlight-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sunlight
tags:
- Company
- Education
- EdTech
- Learning
- Budgeting
- Spending
- Fintech
- JSON:API
- Group
- Order
website: https://sunlight.is
---
