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
  href: https://artifacts.apis.io/end-game-interactive/security/end-game-interactive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/end-game-interactive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://end.gg/
- group: company
  title: ''
  type: About
  url: https://end.gg/about
- group: operate
  title: ''
  type: Support
  url: https://end.gg/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://end.gg/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://end.gg/privacy
- group: company
  title: ''
  type: Press
  url: https://end.gg/press
- group: company
  title: ''
  type: Careers
  url: https://end.gg/careers
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/end-game-interactive_stock/
- group: agent
  href: https://artifacts.apis.io/end-game-interactive/llms/end-game-interactive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/end-game-interactive-llms.txt
- group: commercial
  href: https://artifacts.apis.io/end-game-interactive/terms/end-game-interactive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/end-game-interactive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/end-game-interactive/privacy/end-game-interactive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/end-game-interactive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/end-game-interactive/eligibility/end-game-interactive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/end-game-interactive-eligibility.yml
coverage:
  checked: '2026-08-12'
  detail: End Game Interactive is a consumer game publisher whose only web properties are the end.gg marketing site and its game clients — api.end.gg, developer.end.gg and docs.end.gg do not resolve at all, and end.gg has no developer, API or documentation route in its navigation.
  evidence:
  - status: 200
    url: https://end.gg/
  - status: 200
    url: https://end.gg/games
  - status: 404
    url: https://end.gg/openapi.json
  - status: 404
    url: https://end.gg/graphql
  - status: 404
    url: https://end.gg/llms.txt
  - status: 404
    url: https://end.gg/.well-known/agent-card.json
  - status: 404
    url: https://zombsroyale.io/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'End Game Interactive, Inc. (ENDGAME) is a Bellevue, Washington video game studio founded by Yang C. Liu and Luke Zbihlyj that builds free-to-play, cross-platform real-time multiplayer titles for browser, mobile and desktop — including ZombsRoyale.io, Zombs.io, Spinz.io, BOPZ.io, Fishington, Betrayal, Super Squad, Match City Puzzle and Fate Arena. The studio describes itself as technology-driven, running small agile teams against a proprietary "ENDGAME ENGINE" alongside Unity and Unreal, with AI-assisted pipelines for asset creation, animation, sound design and voicelines. It raised a $3M seed round in 2020 from Makers Fund, Supercell, Kevin Lin and Scooter Braun among others. ENDGAME is a consumer game publisher: as of this profile it operates no public developer program, no documented API, and no machine-readable contract on any of its web properties.'
image: https://end.gg/asset/image/logo-card.png
layout: provider
modified: '2026-08-12'
name: End Game Interactive
nav: Providers
network: true
overview: 'End Game Interactive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video Games, Game Development, and Multiplayer.


  End Game Interactive''s developer surface includes support and 12 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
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
screenshot: https://apis.io/screenshots/end-game-interactive/end-game-interactive-2026-09-02T145352.png
security:
- kind: domain-security
  name: End Game Interactive Domain Security
  slug: end-game-interactive-domain-security
  summary_line: TLSv1.3 · DMARC
slug: end-game-interactive
tags:
- Company
- Gaming
- Video Games
- Game Development
- Multiplayer
- Mobile Games
- Consumer
website: https://end.gg/
---
