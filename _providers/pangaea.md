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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PANGAEA Agentic Access
  operation_count: 6
  slug: pangaea-agentic-access
  summary_line: 6 operations
api_count: 3
apis:
- description: REST service for retrieving tabular dataset data filtered by dataset DOI and parameter values. Supports column selection, value filtering with range queries, and multiple filter criteria with AND/OR l
  name: PANGAEA Data Download Service - Filter by DOI
  slug: pangaea-data-download-service-filter-by-doi
- description: REST service for retrieving geoscientific measurements filtered by geographic bounding box, temporal range, depth constraints, and PANGAEA parameter IDs. Ideal for extracting cross-dataset measurement
  name: PANGAEA Data Download Service - Filter by Geo Parameters
  slug: pangaea-data-download-service-filter-by-geo-parameters
- description: OGC-compliant Web Map Service providing bathymetric (ocean depth) map layers for integration into GIS software. Hosted by AWI and based on PANGAEA bathymetry data collected from scientific expeditions
  name: PANGAEA Bathymetry WMS
  slug: pangaea-bathymetry-wms
- description: Elasticsearch-backed REST API for querying PANGAEA's controlled vocabulary and term dictionary used for classifying datasets by topic, parameter, and method.
  name: PANGAEA Term Dictionary API
  slug: pangaea-term-dictionary-api
- baseURL: https://ws.pangaea.de/es/pangaea/panmd/_search
  baseurl_source: declared
  description: Filter dataset data by DOI and parameter values
  name: PANGAEA DOI Filter API
  slug: pangaea-doi-filter-api
- baseURL: https://ws.pangaea.de/es/pangaea/panmd/_search
  baseurl_source: declared
  description: Filter cross-dataset data by geographic and temporal constraints
  name: PANGAEA Geo Filter API
  slug: pangaea-geo-filter-api
- baseURL: https://ws.pangaea.de/oai/provider
  baseurl_source: declared
  description: Open Archives Initiative Protocol for Metadata Harvesting 2.0
  name: PANGAEA OAI-PMH API
  slug: pangaea-oai-pmh-api
- baseURL: https://ws.pangaea.de/es/pangaea/panmd/_search
  baseurl_source: declared
  conformant_ops: 0
  description: Full-text and faceted dataset search
  name: PANGAEA Search API
  slug: pangaea-search-api
- baseURL: https://ws.pangaea.de/es/pangaea/panmd/_search
  baseurl_source: declared
  description: Controlled vocabulary and term dictionary
  name: PANGAEA Terms API
  slug: pangaea-terms-api
artifact_total: 24
collections:
- collection_type: open
  name: PANGAEA Data Download Services DOI Filter API
  slug: open-pangaea-doi-filter-api
- collection_type: open
  name: PANGAEA Data Download Services DOI Filter Geo Filter API
  slug: open-pangaea-geo-filter-api
- collection_type: open
  name: PANGAEA Data Download Services DOI Filter OAI-PMH API
  slug: open-pangaea-oai-pmh-api
- collection_type: open
  name: PANGAEA Data Download Services DOI Filter Search API
  slug: open-pangaea-search-api
- collection_type: open
  name: PANGAEA Data Download Services DOI Filter Terms API
  slug: open-pangaea-terms-api
common:
- group: commercial
  href: https://artifacts.apis.io/pangaea/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/pangaea/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pangaea/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://pangaea.de/news/
- group: company
  title: ''
  type: Website
  url: https://pangaea.de
- group: agent
  href: https://artifacts.apis.io/pangaea/agentic-access/pangaea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pangaea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pangaea/security/pangaea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pangaea-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pangaea/security/pangaea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pangaea-domain-security.yml
description: PANGAEA is a data publisher and library for earth and environmental science, providing open access to geoscientific datasets including ocean data, climate records, sediment cores, and environmental measurements from scientific expeditions worldwide.
examples:
- key_count: 7
  name: Download Data By Doi
  slug: download-data-by-doi
- key_count: 4
  name: Oai Pmh Harvest
  slug: oai-pmh-harvest
- key_count: 7
  name: Search By Bounding Box
  slug: search-by-bounding-box
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://www.pangaea.de/assets/img/pangaea-logo.png
layout: provider
modified: '2026-10-06'
name: PANGAEA
nav: Providers
network: true
overview: 'PANGAEA publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including DOI Filter API, Geo Filter API, OAI-PMH API, and 6 more. Tagged areas include Earth Science, Ocean Data, Climate Records, Environmental Science, and Geoscience.


  The PANGAEA catalog on APIs.io includes 1 Spectral governance ruleset.


  PANGAEA''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 37
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: PANGAEA API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 1
  slug: pangaea-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 13.3
      score: 15.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.8
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pangaea/pangaea-2026-06-20T191337.png
security:
- kind: domain-security
  name: PANGAEA Domain Security
  slug: pangaea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PANGAEA Vulnerability Disclosure
  slug: pangaea-vulnerability-disclosure
  summary_line: no policy recorded
slug: pangaea
tags:
- Earth Science
- Ocean Data
- Climate Records
- Environmental Science
- Geoscience
- Open Data
- Scientific Data
- Research Data
- OAI-PMH
- Research Repository
website: https://pangaea.de
---
