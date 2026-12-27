---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The private product API behind the Linzumi web workspace and the local Commander runner, served from serve.linzumi.com under a /api/v2 URI-versioned path. It is not a published developer API — there i
  name: Linzumi Runner API
  slug: runner-api
artifact_total: 5
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://linzumi.com/
- group: commercial
  href: https://artifacts.apis.io/linzumi/plans/linzumi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linzumi-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://linzumi.com/
- group: start
  title: ''
  type: Login
  url: https://serve.linzumi.com/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@linzumi.com
- group: other
  title: ''
  type: Download
  url: https://downloads.linzumi.com/macos-beta/linzumi_macos_latest.dmg
- group: other
  title: ''
  type: Profile
  url: https://www.ycombinator.com/companies/linzumi
- group: build
  href: https://artifacts.apis.io/linzumi/packages/linzumi-packages.yml
  title: ''
  type: Packages
  url: packages/linzumi-packages.yml
- group: build
  href: https://artifacts.apis.io/linzumi/cli/linzumi-cli.yml
  title: ''
  type: CLI
  url: cli/linzumi-cli.yml
- group: agent
  href: https://artifacts.apis.io/linzumi/mcp/linzumi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linzumi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/linzumi/authentication/linzumi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linzumi-authentication.yml
- group: design
  href: https://artifacts.apis.io/linzumi/conventions/linzumi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linzumi-conventions.yml
- group: design
  href: https://artifacts.apis.io/linzumi/errors/linzumi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linzumi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linzumi/lifecycle/linzumi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linzumi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/linzumi/changelog/linzumi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linzumi-changelog.yml
- group: auth
  href: https://artifacts.apis.io/linzumi/security/linzumi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linzumi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/linzumi/llms/linzumi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linzumi-llms.txt
created: '2026-07-17'
description: Linzumi is a Y Combinator (Spring 2026) company in San Francisco building a Slack-shaped team chat that runs a fleet of AI coding agents inside every channel. Engineering teams kick off work, watch agent activity in real time, review output, and ship code without leaving the thread. Unlike sandboxed cloud agent products, Linzumi runs agents on the developer's own machine through a local "Commander" runner installed from the @linzumi/cli npm package, so agents work against real environment variables, dotfiles, and branches inside explicitly trusted folders. The product adds a decision inbox that surfaces only the choices needing a human, continuously compiled team context, git safety snapshots taken before each agent turn, and a bundled local MCP server that lets coding agents read scoped Linzumi message, thread, and channel context. It supports OpenAI Codex today with Claude Code announced as coming soon. The service is in beta via a macOS desktop app and a web workspace; there
  is no public developer API program, documentation portal, or published OpenAPI at this time.
image: https://storage.googleapis.com/ployai/d195dfe3-6a0f-4051-8d67-1a4376685f60/user/3e1aeaf5-og-home-en.jpg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 4 tools listed.
  name: Linzumi MCP Server
  slug: linzumi
modified: '2026-07-19'
name: Linzumi
nav: Providers
network: true
overview: 'Linzumi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Tools, Coding Agents, and Team Chat.


  Linzumi''s developer surface includes pricing, support, CLI, authentication, changelog, and 12 more developer resources.'
plans:
- name: Linzumi Plans Pricing
  plan_count: 3
  slug: linzumi-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 23.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.75
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 21.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linzumi/linzumi-2026-07-25T225305.png
security:
- kind: authentication
  name: Linzumi Authentication
  slug: linzumi-authentication
  summary_line: oauth2-device-code/oauth2-authorization-code · 3 schemes
- kind: domain-security
  name: Linzumi Domain Security
  slug: linzumi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: linzumi
tags:
- Company
- Artificial Intelligence
- Developer Tools
- Coding Agents
- Team Chat
- Collaboration
- MCP
- Command Line Interface
- Y Combinator
website: https://linzumi.com/
---
