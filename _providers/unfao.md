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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-12'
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
artifact_total: 25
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
jsonld:
- class_count: 7
  name: Faostat Context
  property_count: 30
  slug: faostat-context
- class_count: 0
  name: Faostat Dataset Context
  property_count: 0
  slug: faostat-dataset
layout: provider
modified: '2026-06-13'
name: FAO FAOSTAT
nav: Providers
network: true
overview: 'FAO FAOSTAT publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Data API, Dimensions API, and 4 more. Tagged areas include Agriculture, Food Security, Statistics, Trade, and Land Use.


  The FAO FAOSTAT catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 5
rate_limits:
- limit_count: 0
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
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 13.3
      score: 4.9
      weight: 0.15
    base: 25.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.32
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 60.3
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
website: https://www.fao.org/faostat/en/
---
