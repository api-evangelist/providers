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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Copernicus Marine Toolbox provides the officially supported programmatic interface to the Copernicus Marine Data Store, available as both a Python library and CLI. Core operations include describe
  name: Copernicus Marine Toolbox API
  slug: copernicus-marine-toolbox-api
- description: The Copernicus Marine Web Map Tile Service (WMTS) is an OGC-compliant REST API for visualizing ocean data as raster map tiles. It supports GetCapabilities to discover available datasets and layers, Ge
  name: Copernicus Marine WMTS API
  slug: copernicus-marine-wmts-api
- description: The Copernicus Marine Catalogue Service for the Web (CSW) provides OGC-compliant metadata discovery over the full product catalogue. It supports GetCapabilities, DescribeRecord, GetRecords (search and
  name: Copernicus Marine CSW Catalogue API
  slug: copernicus-marine-csw-catalogue-api
artifact_total: 8
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marine.copernicus.eu/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://help.marine.copernicus.eu/en/
- group: auth
  title: ''
  type: Security
  url: https://www.copernicus.eu/en/services/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marine.copernicus.eu/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://marine.copernicus.eu/news/
- group: start
  title: ''
  type: Login
  url: https://www.copernicus.eu/user/login
- group: start
  title: ''
  type: GettingStarted
  url: https://marine.copernicus.eu/user-corner/getting-started
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mercator-ocean/copernicus-marine-toolbox/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mercator-ocean/copernicus-marine-toolbox/releases
- group: commercial
  title: EUPL-1.2
  type: License
  url: https://github.com/mercator-ocean/copernicus-marine-toolbox/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/copernicus-marine/security/copernicus-marine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copernicus-marine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marine.copernicus.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://help.marine.copernicus.eu/
- group: other
  title: ''
  type: DataStore
  url: https://data.marine.copernicus.eu/products
- group: other
  title: ''
  type: Registration
  url: https://data.marine.copernicus.eu/register
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/mercator-ocean
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/copernicus-marine-service
- group: company
  title: ''
  type: Blog
  url: https://marine.copernicus.eu/news
- group: commercial
  title: ''
  type: Pricing
  url: https://marine.copernicus.eu/access-data/
- group: commercial
  href: https://artifacts.apis.io/copernicus-marine/plans/copernicus-marine-plans.yml
  title: ''
  type: Plans
  url: plans/copernicus-marine-plans.yml
- group: operate
  href: https://artifacts.apis.io/copernicus-marine/rate-limits/copernicus-marine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/copernicus-marine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/copernicus-marine/finops/copernicus-marine-finops.yml
  title: ''
  type: FinOps
  url: finops/copernicus-marine-finops.yml
created: '2026-06-13'
description: The EU Copernicus Marine Environment Monitoring Service (CMEMS), operated by Mercator Ocean International, provides free and open access to authoritative information on the state of the global ocean and European regional seas. The service delivers ocean physical and biogeochemical data through multiple APIs covering temperature, salinity, sea level, currents, sea ice, and marine ecosystem variables from satellite observations, in situ measurements, and numerical model reanalysis and forecast products. Data can be accessed programmatically via the Copernicus Marine Toolbox (Python API and CLI), the OGC-compliant Web Map Tile Service (WMTS) for visualization, and the Catalogue Service for the Web (CSW) for product discovery. All services require a free Copernicus Marine account, except the CSW which is fully open, and there are no data volume quotas or download limits.
finops:
- has_sources: false
  method: generated
  name: Copernicus Marine Finops
  primary_unit: ''
  service_category: ''
  slug: copernicus-marine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/copernicus-marine.png
jsonld:
- class_count: 0
  name: Copernicus Marine Context
  property_count: 0
  slug: copernicus-marine
layout: provider
modified: '2026-06-13'
name: Copernicus Marine
nav: Providers
network: true
overview: 'Copernicus Marine is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Ocean, Marine, Oceanography, Sea Level, and Temperature.


  The Copernicus Marine catalog on APIs.io includes 1 JSON-LD context.


  Copernicus Marine''s developer surface includes support, getting-started guide, documentation, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Copernicus Marine Plans
  plan_count: 1
  slug: copernicus-marine-plans
random_paper: 4
rate_limits:
- limit_count: 0
  name: Copernicus Marine Rate Limits
  slug: copernicus-marine-rate-limits
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    - against: base
      contribution: -0.17
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 26.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  open_source:
    applies: true
    score: 25.0
  previous_composite: 27.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/copernicus-marine/copernicus-marine-2026-06-20T175018.png
security:
- kind: domain-security
  name: Copernicus Marine Domain Security
  slug: copernicus-marine-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: copernicus-marine
tags:
- Ocean
- Marine
- Oceanography
- Sea Level
- Temperature
- Salinity
- Currents
- Biogeochemistry
- Climate
- Environment
- Satellite
- Forecast
- Reanalysis
- Open Data
- EU
website: https://marine.copernicus.eu/
---
