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
- description: Public REST API providing regional electricity price forecasts as JSON.
  name: Agile Predict API
  slug: agile-predict-api
- description: 'Agile Predict API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Agile Predict API
  slug: agilepredict-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/agilepredict/capabilities/agilepredict-capability-edges.yml
  title: Agile Predict Business Capability Map
  type: CapabilityMap
  url: capabilities/agilepredict-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/agilepredict/rules/agilepredict-rules.yml
  title: ''
  type: Spectral
  url: rules/agilepredict-rules.yml
- group: design
  href: https://artifacts.apis.io/agilepredict/json-ld/agilepredict-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agilepredict-context.jsonld
- group: design
  href: https://artifacts.apis.io/agilepredict/vocabulary/agilepredict-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agilepredict-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agilepredict/data-model/agilepredict-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agilepredict-data-model.yml
- group: design
  href: https://artifacts.apis.io/agilepredict/conformance/agilepredict-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agilepredict-conformance.yml
- group: other
  href: https://artifacts.apis.io/agilepredict/hosts/agilepredict-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agilepredict-hosts.yml
- group: auth
  href: https://artifacts.apis.io/agilepredict/security/agilepredict-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agilepredict-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agilepredict.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agilepredict.com/v2/api_how_to/
- group: docs
  title: ''
  type: APIReference
  url: https://agilepredict.com/api/{REGION}
- group: start
  title: ''
  type: GettingStarted
  url: https://agilepredict.com/v2/about/
coverage:
  checked: '2026-11-17'
  detail: The provider documents a public REST API but no OpenAPI/Swagger or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://agilepredict.com/v2/api_how_to/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Agile Predict provides forecasts of wholesale day‑ahead electricity prices across Great Britain and converts them into Octopus Agile import prices for each region. The service uses an ensemble of machine‑learning models (CatBoost, LightGBM, Extra Trees) trained on a rolling 90‑day window of historical data, delivering price forecasts with confidence bands. It also offers raw regional price data (£/MWh) and derived import/export rates (p/kWh), supporting integration via its public API.
json_schemas:
- name: GetApiResponse
  property_count: 8
  slug: agilepredict-get-api-response
- name: GetV2ForecastsResponse
  property_count: 5
  slug: agilepredict-get-v2-forecasts-response
jsonld:
- class_count: 2
  name: Agilepredict Context
  property_count: 4
  slug: agilepredict-context
layout: provider
modified: '2026-11-16'
name: Agile Predict
nav: Providers
network: true
overview: 'Agile Predict is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Forecasting, and Electricity.


  The Agile Predict catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agile Predict''s developer surface includes documentation, API reference, getting-started guide, and 9 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Agile Predict API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: agilepredict-rules
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 13.2
      score: 3.9
      weight: 0.15
    base: 17.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.86
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 24.4
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 15.9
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
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agilepredict/agilepredict-2026-12-08T091923.png
security:
- kind: domain-security
  name: Agile Predict Domain Security
  slug: agilepredict-domain-security
  summary_line: TLSv1.3
slug: agilepredict
tags:
- Company
- Energy
- Forecasting
- Electricity
website: https://agilepredict.com/
---
