---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: OpenRouter Agentic Access
  operation_count: 12
  slug: openrouter-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Legacy completions endpoint.
  name: OpenRouter Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Generate a text completion from a prompt
    question: How do I get a model to finish a piece of text I give it?
  phrasing_ops: 1
  slug: openrouter-completions-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Account credit balance and usage.
  name: OpenRouter Credits API
  phrasing_intents:
  - id: getCredits
    intent: Check my account credit balance
    question: How many OpenRouter credits do I have left?
  phrasing_ops: 1
  slug: openrouter-credits-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Query stats and usage for completed generations.
  name: OpenRouter Generation API
  phrasing_intents:
  - id: getGeneration
    intent: Get token and cost stats for a generation
    question: How many tokens did a completed generation use and how much did it cost?
  phrasing_ops: 1
  slug: openrouter-generation-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Provisioning and management of API keys.
  name: OpenRouter Keys API
  phrasing_intents:
  - id: listKeys
    intent: List my provisioned API keys
    question: Which API keys have I provisioned under my own key?
  - id: createKey
    intent: Create an API key with a credit limit
    question: How do I create a new API key for my provisioned account?
  - id: getKey
    intent: Get an API key
    question: What are the details of one provisioned API key?
  - id: deleteKey
    intent: Delete an API key
    question: How do I revoke an API key I provisioned?
  - id: updateKey
    intent: Update an API key
    question: Can I rename or edit a provisioned API key?
  phrasing_ops: 5
  slug: openrouter-keys-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Discover available models and their endpoints.
  name: OpenRouter Models API
  phrasing_intents:
  - id: listModels
    intent: List models available through OpenRouter
    question: Which AI models can I call through OpenRouter?
  - id: listModelEndpoints
    intent: List endpoints serving a model
    question: Which provider endpoints serve a particular model, and what do they cost?
  phrasing_ops: 2
  slug: openrouter-models-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: List supported providers.
  name: OpenRouter Providers API
  phrasing_intents:
  - id: listProviders
    intent: List supported model providers
    question: Which AI model providers does OpenRouter support?
  phrasing_ops: 1
  slug: openrouter-providers-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Chat completion endpoints (OpenAI-compatible).
  name: OpenRouter Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a model to reply to a chat conversation?
  phrasing_ops: 1
  slug: openrouter-chat-completions-api
artifact_total: 55
collections:
- collection_type: postman
  name: OpenRouter Chat API
  slug: postman-openrouter-chat-api
- collection_type: postman
  name: OpenRouter Chat Completions API
  slug: postman-openrouter-completions-api
- collection_type: postman
  name: OpenRouter Chat Credits API
  slug: postman-openrouter-credits-api
- collection_type: postman
  name: OpenRouter Chat Generation API
  slug: postman-openrouter-generation-api
- collection_type: postman
  name: OpenRouter Chat Keys API
  slug: postman-openrouter-keys-api
- collection_type: postman
  name: OpenRouter Chat Models API
  slug: postman-openrouter-models-api
- collection_type: postman
  name: OpenRouter Chat Providers API
  slug: postman-openrouter-providers-api
- collection_type: open
  name: OpenRouter Chat API
  slug: open-openrouter-chat-api
- collection_type: open
  name: OpenRouter Chat Completions API
  slug: open-openrouter-completions-api
- collection_type: open
  name: OpenRouter Chat Credits API
  slug: open-openrouter-credits-api
- collection_type: open
  name: OpenRouter Chat Generation API
  slug: open-openrouter-generation-api
- collection_type: open
  name: OpenRouter Chat Keys API
  slug: open-openrouter-keys-api
- collection_type: open
  name: OpenRouter Chat Models API
  slug: open-openrouter-models-api
- collection_type: open
  name: OpenRouter Chat Providers API
  slug: open-openrouter-providers-api
- collection_type: open
  name: OpenRouter API
  slug: open-openrouter
common:
- group: other
  href: https://artifacts.apis.io/openrouter/capabilities/openrouter-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/openrouter-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openrouter/plans/openrouter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openrouter-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/openrouter/finops/openrouter-finops.yml
  title: ''
  type: FinOps
  url: finops/openrouter-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/openrouter/overview
- group: agent
  href: https://artifacts.apis.io/openrouter/agentic-access/openrouter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openrouter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openrouter/security/openrouter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openrouter-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openrouter/security/openrouter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openrouter-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openrouter/authentication/openrouter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openrouter-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openrouter
- group: company
  title: ''
  type: Website
  url: https://openrouter.ai/
- group: other
  title: ''
  type: Models
  url: https://openrouter.ai/models
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openrouter.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://openrouter.ai/docs/quickstart
- group: operate
  title: ''
  type: FAQ
  url: https://openrouter.ai/docs/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://openrouter.ai/models?fmt=table
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openrouter.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openrouter.ai/terms
- group: start
  title: ''
  type: Portal
  url: https://openrouter.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/api/reference/overview
- group: auth
  title: ''
  type: Authentication
  url: https://openrouter.ai/docs/api/reference/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://openrouter.ai/docs/api/reference/limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://openrouter.ai/docs/api/reference/errors-and-debugging
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/api/reference/streaming
- group: docs
  title: ''
  type: OpenAPI
  url: https://openrouter.ai/openapi.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://openrouter.ai/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://openrouter.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://openrouter.ai/support
- group: company
  title: ''
  type: Blog
  url: https://openrouter.ai/announcements
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/openrouter
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenRouterTeam
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/OpenRouterTeam/typescript-sdk
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/OpenRouterTeam/python-sdk
- group: build
  title: ''
  type: SDKs
  url: https://openrouter.ai/docs/sdks/typescript/overview
- group: build
  title: ''
  type: SDKs
  url: https://openrouter.ai/docs/sdks/python/overview
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/community/openai-sdk
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/routing/provider-selection
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/tool-calling
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/structured-outputs
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/model-routing
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/guardrails
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/zdr
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/plugins/web-search
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/overview/auth/byok
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/guides/for-providers
- group: auth
  title: ''
  type: APIKeys
  url: https://openrouter.ai/settings/keys
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/overview/principles
- group: agent
  title: ''
  type: LlmsText
  url: https://openrouter.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/openrouter/terms/openrouter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openrouter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openrouter/privacy/openrouter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openrouter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openrouter/eligibility/openrouter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openrouter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openrouter/ai-preferences/openrouter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openrouter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openrouter/data-license/openrouter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openrouter-data-license.yml
created: '2025-08-19T00:00:00.000Z'
description: OpenRouter is an API platform that provides unified access to multiple AI language models through a single interface. OpenRouter acts as a "router" or gateway that lets developers and applications access dozens of different AI models from various providers through one standardized API, rather than having to integrate with each provider separately.
features:
- 'Free: 25+ models, 50 req/day cap'
- 'Pay-As-You-Go: 300+ models, 0% provider markup'
- 5.5% platform fee on credit purchases
- 'Enterprise: volume discounts, custom platform fee'
- Failed/fallback attempts NOT billed
- OpenAI-compatible Chat Completions API
- 300+ models from OpenAI, Anthropic, Google, Mistral, Meta, etc.
- Automatic fallback routing on errors
- Bring Your Own Key (BYOK) for select providers
- Streaming responses
- Tool use / function calling (model-dependent)
- Vision (model-dependent)
- Per-model upstream rate limit passthrough
- Bearer token auth
- Provider transparency (see live latency/uptime/throughput)
- Credits + Stripe payments + crypto
finops:
- has_sources: true
  method: derived
  name: OpenRouter Finops
  primary_unit: m input tokens
  service_category: ''
  slug: openrouter-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openrouter.png
json_schemas:
- name: OpenRouter Chat Message
  property_count: 5
  slug: openrouter-chat-message
- name: ChatCompletionRequest
  property_count: 12
  slug: openrouter-chatcompletionrequest
- name: ChatCompletionResponse
  property_count: 6
  slug: openrouter-chatcompletionresponse
- name: ChatMessage
  property_count: 4
  slug: openrouter-chatmessage
- name: CompletionRequest
  property_count: 5
  slug: openrouter-completionrequest
- name: ModelList
  property_count: 1
  slug: openrouter-modellist
json_structures:
- name: OpenRouter Structure
  property_count: 0
  slug: openrouter-structure
jsonld:
- class_count: 21
  name: Openrouter Context
  property_count: 1
  slug: openrouter-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openrouter.ai over HTTP.
  name: OpenRouter MCP Server
  slug: openrouter
modified: '2026-05-19'
name: OpenRouter
nav: Providers
network: true
overview: 'OpenRouter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Completions API, Credits API, Generation API, and 4 more. Tagged areas include Artificial Intelligence, Gateways, LLM, and Router.


  The OpenRouter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenRouter''s developer surface includes authentication, getting-started guide, FAQ, pricing, developer portal, documentation, support, and 45 more developer resources.'
plans:
- name: OpenRouter Plans Pricing
  plan_count: 15
  slug: openrouter-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: OpenRouter Rate Limits
  slug: openrouter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenRouter — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openrouter-jsonschema-spectral-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.68
  coverage:
    artifact_dirs: 36
    catalog_earned: 66.7
    catalog_earned_first_party: 12.0
    catalog_gap: 48.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 9.8
    contract_quality: 68.4
    developer_ergonomics: 58.3
    discoverability: 66.7
    operational_transparency: 31.0
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openrouter/openrouter-2026-06-20T191028.png
security:
- kind: authentication
  name: OpenRouter Authentication
  slug: openrouter-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenRouter Domain Security
  slug: openrouter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OpenRouter Trust Center
  slug: openrouter-trust-center
  summary_line: SOC 2
slug: openrouter
tags:
- Artificial Intelligence
- Gateways
- LLM
- Router
website: https://openrouter.ai/
---
