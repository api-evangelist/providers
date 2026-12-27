---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Arize AI Agentic Access
  operation_count: 1
  slug: arize-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Arize AX is the commercial AI engineering platform covering tracing, evaluation, experiments, prompt management, annotations, and dashboards for LLM applications and agents. Built on OpenInference and
  name: Arize AX
  slug: arize-ax
- description: Phoenix is Arize's open-source LLM observability platform offering local tracing, evaluation, experiments, and prompt iteration. Distributed as a Python package with a local UI, deployable in notebook
  name: Phoenix
  slug: phoenix
- description: OpenInference is Arize's open-source set of OpenTelemetry conventions and instrumentation libraries for LLM applications, agents, RAG pipelines, and frameworks. Provides Python and TypeScript instrume
  name: OpenInference
  slug: openinference
- description: Alyx is Arize's AI engineering agent that helps developers debug traces, create evaluators, build dashboards, and compare experiments inside the Arize AX platform.
  name: Alyx
  slug: alyx
- baseURL: https://otlp.arize.com
  baseurl_source: spec
  description: OTLP trace ingestion
  name: Arize AI Traces API
  phrasing_intents:
  - id: exportTraces
    intent: Ingest OpenTelemetry traces over OTLP/HTTP
    question: How do I send OpenTelemetry traces to Arize AX over OTLP/HTTP?
  phrasing_ops: 1
  slug: arize-ai-traces-api
artifact_total: 39
collections:
- collection_type: open
  name: Arize AX OTLP Ingestion Traces API
  slug: open-arize-ai-traces-api
- collection_type: open
  name: Arize AX OTLP Ingestion API
  slug: open-arize-ai
common:
- group: commercial
  href: https://artifacts.apis.io/arize-ai/plans/arize-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arize-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arize-ai/rate-limits/arize-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arize-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arize-ai/finops/arize-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/arize-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/arize-ai/capabilities/arize-ai-capability-edges.yml
  title: Arize AI Business Capability Map
  type: CapabilityMap
  url: capabilities/arize-ai-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Arize-ai/phoenix/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Arize-ai/phoenix/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Arize-ai/phoenix/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Arize-ai/phoenix/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Arize-ai/phoenix/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/arize-ai/agentic-access/arize-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arize-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arize-ai/security/arize-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arize-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arize-ai/authentication/arize-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arize-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://arize.com/
- group: docs
  title: ''
  type: Documentation
  url: https://arize.com/docs/ax
- group: docs
  title: ''
  type: PhoenixDocumentation
  url: https://docs.arize.com/phoenix
- group: company
  title: ''
  type: Blog
  url: https://arize.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://arize.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.arize.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Arize-ai
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Arize-ai/phoenix
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Arize-ai/openinference
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arizeai/
- group: operate
  title: ''
  type: Community
  url: https://arize-ai.slack.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://arize.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arize-ai/arize-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arize-ai/ax-self-hosted-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arize-ai/phoenix
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arize-ai/openinference
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arize-ai/arize-claude-code-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arize-ai/claude-code-otlp-collector
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arize-ai/coding-harness-tracing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arize-ai/context-graphs
created: '2026-05-23'
description: Arize AI is an AI engineering and observability platform for LLM applications, agents, and traditional ML systems. The commercial Arize AX platform (with Generative and ML & CV variants) provides tracing, evaluation, experiments, prompt management, and the Alyx AI engineering agent, built on the OpenInference OpenTelemetry conventions. Phoenix is the open-source counterpart used by tens of thousands of developers for local tracing, evaluation, and prompt iteration. Arize is vendor- and framework-agnostic with 30+ instrumentation providers and an OTLP-native ingestion path.
features:
- description: Capture spans for LLM calls, retrieval steps, tool invocations, and agent loops via OpenInference OTel.
  name: LLM Tracing
- description: Run built-in and custom evaluators on production traces, experiments, and datasets.
  name: LLM Evaluation
- description: Compare prompt and model variants over curated datasets with structured logging.
  name: Experiments
- description: Playground, hub, builder, and versioning for prompts used across applications.
  name: Prompt Management
- description: Capture human feedback on traces and outputs for evaluator development and dataset curation.
  name: Annotations
- description: AI assistant for debugging, evaluator authoring, dashboarding, and experiment comparison.
  name: Alyx AI Engineer
- description: Drift, data quality, and performance monitoring for traditional ML and computer vision models.
  name: ML Monitoring
- description: Open-source local tracing and evaluation tool runnable in notebooks or self-hosted.
  name: Phoenix OSS
finops:
- has_sources: false
  method: generated
  name: Arize AI Finops
  primary_unit: ''
  service_category: API
  slug: arize-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arize-ai.png
integrations:
- description: OpenInference instrumentation for OpenAI Chat Completions, Assistants, and Responses APIs.
  name: OpenAI
- description: Instrumentation for Anthropic Claude models.
  name: Anthropic
- description: Instrumentation and evaluators for LangChain chains and agents.
  name: LangChain
- description: Trace and evaluate LangGraph stateful agents.
  name: LangGraph
- description: Instrumentation for LlamaIndex RAG pipelines.
  name: LlamaIndex
- description: Trace CrewAI multi-agent crews.
  name: CrewAI
- description: Trace and evaluate DSPy programs.
  name: DSPy
- description: Instrumentation for Vercel AI SDK applications.
  name: Vercel AI SDK
- description: OTLP-native ingestion compatible with any OTel collector or backend.
  name: OpenTelemetry
- description: Instrumentation for AWS Bedrock model invocations.
  name: Bedrock
- description: Instrumentation for Google Vertex AI and Gemini.
  name: Vertex AI
layout: provider
mcp_servers:
- description: Remote MCP server at api.arize.com over HTTP.
  name: Arize AI MCP Server
  slug: arize-ai
modified: '2026-05-23'
name: Arize AI
nav: Providers
network: true
overview: 'Arize AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Traces API, and 4 more. Tagged areas include LLM Observability, ML Monitoring, Open Source, OpenTelemetry, and Phoenix.


  The Arize AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Arize AI''s developer surface includes authentication, documentation, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Arize AI Plans Pricing
  plan_count: 1
  slug: arize-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Arize AI Rate Limits
  slug: arize-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Arize AI API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: arize-ai-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 60.0
    developer_ergonomics: 41.2
    discoverability: 66.7
    operational_transparency: 33.3
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arize-ai/arize-ai-2026-06-20T172430.png
security:
- kind: authentication
  name: Arize AI Authentication
  slug: arize-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Arize AI Domain Security
  slug: arize-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arize-ai
tags:
- LLM Observability
- ML Monitoring
- Open Source
- OpenTelemetry
- Phoenix
- Tracing
- Evaluation
use_cases:
- description: Monitor production LLM applications with traces, evaluators, and alerting.
  name: LLM Application Observability
- description: Inspect multi-step agent runs across tool calls and intermediate reasoning.
  name: Agent Debugging
- description: Evaluate retrieval and generation quality over time in RAG systems.
  name: RAG Quality Monitoring
- description: Detect drift and degradation in classical ML and CV models.
  name: ML Monitoring
- description: Iterate on prompts and evals locally with Phoenix before shipping to Arize AX.
  name: Local Development
website: https://arize.com/
---
