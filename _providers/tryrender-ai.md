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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Render Agentic Access
  operation_count: 47
  slug: tryrender-ai-agentic-access
  summary_line: 47 operations · 22 acting
api_count: 1
apis:
- description: Remote MCP server that lets Claude, ChatGPT, Cursor and other MCP clients list brands, make and approve ads, clips, images, graphics and animations, run AI models, schedule social posts and use Ask Re
  name: Render MCP Server
  slug: render-mcp-server
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: Credits and usage.
  name: Render Account API
  slug: tryrender-ai-account-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: Studio project editing, exports, files, model history, integrations, the Meta Ads, TV Commercials and TikTok Ads Autopilots, Social, Direct Mail, Email Outreach, Websites, Brand Kit, the account and i
  name: Render Actions API
  slug: tryrender-ai-actions-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: Create, track and revise ads.
  name: Render Ads API
  slug: tryrender-ai-ads-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: Standalone images, designed graphics and animations.
  name: Render Assets API
  slug: tryrender-ai-assets-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: Who the ad is for.
  name: Render Brands API
  slug: tryrender-ai-brands-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: Changes waiting for the owner's OK, with the buttons that run them.
  name: Render Cards API
  slug: tryrender-ai-cards-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: 'Ask Render, Render''s assistant: anything the app does, in plain words.'
  name: Render Chats API
  slug: tryrender-ai-chats-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: 'Run a model directly: takes, their files and their prices.'
  name: Render Generations API
  slug: tryrender-ai-generations-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: The AI Playground's video, picture and tool models, with every setting they take.
  name: Render Models API
  slug: tryrender-ai-models-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: What the ad is selling.
  name: Render Products API
  slug: tryrender-ai-products-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: Your own images and footage.
  name: Render Uploads API
  slug: tryrender-ai-uploads-api
- baseURL: https://tryrender.ai/api/v1
  baseurl_source: declared
  description: Be told, instead of polling.
  name: Render Webhooks API
  slug: tryrender-ai-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Tryrender Ai Webhooks
  slug: tryrender-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/tryrender-ai/asyncapi/tryrender-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tryrender-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tryrender-ai/agentic-access/tryrender-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tryrender-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tryrender-ai/rate-limits/tryrender-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tryrender-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tryrender-ai/plans/tryrender-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryrender-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tryrender-ai/rules/tryrender-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tryrender-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tryrender-ai/json-ld/tryrender-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tryrender-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tryrender-ai/vocabulary/tryrender-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryrender-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tryrender-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tryrender-ai/data-model/tryrender-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tryrender-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/tryrender-ai/conventions/tryrender-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tryrender-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/tryrender-ai/conventions/tryrender-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tryrender-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/tryrender-ai/sandbox/tryrender-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tryrender-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tryrender-ai/scopes/tryrender-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tryrender-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/tryrender-ai/lifecycle/tryrender-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tryrender-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tryrender-ai/errors/tryrender-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tryrender-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tryrender-ai/conformance/tryrender-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryrender-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tryrender-ai/llms/tryrender-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryrender-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/tryrender-ai/mcp/tryrender-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tryrender-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tryrender-ai/mcp/tryrender-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tryrender-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tryrender-ai/well-known/tryrender-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryrender-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryrender-ai/hosts/tryrender-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tryrender-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/tryrender-ai/integrations/tryrender-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tryrender-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/tryrender-ai/authentication/tryrender-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tryrender-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tryrender.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://tryrender.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://tryrender.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://tryrender.ai/help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://tryrender.ai/help
- group: company
  title: ''
  type: Blog
  url: https://tryrender.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://tryrender.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://tryrender.ai/signup
- group: start
  title: ''
  type: Login
  url: https://tryrender.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryrender.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryrender.ai/privacy
- group: company
  title: ''
  type: About
  url: https://tryrender.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/try-render-ai
- group: other
  title: ''
  type: X
  url: https://x.com/render_ai
- group: auth
  href: https://artifacts.apis.io/tryrender-ai/security/tryrender-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryrender-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tryrender.ai/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://tryrender.ai/help/tiktok-ads
created: '2026-12-24'
description: Render (tryrender.ai) is an AI marketing agent for small businesses, founded in San Francisco in 2025 and backed by Y Combinator. It makes video, image, graphic and animation ads, runs them on Meta, Google, YouTube, TikTok and streaming TV, posts to social accounts, and handles cold email outreach, direct mail and AI websites. Developers reach it through a REST API (with a TypeScript SDK and webhooks) and a remote MCP server for Claude, ChatGPT, Cursor and other MCP clients. Not to be confused with render.com, the cloud hosting company.
image: https://tryrender.ai/opengraph-image?52fd1086876f1c8b
json_schemas:
- name: Ad
  property_count: 29
  slug: tryrender-ai-ad
- name: Asset
  property_count: 16
  slug: tryrender-ai-asset
- name: Brand
  property_count: 20
  slug: tryrender-ai-brand
- name: Chat
  property_count: 13
  slug: tryrender-ai-chat
- name: Generation
  property_count: 20
  slug: tryrender-ai-generation
- name: Webhook
  property_count: 12
  slug: tryrender-ai-webhook
jsonld:
- class_count: 42
  name: Tryrender Ai Context
  property_count: 192
  slug: tryrender-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at tryrender.ai over streamable HTTP requiring OAuth; 41 tools listed.
  name: Render MCP Server
  slug: render-mcp-server
modified: '2026-12-24'
name: Render
nav: Providers
network: true
overview: 'Render publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Actions API, Ads API, and 10 more. Tagged areas include Advertising, Marketing, Artificial Intelligence, Video Generation, and Social Media.


  The Render catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Render''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 33 more developer resources.'
plans:
- name: Render Plans Pricing
  plan_count: 7
  slug: tryrender-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 10
  name: Render Rate Limits
  slug: tryrender-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Render API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: tryrender-ai-rules
scopes:
- name: Render Scopes
  scope_count: 1
  slug: tryrender-ai-scopes
  summary_line: 1 scope · authorization_code (PKCE S256)/refresh_token
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.72
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Render Authentication
  slug: tryrender-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Render Domain Security
  slug: tryrender-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: tryrender-ai-create-and-list-products
  slug: tryrender-ai-create-and-list-products
  url: https://artifacts.apis.io/tryrender-ai/skills/tryrender-ai-create-and-list-products.md
- name: tryrender-ai-make-an-ad
  slug: tryrender-ai-make-an-ad
  url: https://artifacts.apis.io/tryrender-ai/skills/tryrender-ai-make-an-ad.md
- name: tryrender-ai-press-card-button
  slug: tryrender-ai-press-card-button
  url: https://artifacts.apis.io/tryrender-ai/skills/tryrender-ai-press-card-button.md
- name: tryrender-ai-run-and-fetch-generation
  slug: tryrender-ai-run-and-fetch-generation
  url: https://artifacts.apis.io/tryrender-ai/skills/tryrender-ai-run-and-fetch-generation.md
- name: tryrender-ai-webhook-management
  slug: tryrender-ai-webhook-management
  url: https://artifacts.apis.io/tryrender-ai/skills/tryrender-ai-webhook-management.md
slug: tryrender-ai
tags:
- Advertising
- Marketing
- Artificial Intelligence
- Video Generation
- Social Media
- Small Business
- MCP
- Video Ads
- Social media ads
website: https://tryrender.ai/
---
