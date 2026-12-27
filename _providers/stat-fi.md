---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Statistics Finland Agentic Access
  operation_count: 192
  slug: stat-fi-agentic-access
  summary_line: 192 operations · 1 acting
api_count: 4
apis:
- description: 'PxWeb API v1 for the StatFin and other Statistics Finland PxWeb databases: browse database tables and query data with JSON POST queries.'
  name: Statistics Finland PxWeb Database API (StatFin)
  slug: pxweb-statfin
- description: Open geographic data of Statistics Finland served over OGC WMS and WFS from GeoServer at geo.stat.fi.
  name: Statistics Finland Geographic Data Interfaces (WMS/WFS)
  slug: geographic-data
- baseURL: https://api.stat.fi/content
  baseurl_source: declared
  description: The Calendar API from Statistics Finland — 1 operation(s) for calendar.
  name: Statistics Finland Calendar API
  slug: stat-fi-calendar-api
- baseURL: https://geo.stat.fi:443/inspire/ogc/api/pd
  baseurl_source: declared
  description: Essential characteristics of this API including information about the data
  name: Statistics Finland Capabilities API
  slug: stat-fi-capabilities-api
- baseURL: https://api.stat.fi/classificationservice/open
  baseurl_source: declared
  description: The ClassificationFamilies API from Statistics Finland — 2 operation(s) for classificationfamilies.
  name: Statistics Finland Classification Families API
  slug: stat-fi-classificationfamilies-api
- baseURL: https://api.stat.fi/classificationservice/open
  baseurl_source: declared
  description: The Classifications API from Statistics Finland — 4 operation(s) for classifications.
  name: Statistics Finland Classifications API
  slug: stat-fi-classifications-api
- baseURL: https://api.stat.fi/classificationservice/open
  baseurl_source: declared
  description: The ClassificationSeries API from Statistics Finland — 2 operation(s) for classificationseries.
  name: Statistics Finland Classification Series API
  slug: stat-fi-classificationseries-api
- baseURL: https://api.stat.fi/classificationservice/open
  baseurl_source: declared
  description: The CorrespondenceTables API from Statistics Finland — 4 operation(s) for correspondencetables.
  name: Statistics Finland Correspondence Tables API
  slug: stat-fi-correspondencetables-api
- baseURL: https://api.stat.fi/content
  baseurl_source: declared
  description: The Current API from Statistics Finland — 1 operation(s) for current.
  name: Statistics Finland Current API
  slug: stat-fi-current-api
- baseURL: https://api.stat.fi/px/beta
  baseurl_source: declared
  description: The Data API from Statistics Finland — 1 operation(s) for data.
  name: Statistics Finland Data API
  slug: stat-fi-data-api
- baseURL: https://api.stat.fi/px/beta
  baseurl_source: declared
  description: The Databases API from Statistics Finland — 1 operation(s) for databases.
  name: Statistics Finland Databases API
  slug: stat-fi-databases-api
- baseURL: https://geo.stat.fi:443/inspire/ogc/api/pd
  baseurl_source: declared
  description: Access to data (features).
  name: Statistics Finland Features API
  slug: stat-fi-features-api
- baseURL: https://api.stat.fi/px/beta
  baseurl_source: declared
  description: The Metadata API from Statistics Finland — 1 operation(s) for metadata.
  name: Statistics Finland Metadata API
  slug: stat-fi-metadata-api
- baseURL: https://api.stat.fi/content
  baseurl_source: declared
  description: The Publications API from Statistics Finland — 1 operation(s) for publications.
  name: Statistics Finland Publications API
  slug: stat-fi-publications-api
- baseURL: https://api.stat.fi/classificationservice/open
  baseurl_source: declared
  description: The RepairState API from Statistics Finland — 3 operation(s) for repairstate.
  name: Statistics Finland Repair State API
  slug: stat-fi-repairstate-api
- baseURL: https://api.stat.fi/classificationservice/open
  baseurl_source: declared
  description: The Search API from Statistics Finland — 7 operation(s) for search.
  name: Statistics Finland Search API
  slug: stat-fi-search-api
- baseURL: https://api.stat.fi/px/beta
  baseurl_source: declared
  description: The Tables API from Statistics Finland — 1 operation(s) for tables.
  name: Statistics Finland Tables API
  slug: stat-fi-tables-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/stat-fi/capabilities/stat-fi-capability-edges.yml
  title: Statistics Finland Business Capability Map
  type: CapabilityMap
  url: capabilities/stat-fi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stat-fi/agentic-access/stat-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stat-fi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stat-fi/rate-limits/stat-fi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stat-fi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stat-fi/plans/stat-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stat-fi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stat-fi/rules/stat-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/stat-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/stat-fi/json-ld/stat-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stat-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/stat-fi/vocabulary/stat-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stat-fi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stat-fi/data-model/stat-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stat-fi-data-model.yml
- group: design
  href: https://artifacts.apis.io/stat-fi/conventions/stat-fi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stat-fi-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://stat.fi/en/services/statistical-data-services/open-data-and-interfaces/interface-use-of-databases/instructions-for-updating-interface-queries
- group: design
  href: https://artifacts.apis.io/stat-fi/lifecycle/stat-fi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stat-fi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stat-fi/errors/stat-fi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stat-fi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stat-fi/conformance/stat-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stat-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stat-fi/mcp/stat-fi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stat-fi-mcp.yml
- group: other
  href: https://artifacts.apis.io/stat-fi/hosts/stat-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stat-fi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stat-fi/authentication/stat-fi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stat-fi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stat-fi/security/stat-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stat-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stat.fi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stat.fi/en/services/statistical-data-services/open-data-and-interfaces
- group: docs
  title: ''
  type: Documentation
  url: https://stat.fi/en/services/statistical-data-services/open-data-and-interfaces/interface-use-of-databases
- group: docs
  title: ''
  type: APIReference
  url: https://api.stat.fi/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StatisticsFinland
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stat.fi/en/about-us/get-to-know-statistics-finland/data-protection
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/licenses/by/4.0/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/statisticsfinland/PxMCP
created: '2026-11-11'
description: Statistics Finland (Tilastokeskus, Statistikcentralen) is Finland's national statistical institute. It publishes official statistics as open data under CC BY 4.0 through the PxWeb StatFin database API (pxdata.stat.fi), a new PxApi (beta) and Content API on api.stat.fi, an open classifications API, WMS/WFS geographic interfaces and an INSPIRE OGC API - Features service on geo.stat.fi, and an open-source self-hosted MCP server (PxMCP) for its PX API.
image: https://tkcdn.azureedge.net/icons/apple-touch-icon.png
json_schemas:
- name: ClassificationFamily
  property_count: 5
  slug: stat-fi-classification-family
- name: ClassificationItemWithClassificationMinMin
  property_count: 5
  slug: stat-fi-classification-item-with-classification-min-min
- name: ClassificationMin
  property_count: 6
  slug: stat-fi-classification-min
- name: CorrespondenceTableMin
  property_count: 6
  slug: stat-fi-correspondence-table-min
- name: CorrespondenceTable
  property_count: 7
  slug: stat-fi-correspondence-table
- name: currentResponse
  property_count: 1
  slug: stat-fi-current-response
- name: DataBaseListingItem
  property_count: 6
  slug: stat-fi-data-base-listing-item
- name: Filter
  property_count: 2
  slug: stat-fi-filter
- name: JsonStat2
  property_count: 13
  slug: stat-fi-json-stat2
- name: MapMinMin
  property_count: 6
  slug: stat-fi-map-min-min
- name: PagedTableList
  property_count: 2
  slug: stat-fi-paged-table-list
- name: publicationsResponse
  property_count: 2
  slug: stat-fi-publications-response
- name: SearchResponse
  property_count: 3
  slug: stat-fi-search-response
- name: StatisticalValue_by_AreaStatisticalUnit_4500k_EPSG_3067_2019FeatureGeoJSON
  property_count: 4
  slug: stat-fi-statistical-value-by-area-statistical-unit-4500k-epsg-3067-2019-feature-geo-json
- name: StatisticalValue_by_AreaStatisticalUnit_4500k_EPSG_3067_2020FeatureGeoJSON
  property_count: 4
  slug: stat-fi-statistical-value-by-area-statistical-unit-4500k-epsg-3067-2020-feature-geo-json
- name: StatisticalValue_by_AreaStatisticalUnit_4500k_EPSG_3067_2021FeatureGeoJSON
  property_count: 4
  slug: stat-fi-statistical-value-by-area-statistical-unit-4500k-epsg-3067-2021-feature-geo-json
- name: StatisticalValue_by_AreaStatisticalUnit_4500k_EPSG_3067_2022FeatureGeoJSON
  property_count: 4
  slug: stat-fi-statistical-value-by-area-statistical-unit-4500k-epsg-3067-2022-feature-geo-json
- name: StatisticalValue_by_AreaStatisticalUnit_4500k_EPSG_3067_2023FeatureGeoJSON
  property_count: 4
  slug: stat-fi-statistical-value-by-area-statistical-unit-4500k-epsg-3067-2023-feature-geo-json
- name: StatisticalValue_by_AreaStatisticalUnit_4500k_EPSG_3067_2024FeatureGeoJSON
  property_count: 4
  slug: stat-fi-statistical-value-by-area-statistical-unit-4500k-epsg-3067-2024-feature-geo-json
- name: unpublishedPublicationsResponse
  property_count: 2
  slug: stat-fi-unpublished-publications-response
jsonld:
- class_count: 120
  name: Stat Fi Context
  property_count: 104
  slug: stat-fi-context
layout: provider
mcp_servers:
- description: 'Open-source (Apache-2.0) MCP server published by Statistics Finland that exposes the PxApi Beta (https://api.stat.fi/px/beta) as tools for LLM agents. Built with .NET 10; it is self-hosted: it listens'
  name: Statistics Finland PxMCP
  slug: statistics-finland-pxmcp
modified: '2026-11-11'
name: Statistics Finland
nav: Providers
network: true
overview: 'Statistics Finland publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Calendar API, Capabilities API, Classification Families API, and 14 more. Tagged areas include Company, Government, Statistics, Open Data, and Finland.


  The Statistics Finland catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Statistics Finland''s developer surface includes authentication, documentation, API reference, and 23 more developer resources.'
plans:
- name: Statistics Finland Plans Pricing
  plan_count: 1
  slug: stat-fi-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: Statistics Finland Rate Limits
  slug: stat-fi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Statistics Finland API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 13
  slug: stat-fi-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 43.5
    discoverability: 70.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Statistics Finland Authentication
  slug: stat-fi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Statistics Finland Domain Security
  slug: stat-fi-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: stat-fi
tags:
- Company
- Government
- Statistics
- Open Data
- Finland
- Geospatial
- OGC
- PX Web
website: https://stat.fi
---
