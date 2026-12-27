---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hyperaware Agentic Access
  operation_count: 1
  slug: hyperaware-live-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.hyperaware.live
  baseurl_source: declared
  description: Trend data operations
  name: Hyperaware Trends API
  slug: hyperaware-live-trends-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/hyperaware-live/agentic-access/hyperaware-live-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperaware-live-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hyperaware-live/plans/hyperaware-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperaware-live-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hyperaware-live/rules/hyperaware-live-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperaware-live-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperaware-live/json-ld/hyperaware-live-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hyperaware-live-context.jsonld
- group: design
  href: https://artifacts.apis.io/hyperaware-live/vocabulary/hyperaware-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyperaware-live-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hyperaware-live/data-model/hyperaware-live-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperaware-live-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hyperaware-live/authentication/hyperaware-live-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperaware-live-authentication.yml
- group: design
  href: https://artifacts.apis.io/hyperaware-live/errors/hyperaware-live-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hyperaware-live-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hyperaware-live/conformance/hyperaware-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperaware-live-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hyperaware-live/llms/hyperaware-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperaware-live-llms.txt
- group: agent
  href: https://artifacts.apis.io/hyperaware-live/well-known/hyperaware-live-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperaware-live-well-known.yml
- group: other
  href: https://artifacts.apis.io/hyperaware-live/hosts/hyperaware-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperaware-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/hyperaware-live/vendors/hyperaware-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyperaware-live-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hyperaware.live/news
- group: start
  title: ''
  type: GettingStarted
  url: https://hyperaware.live/docs/mcp
- group: auth
  href: https://artifacts.apis.io/hyperaware-live/security/hyperaware-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperaware-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hyperaware.live/
- group: docs
  title: ''
  type: Documentation
  url: https://hyperaware.live/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://hyperaware.live/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://hyperaware.live/openapi.json
- group: agent
  title: ''
  type: llms.txt
  url: https://hyperaware.live/llms.txt
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://hyperaware.live/openapi.json
  - status: null
    url: https://api.hyperaware.live/mcp
  - status: 401
    url: https://hyperaware.live/mcp
  - status: 200
    url: https://hyperaware.live/
  reason: partner-login
  state: gated
created: '2026-11-11'
description: Hyperaware provides a public board aggregating trending content across dozens of sources such as Google News, YouTube, Reddit, TikTok, and more. It offers a free tier with top‑10 items per feed, delayed about 24 hours, and a Pro tier delivering live full rankings, history, and API access for developers. The service includes an MCP endpoint and aims to surface real‑time cultural signals for integration into tools and workflows.
image: https://hyperaware.live/static/assets/og-hyperaware.jpg
json_schemas:
- name: Envelope
  property_count: 2
  slug: hyperaware-live-envelope
- name: GetContextRequest
  property_count: 6
  slug: hyperaware-live-get-context-request
- name: GetGrowthRequest
  property_count: 7
  slug: hyperaware-live-get-growth-request
- name: GetTimeSeriesRequest
  property_count: 6
  slug: hyperaware-live-get-time-series-request
- name: GetTopTrendsRequest
  property_count: 8
  slug: hyperaware-live-get-top-trends-request
jsonld:
- class_count: 11
  name: Hyperaware Live Context
  property_count: 45
  slug: hyperaware-live-context
layout: provider
modified: '2026-11-11'
name: Hyperaware
nav: Providers
network: true
overview: 'Hyperaware publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Trends API. Tagged areas include Company, Trending, Aggregator, and Data.


  The Hyperaware catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hyperaware''s developer surface includes authentication, getting-started guide, documentation, pricing, API reference, and 16 more developer resources.'
plans:
- name: Hyperaware Plans Pricing
  plan_count: 5
  slug: hyperaware-live-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Hyperaware API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: hyperaware-live-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.11
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 80.8
    developer_ergonomics: 39.5
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperaware-live/hyperaware-live-2026-12-08T215623.png
security:
- kind: authentication
  name: Hyperaware Authentication
  slug: hyperaware-live-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hyperaware Domain Security
  slug: hyperaware-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyperaware-live
tags:
- Company
- Trending
- Aggregator
- Data
website: https://hyperaware.live/
---
