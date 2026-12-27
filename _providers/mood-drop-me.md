---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- group: other
  href: https://artifacts.apis.io/mood-drop-me/hosts/mood-drop-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mood-drop-me-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mood-drop-me/security/mood-drop-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mood-drop-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mood-drop.me/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mood-drop.me/privacy
coverage:
  checked: '2026-11-19'
  detail: The provider offers a web game with no public API surface.
  evidence:
  - status: 200
    url: https://mood-drop.me/
  reason: not-a-software-company
  state: none
created: '2026-11-19'
description: Last Drop is a playful web‑based game where a single button determines the “last drop” – the player who most recently pressed the button is highlighted globally. The game runs in any browser, requires no account, and tracks regional leaderboards. It offers a simple, ad‑free experience that encourages quick, competitive interaction across the world.
image: https://mood-drop.me/api/share/drop-og?l=en
layout: provider
modified: '2026-11-19'
name: Last Drop
nav: Providers
network: true
overview: Last Drop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Game, Web, Multiplayer, and Free.
random_paper: 8
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 5.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Last Drop Domain Security
  slug: mood-drop-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mood-drop-me
tags:
- Game
- Web
- Multiplayer
- Free
website: https://mood-drop.me/
---
