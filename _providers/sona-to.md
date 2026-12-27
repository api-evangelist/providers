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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 65.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: sona.to Agentic Access
  operation_count: 42
  slug: sona-to-agentic-access
  summary_line: 42 operations · 20 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.sona.to/v1
  baseurl_source: declared
  description: The Account API from sona.to, for account.
  name: sona.to Account API
  slug: sona-to-account-api
- baseURL: https://api.sona.to/v1
  baseurl_source: declared
  description: The Analytics API from sona.to, for analytics.
  name: sona.to Analytics API
  slug: sona-to-analytics-api
- baseURL: https://api.sona.to/v1
  baseurl_source: declared
  description: The Channels API from sona.to, for channels.
  name: sona.to Channels API
  slug: sona-to-channels-api
- baseURL: https://api.sona.to/v1
  baseurl_source: declared
  description: The Files API from sona.to, for files.
  name: sona.to Files API
  slug: sona-to-files-api
- baseURL: https://api.sona.to/v1
  baseurl_source: declared
  description: The Posts API from sona.to, for posts.
  name: sona.to Posts API
  slug: sona-to-posts-api
- baseURL: https://api.sona.to/v1
  baseurl_source: declared
  description: The SEO API from sona.to, for seo.
  name: sona.to SEO API
  slug: sona-to-seo-api
- baseURL: https://api.sona.to/v1
  baseurl_source: declared
  description: The Webhooks API from sona.to, for webhooks.
  name: sona.to Webhooks API
  slug: sona-to-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Sona To Webhooks
  slug: sona-to-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/sona-to/agentic-access/sona-to-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sona-to-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sona-to/rate-limits/sona-to-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sona-to-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sona-to/plans/sona-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sona-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sona-to/rules/sona-to-rules.yml
  title: ''
  type: Spectral
  url: rules/sona-to-rules.yml
- group: design
  href: https://artifacts.apis.io/sona-to/json-ld/sona-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sona-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/sona-to/vocabulary/sona-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sona-to-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sona-to/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sona-to/asyncapi/sona-to-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sona-to-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sona-to/data-model/sona-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sona-to-data-model.yml
- group: build
  href: https://artifacts.apis.io/sona-to/cli/sona-to-cli.yml
  title: ''
  type: CLI
  url: cli/sona-to-cli.yml
- group: design
  href: https://artifacts.apis.io/sona-to/conventions/sona-to-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sona-to-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sona-to/scopes/sona-to-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sona-to-scopes.yml
- group: design
  href: https://artifacts.apis.io/sona-to/lifecycle/sona-to-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sona-to-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sona-to/errors/sona-to-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sona-to-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sona-to/errors/sona-to-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sona-to-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sona-to/conformance/sona-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sona-to-conformance.yml
- group: other
  href: https://artifacts.apis.io/sona-to/overlays/sona-to-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sona-to-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sona-to/llms/sona-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sona-to-llms.txt
- group: build
  href: https://artifacts.apis.io/sona-to/mcp/sona-to-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sona-to-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sona-to/mcp/sona-to-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sona-to-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sona-to/well-known/sona-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sona-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/sona-to/hosts/sona-to-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sona-to-hosts.yml
- group: build
  href: https://artifacts.apis.io/sona-to/integrations/sona-to-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sona-to-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sona-to/vendors/sona-to-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sona-to-vendors.yml
- group: build
  href: https://artifacts.apis.io/sona-to/packages/sona-to-packages.yml
  title: ''
  type: SDKs
  url: packages/sona-to-packages.yml
- group: build
  href: https://artifacts.apis.io/sona-to/packages/sona-to-packages.yml
  title: ''
  type: Packages
  url: packages/sona-to-packages.yml
- group: auth
  href: https://artifacts.apis.io/sona-to/authentication/sona-to-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sona-to-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sona-to/security/sona-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sona-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sona.to
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sona.to
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sona.to
- group: docs
  title: ''
  type: APIReference
  url: https://developers.sona.to
- group: commercial
  title: ''
  type: Pricing
  url: https://sona.to/pricing
- group: company
  title: ''
  type: Blog
  url: https://sona.to/blogs
- group: operate
  title: ''
  type: Support
  url: https://sona.to/contact
- group: operate
  title: ''
  type: FAQ
  url: https://sona.to/faqs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sona.to/
- group: start
  title: ''
  type: SignUp
  url: https://sona.to/auth/signup
- group: start
  title: ''
  type: Login
  url: https://sona.to/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sona.to/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sona.to/privacy-policy
- group: design
  title: ''
  type: Webhooks
  url: https://sona.to/features/webhooks
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://developers.sona.to/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developers.sona.to/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sonatoapp
created: '2026-12-24'
description: sona.to, operated by Sonato LLC, is a platform for managing social media and SEO together. Businesses use it to schedule and publish posts to connected social networks, write content with AI assistance, manage a media library and read post analytics, and on the SEO side to audit a website, get suggested fixes, track Google rankings and check whether AI assistants mention the business. Developers reach the same features through a REST API at api.sona.to/v1 authenticated with team-scoped bearer tokens, a remote MCP server for assistants such as Claude and ChatGPT, webhooks, and integrations with Zapier, Make and n8n. The provider states API and MCP access are available on every plan, with some features such as rank tracking requiring a paid plan.
image: https://sona.to/resources/themes/guest/nova/public/images/og/home-en.jpg
json_schemas:
- name: AivMetrics
  property_count: 6
  slug: sona-to-aiv-metrics
- name: AivOverview
  property_count: 14
  slug: sona-to-aiv-overview
- name: AivRun
  property_count: 11
  slug: sona-to-aiv-run
- name: Me
  property_count: 5
  slug: sona-to-me
- name: RankKeywordDetail
  property_count: 17
  slug: sona-to-rank-keyword-detail
- name: RankOverview
  property_count: 5
  slug: sona-to-rank-overview
jsonld:
- class_count: 33
  name: Sona To Context
  property_count: 141
  slug: sona-to-context
layout: provider
mcp_servers:
- description: Hosted remote MCP server for sona.to covering account, channels, posts, analytics, uploads, SEO audits, AI Visibility and Rank Tracker. Tool names, titles and access flags below are as published in th
  name: sona.to MCP server
  slug: sona-to-mcp-server
modified: '2026-12-24'
name: sona.to
nav: Providers
network: true
overview: 'sona.to publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Analytics API, Channels API, and 4 more. Tagged areas include Company, Social Media, Social Media Management, Scheduling, and SEO.


  The sona.to catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  sona.to''s developer surface includes CLI, authentication, documentation, API reference, pricing, engineering blog, support, and 38 more developer resources.'
plans:
- name: sona.to Plans Pricing
  plan_count: 10
  slug: sona-to-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: sona.to Rate Limits
  slug: sona-to-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: sona.to API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 5
  slug: sona-to-rules
scopes:
- name: sona.to Scopes
  scope_count: 2
  slug: sona-to-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.93
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 85.4
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: sona.to Authentication
  slug: sona-to-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: sona.to Domain Security
  slug: sona-to-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: publish-social-post
  slug: sona-to-publish-social-post
  url: https://artifacts.apis.io/sona-to/skills/sona-to-publish-social-post.md
- name: rank-tracking
  slug: sona-to-rank-tracking
  url: https://artifacts.apis.io/sona-to/skills/sona-to-rank-tracking.md
- name: seo-audit-and-fix
  slug: sona-to-seo-audit-and-fix
  url: https://artifacts.apis.io/sona-to/skills/sona-to-seo-audit-and-fix.md
- name: track-ai-visibility
  slug: sona-to-track-ai-visibility
  url: https://artifacts.apis.io/sona-to/skills/sona-to-track-ai-visibility.md
slug: sona-to
tags:
- Company
- Social Media
- Social Media Management
- Scheduling
- SEO
- Rank Tracking
- AI Visibility
- Analytics
- MCP
- Webhook
website: https://sona.to
---
