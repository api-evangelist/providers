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
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 22.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Pathwize, providing endpoints to create tasks, prepare data, and retrieve results.
  name: Pathwize API
  slug: pathwize-api
- description: 'Pathwize API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Pathwize API
  slug: gopathwize-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Gopathwize Com Webhooks
  slug: gopathwize-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gopathwize-com/capabilities/gopathwize-com-capability-edges.yml
  title: Pathwize Business Capability Map
  type: CapabilityMap
  url: capabilities/gopathwize-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/gopathwize-com/rules/gopathwize-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gopathwize-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gopathwize-com/json-ld/gopathwize-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gopathwize-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gopathwize-com/vocabulary/gopathwize-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gopathwize-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gopathwize-com/asyncapi/gopathwize-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gopathwize-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gopathwize-com/data-model/gopathwize-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gopathwize-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gopathwize-com/conventions/gopathwize-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gopathwize-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/gopathwize-com/conventions/gopathwize-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gopathwize-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gopathwize-com/authentication/gopathwize-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gopathwize-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gopathwize-com/conformance/gopathwize-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gopathwize-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gopathwize-com/llms/gopathwize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gopathwize-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gopathwize-com/hosts/gopathwize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gopathwize-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gopathwize-com/vendors/gopathwize-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gopathwize-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gopathwize.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.gopathwize.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gopathwize.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://www.gopathwize.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.gopathwize.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.gopathwize.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gopathwize.com/help/getting-started#main
- group: auth
  href: https://artifacts.apis.io/gopathwize-com/security/gopathwize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gopathwize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gopathwize.com/
coverage:
  detail: Documentation page renders HTML but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://www.gopathwize.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Pathwize supplies credential-verified domain experts and a cryptographic provenance trail for every judgment, so AI labs and regulated enterprises can prove how their training and evaluation data was made. It offers a verifiable, EU‑native expert layer for frontier AI, enabling transparent data provenance and compliance across the AI development lifecycle.
image: https://www.gopathwize.com/og.png
json_schemas:
- name: GetApiV1TasksTaskidResponse
  property_count: 13
  slug: gopathwize-com-get-api-v1-tasks-taskid-response
- name: GetApiV1TasksTaskidResultsResponse
  property_count: 13
  slug: gopathwize-com-get-api-v1-tasks-taskid-results-response
- name: GetTasksResponse
  property_count: 13
  slug: gopathwize-com-get-tasks-response
- name: GetTasksTaskidResponse
  property_count: 13
  slug: gopathwize-com-get-tasks-taskid-response
- name: GetTasksTaskidResultsResponse
  property_count: 13
  slug: gopathwize-com-get-tasks-taskid-results-response
- name: PostTasksTaskidItemsRequest
  property_count: 12
  slug: gopathwize-com-post-tasks-taskid-items-request
jsonld:
- class_count: 11
  name: Gopathwize Com Context
  property_count: 36
  slug: gopathwize-com-context
layout: provider
modified: '2026-11-10'
name: Pathwize
nav: Providers
network: true
overview: 'Pathwize is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Provenance, EU Compliance, Expert Network, and Pathwize.


  The Pathwize catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pathwize''s developer surface includes authentication, support, documentation, engineering blog, getting-started guide, and 17 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Pathwize API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: gopathwize-com-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 31.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.23
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 33.2
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gopathwize-com/gopathwize-com-2026-12-08T212930.png
security:
- kind: authentication
  name: Pathwize Authentication
  slug: gopathwize-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pathwize Domain Security
  slug: gopathwize-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gopathwize-com
tags:
- Artificial Intelligence
- Data Provenance
- EU Compliance
- Expert Network
- Pathwize
website: https://gopathwize.com/
---
