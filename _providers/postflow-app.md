---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for managing posts and social media content.
  name: PostFlow API
  slug: postflow-api
- baseURL: https://media.postflow.app
  baseurl_source: declared
  description: 'PostFlow API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PostFlow API
  slug: postflow-app-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/postflow-app/rate-limits/postflow-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postflow-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postflow-app/plans/postflow-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postflow-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postflow-app/rules/postflow-app-rules.yml
  title: ''
  type: Spectral
  url: rules/postflow-app-rules.yml
- group: design
  href: https://artifacts.apis.io/postflow-app/json-ld/postflow-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postflow-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/postflow-app/vocabulary/postflow-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postflow-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postflow-app/data-model/postflow-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postflow-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/postflow-app/conformance/postflow-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postflow-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postflow-app/well-known/postflow-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postflow-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/postflow-app/hosts/postflow-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postflow-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/postflow-app/vendors/postflow-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postflow-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postflow.app/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://postflow.app/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postflow.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://postflow.app/pricing
- group: start
  title: ''
  type: Login
  url: https://new.postflow.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://postflow.app/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://postflow.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://postflow.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://postflow.app/docs/api-reference/posts/get-post
- group: auth
  href: https://artifacts.apis.io/postflow-app/security/postflow-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postflow-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postflow.app/
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite API documentation being publicly available.
  evidence:
  - status: 404
    url: https://api.postflow.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PostFlow is a SaaS platform that lets teams schedule, manage, and publish social media content across multiple channels. It offers collaborative planning, content calendars, approval workflows, analytics, and integrations with Instagram, Facebook, LinkedIn, TikTok, YouTube, and emerging platforms like Threads and Bluesky. Users can run free trials, access a help center, and leverage API access for automation.
image: https://postflow.app/og/default@2x-min.png
json_schemas:
- name: GetApiV1UploadResponse
  property_count: 33
  slug: postflow-app-get-api-v1-upload-response
- name: GetApiV1UploadUrlSyncResponse
  property_count: 33
  slug: postflow-app-get-api-v1-upload-url-sync-response
- name: GetPostsPostResponse
  property_count: 95
  slug: postflow-app-get-posts-post-response
- name: PostApiV1UploadUrlSyncResponse
  property_count: 33
  slug: postflow-app-post-api-v1-upload-url-sync-response
- name: PostUploadResponse
  property_count: 33
  slug: postflow-app-post-upload-response
- name: PostUploadUrlSyncResponse
  property_count: 33
  slug: postflow-app-post-upload-url-sync-response
jsonld:
- class_count: 18
  name: Postflow App Context
  property_count: 133
  slug: postflow-app-context
layout: provider
modified: '2026-11-21'
name: PostFlow
nav: Providers
network: true
overview: 'PostFlow is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Content Scheduling, Content Planning, Collaboration, Approvals, and Analytics.


  The PostFlow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostFlow''s developer surface includes support, pricing, documentation, changelog, engineering blog, API reference, and 15 more developer resources.'
plans:
- name: PostFlow Plans Pricing
  plan_count: 4
  slug: postflow-app-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: PostFlow Rate Limits
  slug: postflow-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: PostFlow API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: postflow-app-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 38.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PostFlow Domain Security
  slug: postflow-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: postflow-app
tags:
- Content Scheduling
- Content Planning
- Collaboration
- Approvals
- Analytics
website: https://postflow.app/
---
