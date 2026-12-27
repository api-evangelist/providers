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
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 2
  name: apihubs-ru Agentic Access
  operation_count: 71
  slug: apihubs-ru-agentic-access
  summary_line: 71 operations · 31 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.apihubs.ru
  baseurl_source: declared
  conformant_ops: 2
  description: The Агент API from apihubs-ru — 57 operation(s) for агент.
  name: apihubs-ru Агент API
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
    intent: Import an artifact into a project
    question: How do I import an existing artifact into an agent project?
  - id: AgentController_profiles
    intent: List agent profiles
    question: What agent profiles are available?
  - id: AgentController_projectUpload
    intent: Upload an asset to a project
    question: How do I upload a file to an agent project?
  phrasing_ops: 68
  slug: apihubs-ru-default-api
- baseURL: https://api.apihubs.ru
  baseurl_source: declared
  description: The LLM API from apihubs-ru — 3 operation(s) for llm.
  name: apihubs-ru LLM API
  phrasing_intents:
  - id: LlmController_createChatCompletion
    intent: Complete a chat with an LLM model
    question: How do I send a chat message to an LLM and get a reply?
  - id: LlmController_createMessage
    intent: Send a message to an Anthropic Claude model
    question: Can I send a message to a Claude model through the API?
  - id: LlmController_listModels
    intent: List available LLM models and token prices
    question: Which LLM models are available and what do they cost per million tokens?
  phrasing_ops: 3
  slug: apihubs-ru-llm-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/apihubs-ru/capabilities/apihubs-ru-capability-edges.yml
  title: apihubs-ru Business Capability Map
  type: CapabilityMap
  url: capabilities/apihubs-ru-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apihubs-ru/agentic-access/apihubs-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apihubs-ru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/apihubs-ru/rules/apihubs-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/apihubs-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/apihubs-ru/json-ld/apihubs-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apihubs-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/apihubs-ru/vocabulary/apihubs-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apihubs-ru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apihubs-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apihubs-ru/data-model/apihubs-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apihubs-ru-data-model.yml
- group: auth
  href: https://artifacts.apis.io/apihubs-ru/authentication/apihubs-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apihubs-ru-authentication.yml
- group: design
  href: https://artifacts.apis.io/apihubs-ru/errors/apihubs-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apihubs-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apihubs-ru/conformance/apihubs-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apihubs-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apihubs-ru/llms/apihubs-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apihubs-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/apihubs-ru/well-known/apihubs-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apihubs-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/apihubs-ru/hosts/apihubs-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apihubs-ru-hosts.yml
- group: other
  href: https://artifacts.apis.io/apihubs-ru/vendors/apihubs-ru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apihubs-ru-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://apihubs.ru/auth/signup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.apihubs.ru</code
- group: auth
  href: https://artifacts.apis.io/apihubs-ru/security/apihubs-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apihubs-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apihubs.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apihubs.ru/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apihubs.ru/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apihubs.ru/en/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://apihubs.ru/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://apihubs.ru/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apihubs.ru/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apihubs.ru/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/apihubs-ru
- group: commercial
  href: https://artifacts.apis.io/apihubs-ru/terms/apihubs-ru-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apihubs-ru-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apihubs-ru/privacy/apihubs-ru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apihubs-ru-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apihubs-ru/eligibility/apihubs-ru-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apihubs-ru-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apihubs-ru/ai-preferences/apihubs-ru-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apihubs-ru-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apihubs-ru/data-license/apihubs-ru-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apihubs-ru-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.apihubs.ru/openapi.json
  - status: 401
    url: https://api.apihubs.ru/mcp
  - status: 200
    url: https://apihubs.ru/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: API Hubs provides a marketplace of over 70 cutting‑edge AI models, including GPT, Claude, Gemini, DeepSeek, Veo, Kling and Suno, all accessible via a single unified API at low prices. Payments are accepted via Russian fast‑payment system (СБП) and Mir cards, without VPN or subscription requirements. The platform offers quick start guides, pricing details, and comprehensive documentation in Russian and English.
image: https://apihubs.ru/opengraph-image
json_schemas:
- name: AnthropicMessageRequestDto
  property_count: 4
  slug: apihubs-ru-anthropic-message-request-dto
- name: CatalogModelDto
  property_count: 17
  slug: apihubs-ru-catalog-model-dto
- name: ChatCompletionRequestDto
  property_count: 8
  slug: apihubs-ru-chat-completion-request-dto
- name: CreateGenerationRequestDto
  property_count: 3
  slug: apihubs-ru-create-generation-request-dto
- name: GenerationDto
  property_count: 13
  slug: apihubs-ru-generation-dto
- name: StatsResponseDto
  property_count: 6
  slug: apihubs-ru-stats-response-dto
jsonld:
- class_count: 76
  name: Apihubs Ru Context
  property_count: 224
  slug: apihubs-ru-context
layout: provider
modified: '2026-10-30'
name: apihubs-ru
nav: Providers
network: true
overview: 'apihubs-ru publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Агент API and LLM API. Tagged areas include Artificial Intelligence, Marketplace, Russian, and Software-as-a-Service.


  The apihubs-ru catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  apihubs-ru''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: apihubs-ru Plans Pricing
  plan_count: 0
  slug: apihubs-ru-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: apihubs-ru Rate Limits
  slug: apihubs-ru-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: apihubs-ru API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: apihubs-ru-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.62
  coverage:
    artifact_dirs: 41
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apihubs-ru/apihubs-ru-2026-11-03T120953.png
security:
- kind: authentication
  name: apihubs-ru Authentication
  slug: apihubs-ru-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: apihubs-ru Domain Security
  slug: apihubs-ru-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: apihubs-ru-agent
  slug: apihubs-ru-agent
  url: https://artifacts.apis.io/apihubs-ru/skills/apihubs-ru-agent.md
slug: apihubs-ru
tags:
- Artificial Intelligence
- Marketplace
- Russian
- Software-as-a-Service
website: https://apihubs.ru/
---
