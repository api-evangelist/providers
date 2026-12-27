---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: octopost-ink Agentic Access
  operation_count: 11
  slug: octopost-ink-agentic-access
  summary_line: 11 operations · 7 acting
api_count: 1
apis:
- baseURL: https://octopost.ink
  baseurl_source: declared
  description: The Accounts API from octopost-ink — 1 operation(s) for accounts.
  name: octopost-ink Accounts API
  phrasing_intents:
  - id: getApiAccounts
    intent: List connected social accounts
    question: Which social media accounts are connected to my Octopost account?
  phrasing_ops: 1
  slug: octopost-ink-accounts-api
- baseURL: https://octopost.ink
  baseurl_source: declared
  description: The Posts API from octopost-ink — 5 operation(s) for posts.
  name: octopost-ink Posts API
  phrasing_intents:
  - id: getApiPosts
    intent: List my social posts
    question: Which posts have I queued or scheduled in Octopost?
  - id: postApiPosts
    intent: Create a social post
    question: How do I publish a post right away instead of scheduling it?
  - id: getApiPostsById
    intent: Get a social post
    question: What content and status does one of my posts have?
  - id: putApiPostsById
    intent: Update a draft or scheduled post
    question: Can I change the text of a scheduled post before it goes out?
  - id: deleteApiPostsById
    intent: Delete a social post
    question: Can I delete a post I scheduled by mistake?
  - id: postApiPostsByIdPublish
    intent: Publish a draft post now
    question: How do I publish a draft post immediately instead of scheduling it?
  - id: postApiPostsByIdApprove
    intent: Approve a post waiting for approval
    question: How do I approve a post that is waiting in the queue?
  - id: postApiPostsByIdRetry
    intent: Retry failed post networks
    question: What do I do when some networks failed to publish a post?
  phrasing_ops: 8
  slug: octopost-ink-posts-api
- baseURL: https://octopost.ink
  baseurl_source: declared
  description: The Queue Settings API from octopost-ink — 1 operation(s) for queue settings.
  name: octopost-ink Queue Settings API
  phrasing_intents:
  - id: getApiQueueSettings
    intent: Get the auto-post queue settings
    question: What hours and timezone are set for auto-posting to the queue?
  - id: putApiQueueSettings
    intent: Update the auto-post queue settings
    question: How do I change the hours the auto-post queue runs?
  phrasing_ops: 2
  slug: octopost-ink-queue-settings-api
artifact_total: 16
asyncapis:
- description: ''
  name: Octopost Ink Webhooks
  slug: octopost-ink-webhooks
common:
- group: other
  href: https://artifacts.apis.io/octopost-ink/capabilities/octopost-ink-capability-edges.yml
  title: octopost-ink Business Capability Map
  type: CapabilityMap
  url: capabilities/octopost-ink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/octopost-ink/agentic-access/octopost-ink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/octopost-ink-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/octopost-ink/plans/octopost-ink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octopost-ink-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/octopost-ink/rules/octopost-ink-rules.yml
  title: ''
  type: Spectral
  url: rules/octopost-ink-rules.yml
- group: design
  href: https://artifacts.apis.io/octopost-ink/json-ld/octopost-ink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/octopost-ink-context.jsonld
- group: design
  href: https://artifacts.apis.io/octopost-ink/vocabulary/octopost-ink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/octopost-ink-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/octopost-ink/asyncapi/octopost-ink-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/octopost-ink-webhooks.yml
- group: design
  href: https://artifacts.apis.io/octopost-ink/data-model/octopost-ink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octopost-ink-data-model.yml
- group: operate
  href: https://artifacts.apis.io/octopost-ink/changelog/octopost-ink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/octopost-ink-changelog.yml
- group: auth
  href: https://artifacts.apis.io/octopost-ink/authentication/octopost-ink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octopost-ink-authentication.yml
- group: design
  href: https://artifacts.apis.io/octopost-ink/errors/octopost-ink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/octopost-ink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/octopost-ink/conformance/octopost-ink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octopost-ink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/octopost-ink/llms/octopost-ink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octopost-ink-llms.txt
- group: agent
  href: https://artifacts.apis.io/octopost-ink/well-known/octopost-ink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octopost-ink-well-known.yml
- group: other
  href: https://artifacts.apis.io/octopost-ink/hosts/octopost-ink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octopost-ink-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octopost.ink/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://octopost.ink/roadmap
- group: auth
  href: https://artifacts.apis.io/octopost-ink/security/octopost-ink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octopost-ink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octopost.ink/
- group: docs
  title: ''
  type: Documentation
  url: https://octopost.ink/docs
- group: docs
  title: ''
  type: APIReference
  url: https://octopost.ink/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://octopost.ink/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://octopost.ink/pricing
- group: company
  title: ''
  type: Blog
  url: https://octopost.ink/blog
- group: operate
  title: ''
  type: Support
  url: https://octopost.ink/contact
- group: commercial
  href: https://artifacts.apis.io/octopost-ink/terms/octopost-ink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/octopost-ink-terms-of-service.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://octopost.ink/openapi.json
  - status: 401
    url: https://octopost.ink/mcp
  - status: 200
    url: https://octopost.ink/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Octopost Ink is a technology company specializing in automated social media posting solutions for businesses. Their platform enables users to schedule, manage, and analyze multi‑channel content distribution, integrating with major networks such as Instagram, Twitter, and LinkedIn. Octopost Ink provides robust APIs for developers to embed posting capabilities into custom applications, offering features like media asset handling, analytics dashboards, and compliance tools. The company focuses on scalability, security, and ease of integration for marketing teams and SaaS providers.
finops:
- has_sources: true
  method: derived
  name: octopost-ink Finops
  primary_unit: seat
  service_category: ''
  slug: octopost-ink-finops
  template: false
image: https://octopost.ink/opengraph-image?da33169deca2abd2
json_schemas:
- name: Account
  property_count: 4
  slug: octopost-ink-account
- name: CreatePost
  property_count: 8
  slug: octopost-ink-create-post
- name: Post
  property_count: 8
  slug: octopost-ink-post
- name: PublishResult
  property_count: 4
  slug: octopost-ink-publish-result
- name: QueueSettings
  property_count: 5
  slug: octopost-ink-queue-settings
jsonld:
- class_count: 7
  name: Octopost Ink Context
  property_count: 24
  slug: octopost-ink-context
layout: provider
modified: '2026-10-30'
name: octopost-ink
nav: Providers
network: true
overview: 'octopost-ink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Accounts API, Posts API, and Queue Settings API. Tagged areas include Company, Social Media, Automation, and Marketing.


  The octopost-ink catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  octopost-ink''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: octopost-ink Plans Pricing
  plan_count: 3
  slug: octopost-ink-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: octopost-ink API Rules
  rule_count: 14
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 0
  slug: octopost-ink-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.18
  coverage:
    artifact_dirs: 32
    catalog_earned: 72.0
    catalog_earned_first_party: 12.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 19.7
    contract_quality: 74.4
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/octopost-ink/octopost-ink-2026-11-03T140427.png
security:
- kind: authentication
  name: octopost-ink Authentication
  slug: octopost-ink-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: octopost-ink Domain Security
  slug: octopost-ink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: octopost-ink
tags:
- Company
- Social Media
- Automation
- Marketing
website: https://octopost.ink/
---
