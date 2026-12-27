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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TempoAtlas Agentic Access
  operation_count: 6
  slug: tempoatlas-net-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://tempoatlas.net/api/v1
  baseurl_source: declared
  description: The Entities API from TempoAtlas — 2 operation(s) for entities.
  name: TempoAtlas Entities API
  slug: tempoatlas-net-entities-api
- baseURL: https://tempoatlas.net/api/v1
  baseurl_source: declared
  description: The Jobs API from TempoAtlas — 1 operation(s) for jobs.
  name: TempoAtlas Jobs API
  slug: tempoatlas-net-jobs-api
- baseURL: https://tempoatlas.net/api/v1
  baseurl_source: declared
  description: The Metrics API from TempoAtlas — 1 operation(s) for metrics.
  name: TempoAtlas Metrics API
  slug: tempoatlas-net-metrics-api
- baseURL: https://tempoatlas.net/api/v1
  baseurl_source: declared
  description: The Search API from TempoAtlas — 1 operation(s) for search.
  name: TempoAtlas Search API
  slug: tempoatlas-net-search-api
- baseURL: https://tempoatlas.net/api/v1
  baseurl_source: declared
  description: The Validators API from TempoAtlas — 1 operation(s) for validators.
  name: TempoAtlas Validators API
  slug: tempoatlas-net-validators-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/tempoatlas-net/capabilities/tempoatlas-net-capability-edges.yml
  title: TempoAtlas Business Capability Map
  type: CapabilityMap
  url: capabilities/tempoatlas-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tempoatlas-net/agentic-access/tempoatlas-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tempoatlas-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tempoatlas-net/rules/tempoatlas-net-rules.yml
  title: ''
  type: Spectral
  url: rules/tempoatlas-net-rules.yml
- group: design
  href: https://artifacts.apis.io/tempoatlas-net/json-ld/tempoatlas-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tempoatlas-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/tempoatlas-net/vocabulary/tempoatlas-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tempoatlas-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tempoatlas-net/data-model/tempoatlas-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tempoatlas-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/tempoatlas-net/errors/tempoatlas-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tempoatlas-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tempoatlas-net/conformance/tempoatlas-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tempoatlas-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tempoatlas-net/llms/tempoatlas-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tempoatlas-net-llms.txt
- group: other
  href: https://artifacts.apis.io/tempoatlas-net/hosts/tempoatlas-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tempoatlas-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/tempoatlas-net/vendors/tempoatlas-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tempoatlas-net-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tempoxyz
- group: auth
  href: https://artifacts.apis.io/tempoatlas-net/security/tempoatlas-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempoatlas-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tempoatlas.net/
- group: docs
  title: ''
  type: Documentation
  url: https://tempoatlas.net/developers
- group: docs
  title: ''
  type: APIReference
  url: https://tempoatlas.net/api/v1/openapi.json
- group: other
  title: ''
  type: Developers
  url: https://tempoatlas.net/developers
- group: other
  title: ''
  type: API
  url: https://tempoatlas.net/api/v1
- group: agent
  title: ''
  type: llms.txt
  url: https://tempoatlas.net/llms.txt
created: '2026-11-26'
description: TempoAtlas is an independent, sourced, neutral reference for the Tempo payments blockchain. It tracks protocols, stablecoins, partners, validators, infrastructure, data, and jobs, providing up‑to‑date facts with sources and confidence scores. The site offers ecosystem maps, entity directories, developer quickstarts, and a public API for accessing this curated information.
image: https://tempoatlas.net/opengraph-image?a2bb3c6a49613683
json_schemas:
- name: EntityDetail
  property_count: 17
  slug: tempoatlas-net-entity-detail
- name: Entity
  property_count: 13
  slug: tempoatlas-net-entity
- name: Metric
  property_count: 8
  slug: tempoatlas-net-metric
- name: Validator
  property_count: 11
  slug: tempoatlas-net-validator
jsonld:
- class_count: 7
  name: Tempoatlas Net Context
  property_count: 32
  slug: tempoatlas-net-context
layout: provider
modified: '2026-11-26'
name: TempoAtlas
nav: Providers
network: true
overview: 'TempoAtlas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Entities API, Jobs API, Metrics API, and 2 more. Tagged areas include Company.


  The TempoAtlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TempoAtlas'' developer surface includes documentation, API reference, and 17 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: TempoAtlas API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: tempoatlas-net-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 28.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.14
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 42.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: TempoAtlas Domain Security
  slug: tempoatlas-net-domain-security
  summary_line: TLSv1.3
slug: tempoatlas-net
tags:
- Company
website: https://tempoatlas.net/
---
