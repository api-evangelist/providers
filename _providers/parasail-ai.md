---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Parasail Agentic Access
  operation_count: 20
  slug: parasail-ai-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 3
apis:
- baseURL: https://api.parasail.io/v1
  baseurl_source: declared
  description: Create, list, retrieve, and cancel batch inference jobs.
  name: Parasail Batch API
  slug: parasail-ai-batch-api
- baseURL: https://api.parasail.io/v1
  baseurl_source: declared
  description: Legacy text completions for prompt-only LLM workloads.
  name: Parasail Completions API
  slug: parasail-ai-completions-api
- baseURL: https://api.parasail.io/api/v1
  baseurl_source: contract
  description: Manage dedicated GPU deployments for custom and reserved-capacity inference.
  name: Parasail Deployments API
  slug: parasail-ai-deployments-api
- baseURL: https://api.parasail.io/v1
  baseurl_source: declared
  description: Vector embeddings for RAG, semantic search, and similarity workloads.
  name: Parasail Embeddings API
  slug: parasail-ai-embeddings-api
- baseURL: https://api.parasail.io/v1
  baseurl_source: declared
  description: Upload and manage input/output JSONL files used by Batch jobs.
  name: Parasail Files API
  slug: parasail-ai-files-api
- baseURL: https://api.parasail.io/v1
  baseurl_source: declared
  description: Discover the models currently exposed on the serverless tier.
  name: Parasail Models API
  slug: parasail-ai-models-api
- baseURL: https://api.parasail.io/v1
  baseurl_source: declared
  description: Chat completions for conversational LLM workloads.
  name: Parasail Chat Completions API
  slug: parasail-ai-chat-completions-api
artifact_total: 48
collections:
- collection_type: open
  name: Parasail Batch API
  slug: open-parasail-ai-batch-api
- collection_type: open
  name: Parasail Batch Chat API
  slug: open-parasail-ai-chat-api
- collection_type: open
  name: Parasail Batch Completions API
  slug: open-parasail-ai-completions-api
- collection_type: open
  name: Parasail Batch Deployments API
  slug: open-parasail-ai-deployments-api
- collection_type: open
  name: Parasail Batch Embeddings API
  slug: open-parasail-ai-embeddings-api
- collection_type: open
  name: Parasail Batch Files API
  slug: open-parasail-ai-files-api
- collection_type: open
  name: Parasail Batch Models API
  slug: open-parasail-ai-models-api
- collection_type: open
  name: Parasail Batch API
  slug: open-parasail-batch-api
- collection_type: open
  name: Parasail Dedicated Deployments API
  slug: open-parasail-dedicated-api
- collection_type: open
  name: Parasail Inference API
  slug: open-parasail-inference-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.parasail.io/
- group: other
  href: https://artifacts.apis.io/parasail-ai/capabilities/parasail-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/parasail-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/parasail-ai/agentic-access/parasail-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parasail-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parasail-ai/security/parasail-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parasail-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parasail-ai/authentication/parasail-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parasail-ai-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://parasail.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parasail.io/parasail-docs/
- group: start
  title: ''
  type: Signup
  url: https://www.saas.parasail.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.saas.parasail.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://parasail.io/blogs
- group: company
  title: ''
  type: AboutUs
  url: https://parasail.io/about-us
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/parasail
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parasail.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parasail.io/legal/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parasail-ai
- group: operate
  title: ''
  type: Forums
  url: https://discord.gg/parasail
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parasail-ai
- group: other
  title: ''
  type: X
  url: https://x.com/parasail_io
- group: build
  title: ''
  type: SDKs
  url: https://github.com/parasail-ai/openai-batch
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/parasail-ai/cookbook
- group: build
  title: ''
  type: Tools
  url: https://github.com/parasail-ai/kvcached
- group: build
  title: ''
  type: Tools
  url: https://github.com/parasail-ai/vllm-public
- group: build
  title: ''
  type: Tools
  url: https://github.com/parasail-ai/curator
- group: build
  title: ''
  type: Tools
  url: https://github.com/parasail-ai/simple-evals
- group: build
  title: ''
  type: Tools
  url: https://github.com/parasail-ai/VLMEvalKit
- group: commercial
  href: https://artifacts.apis.io/parasail-ai/plans/parasail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parasail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parasail-ai/rate-limits/parasail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parasail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parasail-ai/finops/parasail-finops.yml
  title: ''
  type: FinOps
  url: finops/parasail-finops.yml
- group: commercial
  href: https://artifacts.apis.io/parasail-ai/terms/parasail-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parasail-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parasail-ai/privacy/parasail-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parasail-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parasail-ai/eligibility/parasail-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parasail-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/parasail-ai/ai-preferences/parasail-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/parasail-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/parasail-ai/data-license/parasail-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parasail-ai-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Parasail is an AI Supercloud — a pay-per-token GPU inference platform aimed at AI startups and developers. Parasail orchestrates rented GPU capacity across 40+ data centers in 15+ countries to serve open-weight LLMs, vision/multimodal models, embedding models, and TTS/STT models on a serverless, dedicated, or batch basis. The platform exposes OpenAI-compatible /v1 endpoints for chat completions, completions, embeddings, batch, and models, plus a control-plane /api/v1 for managing dedicated GPU deployments of any Hugging Face or custom model. Parasail serves 500B+ tokens per day and is positioned as up to 30x cheaper than legacy cloud providers, with no quotas, no rate-limit penalties, and no long-term contracts. Co-founded by Mike Henry (ex-Mythic) and Tim Harris (ex-Swift Navigation); raised a $32M Series A in April 2026 (Touring Capital and Kindred Ventures) bringing total funding to $42M.
examples:
- key_count: 2
  name: Parasail Chat Completion Example
  slug: parasail-chat-completion-example
- key_count: 2
  name: Parasail Create Batch Example
  slug: parasail-create-batch-example
- key_count: 2
  name: Parasail Create Deployment Example
  slug: parasail-create-deployment-example
- key_count: 2
  name: Parasail Embedding Example
  slug: parasail-embedding-example
features:
- Pay-per-token serverless GPU inference with no quotas or contracts
- OpenAI-compatible /v1/chat/completions, /v1/completions, /v1/embeddings, /v1/models
- Batch API at 50% off serverless (plus 30% off cached tokens) with 24-hour window
- Dedicated and Dedicated Serverless deployments for reserved GPU capacity
- Bring-your-own model from Hugging Face or custom weights
- Day-0 support for frontier open-weight LLMs (DeepSeek, Qwen, Llama, OLMo, Kimi)
- Vision, multimodal, embeddings, and TTS (Resemble, Orpheus) model surfaces
- Global GPU orchestration across 40+ data centers in 15+ countries
- 500B+ tokens served per day
- Sub-500ms latency suitable for voice agents
- Up to 30x cheaper than legacy cloud providers
- Speculative decoding (EAGLE) and KV-cache virtualization for performance
- Free starter credits and usage-tier auto-advancement (5 / 500 / 1000 / 4000 RPM)
- OpenAI Python and TypeScript SDK compatibility via base_url override
- $42M total funding (April 2026 Series A) — Touring Capital, Kindred Ventures, Samsung NEXT
finops:
- has_sources: false
  method: generated
  name: Parasail Finops
  primary_unit: ''
  service_category: ''
  slug: parasail-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parasail-ai.png
json_schemas:
- name: Parasail Batch
  property_count: 12
  slug: parasail-batch
- name: Parasail Chat Completion
  property_count: 6
  slug: parasail-chat-completion
- name: Parasail Dedicated Deployment
  property_count: 10
  slug: parasail-deployment
jsonld:
- class_count: 7
  name: Parasail Context
  property_count: 12
  slug: parasail-context
layout: provider
modified: '2026-05-25'
name: Parasail
nav: Providers
network: true
overview: 'Parasail publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Batch API, Completions API, Deployments API, and 4 more. Tagged areas include Artificial Intelligence, GPU, Inference, LLM, and Open Source Models.


  The Parasail catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Parasail''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, engineering blog, code examples, and 26 more developer resources.'
plans:
- name: Parasail Plans Pricing
  plan_count: 7
  slug: parasail-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Parasail Rate Limits
  slug: parasail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Parasail — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: parasail-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Parasail — parasail rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 2
  slug: parasail-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.12
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.5
    catalog_earned_first_party: 0.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 13.6
    contract_quality: 77.1
    developer_ergonomics: 45.2
    discoverability: 71.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parasail-ai/parasail-ai-2026-06-20T191400.png
security:
- kind: authentication
  name: Parasail Authentication
  slug: parasail-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Parasail Domain Security
  slug: parasail-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parasail-ai
tags:
- Artificial Intelligence
- GPU
- Inference
- LLM
- Open Source Models
- Hugging Face
- Batch
- Embeddings
- Tokenmaxxing
- Supercloud
website: https://www.parasail.io/
---
