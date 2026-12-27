---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    cli: full
    consent_identity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server that needs no sign-in and keeps nothing. Its read-only tools list the jobs in the measured coding-agent cost benchmark, estimate the tokens and dollar cost of an agen
  name: Agent Blueprint MCP Server
  slug: agent-blueprint-mcp-server
- description: Token-gated API behind the Agent Blueprint application, reached through the agentblueprint CLI and local MCP server, for client teams to create business profiles, generate use cases and blueprints, po
  name: Agent Blueprint Client API
  slug: agent-blueprint-client-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/agentblueprint-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentblueprint-ai/conventions/agentblueprint-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentblueprint-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentblueprint-ai/authentication/agentblueprint-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentblueprint-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/agentblueprint-ai/llms/agentblueprint-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentblueprint-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentblueprint-ai/well-known/agentblueprint-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentblueprint-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentblueprint-ai/hosts/agentblueprint-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentblueprint-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentblueprint-ai/vendors/agentblueprint-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentblueprint-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentblueprint-ai/packages/agentblueprint-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/agentblueprint-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/agentblueprint-ai/packages/agentblueprint-ai-packages.yml
  title: ''
  type: Packages
  url: packages/agentblueprint-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/agentblueprint-ai/security/agentblueprint-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentblueprint-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentblueprint.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://agentblueprint.ai/AGENTS.md
- group: start
  title: ''
  type: GettingStarted
  url: https://agentblueprint.ai/agents
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agent-blueprint
- group: start
  title: ''
  type: Login
  url: https://app.agentblueprint.ai/signin
- group: start
  title: ''
  type: SignUp
  url: https://agentblueprint.ai/#contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentblueprint.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentblueprint.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agentblueprint
- group: operate
  title: ''
  type: Support
  url: mailto:info@agentblueprint.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentblueprint.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://agentblueprint.ai/privacy
created: '2026-12-24'
description: Agent Blueprint, made by Agent Blueprint, Inc., is software as a service that turns a profile of a business into a ranked list of the AI agents worth building, each with an agent design and a business case whose cost, savings and payback are calculated in code. Designs export as Agent Skills files and through an MCP server so coding agents such as Claude Code, Codex or Cursor can build them. Access is by request. The company also publishes a free, no-sign-in, read-only remote MCP server for agent cost estimates and agent one-page checks, open-source Agent Skills, and an npm CLI for client teams.
image: https://raw.githubusercontent.com/agent-blueprint/agent-blueprint-skills/main/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at agentblueprint.ai over streamable HTTP; 4 tools listed.
  name: Agent Blueprint MCP server
  slug: agent-blueprint
- description: MCP server requiring an API key; 13 tools listed.
  name: Agent Blueprint client MCP server (agentblueprint npm package)
  slug: agent-blueprint-client-mcp-server-agentblueprint-npm-package
modified: '2026-12-24'
name: Agent Blueprint
nav: Providers
network: true
overview: 'Agent Blueprint is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Skills, MCP, and Business Case.


  Agent Blueprint''s developer surface includes authentication, documentation, getting-started guide, signup flow, support, and 17 more developer resources.'
plans:
- name: Agent Blueprint Plans Pricing
  plan_count: 0
  slug: agentblueprint-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Agent Blueprint Rate Limits
  slug: agentblueprint-ai-rate-limits
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 25.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agent Blueprint Authentication
  slug: agentblueprint-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Agent Blueprint Domain Security
  slug: agentblueprint-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: agent-cost-estimate
  slug: agentblueprint-ai-agent-cost-estimate
  url: https://artifacts.apis.io/agentblueprint-ai/skills/agentblueprint-ai-agent-cost-estimate.md
- name: agent-one-page
  slug: agentblueprint-ai-agent-one-page
  url: https://artifacts.apis.io/agentblueprint-ai/skills/agentblueprint-ai-agent-one-page.md
- name: draw-my-agent
  slug: agentblueprint-ai-draw-my-agent
  url: https://artifacts.apis.io/agentblueprint-ai/skills/agentblueprint-ai-draw-my-agent.md
slug: agentblueprint-ai
tags:
- Company
- AI Agents
- Agent Skills
- MCP
- Business Case
- Cost Estimation
- Agent Governance
- Software-as-a-Service
website: https://agentblueprint.ai/
---
