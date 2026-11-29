---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Mistral AI Agentic Access
  operation_count: 33
  slug: mistral-agentic-access
  summary_line: 33 operations · 21 acting
api_count: 13
apis:
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Agent completion operations
  name: Mistral AI Agents API
  phrasing_intents:
  - id: createAgentCompletion
    intent: Send a message to a configured agent
    question: How do I get a configured agent to respond to a prompt?
  phrasing_ops: 1
  slug: mistral-agents-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Audio transcription operations
  name: Mistral AI Audio API
  phrasing_intents:
  - id: createTranscription
    intent: Transcribe an audio file to text
    question: How do I turn a voice recording into text?
  phrasing_ops: 1
  slug: mistral-audio-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Batch inference job operations
  name: Mistral AI Batch Jobs API
  phrasing_intents:
  - id: listBatchJobs
    intent: List batch inference jobs
    question: Which batch jobs have I submitted and what are their statuses?
  - id: createBatchJob
    intent: Submit a batch inference job
    question: How do I run a million requests asynchronously at a lower cost?
  - id: getBatchJob
    intent: Get a batch job's status
    question: Has my batch job finished yet?
  - id: cancelBatchJob
    intent: Cancel a batch job
    question: Can I stop a batch job that is still running?
  phrasing_ops: 4
  slug: mistral-batch-jobs-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Text embedding operations
  name: Mistral AI Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Generate vector embeddings for text
    question: How do I turn a piece of text into a vector embedding?
  phrasing_ops: 1
  slug: mistral-embeddings-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: File management operations
  name: Mistral AI Files API
  phrasing_intents:
  - id: listFiles
    intent: List uploaded files
    question: Which files have I uploaded to Mistral for fine-tuning?
  - id: uploadFile
    intent: Upload a file for fine-tuning or OCR
    question: How do I upload a dataset file for fine-tuning?
  - id: getFile
    intent: Get details of an uploaded file
    question: How do I check the status of a file I uploaded?
  - id: deleteFile
    intent: Delete an uploaded file
    question: How do I delete a file I no longer need?
  - id: downloadFile
    intent: Download the content of an uploaded file
    question: How do I download the actual content of a file I uploaded?
  - id: getFileSignedUrl
    intent: Get a time-limited download link for a file
    question: How do I get a temporary link to download an uploaded file?
  phrasing_ops: 6
  slug: mistral-files-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Fill-in-the-Middle code completion operations
  name: Mistral AI FIM API
  phrasing_intents:
  - id: createFimCompletion
    intent: Fill in the middle of a code prompt
    question: How do I generate code to fill the gap between a prefix and suffix?
  phrasing_ops: 1
  slug: mistral-fim-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Create and manage fine-tuning jobs
  name: Mistral AI Fine-Tuning Jobs API
  phrasing_intents:
  - id: listFineTuningJobs
    intent: List my fine-tuning jobs
    question: Which fine-tuning jobs have I run on my account?
  - id: createFineTuningJob
    intent: Start a fine-tuning job
    question: How do I fine-tune a Mistral model on my own training data?
  - id: getFineTuningJob
    intent: Get a fine-tuning job
    question: What are the details of one fine-tuning job?
  - id: cancelFineTuningJob
    intent: Cancel a fine-tuning job
    question: How do I stop a fine-tuning job that is still running?
  - id: startFineTuningJob
    intent: Start a validated fine-tuning job
    question: How do I kick off training for a fine-tuning job that has passed validation?
  phrasing_ops: 5
  slug: mistral-fine-tuning-jobs-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Model management operations
  name: Mistral AI Models API
  phrasing_intents:
  - id: listModels
    intent: List available models
    question: Which Mistral models are available to me?
  - id: getModel
    intent: Get a model's details
    question: What are the details of a specific model?
  - id: updateModel
    intent: Rename or redescribe a fine-tuned model
    question: Can I rename a fine-tuned model?
  - id: deleteModel
    intent: Delete a fine-tuned model
    question: Can I delete a fine-tuned model I no longer use?
  - id: archiveModel
    intent: Archive a fine-tuned model
    question: Can I archive a fine-tuned model so it can't be used for inference?
  - id: unarchiveModel
    intent: Restore an archived fine-tuned model
    question: Can I bring an archived model back into use?
  phrasing_ops: 6
  slug: mistral-models-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Content moderation and classification operations
  name: Mistral AI Moderation API
  phrasing_intents:
  - id: createModeration
    intent: Moderate text for policy violations
    question: Can I check a single piece of text for hate speech or violence?
  - id: createChatModeration
    intent: Moderate a chat conversation
    question: Can I moderate a multi-turn chat for policy violations?
  phrasing_ops: 2
  slug: mistral-moderation-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Document OCR and text extraction operations
  name: Mistral AI OCR API
  phrasing_intents:
  - id: processDocument
    intent: Extract text, tables and images from a document
    question: How do I turn a scanned PDF into searchable text with Mistral AI?
  phrasing_ops: 1
  slug: mistral-ocr-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Endpoints for generating chat completions using Mistral language models in a conversational format.
  name: Mistral AI Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Get a chat completion for a conversation
    question: How do I get a model response to a chat conversation?
  phrasing_ops: 1
  slug: mistral-chat-completions-api
- baseURL: https://api.mistral.ai
  baseurl_source: contract
  description: Endpoints for creating and managing training jobs including pre-training, supervised fine-tuning, and reinforcement learning pipelines.
  name: Mistral AI Training Jobs API
  phrasing_intents:
  - id: createTrainingJob
    intent: Create a training job
    question: How do I start pre-training a model on Forge?
  - id: listTrainingJobs
    intent: List training jobs
    question: Which training jobs are running in my organization?
  - id: getTrainingJob
    intent: Get a training job
    question: What is the status and metrics of one training job?
  - id: cancelTrainingJob
    intent: Cancel a training job
    question: How do I stop a training job that is taking too long?
  phrasing_ops: 4
  slug: mistral-training-jobs-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Generate vector embeddings for text and code for retrieval, clustering, classification, and semantic search.
  name: Mistral Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Generate vector embeddings for text
    question: How do I turn a piece of text into a vector embedding?
  phrasing_ops: 1
  slug: mistral-embeddings-api
- baseURL: https://api.mistral.ai/v1
  baseurl_source: declared
  description: Content moderation and classification API for detecting harmful content across nine safety categories for text and chat.
  name: Mistral Moderation API
  phrasing_intents:
  - id: createModeration
    intent: Moderate text for policy violations
    question: Can I check a single piece of text for hate speech or violence?
  - id: createChatModeration
    intent: Moderate a chat conversation
    question: Can I moderate a multi-turn chat for policy violations?
  phrasing_ops: 2
  slug: mistral-moderation-api
- description: Fine-tuning API for customizing Mistral models on your own datasets, supporting text, vision, and classifier fine-tuning.
  name: Mistral AI Fine-Tuning API
  slug: mistral-ai-fine-tuning-api
- description: Batch inference API for processing up to one million requests asynchronously at reduced cost across most endpoints.
  name: Mistral AI Batch API
  slug: mistral-ai-batch-api
- description: Audio transcription API powered by Voxtral for speech-to-text with diarization, word-level timestamps, and streaming.
  name: Mistral AI Audio Transcription API
  slug: mistral-ai-audio-transcription-api
artifact_total: 144
asyncapis:
- description: 'AsyncAPI definition for Mistral AI streaming completion endpoints. Mistral is OpenAI-compatible and delivers streamed completions as Server-Sent Events (SSE) over HTTP when `stream: true` is set on th'
  name: Mistral AI Streaming Completions API
  slug: mistral-asyncapi
collections:
- collection_type: postman
  name: Mistral AI Agents API
  slug: postman-mistral-agents-api
- collection_type: postman
  name: Mistral AI Agents Batch Jobs API
  slug: postman-mistral-batch-jobs-api
- collection_type: postman
  name: Mistral AI Agents Chat Completions API
  slug: postman-mistral-chat-completions-api
- collection_type: postman
  name: Mistral AI Agents Embeddings API
  slug: postman-mistral-embeddings-api
- collection_type: postman
  name: Mistral AI Agents Fine-Tuning Jobs API
  slug: postman-mistral-fine-tuning-jobs-api
- collection_type: postman
  name: Mistral AI Agents Models API
  slug: postman-mistral-models-api
- collection_type: postman
  name: Mistral AI Agents OCR API
  slug: postman-mistral-ocr-api
- collection_type: postman
  name: Mistral AI Agents Training Jobs API
  slug: postman-mistral-training-jobs-api
- collection_type: open
  name: Mistral AI Agents API
  slug: open-mistral-agents-api
- collection_type: open
  name: Mistral AI Agents API
  slug: open-mistral-agents
- collection_type: open
  name: Mistral AI Agents Audio API
  slug: open-mistral-audio-api
- collection_type: open
  name: Mistral AI Audio Transcription API
  slug: open-mistral-audio-transcription
- collection_type: open
  name: Mistral AI Agents Batch Jobs API
  slug: open-mistral-batch-jobs-api
- collection_type: open
  name: Mistral AI Batch API
  slug: open-mistral-batch
- collection_type: open
  name: Mistral AI Agents Chat API
  slug: open-mistral-chat-api
- collection_type: open
  name: Mistral AI Agents Chat Completions API
  slug: open-mistral-chat-completions-api
- collection_type: open
  name: Mistral AI Chat Completions API
  slug: open-mistral-chat-completions
- collection_type: open
  name: Mistral AI Chat API
  slug: open-mistral-chat
- collection_type: open
  name: Mistral AI Agents Embeddings API
  slug: open-mistral-embeddings-api
- collection_type: open
  name: Mistral AI Mistral Embeddings API
  slug: open-mistral-embeddings
- collection_type: open
  name: Mistral AI Agents Files API
  slug: open-mistral-files-api
- collection_type: open
  name: Mistral AI Files API
  slug: open-mistral-files
- collection_type: open
  name: Mistral AI Agents FIM API
  slug: open-mistral-fim-api
- collection_type: open
  name: Mistral AI FIM API
  slug: open-mistral-fim
- collection_type: open
  name: Mistral AI Agents Fine-Tuning Jobs API
  slug: open-mistral-fine-tuning-jobs-api
- collection_type: open
  name: Mistral AI Fine-Tuning API
  slug: open-mistral-fine-tuning
- collection_type: open
  name: Mistral AI Forge API
  slug: open-mistral-forge
- collection_type: open
  name: Mistral AI Agents Models API
  slug: open-mistral-models-api
- collection_type: open
  name: Mistral AI Models API
  slug: open-mistral-models
- collection_type: open
  name: Mistral AI Agents Moderation API
  slug: open-mistral-moderation-api
- collection_type: open
  name: Mistral AI Mistral Moderation API
  slug: open-mistral-moderation
- collection_type: open
  name: Mistral AI Agents OCR API
  slug: open-mistral-ocr-api
- collection_type: open
  name: Mistral AI OCR API
  slug: open-mistral-ocr
- collection_type: open
  name: Mistral AI Agents Training Jobs API
  slug: open-mistral-training-jobs-api
common:
- group: operate
  href: https://artifacts.apis.io/mistral/rate-limits/mistral-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mistral-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mistral/finops/mistral-finops.yml
  title: ''
  type: FinOps
  url: finops/mistral-finops.yml
- group: commercial
  href: https://artifacts.apis.io/mistral/plans/mistral-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mistral-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mistral/capabilities/mistral-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/mistral-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mistral-ai/overview
- group: agent
  href: https://artifacts.apis.io/mistral/agentic-access/mistral-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mistral-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mistral/security/mistral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mistral-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mistral/authentication/mistral-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mistral-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mistral.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mistral.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mistral.ai/getting-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mistral.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mistral.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://mistral.ai/technology/#pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mistral.ai
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mistralai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/MistralAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mistralai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/mistralai
- group: start
  title: ''
  type: Portal
  url: https://docs.mistral.ai/api
- group: company
  title: ''
  type: Blog
  url: https://mistral.ai/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mistral.ai/getting-started/changelog
- group: start
  title: ''
  type: Signup
  url: https://console.mistral.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://mistral.ai/pricing
- group: build
  title: ''
  type: SDKs
  url: https://docs.mistral.ai/getting-started/clients
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/mistralai/client-python
- group: build
  title: ''
  type: TypeScriptSDK
  url: https://github.com/mistralai/client-ts
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mistral.ai/getting-started/quickstart
- group: design
  href: https://artifacts.apis.io/mistral/json-ld/mistral-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mistral-context.jsonld
- group: docs
  href: https://artifacts.apis.io/mistral/json-schema/mistral-chat-completion-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mistral-chat-completion-schema.json
- group: docs
  href: https://artifacts.apis.io/mistral/json-schema/mistral-model-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mistral-model-schema.json
- group: docs
  href: https://artifacts.apis.io/mistral/json-schema/mistral-fine-tuning-job-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mistral-fine-tuning-job-schema.json
- group: docs
  href: https://artifacts.apis.io/mistral/json-schema/mistral-file-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mistral-file-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.mistral.ai/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mistralai
- group: start
  title: ''
  type: Login
  url: https://console.mistral.ai/
created: '2024'
description: Mistral AI provides state-of-the-art large language models and AI APIs for developers and enterprises.
features:
- Mistral Large 2 at $2/$6 per MTok
- Mistral Medium 3 at $0.40/$2
- Mistral Small 3 at $0.10/$0.30
- Ministral 3B at $0.04/$0.04 (smallest commercial model)
- Mistral Nemo at $0.02/$0.04 (cheapest tier)
- Codestral at $0.30/$0.90 for code completion/FIM
- Pixtral Large for vision
- Mixtral 8x22B mixture-of-experts
- La Plateforme free tier with 1 RPS
- 'Paid tier: 10 RPS, 5M TPM'
- OpenAI-compatible Chat Completions
- Function calling and tool use
- JSON mode and guided generation
- Embed model for semantic search
- Available on AWS Bedrock, Azure AI, Vertex AI
- Fine-tuning service for select models
finops:
- has_sources: true
  method: derived
  name: Mistral AI Finops
  primary_unit: ''
  service_category: ''
  slug: mistral-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mistral.png
json_schemas:
- name: AgentCompletionChoice
  property_count: 3
  slug: mistral-agentcompletionchoice
- name: AgentCompletionRequest
  property_count: 8
  slug: mistral-agentcompletionrequest
- name: AgentCompletionResponse
  property_count: 6
  slug: mistral-agentcompletionresponse
- name: AgentCompletionStreamResponse
  property_count: 5
  slug: mistral-agentcompletionstreamresponse
- name: Mistral AI Batch Job
  property_count: 16
  slug: mistral-batch-job
- name: BatchJob
  property_count: 16
  slug: mistral-batchjob
- name: BatchJobList
  property_count: 3
  slug: mistral-batchjoblist
- name: Mistral Chat Completion
  property_count: 6
  slug: mistral-chat-completion
- name: ChatCompletionChoice
  property_count: 3
  slug: mistral-chatcompletionchoice
- name: ChatCompletionRequest
  property_count: 12
  slug: mistral-chatcompletionrequest
- name: ChatCompletionResponse
  property_count: 6
  slug: mistral-chatcompletionresponse
- name: ChatCompletionStreamResponse
  property_count: 5
  slug: mistral-chatcompletionstreamresponse
- name: ChatMessage
  property_count: 4
  slug: mistral-chatmessage
- name: ChatModerationRequest
  property_count: 2
  slug: mistral-chatmoderationrequest
- name: Choice
  property_count: 3
  slug: mistral-choice
- name: ContentPart
  property_count: 3
  slug: mistral-contentpart
- name: CreateBatchJobRequest
  property_count: 5
  slug: mistral-createbatchjobrequest
- name: CreateFineTuningJobRequest
  property_count: 7
  slug: mistral-createfinetuningjobrequest
- name: CreateTrainingJobRequest
  property_count: 5
  slug: mistral-createtrainingjobrequest
- name: DeleteFileResponse
  property_count: 3
  slug: mistral-deletefileresponse
- name: DeleteModelResponse
  property_count: 3
  slug: mistral-deletemodelresponse
- name: DocumentInput
  property_count: 4
  slug: mistral-documentinput
- name: Embedding
  property_count: 3
  slug: mistral-embedding
- name: EmbeddingObject
  property_count: 3
  slug: mistral-embeddingobject
- name: EmbeddingRequest
  property_count: 3
  slug: mistral-embeddingrequest
- name: EmbeddingResponse
  property_count: 5
  slug: mistral-embeddingresponse
- name: Error
  property_count: 4
  slug: mistral-error
- name: ExtractedImage
  property_count: 6
  slug: mistral-extractedimage
- name: Mistral File
  property_count: 8
  slug: mistral-file
- name: FileList
  property_count: 3
  slug: mistral-filelist
- name: FimCompletionRequest
  property_count: 10
  slug: mistral-fimcompletionrequest
- name: FimCompletionResponse
  property_count: 6
  slug: mistral-fimcompletionresponse
- name: FimCompletionStreamResponse
  property_count: 5
  slug: mistral-fimcompletionstreamresponse
- name: Mistral Fine-Tuning Job
  property_count: 13
  slug: mistral-fine-tuning-job
- name: FineTuningJob
  property_count: 12
  slug: mistral-finetuningjob
- name: FineTuningJobList
  property_count: 2
  slug: mistral-finetuningjoblist
- name: ForgeHyperparameters
  property_count: 5
  slug: mistral-forgehyperparameters
- name: FunctionDefinition
  property_count: 3
  slug: mistral-functiondefinition
- name: Hyperparameters
  property_count: 6
  slug: mistral-hyperparameters
- name: Integration
  property_count: 4
  slug: mistral-integration
- name: Message
  property_count: 4
  slug: mistral-message
- name: Mistral Model
  property_count: 11
  slug: mistral-model
- name: ModelCapabilities
  property_count: 5
  slug: mistral-modelcapabilities
- name: ModelConfig
  property_count: 4
  slug: mistral-modelconfig
- name: ModelList
  property_count: 2
  slug: mistral-modellist
- name: ModerationRequest
  property_count: 2
  slug: mistral-moderationrequest
- name: ModerationResponse
  property_count: 3
  slug: mistral-moderationresponse
- name: ModerationResult
  property_count: 2
  slug: mistral-moderationresult
- name: Mistral AI OCR Response
  property_count: 3
  slug: mistral-ocr-response
- name: OcrPage
  property_count: 4
  slug: mistral-ocrpage
- name: OcrRequest
  property_count: 6
  slug: mistral-ocrrequest
- name: OcrResponse
  property_count: 3
  slug: mistral-ocrresponse
- name: OcrUsage
  property_count: 2
  slug: mistral-ocrusage
- name: PageDimensions
  property_count: 2
  slug: mistral-pagedimensions
- name: Segment
  property_count: 5
  slug: mistral-segment
- name: StreamChoice
  property_count: 3
  slug: mistral-streamchoice
- name: Tool
  property_count: 2
  slug: mistral-tool
- name: ToolCall
  property_count: 3
  slug: mistral-toolcall
- name: TrainingFile
  property_count: 2
  slug: mistral-trainingfile
- name: TrainingJob
  property_count: 8
  slug: mistral-trainingjob
- name: TrainingJobList
  property_count: 2
  slug: mistral-trainingjoblist
- name: TranscriptionRequest
  property_count: 8
  slug: mistral-transcriptionrequest
- name: TranscriptionResponse
  property_count: 5
  slug: mistral-transcriptionresponse
- name: UpdateModelRequest
  property_count: 2
  slug: mistral-updatemodelrequest
- name: Usage
  property_count: 3
  slug: mistral-usage
- name: Word
  property_count: 4
  slug: mistral-word
json_structures:
- name: Mistral AI Structure
  property_count: 0
  slug: mistral-structure
jsonld:
- class_count: 0
  name: Mistral Context
  property_count: 11
  slug: mistral-context
layout: provider
modified: '2026-09-16'
name: Mistral AI
nav: Providers
network: true
overview: 'Mistral AI publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents API, Audio API, Batch Jobs API, and 14 more. Tagged areas include Embeddings, Machine Learning, Agents, OCR, and LLM.


  The Mistral AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Mistral AI''s developer surface includes authentication, documentation, getting-started guide, pricing, GitHub presence, developer portal, engineering blog, and 29 more developer resources.'
plans:
- name: Mistral AI Plans Pricing
  plan_count: 0
  slug: mistral-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Mistral AI Rate Limits
  slug: mistral-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Mistral AI — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: mistral-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Mistral AI — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: mistral-jsonschema-spectral-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 17.9
      score: 13.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.32
  coverage:
    artifact_dirs: 29
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 68.0
    developer_ergonomics: 58.3
    discoverability: 69.6
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mistral/mistral-2026-06-20T185616.png
security:
- kind: authentication
  name: Mistral AI Authentication
  slug: mistral-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mistral AI Domain Security
  slug: mistral-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mistral
tags:
- Embeddings
- Machine Learning
- Agents
- OCR
- LLM
- Foundation Models
website: https://mistral.ai
---
