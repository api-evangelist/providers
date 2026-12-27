---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: AIHubMix Agentic Access
  operation_count: 30
  slug: aihubmix-agentic-access
  summary_line: 30 operations · 16 acting
api_count: 3
apis:
- baseURL: https://aihubmix.com
  baseurl_source: spec
  conformant_ops: 2
  description: AIHubMix native image, video, task, and model-discovery endpoints.
  name: AIHubMix AIHubMix Unified API
  phrasing_intents:
  - id: createAIHubMixImage
    intent: Generate an image with AIHubMix
    question: How do I generate a picture from a text prompt with AIHubMix?
  - id: listAIHubMixImages
    intent: List AI image tasks
    question: How do I see the image generation tasks my API key created?
  - id: getAIHubMixImage
    intent: Check an image generation task
    question: Has my image generation finished yet?
  - id: downloadAIHubMixImageResult
    intent: Download an image result
    question: How do I download one generated image from a task?
  - id: createAIHubMixVideo
    intent: Generate a video with AIHubMix
    question: How do I generate a video from a text prompt?
  - id: listAIHubMixVideos
    intent: List AI video tasks
    question: What AI video generation tasks has my key started?
  - id: getAIHubMixVideo
    intent: Check a video generation task
    question: Has my video generation finished?
  - id: downloadAIHubMixVideo
    intent: Download a generated video
    question: How do I download the video once it's generated?
  phrasing_ops: 14
  slug: aihubmix-aihubmix-unified-api-api
- baseURL: https://aihubmix.com
  baseurl_source: spec
  description: Anthropic-native endpoints (messages with Anthropic protocol).
  name: AIHubMix Anthropic Compatible API
  phrasing_intents:
  - id: messages_post
    intent: Send a message and get a model reply
    question: How do I send a chat message to Claude and get a reply?
  phrasing_ops: 1
  slug: aihubmix-anthropic-compatible-api
- baseURL: https://aihubmix.com
  baseurl_source: spec
  description: Google Gemini / Vertex AI endpoints.
  name: AIHubMix Google Vertex AI Compatible API
  phrasing_intents:
  - id: geminiGenerateContent
    intent: Generate text with Gemini
    question: How do I send a prompt to Gemini and get a response back?
  phrasing_ops: 1
  slug: aihubmix-google-vertex-ai-compatible-api
- baseURL: https://aihubmix.com
  baseurl_source: spec
  description: OpenAI-compatible endpoints (chat, completions, embeddings, images, audio, videos, moderations).
  name: AIHubMix OpenAI Compatible API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion from a conversation
    question: How do I get a model to continue a chat conversation?
  - id: createResponse
    intent: Generate a model response from a prompt
    question: Can I get a model to call my own tools or search the web?
  - id: createCompletion
    intent: Generate a text completion from a prompt
    question: How do I get a model to finish a piece of text I started?
  - id: createEmbedding
    intent: Create an embedding vector for text
    question: How do I turn a piece of text into a vector for similarity search?
  - id: createImage
    intent: Generate an image from a text prompt
    question: How do I generate an image from a description?
  - id: createVideo
    intent: Generate a video from a prompt
    question: How do I create a video from a text prompt?
  - id: GetVideo
    intent: Get a generated video's metadata
    question: Has my generated video finished processing?
  - id: DeleteVideo
    intent: Delete a generated video
    question: How do I permanently delete a completed video?
  phrasing_ops: 14
  slug: aihubmix-openai-compatible-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/aihubmix/capabilities/aihubmix-capability-edges.yml
  title: AIHubMix Business Capability Map
  type: CapabilityMap
  url: capabilities/aihubmix-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aihubmix/agentic-access/aihubmix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aihubmix-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aihubmix/rules/aihubmix-rules.yml
  title: ''
  type: Spectral
  url: rules/aihubmix-rules.yml
- group: design
  href: https://artifacts.apis.io/aihubmix/json-ld/aihubmix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aihubmix-context.jsonld
- group: design
  href: https://artifacts.apis.io/aihubmix/vocabulary/aihubmix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aihubmix-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aihubmix/data-model/aihubmix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aihubmix-data-model.yml
- group: build
  href: https://artifacts.apis.io/aihubmix/cli/aihubmix-cli.yml
  title: ''
  type: CLI
  url: cli/aihubmix-cli.yml
- group: design
  href: https://artifacts.apis.io/aihubmix/errors/aihubmix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aihubmix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aihubmix/conformance/aihubmix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aihubmix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aihubmix/llms/aihubmix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aihubmix-llms.txt
- group: other
  href: https://artifacts.apis.io/aihubmix/a2a/aihubmix-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aihubmix-a2a.yml
- group: agent
  href: https://artifacts.apis.io/aihubmix/well-known/aihubmix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aihubmix-well-known.yml
- group: other
  href: https://artifacts.apis.io/aihubmix/hosts/aihubmix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aihubmix-hosts.yml
- group: other
  href: https://artifacts.apis.io/aihubmix/vendors/aihubmix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aihubmix-vendors.yml
- group: build
  href: https://artifacts.apis.io/aihubmix/packages/aihubmix-packages.yml
  title: ''
  type: SDKs
  url: packages/aihubmix-packages.yml
- group: build
  href: https://artifacts.apis.io/aihubmix/packages/aihubmix-packages.yml
  title: ''
  type: Packages
  url: packages/aihubmix-packages.yml
- group: auth
  href: https://artifacts.apis.io/aihubmix/authentication/aihubmix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aihubmix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aihubmix/security/aihubmix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aihubmix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aihubmix.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aihubmix.com/en
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aihubmix.com/en/api-reference/openai-compatible/create-a-chat-completion
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aihubmix.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aihubmix.com/en/quick-start
- group: company
  title: ''
  type: Blog
  url: https://aihubmix.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aihubmix.com/en/update/News
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AIhubmix
- group: start
  title: ''
  type: Login
  url: https://console.aihubmix.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aihubmix.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aihubmix.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aihubmix.com
- group: other
  title: ''
  type: Playground
  url: https://playground.aihubmix.com
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.aihubmix.com/llms.txt
- group: agent
  title: ''
  type: MCPServer
  url: https://aihubmix.com/mcp
- group: commercial
  href: https://artifacts.apis.io/aihubmix/terms/aihubmix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aihubmix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aihubmix/privacy/aihubmix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aihubmix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aihubmix/eligibility/aihubmix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aihubmix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aihubmix/ai-preferences/aihubmix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aihubmix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aihubmix/data-license/aihubmix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aihubmix-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aihubmix/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.aihubmix.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.aihubmix.com/.well-known/skills/index.json
created: '2026-10-13'
description: AIHubMix is an AI model routing gateway that exposes hundreds of large language, image, video and audio models from many vendors behind one API key, with OpenAI-compatible, Anthropic-compatible and Google Gemini/Vertex-compatible endpoints plus its own unified image, video and task APIs, pay-as-you-go billing, a remote MCP server, a command-line tool and agent skills.
image: https://aihubmix.com/og/default.png
json_schemas:
- name: CreateMessageParams
  property_count: 18
  slug: aihubmix-anthropic-create-message-params
- name: CreateChatCompletionRequest
  property_count: 36
  slug: aihubmix-create-chat-completion-request
- name: CreateCompletionRequest
  property_count: 18
  slug: aihubmix-create-completion-request
- name: CreateImageRequest
  property_count: 14
  slug: aihubmix-create-image-request
- name: CreateModerationResponse
  property_count: 3
  slug: aihubmix-create-moderation-response
- name: CreateTranscriptionRequest
  property_count: 12
  slug: aihubmix-create-transcription-request
jsonld:
- class_count: 120
  name: Aihubmix Context
  property_count: 189
  slug: aihubmix-context
layout: provider
mcp_servers:
- description: ''
  name: AIHubMix MCP Server
  slug: mcp
modified: '2026-10-13'
name: AIHubMix
nav: Providers
network: true
overview: 'AIHubMix publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including AIHubMix Unified API, Anthropic Compatible API, Google Vertex AI Compatible API, and 1 more. Tagged areas include Company, Artificial Intelligence, LLM, Model Routing, and AI Gateway.


  The AIHubMix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AIHubMix''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, changelog, and 34 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: AIHubMix API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 2
  slug: aihubmix-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.49
  coverage:
    artifact_dirs: 35
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 80.7
    discoverability: 71.7
    operational_transparency: 38.1
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aihubmix/aihubmix-2026-11-03T120502.png
security:
- kind: authentication
  name: AIHubMix Authentication
  slug: aihubmix-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: AIHubMix Domain Security
  slug: aihubmix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aihubmix
tags:
- Company
- Artificial Intelligence
- LLM
- Model Routing
- AI Gateway
- Generative AI
- MCP
website: https://aihubmix.com
---
