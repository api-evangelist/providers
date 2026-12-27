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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 61.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Veltake AI Agentic Access
  operation_count: 23
  slug: veltake-ai-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- description: 'Remote MCP server for Claude, Cursor, Codex, VS Code and other MCP clients: Studio tools (projects, the Studio agent, priced renders, cuts, exports, media import) plus one-call Create tools for images'
  name: Veltake MCP Server
  slug: veltake-mcp-server
- description: Second, smaller remote MCP server for shot breakdowns of video clips, the Logo Maker and brand kits built from a logo, behind OAuth 2.1 with its own scope ladder.
  name: Veltake Design Connector
  slug: veltake-design-connector
- baseURL: https://api.veltake.ai/v1
  baseurl_source: declared
  description: Your API balance and the API's status.
  name: Veltake AI Account API
  slug: veltake-ai-account-api
- baseURL: https://api.veltake.ai/v1
  baseurl_source: declared
  description: Chat models, OpenAI-compatible, priced by the token.
  name: Veltake AI Chat API
  slug: veltake-ai-chat-api
- baseURL: https://api.veltake.ai/v1
  baseurl_source: declared
  description: 'The models the API sells: capabilities, input schemas, prices.'
  name: Veltake AI Models API
  slug: veltake-ai-models-api
- baseURL: https://api.veltake.ai/v1
  baseurl_source: declared
  description: Quote, create and read predictions.
  name: Veltake AI Predictions API
  slug: veltake-ai-predictions-api
- baseURL: https://api.veltake.ai/v1
  baseurl_source: declared
  description: Hand a local file to a prediction.
  name: Veltake AI Uploads API
  slug: veltake-ai-uploads-api
- baseURL: https://api.veltake.ai/v1
  baseurl_source: declared
  description: The webhooks API from Veltake AI, for webhooks.
  name: Veltake AI Webhooks API
  slug: veltake-ai-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Veltake Ai Webhooks
  slug: veltake-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/veltake-ai/agentic-access/veltake-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veltake-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/veltake-ai/rate-limits/veltake-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veltake-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veltake-ai/plans/veltake-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veltake-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veltake-ai/rules/veltake-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/veltake-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/veltake-ai/json-ld/veltake-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/veltake-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/veltake-ai/vocabulary/veltake-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veltake-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/veltake-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/veltake-ai/asyncapi/veltake-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/veltake-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/veltake-ai/data-model/veltake-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veltake-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/veltake-ai/changelog/veltake-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/veltake-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/veltake-ai/conventions/veltake-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/veltake-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/veltake-ai/conventions/veltake-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veltake-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/veltake-ai/sandbox/veltake-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/veltake-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/veltake-ai/scopes/veltake-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/veltake-ai-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.veltake.ai/v1/status
- group: design
  href: https://artifacts.apis.io/veltake-ai/lifecycle/veltake-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/veltake-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veltake-ai/errors/veltake-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/veltake-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/veltake-ai/errors/veltake-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veltake-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veltake-ai/conformance/veltake-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veltake-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veltake-ai/llms/veltake-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veltake-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/veltake-ai/mcp/veltake-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/veltake-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/veltake-ai/mcp/veltake-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/veltake-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/veltake-ai/well-known/veltake-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veltake-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/veltake-ai/well-known/veltake-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veltake-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/veltake-ai/hosts/veltake-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veltake-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/veltake-ai/integrations/veltake-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/veltake-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/veltake-ai/vendors/veltake-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veltake-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://veltake.ai/en/security
- group: auth
  href: https://artifacts.apis.io/veltake-ai/authentication/veltake-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veltake-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/veltake-ai/security/veltake-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veltake-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veltake-ai/security/veltake-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veltake-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veltake.ai/
- group: company
  title: ''
  type: Blog
  url: https://veltake.ai/en/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://veltake.ai/en/changelog
- group: start
  title: ''
  type: Login
  url: https://veltake.ai/en/auth/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://veltake.ai/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veltake.ai/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veltake.ai/en/terms
- group: operate
  title: ''
  type: Support
  url: https://veltake.ai/en/support
- group: docs
  title: ''
  type: Documentation
  url: https://veltake.ai/llms.txt
- group: other
  title: ''
  type: Subprocessors
  url: https://veltake.ai/en/subprocessors
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://veltake.ai/en/privacy-choices
- group: operate
  title: ''
  type: IncidentNotification
  url: https://veltake.ai/en/dpa
- group: other
  title: ''
  type: AITransparency
  url: https://veltake.ai/en/terms
- group: other
  title: ''
  type: NoticeAndAction
  url: https://veltake.ai/en/content-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://veltake.ai/en/privacy
created: '2026-12-24'
description: 'Veltake AI (formerly Vilio AI) is an AI video and image studio for films and marketing, built and operated by Rolio Intelligence LLC, a US company registered in Wyoming. It turns prompts or photos into cinematic video, stills, speech and music with leading third-party models (Seedance, Kling, Wan, MiniMax, FLUX, Grok Imagine, PixVerse) and swaps people in a filmed clip with ReCast. Developers get a pay-as-you-go REST API at api.veltake.ai/v1 for predictions, uploads, webhooks and OpenAI-compatible chat completions, plus two OAuth 2.1 remote MCP servers: the Studio/Create server and the Design connector.'
image: https://veltake.ai/og-cards/en/home.jpg
json_schemas:
- name: ChatRequest
  property_count: 27
  slug: veltake-ai-chat-request
- name: Model
  property_count: 11
  slug: veltake-ai-model
- name: PredictionRequest
  property_count: 6
  slug: veltake-ai-prediction-request
- name: Prediction
  property_count: 16
  slug: veltake-ai-prediction
- name: WebhookDeliveryRecord
  property_count: 16
  slug: veltake-ai-webhook-delivery-record
- name: WebhookEndpointCreated
  property_count: 13
  slug: veltake-ai-webhook-endpoint-created
jsonld:
- class_count: 68
  name: Veltake Ai Context
  property_count: 281
  slug: veltake-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at veltake.ai requiring OAuth; 45 tools listed.
  name: Veltake MCP servers
  slug: veltake-mcp-servers
modified: '2026-12-24'
name: Veltake AI
nav: Providers
network: true
overview: 'Veltake AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Chat API, Models API, and 5 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Video Generation, and Image Generation.


  The Veltake AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Veltake AI''s developer surface includes changelog, sandbox, authentication, engineering blog, pricing, support, documentation, and 39 more developer resources.'
plans:
- name: Veltake AI Plans Pricing
  plan_count: 7
  slug: veltake-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Veltake AI Rate Limits
  slug: veltake-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Veltake AI API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 4
  slug: veltake-ai-rules
scopes:
- name: Veltake AI Scopes
  scope_count: 7
  slug: veltake-ai-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.35
      facet: regulatory
      mean: 17.9
      score: 60.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.68
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.6
    developer_ergonomics: 36.6
    discoverability: 85.0
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 60.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Veltake AI Authentication
  slug: veltake-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Veltake AI Domain Security
  slug: veltake-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Veltake AI Vulnerability Disclosure
  slug: veltake-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: veltake-ai-chat-completion
  slug: veltake-ai-chat-completion
  url: https://artifacts.apis.io/veltake-ai/skills/veltake-ai-chat-completion.md
- name: veltake-ai-generate-media
  slug: veltake-ai-generate-media
  url: https://artifacts.apis.io/veltake-ai/skills/veltake-ai-generate-media.md
- name: veltake-ai-manage-webhooks
  slug: veltake-ai-manage-webhooks
  url: https://artifacts.apis.io/veltake-ai/skills/veltake-ai-manage-webhooks.md
slug: veltake-ai
tags:
- Company
- Artificial Intelligence
- Generative AI
- Video Generation
- Image Generation
- MCP
- Media
website: https://veltake.ai/
---
