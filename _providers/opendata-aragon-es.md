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
- description: CKAN Action API for Aragón Open Data, a consistent JSON-over-HTTP interface over a catalog of 2,429 datasets. Standard actions include package_search, package_show, package_list, organization_list, gr
  name: Aragón Open Data CKAN Action API
  slug: catalog
- baseURL: http://demo.ckan.org
  baseurl_source: declared
  description: Aragón Open Data API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Aragón Open Data API
  slug: opendata-aragon-es-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/opendata-aragon-es/rules/opendata-aragon-es-rules.yml
  title: ''
  type: Spectral
  url: rules/opendata-aragon-es-rules.yml
- group: design
  href: https://artifacts.apis.io/opendata-aragon-es/json-ld/opendata-aragon-es-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opendata-aragon-es-context.jsonld
- group: design
  href: https://artifacts.apis.io/opendata-aragon-es/vocabulary/opendata-aragon-es-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opendata-aragon-es-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opendata-aragon-es/data-model/opendata-aragon-es-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opendata-aragon-es-data-model.yml
- group: operate
  href: https://artifacts.apis.io/opendata-aragon-es/changelog/opendata-aragon-es-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opendata-aragon-es-changelog.yml
- group: design
  href: https://artifacts.apis.io/opendata-aragon-es/conformance/opendata-aragon-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opendata-aragon-es-conformance.yml
- group: other
  href: https://artifacts.apis.io/opendata-aragon-es/hosts/opendata-aragon-es-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opendata-aragon-es-hosts.yml
- group: build
  href: https://artifacts.apis.io/opendata-aragon-es/integrations/opendata-aragon-es-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opendata-aragon-es-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opendata-aragon-es/vendors/opendata-aragon-es-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opendata-aragon-es-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ckan.org/en/latest/maintaining/getting-started.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opendata.aragon.es/informacion/terminos-de-uso-licencias
- group: auth
  href: https://artifacts.apis.io/opendata-aragon-es/security/opendata-aragon-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendata-aragon-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opendata.aragon.es
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/opendata-aragon-es/plans/opendata-aragon-es-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opendata-aragon-es-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opendata-aragon-es/rate-limits/opendata-aragon-es-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opendata-aragon-es-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opendata-aragon-es/finops/opendata-aragon-es-finops.yml
  title: ''
  type: FinOps
  url: finops/opendata-aragon-es-finops.yml
- group: other
  href: https://artifacts.apis.io/opendata-aragon-es/review.yml
  title: ''
  type: Review
  url: review.yml
coverage:
  checked: '2026-12-22'
  detail: Provider's OpenAPI endpoint returns HTML page instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://opendata.aragon.es/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-04'
description: Aragón Open Data is the official open data portal of the Government of Aragón, Spain, providing free public access to a wide range of datasets covering topics such as demographics, economics, environment, transportation, health, and culture. Powered by the CKAN platform, it offers a standardized JSON‑over‑HTTP API that enables programmatic search, retrieval, and download of dataset metadata and resources. The catalog contains over two thousand datasets, each described with rich metadata following DCAT and other open standards, facilitating integration with applications, research, and civic initiatives.
finops:
- has_sources: true
  method: generated
  name: Aragón Open Data Finops
  primary_unit: ''
  service_category: Open Data
  slug: opendata-aragon-es-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opendata-aragon-es.png
json_schemas:
- name: GetApiActionResourceUpdateResponse
  property_count: 1
  slug: opendata-aragon-es-get-api-action-resource-update-response
- name: GetApiSearchDatasetResponse
  property_count: 1
  slug: opendata-aragon-es-get-api-search-dataset-response
- name: GetApi3ActionGroupListResponse
  property_count: 3
  slug: opendata-aragon-es-get-api3-action-group-list-response
- name: GetResponse
  property_count: 3
  slug: opendata-aragon-es-get-response
jsonld:
- class_count: 4
  name: Opendata Aragon Es Context
  property_count: 5
  slug: opendata-aragon-es-context
layout: provider
modified: '2026-06-04'
name: Aragón Open Data
nav: Providers
network: true
overview: 'Aragón Open Data is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  The Aragón Open Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aragón Open Data''s developer surface includes changelog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Aragón Open Data Plans Pricing
  plan_count: 1
  slug: opendata-aragon-es-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Aragón Open Data Rate Limits
  slug: opendata-aragon-es-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Aragón Open Data API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: opendata-aragon-es-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    base: 24.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.85
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.4
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.4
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
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opendata-aragon-es/opendata-aragon-es-2026-06-20T190931.png
security:
- kind: domain-security
  name: Aragón Open Data Domain Security
  slug: opendata-aragon-es-domain-security
  summary_line: TLSv1.2 · DMARC
slug: opendata-aragon-es
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- Open Data Portal
- Spain
website: https://opendata.aragon.es
---
