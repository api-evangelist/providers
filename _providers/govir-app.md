---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Govir API provides access to accounts, posts, analytics and scheduling for Threads via a REST interface.
  name: Govir API
  slug: govir-api
- description: 'Govir API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Govir API
  slug: govir-app-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/govir-app/capabilities/govir-app-capability-edges.yml
  title: Govir Business Capability Map
  type: CapabilityMap
  url: capabilities/govir-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/govir-app/plans/govir-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govir-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/govir-app/rules/govir-app-rules.yml
  title: ''
  type: Spectral
  url: rules/govir-app-rules.yml
- group: design
  href: https://artifacts.apis.io/govir-app/json-ld/govir-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/govir-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/govir-app/vocabulary/govir-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govir-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/govir-app/data-model/govir-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govir-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/govir-app/security/govir-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/govir-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/govir-app/conformance/govir-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govir-app-conformance.yml
- group: auth
  href: https://artifacts.apis.io/govir-app/well-known/govir-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/govir-app-security.txt
- group: agent
  href: https://artifacts.apis.io/govir-app/well-known/govir-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/govir-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/govir-app/hosts/govir-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govir-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://govir.app/terms
- group: operate
  title: ''
  type: Support
  url: https://govir.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://govir.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://govir.app/pricing
- group: start
  title: ''
  type: Login
  url: https://govir.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://govir.app/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://govir.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://govir.app/docs/api
- group: auth
  href: https://artifacts.apis.io/govir-app/security/govir-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/govir-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/govir-app/security/govir-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govir-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govir.app/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://govir.app/mcp
  - status: 200
    url: https://govir.app/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: Govir is a SaaS platform that enables users to write, generate, schedule, and analyze Threads posts across multiple accounts. It offers an AI-powered inbox for replies, automation tools, client approvals, and a comprehensive MCP. Features include multi‑account scheduling, support for all post types (GIFs, polls), CSV import, analytics, and AI writing assistance, catering to individuals and teams seeking efficient social media management.
image: https://govir.app/opengraph-image
json_schemas:
- name: GetApiV1MediaFromUrlResponse
  property_count: 10
  slug: govir-app-get-api-v1-media-from-url-response
- name: GetPostsIdResponse
  property_count: 9
  slug: govir-app-get-posts-id-response
- name: PatchPostsIdRequest
  property_count: 8
  slug: govir-app-patch-posts-id-request
- name: PostApiV1PostsRequest
  property_count: 3
  slug: govir-app-post-api-v1-posts-request
- name: PostMediaFromUrlResponse
  property_count: 9
  slug: govir-app-post-media-from-url-response
- name: PostPostsRequest
  property_count: 8
  slug: govir-app-post-posts-request
jsonld:
- class_count: 20
  name: Govir App Context
  property_count: 36
  slug: govir-app-context
layout: provider
modified: '2026-11-10'
name: Govir
nav: Providers
network: true
overview: 'Govir is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Threads, Scheduling, AI writer, Analytics, and Agency Tools.


  The Govir catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Govir''s developer surface includes support, pricing, documentation, engineering blog, API reference, and 17 more developer resources.'
plans:
- name: Govir Plans Pricing
  plan_count: 4
  slug: govir-app-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Govir API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: govir-app-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 34.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 37.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govir-app/govir-app-2026-12-08T213008.png
security:
- kind: domain-security
  name: Govir Domain Security
  slug: govir-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Govir Vulnerability Disclosure
  slug: govir-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: govir-app
tags:
- Threads
- Scheduling
- AI writer
- Analytics
- Agency Tools
- Multi-Account
website: https://govir.app/
---
