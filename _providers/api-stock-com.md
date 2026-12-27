---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 2
  name: API Stock Agentic Access
  operation_count: 71
  slug: api-stock-com-agentic-access
  summary_line: 71 operations · 31 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.api-stock.com
  baseurl_source: declared
  description: The Account Management API from API Stock — 2 operation(s) for account management.
  name: API Stock Account Management API
  phrasing_intents:
  - id: StatsController_getStats
    intent: Get usage and spend stats
    question: How much have I spent and how many requests have I used this month?
  - id: UserController_getUser
    intent: Get the current user
    question: Who am I logged in as?
  phrasing_ops: 2
  slug: api-stock-com-account-management-api
- baseURL: https://api.api-stock.com
  baseurl_source: declared
  description: The Agent API from API Stock — 45 operation(s) for agent.
  name: API Stock Agent API
  phrasing_intents:
  - id: AgentController_visibility
    intent: Check agent visibility
    question: Is my agent currently visible to users?
  - id: AgentController_getSettings
    intent: Get agent settings
    question: What settings are configured for my agent?
  - id: AgentController_putSettings
    intent: Update agent settings
    question: How do I change the agent's settings?
  - id: AgentController_projectList
    intent: List agent projects
    question: Which agent projects do I have?
  - id: AgentController_projectCreate
    intent: Create an agent project
    question: How do I create a new agent project?
  - id: AgentController_importProjectArtifact
    intent: Import an artifact into an agent project
    question: How do I import an uploaded artifact into an agent project?
  - id: AgentController_profiles
    intent: List agent profiles
    question: Which agent profiles are available?
  - id: AgentController_projectUpload
    intent: Upload an asset to an agent project
    question: How do I upload a file into an agent project?
  phrasing_ops: 56
  slug: api-stock-com-agent-api
- baseURL: https://api.api-stock.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Catalog API from API Stock — 3 operation(s) for catalog.
  name: API Stock Catalog API
  phrasing_intents:
  - id: CatalogController_getCatalog
    intent: Browse the public model catalog
    question: What models are available to call, with their input schemas?
  - id: CatalogController_getExchangeRate
    intent: Get the USD exchange rate for a currency
    question: What is the USD exchange rate used for prices in EUR?
  - id: CatalogController_getModel
    intent: Look up one model in the catalog
    question: What input schema does a specific model expect?
  phrasing_ops: 3
  slug: api-stock-com-catalog-api
- baseURL: https://api.api-stock.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Costs API from API Stock — 2 operation(s) for costs.
  name: API Stock Costs API
  phrasing_intents:
  - id: CostController_getAllUserPrices
    intent: List prices for all models
    question: What does each model cost per token?
  - id: CostController_getUserPricesByModel
    intent: Get the price for one model
    question: How much does a single call to one model cost?
  phrasing_ops: 2
  slug: api-stock-com-costs-api
- baseURL: https://api.api-stock.com
  baseurl_source: declared
  description: The Generations API from API Stock — 4 operation(s) for generations.
  name: API Stock Generations API
  phrasing_intents:
  - id: GenerationController_estimateGenerationCost
    intent: Estimate the cost of a generation request
    question: How much would a generation request cost before I send it?
  - id: GenerationController_createGeneration[0]
    intent: Submit a generation request with an idempotency key
    question: How do I submit a generation request and make it idempotent?
  - id: GenerationController_createGeneration[1]
    intent: Submit a generation request with a capped cost
    question: Can I cap how much a generation request costs?
  - id: GenerationController_getGenerationById
    intent: Get a generation request by ID
    question: How do I check the result of a generation request?
  phrasing_ops: 4
  slug: api-stock-com-generations-api
- baseURL: https://api.api-stock.com
  baseurl_source: declared
  description: The LLM API from API Stock — 3 operation(s) for llm.
  name: API Stock LLM API
  phrasing_intents:
  - id: LlmController_createChatCompletion
    intent: Get an OpenAI-style chat completion
    question: How do I send a chat message to a model and get a streamed reply?
  - id: LlmController_createMessage
    intent: Get a Claude-style message completion
    question: Can I use the Anthropic Messages API endpoint to send a chat message?
  - id: LlmController_listModels
    intent: List available chat models and pricing
    question: Which models can I send chat messages to, and what do they cost per million tokens?
  phrasing_ops: 3
  slug: api-stock-com-llm-api
- baseURL: https://api.api-stock.com
  baseurl_source: declared
  description: The Task Management API from API Stock — 1 operation(s) for task management.
  name: API Stock Task Management API
  phrasing_intents:
  - id: TaskController_getTaskStatus
    intent: Check a generation task's status
    question: Has my image generation task finished?
  phrasing_ops: 1
  slug: api-stock-com-task-management-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/api-stock-com/capabilities/api-stock-com-capability-edges.yml
  title: API Stock Business Capability Map
  type: CapabilityMap
  url: capabilities/api-stock-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/api-stock-com/agentic-access/api-stock-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/api-stock-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/api-stock-com/rate-limits/api-stock-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-stock-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/api-stock-com/rules/api-stock-com-rules.yml
  title: ''
  type: Spectral
  url: rules/api-stock-com-rules.yml
- group: design
  href: https://artifacts.apis.io/api-stock-com/json-ld/api-stock-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/api-stock-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/api-stock-com/vocabulary/api-stock-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/api-stock-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/api-stock-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/api-stock-com/data-model/api-stock-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api-stock-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/api-stock-com/authentication/api-stock-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-stock-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/api-stock-com/errors/api-stock-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-stock-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api-stock-com/conformance/api-stock-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-stock-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/api-stock-com/llms/api-stock-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-stock-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/api-stock-com/well-known/api-stock-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/api-stock-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/api-stock-com/hosts/api-stock-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/api-stock-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/api-stock-com/vendors/api-stock-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/api-stock-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api-stock.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://api-stock.com/auth/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api-stock.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://api-stock.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api-stock.com/
- group: other
  title: ''
  type: Dashboard
  url: https://api-stock.com/dashboard
- group: agent
  href: https://artifacts.apis.io/api-stock-com/mcp/api-stock-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/api-stock-com-hosted-mcp.yml
- group: other
  title: ''
  type: X-Catalog
  url: https://api.api-stock.com/api/v1/catalog
- group: auth
  href: https://artifacts.apis.io/api-stock-com/security/api-stock-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-stock-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api-stock.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api-stock.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api-stock.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api-stock.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://api-stock.com/pricing
- group: commercial
  href: https://artifacts.apis.io/api-stock-com/terms/api-stock-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/api-stock-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/api-stock-com/privacy/api-stock-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/api-stock-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/api-stock-com/eligibility/api-stock-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/api-stock-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/api-stock-com/ai-preferences/api-stock-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/api-stock-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/api-stock-com/data-license/api-stock-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/api-stock-com-data-license.yml
created: '2026-10-30'
description: API Stock provides a unified API platform offering video, image, music, and large language model (LLM) capabilities. Users can access a catalog of AI models with a single API key and prepaid balance, benefiting from automatic failover to reserve providers. The service includes a dashboard for account management, pricing details, and quickstart guides, and supports OpenAI‑compatible chat endpoints and asynchronous media APIs.
image: https://api-stock.com/opengraph-image
json_schemas:
- name: AnthropicMessageResponseDto
  property_count: 7
  slug: api-stock-com-anthropic-message-response-dto
- name: CatalogModelDto
  property_count: 17
  slug: api-stock-com-catalog-model-dto
- name: ChatCompletionRequestDto
  property_count: 8
  slug: api-stock-com-chat-completion-request-dto
- name: CreateGenerationRequestDto
  property_count: 3
  slug: api-stock-com-create-generation-request-dto
- name: GenerationDto
  property_count: 13
  slug: api-stock-com-generation-dto
- name: StatsResponseDto
  property_count: 6
  slug: api-stock-com-stats-response-dto
- name: TaskStatusResponseDto
  property_count: 2
  slug: api-stock-com-task-status-response-dto
jsonld:
- class_count: 76
  name: Api Stock Com Context
  property_count: 224
  slug: api-stock-com-context
layout: provider
modified: '2026-10-30'
name: API Stock
nav: Providers
network: true
overview: 'API Stock publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account Management API, Agent API, Catalog API, and 4 more. Tagged areas include Artificial Intelligence, Machine Learning, LLM, and Platform.


  The API Stock catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  API Stock''s developer surface includes authentication, signup flow, engineering blog, documentation, API reference, getting-started guide, pricing, and 27 more developer resources.'
plans:
- name: API Stock Plans Pricing
  plan_count: 1
  slug: api-stock-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: API Stock Rate Limits
  slug: api-stock-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: API Stock API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: api-stock-com-rules
scopes:
- name: API Stock Scopes
  scope_count: 3
  slug: api-stock-com-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.52
  coverage:
    artifact_dirs: 45
    catalog_earned: 73.0
    catalog_earned_first_party: 8.0
    catalog_gap: 42.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 66.4
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 57.4
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/api-stock-com/api-stock-com-2026-11-03T120934.png
security:
- kind: authentication
  name: API Stock Authentication
  slug: api-stock-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: API Stock Domain Security
  slug: api-stock-com-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 1
skills:
- name: api-stock-com-agent
  slug: api-stock-com-agent
  url: https://artifacts.apis.io/api-stock-com/skills/api-stock-com-agent.md
slug: api-stock-com
tags:
- Artificial Intelligence
- Machine Learning
- LLM
- Platform
website: https://api-stock.com/
---
