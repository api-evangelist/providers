---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets an AI assistant plan a cue sheet for a game, estimate and render cues, tracks, loop beds and stings on the signed-in account, check takes and read back audi
  name: MakeMusicAI.net MCP Server
  slug: makemusicai-net-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/makemusicai-net/plans/makemusicai-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makemusicai-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/makemusicai-net/conventions/makemusicai-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makemusicai-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/makemusicai-net/authentication/makemusicai-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makemusicai-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/makemusicai-net/scopes/makemusicai-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/makemusicai-net-scopes.yml
- group: design
  href: https://artifacts.apis.io/makemusicai-net/conformance/makemusicai-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makemusicai-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/makemusicai-net/llms/makemusicai-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makemusicai-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/makemusicai-net/mcp/makemusicai-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makemusicai-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/makemusicai-net/well-known/makemusicai-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makemusicai-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/makemusicai-net/hosts/makemusicai-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makemusicai-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/makemusicai-net/integrations/makemusicai-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/makemusicai-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/makemusicai-net/vendors/makemusicai-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/makemusicai-net-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://makemusicai.net
- group: docs
  title: ''
  type: Documentation
  url: https://makemusicai.net/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://makemusicai.net/pricing
- group: start
  title: ''
  type: Login
  url: https://makemusicai.net/sign-in
- group: operate
  title: ''
  type: Support
  url: https://makemusicai.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makemusicai.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makemusicai.net/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://makemusicai.net/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://makemusicai.net/acceptable-use
- group: auth
  href: https://artifacts.apis.io/makemusicai-net/security/makemusicai-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makemusicai-net-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://makemusicai.net/mcp
  - status: 200
    url: https://makemusicai.net
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'MakeMusicAI.net is an independent AI game music maker for indie developers: describe a game once and a cue sheet plans a matching soundtrack set (title, overworld, dungeon, boss, victory, game-over and shop cues) in one sound, key and tempo family, rendered as instrumental audio with credits. Free browser tools find bar-aligned loop points and write them into the WAV for Godot, Unity, GameMaker and RPG Maker. Developers and AI assistants reach it through a remote MCP server secured with OAuth 2.1 that plans cue sheets, renders cues and returns audio links. It is not affiliated with MakeMusic, Inc.'
image: https://makemusicai.net/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at makemusicai.net over streamable HTTP requiring OAuth; 8 tools listed.
  name: MakeMusicAI.net MCP server
  slug: net-makemusicai-mcp
modified: '2026-12-24'
name: MakeMusicAI.net
nav: Providers
network: true
overview: 'MakeMusicAI.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music, Audio Generation, and Game Development.


  MakeMusicAI.net''s developer surface includes authentication, documentation, pricing, support, and 17 more developer resources.'
plans:
- name: MakeMusicAI.net Plans Pricing
  plan_count: 10
  slug: makemusicai-net-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: MakeMusicAI.net Rate Limits
  slug: makemusicai-net-rate-limits
scopes:
- name: MakeMusicAI.net Scopes
  scope_count: 4
  slug: makemusicai-net-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MakeMusicAI.net Authentication
  slug: makemusicai-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MakeMusicAI.net Domain Security
  slug: makemusicai-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: makemusicai-net
tags:
- Company
- Artificial Intelligence
- Music
- Audio Generation
- Game Development
- MCP
website: https://makemusicai.net
---
