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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kenobi API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Kenobi API
  slug: kenobi-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/kenobi/rules/kenobi-rules.yml
  title: ''
  type: Spectral
  url: rules/kenobi-rules.yml
- group: design
  href: https://artifacts.apis.io/kenobi/json-ld/kenobi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kenobi-context.jsonld
- group: design
  href: https://artifacts.apis.io/kenobi/vocabulary/kenobi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kenobi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kenobi/data-model/kenobi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kenobi-data-model.yml
- group: design
  href: https://artifacts.apis.io/kenobi/conformance/kenobi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kenobi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kenobi/llms/kenobi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kenobi-llms.txt
- group: other
  href: https://artifacts.apis.io/kenobi/a2a/kenobi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kenobi-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kenobi/well-known/kenobi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kenobi-well-known.yml
- group: other
  href: https://artifacts.apis.io/kenobi/hosts/kenobi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kenobi-hosts.yml
- group: other
  href: https://artifacts.apis.io/kenobi/vendors/kenobi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kenobi-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kenobi.ai/api-reference/create-run-replica
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kenobi.ai/
- group: auth
  href: https://artifacts.apis.io/kenobi/security/kenobi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kenobi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kenobi.ai
coverage:
  checked: '2026-12-18'
  detail: Kenobi.ai provides a design‑system service and does not expose a public API.
  evidence:
  - status: 200
    url: https://kenobi.ai
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: 'Kenobi is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
image: https://www.getkenobi.com/opengraph-image.jpg?opengraph-image.14ls.edcro_ui.jpg
json_schemas:
- name: PostApiV1RunsRunidReplicaRequest
  property_count: 1
  slug: kenobi-post-api-v1-runs-runid-replica-request
- name: PostApiV1RunsRunidReplicaResponse
  property_count: 5
  slug: kenobi-post-api-v1-runs-runid-replica-response
jsonld:
- class_count: 2
  name: Kenobi Context
  property_count: 6
  slug: kenobi-context
layout: provider
modified: '2026-12-18'
name: Kenobi
nav: Providers
network: true
overview: 'Kenobi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Kenobi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kenobi''s developer surface includes API reference, documentation, and 12 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Kenobi API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: kenobi-rules
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 15.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.92
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.8
    catalog_earned_first_party: 0.0
    catalog_gap: 73.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 14.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kenobi Domain Security
  slug: kenobi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kenobi
tags:
- Company
website: https://kenobi.ai
---
