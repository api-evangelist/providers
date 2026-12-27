---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rainbow.AI Agentic Access
  operation_count: 5
  slug: rainbow-ai-agentic-access
  summary_line: 5 operations
api_count: 2
apis:
- baseURL: https://api.rainbow.ai/v1
  baseurl_source: declared
  description: Minute-by-minute precipitation forecasting operations
  name: Rainbow.AI Nowcast API
  phrasing_intents:
  - id: getNowcast
    intent: Get a 4-hour precipitation nowcast
    question: What is the minute-by-minute rainfall forecast for the next four hours at a location?
  phrasing_ops: 1
  slug: rainbow-ai-nowcast-api
- baseURL: https://api.rainbow.ai/v1
  baseurl_source: declared
  description: Real-time radar data operations
  name: Rainbow.AI Radar API
  phrasing_intents:
  - id: getRadarData
    intent: Get radar precipitation data for a location
    question: What is the current precipitation intensity and type at a given latitude and longitude?
  phrasing_ops: 1
  slug: rainbow-ai-radar-api
- baseURL: https://api.rainbow.ai/v1
  baseurl_source: declared
  description: Map snapshot and static image operations
  name: Rainbow.AI Snapshots API
  phrasing_intents:
  - id: getMapSnapshot
    intent: Get a weather map preview for a bounding box
    question: Can I get a static weather map thumbnail for a bounding box?
  phrasing_ops: 1
  slug: rainbow-ai-snapshots-api
- baseURL: https://api.rainbow.ai/v1
  baseurl_source: declared
  description: Weather map tile retrieval operations
  name: Rainbow.AI Tiles API
  phrasing_intents:
  - id: getMapTile
    intent: Get a weather map tile
    question: How do I get a precipitation map tile for a zoom level and tile coordinates?
  - id: getAvailableTimestamps
    intent: List available weather tile timestamps
    question: Which timestamps have weather map tiles available for an animation slider?
  phrasing_ops: 2
  slug: rainbow-ai-tiles-api
artifact_total: 29
collections:
- collection_type: postman
  name: Rainbow.AI Nowcast API
  slug: postman-rainbow-ai-nowcast-api
- collection_type: postman
  name: Rainbow.AI Nowcast Radar API
  slug: postman-rainbow-ai-radar-api
- collection_type: postman
  name: Rainbow.AI Nowcast Snapshots API
  slug: postman-rainbow-ai-snapshots-api
- collection_type: postman
  name: Rainbow.AI Nowcast Tiles API
  slug: postman-rainbow-ai-tiles-api
- collection_type: open
  name: Rainbow.AI Nowcast API
  slug: open-rainbow-ai-nowcast-api
- collection_type: open
  name: Rainbow.AI Nowcast API
  slug: open-rainbow-ai-nowcast
- collection_type: open
  name: Rainbow.AI Nowcast Radar API
  slug: open-rainbow-ai-radar-api
- collection_type: open
  name: Rainbow.AI Nowcast Snapshots API
  slug: open-rainbow-ai-snapshots-api
- collection_type: open
  name: Rainbow.AI Nowcast Tiles API
  slug: open-rainbow-ai-tiles-api
- collection_type: open
  name: Rainbow.AI Tiles API
  slug: open-rainbow-ai-tiles
common:
- group: commercial
  href: https://artifacts.apis.io/rainbow-ai/plans/rainbow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rainbow-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rainbow-ai/rate-limits/rainbow-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rainbow-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rainbow-ai/finops/rainbow-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/rainbow-ai-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/rainbowai/overview
- group: agent
  href: https://artifacts.apis.io/rainbow-ai/agentic-access/rainbow-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rainbow-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rainbow-ai/security/rainbow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainbow-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rainbow-ai/authentication/rainbow-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rainbow-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rainbow-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rainbowai
- group: company
  title: ''
  type: Website
  url: https://www.rainbow.ai
- group: docs
  title: ''
  type: Documentation
  url: https://doc.rainbow.ai
- group: start
  title: ''
  type: Signup
  url: https://developer.rainbow.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rainbow.ai/business
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.rainbow.ai/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rainbow.ai
- group: design
  href: https://artifacts.apis.io/rainbow-ai/rules/rainbow-ai-rules.yml
  title: ''
  type: SpectralRules
  url: rules/rainbow-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rainbow-ai/json-ld/rainbow-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rainbow-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/rainbow-ai/vocabulary/rainbow-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rainbow-ai-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/rainbow-ai/terms/rainbow-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rainbow-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rainbow-ai/eligibility/rainbow-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rainbow-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rainbow-ai/data-license/rainbow-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rainbow-ai-data-license.yml
created: '2025-02-06'
description: Rainbow.AI provides hyperlocal precipitation forecasting APIs that deliver minute-by-minute rain and snow predictions at 1 km resolution, helping businesses and developers optimize weather-sensitive operations with accurate nowcast and map tile data globally.
examples:
- key_count: 2
  name: Rainbow.AI Get Map Tile Example
  slug: rainbow-ai-get-map-tile-example
- key_count: 2
  name: Rainbow.AI Get Nowcast Example
  slug: rainbow-ai-get-nowcast-example
- key_count: 2
  name: Rainbow.AI Get Radar Data Example
  slug: rainbow-ai-get-radar-data-example
finops:
- has_sources: true
  method: derived
  name: Rainbow.AI Finops
  primary_unit: 1k calls
  service_category: ''
  slug: rainbow-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rainbow-ai.png
json_schemas:
- name: Rainbow.AI Nowcast Response
  property_count: 3
  slug: rainbow-ai-nowcast-response
json_structures:
- name: Rainbow.AI Nowcast Structure
  property_count: 0
  slug: rainbow-ai-nowcast-structure
jsonld:
- class_count: 5
  name: Rainbow Ai Context
  property_count: 11
  slug: rainbow-ai-context
layout: provider
modified: '2026-05-19'
name: Rainbow.AI
nav: Providers
network: true
overview: 'Rainbow.AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Nowcast API, Radar API, Snapshots API, and 1 more. Tagged areas include Weather, Precipitation, Forecasting, Nowcast, and Radar.


  The Rainbow.AI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rainbow.AI''s developer surface includes authentication, documentation, signup flow, pricing, and 17 more developer resources.'
plans:
- name: Rainbow.AI Plans Pricing
  plan_count: 6
  slug: rainbow-ai-plans-pricing
- name: Rainbow.AI Price Estimates
  plan_count: 0
  slug: rainbow-ai-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: Rainbow.AI Rate Limits
  slug: rainbow-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rainbow.AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: rainbow-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Rainbow.AI API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 1
    info: 0
    warn: 5
  slug: rainbow-ai-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 48.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.97
  coverage:
    artifact_dirs: 26
    catalog_earned: 80.4
    catalog_earned_first_party: 12.0
    catalog_gap: 34.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 27.3
    contract_quality: 67.1
    developer_ergonomics: 22.1
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rainbow-ai/rainbow-ai-2026-06-20T192610.png
security:
- kind: authentication
  name: Rainbow.AI Authentication
  slug: rainbow-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Rainbow.AI Domain Security
  slug: rainbow-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rainbow-ai
tags:
- Weather
- Precipitation
- Forecasting
- Nowcast
- Radar
- Tiles
- Geospatial
website: https://www.rainbow.ai
---
