---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    dry_run_mode: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 3
  name: DeepInfra Agentic Access
  operation_count: 153
  slug: deepinfra-agentic-access
  summary_line: 153 operations · 81 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.deepinfra.com/v1/openai
  baseurl_source: declared
  description: The Audio API from DeepInfra — 3 operation(s) for audio.
  name: DeepInfra Audio API
  slug: deepinfra-audio-api
- baseURL: https://api.deepinfra.com/v1/openai
  baseurl_source: declared
  description: The Embeddings API from DeepInfra — 1 operation(s) for embeddings.
  name: DeepInfra Embeddings API
  slug: deepinfra-embeddings-api
- baseURL: https://api.deepinfra.com/v1/openai
  baseurl_source: declared
  description: The Models API from DeepInfra — 2 operation(s) for models.
  name: DeepInfra Models API
  slug: deepinfra-models-api
- baseURL: https://api.deepinfra.com/v1/openai
  baseurl_source: declared
  description: The Chat Completions API from DeepInfra — 1 operation(s) for chat completions.
  name: DeepInfra Chat Completions API
  slug: deepinfra-chat-completions-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: User profile, team management, rate limits, and GPU pool limits.
  name: DeepInfra Account API
  slug: deepinfra-account-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: Manage agent-framework instances (OpenClaw and friends).
  name: DeepInfra Agents API
  slug: deepinfra-agents-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: API tokens, SSH keys, scoped JWTs, and login flows.
  name: DeepInfra Authentication API
  slug: deepinfra-authentication-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: Payment methods, usage tracking, and billing.
  name: DeepInfra Billing API
  slug: deepinfra-billing-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: The Decisions API from DeepInfra — 2 operation(s) for decisions.
  name: DeepInfra Decisions API
  slug: deepinfra-decisions-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: Deploy and manage private model instances with autoscaling.
  name: DeepInfra Dedicated Models API
  slug: deepinfra-dedicated-models-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: File uploads and batch processing.
  name: DeepInfra Files & Batches API
  slug: deepinfra-files-batches-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: Rent dedicated GPU containers.
  name: DeepInfra GPU Rentals API
  slug: deepinfra-gpu-rentals-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: Generate, edit, and create variations of images.
  name: DeepInfra Image Generation API
  slug: deepinfra-image-generation-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: Native DeepInfra inference API for models and deployments.
  name: DeepInfra Inference API
  slug: deepinfra-inference-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  conformant_ops: 1
  description: Query inference logs, deployment logs, and usage metrics.
  name: DeepInfra Logs & Metrics API
  slug: deepinfra-logs-metrics-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: Create, manage, and query LoRA adapter models.
  name: DeepInfra LoRA Adapters API
  slug: deepinfra-lora-adapters-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: The Responses API from DeepInfra — 2 operation(s) for responses.
  name: DeepInfra Responses API
  slug: deepinfra-responses-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: Create and manage isolated sandbox environments.
  name: DeepInfra Sandboxes API
  slug: deepinfra-sandboxes-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: OpenAI-compatible text completion endpoints.
  name: DeepInfra Text Completions API
  slug: deepinfra-text-completions-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: ElevenLabs-compatible TTS endpoints and voice management.
  name: DeepInfra Text to Speech API
  slug: deepinfra-text-to-speech-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: The Tokenizer API from DeepInfra — 2 operation(s) for tokenizer.
  name: DeepInfra Tokenizer API
  slug: deepinfra-tokenizer-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: Feedback submission and CLI version.
  name: DeepInfra Utilities API
  slug: deepinfra-utilities-api
- baseURL: https://api.deepinfra.com
  baseurl_source: declared
  description: The Videos API from DeepInfra — 6 operation(s) for videos.
  name: DeepInfra Videos API
  slug: deepinfra-videos-api
artifact_total: 125
collections:
- collection_type: open
  name: DeepInfra Inference Audio API
  slug: open-deepinfra-audio-api
- collection_type: open
  name: DeepInfra Inference Audio Chat API
  slug: open-deepinfra-chat-api
- collection_type: open
  name: DeepInfra Inference Audio Completions API
  slug: open-deepinfra-completions-api
- collection_type: open
  name: DeepInfra Inference Audio Embeddings API
  slug: open-deepinfra-embeddings-api
- collection_type: open
  name: DeepInfra Inference Audio Images API
  slug: open-deepinfra-images-api
- collection_type: open
  name: DeepInfra Inference Audio Models API
  slug: open-deepinfra-models-api
- collection_type: open
  name: DeepInfra Inference API
  slug: open-deepinfra
common:
- group: design
  href: https://artifacts.apis.io/deepinfra/rules/deepinfra-rules.yml
  title: ''
  type: Spectral
  url: rules/deepinfra-rules.yml
- group: design
  href: https://artifacts.apis.io/deepinfra/json-ld/deepinfra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deepinfra-context.jsonld
- group: design
  href: https://artifacts.apis.io/deepinfra/vocabulary/deepinfra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deepinfra-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deepinfra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deepinfra/data-model/deepinfra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deepinfra-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.deepinfra.com/
- group: design
  href: https://artifacts.apis.io/deepinfra/errors/deepinfra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deepinfra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deepinfra/conformance/deepinfra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepinfra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deepinfra/llms/deepinfra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepinfra-llms.txt
- group: other
  href: https://artifacts.apis.io/deepinfra/a2a/deepinfra-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/deepinfra-a2a.yml
- group: agent
  href: https://artifacts.apis.io/deepinfra/well-known/deepinfra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepinfra-well-known.yml
- group: other
  href: https://artifacts.apis.io/deepinfra/hosts/deepinfra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepinfra-hosts.yml
- group: build
  href: https://artifacts.apis.io/deepinfra/integrations/deepinfra-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deepinfra-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deepinfra/vendors/deepinfra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepinfra-vendors.yml
- group: build
  href: https://artifacts.apis.io/deepinfra/packages/deepinfra-packages.yml
  title: ''
  type: SDKs
  url: packages/deepinfra-packages.yml
- group: build
  href: https://artifacts.apis.io/deepinfra/packages/deepinfra-packages.yml
  title: ''
  type: Packages
  url: packages/deepinfra-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deepinfra.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deepinfra.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deepinfra.com/privacy
- group: start
  title: ''
  type: Login
  url: https://deepinfra.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.deepinfra.com/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.deepinfra.com\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.deepinfra.com/api-reference/logs-&-metrics/get-live-metrics
- group: other
  href: https://artifacts.apis.io/deepinfra/capabilities/deepinfra-capability-edges.yml
  title: DeepInfra Business Capability Map
  type: CapabilityMap
  url: capabilities/deepinfra-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://deepinfra.com/blog
- group: agent
  href: https://artifacts.apis.io/deepinfra/agentic-access/deepinfra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deepinfra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deepinfra/security/deepinfra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deepinfra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/deepinfra/security/deepinfra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepinfra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deepinfra/authentication/deepinfra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepinfra-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepinfra
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deep-infra
- group: company
  title: ''
  type: Website
  url: https://deepinfra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deepinfra.com/
- group: commercial
  href: https://artifacts.apis.io/deepinfra/plans/deepinfra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepinfra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deepinfra/rate-limits/deepinfra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deepinfra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deepinfra/finops/deepinfra-finops.yml
  title: ''
  type: FinOps
  url: finops/deepinfra-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.deepinfra.com/llms.txt
- group: other
  href: https://artifacts.apis.io/deepinfra/compliance/deepinfra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/deepinfra-compliance.yml
created: '2026-05-08'
description: DeepInfra is a serverless inference platform for open-source models. Hosts 100+ LLMs (Llama, Qwen, DeepSeek, Mixtral) plus image (Flux, Stable Diffusion), video, audio (Whisper, TTS, Voxtral), embeddings/reranking, and vision/OCR models. Includes fine-tuning, dedicated GPU rentals, and private deployments. OpenAI- and Anthropic- compatible endpoints.
finops:
- has_sources: true
  method: generated
  name: DeepInfra Finops
  primary_unit: ''
  service_category: AI
  slug: deepinfra-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deepinfra.png
json_schemas:
- name: AgentBackupOut
  property_count: 4
  slug: deepinfra-agent-backup-out
- name: AgentCatalogOut
  property_count: 0
  slug: deepinfra-agent-catalog-out
- name: AgentCreateIn
  property_count: 3
  slug: deepinfra-agent-create-in
- name: AgentInstanceOut
  property_count: 16
  slug: deepinfra-agent-instance-out
- name: AgentUpdateIn
  property_count: 1
  slug: deepinfra-agent-update-in
- name: AnthropicMessagesIn
  property_count: 17
  slug: deepinfra-anthropic-messages-in
- name: AnthropicTokenCountRequest
  property_count: 6
  slug: deepinfra-anthropic-token-count-request
- name: ApiToken
  property_count: 6
  slug: deepinfra-api-token
- name: ApiTokenVercelExportBodyIn
  property_count: 6
  slug: deepinfra-api-token-vercel-export-body-in
- name: Body_create_voice_v1_voices_add_post
  property_count: 3
  slug: deepinfra-body-create-voice-v1-voices-add-post
- name: Body_openai_audio_transcriptions_v1_audio_transcriptions_post
  property_count: 8
  slug: deepinfra-body-openai-audio-transcriptions-v1-audio-transcriptions-post
- name: Body_openai_audio_translations_v1_audio_translations_post
  property_count: 6
  slug: deepinfra-body-openai-audio-translations-v1-audio-translations-post
- name: Body_openai_files_v1_files_post
  property_count: 2
  slug: deepinfra-body-openai-files-v1-files-post
- name: Body_openai_images_edits_v1_images_edits_post
  property_count: 5
  slug: deepinfra-body-openai-images-edits-v1-images-edits-post
- name: Body_openai_images_variations_v1_images_variations_post
  property_count: 4
  slug: deepinfra-body-openai-images-variations-v1-images-variations-post
- name: Body_update_voice_v1_voices__voice_id__edit_post
  property_count: 2
  slug: deepinfra-body-update-voice-v1-voices-voice-id-edit-post
- name: Checklist
  property_count: 18
  slug: deepinfra-checklist
- name: ContainerRentalOut
  property_count: 11
  slug: deepinfra-container-rental-out
- name: ContainerRentalStartIn
  property_count: 4
  slug: deepinfra-container-rental-start-in
- name: ContainerRentalStartOut
  property_count: 1
  slug: deepinfra-container-rental-start-out
- name: ContainerRentalUpdateIn
  property_count: 1
  slug: deepinfra-container-rental-update-in
- name: CreateLoraApiRequest
  property_count: 5
  slug: deepinfra-create-lora-api-request
- name: CreatedApiToken
  property_count: 7
  slug: deepinfra-created-api-token
- name: DeepStartApplicationIn
  property_count: 13
  slug: deepinfra-deep-start-application-in
- name: DeepStartApplicationOut
  property_count: 14
  slug: deepinfra-deep-start-application-out
- name: DeployGPUAvailability
  property_count: 1
  slug: deepinfra-deploy-gpuavailability
- name: DeployLLMIn
  property_count: 10
  slug: deepinfra-deploy-llmin
- name: DeploymentLogQueryOut
  property_count: 1
  slug: deepinfra-deployment-log-query-out
- name: DeploymentOut
  property_count: 16
  slug: deepinfra-deployment-out
- name: DeploymentStatsOut
  property_count: 9
  slug: deepinfra-deployment-stats-out
- name: DetokenizeIn
  property_count: 2
  slug: deepinfra-detokenize-in
- name: DetokenizeOut
  property_count: 1
  slug: deepinfra-detokenize-out
- name: DisplayNameIn
  property_count: 1
  slug: deepinfra-display-name-in
- name: ElevenLabsTextToSpeechIn
  property_count: 4
  slug: deepinfra-eleven-labs-text-to-speech-in
- name: FeedbackIn
  property_count: 2
  slug: deepinfra-feedback-in
- name: GetVoicesOut
  property_count: 1
  slug: deepinfra-get-voices-out
- name: GpuPoolOut
  property_count: 4
  slug: deepinfra-gpu-pool-out
- name: GpuPoolPendingRequestOut
  property_count: 4
  slug: deepinfra-gpu-pool-pending-request-out
- name: GpuPoolRequestIn
  property_count: 4
  slug: deepinfra-gpu-pool-request-in
- name: InspectScopedJWTOut
  property_count: 4
  slug: deepinfra-inspect-scoped-jwtout
- name: KeyLimitIn
  property_count: 2
  slug: deepinfra-key-limit-in
- name: KeyLimitOut
  property_count: 4
  slug: deepinfra-key-limit-out
- name: ListModelsResponse
  property_count: 1
  slug: deepinfra-list-models-response
- name: LoraModelUploadIn
  property_count: 4
  slug: deepinfra-lora-model-upload-in
- name: MeIn
  property_count: 14
  slug: deepinfra-me-in
- name: Me
  property_count: 31
  slug: deepinfra-me
- name: ModelFamilyOut
  property_count: 9
  slug: deepinfra-model-family-out
- name: ModelInfoOut
  property_count: 35
  slug: deepinfra-model-info-out
- name: ModelMetaIn
  property_count: 8
  slug: deepinfra-model-meta-in
- name: ModelOut
  property_count: 16
  slug: deepinfra-model-out
- name: OpenAIBatchesIn
  property_count: 5
  slug: deepinfra-open-aibatches-in
- name: OpenAIBatchesOut
  property_count: 22
  slug: deepinfra-open-aibatches-out
- name: OpenAIChatCompletionsIn
  property_count: 32
  slug: deepinfra-open-aichat-completions-in
- name: OpenAICompletionsIn
  property_count: 28
  slug: deepinfra-open-aicompletions-in
- name: OpenAIEmbeddingsIn
  property_count: 8
  slug: deepinfra-open-aiembeddings-in
- name: OpenAIFile
  property_count: 7
  slug: deepinfra-open-aifile
- name: OpenAIImagesGenerationsIn
  property_count: 8
  slug: deepinfra-open-aiimages-generations-in
- name: OpenAIImagesOut
  property_count: 2
  slug: deepinfra-open-aiimages-out
- name: OpenAITextToSpeechIn
  property_count: 8
  slug: deepinfra-open-aitext-to-speech-in
- name: OpenClawLaunchTokenOut
  property_count: 1
  slug: deepinfra-open-claw-launch-token-out
- name: OpenRouterModelsOut
  property_count: 1
  slug: deepinfra-open-router-models-out
- name: PresetConfigOut
  property_count: 7
  slug: deepinfra-preset-config-out
- name: RebalanceIn
  property_count: 4
  slug: deepinfra-rebalance-in
- name: RebalanceOut
  property_count: 6
  slug: deepinfra-rebalance-out
- name: ResponsesIn
  property_count: 35
  slug: deepinfra-responses-in
- name: SandboxCreateIn
  property_count: 3
  slug: deepinfra-sandbox-create-in
- name: SandboxCreateOut
  property_count: 1
  slug: deepinfra-sandbox-create-out
- name: SandboxExecIn
  property_count: 2
  slug: deepinfra-sandbox-exec-in
- name: SandboxOut
  property_count: 8
  slug: deepinfra-sandbox-out
- name: SandboxPlanOut
  property_count: 5
  slug: deepinfra-sandbox-plan-out
- name: SchemaOut
  property_count: 5
  slug: deepinfra-schema-out
- name: ScopedJWTIn
  property_count: 5
  slug: deepinfra-scoped-jwtin
- name: SshKeyOut
  property_count: 4
  slug: deepinfra-ssh-key-out
- name: SystemOneResponse
  property_count: 3
  slug: deepinfra-system-one-response
- name: TokenizeIn
  property_count: 4
  slug: deepinfra-tokenize-in
- name: TokenizeOut
  property_count: 4
  slug: deepinfra-tokenize-out
- name: TopUpIn
  property_count: 3
  slug: deepinfra-top-up-in
- name: UpdateLoraApiRequest
  property_count: 2
  slug: deepinfra-update-lora-api-request
- name: VideoGenerationIn
  property_count: 9
  slug: deepinfra-video-generation-in
- name: VideoGenerationOut
  property_count: 7
  slug: deepinfra-video-generation-out
- name: Voice
  property_count: 6
  slug: deepinfra-voice
- name: WebLiveMetricsOut
  property_count: 4
  slug: deepinfra-web-live-metrics-out
jsonld:
- class_count: 120
  name: Deepinfra Context
  property_count: 290
  slug: deepinfra-context
layout: provider
modified: '2026-10-06'
name: DeepInfra
nav: Providers
network: true
overview: 'DeepInfra publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Audio API, Embeddings API, Models API, and 20 more. Tagged areas include Artificial Intelligence, LLM, Inference, Serverless, and Open Source.


  The DeepInfra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DeepInfra''s developer surface includes getting-started guide, API reference, engineering blog, authentication, documentation, and 33 more developer resources.'
plans:
- name: DeepInfra Plans Pricing
  plan_count: 1
  slug: deepinfra-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: DeepInfra Rate Limits
  slug: deepinfra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: DeepInfra API Rules
  rule_count: 54
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 20
  slug: deepinfra-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.35
  coverage:
    artifact_dirs: 33
    catalog_earned: 72.8
    catalog_earned_first_party: 8.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.2
    developer_ergonomics: 64.4
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 95.7
      total: 23
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deepinfra/deepinfra-2026-06-20T175818.png
security:
- kind: authentication
  name: DeepInfra Authentication
  slug: deepinfra-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DeepInfra Domain Security
  slug: deepinfra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DeepInfra Trust Center
  slug: deepinfra-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 4
skills:
- name: deepinfra-account-update-details
  slug: deepinfra-account-update-details
  url: https://artifacts.apis.io/deepinfra/skills/deepinfra-account-update-details.md
- name: chat-completions
  slug: deepinfra-chat-completions
  url: https://artifacts.apis.io/deepinfra/skills/deepinfra-chat-completions.md
- name: deepinfra-create-retrieve-delete-response
  slug: deepinfra-create-retrieve-delete-response
  url: https://artifacts.apis.io/deepinfra/skills/deepinfra-create-retrieve-delete-response.md
- name: deepinfra-logs-metrics-report
  slug: deepinfra-logs-metrics-report
  url: https://artifacts.apis.io/deepinfra/skills/deepinfra-logs-metrics-report.md
slug: deepinfra
tags:
- Artificial Intelligence
- LLM
- Inference
- Serverless
- Open Source
- OpenAI-Compatible
- Anthropic Compatible
- Image Generation
- Audio
- Embeddings
website: https://deepinfra.com/
---
