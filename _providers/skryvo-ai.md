---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Skryvo Agentic Access
  operation_count: 48
  slug: skryvo-ai-agentic-access
  summary_line: 48 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.skryvo.ai
  baseurl_source: declared
  description: Write, design, approve, schedule and publish social posts and blog articles for a person's brands, plan the calendar, answer the inbox, read results and receive signed webhooks. The same account, plan
  name: Skryvo API
  slug: skryvo-api
- description: Who the key belongs to and what the plan still allows.
  name: Skryvo Account API
  slug: skryvo-ai-account-api
- description: Plan, write, check, improve and publish blog articles.
  name: Skryvo Articles API
  slug: skryvo-ai-articles-api
- description: Brands, their design and the look new pictures wear.
  name: Skryvo Brands API
  slug: skryvo-ai-brands-api
- description: Plan a week or a month of posts.
  name: Skryvo Calendar API
  slug: skryvo-ai-calendar-api
- description: Connected accounts and every channel Skryvo offers.
  name: Skryvo Channels API
  slug: skryvo-ai-channels-api
- description: Write, design, schedule, change and review social posts.
  name: Skryvo Posts API
  slug: skryvo-ai-posts-api
- description: How published posts and articles did.
  name: Skryvo Results API
  slug: skryvo-ai-results-api
- description: Upload the person's own videos to post.
  name: Skryvo Videos API
  slug: skryvo-ai-videos-api
- description: Signed event deliveries to your own HTTPS endpoint.
  name: Skryvo Webhooks API
  slug: skryvo-ai-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Skryvo Ai Webhooks
  slug: skryvo-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/skryvo-ai/agentic-access/skryvo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skryvo-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skryvo-ai/rate-limits/skryvo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skryvo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skryvo-ai/plans/skryvo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skryvo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skryvo-ai/rules/skryvo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/skryvo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/skryvo-ai/json-ld/skryvo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skryvo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/skryvo-ai/vocabulary/skryvo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skryvo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skryvo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skryvo-ai/asyncapi/skryvo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/skryvo-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/skryvo-ai/data-model/skryvo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skryvo-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/skryvo-ai/cli/skryvo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/skryvo-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/skryvo-ai/changelog/skryvo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skryvo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/skryvo-ai/conventions/skryvo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skryvo-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/skryvo-ai/lifecycle/skryvo-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skryvo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skryvo-ai/lifecycle/skryvo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skryvo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skryvo-ai/errors/skryvo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skryvo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skryvo-ai/conformance/skryvo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skryvo-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/skryvo-ai/overlays/skryvo-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skryvo-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skryvo-ai/llms/skryvo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skryvo-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/skryvo-ai/mcp/skryvo-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/skryvo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skryvo-ai/mcp/skryvo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skryvo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skryvo-ai/well-known/skryvo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skryvo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/skryvo-ai/hosts/skryvo-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skryvo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/skryvo-ai/integrations/skryvo-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/skryvo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skryvo-ai/vendors/skryvo-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skryvo-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/skryvo-ai/packages/skryvo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/skryvo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/skryvo-ai/packages/skryvo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/skryvo-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/skryvo-ai/scopes/skryvo-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skryvo-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/skryvo-ai/authentication/skryvo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skryvo-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://skryvo.ai/
- group: auth
  href: https://artifacts.apis.io/skryvo-ai/security/skryvo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skryvo-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://skryvo.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://skryvo.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://skryvo.ai/docs/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://skryvo.ai/docs/start/
- group: operate
  title: ''
  type: Support
  url: https://skryvo.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://skryvo.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://skryvo.ai/changelog/
- group: operate
  title: ''
  type: Roadmap
  url: https://skryvo.ai/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://skryvo.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.skryvo.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skryvo.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skryvo.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Skryvo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skryvo-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/SkryvoAi
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@SkryvoAi
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://skryvo.ai/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://skryvo.ai/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://skryvo.ai/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://skryvo.ai/privacy/
created: '2026-11-30'
description: Skryvo (Skryvo AI) is an AI content platform from Flutter Studio LLC (Sheridan, Wyoming, USA) that writes social posts and researched, fact-checked blog articles in a brand's own voice, designs their pictures, and schedules and publishes them to social, blog and community channels such as LinkedIn, Instagram, TikTok, X, WordPress and Discord. It offers a developer API with a published OpenAPI description, signed webhooks and a hosted MCP server, so AI agents like Claude, ChatGPT and Cursor can plan, draft and schedule content that waits for a person's approval.
image: https://skryvo.ai/assets/images/og-image.png?v=5
json_schemas:
- name: ArticlePlan
  property_count: 21
  slug: skryvo-ai-article-plan
- name: Job
  property_count: 8
  slug: skryvo-ai-job
- name: PlanArticleRequest
  property_count: 14
  slug: skryvo-ai-plan-article-request
- name: Post
  property_count: 16
  slug: skryvo-ai-post
- name: SchedulePostRequest
  property_count: 11
  slug: skryvo-ai-schedule-post-request
- name: WriteArticleRequest
  property_count: 12
  slug: skryvo-ai-write-article-request
- name: WritePostRequest
  property_count: 13
  slug: skryvo-ai-write-post-request
jsonld:
- class_count: 120
  name: Skryvo Ai Context
  property_count: 316
  slug: skryvo-ai-context
layout: provider
mcp_servers:
- description: Skryvo's hosted MCP server (streamable HTTP). Nothing an agent places is published without a person's yes, held by Skryvo's server on the post's exact words, pictures, accounts and time, unless the pe
  name: Skryvo MCP Server
  slug: skryvo-mcp-server
modified: '2026-12-25'
name: Skryvo
nav: Providers
network: true
overview: 'Skryvo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs. Tagged areas include Company, Artificial Intelligence, Content Creation, Social Media, and Publishing.


  The Skryvo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Skryvo''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 43 more developer resources.'
plans:
- name: Skryvo Plans Pricing
  plan_count: 4
  slug: skryvo-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Skryvo Rate Limits
  slug: skryvo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: Skryvo API Rules
  rule_count: 77
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 8
  slug: skryvo-ai-rules
scopes:
- name: Skryvo Scopes
  scope_count: 1
  slug: skryvo-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 72.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 15.1
      score: 40.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.36
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.3
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 86.6
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 66.7
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Skryvo Authentication
  slug: skryvo-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Skryvo Domain Security
  slug: skryvo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: skryvo-api
  slug: skryvo-api
- name: social-publishing
  slug: social-publishing
slug: skryvo-ai
tags:
- Company
- Artificial Intelligence
- Content Creation
- Social Media
- Publishing
- Marketing
- MCP
- AI Agents
website: https://skryvo.ai/
---
