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
  name: National Interagency Fire Center Agentic Access
  operation_count: 4
  slug: national-interagency-fire-center-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://services3.arcgis.com/T4QMspbfLg3qTGWY/ArcGIS/rest/services
  baseurl_source: declared
  description: The FeatureServer API from National Interagency Fire Center — 1 operation(s) for featureserver.
  name: National Interagency Fire Center FeatureServer API
  slug: national-interagency-fire-center-featureserver-api
- baseURL: https://services3.arcgis.com/T4QMspbfLg3qTGWY/ArcGIS/rest/services
  baseurl_source: declared
  description: The Layer API from National Interagency Fire Center — 2 operation(s) for layer.
  name: National Interagency Fire Center Layer API
  slug: national-interagency-fire-center-layer-api
- baseURL: https://services3.arcgis.com/T4QMspbfLg3qTGWY/ArcGIS/rest/services
  baseurl_source: declared
  description: The Services API from National Interagency Fire Center — 1 operation(s) for services.
  name: National Interagency Fire Center Services API
  slug: national-interagency-fire-center-services-api
artifact_total: 14
collections:
- collection_type: open
  name: NIFC ArcGIS REST Services FeatureServer API
  slug: open-national-interagency-fire-center-featureserver-api
- collection_type: open
  name: NIFC ArcGIS REST Services FeatureServer Layer API
  slug: open-national-interagency-fire-center-layer-api
- collection_type: open
  name: NIFC ArcGIS REST FeatureServer Services API
  slug: open-national-interagency-fire-center-services-api
- collection_type: open
  name: NIFC ArcGIS REST Services API
  slug: open-national-interagency-fire-center
common:
- group: commercial
  href: https://artifacts.apis.io/national-interagency-fire-center/plans/national-interagency-fire-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-interagency-fire-center-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-interagency-fire-center/rate-limits/national-interagency-fire-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-interagency-fire-center-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-interagency-fire-center/finops/national-interagency-fire-center-finops.yml
  title: ''
  type: FinOps
  url: finops/national-interagency-fire-center-finops.yml
- group: agent
  href: https://artifacts.apis.io/national-interagency-fire-center/agentic-access/national-interagency-fire-center-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-interagency-fire-center-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-interagency-fire-center/security/national-interagency-fire-center-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/national-interagency-fire-center-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/national-interagency-fire-center/security/national-interagency-fire-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-interagency-fire-center-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-interagency-fire-center
- group: company
  title: ''
  type: Website
  url: https://www.nifc.gov/
- group: start
  title: ''
  type: Portal
  url: https://data-nifc.opendata.arcgis.com/
created: '2024-12-03'
description: The National Interagency Fire Center (NIFC) is a collaborative effort between multiple federal agencies to address wildfires and other emergency incidents around the United States. NIFC serves as a centralized command center for coordinating resources, personnel, and information to effectively respond to and manage wildfires. NIFC publishes authoritative geospatial data through ArcGIS REST services and its open data portal.
finops:
- has_sources: false
  method: generated
  name: National Interagency Fire Center Finops
  primary_unit: request
  service_category: API
  slug: national-interagency-fire-center-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-interagency-fire-center.png
layout: provider
modified: '2026-05-19'
name: National Interagency Fire Center
nav: Providers
network: true
overview: 'National Interagency Fire Center publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: FeatureServer API, Layer API, and Services API. Tagged areas include Emergency Management, Federal Government, Geospatial, and Wildfire.


  The National Interagency Fire Center catalog on APIs.io includes 1 Spectral governance ruleset.


  National Interagency Fire Center''s developer surface includes developer portal and 8 more developer resources.'
plans:
- name: National Interagency Fire Center Plans Pricing
  plan_count: 3
  slug: national-interagency-fire-center-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: National Interagency Fire Center Rate Limits
  slug: national-interagency-fire-center-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: National Interagency Fire Center API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: national-interagency-fire-center-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 13.3
      score: 15.6
      weight: 0.15
    base: 26.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.7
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
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/national-interagency-fire-center/national-interagency-fire-center-2026-06-20T190038.png
security:
- kind: domain-security
  name: National Interagency Fire Center Domain Security
  slug: national-interagency-fire-center-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: National Interagency Fire Center Vulnerability Disclosure
  slug: national-interagency-fire-center-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: national-interagency-fire-center
tags:
- Emergency Management
- Federal Government
- Geospatial
- Wildfire
website: https://www.nifc.gov/
---
