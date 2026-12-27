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
  name: JAXA Agentic Access
  operation_count: 3
  slug: jaxa-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: 'Provides access to over 100 Earth observation satellite datasets from JAXA missions including ALOS, GCOM-C, and GCOM-W. Delivers data in Cloud Optimized GeoTIFF (COG) format through a STAC-compatible '
  name: JAXA Earth API
  slug: jaxa-earth-api
- description: OGC-compliant web services for searching and accessing JAXA Earth observation satellite products from missions including GCOM-W (AMSR2), GCOM-C (SGLI), and GSMaP precipitation products. Provides Catal
  name: G-Portal Web API
  slug: g-portal-web-api
- description: Provides global satellite-based precipitation estimates through the Global Satellite Mapping of Precipitation (GSMaP) product. Delivers near-real-time and archive rainfall rate data at 0.1-degree reso
  name: GSMaP Global Rainfall Watch API
  slug: gsmap-global-rainfall-watch-api
- description: Online search and ordering system for ALOS and ALOS-2 synthetic aperture radar and optical observation data. Authorized users can search observation archives, review observation plans, and order stand
  name: ALOS User Interface Gateway 2 (AUIG2)
  slug: alos-user-interface-gateway-2-auig2
- description: Provides near-real-time and archive access to Himawari geostationary meteorological satellite imagery and derived products. Data accessible via FTP from the P-Tree (Public ftp/http-based data TREe) se
  name: JAXA Himawari P-Tree Data Service
  slug: jaxa-himawari-p-tree-data-service
- baseURL: https://data.earth.jaxa.jp/
  baseurl_source: declared
  description: Catalog Services for the Web - search satellite observation collections and granules
  name: JAXA CSW API
  slug: jaxa-csw-api
- baseURL: https://data.earth.jaxa.jp/
  baseurl_source: declared
  description: Web Coverage Service - retrieve raw coverage/raster data from satellite datasets
  name: JAXA WCS API
  slug: jaxa-wcs-api
- baseURL: https://data.earth.jaxa.jp/
  baseurl_source: declared
  description: Web Map Service - retrieve map imagery from satellite datasets
  name: JAXA WMS API
  slug: jaxa-wms-api
artifact_total: 17
collections:
- collection_type: open
  name: G-Portal Web CSW API
  slug: open-jaxa-csw-api
- collection_type: open
  name: G-Portal Web CSW WCS API
  slug: open-jaxa-wcs-api
- collection_type: open
  name: G-Portal Web CSW WMS API
  slug: open-jaxa-wms-api
common:
- group: company
  title: ''
  type: Website
  url: https://jaxa.jp
- group: agent
  href: https://artifacts.apis.io/jaxa/agentic-access/jaxa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jaxa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jaxa/security/jaxa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jaxa-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://earth.jaxa.jp/en/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/jaxa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://global.jaxa.jp/policy.html
- group: other
  title: ''
  type: IntellectualProperty
  url: https://global.jaxa.jp/about/ip_policy/index_e.html
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/jaxa/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/jaxa/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/jaxa/refs/heads/main/finops/finops.yml
- group: other
  href: https://artifacts.apis.io/jaxa/privacy/jaxa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jaxa-privacy-policy.yml
created: '2026-06-13'
description: Japan Aerospace Exploration Agency (JAXA) provides public APIs and data services for satellite Earth observation data, including GCOM/ALOS satellite imagery, global precipitation mapping, greenhouse gas monitoring, and scientific mission data from Japanese space programs.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jaxa.png
layout: provider
modified: '2026-09-16'
name: JAXA
nav: Providers
network: true
overview: 'JAXA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including CSW API, WCS API, WMS API, and 5 more. Tagged areas include Space, Satellite, Earth Observation, Remote Sensing, and Geospatial.


  The JAXA catalog on APIs.io includes 1 Spectral governance ruleset.


  JAXA''s developer surface includes developer portal, GitHub presence, and 9 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 20
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: JAXA API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: jaxa-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 28.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.26
  coverage:
    artifact_dirs: 16
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 27.3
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
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/jaxa/jaxa-2026-06-20T183708.png
security:
- kind: domain-security
  name: JAXA Domain Security
  slug: jaxa-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jaxa
tags:
- Space
- Satellite
- Earth Observation
- Remote Sensing
- Geospatial
- Climate
- Environment
- Precipitation
- Greenhouse Gas
- Japan
website: https://jaxa.jp
---
