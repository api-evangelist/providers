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
    pagination_ratio: na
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NASA CMR Agentic Access
  operation_count: 10
  slug: nasa-cmr-agentic-access
  summary_line: 10 operations
api_count: 2
apis:
- description: REST API for creating, updating, and deleting metadata records in the Common Metadata Repository. Supports collections, granules, variables, services, tools, and subscriptions. Requires EDL Bearer Tok
  name: CMR Ingest API
  slug: cmr-ingest
- description: REST API for managing Access Control Lists (ACLs) and checking user permissions across CMR concepts. Supports system, provider, single-instance, and catalog-item identity types. Enables fine-grained a
  name: CMR Access Control API
  slug: cmr-access-control
- description: Unified GraphQL interface for querying the Common Metadata Repository. Provides a single endpoint to search collections, granules, variables, tools, services, citations, visualizations, grids, groups,
  name: CMR GraphQL API
  slug: cmr-graphql
- description: SpatioTemporal Asset Catalog (STAC) compliant API wrapping the CMR Search API. Organizes the full NASA CMR catalog by provider and enables discovery of STAC collections and items. CMR-CLOUDSTAC varian
  name: CMR STAC API
  slug: cmr-stac
- description: 'OpenSearch-compliant API wrapper for CMR Search enabling standard OpenSearch client integration. Supports collection discovery with spatial and temporal parameters. Complements the native REST search '
  name: CMR OpenSearch API
  slug: cmr-opensearch
- baseURL: https://cmr.earthdata.nasa.gov/search
  baseurl_source: declared
  description: essential characteristics of this API
  name: NASA CMR Capabilities API
  slug: nasa-cmr-capabilities-api
- baseURL: https://cmr.earthdata.nasa.gov/search
  baseurl_source: declared
  description: Collection Search
  name: NASA CMR Collections API
  slug: nasa-cmr-collections-api
- baseURL: https://cmr.earthdata.nasa.gov/search
  baseurl_source: declared
  description: access to data (features)
  name: NASA CMR Data API
  slug: nasa-cmr-data-api
- baseURL: https://cmr.earthdata.nasa.gov/search
  baseurl_source: declared
  description: Extension to WFS3 Core to support STAC metadata model and search API
  name: NASA CMR STAC API
  slug: nasa-cmr-stac-api
artifact_total: 32
collections:
- collection_type: open
  name: CMR Search Capabilities API
  slug: open-nasa-cmr-capabilities-api
- collection_type: open
  name: CMR Search Capabilities Collections API
  slug: open-nasa-cmr-collections-api
- collection_type: open
  name: CMR Search Capabilities Data API
  slug: open-nasa-cmr-data-api
- collection_type: open
  name: CMR Search Capabilities STAC API
  slug: open-nasa-cmr-stac-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/nasa/cmr-stac/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/nasa/cmr-stac/releases
- group: agent
  href: https://artifacts.apis.io/nasa-cmr/agentic-access/nasa-cmr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nasa-cmr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nasa-cmr/security/nasa-cmr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nasa-cmr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.earthdata.nasa.gov/about/esdis/eosdis/cmr
- group: docs
  title: ''
  type: Documentation
  url: https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/cmr-api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/nasa
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/nasa/Common-Metadata-Repository
- group: operate
  title: ''
  type: Forums
  url: https://forum.earthdata.nasa.gov/
- group: start
  title: ''
  type: Login
  url: https://urs.earthdata.nasa.gov/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.earthdata.nasa.gov/
- group: company
  title: ''
  type: Blog
  url: https://www.earthdata.nasa.gov/news
- group: commercial
  href: https://artifacts.apis.io/nasa-cmr/plans/nasa-cmr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nasa-cmr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nasa-cmr/rate-limits/nasa-cmr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nasa-cmr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nasa-cmr/finops/nasa-cmr-finops.yml
  title: ''
  type: FinOps
  url: finops/nasa-cmr-finops.yml
created: '2026-06-13'
description: NASA Common Metadata Repository (CMR) is a high-performance metadata system that catalogs Earth science data collections, granules, variables, services, and tools across NASA data centers. It provides REST, GraphQL, STAC, OpenSearch, and CSW interfaces for discovering, searching, and ingesting metadata for satellite and Earth observation datasets spanning decades of NASA missions.
examples:
- key_count: 10
  name: NASA CMR Ingest Collection Request
  slug: nasa-cmr-ingest-collection-request
- key_count: 3
  name: NASA CMR Search Collections Response
  slug: nasa-cmr-search-collections-response
- key_count: 3
  name: NASA CMR Search Granules Response
  slug: nasa-cmr-search-granules-response
- key_count: 7
  name: NASA CMR Stac Landing Page
  slug: nasa-cmr-stac-landing-page
finops:
- has_sources: false
  method: generated
  name: NASA CMR Finops
  primary_unit: ''
  service_category: ''
  slug: nasa-cmr-finops
  template: true
graphqls:
- description: The NASA Common Metadata Repository (CMR) GraphQL API provides a unified interface for querying and managing Earth science metadata across NASA data centers. It exposes collections, granules, variable
  name: NASA CMR GraphQL API
  slug: nasa-cmr-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nasa-cmr.png
json_schemas:
- name: NASA CMR STAC Collection
  property_count: 7
  slug: nasa-cmr-stac-collection
- name: NASA CMR STAC Featurecollectiongeojson
  property_count: 6
  slug: nasa-cmr-stac-featureCollectionGeoJSON
- name: NASA CMR STAC Featuregeojson
  property_count: 5
  slug: nasa-cmr-stac-featureGeoJSON
- name: NASA CMR STAC Landingpage
  property_count: 3
  slug: nasa-cmr-stac-landingPage
- name: Link
  property_count: 6
  slug: nasa-cmr-stac-link
- name: NASA CMR STAC Searchbody
  property_count: 1
  slug: nasa-cmr-stac-searchBody
jsonld:
- class_count: 0
  name: Nasa Cmr Context
  property_count: 22
  slug: nasa-cmr-context
- class_count: 0
  name: Nasa Cmr Dataset Context
  property_count: 0
  slug: nasa-cmr-dataset
layout: provider
modified: '2026-06-13'
name: NASA CMR
nav: Providers
network: true
overview: 'NASA CMR publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Capabilities API, Collections API, Data API, and 6 more. Tagged areas include NASA, Earth Science, Satellite Data, Remote Sensing, and Geospatial.


  The NASA CMR catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  NASA CMR''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: NASA CMR Plans Pricing
  plan_count: 3
  slug: nasa-cmr-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 6
  name: NASA CMR Rate Limits
  slug: nasa-cmr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NASA CMR — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: nasa-cmr-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 35.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 61.8
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 40.5
  previous_composite: 34.4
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
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nasa-cmr/nasa-cmr-2026-06-20T185946.png
security:
- kind: domain-security
  name: NASA CMR Domain Security
  slug: nasa-cmr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nasa-cmr
tags:
- NASA
- Earth Science
- Satellite Data
- Remote Sensing
- Geospatial
- Open Data
- Metadata
- Collection
- Granules
website: https://www.earthdata.nasa.gov/about/esdis/eosdis/cmr
---
