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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Schedulin Agentic Access
  operation_count: 69
  slug: schedulin-app-agentic-access
  summary_line: 69 operations · 37 acting
api_count: 1
apis:
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Analytics API from Schedulin — 3 operation(s) for analytics.
  name: Schedulin Analytics API
  slug: schedulin-app-analytics-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Client Profiles API from Schedulin — 3 operation(s) for client profiles.
  name: Schedulin Client Profiles API
  slug: schedulin-app-client-profiles-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Ideas API from Schedulin — 2 operation(s) for ideas.
  name: Schedulin Ideas API
  slug: schedulin-app-ideas-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Media API from Schedulin — 9 operation(s) for media.
  name: Schedulin Media API
  slug: schedulin-app-media-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Platforms API from Schedulin — 1 operation(s) for platforms.
  name: Schedulin Platforms API
  slug: schedulin-app-platforms-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Posts API from Schedulin — 9 operation(s) for posts.
  name: Schedulin Posts API
  slug: schedulin-app-posts-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Social Accounts API from Schedulin — 11 operation(s) for social accounts.
  name: Schedulin Social Accounts API
  slug: schedulin-app-social-accounts-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Studio API from Schedulin — 6 operation(s) for studio.
  name: Schedulin Studio API
  slug: schedulin-app-studio-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Tags API from Schedulin — 2 operation(s) for tags.
  name: Schedulin Tags API
  slug: schedulin-app-tags-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Webhooks API from Schedulin — 5 operation(s) for webhooks.
  name: Schedulin Webhooks API
  slug: schedulin-app-webhooks-api
- baseURL: https://api.schedulin.app
  baseurl_source: declared
  description: The Workspace API from Schedulin — 1 operation(s) for workspace.
  name: Schedulin Workspace API
  slug: schedulin-app-workspace-api
artifact_total: 31
asyncapis:
- description: ''
  name: Schedulin App Webhooks
  slug: schedulin-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/schedulin-app/capabilities/schedulin-app-capability-edges.yml
  title: Schedulin Business Capability Map
  type: CapabilityMap
  url: capabilities/schedulin-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/schedulin-app/agentic-access/schedulin-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/schedulin-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/schedulin-app/rate-limits/schedulin-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/schedulin-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/schedulin-app/plans/schedulin-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schedulin-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/schedulin-app/rules/schedulin-app-rules.yml
  title: ''
  type: Spectral
  url: rules/schedulin-app-rules.yml
- group: design
  href: https://artifacts.apis.io/schedulin-app/json-ld/schedulin-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/schedulin-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/schedulin-app/vocabulary/schedulin-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/schedulin-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/schedulin-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/schedulin-app/asyncapi/schedulin-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/schedulin-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/schedulin-app/data-model/schedulin-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/schedulin-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/schedulin-app/cli/schedulin-app-cli.yml
  title: ''
  type: CLI
  url: cli/schedulin-app-cli.yml
- group: design
  href: https://artifacts.apis.io/schedulin-app/conventions/schedulin-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/schedulin-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/schedulin-app/authentication/schedulin-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/schedulin-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/schedulin-app/errors/schedulin-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/schedulin-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/schedulin-app/conformance/schedulin-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schedulin-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/schedulin-app/llms/schedulin-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schedulin-app-llms.txt
- group: other
  href: https://artifacts.apis.io/schedulin-app/a2a/schedulin-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/schedulin-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/schedulin-app/well-known/schedulin-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schedulin-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/schedulin-app/hosts/schedulin-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schedulin-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/schedulin-app/vendors/schedulin-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schedulin-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/schedulin-app/packages/schedulin-app-packages.yml
  title: ''
  type: SDKs
  url: packages/schedulin-app-packages.yml
- group: build
  href: https://artifacts.apis.io/schedulin-app/packages/schedulin-app-packages.yml
  title: ''
  type: Packages
  url: packages/schedulin-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.schedulin.app/terms
- group: operate
  title: ''
  type: Support
  url: https://support.schedulin.app
- group: operate
  title: ''
  type: StatusPage
  url: https://status.schedulin.app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.schedulin.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.schedulin.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.schedulin.app/press
- group: start
  title: ''
  type: Login
  url: https://auth.schedulin.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.schedulin.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.schedulin.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.schedulin.app/guides/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developers.schedulin.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.schedulin.app\
- group: docs
  title: ''
  type: APIReference
  url: https://developers.schedulin.app/reference
- group: auth
  href: https://artifacts.apis.io/schedulin-app/scopes/schedulin-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/schedulin-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/schedulin-app/security/schedulin-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schedulin-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schedulin.app/
created: '2026-11-23'
description: Schedulin is a calm, affordable social media scheduler that lets users post to TikTok, Instagram, LinkedIn, X, YouTube and more from a single dashboard. It offers a 7‑day free trial and plans starting at $5 per month, targeting individuals and small businesses seeking multi‑platform content automation.
image: https://www.schedulin.app/opengraph-image.png
json_schemas:
- name: AiGeneration
  property_count: 15
  slug: schedulin-app-ai-generation
- name: ClientProfile
  property_count: 6
  slug: schedulin-app-client-profile
- name: PostCreate
  property_count: 10
  slug: schedulin-app-post-create
- name: Post
  property_count: 19
  slug: schedulin-app-post
- name: PostWithRelations
  property_count: 24
  slug: schedulin-app-post-with-relations
- name: WebhookEndpoint
  property_count: 12
  slug: schedulin-app-webhook-endpoint
jsonld:
- class_count: 33
  name: Schedulin App Context
  property_count: 85
  slug: schedulin-app-context
layout: provider
modified: '2026-11-23'
name: Schedulin
nav: Providers
network: true
overview: 'Schedulin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Analytics API, Client Profiles API, Ideas API, and 8 more. Tagged areas include Social Media Scheduling, AI Assistant, REST API, and Analytics.


  The Schedulin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Schedulin''s developer surface includes CLI, authentication, support, pricing, changelog, engineering blog, getting-started guide, and 31 more developer resources.'
plans:
- name: Schedulin Plans Pricing
  plan_count: 4
  slug: schedulin-app-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Schedulin Rate Limits
  slug: schedulin-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Schedulin API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 8
  slug: schedulin-app-rules
scopes:
- name: Schedulin Scopes
  scope_count: 15
  slug: schedulin-app-scopes
  summary_line: 15 scopes · authorizationCode
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 17.9
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.61
  coverage:
    artifact_dirs: 31
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.0
    developer_ergonomics: 69.2
    discoverability: 76.8
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Schedulin Authentication
  slug: schedulin-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Schedulin Domain Security
  slug: schedulin-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: schedulin-app-client-profiles-create-and-retrieve
  slug: schedulin-app-client-profiles-create-and-retrieve
  url: https://artifacts.apis.io/schedulin-app/skills/schedulin-app-client-profiles-create-and-retrieve.md
- name: schedulin-app-create-and-list-ideas
  slug: schedulin-app-create-and-list-ideas
  url: https://artifacts.apis.io/schedulin-app/skills/schedulin-app-create-and-list-ideas.md
- name: schedulin-app-create-and-test-webhook
  slug: schedulin-app-create-and-test-webhook
  url: https://artifacts.apis.io/schedulin-app/skills/schedulin-app-create-and-test-webhook.md
- name: schedulin-app-create-ugc-video
  slug: schedulin-app-create-ugc-video
  url: https://artifacts.apis.io/schedulin-app/skills/schedulin-app-create-ugc-video.md
- name: schedulin-app-publish-post
  slug: schedulin-app-publish-post
  url: https://artifacts.apis.io/schedulin-app/skills/schedulin-app-publish-post.md
slug: schedulin-app
tags:
- Social Media Scheduling
- AI Assistant
- REST API
- Analytics
website: https://schedulin.app/
---
