---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FAO FAOSTAT Agentic Access
  operation_count: 11
  slug: unfao-agentic-access
  summary_line: 11 operations
api_count: 2
apis:
- description: API for bulk downloading complete datasets for any FAOSTAT domain as zipped CSV files. The catalog endpoint lists all available datasets with download URLs and last-updated dates.
  name: FAOSTAT Bulk Download API
  slug: faostat-bulk-download-api
- baseURL: https://bulks-faostat.fao.org/production
  baseurl_source: contract
  description: Browse available bulk datasets
  name: FAO FAOSTAT Catalog API
  slug: unfao-catalog-api
- baseURL: https://fenixservices.fao.org/faostat/api/v1
  baseurl_source: declared
  description: Operations for retrieving FAOSTAT statistical data
  name: FAO FAOSTAT Data API
  slug: unfao-data-api
- baseURL: https://fenixservices.fao.org/faostat/api/v1
  baseurl_source: declared
  description: Operations for querying dimension members (areas, items, elements, years, flags)
  name: FAO FAOSTAT Dimensions API
  slug: unfao-dimensions-api
- baseURL: https://fenixservices.fao.org/faostat/api/v1
  baseurl_source: declared
  description: Operations for browsing available FAOSTAT domains and groups
  name: FAO FAOSTAT Domains API
  slug: unfao-domains-api
- baseURL: https://bulks-faostat.fao.org/production
  baseurl_source: contract
  description: Download complete domain datasets as ZIP archives
  name: FAO FAOSTAT Downloads API
  slug: unfao-downloads-api
- baseURL: https://fenixservices.fao.org/faostat/api/v1
  baseurl_source: declared
  description: Operations for retrieving dataset and indicator metadata
  name: FAO FAOSTAT Metadata API
  slug: unfao-metadata-api
artifact_total: 36
collections:
- collection_type: open
  name: FAOSTAT Bulk Download Catalog API
  slug: open-unfao-catalog-api
- collection_type: open
  name: FAOSTAT Bulk Download Catalog Data API
  slug: open-unfao-data-api
- collection_type: open
  name: FAOSTAT Bulk Download Catalog Dimensions API
  slug: open-unfao-dimensions-api
- collection_type: open
  name: FAOSTAT Bulk Download Catalog Domains API
  slug: open-unfao-domains-api
- collection_type: open
  name: FAOSTAT Bulk Download Catalog Downloads API
  slug: open-unfao-downloads-api
- collection_type: open
  name: FAOSTAT Bulk Download Catalog Metadata API
  slug: open-unfao-metadata-api
common:
- group: design
  href: https://artifacts.apis.io/unfao/rules/unfao-rules.yml
  title: ''
  type: Spectral
  url: rules/unfao-rules.yml
- group: design
  href: https://artifacts.apis.io/unfao/rules/unfao-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/unfao-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/unfao/json-ld/unfao-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unfao-context.jsonld
- group: design
  href: https://artifacts.apis.io/unfao/json-ld/faostat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/faostat-context.jsonld
- group: design
  href: https://artifacts.apis.io/unfao/vocabulary/unfao-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unfao-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unfao/data-model/unfao-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unfao-data-model.yml
- group: design
  href: https://artifacts.apis.io/unfao/errors/unfao-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unfao-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unfao/conformance/unfao-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unfao-conformance.yml
- group: other
  href: https://artifacts.apis.io/unfao/overlays/unfao-catalog-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unfao-catalog-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/unfao/hosts/unfao-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unfao-hosts.yml
- group: other
  href: https://artifacts.apis.io/unfao/vendors/unfao-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unfao-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/unfao/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/unfao/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unfao/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/unfao/agentic-access/unfao-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unfao-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unfao/security/unfao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unfao-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fao.org/home/en/
created: '2026-06-13'
description: The Food and Agriculture Organization (FAO) of the United Nations operates FAOSTAT, the world's largest freely accessible database for food and agriculture statistics. FAOSTAT provides REST APIs for programmatic access to agricultural production data, food security indicators, trade flows, land use, environmental indicators, food balances, and prices covering 180+ countries from 1961 to present across 70+ thematic domains.
examples:
- key_count: 3
  name: Data Query Crops
  slug: data-query-crops
- key_count: 3
  name: Domains List
  slug: domains-list
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://www.fao.org/favicon.ico
json_schemas:
- name: FAOSTAT Data Record
  property_count: 17
  slug: data-record
- name: FAOSTAT Domain
  property_count: 5
  slug: domain
- name: AreaDetail
  property_count: 5
  slug: unfao-area-detail
- name: AreaListResponse
  property_count: 1
  slug: unfao-area-list-response
- name: CatalogResponse
  property_count: 2
  slug: unfao-catalog-response
- name: DimensionMembersResponse
  property_count: 1
  slug: unfao-dimension-members-response
- name: DimensionsResponse
  property_count: 1
  slug: unfao-dimensions-response
- name: DomainListResponse
  property_count: 1
  slug: unfao-domain-list-response
- name: DomainMetadata
  property_count: 1
  slug: unfao-domain-metadata
- name: FlagListResponse
  property_count: 1
  slug: unfao-flag-list-response
- name: GroupsAndDomainsResponse
  property_count: 1
  slug: unfao-groups-and-domains-response
jsonld:
- class_count: 7
  name: Faostat Context
  property_count: 30
  slug: faostat-context
- class_count: 0
  name: Faostat Dataset Context
  property_count: 0
  slug: faostat-dataset
- class_count: 16
  name: Unfao Context
  property_count: 18
  slug: unfao-context
layout: provider
modified: '2026-06-13'
name: FAO FAOSTAT
nav: Providers
network: true
overview: 'FAO FAOSTAT publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Data API, Dimensions API, and 4 more. Tagged areas include Agriculture, Food Security, Statistics, Trade, and Land Use.


  The FAO FAOSTAT catalog on APIs.io includes 3 JSON-LD contexts and 2 Spectral governance rulesets.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 17
rate_limits:
- limit_count: 2
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: FAO FAOSTAT — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: unfao-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: FAO FAOSTAT API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: unfao-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 13.3
      score: 6.0
      weight: 0.15
    base: 29.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.42
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/unfao/unfao-2026-06-20T200026.png
security:
- kind: domain-security
  name: FAO FAOSTAT Domain Security
  slug: unfao-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unfao
tags:
- Agriculture
- Food Security
- Statistics
- Trade
- Land Use
- Environment
- UN
- Open Data
website: https://www.fao.org/home/en/
---
