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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'El Tablero API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: El Tablero API
  slug: eltablero-ar-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/eltablero-ar/capabilities/eltablero-ar-capability-edges.yml
  title: El Tablero Business Capability Map
  type: CapabilityMap
  url: capabilities/eltablero-ar-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/eltablero-ar/rules/eltablero-ar-rules.yml
  title: ''
  type: Spectral
  url: rules/eltablero-ar-rules.yml
- group: design
  href: https://artifacts.apis.io/eltablero-ar/json-ld/eltablero-ar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eltablero-ar-context.jsonld
- group: design
  href: https://artifacts.apis.io/eltablero-ar/vocabulary/eltablero-ar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eltablero-ar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eltablero-ar/data-model/eltablero-ar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eltablero-ar-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://eltablero.ar/seguridad
- group: auth
  title: ''
  type: Security
  url: https://eltablero.ar/seguridad
- group: design
  href: https://artifacts.apis.io/eltablero-ar/conformance/eltablero-ar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eltablero-ar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eltablero-ar/llms/eltablero-ar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eltablero-ar-llms.txt
- group: auth
  href: https://artifacts.apis.io/eltablero-ar/well-known/eltablero-ar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eltablero-ar-security.txt
- group: agent
  href: https://artifacts.apis.io/eltablero-ar/well-known/eltablero-ar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eltablero-ar-well-known.yml
- group: other
  href: https://artifacts.apis.io/eltablero-ar/hosts/eltablero-ar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eltablero-ar-hosts.yml
- group: other
  href: https://artifacts.apis.io/eltablero-ar/vendors/eltablero-ar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eltablero-ar-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://eltablero.ar/docs
- group: auth
  href: https://artifacts.apis.io/eltablero-ar/security/eltablero-ar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eltablero-ar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eltablero-ar/security/eltablero-ar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eltablero-ar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eltablero-ar/security/eltablero-ar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eltablero-ar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eltablero.ar/
coverage:
  checked: '2026-11-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite public docs.
  evidence:
  - status: 200
    url: https://eltablero.ar/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: 'Al 5 de nov de 2026: dólar oficial $1.571,84, inflación mensual 1,9% (septiembre de 2026), inflación interanual 33,4%, plazo fijo a 30 días 21,18% TNA, BADLAR 21,5%, reservas USD 50.298 millones. Series oficiales del BCRA y datos.gob.ar con histórico completo, actualizadas a diario. El Tablero ofrece estadísticas económicas de Argentina, incluyendo tipos de cambio, inflación, tasas y más, con datos actualizados diariamente.'
json_schemas:
- name: GetApiResumenResponse
  property_count: 1
  slug: eltablero-ar-get-api-resumen-response
- name: GetApiVariablesResponse
  property_count: 1
  slug: eltablero-ar-get-api-variables-response
jsonld:
- class_count: 2
  name: Eltablero Ar Context
  property_count: 0
  slug: eltablero-ar-context
layout: provider
modified: '2026-11-06'
name: El Tablero
nav: Providers
network: true
overview: 'El Tablero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The El Tablero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  El Tablero''s developer surface includes documentation and 17 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: El Tablero API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: eltablero-ar-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 19.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: El Tablero Domain Security
  slug: eltablero-ar-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: El Tablero Vulnerability Disclosure
  slug: eltablero-ar-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: El Tablero Trust Center
  slug: eltablero-ar-trust-center
  summary_line: trust center published
slug: eltablero-ar
tags:
- Company
website: https://eltablero.ar/
---
