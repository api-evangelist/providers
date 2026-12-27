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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Remote streamable-HTTP MCP server with OAuth sign-in (or a deploy token as a Bearer header) that lets a coding agent create, check, upload, deploy, roll back, playtest and manage games on any-game, re
  name: any-game MCP Server
  slug: any-game-mcp-server
- baseURL: https://{slug}.any-game.app
  baseurl_source: declared
  description: 'The endpoints the any-game runtime answers at every game address, for games that do not use the @any-game packages: health and version, rooms, lobbies and quick play, saves, leaderboards, shared data '
  name: any-game Runtime HTTP API
  slug: any-game-runtime-http-api
- description: Every game listed on any-game as one public JSON file (name, kind, players, features, play address, screenshots, rating), for agents, apps and sites that play or recommend games.
  name: any-game Games List
  slug: any-game-games-list
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/any-game-io/rate-limits/any-game-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/any-game-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/any-game-io/plans/any-game-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/any-game-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/any-game-io/rules/any-game-io-rules.yml
  title: ''
  type: Spectral
  url: rules/any-game-io-rules.yml
- group: design
  href: https://artifacts.apis.io/any-game-io/json-ld/any-game-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/any-game-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/any-game-io/vocabulary/any-game-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/any-game-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/any-game-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/any-game-io/data-model/any-game-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/any-game-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/any-game-io/cli/any-game-io-cli.yml
  title: ''
  type: CLI
  url: cli/any-game-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/any-game-io/changelog/any-game-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/any-game-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/any-game-io/conventions/any-game-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/any-game-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/any-game-io/authentication/any-game-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/any-game-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/any-game-io/lifecycle/any-game-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/any-game-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/any-game-io/errors/any-game-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/any-game-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/any-game-io/conformance/any-game-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/any-game-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/any-game-io/llms/any-game-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/any-game-io-llms.txt
- group: build
  href: https://artifacts.apis.io/any-game-io/mcp/any-game-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/any-game-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/any-game-io/mcp/any-game-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/any-game-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/any-game-io/well-known/any-game-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/any-game-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/any-game-io/hosts/any-game-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/any-game-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/any-game-io/integrations/any-game-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/any-game-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/any-game-io/vendors/any-game-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/any-game-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/any-game-io/packages/any-game-io-packages.yml
  title: ''
  type: SDKs
  url: packages/any-game-io-packages.yml
- group: build
  href: https://artifacts.apis.io/any-game-io/packages/any-game-io-packages.yml
  title: ''
  type: Packages
  url: packages/any-game-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/any-game-io/security/any-game-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/any-game-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://any-game.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://id.any-game.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://any-game.io/docs/api/http
- group: start
  title: ''
  type: GettingStarted
  url: https://any-game.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://any-game.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://any-game.io/blog/rss.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://any-game.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://any-game.io/pricing
- group: start
  title: ''
  type: Login
  url: https://id.any-game.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://any-game.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://any-game.io/privacy
- group: docs
  title: ''
  type: JSONSchema
  url: https://any-game.io/schema/game.v1.json
- group: company
  title: ''
  type: Website
  url: https://any-game.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://any-game.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://any-game.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://any-game.io/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.any-game.io/mcp
  - status: 403
    url: https://any-game.io/mcp
  - status: 200
    url: https://any-game.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'any-game is hosting for multiplayer browser games built to be used by AI coding agents. A game is static files plus a game.json manifest; any-game serves it at its own address and supplies rooms and matchmaking, browser-to-browser voice chat, text chat, saves, leaderboards, shared data, turn-based matches, private files, optional player sign-in and friends. Developers and their agents publish and manage games through a remote OAuth-protected MCP server (in the official MCP Registry as io.any-game/any-game), a deploy-token CLI (npx any-game), and TypeScript runtime packages (@any-game/data, net, engine, shell) backed by a runtime HTTP API that every game''s address answers. It is in early access: anyone can sign in, but creating and deploying games needs the owner''s approval.'
image: https://any-game.io/og.png
json_schemas:
- name: any-game manifest (v1, draft)
  property_count: 14
  slug: any-game-io-game-manifest-v1
- name: GetApiAuthStatusResponse
  property_count: 6
  slug: any-game-io-get-api-auth-status-response
- name: GetApiFeedbackResponse
  property_count: 4
  slug: any-game-io-get-api-feedback-response
- name: PostApiFeedbackRequest
  property_count: 5
  slug: any-game-io-post-api-feedback-request
- name: PostApiSharedCKeyResponse
  property_count: 3
  slug: any-game-io-post-api-shared-ckey-response
- name: PostApiTurnsRequest
  property_count: 3
  slug: any-game-io-post-api-turns-request
- name: PostApiTurnsResponse
  property_count: 8
  slug: any-game-io-post-api-turns-response
jsonld:
- class_count: 36
  name: Any Game Io Context
  property_count: 44
  slug: any-game-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.any-game.io over streamable HTTP requiring OAuth; 39 tools listed.
  name: any-game MCP server
  slug: io-any-game-any-game
modified: '2026-12-24'
name: any-game
nav: Providers
network: true
overview: 'any-game is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Runtime HTTP API, and 2 more. Tagged areas include Company, Games, Multiplayer, Game Hosting, and Browser Games.


  The any-game catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  any-game''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: any-game Plans Pricing
  plan_count: 2
  slug: any-game-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 6
  name: any-game Rate Limits
  slug: any-game-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: any-game API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: any-game-io-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 49.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.96
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 74.4
    discoverability: 80.0
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: any-game Authentication
  slug: any-game-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: any-game Domain Security
  slug: any-game-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: any-game-io
tags:
- Company
- Games
- Multiplayer
- Game Hosting
- Browser Games
- MCP
- AI Agents
- Leaderboards
- Voice Chat
website: https://any-game.io/
---
