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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bolagsdata Agentic Access
  operation_count: 5
  slug: genomsyn-se-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://genomsyn.se
  baseurl_source: declared
  description: The Foretag API from Bolagsdata — 4 operation(s) for foretag.
  name: Bolagsdata Foretag API
  slug: genomsyn-se-foretag-api
- baseURL: https://genomsyn.se
  baseurl_source: declared
  description: The Sok API from Bolagsdata — 1 operation(s) for sok.
  name: Bolagsdata Sok API
  slug: genomsyn-se-sok-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/genomsyn-se/capabilities/genomsyn-se-capability-edges.yml
  title: Bolagsdata Business Capability Map
  type: CapabilityMap
  url: capabilities/genomsyn-se-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/genomsyn-se/agentic-access/genomsyn-se-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genomsyn-se-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/genomsyn-se/rules/genomsyn-se-rules.yml
  title: ''
  type: Spectral
  url: rules/genomsyn-se-rules.yml
- group: design
  href: https://artifacts.apis.io/genomsyn-se/json-ld/genomsyn-se-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genomsyn-se-context.jsonld
- group: design
  href: https://artifacts.apis.io/genomsyn-se/vocabulary/genomsyn-se-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genomsyn-se-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/genomsyn-se/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/genomsyn-se/data-model/genomsyn-se-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genomsyn-se-data-model.yml
- group: design
  href: https://artifacts.apis.io/genomsyn-se/errors/genomsyn-se-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genomsyn-se-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genomsyn-se/conformance/genomsyn-se-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genomsyn-se-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genomsyn-se/llms/genomsyn-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genomsyn-se-llms.txt
- group: other
  href: https://artifacts.apis.io/genomsyn-se/hosts/genomsyn-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genomsyn-se-hosts.yml
- group: auth
  href: https://artifacts.apis.io/genomsyn-se/security/genomsyn-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genomsyn-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genomsyn.se/
- group: docs
  title: ''
  type: APIReference
  url: https://genomsyn.se/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://genomsyn.se/api
created: '2026-11-09'
description: Bolagsdata provides free, comprehensive Swedish company financial statements, including balance sheets and key metrics, without requiring login or payment. The platform aggregates official filings to deliver up-to-date results and financial data for Swedish limited companies, supporting analysis and research.
json_schemas:
- name: Bokslutslista
  property_count: 4
  slug: genomsyn-se-bokslutslista
- name: Foretag
  property_count: 20
  slug: genomsyn-se-foretag
- name: HeltBokslut
  property_count: 23
  slug: genomsyn-se-helt-bokslut
- name: Koncernrelationslista
  property_count: 4
  slug: genomsyn-se-koncernrelationslista
- name: Sokresultat
  property_count: 3
  slug: genomsyn-se-sokresultat
jsonld:
- class_count: 11
  name: Genomsyn Se Context
  property_count: 81
  slug: genomsyn-se-context
layout: provider
modified: '2026-11-09'
name: Bolagsdata
nav: Providers
network: true
overview: 'Bolagsdata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Foretag API and Sok API. Tagged areas include Finance, Swedish, Companies, Data, and Open.


  The Bolagsdata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bolagsdata''s developer surface includes API reference, documentation, and 13 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Bolagsdata API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: genomsyn-se-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 31.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 39.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 22.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/genomsyn-se/genomsyn-se-2026-12-08T211710.png
security:
- kind: domain-security
  name: Bolagsdata Domain Security
  slug: genomsyn-se-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: get-foretag
  slug: genomsyn-se-get-foretag
  url: https://artifacts.apis.io/genomsyn-se/skills/genomsyn-se-get-foretag.md
slug: genomsyn-se
tags:
- Finance
- Swedish
- Companies
- Data
- Open
website: https://genomsyn.se/
---
