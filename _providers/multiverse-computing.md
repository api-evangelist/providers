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
    agentic_access: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.compactif.ai
  baseurl_source: declared
  description: The audio API from Multiverse Computing — 1 operation(s) for audio.
  name: Multiverse Computing Audio API
  phrasing_intents:
  - id: create_transcription_v1_audio_transcriptions_post
    intent: Transcribe an audio file to text
    question: How do I turn a voice recording into text?
  phrasing_ops: 1
  slug: multiverse-computing-audio-api
- baseURL: https://api.compactif.ai
  baseurl_source: declared
  description: The batches API from Multiverse Computing — 3 operation(s) for batches.
  name: Multiverse Computing Batches API
  phrasing_intents:
  - id: create_batch_v1_batches_post
    intent: Submit a batch for async inference
    question: How do I send a large prompt file to the model for async processing?
  - id: get_batches_v1_batches_get
    intent: List batch inference jobs
    question: Which batch jobs have I submitted for async inference?
  - id: get_batch_v1_batches__batch_id__get
    intent: Check a batch job's status
    question: Has my batch job finished yet?
  - id: cancel_batch_v1_batches__batch_id__cancel_post
    intent: Cancel a batch job
    question: Can I stop a batch job that is still running?
  phrasing_ops: 4
  slug: multiverse-computing-batches-api
- baseURL: https://api.compactif.ai
  baseurl_source: declared
  description: The completions API from Multiverse Computing — 2 operation(s) for completions.
  name: Multiverse Computing Completions API
  phrasing_intents:
  - id: chat_completions_v1_chat_completions_post
    intent: Chat with a model over a conversation history
    question: How do I send a chat history to a model and get a reply?
  - id: complete_prompt_v1_completions_post
    intent: Complete a prompt with a model
    question: How do I get a model to finish a prompt I give it?
  phrasing_ops: 2
  slug: multiverse-computing-completions-api
- baseURL: https://api.compactif.ai
  baseurl_source: declared
  description: The files API from Multiverse Computing — 2 operation(s) for files.
  name: Multiverse Computing Files API
  phrasing_intents:
  - id: get_file_content_v1_files__file_id__content_get
    intent: Download a file's raw content
    question: How do I get the raw bytes of a file I uploaded?
  - id: post_files_v1_files_post
    intent: Upload a file
    question: How do I upload a file to the file store?
  phrasing_ops: 2
  slug: multiverse-computing-files-api
- baseURL: https://api.compactif.ai
  baseurl_source: declared
  description: The Model info API from Multiverse Computing — 2 operation(s) for model info.
  name: Multiverse Computing Model info API
  phrasing_intents:
  - id: get_model_info_v1_models__model__get
    intent: Get information about a model
    question: What does a particular model's information include?
  - id: get_model_info_list_v1_models_get
    intent: List available models
    question: Which models are available to call?
  phrasing_ops: 2
  slug: multiverse-computing-model-info-api
- baseURL: https://api.compactif.ai
  baseurl_source: declared
  description: The responses API from Multiverse Computing — 2 operation(s) for responses.
  name: Multiverse Computing Responses API
  phrasing_intents:
  - id: get_response_v1_responses__response_id__get
    intent: Retrieve a stored chatbot response
    question: How do I fetch a chatbot response I stored earlier?
  - id: post_responses_v1_responses_post
    intent: Generate a chatbot response
    question: How do I get the model to generate a chatbot response?
  phrasing_ops: 2
  slug: multiverse-computing-responses-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/multiverse-computing/capabilities/multiverse-computing-capability-edges.yml
  title: Multiverse Computing Business Capability Map
  type: CapabilityMap
  url: capabilities/multiverse-computing-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/multiverse-computing/security/multiverse-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multiverse-computing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/multiverse-computing/authentication/multiverse-computing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/multiverse-computing-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://multiversecomputing.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.compactif.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.compactif.ai/introduction/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.compactif.ai/api_reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.compactif.ai/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://docs.compactif.ai/support-contact/
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/KfqDt3En
- group: company
  title: ''
  type: Blog
  url: https://multiversecomputing.com/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.compactif.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://auth.multiverseapp.ai/sign-up?redirect_url=https%3A%2F%2Fdashboard.compactif.ai%2F
- group: start
  title: ''
  type: Login
  url: https://dashboard.compactif.ai/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://multiversecomputing.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://multiversecomputing.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.compactif.ai/
- group: build
  href: https://artifacts.apis.io/multiverse-computing/packages/multiverse-computing-packages.yml
  title: ''
  type: Packages
  url: packages/multiverse-computing-packages.yml
- group: agent
  href: https://artifacts.apis.io/multiverse-computing/llms/multiverse-computing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/multiverse-computing-llms.txt
- group: other
  href: https://artifacts.apis.io/multiverse-computing/overlays/multiverse-computing-compactifai-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/multiverse-computing-compactifai-overlay.yaml
- group: design
  href: https://artifacts.apis.io/multiverse-computing/conformance/multiverse-computing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/multiverse-computing-conformance.yml
- group: design
  href: https://artifacts.apis.io/multiverse-computing/errors/multiverse-computing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/multiverse-computing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/multiverse-computing/lifecycle/multiverse-computing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/multiverse-computing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/multiverse-computing/conventions/multiverse-computing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/multiverse-computing-conventions.yml
- group: operate
  href: https://artifacts.apis.io/multiverse-computing/changelog/multiverse-computing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/multiverse-computing-changelog.yml
- group: design
  href: https://artifacts.apis.io/multiverse-computing/data-model/multiverse-computing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/multiverse-computing-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/multiverse-computing/plans/multiverse-computing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/multiverse-computing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/multiverse-computing/rate-limits/multiverse-computing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/multiverse-computing-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/multiverse-computing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.compactif.ai/changelog/
- group: build
  href: https://artifacts.apis.io/multiverse-computing/examples/multiverse-computing-compactifai-examples.yml
  title: ''
  type: Examples
  url: examples/multiverse-computing-compactifai-examples.yml
- group: docs
  href: https://artifacts.apis.io/multiverse-computing/openapi/_original/multiverse-computing-compactifai-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/multiverse-computing-compactifai-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/multiverse-computing/terms/multiverse-computing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/multiverse-computing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/multiverse-computing/privacy/multiverse-computing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/multiverse-computing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/multiverse-computing/eligibility/multiverse-computing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/multiverse-computing-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/multiverse-computing/data-license/multiverse-computing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/multiverse-computing-data-license.yml
created: '2026-08-26'
description: Multiverse Computing, S.L. is a Donostia-San Sebastian (Spain) quantum- and AI-software company whose commercial developer surface is the CompactifAI API — an OpenAI-compatible LLM inference service serving tensor-network-compressed versions of frontier open models (Hypernova 60B, Carina 60B, Mistral Small 3.1 Slim, Whisper Large V3 Turbo Slim) alongside uncompressed third-party models (GPT-OSS 120B, GLM 5.1/5.2, Quasar 438B, Qwen 3.6 27B, Nemotron 3 Nano Omni). The API is published at api.compactif.ai with regional EU and US endpoints, documented at docs.compactif.ai, billed pay-as-you-go per million tokens, and also sold through the AWS Marketplace. The company additionally sells Singularity, a quantum and quantum-inspired optimization product for finance, energy and manufacturing, which has no public developer documentation.
finops:
- has_sources: true
  method: derived
  name: Multiverse Computing Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: multiverse-computing-finops
  template: false
image: https://multiversecomputing.com/icon.png
layout: provider
modified: '2026-09-16'
name: Multiverse Computing
nav: Providers
network: true
overview: 'Multiverse Computing publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Audio API, Batches API, Completions API, and 3 more. Tagged areas include Artificial Intelligence, Machine Learning, Inference, Model Compression, and Quantum Computing.


  The Multiverse Computing catalog on APIs.io includes 1 Spectral governance ruleset.


  Multiverse Computing''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Multiverse Computing Plans Pricing
  plan_count: 7
  slug: multiverse-computing-plans-pricing
- name: Multiverse Computing Price Estimates
  plan_count: 0
  slug: multiverse-computing-price-estimates
random_paper: 11
rate_limits:
- limit_count: 0
  name: Multiverse Computing Rate Limits
  slug: multiverse-computing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Multiverse Computing API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 6
    warn: 4
  slug: multiverse-computing-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.81
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 54.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 52.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/multiverse-computing/multiverse-computing-2026-09-02T150656.png
security:
- kind: authentication
  name: Multiverse Computing Authentication
  slug: multiverse-computing-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Multiverse Computing Domain Security
  slug: multiverse-computing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: compactifai-audio-transcription
  slug: multiverse-computing-audio-transcription
  url: https://artifacts.apis.io/multiverse-computing/skills/multiverse-computing-audio-transcription.md
- name: compactifai-batch-inference
  slug: multiverse-computing-batch-inference
  url: https://artifacts.apis.io/multiverse-computing/skills/multiverse-computing-batch-inference.md
- name: compactifai-chat-completion
  slug: multiverse-computing-chat-completion
  url: https://artifacts.apis.io/multiverse-computing/skills/multiverse-computing-chat-completion.md
slug: multiverse-computing
tags:
- Artificial Intelligence
- Machine Learning
- Inference
- Model Compression
- Quantum Computing
- Speech-to-Text
- OpenAI-Compatible
- Developer Tools
- Spain
- Company
website: https://multiversecomputing.com/
---
