---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Open-source autonomous coding agent for VS Code. Reads/writes files, runs commands, browses the web, calls MCP tools, and connects to LLM providers (Anthropic, OpenAI, Google, OpenRouter, Ollama, etc.
  name: Cline VS Code Extension
  slug: vscode
- description: Early-access JetBrains plugin offering the same agent surfaces.
  name: Cline JetBrains Plugin
  slug: jetbrains
- description: Headless terminal version of the Cline agent.
  name: Cline CLI
  slug: cli
- description: Marketplace for MCP servers/tools that extend the Cline agent.
  name: Cline MCP Marketplace
  slug: mcp-marketplace
- description: Hosted/managed Cline product with free and paid tiers plus enterprise sales.
  name: Cline Hosted (Cline.bot)
  slug: hosted
artifact_total: 11
common:
- group: company
  title: ''
  type: Blog
  url: https://cline.bot/blog
- group: auth
  href: https://artifacts.apis.io/cline/security/cline-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cline-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cline/security/cline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cline-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clinebot
- group: company
  title: ''
  type: Website
  url: https://cline.bot/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cline/cline
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cline.bot/
- group: commercial
  href: https://artifacts.apis.io/cline/plans/cline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cline-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cline/rate-limits/cline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cline-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cline/finops/cline-finops.yml
  title: ''
  type: FinOps
  url: finops/cline-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cline.bot/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cline/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cline/sdk-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cline/plugins
created: '2026-05-08'
description: Cline (formerly Claude Dev) is an open-source autonomous coding agent. The Cline VS Code extension has 5M+ installs; JetBrains is in early access; the Cline CLI is also available. Edits files, runs commands, uses the browser, and federates to multiple LLM providers. An MCP Marketplace extends Cline with custom tools. There is also a hosted/managed offering (Cline.bot) with free and paid tiers plus enterprise sales.
finops:
- has_sources: true
  method: generated
  name: Cline Finops
  primary_unit: ''
  service_category: AI
  slug: cline-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cline.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cline.bot over HTTP; 3 tools listed.
  name: Cline MCP Server
  slug: cline
modified: '2026-10-06'
name: Cline
nav: Providers
network: true
overview: 'Cline is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Developer Tools, Agents, VS Code, and JetBrains.


  Cline''s developer surface includes engineering blog, GitHub presence, documentation, and 11 more developer resources.'
plans:
- name: Cline Plans Pricing
  plan_count: 1
  slug: cline-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Cline Rate Limits
  slug: cline-rate-limits
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 15.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cline/cline-2026-06-20T174524.png
security:
- kind: domain-security
  name: Cline Domain Security
  slug: cline-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cline Vulnerability Disclosure
  slug: cline-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: cline
tags:
- Artificial Intelligence
- Developer Tools
- Agents
- VS Code
- JetBrains
- CLI
- MCP
- Open Source
website: https://cline.bot/
---
