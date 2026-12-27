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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for FoolFish Games platform, providing access to game data and leaderboards.
  name: FoolFish Games API
  slug: foolfish-games-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/foolfishgames-com/mcp/foolfishgames-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foolfishgames-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/foolfishgames-com/hosts/foolfishgames-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foolfishgames-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foolfishgames.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foolfishgames.com/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.foolfishgames.com/games
- group: docs
  title: ''
  type: Documentation
  url: https://developer.foolfishgames.com/
- group: auth
  href: https://artifacts.apis.io/foolfishgames-com/security/foolfishgames-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foolfishgames-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foolfishgames.com/
- group: operate
  title: ''
  type: Support
  url: https://foolfishgames.com/contact
- group: company
  title: ''
  type: Blog
  url: https://foolfishgames.com/blog
coverage:
  checked: '2026-11-08'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.foolfishgames.com/games
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: FoolFish Games provides free online browser games across puzzle, card, board and word categories. Players can enjoy titles like 2048, A Fool’s Journey, Animal Clicker and many others without downloading. The platform supports desktop and mobile browsers, offers leaderboards, and regularly updates its catalog with new games and features.
image: https://foolfishgames.com/assets/foolfish-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at foolfishgames.com.
  name: FoolFish Games MCP Server
  slug: foolfishgames-com-mcp-yml
modified: '2026-11-08'
name: FoolFish Games
nav: Providers
network: true
overview: 'FoolFish Games is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Games, Online Games, Browser Games, Puzzle, and Card Games.


  FoolFish Games'' developer surface includes documentation, support, engineering blog, and 7 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foolfishgames-com/foolfishgames-com-2026-12-08T210359.png
security:
- kind: domain-security
  name: FoolFish Games Domain Security
  slug: foolfishgames-com-domain-security
  summary_line: TLSv1.3
slug: foolfishgames-com
tags:
- Games
- Online Games
- Browser Games
- Puzzle
- Card Games
- Board Games
- Word Games
- Free Games
website: https://foolfishgames.com/
---
