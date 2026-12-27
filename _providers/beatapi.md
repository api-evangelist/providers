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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: BeatAPI Agentic Access
  operation_count: 50
  slug: beatapi-agentic-access
  summary_line: 50 operations · 30 acting
api_count: 1
apis:
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Read your account and balance, manage API keys and read payments with a personal access token.
  name: BeatAPI Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account profile and balance
    question: How much money is left on my BeatAPI account?
  - id: getAccountNotifications
    intent: Get low-balance notification settings
    question: How do I know when my account balance is low?
  - id: updateAccountNotifications
    intent: Change low-balance notification settings
    question: Can I change the email address that gets low-balance alerts?
  - id: listAccountPayments
    intent: List my account payments
    question: When did I top up my account?
  - id: listAccountApiKeys
    intent: List my API keys
    question: What API keys have I created?
  - id: createAccountApiKey
    intent: Create an API key
    question: How do I create a new API key for my account?
  - id: getAccountApiKey
    intent: Get one API key
    question: What models and IP addresses is a particular key allowed to call?
  - id: updateAccountApiKey
    intent: Update an API key
    question: Can I change the models an existing key is allowed to call?
  phrasing_ops: 10
  slug: beatapi-account-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: 'Start here: one Search → Inspect → Run loop covers every BeatAPI capability — social media data, text, image, video and decision models, web search and workflows.'
  name: BeatAPI Capabilities API
  phrasing_intents:
  - id: searchCapabilities
    intent: Search what BeatAPI can do
    question: What social media data, text, image or video models does BeatAPI support?
  - id: inspectCapability
    intent: Inspect a capability contract
    question: What inputs, pricing and execution mode does a capability have?
  - id: runCapability
    intent: Run a capability or poll a task
    question: How do I run an inspected capability and spend my balance?
  phrasing_ops: 3
  slug: beatapi-capabilities-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: The Decisions API from BeatAPI — 1 operation(s) for decisions.
  name: BeatAPI Decisions API
  phrasing_intents:
  - id: createDecision
    intent: Answer decision questions with JEV
    question: How do I get a model to answer a typed decision question with JEV?
  phrasing_ops: 1
  slug: beatapi-decisions-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Create product ad video tasks from product images and duration.
  name: BeatAPI Ecommerce Video API
  phrasing_intents:
  - id: createEcommerceVideoTask
    intent: Create an ecommerce product video
    question: How do I generate a product video from my product images?
  phrasing_ops: 1
  slug: beatapi-ecommerce-video-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: Discover versioned effects and create image or video effect tasks.
  name: BeatAPI Effects API
  phrasing_intents:
  - id: listEffects
    intent: List active Effects
    question: Which Effects are published and available to use?
  - id: getEffect
    intent: Get an active Effect
    question: What does a specific Effect version cost and what does it accept?
  - id: createEffectTask
    intent: Apply an Effect to images
    question: How do I apply a published Effect to a batch of images?
  phrasing_ops: 3
  slug: beatapi-effects-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Upload local assets and use the returned HTTPS URL as workflow input.
  name: BeatAPI Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file for workflows
    question: How do I upload an image or video so I can use it as input in a workflow?
  phrasing_ops: 1
  slug: beatapi-files-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  conformant_ops: 0
  description: Discover BeatAPI generation models and create image or video tasks.
  name: BeatAPI Generation API
  phrasing_intents:
  - id: listGenerationModels
    intent: List image and video generation models
    question: Which image and video generation models does BeatAPI support?
  - id: createImageGenerationTask
    intent: Generate an image asynchronously
    question: How do I generate an image asynchronously?
  - id: createVideoGenerationTask
    intent: Generate a video asynchronously
    question: How do I generate a video asynchronously?
  phrasing_ops: 3
  slug: beatapi-generation-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Create music video tasks from images, audio, and optional creative controls.
  name: BeatAPI Music Video API
  phrasing_intents:
  - id: createMusicVideoTask
    intent: Create a music video task
    question: Can I generate a music video from a music video URL?
  - id: editMusicVideoShot
    intent: Edit a music video storyboard shot
    question: How do I change the visuals of one shot in a music video?
  - id: getMusicVideoShotMedia
    intent: Get a music video storyboard shot's media URL
    question: Where is the generated video for one music video shot?
  - id: composeMusicVideoTask
    intent: Compose a music video from selected shots
    question: How do I assemble the final music video from storyboard shots?
  phrasing_ops: 4
  slug: beatapi-music-video-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Create and manage short-lived BeatAPI browser sessions for live AI video effects.
  name: BeatAPI Realtime Video API
  phrasing_intents:
  - id: createRealtimeSession
    intent: Reserve a short-lived browser video session
    question: How do I reserve a browser video session that expires automatically?
  - id: getRealtimeSession
    intent: Get a browser video session
    question: What is the status of my browser video session?
  - id: closeRealtimeSession
    intent: Close a browser video session
    question: How do I end a browser video session early?
  phrasing_ops: 3
  slug: beatapi-realtime-video-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: The Social Data API from BeatAPI — 1 operation(s) for social data.
  name: BeatAPI Social Data API
  phrasing_intents:
  - id: callSocialData
    intent: Call a social data action
    question: How do I fetch social data through BeatAPI's catalogued actions?
  phrasing_ops: 1
  slug: beatapi-social-data-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Poll task status and read output URLs.
  name: BeatAPI Tasks API
  phrasing_intents:
  - id: getTask
    intent: Check status of an asynchronous task
    question: Has my image generation or video task finished?
  phrasing_ops: 1
  slug: beatapi-tasks-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Discover enabled text models and call them through OpenAI, Anthropic, or Gemini-compatible request formats.
  name: BeatAPI Text API
  phrasing_intents:
  - id: listTextModels
    intent: List text models enabled for my environment
    question: Which text models are enabled for my BeatAPI environment?
  - id: createTextResponse
    intent: Get a reasoning or tool call response
    question: How do I send a prompt to a reasoning model and get its tools back?
  - id: createChatCompletion
    intent: Chat with a model over the OpenAI chat endpoint
    question: Can I use the OpenAI chat endpoint to chat with a model?
  - id: createMessage
    intent: Send a message to an Anthropic-compatible model
    question: How do I send a message to an Anthropic-compatible model?
  - id: generateGeminiCompatibleContent
    intent: Generate content with a Gemini-compatible request
    question: Can I call Gemini's generateContent endpoint through BeatAPI?
  phrasing_ops: 5
  slug: beatapi-text-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Inspect task totals and account concurrency.
  name: BeatAPI Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get account spend and concurrency
    question: How much has my account spent on BeatAPI this month?
  - id: listUsageRecords
    intent: List billed usage records
    question: Which models did my account use and how much did each cost?
  - id: getUsageRecord
    intent: Get one usage record
    question: How much did a specific task cost?
  phrasing_ops: 3
  slug: beatapi-usage-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Analyze uploaded videos with standard or deep multimodal reasoning.
  name: BeatAPI Video Analysis API
  phrasing_intents:
  - id: createVideoAnalysisTask
    intent: Analyze an uploaded video
    question: How do I get a captioned transcript of a video I uploaded?
  phrasing_ops: 1
  slug: beatapi-video-analysis-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Search the web, read pages as Markdown or plain text, list the pages of a site and research a question.
  name: BeatAPI Web Search API
  phrasing_intents:
  - id: searchWeb
    intent: Search the web for a query
    question: How do I find recent news articles about a topic?
  - id: readWebPages
    intent: Read the content of web pages
    question: How do I get the main text of a webpage?
  - id: mapWebsite
    intent: List the URLs of a website
    question: How do I find all the pages on a website?
  - id: researchWeb
    intent: Research a question with web sources
    question: How do I get research notes that cite sources for a question?
  phrasing_ops: 4
  slug: beatapi-web-search-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  description: Manage optional completion callbacks.
  name: BeatAPI Webhooks API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List my webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: createWebhookEndpoint
    intent: Register a webhook endpoint
    question: How do I get task success and failure events delivered to my server?
  - id: getWebhookEndpoint
    intent: Get a webhook endpoint
    question: What URL and events does one webhook endpoint deliver to?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL a webhook endpoint delivers to?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop task events being delivered to a callback URL?
  phrasing_ops: 5
  slug: beatapi-webhooks-api
- baseURL: https://api.beatapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: Discover the workflow IDs available for task creation.
  name: BeatAPI Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List video workflows
    question: What video workflows can I launch?
  phrasing_ops: 1
  slug: beatapi-workflows-api
artifact_total: 70
asyncapis:
- description: ''
  name: Beatapi Webhooks
  slug: beatapi-webhooks
common:
- group: other
  href: https://artifacts.apis.io/beatapi/capabilities/beatapi-capability-edges.yml
  title: BeatAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/beatapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/beatapi/agentic-access/beatapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beatapi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/beatapi/rules/beatapi-rules.yml
  title: ''
  type: Spectral
  url: rules/beatapi-rules.yml
- group: design
  href: https://artifacts.apis.io/beatapi/json-ld/beatapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beatapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/beatapi/vocabulary/beatapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beatapi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beatapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beatapi/asyncapi/beatapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beatapi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/beatapi/data-model/beatapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beatapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/beatapi/conventions/beatapi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/beatapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/beatapi/conventions/beatapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beatapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/beatapi/authentication/beatapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beatapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/beatapi/errors/beatapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beatapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beatapi/conformance/beatapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beatapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beatapi/llms/beatapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beatapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/beatapi/well-known/beatapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beatapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/beatapi/hosts/beatapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beatapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/beatapi/vendors/beatapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beatapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/beatapi/packages/beatapi-packages.yml
  title: ''
  type: SDKs
  url: packages/beatapi-packages.yml
- group: build
  href: https://artifacts.apis.io/beatapi/packages/beatapi-packages.yml
  title: ''
  type: Packages
  url: packages/beatapi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beatapi.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beatapi.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://beatapi.io/pricing
- group: start
  title: ''
  type: Login
  url: https://beatapi.io/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BeatAPI
- group: start
  title: ''
  type: GettingStarted
  url: https://beatapi.io/dashboard/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://beatapi.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://beatapi.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beatapi.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.beatapi.io`.\n2
- group: docs
  title: ''
  type: APIReference
  url: https://docs.beatapi.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/beatapi/security/beatapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beatapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beatapi.io
- group: commercial
  href: https://artifacts.apis.io/beatapi/terms/beatapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beatapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beatapi/privacy/beatapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beatapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beatapi/eligibility/beatapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beatapi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/beatapi/data-license/beatapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beatapi-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/grokbot-growth
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/BeatCMO
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/readme-refiner
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/topic-map
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/indie-payment-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/beatapi-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/beatapi-veo-3-1
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/beatapi-nano-banana
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/beatapi-gpt-image
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/beatapi-seedance
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/beatapi-minimax-h3
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/awesome-jev
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/BeatGEO
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/BeatBrowser
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/codex-deepseek-worker
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/BeatCode
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/beatapi-agent-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/BeatSocial
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/omniscraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/BeatDesign
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beatapi/beatapi-saas-template
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://beatapi.io/openapi.json
  - status: null
    url: https://docs.beatapi.io/openapi.json
  - status: null
    url: https://docs.beatapi.io/mcp
  - status: 401
    url: https://beatapi.io/mcp
  - status: 200
    url: https://beatapi.io
  reason: partner-login
  state: gated
created: '2026-10-30'
description: BeatAPI is a unified API platform for AI agents, offering a single API key to access text, image, video models, social data, SEO data, and web search. It provides verified lower pricing for matched models and specifications, aiming to simplify integration for developers and enterprises. The service consolidates multiple AI capabilities into one cohesive endpoint, enhancing efficiency and reducing complexity for AI-driven applications.
image: https://beatapi.io/og/beatapi-home-social-card-v18.png
json_schemas:
- name: ApiKeyCreateRequest
  property_count: 5
  slug: beatapi-api-key-create-request
- name: ApiKeyListResponse
  property_count: 1
  slug: beatapi-api-key-list-response
- name: ApiKeySecretResponse
  property_count: 1
  slug: beatapi-api-key-secret-response
- name: ApiKeyUpdateRequest
  property_count: 6
  slug: beatapi-api-key-update-request
- name: CapabilityContract
  property_count: 24
  slug: beatapi-capability-contract
- name: CapabilityNext
  property_count: 3
  slug: beatapi-capability-next
- name: CapabilityRunRequest
  property_count: 9
  slug: beatapi-capability-run-request
- name: CapabilityRunResult
  property_count: 14
  slug: beatapi-capability-run-result
- name: CapabilitySearchPage
  property_count: 10
  slug: beatapi-capability-search-page
- name: DecisionRequest
  property_count: 5
  slug: beatapi-decision-request
- name: DecisionResponse
  property_count: 4
  slug: beatapi-decision-response
- name: DeleteResponse
  property_count: 1
  slug: beatapi-delete-response
- name: EditMusicVideoShotRequest
  property_count: 2
  slug: beatapi-edit-music-video-shot-request
- name: EffectListResponse
  property_count: 1
  slug: beatapi-effect-list-response
- name: EffectResponse
  property_count: 1
  slug: beatapi-effect-response
- name: FileResponse
  property_count: 1
  slug: beatapi-file-response
- name: ImageGenerationTaskCreateRequest
  property_count: 0
  slug: beatapi-image-generation-task-create-request
- name: MusicVideoTaskCreateRequest
  property_count: 0
  slug: beatapi-music-video-task-create-request
- name: NotificationSettingsUpdateRequest
  property_count: 3
  slug: beatapi-notification-settings-update-request
- name: PaymentListResponse
  property_count: 1
  slug: beatapi-payment-list-response
- name: RealtimeSessionCreateResponse
  property_count: 1
  slug: beatapi-realtime-session-create-response
- name: RealtimeSessionResponse
  property_count: 1
  slug: beatapi-realtime-session-response
- name: ShotMedia
  property_count: 9
  slug: beatapi-shot-media
- name: TaskResponse
  property_count: 1
  slug: beatapi-task-response
- name: TextModelList
  property_count: 2
  slug: beatapi-text-model-list
- name: TextPassthroughRequest
  property_count: 1
  slug: beatapi-text-passthrough-request
- name: TextPassthroughResponse
  property_count: 0
  slug: beatapi-text-passthrough-response
- name: UsageRecordListResponse
  property_count: 1
  slug: beatapi-usage-record-list-response
- name: UsageRecordResponse
  property_count: 1
  slug: beatapi-usage-record-response
- name: UsageResponse
  property_count: 1
  slug: beatapi-usage-response
- name: VideoAnalysisTaskCreateRequest
  property_count: 4
  slug: beatapi-video-analysis-task-create-request
- name: VideoGenerationTaskCreateRequest
  property_count: 0
  slug: beatapi-video-generation-task-create-request
- name: WebMapRequest
  property_count: 6
  slug: beatapi-web-map-request
- name: WebReadRequest
  property_count: 4
  slug: beatapi-web-read-request
- name: WebResearchResponse
  property_count: 8
  slug: beatapi-web-research-response
- name: WebSearchRequest
  property_count: 8
  slug: beatapi-web-search-request
- name: WebSearchResponse
  property_count: 8
  slug: beatapi-web-search-response
- name: WebhookEndpointListResponse
  property_count: 1
  slug: beatapi-webhook-endpoint-list-response
- name: WebhookEndpointResponse
  property_count: 1
  slug: beatapi-webhook-endpoint-response
- name: WorkflowListResponse
  property_count: 1
  slug: beatapi-workflow-list-response
jsonld:
- class_count: 120
  name: Beatapi Context
  property_count: 235
  slug: beatapi-context
layout: provider
modified: '2026-10-30'
name: BeatAPI
nav: Providers
network: true
overview: 'BeatAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Capabilities API, Decisions API, and 14 more. Tagged areas include Company, Artificial Intelligence, Platform, Unified API, and Data Integration.


  The BeatAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BeatAPI''s developer surface includes authentication, pricing, getting-started guide, changelog, engineering blog, documentation, API reference, and 50 more developer resources.'
plans:
- name: BeatAPI Plans Pricing
  plan_count: 0
  slug: beatapi-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: BeatAPI Rate Limits
  slug: beatapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: BeatAPI API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 4
  slug: beatapi-rules
score:
  band: strong
  composite: 57.8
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
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.8
  coverage:
    artifact_dirs: 42
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: unknown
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
screenshot: https://apis.io/screenshots/beatapi/beatapi-2026-11-03T121650.png
security:
- kind: authentication
  name: BeatAPI Authentication
  slug: beatapi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BeatAPI Domain Security
  slug: beatapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: beatapi-effect-task-creation
  slug: beatapi-effect-task-creation
  url: https://artifacts.apis.io/beatapi/skills/beatapi-effect-task-creation.md
- name: beatapi-manage-account-api-keys
  slug: beatapi-manage-account-api-keys
  url: https://artifacts.apis.io/beatapi/skills/beatapi-manage-account-api-keys.md
- name: beatapi-manage-webhook-endpoints
  slug: beatapi-manage-webhook-endpoints
  url: https://artifacts.apis.io/beatapi/skills/beatapi-manage-webhook-endpoints.md
- name: beatapi-realtime-video-session
  slug: beatapi-realtime-video-session
  url: https://artifacts.apis.io/beatapi/skills/beatapi-realtime-video-session.md
- name: beatapi-webhook-receiver
  slug: beatapi-webhook-receiver
  url: https://artifacts.apis.io/beatapi/skills/beatapi-webhook-receiver.md
slug: beatapi
tags:
- Company
- Artificial Intelligence
- Platform
- Unified API
- Data Integration
website: https://beatapi.io
---
