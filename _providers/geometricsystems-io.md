---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: GeoMetric Systems Agentic Access
  operation_count: 45
  slug: geometricsystems-io-agentic-access
  summary_line: 45 operations · 1 acting
api_count: 1
apis:
- description: Official remote Model Context Protocol server (Streamable HTTP) exposing the GeoMetric Systems API through three progressive-disclosure tools (tool_search, describe_tool, call_tool), plus a local stdi
  name: GeoMetric Systems MCP Server
  slug: geometricsystems-mcp
- baseURL: https://api.geometricsystems.io
  baseurl_source: declared
  description: 'Cloud-masked vegetation vigor, thermal crop water stress (CWSI), 20m nitrogen/residue/burn spectral indices (NDRE, NDTI, NBR), all-weather radar biomass change & red-edge stress, forest carbon stock, '
  name: GeoMetric Systems Canopy, Crop & Satellite Intelligence API
  slug: geometricsystems-io-canopy-crop-satellite-intelligence-api
- baseURL: https://api.geometricsystems.io
  baseurl_source: declared
  description: Live snowpack depth, snow-water equivalent, melt & bare-ground ETA, radiative frost/inversion risk, and multi-year surface water, flooding & ice progression timelines.
  name: GeoMetric Systems Cryosphere & Winter Risk API
  slug: geometricsystems-io-cryosphere-winter-risk-api
- baseURL: https://api.geometricsystems.io
  baseurl_source: declared
  description: Cryptographically auditable (`SHA-256`) 10-peril historical hazard verification, live & historical orbital lightning strike verification, global earthquake shaking intensity, global floodplain & 100-y
  name: GeoMetric Systems Environmental Hazards & Parametric Risk API
  slug: geometricsystems-io-environmental-hazards-parametric-risk-api
- baseURL: https://api.geometricsystems.io
  baseurl_source: declared
  description: Actionable ground-entry trafficability, hourly spray drift & inversion clearance, and crop harvest drydown windows.
  name: GeoMetric Systems Field Operations & Dispatch API
  slug: geometricsystems-io-field-operations-dispatch-api
- baseURL: https://api.geometricsystems.io
  baseurl_source: declared
  description: Hyperlocal live microclimate telemetry, 1–14 day agronomic forecasts, global wildfire smoke & crop-ozone air quality, and bare-earth terrain & LiDAR height profiles with dual-unit area.
  name: GeoMetric Systems Precision Microclimate & Terrain API
  slug: geometricsystems-io-precision-microclimate-terrain-api
- baseURL: https://api.geometricsystems.io
  baseurl_source: declared
  description: 3D building footprints & LiDAR heights, net parcel buildability, Zone 0/1/2 wildfire defensible space, any-day 360° solar shadow horizons, wetland & riparian buffer compliance, ASCE 7 wind exposure, 1
  name: GeoMetric Systems Site Intelligence (3D LiDAR, Structures & Compliance) API
  slug: geometricsystems-io-site-intelligence-3d-lidar-structures-compliance-api
- baseURL: https://api.geometricsystems.io
  baseurl_source: declared
  description: Parcel soil-water hydraulic curves, multi-depth moisture & frozen-ground profiles, crop water balance, multi-year precipitation/snowpack archives, US stream-reach discharge forecasts, 40-year surface-
  name: GeoMetric Systems Soil & Hydrology API
  slug: geometricsystems-io-soil-hydrology-api
- baseURL: https://api.geometricsystems.io
  baseurl_source: declared
  description: Public service liveness check and authenticated monthly quota & rate-limit status.
  name: GeoMetric Systems System & Account API
  slug: geometricsystems-io-system-account-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/geometricsystems-io/agentic-access/geometricsystems-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geometricsystems-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/geometricsystems-io/rate-limits/geometricsystems-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geometricsystems-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/geometricsystems-io/plans/geometricsystems-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geometricsystems-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/geometricsystems-io/rules/geometricsystems-io-rules.yml
  title: ''
  type: Spectral
  url: rules/geometricsystems-io-rules.yml
- group: design
  href: https://artifacts.apis.io/geometricsystems-io/json-ld/geometricsystems-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geometricsystems-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/geometricsystems-io/vocabulary/geometricsystems-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geometricsystems-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/geometricsystems-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/geometricsystems-io/data-model/geometricsystems-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geometricsystems-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/geometricsystems-io/conventions/geometricsystems-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/geometricsystems-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://geometricsystems.io/api-terms
- group: design
  href: https://artifacts.apis.io/geometricsystems-io/lifecycle/geometricsystems-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/geometricsystems-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/geometricsystems-io/errors/geometricsystems-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geometricsystems-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geometricsystems-io/conformance/geometricsystems-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geometricsystems-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geometricsystems-io/llms/geometricsystems-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geometricsystems-io-llms.txt
- group: build
  href: https://artifacts.apis.io/geometricsystems-io/mcp/geometricsystems-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/geometricsystems-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/geometricsystems-io/mcp/geometricsystems-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/geometricsystems-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/geometricsystems-io/well-known/geometricsystems-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geometricsystems-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/geometricsystems-io/hosts/geometricsystems-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/geometricsystems-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/geometricsystems-io/vendors/geometricsystems-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/geometricsystems-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/geometricsystems-io/packages/geometricsystems-io-packages.yml
  title: ''
  type: SDKs
  url: packages/geometricsystems-io-packages.yml
- group: build
  href: https://artifacts.apis.io/geometricsystems-io/packages/geometricsystems-io-packages.yml
  title: ''
  type: Packages
  url: packages/geometricsystems-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/geometricsystems-io/authentication/geometricsystems-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geometricsystems-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://geometricsystems.io/
- group: auth
  href: https://artifacts.apis.io/geometricsystems-io/security/geometricsystems-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geometricsystems-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://geometricsystems.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://geometricsystems.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://geometricsystems.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://geometricsystems.io/#tiers
- group: start
  title: ''
  type: SignUp
  url: https://geometricsystems.io/developers/signup
- group: start
  title: ''
  type: Login
  url: https://geometricsystems.io/developers/keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geometricsystems.io/terms
- group: commercial
  title: API Terms of Use
  type: TermsOfService
  url: https://geometricsystems.io/api-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geometricsystems.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://geometricsystems.io/privacy
created: '2026-12-25'
description: 'GeoMetric Systems publishes a parcel-level geospatial and environmental intelligence REST API at api.geometricsystems.io: 3D LiDAR site intelligence (structures, buildability, wildfire defensible space, solar shadow horizons, wetland compliance, wind exposure, drone landing zones), soil and hydrology, geology and mining prospecting, cryosphere and winter risk, canopy, crop, carbon and EUDR deforestation analytics, microclimate and terrain, and SHA-256 auditable parametric hazard verification. Requests take a WGS84 point or GeoJSON polygon and use Bearer API keys; the company also runs an official remote MCP server and a PyPI stdio MCP package for AI agents.'
image: https://geometricsystems.io/brand/gms-og-preview.png
json_schemas:
- name: EarthquakeHistoryResponse
  property_count: 20
  slug: geometricsystems-io-earthquake-history-response
- name: GeologyMineralResponse
  property_count: 19
  slug: geometricsystems-io-geology-mineral-response
- name: LightningHistoryRequest
  property_count: 10
  slug: geometricsystems-io-lightning-history-request
- name: LightningHistoryResponse
  property_count: 20
  slug: geometricsystems-io-lightning-history-response
- name: MiningProspectResponse
  property_count: 25
  slug: geometricsystems-io-mining-prospect-response
- name: ShadowHorizonResponse
  property_count: 17
  slug: geometricsystems-io-shadow-horizon-response
jsonld:
- class_count: 103
  name: Geometricsystems Io Context
  property_count: 529
  slug: geometricsystems-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.geometricsystems.io requiring an API key; 3 tools listed.
  name: GeoMetric Systems MCP Server
  slug: geometricsystems-mcp-remote
modified: '2026-12-25'
name: GeoMetric Systems
nav: Providers
network: true
overview: 'GeoMetric Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Canopy, Crop & Satellite Intelligence API, Cryosphere & Winter Risk API, Environmental Hazards & Parametric Risk API, and 6 more. Tagged areas include Company, Geospatial, Climate, Weather, and Hydrology.


  The GeoMetric Systems catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GeoMetric Systems'' developer surface includes authentication, documentation, API reference, pricing, signup flow, and 29 more developer resources.'
plans:
- name: GeoMetric Systems Plans Pricing
  plan_count: 4
  slug: geometricsystems-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 8
  name: GeoMetric Systems Rate Limits
  slug: geometricsystems-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: GeoMetric Systems API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 7
  slug: geometricsystems-io-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 16.6
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.34
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 83.6
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GeoMetric Systems Authentication
  slug: geometricsystems-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GeoMetric Systems Domain Security
  slug: geometricsystems-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: geometricsystems-io-field-operations-dispatch
  slug: geometricsystems-io-field-operations-dispatch
  url: https://artifacts.apis.io/geometricsystems-io/skills/geometricsystems-io-field-operations-dispatch.md
- name: geometricsystems-io-forest-carbon-eudr-check
  slug: geometricsystems-io-forest-carbon-eudr-check
  url: https://artifacts.apis.io/geometricsystems-io/skills/geometricsystems-io-forest-carbon-eudr-check.md
- name: geometricsystems-io-parametric-hazard-verification
  slug: geometricsystems-io-parametric-hazard-verification
  url: https://artifacts.apis.io/geometricsystems-io/skills/geometricsystems-io-parametric-hazard-verification.md
- name: geometricsystems-io-site-buildability-due-diligence
  slug: geometricsystems-io-site-buildability-due-diligence
  url: https://artifacts.apis.io/geometricsystems-io/skills/geometricsystems-io-site-buildability-due-diligence.md
- name: geometricsystems-io-wildfire-defensible-space-underwriting
  slug: geometricsystems-io-wildfire-defensible-space-underwriting
  url: https://artifacts.apis.io/geometricsystems-io/skills/geometricsystems-io-wildfire-defensible-space-underwriting.md
slug: geometricsystems-io
tags:
- Company
- Geospatial
- Climate
- Weather
- Hydrology
- Agriculture
- Parametric Insurance
- Wildfire
- LiDAR
- MCP
website: https://geometricsystems.io/
---
