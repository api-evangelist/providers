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
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-20'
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
  slug: openuv-account-api
- baseURL: https://api.openuv.io/api/v1
  baseurl_source: declared
  description: Sun protection window recommendations
  name: OpenUV Protection API
  slug: openuv-protection-api
- baseURL: https://api.openuv.io/api/v1
  baseurl_source: declared
  description: Current and forecasted UV index data
  name: OpenUV UV Index API
  slug: openuv-uv-index-api
artifact_total: 57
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
  type: Console
  url: https://www.openuv.io/console
- group: start
  title: ''
  type: Signup
  url: https://www.openuv.io/auth/signup
- group: start
  title: ''
  type: Login
  url: https://www.openuv.io/auth/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openuv.io/console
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
  url: mailto:support@openuv.io
- group: operate
  title: ''
  type: Contact
  url: mailto:support@openuv.io
- group: company
  title: ''
  type: Blog
  url: https://www.openuv.io/blog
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenUV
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
description: OpenUV provides a global real-time UV index API. The service combines meteorological inputs (ozone, cloud cover, area reflection) with NASA satellite sources to return current UV index, daily maximum UV, ozone level, safe sun-exposure times per Fitzpatrick skin type, and a recommended sun protection window for any geographic coordinate.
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
modified: '2026-05-29'
name: OpenUV
nav: Providers
network: true
overview: 'OpenUV publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Protection API, and UV Index API. Tagged areas include Weather, UV Index, Sun, Solar, and Geolocation.


  The OpenUV catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  OpenUV''s developer surface includes authentication, developer portal, developer console, signup flow, pricing, support, engineering blog, and 20 more developer resources.'
plans:
- name: OpenUV Plans Pricing
  plan_count: 5
  slug: openuv-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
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
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 38.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.36
  coverage:
    artifact_dirs: 20
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 78.7
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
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
