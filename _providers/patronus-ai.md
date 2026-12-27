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
  band: human-only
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: The Patronus Evaluation API scores LLM outputs against built-in and custom evaluators covering hallucination, answer relevance, context utilization, safety, and PII. Evaluators can be invoked synchron
  name: Patronus Evaluation API
  slug: patronus-evaluation-api
- description: The Patronus Python SDK provides decorators and clients for instrumenting LLM applications, running evaluators inline, recording traces, and pushing experiments to the Patronus platform.
  name: Patronus Python SDK
  slug: patronus-python-sdk
- description: The Patronus TypeScript SDK brings the same evaluation, tracing, and experiment workflows to Node.js and browser environments used by JavaScript-first AI applications.
  name: Patronus TypeScript SDK
  slug: patronus-typescript-sdk
- description: 'Lynx is Patronus''s open-weights hallucination detection model published on Hugging Face. It is positioned as state-of-the-art on hallucination benchmarks and is available both as downloadable weights '
  name: Lynx
  slug: lynx
- description: Glider is Patronus's small judge model for evaluating reasoning chains and rubric-based scoring with low latency and cost relative to large frontier judges.
  name: Glider
  slug: glider
- description: Percival is Patronus's agent debugging product that ingests agent traces and surfaces failure modes, tool misuse, and reasoning errors across multi-step runs.
  name: Percival
  slug: percival
- description: FinanceBench is an open benchmark of 10,000 financial question-answer pairs grounded in public filings, used to evaluate LLM performance on financial document understanding.
  name: FinanceBench
  slug: financebench
artifact_total: 30
common:
- group: auth
  href: https://artifacts.apis.io/patronus-ai/security/patronus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patronus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.patronus.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.patronus.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.patronus.ai/reference
- group: company
  title: ''
  type: Blog
  url: https://www.patronus.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.patronus.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.patronus.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/patronus-ai
- group: other
  title: ''
  type: Research
  url: https://www.patronus.ai/research
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@patronus.ai
- group: auth
  title: ''
  type: Security
  url: mailto:security@patronus.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/patronus-ai-inc
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.patronus.ai/
- group: commercial
  href: https://artifacts.apis.io/patronus-ai/plans/patronus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patronus-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/patronus-ai/rate-limits/patronus-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/patronus-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/patronus-ai/finops/patronus-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/patronus-ai-finops.yml
created: '2026-05-23'
description: Patronus AI is a research lab developing training data and simulated environments for frontier AI. Its work spans reinforcement learning environments and digital world models for agents operating in software.
features:
- description: Hosted API for running built-in and custom evaluators on LLM inputs and outputs.
  name: Evaluation API
- description: State-of-the-art open-weights hallucination judge available as a hosted evaluator.
  name: Lynx Hallucination Detection
- description: Small reasoning-focused judge for rubric-based evaluation at production latency.
  name: Glider Judge
- description: Agent trace analysis surfacing failure modes, tool misuse, and reasoning errors.
  name: Percival Agent Debugger
- description: Compare prompts, models, and configurations across datasets with side-by-side outputs.
  name: Experimentation
- description: Real-time alerts, tracing, and dashboards for live LLM applications.
  name: Production Monitoring
- description: Synthetic dataset creation including red-teaming sets for RAG and agent systems.
  name: Dataset Generation
- description: Workflows for human-in-the-loop labeling and reviewer agreement tracking.
  name: Human Annotation
finops:
- has_sources: false
  method: generated
  name: Patronus AI Finops
  primary_unit: ''
  service_category: API
  slug: patronus-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/patronus-ai.png
integrations:
- description: Score outputs from OpenAI models inside Patronus experiments and monitoring.
  name: OpenAI
- description: Evaluate Anthropic Claude outputs using Patronus judges.
  name: Anthropic
- description: SDK integrations for LangChain chains and agents.
  name: LangChain
- description: Evaluate LlamaIndex RAG pipelines with Patronus evaluators.
  name: LlamaIndex
- description: Ingest OTel-compatible LLM traces for evaluation and monitoring.
  name: OpenTelemetry
- description: Lynx and Glider weights are distributed via Hugging Face for self-hosting.
  name: Hugging Face
layout: provider
modified: '2026-08-08'
name: Patronus AI
nav: Providers
network: true
overview: 'Patronus AI is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include LLM Evaluation, Guardrails, Judges, Hallucination Detection, and AI Research.


  Patronus AI''s developer surface includes documentation, API reference, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Patronus AI Plans Pricing
  plan_count: 1
  slug: patronus-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Patronus AI Rate Limits
  slug: patronus-ai-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/patronus-ai/patronus-ai-2026-06-20T191445.png
security:
- kind: domain-security
  name: Patronus AI Domain Security
  slug: patronus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: patronus-ai
tags:
- LLM Evaluation
- Guardrails
- Judges
- Hallucination Detection
- AI Research
- Benchmarks
use_cases:
- description: Score retrieval and generation quality in RAG applications across faithfulness, relevance, and context.
  name: RAG Evaluation
- description: Trace and diagnose failures in multi-step agentic systems using Percival.
  name: Agent Debugging
- description: Benchmark candidate models against domain-specific datasets such as FinanceBench.
  name: Model Benchmarking
- description: Apply Patronus judges as runtime guardrails on LLM responses.
  name: Guardrails
- description: Detect quality regressions across prompt, model, and configuration changes.
  name: Regression Testing
website: https://www.patronus.ai/
---
