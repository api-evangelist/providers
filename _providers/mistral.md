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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Mistral AI Agentic Access
  operation_count: 33
  slug: mistral-agentic-access
  summary_line: 33 operations · 21 acting
api_count: 14
apis:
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
- description: Generate vector embeddings for text and code for retrieval, clustering, classification, and semantic search.
  name: Mistral Embeddings API
  slug: mistral-embeddings-api-2
- description: Content moderation and classification API for detecting harmful content across nine safety categories for text and chat.
  name: Mistral Moderation API
  slug: mistral-moderation-api-2
- description: Fine-tuning API for customizing Mistral models on your own datasets, supporting text, vision, and classifier fine-tuning.
  name: Mistral AI Fine-Tuning API
  slug: mistral-ai-fine-tuning-api
- description: Batch inference API for processing up to one million requests asynchronously at reduced cost across most endpoints.
  name: Mistral AI Batch API
  slug: mistral-ai-batch-api
- description: Audio transcription API powered by Voxtral for speech-to-text with diarization, word-level timestamps, and streaming.
  name: Mistral AI Audio Transcription API
  slug: mistral-ai-audio-transcription-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: API for audio agents.
  name: Mistral AI Audio.agents API
  slug: mistral-audio-agents-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: API for real-time audio agent sessions.
  name: Mistral AI Audio.sessions API
  slug: mistral-audio-sessions-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: API for speech generation.
  name: Mistral AI Audio.speech API
  slug: mistral-audio-speech-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: API for audio transcription.
  name: Mistral AI Audio.transcriptions API
  slug: mistral-audio-transcriptions-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: API for voice management.
  name: Mistral AI Audio.voices API
  slug: mistral-audio-voices-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Batch API
  name: Mistral AI Batch API
  slug: mistral-batch-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Admin API - manage API keys. Requires an admin API key.
  name: Mistral AI Beta.admin.api Keys API
  slug: mistral-beta-admin-api-keys-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Admin API - access audit logs. Requires an admin API key.
  name: Mistral AI Beta.admin.audit Logs API
  slug: mistral-beta-admin-audit-logs-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Admin API - manage spend limits, rate limits and roles. Requires an admin API key.
  name: Mistral AI Beta.admin.billing API
  slug: mistral-beta-admin-billing-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Admin - Scim API.
  name: Mistral AI Beta.admin.scim API
  slug: mistral-beta-admin-scim-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Admin API - manage user groups. Requires an admin API key.
  name: Mistral AI Beta.admin.user Groups API
  slug: mistral-beta-admin-user-groups-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Admin API - manage users. Requires an admin API key.
  name: Mistral AI Beta.admin.users API
  slug: mistral-beta-admin-users-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Admin usage analytics for Vibe Code.
  name: Mistral AI Beta.admin.vibe Code Analytics API
  slug: mistral-beta-admin-vibe-code-analytics-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Admin usage analytics for Vibe Work.
  name: Mistral AI Beta.admin.vibe Work Analytics API
  slug: mistral-beta-admin-vibe-work-analytics-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Admin API - manage workspaces. Requires an admin API key.
  name: Mistral AI Beta.admin.workspaces API
  slug: mistral-beta-admin-workspaces-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Agents API
  name: Mistral AI Beta.agents API
  slug: mistral-beta-agents-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Billing API.
  name: Mistral AI Beta.billing API
  slug: mistral-beta-billing-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Connectors API - manage your connectors
  name: Mistral AI Beta.connectors API
  slug: mistral-beta-connectors-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Context - Search Indexes API.
  name: Mistral AI Beta.context.search Indexes API
  slug: mistral-beta-context-search-indexes-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Conversations API
  name: Mistral AI Beta.conversations API
  slug: mistral-beta-conversations-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Libraries API - manage access to a library.
  name: Mistral AI Beta.libraries.accesses API
  slug: mistral-beta-libraries-accesses-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Libraries API to create and manage libraries - index your documents to enhance agent capabilities.
  name: Mistral AI Beta.libraries API
  slug: mistral-beta-libraries-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Libraries API - manage documents in a library.
  name: Mistral AI Beta.libraries.documents API
  slug: mistral-beta-libraries-documents-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability API - datasets.
  name: Mistral AI Beta.observability.datasets API
  slug: mistral-beta-observability-datasets-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability API - dataset records.
  name: Mistral AI Beta.observability.datasets.records API
  slug: mistral-beta-observability-datasets-records-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability - Evaluations API.
  name: Mistral AI Beta.observability.evaluations API
  slug: mistral-beta-observability-evaluations-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability - Evaluations - Optimizations API.
  name: Mistral AI Beta.observability.evaluations.optimizations API
  slug: mistral-beta-observability-evaluations-optimizations-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability - Evaluations - Projects API.
  name: Mistral AI Beta.observability.evaluations.projects API
  slug: mistral-beta-observability-evaluations-projects-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability - Evaluations - Records API.
  name: Mistral AI Beta.observability.evaluations.records API
  slug: mistral-beta-observability-evaluations-records-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability - Evaluations - Runs API.
  name: Mistral AI Beta.observability.evaluations.runs API
  slug: mistral-beta-observability-evaluations-runs-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability - Evaluations - Scorers API.
  name: Mistral AI Beta.observability.evaluations.scorers API
  slug: mistral-beta-observability-evaluations-scorers-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability API - logs.
  name: Mistral AI Beta.observability.logs API
  slug: mistral-beta-observability-logs-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability API - spans.
  name: Mistral AI Beta.observability.spans API
  slug: mistral-beta-observability-spans-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Observability API - traces.
  name: Mistral AI Beta.observability.traces API
  slug: mistral-beta-observability-traces-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Prompts API.
  name: Mistral AI Beta.prompts API
  slug: mistral-beta-prompts-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) RAG API - ingestion pipeline configurations.
  name: Mistral AI Beta.rag.ingestion Pipeline Configurations API
  slug: mistral-beta-rag-ingestion-pipeline-configurations-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Service Accounts API.
  name: Mistral AI Beta.service Accounts API
  slug: mistral-beta-service-accounts-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Skills API.
  name: Mistral AI Beta.skills API
  slug: mistral-beta-skills-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Triggers API.
  name: Mistral AI Beta.triggers API
  slug: mistral-beta-triggers-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Users API.
  name: Mistral AI Beta.users API
  slug: mistral-beta-users-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: (beta) Webhooks API.
  name: Mistral AI Beta.webhooks API
  slug: mistral-beta-webhooks-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Classifiers API.
  name: Mistral AI Classifiers API
  slug: mistral-classifiers-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Events API.
  name: Mistral AI Events API
  slug: mistral-events-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Realtime - Sessions API.
  name: Mistral AI Realtime.sessions API
  slug: mistral-realtime-sessions-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Stateless Responses API for text, images, reasoning, function calls, and streaming.
  name: Mistral AI Responses API
  slug: mistral-responses-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Watermarking API.
  name: Mistral AI Watermarking API
  slug: mistral-watermarking-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Workflows API.
  name: Mistral AI Workflows API
  slug: mistral-workflows-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Workflows API - deployments.
  name: Mistral AI Workflows.deployments API
  slug: mistral-workflows-deployments-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Workflows API - events.
  name: Mistral AI Workflows.events API
  slug: mistral-workflows-events-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Workflows API - executions.
  name: Mistral AI Workflows.executions API
  slug: mistral-workflows-executions-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Workflows API - metrics.
  name: Mistral AI Workflows.metrics API
  slug: mistral-workflows-metrics-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Workflows API - runs.
  name: Mistral AI Workflows.runs API
  slug: mistral-workflows-runs-api
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Workflows API - schedules.
  name: Mistral AI Workflows.schedules API
  slug: mistral-workflows-schedules-api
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
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Text embedding operations
  name: Mistral AI Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Generate vector embeddings for text
    question: How do I turn a piece of text into a vector embedding?
  phrasing_ops: 1
  slug: mistral-embeddings-api
- baseURL: https://api.mistral.ai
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
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Fill-in-the-Middle code completion operations
  name: Mistral AI FIM API
  phrasing_intents:
  - id: createFimCompletion
    intent: Fill in the middle of a code prompt
    question: How do I generate code to fill the gap between a prefix and suffix?
  phrasing_ops: 1
  slug: mistral-fim-api
- baseURL: https://api.mistral.ai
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
- baseURL: https://api.mistral.ai
  baseurl_source: declared
  description: Document OCR and text extraction operations
  name: Mistral AI OCR API
  phrasing_intents:
  - id: processDocument
    intent: Extract text, tables and images from a document
    question: How do I turn a scanned PDF into searchable text with Mistral AI?
  phrasing_ops: 1
  slug: mistral-ocr-api
artifact_total: 348
asyncapis:
- description: 'AsyncAPI definition for Mistral AI streaming completion endpoints. Mistral is OpenAI-compatible and delivers streamed completions as Server-Sent Events (SSE) over HTTP when `stream: true` is set on th'
  name: Mistral AI Streaming Completions API
  slug: mistral-asyncapi
- description: ''
  name: Mistral Webhooks
  slug: mistral-webhooks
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
- group: agent
  href: https://artifacts.apis.io/mistral/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mistral/asyncapi/mistral-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mistral-webhooks.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.mistral.ai/terms/privacy-policy?language=en-US
- group: design
  href: https://artifacts.apis.io/mistral/rules/mistral-rules.yml
  title: ''
  type: Spectral
  url: rules/mistral-rules.yml
- group: design
  href: https://artifacts.apis.io/mistral/rules/mistral-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mistral-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mistral/rules/mistral-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mistral-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mistral/vocabulary/mistral-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mistral-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mistral/data-model/mistral-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mistral-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/58acc269-165e-4d18-a2d8-61f296cdea60/embedded_submissions/new
- group: design
  href: https://artifacts.apis.io/mistral/errors/mistral-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mistral-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mistral/conformance/mistral-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mistral-conformance.yml
- group: other
  href: https://artifacts.apis.io/mistral/overlays/mistral-agents-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mistral-agents-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mistral/llms/mistral-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mistral-llms.txt
- group: auth
  href: https://artifacts.apis.io/mistral/well-known/mistral-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mistral-security.txt
- group: auth
  href: https://artifacts.apis.io/mistral/well-known/mistral-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mistral-help-security.txt
- group: agent
  href: https://artifacts.apis.io/mistral/well-known/mistral-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mistral-well-known.yml
- group: other
  href: https://artifacts.apis.io/mistral/hosts/mistral-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mistral-hosts.yml
- group: build
  href: https://artifacts.apis.io/mistral/integrations/mistral-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mistral-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mistral/vendors/mistral-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mistral-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mistral.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.mistral.ai/en/
- group: company
  title: ''
  type: Newsroom
  url: https://mistral.ai/news/
- group: auth
  href: https://artifacts.apis.io/mistral/security/mistral-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mistral-vulnerability-disclosure.yml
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
  title: Mistral AI Business Capability Map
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
- group: build
  title: ''
  type: Integrations
  url: https://mistral.ai/partners
created: '2024'
description: Mistral AI provides frontier open‑weight artificial‑intelligence models that organizations can run on‑premises, in their VPC, or via Mistral’s infrastructure. It offers tools for customizing models with customer data, a development studio for building AI agents, and dedicated inference compute for predictable throughput. Its customers include large energy companies, semiconductor and aircraft manufacturers, major banks, and government entities.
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
- name: AdminApiKeysUsageOut
  property_count: 4
  slug: mistral-admin-api-keys-usage-out
- name: AdminAPIKeysOut
  property_count: 1
  slug: mistral-admin-apikeys-out
- name: AdminAssignGroupToWorkspaceIn
  property_count: 4
  slug: mistral-admin-assign-group-to-workspace-in
- name: AdminCreateAPIKeyIN
  property_count: 4
  slug: mistral-admin-create-apikey-in
- name: AdminCreatedAPIKeyOut
  property_count: 6
  slug: mistral-admin-created-apikey-out
- name: AdminLimitIn
  property_count: 11
  slug: mistral-admin-limit-in
- name: AdminLimitOut
  property_count: 19
  slug: mistral-admin-limit-out
- name: AdminOrganizationMemberOUT
  property_count: 16
  slug: mistral-admin-organization-member-out
- name: AdminOrganizationMemberUpdate
  property_count: 5
  slug: mistral-admin-organization-member-update
- name: AdminProvisionGroupToWorkspaceIn
  property_count: 4
  slug: mistral-admin-provision-group-to-workspace-in
- name: AdminScimSyncRunOUT
  property_count: 9
  slug: mistral-admin-scim-sync-run-out
- name: AdminScimSyncTriggerIN
  property_count: 2
  slug: mistral-admin-scim-sync-trigger-in
- name: AdminScimSyncTriggerOUT
  property_count: 1
  slug: mistral-admin-scim-sync-trigger-out
- name: AdminUpdateGroupWorkspaceAssignmentIn
  property_count: 7
  slug: mistral-admin-update-group-workspace-assignment-in
- name: AdminUserGroupMembersOut
  property_count: 4
  slug: mistral-admin-user-group-members-out
- name: AdminUserGroupOut
  property_count: 5
  slug: mistral-admin-user-group-out
- name: AdminUserOUT
  property_count: 18
  slug: mistral-admin-user-out
- name: AdminWorkspaceEnrichedOUT
  property_count: 11
  slug: mistral-admin-workspace-enriched-out
- name: AgentAliasResponse
  property_count: 4
  slug: mistral-agent-alias-response
- name: AgentCompletionRequest
  property_count: 8
  slug: mistral-agent-completion-request
- name: AgentCompletionResponse
  property_count: 6
  slug: mistral-agent-completion-response
- name: AgentCompletionStreamResponse
  property_count: 5
  slug: mistral-agent-completion-stream-response
- name: AgentConversation
  property_count: 9
  slug: mistral-agent-conversation
- name: AgentListPage
  property_count: 3
  slug: mistral-agent-list-page
- name: Agent
  property_count: 19
  slug: mistral-agent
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
- name: AudioAgentCreateRequest
  property_count: 3
  slug: mistral-audio-agent-create-request
- name: AudioAgentListPage
  property_count: 2
  slug: mistral-audio-agent-list-page
- name: AudioAgentResponse
  property_count: 8
  slug: mistral-audio-agent-response
- name: AudioAgentSessionListPage
  property_count: 2
  slug: mistral-audio-agent-session-list-page
- name: AudioAgentUpdateRequest
  property_count: 3
  slug: mistral-audio-agent-update-request
- name: AudioSessionCreateRequest
  property_count: 10
  slug: mistral-audio-session-create-request
- name: AudioSessionCreateResponse
  property_count: 6
  slug: mistral-audio-session-create-response
- name: AudioSessionResponse
  property_count: 7
  slug: mistral-audio-session-response
- name: AudioSessionUpdateRequest
  property_count: 4
  slug: mistral-audio-session-update-request
- name: AudioSessionUpdateResponse
  property_count: 6
  slug: mistral-audio-session-update-response
- name: AudioTranscriptionRequest
  property_count: 11
  slug: mistral-audio-transcription-request
- name: AudioTranscriptionRequestStream
  property_count: 11
  slug: mistral-audio-transcription-request-stream
- name: AuditLogOut
  property_count: 10
  slug: mistral-audit-log-out
- name: BatchJobList
  property_count: 3
  slug: mistral-batch-job-list
- name: Mistral AI Batch Job
  property_count: 16
  slug: mistral-batch-job
- name: BatchJob
  property_count: 16
  slug: mistral-batchjob
- name: BatchJobList
  property_count: 3
  slug: mistral-batchjoblist
- name: ChatCompletionRequest
  property_count: 14
  slug: mistral-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: mistral-chat-completion-response
- name: Mistral Chat Completion
  property_count: 6
  slug: mistral-chat-completion
- name: ChatModerationRequest
  property_count: 2
  slug: mistral-chat-moderation-request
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
- name: ConnectorMCPPublicUpdate
  property_count: 8
  slug: mistral-connector-mcppublic-update
- name: ConnectorToolCallResponse
  property_count: 2
  slug: mistral-connector-tool-call-response
- name: ContentPart
  property_count: 3
  slug: mistral-contentpart
- name: ConversationEvents
  property_count: 2
  slug: mistral-conversation-events
- name: ConversationHistory
  property_count: 3
  slug: mistral-conversation-history
- name: ConversationMessages
  property_count: 3
  slug: mistral-conversation-messages
- name: ConversationResponse
  property_count: 5
  slug: mistral-conversation-response
- name: CreateAgentRequest
  property_count: 10
  slug: mistral-create-agent-request
- name: CreateBatchJobRequest
  property_count: 5
  slug: mistral-create-batch-job-request
- name: CreateConnectorRequest
  property_count: 13
  slug: mistral-create-connector-request
- name: CreateDatasetRecordRequest
  property_count: 3
  slug: mistral-create-dataset-record-request
- name: CreateFineTuningJobRequest
  property_count: 7
  slug: mistral-create-fine-tuning-job-request
- name: CreateHTTPConnectorRequest
  property_count: 13
  slug: mistral-create-httpconnector-request
- name: CreateLibraryRequest
  property_count: 4
  slug: mistral-create-library-request
- name: CreatePipelineRequest
  property_count: 5
  slug: mistral-create-pipeline-request
- name: CreateTrainingJobRequest
  property_count: 5
  slug: mistral-create-training-job-request
- name: CreateBatchJobRequest
  property_count: 5
  slug: mistral-createbatchjobrequest
- name: CreateFineTuningJobRequest
  property_count: 7
  slug: mistral-createfinetuningjobrequest
- name: CreateTrainingJobRequest
  property_count: 5
  slug: mistral-createtrainingjobrequest
- name: CredentialsCreateOrUpdate
  property_count: 4
  slug: mistral-credentials-create-or-update
- name: DatasetImportTask
  property_count: 12
  slug: mistral-dataset-import-task
- name: DatasetPreview
  property_count: 11
  slug: mistral-dataset-preview
- name: DatasetRecord
  property_count: 8
  slug: mistral-dataset-record
- name: Dataset
  property_count: 11
  slug: mistral-dataset
- name: DeleteAPIKeyOUT
  property_count: 1
  slug: mistral-delete-apikey-out
- name: DeleteBatchJobResponse
  property_count: 3
  slug: mistral-delete-batch-job-response
- name: DeleteDatasetRecordsRequest
  property_count: 1
  slug: mistral-delete-dataset-records-request
- name: DeleteFileResponse
  property_count: 3
  slug: mistral-delete-file-response
- name: DeleteModelResponse
  property_count: 3
  slug: mistral-delete-model-response
- name: DeleteFileResponse
  property_count: 3
  slug: mistral-deletefileresponse
- name: DeleteModelResponse
  property_count: 3
  slug: mistral-deletemodelresponse
- name: Document
  property_count: 21
  slug: mistral-document
- name: DocumentTextContent
  property_count: 1
  slug: mistral-document-text-content
- name: DocumentInput
  property_count: 4
  slug: mistral-documentinput
- name: EmbeddingRequest
  property_count: 3
  slug: mistral-embedding-request
- name: EmbeddingResponse
  property_count: 5
  slug: mistral-embedding-response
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
- name: EvaluationRunRecordFilterInput
  property_count: 5
  slug: mistral-evaluation-run-record-filter-input
- name: EvaluationV2
  property_count: 14
  slug: mistral-evaluation-v2
- name: EvaluationsV2
  property_count: 1
  slug: mistral-evaluations-v2
- name: ExtractedImage
  property_count: 6
  slug: mistral-extractedimage
- name: FileList
  property_count: 3
  slug: mistral-file-list
- name: Mistral File
  property_count: 8
  slug: mistral-file
- name: FileList
  property_count: 3
  slug: mistral-filelist
- name: FimCompletionRequest
  property_count: 10
  slug: mistral-fim-completion-request
- name: FimCompletionResponse
  property_count: 6
  slug: mistral-fim-completion-response
- name: FimCompletionStreamResponse
  property_count: 5
  slug: mistral-fim-completion-stream-response
- name: FimCompletionRequest
  property_count: 10
  slug: mistral-fimcompletionrequest
- name: FimCompletionResponse
  property_count: 6
  slug: mistral-fimcompletionresponse
- name: FimCompletionStreamResponse
  property_count: 5
  slug: mistral-fimcompletionstreamresponse
- name: FineTuningJobList
  property_count: 2
  slug: mistral-fine-tuning-job-list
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
- name: GetBudgetResponse
  property_count: 2
  slug: mistral-get-budget-response
- name: GetSubscriptionResponse
  property_count: 4
  slug: mistral-get-subscription-response
- name: GrepRequest
  property_count: 5
  slug: mistral-grep-request
- name: GroupWorkspaceAssignmentsOut
  property_count: 4
  slug: mistral-group-workspace-assignments-out
- name: Hyperparameters
  property_count: 6
  slug: mistral-hyperparameters
- name: ImportDatasetFromSpansRequest
  property_count: 2
  slug: mistral-import-dataset-from-spans-request
- name: IngestDocumentsResponse
  property_count: 3
  slug: mistral-ingest-documents-response
- name: Integration
  property_count: 4
  slug: mistral-integration
- name: Library
  property_count: 16
  slug: mistral-library
- name: ListBatchJobsResponse
  property_count: 3
  slug: mistral-list-batch-jobs-response
- name: ListDocumentsResponse
  property_count: 2
  slug: mistral-list-documents-response
- name: ListLibrariesResponse
  property_count: 3
  slug: mistral-list-libraries-response
- name: ListOptimizationTrialsResponse
  property_count: 1
  slug: mistral-list-optimization-trials-response
- name: ListOptimizationsResponse
  property_count: 1
  slug: mistral-list-optimizations-response
- name: ListSharingResponse
  property_count: 1
  slug: mistral-list-sharing-response
- name: ManagedIndexResponse
  property_count: 9
  slug: mistral-managed-index-response
- name: Message
  property_count: 4
  slug: mistral-message
- name: ModelConversation
  property_count: 12
  slug: mistral-model-conversation
- name: ModelList
  property_count: 2
  slug: mistral-model-list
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
  slug: mistral-moderation-request
- name: ModerationResponse
  property_count: 3
  slug: mistral-moderation-response
- name: ModerationRequest
  property_count: 2
  slug: mistral-moderationrequest
- name: ModerationResponse
  property_count: 3
  slug: mistral-moderationresponse
- name: ModerationResult
  property_count: 2
  slug: mistral-moderationresult
- name: NavigateRequest
  property_count: 6
  slug: mistral-navigate-request
- name: OcrRequest
  property_count: 6
  slug: mistral-ocr-request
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
- name: OptimizationDetail
  property_count: 22
  slug: mistral-optimization-detail
- name: OrganizationAdminUsersOUT
  property_count: 5
  slug: mistral-organization-admin-users-out
- name: OrganizationInviteIN
  property_count: 10
  slug: mistral-organization-invite-in
- name: OrganizationMemberCreate
  property_count: 8
  slug: mistral-organization-member-create
- name: PageDimensions
  property_count: 2
  slug: mistral-pagedimensions
- name: Pipeline
  property_count: 11
  slug: mistral-pipeline
- name: PipelinesResponse
  property_count: 1
  slug: mistral-pipelines-response
- name: ProcessingStatus
  property_count: 3
  slug: mistral-processing-status
- name: Project
  property_count: 12
  slug: mistral-project
- name: Projects
  property_count: 1
  slug: mistral-projects
- name: ReadRequest
  property_count: 5
  slug: mistral-read-request
- name: SearchRequest
  property_count: 1
  slug: mistral-search-request
- name: Segment
  property_count: 5
  slug: mistral-segment
- name: SharingDelete
  property_count: 3
  slug: mistral-sharing-delete
- name: SharingRequest
  property_count: 4
  slug: mistral-sharing-request
- name: Sharing
  property_count: 6
  slug: mistral-sharing
- name: SpeechRequest
  property_count: 12
  slug: mistral-speech-request
- name: SpeechStreamAudioDelta
  property_count: 2
  slug: mistral-speech-stream-audio-delta
- name: SpeechStreamDone
  property_count: 2
  slug: mistral-speech-stream-done
- name: SpeechStreamEventTypes
  property_count: 0
  slug: mistral-speech-stream-event-types
- name: StreamChoice
  property_count: 3
  slug: mistral-streamchoice
- name: Tool
  property_count: 2
  slug: mistral-tool
- name: ToolCall
  property_count: 3
  slug: mistral-toolcall
- name: TrainingJobList
  property_count: 2
  slug: mistral-training-job-list
- name: TrainingJob
  property_count: 8
  slug: mistral-training-job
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
  slug: mistral-transcription-request
- name: TranscriptionResponse
  property_count: 5
  slug: mistral-transcription-response
- name: TranscriptionStreamEvents
  property_count: 2
  slug: mistral-transcription-stream-events
- name: TranscriptionRequest
  property_count: 8
  slug: mistral-transcriptionrequest
- name: TranscriptionResponse
  property_count: 5
  slug: mistral-transcriptionresponse
- name: UpdateAgentRequest
  property_count: 11
  slug: mistral-update-agent-request
- name: UpdateDatasetRecordPayloadRequest
  property_count: 1
  slug: mistral-update-dataset-record-payload-request
- name: UpdateDatasetRecordPropertiesRequest
  property_count: 1
  slug: mistral-update-dataset-record-properties-request
- name: UpdateDocumentRequest
  property_count: 3
  slug: mistral-update-document-request
- name: UpdateHTTPConnectorRequest
  property_count: 7
  slug: mistral-update-httpconnector-request
- name: UpdateLibraryRequest
  property_count: 2
  slug: mistral-update-library-request
- name: UpdateModelRequest
  property_count: 2
  slug: mistral-update-model-request
- name: UpdatePipelineRequest
  property_count: 5
  slug: mistral-update-pipeline-request
- name: UpdateModelRequest
  property_count: 2
  slug: mistral-updatemodelrequest
- name: UsageOUTJSON
  property_count: 19
  slug: mistral-usage-outjson
- name: UsageQueryIN
  property_count: 21
  slug: mistral-usage-query-in
- name: UsageQueryOUT
  property_count: 3
  slug: mistral-usage-query-out
- name: Usage
  property_count: 3
  slug: mistral-usage
- name: VibeOrganizationStatsOUT
  property_count: 5
  slug: mistral-vibe-organization-stats-out
- name: VibeWorkByAgentStatsOUT
  property_count: 3
  slug: mistral-vibe-work-by-agent-stats-out
- name: VibeWorkByTimeStatsOUT
  property_count: 3
  slug: mistral-vibe-work-by-time-stats-out
- name: VibeWorkByUserStatsOUT
  property_count: 3
  slug: mistral-vibe-work-by-user-stats-out
- name: VibeWorkspaceStatsOUT
  property_count: 9
  slug: mistral-vibe-workspace-stats-out
- name: VoiceCreateRequest
  property_count: 10
  slug: mistral-voice-create-request
- name: VoiceListPage
  property_count: 2
  slug: mistral-voice-list-page
- name: VoiceListResponse
  property_count: 5
  slug: mistral-voice-list-response
- name: VoiceResponse
  property_count: 15
  slug: mistral-voice-response
- name: VoiceUpdateRequest
  property_count: 7
  slug: mistral-voice-update-request
- name: Word
  property_count: 4
  slug: mistral-word
- name: WorkspaceOUT
  property_count: 8
  slug: mistral-workspace-out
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
overview: 'Mistral AI publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 70 APIs, including Audio API, Batch Jobs API, Fine-Tuning Jobs API, and 67 more. Tagged areas include Embeddings, Machine Learning, Agents, OCR, and LLM.


  The Mistral AI catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Mistral AI''s developer surface includes support, authentication, documentation, getting-started guide, pricing, GitHub presence, developer portal, and 52 more developer resources.'
plans:
- name: Mistral AI Plans Pricing
  plan_count: 0
  slug: mistral-plans-pricing
random_paper: 4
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
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Mistral AI API Rules
  rule_count: 66
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 19
  slug: mistral-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 17.9
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.22
  coverage:
    artifact_dirs: 39
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 77.1
    developer_ergonomics: 58.7
    discoverability: 91.1
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.5
      total: 65
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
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
- kind: vulnerability-disclosure
  name: Mistral AI Vulnerability Disclosure
  slug: mistral-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: mistral-admin-create-spending-limit
  slug: mistral-admin-create-spending-limit
  url: https://artifacts.apis.io/mistral/skills/mistral-admin-create-spending-limit.md
- name: mistral-create-and-manage-trigger
  slug: mistral-create-and-manage-trigger
  url: https://artifacts.apis.io/mistral/skills/mistral-create-and-manage-trigger.md
- name: mistral-create-and-retrieve-user
  slug: mistral-create-and-retrieve-user
  url: https://artifacts.apis.io/mistral/skills/mistral-create-and-retrieve-user.md
- name: mistral-create-and-retrieve-webhook
  slug: mistral-create-and-retrieve-webhook
  url: https://artifacts.apis.io/mistral/skills/mistral-create-and-retrieve-webhook.md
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
