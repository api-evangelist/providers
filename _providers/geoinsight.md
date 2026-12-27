---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: GeoInsight Agentic Access
  operation_count: 26
  slug: geoinsight-agentic-access
  summary_line: 26 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Collection ID API from GeoInsight — 1 operation(s) for collection id.
  name: GeoInsight Collection ID API
  slug: geoinsight-collection-id-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Collections API from GeoInsight — 1 operation(s) for collections.
  name: GeoInsight Collections API
  slug: geoinsight-collections-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Data API from GeoInsight — 1 operation(s) for data.
  name: GeoInsight Data API
  slug: geoinsight-data-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The DGGRS ID API from GeoInsight — 2 operation(s) for dggrs id.
  name: GeoInsight DGGRS ID API
  slug: geoinsight-dggrs-id-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The DGGS API from GeoInsight — 2 operation(s) for dggs.
  name: GeoInsight DGGS API
  slug: geoinsight-dggs-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Items API from GeoInsight — 2 operation(s) for items.
  name: GeoInsight Items API
  slug: geoinsight-items-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The root API from GeoInsight — 1 operation(s) for root.
  name: GeoInsight Root API
  slug: geoinsight-root-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Zone ID API from GeoInsight — 2 operation(s) for zone id.
  name: GeoInsight Zone ID API
  slug: geoinsight-zone-id-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Zones API from GeoInsight — 2 operation(s) for zones.
  name: GeoInsight Zones API
  slug: geoinsight-zones-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Concept ID API from GeoInsight — 1 operation(s) for concept id.
  name: GeoInsight Concept ID API
  slug: geoinsight-concept-id-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Concepts API from GeoInsight — 1 operation(s) for concepts.
  name: GeoInsight Concepts API
  slug: geoinsight-concepts-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Conformance API from GeoInsight — 1 operation(s) for conformance.
  name: GeoInsight Conformance API
  slug: geoinsight-conformance-api
- baseURL: https://api.geoinsight.ai
  baseurl_source: declared
  description: The Orders API from GeoInsight — 4 operation(s) for orders.
  name: GeoInsight Orders API
  slug: geoinsight-orders-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/geoinsight/agentic-access/geoinsight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geoinsight-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://geoinsight.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dggs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.geoinsight.ai/api?f=html
- group: docs
  title: ''
  type: APIReference
  url: https://api.geoinsight.ai/api?f=html
- group: start
  title: ''
  type: Sandbox
  url: https://dggs.io/api-tester
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geoinsight.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geoinsight.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:info@geoinsight.ai
- group: auth
  href: https://artifacts.apis.io/geoinsight/authentication/geoinsight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geoinsight-authentication.yml
- group: design
  href: https://artifacts.apis.io/geoinsight/conventions/geoinsight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/geoinsight-conventions.yml
- group: design
  href: https://artifacts.apis.io/geoinsight/data-model/geoinsight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geoinsight-data-model.yml
- group: design
  href: https://artifacts.apis.io/geoinsight/errors/geoinsight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geoinsight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geoinsight/lifecycle/geoinsight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/geoinsight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/geoinsight/conformance/geoinsight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geoinsight-conformance.yml
- group: other
  href: https://artifacts.apis.io/geoinsight/overlays/geoinsight-ogc-api-dggs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/geoinsight-ogc-api-dggs-overlay.yaml
- group: build
  href: https://artifacts.apis.io/geoinsight/packages/geoinsight-packages.yml
  title: ''
  type: Packages
  url: packages/geoinsight-packages.yml
- group: build
  href: https://artifacts.apis.io/geoinsight/packages/geoinsight-packages.yml
  title: ''
  type: SDKs
  url: packages/geoinsight-packages.yml
- group: build
  href: https://artifacts.apis.io/geoinsight/mcp/geoinsight-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/geoinsight-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/geoinsight/llms/geoinsight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geoinsight-llms.txt
- group: agent
  href: https://artifacts.apis.io/geoinsight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/geoinsight/plans/geoinsight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geoinsight-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/geoinsight/rate-limits/geoinsight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geoinsight-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/geoinsight/security/geoinsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geoinsight-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/geoinsight/terms/geoinsight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/geoinsight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/geoinsight/privacy/geoinsight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/geoinsight-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/geoinsight/data-license/geoinsight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/geoinsight-data-license.yml
created: '2026-08-20'
description: GeoInsight GmbH is a German geospatial-AI company running a Data-as-a-Service platform built on a Discrete Global Grid System (DGGS). It converts Earth-observation and vector data into AI-ready hierarchical hexagonal "Spatial Tokens" so that models can reason about geography the way language models reason about text. The platform is exposed through a standards-compliant OGC API - DGGS endpoint that answers zone-based queries across multiple DGGRS (H3, ISEA3H, IGEO7, IVEA3H), serving Sentinel-2 and Landsat imagery from the Copernicus and USGS archives, RADARSAT Constellation backscatter, Overture administrative boundaries, AIS vessel positions, building footprints and elevation models. Queries return GeoJSON, DGGS-JSON, GeoParquet or HTML, with CQL2 filtering, COG raster statistics and STAC search strategies. Target markets are OSINT and maritime intelligence, climate and environment, agriculture and food security, infrastructure and urban planning, disaster response, and finance
  and risk. The company is an NVIDIA Inception member and participates in the OGC AI-DGGS pilot programme.
image: https://geoinsight.ai/og-image.png
layout: provider
modified: '2026-09-16'
name: GeoInsight
nav: Providers
network: true
overview: 'GeoInsight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Collection ID API, Collections API, Data API, and 10 more. Tagged areas include Geospatial, DGGS, Discrete Global Grid System, Earth Observation, and Remote Sensing.


  The GeoInsight catalog on APIs.io includes 1 Spectral governance ruleset.


  GeoInsight''s developer surface includes documentation, API reference, sandbox, support, authentication, and 22 more developer resources.'
plans:
- name: GeoInsight Plans Pricing
  plan_count: 0
  slug: geoinsight-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: GeoInsight Rate Limits
  slug: geoinsight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: GeoInsight API Rules
  rule_count: 43
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 5
  slug: geoinsight-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 13.2
      score: 14.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geoinsight/geoinsight-2026-09-02T145559.png
security:
- kind: authentication
  name: GeoInsight Authentication
  slug: geoinsight-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: GeoInsight Domain Security
  slug: geoinsight-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Discover GeoInsight collections and grids
  slug: geoinsight-discover-collections-and-grids
  url: https://artifacts.apis.io/geoinsight/skills/geoinsight-discover-collections-and-grids.md
- name: Fetch a GeoInsight Spatial Token for a zone
  slug: geoinsight-fetch-spatial-token
  url: https://artifacts.apis.io/geoinsight/skills/geoinsight-fetch-spatial-token.md
- name: Query a GeoInsight collection with CQL2
  slug: geoinsight-query-features-with-cql2
  url: https://artifacts.apis.io/geoinsight/skills/geoinsight-query-features-with-cql2.md
slug: geoinsight
tags:
- Geospatial
- DGGS
- Discrete Global Grid System
- Earth Observation
- Remote Sensing
- Spatial Data
- GIS
- Artificial Intelligence
- Machine Learning
- Analysis-ready data
- Spatial Tokens
- Sentinel-2
- Copernicus
- OGC
- STAC
- GeoParquet
- H3
website: https://geoinsight.ai/
---
