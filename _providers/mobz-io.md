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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://app.mobz.io/api/public
  baseurl_source: declared
  description: 'REST API for managing deeplink short links: create and edit links, list links, click statistics, ad ROI, marketplace and site conversions, site-order webhooks, folders, intermediate promo pages and pl'
  name: Mobzio Public API
  slug: public-api
- baseURL: https://app.mobz.io/api/ai/public
  baseurl_source: declared
  description: 'REST API for Mobzio AI generations and automation: marketplace infographics, video covers, background removal, SEO texts, promo pages, an AI assistant, review auto-replies and Wildberries chatbots, bi'
  name: Mobzio AI API
  slug: ai-api
- description: Remote Model Context Protocol server (Streamable HTTP) that lets AI assistants list deeplink workspaces and links, read click statistics and attributed marketplace orders, diagnose a link and create n
  name: Mobzio MCP Server
  slug: mcp
artifact_total: 25
common:
- group: operate
  href: https://artifacts.apis.io/mobz-io/rate-limits/mobz-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mobz-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mobz-io/plans/mobz-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mobz-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mobz-io/rules/mobz-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mobz-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mobz-io/json-ld/mobz-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mobz-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mobz-io/vocabulary/mobz-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mobz-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mobz-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mobz-io/data-model/mobz-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mobz-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mobz-io/changelog/mobz-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mobz-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mobz-io/conventions/mobz-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mobz-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mobz-io/conventions/mobz-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mobz-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mobz-io/authentication/mobz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mobz-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mobz-io/scopes/mobz-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mobz-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://notifar.io/s/mobzio-status-servisov
- group: design
  href: https://artifacts.apis.io/mobz-io/lifecycle/mobz-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mobz-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mobz-io/errors/mobz-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mobz-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mobz-io/conformance/mobz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mobz-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mobz-io/llms/mobz-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobz-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mobz-io/mcp/mobz-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mobz-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mobz-io/mcp/mobz-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mobz-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mobz-io/well-known/mobz-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mobz-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mobz-io/hosts/mobz-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mobz-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mobz-io/integrations/mobz-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mobz-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/mobz-io/security/mobz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobz-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mobz.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mobz.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://app.mobz.io/docs/api
- group: operate
  title: ''
  type: Support
  url: https://mobz.io/help
- group: company
  title: ''
  type: Blog
  url: https://mobz.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mobz.io/price
- group: start
  title: ''
  type: SignUp
  url: https://app.mobz.io/signup?lang=ru
- group: start
  title: ''
  type: Login
  url: https://app.mobz.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mobz.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mobz.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://mobz.io/contacts
- group: operate
  title: ''
  type: ChangeLog
  url: https://mobz.io/blog/mobzio
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mobz.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mobz.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://mobz.io/mcp
  - status: 401
    url: https://app.mobz.io/mcp
  - status: 401
    url: https://mobz.io/api/graphql
  - status: 200
    url: https://mobz.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Mobzio (Мобзио, Kazan, Russia) is a deeplink and external-traffic analytics service for marketplace sellers and marketers. It creates tracked short links that open a product, channel or video directly in the Wildberries, Ozon, Yandex Market, Kaspi, Telegram, MAX or VK app, attributes marketplace orders and channel subscriptions to each blogger, channel or ad placement, and offers Mobzio AI generation tools (infographics, video covers, SEO texts, review auto-replies). It publishes a REST Public API for deeplinks, an AI API, and a remote OAuth-protected MCP server.
image: https://mobz.io/t2/upload/mobziologo.png
json_schemas:
- name: GetGenerationsIdStatusResponse
  property_count: 8
  slug: mobz-io-get-generations-id-status-response
- name: GetRoiResponse
  property_count: 16
  slug: mobz-io-get-roi-response
- name: PostAddlinkRequest
  property_count: 12
  slug: mobz-io-post-addlink-request
- name: PostAssistantAskResponse
  property_count: 6
  slug: mobz-io-post-assistant-ask-response
- name: PostConversionsRequest
  property_count: 6
  slug: mobz-io-post-conversions-request
- name: PostDeeplinkAddlinkRequest
  property_count: 12
  slug: mobz-io-post-deeplink-addlink-request
- name: PostEditlinkRequest
  property_count: 11
  slug: mobz-io-post-editlink-request
- name: PostInfographicsGenerateRequest
  property_count: 5
  slug: mobz-io-post-infographics-generate-request
- name: PostIntermediateGenerateRequest
  property_count: 5
  slug: mobz-io-post-intermediate-generate-request
- name: PostSeoTextsGenerateRequest
  property_count: 7
  slug: mobz-io-post-seo-texts-generate-request
- name: PostVideoCoversGenerateRequest
  property_count: 5
  slug: mobz-io-post-video-covers-generate-request
- name: PostWebhooksSiteOrdersRequest
  property_count: 6
  slug: mobz-io-post-webhooks-site-orders-request
jsonld:
- class_count: 33
  name: Mobz Io Context
  property_count: 77
  slug: mobz-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.mobz.io over streamable HTTP requiring OAuth; 9 tools listed.
  name: Mobzio MCP Server
  slug: mobzio-mcp-server
modified: '2026-12-25'
name: Mobzio
nav: Providers
network: true
overview: 'Mobzio is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Public API, AI API, and 1 more. Tagged areas include Company, Deep Linking, Link Shortening, Marketing Analytics, and Attribution.


  The Mobzio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mobzio''s developer surface includes changelog, authentication, documentation, API reference, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Mobzio Plans Pricing
  plan_count: 20
  slug: mobz-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Mobzio Rate Limits
  slug: mobz-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Mobzio API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 5
  slug: mobz-io-rules
scopes:
- name: Mobzio Scopes
  scope_count: 2
  slug: mobz-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    base: 45.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.48
  coverage:
    artifact_dirs: 25
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.2
    developer_ergonomics: 36.6
    discoverability: 80.0
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mobzio Authentication
  slug: mobz-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Mobzio Domain Security
  slug: mobz-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: create-deeplink
  slug: mobz-io-create-deeplink
  url: https://artifacts.apis.io/mobz-io/skills/mobz-io-create-deeplink.md
- name: track-link-orders
  slug: mobz-io-track-link-orders
  url: https://artifacts.apis.io/mobz-io/skills/mobz-io-track-link-orders.md
slug: mobz-io
tags:
- Company
- Deep Linking
- Link Shortening
- Marketing Analytics
- Attribution
- Marketplace
- E-Commerce
- MCP
- Artificial Intelligence
- Russia
website: https://mobz.io/
---
