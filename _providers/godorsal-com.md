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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 26.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Dorsal platform
  name: Dorsal API
  slug: dorsal-api
- description: 'Dorsal API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Dorsal API
  slug: godorsal-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/godorsal-com/rules/godorsal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/godorsal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/godorsal-com/json-ld/godorsal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/godorsal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/godorsal-com/vocabulary/godorsal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/godorsal-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/godorsal-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/godorsal-com/data-model/godorsal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/godorsal-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/godorsal-com/conformance/godorsal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/godorsal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/godorsal-com/well-known/godorsal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/godorsal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/godorsal-com/hosts/godorsal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/godorsal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/godorsal-com/vendors/godorsal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/godorsal-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/godorsal-com/security/godorsal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/godorsal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://godorsal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://godorsal.com/docs/skill
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://godorsal.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://godorsal.com/terms
coverage:
  checked: '2026-11-10'
  detail: Docs at https://godorsal.com/docs/api are HTML with no OpenAPI or other machine-readable contract
  evidence:
  - status: 200
    url: https://godorsal.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Dorsal is a platform that helps developers build better software by providing AI‑driven coding assistance, showcasing examples from thousands of builders and scientists, and updating daily with new records. It offers a knowledge base, skill documentation, and tools to accelerate development and verification processes.
json_schemas:
- name: PostV1NeighborsRequest
  property_count: 7
  slug: godorsal-com-post-v1-neighbors-request
- name: PostV1NeighborsResponse
  property_count: 1
  slug: godorsal-com-post-v1-neighbors-response
- name: PostV1SetRequest
  property_count: 1
  slug: godorsal-com-post-v1-set-request
- name: PostV1SetResponse
  property_count: 3
  slug: godorsal-com-post-v1-set-response
- name: PostV1SummariesRequest
  property_count: 2
  slug: godorsal-com-post-v1-summaries-request
- name: PostV1SummariesResponse
  property_count: 2
  slug: godorsal-com-post-v1-summaries-response
jsonld:
- class_count: 6
  name: Godorsal Com Context
  property_count: 13
  slug: godorsal-com-context
layout: provider
modified: '2026-11-10'
name: Dorsal
nav: Providers
network: true
overview: 'Dorsal is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Development, Platform, Documentation, and Knowledge.


  The Dorsal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dorsal''s developer surface includes documentation and 13 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Dorsal API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: godorsal-com-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 21.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 15.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/godorsal-com/godorsal-com-2026-12-08T212707.png
security:
- kind: domain-security
  name: Dorsal Domain Security
  slug: godorsal-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: godorsal-com
tags:
- Artificial Intelligence
- Development
- Platform
- Documentation
- Knowledge
website: https://godorsal.com/
---
