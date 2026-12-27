---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Revenue Orbit.
  name: Revenue Orbit API
  slug: revenue-orbit-api
- baseURL: https://crm.revorbit.com
  baseurl_source: declared
  description: 'Revenue Orbit API as documented publicly: 49 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Revenue Orbit API
  slug: revorbit-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/revorbit-com/capabilities/revorbit-com-capability-edges.yml
  title: Revenue Orbit Business Capability Map
  type: CapabilityMap
  url: capabilities/revorbit-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/revorbit-com/rules/revorbit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/revorbit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/revorbit-com/json-ld/revorbit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/revorbit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/revorbit-com/vocabulary/revorbit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/revorbit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/revorbit-com/data-model/revorbit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revorbit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/revorbit-com/conventions/revorbit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/revorbit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/revorbit-com/authentication/revorbit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revorbit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/revorbit-com/conformance/revorbit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revorbit-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/revorbit-com/hosts/revorbit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revorbit-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revorbit.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.revorbit.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revorbit.com/privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.revorbit.com/getting-started.html
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.revorbit.com/
- group: auth
  href: https://artifacts.apis.io/revorbit-com/security/revorbit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revorbit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revorbit.com/
coverage:
  checked: '2026-11-23'
  detail: API documentation is provided as HTML pages without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://api-docs.revorbit.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Revenue Orbit provides a modern CRM platform designed for technical sales teams. It enables qualification through interview workflows, product configuration, automated follow‑ups, and weighted forecasting, all within a single workspace. The solution offers free usage for up to three users without a credit card, and integrates lead capture, interview logic, and contract management to close deals efficiently. Revenue Orbit aims to eliminate fragmented stacks by unifying qualification, quoting, and contracting processes, helping sales reps focus on selling rather than data entry.
image: https://revorbit.com/og-image.png
json_schemas:
- name: PostApiDealsRequest
  property_count: 14
  slug: revorbit-com-post-api-deals-request
- name: PostDealsIdTasksRequest
  property_count: 9
  slug: revorbit-com-post-deals-id-tasks-request
- name: PostDealsRequest
  property_count: 14
  slug: revorbit-com-post-deals-request
- name: PutApiDealsIdRequest
  property_count: 14
  slug: revorbit-com-put-api-deals-id-request
- name: PutDealsIdRequest
  property_count: 14
  slug: revorbit-com-put-deals-id-request
- name: PutDealsIdTasksTaskidRequest
  property_count: 9
  slug: revorbit-com-put-deals-id-tasks-taskid-request
jsonld:
- class_count: 44
  name: Revorbit Com Context
  property_count: 43
  slug: revorbit-com-context
layout: provider
modified: '2026-11-23'
name: Revenue Orbit
nav: Providers
network: true
overview: 'Revenue Orbit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Sales, Automation, Software-as-a-Service, and Revenue.


  The Revenue Orbit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Revenue Orbit''s developer surface includes authentication, support, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Revenue Orbit API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: revorbit-com-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 26.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.42
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Revenue Orbit Authentication
  slug: revorbit-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Revenue Orbit Domain Security
  slug: revorbit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revorbit-com
tags:
- CRM
- Sales
- Automation
- Software-as-a-Service
- Revenue
website: https://revorbit.com/
---
