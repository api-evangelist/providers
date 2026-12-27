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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/t4game/security/t4game-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t4game-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://t4game.com
created: '2026-07-17'
description: 't4game (呈天游 / Bstonegames) is the brand of Beijing Chengtian Network Technology Co., Ltd., a Chinese online-game developer and operator founded in 2008 and headquartered in Beijing. The company designs, publishes, and operates mobile, PC, and web-based games — including titles such as 醉江湖online (Drunk Rivers and Lakes Online) and 诛神传奇/诛神online (Zhushen Online) — spanning role-playing, real-time strategy, and shooting genres. Its public presence at t4game.com is a consumer-facing game portal (player login, registration, and recharge), company and culture pages, a product catalog, game/media news, and recruitment listings. It was added to the API Evangelist network as a portfolio company of the venture firm Qiming. As of this enrichment pass the company publishes no public developer program: no developer portal, API reference, OpenAPI/AsyncAPI specification, SDKs, CLI, MCP server, or other machine-readable API surface could be found.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/t4game.png
layout: provider
modified: '2026-07-21'
name: t4game
nav: Providers
network: true
overview: t4game is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video Games, Online Games, and Mobile Games.
random_paper: 18
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/t4game/t4game-2026-09-02T161654.png
security:
- kind: domain-security
  name: t4game Domain Security
  slug: t4game-domain-security
  summary_line: no transport/DNS hardening detected
slug: t4game
tags:
- Company
- Gaming
- Video Games
- Online Games
- Mobile Games
- Game Publisher
- China
website: http://t4game.com
---
