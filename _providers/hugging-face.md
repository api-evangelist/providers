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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Hugging Face Agentic Access
  operation_count: 68
  slug: hugging-face-agentic-access
  summary_line: 68 operations · 35 acting
api_count: 7
apis:
- baseURL: https://router.huggingface.co
  baseurl_source: contract
  description: OpenAI-compatible chat completion endpoints
  name: Hugging Face Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Get a chat completion via the inference router
    question: Can I send chat messages to a Hub model and have the request routed to the best inference provider automatically?
  phrasing_ops: 1
  slug: hugging-face-chat-completions-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Image classification, object detection, and segmentation tasks
  name: Hugging Face Computer Vision API
  phrasing_intents:
  - id: imageClassification
    intent: Classify an image into categories
    question: Can I find out what an image shows by sending its URL to an image classification model?
  - id: objectDetection
    intent: Detect objects and bounding boxes in an image
    question: Can a Hugging Face model find every object in a photo and tell me where each one is?
  phrasing_ops: 2
  slug: hugging-face-computer-vision-api
- baseURL: https://datasets-server.huggingface.co
  baseurl_source: contract
  description: Row-level data access and preview endpoints
  name: Hugging Face Data Access API
  phrasing_intents:
  - id: getFirstRows
    intent: Preview the first rows of a dataset split
    question: Can I peek at the first hundred rows of a dataset split to see what the data looks like?
  - id: getRows
    intent: Page through rows of a dataset split
    question: Can I fetch rows from the middle of a dataset split by offset instead of only the beginning?
  phrasing_ops: 2
  slug: hugging-face-data-access-api
- baseURL: https://datasets-server.huggingface.co
  baseurl_source: contract
  conformant_ops: 1
  description: Dataset validity and structure endpoints
  name: Hugging Face Dataset Info API
  phrasing_intents:
  - id: isValid
    intent: Check if a dataset works in the Dataset Viewer
    question: Is a given dataset processed and available for preview, search and filtering in the Dataset Viewer?
  - id: getSplits
    intent: List a dataset's subsets and splits
    question: What subsets and train/test/validation splits does a dataset have?
  phrasing_ops: 2
  slug: hugging-face-dataset-info-api
- baseURL: https://huggingface.co/api
  baseurl_source: contract
  conformant_ops: 0
  description: Operations for managing and querying datasets on the Hub
  name: Hugging Face Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: Search datasets on the Hub
    question: Can I search the Hugging Face Hub for datasets by keyword, author or tag?
  - id: getDataset
    intent: Get details about one dataset
    question: What does the Hub know about a specific dataset repository, like its card, tags and files?
  - id: getDatasetParquet
    intent: List a dataset's auto-converted Parquet files
    question: Where are the Parquet conversions of a Hub dataset repository stored?
  - id: listDatasetTags
    intent: List dataset tags grouped by type
    question: What task categories, languages and size categories can datasets be tagged with?
  phrasing_ops: 4
  slug: hugging-face-datasets-api
- baseURL: https://router.huggingface.co
  baseurl_source: contract
  description: Text embedding endpoints
  name: Hugging Face Embeddings API
  phrasing_intents:
  - id: createEmbeddings
    intent: Create text embedding vectors
    question: Can I turn sentences into dense vectors for semantic search with a Hugging Face embedding model?
  phrasing_ops: 1
  slug: hugging-face-embeddings-api
- baseURL: https://datasets-server.huggingface.co
  baseurl_source: contract
  description: Parquet files, size, statistics, and metadata
  name: Hugging Face Files & Metadata API
  phrasing_intents:
  - id: getParquetFiles
    intent: List Parquet files via the Dataset Viewer
    question: Can the Dataset Viewer tell me which Parquet files a dataset was converted into, per subset and split?
  - id: getDatasetSize
    intent: Get a dataset's row count and byte size
    question: How many rows and bytes does a dataset have in total and per split?
  - id: getStatistics
    intent: Get column statistics for a dataset split
    question: Can I see distributions, means and null counts for the columns of a dataset split?
  - id: getCroissantMetadata
    intent: Get a dataset's Croissant metadata
    question: Can I get schema.org-compatible Croissant metadata describing an ML dataset?
  phrasing_ops: 4
  slug: hugging-face-files-metadata-api
- baseURL: https://router.huggingface.co
  baseurl_source: contract
  description: Text-to-image generation
  name: Hugging Face Image Generation API
  phrasing_intents:
  - id: createImageGeneration
    intent: Generate images from a text prompt
    question: Can I create images from a text description with a diffusion model through Hugging Face inference providers?
  phrasing_ops: 1
  slug: hugging-face-image-generation-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Server and model information
  name: Hugging Face Info API
  phrasing_intents:
  - id: listModels
    intent: Show the model loaded on a TGI server
    question: Which model is currently loaded on my Text Generation Inference server?
  - id: getInfo
    intent: Get TGI server version and model metadata
    question: What version, commit SHA and Docker label is my TGI server running?
  - id: healthCheck
    intent: Check whether a TGI server is ready
    question: Is my TGI server up with the model loaded and ready to serve requests?
  - id: getMetrics
    intent: Scrape TGI Prometheus metrics
    question: Can I scrape queue size and token throughput from a TGI server with Prometheus?
  - id: tokenize
    intent: Tokenize text with the loaded model's tokenizer
    question: How many tokens does a piece of text become with the model loaded on TGI?
  phrasing_ops: 5
  slug: hugging-face-info-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Tasks involving multiple modalities
  name: Hugging Face Multimodal API
  phrasing_intents:
  - id: textToImage
    intent: Generate an image with a chosen Hub model
    question: Can I send a prompt to a specific diffusion model by its Hub ID and get an image back?
  phrasing_ops: 1
  slug: hugging-face-multimodal-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: NLP tasks including text generation, classification, and translation
  name: Hugging Face Natural Language Processing API
  phrasing_intents:
  - id: runInference
    intent: Run inference on any Hub model
    question: Can I call any model hosted on the Hub with a generic inference request?
  - id: runPipelineInference
    intent: Run inference by task with a recommended model
    question: Can I name just a task like summarization and let Hugging Face pick the best model?
  - id: textGeneration
    intent: Continue a prompt with a language model
    question: Can I generate text from a prompt with a specific Hub model and control temperature and top_p?
  - id: textClassification
    intent: Classify text, such as sentiment
    question: Can I tell whether a review is positive or negative with a sentiment model?
  - id: questionAnswering
    intent: Extract an answer from a context passage
    question: Can a model pull the answer to a question out of a passage I provide?
  - id: summarization
    intent: Summarize a long text
    question: Can I shorten a long article into a brief summary with a Hub model?
  - id: translation
    intent: Translate text between languages
    question: Can I translate a sentence into another language with a translation model?
  - id: fillMask
    intent: Fill a masked word in a sentence
    question: Can a model guess the missing word where I put a [MASK] token?
  phrasing_ops: 11
  slug: hugging-face-natural-language-processing-api
- baseURL: https://huggingface.co/api
  baseurl_source: contract
  description: General repository management operations
  name: Hugging Face Repos API
  phrasing_intents:
  - id: createRepo
    intent: Create a model, dataset or Space repo
    question: How do I create a new model or dataset repository on the Hub through the API?
  - id: deleteRepo
    intent: Delete a repository from the Hub
    question: Can I delete a model, dataset or Space repository from the Hub?
  - id: updateRepoSettings
    intent: Change a repo's visibility or gating
    question: Can I switch an existing repository from public to private?
  phrasing_ops: 3
  slug: hugging-face-repos-api
- baseURL: https://datasets-server.huggingface.co
  baseurl_source: contract
  description: Search and filter dataset contents
  name: Hugging Face Search & Filter API
  phrasing_intents:
  - id: searchRows
    intent: Full-text search rows in a dataset split
    question: Can I search the text columns of a dataset split for a word or phrase?
  - id: filterRows
    intent: Filter split rows with a WHERE clause
    question: Can I filter a dataset split with SQL-like conditions such as label = 1?
  phrasing_ops: 2
  slug: hugging-face-search-filter-api
- baseURL: https://huggingface.co/api
  baseurl_source: contract
  conformant_ops: 1
  description: Operations for managing and querying Spaces on the Hub
  name: Hugging Face Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: Search Spaces on the Hub
    question: Can I search Hugging Face Spaces for demos by keyword?
  - id: getSpace
    intent: Get details about one Space
    question: What SDK, hardware and files does a specific Space use?
  phrasing_ops: 2
  slug: hugging-face-spaces-api
- baseURL: https://huggingface.co/api
  baseurl_source: contract
  description: User account and organization management
  name: Hugging Face Users API
  phrasing_intents:
  - id: whoami
    intent: Identify the authenticated Hub user
    question: Which Hugging Face account and organizations does my access token belong to?
  phrasing_ops: 1
  slug: hugging-face-users-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Endpoint audit logs (PRO feature)
  name: Hugging Face Audit Logs API
  slug: hugging-face-audit-logs-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Manage IP allowlists for endpoint access control
  name: Hugging Face CIDR Lists API
  slug: hugging-face-cidr-lists-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: List compute options and the geo regions they can be placed in
  name: Hugging Face Compute API
  slug: hugging-face-compute-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Manage custom domains for endpoints
  name: Hugging Face Custom Domains API
  slug: hugging-face-custom-domains-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Endpoint performance and usage metrics
  name: Hugging Face Metrics API
  slug: hugging-face-metrics-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Manage AWS PrivateLink services for private endpoint access
  name: Hugging Face Private Services API
  slug: hugging-face-private-services-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Speech recognition, audio classification, and text-to-speech tasks
  name: Hugging Face Audio API
  phrasing_intents:
  - id: automaticSpeechRecognition
    intent: Transcribe audio with a specific Hub model
    question: Can I send an audio clip straight to a particular speech recognition model on the Hub and get text back?
  - id: createTranscription
    intent: Transcribe an uploaded audio file
    question: Is there an audio transcriptions endpoint where I upload a file and pick the model?
  - id: createSpeech
    intent: Turn text into spoken audio
    question: Can I convert a paragraph of text into a spoken audio file with Hugging Face?
  phrasing_ops: 3
  slug: hugging-face-audio-api
- baseURL: https://router.huggingface.co
  baseurl_source: declared
  description: Manage dedicated inference endpoints
  name: Hugging Face Endpoints API
  phrasing_intents:
  - id: listEndpoints
    intent: List Inference Endpoints in a namespace
    question: Which Inference Endpoints are running under my account or organization?
  - id: createEndpoint
    intent: Deploy a new Inference Endpoint
    question: How do I deploy a model as a dedicated Inference Endpoint on Hugging Face?
  - id: getEndpoint
    intent: Get an Inference Endpoint's details
    question: What is the current status and URL of one of my Inference Endpoints?
  - id: updateEndpoint
    intent: Change an endpoint's model, hardware or scaling
    question: Can I swap the model on an existing endpoint without recreating it?
  - id: deleteEndpoint
    intent: Permanently delete an Inference Endpoint
    question: Can I permanently remove an endpoint and everything attached to it?
  - id: pauseEndpoint
    intent: Pause an endpoint to stop compute costs
    question: Can I stop paying for an endpoint's compute but keep its configuration for later?
  - id: resumeEndpoint
    intent: Resume a paused endpoint
    question: How do I bring a paused Inference Endpoint back online?
  - id: scaleToZero
    intent: Scale an endpoint down to zero replicas
    question: Can I scale an endpoint to zero replicas so it wakes up again when traffic arrives?
  phrasing_ops: 10
  slug: hugging-face-endpoints-api
- baseURL: https://huggingface.co/api
  baseurl_source: declared
  conformant_ops: 2
  description: Operations for managing and querying models on the Hub
  name: Hugging Face Models API
  phrasing_intents:
  - id: listModels
    intent: Search models on the Hub
    question: Can I search the Hugging Face Hub for models by keyword, task or library?
  - id: getModel
    intent: Get Hub details for one model repo
    question: What does the Hub know about a model repository, like its tags, files and downloads?
  - id: getModelRevision
    intent: Get a model's info at a specific revision
    question: Can I see what a model repo looked like at a particular branch, tag or commit?
  - id: listMetrics
    intent: List evaluation metrics on the Hub
    question: Which evaluation metrics are available on the Hub?
  - id: listModelTags
    intent: List model tags grouped by type
    question: What pipeline tags, libraries, languages and licenses can models be tagged with?
  - id: listModels
    intent: List models offered by inference providers
    question: Which models can I call through Hugging Face inference providers right now?
  - id: getModel
    intent: Get an inference provider model's info
    question: Is a particular model available for inference through the providers router?
  phrasing_ops: 7
  slug: hugging-face-models-api
- baseURL: https://router.huggingface.co
  baseurl_source: declared
  conformant_ops: 1
  description: Available cloud providers and hardware
  name: Hugging Face Providers API
  phrasing_intents:
  - id: listProviders
    intent: List cloud providers and regions for endpoints
    question: Which cloud providers and regions can I deploy Inference Endpoints to?
  phrasing_ops: 1
  slug: hugging-face-providers-api
- baseURL: https://router.huggingface.co
  baseurl_source: declared
  description: Text generation endpoints
  name: Hugging Face Text Generation API
  phrasing_intents:
  - id: createCompletion
    intent: Complete a prompt via the completions API
    question: Can I use the OpenAI-style completions format to get a model to finish a prompt?
  - id: generate
    intent: Generate text in one response on TGI
    question: Can I send a raw prompt to TGI's native generate route and get all the text back at once?
  - id: generateStream
    intent: Stream generated tokens over SSE
    question: Can I receive tokens incrementally over server-sent events while TGI generates?
  phrasing_ops: 3
  slug: hugging-face-text-generation-api
arazzos:
- description: Discover an available router model, confirm it exists, then run an OpenAI-compatible chat completion.
  name: Hugging Face Chat Completion with Model Discovery
  slug: hugging-face-chat-completion-with-model-discovery-workflow
- description: Identify the authenticated user, create a new repository, then set its visibility and gating.
  name: Hugging Face Create Repository and Configure
  slug: hugging-face-create-repo-and-configure-workflow
- description: Confirm a dataset supports filtering, resolve its split, then apply a SQL-like filter.
  name: Hugging Face Dataset Filter Rows
  slug: hugging-face-dataset-filter-rows-workflow
- description: Resolve a dataset split, full-text search within it, then pull column statistics.
  name: Hugging Face Dataset Search and Statistics
  slug: hugging-face-dataset-search-and-statistics-workflow
- description: Confirm a dataset on the Hub, read its size profile, then list its Parquet files.
  name: Hugging Face Dataset Size and Parquet Files
  slug: hugging-face-dataset-size-and-parquet-workflow
- description: Check a dataset is viewer-ready, list its splits, then preview the first rows.
  name: Hugging Face Dataset Validate and Preview
  slug: hugging-face-dataset-validate-and-preview-workflow
- description: Create a dedicated Inference Endpoint, then poll its status until it is running.
  name: Hugging Face Deploy Inference Endpoint and Wait
  slug: hugging-face-deploy-inference-endpoint-workflow
- description: Search Hub Spaces by SDK and query, then load the top Space's details.
  name: Hugging Face Discover a Space
  slug: hugging-face-discover-space-workflow
- description: Confirm an embedding model is available, then embed a query and a document for comparison.
  name: Hugging Face Embeddings Pair
  slug: hugging-face-embeddings-pair-workflow
- description: Find a text-generation model on the Hub, confirm it, then run hosted text generation.
  name: Hugging Face Grounded Text Generation
  slug: hugging-face-grounded-text-generation-workflow
- description: Search the Hub for a model, fetch its full record, then inspect a specific revision.
  name: Hugging Face Search and Inspect a Model
  slug: hugging-face-search-and-inspect-model-workflow
- description: Summarize a long document with one model, then translate the summary with another.
  name: Hugging Face Summarize Then Translate
  slug: hugging-face-summarize-then-translate-workflow
- description: Read a TGI server's info, tokenize a prompt to check its length, then generate text.
  name: Hugging Face TGI Inspect and Generate
  slug: hugging-face-tgi-inspect-and-generate-workflow
- description: Read an endpoint's current state, then pause it if running or resume it if paused.
  name: Hugging Face Toggle Inference Endpoint State
  slug: hugging-face-toggle-endpoint-state-workflow
artifact_total: 520
collections:
- collection_type: postman
  name: Hugging Face Dataset Viewer API
  slug: postman-hugging-face-dataset-viewer-api
- collection_type: postman
  name: Hugging Face Hub API
  slug: postman-hugging-face-hub-api
- collection_type: postman
  name: Hugging Face Inference API
  slug: postman-hugging-face-inference-api
- collection_type: postman
  name: Hugging Face Inference Endpoints API
  slug: postman-hugging-face-inference-endpoints-api
- collection_type: postman
  name: Hugging Face Inference Providers API
  slug: postman-hugging-face-inference-providers-api
- collection_type: postman
  name: Hugging Face Text Generation Inference API
  slug: postman-hugging-face-text-generation-inference-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio API
  slug: open-hugging-face-audio-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Chat API
  slug: open-hugging-face-chat-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Chat Completions API
  slug: open-hugging-face-chat-completions-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Computer Vision API
  slug: open-hugging-face-computer-vision-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Data Access API
  slug: open-hugging-face-data-access-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Dataset Info API
  slug: open-hugging-face-dataset-info-api
- collection_type: open
  name: Hugging Face Dataset Viewer API
  slug: open-hugging-face-dataset-viewer-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Datasets API
  slug: open-hugging-face-datasets-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Embeddings API
  slug: open-hugging-face-embeddings-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Endpoints API
  slug: open-hugging-face-endpoints-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Files & Metadata API
  slug: open-hugging-face-files-metadata-api
- collection_type: open
  name: Hugging Face Hub API
  slug: open-hugging-face-hub-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Image Generation API
  slug: open-hugging-face-image-generation-api
- collection_type: open
  name: Hugging Face Inference API
  slug: open-hugging-face-inference-api
- collection_type: open
  name: Hugging Face Inference Endpoints API
  slug: open-hugging-face-inference-endpoints-api
- collection_type: open
  name: Hugging Face Inference Providers API
  slug: open-hugging-face-inference-providers-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Info API
  slug: open-hugging-face-info-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Models API
  slug: open-hugging-face-models-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Multimodal API
  slug: open-hugging-face-multimodal-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Natural Language Processing API
  slug: open-hugging-face-natural-language-processing-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Providers API
  slug: open-hugging-face-providers-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Repos API
  slug: open-hugging-face-repos-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Search & Filter API
  slug: open-hugging-face-search-filter-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Spaces API
  slug: open-hugging-face-spaces-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Text Generation API
  slug: open-hugging-face-text-generation-api
- collection_type: open
  name: Hugging Face Text Generation Inference API
  slug: open-hugging-face-text-generation-inference-api
- collection_type: open
  name: Hugging Face Dataset Viewer Audio Users API
  slug: open-hugging-face-users-api
common:
- group: design
  href: https://artifacts.apis.io/hugging-face/rules/hugging-face-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hugging-face-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/rules/hugging-face-rules.yml
  title: ''
  type: Spectral
  url: rules/hugging-face-rules.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/rules/hugging-face-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hugging-face-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/json-ld/hugging-face-text-generation-inference-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hugging-face-text-generation-inference-context.jsonld
- group: design
  href: https://artifacts.apis.io/hugging-face/json-ld/hugging-face-inference-providers-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hugging-face-inference-providers-context.jsonld
- group: design
  href: https://artifacts.apis.io/hugging-face/json-ld/hugging-face-inference-endpoints-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hugging-face-inference-endpoints-context.jsonld
- group: design
  href: https://artifacts.apis.io/hugging-face/json-ld/hugging-face-inference-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hugging-face-inference-context.jsonld
- group: design
  href: https://artifacts.apis.io/hugging-face/json-ld/hugging-face-hub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hugging-face-hub-context.jsonld
- group: design
  href: https://artifacts.apis.io/hugging-face/json-ld/hugging-face-dataset-viewer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hugging-face-dataset-viewer-context.jsonld
- group: design
  href: https://artifacts.apis.io/hugging-face/vocabulary/hugging-face-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hugging-face-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hugging-face/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/data-model/hugging-face-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hugging-face-data-model.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/errors/hugging-face-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hugging-face-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/conformance/hugging-face-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hugging-face-conformance.yml
- group: other
  href: https://artifacts.apis.io/hugging-face/overlays/hugging-face-audio-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hugging-face-audio-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hugging-face/hosts/hugging-face-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hugging-face-hosts.yml
- group: build
  href: https://artifacts.apis.io/hugging-face/integrations/hugging-face-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hugging-face-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hugging-face/vendors/hugging-face-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hugging-face-vendors.yml
- group: build
  href: https://artifacts.apis.io/hugging-face/packages/hugging-face-packages.yml
  title: ''
  type: Packages
  url: packages/hugging-face-packages.yml
- group: commercial
  href: https://artifacts.apis.io/hugging-face/finops/hugging-face-finops.yml
  title: ''
  type: FinOps
  url: finops/hugging-face-finops.yml
- group: operate
  href: https://artifacts.apis.io/hugging-face/rate-limits/hugging-face-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hugging-face-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hugging-face/plans/hugging-face-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hugging-face-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://huggingface.co
- group: other
  href: https://artifacts.apis.io/hugging-face/capabilities/hugging-face-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/hugging-face-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/huggingface/dataset-viewer/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/huggingface/dataset-viewer/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/huggingface/dataset-viewer/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/huggingface/dataset-viewer/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/huggingface/dataset-viewer/blob/main/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/huggingface/dataset-viewer/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/hugging-face/agentic-access/hugging-face-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hugging-face-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hugging-face/security/hugging-face-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hugging-face-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hugging-face/security/hugging-face-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hugging-face-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hugging-face/authentication/hugging-face-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hugging-face-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hugging-face/overview
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-chat-completion-with-model-discovery-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-chat-completion-with-model-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-create-repo-and-configure-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-create-repo-and-configure-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-dataset-filter-rows-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-dataset-filter-rows-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-dataset-search-and-statistics-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-dataset-search-and-statistics-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-dataset-size-and-parquet-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-dataset-size-and-parquet-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-dataset-validate-and-preview-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-dataset-validate-and-preview-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-deploy-inference-endpoint-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-deploy-inference-endpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-discover-space-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-discover-space-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-embeddings-pair-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-embeddings-pair-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-grounded-text-generation-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-grounded-text-generation-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-search-and-inspect-model-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-search-and-inspect-model-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-summarize-then-translate-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-summarize-then-translate-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-tgi-inspect-and-generate-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-tgi-inspect-and-generate-workflow.yml
- group: design
  href: https://artifacts.apis.io/hugging-face/arazzo/hugging-face-toggle-endpoint-state-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/hugging-face-toggle-endpoint-state-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://huggingface.co
- group: docs
  title: ''
  type: Documentation
  url: https://huggingface.co/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://huggingface.co/inference/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://huggingface.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://huggingface.co/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://huggingface.co/changelog
- group: start
  title: ''
  type: Signup
  url: https://huggingface.co/signup
- group: start
  title: ''
  type: Login
  url: https://huggingface.co/login
- group: operate
  title: ''
  type: Support
  url: https://huggingface.co/support
- group: operate
  title: ''
  type: Contact
  url: https://huggingface.co/contact/sales
- group: operate
  title: ''
  type: Support
  url: https://discuss.huggingface.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/huggingface
- group: other
  title: ''
  type: X
  url: https://twitter.com/huggingface
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/huggingface
- group: operate
  title: ''
  type: Support
  url: https://huggingface.co/join/discord
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@HuggingFace
- group: operate
  title: ''
  type: StatusPage
  url: https://status.huggingface.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://huggingface.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://huggingface.co/privacy
- group: build
  title: ''
  type: SDKs
  url: https://huggingface.co/docs/huggingface_hub/index
- group: build
  title: ''
  type: SDKs
  url: https://huggingface.co/docs/huggingface.js/en/index
- group: docs
  href: https://artifacts.apis.io/hugging-face/json-schema/hugging-face-model-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hugging-face-model-schema.json
- group: docs
  href: https://artifacts.apis.io/hugging-face/json-schema/hugging-face-dataset-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hugging-face-dataset-schema.json
- group: docs
  href: https://artifacts.apis.io/hugging-face/json-schema/hugging-face-space-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hugging-face-space-schema.json
- group: docs
  href: https://artifacts.apis.io/hugging-face/json-schema/hugging-face-inference-endpoint-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hugging-face-inference-endpoint-schema.json
- group: docs
  href: https://artifacts.apis.io/hugging-face/json-schema/hugging-face-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hugging-face-user-schema.json
- group: design
  href: https://artifacts.apis.io/hugging-face/json-ld/hugging-face-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hugging-face-context.jsonld
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/huggingface/hf-mcp-server
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/skills
- group: other
  href: https://artifacts.apis.io/hugging-face/ai-catalog/hugging-face-ai-catalog.yml
  title: ''
  type: AICatalog
  url: ai-catalog/hugging-face-ai-catalog.yml
- group: commercial
  href: https://artifacts.apis.io/hugging-face/terms/hugging-face-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hugging-face-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hugging-face/privacy/hugging-face-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hugging-face-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hugging-face/eligibility/hugging-face-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hugging-face-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hugging-face/ai-preferences/hugging-face-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hugging-face-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hugging-face/data-license/hugging-face-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hugging-face-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/upskill
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/physics-intern-v0
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/agentcap
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/research-agent
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/physics-intern-claude-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/physics-intern-codex-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/peft
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/chat-ui
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/optimum-intel
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/paperswithcode
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/ai-deadlines
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/pwc-cli
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/context-course
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/physics-intern
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/s2-cli
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/dell-ai
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/mlclaw
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/swarmlab
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/funes-integrations
- group: agent
  title: ''
  type: AgentSkills
  url: https://huggingface.co/.well-known/agent-skills/index.json
created: '2024'
description: Hugging Face operates a platform where the machine‑learning community can create, host, and collaborate on models, datasets, and applications. It offers free public hosting and paid compute, storage, and enterprise solutions—including inference endpoints, GPU resources, and access controls—for teams and organizations building AI.
examples:
- key_count: 6
  name: Hugging Face Automaticspeechrecognition Example
  slug: hugging-face-automaticspeechrecognition-example
- key_count: 6
  name: Hugging Face Chatcompletions Example
  slug: hugging-face-chatcompletions-example
- key_count: 6
  name: Hugging Face Completions Example
  slug: hugging-face-completions-example
- key_count: 6
  name: Hugging Face Createchatcompletion Example
  slug: hugging-face-createchatcompletion-example
- key_count: 6
  name: Hugging Face Createcompletion Example
  slug: hugging-face-createcompletion-example
- key_count: 6
  name: Hugging Face Createembeddings Example
  slug: hugging-face-createembeddings-example
- key_count: 6
  name: Hugging Face Createendpoint Example
  slug: hugging-face-createendpoint-example
- key_count: 6
  name: Hugging Face Createimagegeneration Example
  slug: hugging-face-createimagegeneration-example
- key_count: 6
  name: Hugging Face Createrepo Example
  slug: hugging-face-createrepo-example
- key_count: 6
  name: Hugging Face Createspeech Example
  slug: hugging-face-createspeech-example
- key_count: 6
  name: Hugging Face Createtranscription Example
  slug: hugging-face-createtranscription-example
- key_count: 4
  name: Hugging Face Dataset Viewer Error Example
  slug: hugging-face-dataset-viewer-error-example
- key_count: 2
  name: Hugging Face Dataset Viewer Parquet Response Example
  slug: hugging-face-dataset-viewer-parquet-response-example
- key_count: 5
  name: Hugging Face Dataset Viewer Rows Response Example
  slug: hugging-face-dataset-viewer-rows-response-example
- key_count: 5
  name: Hugging Face Dataset Viewer Search Response Example
  slug: hugging-face-dataset-viewer-search-response-example
- key_count: 2
  name: Hugging Face Dataset Viewer Size Response Example
  slug: hugging-face-dataset-viewer-size-response-example
- key_count: 3
  name: Hugging Face Dataset Viewer Splits Response Example
  slug: hugging-face-dataset-viewer-splits-response-example
- key_count: 3
  name: Hugging Face Dataset Viewer Statistics Response Example
  slug: hugging-face-dataset-viewer-statistics-response-example
- key_count: 5
  name: Hugging Face Dataset Viewer Validity Response Example
  slug: hugging-face-dataset-viewer-validity-response-example
- key_count: 6
  name: Hugging Face Deleteendpoint Example
  slug: hugging-face-deleteendpoint-example
- key_count: 6
  name: Hugging Face Deleterepo Example
  slug: hugging-face-deleterepo-example
- key_count: 6
  name: Hugging Face Featureextraction Example
  slug: hugging-face-featureextraction-example
- key_count: 6
  name: Hugging Face Fillmask Example
  slug: hugging-face-fillmask-example
- key_count: 6
  name: Hugging Face Filterrows Example
  slug: hugging-face-filterrows-example
- key_count: 6
  name: Hugging Face Generate Example
  slug: hugging-face-generate-example
- key_count: 6
  name: Hugging Face Generatestream Example
  slug: hugging-face-generatestream-example
- key_count: 6
  name: Hugging Face Getcroissantmetadata Example
  slug: hugging-face-getcroissantmetadata-example
- key_count: 6
  name: Hugging Face Getdataset Example
  slug: hugging-face-getdataset-example
- key_count: 6
  name: Hugging Face Getdatasetparquet Example
  slug: hugging-face-getdatasetparquet-example
- key_count: 6
  name: Hugging Face Getdatasetsize Example
  slug: hugging-face-getdatasetsize-example
- key_count: 6
  name: Hugging Face Getendpoint Example
  slug: hugging-face-getendpoint-example
- key_count: 6
  name: Hugging Face Getendpointlogs Example
  slug: hugging-face-getendpointlogs-example
- key_count: 6
  name: Hugging Face Getendpointmetrics Example
  slug: hugging-face-getendpointmetrics-example
- key_count: 6
  name: Hugging Face Getfirstrows Example
  slug: hugging-face-getfirstrows-example
- key_count: 6
  name: Hugging Face Getinfo Example
  slug: hugging-face-getinfo-example
- key_count: 6
  name: Hugging Face Getmetrics Example
  slug: hugging-face-getmetrics-example
- key_count: 6
  name: Hugging Face Getmodel Example
  slug: hugging-face-getmodel-example
- key_count: 6
  name: Hugging Face Getmodelrevision Example
  slug: hugging-face-getmodelrevision-example
- key_count: 6
  name: Hugging Face Getparquetfiles Example
  slug: hugging-face-getparquetfiles-example
- key_count: 6
  name: Hugging Face Getrows Example
  slug: hugging-face-getrows-example
- key_count: 6
  name: Hugging Face Getspace Example
  slug: hugging-face-getspace-example
- key_count: 6
  name: Hugging Face Getsplits Example
  slug: hugging-face-getsplits-example
- key_count: 6
  name: Hugging Face Getstatistics Example
  slug: hugging-face-getstatistics-example
- key_count: 5
  name: Hugging Face Hub Create Repo Request Example
  slug: hugging-face-hub-create-repo-request-example
- key_count: 0
  name: Hugging Face Hub Dataset Info Example
  slug: hugging-face-hub-dataset-info-example
- key_count: 13
  name: Hugging Face Hub Dataset Summary Example
  slug: hugging-face-hub-dataset-summary-example
- key_count: 2
  name: Hugging Face Hub Error Example
  slug: hugging-face-hub-error-example
- key_count: 0
  name: Hugging Face Hub Model Info Example
  slug: hugging-face-hub-model-info-example
- key_count: 15
  name: Hugging Face Hub Model Summary Example
  slug: hugging-face-hub-model-summary-example
- key_count: 1
  name: Hugging Face Hub Repo Url Example
  slug: hugging-face-hub-repo-url-example
- key_count: 0
  name: Hugging Face Hub Space Info Example
  slug: hugging-face-hub-space-info-example
- key_count: 11
  name: Hugging Face Hub Space Summary Example
  slug: hugging-face-hub-space-summary-example
- key_count: 11
  name: Hugging Face Hub User Info Example
  slug: hugging-face-hub-user-info-example
- key_count: 6
  name: Hugging Face Imageclassification Example
  slug: hugging-face-imageclassification-example
- key_count: 2
  name: Hugging Face Inference Classification Result Example
  slug: hugging-face-inference-classification-result-example
- key_count: 5
  name: Hugging Face Inference Endpoints Create Endpoint Request Example
  slug: hugging-face-inference-endpoints-create-endpoint-request-example
- key_count: 8
  name: Hugging Face Inference Endpoints Endpoint Example
  slug: hugging-face-inference-endpoints-endpoint-example
- key_count: 4
  name: Hugging Face Inference Endpoints Endpoint Metrics Example
  slug: hugging-face-inference-endpoints-endpoint-metrics-example
- key_count: 2
  name: Hugging Face Inference Endpoints Error Example
  slug: hugging-face-inference-endpoints-error-example
- key_count: 4
  name: Hugging Face Inference Endpoints Provider Example
  slug: hugging-face-inference-endpoints-provider-example
- key_count: 3
  name: Hugging Face Inference Endpoints Update Endpoint Request Example
  slug: hugging-face-inference-endpoints-update-endpoint-request-example
- key_count: 2
  name: Hugging Face Inference Error Example
  slug: hugging-face-inference-error-example
- key_count: 1
  name: Hugging Face Inference Feature Extraction Request Example
  slug: hugging-face-inference-feature-extraction-request-example
- key_count: 1
  name: Hugging Face Inference Fill Mask Request Example
  slug: hugging-face-inference-fill-mask-request-example
- key_count: 4
  name: Hugging Face Inference Fill Mask Response Example
  slug: hugging-face-inference-fill-mask-response-example
- key_count: 3
  name: Hugging Face Inference Inference Request Example
  slug: hugging-face-inference-inference-request-example
- key_count: 0
  name: Hugging Face Inference Inference Response Example
  slug: hugging-face-inference-inference-response-example
- key_count: 2
  name: Hugging Face Inference Model Loading Response Example
  slug: hugging-face-inference-model-loading-response-example
- key_count: 3
  name: Hugging Face Inference Object Detection Result Example
  slug: hugging-face-inference-object-detection-result-example
- key_count: 18
  name: Hugging Face Inference Providers Chat Completion Request Example
  slug: hugging-face-inference-providers-chat-completion-request-example
- key_count: 6
  name: Hugging Face Inference Providers Chat Completion Response Example
  slug: hugging-face-inference-providers-chat-completion-response-example
- key_count: 6
  name: Hugging Face Inference Providers Chat Completion Stream Response Example
  slug: hugging-face-inference-providers-chat-completion-stream-response-example
- key_count: 8
  name: Hugging Face Inference Providers Completion Request Example
  slug: hugging-face-inference-providers-completion-request-example
- key_count: 5
  name: Hugging Face Inference Providers Completion Response Example
  slug: hugging-face-inference-providers-completion-response-example
- key_count: 5
  name: Hugging Face Inference Providers Completion Stream Response Example
  slug: hugging-face-inference-providers-completion-stream-response-example
- key_count: 3
  name: Hugging Face Inference Providers Embedding Request Example
  slug: hugging-face-inference-providers-embedding-request-example
- key_count: 4
  name: Hugging Face Inference Providers Embedding Response Example
  slug: hugging-face-inference-providers-embedding-response-example
- key_count: 1
  name: Hugging Face Inference Providers Error Example
  slug: hugging-face-inference-providers-error-example
- key_count: 8
  name: Hugging Face Inference Providers Image Generation Request Example
  slug: hugging-face-inference-providers-image-generation-request-example
- key_count: 2
  name: Hugging Face Inference Providers Image Generation Response Example
  slug: hugging-face-inference-providers-image-generation-response-example
- key_count: 3
  name: Hugging Face Inference Providers Usage Example
  slug: hugging-face-inference-providers-usage-example
- key_count: 1
  name: Hugging Face Inference Question Answering Request Example
  slug: hugging-face-inference-question-answering-request-example
- key_count: 4
  name: Hugging Face Inference Question Answering Response Example
  slug: hugging-face-inference-question-answering-response-example
- key_count: 1
  name: Hugging Face Inference Sentence Similarity Request Example
  slug: hugging-face-inference-sentence-similarity-request-example
- key_count: 1
  name: Hugging Face Inference Speech Recognition Response Example
  slug: hugging-face-inference-speech-recognition-response-example
- key_count: 2
  name: Hugging Face Inference Summarization Request Example
  slug: hugging-face-inference-summarization-request-example
- key_count: 1
  name: Hugging Face Inference Summarization Response Example
  slug: hugging-face-inference-summarization-response-example
- key_count: 1
  name: Hugging Face Inference Text Classification Request Example
  slug: hugging-face-inference-text-classification-request-example
- key_count: 3
  name: Hugging Face Inference Text Generation Request Example
  slug: hugging-face-inference-text-generation-request-example
- key_count: 1
  name: Hugging Face Inference Text Generation Response Example
  slug: hugging-face-inference-text-generation-response-example
- key_count: 2
  name: Hugging Face Inference Text To Image Request Example
  slug: hugging-face-inference-text-to-image-request-example
- key_count: 1
  name: Hugging Face Inference Translation Request Example
  slug: hugging-face-inference-translation-request-example
- key_count: 1
  name: Hugging Face Inference Translation Response Example
  slug: hugging-face-inference-translation-response-example
- key_count: 2
  name: Hugging Face Inference Zero Shot Classification Request Example
  slug: hugging-face-inference-zero-shot-classification-request-example
- key_count: 3
  name: Hugging Face Inference Zero Shot Classification Response Example
  slug: hugging-face-inference-zero-shot-classification-response-example
- key_count: 6
  name: Hugging Face Isvalid Example
  slug: hugging-face-isvalid-example
- key_count: 6
  name: Hugging Face Listdatasets Example
  slug: hugging-face-listdatasets-example
- key_count: 6
  name: Hugging Face Listdatasettags Example
  slug: hugging-face-listdatasettags-example
- key_count: 6
  name: Hugging Face Listendpoints Example
  slug: hugging-face-listendpoints-example
- key_count: 6
  name: Hugging Face Listmetrics Example
  slug: hugging-face-listmetrics-example
- key_count: 6
  name: Hugging Face Listmodels Example
  slug: hugging-face-listmodels-example
- key_count: 6
  name: Hugging Face Listmodeltags Example
  slug: hugging-face-listmodeltags-example
- key_count: 6
  name: Hugging Face Listproviders Example
  slug: hugging-face-listproviders-example
- key_count: 6
  name: Hugging Face Listspaces Example
  slug: hugging-face-listspaces-example
- key_count: 6
  name: Hugging Face Objectdetection Example
  slug: hugging-face-objectdetection-example
- key_count: 6
  name: Hugging Face Pauseendpoint Example
  slug: hugging-face-pauseendpoint-example
- key_count: 6
  name: Hugging Face Questionanswering Example
  slug: hugging-face-questionanswering-example
- key_count: 6
  name: Hugging Face Resumeendpoint Example
  slug: hugging-face-resumeendpoint-example
- key_count: 6
  name: Hugging Face Runinference Example
  slug: hugging-face-runinference-example
- key_count: 6
  name: Hugging Face Runpipelineinference Example
  slug: hugging-face-runpipelineinference-example
- key_count: 6
  name: Hugging Face Scaletozero Example
  slug: hugging-face-scaletozero-example
- key_count: 6
  name: Hugging Face Searchrows Example
  slug: hugging-face-searchrows-example
- key_count: 6
  name: Hugging Face Sentencesimilarity Example
  slug: hugging-face-sentencesimilarity-example
- key_count: 6
  name: Hugging Face Summarization Example
  slug: hugging-face-summarization-example
- key_count: 17
  name: Hugging Face Text Generation Inference Chat Completion Request Example
  slug: hugging-face-text-generation-inference-chat-completion-request-example
- key_count: 6
  name: Hugging Face Text Generation Inference Chat Completion Response Example
  slug: hugging-face-text-generation-inference-chat-completion-response-example
- key_count: 6
  name: Hugging Face Text Generation Inference Chat Completion Stream Response Example
  slug: hugging-face-text-generation-inference-chat-completion-stream-response-example
- key_count: 9
  name: Hugging Face Text Generation Inference Completion Request Example
  slug: hugging-face-text-generation-inference-completion-request-example
- key_count: 5
  name: Hugging Face Text Generation Inference Completion Response Example
  slug: hugging-face-text-generation-inference-completion-response-example
- key_count: 5
  name: Hugging Face Text Generation Inference Completion Stream Response Example
  slug: hugging-face-text-generation-inference-completion-stream-response-example
- key_count: 2
  name: Hugging Face Text Generation Inference Error Response Example
  slug: hugging-face-text-generation-inference-error-response-example
- key_count: 2
  name: Hugging Face Text Generation Inference Generate Request Example
  slug: hugging-face-text-generation-inference-generate-request-example
- key_count: 2
  name: Hugging Face Text Generation Inference Generate Response Example
  slug: hugging-face-text-generation-inference-generate-response-example
- key_count: 18
  name: Hugging Face Text Generation Inference Info Example
  slug: hugging-face-text-generation-inference-info-example
- key_count: 3
  name: Hugging Face Text Generation Inference Stream Response Example
  slug: hugging-face-text-generation-inference-stream-response-example
- key_count: 3
  name: Hugging Face Text Generation Inference Usage Example
  slug: hugging-face-text-generation-inference-usage-example
- key_count: 6
  name: Hugging Face Textclassification Example
  slug: hugging-face-textclassification-example
- key_count: 6
  name: Hugging Face Textgeneration Example
  slug: hugging-face-textgeneration-example
- key_count: 6
  name: Hugging Face Texttoimage Example
  slug: hugging-face-texttoimage-example
- key_count: 6
  name: Hugging Face Tokenize Example
  slug: hugging-face-tokenize-example
- key_count: 6
  name: Hugging Face Translation Example
  slug: hugging-face-translation-example
- key_count: 6
  name: Hugging Face Updateendpoint Example
  slug: hugging-face-updateendpoint-example
- key_count: 6
  name: Hugging Face Updatereposettings Example
  slug: hugging-face-updatereposettings-example
- key_count: 6
  name: Hugging Face Whoami Example
  slug: hugging-face-whoami-example
- key_count: 6
  name: Hugging Face Zeroshotclassification Example
  slug: hugging-face-zeroshotclassification-example
features:
- description: Run inference on 200,000+ ML models with a simple HTTP request across NLP, vision, audio, and multimodal tasks.
  name: Model Inference
- description: Programmatically manage models, datasets, and spaces including creation, versioning, and access control.
  name: Hub Repository Management
- description: Deploy models on dedicated infrastructure with autoscaling, custom hardware, and private networking.
  name: Dedicated Endpoints
- description: Unified OpenAI-compatible API routing to 15+ inference providers with automatic model selection.
  name: Multi-Provider Routing
- description: Query, search, filter, and visualize datasets without downloading via the Dataset Viewer API.
  name: Dataset Exploration
- description: High-performance LLM serving with streaming, tool calling, structured output, and grammar constraints.
  name: Text Generation Inference
- description: Drop-in replacement for OpenAI API with chat completions, embeddings, and image generation endpoints.
  name: OpenAI Compatibility
finops:
- has_sources: true
  method: derived
  name: Hugging Face Finops
  primary_unit: tb
  service_category: ''
  slug: hugging-face-finops
  template: false
image: https://huggingface.co/front/assets/huggingface_logo.svg
json_schemas:
- name: AllGraphs
  property_count: 15
  slug: hugging-face-all-graphs
- name: AuditLogs
  property_count: 3
  slug: hugging-face-audit-logs
- name: ChatCompletionRequest
  property_count: 18
  slug: hugging-face-chat-completion-request
- name: ChatCompletionResponse
  property_count: 7
  slug: hugging-face-chat-completion-response
- name: ChatCompletionStreamResponse
  property_count: 7
  slug: hugging-face-chat-completion-stream-response
- name: ChatCompletionRequest
  property_count: 18
  slug: hugging-face-chatcompletionrequest
- name: ChatCompletionResponse
  property_count: 7
  slug: hugging-face-chatcompletionresponse
- name: ChatCompletionStreamResponse
  property_count: 7
  slug: hugging-face-chatcompletionstreamresponse
- name: CidrListList
  property_count: 1
  slug: hugging-face-cidr-list-list
- name: CidrListSpec
  property_count: 3
  slug: hugging-face-cidr-list-spec
- name: ClassificationResult
  property_count: 2
  slug: hugging-face-classification-result
- name: ClassificationResult
  property_count: 2
  slug: hugging-face-classificationresult
- name: CompletionRequest
  property_count: 8
  slug: hugging-face-completion-request
- name: CompletionResponse
  property_count: 6
  slug: hugging-face-completion-response
- name: CompletionStreamResponse
  property_count: 5
  slug: hugging-face-completion-stream-response
- name: CompletionRequest
  property_count: 8
  slug: hugging-face-completionrequest
- name: CompletionResponse
  property_count: 6
  slug: hugging-face-completionresponse
- name: CompletionStreamResponse
  property_count: 5
  slug: hugging-face-completionstreamresponse
- name: ComputeList
  property_count: 2
  slug: hugging-face-compute-list
- name: CreateEndpointRequest
  property_count: 5
  slug: hugging-face-create-endpoint-request
- name: CreateRepoRequest
  property_count: 5
  slug: hugging-face-create-repo-request
- name: CreateEndpointRequest
  property_count: 5
  slug: hugging-face-createendpointrequest
- name: CreateRepoRequest
  property_count: 5
  slug: hugging-face-createreporequest
- name: DatasetInfo
  property_count: 15
  slug: hugging-face-dataset-info
- name: Hugging Face Dataset
  property_count: 16
  slug: hugging-face-dataset
- name: DatasetSummary
  property_count: 13
  slug: hugging-face-dataset-summary
- name: Error
  property_count: 4
  slug: hugging-face-dataset-viewer-error
- name: ParquetResponse
  property_count: 2
  slug: hugging-face-dataset-viewer-parquet-response
- name: RowsResponse
  property_count: 5
  slug: hugging-face-dataset-viewer-rows-response
- name: SearchResponse
  property_count: 5
  slug: hugging-face-dataset-viewer-search-response
- name: SizeResponse
  property_count: 2
  slug: hugging-face-dataset-viewer-size-response
- name: SplitsResponse
  property_count: 3
  slug: hugging-face-dataset-viewer-splits-response
- name: StatisticsResponse
  property_count: 3
  slug: hugging-face-dataset-viewer-statistics-response
- name: ValidityResponse
  property_count: 5
  slug: hugging-face-dataset-viewer-validity-response
- name: DatasetInfo
  property_count: 2
  slug: hugging-face-datasetinfo
- name: DatasetSummary
  property_count: 13
  slug: hugging-face-datasetsummary
- name: DomainSpec
  property_count: 1
  slug: hugging-face-domain-spec
- name: DomainWithStatusList
  property_count: 1
  slug: hugging-face-domain-with-status-list
- name: DomainWithStatus
  property_count: 3
  slug: hugging-face-domain-with-status
- name: EmbeddingRequest
  property_count: 3
  slug: hugging-face-embedding-request
- name: EmbeddingResponse
  property_count: 4
  slug: hugging-face-embedding-response
- name: EmbeddingRequest
  property_count: 3
  slug: hugging-face-embeddingrequest
- name: EmbeddingResponse
  property_count: 4
  slug: hugging-face-embeddingresponse
- name: Empty
  property_count: 0
  slug: hugging-face-empty
- name: EndpointMetrics
  property_count: 4
  slug: hugging-face-endpoint-metrics
- name: Endpoint
  property_count: 8
  slug: hugging-face-endpoint
- name: EndpointMetrics
  property_count: 4
  slug: hugging-face-endpointmetrics
- name: Error
  property_count: 4
  slug: hugging-face-error
- name: ErrorResponse
  property_count: 2
  slug: hugging-face-errorresponse
- name: FeatureExtractionRequest
  property_count: 1
  slug: hugging-face-featureextractionrequest
- name: FillMaskResponse
  property_count: 4
  slug: hugging-face-fill-mask-response
- name: FillMaskRequest
  property_count: 1
  slug: hugging-face-fillmaskrequest
- name: FillMaskResponse
  property_count: 4
  slug: hugging-face-fillmaskresponse
- name: GenerateRequest
  property_count: 2
  slug: hugging-face-generate-request
- name: GenerateResponse
  property_count: 2
  slug: hugging-face-generate-response
- name: GenerateRequest
  property_count: 2
  slug: hugging-face-generaterequest
- name: GenerateResponse
  property_count: 2
  slug: hugging-face-generateresponse
- name: GraphHardwareCpu
  property_count: 5
  slug: hugging-face-graph-hardware-cpu
- name: GraphHardwareGpu
  property_count: 5
  slug: hugging-face-graph-hardware-gpu
- name: GraphInferenceRequests
  property_count: 5
  slug: hugging-face-graph-inference-requests
- name: GraphReplicasStatus
  property_count: 5
  slug: hugging-face-graph-replicas-status
- name: CreateRepoRequest
  property_count: 5
  slug: hugging-face-hub-create-repo-request
- name: DatasetInfo
  property_count: 0
  slug: hugging-face-hub-dataset-info
- name: DatasetSummary
  property_count: 13
  slug: hugging-face-hub-dataset-summary
- name: Error
  property_count: 2
  slug: hugging-face-hub-error
- name: ModelInfo
  property_count: 0
  slug: hugging-face-hub-model-info
- name: ModelSummary
  property_count: 15
  slug: hugging-face-hub-model-summary
- name: RepoUrl
  property_count: 1
  slug: hugging-face-hub-repo-url
- name: SpaceInfo
  property_count: 0
  slug: hugging-face-hub-space-info
- name: SpaceSummary
  property_count: 11
  slug: hugging-face-hub-space-summary
- name: UserInfo
  property_count: 11
  slug: hugging-face-hub-user-info
- name: ImageGenerationRequest
  property_count: 8
  slug: hugging-face-image-generation-request
- name: ImageGenerationResponse
  property_count: 2
  slug: hugging-face-image-generation-response
- name: ImageGenerationRequest
  property_count: 8
  slug: hugging-face-imagegenerationrequest
- name: ImageGenerationResponse
  property_count: 2
  slug: hugging-face-imagegenerationresponse
- name: ClassificationResult
  property_count: 2
  slug: hugging-face-inference-classification-result
- name: Hugging Face Inference Endpoint
  property_count: 7
  slug: hugging-face-inference-endpoint
- name: CreateEndpointRequest
  property_count: 5
  slug: hugging-face-inference-endpoints-create-endpoint-request
- name: EndpointMetrics
  property_count: 4
  slug: hugging-face-inference-endpoints-endpoint-metrics
- name: Endpoint
  property_count: 8
  slug: hugging-face-inference-endpoints-endpoint
- name: Error
  property_count: 2
  slug: hugging-face-inference-endpoints-error
- name: Provider
  property_count: 4
  slug: hugging-face-inference-endpoints-provider
- name: UpdateEndpointRequest
  property_count: 3
  slug: hugging-face-inference-endpoints-update-endpoint-request
- name: Error
  property_count: 2
  slug: hugging-face-inference-error
- name: FeatureExtractionRequest
  property_count: 1
  slug: hugging-face-inference-feature-extraction-request
- name: FillMaskRequest
  property_count: 1
  slug: hugging-face-inference-fill-mask-request
- name: FillMaskResponse
  property_count: 4
  slug: hugging-face-inference-fill-mask-response
- name: InferenceRequest
  property_count: 3
  slug: hugging-face-inference-inference-request
- name: InferenceResponse
  property_count: 0
  slug: hugging-face-inference-inference-response
- name: ModelLoadingResponse
  property_count: 2
  slug: hugging-face-inference-model-loading-response
- name: ObjectDetectionResult
  property_count: 3
  slug: hugging-face-inference-object-detection-result
- name: ChatCompletionRequest
  property_count: 18
  slug: hugging-face-inference-providers-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: hugging-face-inference-providers-chat-completion-response
- name: ChatCompletionStreamResponse
  property_count: 6
  slug: hugging-face-inference-providers-chat-completion-stream-response
- name: CompletionRequest
  property_count: 8
  slug: hugging-face-inference-providers-completion-request
- name: CompletionResponse
  property_count: 5
  slug: hugging-face-inference-providers-completion-response
- name: CompletionStreamResponse
  property_count: 5
  slug: hugging-face-inference-providers-completion-stream-response
- name: EmbeddingRequest
  property_count: 3
  slug: hugging-face-inference-providers-embedding-request
- name: EmbeddingResponse
  property_count: 4
  slug: hugging-face-inference-providers-embedding-response
- name: Error
  property_count: 1
  slug: hugging-face-inference-providers-error
- name: ImageGenerationRequest
  property_count: 8
  slug: hugging-face-inference-providers-image-generation-request
- name: ImageGenerationResponse
  property_count: 2
  slug: hugging-face-inference-providers-image-generation-response
- name: Usage
  property_count: 3
  slug: hugging-face-inference-providers-usage
- name: QuestionAnsweringRequest
  property_count: 1
  slug: hugging-face-inference-question-answering-request
- name: QuestionAnsweringResponse
  property_count: 4
  slug: hugging-face-inference-question-answering-response
- name: InferenceRequest
  property_count: 3
  slug: hugging-face-inference-request
- name: SentenceSimilarityRequest
  property_count: 1
  slug: hugging-face-inference-sentence-similarity-request
- name: SpeechRecognitionResponse
  property_count: 1
  slug: hugging-face-inference-speech-recognition-response
- name: SummarizationRequest
  property_count: 2
  slug: hugging-face-inference-summarization-request
- name: SummarizationResponse
  property_count: 1
  slug: hugging-face-inference-summarization-response
- name: TextClassificationRequest
  property_count: 1
  slug: hugging-face-inference-text-classification-request
- name: TextGenerationRequest
  property_count: 3
  slug: hugging-face-inference-text-generation-request
- name: TextGenerationResponse
  property_count: 1
  slug: hugging-face-inference-text-generation-response
- name: TextToImageRequest
  property_count: 2
  slug: hugging-face-inference-text-to-image-request
- name: TranslationRequest
  property_count: 1
  slug: hugging-face-inference-translation-request
- name: TranslationResponse
  property_count: 1
  slug: hugging-face-inference-translation-response
- name: ZeroShotClassificationRequest
  property_count: 2
  slug: hugging-face-inference-zero-shot-classification-request
- name: ZeroShotClassificationResponse
  property_count: 3
  slug: hugging-face-inference-zero-shot-classification-response
- name: InferenceRequest
  property_count: 3
  slug: hugging-face-inferencerequest
- name: InferenceResponse
  property_count: 0
  slug: hugging-face-inferenceresponse
- name: Info
  property_count: 18
  slug: hugging-face-info
- name: MetricsParams
  property_count: 3
  slug: hugging-face-metrics-params
- name: ModelInfo
  property_count: 21
  slug: hugging-face-model-info
- name: Hugging Face Model
  property_count: 23
  slug: hugging-face-model
- name: ModelSummary
  property_count: 15
  slug: hugging-face-model-summary
- name: ModelInfo
  property_count: 6
  slug: hugging-face-modelinfo
- name: ModelLoadingResponse
  property_count: 2
  slug: hugging-face-modelloadingresponse
- name: ModelSummary
  property_count: 15
  slug: hugging-face-modelsummary
- name: ObjectDetectionResult
  property_count: 3
  slug: hugging-face-object-detection-result
- name: ObjectDetectionResult
  property_count: 3
  slug: hugging-face-objectdetectionresult
- name: ParquetResponse
  property_count: 2
  slug: hugging-face-parquet-response
- name: ParquetResponse
  property_count: 2
  slug: hugging-face-parquetresponse
- name: PrivateServiceWithStatusList
  property_count: 1
  slug: hugging-face-private-service-with-status-list
- name: Provider
  property_count: 4
  slug: hugging-face-provider
- name: QuestionAnsweringRequest
  property_count: 1
  slug: hugging-face-question-answering-request
- name: QuestionAnsweringResponse
  property_count: 4
  slug: hugging-face-question-answering-response
- name: QuestionAnsweringRequest
  property_count: 1
  slug: hugging-face-questionansweringrequest
- name: QuestionAnsweringResponse
  property_count: 4
  slug: hugging-face-questionansweringresponse
- name: RepoUrl
  property_count: 1
  slug: hugging-face-repo-url
- name: RepoUrl
  property_count: 1
  slug: hugging-face-repourl
- name: RowsResponse
  property_count: 5
  slug: hugging-face-rows-response
- name: RowsResponse
  property_count: 5
  slug: hugging-face-rowsresponse
- name: SearchResponse
  property_count: 5
  slug: hugging-face-search-response
- name: SearchResponse
  property_count: 5
  slug: hugging-face-searchresponse
- name: SentenceSimilarityRequest
  property_count: 1
  slug: hugging-face-sentencesimilarityrequest
- name: SizeResponse
  property_count: 2
  slug: hugging-face-size-response
- name: SizeResponse
  property_count: 2
  slug: hugging-face-sizeresponse
- name: SpaceInfo
  property_count: 13
  slug: hugging-face-space-info
- name: Hugging Face Space
  property_count: 26
  slug: hugging-face-space
- name: SpaceSummary
  property_count: 11
  slug: hugging-face-space-summary
- name: SpaceInfo
  property_count: 2
  slug: hugging-face-spaceinfo
- name: SpaceSummary
  property_count: 11
  slug: hugging-face-spacesummary
- name: SpeechRecognitionResponse
  property_count: 1
  slug: hugging-face-speech-recognition-response
- name: SpeechRecognitionResponse
  property_count: 1
  slug: hugging-face-speechrecognitionresponse
- name: SplitsResponse
  property_count: 3
  slug: hugging-face-splits-response
- name: SplitsResponse
  property_count: 3
  slug: hugging-face-splitsresponse
- name: StatisticsResponse
  property_count: 3
  slug: hugging-face-statistics-response
- name: StatisticsResponse
  property_count: 3
  slug: hugging-face-statisticsresponse
- name: StreamResponse
  property_count: 3
  slug: hugging-face-stream-response
- name: StreamResponse
  property_count: 3
  slug: hugging-face-streamresponse
- name: SummarizationRequest
  property_count: 2
  slug: hugging-face-summarizationrequest
- name: SummarizationResponse
  property_count: 1
  slug: hugging-face-summarizationresponse
- name: ChatCompletionRequest
  property_count: 17
  slug: hugging-face-text-generation-inference-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: hugging-face-text-generation-inference-chat-completion-response
- name: ChatCompletionStreamResponse
  property_count: 6
  slug: hugging-face-text-generation-inference-chat-completion-stream-response
- name: CompletionRequest
  property_count: 9
  slug: hugging-face-text-generation-inference-completion-request
- name: CompletionResponse
  property_count: 5
  slug: hugging-face-text-generation-inference-completion-response
- name: CompletionStreamResponse
  property_count: 5
  slug: hugging-face-text-generation-inference-completion-stream-response
- name: ErrorResponse
  property_count: 2
  slug: hugging-face-text-generation-inference-error-response
- name: GenerateRequest
  property_count: 2
  slug: hugging-face-text-generation-inference-generate-request
- name: GenerateResponse
  property_count: 2
  slug: hugging-face-text-generation-inference-generate-response
- name: Info
  property_count: 18
  slug: hugging-face-text-generation-inference-info
- name: StreamResponse
  property_count: 3
  slug: hugging-face-text-generation-inference-stream-response
- name: Usage
  property_count: 3
  slug: hugging-face-text-generation-inference-usage
- name: TextGenerationRequest
  property_count: 3
  slug: hugging-face-text-generation-request
- name: TextToImageRequest
  property_count: 2
  slug: hugging-face-text-to-image-request
- name: TextClassificationRequest
  property_count: 1
  slug: hugging-face-textclassificationrequest
- name: TextGenerationRequest
  property_count: 3
  slug: hugging-face-textgenerationrequest
- name: TextGenerationResponse
  property_count: 1
  slug: hugging-face-textgenerationresponse
- name: TextToImageRequest
  property_count: 2
  slug: hugging-face-texttoimagerequest
- name: TranslationRequest
  property_count: 1
  slug: hugging-face-translationrequest
- name: TranslationResponse
  property_count: 1
  slug: hugging-face-translationresponse
- name: UpdateEndpointRequest
  property_count: 3
  slug: hugging-face-update-endpoint-request
- name: UpdateEndpointRequest
  property_count: 3
  slug: hugging-face-updateendpointrequest
- name: Usage
  property_count: 3
  slug: hugging-face-usage
- name: UserInfo
  property_count: 11
  slug: hugging-face-user-info
- name: Hugging Face User
  property_count: 12
  slug: hugging-face-user
- name: UserInfo
  property_count: 11
  slug: hugging-face-userinfo
- name: ValidityResponse
  property_count: 5
  slug: hugging-face-validity-response
- name: ValidityResponse
  property_count: 5
  slug: hugging-face-validityresponse
- name: ZeroShotClassificationRequest
  property_count: 2
  slug: hugging-face-zero-shot-classification-request
- name: ZeroShotClassificationRequest
  property_count: 2
  slug: hugging-face-zeroshotclassificationrequest
- name: ZeroShotClassificationResponse
  property_count: 3
  slug: hugging-face-zeroshotclassificationresponse
json_structures:
- name: Hugging Face Dataset Viewer Error Structure
  property_count: 4
  slug: hugging-face-dataset-viewer-error-structure
- name: Hugging Face Dataset Viewer Parquet Response Structure
  property_count: 2
  slug: hugging-face-dataset-viewer-parquet-response-structure
- name: Hugging Face Dataset Viewer Rows Response Structure
  property_count: 5
  slug: hugging-face-dataset-viewer-rows-response-structure
- name: Hugging Face Dataset Viewer Search Response Structure
  property_count: 5
  slug: hugging-face-dataset-viewer-search-response-structure
- name: Hugging Face Dataset Viewer Size Response Structure
  property_count: 2
  slug: hugging-face-dataset-viewer-size-response-structure
- name: Hugging Face Dataset Viewer Splits Response Structure
  property_count: 3
  slug: hugging-face-dataset-viewer-splits-response-structure
- name: Hugging Face Dataset Viewer Statistics Response Structure
  property_count: 3
  slug: hugging-face-dataset-viewer-statistics-response-structure
- name: Hugging Face Dataset Viewer Validity Response Structure
  property_count: 5
  slug: hugging-face-dataset-viewer-validity-response-structure
- name: Hugging Face Hub Create Repo Request Structure
  property_count: 5
  slug: hugging-face-hub-create-repo-request-structure
- name: Hugging Face Hub Dataset Info Structure
  property_count: 0
  slug: hugging-face-hub-dataset-info-structure
- name: Hugging Face Hub Dataset Summary Structure
  property_count: 13
  slug: hugging-face-hub-dataset-summary-structure
- name: Hugging Face Hub Error Structure
  property_count: 2
  slug: hugging-face-hub-error-structure
- name: Hugging Face Hub Model Info Structure
  property_count: 0
  slug: hugging-face-hub-model-info-structure
- name: Hugging Face Hub Model Summary Structure
  property_count: 15
  slug: hugging-face-hub-model-summary-structure
- name: Hugging Face Hub Repo Url Structure
  property_count: 1
  slug: hugging-face-hub-repo-url-structure
- name: Hugging Face Hub Space Info Structure
  property_count: 0
  slug: hugging-face-hub-space-info-structure
- name: Hugging Face Hub Space Summary Structure
  property_count: 11
  slug: hugging-face-hub-space-summary-structure
- name: Hugging Face Hub User Info Structure
  property_count: 11
  slug: hugging-face-hub-user-info-structure
- name: Hugging Face Inference Classification Result Structure
  property_count: 2
  slug: hugging-face-inference-classification-result-structure
- name: Hugging Face Inference Endpoints Create Endpoint Request Structure
  property_count: 5
  slug: hugging-face-inference-endpoints-create-endpoint-request-structure
- name: Hugging Face Inference Endpoints Endpoint Metrics Structure
  property_count: 4
  slug: hugging-face-inference-endpoints-endpoint-metrics-structure
- name: Hugging Face Inference Endpoints Endpoint Structure
  property_count: 8
  slug: hugging-face-inference-endpoints-endpoint-structure
- name: Hugging Face Inference Endpoints Error Structure
  property_count: 2
  slug: hugging-face-inference-endpoints-error-structure
- name: Hugging Face Inference Endpoints Provider Structure
  property_count: 4
  slug: hugging-face-inference-endpoints-provider-structure
- name: Hugging Face Inference Endpoints Update Endpoint Request Structure
  property_count: 3
  slug: hugging-face-inference-endpoints-update-endpoint-request-structure
- name: Hugging Face Inference Error Structure
  property_count: 2
  slug: hugging-face-inference-error-structure
- name: Hugging Face Inference Feature Extraction Request Structure
  property_count: 1
  slug: hugging-face-inference-feature-extraction-request-structure
- name: Hugging Face Inference Fill Mask Request Structure
  property_count: 1
  slug: hugging-face-inference-fill-mask-request-structure
- name: Hugging Face Inference Fill Mask Response Structure
  property_count: 4
  slug: hugging-face-inference-fill-mask-response-structure
- name: Hugging Face Inference Inference Request Structure
  property_count: 3
  slug: hugging-face-inference-inference-request-structure
- name: Hugging Face Inference Inference Response Structure
  property_count: 0
  slug: hugging-face-inference-inference-response-structure
- name: Hugging Face Inference Model Loading Response Structure
  property_count: 2
  slug: hugging-face-inference-model-loading-response-structure
- name: Hugging Face Inference Object Detection Result Structure
  property_count: 3
  slug: hugging-face-inference-object-detection-result-structure
- name: Hugging Face Inference Providers Chat Completion Request Structure
  property_count: 18
  slug: hugging-face-inference-providers-chat-completion-request-structure
- name: Hugging Face Inference Providers Chat Completion Response Structure
  property_count: 6
  slug: hugging-face-inference-providers-chat-completion-response-structure
- name: Hugging Face Inference Providers Chat Completion Stream Response Structure
  property_count: 6
  slug: hugging-face-inference-providers-chat-completion-stream-response-structure
- name: Hugging Face Inference Providers Completion Request Structure
  property_count: 8
  slug: hugging-face-inference-providers-completion-request-structure
- name: Hugging Face Inference Providers Completion Response Structure
  property_count: 5
  slug: hugging-face-inference-providers-completion-response-structure
- name: Hugging Face Inference Providers Completion Stream Response Structure
  property_count: 5
  slug: hugging-face-inference-providers-completion-stream-response-structure
- name: Hugging Face Inference Providers Embedding Request Structure
  property_count: 3
  slug: hugging-face-inference-providers-embedding-request-structure
- name: Hugging Face Inference Providers Embedding Response Structure
  property_count: 4
  slug: hugging-face-inference-providers-embedding-response-structure
- name: Hugging Face Inference Providers Error Structure
  property_count: 1
  slug: hugging-face-inference-providers-error-structure
- name: Hugging Face Inference Providers Image Generation Request Structure
  property_count: 8
  slug: hugging-face-inference-providers-image-generation-request-structure
- name: Hugging Face Inference Providers Image Generation Response Structure
  property_count: 2
  slug: hugging-face-inference-providers-image-generation-response-structure
- name: Hugging Face Inference Providers Usage Structure
  property_count: 3
  slug: hugging-face-inference-providers-usage-structure
- name: Hugging Face Inference Question Answering Request Structure
  property_count: 1
  slug: hugging-face-inference-question-answering-request-structure
- name: Hugging Face Inference Question Answering Response Structure
  property_count: 4
  slug: hugging-face-inference-question-answering-response-structure
- name: Hugging Face Inference Sentence Similarity Request Structure
  property_count: 1
  slug: hugging-face-inference-sentence-similarity-request-structure
- name: Hugging Face Inference Speech Recognition Response Structure
  property_count: 1
  slug: hugging-face-inference-speech-recognition-response-structure
- name: Hugging Face Inference Summarization Request Structure
  property_count: 2
  slug: hugging-face-inference-summarization-request-structure
- name: Hugging Face Inference Summarization Response Structure
  property_count: 1
  slug: hugging-face-inference-summarization-response-structure
- name: Hugging Face Inference Text Classification Request Structure
  property_count: 1
  slug: hugging-face-inference-text-classification-request-structure
- name: Hugging Face Inference Text Generation Request Structure
  property_count: 3
  slug: hugging-face-inference-text-generation-request-structure
- name: Hugging Face Inference Text Generation Response Structure
  property_count: 1
  slug: hugging-face-inference-text-generation-response-structure
- name: Hugging Face Inference Text To Image Request Structure
  property_count: 2
  slug: hugging-face-inference-text-to-image-request-structure
- name: Hugging Face Inference Translation Request Structure
  property_count: 1
  slug: hugging-face-inference-translation-request-structure
- name: Hugging Face Inference Translation Response Structure
  property_count: 1
  slug: hugging-face-inference-translation-response-structure
- name: Hugging Face Inference Zero Shot Classification Request Structure
  property_count: 2
  slug: hugging-face-inference-zero-shot-classification-request-structure
- name: Hugging Face Inference Zero Shot Classification Response Structure
  property_count: 3
  slug: hugging-face-inference-zero-shot-classification-response-structure
- name: Hugging Face Structure
  property_count: 0
  slug: hugging-face-structure
- name: Hugging Face Text Generation Inference Chat Completion Request Structure
  property_count: 17
  slug: hugging-face-text-generation-inference-chat-completion-request-structure
- name: Hugging Face Text Generation Inference Chat Completion Response Structure
  property_count: 6
  slug: hugging-face-text-generation-inference-chat-completion-response-structure
- name: Hugging Face Text Generation Inference Chat Completion Stream Response Structure
  property_count: 6
  slug: hugging-face-text-generation-inference-chat-completion-stream-response-structure
- name: Hugging Face Text Generation Inference Completion Request Structure
  property_count: 9
  slug: hugging-face-text-generation-inference-completion-request-structure
- name: Hugging Face Text Generation Inference Completion Response Structure
  property_count: 5
  slug: hugging-face-text-generation-inference-completion-response-structure
- name: Hugging Face Text Generation Inference Completion Stream Response Structure
  property_count: 5
  slug: hugging-face-text-generation-inference-completion-stream-response-structure
- name: Hugging Face Text Generation Inference Error Response Structure
  property_count: 2
  slug: hugging-face-text-generation-inference-error-response-structure
- name: Hugging Face Text Generation Inference Generate Request Structure
  property_count: 2
  slug: hugging-face-text-generation-inference-generate-request-structure
- name: Hugging Face Text Generation Inference Generate Response Structure
  property_count: 2
  slug: hugging-face-text-generation-inference-generate-response-structure
- name: Hugging Face Text Generation Inference Info Structure
  property_count: 18
  slug: hugging-face-text-generation-inference-info-structure
- name: Hugging Face Text Generation Inference Stream Response Structure
  property_count: 3
  slug: hugging-face-text-generation-inference-stream-response-structure
- name: Hugging Face Text Generation Inference Usage Structure
  property_count: 3
  slug: hugging-face-text-generation-inference-usage-structure
jsonld:
- class_count: 4
  name: Hugging Face Context
  property_count: 15
  slug: hugging-face-context
- class_count: 0
  name: Hugging Face Dataset Viewer Context
  property_count: 0
  slug: hugging-face-dataset-viewer-context
- class_count: 0
  name: Hugging Face Hub Context
  property_count: 0
  slug: hugging-face-hub-context
- class_count: 0
  name: Hugging Face Inference Context
  property_count: 0
  slug: hugging-face-inference-context
- class_count: 0
  name: Hugging Face Inference Endpoints Context
  property_count: 0
  slug: hugging-face-inference-endpoints-context
- class_count: 0
  name: Hugging Face Inference Providers Context
  property_count: 0
  slug: hugging-face-inference-providers-context
- class_count: 0
  name: Hugging Face Text Generation Inference Context
  property_count: 0
  slug: hugging-face-text-generation-inference-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Hugging Face
nav: Providers
network: true
overview: 'Hugging Face publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Chat Completions API, Computer Vision API, Data Access API, and 23 more. Tagged areas include Computer Vision, Embeddings, Image Generation, LLM, and Hugging Face.


  The Hugging Face catalog on APIs.io includes 7 JSON-LD contexts and 3 Spectral governance rulesets.


  Hugging Face''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, changelog, and 97 more developer resources.'
plans:
- name: Hugging Face Plans Pricing
  plan_count: 19
  slug: hugging-face-plans-pricing
- name: Hugging Face Price Estimates
  plan_count: 0
  slug: hugging-face-price-estimates
random_paper: 13
rate_limits:
- limit_count: 19
  name: Hugging Face Rate Limits
  slug: hugging-face-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Hugging Face — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: hugging-face-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Hugging Face API Rules
  rule_count: 66
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 16
  slug: hugging-face-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Hugging Face API Rules
  rule_count: 16
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 9
  slug: hugging-face-spectral-rules
score:
  band: exemplar
  composite: 73.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 17.9
      score: 28.2
      weight: 0.15
    - against: base
      contribution: 3.08
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.16
  coverage:
    artifact_dirs: 46
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.1
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 70.1
    developer_ergonomics: 75.0
    discoverability: 73.3
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 100.0
  previous_composite: 70.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 0
      marker_coverage: 23.1
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hugging-face/hugging-face-2026-06-20T182926.png
security:
- kind: authentication
  name: Hugging Face Authentication
  slug: hugging-face-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hugging Face Domain Security
  slug: hugging-face-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hugging Face Vulnerability Disclosure
  slug: hugging-face-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 16
skills:
- name: hf-cli
  slug: hf-cli
- name: hf-mcp
  slug: hf-mcp
- name: huggingface-best
  slug: huggingface-best
- name: huggingface-community-evals
  slug: huggingface-community-evals
- name: huggingface-datasets
  slug: huggingface-datasets
- name: huggingface-gradio
  slug: huggingface-gradio
- name: huggingface-llm-trainer
  slug: huggingface-llm-trainer
- name: huggingface-local-models
  slug: huggingface-local-models
- name: huggingface-paper-publisher
  slug: huggingface-paper-publisher
- name: huggingface-papers
  slug: huggingface-papers
- name: huggingface-tool-builder
  slug: huggingface-tool-builder
- name: huggingface-trackio
  slug: huggingface-trackio
- name: huggingface-vision-trainer
  slug: huggingface-vision-trainer
- name: huggingface-zerogpu
  slug: huggingface-zerogpu
- name: train-sentence-transformers
  slug: train-sentence-transformers
- name: transformers-js
  slug: transformers-js
slug: hugging-face
tags:
- Computer Vision
- Embeddings
- Image Generation
- LLM
- Hugging Face
- Inference
use_cases:
- description: Rapidly prototype AI applications by running inference on pre-trained models without infrastructure setup.
  name: ML Model Prototyping
- description: Deploy and scale ML models for production workloads with dedicated endpoints and autoscaling.
  name: Production ML Deployment
- description: Explore, validate, and curate ML datasets programmatically for training pipeline automation.
  name: Dataset Curation
- description: Build AI-powered applications using unified inference APIs with multi-provider routing.
  name: AI Application Development
- description: Compare model performance across providers and hardware configurations for optimization.
  name: Model Benchmarking
website: https://huggingface.co
---
