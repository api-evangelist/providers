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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 54
  human_in_the_loop: 0
  name: Google Gemini Agentic Access
  operation_count: 86
  slug: google-gemini-agentic-access
  summary_line: 86 operations · 54 acting
api_count: 4
apis:
- description: Advanced reasoning and complex task handling.
  name: Gemini Pro API
  slug: gemini-pro-api
- description: Multimodal understanding of text and images.
  name: Gemini Pro Vision API
  slug: gemini-pro-vision-api
- description: Most capable model for highly complex tasks.
  name: Gemini Ultra API
  slug: gemini-ultra-api
- description: Generate text embedding vectors for semantic search, classification, clustering, and retrieval tasks using the gemini-embedding-001 model.
  name: Gemini Embedding API
  slug: gemini-embedding-api
- description: Low-latency real-time voice and video interactions with Gemini using WebSockets for streaming multimodal input and output.
  name: Gemini Live API
  slug: gemini-live-api
- description: Cache input tokens for repeated use across multiple requests to reduce costs and improve latency for large context workloads.
  name: Gemini Context Caching API
  slug: gemini-context-caching-api
- description: Customize Gemini model behavior for specific tasks using supervised fine-tuning with your own training data.
  name: Gemini Fine-Tuning API
  slug: gemini-fine-tuning-api
- description: Unified interface for interacting with Gemini models and agents providing a consistent way to manage multi-turn conversations and tool use.
  name: Gemini Interactions API
  slug: gemini-interactions-api
- description: Enterprise-grade access to Gemini models through Google Cloud Vertex AI with advanced features including grounding, safety filters, and regional endpoints.
  name: Vertex AI Gemini API
  slug: vertex-ai-gemini-api
- description: Generate and edit images using Google Imagen models on Vertex AI for high-quality image creation from text prompts.
  name: Vertex AI Imagen API
  slug: vertex-ai-imagen-api
- description: Enterprise real-time multimodal streaming API on Vertex AI for building low-latency voice and video AI agents.
  name: Vertex AI Gemini Live API
  slug: vertex-ai-gemini-live-api
- description: Generate text embeddings for semantic search and classification tasks using Google embedding models on Vertex AI.
  name: Vertex AI Text Embeddings API
  slug: vertex-ai-text-embeddings-api
- description: Access Gemini API capabilities through Firebase SDKs for mobile and web applications with built-in security and authentication.
  name: Firebase AI Logic API
  slug: firebase-ai-logic-api
- description: Python client library for the Gemini API.
  name: Gemini Python SDK
  slug: gemini-python-sdk
- description: Node.js client library for the Gemini API.
  name: Gemini Node.js SDK
  slug: gemini-node-js-sdk
- description: Go client library for the Gemini API, providing an interface for developers to integrate Google generative models into Go applications.
  name: Gemini Go SDK
  slug: gemini-go-sdk
- description: Java client library for the Gemini API, providing an interface for developers to integrate Google generative models into Java applications.
  name: Gemini Java SDK
  slug: gemini-java-sdk
- description: C# client library for the Gemini API, providing an interface for developers to integrate Google generative models into .NET applications.
  name: Gemini C# SDK
  slug: gemini-c-sdk
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The Gemini Auth Tokens API from Google Gemini — 1 operation(s) for gemini auth tokens.
  name: Google Gemini Gemini Auth Tokens API
  phrasing_intents:
  - id: generativelanguage.auth_tokens.create
    intent: Create a constrained chat token
    question: How do I create a token that limits how a bidirectional chat session behaves?
  phrasing_ops: 1
  slug: google-gemini-auth-tokens-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The Gemini Batches API from Google Gemini — 5 operation(s) for gemini batches.
  name: Google Gemini Gemini Batches API
  phrasing_intents:
  - id: generativelanguage.batches.get
    intent: Get a batch processing job
    question: Has my long-running batch processing job finished yet?
  - id: generativelanguage.batches.delete
    intent: Delete a batch processing job
    question: Can I delete a batch processing job I no longer need?
  - id: generativelanguage.batches.updateEmbedContentBatch
    intent: Update an embedding batch
    question: How do I change the priority of an embedding batch?
  - id: generativelanguage.batches.cancel
    intent: Cancel a batch processing job
    question: Can I cancel a batch that's still running?
  - id: generativelanguage.batches.list
    intent: List batch processing jobs
    question: Which embedding and generate-content batches have I submitted?
  - id: generativelanguage.batches.updateGenerateContentBatch
    intent: Update a generate-content batch
    question: How do I change the model a generate-content batch uses?
  phrasing_ops: 6
  slug: google-gemini-batches-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The Gemini Corpora API from Google Gemini — 5 operation(s) for gemini corpora.
  name: Google Gemini Gemini Corpora API
  phrasing_intents:
  - id: generativelanguage.corpora.list
    intent: List my corpora
    question: Which corpora have I created in Gemini?
  - id: generativelanguage.corpora.create
    intent: Create an empty corpus
    question: How do I create a new empty corpus for my data?
  - id: generativelanguage.corpora.delete
    intent: Delete a corpus
    question: How do I delete a corpus I no longer need?
  - id: generativelanguage.corpora.get
    intent: Get a corpus
    question: What are the details of one corpus?
  - id: generativelanguage.corpora.permissions.create
    intent: Grant someone access to a corpus
    question: How do I share a corpus with a colleague?
  - id: generativelanguage.corpora.permissions.list
    intent: List permissions on a corpus
    question: Who has access to a particular corpus?
  - id: generativelanguage.corpora.permissions.patch
    intent: Change a corpus permission's role
    question: Can I change the role a permission grants on a corpus?
  - id: generativelanguage.corpora.permissions.delete
    intent: Revoke a corpus permission
    question: How do I stop someone from accessing a corpus?
  phrasing_ops: 10
  slug: google-gemini-corpora-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The Gemini Dynamic API from Google Gemini — 2 operation(s) for gemini dynamic.
  name: Google Gemini Gemini Dynamic API
  phrasing_intents:
  - id: generativelanguage.dynamic.streamGenerateContent
    intent: Stream a model response to a dynamic conversation
    question: Can I stream a model's response to a dynamic conversation instead of waiting for the full answer?
  - id: generativelanguage.dynamic.generateContent
    intent: Generate a model response to a dynamic conversation
    question: How do I get a single model response to a dynamic conversation?
  phrasing_ops: 2
  slug: google-gemini-dynamic-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The Gemini Environments API from Google Gemini — 6 operation(s) for gemini environments.
  name: Google Gemini Gemini Environments API
  phrasing_intents:
  - id: generativelanguage.environments.list
    intent: List Gemini environments
    question: Which Gemini environments exist in my project?
  - id: generativelanguage.environments.delete
    intent: Delete a Gemini environment
    question: How do I delete a Gemini environment?
  - id: generativelanguage.environments.create
    intent: Create a Gemini environment
    question: How do I create a new Gemini environment?
  - id: generativelanguage.environments.get
    intent: Get a Gemini environment
    question: What are the details of a Gemini environment?
  - id: generativelanguage.environments.files.media.upload
    intent: Upload a file to a Gemini environment
    question: How do I upload a file into a Gemini environment's workspace?
  - id: generativelanguage.environments.files.media.download
    intent: Download a file from a Gemini environment
    question: How do I download a file from a Gemini environment?
  phrasing_ops: 6
  slug: google-gemini-environments-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The Gemini Files API from Google Gemini — 3 operation(s) for gemini files.
  name: Google Gemini Gemini Files API
  phrasing_intents:
  - id: generativelanguage.files.register
    intent: Register files for the File API
    question: How do I make files in Google Cloud Storage available to the File API?
  - id: generativelanguage.files.list
    intent: List files registered with the File API
    question: Which files have I registered with the File API?
  - id: generativelanguage.files.delete
    intent: Delete a registered file
    question: How do I remove a file from the File API?
  - id: generativelanguage.files.get
    intent: Get a registered file's metadata
    question: What metadata does the File API have for one of my files?
  phrasing_ops: 4
  slug: google-gemini-files-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The Gemini Media API from Google Gemini — 2 operation(s) for gemini media.
  name: Google Gemini Gemini Media API
  phrasing_intents:
  - id: generativelanguage.media.upload
    intent: Upload a file for the model to use
    question: How do I upload an audio or video file so the model can process it?
  - id: generativelanguage.media.uploadToFileSearchStore
    intent: Upload a file to a file search store
    question: How do I add a document to a file search store for retrieval?
  phrasing_ops: 2
  slug: google-gemini-media-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The Gemini Models API from Google Gemini — 20 operation(s) for gemini models.
  name: Google Gemini Gemini Models API
  phrasing_intents:
  - id: generativelanguage.models.generateText
    intent: Generate text from a prompt
    question: How do I get a model to write a story or answer a question from a prompt?
  - id: generativelanguage.models.list
    intent: List available text generation models
    question: Which Gemini models can I use for text generation?
  - id: generativelanguage.models.countTextTokens
    intent: Count tokens in text
    question: How many tokens does a given piece of text take up in a model?
  - id: generativelanguage.models.streamGenerateContent
    intent: Stream a model response
    question: Can I stream a model's answer piece by piece as it writes?
  - id: generativelanguage.models.batchEmbedText
    intent: Batch embed a list of texts
    question: Can I turn a batch of short texts into embedding vectors at once?
  - id: generativelanguage.models.get
    intent: Get a model's details
    question: What parameters and token limits does a specific model have?
  - id: generativelanguage.models.embedText
    intent: Embed a single text string
    question: How do I turn one sentence into an embedding vector?
  - id: generativelanguage.models.embedContent
    intent: Embed structured content
    question: Can I embed a chat message or document title as structured content?
  phrasing_ops: 20
  slug: google-gemini-models-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The CachedContents API from Google Gemini — 2 operation(s) for cachedcontents.
  name: Google Gemini Cached Contents API
  phrasing_intents:
  - id: generativelanguage.cachedContents.list
    intent: List cached content entries
    question: Which cached content entries have I stored for faster generation?
  - id: generativelanguage.cachedContents.create
    intent: Cache a model response for faster reuse
    question: How do I cache a model response so I can reuse it later?
  - id: generativelanguage.cachedContents.delete
    intent: Delete a cached content entry
    question: How do I remove a cached content entry I no longer need?
  - id: generativelanguage.cachedContents.patch
    intent: Extend the expiry of cached content
    question: Can I renew the expiry of cached content without recreating it?
  - id: generativelanguage.cachedContents.get
    intent: Get a cached content entry
    question: What content is stored in a particular cached content entry?
  phrasing_ops: 5
  slug: google-gemini-cachedcontents-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The FileSearchStores API from Google Gemini — 7 operation(s) for filesearchstores.
  name: Google Gemini File Search Stores API
  phrasing_intents:
  - id: generativelanguage.fileSearchStores.importFile
    intent: Import a file into a file search store
    question: How do I add a file from File Service into a file search store?
  - id: generativelanguage.fileSearchStores.get
    intent: Get a file search store
    question: What embedding model and size does a file search store use?
  - id: generativelanguage.fileSearchStores.delete
    intent: Delete a file search store
    question: Can I delete a file search store along with all its documents?
  - id: generativelanguage.fileSearchStores.list
    intent: List file search stores
    question: Which file search stores do I own?
  - id: generativelanguage.fileSearchStores.create
    intent: Create an empty file search store
    question: How do I create a new empty file search store?
  - id: generativelanguage.fileSearchStores.upload.operations.get
    intent: Check an upload import operation
    question: Has the long-running operation importing my file finished?
  - id: generativelanguage.fileSearchStores.documents.get
    intent: Get a document in a file search store
    question: What metadata is stored for one document in a file search store?
  - id: generativelanguage.fileSearchStores.documents.delete
    intent: Delete a document from a file search store
    question: Can I delete a document and all its chunks at once?
  phrasing_ops: 10
  slug: google-gemini-filesearchstores-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The GeneratedFiles API from Google Gemini — 2 operation(s) for generatedfiles.
  name: Google Gemini Generated Files API
  phrasing_intents:
  - id: generativelanguage.generatedFiles.list
    intent: List generated files
    question: Which generated files has my project created?
  - id: generativelanguage.generatedFiles.operations.get
    intent: Check a generated file operation
    question: Has a long-running operation on a generated file finished?
  phrasing_ops: 2
  slug: google-gemini-generatedfiles-api
- baseURL: https://generativelanguage.googleapis.com
  baseurl_source: declared
  description: The TunedModels API from Google Gemini — 12 operation(s) for tunedmodels.
  name: Google Gemini Tuned Models API
  phrasing_intents:
  - id: generativelanguage.tunedModels.transferOwnership
    intent: Transfer ownership of a tuned model
    question: How do I hand over a tuned model to someone else?
  - id: generativelanguage.tunedModels.batchGenerateContent
    intent: Batch generate content with a tuned model
    question: Can I send many prompts to a tuned model in one request?
  - id: generativelanguage.tunedModels.generateContent
    intent: Generate content with a tuned model
    question: How do I send a prompt to a tuned Gemini model and get a response?
  - id: generativelanguage.tunedModels.delete
    intent: Delete a tuned model
    question: How do I delete a tuned model I no longer need?
  - id: generativelanguage.tunedModels.get
    intent: Get a tuned model
    question: What are the details of a tuned model?
  - id: generativelanguage.tunedModels.patch
    intent: Update a tuned model
    question: Can I change the description or display name of a tuned model?
  - id: generativelanguage.tunedModels.asyncBatchEmbedContent
    intent: Batch embed content with a tuned model
    question: Can I embed many texts into vectors with a tuned model in one request?
  - id: generativelanguage.tunedModels.streamGenerateContent
    intent: Stream a tuned model's response
    question: Can I stream a tuned model's response token by token?
  phrasing_ops: 18
  slug: google-gemini-tunedmodels-api
artifact_total: 115
asyncapis:
- description: 'AsyncAPI specification describing Google Gemini''s real-time and streaming surface area: * The Live API bidirectional WebSocket service (BidiGenerateContent) used for low-latency multimodal voice, vide'
  name: Google Gemini Streaming and Live API
  slug: google-gemini-asyncapi
collections:
- collection_type: open
  name: Google Gemini API
  slug: open-google-gemini-api
- collection_type: open
  name: Google Gemini Content Generation API
  slug: open-google-gemini-content-generation-api
- collection_type: open
  name: Google Gemini Content Generation Embeddings API
  slug: open-google-gemini-embeddings-api
common:
- group: other
  title: ''
  type: AITransparency
  url: https://ai.google.dev/gemini-api/docs/image-generation
- group: other
  title: ''
  type: Subprocessors
  url: https://cloud.google.com/terms/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
- group: operate
  title: ''
  type: IncidentNotification
  url: https://cloud.google.com/terms/data-processing-addendum
- group: other
  title: ''
  type: NoticeAndAction
  url: https://support.google.com/legal/answer/3110420
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://policies.google.com/privacy
- group: build
  href: https://artifacts.apis.io/google-gemini/cli/google-gemini-cli.yml
  title: ''
  type: CLI
  url: cli/google-gemini-cli.yml
- group: auth
  href: https://artifacts.apis.io/google-gemini/security/google-gemini-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-gemini-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/google-gemini/overlays/google-gemini-auth-tokens-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-gemini-auth-tokens-api-phrasing-overlay.yaml
- group: auth
  title: ''
  type: TrustCenter
  url: https://cloud.google.com/trust-center
- group: auth
  title: ''
  type: Security
  url: https://cloud.google.com/security
- group: build
  title: ''
  type: SDKs
  url: https://cloud.google.com/sdk
- group: other
  title: ''
  type: Leadership
  url: https://cloud.google.com/products/management
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/release-notes
- group: design
  href: https://artifacts.apis.io/google-gemini/rules/google-gemini-rules.yml
  title: ''
  type: Spectral
  url: rules/google-gemini-rules.yml
- group: design
  href: https://artifacts.apis.io/google-gemini/rules/google-gemini-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-gemini-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-gemini/rules/google-gemini-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-gemini-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-gemini/json-ld/google-gemini-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-gemini-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-gemini/vocabulary/google-gemini-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-gemini-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-gemini/data-model/google-gemini-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-gemini-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-gemini/conventions/google-gemini-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-gemini-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://ai.google.dev/gemini-api/docs/deprecations
- group: design
  href: https://artifacts.apis.io/google-gemini/lifecycle/google-gemini-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-gemini-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-gemini/errors/google-gemini-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-gemini-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-gemini/errors/google-gemini-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-gemini-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-gemini/conformance/google-gemini-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-gemini-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-gemini/llms/google-gemini-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-gemini-llms.txt
- group: build
  href: https://artifacts.apis.io/google-gemini/mcp/google-gemini-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-gemini-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-gemini/mcp/google-gemini-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-gemini-mcp.yml
- group: other
  href: https://artifacts.apis.io/google-gemini/hosts/google-gemini-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-gemini-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-gemini/integrations/google-gemini-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-gemini-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/google-gemini/vendors/google-gemini-vendors.yml
  title: ''
  type: Vendors
  url: vendors/google-gemini-vendors.yml
- group: build
  href: https://artifacts.apis.io/google-gemini/packages/google-gemini-packages.yml
  title: ''
  type: Packages
  url: packages/google-gemini-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://firebase.google.com/docs/unity/setup.md.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: auth
  href: https://artifacts.apis.io/google-gemini/scopes/google-gemini-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-gemini-scopes.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
- group: operate
  href: https://artifacts.apis.io/google-gemini/rate-limits/google-gemini-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-gemini-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-gemini/finops/google-gemini-finops.yml
  title: ''
  type: FinOps
  url: finops/google-gemini-finops.yml
- group: commercial
  href: https://artifacts.apis.io/google-gemini/plans/google-gemini-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-gemini-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/google-gemini/capabilities/google-gemini-capability-edges.yml
  title: Google Gemini Business Capability Map
  type: CapabilityMap
  url: capabilities/google-gemini-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://google.dev
- group: agent
  href: https://artifacts.apis.io/google-gemini/agentic-access/google-gemini-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-gemini-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-gemini/security/google-gemini-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-gemini-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-gemini/authentication/google-gemini-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-gemini-authentication.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai.google.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: company
  title: ''
  type: Blog
  url: https://developers.googleblog.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google-gemini
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/google-dev
- group: operate
  title: ''
  type: Forums
  url: https://discuss.ai.google.dev/
- group: learn
  title: ''
  type: Cookbook
  url: https://github.com/google-gemini/cookbook
- group: other
  title: ''
  type: Google AI Studio
  url: https://aistudio.google.com/
- group: other
  title: ''
  type: Safety Guidance
  url: https://ai.google.dev/gemini-api/docs/safety-guidance
- group: other
  title: ''
  type: Vertex AI Studio
  url: https://cloud.google.com/generative-ai-studio
- group: docs
  title: ''
  type: Google Cloud Documentation
  url: https://docs.cloud.google.com/vertex-ai/generative-ai/docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google-gemini/gemini-skills
- group: company
  title: ''
  type: Website
  url: https://ai.google.dev/gemini-api
- group: commercial
  href: https://artifacts.apis.io/google-gemini/terms/google-gemini-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-gemini-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-gemini/privacy/google-gemini-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-gemini-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-gemini/eligibility/google-gemini-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-gemini-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-gemini/ai-preferences/google-gemini-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-gemini-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-gemini/data-license/google-gemini-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-gemini-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google-gemini/gemini-managed-agents-templates
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google-gemini/gemini-managed-agents-workshop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google-gemini/demolab
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google-gemini/gemini-api-cli
created: '2024-01-01'
description: Google's multimodal AI model APIs for text, image, audio, and video understanding.
finops:
- has_sources: true
  method: derived
  name: Google Gemini Finops
  primary_unit: hour
  service_category: ''
  slug: google-gemini-finops
  template: false
image: https://www.gstatic.com/lamda/images/gemini_sparkle_v002_d4735304ff6292a690345.svg
json_schemas:
- name: AuthToken
  property_count: 6
  slug: google-gemini-auth-token
- name: Blob
  property_count: 2
  slug: google-gemini-blob
- name: CachedContent
  property_count: 12
  slug: google-gemini-cached-content
- name: Candidate
  property_count: 6
  slug: google-gemini-candidate
- name: CitationMetadata
  property_count: 1
  slug: google-gemini-citationmetadata
- name: CitationSource
  property_count: 4
  slug: google-gemini-citationsource
- name: Content
  property_count: 2
  slug: google-gemini-content
- name: ContentEmbedding
  property_count: 1
  slug: google-gemini-contentembedding
- name: Corpus
  property_count: 4
  slug: google-gemini-corpus
- name: CreateEnvironmentRequest
  property_count: 7
  slug: google-gemini-create-environment-request
- name: CreateFileRequest
  property_count: 1
  slug: google-gemini-create-file-request
- name: CreateFileResponse
  property_count: 1
  slug: google-gemini-create-file-response
- name: CustomLongRunningOperation
  property_count: 5
  slug: google-gemini-custom-long-running-operation
- name: Document
  property_count: 8
  slug: google-gemini-document
- name: EmbedContentBatch
  property_count: 11
  slug: google-gemini-embed-content-batch
- name: EmbedContentRequest
  property_count: 6
  slug: google-gemini-embed-content-request
- name: EmbedContentRequest
  property_count: 4
  slug: google-gemini-embedcontentrequest
- name: EmbedContentResponse
  property_count: 1
  slug: google-gemini-embedcontentresponse
- name: Empty
  property_count: 0
  slug: google-gemini-empty
- name: Environment
  property_count: 13
  slug: google-gemini-environment
- name: ErrorResponse
  property_count: 1
  slug: google-gemini-errorresponse
- name: File
  property_count: 14
  slug: google-gemini-file
- name: FileSearchStore
  property_count: 9
  slug: google-gemini-file-search-store
- name: FileData
  property_count: 2
  slug: google-gemini-filedata
- name: FunctionCall
  property_count: 2
  slug: google-gemini-functioncall
- name: FunctionCallingConfig
  property_count: 2
  slug: google-gemini-functioncallingconfig
- name: FunctionDeclaration
  property_count: 3
  slug: google-gemini-functiondeclaration
- name: FunctionResponse
  property_count: 2
  slug: google-gemini-functionresponse
- name: GenerateAnswerRequest
  property_count: 6
  slug: google-gemini-generate-answer-request
- name: GenerateContentBatch
  property_count: 11
  slug: google-gemini-generate-content-batch
- name: GenerateContentRequest
  property_count: 12
  slug: google-gemini-generate-content-request
- name: GenerateContentResponse
  property_count: 6
  slug: google-gemini-generate-content-response
- name: Google Gemini Generate Content Schema
  property_count: 0
  slug: google-gemini-generate-content
- name: GenerateTextRequest
  property_count: 8
  slug: google-gemini-generate-text-request
- name: GenerateContentRequest
  property_count: 7
  slug: google-gemini-generatecontentrequest
- name: GenerateContentResponse
  property_count: 5
  slug: google-gemini-generatecontentresponse
- name: GenerationConfig
  property_count: 11
  slug: google-gemini-generationconfig
- name: GetEnvironmentFilesResponse
  property_count: 2
  slug: google-gemini-get-environment-files-response
- name: ImportFileRequest
  property_count: 3
  slug: google-gemini-import-file-request
- name: ListCachedContentsResponse
  property_count: 2
  slug: google-gemini-list-cached-contents-response
- name: ListCorporaResponse
  property_count: 2
  slug: google-gemini-list-corpora-response
- name: ListDocumentsResponse
  property_count: 2
  slug: google-gemini-list-documents-response
- name: ListEnvironmentsResponse
  property_count: 2
  slug: google-gemini-list-environments-response
- name: ListFileSearchStoresResponse
  property_count: 2
  slug: google-gemini-list-file-search-stores-response
- name: ListFilesResponse
  property_count: 2
  slug: google-gemini-list-files-response
- name: ListGeneratedFilesResponse
  property_count: 2
  slug: google-gemini-list-generated-files-response
- name: ListOperationsResponse
  property_count: 3
  slug: google-gemini-list-operations-response
- name: ListPermissionsResponse
  property_count: 2
  slug: google-gemini-list-permissions-response
- name: Model
  property_count: 13
  slug: google-gemini-model
- name: Operation
  property_count: 5
  slug: google-gemini-operation
- name: Part
  property_count: 5
  slug: google-gemini-part
- name: Permission
  property_count: 4
  slug: google-gemini-permission
- name: PromptFeedback
  property_count: 2
  slug: google-gemini-promptfeedback
- name: RegisterFilesRequest
  property_count: 1
  slug: google-gemini-register-files-request
- name: RegisterFilesResponse
  property_count: 1
  slug: google-gemini-register-files-response
- name: SafetyRating
  property_count: 3
  slug: google-gemini-safetyrating
- name: SafetySetting
  property_count: 2
  slug: google-gemini-safetysetting
- name: Tool
  property_count: 2
  slug: google-gemini-tool
- name: ToolConfig
  property_count: 1
  slug: google-gemini-toolconfig
- name: TunedModel
  property_count: 13
  slug: google-gemini-tuned-model
- name: UploadEnvironmentFileRequest
  property_count: 2
  slug: google-gemini-upload-environment-file-request
- name: UploadToFileSearchStoreRequest
  property_count: 4
  slug: google-gemini-upload-to-file-search-store-request
- name: UsageMetadata
  property_count: 4
  slug: google-gemini-usagemetadata
json_structures:
- name: Google Gemini Structure
  property_count: 0
  slug: google-gemini-structure
jsonld:
- class_count: 0
  name: Google Gemini Context
  property_count: 23
  slug: google-gemini-context
layout: provider
mcp_servers:
- description: Remote MCP server at gemini-api-docs-mcp.dev; 2 tools listed.
  name: Gemini Docs MCP Server
  slug: gemini-docs-mcp-server
modified: '2026-09-16'
name: Google Gemini
nav: Providers
network: true
overview: 'Google Gemini publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Gemini Auth Tokens API, Gemini Batches API, Gemini Corpora API, and 27 more. Tagged areas include AI Agents, Artificial Intelligence, Code Generation, Embeddings, and Generative AI.


  The Google Gemini catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Google Gemini''s developer surface includes CLI, documentation, changelog, getting-started guide, pricing, authentication, engineering blog, and 62 more developer resources.'
plans:
- name: Google Gemini Plans Pricing
  plan_count: 11
  slug: google-gemini-plans-pricing
- name: Google Gemini Price Estimates
  plan_count: 0
  slug: google-gemini-price-estimates
random_paper: 35
rate_limits:
- limit_count: 7
  name: Google Gemini Rate Limits
  slug: google-gemini-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Google Gemini — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: google-gemini-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Gemini — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-gemini-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Google Gemini API Rules
  rule_count: 69
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 12
  slug: google-gemini-rules
scopes:
- name: Google Gemini Scopes
  scope_count: 1
  slug: google-gemini-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 75.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.83
      facet: regulatory
      mean: 17.9
      score: 63.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 68.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.31
  coverage:
    artifact_dirs: 51
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.1
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 78.4
    discoverability: 65.0
    operational_transparency: 57.1
  previous_composite: 65.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 63.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/google-gemini/google-gemini-2026-06-20T182205.png
security:
- kind: authentication
  name: Google Gemini Authentication
  slug: google-gemini-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Google Gemini Domain Security
  slug: google-gemini-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Gemini Vulnerability Disclosure
  slug: google-gemini-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: gemini-api-dev
  slug: gemini-api-dev
- name: gemini-interactions-api
  slug: gemini-interactions-api
- name: gemini-live-api-dev
  slug: gemini-live-api-dev
slug: google-gemini
tags:
- AI Agents
- Artificial Intelligence
- Code Generation
- Embeddings
- Generative AI
- Image Generation
- LLM
- Machine Learning
- Multi-Modal
- Real-Time
- Foundation Models
- Agents
- Audio Understanding
- Batch Processing
- Deep Research
- Document Understanding
- Function Calling
- Structured Output
- Text-to-Speech
- Video Generation
- Video Understanding
website: https://google.dev
---
