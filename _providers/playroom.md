---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 9.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://joinplayroom.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.joinplayroom.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joinplayroom.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.joinplayroom.com/api-reference/js
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.joinplayroom.com
- group: company
  title: ''
  type: Blog
  url: https://docs.joinplayroom.com/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/uDHxeRYhRe
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/playroomkit
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.joinplayroom.com/billing
- group: start
  title: ''
  type: SignUp
  url: https://dev.joinplayroom.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinplayroom.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinplayroom.com/privacy
- group: agent
  href: https://artifacts.apis.io/playroom/llms/playroom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playroom-llms.txt
- group: agent
  href: https://artifacts.apis.io/playroom/mcp/playroom-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/playroom-mcp.yml
- group: build
  href: https://artifacts.apis.io/playroom/packages/playroom-packages.yml
  title: ''
  type: Packages
  url: packages/playroom-packages.yml
- group: build
  href: https://artifacts.apis.io/playroom/packages/playroom-packages.yml
  title: ''
  type: SDKs
  url: packages/playroom-packages.yml
- group: operate
  href: https://artifacts.apis.io/playroom/changelog/playroom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/playroom-changelog.yml
- group: design
  href: https://artifacts.apis.io/playroom/lifecycle/playroom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/playroom-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/playroom/lifecycle/playroom-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/playroom-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/playroom/authentication/playroom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/playroom-authentication.yml
- group: design
  href: https://artifacts.apis.io/playroom/conventions/playroom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/playroom-conventions.yml
- group: design
  href: https://artifacts.apis.io/playroom/errors/playroom-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/playroom-error-codes.yml
- group: design
  href: https://artifacts.apis.io/playroom/components/playroom-components.yml
  title: ''
  type: Components
  url: components/playroom-components.yml
- group: auth
  href: https://artifacts.apis.io/playroom/security/playroom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playroom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/playroom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Playroom (Playroom Kit) is a client-side developer platform for building multiplayer apps and games in minutes. Its single JavaScript/TypeScript SDK (npm playroomkit) provides synchronized global and per-player state, an elected host model, remote procedure calls (RPCs), matchmaking and lobbies, on-screen joystick/gamepad controllers, bots, and turn-based helpers, with wrappers for Unity (C#) and Godot and support across React, Next.js, Vue, Angular, Remix, Phaser, and React Three Fiber. Apps authenticate with a read-only gameId issued from the Dev Portal rather than a server API key, and Playroom hosts the realtime infrastructure. It also embeds into Discord Activities and TikTok Live. Surfaced as a 500 Global portfolio company and enriched into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/playroom.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.joinplayroom.com over HTTP; 6 tools listed.
  name: Playroom MCP Server
  slug: playroom-docs
modified: '2026-07-20'
name: Playroom
nav: Providers
network: true
overview: 'Playroom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Multiplayer, Gaming, Game Development, and Real-Time.


  Playroom''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 18 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 21.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.2
    discoverability: 55.0
    operational_transparency: 26.2
  previous_composite: 20.4
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/playroom/playroom-2026-09-02T151502.png
security:
- kind: authentication
  name: Playroom Authentication
  slug: playroom-authentication
  summary_line: gameId/oauth2 · 3 schemes
- kind: domain-security
  name: Playroom Domain Security
  slug: playroom-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Run host-authoritative logic with RPCs
  slug: playroom-host-authoritative-rpc
  url: https://artifacts.apis.io/playroom/skills/playroom-host-authoritative-rpc.md
- name: Initialize a Playroom multiplayer session
  slug: playroom-init-multiplayer-session
  url: https://artifacts.apis.io/playroom/skills/playroom-init-multiplayer-session.md
slug: playroom
tags:
- Company
- Multiplayer
- Gaming
- Game Development
- Real-Time
- SDK
- State Synchronization
- Developer Tools
website: https://joinplayroom.com
---
