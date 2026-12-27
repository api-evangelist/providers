---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    openapi_examples: false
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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: National Geospatial-Intelligence Agency Agentic Access
  operation_count: 6
  slug: national-geospatial-intelligence-agency-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://earth-info.nga.mil/
  baseurl_source: declared
  description: Navdata clock state files.
  name: National Geospatial-Intelligence Agency Clock API
  slug: national-geospatial-intelligence-agency-clock-api
- baseURL: https://earth-info.nga.mil/
  baseurl_source: declared
  description: Earth Orientation Parameter Predictions in multiple formats.
  name: National Geospatial-Intelligence Agency EOPP API
  slug: national-geospatial-intelligence-agency-eopp-api
- baseURL: https://earth-info.nga.mil/
  baseurl_source: declared
  description: GPS ephemeris products, including Center of Mass and Antenna Phase Center variants.
  name: National Geospatial-Intelligence Agency Ephemeris API
  slug: national-geospatial-intelligence-agency-ephemeris-api
- baseURL: https://earth-info.nga.mil/
  baseurl_source: declared
  description: Short-term orbit prediction products.
  name: National Geospatial-Intelligence Agency Orbit API
  slug: national-geospatial-intelligence-agency-orbit-api
artifact_total: 15
collections:
- collection_type: open
  name: NGA Earth-Info REST Clock API
  slug: open-national-geospatial-intelligence-agency-clock-api
- collection_type: open
  name: NGA Earth-Info REST Clock EOPP API
  slug: open-national-geospatial-intelligence-agency-eopp-api
- collection_type: open
  name: NGA Earth-Info REST Clock Ephemeris API
  slug: open-national-geospatial-intelligence-agency-ephemeris-api
- collection_type: open
  name: NGA Earth-Info REST Clock Orbit API
  slug: open-national-geospatial-intelligence-agency-orbit-api
- collection_type: open
  name: NGA Earth-Info REST API
  slug: open-national-geospatial-intelligence-agency
common:
- group: commercial
  href: https://artifacts.apis.io/national-geospatial-intelligence-agency/plans/national-geospatial-intelligence-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-geospatial-intelligence-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-geospatial-intelligence-agency/rate-limits/national-geospatial-intelligence-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-geospatial-intelligence-agency-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-geospatial-intelligence-agency/finops/national-geospatial-intelligence-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/national-geospatial-intelligence-agency-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nga.mil/news/News.html
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nga.mil/feed.xml
- group: agent
  href: https://artifacts.apis.io/national-geospatial-intelligence-agency/agentic-access/national-geospatial-intelligence-agency-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-geospatial-intelligence-agency-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-geospatial-intelligence-agency/security/national-geospatial-intelligence-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-geospatial-intelligence-agency-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ngageoint
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nga
- group: company
  title: ''
  type: Website
  url: https://www.nga.mil/
- group: start
  title: ''
  type: Portal
  url: https://earth-info.nga.mil/
- group: other
  title: ''
  type: Tearline
  url: https://www.tearline.mil/
- group: operate
  title: ''
  type: Contact
  url: mailto:geomatics@nga.mil
created: '2024-12-25'
description: The National Geospatial-Intelligence Agency (NGA) is a combat support agency within the U.S. Department of Defense that provides geospatial intelligence in support of national security. Through its Office of Geomatics, NGA publishes the Earth-Info portal, which exposes a REST API in OpenAPI format for downloading GPS ephemeris products, Earth Orientation Parameter Predictions (EOPP), Navdata clock state files, and short-term orbit prediction products. NGA also maintains the WGS 84 reference frame, EGM2008 gravitational model, and the GEOTRANS coordinate conversion tool.
finops:
- has_sources: false
  method: generated
  name: National Geospatial-Intelligence Agency Finops
  primary_unit: request
  service_category: API
  slug: national-geospatial-intelligence-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-geospatial-intelligence-agency.png
layout: provider
modified: '2026-10-06'
name: National Geospatial-Intelligence Agency
nav: Providers
network: true
overview: 'National Geospatial-Intelligence Agency publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Clock API, EOPP API, Ephemeris API, and 1 more. Tagged areas include Federal Government, Geospatial, Intelligence, Defense, and Geomatics.


  The National Geospatial-Intelligence Agency catalog on APIs.io includes 1 Spectral governance ruleset.


  National Geospatial-Intelligence Agency''s developer surface includes engineering blog, developer portal, and 11 more developer resources.'
plans:
- name: National Geospatial-Intelligence Agency Plans Pricing
  plan_count: 3
  slug: national-geospatial-intelligence-agency-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: National Geospatial-Intelligence Agency Rate Limits
  slug: national-geospatial-intelligence-agency-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: National Geospatial-Intelligence Agency API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: national-geospatial-intelligence-agency-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 27.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.74
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.7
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
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/national-geospatial-intelligence-agency/national-geospatial-intelligence-agency-2026-06-20T190021.png
security:
- kind: domain-security
  name: National Geospatial-Intelligence Agency Domain Security
  slug: national-geospatial-intelligence-agency-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: national-geospatial-intelligence-agency
tags:
- Federal Government
- Geospatial
- Intelligence
- Defense
- Geomatics
website: https://www.nga.mil/
---
