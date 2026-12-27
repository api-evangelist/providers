---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 21.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/deepeval/security/deepeval-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepeval-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.confident-ai.com
- group: start
  title: ''
  type: Portal
  url: https://deepeval.com
- group: docs
  title: ''
  type: Documentation
  url: https://deepeval.com/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://deepeval.com/docs/getting-started
- group: other
  title: ''
  type: Repository
  url: https://github.com/confident-ai/deepeval
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/confident-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/confident-ai/deepeval
- group: build
  title: ''
  type: Package
  url: https://pypi.org/project/deepeval/
- group: commercial
  title: ''
  type: License
  url: https://github.com/confident-ai/deepeval/blob/main/LICENSE.md
- group: operate
  title: ''
  type: Issues
  url: https://github.com/confident-ai/deepeval/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/confident-ai/deepeval/releases
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/confident-ai/deepeval/releases
- group: other
  title: ''
  type: Contributing
  url: https://github.com/confident-ai/deepeval/blob/main/CONTRIBUTING.md
- group: company
  title: ''
  type: Blog
  url: https://www.confident-ai.com/blog
- group: operate
  title: ''
  type: Forums
  url: https://discord.com/invite/3SEyvpgu2f
- group: commercial
  title: ''
  type: Pricing
  url: https://www.confident-ai.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.confident-ai.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.confident-ai.com/auth/login
- group: other
  title: ''
  type: Application
  url: https://app.confident-ai.com
- group: company
  title: ''
  type: Careers
  url: https://www.confident-ai.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.confident-ai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.confident-ai.com/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/confident_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/confident-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@confident-ai
- group: build
  title: deepeval (Python)
  type: SDKs
  url: https://github.com/confident-ai/deepeval
- group: build
  title: deepeval CLI
  type: CLI
  url: https://deepeval.com/docs/getting-started
- group: build
  title: DeepTeam — LLM red teaming framework
  type: Tools
  url: https://github.com/confident-ai/deepteam
- group: build
  title: Confident MCP Server
  type: Tools
  url: https://github.com/confident-ai/confident-mcp-server
- group: other
  title: Confident AI — LLM Evaluation
  type: Product
  url: https://www.confident-ai.com/products/llm-evaluation
- group: other
  title: Confident AI — LLM Observability
  type: Product
  url: https://www.confident-ai.com/products/llm-observability
- group: other
  title: Confident AI — AI Red Teaming
  type: Product
  url: https://www.confident-ai.com/products/ai-red-teaming
- group: docs
  title: DeepTeam Documentation
  type: Documentation
  url: https://trydeepteam.com
- group: build
  title: Confident AI blog examples
  type: CodeExamples
  url: https://github.com/confident-ai/blog-examples
- group: build
  title: ''
  type: Integrations
  url: https://deepeval.com/integrations/models/openai
- group: commercial
  href: https://artifacts.apis.io/deepeval/terms/deepeval-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deepeval-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deepeval/eligibility/deepeval-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deepeval-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deepeval/ai-preferences/deepeval-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deepeval-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deepeval/data-license/deepeval-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deepeval-data-license.yml
created: '2026-05-25'
description: DeepEval is an open-source LLM evaluation framework — built and maintained by Confident AI — for testing and benchmarking large language model applications. It is structured like Pytest but specialized for LLM systems, providing 40+ research-backed metrics (G-Eval, DAG, RAG metrics, agent metrics, multi-turn conversation metrics, multimodal metrics, MCP metrics, hallucination, bias, toxicity, summarization, JSON correctness) that run locally against any LLM provider (OpenAI, Anthropic, Gemini, Bedrock, Vertex AI, Ollama, OpenRouter, vLLM, LM Studio, LiteLLM, Azure OpenAI, DeepSeek, Grok, Moonshot, Portkey). DeepEval supports end-to-end and component-level evaluation via the `@observe()` decorator, synthetic dataset generation, multi-turn conversation simulation, CI/CD integration, automatic prompt optimization, and one-line LLM benchmarking (MMLU, HellaSwag, DROP, BIG-Bench Hard, TruthfulQA, HumanEval, GSM8K). DeepEval ships as the `deepeval` Python package on PyPI together
  with a `deepeval` command-line tool. The framework integrates natively with pytest, LangChain, LangGraph, LlamaIndex, OpenAI Agents, CrewAI, Pydantic AI, AWS AgentCore, Google ADK, and Strands. DeepEval is open source under Apache 2.0 and is the engine that powers Confident AI's commercial LLM evaluation, observability, and red-teaming platform; `deepeval login` connects local test runs to the Confident AI cloud for shared regression reports, dataset management, production tracing, and prompt versioning. A sibling open-source framework, DeepTeam (`deepteam`), targets adversarial / red-team testing of LLM apps.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deepeval.png
layout: provider
modified: '2026-05-25'
name: DeepEval
nav: Providers
network: true
overview: 'DeepEval is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include LLM Evaluation, LLM Testing, Evaluation Framework, Evaluation Metrics, and LLM Observability.


  DeepEval''s developer surface includes developer portal, documentation, getting-started guide, release notes, changelog, engineering blog, pricing, and 33 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    - against: base
      contribution: 3.67
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 28.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 30.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deepeval/deepeval-2026-06-20T175804.png
security:
- kind: domain-security
  name: DeepEval Domain Security
  slug: deepeval-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: deepeval
tags:
- LLM Evaluation
- LLM Testing
- Evaluation Framework
- Evaluation Metrics
- LLM Observability
- LLM as a Judge
- G-Eval
- RAG Evaluation
- Agent Evaluation
- Hallucination Detection
- Bias Detection
- Toxicity Detection
- Red Teaming
- Benchmarks
- MMLU
- Synthetic Data Generation
- Prompt Optimization
- CI/CD
- Pytest
- Python
- Open Source
- Apache 2.0
- MCP
website: https://www.confident-ai.com
---
