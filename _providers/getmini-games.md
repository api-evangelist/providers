---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, OAuth 2 with PKCE) that lets an AI assistant make a browser game from a description, change it in plain words, check a running job, list and read
  name: getmini.games MCP Server
  slug: getmini-games-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/getmini-games/rate-limits/getmini-games-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getmini-games-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getmini-games/plans/getmini-games-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getmini-games-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getmini-games/conventions/getmini-games-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getmini-games-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getmini-games/authentication/getmini-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getmini-games-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getmini-games/scopes/getmini-games-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getmini-games-scopes.yml
- group: design
  href: https://artifacts.apis.io/getmini-games/conformance/getmini-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getmini-games-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getmini-games/llms/getmini-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmini-games-llms.txt
- group: agent
  href: https://artifacts.apis.io/getmini-games/mcp/getmini-games-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getmini-games-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getmini-games/well-known/getmini-games-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmini-games-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmini-games/hosts/getmini-games-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getmini-games-hosts.yml
- group: build
  href: https://artifacts.apis.io/getmini-games/integrations/getmini-games-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getmini-games-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getmini-games/vendors/getmini-games-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getmini-games-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getmini-games/security/getmini-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmini-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmini.games
- group: docs
  title: ''
  type: Documentation
  url: https://getmini.games/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://getmini.games/pricing
- group: operate
  title: ''
  type: Support
  url: https://getmini.games/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmini.games/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmini.games/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getmini.games/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://getmini.games/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://getmini.games/mcp
  - status: 200
    url: https://getmini.games
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'getmini.games is an AI game maker: a user describes a small 2D game in plain words, the AI writes one self-contained HTML5 file that plays in a sandboxed frame in the browser, and the game can then be changed in plain words, shared by link or downloaded. Making and changing games is paid in credits; playing, sharing and downloading are free. A remote MCP server (OAuth) lets Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf make, change and list games from chat. There is no REST API and no API keys.'
image: https://getmini.games/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at getmini.games over streamable HTTP requiring OAuth; 7 tools listed.
  name: getmini.games MCP server
  slug: getmini-games-mcp-server
modified: '2026-12-24'
name: getmini.games
nav: Providers
network: true
overview: 'getmini.games is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Generative AI, AI Game Maker, and HTML5.


  getmini.games'' developer surface includes authentication, documentation, pricing, support, and 17 more developer resources.'
plans:
- name: getmini.games Plans Pricing
  plan_count: 10
  slug: getmini-games-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: getmini.games Rate Limits
  slug: getmini-games-rate-limits
scopes:
- name: getmini.games Scopes
  scope_count: 4
  slug: getmini-games-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    base: 28.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: getmini.games Authentication
  slug: getmini-games-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: getmini.games Domain Security
  slug: getmini-games-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getmini-games
tags:
- Company
- Games
- Generative AI
- AI Game Maker
- HTML5
- MCP
- No-Code
website: https://getmini.games
---
