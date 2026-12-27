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
- description: PuzzleGame.win provides a browser-based puzzle service without a public API.
  name: PuzzleGame API
  slug: puzzlegame-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/puzzlegame-win/llms/puzzlegame-win-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puzzlegame-win-llms.txt
- group: other
  href: https://artifacts.apis.io/puzzlegame-win/hosts/puzzlegame-win-hosts.yml
  title: ''
  type: Hosts
  url: hosts/puzzlegame-win-hosts.yml
- group: other
  href: https://artifacts.apis.io/puzzlegame-win/vendors/puzzlegame-win-vendors.yml
  title: ''
  type: Vendors
  url: vendors/puzzlegame-win-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://puzzlegame.win/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://puzzlegame.win/privacy
- group: auth
  href: https://artifacts.apis.io/puzzlegame-win/security/puzzlegame-win-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puzzlegame-win-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://puzzlegame.win/
coverage:
  checked: '2026-11-22'
  detail: PuzzleGame.win provides only a browser game service with no public API surface.
  evidence:
  - status: 200
    url: https://puzzlegame.win/
  reason: tenant-only
  state: none
created: '2026-11-22'
description: PuzzleGame.win is an independent provider of short, daily logic puzzles that can be played directly in the browser without any account or download. They offer 16 original games such as Path Sum, Water Sort, Shikaku, Unblock, Nonogram, Pipes, Word Ladder, Queens, Light Up, Minesweeper, Hashi, Sudoku, Five Letters, Solitaire, Mahjong, and Island Split. All puzzles are generated in‑house, verified for solvability, and scored on the server, ensuring fair play. The service also curates a catalog of partner browser games and maintains a simple, ad‑free experience for quick breaks.
image: https://puzzlegame.win/brand/og-default.png
layout: provider
modified: '2026-11-22'
name: PuzzleGame
nav: Providers
network: true
overview: PuzzleGame is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Puzzle, Games, Logic, Browser, and Free.
random_paper: 31
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PuzzleGame Domain Security
  slug: puzzlegame-win-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: puzzlegame-win
tags:
- Puzzle
- Games
- Logic
- Browser
- Free
website: https://puzzlegame.win/
---
