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
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Wahlu API provides endpoints for media management and publishing across social platforms.
  name: Wahlu API
  slug: wahlu-api
- baseURL: https://api.wahlu.com
  baseurl_source: declared
  description: Wahlu API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Wahlu API
  slug: wahlu-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/wahlu-com/capabilities/wahlu-com-capability-edges.yml
  title: Wahlu Business Capability Map
  type: CapabilityMap
  url: capabilities/wahlu-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/wahlu-com/rate-limits/wahlu-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wahlu-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wahlu-com/plans/wahlu-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wahlu-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wahlu-com/rules/wahlu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wahlu-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wahlu-com/json-ld/wahlu-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wahlu-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wahlu-com/vocabulary/wahlu-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wahlu-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wahlu-com/data-model/wahlu-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wahlu-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wahlu-com/changelog/wahlu-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wahlu-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/wahlu-com/conventions/wahlu-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wahlu-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/wahlu-com/conventions/wahlu-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wahlu-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wahlu-com/authentication/wahlu-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wahlu-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/wahlu-com/conformance/wahlu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wahlu-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wahlu-com/llms/wahlu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wahlu-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wahlu-com/hosts/wahlu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wahlu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wahlu-com/vendors/wahlu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wahlu-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wahlu.com/terms
- group: operate
  title: ''
  type: Support
  url: https://wahlu.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wahlu.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://wahlu.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://wahlu.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wahlu.com/help/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://wahlu.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://wahlu.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://wahlu.com/docs/api-reference/media
- group: start
  title: ''
  type: GettingStarted
  url: https://wahlu.com/help/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wahlu
- group: auth
  href: https://artifacts.apis.io/wahlu-com/security/wahlu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wahlu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wahlu.com/
coverage:
  checked: '2026-11-28'
  detail: API reference page renders a JavaScript SPA, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://wahlu.com/docs/api-reference/media
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Wahlu provides a social media automation platform that enables businesses to plan, create, schedule and publish posts across multiple channels including Instagram, Facebook, TikTok, YouTube, LinkedIn, Threads, X, Bluesky, Telegram, Discord, Tumblr and Pinterest. Built by Wahlu Labs in Sydney, it targets founders and small businesses seeking AI‑assisted content creation and marketing automation.
image: https://wahlu.com/api/og
json_schemas:
- name: GetV1BrandsBrandidMediaMediaidResponse
  property_count: 10
  slug: wahlu-com-get-v1-brands-brandid-media-mediaid-response
- name: GetV1BrandsBrandidSchedulesScheduleidResponse
  property_count: 12
  slug: wahlu-com-get-v1-brands-brandid-schedules-scheduleid-response
- name: PostV1BrandsBrandidContentItemsContentitemidPreflightRequest
  property_count: 3
  slug: wahlu-com-post-v1-brands-brandid-content-items-contentitemid-preflight-request
- name: PostV1BrandsBrandidContentItemsRequest
  property_count: 10
  slug: wahlu-com-post-v1-brands-brandid-content-items-request
- name: PostV1BrandsBrandidContentItemsResponse
  property_count: 11
  slug: wahlu-com-post-v1-brands-brandid-content-items-response
- name: PostV1BrandsBrandidSchedulesResponse
  property_count: 13
  slug: wahlu-com-post-v1-brands-brandid-schedules-response
jsonld:
- class_count: 29
  name: Wahlu Com Context
  property_count: 87
  slug: wahlu-com-context
layout: provider
modified: '2026-11-28'
name: Wahlu
nav: Providers
network: true
overview: 'Wahlu is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Automation, AI Agents, and Link-in-bio.


  The Wahlu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wahlu''s developer surface includes changelog, authentication, support, pricing, documentation, engineering blog, API reference, and 21 more developer resources.'
plans:
- name: Wahlu Plans Pricing
  plan_count: 5
  slug: wahlu-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Wahlu Rate Limits
  slug: wahlu-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Wahlu API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: wahlu-com-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 41.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 55.4
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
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
- kind: authentication
  name: Wahlu Authentication
  slug: wahlu-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wahlu Domain Security
  slug: wahlu-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wahlu-com
tags:
- Scheduling
- Automation
- AI Agents
- Link-in-bio
website: https://wahlu.com/
---
