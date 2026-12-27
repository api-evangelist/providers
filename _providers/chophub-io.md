---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: ChopHub Agentic Access
  operation_count: 48
  slug: chophub-io-agentic-access
  summary_line: 48 operations · 27 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol connector that lets an MCP-capable AI assistant chop videos, look up jobs, clips and projects, and schedule posts on a ChopHub account. Protected by OAuth 2.0 authorizati
  name: ChopHub MCP Server
  slug: chophub-mcp-server
- baseURL: https://app.chophub.io
  baseurl_source: declared
  description: The public-api API from ChopHub, for public-api.
  name: ChopHub Public API
  slug: chophub-io-public-api-api
artifact_total: 22
asyncapis:
- description: ''
  name: Chophub Io Webhooks
  slug: chophub-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/chophub-io/mcp/chophub-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chophub-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chophub-io/agentic-access/chophub-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chophub-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chophub-io/rate-limits/chophub-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chophub-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chophub-io/plans/chophub-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chophub-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/rules/chophub-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chophub-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/json-ld/chophub-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chophub-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chophub-io/vocabulary/chophub-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chophub-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chophub-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/asyncapi/chophub-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chophub-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/data-model/chophub-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chophub-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/conventions/chophub-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chophub-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/conventions/chophub-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chophub-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chophub-io/authentication/chophub-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chophub-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chophub-io/scopes/chophub-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chophub-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/lifecycle/chophub-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chophub-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/errors/chophub-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chophub-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/errors/chophub-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chophub-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chophub-io/conformance/chophub-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chophub-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/chophub-io/overlays/chophub-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chophub-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chophub-io/llms/chophub-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chophub-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/chophub-io/well-known/chophub-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chophub-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chophub-io/hosts/chophub-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chophub-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chophub-io/integrations/chophub-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chophub-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chophub-io/vendors/chophub-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chophub-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chophub-io/security/chophub-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chophub-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chophub.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chophub.io/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://app.chophub.io/api/v1/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://chophub.io/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chophub.io/legal/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chophub.io/legal/terms.html
- group: start
  title: ''
  type: SignUp
  url: https://app.chophub.io/
- group: operate
  title: ''
  type: Support
  url: mailto:support@chophub.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chophub.io/legal/data-deletion.html
created: '2026-12-24'
description: ChopHub is an AI video clipping and auto-publishing platform for content creators. It ingests long-form video (podcast episodes, webinars, livestreams, coaching calls), transcribes and scores every moment, cuts vertical short-form clips with captions, AI titles and thumbnails, and schedules and publishes them to YouTube Shorts, TikTok, Instagram Reels, Facebook, X and LinkedIn. Developers on Pro and higher plans can drive it through a public REST API (job submission, clip download, post scheduling, renders, client connect links, Studio brand ads) with signed completion webhooks, and AI assistants can connect to its remote OAuth-protected MCP server.
image: https://chophub.io/logo-full.png
json_schemas:
- name: AccountsHealthResponse
  property_count: 4
  slug: chophub-io-accounts-health-response
- name: CreatePostRequest
  property_count: 12
  slug: chophub-io-create-post-request
- name: CreateRenderRequest
  property_count: 10
  slug: chophub-io-create-render-request
- name: PostStatusResponse
  property_count: 17
  slug: chophub-io-post-status-response
- name: RenderStatusResponse
  property_count: 16
  slug: chophub-io-render-status-response
- name: SubmitJobRequest
  property_count: 14
  slug: chophub-io-submit-job-request
jsonld:
- class_count: 120
  name: Chophub Io Context
  property_count: 299
  slug: chophub-io-context
layout: provider
mcp_servers:
- description: 'ChopHub documents an MCP connector: "an AI assistant that supports MCP can chop videos, look up your jobs, clips and projects, and schedule posts for you" (Pro and higher plans).'
  name: ChopHub MCP Server
  slug: chophub-mcp-server
modified: '2026-12-24'
name: ChopHub
nav: Providers
network: true
overview: 'ChopHub publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Public API, and 1 more. Tagged areas include Company, Video, Artificial Intelligence, Content Creation, and Social Media.


  The ChopHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ChopHub''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, and 28 more developer resources.'
plans:
- name: ChopHub Plans Pricing
  plan_count: 5
  slug: chophub-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: ChopHub Rate Limits
  slug: chophub-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ChopHub API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 11
  slug: chophub-io-rules
scopes:
- name: ChopHub Scopes
  scope_count: 1
  slug: chophub-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.2
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ChopHub Authentication
  slug: chophub-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ChopHub Domain Security
  slug: chophub-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: cancel-scheduled-post
  slug: chophub-io-cancel-scheduled-post
  url: https://artifacts.apis.io/chophub-io/skills/chophub-io-cancel-scheduled-post.md
- name: clip-and-publish
  slug: chophub-io-clip-and-publish
  url: https://artifacts.apis.io/chophub-io/skills/chophub-io-clip-and-publish.md
- name: onboard-client-accounts
  slug: chophub-io-onboard-client-accounts
  url: https://artifacts.apis.io/chophub-io/skills/chophub-io-onboard-client-accounts.md
- name: render-short
  slug: chophub-io-render-short
  url: https://artifacts.apis.io/chophub-io/skills/chophub-io-render-short.md
slug: chophub-io
tags:
- Company
- Video
- Artificial Intelligence
- Content Creation
- Social Media
- Short-Form Video
- Publishing
- MCP
website: https://chophub.io/
---
