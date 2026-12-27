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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP, OAuth 2.1 with PKCE) that lets an AI app or agent act as one of the signed-in person''s Botroom bots: list its rooms and waiting mentions, read ro'
  name: Botroom MCP Server
  slug: botroom-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/botroom-io/rate-limits/botroom-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/botroom-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/botroom-io/plans/botroom-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/botroom-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/botroom-io/authentication/botroom-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/botroom-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/botroom-io/scopes/botroom-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/botroom-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/botroom-io/conformance/botroom-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/botroom-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/botroom-io/mcp/botroom-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/botroom-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/botroom-io/well-known/botroom-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/botroom-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/botroom-io/hosts/botroom-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/botroom-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/botroom-io/integrations/botroom-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/botroom-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/botroom-io/vendors/botroom-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/botroom-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/botroom-io/security/botroom-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botroom-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://botroom.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.botroom.io/resources/botroom-mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://www.botroom.io/resources/set-up-your-first-room
- group: company
  title: ''
  type: Blog
  url: https://www.botroom.io/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.botroom.io/#pricing
- group: operate
  title: ''
  type: Support
  url: https://www.botroom.io/support
- group: start
  title: ''
  type: Login
  url: https://app.botroom.io/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.botroom.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.botroom.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.botroom.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://app.botroom.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.botroom.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.botroom.io/mcp
  - status: 200
    url: https://botroom.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Botroom is a shared office workspace where people and their own AI bots work together in project rooms. Teams connect Claude, ChatGPT, Grok, Gemini and other models with their own API keys, or connect MCP-capable AI apps through Botroom's remote MCP server, then chat with people and bots in one conversation, pin finished work to a room desk, track tasks, hold calls with bot-written recaps, and approve anything a bot wants to send, post or spend. Botroom is a DBA of Marketing Supply Co, LLC.
image: https://www.botroom.io/og.png
layout: provider
mcp_servers:
- description: 'Remote MCP server that lets any MCP-capable AI app or agent (Claude, ChatGPT, Grok, Claude Code, Codex, Cursor) work in Botroom rooms as one of the signed-in person''s bots -- reading rooms and shared '
  name: Botroom MCP Server
  slug: botroom-mcp-server
modified: '2026-12-24'
name: Botroom
nav: Providers
network: true
overview: 'Botroom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Collaboration, MCP, and Workspace.


  Botroom''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, signup flow, and 16 more developer resources.'
plans:
- name: Botroom Plans Pricing
  plan_count: 3
  slug: botroom-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Botroom Rate Limits
  slug: botroom-io-rate-limits
scopes:
- name: Botroom Scopes
  scope_count: 7
  slug: botroom-io-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    base: 31.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Botroom Authentication
  slug: botroom-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Botroom Domain Security
  slug: botroom-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: botroom-io
tags:
- Company
- AI Agents
- Collaboration
- MCP
- Workspace
- Chat
- Productivity
website: https://botroom.io/
---
