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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
  score: 50.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://chirpie.ai/api/v1
  baseurl_source: declared
  description: Chirpie REST API at https://chirpie.ai/api/v1 (chirpie_sk_ API keys) for creating, scheduling, editing and deleting posts and threads, uploading media, managing connected social accounts, comments and
  name: Chirpie API
  slug: chirpie-ai-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/chirpie-ai/capabilities/chirpie-ai-capability-edges.yml
  title: Chirpie Business Capability Map
  type: CapabilityMap
  url: capabilities/chirpie-ai-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/chirpie-ai/rate-limits/chirpie-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chirpie-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chirpie-ai/plans/chirpie-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chirpie-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chirpie-ai/rules/chirpie-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/chirpie-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/chirpie-ai/json-ld/chirpie-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chirpie-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/chirpie-ai/vocabulary/chirpie-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chirpie-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chirpie-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chirpie-ai/data-model/chirpie-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chirpie-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/chirpie-ai/cli/chirpie-ai-cli.yml
  title: ''
  type: CLI
  url: cli/chirpie-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/chirpie-ai/conventions/chirpie-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chirpie-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/chirpie-ai/conventions/chirpie-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chirpie-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chirpie-ai/authentication/chirpie-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chirpie-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chirpie-ai/scopes/chirpie-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chirpie-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/chirpie-ai/lifecycle/chirpie-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chirpie-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chirpie-ai/errors/chirpie-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chirpie-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chirpie-ai/conformance/chirpie-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chirpie-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/chirpie-ai/overlays/chirpie-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chirpie-ai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chirpie-ai/llms/chirpie-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chirpie-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/chirpie-ai/mcp/chirpie-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chirpie-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chirpie-ai/mcp/chirpie-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chirpie-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chirpie-ai/well-known/chirpie-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chirpie-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/chirpie-ai/hosts/chirpie-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chirpie-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/chirpie-ai/integrations/chirpie-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chirpie-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chirpie-ai/vendors/chirpie-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chirpie-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/chirpie-ai/packages/chirpie-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/chirpie-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/chirpie-ai/packages/chirpie-ai-packages.yml
  title: ''
  type: Packages
  url: packages/chirpie-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/chirpie-ai/security/chirpie-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chirpie-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chirpie.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://chirpie.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://chirpie.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://chirpie.ai/docs/api/posts
- group: commercial
  title: ''
  type: Pricing
  url: https://chirpie.ai/docs/rate-limits
- group: start
  title: ''
  type: SignUp
  url: https://chirpie.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://chirpie.ai/auth/signin
- group: operate
  title: ''
  type: Support
  url: https://chirpie.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chirpie.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chirpie.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Firefloco
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chirpie.ai/llms.txt
- group: other
  title: ''
  type: APICatalog
  url: https://chirpie.ai/.well-known/api-catalog
- group: other
  title: ''
  type: X
  url: https://x.com/chirpie_ai
- group: commercial
  href: https://artifacts.apis.io/chirpie-ai/terms/chirpie-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chirpie-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chirpie-ai/privacy/chirpie-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chirpie-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chirpie-ai/eligibility/chirpie-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chirpie-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chirpie-ai/data-license/chirpie-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chirpie-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://chirpie.ai/.well-known/agent-skills/index.json
created: '2026-11-03'
description: 'Chirpie, published by Fireflo LLC, is "the social media layer for AI agents": a hosted posting API and MCP server that lets Claude, ChatGPT, Cursor or your own agent post, schedule, thread, upload media, read comments and track analytics on X, Bluesky, LinkedIn, Threads, Mastodon, Instagram, Facebook, Telegram and more. It offers a REST API at https://chirpie.ai/api/v1 (chirpie_sk_ API keys), a hosted MCP server at https://chirpie.ai/mcp, a local @chirpie/mcp stdio server, the @chirpie/sdk TypeScript SDK, a CLI and an n8n node, and is listed in the Claude Connectors Directory with a free plan.'
image: https://chirpie.ai/images/og/chirpie-og.png
json_schemas:
- name: GetApiV1AnalyticsPostsPostidResponse
  property_count: 1
  slug: chirpie-ai-get-api-v1-analytics-posts-postid-response
- name: PostApiV1MediaResponse
  property_count: 1
  slug: chirpie-ai-post-api-v1-media-response
- name: PostApiV1PostsPostidCommentsCommentidReplyResponse
  property_count: 1
  slug: chirpie-ai-post-api-v1-posts-postid-comments-commentid-reply-response
- name: PostApiV1PostsRequest
  property_count: 3
  slug: chirpie-ai-post-api-v1-posts-request
- name: PostApiV1ThreadsRequest
  property_count: 3
  slug: chirpie-ai-post-api-v1-threads-request
- name: PostApiV1ThreadsResponse
  property_count: 1
  slug: chirpie-ai-post-api-v1-threads-response
jsonld:
- class_count: 14
  name: Chirpie Ai Context
  property_count: 13
  slug: chirpie-ai-context
layout: provider
mcp_servers:
- description: Official Chirpie MCP server (Fireflo LLC). Hosted at https://chirpie.ai/mcp (streamable HTTP, OAuth sign-in or a chirpie_sk_ API key as a bearer token) and also shipped as the @chirpie/mcp stdio packa
  name: Chirpie MCP Server
  slug: chirpie-mcp-server
modified: '2026-11-03'
name: Chirpie
nav: Providers
network: true
overview: 'Chirpie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Social Media Posting, Scheduling, and MCP.


  The Chirpie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chirpie''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Chirpie Plans Pricing
  plan_count: 6
  slug: chirpie-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 11
  name: Chirpie Rate Limits
  slug: chirpie-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Chirpie API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: chirpie-ai-rules
scopes:
- name: Chirpie Scopes
  scope_count: 9
  slug: chirpie-ai-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 52.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.81
  coverage:
    artifact_dirs: 35
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 67.4
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chirpie-ai/chirpie-ai-2026-12-08T195946.png
security:
- kind: authentication
  name: Chirpie Authentication
  slug: chirpie-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Chirpie Domain Security
  slug: chirpie-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: chirpie-ai-engage-comments
  slug: chirpie-ai-engage-comments
  url: https://artifacts.apis.io/chirpie-ai/skills/chirpie-ai-engage-comments.md
- name: chirpie-ai-publish-post
  slug: chirpie-ai-publish-post
  url: https://artifacts.apis.io/chirpie-ai/skills/chirpie-ai-publish-post.md
slug: chirpie-ai
tags:
- Company
- Social Media
- Social Media Posting
- Scheduling
- MCP
- AI Agents
- Analytics
website: https://chirpie.ai/
---
