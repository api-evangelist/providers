---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Post Bridge Agentic Access
  operation_count: 21
  slug: post-bridge-com-agentic-access
  summary_line: 21 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.post-bridge.com
  baseurl_source: declared
  description: View analytics data for your posts. Currently supports TikTok.
  name: Post Bridge Analytics API
  slug: post-bridge-com-analytics-api
- baseURL: https://api.post-bridge.com
  baseurl_source: declared
  description: Media are media records (images, videos, etc.) that can be attached to posts. A Media record must be created before uploading the actual asset. Media assets are stored temporarily and are automaticall
  name: Post Bridge Media API
  slug: post-bridge-com-media-api
- baseURL: https://api.post-bridge.com
  baseurl_source: declared
  description: 'Post results represent the outcome of publishing content to various social media platforms. They provide comprehensive information including: - Publication status (success/failure) - Any errors or iss'
  name: Post Bridge Post Results API
  slug: post-bridge-com-post-results-api
- baseURL: https://api.post-bridge.com
  baseurl_source: declared
  description: Posts represent content that can be published across multiple social media platforms. Each post can have platform-specific content variations, allowing customization for different platforms and accoun
  name: Post Bridge Posts API
  slug: post-bridge-com-posts-api
- baseURL: https://api.post-bridge.com
  baseurl_source: declared
  description: Social accounts represent platform-specific accounts (e.g. Twitter, LinkedIn, Facebook, Google Business) that are used for publishing posts. Each social account has a unique `id` that can be reference
  name: Post Bridge Social Accounts API
  slug: post-bridge-com-social-accounts-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/post-bridge-com/capabilities/post-bridge-com-capability-edges.yml
  title: Post Bridge Business Capability Map
  type: CapabilityMap
  url: capabilities/post-bridge-com-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.post-bridge.com/tos
- group: start
  title: ''
  type: GettingStarted
  url: https://www.post-bridge.com/mcp/docs
- group: agent
  href: https://artifacts.apis.io/post-bridge-com/agentic-access/post-bridge-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/post-bridge-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/post-bridge-com/plans/post-bridge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/post-bridge-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/post-bridge-com/rules/post-bridge-com-rules.yml
  title: ''
  type: Spectral
  url: rules/post-bridge-com-rules.yml
- group: design
  href: https://artifacts.apis.io/post-bridge-com/json-ld/post-bridge-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/post-bridge-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/post-bridge-com/vocabulary/post-bridge-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/post-bridge-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/post-bridge-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/post-bridge-com/data-model/post-bridge-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/post-bridge-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/post-bridge-com/conventions/post-bridge-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/post-bridge-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/post-bridge-com/authentication/post-bridge-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/post-bridge-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/post-bridge-com/errors/post-bridge-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/post-bridge-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/post-bridge-com/conformance/post-bridge-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/post-bridge-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/post-bridge-com/llms/post-bridge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/post-bridge-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/post-bridge-com/well-known/post-bridge-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/post-bridge-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/post-bridge-com/hosts/post-bridge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/post-bridge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/post-bridge-com/vendors/post-bridge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/post-bridge-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/post-bridge-com/packages/post-bridge-com-packages.yml
  title: ''
  type: SDKs
  url: packages/post-bridge-com-packages.yml
- group: build
  href: https://artifacts.apis.io/post-bridge-com/packages/post-bridge-com-packages.yml
  title: ''
  type: Packages
  url: packages/post-bridge-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.post-bridge.com/signin
- group: auth
  href: https://artifacts.apis.io/post-bridge-com/scopes/post-bridge-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/post-bridge-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/post-bridge-com/security/post-bridge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/post-bridge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.post-bridge.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.post-bridge.com/reference
- group: operate
  title: ''
  type: Support
  url: https://support.post-bridge.com
- group: company
  title: ''
  type: Blog
  url: https://www.post-bridge.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.post-bridge.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.post-bridge.com/privacy-policy
created: '2026-11-21'
description: Post Bridge is a social media scheduling platform that lets users create a post once and publish it across multiple social networks—including Twitter/X, Instagram, LinkedIn, Facebook, TikTok, YouTube, Bluesky, Threads, Pinterest, and Google Business—in about 30 seconds. It offers unlimited posts for paid plans, supports up to 15 connected accounts on the Marketer plan and unlimited on higher tiers, and provides AI agents for content generation. The service emphasizes founder‑direct support, transparent pricing, and does not store users’ social media passwords, using official platform authentication instead.
image: https://www.post-bridge.com/opengraph-image.png?2523e67e0e14f1f8
json_schemas:
- name: AnalyticsDto
  property_count: 15
  slug: post-bridge-com-analytics-dto
- name: CreatePostDto
  property_count: 10
  slug: post-bridge-com-create-post-dto
- name: PostDto
  property_count: 13
  slug: post-bridge-com-post-dto
- name: PostResultDto
  property_count: 6
  slug: post-bridge-com-post-result-dto
- name: SocialAccountDto
  property_count: 11
  slug: post-bridge-com-social-account-dto
- name: UpdatePostDto
  property_count: 9
  slug: post-bridge-com-update-post-dto
jsonld:
- class_count: 30
  name: Post Bridge Com Context
  property_count: 113
  slug: post-bridge-com-context
layout: provider
modified: '2026-11-21'
name: Post Bridge
nav: Providers
network: true
overview: 'Post Bridge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analytics API, Media API, Post Results API, and 2 more. Tagged areas include Social Media, Scheduling, Marketing, Artificial Intelligence, and Automation.


  The Post Bridge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Post Bridge''s developer surface includes getting-started guide, authentication, API reference, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Post Bridge Plans Pricing
  plan_count: 2
  slug: post-bridge-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Post Bridge API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: post-bridge-com-rules
scopes:
- name: Post Bridge Scopes
  scope_count: 6
  slug: post-bridge-com-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.1
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Post Bridge Authentication
  slug: post-bridge-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Post Bridge Domain Security
  slug: post-bridge-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: post-bridge-com-crud-posts
  slug: post-bridge-com-crud-posts
  url: https://artifacts.apis.io/post-bridge-com/skills/post-bridge-com-crud-posts.md
- name: post-bridge-com-media-upload-and-retrieve
  slug: post-bridge-com-media-upload-and-retrieve
  url: https://artifacts.apis.io/post-bridge-com/skills/post-bridge-com-media-upload-and-retrieve.md
- name: post-bridge-com-sync-and-retrieve-analytics
  slug: post-bridge-com-sync-and-retrieve-analytics
  url: https://artifacts.apis.io/post-bridge-com/skills/post-bridge-com-sync-and-retrieve-analytics.md
slug: post-bridge-com
tags:
- Social Media
- Scheduling
- Marketing
- Artificial Intelligence
- Automation
website: https://www.post-bridge.com/
---
