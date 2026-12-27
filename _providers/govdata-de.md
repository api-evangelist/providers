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
- description: CKAN Action API for GovData Deutschland, a consistent JSON-over-HTTP interface over a catalog of 151,112 datasets. Standard actions include package_search, package_show, package_list, organization_lis
  name: GovData Deutschland CKAN Action API
  slug: catalog
- baseURL: http://demo.ckan.org
  baseurl_source: declared
  description: GovData Deutschland API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: GovData Deutschland API
  slug: govdata-de-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/govdata-de/rules/govdata-de-rules.yml
  title: ''
  type: Spectral
  url: rules/govdata-de-rules.yml
- group: design
  href: https://artifacts.apis.io/govdata-de/json-ld/govdata-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/govdata-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/govdata-de/vocabulary/govdata-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govdata-de-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/govdata-de/data-model/govdata-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govdata-de-data-model.yml
- group: operate
  href: https://artifacts.apis.io/govdata-de/changelog/govdata-de-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/govdata-de-changelog.yml
- group: auth
  href: https://artifacts.apis.io/govdata-de/security/govdata-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/govdata-de-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/govdata-de/conformance/govdata-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govdata-de-conformance.yml
- group: auth
  href: https://artifacts.apis.io/govdata-de/well-known/govdata-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/govdata-de-security.txt
- group: agent
  href: https://artifacts.apis.io/govdata-de/well-known/govdata-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/govdata-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/govdata-de/hosts/govdata-de-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/govdata-de-hosts.yml
- group: build
  href: https://artifacts.apis.io/govdata-de/integrations/govdata-de-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/govdata-de-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/govdata-de/vendors/govdata-de-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/govdata-de-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ckan.org/en/latest/maintaining/getting-started.html
- group: auth
  href: https://artifacts.apis.io/govdata-de/security/govdata-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/govdata-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/govdata-de/security/govdata-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govdata-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.govdata.de/ckan
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/govdata-de/plans/govdata-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govdata-de-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/govdata-de/rate-limits/govdata-de-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/govdata-de-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/govdata-de/finops/govdata-de-finops.yml
  title: ''
  type: FinOps
  url: finops/govdata-de-finops.yml
- group: other
  href: https://artifacts.apis.io/govdata-de/review.yml
  title: ''
  type: Review
  url: review.yml
coverage:
  checked: '2026-12-21'
  detail: Documentation at https://docs.ckan.org/en/latest/api/ provides API details but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://docs.ckan.org/en/latest/api/
  - status: 0
    url: https://api.govdata.de/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-04'
description: GovData Deutschland is the official open data portal of the German federal and state administrations. It provides a centralized catalog of over 150,000 datasets covering a wide range of topics such as demographics, economics, environment, transportation, and public services. The platform is built on the CKAN open‑source data management system, offering a RESTful JSON API for searching datasets, retrieving metadata, and accessing resources. Users can browse, download, and reuse the data freely under open licences, supporting transparency, research, and innovation across the public and private sectors.
finops:
- has_sources: true
  method: generated
  name: GovData Deutschland Finops
  primary_unit: ''
  service_category: Open Data
  slug: govdata-de-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/govdata-de.png
json_schemas:
- name: GetApiSearchDatasetResponse
  property_count: 1
  slug: govdata-de-get-api-search-dataset-response
- name: GetApi3ActionGroupListResponse
  property_count: 3
  slug: govdata-de-get-api3-action-group-list-response
- name: GetResponse
  property_count: 3
  slug: govdata-de-get-response
jsonld:
- class_count: 3
  name: Govdata De Context
  property_count: 4
  slug: govdata-de-context
layout: provider
modified: '2026-06-04'
name: GovData Deutschland
nav: Providers
network: true
overview: 'GovData Deutschland is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  The GovData Deutschland catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GovData Deutschland''s developer surface includes changelog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: GovData Deutschland Plans Pricing
  plan_count: 1
  slug: govdata-de-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: GovData Deutschland Rate Limits
  slug: govdata-de-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: GovData Deutschland API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: govdata-de-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 13.3
      score: 16.9
      weight: 0.15
    base: 25.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.5
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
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
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govdata-de/govdata-de-2026-06-20T182305.png
security:
- kind: domain-security
  name: GovData Deutschland Domain Security
  slug: govdata-de-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: GovData Deutschland Vulnerability Disclosure
  slug: govdata-de-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: govdata-de
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- National Government
- Germany
website: https://www.govdata.de/ckan
---
