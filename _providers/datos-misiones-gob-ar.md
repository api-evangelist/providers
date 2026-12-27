---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: CKAN Action API for Datos Provincia de Misiones, a consistent JSON-over-HTTP interface over a catalog of 2 datasets. Standard actions include package_search, package_show, package_list, organization_l
  name: Datos Provincia de Misiones CKAN Action API
  slug: catalog
- baseURL: http://demo.ckan.org
  baseurl_source: declared
  description: Datos Provincia de Misiones API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Datos Provincia de Misiones API
  slug: datos-misiones-gob-ar-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/datos-misiones-gob-ar/rules/datos-misiones-gob-ar-rules.yml
  title: ''
  type: Spectral
  url: rules/datos-misiones-gob-ar-rules.yml
- group: design
  href: https://artifacts.apis.io/datos-misiones-gob-ar/json-ld/datos-misiones-gob-ar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datos-misiones-gob-ar-context.jsonld
- group: design
  href: https://artifacts.apis.io/datos-misiones-gob-ar/vocabulary/datos-misiones-gob-ar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datos-misiones-gob-ar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datos-misiones-gob-ar/data-model/datos-misiones-gob-ar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datos-misiones-gob-ar-data-model.yml
- group: design
  href: https://artifacts.apis.io/datos-misiones-gob-ar/conformance/datos-misiones-gob-ar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datos-misiones-gob-ar-conformance.yml
- group: other
  href: https://artifacts.apis.io/datos-misiones-gob-ar/hosts/datos-misiones-gob-ar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/datos-misiones-gob-ar-hosts.yml
- group: other
  href: https://artifacts.apis.io/datos-misiones-gob-ar/vendors/datos-misiones-gob-ar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/datos-misiones-gob-ar-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://datos.misiones.gob.ar/user/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ckan.org/en/latest/maintaining/getting-started.html
- group: auth
  href: https://artifacts.apis.io/datos-misiones-gob-ar/security/datos-misiones-gob-ar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datos-misiones-gob-ar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datos.misiones.gob.ar
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/datos-misiones-gob-ar/plans/datos-misiones-gob-ar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datos-misiones-gob-ar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datos-misiones-gob-ar/rate-limits/datos-misiones-gob-ar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datos-misiones-gob-ar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datos-misiones-gob-ar/finops/datos-misiones-gob-ar-finops.yml
  title: ''
  type: FinOps
  url: finops/datos-misiones-gob-ar-finops.yml
- group: other
  href: https://artifacts.apis.io/datos-misiones-gob-ar/review.yml
  title: ''
  type: Review
  url: review.yml
coverage:
  checked: '2026-12-21'
  detail: The provider's documentation on readthedocs does not expose any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 404
    url: https://datos.misiones.gob.ar/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-04'
description: Datos Provincia de Misiones is the official open data portal of the Province of Misiones, Argentina. It provides a public CKAN‑based catalog exposing datasets about the region’s demographics, economics, health, education, environment, and government services. Through a standard JSON‑over‑HTTP Action API, developers can programmatically search for packages, retrieve detailed metadata, list organizations and groups, and download resources such as CSV, JSON, and GIS files. The portal also offers a data store for querying tabular data, and its documentation follows the CKAN API guide, ensuring compatibility with other CKAN installations worldwide.
finops:
- has_sources: true
  method: generated
  name: Datos Provincia de Misiones Finops
  primary_unit: ''
  service_category: Open Data
  slug: datos-misiones-gob-ar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datos-misiones-gob-ar.png
json_schemas:
- name: GetApiActionResourceUpdateResponse
  property_count: 1
  slug: datos-misiones-gob-ar-get-api-action-resource-update-response
- name: GetApiSearchDatasetResponse
  property_count: 1
  slug: datos-misiones-gob-ar-get-api-search-dataset-response
- name: GetApi3ActionGroupListResponse
  property_count: 3
  slug: datos-misiones-gob-ar-get-api3-action-group-list-response
- name: GetResponse
  property_count: 3
  slug: datos-misiones-gob-ar-get-response
jsonld:
- class_count: 4
  name: Datos Misiones Gob Ar Context
  property_count: 5
  slug: datos-misiones-gob-ar-context
layout: provider
modified: '2026-06-04'
name: Datos Provincia de Misiones
nav: Providers
network: true
overview: 'Datos Provincia de Misiones is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  The Datos Provincia de Misiones catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Datos Provincia de Misiones'' developer surface includes getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: Datos Provincia de Misiones Plans Pricing
  plan_count: 1
  slug: datos-misiones-gob-ar-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Datos Provincia de Misiones Rate Limits
  slug: datos-misiones-gob-ar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Datos Provincia de Misiones API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: datos-misiones-gob-ar-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.3
      score: 5.7
      weight: 0.15
    base: 20.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.6
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 8.1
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
    regime: Government & Public Sector
    regime_id: government
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datos-misiones-gob-ar/datos-misiones-gob-ar-2026-06-20T175722.png
security:
- kind: domain-security
  name: Datos Provincia de Misiones Domain Security
  slug: datos-misiones-gob-ar-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: datos-misiones-gob-ar
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- State Government
- Argentina
website: https://datos.misiones.gob.ar
---
