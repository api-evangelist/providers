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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: EmpirioLabs AI Agentic Access
  operation_count: 7
  slug: empiriolabs-ai-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.empiriolabs.ai
  baseurl_source: declared
  description: The chatCompletions API from EmpirioLabs AI — 1 operation(s) for chatcompletions.
  name: EmpirioLabs AI Chat Completions API
  phrasing_intents:
  - id: chatCompletions_createChatCompletion
    intent: Get a chat completion
    question: How do I send a chat message and get a reply back?
  phrasing_ops: 1
  slug: empiriolabs-ai-chatcompletions-api
- baseURL: https://api.empiriolabs.ai
  baseurl_source: declared
  description: The completions API from EmpirioLabs AI — 1 operation(s) for completions.
  name: EmpirioLabs AI Completions API
  phrasing_intents:
  - id: completions_createCompletion
    intent: Get a raw prompt completion
    question: How do I get a completion from a plain prompt instead of chat messages?
  phrasing_ops: 1
  slug: empiriolabs-ai-completions-api
- baseURL: https://api.empiriolabs.ai
  baseurl_source: declared
  description: The gemini API from EmpirioLabs AI — 1 operation(s) for gemini.
  name: EmpirioLabs AI Gemini API
  phrasing_intents:
  - id: gemini_generateContent
    intent: Generate text with Gemini
    question: How do I send a Gemini prompt and get a response back?
  phrasing_ops: 1
  slug: empiriolabs-ai-gemini-api
- baseURL: https://api.empiriolabs.ai
  baseurl_source: declared
  description: The messages API from EmpirioLabs AI — 1 operation(s) for messages.
  name: EmpirioLabs AI Messages API
  phrasing_intents:
  - id: messages_createMessage
    intent: Send a message to the Anthropic-compatible endpoint
    question: How do I send a message to my agent using the Anthropic format?
  phrasing_ops: 1
  slug: empiriolabs-ai-messages-api
- baseURL: https://api.empiriolabs.ai
  baseurl_source: declared
  description: The models API from EmpirioLabs AI — 2 operation(s) for models.
  name: EmpirioLabs AI Models API
  phrasing_intents:
  - id: models_listModels
    intent: List the full model catalog
    question: Which models are available to call, with their pricing and context window?
  - id: models_retrieveModel
    intent: Get a model's full schema
    question: What parameter schema and capability flags does a specific model have?
  phrasing_ops: 2
  slug: empiriolabs-ai-models-api
- baseURL: https://api.empiriolabs.ai
  baseurl_source: declared
  description: The responses API from EmpirioLabs AI — 1 operation(s) for responses.
  name: EmpirioLabs AI Responses API
  phrasing_intents:
  - id: responses_createResponse
    intent: Send a stateful response to a conversation
    question: How do I send a follow-up response to a conversation that remembers state?
  phrasing_ops: 1
  slug: empiriolabs-ai-responses-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/empiriolabs-ai/capabilities/empiriolabs-ai-capability-edges.yml
  title: EmpirioLabs AI Business Capability Map
  type: CapabilityMap
  url: capabilities/empiriolabs-ai-capability-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.empiriolabs.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/empiriolabs-ai/agentic-access/empiriolabs-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/empiriolabs-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/empiriolabs-ai/rate-limits/empiriolabs-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/empiriolabs-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/empiriolabs-ai/plans/empiriolabs-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/empiriolabs-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/empiriolabs-ai/rules/empiriolabs-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/empiriolabs-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/empiriolabs-ai/json-ld/empiriolabs-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/empiriolabs-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/empiriolabs-ai/vocabulary/empiriolabs-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/empiriolabs-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/empiriolabs-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/empiriolabs-ai/data-model/empiriolabs-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/empiriolabs-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/empiriolabs-ai/cli/empiriolabs-ai-cli.yml
  title: ''
  type: CLI
  url: cli/empiriolabs-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/empiriolabs-ai/changelog/empiriolabs-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/empiriolabs-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/empiriolabs-ai/conventions/empiriolabs-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/empiriolabs-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/empiriolabs-ai/authentication/empiriolabs-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/empiriolabs-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/empiriolabs-ai/lifecycle/empiriolabs-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/empiriolabs-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/empiriolabs-ai/errors/empiriolabs-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/empiriolabs-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/empiriolabs-ai/conformance/empiriolabs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/empiriolabs-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/empiriolabs-ai/overlays/empiriolabs-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/empiriolabs-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/empiriolabs-ai/llms/empiriolabs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/empiriolabs-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/empiriolabs-ai/mcp/empiriolabs-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/empiriolabs-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/empiriolabs-ai/mcp/empiriolabs-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/empiriolabs-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/empiriolabs-ai/well-known/empiriolabs-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/empiriolabs-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/empiriolabs-ai/hosts/empiriolabs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/empiriolabs-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/empiriolabs-ai/vendors/empiriolabs-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/empiriolabs-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/empiriolabs-ai/packages/empiriolabs-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/empiriolabs-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/empiriolabs-ai/packages/empiriolabs-ai-packages.yml
  title: ''
  type: Packages
  url: packages/empiriolabs-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.empiriolabs.ai/
- group: start
  title: ''
  type: Sandbox
  url: https://platform.empiriolabs.ai/dashboard/playground
- group: other
  title: ''
  type: Leadership
  url: https://empiriolabs.ai/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.empiriolabs.ai/documentation/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.empiriolabs.ai`
- group: auth
  href: https://artifacts.apis.io/empiriolabs-ai/security/empiriolabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empiriolabs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://empiriolabs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.empiriolabs.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.empiriolabs.ai/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.empiriolabs.ai/support
- group: company
  title: ''
  type: Blog
  url: https://empiriolabs.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EmpirioLabs-AI
- group: commercial
  title: ''
  type: Pricing
  url: https://empiriolabs.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://empiriolabs.ai/policy/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://empiriolabs.ai/policy/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://platform.empiriolabs.ai/auth/sign-up
- group: commercial
  href: https://artifacts.apis.io/empiriolabs-ai/terms/empiriolabs-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/empiriolabs-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/empiriolabs-ai/privacy/empiriolabs-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/empiriolabs-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/empiriolabs-ai/eligibility/empiriolabs-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/empiriolabs-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/empiriolabs-ai/ai-preferences/empiriolabs-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/empiriolabs-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/empiriolabs-ai/data-license/empiriolabs-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/empiriolabs-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/empiriolabs-ai/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://empiriolabs.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://empiriolabs.ai/.well-known/skills/index.json
created: '2026-10-28'
description: EmpirioLabs AI is a specialized AI inference and integration provider. It hosts open-source models on GPU infrastructure it manages, runs optimized endpoints for proprietary models, helps teams ship their own models to large audiences, and offers on-demand GPU Cloud instances and hosted AI agents.
finops:
- has_sources: true
  method: derived
  name: EmpirioLabs AI Finops
  primary_unit: subscription
  service_category: ''
  slug: empiriolabs-ai-finops
  template: false
image: https://media.empiriolabs.ai/assets/empirio-og-logo.png
json_schemas:
- name: ChatRequest
  property_count: 2
  slug: empiriolabs-ai-chat-request
- name: ChatResponse
  property_count: 5
  slug: empiriolabs-ai-chat-response
- name: CompletionRequest
  property_count: 2
  slug: empiriolabs-ai-completion-request
- name: CompletionResponse
  property_count: 5
  slug: empiriolabs-ai-completion-response
- name: GenerateContentRequest
  property_count: 0
  slug: empiriolabs-ai-generate-content-request
- name: GenerateContentResponse
  property_count: 0
  slug: empiriolabs-ai-generate-content-response
- name: MessageRequest
  property_count: 0
  slug: empiriolabs-ai-message-request
- name: Messages_createMessage_Response_200
  property_count: 0
  slug: empiriolabs-ai-messages-create-message-response-200
- name: ModelDetail
  property_count: 5
  slug: empiriolabs-ai-model-detail
- name: Models_listModels_Response_200
  property_count: 1
  slug: empiriolabs-ai-models-list-models-response-200
- name: ResponseRequest
  property_count: 0
  slug: empiriolabs-ai-response-request
- name: Responses_createResponse_Response_200
  property_count: 0
  slug: empiriolabs-ai-responses-create-response-response-200
jsonld:
- class_count: 7
  name: Empiriolabs Ai Context
  property_count: 14
  slug: empiriolabs-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.empiriolabs.ai.
  name: EmpirioLabs AI MCP Server
  slug: empiriolabs-ai-mcp-yml
modified: '2026-10-28'
name: EmpirioLabs AI
nav: Providers
network: true
overview: 'EmpirioLabs AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Chat Completions API, Completions API, Gemini API, and 3 more. Tagged areas include Company, Artificial Intelligence, Inference, Cloud, and Platform.


  The EmpirioLabs AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EmpirioLabs AI''s developer surface includes API reference, CLI, changelog, authentication, sandbox, documentation, getting-started guide, and 43 more developer resources.'
plans:
- name: EmpirioLabs AI Plans Pricing
  plan_count: 3
  slug: empiriolabs-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 8
  name: EmpirioLabs AI Rate Limits
  slug: empiriolabs-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: EmpirioLabs AI API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: empiriolabs-ai-rules
score:
  band: exemplar
  composite: 70.0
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
    base: 70.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.02
  coverage:
    artifact_dirs: 46
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 63.5
    developer_ergonomics: 80.7
    discoverability: 86.7
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/empiriolabs-ai/empiriolabs-ai-2026-11-03T131456.png
security:
- kind: authentication
  name: EmpirioLabs AI Authentication
  slug: empiriolabs-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EmpirioLabs AI Domain Security
  slug: empiriolabs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: chat-completion
  slug: empiriolabs-ai-chat-completion
  url: https://artifacts.apis.io/empiriolabs-ai/skills/empiriolabs-ai-chat-completion.md
- name: list-models
  slug: empiriolabs-ai-models-list
  url: https://artifacts.apis.io/empiriolabs-ai/skills/empiriolabs-ai-models-list.md
slug: empiriolabs-ai
tags:
- Company
- Artificial Intelligence
- Inference
- Cloud
- Platform
website: https://empiriolabs.ai
---
