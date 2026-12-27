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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.post-pulse.com
  baseurl_source: declared
  description: 'PostPulse API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PostPulse API
  slug: post-pulse-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Post Pulse Com Webhooks
  slug: post-pulse-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/post-pulse-com/plans/post-pulse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/post-pulse-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/post-pulse-com/rules/post-pulse-com-rules.yml
  title: ''
  type: Spectral
  url: rules/post-pulse-com-rules.yml
- group: design
  href: https://artifacts.apis.io/post-pulse-com/json-ld/post-pulse-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/post-pulse-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/post-pulse-com/vocabulary/post-pulse-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/post-pulse-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/post-pulse-com/asyncapi/post-pulse-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/post-pulse-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/post-pulse-com/data-model/post-pulse-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/post-pulse-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/post-pulse-com/authentication/post-pulse-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/post-pulse-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://dev.post-pulse.com/blog/api-versioning-best-practices
- group: design
  href: https://artifacts.apis.io/post-pulse-com/lifecycle/post-pulse-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/post-pulse-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/post-pulse-com/conformance/post-pulse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/post-pulse-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/post-pulse-com/llms/post-pulse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/post-pulse-com-llms.txt
- group: other
  href: https://artifacts.apis.io/post-pulse-com/hosts/post-pulse-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/post-pulse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/post-pulse-com/vendors/post-pulse-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/post-pulse-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://post-pulse.com/webhooks
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.post-pulse.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.post-pulse.com/getting-started
- group: auth
  href: https://artifacts.apis.io/post-pulse-com/security/post-pulse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/post-pulse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://post-pulse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://post-pulse.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://post-pulse.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://post-pulse.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://post-pulse.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://post-pulse.com/blog
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are served as JavaScript-rendered shells with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://api.post-pulse.com/openapi.json
  - status: 200
    url: https://post-pulse.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PostPulse provides a unified Social Media API that enables apps, automations, and AI agents to publish content across multiple platforms such as Instagram, TikTok, YouTube, LinkedIn, X, Threads, Bluesky, Facebook, Telegram, Pinterest, and WhatsApp. The service abstracts platform-specific token handling, rate limits, and media validation, offering a single REST endpoint, MCP server, and no‑code integrations via n8n and Make.com. It includes webhook callbacks, white‑label options, and pricing plans for agencies and SaaS providers.
image: https://post-pulse.com/images/og/home.png
json_schemas:
- name: PostOauthTokenRequest
  property_count: 4
  slug: post-pulse-com-post-oauth-token-request
- name: PostV1ConnectAuthorizeUrlRequest
  property_count: 2
  slug: post-pulse-com-post-v1-connect-authorize-url-request
- name: PostV1ConnectUsersRequest
  property_count: 3
  slug: post-pulse-com-post-v1-connect-users-request
- name: PostV1MediaUploadImportRequest
  property_count: 1
  slug: post-pulse-com-post-v1-media-upload-import-request
- name: PostV1MediaUploadImportResponse
  property_count: 1
  slug: post-pulse-com-post-v1-media-upload-import-response
- name: PostV1PostsRequest
  property_count: 3
  slug: post-pulse-com-post-v1-posts-request
jsonld:
- class_count: 6
  name: Post Pulse Com Context
  property_count: 14
  slug: post-pulse-com-context
layout: provider
modified: '2026-11-21'
name: PostPulse
nav: Providers
network: true
overview: 'PostPulse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Automation, Artificial Intelligence, Integration, and Marketing.


  The PostPulse catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PostPulse''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: PostPulse Plans Pricing
  plan_count: 3
  slug: post-pulse-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: PostPulse API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: post-pulse-com-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 39.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.92
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PostPulse Authentication
  slug: post-pulse-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PostPulse Domain Security
  slug: post-pulse-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: post-pulse-com
tags:
- Social Media
- Automation
- Artificial Intelligence
- Integration
- Marketing
website: https://post-pulse.com/
---
