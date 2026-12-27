---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: FlexAI Agentic Access
  operation_count: 11
  slug: flexai-agentic-access
  summary_line: 11 operations · 7 acting
api_count: 1
apis:
- baseURL: https://tokens.flex.ai/v1
  baseurl_source: declared
  description: Legacy text completions
  name: FlexAI Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Get a legacy text completion
    question: Can I still use the older /v1/completions endpoint for text completions?
  phrasing_ops: 1
  slug: flexai-completions-api
- baseURL: https://tokens.flex.ai/v1
  baseurl_source: declared
  description: Vector embeddings
  name: FlexAI Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Create embeddings for text
    question: How do I turn a search phrase into a vector for semantic similarity?
  phrasing_ops: 1
  slug: flexai-embeddings-api
- baseURL: https://tokens.flex.ai/v1
  baseurl_source: declared
  description: Model catalog
  name: FlexAI Models API
  phrasing_intents:
  - id: listModels
    intent: List every model available to my account
    question: Which chat, code, reasoning, vision and embedding models can I call right now?
  - id: retrieveModel
    intent: Look up one model's details
    question: How do I find out the context length of a single model?
  - id: listPricing
    intent: List per-model pricing
    question: What is the current price per token for each model?
  phrasing_ops: 3
  slug: flexai-models-api
- baseURL: https://api.flex.ai
  baseurl_source: declared
  description: Programmatic spend and quota for the calling key.
  name: FlexAI Usage API
  phrasing_intents:
  - id: getUsage
    intent: See my per-key spend and token usage
    question: How much have I spent on FlexAI inference this month?
  - id: getUsageRequest
    intent: Get the cost of one inference request
    question: How much did a single inference call cost me?
  - id: getKey
    intent: Check my key's limits and remaining budget
    question: Am I rate-limited or out of credits?
  phrasing_ops: 3
  slug: flexai-usage-api
- baseURL: https://api.flex.ai
  baseurl_source: declared
  description: Chat completions (streaming, tool use, vision).
  name: FlexAI Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a model to reply to a chat conversation?
  phrasing_ops: 1
  slug: flexai-chat-completions-api
artifact_total: 28
collections:
- collection_type: postman
  name: FlexAI Token Factory Audio API
  slug: postman-flexai-audio-api
- collection_type: postman
  name: FlexAI Token Factory Audio Chat API
  slug: postman-flexai-chat-api
- collection_type: postman
  name: FlexAI Token Factory Audio Completions API
  slug: postman-flexai-completions-api
- collection_type: postman
  name: FlexAI Token Factory Audio Embeddings API
  slug: postman-flexai-embeddings-api
- collection_type: postman
  name: FlexAI Token Factory Audio Images API
  slug: postman-flexai-images-api
- collection_type: postman
  name: FlexAI Token Factory Audio Models API
  slug: postman-flexai-models-api
- collection_type: postman
  name: FlexAI Token Factory Audio Video API
  slug: postman-flexai-video-api
- collection_type: open
  name: FlexAI Token Factory Audio API
  slug: open-flexai-audio-api
- collection_type: open
  name: FlexAI Token Factory Audio Chat API
  slug: open-flexai-chat-api
- collection_type: open
  name: FlexAI Token Factory Audio Completions API
  slug: open-flexai-completions-api
- collection_type: open
  name: FlexAI Token Factory Audio Embeddings API
  slug: open-flexai-embeddings-api
- collection_type: open
  name: FlexAI Token Factory Audio Images API
  slug: open-flexai-images-api
- collection_type: open
  name: FlexAI Token Factory Audio Models API
  slug: open-flexai-models-api
- collection_type: open
  name: FlexAI Token Factory Audio Video API
  slug: open-flexai-video-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/flexai/overview
- group: auth
  href: https://artifacts.apis.io/flexai/security/flexai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flexai/agentic-access/flexai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flexai-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.flex.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flex.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flex.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flex.ai/inference-api/reference/openai-compatibility
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flex.ai/inference-api/quickstart
- group: company
  title: ''
  type: Blog
  url: https://flex.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://flex.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://tokens.flex.ai/signup
- group: operate
  title: ''
  type: Support
  url: mailto:support@flex.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flex.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flex.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flex.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.flex.ai
- group: agent
  href: https://artifacts.apis.io/flexai/llms/flexai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexai-llms.txt
- group: auth
  href: https://artifacts.apis.io/flexai/authentication/flexai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flexai-authentication.yml
- group: design
  href: https://artifacts.apis.io/flexai/conventions/flexai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flexai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/flexai/rate-limits/flexai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flexai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/flexai/errors/flexai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flexai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flexai/lifecycle/flexai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flexai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flexai/conformance/flexai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexai-conformance.yml
- group: design
  href: https://artifacts.apis.io/flexai/data-model/flexai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flexai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/flexai/mcp/flexai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/flexai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flexai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/flexai/overlays/flexai-token-factory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flexai-token-factory-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/flexai/plans/flexai-plans.yml
  title: ''
  type: Plans
  url: plans/flexai-plans.yml
- group: commercial
  href: https://artifacts.apis.io/flexai/terms/flexai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flexai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flexai/privacy/flexai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flexai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flexai/compliance/flexai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flexai-compliance.yml
- group: other
  href: https://artifacts.apis.io/flexai/eligibility/flexai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flexai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flexai/ai-preferences/flexai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flexai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flexai/data-license/flexai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flexai-data-license.yml
created: '2026-07-17'
description: FlexAI is managed inference for builders — an OpenAI-compatible API (Token Factory) that provides a single API key across open models for text, code, reasoning, vision, embeddings, image, video, and audio, priced by usage per model. Beyond serverless inference the platform offers dedicated GPU endpoints, managed LoRA/QLoRA fine-tuning, distributed training, an Agent SDK (in trial), and a private AI cloud (AI Factory) deployable to VPC, on-prem, or air-gapped environments. Because the inference API is a drop-in OpenAI replacement, teams point the OpenAI SDK at the FlexAI base URL and change only the key. FlexAI is backed by Partech and profiled in the API Evangelist network for its developer surface and agent-native infrastructure.
finops:
- has_sources: true
  method: derived
  name: FlexAI Finops
  primary_unit: gpu-hour
  service_category: ''
  slug: flexai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flexai.png
layout: provider
modified: '2026-07-19'
name: FlexAI
nav: Providers
network: true
overview: 'FlexAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Completions API, Embeddings API, Models API, and 2 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Inference, and LLM.


  The FlexAI catalog on APIs.io includes 1 Spectral governance ruleset.


  FlexAI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: FlexAI Plans
  plan_count: 12
  slug: flexai-plans
random_paper: 33
rate_limits:
- limit_count: 3
  name: FlexAI Rate Limits
  slug: flexai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: FlexAI API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: flexai-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.8
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 67.4
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flexai/flexai-2026-07-25T214748.png
security:
- kind: authentication
  name: FlexAI Authentication
  slug: flexai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FlexAI Domain Security
  slug: flexai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Call an open model with the FlexAI chat completions API
  slug: flexai-chat-completion
  url: https://artifacts.apis.io/flexai/skills/flexai-chat-completion.md
- name: Generate embeddings with FlexAI
  slug: flexai-embeddings
  url: https://artifacts.apis.io/flexai/skills/flexai-embeddings.md
slug: flexai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Inference
- LLM
- OpenAI-Compatible
- GPU Compute
- Embeddings
- Fine-Tuning
- Agents
website: https://www.flex.ai/
---
