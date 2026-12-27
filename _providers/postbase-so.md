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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Berkway Group Limited Agentic Access
  operation_count: 16
  slug: postbase-so-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://www.postbase.so/api/v1
  baseurl_source: declared
  description: The Account API from Berkway Group Limited — 1 operation(s) for account.
  name: Berkway Group Limited Account API
  slug: postbase-so-account-api
- baseURL: https://www.postbase.so/api/v1
  baseurl_source: declared
  description: The Analytics API from Berkway Group Limited — 1 operation(s) for analytics.
  name: Berkway Group Limited Analytics API
  slug: postbase-so-analytics-api
- baseURL: https://www.postbase.so/api/v1
  baseurl_source: declared
  description: The Channels API from Berkway Group Limited — 1 operation(s) for channels.
  name: Berkway Group Limited Channels API
  slug: postbase-so-channels-api
- baseURL: https://www.postbase.so/api/v1
  baseurl_source: declared
  description: The Media API from Berkway Group Limited — 1 operation(s) for media.
  name: Berkway Group Limited Media API
  slug: postbase-so-media-api
- baseURL: https://www.postbase.so/api/v1
  baseurl_source: declared
  description: The Posts API from Berkway Group Limited — 4 operation(s) for posts.
  name: Berkway Group Limited Posts API
  slug: postbase-so-posts-api
- baseURL: https://www.postbase.so/api/v1
  baseurl_source: declared
  description: The Webhooks API from Berkway Group Limited — 3 operation(s) for webhooks.
  name: Berkway Group Limited Webhooks API
  slug: postbase-so-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Postbase So Webhooks
  slug: postbase-so-webhooks
common:
- group: other
  href: https://artifacts.apis.io/postbase-so/capabilities/postbase-so-capability-edges.yml
  title: Berkway Group Limited Business Capability Map
  type: CapabilityMap
  url: capabilities/postbase-so-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postbase-so/agentic-access/postbase-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postbase-so-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postbase-so/plans/postbase-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postbase-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postbase-so/rules/postbase-so-rules.yml
  title: ''
  type: Spectral
  url: rules/postbase-so-rules.yml
- group: design
  href: https://artifacts.apis.io/postbase-so/json-ld/postbase-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postbase-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/postbase-so/vocabulary/postbase-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postbase-so-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postbase-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postbase-so/asyncapi/postbase-so-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postbase-so-webhooks.yml
- group: design
  href: https://artifacts.apis.io/postbase-so/data-model/postbase-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postbase-so-data-model.yml
- group: build
  href: https://artifacts.apis.io/postbase-so/cli/postbase-so-cli.yml
  title: ''
  type: CLI
  url: cli/postbase-so-cli.yml
- group: operate
  href: https://artifacts.apis.io/postbase-so/changelog/postbase-so-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postbase-so-changelog.yml
- group: design
  href: https://artifacts.apis.io/postbase-so/conventions/postbase-so-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postbase-so-conventions.yml
- group: design
  href: https://artifacts.apis.io/postbase-so/conventions/postbase-so-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postbase-so-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postbase-so/authentication/postbase-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postbase-so-authentication.yml
- group: design
  href: https://artifacts.apis.io/postbase-so/errors/postbase-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postbase-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postbase-so/conformance/postbase-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postbase-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postbase-so/llms/postbase-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postbase-so-llms.txt
- group: other
  href: https://artifacts.apis.io/postbase-so/a2a/postbase-so-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/postbase-so-a2a.yml
- group: agent
  href: https://artifacts.apis.io/postbase-so/well-known/postbase-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postbase-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/postbase-so/hosts/postbase-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postbase-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/postbase-so/vendors/postbase-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postbase-so-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.postbase.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.postbase.so/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.postbase.so/pricing
- group: start
  title: ''
  type: Login
  url: https://www.postbase.so/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postbasehq
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.postbase.so/general/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.postbase.so/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.postbase.so/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.postbase.so/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.postbase.so\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.postbase.so/general/introduction
- group: auth
  href: https://artifacts.apis.io/postbase-so/security/postbase-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postbase-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postbase.so/
created: '2026-11-21'
description: Postbase (postbase.so) is an open‑source social media scheduling platform that provides a hosted MCP server and REST API for AI agents to post content to X, LinkedIn, Bluesky, Mastodon, YouTube and other networks. It is operated by Berkway Group Limited and is not related to the PostBase mailing and franking systems.
image: https://www.postbase.so/opengraph-image
json_schemas:
- name: AnalyticsPost
  property_count: 5
  slug: postbase-so-analytics-post
- name: CreatedPost
  property_count: 7
  slug: postbase-so-created-post
- name: Delivery
  property_count: 10
  slug: postbase-so-delivery
- name: Post
  property_count: 10
  slug: postbase-so-post
- name: PostSummary
  property_count: 5
  slug: postbase-so-post-summary
- name: Webhook
  property_count: 7
  slug: postbase-so-webhook
jsonld:
- class_count: 12
  name: Postbase So Context
  property_count: 44
  slug: postbase-so-context
layout: provider
modified: '2026-11-21'
name: Berkway Group Limited
nav: Providers
network: true
overview: 'Berkway Group Limited publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Analytics API, Channels API, and 3 more. Tagged areas include Social Media, Scheduler, AI Agents, and Open Source.


  The Berkway Group Limited catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Berkway Group Limited''s developer surface includes CLI, changelog, authentication, pricing, getting-started guide, engineering blog, documentation, and 27 more developer resources.'
plans:
- name: Berkway Group Limited Plans Pricing
  plan_count: 4
  slug: postbase-so-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Berkway Group Limited API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: postbase-so-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.45
  coverage:
    artifact_dirs: 30
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Berkway Group Limited Authentication
  slug: postbase-so-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Berkway Group Limited Domain Security
  slug: postbase-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: postbase-so-create-and-manage-post
  slug: postbase-so-create-and-manage-post
  url: https://artifacts.apis.io/postbase-so/skills/postbase-so-create-and-manage-post.md
- name: postbase-so-manage-webhooks
  slug: postbase-so-manage-webhooks
  url: https://artifacts.apis.io/postbase-so/skills/postbase-so-manage-webhooks.md
- name: postbase-so-media-add-and-list
  slug: postbase-so-media-add-and-list
  url: https://artifacts.apis.io/postbase-so/skills/postbase-so-media-add-and-list.md
slug: postbase-so
tags:
- Social Media
- Scheduler
- AI Agents
- Open Source
website: https://postbase.so/
---
