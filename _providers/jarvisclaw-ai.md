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
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: false
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 287
  human_in_the_loop: 0
  name: jarvisclaw-ai Agentic Access
  operation_count: 447
  slug: jarvisclaw-ai-agentic-access
  summary_line: 447 operations · 287 acting
api_count: 1
apis:
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The A2a API from jarvisclaw-ai — 1 operation(s) for a2a.
  name: jarvisclaw-ai A2a API
  phrasing_intents:
  - id: a2aInvoke
    intent: Call an A2A JSON-RPC method
    question: How do I send a task to another agent over A2A?
  phrasing_ops: 1
  slug: jarvisclaw-ai-a2a-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Audio API from jarvisclaw-ai — 4 operation(s) for audio.
  name: jarvisclaw-ai Audio API
  phrasing_intents:
  - id: audioGeneration
    intent: Generate music or sound effects from text
    question: Can I generate a soundtrack for a scene from a text prompt?
  - id: textToSpeech
    intent: Convert text into spoken speech
    question: How do I turn a script into natural-sounding speech?
  - id: speechToText
    intent: Transcribe spoken audio to text
    question: Can I get a transcript of a voice recording?
  - id: audioTranslation
    intent: Translate spoken audio into English
    question: How do I translate a foreign-language audio clip into English?
  phrasing_ops: 4
  slug: jarvisclaw-ai-audio-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Completions API from jarvisclaw-ai — 1 operation(s) for completions.
  name: jarvisclaw-ai Completions API
  phrasing_intents:
  - id: completions
    intent: Generate a text completion from a prompt
    question: How do I get a model to finish a piece of text I start?
  phrasing_ops: 1
  slug: jarvisclaw-ai-completions-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Edits API from jarvisclaw-ai — 1 operation(s) for edits.
  name: jarvisclaw-ai Edits API
  phrasing_intents:
  - id: edits
    intent: Edit text with an instruction
    question: Can I fix grammar in a paragraph with an instruction?
  phrasing_ops: 1
  slug: jarvisclaw-ai-edits-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Embeddings API from jarvisclaw-ai — 1 operation(s) for embeddings.
  name: jarvisclaw-ai Embeddings API
  phrasing_intents:
  - id: embeddings
    intent: Generate vector embeddings for text
    question: How do I turn a search phrase into a vector embedding?
  phrasing_ops: 1
  slug: jarvisclaw-ai-embeddings-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Images API from jarvisclaw-ai — 2 operation(s) for images.
  name: jarvisclaw-ai Images API
  phrasing_intents:
  - id: imageEdits
    intent: Edit an existing image with a prompt
    question: How do I change part of an existing image with a text prompt?
  - id: imageGeneration
    intent: Generate images from text prompts
    question: How do I generate an image from a text description?
  phrasing_ops: 2
  slug: jarvisclaw-ai-images-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Intent API from jarvisclaw-ai — 6 operation(s) for intent.
  name: jarvisclaw-ai Intent API
  phrasing_intents:
  - id: intentDiscover
    intent: Discover AI providers for a capability
    question: Which AI providers can generate images in the federation?
  - id: intentExecute
    intent: Resolve and execute an agent intent end to end
    question: How do I get an agent to resolve and execute a natural language intent in one call?
  - id: intentExecuteBudget
    intent: Execute an intent under a hard budget
    question: How do I get JarvisClaw to resolve and execute a task under a set USD spend limit?
  - id: intentResolve
    intent: Rank providers for a structured intent
    question: Which provider best matches a structured intent with constraints?
  - id: intentResolveNatural
    intent: Rank providers for a plain-text intent
    question: How do I turn a free-text request like 'find the cheapest image generation' into ranked provider candidates?
  - id: intentSubscribe
    intent: Subscribe to recurring intent fulfillment
    question: How do I set up an agent to fulfill an intent on a schedule?
  phrasing_ops: 6
  slug: jarvisclaw-ai-intent-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Marketplace API from jarvisclaw-ai — 421 operation(s) for marketplace.
  name: jarvisclaw-ai Marketplace API
  slug: jarvisclaw-ai-marketplace-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Messages API from jarvisclaw-ai — 1 operation(s) for messages.
  name: jarvisclaw-ai Messages API
  phrasing_intents:
  - id: messages
    intent: Send a message to Claude
    question: How do I send a prompt to Claude through the Anthropic Messages API?
  phrasing_ops: 1
  slug: jarvisclaw-ai-messages-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Moderations API from jarvisclaw-ai — 1 operation(s) for moderations.
  name: jarvisclaw-ai Moderations API
  phrasing_intents:
  - id: moderations
    intent: Moderate text for policy violations
    question: Is this text hateful, harassing or violent?
  phrasing_ops: 1
  slug: jarvisclaw-ai-moderations-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Prompt Coach API from jarvisclaw-ai — 1 operation(s) for prompt coach.
  name: jarvisclaw-ai Prompt Coach API
  phrasing_intents:
  - id: promptCoachOptimize
    intent: Optimize a prompt for a target model
    question: Can I get a more specific, better-structured version of my prompt?
  phrasing_ops: 1
  slug: jarvisclaw-ai-prompt-coach-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Realtime API from jarvisclaw-ai — 1 operation(s) for realtime.
  name: jarvisclaw-ai Realtime API
  phrasing_intents:
  - id: realtime
    intent: Connect to a real-time streaming conversation
    question: How do I stream voice-to-voice or text-to-text in real time?
  phrasing_ops: 1
  slug: jarvisclaw-ai-realtime-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Rerank API from jarvisclaw-ai — 1 operation(s) for rerank.
  name: jarvisclaw-ai Rerank API
  phrasing_intents:
  - id: rerank
    intent: Rerank documents by relevance to a query
    question: How do I get the most relevant documents back for a RAG query?
  phrasing_ops: 1
  slug: jarvisclaw-ai-rerank-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Responses API from jarvisclaw-ai — 2 operation(s) for responses.
  name: jarvisclaw-ai Responses API
  phrasing_intents:
  - id: responses
    intent: Send a multi-turn query with tools
    question: How do I ask a multi-turn question with web search and code interpreter?
  - id: responsesCompact
    intent: Get only the final answer
    question: Is there a lightweight version that returns just the assistant's final message?
  phrasing_ops: 2
  slug: jarvisclaw-ai-responses-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Search API from jarvisclaw-ai — 1 operation(s) for search.
  name: jarvisclaw-ai Search API
  phrasing_intents:
  - id: webSearch
    intent: Search the web with AI and citations
    question: Can JarvisClaw search the web and return results with citations?
  phrasing_ops: 1
  slug: jarvisclaw-ai-search-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Videos API from jarvisclaw-ai — 1 operation(s) for videos.
  name: jarvisclaw-ai Videos API
  phrasing_intents:
  - id: videoGeneration
    intent: Generate a video from a text prompt
    question: How do I generate a video from a text prompt with Seedance or Kling?
  phrasing_ops: 1
  slug: jarvisclaw-ai-videos-api
- baseURL: https://api.jarvisclaw.ai
  baseurl_source: declared
  description: The Chat Completions API from jarvisclaw-ai — 1 operation(s) for chat completions.
  name: jarvisclaw-ai Chat Completions API
  phrasing_intents:
  - id: chatCompletions
    intent: Generate a chat completion
    question: How do I get a chat response from GPT, Claude or Gemini?
  phrasing_ops: 1
  slug: jarvisclaw-ai-chat-completions-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/jarvisclaw-ai/capabilities/jarvisclaw-ai-capability-edges.yml
  title: jarvisclaw-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/jarvisclaw-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jarvisclaw-ai/agentic-access/jarvisclaw-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jarvisclaw-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jarvisclaw-ai/rules/jarvisclaw-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/jarvisclaw-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/jarvisclaw-ai/vocabulary/jarvisclaw-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jarvisclaw-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jarvisclaw-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jarvisclaw-ai/data-model/jarvisclaw-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jarvisclaw-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/jarvisclaw-ai/authentication/jarvisclaw-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jarvisclaw-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/jarvisclaw-ai/errors/jarvisclaw-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jarvisclaw-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jarvisclaw-ai/conformance/jarvisclaw-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jarvisclaw-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jarvisclaw-ai/llms/jarvisclaw-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jarvisclaw-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/jarvisclaw-ai/a2a/jarvisclaw-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jarvisclaw-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/jarvisclaw-ai/mcp/jarvisclaw-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/jarvisclaw-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jarvisclaw-ai/mcp/jarvisclaw-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jarvisclaw-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/jarvisclaw-ai/hosts/jarvisclaw-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jarvisclaw-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/jarvisclaw-ai/vendors/jarvisclaw-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jarvisclaw-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/jarvisclaw-ai/packages/jarvisclaw-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/jarvisclaw-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/jarvisclaw-ai/packages/jarvisclaw-ai-packages.yml
  title: ''
  type: Packages
  url: packages/jarvisclaw-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/jarvisclaw-ai/security/jarvisclaw-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jarvisclaw-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jarvisclaw.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jarvisclaw.ai/en/
- group: docs
  title: ''
  type: Documentation
  url: https://jarvisclaw.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://jarvisclaw.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://jarvisclaw.ai/en/sign-up
- group: company
  title: ''
  type: Blog
  url: https://jarvisclaw.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api-jarvisclaw
- group: commercial
  title: ''
  type: Pricing
  url: https://jarvisclaw.ai/en/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jarvisclaw.ai/en/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jarvisclaw.ai/en/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://jarvisclaw.ai/en/sign-up
- group: commercial
  href: https://artifacts.apis.io/jarvisclaw-ai/terms/jarvisclaw-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jarvisclaw-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jarvisclaw-ai/privacy/jarvisclaw-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jarvisclaw-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jarvisclaw-ai/eligibility/jarvisclaw-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jarvisclaw-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jarvisclaw-ai/ai-preferences/jarvisclaw-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jarvisclaw-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jarvisclaw-ai/data-license/jarvisclaw-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jarvisclaw-ai-data-license.yml
created: '2026-10-30'
description: JarvisClaw provides a payment rail for AI agents, enabling models, skills, and on-chain settlement via x402. The platform connects AI models, marketplace APIs, and MCP in a unified interface, offering tools for developers to build, explore, and integrate AI capabilities across multiple services. It supports free LLM APIs, token‑based pricing, and a marketplace for AI-driven data and compute resources, aiming to simplify AI infrastructure and payments for developers and agents.
image: https://jarvisclaw.ai/jarvisclaw.png
json_schemas:
- name: FederationResourceInput
  property_count: 0
  slug: jarvisclaw-ai-federation-resource-input
layout: provider
mcp_servers:
- description: Remote MCP server at api.jarvisclaw.ai.
  name: jarvisclaw-ai MCP Server
  slug: jarvisclaw-ai-mcp-yml
modified: '2026-10-30'
name: jarvisclaw-ai
nav: Providers
network: true
overview: 'jarvisclaw-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including A2a API, Audio API, Completions API, and 14 more. Tagged areas include Company, Artificial Intelligence, Payments, Infrastructure, and Marketplace.


  The jarvisclaw-ai catalog on APIs.io includes 1 Spectral governance ruleset.


  jarvisclaw-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 27 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 0
  name: jarvisclaw-ai Rate Limits
  slug: jarvisclaw-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: jarvisclaw-ai API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 2
  slug: jarvisclaw-ai-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 44.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.99
  coverage:
    artifact_dirs: 39
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 61.8
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/jarvisclaw-ai/jarvisclaw-ai-2026-11-03T134123.png
security:
- kind: authentication
  name: jarvisclaw-ai Authentication
  slug: jarvisclaw-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: jarvisclaw-ai Domain Security
  slug: jarvisclaw-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: a2a
  slug: jarvisclaw-ai-a2a
  url: https://artifacts.apis.io/jarvisclaw-ai/skills/jarvisclaw-ai-a2a.md
- name: audio-generation
  slug: jarvisclaw-ai-audio-generation
  url: https://artifacts.apis.io/jarvisclaw-ai/skills/jarvisclaw-ai-audio-generation.md
- name: audio-translation
  slug: jarvisclaw-ai-audio-translation
  url: https://artifacts.apis.io/jarvisclaw-ai/skills/jarvisclaw-ai-audio-translation.md
- name: chat
  slug: jarvisclaw-ai-chat
  url: https://artifacts.apis.io/jarvisclaw-ai/skills/jarvisclaw-ai-chat.md
- name: speech-to-text
  slug: jarvisclaw-ai-speech-to-text
  url: https://artifacts.apis.io/jarvisclaw-ai/skills/jarvisclaw-ai-speech-to-text.md
- name: text-to-speech
  slug: jarvisclaw-ai-text-to-speech
  url: https://artifacts.apis.io/jarvisclaw-ai/skills/jarvisclaw-ai-text-to-speech.md
slug: jarvisclaw-ai
tags:
- Company
- Artificial Intelligence
- Payments
- Infrastructure
- Marketplace
website: https://jarvisclaw.ai/
---
