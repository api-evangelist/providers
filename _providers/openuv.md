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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenUV Agentic Access
  operation_count: 5
  slug: openuv-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.openuv.io/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: API status and per-key usage statistics
  name: OpenUV Account API
  phrasing_intents:
  - id: getApiStatus
    intent: Check whether the OpenUV API is up
    question: Is the OpenUV API currently available?
  - id: getApiStatistics
    intent: Get my API usage and cost
    question: How many requests have I made on the UV index API today?
  phrasing_ops: 2
  slug: openuv-account-api
- baseURL: https://api.openuv.io/api/v1
  baseurl_source: declared
  description: Sun protection window recommendations
  name: OpenUV Protection API
  phrasing_intents:
  - id: getProtectionWindow
    intent: Get the sun protection window for a location
    question: When is the recommended sun protection window today for a city?
  phrasing_ops: 1
  slug: openuv-protection-api
- baseURL: https://api.openuv.io/api/v1
  baseurl_source: declared
  description: Current and forecasted UV index data
  name: OpenUV UV Index API
  phrasing_intents:
  - id: getCurrentUVIndex
    intent: Get the current UV index and safe exposure times
    question: What is the UV index right now at a given latitude and longitude?
  - id: getUVForecast
    intent: Get a UV index forecast for a location
    question: How is the UV index forecast to change over the next few hours at a location?
  phrasing_ops: 2
  slug: openuv-uv-index-api
artifact_total: 59
collections:
- collection_type: postman
  name: OpenUV Account API
  slug: postman-openuv-account-api
- collection_type: postman
  name: OpenUV Account Protection API
  slug: postman-openuv-protection-api
- collection_type: postman
  name: OpenUV Account UV Index API
  slug: postman-openuv-uv-index-api
- collection_type: open
  name: OpenUV Account API
  slug: open-openuv-account-api
- collection_type: open
  name: OpenUV Account Protection API
  slug: open-openuv-protection-api
- collection_type: open
  name: OpenUV Account UV Index API
  slug: open-openuv-uv-index-api
- collection_type: open
  name: OpenUV API
  slug: open-openuv
common:
- group: design
  href: https://artifacts.apis.io/openuv/rules/openuv-rules.yml
  title: ''
  type: Spectral
  url: rules/openuv-rules.yml
- group: design
  href: https://artifacts.apis.io/openuv/rules/openuv-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/openuv-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/openuv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openuv/data-model/openuv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openuv-data-model.yml
- group: design
  href: https://artifacts.apis.io/openuv/conventions/openuv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openuv-conventions.yml
- group: design
  href: https://artifacts.apis.io/openuv/lifecycle/openuv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openuv-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openuv/errors/openuv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openuv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openuv/conformance/openuv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openuv-conformance.yml
- group: other
  href: https://artifacts.apis.io/openuv/overlays/openuv-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openuv-account-overlay.yaml
- group: other
  href: https://artifacts.apis.io/openuv/hosts/openuv-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openuv-hosts.yml
- group: build
  href: https://artifacts.apis.io/openuv/integrations/openuv-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openuv-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/openuv/packages/openuv-packages.yml
  title: ''
  type: Packages
  url: packages/openuv-packages.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/openuv/overview
- group: agent
  href: https://artifacts.apis.io/openuv/agentic-access/openuv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openuv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openuv/security/openuv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openuv-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openuv/authentication/openuv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openuv-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.openuv.io
- group: start
  title: ''
  type: Portal
  url: https://www.openuv.io
- group: start
  title: ''
  type: SignUp
  url: https://www.openuv.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openuv.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openuv.io/kb/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openuv.io/kb/privacy
- group: commercial
  href: https://artifacts.apis.io/openuv/plans/openuv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openuv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openuv/rate-limits/openuv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openuv-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: mailto:support@fullstack.cafe
- group: operate
  title: ''
  type: Contact
  url: mailto:support@fullstack.cafe
- group: build
  title: ''
  type: SDKs
  url: https://github.com/aershov24/openuv-node
- group: build
  title: ''
  type: SDKs
  url: https://github.com/bachya/pyopenuv
- group: build
  title: OpenUV MCP Server (Community)
  type: Tools
  url: https://github.com/ag2-mcp-servers/openuv---global-real-time-uv-index-forecast-api
- group: build
  title: ''
  type: Integrations
  url: https://www.home-assistant.io/integrations/openuv/
- group: build
  title: ''
  type: Integrations
  url: https://www.openhab.org/addons/bindings/openuv/
- group: build
  title: ''
  type: Integrations
  url: https://homey.app/en-us/app/io.openuv/OpenUV/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/openuv/rules/openuv-rules.yml
  title: ''
  type: SpectralRules
  url: rules/openuv-rules.yml
- group: design
  href: https://artifacts.apis.io/openuv/vocabulary/openuv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openuv-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openuv/json-structure/openuv-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/openuv-structure.json
- group: commercial
  href: https://artifacts.apis.io/openuv/finops/openuv-finops.yml
  title: ''
  type: FinOps
  url: finops/openuv-finops.yml
created: '2026-05-28'
description: OpenUV (OpenUV.io, operated by FullStack Cafe Ltd.) is a minimalistic global real-time UV Index REST JSON API for developers, innovators and smart home enthusiasts. Keyed GET requests return the current UV index, daily maximum UV, ozone level and hourly UV index forecasts for any latitude and longitude, based on publications of the Royal Netherlands Meteorological Institute (KNMI) and New Zealand's NIWA, with cloud and area-reflection corrections and sun protection recommendations by skin type. A free Personal plan and a paid Start-Up plan are offered.
examples:
- key_count: 1
  name: OpenUV Api Statistics Example
  slug: openuv-api-statistics-example
- key_count: 1
  name: OpenUV Api Status Example
  slug: openuv-api-status-example
- key_count: 1
  name: OpenUV Protection Window Example
  slug: openuv-protection-window-example
- key_count: 1
  name: OpenUV Uv Forecast Example
  slug: openuv-uv-forecast-example
- key_count: 1
  name: OpenUV Uv Index Example
  slug: openuv-uv-index-example
features:
- description: Current UV index for any latitude/longitude with ozone-adjusted and cloud-adjusted calculations.
  name: Real-Time UV Index
- description: Time-series UV index forecast (hourly) including sun position at each forecast step.
  name: UV Forecast
- description: Recommended start/end times each day when UV index crosses configurable protection thresholds (default 3.5).
  name: Sun Protection Window
- description: Minutes of safe unprotected sun exposure for all six Fitzpatrick skin types (st1-st6).
  name: Safe Exposure Times
- description: Live total column ozone in Dobson units used in the UV calculation.
  name: Ozone Data
- description: Optional altitude parameter for elevation-corrected UV readings.
  name: Altitude Adjustment
- description: Solar azimuth and altitude returned with each UV reading and at each forecast step.
  name: Sun Position
- description: Per-key request and cost statistics for today, yesterday, this month and last month.
  name: API Usage Statistics
- description: Lightweight /status endpoint for uptime checks before making metered requests.
  name: Health Check
finops:
- has_sources: true
  method: generated
  name: OpenUV Finops
  primary_unit: ''
  service_category: Data & Analytics
  slug: openuv-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openuv.png
integrations:
- description: Official OpenUV integration providing UV index, max UV, ozone, protection window and safe-exposure sensors.
  name: Home Assistant
- description: openHAB binding for OpenUV exposing UV channels in smart-home rule engines.
  name: openHAB
- description: Homey app integration for triggering UV-based flows.
  name: Homey
- description: Community ioBroker adapters (ioBroker.openuv, ioBroker.uv-protect) for the ioBroker IoT platform.
  name: ioBroker
- description: OpenUV is also published on the RapidAPI marketplace.
  name: RapidAPI
- description: OpenUV is listed on the Sulu API platform.
  name: Sulu
json_schemas:
- name: OpenUV API Statistics
  property_count: 1
  slug: openuv-api-statistics
- name: OpenUV Protection Window
  property_count: 1
  slug: openuv-protection-window
- name: OpenUV UV Forecast
  property_count: 1
  slug: openuv-uv-forecast
- name: OpenUV UV Index
  property_count: 1
  slug: openuv-uv-index
json_structures:
- name: OpenUV Protection Window Structure
  property_count: 4
  slug: openuv-protection-window-structure
- name: OpenUV Structure
  property_count: 0
  slug: openuv-structure
- name: OpenUV Uv Forecast Structure
  property_count: 0
  slug: openuv-uv-forecast-structure
- name: OpenUV Uv Index Structure
  property_count: 8
  slug: openuv-uv-index-structure
jsonld:
- class_count: 8
  name: Openuv Context
  property_count: 39
  slug: openuv-context
layout: provider
modified: '2026-12-24'
name: OpenUV
nav: Providers
network: true
overview: 'OpenUV publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Protection API, and UV Index API. Tagged areas include Weather, UV Index, Sun, Solar, and Geolocation.


  The OpenUV catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  OpenUV''s developer surface includes authentication, developer portal, signup flow, pricing, support, tooling, and 31 more developer resources.'
plans:
- name: OpenUV Plans Pricing
  plan_count: 2
  slug: openuv-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: OpenUV Rate Limits
  slug: openuv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenUV — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: openuv-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: OpenUV API Rules
  rule_count: 13
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 6
  slug: openuv-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 35.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.81
  coverage:
    artifact_dirs: 34
    catalog_earned: 82.0
    catalog_earned_first_party: 16.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.6
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 34.7
    developer_ergonomics: 23.8
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/openuv/openuv-2026-06-20T191048.png
security:
- kind: authentication
  name: OpenUV Authentication
  slug: openuv-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenUV Domain Security
  slug: openuv-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: check-uv-exposure
  slug: openuv-check-uv-exposure
  url: https://artifacts.apis.io/openuv/skills/openuv-check-uv-exposure.md
- name: monitor-api-usage
  slug: openuv-monitor-api-usage
  url: https://artifacts.apis.io/openuv/skills/openuv-monitor-api-usage.md
slug: openuv
solutions:
- description: Drop-in UV layer for mobile and web weather products.
  name: Consumer Weather
- description: Automation triggers for sun-aware homes and devices.
  name: Smart Home
- description: Skin-type-aware sun safety nudges for wellness apps.
  name: Health and Wellness
tags:
- Weather
- UV Index
- Sun
- Solar
- Geolocation
- Forecast
- Public APIs
use_cases:
- description: Add live UV index, daily UV max and skin-type-specific exposure recommendations to consumer weather apps.
  name: Weather Apps
- description: Trigger blinds, awnings or wearable reminders when UV crosses a threshold (e.g. via Home Assistant or openHAB).
  name: Smart Home Automation
- description: Surface safe-exposure minutes and protection windows in hiking, running, cycling and sailing apps.
  name: Outdoor Activity Planning
- description: Notify users when to apply or reapply sunscreen based on the protection window endpoint.
  name: Sunscreen Reminders
- description: Combine UV, ozone and sun position with solar generation or crop UV-stress models.
  name: Solar and Agriculture
- description: Aggregate UV exposure data across populations and geographies for skin-cancer research.
  name: Public Health Research
- description: Show destination-specific UV risk to travelers before and during trips.
  name: Travel Advisories
website: https://www.openuv.io
---
