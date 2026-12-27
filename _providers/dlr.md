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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DLR Agentic Access
  operation_count: 13
  slug: dlr-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- description: OGC Web Map Service providing visualization layers for DLR Earth observation imagery products including optical satellite data, hyperspectral imagery, and derived remote sensing products.
  name: EOC Imagery Web Map Service (WMS)
  slug: eoc-imagery-web-map-service-wms
- description: OGC Web Coverage Service providing direct download and extraction of coverage data for DLR Earth observation imagery products, supporting data subsetting and retrieval in scientific formats.
  name: EOC Imagery Web Coverage Service (WCS)
  slug: eoc-imagery-web-coverage-service-wcs
- description: OGC Web Map Service providing basemap and core geospatial reference layers from DLR including global mosaics and topographic reference data derived from DLR satellite missions.
  name: EOC Basemap Web Map Service (WMS)
  slug: eoc-basemap-web-map-service-wms
- description: OGC Web Coverage Service for DLR basemap and reference datasets including the SRTM X-SAR global digital elevation model mosaic, providing programmatic access to raw coverage data.
  name: EOC Basemap Web Coverage Service (WCS)
  slug: eoc-basemap-web-coverage-service-wcs
- description: OGC Web Map Service providing land cover and land use visualization layers from DLR research, including World Settlement Footprint, crop type mapping, forest structure, CORINE land cover, and urbaniza
  name: EOC Land Web Map Service (WMS)
  slug: eoc-land-web-map-service-wms
- description: OGC Web Map Service providing atmospheric data visualization layers from DLR including Sentinel-5P TROPOMI products for ozone, nitrogen dioxide, sulfur dioxide, formaldehyde, and cloud fraction.
  name: EOC Atmosphere Web Map Service (WMS)
  slug: eoc-atmosphere-web-map-service-wms
- description: 'Multi-mission web portal API for interactive access to the DLR Earth observation data holdings including browse-and-download features, time-series data access, OGC WMS/WFS/WMTS/TMS browsing services, '
  name: EOWEB GeoPortal API
  slug: eoweb-geoportal-api
- baseURL: https://geoservice.dlr.de/eoc/ogc/stac/v1
  baseurl_source: declared
  conformant_ops: 0
  description: essential characteristics of this API
  name: DLR Capabilities API
  slug: dlr-capabilities-api
- baseURL: https://geoservice.dlr.de/eoc/ogc/stac/v1
  baseurl_source: declared
  description: access to data (features)
  name: DLR Data API
  slug: dlr-data-api
- baseURL: https://geoservice.dlr.de/eoc/ogc/stac/v1
  baseurl_source: declared
  description: The STAC API from DLR — 1 operation(s) for stac.
  name: DLR STAC API
  slug: dlr-stac-api
artifact_total: 24
collections:
- collection_type: open
  name: EOC EO Products Service Capabilities API
  slug: open-dlr-capabilities-api
- collection_type: open
  name: EOC EO Products Service Capabilities Data API
  slug: open-dlr-data-api
- collection_type: open
  name: EOC EO Products Service Capabilities STAC API
  slug: open-dlr-stac-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.dlr.de/
- group: agent
  href: https://artifacts.apis.io/dlr/agentic-access/dlr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dlr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dlr/security/dlr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dlr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dlr/security/dlr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dlr-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://geoservice.dlr.de/web/
- group: other
  title: ''
  type: DataCatalog
  url: https://geoservice.dlr.de/data-assets/
- group: other
  title: ''
  type: DataAccess
  url: https://www.dlr.de/en/eoc/research-transfer/topics/satellite-data/data-access
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dlr-eoc
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/dlr/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/dlr/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/dlr/refs/heads/main/finops/finops.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eoweb.dlr.de/egp/resources/context/Login
- group: operate
  title: ''
  type: Contact
  url: https://www.dlr.de/en/eoc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dlr.de/en/privacy-policy
created: '2026-06-13'
description: The German Aerospace Center (DLR) Earth Observation Center (EOC) provides public APIs for accessing Earth observation satellite data, remote sensing products, and scientific datasets from German aerospace research missions. Services include OGC-compliant WMS, WCS, CSW, STAC, and WMTS endpoints covering atmospheric trace gases, digital elevation models, land cover, hyperspectral imagery, water resources, and more from missions such as TanDEM-X, TerraSAR-X, EnMAP, DESIS, and Sentinel series.
examples:
- key_count: 3
  name: Stac Collection Response
  slug: stac-collection-response
- key_count: 6
  name: Stac Search Request
  slug: stac-search-request
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://www.dlr.de/favicon.ico
json_schemas:
- name: DLR EOC STAC API Schema
  property_count: 3
  slug: eoc-stac-api
jsonld:
- class_count: 20
  name: Eoc Stac Api Context
  property_count: 17
  slug: eoc-stac-api
layout: provider
modified: '2026-06-13'
name: DLR
nav: Providers
network: true
overview: 'DLR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Capabilities API, Data API, STAC API, and 7 more. Tagged areas include Earth Observation, Remote Sensing, Satellite Data, Geospatial, and Aerospace.


  The DLR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DLR''s developer surface includes developer portal, GitHub presence, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 5
  slug: plans
random_paper: 2
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: DLR — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: dlr-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 13.3
      score: 22.8
      weight: 0.15
    base: 35.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.48
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 63.5
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dlr/dlr-2026-06-20T180058.png
security:
- kind: domain-security
  name: DLR Domain Security
  slug: dlr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DLR Vulnerability Disclosure
  slug: dlr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dlr
tags:
- Earth Observation
- Remote Sensing
- Satellite Data
- Geospatial
- Aerospace
- Open Data
- OGC
- STAC
- Atmospheric Science
- Digital Elevation Models
website: https://www.dlr.de/
---
