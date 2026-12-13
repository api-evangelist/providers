---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Azure OpenAI Service Agentic Access
  operation_count: 36
  slug: microsoft-azure-openai-agentic-access
  summary_line: 36 operations · 24 acting
api_count: 4
apis:
- description: Data-plane REST API for running inference against deployed Azure OpenAI models, including chat completions, completions, embeddings, image generation, and audio transcription/translation. Authenticate
  name: Azure OpenAI Inference REST API
  slug: inference-api
- description: Stateful, agent-friendly API for building multi-turn AI experiences with tool use, file inputs, and conversation state managed on the service side.
  name: Azure OpenAI Responses API
  slug: responses-api
- description: Azure Resource Manager (ARM) REST API for creating and managing Azure OpenAI accounts, model deployments, network rules, and other resource configuration.
  name: Azure OpenAI Control Plane API
  slug: control-plane
- baseURL: https://{resource}.openai.azure.com/
  baseurl_source: declared
  description: 'The Batch: API from Azure OpenAI Service — 3 operation(s) for batch:.'
  name: 'Azure OpenAI Service Batch: API'
  phrasing_intents:
  - id: Batch_List
    intent: List my batch jobs
    question: Which batch jobs have I submitted to Azure OpenAI?
  - id: Batch_Create
    intent: Submit a batch job
    question: How do I send a large number of requests to Azure OpenAI in one batch?
  - id: Batch_Get
    intent: Get a batch job
    question: What is the status of one of my batch jobs?
  - id: Batch_Cancel
    intent: Cancel a batch job
    question: How do I stop a batch job that is still processing?
  phrasing_ops: 4
  slug: microsoft-azure-openai-batch-api
- baseURL: https://{resource}.openai.azure.com/
  baseurl_source: declared
  description: The Deployments API from Azure OpenAI Service — 6 operation(s) for deployments.
  name: Azure OpenAI Service Deployments API
  phrasing_intents:
  - id: Completions_Create
    intent: Generate a text completion for a prompt
    question: How do I get a model to finish a piece of text I give it?
  - id: embeddings_create
    intent: Get vector embeddings for text
    question: How do I turn a search phrase into vector embeddings for semantic search?
  - id: ChatCompletions_Create
    intent: Generate a chat completion
    question: How do I send a chat message to a model and get a reply?
  - id: Transcriptions_Create
    intent: Transcribe speech to text
    question: How do I turn an audio file into written text?
  - id: Translations_Create
    intent: Transcribe and translate audio to English text
    question: How do I turn an audio file in another language into English text?
  - id: ImageGenerations_Create
    intent: Generate images from a text caption
    question: How do I generate an image from a text description?
  phrasing_ops: 6
  slug: microsoft-azure-openai-deployments-api
- baseURL: https://{resource}.openai.azure.com/
  baseurl_source: declared
  description: 'The Files: API from Azure OpenAI Service — 4 operation(s) for files:.'
  name: 'Azure OpenAI Service Files: API'
  phrasing_intents:
  - id: Files_List
    intent: List files in my Azure OpenAI resource
    question: Which files have I uploaded to my Azure OpenAI resource?
  - id: Files_Upload
    intent: Upload a file to Azure OpenAI
    question: How do I upload a file to Azure OpenAI for fine-tuning?
  - id: Files_Get
    intent: Get a file's details and status
    question: What is the status of a file I uploaded?
  - id: Files_Delete
    intent: Delete a file from Azure OpenAI
    question: How do I delete a file I no longer need?
  - id: Files_GetContent
    intent: Download a file's content
    question: Can I download the raw content of an uploaded file?
  - id: Files_Import
    intent: Import a file from a URL
    question: Can I import a file into Azure OpenAI from a URL?
  phrasing_ops: 6
  slug: microsoft-azure-openai-files-api
- baseURL: https://{resource}.openai.azure.com/
  baseurl_source: declared
  description: 'The Fine-tuning: API from Azure OpenAI Service — 5 operation(s) for fine-tuning:.'
  name: 'Azure OpenAI Service Fine Tuning: API'
  phrasing_intents:
  - id: FineTuning_List
    intent: List fine-tuning jobs
    question: Which fine-tuning jobs have I run on my Azure OpenAI resource?
  - id: FineTuning_Create
    intent: Start a fine-tuning job
    question: How do I fine-tune a base model on my training file?
  - id: FineTuning_Get
    intent: Get a fine-tuning job
    question: What is the status of one fine-tuning job?
  - id: FineTuning_Delete
    intent: Delete a fine-tuning job
    question: Can I delete a fine-tuning job I no longer need?
  - id: FineTuning_GetEvents
    intent: List events of a fine-tuning job
    question: What happened during the training of my fine-tuning job?
  - id: FineTuning_GetCheckpoints
    intent: List checkpoints of a fine-tuning job
    question: Which checkpoints were saved during my fine-tuning job?
  - id: FineTuning_Cancel
    intent: Cancel a fine-tuning job
    question: Can I stop a fine-tuning job that is still running?
  phrasing_ops: 7
  slug: microsoft-azure-openai-fine-tuning-api
- baseURL: https://{resource}.openai.azure.com/
  baseurl_source: declared
  description: 'The Models: API from Azure OpenAI Service — 2 operation(s) for models:.'
  name: 'Azure OpenAI Service Models: API'
  phrasing_intents:
  - id: Models_List
    intent: List accessible models
    question: Which OpenAI models can I use in my Azure OpenAI resource?
  - id: Models_Get
    intent: Get details for one model
    question: What details are available for a specific model ID?
  phrasing_ops: 2
  slug: microsoft-azure-openai-models-api
- baseURL: https://{resource}.openai.azure.com/
  baseurl_source: declared
  description: 'The UploadFile: API from Azure OpenAI Service — 4 operation(s) for uploadfile:.'
  name: 'Azure OpenAI Service Upload File: API'
  phrasing_intents:
  - id: UploadFile_Start
    intent: Start an upload for fine-tuning files
    question: How do I upload training data for a fine-tuned model?
  - id: UploadFile_Part
    intent: Add a part to an upload
    question: How do I add another chunk to a file upload?
  - id: UploadFile_Complete
    intent: Complete an upload
    question: How do I finalize an upload and get its file ID?
  - id: UploadFile_Cancel
    intent: Cancel an upload
    question: How do I cancel an upload that's still in progress?
  phrasing_ops: 4
  slug: microsoft-azure-openai-uploadfile-api
- baseURL: https://{your-resource-name}.openai.azure.com/openai
  baseurl_source: declared
  description: Audio transcription and translation (Whisper)
  name: Azure OpenAI Service Audio API
  slug: microsoft-azure-openai-audio-api
- baseURL: https://{your-resource-name}.openai.azure.com/openai
  baseurl_source: declared
  description: Chat-formatted text generation
  name: Azure OpenAI Service Chat Completions API
  slug: microsoft-azure-openai-chat-completions-api
- baseURL: https://{your-resource-name}.openai.azure.com/openai
  baseurl_source: declared
  description: The Completions API from Azure OpenAI Service, for completions.
  name: Azure OpenAI Service Completions API
  slug: microsoft-azure-openai-completions-api
- baseURL: https://{your-resource-name}.openai.azure.com/openai
  baseurl_source: declared
  description: The Embeddings API from Azure OpenAI Service, for embeddings.
  name: Azure OpenAI Service Embeddings API
  slug: microsoft-azure-openai-embeddings-api
- baseURL: https://{your-resource-name}.openai.azure.com/openai
  baseurl_source: declared
  description: The Images API from Azure OpenAI Service, for images.
  name: Azure OpenAI Service Images API
  slug: microsoft-azure-openai-images-api
artifact_total: 65
collections:
- collection_type: open
  name: Azure OpenAI Service REST Chat API
  slug: open-microsoft-azure-openai-chat-api
- collection_type: open
  name: Azure OpenAI Service REST Chat Completions API
  slug: open-microsoft-azure-openai-completions-api
- collection_type: open
  name: Azure OpenAI Service REST Chat Embeddings API
  slug: open-microsoft-azure-openai-embeddings-api
- collection_type: open
  name: Azure OpenAI Service REST Chat Images API
  slug: open-microsoft-azure-openai-images-api
- collection_type: open
  name: Azure OpenAI Service REST API
  slug: open-microsoft-azure-openai
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-openai/rules/microsoft-azure-openai-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-openai-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-openai/json-ld/microsoft-azure-openai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-openai-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-openai/vocabulary/microsoft-azure-openai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-openai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-openai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-openai/data-model/microsoft-azure-openai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-openai-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-openai/cli/microsoft-azure-openai-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-openai-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-openai/conventions/microsoft-azure-openai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-openai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://servicetrust.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-openai/security/microsoft-azure-openai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-openai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-openai/security/microsoft-azure-openai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-openai-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/foundry/openai/api-version-lifecycle
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-openai/lifecycle/microsoft-azure-openai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-openai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-openai/errors/microsoft-azure-openai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-openai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-openai/conformance/microsoft-azure-openai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-openai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-openai/llms/microsoft-azure-openai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-openai-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-openai/well-known/microsoft-azure-openai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-openai-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-openai/well-known/microsoft-azure-openai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-openai-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-openai/hosts/microsoft-azure-openai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-openai-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-openai/integrations/microsoft-azure-openai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-azure-openai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-openai/vendors/microsoft-azure-openai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-openai-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-openai/packages/microsoft-azure-openai-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-openai-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-openai/packages/microsoft-azure-openai-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-openai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/ai-services/openai/quickstart
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-openai/rate-limits/microsoft-azure-openai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-openai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-openai/finops/microsoft-azure-openai-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-openai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-openai/plans/microsoft-azure-openai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-openai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-openai/capabilities/microsoft-azure-openai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/microsoft-azure-openai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-openai/agentic-access/microsoft-azure-openai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-openai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-openai/security/microsoft-azure-openai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-openai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-openai/authentication/microsoft-azure-openai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-openai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-openai/scopes/microsoft-azure-openai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-openai-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/ai-services/openai/
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/ai-services/openai-service
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-openai/terms/microsoft-azure-openai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-openai-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-openai/deprecation/microsoft-azure-openai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-openai-deprecation-policy.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-openai/ai-preferences/microsoft-azure-openai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-openai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-openai/data-license/microsoft-azure-openai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-openai-data-license.yml
created: '2026-03-13'
description: Azure OpenAI Service provides REST API access to OpenAI large language models including GPT-4, GPT-4o, GPT-3.5 Turbo, DALL-E, and Whisper with enterprise-grade security, compliance, and regional availability.
finops:
- has_sources: true
  method: derived
  name: Azure OpenAI Service Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-openai-finops
  template: true
graphqls:
- description: Azure OpenAI Service provides REST API access to OpenAI models (GPT-4, GPT-3.5, DALL-E, Whisper, Embeddings) with enterprise SLAs, private networking, and Azure identity. The API covers completions, c
  name: Azure OpenAI Service GraphQL API
  slug: azure-openai-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-openai.png
json_schemas:
- name: AzureContentFilterResultForChoice
  property_count: 12
  slug: microsoft-azure-openai-azure-content-filter-result-for-choice
- name: BatchCreateRequest
  property_count: 4
  slug: microsoft-azure-openai-batch-create-request
- name: Batch
  property_count: 20
  slug: microsoft-azure-openai-batch
- name: BatchList
  property_count: 5
  slug: microsoft-azure-openai-batches-list
- name: ChatCompletionRequest
  property_count: 16
  slug: microsoft-azure-openai-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: microsoft-azure-openai-chat-completion-response
- name: createChatCompletionRequest
  property_count: 22
  slug: microsoft-azure-openai-create-chat-completion-request
- name: createChatCompletionResponse
  property_count: 8
  slug: microsoft-azure-openai-create-chat-completion-response
- name: createChatCompletionStreamResponse
  property_count: 6
  slug: microsoft-azure-openai-create-chat-completion-stream-response
- name: createCompletionRequest
  property_count: 16
  slug: microsoft-azure-openai-create-completion-request
- name: createCompletionResponse
  property_count: 8
  slug: microsoft-azure-openai-create-completion-response
- name: createTranscriptionRequest
  property_count: 5
  slug: microsoft-azure-openai-create-transcription-request
- name: FileDelete
  property_count: 3
  slug: microsoft-azure-openai-file-delete
- name: FileImport
  property_count: 3
  slug: microsoft-azure-openai-file-import
- name: FileList
  property_count: 2
  slug: microsoft-azure-openai-file-list
- name: File
  property_count: 8
  slug: microsoft-azure-openai-file
- name: FineTuningJobCheckpointList
  property_count: 3
  slug: microsoft-azure-openai-fine-tuning-job-checkpoint-list
- name: FineTuningJobCreation
  property_count: 6
  slug: microsoft-azure-openai-fine-tuning-job-creation
- name: FineTuningJobEventList
  property_count: 3
  slug: microsoft-azure-openai-fine-tuning-job-event-list
- name: FineTuningJobList
  property_count: 3
  slug: microsoft-azure-openai-fine-tuning-job-list
- name: FineTuningJob
  property_count: 17
  slug: microsoft-azure-openai-fine-tuning-job
- name: ModelList
  property_count: 2
  slug: microsoft-azure-openai-model-list
- name: Model
  property_count: 9
  slug: microsoft-azure-openai-model
- name: OpenAI.CreateResponse
  property_count: 28
  slug: microsoft-azure-openai-open-ai-create-response
- name: EvalRun
  property_count: 14
  slug: microsoft-azure-openai-open-ai-eval-run
- name: OpenAI.RealtimeSessionCreateRequest
  property_count: 16
  slug: microsoft-azure-openai-open-ai-realtime-session-create-request
- name: Realtime session configuration object
  property_count: 14
  slug: microsoft-azure-openai-open-ai-realtime-session-create-response
- name: A run on a thread
  property_count: 27
  slug: microsoft-azure-openai-open-ai-run-object
- name: UploadFileCompleteBody
  property_count: 2
  slug: microsoft-azure-openai-upload-file-complete-body
- name: UploadFileStartBody
  property_count: 4
  slug: microsoft-azure-openai-upload-file-start-body
- name: UploadPartResource
  property_count: 5
  slug: microsoft-azure-openai-upload-part-resource
- name: UploadResource
  property_count: 9
  slug: microsoft-azure-openai-upload-resource
jsonld:
- class_count: 120
  name: Microsoft Azure Openai Context
  property_count: 174
  slug: microsoft-azure-openai-context
layout: provider
modified: '2026-05-19'
name: Azure OpenAI Service
nav: Providers
network: true
overview: 'Azure OpenAI Service publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Azure OpenAI Inference REST API, Batch: API, Deployments API, and 11 more. Tagged areas include Artificial Intelligence, Embeddings, GPT, Generative AI, and LLM.


  The Azure OpenAI Service catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure OpenAI Service''s developer surface includes CLI, changelog, engineering blog, getting-started guide, authentication, developer portal, pricing, and 43 more developer resources.'
plans:
- name: Azure OpenAI Service Plans Pricing
  plan_count: 0
  slug: microsoft-azure-openai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 6
  name: Azure OpenAI Service Rate Limits
  slug: microsoft-azure-openai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Azure OpenAI Service API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 5
  slug: microsoft-azure-openai-rules
scopes:
- name: Azure OpenAI Service Scopes
  scope_count: 2
  slug: microsoft-azure-openai-scopes
  summary_line: 2 scopes · clientCredentials/implicit
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 17.9
      score: 37.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.91
  coverage:
    artifact_dirs: 44
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.8
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 73.8
    discoverability: 89.3
    operational_transparency: 83.3
  previous_composite: 67.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 58.3
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-azure-openai/microsoft-azure-openai-2026-06-20T185429.png
security:
- kind: authentication
  name: Azure OpenAI Service Authentication
  slug: microsoft-azure-openai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Azure OpenAI Service Domain Security
  slug: microsoft-azure-openai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure OpenAI Service Vulnerability Disclosure
  slug: microsoft-azure-openai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Azure OpenAI Service Trust Center
  slug: microsoft-azure-openai-trust-center
  summary_line: SOC 1, SOC 2, SOC 3, ISO 27001, ISO 27017, ISO 27018, ISO 27701, ISO 22301, CSA STAR Certification, FedRAMP, HIPAA, HITRUST, PCI DSS
skill_count: 2
skills:
- name: azure-openai-batch-processing
  slug: microsoft-azure-openai-batch-processing
- name: azure-openai-responses-file-search
  slug: microsoft-azure-openai-responses-with-file-search
slug: microsoft-azure-openai
tags:
- Artificial Intelligence
- Embeddings
- GPT
- Generative AI
- LLM
- OpenAI
website: https://azure.microsoft.com/en-us/products/ai-services/openai-service
---
