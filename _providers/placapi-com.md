---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PlacApi API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: PlacApi API
  slug: placapi-com-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/placapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/placapi-com/rate-limits/placapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/placapi-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/placapi-com/rules/placapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/placapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/placapi-com/json-ld/placapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/placapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/placapi-com/vocabulary/placapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/placapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/placapi-com/data-model/placapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/placapi-com-data-model.yml
- group: start
  href: https://artifacts.apis.io/placapi-com/sandbox/placapi-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/placapi-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/placapi-com/authentication/placapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/placapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/placapi-com/conformance/placapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/placapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/placapi-com/llms/placapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/placapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/placapi-com/hosts/placapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/placapi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/placapi-com/packages/placapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/placapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/placapi-com/packages/placapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/placapi-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://placapi.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://placapi.com/privacidad
- group: auth
  href: https://artifacts.apis.io/placapi-com/security/placapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/placapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://placapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://placapi.com/docs
created: '2026-12-19'
description: PlacApi es una API REST colombiana de pago por consulta que devuelve en JSON datos de vehículos, personas y empresas a partir de los registros oficiales de Colombia como RUNT, SOAT, SIMIT, tecnomecánica, multas e impuestos, y también cubre Perú, México, Chile, Brasil y Ecuador. Permite obtener información de placa, historial, licencias y avalúos en una sola llamada, facilitando integraciones para seguros, fintechs y autoridades.
image: https://placapi.com/og.png
json_schemas:
- name: PostApiEpsResponse
  property_count: 3
  slug: placapi-com-post-api-eps-response
- name: PostApiRuafResponse
  property_count: 3
  slug: placapi-com-post-api-ruaf-response
- name: PostApiSituacionMilitarResponse
  property_count: 2
  slug: placapi-com-post-api-situacion-militar-response
- name: PostApiTarjetaProfesionalAbogadoResponse
  property_count: 3
  slug: placapi-com-post-api-tarjeta-profesional-abogado-response
- name: PostApiTarjetaProfesionalContadorResponse
  property_count: 2
  slug: placapi-com-post-api-tarjeta-profesional-contador-response
- name: PostApiTarjetaProfesionalIngenieroResponse
  property_count: 3
  slug: placapi-com-post-api-tarjeta-profesional-ingeniero-response
jsonld:
- class_count: 24
  name: Placapi Com Context
  property_count: 23
  slug: placapi-com-context
layout: provider
modified: '2026-12-19'
name: PlacApi
nav: Providers
network: true
overview: 'PlacApi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Vehicles, Colombia, Data, and REST.


  The PlacApi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PlacApi''s developer surface includes sandbox, authentication, documentation, and 15 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 1
  name: PlacApi Rate Limits
  slug: placapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: PlacApi API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: placapi-com-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 28.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.63
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 36.6
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PlacApi Authentication
  slug: placapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PlacApi Domain Security
  slug: placapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: placapi-com-vehicle-info
  slug: placapi-com-vehicle-info
  url: https://artifacts.apis.io/placapi-com/skills/placapi-com-vehicle-info.md
slug: placapi-com
tags:
- Vehicles
- Colombia
- Data
- REST
website: https://placapi.com
---
