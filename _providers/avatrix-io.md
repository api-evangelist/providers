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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 63.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 1
  name: Avatrix Agentic Access
  operation_count: 122
  slug: avatrix-io-agentic-access
  summary_line: 122 operations · 73 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server that gives Claude, ChatGPT, Cursor and Claude Code access to Avatrix catalog and quotes, upload, library, characters, image and editing, video, Marketing Studio, v
  name: Avatrix MCP Server
  slug: avatrix-mcp
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Arquivos API from Avatrix, for arquivos.
  name: Avatrix Arquivos API
  slug: avatrix-io-arquivos-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Áudio API from Avatrix, for áudio.
  name: Avatrix Áudio API
  slug: avatrix-io-audio-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Catálogo API from Avatrix, for catálogo.
  name: Avatrix Catálogo API
  slug: avatrix-io-catalogo-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Chat API from Avatrix, for chat.
  name: Avatrix Chat API
  slug: avatrix-io-chat-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Imagem API from Avatrix, for imagem.
  name: Avatrix Imagem API
  slug: avatrix-io-imagem-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Influencers API from Avatrix, for influencers.
  name: Avatrix Influencers API
  slug: avatrix-io-influencers-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Leitura API from Avatrix, for leitura.
  name: Avatrix Leitura API
  slug: avatrix-io-leitura-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Pagamentos API from Avatrix, for pagamentos.
  name: Avatrix Pagamentos API
  slug: avatrix-io-pagamentos-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Páginas API from Avatrix, for páginas.
  name: Avatrix Páginas API
  slug: avatrix-io-paginas-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Piloto API from Avatrix, for piloto.
  name: Avatrix Piloto API
  slug: avatrix-io-piloto-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Social API from Avatrix, for social.
  name: Avatrix Social API
  slug: avatrix-io-social-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Studio API from Avatrix, for studio.
  name: Avatrix Studio API
  slug: avatrix-io-studio-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Tokens API from Avatrix, for tokens.
  name: Avatrix Tokens API
  slug: avatrix-io-tokens-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Util API from Avatrix, for util.
  name: Avatrix Util API
  slug: avatrix-io-util-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Vídeo API from Avatrix, for vídeo.
  name: Avatrix Vídeo API
  slug: avatrix-io-video-api
- baseURL: https://avatrix.io
  baseurl_source: declared
  description: The Vozes API from Avatrix, for vozes.
  name: Avatrix Vozes API
  slug: avatrix-io-vozes-api
artifact_total: 36
asyncapis:
- description: ''
  name: Avatrix Io Webhooks
  slug: avatrix-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/avatrix-io/asyncapi/avatrix-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/avatrix-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/avatrix-io/agentic-access/avatrix-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avatrix-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/avatrix-io/rate-limits/avatrix-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avatrix-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/avatrix-io/plans/avatrix-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avatrix-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/avatrix-io/rules/avatrix-io-rules.yml
  title: ''
  type: Spectral
  url: rules/avatrix-io-rules.yml
- group: design
  href: https://artifacts.apis.io/avatrix-io/json-ld/avatrix-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/avatrix-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/avatrix-io/vocabulary/avatrix-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/avatrix-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/avatrix-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/avatrix-io/data-model/avatrix-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avatrix-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/avatrix-io/conventions/avatrix-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/avatrix-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/avatrix-io/conventions/avatrix-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avatrix-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/avatrix-io/scopes/avatrix-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/avatrix-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/avatrix-io/lifecycle/avatrix-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avatrix-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avatrix-io/errors/avatrix-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/avatrix-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/avatrix-io/errors/avatrix-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avatrix-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/avatrix-io/conformance/avatrix-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avatrix-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/avatrix-io/llms/avatrix-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avatrix-io-llms.txt
- group: build
  href: https://artifacts.apis.io/avatrix-io/mcp/avatrix-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/avatrix-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/avatrix-io/mcp/avatrix-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/avatrix-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/avatrix-io/well-known/avatrix-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avatrix-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/avatrix-io/hosts/avatrix-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/avatrix-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/avatrix-io/integrations/avatrix-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/avatrix-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/avatrix-io/vendors/avatrix-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/avatrix-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/avatrix-io/authentication/avatrix-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avatrix-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/avatrix-io/security/avatrix-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avatrix-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avatrix.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://avatrix.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://avatrix.io/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://avatrix.io/api/docs
- group: company
  title: ''
  type: Blog
  url: https://avatrix.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://avatrix.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://avatrix.io/signup
- group: start
  title: ''
  type: Login
  url: https://avatrix.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avatrix.io/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avatrix.io/privacidade
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://avatrix.io/privacidade
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://avatrix.io/mcp
  - status: 200
    url: https://avatrix.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Avatrix (AVATRIX ACADEMY LTDA, Brazil) is an AI platform for creating hyper-realistic AI influencers that keep the same face across every photo and video, plus UGC videos, Brazilian Portuguese voices and short-form content for TikTok Shop, Reels, Shorts and Facebook Ads. It exposes the same engine and credits as its web app through a public REST API v1 at avatrix.io/api/v1 (Bearer av_ tokens, async tasks with webhooks, an OpenAPI 3.1 contract) and a remote OAuth-protected MCP server at avatrix.io/mcp for Claude, ChatGPT, Cursor and Claude Code.
image: https://avatrix.io/brand/og-default.jpg
json_schemas:
- name: MarketingPageStatsResponse
  property_count: 2
  slug: avatrix-io-marketing-page-stats-response
- name: PilotoAutomationResendResponse
  property_count: 2
  slug: avatrix-io-piloto-automation-resend-response
- name: PilotoResultsResponse
  property_count: 2
  slug: avatrix-io-piloto-results-response
- name: PilotoSeatsResponse
  property_count: 2
  slug: avatrix-io-piloto-seats-response
- name: QuoteResponse
  property_count: 2
  slug: avatrix-io-quote-response
- name: StudioCatalogResponse
  property_count: 2
  slug: avatrix-io-studio-catalog-response
jsonld:
- class_count: 120
  name: Avatrix Io Context
  property_count: 208
  slug: avatrix-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at avatrix.io requiring OAuth; 1 tool listed.
  name: Avatrix MCP Server
  slug: avatrix-mcp-server
modified: '2026-12-24'
name: Avatrix
nav: Providers
network: true
overview: 'Avatrix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Arquivos API, Áudio API, Catálogo API, and 14 more. Tagged areas include Company, Artificial Intelligence, Generative AI, AI Influencers, and Image Generation.


  The Avatrix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Avatrix''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Avatrix Plans Pricing
  plan_count: 3
  slug: avatrix-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Avatrix Rate Limits
  slug: avatrix-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Avatrix API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 12
  slug: avatrix-io-rules
scopes:
- name: Avatrix Scopes
  scope_count: 14
  slug: avatrix-io-scopes
  summary_line: 14 scopes
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 17.9
      score: 31.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.25
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Avatrix Authentication
  slug: avatrix-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Avatrix Domain Security
  slug: avatrix-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: avatrix-io-generate-ai-influencer
  slug: avatrix-io-generate-ai-influencer
  url: https://artifacts.apis.io/avatrix-io/skills/avatrix-io-generate-ai-influencer.md
- name: avatrix-io-generate-ugc-video
  slug: avatrix-io-generate-ugc-video
  url: https://artifacts.apis.io/avatrix-io/skills/avatrix-io-generate-ugc-video.md
- name: avatrix-io-schedule-social-post
  slug: avatrix-io-schedule-social-post
  url: https://artifacts.apis.io/avatrix-io/skills/avatrix-io-schedule-social-post.md
slug: avatrix-io
tags:
- Company
- Artificial Intelligence
- Generative AI
- AI Influencers
- Image Generation
- Video Generation
- Voice
- Text-to-Speech
- UGC
- Social Media
- MCP
- Brazil
website: https://avatrix.io/
---
