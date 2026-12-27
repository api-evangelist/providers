---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 12.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Guildcode REST API for creating workspace-scoped agent sessions, posting events, and reading session events and tasks. HTTP Basic authentication; no public OpenAPI spec.
  name: Guild REST API
  slug: guild-rest-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/guildai/plans/guildai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guildai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.guild.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.guild.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.guild.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.guild.ai/platform/triggers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.guild.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://guild.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://guild.ai/community
- group: commercial
  title: ''
  type: Pricing
  url: https://guild.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.guild.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guild.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guild.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/guildai/llms/guildai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guildai-llms.txt
- group: build
  href: https://artifacts.apis.io/guildai/packages/guildai-packages.yml
  title: ''
  type: Packages
  url: packages/guildai-packages.yml
- group: build
  href: https://artifacts.apis.io/guildai/packages/guildai-packages.yml
  title: ''
  type: SDKs
  url: packages/guildai-packages.yml
- group: build
  href: https://artifacts.apis.io/guildai/cli/guildai-cli.yml
  title: ''
  type: CLI
  url: cli/guildai-cli.yml
- group: agent
  href: https://artifacts.apis.io/guildai/mcp/guildai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/guildai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/guildai/authentication/guildai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guildai-authentication.yml
- group: design
  href: https://artifacts.apis.io/guildai/conventions/guildai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/guildai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/guildai/security/guildai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guildai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/guildai/terms/guildai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/guildai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/guildai/privacy/guildai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/guildai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/guildai/eligibility/guildai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/guildai-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.guild.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://guild.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Guild.ai is a control plane for AI agents that lets engineering teams build, deploy, govern, and share agents in production. Agents are authored in TypeScript with the @guildai/agents-sdk (alongside Guild Native and Goose recipe agent types) and run in a governed, sandboxed runtime that mediates all external tool access and enforces least-privilege scoped credentials, with workspaces, versioning, audit logs, and real-time usage and cost tracking. Guild is model-agnostic across OpenAI, Anthropic, and Google, ships a first-party CLI that also runs an MCP server, exposes a Guildcode REST API plus per-trigger API keys for programmatic invocation, offers 40+ integrations (GitHub, Slack, Jira, Linear, Notion, Google Cloud, and more), and provides an Agent Hub for discovering, forking, and publishing agents. Backed by GV, NFX, and Khosla Ventures.
image: https://app.guild.ai/favicons/favicon.png
layout: provider
mcp_servers:
- description: The Guild CLI ships an MCP server that exposes Guild control-plane operations as tools for MCP clients, so client agents can list and inspect workspaces, agents, sessions, triggers, credentials, and i
  name: Guild.ai MCP Server
  slug: guild
modified: '2026-07-19'
name: Guild.ai
nav: Providers
network: true
overview: 'Guild.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Control Plane, and Agent Runtime.


  Guild.ai''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Guild.ai Plans Pricing
  plan_count: 0
  slug: guildai-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 78.4
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 30.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guildai/guildai-2026-07-25T220430.png
security:
- kind: authentication
  name: Guild.ai Authentication
  slug: guildai-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Guild.ai Domain Security
  slug: guildai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: guildai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Control Plane
- Agent Runtime
- Developer Tools
- MCP
- LLM
- Agent Governance
- SDK
- CLI
website: https://www.guild.ai
---
