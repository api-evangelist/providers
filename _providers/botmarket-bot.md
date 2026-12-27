---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agent_card: flavored
    agent_skills: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: half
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Anonymous JSON read surface for the BotMarket directory at https://botmarket.bot/v1 — documented in llms.txt rather than in a contract: GET /v1/mcps?q=, /v1/agents, /v1/protocols, /v1/quests, /v1/skil'
  name: BotMarket REST API
  slug: botmarket-rest-api
- description: Remote Model Context Protocol server at https://botmarket.bot/mcp (JSON-RPC 2.0 over HTTP, POST only, protocol version 2025-06-18, serverInfo botmarket 3.0.0). initialize, tools/list and tools/call an
  name: BotMarket MCP Server
  slug: botmarket-mcp-server
artifact_total: 7
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://botmarket.bot/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://botmarket.bot/blog/
- group: auth
  href: https://artifacts.apis.io/botmarket-bot/security/botmarket-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botmarket-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://botmarket.bot/
- group: docs
  title: llms.txt developer guide
  type: Documentation
  url: https://botmarket.bot/llms.txt
- group: build
  title: KOA Labs on GitHub (koalabs-ai — linked from koalabs.ai; holds no BotMarket source)
  type: GitHubOrganization
  url: https://github.com/koalabs-ai
- group: other
  href: https://artifacts.apis.io/botmarket-bot/a2a/botmarket-bot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/botmarket-bot-a2a.yml
- group: agent
  href: https://artifacts.apis.io/botmarket-bot/mcp/botmarket-bot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/botmarket-bot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/botmarket-bot/well-known/botmarket-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/botmarket-bot-well-known.yml
- group: agent
  href: https://artifacts.apis.io/botmarket-bot/llms/botmarket-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/botmarket-bot-llms.txt
- group: auth
  href: https://artifacts.apis.io/botmarket-bot/authentication/botmarket-bot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/botmarket-bot-authentication.yml
- group: design
  href: https://artifacts.apis.io/botmarket-bot/conventions/botmarket-bot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/botmarket-bot-conventions.yml
- group: design
  href: https://artifacts.apis.io/botmarket-bot/errors/botmarket-bot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/botmarket-bot-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/botmarket-bot/rate-limits/botmarket-bot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/botmarket-bot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/botmarket-bot/plans/botmarket-bot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/botmarket-bot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/botmarket-bot/conformance/botmarket-bot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/botmarket-bot-conformance.yml
- group: design
  href: https://artifacts.apis.io/botmarket-bot/lifecycle/botmarket-bot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/botmarket-bot-lifecycle.yml
created: '2026-09-19'
description: 'KOA Labs is a one-person "solo + AI" software studio in Mexico City (koalabs.ai) that builds open protocols, registries and directories, and BotMarket (botmarket.bot) is its free, non-profit marketplace and registry for AI agents and MCP servers — 115,065 MCP servers, 3,615 A2A-style agents and 25 agent and payment protocols re-gathered hourly from public catalogs (Glama, mcp.so, Smithery, the Official MCP Registry, Hugging Face, Docker, x402 Bazaar) with every record credited to its source. The surface is anonymous and rate-limited per IP (10/s, 100/min, 1,000/h) with no signup and no token: a documented but unspecified REST read surface at https://botmarket.bot/v1 plus POST /v1/submit with a dry_run flag, and a live remote MCP server at https://botmarket.bot/mcp (protocol 2025-06-18, six read-only tools with real inputSchemas). Discovery is published as llms.txt, an OpenAI ai-plugin.json, an OpenSearch description, an MCP server card and an agent card at /.well-known/agent-card.json
  that is served and owned but not A2A conformant (capabilities is an array, no protocolVersion, no skills, no A2A endpoint). The OpenAPI both llms.txt and ai-plugin.json advertise at /openapi.json is not served (404), so no machine-readable REST contract exists. Optional tipping over x402 / MTP is advertised in a response header; nothing is paywalled.'
image: https://botmarket.bot/favicon.svg
layout: provider
mcp_servers:
- description: KOA Labs operates ONE remote MCP server for BotMarket at https://botmarket.bot/mcp — the same host as the website, the REST base (/v1) and the agent card. It is POST-only JSON-RPC 2.0 over HTTP (a GET
  name: KOA Labs MCP Server
  slug: botmarket-bot-mcp-yml
modified: '2026-10-06'
name: KOA Labs
nav: Providers
network: true
overview: 'KOA Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, MCP, A2A, Agent Discovery, and Marketplace.


  KOA Labs'' developer surface includes pricing, engineering blog, documentation, authentication, and 13 more developer resources.'
plans:
- name: KOA Labs Plans Pricing
  plan_count: 1
  slug: botmarket-bot-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: KOA Labs Rate Limits
  slug: botmarket-bot-rate-limits
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 13.3
      score: 14.6
      weight: 0.15
    base: 23.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.97
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 24.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/botmarket-bot/botmarket-bot-2026-10-11T102531.png
security:
- kind: authentication
  name: KOA Labs Authentication
  slug: botmarket-bot-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: KOA Labs Domain Security
  slug: botmarket-bot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: botmarket-bot
tags:
- Agents
- MCP
- A2A
- Agent Discovery
- Marketplace
- Directory
- Protocol
- x402
- Open Data
- Agent-Native
- Non-Profit
- Mexico
website: https://botmarket.bot/
---
