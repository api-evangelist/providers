---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Rijwind Agentic Access
  operation_count: 12
  slug: rijwind-com-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.rijwind.com
  baseurl_source: declared
  description: Forward + reverse geocoding over a worldwide place index.
  name: Rijwind Geocoding API
  slug: rijwind-com-geocoding-api
- baseURL: https://api.rijwind.com
  baseurl_source: declared
  description: Turn-by-turn directions, travel-time matrices, and reachable-area isochrones.
  name: Rijwind Routing API
  slug: rijwind-com-routing-api
- baseURL: https://api.rijwind.com
  baseurl_source: declared
  description: Server-rendered map images for `<img>` tags, with markers, paths, and circles.
  name: Rijwind Static Maps API
  slug: rijwind-com-static-maps-api
- baseURL: https://api.rijwind.com
  baseurl_source: declared
  description: Short-lived signed URLs for the vector basemap.
  name: Rijwind Tiles API
  slug: rijwind-com-tiles-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/rijwind-com/capabilities/rijwind-com-capability-edges.yml
  title: Rijwind Business Capability Map
  type: CapabilityMap
  url: capabilities/rijwind-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/rijwind-com/vendors/rijwind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rijwind-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/rijwind-com/agentic-access/rijwind-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rijwind-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rijwind-com/plans/rijwind-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rijwind-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rijwind-com/rules/rijwind-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rijwind-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rijwind-com/json-ld/rijwind-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rijwind-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rijwind-com/vocabulary/rijwind-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rijwind-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rijwind-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rijwind-com/data-model/rijwind-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rijwind-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rijwind-com/changelog/rijwind-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rijwind-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/rijwind-com/authentication/rijwind-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rijwind-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/rijwind-com/lifecycle/rijwind-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rijwind-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rijwind-com/lifecycle/rijwind-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rijwind-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rijwind-com/errors/rijwind-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rijwind-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rijwind-com/conformance/rijwind-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rijwind-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rijwind-com/llms/rijwind-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rijwind-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rijwind-com/hosts/rijwind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rijwind-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/rijwind-com/packages/rijwind-com-packages.yml
  title: ''
  type: SDKs
  url: packages/rijwind-com-packages.yml
- group: build
  href: https://artifacts.apis.io/rijwind-com/packages/rijwind-com-packages.yml
  title: ''
  type: Packages
  url: packages/rijwind-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rijwind.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rijwind.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rijwind.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://rijwind.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rijwind
- group: auth
  href: https://artifacts.apis.io/rijwind-com/security/rijwind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rijwind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rijwind.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rijwind.com/
- group: start
  title: ''
  type: Quickstart
  url: https://docs.rijwind.com/quickstart
- group: operate
  title: ''
  type: Changelog
  url: https://docs.rijwind.com/changelog
- group: auth
  title: ''
  type: Authentication
  url: https://docs.rijwind.com/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.rijwind.com/quotas
- group: design
  title: ''
  type: Errors
  url: https://docs.rijwind.com/errors
- group: commercial
  title: ''
  type: Pricing
  url: https://rijwind.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://rijwind.com/contact
created: '2026-11-23'
description: Rijwind provides a suite of mapping, geocoding, routing, and location-based APIs. Their platform offers vector maps, satellite imagery, 3D terrain, street maps, and tools such as isochrones, matrix travel times, route optimization, map matching, static maps, elevation data, weather overlays, and live traffic. Hosted in the Netherlands, Rijwind delivers these services via a unified API key with a flexible unit‑based pricing model, supporting developers building location‑aware applications.
image: https://rijwind.com/og/home.png
json_schemas:
- name: ElevationRequest
  property_count: 3
  slug: rijwind-com-elevation-request
- name: IsochroneRequest
  property_count: 4
  slug: rijwind-com-isochrone-request
- name: IsochroneResponse
  property_count: 2
  slug: rijwind-com-isochrone-response
- name: MapMatchingRequest
  property_count: 5
  slug: rijwind-com-map-matching-request
- name: MatrixRequest
  property_count: 4
  slug: rijwind-com-matrix-request
- name: MatrixResponse
  property_count: 2
  slug: rijwind-com-matrix-response
- name: OptimizedRouteRequest
  property_count: 3
  slug: rijwind-com-optimized-route-request
- name: RouteRequest
  property_count: 5
  slug: rijwind-com-route-request
- name: SignedTileUrl
  property_count: 11
  slug: rijwind-com-signed-tile-url
jsonld:
- class_count: 36
  name: Rijwind Com Context
  property_count: 84
  slug: rijwind-com-context
layout: provider
modified: '2026-11-23'
name: Rijwind
nav: Providers
network: true
overview: 'Rijwind publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Geocoding API, Routing API, Static Maps API, and 1 more. Tagged areas include Mapping, Geocoding, Routing, and Location Data.


  The Rijwind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rijwind''s developer surface includes changelog, authentication, documentation, quickstart, pricing, support, and 28 more developer resources.'
plans:
- name: Rijwind Plans Pricing
  plan_count: 4
  slug: rijwind-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Rijwind API Rules
  rule_count: 70
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 7
  slug: rijwind-com-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.33
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rijwind Authentication
  slug: rijwind-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rijwind Domain Security
  slug: rijwind-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rijwind-com
tags:
- Mapping
- Geocoding
- Routing
- Location Data
website: https://rijwind.com/
---
