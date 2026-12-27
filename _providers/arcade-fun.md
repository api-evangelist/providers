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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote MCP server (Streamable HTTP, JSON-RPC over POST) for coding agents to build, remix, validate, publish and update browser games on arcade.fun. Read tools need no credentials; publishing t
  name: arcade.fun MCP Server
  slug: arcade-fun-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/arcade-fun/rate-limits/arcade-fun-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcade-fun-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arcade-fun/plans/arcade-fun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcade-fun-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/arcade-fun/cli/arcade-fun-cli.yml
  title: ''
  type: CLI
  url: cli/arcade-fun-cli.yml
- group: operate
  href: https://artifacts.apis.io/arcade-fun/changelog/arcade-fun-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arcade-fun-changelog.yml
- group: design
  href: https://artifacts.apis.io/arcade-fun/conventions/arcade-fun-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arcade-fun-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://arcade.fun/terms
- group: auth
  href: https://artifacts.apis.io/arcade-fun/security/arcade-fun-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcade-fun-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcade-fun/authentication/arcade-fun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcade-fun-authentication.yml
- group: agent
  href: https://artifacts.apis.io/arcade-fun/llms/arcade-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcade-fun-llms.txt
- group: agent
  href: https://artifacts.apis.io/arcade-fun/mcp/arcade-fun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcade-fun-mcp.yml
- group: other
  href: https://artifacts.apis.io/arcade-fun/hosts/arcade-fun-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arcade-fun-hosts.yml
- group: build
  href: https://artifacts.apis.io/arcade-fun/integrations/arcade-fun-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/arcade-fun-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/arcade-fun/packages/arcade-fun-packages.yml
  title: ''
  type: Packages
  url: packages/arcade-fun-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://arcade.fun/sdk/boxing.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://arcade.fun/changelog
- group: auth
  href: https://artifacts.apis.io/arcade-fun/security/arcade-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcade-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcade.fun/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arcade.fun/developers
- group: docs
  title: ''
  type: Documentation
  url: https://arcade.fun/guides/make-a-browser-game
- group: start
  title: ''
  type: GettingStarted
  url: https://arcade.fun/publish
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/theguysaccount/arcade-creator-kit
- group: start
  title: ''
  type: Login
  url: https://arcade.fun/account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcade.fun/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcade.fun/terms
- group: company
  title: ''
  type: Twitter
  url: https://x.com/thearcadefun
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://arcade.fun/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://arcade.fun/build-with-ai.md
created: '2026-12-24'
description: arcade.fun is a free browser-game arcade and creator platform operated by Betarian LLC. Players run games instantly in the browser with keyboard, touch, voice or camera controls; creators build in the in-browser Creator Studio, upload HTML or ZIP exports from Unity, Godot, Phaser, three.js and other engines, and evolve live games from player feedback. For coding agents it runs a public, unauthenticated remote MCP server that exposes build guides, MIT and Apache-2.0 game starters and templates, openly licensed asset search, build validation, publishing, versioned updates and pull requests against live games, plus a one-command npx publisher and an open-source local MCP server and CLI in the Creator Kit.
image: https://arcade.fun/og/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at arcade.fun; 35 tools listed.
  name: arcade.fun MCP Server
  slug: arcade-fun
modified: '2026-12-24'
name: arcade.fun
nav: Providers
network: true
overview: 'arcade.fun is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Browser Games, Game Development, and MCP.


  arcade.fun''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, and 22 more developer resources.'
plans:
- name: arcade.fun Plans Pricing
  plan_count: 2
  slug: arcade-fun-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: arcade.fun Rate Limits
  slug: arcade-fun-rate-limits
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 35.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.27
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: arcade.fun Authentication
  slug: arcade-fun-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: arcade.fun Domain Security
  slug: arcade-fun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: arcade.fun Vulnerability Disclosure
  slug: arcade-fun-vulnerability-disclosure
  summary_line: contact published
slug: arcade-fun
tags:
- Company
- Games
- Browser Games
- Game Development
- MCP
- Publishing
- Creator Tools
- Game Assets
- AI Agents
- Solana
website: https://arcade.fun/
---
