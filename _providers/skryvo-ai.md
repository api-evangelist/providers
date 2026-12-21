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
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Skryvo Agentic Access
  operation_count: 41
  slug: skryvo-ai-agentic-access
  summary_line: 41 operations · 25 acting
api_count: 10
apis:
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
- description: Emails, product listings and ad copy.
  name: Skryvo Writing API
  slug: skryvo-ai-writing-api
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
  type: ToolCrosswalk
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
  type: Hosts
  url: hosts/skryvo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/skryvo-ai/integrations/skryvo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skryvo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skryvo-ai/vendors/skryvo-ai-vendors.yml
  title: ''
  type: Vendors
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
created: '2026-11-30'
description: Skryvo (Skryvo AI) is an AI content creation platform from Flutter Studio LLC (Sheridan, Wyoming, USA) that writes researched articles, social posts, emails, ads and images in a brand's own voice and schedules and publishes them to social, blog and community channels such as LinkedIn, Instagram, TikTok, X, WordPress and Discord. It offers a developer API and an MCP server so AI agents like Claude, ChatGPT and Cursor can plan, preview and publish content with human approval.
image: https://skryvo.ai/assets/images/og-image.png?v=3
json_schemas:
- name: ArticlePlan
  property_count: 21
  slug: skryvo-ai-article-plan
- name: PlanArticleRequest
  property_count: 14
  slug: skryvo-ai-plan-article-request
- name: Post
  property_count: 16
  slug: skryvo-ai-post
- name: SchedulePostRequest
  property_count: 10
  slug: skryvo-ai-schedule-post-request
- name: WriteArticleRequest
  property_count: 12
  slug: skryvo-ai-write-article-request
- name: WritePostRequest
  property_count: 12
  slug: skryvo-ai-write-post-request
jsonld:
- class_count: 120
  name: Skryvo Ai Context
  property_count: 316
  slug: skryvo-ai-context
layout: provider
mcp_servers:
- description: 'Skryvo''s hosted MCP server (streamable HTTP). Write tools return drafts; the agent is told to show each draft and get the person''s go-ahead before schedule_post or publish_article. Listed in Claude''s '
  name: Skryvo MCP Server
  slug: skryvo-mcp-server
modified: '2026-11-30'
name: Skryvo
nav: Providers
network: true
overview: 'Skryvo is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Account API, Articles API, Brands API, and 7 more. Tagged areas include Company, Artificial Intelligence, Content Creation, Social Media, and Publishing.


  The Skryvo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Skryvo''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 39 more developer resources.'
plans:
- name: Skryvo Plans Pricing
  plan_count: 3
  slug: skryvo-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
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
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 64.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.07
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 65.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 73.8
    discoverability: 80.0
    operational_transparency: 66.7
  previous_composite: 1.1
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skryvo Authentication
  slug: skryvo-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Skryvo Domain Security
  slug: skryvo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: plan-content-calendar
  slug: skryvo-ai-plan-content-calendar
- name: schedule-social-post
  slug: skryvo-ai-schedule-social-post
- name: write-and-publish-article
  slug: skryvo-ai-write-and-publish-article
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
