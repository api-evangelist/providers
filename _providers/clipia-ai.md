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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Clipia.ai Agentic Access
  operation_count: 10
  slug: clipia-ai-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server for AI agents, documented at clipia.ai/en/docs/mcp; requires an API key or OAuth Bearer token (anonymous tools/list returns 401 invalid_api_key).
  name: Clipia MCP Server
  slug: clipia-mcp-server
- baseURL: https://api.clipia.ai
  baseurl_source: declared
  description: Аккаунт, баланс и использование.
  name: Clipia.ai Account API
  slug: clipia-ai-account-api
- baseURL: https://api.clipia.ai
  baseurl_source: declared
  description: OpenAI-совместимый шлюз текстовых моделей (`/v1/chat/completions`). Доступен, когда у аккаунта включён LLM-шлюз; текстовые модели видны в `GET /v1/models` записями `LlmModelSummary`. Scope `chat` (клю
  name: Clipia.ai LLM API
  slug: clipia-ai-llm-api
- baseURL: https://api.clipia.ai
  baseurl_source: declared
  description: Каталог моделей, их схемы входа и оценка стоимости.
  name: Clipia.ai Models API
  slug: clipia-ai-models-api
- baseURL: https://api.clipia.ai
  baseurl_source: declared
  description: Очередь генераций — submit, status, result.
  name: Clipia.ai Queue API
  slug: clipia-ai-queue-api
artifact_total: 26
asyncapis:
- description: ''
  name: Clipia Ai Webhooks
  slug: clipia-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/clipia-ai/capabilities/clipia-ai-capability-edges.yml
  title: Clipia.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/clipia-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clipia-ai/agentic-access/clipia-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clipia-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clipia-ai/rate-limits/clipia-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clipia-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clipia-ai/plans/clipia-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clipia-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clipia-ai/rules/clipia-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/clipia-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/clipia-ai/json-ld/clipia-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clipia-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/clipia-ai/vocabulary/clipia-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clipia-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clipia-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clipia-ai/asyncapi/clipia-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clipia-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clipia-ai/data-model/clipia-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clipia-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/clipia-ai/cli/clipia-ai-cli.yml
  title: ''
  type: CLI
  url: cli/clipia-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/clipia-ai/changelog/clipia-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clipia-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/clipia-ai/conventions/clipia-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clipia-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/clipia-ai/conventions/clipia-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clipia-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/clipia-ai/sandbox/clipia-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clipia-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/clipia-ai/security/clipia-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/clipia-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clipia-ai/scopes/clipia-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clipia-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/clipia-ai/lifecycle/clipia-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clipia-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipia-ai/errors/clipia-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clipia-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clipia-ai/conformance/clipia-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clipia-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/clipia-ai/overlays/clipia-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clipia-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clipia-ai/llms/clipia-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clipia-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/clipia-ai/mcp/clipia-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clipia-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clipia-ai/mcp/clipia-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clipia-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clipia-ai/well-known/clipia-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clipia-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/clipia-ai/well-known/clipia-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clipia-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/clipia-ai/hosts/clipia-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clipia-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/clipia-ai/integrations/clipia-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clipia-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clipia-ai/vendors/clipia-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clipia-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/clipia-ai/packages/clipia-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/clipia-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/clipia-ai/packages/clipia-ai-packages.yml
  title: ''
  type: Packages
  url: packages/clipia-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/clipia-ai/authentication/clipia-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clipia-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://clipia.ai/
- group: auth
  href: https://artifacts.apis.io/clipia-ai/security/clipia-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clipia-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clipia-ai/security/clipia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clipia-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://clipia.ai/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://clipia.ai/en/docs/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clipia.ai/en/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://clipia.ai/en/docs/product/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://clipia.ai/en/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://clipia.ai/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://clipia.ai/en/tariffs
- group: start
  title: ''
  type: Login
  url: https://clipia.ai/en/auth/login
- group: operate
  title: ''
  type: Support
  url: https://clipia.ai/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clipia.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clipia.ai/en/privacy
- group: commercial
  href: https://artifacts.apis.io/clipia-ai/terms/clipia-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clipia-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clipia-ai/privacy/clipia-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clipia-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clipia-ai/eligibility/clipia-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clipia-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clipia-ai/data-license/clipia-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clipia-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://clipia.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://clipia.ai/.well-known/skills/index.json
created: '2026-11-04'
description: Clipia.ai is an AI video and image generation platform that gives access to 60+ generative models (including Kling, Seedance, Gemini, Midjourney and FLUX) for text-to-video, text-to-image, image-to-video, speech, music and presentation generation. Beyond its browser studios and assistant, Clipia offers developers a REST API at api.clipia.ai, an MCP server for AI agents (mcp.clipia.ai), and SDKs, documented at clipia.ai/en/docs.
image: https://media.clipia.ai/seo/og/og-home-v2.jpg
json_schemas:
- name: Account
  property_count: 3
  slug: clipia-ai-account
- name: ChatCompletionRequest
  property_count: 16
  slug: clipia-ai-chat-completion-request
- name: LlmModelSummary
  property_count: 13
  slug: clipia-ai-llm-model-summary
- name: ModelDetail
  property_count: 7
  slug: clipia-ai-model-detail
- name: ResultResponse
  property_count: 9
  slug: clipia-ai-result-response
- name: SubmitRequest
  property_count: 2
  slug: clipia-ai-submit-request
- name: SubmitResponse
  property_count: 7
  slug: clipia-ai-submit-response
jsonld:
- class_count: 23
  name: Clipia Ai Context
  property_count: 82
  slug: clipia-ai-context
layout: provider
mcp_servers:
- description: Generate AI images, video, speech, music and presentations; chat with text models, plan scenes, compose finished videos, browse models and prompt templates, and check your Clipia credit balance.
  name: Clipia MCP Server
  slug: clipia-mcp-server
modified: '2026-11-04'
name: Clipia.ai
nav: Providers
network: true
overview: 'Clipia.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, LLM API, Models API, and 2 more. Tagged areas include Company, Artificial Intelligence, Video Generation, Image Generation, and Generative AI.


  The Clipia.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Clipia.ai''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: Clipia.ai Plans Pricing
  plan_count: 5
  slug: clipia-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Clipia.ai Rate Limits
  slug: clipia-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Clipia.ai API Rules
  rule_count: 72
  severity_counts:
    error: 68
    hint: 0
    info: 2
    warn: 2
  slug: clipia-ai-rules
scopes:
- name: Clipia.ai Scopes
  scope_count: 2
  slug: clipia-ai-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 73.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.39
      facet: regulatory
      mean: 17.9
      score: 40.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.78
  coverage:
    artifact_dirs: 39
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 78.1
    developer_ergonomics: 80.8
    discoverability: 85.0
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 40.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clipia.ai Authentication
  slug: clipia-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Clipia.ai Domain Security
  slug: clipia-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Clipia.ai Vulnerability Disclosure
  slug: clipia-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: clipia-check-balance
  slug: clipia-ai-check-balance
  url: https://artifacts.apis.io/clipia-ai/skills/clipia-ai-check-balance.md
- name: clipia-generate-media
  slug: clipia-ai-generate-media
  url: https://artifacts.apis.io/clipia-ai/skills/clipia-ai-generate-media.md
- name: clipia-llm-chat
  slug: clipia-ai-llm-chat
  url: https://artifacts.apis.io/clipia-ai/skills/clipia-ai-llm-chat.md
slug: clipia-ai
tags:
- Company
- Artificial Intelligence
- Video Generation
- Image Generation
- Generative AI
- MCP
website: https://clipia.ai/
---
