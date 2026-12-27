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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Venice.ai Agentic Access
  operation_count: 55
  slug: venice-ai-agentic-access
  summary_line: 55 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The API Keys API from Venice.ai — 5 operation(s) for api keys.
  name: Venice.ai API Keys API
  phrasing_intents:
  - id: getApiKeys
    intent: List API keys
    question: Which API keys have I created?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: createApiKey
    intent: Create an API key
    question: How do I create a new API key with a consumption limit?
  - id: updateApiKey
    intent: Update an API key
    question: How do I extend the expiration date of an existing API key?
  - id: getApiKeyById
    intent: Get an API key's details
    question: What rate limits and balance does a specific API key have?
  - id: getApiKeyRateLimits
    intent: Get account balances and rate limits
    question: How much of my API quota have I used?
  - id: getApiKeyRateLimitLogs
    intent: List rate limit exceedances
    question: Which API calls recently hit my rate limits?
  - id: getApiKeyGenerateWeb3Key
    intent: Get a wallet key generation token
    question: How do I generate an API key from a wallet?
  phrasing_ops: 9
  slug: venice-ai-api-keys-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: Generate speech/audio, transcribe audio, and manage asynchronous audio generation jobs.
  name: Venice.ai Audio API
  phrasing_intents:
  - id: createSpeech
    intent: Convert text to speech
    question: How do I turn a script into spoken audio?
  - id: createTranscription
    intent: Transcribe an audio file
    question: How do I turn an audio recording into text?
  - id: createClonedVoice
    intent: Clone a voice from an audio sample
    question: How do I clone a voice so I can speak in it later?
  - id: completeAudio
    intent: Clean up generated audio media
    question: How do I remove generated audio from storage after downloading it?
  - id: queueAudio
    intent: Queue a music or audio generation request
    question: How do I generate a song from a prompt?
  - id: quoteAudio
    intent: Get a price quote for audio generation
    question: How much would a generated audio clip cost before I run it?
  - id: retrieveAudio
    intent: Check the status or download generated audio
    question: Has my generated audio finished processing?
  - id: queueVoiceChanger
    intent: Re-voice a recording in a different voice
    question: How do I make a recording sound like a different speaker?
  phrasing_ops: 11
  slug: venice-ai-audio-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: The Augment API from Venice.ai — 3 operation(s) for augment.
  name: Venice.ai Augment API
  phrasing_intents:
  - id: createTextParser
    intent: Extract text from a document
    question: How do I pull the text out of a PDF or Word file?
  - id: webScrape
    intent: Scrape a web page into markdown
    question: Can I get the readable content of a webpage as markdown?
  - id: webSearch
    intent: Search the web and return results
    question: How do I search the web and get titles, URLs and snippets back?
  phrasing_ops: 3
  slug: venice-ai-augment-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: 'Billing and usage analytics. **Beta**: This API is currently in beta and may be unstable. Endpoints, request/response schemas, and behavior may change without notice.'
  name: Venice.ai Billing API
  phrasing_intents:
  - id: getBillingBalance
    intent: Get my remaining DIEM and USD balance
    question: How much DIEM and USD credit do I have left?
  - id: getBillingUsage
    intent: Get usage data (sunset)
    question: Is the old billing usage endpoint still returning usage data?
  - id: getBillingUsageAnalytics
    intent: Get aggregated usage analytics
    question: How much have I used by model and date over the last 30 days?
  - id: getBillingUsageHistory
    intent: Walk my usage ledger with a cursor
    question: How do I page through my usage ledger entries by timestamp?
  phrasing_ops: 4
  slug: venice-ai-billing-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: List and retrieve character information for use in completions.
  name: Venice.ai Characters API
  phrasing_intents:
  - id: listCharacters
    intent: List supported characters
    question: Which AI characters are supported in the preview API?
  - id: getCharacterBySlug
    intent: Get a character by slug
    question: How do I look up a character when I know its slug?
  - id: getCharacterReviews
    intent: List public reviews for a character
    question: What public reviews exist for a character?
  phrasing_ops: 3
  slug: venice-ai-characters-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Proxy JSON-RPC requests to blockchain nodes. Billed per credit.
  name: Venice.ai Crypto RPC API
  phrasing_intents:
  - id: listCryptoRpcNetworks
    intent: List crypto RPC networks
    question: Which blockchain networks can I send JSON-RPC requests to?
  - id: cryptoRpcProxy
    intent: Proxy a JSON-RPC request to a blockchain
    question: How do I call a method like eth_getBalance on a blockchain through Venice?
  phrasing_ops: 2
  slug: venice-ai-crypto-rpc-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: 'Evaluate a state against typed questions and get structured answers (yes/no probabilities, option picks with distributions, rubric scores). **Beta**: This API is currently in beta and may be unstable.'
  name: Venice.ai Decisions API
  phrasing_intents:
  - id: createDecision
    intent: Evaluate state against typed questions
    question: How do I get a yes/no probability judgment for a piece of text?
  - id: createDecisionSystemOne
    intent: Evaluate state against typed questions (TypeSafe alias)
    question: Is there a TypeSafe-compatible path for structured judgment evaluation?
  phrasing_ops: 2
  slug: venice-ai-decisions-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: Create vector embeddings from text. `input` must be a string or an array of strings. Token arrays are not supported. LangChain OpenAIEmbeddings must set `check_embedding_ctx_length=False` to send text
  name: Venice.ai Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Create embeddings for text
    question: How do I turn a piece of text into vector embeddings?
  phrasing_ops: 1
  slug: venice-ai-embeddings-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Generate and manipulate images using AI models.
  name: Venice.ai Image API
  phrasing_intents:
  - id: generateImage
    intent: Generate an image from a text prompt
    question: How do I generate an image from a text description with Venice?
  - id: simpleGenerateImage
    intent: Generate an image via the OpenAI-compatible endpoint
    question: Can I generate an image with the OpenAI-compatible image generation endpoint?
  - id: getImageStyles
    intent: List image styles for generation
    question: Which image styles can I apply when generating images?
  - id: upscaleImage
    intent: Upscale an image to a higher resolution
    question: How do I upscale a low-resolution image?
  - id: editImage
    intent: Edit an existing image with a prompt
    question: How do I change the sky in an existing image?
  - id: multiEditImage
    intent: Edit an image with multiple layered inputs
    question: How do I edit an image using several input images at once?
  - id: backgroundRemoveImage
    intent: Remove a background from an image
    question: How do I make the background of a photo transparent with AI?
  phrasing_ops: 7
  slug: venice-ai-image-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  conformant_ops: 3
  description: List and describe the various models available in the API.
  name: Venice.ai Models API
  phrasing_intents:
  - id: listModels
    intent: List models available for inference
    question: Which text, image, audio and video models does Venice.ai support?
  - id: listModelTraits
    intent: List model traits and their models
    question: What traits are associated with each model?
  - id: listModelCompatibilityMapping
    intent: List model compatibility mappings
    question: Which models are compatible with each other?
  phrasing_ops: 3
  slug: venice-ai-models-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: The Preview API from Venice.ai — 3 operation(s) for preview.
  name: Venice.ai Preview API
  phrasing_intents:
  - id: listCharacters
    intent: List characters supported in the API
    question: Which characters can I use with the Venice AI preview API?
  - id: getCharacterBySlug
    intent: Get a character by slug
    question: How do I look up a character's details from its slug?
  - id: getCharacterReviews
    intent: List public reviews for a character
    question: What do public reviewers say about a character?
  phrasing_ops: 3
  slug: venice-ai-preview-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: The Responses API from Venice.ai — 1 operation(s) for responses.
  name: Venice.ai Responses API
  phrasing_intents:
  - id: createResponse
    intent: Generate a model response in OpenAI responses format
    question: How do I get a model to answer a prompt in OpenAI's responses format?
  phrasing_ops: 1
  slug: venice-ai-responses-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: The Speech API from Venice.ai — 1 operation(s) for speech.
  name: Venice.ai Speech API
  phrasing_intents:
  - id: createSpeech
    intent: Convert text to speech
    question: How do I turn text into spoken audio with a model?
  phrasing_ops: 1
  slug: venice-ai-speech-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: The Transcriptions API from Venice.ai — 1 operation(s) for transcriptions.
  name: Venice.ai Transcriptions API
  phrasing_intents:
  - id: createTranscription
    intent: Transcribe an audio file to text
    question: How do I turn an audio recording into text?
  phrasing_ops: 1
  slug: venice-ai-transcriptions-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: Generate videos using AI models.
  name: Venice.ai Video API
  phrasing_intents:
  - id: completeVideo
    intent: Delete a completed video generation request
    question: How do I clean up a video generation request once I've downloaded the video?
  - id: queueVideo
    intent: Queue a new video generation request
    question: How do I generate a new video from a prompt with a specific duration?
  - id: quoteVideo
    intent: Get a price quote for a video generation
    question: How much will a video of a given duration cost before I queue it?
  - id: retrieveVideo
    intent: Download a completed video generation result
    question: How do I download the video once my generation request is done?
  - id: createVideoTranscription
    intent: Transcribe a video (deprecated)
    question: Can I still get a transcription of a video through the API?
  phrasing_ops: 5
  slug: venice-ai-video-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: The Voices API from Venice.ai — 1 operation(s) for voices.
  name: Venice.ai Voices API
  phrasing_intents:
  - id: createClonedVoice
    intent: Clone a voice from an audio sample
    question: How do I clone a voice so I can speak in it with text to speech?
  phrasing_ops: 1
  slug: venice-ai-voices-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: Wallet-based API access using the x402 protocol. No API key required — authenticate with an EVM or Solana wallet. **How it works:** 1. **Authenticate** — Send a `SIGN-IN-WITH-X` header (base64-encoded
  name: Venice.ai X402 API
  phrasing_intents:
  - id: getX402Balance
    intent: Check an x402 credit balance
    question: How much x402 credit is left on my wallet?
  - id: topUpX402Balance
    intent: Top up an x402 credit balance
    question: How do I add more x402 credits to my wallet?
  - id: getX402Transactions
    intent: List x402 transaction history
    question: What has been spent and earned on my x402 wallet?
  phrasing_ops: 3
  slug: venice-ai-x402-api
- baseURL: https://api.venice.ai/api/v1
  baseurl_source: declared
  description: Given a list of messages comprising a conversation, the model will return a response. Supports multimodal inputs including text, images, audio (input_audio), and video (video_url) for compatible model
  name: Venice.ai Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a model to answer a question in a conversation?
  phrasing_ops: 1
  slug: venice-ai-chat-completions-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/venice-ai/capabilities/venice-ai-capability-edges.yml
  title: Venice.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/venice-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/venice-ai/agentic-access/venice-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/venice-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/venice-ai/rate-limits/venice-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/venice-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/venice-ai/rules/venice-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/venice-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/venice-ai/json-ld/venice-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/venice-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/venice-ai/vocabulary/venice-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/venice-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/venice-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/venice-ai/data-model/venice-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/venice-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/venice-ai/conventions/venice-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/venice-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/venice-ai/conventions/venice-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/venice-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/venice-ai/errors/venice-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/venice-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/venice-ai/errors/venice-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/venice-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/venice-ai/conformance/venice-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/venice-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/venice-ai/llms/venice-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venice-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/venice-ai/a2a/venice-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/venice-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/venice-ai/mcp/venice-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/venice-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/venice-ai/mcp/venice-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/venice-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/venice-ai/well-known/venice-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/venice-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/venice-ai/hosts/venice-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/venice-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/venice-ai/vendors/venice-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/venice-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/venice-ai/packages/venice-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/venice-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/venice-ai/packages/venice-ai-packages.yml
  title: ''
  type: Packages
  url: packages/venice-ai-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://venice.ai/media
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.venice.ai`
- group: auth
  href: https://artifacts.apis.io/venice-ai/authentication/venice-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/venice-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/venice-ai/security/venice-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venice-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://venice.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.venice.ai/api-reference/api-spec
- group: company
  title: ''
  type: Blog
  url: https://venice.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://venice.ai/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.venice.ai/overview/about-venice
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.venice.ai/getting-started/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veniceai
- group: start
  title: ''
  type: Login
  url: https://venice.ai/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://venice.ai/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://venice.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://venice.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://venice.ai/legal/tos
- group: build
  title: ''
  type: Postman
  url: https://docs.venice.ai/guides/getting-started/postman
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.venice.ai/overview/deprecations
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.venice.ai/api-reference/rate-limiting
- group: commercial
  href: https://artifacts.apis.io/venice-ai/terms/venice-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/venice-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/venice-ai/privacy/venice-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/venice-ai-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/venice-ai/deprecation/venice-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/venice-ai-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/venice-ai/eligibility/venice-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/venice-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/venice-ai/ai-preferences/venice-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/venice-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/venice-ai/data-license/venice-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/venice-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veniceai/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.venice.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.venice.ai/.well-known/skills/index.json
created: '2026-10-13'
description: Venice.ai is a privacy-first, uncensored AI platform and API offering text generation, image generation, audio synthesis, speech-to-speech voice conversion, video generation, music, embeddings and developer tools (web search, document parsing, blockchain RPC) with zero data retention, through an OpenAI-compatible REST API at api.venice.ai, payable by API key or x402 crypto micropayments.
image: https://venice.ai/social.webp
json_schemas:
- name: ChatCompletionRequest
  property_count: 38
  slug: venice-ai-chat-completion-request
- name: CreateClonedVoiceRequestSchema
  property_count: 2
  slug: venice-ai-create-cloned-voice-request-schema
- name: CreateDecisionRequestSchema
  property_count: 3
  slug: venice-ai-create-decision-request-schema
- name: CreateEmbeddingRequestSchema
  property_count: 5
  slug: venice-ai-create-embedding-request-schema
- name: CreateSpeechRequestSchema
  property_count: 10
  slug: venice-ai-create-speech-request-schema
- name: CreateTranscriptionRequestSchema
  property_count: 5
  slug: venice-ai-create-transcription-request-schema
- name: GenerateImageRequest
  property_count: 25
  slug: venice-ai-generate-image-request
- name: ModelResponse
  property_count: 8
  slug: venice-ai-model-response
- name: MultiEditImageRequest
  property_count: 11
  slug: venice-ai-multi-edit-image-request
- name: QueueAudioRequest
  property_count: 10
  slug: venice-ai-queue-audio-request
- name: QueueVideoRequest
  property_count: 37
  slug: venice-ai-queue-video-request
- name: QueueVoiceChangerRequest
  property_count: 6
  slug: venice-ai-queue-voice-changer-request
- name: QuoteAudioRequest
  property_count: 3
  slug: venice-ai-quote-audio-request
- name: Responses API Request
  property_count: 17
  slug: venice-ai-responses-request
- name: WebScrapeRequest
  property_count: 1
  slug: venice-ai-web-scrape-request
- name: WebScrapeResponse
  property_count: 3
  slug: venice-ai-web-scrape-response
- name: WebSearchRequest
  property_count: 3
  slug: venice-ai-web-search-request
- name: WebSearchResponse
  property_count: 2
  slug: venice-ai-web-search-response
jsonld:
- class_count: 47
  name: Venice Ai Context
  property_count: 173
  slug: venice-ai-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 27 tools listed.
  name: Venice MCP Server
  slug: venice-mcp-server
modified: '2026-10-13'
name: Venice.ai
nav: Providers
network: true
overview: 'Venice.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including API Keys API, Audio API, Augment API, and 15 more. Tagged areas include Company, Artificial Intelligence, LLM, Image Generation, and Video Generation.


  The Venice.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Venice.ai''s developer surface includes authentication, API reference, engineering blog, changelog, documentation, getting-started guide, signup flow, and 43 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 12
  name: Venice.ai Rate Limits
  slug: venice-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Venice.ai API Rules
  rule_count: 17
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 4
  slug: venice-ai-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 17.9
      score: 21.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.98
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 59.9
    discoverability: 73.3
    operational_transparency: 59.5
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/venice-ai/venice-ai-2026-11-03T145650.png
security:
- kind: authentication
  name: Venice.ai Authentication
  slug: venice-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Venice.ai Domain Security
  slug: venice-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: venice-ai-chat-completion
  slug: venice-ai-chat-completion
  url: https://artifacts.apis.io/venice-ai/skills/venice-ai-chat-completion.md
- name: venice-ai-generate-video
  slug: venice-ai-generate-video
  url: https://artifacts.apis.io/venice-ai/skills/venice-ai-generate-video.md
slug: venice-ai
tags:
- Company
- Artificial Intelligence
- LLM
- Image Generation
- Video Generation
- Text-to-Speech
- Embeddings
- Privacy
- OpenAI-Compatible
- x402
website: https://venice.ai
---
