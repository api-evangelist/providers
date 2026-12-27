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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fortnite Tracker Agentic Access
  operation_count: 7
  slug: fortnite-agentic-access
  summary_line: 7 operations
api_count: 5
apis:
- baseURL: https://api.fortnitetracker.com/v1
  baseurl_source: declared
  description: Current Battle Pass weekly challenges.
  name: Fortnite Tracker Challenges API
  slug: fortnite-challenges-api
- baseURL: https://api.fortnitetracker.com/v1
  baseurl_source: declared
  description: Top-player leaderboards by platform and region.
  name: Fortnite Tracker Leaderboards API
  slug: fortnite-leaderboards-api
- baseURL: https://api.fortnitetracker.com/v1
  baseurl_source: declared
  description: Competitive Fortnite power rankings across professional events.
  name: Fortnite Tracker Power Rankings API
  slug: fortnite-power-rankings-api
- baseURL: https://api.fortnitetracker.com/v1
  baseurl_source: declared
  description: Per-player Fortnite lifetime and per-mode statistics.
  name: Fortnite Tracker Profile API
  slug: fortnite-profile-api
- baseURL: https://api.fortnitetracker.com/v1
  baseurl_source: declared
  description: Current Fortnite in-game store rotation.
  name: Fortnite Tracker Store API
  slug: fortnite-store-api
artifact_total: 57
collections:
- collection_type: open
  name: Fortnite Tracker Challenges API
  slug: open-fortnite-challenges-api
- collection_type: open
  name: Fortnite Tracker Challenges Leaderboards API
  slug: open-fortnite-leaderboards-api
- collection_type: open
  name: Fortnite Tracker Challenges Power Rankings API
  slug: open-fortnite-power-rankings-api
- collection_type: open
  name: Fortnite Tracker Challenges Profile API
  slug: open-fortnite-profile-api
- collection_type: open
  name: Fortnite Tracker Challenges Store API
  slug: open-fortnite-store-api
common:
- group: design
  href: https://artifacts.apis.io/fortnite/rules/fortnite-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fortnite-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fortnite/rules/fortnite-rules.yml
  title: ''
  type: Spectral
  url: rules/fortnite-rules.yml
- group: design
  href: https://artifacts.apis.io/fortnite/rules/fortnite-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fortnite-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fortnite/json-ld/fortnite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fortnite-context.jsonld
- group: design
  href: https://artifacts.apis.io/fortnite/vocabulary/fortnite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fortnite-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fortnite/data-model/fortnite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fortnite-data-model.yml
- group: design
  href: https://artifacts.apis.io/fortnite/errors/fortnite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fortnite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fortnite/conformance/fortnite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortnite-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fortnite/well-known/fortnite-tracker-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortnite-tracker-security.txt
- group: agent
  href: https://artifacts.apis.io/fortnite/well-known/fortnite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortnite-well-known.yml
- group: other
  href: https://artifacts.apis.io/fortnite/hosts/fortnite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortnite-hosts.yml
- group: other
  href: https://artifacts.apis.io/fortnite/vendors/fortnite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fortnite-vendors.yml
- group: build
  href: https://artifacts.apis.io/fortnite/packages/fortnite-packages.yml
  title: ''
  type: SDKs
  url: packages/fortnite-packages.yml
- group: build
  href: https://artifacts.apis.io/fortnite/packages/fortnite-packages.yml
  title: ''
  type: Packages
  url: packages/fortnite-packages.yml
- group: agent
  href: https://artifacts.apis.io/fortnite/agentic-access/fortnite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fortnite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fortnite/security/fortnite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortnite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fortnite/authentication/fortnite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortnite-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fortnitetracker.com/site-api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TrackerNetwork
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tracker.gg/developers
- group: commercial
  href: https://artifacts.apis.io/fortnite/plans/fortnite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fortnite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fortnite/rate-limits/fortnite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fortnite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fortnite/finops/fortnite-finops.yml
  title: ''
  type: FinOps
  url: finops/fortnite-finops.yml
- group: design
  href: https://artifacts.apis.io/fortnite/rules/fortnite-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/fortnite-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fortnite/vocabulary/fortnite-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/fortnite-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/fortnite/json-ld/fortnite-tracker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fortnite-tracker-context.jsonld
created: '2026-05-28'
description: Fortnite Tracker, by Tracker Network, exposes a small REST API surface (api.fortnitetracker.com/v1) covering player profile lifetime stats, regional leaderboards, competitive power rankings, the rotating in-game store, and the weekly challenges feed for Fortnite. Authentication is a single TRN-Api-Key header obtained from the Fortnite Tracker site. The service has reached a silent end-of-life in recent years (some endpoints are intermittently unavailable) but remains the canonical community profile of how Tracker Network packages Epic Games' Fortnite telemetry as a developer API.
examples:
- key_count: 8
  name: Fortnite Tracker Tracker Challenge Example
  slug: fortnite-tracker-challenge-example
- key_count: 6
  name: Fortnite Tracker Tracker Leaderboard Entry Example
  slug: fortnite-tracker-leaderboard-entry-example
- key_count: 14
  name: Fortnite Tracker Tracker Match Summary Example
  slug: fortnite-tracker-match-summary-example
- key_count: 8
  name: Fortnite Tracker Tracker Player Profile Example
  slug: fortnite-tracker-player-profile-example
- key_count: 9
  name: Fortnite Tracker Tracker Power Ranking Detail Example
  slug: fortnite-tracker-power-ranking-detail-example
- key_count: 8
  name: Fortnite Tracker Tracker Power Ranking Entry Example
  slug: fortnite-tracker-power-ranking-entry-example
- key_count: 11
  name: Fortnite Tracker Tracker Stat Block Example
  slug: fortnite-tracker-stat-block-example
- key_count: 2
  name: Fortnite Tracker Tracker Stat Line Example
  slug: fortnite-tracker-stat-line-example
- key_count: 8
  name: Fortnite Tracker Tracker Stat Value Example
  slug: fortnite-tracker-stat-value-example
- key_count: 6
  name: Fortnite Tracker Tracker Store Item Example
  slug: fortnite-tracker-store-item-example
finops:
- has_sources: true
  method: generated
  name: Fortnite Tracker Finops
  primary_unit: ''
  service_category: Games And Comics
  slug: fortnite-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fortnite.png
json_schemas:
- name: Challenge
  property_count: 8
  slug: fortnite-challenge
- name: LeaderboardEntry
  property_count: 6
  slug: fortnite-leaderboard-entry
- name: PlayerProfile
  property_count: 8
  slug: fortnite-player-profile
- name: PowerRankingDetail
  property_count: 9
  slug: fortnite-power-ranking-detail
- name: PowerRankingEntry
  property_count: 8
  slug: fortnite-power-ranking-entry
- name: StoreItem
  property_count: 6
  slug: fortnite-store-item
- name: Challenge
  property_count: 8
  slug: fortnite-tracker-challenge
- name: LeaderboardEntry
  property_count: 6
  slug: fortnite-tracker-leaderboard-entry
- name: MatchSummary
  property_count: 14
  slug: fortnite-tracker-match-summary
- name: PlayerProfile
  property_count: 8
  slug: fortnite-tracker-player-profile
- name: PowerRankingDetail
  property_count: 9
  slug: fortnite-tracker-power-ranking-detail
- name: PowerRankingEntry
  property_count: 8
  slug: fortnite-tracker-power-ranking-entry
- name: StatBlock
  property_count: 11
  slug: fortnite-tracker-stat-block
- name: StatLine
  property_count: 2
  slug: fortnite-tracker-stat-line
- name: StatValue
  property_count: 8
  slug: fortnite-tracker-stat-value
- name: StoreItem
  property_count: 6
  slug: fortnite-tracker-store-item
json_structures:
- name: Fortnite Tracker Tracker Challenge Structure
  property_count: 8
  slug: fortnite-tracker-challenge-structure
- name: Fortnite Tracker Tracker Leaderboard Entry Structure
  property_count: 6
  slug: fortnite-tracker-leaderboard-entry-structure
- name: Fortnite Tracker Tracker Match Summary Structure
  property_count: 14
  slug: fortnite-tracker-match-summary-structure
- name: Fortnite Tracker Tracker Player Profile Structure
  property_count: 8
  slug: fortnite-tracker-player-profile-structure
- name: Fortnite Tracker Tracker Power Ranking Detail Structure
  property_count: 0
  slug: fortnite-tracker-power-ranking-detail-structure
- name: Fortnite Tracker Tracker Power Ranking Entry Structure
  property_count: 8
  slug: fortnite-tracker-power-ranking-entry-structure
- name: Fortnite Tracker Tracker Stat Block Structure
  property_count: 11
  slug: fortnite-tracker-stat-block-structure
- name: Fortnite Tracker Tracker Stat Line Structure
  property_count: 2
  slug: fortnite-tracker-stat-line-structure
- name: Fortnite Tracker Tracker Stat Value Structure
  property_count: 8
  slug: fortnite-tracker-stat-value-structure
- name: Fortnite Tracker Tracker Store Item Structure
  property_count: 6
  slug: fortnite-tracker-store-item-structure
jsonld:
- class_count: 10
  name: Fortnite Context
  property_count: 55
  slug: fortnite-context
- class_count: 9
  name: Fortnite Tracker Context
  property_count: 56
  slug: fortnite-tracker-context
layout: provider
modified: '2026-05-30'
name: Fortnite Tracker
nav: Providers
network: true
overview: 'Fortnite Tracker is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Challenges API, Leaderboards API, Power Rankings API, and 2 more. Tagged areas include Public APIs, Fortnite, Player Statistics, Esports, and Tracker Network.


  The Fortnite Tracker catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Fortnite Tracker''s developer surface includes authentication and 26 more developer resources.'
plans:
- name: Fortnite Tracker Plans Pricing
  plan_count: 2
  slug: fortnite-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Fortnite Tracker Rate Limits
  slug: fortnite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fortnite Tracker — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fortnite-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Fortnite Tracker API Rules
  rule_count: 73
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 5
  slug: fortnite-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Fortnite Tracker API Rules
  rule_count: 48
  severity_counts:
    error: 20
    hint: 0
    info: 4
    warn: 24
  slug: fortnite-spectral-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 31.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.0
    catalog_earned_first_party: 0.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 31.8
    developer_ergonomics: 27.9
    discoverability: 82.1
    operational_transparency: 19.0
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fortnite/fortnite-2026-10-11T185633.png
security:
- kind: authentication
  name: Fortnite Tracker Authentication
  slug: fortnite-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fortnite Tracker Domain Security
  slug: fortnite-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fortnite
tags:
- Public APIs
- Fortnite
- Player Statistics
- Esports
- Tracker Network
- Gaming
- Video Games
website: https://fortnitetracker.com/site-api
---
