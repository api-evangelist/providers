---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Cohere Agentic Access
  operation_count: 44
  slug: cohere-agentic-access
  summary_line: 44 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: 'The Cohere Chat API enables developers to integrate large language model text generation capabilities into their applications through a conversational interface. It supports multi-turn conversations, '
  name: Cohere Chat API
  phrasing_intents:
  - id: chat
    intent: Chat with a model over v2
    question: How do I send a chat message to a Cohere model and get a full reply?
  - id: chatStream
    intent: Stream chat responses over v2
    question: Can I stream a model's chat response in real time?
  phrasing_ops: 2
  slug: chat-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Cohere Embed API generates vector embeddings from text and images, enabling semantic search, clustering, and classification use cases. It supports multilingual content and can process both text an
  name: Cohere Embed API
  phrasing_intents:
  - id: embed
    intent: Generate vector embeddings for text or images
    question: How do I turn a batch of search documents into vectors for semantic search?
  phrasing_ops: 1
  slug: embed-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Cohere Rerank API takes a query and a list of text documents and returns them ordered by relevance with assigned relevance scores. It is commonly used as a second-stage ranker in retrieval-augment
  name: Cohere Rerank API
  phrasing_intents:
  - id: rerank
    intent: Rerank documents by relevance to a query
    question: How do I rank a batch of documents against a search query?
  phrasing_ops: 1
  slug: rerank-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: 'The Cohere Classify API performs text classification by assigning labels to input text based on provided examples. It can be used for sentiment analysis, content moderation, topic categorization, and '
  name: Cohere Classify API
  phrasing_intents:
  - id: classify
    intent: Classify text into labeled categories
    question: How do I label a batch of customer messages as spam or not spam?
  phrasing_ops: 1
  slug: classify-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Cohere Embed Jobs API allows developers to create and manage batch embedding jobs for processing large volumes of text data asynchronously. Rather than embedding texts one at a time, developers ca
  name: Cohere Embed Jobs API
  phrasing_intents:
  - id: createEmbedJob
    intent: Embed a dataset
    question: How do I turn a dataset of text into vectors?
  - id: listEmbedJobs
    intent: List my embedding jobs
    question: Which embedding jobs have I run?
  - id: getEmbedJob
    intent: Check an embedding job
    question: Has my embedding job finished?
  - id: cancelEmbedJob
    intent: Cancel an embedding job
    question: Can I stop an embedding job that is still processing?
  phrasing_ops: 4
  slug: embed-jobs-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Cohere Datasets API provides endpoints for uploading, managing, and retrieving datasets used with other Cohere services such as fine-tuning and embed jobs. Developers can create datasets from file
  name: Cohere Datasets API
  phrasing_intents:
  - id: createDataset
    intent: Upload a dataset
    question: How do I upload training data for my model?
  - id: listDatasets
    intent: List my datasets
    question: Which datasets have I uploaded?
  - id: getDataset
    intent: Get a dataset's details
    question: What are the details of one dataset?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: getDatasetUsage
    intent: Get dataset usage
    question: How much dataset storage has my organization used?
  phrasing_ops: 5
  slug: datasets-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Cohere Models API allows developers to list and retrieve information about available Cohere models, including the Command, Embed, and Rerank model families. It provides details such as model names
  name: Cohere Models API
  phrasing_intents:
  - id: listModels
    intent: List models available for chat
    question: Which models can I use for chat?
  - id: getModel
    intent: Get details of one model
    question: What context length and tokenizer does a model use?
  phrasing_ops: 2
  slug: models-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Cohere Tokenize API splits input text into tokens using the tokenizer associated with a specified model. It returns both the token strings and their corresponding token IDs. This is useful for und
  name: Cohere Tokenize API
  phrasing_intents:
  - id: tokenize
    intent: Tokenize text into tokens and IDs
    question: How do I split a prompt into tokens for a model?
  phrasing_ops: 1
  slug: tokenize-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Cohere Detokenize API converts a sequence of token IDs back into their corresponding text string using the tokenizer for a specified model. It is the inverse operation of the Tokenize API and is u
  name: Cohere Detokenize API
  phrasing_intents:
  - id: detokenize
    intent: Convert token IDs back to text
    question: How do I turn a list of token IDs back into readable text?
  phrasing_ops: 1
  slug: detokenize-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Batches API from Cohere, for batches.
  name: Cohere Batches API
  phrasing_intents:
  - id: batches_create
    intent: Submit a batch job
    question: How do I run a large number of requests against a model in one batch?
  - id: batches_list
    intent: List my batch jobs
    question: Which batch jobs have I submitted?
  - id: batches_retrieve
    intent: Get a batch job
    question: What is the status of a batch job I submitted?
  - id: batches_cancel
    intent: Cancel a batch job
    question: Can I stop a batch job that is still running?
  phrasing_ops: 4
  slug: cohere-batches-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Check Api Key API from Cohere, for check api key.
  name: Cohere Check Api Key API
  phrasing_intents:
  - id: checkAPIKey
    intent: Check that an API key is valid and active
    question: Is my API key still valid and active?
  phrasing_ops: 1
  slug: cohere-check-api-key-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Connectors API from Cohere, for connectors.
  name: Cohere Connectors API
  phrasing_intents:
  - id: connectors_list
    intent: List connectors
    question: Which connectors are registered for my account?
  - id: connectors_create
    intent: Create a connector
    question: How do I register a new connector for my data source?
  - id: connectors_get
    intent: Get a connector
    question: What URL and settings does a specific connector use?
  - id: connectors_update
    intent: Update a connector
    question: Can I change the URL a connector fetches from?
  - id: connectors_delete
    intent: Delete a connector
    question: How do I remove a connector I no longer use?
  - id: connectors_oAuthAuthorize
    intent: Authorize a connector with OAuth
    question: How do I connect a connector to an OAuth app?
  phrasing_ops: 6
  slug: cohere-connectors-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The embedJobs API from Cohere, for embedjobs.
  name: Cohere Embed Jobs API
  phrasing_intents:
  - id: embedJobs_create
    intent: Launch an embedding job
    question: How do I embed a large batch of text into vectors?
  - id: embedJobs_list
    intent: List my embedding jobs
    question: Which embedding jobs have I launched?
  - id: embedJobs_get
    intent: Get an embedding job
    question: What is the status of one of my embedding jobs?
  - id: embedJobs_cancel
    intent: Cancel an embedding job
    question: Can I stop an embed job that is still running?
  phrasing_ops: 4
  slug: cohere-embedjobs-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The /finetuning API from Cohere, for /finetuning.
  name: Cohere /finetuning API
  phrasing_intents:
  - id: finetuning_ListFinetunedModels
    intent: List my fine-tuned models
    question: Which fine-tuned models have I trained?
  - id: finetuning_CreateFinetunedModel
    intent: Train and deploy a fine-tuned model
    question: How do I train a new model on my dataset?
  - id: finetuning_UpdateFinetunedModel
    intent: Update a fine-tuned model
    question: Can I rename a fine-tuned model after it's created?
  - id: finetuning_GetFinetunedModel
    intent: Get a fine-tuned model
    question: What settings and status does a particular fine-tuned model have?
  - id: finetuning_DeleteFinetunedModel
    intent: Delete a fine-tuned model
    question: How do I permanently remove a fine-tuned model?
  - id: finetuning_ListEvents
    intent: List a fine-tuned model's status history
    question: What status changes has my fine-tuned model gone through?
  - id: finetuning_ListTrainingStepMetrics
    intent: Get training metrics for a fine-tuned model
    question: What loss and accuracy did my fine-tuned model achieve at each training step?
  phrasing_ops: 7
  slug: cohere-finetuning-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Generate API from Cohere, for generate.
  name: Cohere Generate API
  phrasing_intents:
  - id: generate_stream
    intent: Generate text with the legacy generate endpoint
    question: Is the legacy generate endpoint still maintained?
  phrasing_ops: 1
  slug: cohere-generate-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Parse API from Cohere, for parse.
  name: Cohere Parse API
  phrasing_intents:
  - id: v2_parse
    intent: Parse an image document into structured text
    question: How do I turn a scanned receipt image into structured text?
  phrasing_ops: 1
  slug: cohere-parse-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The Summarize API from Cohere, for summarize.
  name: Cohere Summarize API
  phrasing_intents:
  - id: summarize
    intent: Summarize long text (legacy)
    question: Is the legacy text summarization endpoint still maintained?
  phrasing_ops: 1
  slug: cohere-summarize-api
- baseURL: https://api.cohere.com
  baseurl_source: declared
  description: The transcriptions API from Cohere, for transcriptions.
  name: Cohere Transcriptions API
  phrasing_intents:
  - id: transcriptions_create
    intent: Transcribe an audio file
    question: How do I turn an audio recording into text?
  phrasing_ops: 1
  slug: cohere-transcriptions-api
artifact_total: 89
asyncapis:
- description: 'AsyncAPI definition for Cohere''s HTTP+SSE streaming endpoints. Cohere''s streaming responses are NOT delivered via WebSockets. They are delivered as Server-Sent Events (SSE) over plain HTTPS, returned '
  name: Cohere Streaming API
  slug: cohere-asyncapi
collections:
- collection_type: open
  name: Cohere Chat API
  slug: open-cohere-chat-api
- collection_type: open
  name: Cohere Chat Classify API
  slug: open-cohere-classify-api
- collection_type: open
  name: Cohere Chat Datasets API
  slug: open-cohere-datasets-api
- collection_type: open
  name: Cohere Chat Detokenize API
  slug: open-cohere-detokenize-api
- collection_type: open
  name: Cohere Chat Embed API
  slug: open-cohere-embed-api
- collection_type: open
  name: Cohere Chat Embed Jobs API
  slug: open-cohere-embed-jobs-api
- collection_type: open
  name: Cohere Chat Models API
  slug: open-cohere-models-api
- collection_type: open
  name: Cohere Chat Rerank API
  slug: open-cohere-rerank-api
- collection_type: open
  name: Cohere Chat Tokenize API
  slug: open-cohere-tokenize-api
common:
- group: other
  href: https://artifacts.apis.io/cohere/capabilities/cohere-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cohere-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/cohere/rate-limits/cohere-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cohere-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cohere/finops/cohere-finops.yml
  title: ''
  type: FinOps
  url: finops/cohere-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cohere.com/pricing
- group: commercial
  href: https://artifacts.apis.io/cohere/plans/cohere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cohere-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.cohere.com/
- group: agent
  href: https://artifacts.apis.io/cohere/agentic-access/cohere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cohere-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cohere/security/cohere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cohere-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cohere/authentication/cohere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cohere-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://cohere.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cohere-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cohere-ai
- group: design
  href: https://artifacts.apis.io/cohere/json-ld/cohere-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cohere-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cohere/json-schema/cohere-chat-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cohere-chat-message-schema.json
- group: docs
  href: https://artifacts.apis.io/cohere/json-schema/cohere-embedding-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cohere-embedding-schema.json
- group: docs
  href: https://artifacts.apis.io/cohere/json-schema/cohere-model-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cohere-model-schema.json
- group: docs
  href: https://artifacts.apis.io/cohere/json-schema/cohere-dataset-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cohere-dataset-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cohere.com/llms.txt
description: Generates a text response to a user message and streams it down, token by token.
features:
- Command at $1/$2 per MTok input/output
- Command-light at $0.30/$0.60
- Command R at $0.50/$1.50
- Command R+ 08-2024 at $2.50/$10
- Command R+ 04-2024 at $3/$15
- Aya Expanse multilingual at $0.50/$1.50
- Embed v3 with English/multilingual
- Rerank for relevance scoring
- 'Production keys: 10K req/min Chat, 2K Embed, 10K Rerank'
- 'Trial keys: 20/min Chat, 100/min Embed'
- Connectors for RAG over data sources
- Tool use and function calling
- Compass for unstructured data search
- Available on AWS Bedrock, Azure, Oracle Cloud
- Fine-tuning for Command and Aya
- OpenAI-compatible Chat Completions endpoint
finops:
- has_sources: true
  method: generated
  name: Cohere Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: cohere-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cohere.png
json_schemas:
- name: Cohere Chat Message
  property_count: 5
  slug: cohere-chat-message
- name: ChatRequest
  property_count: 8
  slug: cohere-chatrequest
- name: ChatResponse
  property_count: 4
  slug: cohere-chatresponse
- name: Classification
  property_count: 7
  slug: cohere-classification
- name: ClassifyExample
  property_count: 2
  slug: cohere-classifyexample
- name: ClassifyRequest
  property_count: 5
  slug: cohere-classifyrequest
- name: ClassifyResponse
  property_count: 3
  slug: cohere-classifyresponse
- name: CreateDatasetRequest
  property_count: 6
  slug: cohere-createdatasetrequest
- name: CreateDatasetResponse
  property_count: 1
  slug: cohere-createdatasetresponse
- name: CreateEmbedJobRequest
  property_count: 6
  slug: cohere-createembedjobrequest
- name: CreateEmbedJobResponse
  property_count: 1
  slug: cohere-createembedjobresponse
- name: Cohere Dataset
  property_count: 11
  slug: cohere-dataset
- name: DatasetUsage
  property_count: 1
  slug: cohere-datasetusage
- name: DetokenizeRequest
  property_count: 2
  slug: cohere-detokenizerequest
- name: DetokenizeResponse
  property_count: 2
  slug: cohere-detokenizeresponse
- name: Cohere Embedding
  property_count: 4
  slug: cohere-embedding
- name: EmbedJob
  property_count: 9
  slug: cohere-embedjob
- name: EmbedRequest
  property_count: 6
  slug: cohere-embedrequest
- name: EmbedResponse
  property_count: 4
  slug: cohere-embedresponse
- name: Error
  property_count: 1
  slug: cohere-error
- name: ListDatasetsResponse
  property_count: 1
  slug: cohere-listdatasetsresponse
- name: ListEmbedJobsResponse
  property_count: 1
  slug: cohere-listembedjobsresponse
- name: ListModelsResponse
  property_count: 2
  slug: cohere-listmodelsresponse
- name: Message
  property_count: 4
  slug: cohere-message
- name: Cohere Model
  property_count: 6
  slug: cohere-model
- name: RerankRequest
  property_count: 5
  slug: cohere-rerankrequest
- name: RerankResponse
  property_count: 3
  slug: cohere-rerankresponse
- name: RerankResult
  property_count: 3
  slug: cohere-rerankresult
- name: StreamEvent
  property_count: 2
  slug: cohere-streamevent
- name: TokenizeRequest
  property_count: 2
  slug: cohere-tokenizerequest
- name: TokenizeResponse
  property_count: 3
  slug: cohere-tokenizeresponse
- name: Tool
  property_count: 2
  slug: cohere-tool
- name: ToolCall
  property_count: 3
  slug: cohere-toolcall
- name: Usage
  property_count: 2
  slug: cohere-usage
json_structures:
- name: Cohere Structure
  property_count: 0
  slug: cohere-structure
jsonld:
- class_count: 0
  name: Cohere Context
  property_count: 10
  slug: cohere-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cohere.com over HTTP.
  name: Cohere MCP Server
  slug: cohere
modified: '2026-09-16'
name: Cohere
nav: Providers
network: true
overview: 'Cohere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Chat API, Embed API, Rerank API, and 15 more. Tagged areas include Artificial Intelligence, Natural Language Processing, Embeddings, Vector Search, and LLM.


  The Cohere catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Cohere''s developer surface includes pricing, authentication, engineering blog, and 15 more developer resources.'
plans:
- name: Cohere Plans Pricing
  plan_count: 24
  slug: cohere-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Cohere Rate Limits
  slug: cohere-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Cohere — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: cohere-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Cohere — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: cohere-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.99
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 67.9
    developer_ergonomics: 23.8
    discoverability: 61.7
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cohere/cohere-2026-06-20T174719.png
security:
- kind: authentication
  name: Cohere Authentication
  slug: cohere-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cohere Domain Security
  slug: cohere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cohere
tags:
- Artificial Intelligence
- Natural Language Processing
- Embeddings
- Vector Search
- LLM
- Canada
- Foundation Models
website: https://www.cohere.com/
---
