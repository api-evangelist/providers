---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    error_semantics: false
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
    pagination_ratio: na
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
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NOAA ERDDAP Agentic Access
  operation_count: 9
  slug: noaa-erddap-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://coastwatch.pfeg.noaa.gov/erddap
  baseurl_source: declared
  description: Download subsets of tabular or gridded data.
  name: NOAA ERDDAP Data Access API
  slug: noaa-erddap-data-access-api
- baseURL: https://coastwatch.pfeg.noaa.gov/erddap
  baseurl_source: declared
  description: Search and browse available datasets.
  name: NOAA ERDDAP Discovery API
  slug: noaa-erddap-discovery-api
- baseURL: https://coastwatch.pfeg.noaa.gov/erddap
  baseurl_source: declared
  description: Browse and download raw files associated with a dataset.
  name: NOAA ERDDAP Files API
  slug: noaa-erddap-files-api
- baseURL: https://coastwatch.pfeg.noaa.gov/erddap
  baseurl_source: declared
  description: Inspect variable and attribute metadata for a specific dataset.
  name: NOAA ERDDAP Metadata API
  slug: noaa-erddap-metadata-api
artifact_total: 20
collections:
- collection_type: open
  name: ERDDAP REST Data Access API
  slug: open-noaa-erddap-data-access-api
- collection_type: open
  name: ERDDAP REST Data Access Discovery API
  slug: open-noaa-erddap-discovery-api
- collection_type: open
  name: ERDDAP REST Data Access Files API
  slug: open-noaa-erddap-files-api
- collection_type: open
  name: ERDDAP REST Data Access Metadata API
  slug: open-noaa-erddap-metadata-api
common:
- group: commercial
  href: https://artifacts.apis.io/noaa-erddap/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/noaa-erddap/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/noaa-erddap/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://noaa.gov
- group: agent
  href: https://artifacts.apis.io/noaa-erddap/agentic-access/noaa-erddap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noaa-erddap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/noaa-erddap/security/noaa-erddap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noaa-erddap-domain-security.yml
created: '2026-06-13'
description: NOAA Environmental Research Division Data Access Program (ERDDAP) is a free, publicly accessible REST API and data server that provides a simple, consistent way to search, subset, and download gridded and tabular oceanographic, meteorological, and climate science datasets in a wide variety of common file formats.
examples:
- key_count: 5
  name: Advanced Search
  slug: advanced-search
- key_count: 4
  name: Get Dataset Metadata
  slug: get-dataset-metadata
- key_count: 5
  name: Griddap Query
  slug: griddap-query
- key_count: 4
  name: Search Datasets
  slug: search-datasets
- key_count: 5
  name: Tabledap Query
  slug: tabledap-query
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://www.noaa.gov/sites/default/files/styles/crop_394x394/public/2022-03/NOAA_2022_logo.png
jsonld:
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
layout: provider
modified: '2026-09-16'
name: NOAA ERDDAP
nav: Providers
network: true
overview: 'NOAA ERDDAP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Data Access API, Discovery API, Files API, and 1 more. Tagged areas include Oceanography, Meteorology, Climate, Environmental Data, and gridded data.


  The NOAA ERDDAP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 4
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: NOAA ERDDAP API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: noaa-erddap-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 13.3
      score: 12.8
      weight: 0.15
    base: 27.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.99
  coverage:
    artifact_dirs: 14
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 57.6
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/noaa-erddap/noaa-erddap-2026-06-20T190341.png
security:
- kind: domain-security
  name: NOAA ERDDAP Domain Security
  slug: noaa-erddap-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: noaa-erddap
tags:
- Oceanography
- Meteorology
- Climate
- Environmental Data
- gridded data
- Tabular Data
- Scientific Data
- Government
- NOAA
- Open Data
website: https://noaa.gov
---
