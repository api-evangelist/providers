---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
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
    error_semantics: derived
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
    pagination_ratio: false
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
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GamerPower Agentic Access
  operation_count: 4
  slug: gamerpower-agentic-access
  summary_line: 4 operations
api_count: 3
apis:
- baseURL: https://www.gamerpower.com/api
  baseurl_source: declared
  description: Multi-value platform and type filtering using dot-separated values.
  name: GamerPower Filter API
  slug: gamerpower-filter-api
- baseURL: https://www.gamerpower.com/api
  baseurl_source: declared
  conformant_ops: 2
  description: List and look up live game giveaways, beta keys, DLC drops, and loot offers.
  name: GamerPower Giveaways API
  slug: gamerpower-giveaways-api
- baseURL: https://www.gamerpower.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: Aggregate live giveaway counts and USD value estimation.
  name: GamerPower Worth API
  slug: gamerpower-worth-api
artifact_total: 27
collections:
- collection_type: open
  name: GamerPower Filter API
  slug: open-gamerpower-filter-api
- collection_type: open
  name: GamerPower Filter Giveaways API
  slug: open-gamerpower-giveaways-api
- collection_type: open
  name: GamerPower Filter Worth API
  slug: open-gamerpower-worth-api
- collection_type: open
  name: GamerPower API
  slug: open-gamerpower
common:
- group: commercial
  href: https://artifacts.apis.io/gamerpower/plans/gamerpower-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gamerpower-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gamerpower/rate-limits/gamerpower-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gamerpower-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gamerpower/finops/gamerpower-finops.yml
  title: ''
  type: FinOps
  url: finops/gamerpower-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gamerpower.com/rss/giveaways
- group: agent
  href: https://artifacts.apis.io/gamerpower/agentic-access/gamerpower-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gamerpower-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gamerpower/security/gamerpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamerpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gamerpower.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.gamerpower.com/api-read
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: other
  title: RapidAPI Listing
  type: Marketplace
  url: https://rapidapi.com/digiwalls/api/gamerpower
- group: build
  title: Game_Grabber (Community Client)
  type: CodeExamples
  url: https://github.com/LuckyLuke00/Game_Grabber
- group: build
  title: api-gamerpower (HTML/JS Client)
  type: CodeExamples
  url: https://github.com/suvayan-m/api-gamerpower
- group: build
  title: gamehub (Flutter Client)
  type: CodeExamples
  url: https://github.com/AnggaPutraa/gamehub
created: '2026-05-28'
description: GamerPower is a free, no-authentication REST API that aggregates live game giveaways across PC, console, mobile, VR, and DRM-free platforms — tracking free games, beta keys, DLC drops, and in-game loot offers from Steam, Epic Games Store, GOG, Ubisoft Connect, EA Origin, itch.io, Battle.net, PlayStation, Xbox, Switch, Android, iOS, and VR storefronts. Multi-value platform/type filtering, date/value/popularity sorting, and aggregate USD worth estimation are exposed.
examples:
- key_count: 16
  name: GamerPower Giveaway Example
  slug: gamerpower-giveaway-example
- key_count: 2
  name: GamerPower Status Envelope Example
  slug: gamerpower-status-envelope-example
- key_count: 2
  name: GamerPower Worth Estimation Example
  slug: gamerpower-worth-estimation-example
- key_count: 2
  name: Get Worth
  slug: get-worth
finops:
- has_sources: false
  method: generated
  name: GamerPower Finops
  primary_unit: request
  service_category: API
  slug: gamerpower-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gamerpower.png
json_schemas:
- name: GiveawayList
  property_count: 0
  slug: gamerpower-giveaway-list
- name: Giveaway
  property_count: 16
  slug: gamerpower-giveaway
- name: StatusEnvelope
  property_count: 2
  slug: gamerpower-status-envelope
- name: WorthEstimation
  property_count: 2
  slug: gamerpower-worth-estimation
json_structures:
- name: GamerPower Giveaway Structure
  property_count: 16
  slug: gamerpower-giveaway-structure
- name: GamerPower Status Envelope Structure
  property_count: 2
  slug: gamerpower-status-envelope-structure
- name: GamerPower Worth Estimation Structure
  property_count: 2
  slug: gamerpower-worth-estimation-structure
jsonld:
- class_count: 13
  name: Gamerpower Context
  property_count: 9
  slug: gamerpower-context
- class_count: 0
  name: Gamerpower Context
  property_count: 0
  slug: gamerpower
layout: provider
modified: '2026-10-06'
name: GamerPower
nav: Providers
network: true
overview: 'GamerPower is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Filter API, Giveaways API, and Worth API. Tagged areas include Giveaways, Free Games, Public APIs, Gaming, and Video Games.


  The GamerPower catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  GamerPower''s developer surface includes documentation, code examples, and 11 more developer resources.'
plans:
- name: GamerPower Plans Pricing
  plan_count: 2
  slug: gamerpower-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: GamerPower Rate Limits
  slug: gamerpower-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: GamerPower — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: gamerpower-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: GamerPower API Rules
  rule_count: 35
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 17
  slug: gamerpower-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 24.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.77
  coverage:
    artifact_dirs: 19
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 31.7
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 23.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gamerpower/gamerpower-2026-06-20T181638.png
security:
- kind: domain-security
  name: GamerPower Domain Security
  slug: gamerpower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gamerpower
tags:
- Giveaways
- Free Games
- Public APIs
- Gaming
- Video Games
website: https://www.gamerpower.com
---
