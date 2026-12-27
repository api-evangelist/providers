---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Beamable Agentic Access
  operation_count: 65
  slug: beamable-agentic-access
  summary_line: 65 operations · 36 acting · 1 human-in-the-loop
api_count: 4
apis:
- description: REST API for virtual currency, inventory, and in-game store management. Provides endpoints for granting, spending, and querying player currencies, managing item inventories, configuring store catalogs
  name: Beamable Game Economy API
  slug: game-economy
- baseURL: https://api.beamable.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Basic API from Beamable — 43 operation(s) for basic.
  name: Beamable Basic API
  slug: beamable-basic-api
- baseURL: https://api.beamable.com
  baseurl_source: declared
  description: The Object API from Beamable — 4 operation(s) for object.
  name: Beamable Object API
  slug: beamable-object-api
artifact_total: 19
collections:
- collection_type: open
  name: realms Basic API
  slug: open-beamable-basic-api
- collection_type: open
  name: realms Basic Object API
  slug: open-beamable-object-api
common:
- group: agent
  href: https://artifacts.apis.io/beamable/agentic-access/beamable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beamable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beamable/security/beamable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beamable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beamable/authentication/beamable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beamable-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://beamable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beamable.com/docs/beamable-overview
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/beamable
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beamable
- group: company
  title: ''
  type: Blog
  url: https://beamable.com/category/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://beamable.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://beamable.github.io/status/
- group: other
  title: ''
  type: X
  url: https://twitter.com/Beamable
- group: company
  title: ''
  type: BlogRSS
  url: https://beamable.com/feed/
- group: company
  href: https://artifacts.apis.io/beamable/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/beamable/vocabulary/beamable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beamable-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/beamable/json-ld/beamable-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/beamable-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/beamable/plans/beamable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beamable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beamable/rate-limits/beamable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beamable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beamable/finops/beamable-finops.yml
  title: ''
  type: FinOps
  url: finops/beamable-finops.yml
created: '2026-06-12'
description: Beamable is a cloud backend platform purpose-built for games and interactive applications, providing REST APIs and SDK integrations for Unity, Unreal, and web environments. The platform delivers production-ready services covering player identity and authentication, virtual currency and economy, inventory management, leaderboards, matchmaking, live events, and analytics. Developers can extend the platform with custom C# microservices and scheduled jobs, deploying server-side logic without managing infrastructure. Beamable is backed by AWS and has served over 30 million players, offering a LiveOps portal, CLI tooling, and content management for games-as-a-service operations.
examples:
- key_count: 7
  name: Beamable Live Event Score Example
  slug: beamable-live-event-score-example
- key_count: 7
  name: Beamable Microservice Manifest Example
  slug: beamable-microservice-manifest-example
- key_count: 7
  name: Beamable Player Auth Example
  slug: beamable-player-auth-example
finops:
- has_sources: false
  method: generated
  name: Beamable Finops
  primary_unit: ''
  service_category: ''
  slug: beamable-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beamable.png
json_schemas:
- name: Beamable Live Events Schemas
  property_count: 0
  slug: beamable-live-events
- name: Beamable Microservices Schemas
  property_count: 0
  slug: beamable-microservices
- name: Beamable Player Accounts Schemas
  property_count: 0
  slug: beamable-player-accounts
jsonld:
- class_count: 10
  name: Beamable Context
  property_count: 28
  slug: beamable-context
layout: provider
modified: '2026-06-12'
name: Beamable
nav: Providers
network: true
overview: 'Beamable publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Basic API, Object API, and 1 more. Tagged areas include Game Backend, LiveOps, Player Accounts, Virtual Currency, and Inventory.


  The Beamable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Beamable''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Beamable Plans Pricing
  plan_count: 5
  slug: beamable-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 12
  name: Beamable Rate Limits
  slug: beamable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Beamable — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: beamable-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.8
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
    base: 35.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 60.0
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
screenshot: https://apis.io/screenshots/beamable/beamable-2026-06-20T173103.png
security:
- kind: authentication
  name: Beamable Authentication
  slug: beamable-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Beamable Domain Security
  slug: beamable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beamable
tags:
- Game Backend
- LiveOps
- Player Accounts
- Virtual Currency
- Inventory
- Leaderboards
- Matchmaking
- Microservices
- Unity
- Unreal
- Game Economy
- Analytics
website: https://beamable.com/
---
