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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: European Space Agency (ESA) Agentic Access
  operation_count: 18
  slug: esa-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- description: 'OData-based catalogue interface for searching and downloading Copernicus Earth observation products from the Copernicus Data Space Ecosystem. Supports querying by spatial footprint, acquisition date, '
  name: Copernicus Data Space OData Catalogue API
  slug: copernicus-odata
- description: RESTful API interface providing access to various satellite imagery archives including raw data, rendered images, and statistical analysis without requiring local data downloads. Supports configurable
  name: Copernicus Sentinel Hub API
  slug: copernicus-sentinel-hub
- description: Standardised openEO interface enabling programmatic access and cloud processing of Earth observation datasets without local data management. Supports automatic scaling on cloud infrastructure. The fre
  name: Copernicus openEO API
  slug: copernicus-openeo
- description: OGC-compliant web services providing seamless satellite data access through standard GIS applications. Exposes WMS (Web Map Service), WMTS (Web Map Tile Service), WFS (Web Feature Service), and WCS (W
  name: Copernicus OGC API (WMS/WMTS/WFS/WCS)
  slug: copernicus-ogc
- description: Serverless computation service for generating higher-level products from archived lower-level Copernicus data using ESA processors. Supports single-item and batch processing workflows including CARD-B
  name: Copernicus On-Demand Processing (ODP) API
  slug: copernicus-on-demand-processing
- description: Heliophysics Application Programmer's Interface (HAPI) server providing access to ESA Space Weather Service Network data. Implements the COSPAR-recommended HAPI standard for streaming heliophysics tim
  name: ESA Space Weather HAPI Server
  slug: space-weather-hapi
- description: 'Table Access Protocol (TAP) service for the ESA Gaia stellar catalogue, the most precise astrometric survey of the Milky Way. Enables ADQL (Astronomical Data Query Language) queries against Gaia Data '
  name: ESA Gaia Archive TAP API
  slug: gaia-tap
- description: IVOA Table Access Protocol (TAP) service providing access to ESA legacy mission archives including Hipparcos (~118,000 stars with milliarcsecond accuracy, 42 data products across 59 tables), Cos-B gam
  name: ESASky Legacy TAP Service
  slug: esasky-legacy-tap
- description: GraphQL API for managing ESA Datalabs computational environments, data pipelines, data volumes, and user access controls. Provides 50+ query operations (datalab management, pipeline runs, user/role ma
  name: ESA Datalabs GraphQL API
  slug: datalabs-graphql
- description: Earth System Grid Federation (ESGF) RESTful API providing access to ESA Climate Change Initiative (CCI) observational products aligned with CMIP climate model data through the Obs4MIPs framework. Enab
  name: ESA CCI ESGF RESTful API
  slug: cci-esgf
- baseURL: https://catalogue.dataspace.copernicus.eu/odata/v1
  baseurl_source: declared
  description: The Bulk Transaction Extension API from European Space Agency (ESA) — 1 operation(s) for bulk transaction extension.
  name: European Space Agency (ESA) Bulk Transaction Extension API
  slug: esa-bulk-transaction-extension-api
- baseURL: https://catalogue.dataspace.copernicus.eu/odata/v1
  baseurl_source: declared
  description: The Collections API from European Space Agency (ESA) — 4 operation(s) for collections.
  name: European Space Agency (ESA) Collections API
  slug: esa-collections-api
- baseURL: https://catalogue.dataspace.copernicus.eu/odata/v1
  baseurl_source: declared
  description: The Conformance API from European Space Agency (ESA) — 1 operation(s) for conformance.
  name: European Space Agency (ESA) Conformance API
  slug: esa-conformance-api
- baseURL: https://catalogue.dataspace.copernicus.eu/odata/v1
  baseurl_source: declared
  description: The Copernicus Data Space Ecosystem (CDSE) Asset Level STAC Catalogue API from European Space Agency (ESA) — 1 operation(s) for copernicus data space ecosystem (cdse) asset level stac catalogue.
  name: European Space Agency (ESA) Copernicus Data Space Ecosystem (CDSE) Asset Level STAC Catalogue API
  slug: esa-copernicus-data-space-ecosystem-cdse-asset-level-stac-catalogue-api
- baseURL: https://catalogue.dataspace.copernicus.eu/odata/v1
  baseurl_source: declared
  description: The Filter Extension API from European Space Agency (ESA) — 2 operation(s) for filter extension.
  name: European Space Agency (ESA) Filter Extension API
  slug: esa-filter-extension-api
- baseURL: https://catalogue.dataspace.copernicus.eu/odata/v1
  baseurl_source: declared
  description: The Liveliness/Readiness API from European Space Agency (ESA) — 1 operation(s) for liveliness/readiness.
  name: European Space Agency (ESA) Liveliness/Readiness API
  slug: esa-liveliness-readiness-api
- baseURL: https://catalogue.dataspace.copernicus.eu/odata/v1
  baseurl_source: declared
  description: The Search API from European Space Agency (ESA) — 1 operation(s) for search.
  name: European Space Agency (ESA) Search API
  slug: esa-search-api
- baseURL: https://catalogue.dataspace.copernicus.eu/odata/v1
  baseurl_source: declared
  description: The Transaction Extension API from European Space Agency (ESA) — 4 operation(s) for transaction extension.
  name: European Space Agency (ESA) Transaction Extension API
  slug: esa-transaction-extension-api
artifact_total: 34
collections:
- collection_type: open
  name: Copernicus Data Space Ecosystem (CDSE) asset-level STAC catalogue Bulk Transaction Extension API
  slug: open-esa-bulk-transaction-extension-api
- collection_type: open
  name: Copernicus Data Space Ecosystem (CDSE) asset-level STAC catalogue Bulk Transaction Extension Collections API
  slug: open-esa-collections-api
- collection_type: open
  name: Copernicus Data Space Ecosystem (CDSE) asset-level STAC catalogue Bulk Transaction Extension Conformance API
  slug: open-esa-conformance-api
- collection_type: open
  name: Copernicus Data Space Ecosystem (CDSE) asset-level STAC catalogue Bulk Transaction Extension Copernicus Data Space Ecosystem (CDSE) Asset Level STAC Catalogue API
  slug: open-esa-copernicus-data-space-ecosystem-cdse-asset-level-stac-catalogue-api
- collection_type: open
  name: Copernicus Data Space Ecosystem (CDSE) asset-level STAC catalogue Bulk Transaction Extension Filter Extension API
  slug: open-esa-filter-extension-api
- collection_type: open
  name: Copernicus Data Space Ecosystem (CDSE) asset-level STAC catalogue Bulk Transaction Extension Liveliness/Readiness API
  slug: open-esa-liveliness-readiness-api
- collection_type: open
  name: Copernicus Data Space Ecosystem (CDSE) asset-level STAC catalogue Bulk Transaction Extension Search API
  slug: open-esa-search-api
- collection_type: open
  name: Copernicus Data Space Ecosystem (CDSE) asset-level STAC catalogue Bulk Transaction Extension API
  slug: open-esa-transaction-extension-api
common:
- group: agent
  href: https://artifacts.apis.io/esa/agentic-access/esa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/esa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/esa/security/esa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.esa.int/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.dataspace.copernicus.eu/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/esa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/european-space-agency
- group: commercial
  href: https://artifacts.apis.io/esa/plans/esa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/esa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/esa/rate-limits/esa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/esa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/esa/finops/esa-finops.yml
  title: ''
  type: FinOps
  url: finops/esa-finops.yml
- group: design
  href: https://artifacts.apis.io/esa/json-ld/esa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esa-context.jsonld
- group: docs
  href: https://artifacts.apis.io/esa/graphql/esa-graphql.md
  title: ''
  type: GraphQL
  url: graphql/esa-graphql.md
- group: company
  title: ''
  type: Blog
  url: https://www.esa.int/rssfeed/Our_Activities/Space_News
created: '2026-06-13'
description: The European Space Agency (ESA) provides public REST and standards-based APIs spanning Copernicus Earth observation (OData, STAC, Sentinel Hub, openEO, OGC, S3, On-Demand Processing), space weather monitoring (HAPI), astronomical mission archives (Gaia TAP, ESASky Legacy TAP), scientific data labs (Datalabs GraphQL), and climate change initiative datasets (ESGF, THREDDS, OpenSearch). Data includes Sentinel satellite imagery, solar and heliospheric time-series, gamma-ray and stellar catalogues, and multi-mission Earth observation products from European space programs.
finops:
- has_sources: true
  method: generated
  name: European Space Agency (ESA) Finops
  primary_unit: ''
  service_category: Earth Observation / Space Science
  slug: esa-finops
  template: false
graphqls:
- description: European Space Agency (ESA) Datalabs GraphQL API
  name: ESA Datalabs GraphQL API
  slug: esa-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/esa.png
jsonld:
- class_count: 22
  name: Esa Context
  property_count: 0
  slug: esa-context
layout: provider
modified: '2026-06-13'
name: European Space Agency (ESA)
nav: Providers
network: true
overview: 'European Space Agency (ESA) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Bulk Transaction Extension API, Collections API, Conformance API, and 15 more. Tagged areas include Earth Observation, Copernicus, Sentinel, Space Weather, and Astronomy.


  The European Space Agency (ESA) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  European Space Agency (ESA)''s developer surface includes documentation, GitHub presence, engineering blog, and 9 more developer resources.'
plans:
- name: European Space Agency (ESA) Plans Pricing
  plan_count: 2
  slug: esa-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 9
  name: European Space Agency (ESA) Rate Limits
  slug: esa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: European Space Agency (ESA) API Rules
  rule_count: 46
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 7
  slug: esa-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 60.4
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/esa/esa-2026-06-20T180819.png
security:
- kind: domain-security
  name: European Space Agency (ESA) Domain Security
  slug: esa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: esa
tags:
- Earth Observation
- Copernicus
- Sentinel
- Space Weather
- Astronomy
- Satellite Data
- Climate
- Geospatial
- STAC
- OData
- Remote Sensing
website: https://www.esa.int/
---
