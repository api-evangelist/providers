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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
  score: 49.2
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://api.tokenomat.ai/v1
  baseurl_source: declared
  description: OpenAI- and Anthropic-compatible LLM gateway to Claude, GPT and Gemini models for coding agents (Claude Code, Codex, Cline, Kilo Code, OpenCode, Aider, n8n and SDK clients), plus OpenAI-compatible tex
  name: Tokenomat Gateway
  slug: tokenomat-gateway
- baseURL: https://tokenomat.ai/api
  baseurl_source: declared
  description: REST endpoints using the same tm_live_ key for reading the account balance and key budget, text and media model prices, and for starting, listing, polling and deleting image, video and speech generati
  name: Tokenomat REST API
  slug: tokenomat-rest-api
- description: Free, read-only hosted MCP server (ai.tokenomat/account) for a Tokenomat account - balance, models and prices, usage by key, bill explanations, route cost simulation, model recommendations and a top-u
  name: Tokenomat Account MCP Server
  slug: tokenomat-account-mcp
- description: Paid hosted MCP server that lets an agent ask another catalog model for an answer, a multi-model consensus, a diff review or engineering advice, charged to the Tokenomat balance and capped per call by
  name: Tokenomat Second Opinion MCP Server
  slug: tokenomat-second-opinion-mcp
- description: Paid hosted MCP server for image, video and speech generation and editing, with prices listed before each generation and video jobs started only after a confirmed quote.
  name: Tokenomat Media Generation MCP Server
  slug: tokenomat-media-mcp
artifact_total: 22
common:
- group: operate
  href: https://artifacts.apis.io/tokenomat-ai/rate-limits/tokenomat-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tokenomat-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tokenomat-ai/plans/tokenomat-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tokenomat-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tokenomat-ai/rules/tokenomat-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tokenomat-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tokenomat-ai/json-ld/tokenomat-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tokenomat-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tokenomat-ai/vocabulary/tokenomat-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tokenomat-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tokenomat-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tokenomat-ai/data-model/tokenomat-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tokenomat-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tokenomat-ai/changelog/tokenomat-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tokenomat-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/tokenomat-ai/conventions/tokenomat-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tokenomat-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/tokenomat-ai/conventions/tokenomat-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tokenomat-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tokenomat-ai/authentication/tokenomat-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tokenomat-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tokenomat-ai/scopes/tokenomat-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tokenomat-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/tokenomat-ai/lifecycle/tokenomat-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tokenomat-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tokenomat-ai/errors/tokenomat-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tokenomat-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tokenomat-ai/conformance/tokenomat-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tokenomat-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tokenomat-ai/llms/tokenomat-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokenomat-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/tokenomat-ai/mcp/tokenomat-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tokenomat-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tokenomat-ai/mcp/tokenomat-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tokenomat-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tokenomat-ai/well-known/tokenomat-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tokenomat-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tokenomat-ai/hosts/tokenomat-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tokenomat-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/tokenomat-ai/integrations/tokenomat-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tokenomat-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tokenomat-ai/vendors/tokenomat-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tokenomat-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/tokenomat-ai/packages/tokenomat-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/tokenomat-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/tokenomat-ai/packages/tokenomat-ai-packages.yml
  title: ''
  type: Packages
  url: packages/tokenomat-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://tokenomat.ai/status
- group: auth
  href: https://artifacts.apis.io/tokenomat-ai/security/tokenomat-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokenomat-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokenomat.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://tokenomat.ai/docs/connect
- group: company
  title: ''
  type: Blog
  url: https://tokenomat.ai/blog
- group: start
  title: ''
  type: Login
  url: https://tokenomat.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://tokenomat.ai/register
- group: company
  title: ''
  type: Newsroom
  url: https://tokenomat.ai/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokenomat.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokenomat.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://tokenomat.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tokenomat-ai
- group: company
  title: ''
  type: About
  url: https://tokenomat.ai/about
- group: other
  title: ''
  type: RefundPolicy
  url: https://tokenomat.ai/refunds
- group: other
  title: ''
  type: AcceptableUse
  url: https://tokenomat.ai/acceptable-use
- group: other
  title: ''
  type: CookiePolicy
  url: https://tokenomat.ai/cookies
- group: commercial
  title: ''
  type: Pricing
  url: https://tokenomat.ai/models
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tokenomat.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://tokenomat.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://tokenomat.ai/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://tokenomat.ai/mcp#rest-api
created: '2026-12-24'
description: Tokenomat is an API gateway to Claude, GPT and Gemini for coding agents, operated by Individual Entrepreneur TOKENOMAT (Batumi, Ajara, Georgia). One tm_live_ key gives OpenAI- and Anthropic-compatible access to text, image, video and speech models at the model developers' list prices with no markup, masks secrets before requests reach the model, and reports the model, tokens, cache and cost of every request against a prepaid US-dollar balance. It also runs three hosted MCP servers (a free read-only account server, a paid second-opinion server and a paid media generation server) and a small REST API for balance, prices and media jobs.
image: https://tokenomat.ai/mcp-icon-512.png
json_schemas:
- name: GetApiMediaGenerationsJobidResponse
  property_count: 7
  slug: tokenomat-ai-get-api-media-generations-jobid-response
- name: PostApiMediaImageRequest
  property_count: 6
  slug: tokenomat-ai-post-api-media-image-request
- name: PostApiMediaImageResponse
  property_count: 3
  slug: tokenomat-ai-post-api-media-image-response
- name: PostApiMediaVideoRequest
  property_count: 5
  slug: tokenomat-ai-post-api-media-video-request
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: tokenomat-ai-post-v1-chat-completions-request
- name: PostV1MessagesRequest
  property_count: 3
  slug: tokenomat-ai-post-v1-messages-request
jsonld:
- class_count: 16
  name: Tokenomat Ai Context
  property_count: 24
  slug: tokenomat-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at tokenomat.ai over streamable HTTP requiring OAuth; 19 tools listed.
  name: Tokenomat MCP Server
  slug: ai-tokenomat-account
modified: '2026-12-24'
name: Tokenomat
nav: Providers
network: true
overview: 'Tokenomat is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Gateway, REST API, and 3 more. Tagged areas include Company, AI Gateway, LLM, MCP, and Coding Agents.


  The Tokenomat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tokenomat''s developer surface includes changelog, authentication, documentation, engineering blog, signup flow, support, pricing, and 38 more developer resources.'
plans:
- name: Tokenomat Plans Pricing
  plan_count: 1
  slug: tokenomat-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Tokenomat Rate Limits
  slug: tokenomat-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Tokenomat API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: tokenomat-ai-rules
scopes:
- name: Tokenomat Scopes
  scope_count: 3
  slug: tokenomat-ai-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 17.9
      score: 36.4
      weight: 0.15
    base: 49.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.17
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 55.2
    discoverability: 81.7
    operational_transparency: 61.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tokenomat Authentication
  slug: tokenomat-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Tokenomat Domain Security
  slug: tokenomat-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: tokenomat-call-models-through-gateway
  slug: tokenomat-ai-call-models-through-gateway
  url: https://artifacts.apis.io/tokenomat-ai/skills/tokenomat-ai-call-models-through-gateway.md
- name: tokenomat-check-balance-and-prices
  slug: tokenomat-ai-check-balance-and-prices
  url: https://artifacts.apis.io/tokenomat-ai/skills/tokenomat-ai-check-balance-and-prices.md
- name: tokenomat-generate-media
  slug: tokenomat-ai-generate-media
  url: https://artifacts.apis.io/tokenomat-ai/skills/tokenomat-ai-generate-media.md
slug: tokenomat-ai
tags:
- Company
- AI Gateway
- LLM
- MCP
- Coding Agents
- Media Generation
- Text-to-Speech
website: https://tokenomat.ai/
---
