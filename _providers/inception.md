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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Inception Agentic Access
  operation_count: 7
  slug: inception-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 3
apis:
- baseURL: https://api.inceptionlabs.ai
  baseurl_source: declared
  description: Code edit completion endpoints.
  name: Inception Edit API
  phrasing_intents:
  - id: createEditCompletion
    intent: Edit a code region with a model
    question: How do I get a model to fix a broken code region?
  phrasing_ops: 1
  slug: inception-edit-api
- baseURL: https://api.inceptionlabs.ai
  baseurl_source: declared
  description: Fill-in-the-middle code completion endpoints.
  name: Inception FIM API
  phrasing_intents:
  - id: createFimCompletion
    intent: Complete a code prefix with a suffix
    question: How do I get an IDE-style inline code completion for a prefix?
  phrasing_ops: 1
  slug: inception-fim-api
- baseURL: https://api.inceptionlabs.ai
  baseurl_source: declared
  conformant_ops: 4
  description: List available models.
  name: Inception Models API
  phrasing_intents:
  - id: listModels
    intent: List all available models
    question: Which models can I call through the Inception API?
  - id: listChatModels
    intent: List models for chat completions
    question: Which models support chat completions?
  - id: listFIMModels
    intent: List models for fill-in-the-middle
    question: Which models support fill-in-the-middle completions?
  - id: listEditModels
    intent: List models for edit completions
    question: Which models support edit completions?
  phrasing_ops: 4
  slug: inception-models-api
- baseURL: https://api.inceptionlabs.ai
  baseurl_source: declared
  description: Structured decisions with Mercury Decide.
  name: Inception Decisions API
  phrasing_intents:
  - id: createDecision
    intent: Evaluate questions against shared state
    question: How do I get answers to a set of questions over a shared state?
  phrasing_ops: 1
  slug: inception-decisions-api
- baseURL: https://api.inceptionlabs.ai
  baseurl_source: declared
  description: Chat completion endpoints (OpenAI-compatible).
  name: Inception Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion from messages
    question: How do I get a model to reply to a sequence of chat messages?
  phrasing_ops: 1
  slug: inception-chat-completions-api
arazzos:
- description: List the available Mercury chat models, then send a chat completion.
  name: Inception — discover a chat model and generate a completion
  slug: inception-chat-completion.arazzo
- description: Confirm a FIM model then generate an inline code completion with Mercury Edit 2.
  name: Inception — fill-in-the-middle code autocomplete
  slug: inception-code-autocomplete.arazzo
artifact_total: 33
collections:
- collection_type: open
  name: Inception Chat API
  slug: open-inception-chat-api
- collection_type: open
  name: Inception Chat Edit API
  slug: open-inception-edit-api
- collection_type: open
  name: Inception Chat FIM API
  slug: open-inception-fim-api
- collection_type: open
  name: Inception Chat Models API
  slug: open-inception-models-api
common:
- group: design
  href: https://artifacts.apis.io/inception/rules/inception-rules.yml
  title: ''
  type: Spectral
  url: rules/inception-rules.yml
- group: design
  href: https://artifacts.apis.io/inception/json-ld/inception-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inception-context.jsonld
- group: design
  href: https://artifacts.apis.io/inception/vocabulary/inception-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inception-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/inception/a2a/inception-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/inception-a2a.yml
- group: agent
  href: https://artifacts.apis.io/inception/well-known/inception-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inception-well-known.yml
- group: other
  href: https://artifacts.apis.io/inception/hosts/inception-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inception-hosts.yml
- group: build
  href: https://artifacts.apis.io/inception/integrations/inception-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/inception-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/inception/vendors/inception-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inception-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.inceptionlabs.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inceptionlabs.ai/
- group: other
  href: https://artifacts.apis.io/inception/capabilities/inception-capability-edges.yml
  title: Inception Business Capability Map
  type: CapabilityMap
  url: capabilities/inception-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/inception/arazzo/inception-chat-completion.arazzo.yml
  title: ''
  type: Arazzo
  url: arazzo/inception-chat-completion.arazzo.yml
- group: design
  href: https://artifacts.apis.io/inception/arazzo/inception-code-autocomplete.arazzo.yml
  title: ''
  type: Arazzo
  url: arazzo/inception-code-autocomplete.arazzo.yml
- group: company
  title: ''
  type: Website
  url: https://inceptionlabs.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.inceptionlabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inceptionlabs.ai/get-started/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inceptionlabs.ai/api-reference/chat/create-a-chat-completion
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.inceptionlabs.ai/get-started/get-started
- group: auth
  href: https://artifacts.apis.io/inception/authentication/inception-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inception-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.inceptionlabs.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.inceptionlabs.ai/support/support
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.inceptionlabs.ai/get-started/models
- group: start
  title: ''
  type: SignUp
  url: https://platform.inceptionlabs.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.inceptionlabs.ai/support/tou
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.inceptionlabs.ai/support/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inception-ai-inc
- group: docs
  href: https://artifacts.apis.io/inception/openapi/_original/inception-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/inception-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/inception/llms/inception-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inception-llms.txt
- group: build
  href: https://artifacts.apis.io/inception/packages/inception-packages.yml
  title: ''
  type: Packages
  url: packages/inception-packages.yml
- group: build
  href: https://artifacts.apis.io/inception/packages/inception-packages.yml
  title: ''
  type: SDKs
  url: packages/inception-packages.yml
- group: agent
  href: https://artifacts.apis.io/inception/mcp/inception-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/inception-mcp.yml
- group: operate
  href: https://artifacts.apis.io/inception/rate-limits/inception-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inception-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inception/plans/inception-plans.yml
  title: ''
  type: Plans
  url: plans/inception-plans.yml
- group: commercial
  href: https://artifacts.apis.io/inception/finops/inception-finops.yml
  title: ''
  type: FinOps
  url: finops/inception-finops.yml
- group: design
  href: https://artifacts.apis.io/inception/errors/inception-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inception-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inception/lifecycle/inception-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inception-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inception/conventions/inception-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inception-conventions.yml
- group: design
  href: https://artifacts.apis.io/inception/conformance/inception-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inception-conformance.yml
- group: design
  href: https://artifacts.apis.io/inception/data-model/inception-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inception-data-model.yml
- group: other
  href: https://artifacts.apis.io/inception/overlays/inception-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/inception-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/inception/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/inception/agentic-access/inception-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inception-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/inception/authentication/inception-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inception-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inception/security/inception-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inception-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/inception/terms/inception-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inception-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inception/privacy/inception-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inception-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inception/eligibility/inception-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inception-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inception/ai-preferences/inception-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inception-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inception/data-license/inception-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inception-data-license.yml
created: '2026-07-17'
description: Inception Labs builds diffusion-based large language models (dLLMs) branded Mercury. Unlike autoregressive models that emit tokens one at a time, Mercury generates many tokens in parallel through discrete diffusion, running 5-10x faster at roughly half the cost of comparable frontier models. The Inception API is OpenAI-compatible and exposes chat completions (Mercury 2, a reasoning dLLM with a 128K context, tool calling, and structured outputs), plus fill-in-the-middle and next-edit code completions (Mercury Edit 2) for IDE-style autocomplete. It ships official Python and TypeScript SDKs, a streaming/diffusion mode, and enterprise deployment via the Inception API, AWS Bedrock, and Azure AI Foundry. Backed by Amplify Partners.
finops:
- has_sources: true
  method: searched
  name: Inception Finops
  primary_unit: ''
  service_category: ''
  slug: inception-finops
  template: false
image: https://www.inceptionlabs.ai/logo.png
json_schemas:
- name: ChatCompletionChunk
  property_count: 6
  slug: inception-chat-completion-chunk
- name: ChatCompletionRequest
  property_count: 16
  slug: inception-chat-completion-request
- name: ChatCompletionResponse
  property_count: 8
  slug: inception-chat-completion-response
- name: DecisionRequest
  property_count: 3
  slug: inception-decision-request
- name: DecisionResponse
  property_count: 3
  slug: inception-decision-response
- name: EditCompletionRequest
  property_count: 6
  slug: inception-edit-completion-request
- name: EditCompletionResponse
  property_count: 7
  slug: inception-edit-completion-response
- name: FIMCompletionRequest
  property_count: 12
  slug: inception-fimcompletion-request
- name: FIMCompletionResponse
  property_count: 7
  slug: inception-fimcompletion-response
- name: ModelsResponse
  property_count: 1
  slug: inception-models-response
- name: TextCompletionChunk
  property_count: 5
  slug: inception-text-completion-chunk
jsonld:
- class_count: 39
  name: Inception Context
  property_count: 71
  slug: inception-context
layout: provider
modified: '2026-07-19'
name: Inception
nav: Providers
network: true
overview: 'Inception publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Edit API, FIM API, Models API, and 2 more. Tagged areas include Company, Artificial Intelligence, LLM, Diffusion Models, and Code Completion.


  The Inception catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inception''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, pricing, and 42 more developer resources.'
plans:
- name: Inception Plans
  plan_count: 6
  slug: inception-plans
random_paper: 9
rate_limits:
- limit_count: 3
  name: Inception Rate Limits
  slug: inception-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Inception API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 6
  slug: inception-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 17.9
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.95
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 77.7
    contract_governance: 22.0
    contract_quality: 84.4
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inception/inception-2026-07-25T222332.png
security:
- kind: authentication
  name: Inception Authentication
  slug: inception-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Inception Domain Security
  slug: inception-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: generate-a-chat-completion-with-mercury-2
  slug: inception-chat-completion
  url: https://artifacts.apis.io/inception/skills/inception-chat-completion.md
- name: inline-code-autocomplete-and-next-edit-with-mercury-edit-2
  slug: inception-code-autocomplete
  url: https://artifacts.apis.io/inception/skills/inception-code-autocomplete.md
- name: run-a-tool-calling-agent-turn-with-mercury-2
  slug: inception-tool-calling-agent
  url: https://artifacts.apis.io/inception/skills/inception-tool-calling-agent.md
slug: inception
tags:
- Company
- Artificial Intelligence
- LLM
- Diffusion Models
- Code Completion
- Machine Learning
- Developer Tools
- Foundation Models
website: https://inceptionlabs.ai
---
