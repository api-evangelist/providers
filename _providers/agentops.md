---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-20'
api_count: 3
apis:
- description: The AgentOps Python SDK is the primary entry point, installable via pip install agentops and initialized with two lines of code. It auto-instruments supported agent frameworks and LLM providers, suppo
  name: AgentOps Python SDK
  slug: agentops-python-sdk
- description: AgentOps' TypeScript SDK provides instrumentation for the OpenAI Agents SDK in Node.js applications, surfacing the same traces and metrics as the Python SDK inside the AgentOps dashboard.
  name: AgentOps TypeScript SDK
  slug: agentops-typescript-sdk
- description: The hosted dashboard at app.agentops.ai visualizes agent sessions with waterfall views, time-travel replay, LLM cost tracking, and multi-agent interaction graphs. Supports session export and team coll
  name: AgentOps Dashboard
  slug: agentops-dashboard
artifact_total: 36
common:
- group: commercial
  href: https://artifacts.apis.io/agentops/plans/agentops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agentops/rate-limits/agentops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentops-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentops/finops/agentops-finops.yml
  title: ''
  type: FinOps
  url: finops/agentops-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/AgentOps-AI/agentops/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/AgentOps-AI/agentops/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/AgentOps-AI/agentops/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/AgentOps-AI/agentops/blob/main/.github/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/agentops/security/agentops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentops.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentops.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.agentops.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agentops.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.agentops.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgentOps-AI
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AgentOps-AI/agentops
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agentops-ai/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/FagdcwwXRR
- group: learn
  title: ''
  type: Courses
  url: https://agentops.ai/courses
- group: commercial
  title: ''
  type: License
  url: https://github.com/AgentOps-AI/agentops/blob/main/LICENSE
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.agentops.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/agentops/terms/agentops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentops-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/agentops/data-license/agentops-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentops-data-license.yml
created: '2026-05-23'
description: AgentOps is an observability, evaluation, and debugging platform for AI agents. Its open-source Python SDK (with TypeScript support for OpenAI Agents) instruments agent runs in two lines of code, capturing LLM calls, tool invocations, costs, latencies, and multi-agent interactions. Sessions are visualized in a hosted dashboard at app.agentops.ai with time-travel debugging, waterfall views, and replay. AgentOps offers native integrations with 400+ LLMs and frameworks including CrewAI, AutoGen / AG2, LangChain, LangGraph, LlamaIndex, OpenAI Agents, Haystack, and Camel AI.
features:
- description: Initialize observability with agentops.init() and automatic framework instrumentation.
  name: Two-Line Instrumentation
- description: Time-travel debugging with full session and event replay in the dashboard.
  name: Session Replay
- description: Token counting and cost tracking across foundation model providers and agents.
  name: LLM Cost Tracking
- description: Visualize interactions between agents in CrewAI, AutoGen, LangGraph, and custom systems.
  name: Multi-Agent Visualization
- description: Time-based waterfall views of all events in a session.
  name: Waterfall Traces
- description: Use the @trace decorator and OTel-aligned spans to instrument custom code paths.
  name: Custom Traces
- description: Self-hosted deployment available on Enterprise plans.
  name: Self-Hosting
- description: Enterprise compliance with SOC 2 and HIPAA available on the Enterprise tier.
  name: SOC 2 / HIPAA
finops:
- has_sources: false
  method: generated
  name: AgentOps Finops
  primary_unit: ''
  service_category: API
  slug: agentops-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agentops.png
integrations:
- description: Native instrumentation for OpenAI Chat Completions and Responses APIs.
  name: OpenAI
- description: First-class support for OpenAI Agents in Python and TypeScript.
  name: OpenAI Agents SDK
- description: Instrumentation for Anthropic Claude models.
  name: Anthropic
- description: Native CrewAI integration with multi-agent visualization.
  name: CrewAI
- description: Native integration with AG2, formerly AutoGen.
  name: AG2 (AutoGen)
- description: Instrumentation for LangChain chains and agents.
  name: LangChain
- description: Trace and visualize LangGraph stateful agents.
  name: LangGraph
- description: Trace LlamaIndex RAG and agent applications.
  name: LlamaIndex
- description: Instrumentation for Haystack pipelines.
  name: Haystack
- description: Native integration with Camel AI multi-agent system.
  name: Camel AI
- description: Instrumentation for Cohere model calls.
  name: Cohere
- description: Capture calls routed through LiteLLM across providers.
  name: LiteLLM
- description: Instrumentation for Mistral models.
  name: Mistral
- description: Instrumentation for Gemini and Vertex AI.
  name: Google Generative AI
- description: Instrumentation for xAI Grok models.
  name: xAI
layout: provider
mcp_servers:
- description: Remote MCP server at docs.agentops.ai over HTTP; 3 tools listed.
  name: AgentOps MCP Server
  slug: agentops
modified: '2026-05-23'
name: AgentOps
nav: Providers
network: true
overview: 'AgentOps is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Observability, Evaluation, Tracing, and Python SDK.


  AgentOps'' developer surface includes documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: AgentOps Plans Pricing
  plan_count: 1
  slug: agentops-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: AgentOps Rate Limits
  slug: agentops-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: base
      contribution: 4.58
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.67
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 71.7
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 21.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentops/agentops-2026-06-20T170038.png
security:
- kind: domain-security
  name: AgentOps Domain Security
  slug: agentops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentops
tags:
- AI Agents
- Observability
- Evaluation
- Tracing
- Python SDK
- Open Source
- Agent Frameworks
use_cases:
- description: Inspect multi-step agent runs, tool calls, and intermediate reasoning to find failures.
  name: Agent Debugging
- description: Track token usage and cost per agent, framework, and provider.
  name: Cost Monitoring
- description: Evaluate agent performance across sessions and compare versions.
  name: Agent Evaluation
- description: Monitor production agents with dashboards, alerts, and exports.
  name: Production Observability
- description: Visualize and debug coordination between agents in multi-agent frameworks.
  name: Multi-Agent Systems
website: https://www.agentops.ai/
---
