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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Data.gov Inventory Agentic Access
  operation_count: 21
  slug: inventory-data-gov-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- description: CKAN Action API for Data.gov Inventory, a consistent JSON-over-HTTP interface over a catalog of an open datasets. Standard actions include package_search, package_show, package_list, organization_list
  name: Data.gov Inventory CKAN Action API
  slug: catalog
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Dataset API from Data.gov Inventory, for dataset.
  name: Data.gov Inventory Dataset API
  slug: inventory-data-gov-dataset-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Harvest Record API from Data.gov Inventory, for harvest record.
  name: Data.gov Inventory Harvest Record API
  slug: inventory-data-gov-harvest-record-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Keywords API from Data.gov Inventory, for keywords.
  name: Data.gov Inventory Keywords API
  slug: inventory-data-gov-keywords-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Location API from Data.gov Inventory, for location.
  name: Data.gov Inventory Location API
  slug: inventory-data-gov-location-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Locations API from Data.gov Inventory, for locations.
  name: Data.gov Inventory Locations API
  slug: inventory-data-gov-locations-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Organizations API from Data.gov Inventory, for organizations.
  name: Data.gov Inventory Organizations API
  slug: inventory-data-gov-organizations-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Publishers API from Data.gov Inventory, for publishers.
  name: Data.gov Inventory Publishers API
  slug: inventory-data-gov-publishers-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Search API from Data.gov Inventory, for search.
  name: Data.gov Inventory Search API
  slug: inventory-data-gov-search-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Stats API from Data.gov Inventory, for stats.
  name: Data.gov Inventory Stats API
  slug: inventory-data-gov-stats-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Open Search API from Data.gov Inventory, for open search.
  name: Data.gov Inventory Open Search API
  slug: inventory-data-gov-open-search-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/inventory-data-gov/agentic-access/inventory-data-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inventory-data-gov-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/inventory-data-gov/rules/inventory-data-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/inventory-data-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/inventory-data-gov/json-ld/inventory-data-gov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inventory-data-gov-context.jsonld
- group: design
  href: https://artifacts.apis.io/inventory-data-gov/vocabulary/inventory-data-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inventory-data-gov-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inventory-data-gov/data-model/inventory-data-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inventory-data-gov-data-model.yml
- group: operate
  href: https://artifacts.apis.io/inventory-data-gov/changelog/inventory-data-gov-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inventory-data-gov-changelog.yml
- group: design
  href: https://artifacts.apis.io/inventory-data-gov/errors/inventory-data-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inventory-data-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inventory-data-gov/conformance/inventory-data-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inventory-data-gov-conformance.yml
- group: other
  href: https://artifacts.apis.io/inventory-data-gov/hosts/inventory-data-gov-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inventory-data-gov-hosts.yml
- group: other
  href: https://artifacts.apis.io/inventory-data-gov/vendors/inventory-data-gov-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inventory-data-gov-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ckan.org/en/latest/maintaining/getting-started.html
- group: auth
  href: https://artifacts.apis.io/inventory-data-gov/security/inventory-data-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inventory-data-gov-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inventory.data.gov
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/inventory-data-gov/plans/inventory-data-gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inventory-data-gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inventory-data-gov/rate-limits/inventory-data-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inventory-data-gov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inventory-data-gov/finops/inventory-data-gov-finops.yml
  title: ''
  type: FinOps
  url: finops/inventory-data-gov-finops.yml
- group: other
  href: https://artifacts.apis.io/inventory-data-gov/review.yml
  title: ''
  type: Review
  url: review.yml
coverage:
  checked: '2026-12-21'
  detail: Provider docs are public but the OpenAPI spec at https://catalog.data.gov/openapi.json describes a different host and does not belong to Data.gov Inventory.
  evidence:
  - status: 200
    url: https://catalog.data.gov/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-04'
description: Data.gov Inventory is the official open data catalog for the United States federal government, powered by the CKAN platform. It provides a public, programmatic interface to discover, search, and retrieve metadata about thousands of datasets across multiple agencies. The API follows the standard CKAN Action API, offering endpoints such as package_search, package_show, and resource_search, enabling developers to integrate open data into applications, research, and analysis workflows. The service is freely accessible without authentication, supporting open data initiatives and transparency across the government.
finops:
- has_sources: true
  method: generated
  name: Data.gov Inventory Finops
  primary_unit: ''
  service_category: Open Data
  slug: inventory-data-gov-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inventory-data-gov.png
jsonld:
- class_count: 20
  name: Inventory Data Gov Context
  property_count: 47
  slug: inventory-data-gov-context
layout: provider
modified: '2026-06-04'
name: Data.gov Inventory
nav: Providers
network: true
overview: 'Data.gov Inventory publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Dataset API, Harvest Record API, Keywords API, and 8 more. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  The Data.gov Inventory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Data.gov Inventory''s developer surface includes changelog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Data.gov Inventory Plans Pricing
  plan_count: 1
  slug: inventory-data-gov-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Data.gov Inventory Rate Limits
  slug: inventory-data-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Data.gov Inventory API Rules
  rule_count: 40
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 4
  slug: inventory-data-gov-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 13.3
      score: 10.2
      weight: 0.15
    base: 31.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.42
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.6
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 60.5
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/inventory-data-gov/inventory-data-gov-2026-06-20T183518.png
security:
- kind: domain-security
  name: Data.gov Inventory Domain Security
  slug: inventory-data-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: inventory-data-gov
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- Federal Government
- United States
website: https://inventory.data.gov
---
