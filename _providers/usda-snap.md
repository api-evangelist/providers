---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: USDA SNAP Retailer Locator Agentic Access
  operation_count: 3
  slug: usda-snap-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://services1.arcgis.com/RLQu0rK7h4kbsBq5/arcgis/rest/services/snap_retailer_location_data/FeatureServer
  baseurl_source: declared
  description: Query SNAP retailer location records.
  name: USDA SNAP Retailer Locator Retailers API
  slug: usda-snap-retailers-api
- baseURL: https://services1.arcgis.com/RLQu0rK7h4kbsBq5/arcgis/rest/services/snap_retailer_location_data/FeatureServer
  baseurl_source: declared
  description: Feature service and layer metadata.
  name: USDA SNAP Retailer Locator Service API
  slug: usda-snap-service-api
artifact_total: 9
collections:
- collection_type: open
  name: SNAP Retailer Location Data Retailers API
  slug: open-usda-snap-retailers-api
- collection_type: open
  name: SNAP Retailer Location Data Retailers Service API
  slug: open-usda-snap-service-api
- collection_type: open
  name: USDA SNAP Retailer Location Data API
  slug: open-usda-snap
common:
- group: agent
  href: https://artifacts.apis.io/usda-snap/agentic-access/usda-snap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usda-snap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/usda-snap/security/usda-snap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usda-snap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fna.usda.gov/snap/retailer-locator
- group: docs
  title: ''
  type: Documentation
  url: https://developers.arcgis.com/rest/services-reference/enterprise/query-feature-service-layer/
- group: operate
  href: https://artifacts.apis.io/usda-snap/rate-limits/usda-snap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usda-snap-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/usda-snap/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-07-03'
description: The USDA Food and Nutrition Administration (FNA) - renamed from the Food and Nutrition Service (FNS) on June 1, 2026 - publishes an open, public geospatial API for the Supplemental Nutrition Assistance Program (SNAP) Retailer Locator. The data is hosted as an Esri ArcGIS Feature Service (snap_retailer_location_data) rather than a bespoke fns.usda.gov or api.fns.usda.gov endpoint, and is embedded directly in the public retailer locator tool at fna.usda.gov/snap/retailer-locator. It exposes point-in-time location records - name, address, city, state, zip, county, store type, latitude/longitude, and Healthy Incentive Program participation - for every currently authorized SNAP retailer nationwide (roughly a quarter million records as of the review date), queryable anonymously over REST with no API key, in JSON, GeoJSON, or PBF, with CSV/Shapefile/KML export also available through the ArcGIS Hub item page. Data is refreshed on a recurring basis by FNA; the service is read-only (Query
  only - no write capabilities).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/usda-snap.png
layout: provider
modified: '2026-07-03'
name: USDA SNAP Retailer Locator
nav: Providers
network: true
overview: 'USDA SNAP Retailer Locator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Retailers API and Service API. Tagged areas include SNAP, USDA, Food and Nutrition Administration, FNA, and FNS.


  The USDA SNAP Retailer Locator catalog on APIs.io includes 1 Spectral governance ruleset.


  USDA SNAP Retailer Locator''s developer surface includes documentation and 5 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 3
  name: USDA SNAP Retailer Locator Rate Limits
  slug: usda-snap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: USDA SNAP Retailer Locator API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: usda-snap-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.16
      facet: regulatory
      mean: 13.3
      score: 5.6
      weight: 0.15
    base: 24.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 23.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/usda-snap/usda-snap-2026-09-02T165228.png
security:
- kind: domain-security
  name: USDA SNAP Retailer Locator Domain Security
  slug: usda-snap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: usda-snap
tags:
- SNAP
- USDA
- Food and Nutrition Administration
- FNA
- FNS
- Retailer Locator
- Open Data
- ArcGIS
- GIS
- Government Data
- Food Assistance
website: https://www.fna.usda.gov/snap/retailer-locator
---
