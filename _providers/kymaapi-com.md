---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: kymaapi-com Agentic Access
  operation_count: 52
  slug: kymaapi-com-agentic-access
  summary_line: 52 operations · 28 acting
api_count: 1
apis:
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  description: The Audio API from kymaapi-com — 5 operation(s) for audio.
  name: kymaapi-com Audio API
  phrasing_intents:
  - id: createAudioTranscription
    intent: Transcribe speech to text
    question: How do I turn an audio recording into text?
  - id: createAudioUnderstand
    intent: Answer questions about audio (retired)
    question: Can I still ask questions about an audio file, like what music or tone it contains?
  - id: createSpeech
    intent: Synthesize speech from text
    question: How do I turn written text into spoken audio?
  - id: createMusic
    intent: Generate a music track from text
    question: Can I generate a music track just by describing it?
  - id: createSoundEffect
    intent: Generate a sound effect from text
    question: Can I generate a sound effect like a door slam or explosion from a description?
  phrasing_ops: 5
  slug: kymaapi-com-audio-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  description: Account management and API keys
  name: kymaapi-com Auth API
  phrasing_intents:
  - id: register
    intent: Create an account and get an API key
    question: How do I sign up for a new account and get an API key?
  - id: login
    intent: Sign in and get a session token
    question: How do I log in and get a session token?
  - id: getMe
    intent: Get my own account identity
    question: Which account am I signed in as?
  - id: listKeys
    intent: List my API keys
    question: Which API keys do I have, and how much have they cost?
  - id: getLimits
    intent: Check my rate limits and tier
    question: What rate limits apply to my account tier?
  phrasing_ops: 5
  slug: kymaapi-com-auth-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  description: Chat completion endpoints (OpenAI + Anthropic format)
  name: kymaapi-com Chat API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion with structured outputs
    question: How do I get a model to answer a chat conversation with structured output?
  - id: createMessage
    intent: Generate an Anthropic-style chat response
    question: Can I send a chat request to the Anthropic Messages API format?
  phrasing_ops: 2
  slug: kymaapi-com-chat-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  description: The Completions API from kymaapi-com — 1 operation(s) for completions.
  name: kymaapi-com Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Get a text completion (legacy)
    question: How do I get a prompt completed with the older text-completion endpoint?
  phrasing_ops: 1
  slug: kymaapi-com-completions-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  description: Balance and pricing
  name: kymaapi-com Credits API
  phrasing_intents:
  - id: getBalance
    intent: Check my credit balance
    question: How many credits do I have left?
  phrasing_ops: 1
  slug: kymaapi-com-credits-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  description: The Decisions API from kymaapi-com — 1 operation(s) for decisions.
  name: kymaapi-com Decisions API
  phrasing_intents:
  - id: createDecision
    intent: Ask a model to pick options for questions
    question: Can a model pick one option per question instead of writing prose?
  phrasing_ops: 1
  slug: kymaapi-com-decisions-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Auto-configuration and capability discovery (no auth required)
  name: kymaapi-com Discovery API
  phrasing_intents:
  - id: getConfig
    intent: Get full agent auto-configuration
    question: What base URL and default model should my agent use?
  - id: getCapabilities
    intent: Get the gateway's AI capabilities
    question: How many models does the gateway support and what are its limits?
  - id: getPricing
    intent: Get per-model token pricing
    question: How much does each model cost per million input and output tokens?
  - id: getUptime
    intent: Get per-model uptime percentages
    question: Which models have the highest uptime over the last 7 days?
  - id: getStatus
    intent: Check the service status
    question: Is the service up and running right now?
  phrasing_ops: 5
  slug: kymaapi-com-discovery-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  description: The Embeddings API from kymaapi-com — 1 operation(s) for embeddings.
  name: kymaapi-com Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Create vector embeddings for text
    question: How do I turn a search phrase into a vector for retrieval?
  phrasing_ops: 1
  slug: kymaapi-com-embeddings-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  description: The Images API from kymaapi-com — 2 operation(s) for images.
  name: kymaapi-com Images API
  phrasing_intents:
  - id: createImageGeneration
    intent: Generate or edit images asynchronously
    question: How do I generate a logo or poster from a text prompt?
  - id: getJob
    intent: Check an image generation job
    question: Has my image generation job finished?
  phrasing_ops: 2
  slug: kymaapi-com-images-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Model catalog, recommendations, and filtering
  name: kymaapi-com Models API
  phrasing_intents:
  - id: listModels
    intent: List available models with pricing and context windows
    question: Which models support vision and reasoning, and what do they cost?
  - id: recommendModel
    intent: Recommend a model for a use case or agent
    question: Which model is recommended for coding agents?
  phrasing_ops: 2
  slug: kymaapi-com-models-api
- baseURL: https://kymaapi.com/v1
  baseurl_source: declared
  description: The Video API from kymaapi-com — 1 operation(s) for video.
  name: kymaapi-com Video API
  phrasing_intents:
  - id: createVideoGeneration
    intent: Generate a video from text
    question: How do I generate a short cartoon video from a text prompt?
  phrasing_ops: 1
  slug: kymaapi-com-video-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/kymaapi-com/capabilities/kymaapi-com-capability-edges.yml
  title: kymaapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/kymaapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kymaapi-com/agentic-access/kymaapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kymaapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kymaapi-com/plans/kymaapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kymaapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kymaapi-com/rules/kymaapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kymaapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kymaapi-com/json-ld/kymaapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kymaapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kymaapi-com/vocabulary/kymaapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kymaapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kymaapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kymaapi-com/data-model/kymaapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kymaapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kymaapi-com/changelog/kymaapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kymaapi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/kymaapi-com/authentication/kymaapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kymaapi-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://kymaapi.com/status
- group: design
  href: https://artifacts.apis.io/kymaapi-com/lifecycle/kymaapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kymaapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kymaapi-com/errors/kymaapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kymaapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kymaapi-com/conformance/kymaapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kymaapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kymaapi-com/llms/kymaapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kymaapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kymaapi-com/a2a/kymaapi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kymaapi-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/kymaapi-com/mcp/kymaapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kymaapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kymaapi-com/mcp/kymaapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kymaapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kymaapi-com/well-known/kymaapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kymaapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kymaapi-com/hosts/kymaapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kymaapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kymaapi-com/vendors/kymaapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kymaapi-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://kymaapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/kymaapi-com/security/kymaapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kymaapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kymaapi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kymaapi.com/usage
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kymaapi.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kymaapi.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kymaapi.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://kymaapi.com/status
- group: company
  title: ''
  type: Blog
  url: https://kymaapi.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kyma-api
- group: commercial
  title: ''
  type: Pricing
  url: https://kymaapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://kymaapi.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kymaapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kymaapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/kymaapi-com/terms/kymaapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kymaapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kymaapi-com/privacy/kymaapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kymaapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kymaapi-com/eligibility/kymaapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kymaapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kymaapi-com/ai-preferences/kymaapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kymaapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kymaapi-com/data-license/kymaapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kymaapi-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kyma-api/kyma-gen-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kyma-api/kyma-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kyma-api/kyma-mcp-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kymaapi.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.kymaapi.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.kymaapi.com/.well-known/skills/index.json
created: '2026-10-30'
description: Kyma API is an LLM API gateway that provides a single API key to access over 119 AI models across text, image, video, speech, and transcription domains. It offers real-time uptime metrics per model, a developer dashboard, pricing transparency, and extensive documentation. The platform emphasizes ease of integration, scalability, and monitoring for developers building AI-powered applications.
finops:
- has_sources: true
  method: derived
  name: kymaapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: kymaapi-com-finops
  template: true
image: https://mintcdn.com/kyma/Ir71WrmY8XrY4SLl/logo/light.svg?fit=max&auto=format&n=Ir71WrmY8XrY4SLl&q=85&s=dcfc23077ffc3b8109d9c3d5d8c4cfc3
json_schemas:
- name: AnthropicMessageRequest
  property_count: 6
  slug: kymaapi-com-anthropic-message-request
- name: AudioBilling
  property_count: 6
  slug: kymaapi-com-audio-billing
- name: ChatCompletionRequest
  property_count: 8
  slug: kymaapi-com-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: kymaapi-com-chat-completion-response
- name: ImageJob
  property_count: 11
  slug: kymaapi-com-image-job
- name: ModelList
  property_count: 3
  slug: kymaapi-com-model-list
- name: VideoJob
  property_count: 11
  slug: kymaapi-com-video-job
jsonld:
- class_count: 11
  name: Kymaapi Com Context
  property_count: 71
  slug: kymaapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.kymaapi.com.
  name: kymaapi-com MCP Server
  slug: kymaapi-com-mcp-yml
modified: '2026-10-30'
name: kymaapi-com
nav: Providers
network: true
overview: 'kymaapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Audio API, Auth API, Chat API, and 8 more. Tagged areas include LLM, API Gateway, Artificial Intelligence, Machine Learning, and Developer Tools.


  The kymaapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  kymaapi-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 39 more developer resources.'
plans:
- name: kymaapi-com Plans Pricing
  plan_count: 1
  slug: kymaapi-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: kymaapi-com Rate Limits
  slug: kymaapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: kymaapi-com API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: kymaapi-com-rules
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.76
  coverage:
    artifact_dirs: 47
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 62.1
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kymaapi-com/kymaapi-com-2026-11-03T134617.png
security:
- kind: authentication
  name: kymaapi-com Authentication
  slug: kymaapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: kymaapi-com Domain Security
  slug: kymaapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: chat-completion
  slug: kymaapi-com-chat-completion-skill
  url: https://artifacts.apis.io/kymaapi-com/skills/kymaapi-com-chat-completion-skill.md
slug: kymaapi-com
tags:
- LLM
- API Gateway
- Artificial Intelligence
- Machine Learning
- Developer Tools
website: https://kymaapi.com/
---
