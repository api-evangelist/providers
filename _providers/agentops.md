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
  band: agent-ready
  dimensions:
    agent_card: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 4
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
- baseURL: https://api.agentops.ai
  baseurl_source: declared
  description: AgentOps API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: AgentOps API
  slug: agentops-api
artifact_total: 45
common:
- group: design
  href: https://artifacts.apis.io/agentops/rules/agentops-rules.yml
  title: ''
  type: Spectral
  url: rules/agentops-rules.yml
- group: design
  href: https://artifacts.apis.io/agentops/json-ld/agentops-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentops-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentops/vocabulary/agentops-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentops-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentops/data-model/agentops-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentops-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentops/conformance/agentops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentops-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentops/llms/agentops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentops-llms.txt
- group: other
  href: https://artifacts.apis.io/agentops/a2a/agentops-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentops-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentops/mcp/agentops-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentops-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentops/well-known/agentops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentops-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentops/hosts/agentops-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentops-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentops/vendors/agentops-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentops-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentops/packages/agentops-packages.yml
  title: ''
  type: Packages
  url: packages/agentops-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentops.ai/v2/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.agentops.ai`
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
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.agentops.ai/mcp
  - status: 200
    url: https://www.agentops.ai/
  reason: no-machine-readable-spec
  state: unreadable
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
json_schemas:
- name: GetPublicV1ProjectResponse
  property_count: 3
  slug: agentops-get-public-v1-project-response
- name: GetPublicV1SpansSpan456MetricsResponse
  property_count: 11
  slug: agentops-get-public-v1-spans-span456-metrics-response
- name: GetPublicV1SpansSpan456Response
  property_count: 13
  slug: agentops-get-public-v1-spans-span456-response
- name: GetPublicV1TracesTrace123MetricsResponse
  property_count: 14
  slug: agentops-get-public-v1-traces-trace123-metrics-response
- name: GetPublicV1TracesTrace123Response
  property_count: 4
  slug: agentops-get-public-v1-traces-trace123-response
- name: PostPublicV1AuthAccessTokenRequest
  property_count: 1
  slug: agentops-post-public-v1-auth-access-token-request
jsonld:
- class_count: 7
  name: Agentops Context
  property_count: 39
  slug: agentops-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.agentops.ai over HTTP; 3 tools listed.
  name: AgentOps MCP Server
  slug: agentops
modified: '2026-05-23'
name: AgentOps
nav: Providers
network: true
overview: 'AgentOps is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Observability, Evaluation, Tracing, and Python SDK.


  The AgentOps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentOps'' developer surface includes getting-started guide, documentation, engineering blog, and 32 more developer resources.'
plans:
- name: AgentOps Plans Pricing
  plan_count: 1
  slug: agentops-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: AgentOps Rate Limits
  slug: agentops-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: AgentOps API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: agentops-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 3.18
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 33.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.3
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 71.7
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 21.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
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
