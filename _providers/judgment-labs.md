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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The backend platform API behind Judgeval — ingests agent traces/spans, runs evaluations and judges, and serves traces, sessions, behaviors, datasets, and automations. Consumed through the Judgeval SDK
  name: Judgment Platform API
  slug: judgment-platform-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.judgmentlabs.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.judgmentlabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.judgmentlabs.ai/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.judgmentlabs.ai/sdk-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.judgmentlabs.ai/documentation
- group: operate
  title: ''
  type: Support
  url: mailto:support@judgmentlabs.ai
- group: company
  title: ''
  type: Blog
  url: https://www.judgmentlabs.ai/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JudgmentLabs
- group: start
  title: ''
  type: Login
  url: https://app.judgmentlabs.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://app.judgmentlabs.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.judgmentlabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.judgmentlabs.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.judgmentlabs.ai
- group: build
  href: https://artifacts.apis.io/judgment-labs/packages/judgment-labs-packages.yml
  title: ''
  type: Packages
  url: packages/judgment-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/judgment-labs/packages/judgment-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/judgment-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/judgment-labs/cli/judgment-labs-cli.yml
  title: ''
  type: CLI
  url: cli/judgment-labs-cli.yml
- group: agent
  href: https://artifacts.apis.io/judgment-labs/mcp/judgment-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/judgment-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/judgment-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/judgment-labs/llms/judgment-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/judgment-labs-llms.txt
- group: operate
  href: https://artifacts.apis.io/judgment-labs/changelog/judgment-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/judgment-labs-changelog.yml
- group: auth
  href: https://artifacts.apis.io/judgment-labs/authentication/judgment-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/judgment-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/judgment-labs/conformance/judgment-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/judgment-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/judgment-labs/lifecycle/judgment-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/judgment-labs-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/judgment-labs/security/judgment-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/judgment-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/judgment-labs/terms/judgment-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/judgment-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/judgment-labs/privacy/judgment-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/judgment-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/judgment-labs/eligibility/judgment-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/judgment-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/judgment-labs/ai-preferences/judgment-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/judgment-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/judgment-labs/data-license/judgment-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/judgment-labs-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/judgmentlabs/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/judgmentlabs/judgeval-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/judgmentlabs/judgment-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/judgmentlabs/judgeval-coding-agent
created: '2026-07-17'
description: 'Judgment Labs builds the continuous-improvement stack for AI agents: tooling to trace, evaluate, monitor, and improve agent behavior in production. Its open-source Judgeval SDK (Python and TypeScript, with Go and Java clients) instruments agent frameworks and model providers to capture traces, spans, and tool calls; Agent Judges and Code Judges score behavior against natural-language rubrics and deterministic checks; and Agent Behavior Monitoring plus automations and alerts surface regressions and failure modes. The platform is accessed through the Judgeval SDKs, the judgment CLI, and a hosted MCP server, and integrates with LangGraph, OpenAI Agents SDK, Claude Agent SDK, Google ADK, Vercel AI SDK, LiveKit, Pipecat, and OpenTelemetry / OpenInference tracing pipelines. The company is backed by Lightspeed with a $32M round.'
image: https://www.judgmentlabs.ai/logo/full_logo_dark.svg
layout: provider
mcp_servers:
- description: 'The Judgment MCP server exposes production agent data — traces, sessions, behaviors, judges, projects, views, datasets, prompts, and automations — to MCP-capable AI code editors and to the in-product '
  name: Judgment Labs MCP Server
  slug: judgment
modified: '2026-07-19'
name: Judgment Labs
nav: Providers
network: true
overview: 'Judgment Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agents, Artificial Intelligence, Agent Evaluation, and Observability.


  Judgment Labs'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, CLI, and 26 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 38.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 38.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/judgment-labs/judgment-labs-2026-07-25T223257.png
security:
- kind: authentication
  name: Judgment Labs Authentication
  slug: judgment-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Judgment Labs Domain Security
  slug: judgment-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: judgment
  slug: judgment-labs-judgment-skill
  url: https://artifacts.apis.io/judgment-labs/skills/judgment-labs-judgment-skill.md
- name: mcp-server-best-practices
  slug: judgment-labs-mcp-best-practices-skill
  url: https://artifacts.apis.io/judgment-labs/skills/judgment-labs-mcp-best-practices-skill.md
slug: judgment-labs
tags:
- Company
- Agents
- Artificial Intelligence
- Agent Evaluation
- Observability
- Tracing
- Monitoring
- LLM
- Developer Tools
- MCP
website: https://www.judgmentlabs.ai
---
