---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.otobiz.ai
  baseurl_source: declared
  description: The Otobiz REST API sends and reads messages, publishes posts, runs automations, records customer events and manages webhooks for a brand, authenticated with a Bearer API key. This contract was genera
  name: Otobiz API
  slug: otobiz-ai-api
- description: The hosted Otobiz MCP server lets an AI app post, answer messages and comments, set up automations and read analytics as the signed-in person, over streamable HTTP with OAuth 2.1 sign-in.
  name: Otobiz MCP Server
  slug: otobiz-ai-mcp
artifact_total: 25
asyncapis:
- description: ''
  name: Otobiz Ai Webhooks
  slug: otobiz-ai-webhooks
common:
- group: start
  href: https://artifacts.apis.io/otobiz-ai/sandbox/otobiz-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/otobiz-ai-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/otobiz-ai/finops/otobiz-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/otobiz-ai-finops.yml
- group: agent
  href: https://artifacts.apis.io/otobiz-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/scopes/otobiz-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/otobiz-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/lifecycle/otobiz-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/otobiz-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/errors/otobiz-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/otobiz-ai-problem-types.yml
- group: build
  href: https://artifacts.apis.io/otobiz-ai/integrations/otobiz-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/otobiz-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/otobiz-ai/rate-limits/otobiz-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/otobiz-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/otobiz-ai/plans/otobiz-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/otobiz-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/rules/otobiz-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/otobiz-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/json-ld/otobiz-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/otobiz-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/otobiz-ai/vocabulary/otobiz-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/otobiz-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/asyncapi/otobiz-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/otobiz-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/data-model/otobiz-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/otobiz-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/conventions/otobiz-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/otobiz-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/conventions/otobiz-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/otobiz-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/security/otobiz-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/otobiz-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/authentication/otobiz-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/otobiz-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/conformance/otobiz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/otobiz-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/otobiz-ai/llms/otobiz-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otobiz-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/well-known/otobiz-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/otobiz-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/well-known/otobiz-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/otobiz-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/otobiz-ai/well-known/otobiz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/otobiz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/otobiz-ai/hosts/otobiz-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/otobiz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/otobiz-ai/vendors/otobiz-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/otobiz-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://otobiz.ai/docs/developers/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otobiz.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://otobiz.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://otobiz.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://otobiz.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://otobiz.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://otobiz.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://otobiz.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/security/otobiz-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/otobiz-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/security/otobiz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otobiz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otobiz.ai
- group: docs
  title: ''
  type: Documentation
  url: https://otobiz.ai/docs
- group: start
  title: ''
  type: SignUp
  url: https://app.otobiz.ai/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Otobiz
- group: build
  title: ''
  type: Integrations
  url: https://otobiz.ai/connections
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://otobiz.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://otobiz.ai/data-deletion
- group: operate
  title: ''
  type: IncidentNotification
  url: https://otobiz.ai/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.otobiz.ai/mcp
  - status: 200
    url: https://otobiz.ai
  reason: partner-login
  state: gated
created: '2026-12-15'
description: Otobiz (otobiz.ai) is an agentic social media automation platform for creators, businesses and agencies. It connects Instagram, Messenger, TikTok, Threads, Bluesky, Pinterest, Discord, Slack, LINE, WeChat, email, Google Business Profile and other channels, automating direct messages, scheduling posts, and bringing messages, comments and reviews into one inbox, with contacts, automations and analytics alongside. AI apps such as Claude and ChatGPT use it through a hosted MCP server with OAuth sign-in, and code uses a REST API with signed webhooks. There are no plans or tiers; each connected account costs from US$10 per 30 days from a prepaid balance, after a one-time trial of one channel free for 7 days. Co-founded by Shraddha Agarwal.
finops:
- has_sources: true
  method: derived
  name: Otobiz Finops
  primary_unit: connection
  service_category: ''
  slug: otobiz-ai-finops
  template: false
image: https://otobiz.ai/og/en/home
json_schemas:
- name: GetV1AutomationsCatalogResponse
  property_count: 3
  slug: otobiz-ai-get-v1-automations-catalog-response
- name: PostV1AutomationsTemplatesStoryReplyDmInstallRequest
  property_count: 4
  slug: otobiz-ai-post-v1-automations-templates-story-reply-dm-install-request
- name: PostV1AutomationsValidationsRequest
  property_count: 3
  slug: otobiz-ai-post-v1-automations-validations-request
- name: PostV1PostsRequest
  property_count: 3
  slug: otobiz-ai-post-v1-posts-request
jsonld:
- class_count: 20
  name: Otobiz Ai Context
  property_count: 33
  slug: otobiz-ai-context
layout: provider
mcp_servers:
- description: Hosted MCP server for posts, inbox, automations, contacts, analytics and connections.
  name: Otobiz MCP Server
  slug: ai-otobiz-otobiz
modified: '2026-12-24'
name: Otobiz
nav: Providers
network: true
overview: 'Otobiz is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media Automation, Unified Inbox, Creator Tools, Business Messaging, and AI Agents.


  The Otobiz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Otobiz''s developer surface includes sandbox, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 36 more developer resources.'
plans:
- name: Otobiz Plans Pricing
  plan_count: 7
  slug: otobiz-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 15
  name: Otobiz Rate Limits
  slug: otobiz-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Otobiz API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: otobiz-ai-rules
scopes:
- name: Otobiz Scopes
  scope_count: 17
  slug: otobiz-ai-scopes
  summary_line: 17 scopes
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.76
      facet: regulatory
      mean: 15.1
      score: 53.5
      weight: 0.15
    base: 53.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.78
  coverage:
    artifact_dirs: 31
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.9
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    conformance: derived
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
    score: 53.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Otobiz Authentication
  slug: otobiz-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Otobiz Domain Security
  slug: otobiz-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Otobiz Vulnerability Disclosure
  slug: otobiz-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 8
skills:
- name: otobiz-analytics
  slug: otobiz-analytics
  url: https://artifacts.apis.io/otobiz-ai/skills/otobiz-analytics.md
- name: otobiz-automations
  slug: otobiz-automations
  url: https://artifacts.apis.io/otobiz-ai/skills/otobiz-automations.md
- name: otobiz-cli
  slug: otobiz-cli
  url: https://artifacts.apis.io/otobiz-ai/skills/otobiz-cli.md
- name: otobiz-comment-to-dm
  slug: otobiz-comment-to-dm
  url: https://artifacts.apis.io/otobiz-ai/skills/otobiz-comment-to-dm.md
- name: otobiz-connect
  slug: otobiz-connect
  url: https://artifacts.apis.io/otobiz-ai/skills/otobiz-connect.md
- name: otobiz-inbox
  slug: otobiz-inbox
  url: https://artifacts.apis.io/otobiz-ai/skills/otobiz-inbox.md
- name: otobiz-posts
  slug: otobiz-posts
  url: https://artifacts.apis.io/otobiz-ai/skills/otobiz-posts.md
- name: otobiz
  slug: otobiz
  url: https://artifacts.apis.io/otobiz-ai/skills/otobiz.md
slug: otobiz-ai
tags:
- Social Media Automation
- Unified Inbox
- Creator Tools
- Business Messaging
- AI Agents
- Scheduler
- MCP
- Instagram
- Automation
- Webhook
website: https://otobiz.ai
---
