---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Game API is the primary client-side interface integrated into game builds for communication between the game and the LootLocker backend. It handles player session management, inventory, characters
  name: LootLocker Game API
  slug: game-api
- description: The Server API is intended for trusted server-side communication between a developer-managed game server and the LootLocker backend. It enables secure operations on behalf of players from dedicated ga
  name: LootLocker Server API
  slug: server-api
- description: The Admin API provides direct programmatic access to LootLocker's platform management features, enabling game editor integrations and tooling that interact with backend configuration. It is used for m
  name: LootLocker Admin API
  slug: admin-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/lootlocker/security/lootlocker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lootlocker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lootlocker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lootlocker.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/lootlocker
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lootlocker
- group: company
  title: ''
  type: Blog
  url: https://lootlocker.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lootlocker.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lootlocker.com/
- group: other
  title: ''
  type: X
  url: https://x.com/mylootlocker
- group: operate
  title: ''
  type: ChangeLog
  url: https://lootlocker.com/changelog
- group: build
  title: ''
  type: SDKs
  url: https://lootlocker.com/sdk
- group: commercial
  href: https://artifacts.apis.io/lootlocker/plans/lootlocker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lootlocker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lootlocker/rate-limits/lootlocker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lootlocker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lootlocker/finops/lootlocker-finops.yml
  title: ''
  type: FinOps
  url: finops/lootlocker-finops.yml
created: '2026-06-12'
description: LootLocker is a game backend-as-a-service platform that provides a REST API for building cross-platform game features without managing server infrastructure. The platform covers player authentication across Steam, Epic Games, PlayStation, Xbox, Nintendo Switch, Apple, Google, and custom white-label flows, as well as leaderboards, player progressions, virtual economies, persistent storage, cloud saves, and player file hosting. Developers can also access character systems, asset management, in-app purchasing, missions, collectibles, and Twitch Drops integration through a unified API surface. SDKs are available for Unity, Unreal Engine, and Godot, with basic integration support for GameMaker, Construct 3, and GDevelop.
finops:
- has_sources: false
  method: generated
  name: LootLocker Finops
  primary_unit: ''
  service_category: ''
  slug: lootlocker-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lootlocker.png
jsonld:
- class_count: 25
  name: Lootlocker Context
  property_count: 1
  slug: lootlocker-context
layout: provider
modified: '2026-06-12'
name: LootLocker
nav: Providers
network: true
overview: 'LootLocker is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Games, Game Backend, Game Backend as a Service, Player Authentication, and Leaderboards.


  The LootLocker catalog on APIs.io includes 1 JSON-LD context.


  LootLocker''s developer surface includes documentation, engineering blog, pricing, changelog, and 10 more developer resources.'
plans:
- name: LootLocker Plans Pricing
  plan_count: 4
  slug: lootlocker-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: LootLocker Rate Limits
  slug: lootlocker-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 22.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 25.6
    discoverability: 71.4
    operational_transparency: 33.3
  previous_composite: 21.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lootlocker/lootlocker-2026-06-20T184721.png
security:
- kind: domain-security
  name: LootLocker Domain Security
  slug: lootlocker-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lootlocker
tags:
- Games
- Game Backend
- Game Backend as a Service
- Player Authentication
- Leaderboards
- Progressions
- Virtual Economy
- Cloud Save
- Cross-Platform
- Multiplayer
website: https://lootlocker.com/
---
