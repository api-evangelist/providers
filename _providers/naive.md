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
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Naïve platform, covering endpoints for AI agents, primitives, and integrations.
  name: Naïve API
  slug: na-ve
- baseURL: https://api.vetta.sh/v1
  baseurl_source: declared
  description: Naïve API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Naïve API
  slug: naive-api
artifact_total: 15
asyncapis:
- description: ''
  name: Naive Webhooks
  slug: naive-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/naive/rate-limits/naive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/naive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/naive/plans/naive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/naive-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/naive/rules/naive-rules.yml
  title: ''
  type: Spectral
  url: rules/naive-rules.yml
- group: design
  href: https://artifacts.apis.io/naive/json-ld/naive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/naive-context.jsonld
- group: design
  href: https://artifacts.apis.io/naive/vocabulary/naive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/naive-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/naive/asyncapi/naive-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/naive-webhooks.yml
- group: design
  href: https://artifacts.apis.io/naive/data-model/naive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/naive-data-model.yml
- group: operate
  href: https://artifacts.apis.io/naive/changelog/naive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/naive-changelog.yml
- group: design
  href: https://artifacts.apis.io/naive/conventions/naive-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/naive-conventions.yml
- group: design
  href: https://artifacts.apis.io/naive/conventions/naive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/naive-conventions.yml
- group: auth
  href: https://artifacts.apis.io/naive/authentication/naive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/naive-authentication.yml
- group: design
  href: https://artifacts.apis.io/naive/conformance/naive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naive-conformance.yml
- group: agent
  href: https://artifacts.apis.io/naive/llms/naive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naive-llms.txt
- group: other
  href: https://artifacts.apis.io/naive/a2a/naive-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/naive-a2a.yml
- group: agent
  href: https://artifacts.apis.io/naive/well-known/naive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/naive-well-known.yml
- group: other
  href: https://artifacts.apis.io/naive/hosts/naive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/naive-hosts.yml
- group: other
  href: https://artifacts.apis.io/naive/vendors/naive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/naive-vendors.yml
- group: build
  href: https://artifacts.apis.io/naive/packages/naive-packages.yml
  title: ''
  type: SDKs
  url: packages/naive-packages.yml
- group: build
  href: https://artifacts.apis.io/naive/packages/naive-packages.yml
  title: ''
  type: Packages
  url: packages/naive-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://usenaive.ai/primitives/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usenaive.ai/terms
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.usenaive.ai\
- group: auth
  href: https://artifacts.apis.io/naive/security/naive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usenaive.ai
- group: docs
  title: ''
  type: APIReference
  url: https://usenaive.ai/docs/api/overview
- group: docs
  title: ''
  type: Documentation
  url: https://usenaive.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://usenaive.ai/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://usenaive.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usenaive.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://usenaive.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://app.usenaive.ai/register?next=%2Forchestrator
- group: start
  title: ''
  type: GettingStarted
  url: https://usenaive.ai/docs/chat/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://usenaive.ai/docs/changelog
- group: start
  title: ''
  type: Sandbox
  url: https://usenaive.ai/primitives/sandbox
- group: company
  title: ''
  type: Newsroom
  url: https://usenaive.ai/primitives/media
coverage:
  checked: '2026-12-23'
  detail: API documentation is publicly available but no OpenAPI, GraphQL SDL, or other machine‑readable contract could be retrieved; attempts to fetch common spec URLs returned 503 errors.
  evidence:
  - status: 503
    url: https://api.usenaive.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Naïve is an autonomous‑company platform that lets users build and run AI‑agent‑driven businesses. The public site presents product studios, AI‑generated content tools, and a managed‑agents infrastructure. It offers APIs, SDKs, and primitives for developers to integrate the platform, with documentation, pricing, and support pages publicly accessible.
image: https://usenaive.ai/naive-og.png?v=3
json_schemas:
- name: GetV1WebhooksIdDeliveriesDeliveryidResponse
  property_count: 9
  slug: naive-get-v1-webhooks-id-deliveries-deliveryid-response
- name: GetV1WebhooksIdDeliveriesResponse
  property_count: 9
  slug: naive-get-v1-webhooks-id-deliveries-response
- name: GetV1WebhooksIdResponse
  property_count: 6
  slug: naive-get-v1-webhooks-id-response
- name: GetV1WebhooksResponse
  property_count: 6
  slug: naive-get-v1-webhooks-response
- name: PatchV1WebhooksIdResponse
  property_count: 6
  slug: naive-patch-v1-webhooks-id-response
- name: PostV1WebhooksIdTestResponse
  property_count: 4
  slug: naive-post-v1-webhooks-id-test-response
jsonld:
- class_count: 16
  name: Naive Context
  property_count: 25
  slug: naive-context
layout: provider
modified: '2026-12-23'
name: Naïve
nav: Providers
network: true
overview: 'Naïve is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Mobile App, Game Development, Video Clipping, and AI Agents.


  The Naïve catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Naïve''s developer surface includes changelog, authentication, API reference, documentation, engineering blog, pricing, support, and 28 more developer resources.'
plans:
- name: Naïve Plans Pricing
  plan_count: 4
  slug: naive-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 28
  name: Naïve Rate Limits
  slug: naive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Naïve API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: naive-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 50.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 69.8
    discoverability: 66.1
    operational_transparency: 50.0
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Naïve Authentication
  slug: naive-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Naïve Domain Security
  slug: naive-domain-security
  summary_line: TLSv1.3 · HSTS
slug: naive
tags:
- Software-as-a-Service
- Mobile App
- Game Development
- Video Clipping
- AI Agents
- Platform
website: https://usenaive.ai
---
