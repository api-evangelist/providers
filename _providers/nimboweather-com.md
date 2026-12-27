---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nimbo Weather Agentic Access
  operation_count: 7
  slug: nimboweather-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: Your API key's plan and how many requests are left this month.
  name: Nimbo Weather API key usage API
  slug: nimboweather-com-api-key-usage-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The colour scales of the rain map tiles, to draw a matching legend.
  name: Nimbo Weather Map palettes API
  slug: nimboweather-com-map-palettes-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: 'Minute-by-minute rain forecast for any point in Europe: will it rain in the next 3 hours, when it starts and stops, rain rate and probability every 5 minutes (precipitation nowcast from weather radar,'
  name: Nimbo Weather Rain nowcast API
  slug: nimboweather-com-rain-nowcast-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: 'XYZ map tiles of rain over Europe: the last 6 hours of weather radar and the rain forecast up to 3 hours ahead, for an animated rain radar layer in Leaflet, MapLibre or any web map.'
  name: Nimbo Weather Rain radar map tiles API
  slug: nimboweather-com-rain-radar-map-tiles-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: Whether the rain forecast API answers and the forecast is fresh. No key needed.
  name: Nimbo Weather Service status API
  slug: nimboweather-com-service-status-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The Frames API from Nimbo Weather, for frames.
  name: Nimbo Weather Frames API
  slug: nimboweather-com-frames-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The Keys API from Nimbo Weather, for keys.
  name: Nimbo Weather Keys API
  slug: nimboweather-com-keys-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The nowcast API from Nimbo Weather, for nowcast.
  name: Nimbo Weather Nowcast API
  slug: nimboweather-com-nowcast-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The Status API from Nimbo Weather, for status.
  name: Nimbo Weather Status API
  slug: nimboweather-com-status-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The tiles API from Nimbo Weather, for tiles.
  name: Nimbo Weather Tiles API
  slug: nimboweather-com-tiles-api
artifact_total: 22
common:
- group: operate
  href: https://artifacts.apis.io/nimboweather-com/rate-limits/nimboweather-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nimboweather-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/conventions/nimboweather-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nimboweather-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/lifecycle/nimboweather-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nimboweather-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/nimboweather-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: mailto:hello@nimboweather.com
- group: other
  href: https://artifacts.apis.io/nimboweather-com/capabilities/nimboweather-com-capability-edges.yml
  title: Nimbo Weather Business Capability Map
  type: CapabilityMap
  url: capabilities/nimboweather-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nimboweather-com/agentic-access/nimboweather-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nimboweather-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nimboweather-com/plans/nimboweather-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nimboweather-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/rules/nimboweather-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nimboweather-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/json-ld/nimboweather-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nimboweather-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nimboweather-com/vocabulary/nimboweather-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nimboweather-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/data-model/nimboweather-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nimboweather-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/errors/nimboweather-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nimboweather-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/conformance/nimboweather-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nimboweather-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nimboweather-com/llms/nimboweather-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nimboweather-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nimboweather-com/well-known/nimboweather-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nimboweather-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nimboweather-com/hosts/nimboweather-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nimboweather-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nimboweather-com/vendors/nimboweather-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nimboweather-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/nimboweather-com/packages/nimboweather-com-packages.yml
  title: ''
  type: SDKs
  url: packages/nimboweather-com-packages.yml
- group: build
  href: https://artifacts.apis.io/nimboweather-com/packages/nimboweather-com-packages.yml
  title: ''
  type: Packages
  url: packages/nimboweather-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nimboweather
- group: auth
  href: https://artifacts.apis.io/nimboweather-com/authentication/nimboweather-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nimboweather-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nimboweather-com/security/nimboweather-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimboweather-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nimboweather.com
- group: docs
  title: ''
  type: Documentation
  url: https://nimboweather.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://nimboweather.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://nimboweather.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://nimboweather.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nimboweather.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nimboweather.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://nimboweather.com/dashboard
- group: other
  title: ''
  type: APIsJSON
  url: https://nimboweather.com/.well-known/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://nimboweather.com/.well-known/api-catalog
created: '2026-11-18'
description: 'Nimbo Weather is a minute-by-minute rain forecast (precipitation nowcast) API for Europe: the next 3 hours at any point, plus rain radar and forecast map tiles. Forecasts come from European weather radar on a 2 km grid, with a new forecast every 10 minutes, and the API offers a free plan of 20,000 requests a month. Nimbo publishes one OpenAPI contract covering rain nowcasts, rain radar map tiles, map palettes, API key usage and service status; every call needs an API key except the status and palettes endpoints.'
image: https://nimboweather.com/static/og.jpg?v=d135f1ef97
json_schemas:
- name: KeyUsage
  property_count: 6
  slug: nimboweather-com-key-usage
- name: NowcastAnswer
  property_count: 18
  slug: nimboweather-com-nowcast-answer
- name: Palettes
  property_count: 5
  slug: nimboweather-com-palettes
- name: StatusAnswer
  property_count: 3
  slug: nimboweather-com-status-answer
- name: TilesIndex
  property_count: 15
  slug: nimboweather-com-tiles-index
jsonld:
- class_count: 15
  name: Nimboweather Com Context
  property_count: 67
  slug: nimboweather-com-context
layout: provider
modified: '2026-12-06'
name: Nimbo Weather
nav: Providers
network: true
overview: 'Nimbo Weather publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including API key usage API, Map palettes API, Rain nowcast API, and 7 more. Tagged areas include Weather, Rain, Europe, Forecast, and Rain Radar.


  The Nimbo Weather catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nimbo Weather''s developer surface includes support, authentication, documentation, getting-started guide, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Nimbo Weather Plans Pricing
  plan_count: 4
  slug: nimboweather-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Nimbo Weather Rate Limits
  slug: nimboweather-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Nimbo Weather API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: nimboweather-com-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 58.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.21
  coverage:
    artifact_dirs: 27
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 50.5
    discoverability: 91.1
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Nimbo Weather Authentication
  slug: nimboweather-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Nimbo Weather Domain Security
  slug: nimboweather-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nimboweather-com
tags:
- Weather
- Rain
- Europe
- Forecast
- Rain Radar
- Precipitation
- Nowcast
website: https://nimboweather.com
---
