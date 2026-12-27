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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: DeepEval is an open-source Python framework for evaluating LLM applications as unit tests. It ships with research-backed metrics including GEval, AnswerRelevancyMetric, FaithfulnessMetric, TaskComplet
  name: DeepEval
  slug: deepeval
- description: Confident AI is the hosted platform that complements DeepEval with observability, centralized reporting, regression testing, prompt versioning, dataset management, trace ingestion, and shared annotati
  name: Confident AI Platform
  slug: confident-ai-platform
- description: DeepTeam is Confident AI's open-source red teaming framework for stress-testing LLM applications against adversarial attacks including prompt injection, jailbreaks, PII leakage, bias, and policy viola
  name: DeepTeam
  slug: deepteam
artifact_total: 34
common:
- group: commercial
  href: https://artifacts.apis.io/confident-ai/plans/confident-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/confident-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/confident-ai/rate-limits/confident-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/confident-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/confident-ai/finops/confident-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/confident-ai-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/confident-ai/deepeval/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/confident-ai/deepeval/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/confident-ai/deepeval/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/confident-ai/deepeval/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/confident-ai/security/confident-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confident-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.confident-ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.confident-ai.com/
- group: docs
  title: ''
  type: DeepEvalDocumentation
  url: https://deepeval.com/docs/
- group: docs
  title: ''
  type: DeepTeamDocumentation
  url: https://www.trydeepteam.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.confident-ai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.confident-ai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.confident-ai.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/confident-ai
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/confident-ai/deepeval
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/confident-ai/deepteam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/confident-ai/
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/3SEyvpgu2f
- group: auth
  title: ''
  type: Compliance
  url: https://www.confident-ai.com/security
- group: other
  href: https://artifacts.apis.io/confident-ai/compliance/confident-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/confident-ai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/confident-ai/eval-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/confident-ai/confident-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.confident-ai.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://confident-ai.com/.well-known/agent-skills/index.json
created: '2026-05-23'
description: Confident AI is the company behind DeepEval, the widely adopted open-source LLM evaluation framework, and the Confident AI cloud platform that layers observability, dataset management, regression testing, and red teaming on top of the local framework. DeepEval treats LLM evaluation as unit testing with research-backed metrics such as GEval, AnswerRelevancy, and Faithfulness, while DeepTeam provides an open-source red teaming framework. The hosted platform is SOC 2 Type II, HIPAA, and GDPR compliant with self-hosting available for regulated customers.
features:
- description: Open-source Python framework for evaluating LLM apps as unit tests with research-backed metrics.
  name: DeepEval Framework
- description: LLM-as-a-judge metric for custom evaluation criteria configurable by natural language rubric.
  name: GEval Metric
- description: Component-level tracing of LLM calls, retrieval steps, and tool usage for agents.
  name: LLM Tracing
- description: Hosted dashboards for traces, latencies, costs, and metric scores across production runs.
  name: Observability
- description: Detect quality regressions against historical baselines as part of CI.
  name: Regression Testing
- description: Centralized prompt registry with version history and rollout.
  name: Prompt Versioning
- description: Manage evaluation datasets, synthetic data generation, and human annotations.
  name: Dataset Management
- description: DeepTeam framework for adversarial testing against LLM applications.
  name: Red Teaming
- description: Self-hosted deployment available for regulated customers.
  name: Self-Hosting
- description: SOC 2 Type II, HIPAA, and GDPR compliant cloud platform.
  name: Compliance
finops:
- has_sources: false
  method: generated
  name: Confident AI Finops
  primary_unit: ''
  service_category: API
  slug: confident-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/confident-ai.png
integrations:
- description: Evaluate OpenAI Chat Completions and Assistants outputs.
  name: OpenAI
- description: Evaluate Anthropic Claude outputs.
  name: Anthropic
- description: Native integration for evaluating LangChain chains and agents.
  name: LangChain
- description: Trace and evaluate LangGraph stateful agents.
  name: LangGraph
- description: Evaluate LlamaIndex RAG pipelines.
  name: LlamaIndex
- description: Trace and evaluate CrewAI multi-agent crews.
  name: CrewAI
- description: Integrate evaluators with Pydantic AI agents.
  name: Pydantic AI
- description: Ingest OTel traces for evaluation and observability.
  name: OpenTelemetry
- description: Use local Ollama models as evaluators or as systems under test.
  name: Ollama
- description: Evaluate Azure-hosted OpenAI deployments.
  name: Azure OpenAI
- description: Evaluate Google Gemini model outputs.
  name: Gemini
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.confident-ai.com over HTTP.
  name: Confident AI MCP Server
  slug: confident-ai
modified: '2026-05-23'
name: Confident AI
nav: Providers
network: true
overview: 'Confident AI is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include LLM Evaluation, Open Source, Observability, Red Teaming, and Guardrails.


  Confident AI''s developer surface includes documentation, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Confident AI Plans Pricing
  plan_count: 1
  slug: confident-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Confident AI Rate Limits
  slug: confident-ai-rate-limits
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: base
      contribution: 4.19
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 23.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 71.7
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 25.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/confident-ai/confident-ai-2026-06-20T174857.png
security:
- kind: domain-security
  name: Confident AI Domain Security
  slug: confident-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: confident-ai
tags:
- LLM Evaluation
- Open Source
- Observability
- Red Teaming
- Guardrails
- Python
- TypeScript
use_cases:
- description: Treat LLM evaluations as pytest-style unit tests inside developer workflows and CI.
  name: Unit Testing LLM Apps
- description: Score retrieval, faithfulness, and answer quality in RAG pipelines.
  name: RAG Evaluation
- description: Trace and evaluate multi-step agents with component-level metrics.
  name: Agent Evaluation
- description: Stream production traces to Confident AI for monitoring and alerting.
  name: Production Observability
- description: Run adversarial test suites with DeepTeam to find security and safety failures.
  name: Red Teaming
website: https://www.confident-ai.com/
---
