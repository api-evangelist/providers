---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Core creator scripting API — a Lua-based developer surface for programming multiplayer game logic in the Core editor. Organized into namespaces (Chat, Storage, Leaderboards, Input, UI, VoiceChat, '
  name: Core Lua Scripting API
  slug: core-lua-scripting-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/manticore-games/security/manticore-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manticore-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.manticoregames.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.coregames.com/creator
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coregames.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coregames.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coregames.com/tutorials/scripting_intro/
- group: operate
  title: ''
  type: Support
  url: https://support.coregames.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/core-games
- group: agent
  href: https://artifacts.apis.io/manticore-games/llms/manticore-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manticore-games-llms.txt
created: '2026-07-17'
description: Manticore Games is a San Mateo-based game developer and publisher, and the studio behind Core — a free, Unreal Engine-powered game-creation platform and metaverse where a global community of creators builds, publishes, and plays multiplayer games and experiences. Core exposes a rich Lua scripting API (namespaces, types, and events for Players, Weapons, Abilities, Storage, Leaderboards, Chat, UI, and World) that lets creators program game logic directly in the editor. Manticore is backed by SoftBank Vision Fund.
image: https://www.coregames.com/img/background/og.jpg
layout: provider
modified: '2026-07-20'
name: Manticore Games
nav: Providers
network: true
overview: 'Manticore Games is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Game Development, and Metaverse.


  Manticore Games'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 4 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.67
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manticore-games/manticore-games-2026-07-25T230057.png
security:
- kind: domain-security
  name: Manticore Games Domain Security
  slug: manticore-games-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manticore-games
tags:
- Company
- Consumer
- Gaming
- Game Development
- Metaverse
- Creator Platform
- Lua
- Scripting
website: https://www.manticoregames.com/
---
