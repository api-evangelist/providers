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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: SpicyAPI Agentic Access
  operation_count: 24
  slug: spicyapi-agentic-access
  summary_line: 24 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.spicyapi.ai
  baseurl_source: declared
  description: The Account API from SpicyAPI — 2 operation(s) for account.
  name: SpicyAPI Account API
  phrasing_intents:
  - id: getUsage
    intent: Get usage for my API key
    question: How much have I spent on tasks with my own API key?
  - id: getCreditBalance
    intent: Get my credit balance
    question: How much credit do I have left?
  phrasing_ops: 2
  slug: spicyapi-account-api
- baseURL: https://api.spicyapi.ai
  baseurl_source: declared
  description: The Media API from SpicyAPI — 3 operation(s) for media.
  name: SpicyAPI Media API
  phrasing_intents:
  - id: createUploadUrl
    intent: Create a presigned upload URL for media
    question: How do I upload an image or video for a task without using the media API?
  - id: commitUploadedFile
    intent: Commit a completed direct upload
    question: How do I turn a direct upload into an immutable file?
  - id: createDownloadUrl
    intent: Create a short-lived download URL for a task output
    question: How do I download a task's output file?
  phrasing_ops: 3
  slug: spicyapi-media-api
- baseURL: https://api.spicyapi.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Models API from SpicyAPI — 3 operation(s) for models.
  name: SpicyAPI Models API
  phrasing_intents:
  - id: listModels
    intent: List callable models and prices
    question: Which models can I call and what do they cost?
  - id: getModel
    intent: Get a model's input schema
    question: What input schema does a specific model expect?
  - id: listPublicCatalog
    intent: Browse the public model catalogue
    question: Which models are available before I sign up?
  phrasing_ops: 3
  slug: spicyapi-models-api
- baseURL: https://api.spicyapi.ai
  baseurl_source: declared
  description: OpenAI / Anthropic protocol shells under `/v1` and the Google Gemini shell under `/v1beta`. They share API keys, limits, validation and billing with `/api/v1` but use the external protocol's own reque
  name: SpicyAPI OpenAI Compatible API
  phrasing_intents:
  - id: listOpenAIModels
    intent: List callable models
    question: Which models can I call right now?
  - id: createChatCompletion
    intent: Chat with a model
    question: How do I send a chat completion request to a model?
  - id: createResponse
    intent: Use the OpenAI Responses API subset
    question: Can I send an input and instructions to a model as a Responses API request?
  - id: createMessage
    intent: Send an Anthropic Messages request
    question: How do I send a message to a model in the Anthropic Messages format?
  - id: geminiGenerateContent
    intent: Generate content with Google Gemini
    question: How do I send a Gemini generateContent request to a model?
  - id: geminiStreamGenerateContent
    intent: Stream Gemini content generation
    question: Can I stream Gemini content generation with the SSE alt format?
  - id: createVideo
    intent: Generate a video from a prompt
    question: How do I generate a video from a text prompt?
  - id: retrieveVideo
    intent: Check a video generation task
    question: Has my video generation finished?
  phrasing_ops: 9
  slug: spicyapi-openai-compatible-api
- baseURL: https://api.spicyapi.ai
  baseurl_source: declared
  description: The Tasks API from SpicyAPI — 7 operation(s) for tasks.
  name: SpicyAPI Tasks API
  phrasing_intents:
  - id: quoteTask
    intent: Get a quote before reserving funds for a generation task
    question: How do I check the cost of a generation task before I reserve funds?
  - id: createTask
    intent: Create a generation task and reserve funds
    question: How do I start a generation task and hold the estimated cost?
  - id: recordInfo
    intent: Get a generation task's result
    question: How do I fetch the output of a generation task I already created?
  - id: streamTask
    intent: Stream a text model's answer in real time
    question: Can I stream a text model's answer chunk by chunk over Server-Sent Events?
  - id: retryTask
    intent: Retry a failed or expired generation task
    question: How do I retry a generation task that failed or expired?
  - id: purgeTask
    intent: Destroy a finished task's stored content
    question: How do I delete the stored media and prompt of a finished generation task?
  - id: listTasks
    intent: List generation tasks for my API key
    question: Which generation tasks has my API key created recently?
  phrasing_ops: 7
  slug: spicyapi-tasks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Spicyapi Webhooks
  slug: spicyapi-webhooks
common:
- group: other
  href: https://artifacts.apis.io/spicyapi/capabilities/spicyapi-capability-edges.yml
  title: SpicyAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/spicyapi-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://spicyapi.ai/legal/reporting
- group: agent
  href: https://artifacts.apis.io/spicyapi/agentic-access/spicyapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spicyapi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spicyapi/rate-limits/spicyapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spicyapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spicyapi/plans/spicyapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spicyapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spicyapi/rules/spicyapi-rules.yml
  title: ''
  type: Spectral
  url: rules/spicyapi-rules.yml
- group: design
  href: https://artifacts.apis.io/spicyapi/json-ld/spicyapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spicyapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/spicyapi/vocabulary/spicyapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spicyapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spicyapi/asyncapi/spicyapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spicyapi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spicyapi/data-model/spicyapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spicyapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/spicyapi/conventions/spicyapi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spicyapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/spicyapi/conventions/spicyapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spicyapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/spicyapi/errors/spicyapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spicyapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spicyapi/conformance/spicyapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spicyapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spicyapi/llms/spicyapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spicyapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/spicyapi/mcp/spicyapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spicyapi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/spicyapi/well-known/spicyapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spicyapi-security.txt
- group: agent
  href: https://artifacts.apis.io/spicyapi/well-known/spicyapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spicyapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/spicyapi/hosts/spicyapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spicyapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/spicyapi/vendors/spicyapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spicyapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/spicyapi/packages/spicyapi-packages.yml
  title: ''
  type: Packages
  url: packages/spicyapi-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://spicyapi.ai/trust
- group: start
  title: ''
  type: Sandbox
  url: https://spicyapi.ai/console
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@spicyapi/sdk
- group: auth
  href: https://artifacts.apis.io/spicyapi/authentication/spicyapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spicyapi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spicyapi/security/spicyapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spicyapi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spicyapi/security/spicyapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spicyapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spicyapi.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spicyapi.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spicyapi.ai/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://spicyapi.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://spicyapi.ai/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spicyapi.ai/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spicyapi.ai/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spicyapi-ai
- group: start
  title: ''
  type: Login
  url: https://spicyapi.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://spicyapi.ai/register
- group: commercial
  title: ''
  type: Pricing
  url: https://spicyapi.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spicyapi.ai/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spicyapi.ai/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spicyapi.ai
- group: commercial
  href: https://artifacts.apis.io/spicyapi/terms/spicyapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spicyapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spicyapi/privacy/spicyapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spicyapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spicyapi/eligibility/spicyapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spicyapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spicyapi/ai-preferences/spicyapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spicyapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spicyapi/data-license/spicyapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spicyapi-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/spicyapi-ai/spicy-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://spicyapi.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://spicyapi.ai/.well-known/skills/index.json
created: '2026-10-09'
description: SpicyAPI is a pay-as-you-go aggregator for generative media and chat models. One API key reaches image, video, audio and LLM models through an async jobs API (quote, create task, poll, stream, retry) plus OpenAI-, Anthropic- and Gemini-compatible endpoints (chat completions, responses, messages, generateContent, videos), with a model catalog, usage and credit endpoints, signed upload/download URLs, webhooks and first-party SDKs.
finops:
- has_sources: true
  method: derived
  name: SpicyAPI Finops
  primary_unit: image
  service_category: ''
  slug: spicyapi-finops
  template: false
image: https://spicyapi.ai/opengraph-image
json_schemas:
- name: APIKeyUsageEnvelope
  property_count: 4
  slug: spicyapi-apikey-usage-envelope
- name: BalanceEnvelope
  property_count: 4
  slug: spicyapi-balance-envelope
- name: ChatCompletionRequest
  property_count: 14
  slug: spicyapi-chat-completion-request
- name: ChatCompletion
  property_count: 6
  slug: spicyapi-chat-completion
- name: CreateTaskRequest
  property_count: 5
  slug: spicyapi-create-task-request
- name: DownloadURLEnvelope
  property_count: 4
  slug: spicyapi-download-urlenvelope
- name: DownloadURLRequest
  property_count: 2
  slug: spicyapi-download-urlrequest
- name: FileCommitEnvelope
  property_count: 4
  slug: spicyapi-file-commit-envelope
- name: GeminiGenerateContentRequest
  property_count: 5
  slug: spicyapi-gemini-generate-content-request
- name: ModelEnvelope
  property_count: 4
  slug: spicyapi-model-envelope
- name: ModelListEnvelope
  property_count: 4
  slug: spicyapi-model-list-envelope
- name: OpenAIModelList
  property_count: 2
  slug: spicyapi-open-aimodel-list
- name: PublicCatalogEnvelope
  property_count: 4
  slug: spicyapi-public-catalog-envelope
- name: ResponseObject
  property_count: 9
  slug: spicyapi-response-object
- name: UploadURLEnvelope
  property_count: 4
  slug: spicyapi-upload-urlenvelope
- name: UploadURLRequest
  property_count: 2
  slug: spicyapi-upload-urlrequest
jsonld:
- class_count: 49
  name: Spicyapi Context
  property_count: 196
  slug: spicyapi-context
layout: provider
mcp_servers:
- description: ''
  name: SpicyAPI MCP Server
  slug: spicyapi-mcp-server
modified: '2026-10-09'
name: SpicyAPI
nav: Providers
network: true
overview: 'SpicyAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Media API, Models API, and 2 more. Tagged areas include Company, Artificial Intelligence, Generative Media, LLM, and Video Generation.


  The SpicyAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SpicyAPI''s developer surface includes sandbox, authentication, documentation, API reference, engineering blog, changelog, getting-started guide, and 42 more developer resources.'
plans:
- name: SpicyAPI Plans Pricing
  plan_count: 7
  slug: spicyapi-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: SpicyAPI Rate Limits
  slug: spicyapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: SpicyAPI API Rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 7
  slug: spicyapi-rules
score:
  band: exemplar
  composite: 71.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 17.9
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.24
  coverage:
    artifact_dirs: 39
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 71.4
    discoverability: 81.7
    operational_transparency: 66.7
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spicyapi/spicyapi-2026-10-11T130144.png
security:
- kind: authentication
  name: SpicyAPI Authentication
  slug: spicyapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SpicyAPI Domain Security
  slug: spicyapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SpicyAPI Vulnerability Disclosure
  slug: spicyapi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spicyapi
tags:
- Company
- Artificial Intelligence
- Generative Media
- LLM
- Video Generation
- Image Generation
- Model Aggregator
website: https://spicyapi.ai
---
