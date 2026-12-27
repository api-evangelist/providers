---
access_model:
  confidence: medium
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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Capella Space Agentic Access
  operation_count: 16
  slug: capella-space-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- description: The Capella Tasking API lets customers submit imagery tasking requests against the Capella SAR constellation, configure collect parameters (geometry, resolution, polarization, look direction, off-nadi
  name: Capella Space Tasking API
  slug: capella-tasking-api
- description: The Capella Catalog API is a STAC-compliant search interface over the archive of SAR collects. Clients query the catalog by geometry, time, product type, resolution, and polarization to discover scene
  name: Capella Space Catalog API
  slug: capella-catalog-api
- description: The Capella Orders API submits and tracks orders for SAR products, manages order lifecycle, and returns signed download URLs for completed imagery via endpoints such as GET /orders/{orderId}/download.
  name: Capella Space Orders API
  slug: capella-orders-api
- baseURL: https://api.capellaspace.com
  baseurl_source: declared
  description: The Collects API from Capella Space — 1 operation(s) for collects.
  name: Capella Space Collects API
  slug: capella-space-collects-api
- baseURL: https://api.capellaspace.com
  baseurl_source: declared
  description: The Keys API from Capella Space — 1 operation(s) for keys.
  name: Capella Space Keys API
  slug: capella-space-keys-api
- baseURL: https://api.capellaspace.com
  baseurl_source: declared
  description: The Orders API from Capella Space — 3 operation(s) for orders.
  name: Capella Space Orders API
  slug: capella-space-orders-api
- baseURL: https://api.capellaspace.com
  baseurl_source: declared
  description: The RepeatRequests API from Capella Space — 4 operation(s) for repeatrequests.
  name: Capella Space RepeatRequests API
  slug: capella-space-repeatrequests-api
- baseURL: https://api.capellaspace.com
  baseurl_source: declared
  description: The Tasking API from Capella Space — 4 operation(s) for tasking.
  name: Capella Space Tasking API
  slug: capella-space-tasking-api
- baseURL: https://api.capellaspace.com
  baseurl_source: declared
  description: The Tiles API from Capella Space — 1 operation(s) for tiles.
  name: Capella Space Tiles API
  slug: capella-space-tiles-api
artifact_total: 38
collections:
- collection_type: open
  name: Capella Space Collects API
  slug: open-capella-space-collects-api
- collection_type: open
  name: Capella Space Collects Keys API
  slug: open-capella-space-keys-api
- collection_type: open
  name: Capella Space Collects Orders API
  slug: open-capella-space-orders-api
- collection_type: open
  name: Capella Space Collects RepeatRequests API
  slug: open-capella-space-repeatrequests-api
- collection_type: open
  name: Capella Space Collects Tasking API
  slug: open-capella-space-tasking-api
- collection_type: open
  name: Capella Space Collects Tiles API
  slug: open-capella-space-tiles-api
- collection_type: open
  name: Capella Space API
  slug: open-capella-space
common:
- group: other
  href: https://artifacts.apis.io/capella-space/capabilities/capella-space-capability-edges.yml
  title: Capella Space Business Capability Map
  type: CapabilityMap
  url: capabilities/capella-space-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/capella-space/plans/capella-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capella-space-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/capella-space/rate-limits/capella-space-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/capella-space-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/capella-space/finops/capella-space-finops.yml
  title: ''
  type: FinOps
  url: finops/capella-space-finops.yml
- group: agent
  href: https://artifacts.apis.io/capella-space/agentic-access/capella-space-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/capella-space-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/capella-space/security/capella-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capella-space-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/capella-space/authentication/capella-space-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capella-space-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.capellaspace.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.capellaspace.com/
- group: docs
  title: ''
  type: APIReference
  url: https://support.capellaspace.com/api-reference-and-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.capellaspace.com/
- group: start
  title: ''
  type: Console
  url: https://console.capellaspace.com/
- group: start
  title: ''
  type: Signup
  url: https://console.capellaspace.com/
- group: start
  title: ''
  type: Login
  url: https://console.capellaspace.com/
- group: operate
  title: ''
  type: Support
  url: https://support.capellaspace.com/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://support.capellaspace.com/
- group: company
  title: ''
  type: Blog
  url: https://www.capellaspace.com/insights
- group: company
  title: ''
  type: Newsroom
  url: https://www.capellaspace.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capellaspace
- group: build
  title: Capella Console Client (Python)
  type: SDKs
  url: https://github.com/capellaspace/console-client
- group: build
  title: Capella Console Client Docs
  type: SDKs
  url: https://capella-console-client.readthedocs.io/en/main/pages/api_reference.html
- group: build
  title: Capella Jupyter Notebooks
  type: SampleCode
  url: https://github.com/capellaspace/jupyter-notebooks
- group: build
  title: Capella Postman Collections
  type: SampleCode
  url: https://github.com/capellaspace/postman_collections
- group: build
  title: Capella SLC Reader
  type: SampleCode
  url: https://github.com/capellaspace/capella-reader
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/capella-space
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/capellaspace
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/CapellaSpace
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
created: '2026-05-23'
description: Capella Space operates a constellation of synthetic aperture radar (SAR) satellites and provides on-demand, high-resolution Earth-observation imagery through a self-service Console and public API. Customers can task the constellation with 15-minute scheduling cycles, search a STAC-based catalog of archive collects, place orders, and download imagery products for defense, intelligence, maritime, energy, insurance, and analytics use cases.
features:
- description: Self-service tasking of the SAR constellation with 15-minute scheduling cycles and multiple collection tiers.
  name: On-Demand SAR Tasking
- description: Spatio-Temporal Asset Catalog (STAC) compliant search interface for discovering archive collects.
  name: STAC Catalog
- description: Order management API for placing, tracking, and downloading SAR imagery products.
  name: Orders and Downloads
- description: SAR sensors collect through clouds and at night, providing reliable revisit for monitoring use cases.
  name: All-Weather, Day-Night Imaging
- description: Spotlight, stripmap, and sliding-spotlight products with sub-meter resolution options.
  name: Sub-0.5m Resolution Products
- description: Analytics products built on top of SAR collects for maritime domain awareness.
  name: Vessel Classification Analytics
- description: Subset of Capella imagery is available via the AWS Open Data registry.
  name: AWS Open Data
finops:
- has_sources: false
  method: generated
  name: Capella Space Finops
  primary_unit: ''
  service_category: API
  slug: capella-space-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/capella-space.png
integrations:
- description: Capella distributes imagery via AWS infrastructure and contributes to the AWS Open Data program.
  name: AWS
- description: Capella imagery is available through Esri's geospatial ecosystem.
  name: Esri ArcGIS
- description: Catalog conforms to the STAC specification, integrating with broader STAC tooling.
  name: STAC Ecosystem
layout: provider
modified: '2026-05-23'
name: Capella Space
nav: Providers
network: true
overview: 'Capella Space publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Collects API, Keys API, Orders API, and 6 more. Tagged areas include Synthetic Aperture Radar, SAR, Earth Observation, Satellite Imagery, and Geospatial.


  The Capella Space catalog on APIs.io includes 1 Spectral governance ruleset.


  Capella Space''s developer surface includes authentication, documentation, API reference, getting-started guide, developer console, signup flow, support, and 20 more developer resources.'
plans:
- name: Capella Space Plans Pricing
  plan_count: 1
  slug: capella-space-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Capella Space Rate Limits
  slug: capella-space-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Capella Space API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: capella-space-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 51.2
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/capella-space/capella-space-2026-06-20T173938.png
security:
- kind: authentication
  name: Capella Space Authentication
  slug: capella-space-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Capella Space Domain Security
  slug: capella-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capella-space
tags:
- Synthetic Aperture Radar
- SAR
- Earth Observation
- Satellite Imagery
- Geospatial
- STAC
- Remote Sensing
- Tasking
- Catalog
- Satellite
use_cases:
- description: Persistent monitoring of areas of interest for defense and intelligence customers.
  name: Defense and Intelligence
- description: Vessel detection, classification, and dark-ship monitoring.
  name: Maritime Domain Awareness
- description: Monitoring of pipelines, refineries, and energy assets through cloud and darkness.
  name: Energy Infrastructure
- description: Rapid imagery tasking and delivery for floods, earthquakes, and wildfires.
  name: Disaster Response
- description: Pre- and post-event imagery for insurance underwriting and claims adjudication.
  name: Insurance and Claims
website: https://www.capellaspace.com
---
