---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RunStack API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: RunStack API
  slug: runstack-pro-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/runstack-pro/rules/runstack-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/runstack-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/runstack-pro/json-ld/runstack-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runstack-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/runstack-pro/vocabulary/runstack-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runstack-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runstack-pro/data-model/runstack-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runstack-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/runstack-pro/conformance/runstack-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runstack-pro-conformance.yml
- group: other
  href: https://artifacts.apis.io/runstack-pro/hosts/runstack-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runstack-pro-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://runstack.pro/login
- group: auth
  href: https://artifacts.apis.io/runstack-pro/security/runstack-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runstack-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runstack.pro/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://runstack.pro/developers
- group: docs
  title: ''
  type: Documentation
  url: https://runstack.pro/docs
- group: docs
  title: ''
  type: APIReference
  url: https://runstack.pro/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://runstack.pro/about
- group: operate
  title: ''
  type: Support
  url: https://runstack.pro/support
coverage:
  checked: '2026-11-24'
  detail: The provider's documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://runstack.pro/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: RunStack provides an online catalog of utilities, automations, and clear guides for launching infrastructure quickly. It targets system administrators, DevOps engineers, and developers seeking reproducible environments, offering material cards with descriptions, OS version support, and step‑by‑step guides. Content is free, with optional donations, and the project is maintained by a single DevOps engineer, integrating upstream licenses where applicable.
image: https://runstack.ru/og-default.png
json_schemas:
- name: PostApiV1CheckToolRequest
  property_count: 1
  slug: runstack-pro-post-api-v1-check-tool-request
- name: PostApiV1CheckToolResponse
  property_count: 9
  slug: runstack-pro-post-api-v1-check-tool-response
jsonld:
- class_count: 2
  name: Runstack Pro Context
  property_count: 10
  slug: runstack-pro-context
layout: provider
modified: '2026-11-24'
name: RunStack
nav: Providers
network: true
overview: 'RunStack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DevOps, Infrastructure, Utilities, Automation, and Guides.


  The RunStack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RunStack''s developer surface includes documentation, API reference, getting-started guide, support, and 10 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: RunStack API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: runstack-pro-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 13.2
      score: 4.8
      weight: 0.15
    base: 25.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RunStack Domain Security
  slug: runstack-pro-domain-security
  summary_line: TLSv1.3 · HSTS
slug: runstack-pro
tags:
- DevOps
- Infrastructure
- Utilities
- Automation
- Guides
website: https://runstack.pro/
---
