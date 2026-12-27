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
    cli: half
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/bentolabs-ai/security/bentolabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bentolabs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bentolabs.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bentolabs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bentolabs.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bentolabs.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://bentolabs.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BentoLabs-ai
- group: start
  title: ''
  type: Login
  url: https://platform.bentolabs.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bentolabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bentolabs.ai/privacy
- group: build
  href: https://artifacts.apis.io/bentolabs-ai/packages/bentolabs-ai-packages.yml
  title: ''
  type: Packages
  url: packages/bentolabs-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/bentolabs-ai/packages/bentolabs-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/bentolabs-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/bentolabs-ai/cli/bentolabs-ai-cli.yml
  title: ''
  type: CLI
  url: cli/bentolabs-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/bentolabs-ai/mcp/bentolabs-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bentolabs-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bentolabs-ai/llms/bentolabs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bentolabs-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/bentolabs-ai/authentication/bentolabs-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bentolabs-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/bentolabs-ai/conventions/bentolabs-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bentolabs-ai-conventions.yml
- group: agent
  href: https://artifacts.apis.io/bentolabs-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bentolabs-ai/terms/bentolabs-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bentolabs-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bentolabs-ai/privacy/bentolabs-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bentolabs-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bentolabs-ai/eligibility/bentolabs-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bentolabs-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bentolabs-ai/ai-preferences/bentolabs-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bentolabs-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bentolabs-ai/data-license/bentolabs-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bentolabs-ai-data-license.yml
created: '2026-07-17'
description: Bentolabs AI builds Bento, a self-learning production infrastructure platform for AI agents. Bento ingests OpenTelemetry traces from agent applications and turns them into readable trajectories, plain-English failure-mode detectors (signals), alerts, clusters, evaluations, and versioned improvements — a closed loop that monitors what runs, surfaces silent regressions and behavioral drift, and compounds learnings back into the agent. It ships a Python SDK, a command-line client, direct OTLP export from any OpenTelemetry-speaking framework (LangChain, LlamaIndex, Mastra, Vercel AI SDK, Google ADK), a hosted MCP server, and packaged Agent Skills for AI coding tools. Y Combinator-backed.
image: https://bentolabs.ai/og/default.png
layout: provider
mcp_servers:
- description: Hosted MCP server for the Bento documentation surface, advertised in the Bento quickstart for per-tool MCP setup across AI coding tools (Claude, Cursor, and others). Serves the documentation/knowledge
  name: Bentolabs AI MCP Server
  slug: bentolabs
modified: '2026-07-18'
name: Bentolabs AI
nav: Providers
network: true
overview: 'Bentolabs AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Observability, OpenTelemetry, and Tracing.


  Bentolabs AI''s developer surface includes documentation, getting-started guide, engineering blog, CLI, authentication, and 18 more developer resources.'
random_paper: 1
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 28.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 55.0
    operational_transparency: 4.8
  previous_composite: 28.3
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bentolabs-ai/bentolabs-ai-2026-07-25T202737.png
security:
- kind: authentication
  name: Bentolabs AI Authentication
  slug: bentolabs-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Bentolabs AI Domain Security
  slug: bentolabs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: bentolabs-cli
  slug: bentolabs-cli-SKILL
  url: https://artifacts.apis.io/bentolabs-ai/skills/bentolabs-cli-SKILL.md
- name: bentolabs-integrate
  slug: bentolabs-integrate-SKILL
  url: https://artifacts.apis.io/bentolabs-ai/skills/bentolabs-integrate-SKILL.md
- name: bentolabs-migrate
  slug: bentolabs-migrate-SKILL
  url: https://artifacts.apis.io/bentolabs-ai/skills/bentolabs-migrate-SKILL.md
slug: bentolabs-ai
tags:
- Company
- AI Agents
- Observability
- OpenTelemetry
- Tracing
- LLM Monitoring
- Evaluation
- Agent Infrastructure
- Developer Tools
website: https://bentolabs.ai
---
