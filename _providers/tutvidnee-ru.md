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
api_count: 2
apis:
- description: Машинные каналы — документация портала "Тут виднее"
  name: tutvidnee-ru
  slug: tutvidnee-ru
- baseURL: https://tutvidnee.ru
  baseurl_source: declared
  description: Тут виднее API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Тут виднее API
  slug: tutvidnee-ru-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/tutvidnee-ru/capabilities/tutvidnee-ru-capability-edges.yml
  title: Тут виднее Business Capability Map
  type: CapabilityMap
  url: capabilities/tutvidnee-ru-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/tutvidnee-ru/rules/tutvidnee-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/tutvidnee-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/tutvidnee-ru/json-ld/tutvidnee-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tutvidnee-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/tutvidnee-ru/vocabulary/tutvidnee-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tutvidnee-ru-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tutvidnee-ru/data-model/tutvidnee-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tutvidnee-ru-data-model.yml
- group: design
  href: https://artifacts.apis.io/tutvidnee-ru/conformance/tutvidnee-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tutvidnee-ru-conformance.yml
- group: other
  href: https://artifacts.apis.io/tutvidnee-ru/hosts/tutvidnee-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tutvidnee-ru-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tutvidnee-ru/security/tutvidnee-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tutvidnee-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tutvidnee.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://tutvidnee.ru/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://tutvidnee.ru/docs/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tutvidnee.ru/privacy/
coverage:
  checked: '2026-11-27'
  detail: API documentation is served as a JavaScript-rendered page with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://tutvidnee.ru/docs/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Тут виднее – это онлайн‑справочник образовательных организаций России. Сервис позволяет искать школы, детские сады, колледжи и вузы по названию, ИНН, региону или специальности, предоставляя статистику по количеству учреждений, лицензий и прогнозам набора учащихся. Пользователи могут сравнивать программы, просматривать карты и получать метрики по каждому объекту, а также экспортировать данные в удобных форматах.
json_schemas:
- name: GetExportMetricResponse
  property_count: 4
  slug: tutvidnee-ru-get-export-metric-response
- name: GetOrgOrgidExportResponse
  property_count: 7
  slug: tutvidnee-ru-get-org-orgid-export-response
- name: GetOrgsExportResponse
  property_count: 12
  slug: tutvidnee-ru-get-orgs-export-response
- name: GetRegionRegionidExportResponse
  property_count: 9
  slug: tutvidnee-ru-get-region-regionid-export-response
- name: GetSpec150105ExportResponse
  property_count: 11
  slug: tutvidnee-ru-get-spec150105-export-response
- name: PostOrgsSverkaResponse
  property_count: 7
  slug: tutvidnee-ru-post-orgs-sverka-response
jsonld:
- class_count: 10
  name: Tutvidnee Ru Context
  property_count: 5
  slug: tutvidnee-ru-context
layout: provider
modified: '2026-11-27'
name: Тут виднее
nav: Providers
network: true
overview: 'Тут виднее is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Directory, Russia, Government, and Data.


  The Тут виднее catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Тут виднее''s developer surface includes documentation, API reference, and 10 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Тут виднее API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: tutvidnee-ru-rules
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 18.4
      score: 9.7
      weight: 0.15
    base: 19.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Тут виднее Domain Security
  slug: tutvidnee-ru-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tutvidnee-ru
tags:
- Education
- Directory
- Russia
- Government
- Data
website: https://tutvidnee.ru/
---
