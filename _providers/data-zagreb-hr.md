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
- description: CKAN Action API for data.zagreb.hr Official Open Data Portal, a consistent JSON-over-HTTP interface over a catalog of 199 datasets. Standard actions include package_search, package_show, package_list,
  name: data.zagreb.hr Official Open Data Portal CKAN Action API
  slug: catalog
- baseURL: http://demo.ckan.org
  baseurl_source: declared
  description: data.zagreb.hr Official Open Data Portal API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: data.zagreb.hr Official Open Data Portal API
  slug: data-zagreb-hr-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/data-zagreb-hr/rules/data-zagreb-hr-rules.yml
  title: ''
  type: Spectral
  url: rules/data-zagreb-hr-rules.yml
- group: design
  href: https://artifacts.apis.io/data-zagreb-hr/json-ld/data-zagreb-hr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/data-zagreb-hr-context.jsonld
- group: design
  href: https://artifacts.apis.io/data-zagreb-hr/vocabulary/data-zagreb-hr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/data-zagreb-hr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/data-zagreb-hr/data-model/data-zagreb-hr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/data-zagreb-hr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/data-zagreb-hr/changelog/data-zagreb-hr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/data-zagreb-hr-changelog.yml
- group: design
  href: https://artifacts.apis.io/data-zagreb-hr/conformance/data-zagreb-hr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/data-zagreb-hr-conformance.yml
- group: other
  href: https://artifacts.apis.io/data-zagreb-hr/hosts/data-zagreb-hr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/data-zagreb-hr-hosts.yml
- group: build
  href: https://artifacts.apis.io/data-zagreb-hr/integrations/data-zagreb-hr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/data-zagreb-hr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/data-zagreb-hr/vendors/data-zagreb-hr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/data-zagreb-hr-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.zagreb.hr/privacy
- group: start
  title: ''
  type: Login
  url: https://data.zagreb.hr/user/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ckan.org/en/latest/maintaining/getting-started.html
- group: auth
  href: https://artifacts.apis.io/data-zagreb-hr/security/data-zagreb-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-zagreb-hr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.zagreb.hr
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/data-zagreb-hr/plans/data-zagreb-hr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/data-zagreb-hr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/data-zagreb-hr/rate-limits/data-zagreb-hr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/data-zagreb-hr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/data-zagreb-hr/finops/data-zagreb-hr-finops.yml
  title: ''
  type: FinOps
  url: finops/data-zagreb-hr-finops.yml
- group: other
  href: https://artifacts.apis.io/data-zagreb-hr/review.yml
  title: ''
  type: Review
  url: review.yml
coverage:
  checked: '2026-12-22'
  detail: Documentation is available on ReadTheDocs but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.ckan.org/en/latest/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-04'
description: The data.zagreb.hr Official Open Data Portal is the central open data platform of the City of Zagreb, Croatia. It provides a publicly accessible catalog of datasets from the city administration and municipally owned companies, enabling free reuse for commercial and non‑commercial purposes. The portal follows the Open Data definition, offering data in machine‑readable formats without personal or protected information. It includes legal references to the national open data licence and the city’s information‑access rights, and it encourages users to cite the source and share alike. The service is built on CKAN 2.10.3, exposing a standard Action API at https://data.zagreb.hr/api/3/action/ for searching, retrieving, and downloading datasets.
finops:
- has_sources: true
  method: generated
  name: data.zagreb.hr Official Open Data Portal Finops
  primary_unit: ''
  service_category: Open Data
  slug: data-zagreb-hr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-zagreb-hr.png
json_schemas:
- name: GetApiActionResourceUpdateResponse
  property_count: 1
  slug: data-zagreb-hr-get-api-action-resource-update-response
- name: GetApiSearchDatasetResponse
  property_count: 1
  slug: data-zagreb-hr-get-api-search-dataset-response
- name: GetApi3ActionGroupListResponse
  property_count: 3
  slug: data-zagreb-hr-get-api3-action-group-list-response
- name: GetResponse
  property_count: 3
  slug: data-zagreb-hr-get-response
jsonld:
- class_count: 4
  name: Data Zagreb Hr Context
  property_count: 5
  slug: data-zagreb-hr-context
layout: provider
modified: '2026-06-04'
name: data.zagreb.hr Official Open Data Portal
nav: Providers
network: true
overview: 'data.zagreb.hr Official Open Data Portal is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  The data.zagreb.hr Official Open Data Portal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  data.zagreb.hr Official Open Data Portal''s developer surface includes changelog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: data.zagreb.hr Official Open Data Portal Plans Pricing
  plan_count: 1
  slug: data-zagreb-hr-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: data.zagreb.hr Official Open Data Portal Rate Limits
  slug: data-zagreb-hr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: data.zagreb.hr Official Open Data Portal API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: data-zagreb-hr-rules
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
  delta: 15.7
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
    - croatia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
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
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-zagreb-hr/data-zagreb-hr-2026-06-20T175625.png
security:
- kind: domain-security
  name: data.zagreb.hr Official Open Data Portal Domain Security
  slug: data-zagreb-hr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: data-zagreb-hr
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- Open Data Portal
- Croatia
website: https://data.zagreb.hr
---
