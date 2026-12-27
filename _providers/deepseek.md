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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: DeepSeek Agentic Access
  operation_count: 4
  slug: deepseek-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 4
apis:
- baseURL: https://api.deepseek.com
  baseurl_source: declared
  description: The Completions API from DeepSeek — 1 operation(s) for completions.
  name: DeepSeek Completions API
  phrasing_intents:
  - id: createFIMCompletion
    intent: Fill in the middle of a prompt
    question: How do I get a model to fill in the middle of a prompt?
  phrasing_ops: 1
  slug: deepseek-completions-api
- baseURL: https://api.deepseek.com
  baseurl_source: declared
  description: The Models API from DeepSeek — 1 operation(s) for models.
  name: DeepSeek Models API
  phrasing_intents:
  - id: listModels
    intent: List available models
    question: Which models are currently available to me?
  phrasing_ops: 1
  slug: deepseek-models-api
- baseURL: https://api.deepseek.com
  baseurl_source: declared
  description: The User API from DeepSeek — 1 operation(s) for user.
  name: DeepSeek User API
  phrasing_intents:
  - id: getUserBalance
    intent: Get my current balance
    question: How many API calls are left on my current balance?
  phrasing_ops: 1
  slug: deepseek-user-api
- baseURL: https://api.deepseek.com
  baseurl_source: declared
  description: The Chat Completions API from DeepSeek, for chat completions.
  name: DeepSeek Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Get a model response to a chat conversation
    question: How do I get a model reply to a chat I'm sending?
  phrasing_ops: 1
  slug: deepseek-chat-completions-api
artifact_total: 26
asyncapis:
- description: AsyncAPI definition for the streaming surface of the DeepSeek API. DeepSeek exposes an OpenAI-compatible HTTP API. When the `stream` request parameter is set to `true`, the server upgrades the respons
  name: DeepSeek Streaming API (HTTP + SSE)
  slug: deepseek-asyncapi
collections:
- collection_type: open
  name: DeepSeek Completion Chat API
  slug: open-deepseek-chat-api
- collection_type: open
  name: DeepSeek Chat Completion API
  slug: open-deepseek-chat-completion-api
- collection_type: open
  name: DeepSeek Completion Chat Completions API
  slug: open-deepseek-completions-api
- collection_type: open
  name: DeepSeek FIM Completion
  slug: open-deepseek-fim-completion
- collection_type: open
  name: DeepSeek Models API
  slug: open-deepseek-lists-models-api
- collection_type: open
  name: DeepSeek Completion Chat Models API
  slug: open-deepseek-models-api
- collection_type: open
  name: DeepSeek Completion Chat User API
  slug: open-deepseek-user-api
- collection_type: open
  name: DeepSeek User Balance API
  slug: open-deepseek-user-balance-api
common:
- group: operate
  href: https://artifacts.apis.io/deepseek/rate-limits/deepseek-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deepseek-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/deepseek/rules/deepseek-user-balance-api-rules.yml
  title: ''
  type: Spectral
  url: rules/deepseek-user-balance-api-rules.yml
- group: design
  href: https://artifacts.apis.io/deepseek/rules/deepseek-rules.yml
  title: ''
  type: Spectral
  url: rules/deepseek-rules.yml
- group: design
  href: https://artifacts.apis.io/deepseek/rules/deepseek-lists-models-api-rules.yml
  title: ''
  type: Spectral
  url: rules/deepseek-lists-models-api-rules.yml
- group: design
  href: https://artifacts.apis.io/deepseek/rules/deepseek-fim-completion-rules.yml
  title: ''
  type: Spectral
  url: rules/deepseek-fim-completion-rules.yml
- group: design
  href: https://artifacts.apis.io/deepseek/rules/deepseek-chat-completion-api-rules.yml
  title: ''
  type: Spectral
  url: rules/deepseek-chat-completion-api-rules.yml
- group: design
  href: https://artifacts.apis.io/deepseek/rules/deepseek-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/deepseek-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/deepseek/conformance/deepseek-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepseek-conformance.yml
- group: other
  href: https://artifacts.apis.io/deepseek/overlays/deepseek-chat-completions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deepseek-chat-completions-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deepseek/hosts/deepseek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepseek-hosts.yml
- group: build
  href: https://artifacts.apis.io/deepseek/integrations/deepseek-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deepseek-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deepseek/vendors/deepseek-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepseek-vendors.yml
- group: build
  href: https://artifacts.apis.io/deepseek/packages/deepseek-packages.yml
  title: ''
  type: SDKs
  url: packages/deepseek-packages.yml
- group: build
  href: https://artifacts.apis.io/deepseek/packages/deepseek-packages.yml
  title: ''
  type: Packages
  url: packages/deepseek-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://api-docs.deepseek.com/news/news261113/
- group: other
  href: https://artifacts.apis.io/deepseek/capabilities/deepseek-capability-edges.yml
  title: DeepSeek Business Capability Map
  type: CapabilityMap
  url: capabilities/deepseek-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/deepseek/plans/deepseek-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepseek-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/deepseek/finops/deepseek-finops.yml
  title: ''
  type: FinOps
  url: finops/deepseek-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.deepseek.com/news/
- group: agent
  href: https://artifacts.apis.io/deepseek/agentic-access/deepseek-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deepseek-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deepseek/security/deepseek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepseek-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deepseek/authentication/deepseek-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepseek-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepseek-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deepseek-ai
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.deepseek.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://api-docs.deepseek.com/quick_start/pricing
- group: auth
  title: ''
  type: Authentication
  url: https://api-docs.deepseek.com/quick_start/token_usage
- group: operate
  title: ''
  type: RateLimits
  url: https://api-docs.deepseek.com/quick_start/rate_limit
- group: design
  title: ''
  type: ErrorCodes
  url: https://api-docs.deepseek.com/quick_start/error_codes
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deepseek.com/
- group: operate
  title: ''
  type: FAQ
  url: https://api-docs.deepseek.com/faq
- group: operate
  title: ''
  type: ChangeLog
  url: https://api-docs.deepseek.com/updates
- group: company
  title: ''
  type: Website
  url: https://www.deepseek.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chat.deepseek.com/downloads/DeepSeek%20Privacy%20Policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chat.deepseek.com/downloads/DeepSeek%20Terms%20of%20Use.html
- group: design
  href: https://artifacts.apis.io/deepseek/json-ld/deepseek-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deepseek-context.jsonld
- group: design
  href: https://artifacts.apis.io/deepseek/vocabulary/deepseek-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deepseek-vocabulary.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deepseek-ai/deepseek-harness
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deepseek-ai/dsh-superagent-prototype
coverage:
  checked: '2026-12-08'
  detail: OpenAPI spec requires authentication and returns 401 without an API key.
  evidence:
  - status: 401
    url: https://api.deepseek.com/openapi.json
  reason: auth-required
  state: gated
created: '2025-01-27'
description: DeepSeek is an artificial intelligence company that provides advanced large language models accessible through an API that is compatible with the OpenAI and Anthropic SDKs. The DeepSeek API offers chat completions, fill-in-the-middle completions, function calling, JSON output, streaming, multi-turn conversations, context caching, and a thinking/reasoning mode for complex problem solving.
finops:
- has_sources: true
  method: generated
  name: DeepSeek Finops
  primary_unit: token
  service_category: AI Infrastructure
  slug: deepseek-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deepseek.png
jsonld:
- class_count: 6
  name: Deepseek Context
  property_count: 9
  slug: deepseek-context
layout: provider
modified: '2026-10-06'
name: DeepSeek
nav: Providers
network: true
overview: 'DeepSeek publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Completions API, Models API, User API, and 1 more. Tagged areas include Artificial Intelligence, Chat, Chat Completions, LLM, and Reasoning.


  The DeepSeek catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 6 Spectral governance rulesets.


  DeepSeek''s developer surface includes engineering blog, authentication, documentation, pricing, FAQ, changelog, and 33 more developer resources.'
plans:
- name: DeepSeek Plans Pricing
  plan_count: 1
  slug: deepseek-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: DeepSeek Rate Limits
  slug: deepseek-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: DeepSeek — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: deepseek-asyncapi-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: DeepSeek — chat completion api rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 3
  slug: deepseek-chat-completion-api-rules
- authorship: unmarked
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: DeepSeek — fim completion rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 2
  slug: deepseek-fim-completion-rules
- authorship: unmarked
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: DeepSeek — lists models api rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 2
  slug: deepseek-lists-models-api-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: DeepSeek API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: deepseek-rules
- authorship: unmarked
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: DeepSeek — user balance api rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 2
  slug: deepseek-user-balance-api-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.14
  coverage:
    artifact_dirs: 32
    catalog_earned: 70.0
    catalog_earned_first_party: 8.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 59.0
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deepseek/deepseek-2026-06-20T175812.png
security:
- kind: authentication
  name: DeepSeek Authentication
  slug: deepseek-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DeepSeek Domain Security
  slug: deepseek-domain-security
  summary_line: TLSv1.3 · DMARC
slug: deepseek
tags:
- Artificial Intelligence
- Chat
- Chat Completions
- LLM
- Reasoning
- Code Completion
- Foundation Models
website: https://www.deepseek.com/
---
