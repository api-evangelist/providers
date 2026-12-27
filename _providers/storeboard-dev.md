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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Storeboard API provides REST endpoints for asset generation and account info. Base URL is https://storeboard.dev/api/v1 as documented.
  name: Storeboard API
  slug: storeboard-api
- baseURL: https://storeboard.dev
  baseurl_source: declared
  description: Storeboard API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Storeboard API
  slug: storeboard-dev-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/storeboard-dev/plans/storeboard-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storeboard-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/storeboard-dev/rules/storeboard-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/storeboard-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/storeboard-dev/json-ld/storeboard-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/storeboard-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/storeboard-dev/vocabulary/storeboard-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/storeboard-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/storeboard-dev/data-model/storeboard-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/storeboard-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/storeboard-dev/conformance/storeboard-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/storeboard-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/storeboard-dev/hosts/storeboard-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/storeboard-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/storeboard-dev/vendors/storeboard-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/storeboard-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://storeboard.dev/signin
- group: auth
  href: https://artifacts.apis.io/storeboard-dev/security/storeboard-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storeboard-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storeboard.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://storeboard.dev/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://storeboard.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://storeboard.dev/blog
- group: company
  title: ''
  type: About
  url: https://storeboard.dev/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storeboard.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storeboard.dev/privacy
coverage:
  checked: '2026-11-26'
  detail: Documentation at https://storeboard.dev/docs/api provides API details but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://storeboard.dev/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Storeboard provides an AI‑powered service that generates App Store and Google Play screenshots, feature graphics, and listing copy. Users supply an app description, URL, or image and receive store‑compliant assets in multiple languages, automating a traditionally manual and time‑consuming process. The platform targets developers, agencies, and teams needing fast, on‑brand app store listings.
json_schemas:
- name: GetV1MeResponse
  property_count: 3
  slug: storeboard-dev-get-v1-me-response
- name: PostApiV1ListingRequest
  property_count: 3
  slug: storeboard-dev-post-api-v1-listing-request
- name: PostV1AnalyzeResponse
  property_count: 2
  slug: storeboard-dev-post-v1-analyze-response
- name: PostV1ListingRequest
  property_count: 3
  slug: storeboard-dev-post-v1-listing-request
- name: PostV1ScreenshotsRequest
  property_count: 6
  slug: storeboard-dev-post-v1-screenshots-request
- name: PostV1ScreenshotsResponse
  property_count: 3
  slug: storeboard-dev-post-v1-screenshots-response
jsonld:
- class_count: 11
  name: Storeboard Dev Context
  property_count: 20
  slug: storeboard-dev-context
layout: provider
modified: '2026-11-26'
name: Storeboard
nav: Providers
network: true
overview: 'Storeboard is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, App Store, Automation, Screenshots, and Developer Tools.


  The Storeboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Storeboard''s developer surface includes documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Storeboard Plans Pricing
  plan_count: 4
  slug: storeboard-dev-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Storeboard API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: storeboard-dev-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 30.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Storeboard Domain Security
  slug: storeboard-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: storeboard-dev
tags:
- Artificial Intelligence
- App Store
- Automation
- Screenshots
- Developer Tools
website: https://storeboard.dev/
---
