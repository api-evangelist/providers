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
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_server: false
    mcp_tool_quality: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: vLLM Agentic Access
  operation_count: 12
  slug: vllm-agentic-access
  summary_line: 12 operations · 12 acting
api_count: 1
apis:
- description: OpenAI-compatible REST API exposed by `vllm serve`. Endpoints include /v1/chat/completions, /v1/completions, /v1/embeddings, /v1/score, /v1/audio/transcriptions, /v1/audio/translations, /v1/realtime (
  name: vLLM OpenAI-Compatible Server
  slug: openai-compatible
- baseURL: http://localhost:8000/v1
  baseurl_source: declared
  description: OpenAI-compatible audio endpoints
  name: vLLM Audio API
  slug: vllm-audio-api
- baseURL: http://localhost:8000/v1
  baseurl_source: declared
  description: OpenAI-compatible text completions
  name: vLLM Completions API
  slug: vllm-completions-api
- baseURL: http://localhost:8000/v1
  baseurl_source: declared
  description: OpenAI-compatible embeddings
  name: vLLM Embeddings API
  slug: vllm-embeddings-api
- baseURL: http://localhost:8000/v1
  baseurl_source: declared
  description: vLLM-specific scoring and reranking endpoints
  name: vLLM Scoring API
  slug: vllm-scoring-api
- baseURL: http://localhost:8000/v1
  baseurl_source: declared
  description: vLLM-specific tokenize/detokenize utilities
  name: vLLM Tokenize API
  slug: vllm-tokenize-api
- baseURL: http://localhost:8000/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions
  name: vLLM Chat Completions API
  slug: vllm-chat-completions-api
artifact_total: 21
collections:
- collection_type: open
  name: vLLM OpenAI-Compatible Server Audio API
  slug: open-vllm-audio-api
- collection_type: open
  name: vLLM OpenAI-Compatible Server Audio Chat API
  slug: open-vllm-chat-api
- collection_type: open
  name: vLLM OpenAI-Compatible Server Audio Completions API
  slug: open-vllm-completions-api
- collection_type: open
  name: vLLM OpenAI-Compatible Server Audio Embeddings API
  slug: open-vllm-embeddings-api
- collection_type: open
  name: vLLM OpenAI-Compatible Server Audio Scoring API
  slug: open-vllm-scoring-api
- collection_type: open
  name: vLLM OpenAI-Compatible Server Audio Tokenize API
  slug: open-vllm-tokenize-api
- collection_type: open
  name: vLLM OpenAI-Compatible Server
  slug: open-vllm
common:
- group: other
  href: https://artifacts.apis.io/vllm/capabilities/vllm-capability-edges.yml
  title: vLLM Business Capability Map
  type: CapabilityMap
  url: capabilities/vllm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vllm/agentic-access/vllm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vllm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vllm/security/vllm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vllm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vllm/authentication/vllm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vllm-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vllm-project
- group: company
  title: ''
  type: Website
  url: https://docs.vllm.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.vllm.ai/
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/vllm-project/vllm
- group: commercial
  href: https://artifacts.apis.io/vllm/plans/vllm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vllm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vllm/rate-limits/vllm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vllm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vllm/finops/vllm-finops.yml
  title: ''
  type: FinOps
  url: finops/vllm-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://vllm.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://vllm.ai/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/vllm-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/agentic-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/afd-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/vllm-omni
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/semantic-router
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/llm-compressor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/vllm-ascend
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/guidellm
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/recipes
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/speculators
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/router
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/vime
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/vllm-gr
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/ci-infra
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/vllm-sail
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vllm-project/vmon
created: '2026-05-08'
description: vLLM is a high-throughput, memory-efficient open-source inference and serving engine for LLMs. It provides an OpenAI-compatible REST server (vllm serve) plus a Python API. vLLM is Apache 2.0 and run on your own GPU infrastructure; there is no hosted vLLM SaaS from the project itself.
finops:
- has_sources: true
  method: generated
  name: vLLM Finops
  primary_unit: ''
  service_category: LLM Inference
  slug: vllm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vllm.png
layout: provider
modified: '2026-05-08'
name: vLLM
nav: Providers
network: true
overview: 'vLLM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Audio API, Completions API, Embeddings API, and 4 more. Tagged areas include LLM, Inference, Open Source, GPU, and OpenAI-Compatible.


  The vLLM catalog on APIs.io includes 1 Spectral governance ruleset.


  vLLM''s developer surface includes authentication, engineering blog, and 27 more developer resources.'
plans:
- name: vLLM Plans Pricing
  plan_count: 1
  slug: vllm-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: vLLM Rate Limits
  slug: vllm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: vLLM API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: vllm-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 38.8
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vllm/vllm-2026-06-20T201117.png
security:
- kind: authentication
  name: vLLM Authentication
  slug: vllm-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: vLLM Domain Security
  slug: vllm-domain-security
  summary_line: TLSv1.3
slug: vllm
tags:
- LLM
- Inference
- Open Source
- GPU
- OpenAI-Compatible
- Self-Hosted
website: https://docs.vllm.ai/
---
