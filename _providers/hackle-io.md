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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.hackle.io
  baseurl_source: declared
  description: 'Hackle API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Hackle API
  slug: hackle-io-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/hackle-io/vendors/hackle-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hackle-io-vendors.yml
- group: operate
  href: https://artifacts.apis.io/hackle-io/rate-limits/hackle-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hackle-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hackle-io/plans/hackle-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hackle-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hackle-io/rules/hackle-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hackle-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hackle-io/json-ld/hackle-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hackle-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hackle-io/vocabulary/hackle-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hackle-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hackle-io/data-model/hackle-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hackle-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/hackle-io/conformance/hackle-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hackle-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hackle-io/llms/hackle-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hackle-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hackle-io/well-known/hackle-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hackle-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hackle-io/hosts/hackle-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hackle-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.hackle.io/getting-started/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hackle.io
- group: commercial
  title: ''
  type: Pricing
  url: https://hackle.io/en/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hackle-io
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.hackle.io/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.hackle.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hackle.io/getting-started-product-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hackle.io/
- group: auth
  href: https://artifacts.apis.io/hackle-io/security/hackle-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hackle-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hackle.io/
created: '2026-11-10'
description: Hackle provides an all‑in‑one AI‑powered growth platform that combines behavior analytics, A/B testing, CRM marketing, feature flags, and remote configuration. Marketers, product managers, and developers use Hackle to make data‑driven decisions, accelerate experimentation, and deliver personalized experiences at scale. The platform empowers teams to unlock growth with real‑time insights and automated feature management, supporting rapid iteration and reliable releases across web and mobile applications.
image: https://hackle.io/homepage-og.png
json_schemas:
- name: GetV1CatalogsCatalognameResponse
  property_count: 8
  slug: hackle-io-get-v1-catalogs-catalogname-response
- name: GetV1CatalogsResponse
  property_count: 6
  slug: hackle-io-get-v1-catalogs-response
- name: PostV1CatalogsCatalognameItemsRequest
  property_count: 3
  slug: hackle-io-post-v1-catalogs-catalogname-items-request
- name: PostV1CatalogsRequest
  property_count: 5
  slug: hackle-io-post-v1-catalogs-request
- name: PostV1CatalogsResponse
  property_count: 8
  slug: hackle-io-post-v1-catalogs-response
- name: PostV1TrackRequest
  property_count: 2
  slug: hackle-io-post-v1-track-request
jsonld:
- class_count: 18
  name: Hackle Io Context
  property_count: 20
  slug: hackle-io-context
layout: provider
modified: '2026-11-10'
name: Hackle
nav: Providers
network: true
overview: 'Hackle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include A/B Testing, Feature Management, Remote Config, Data Analytics, and CRM Marketing.


  The Hackle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hackle''s developer surface includes pricing, changelog, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Hackle Plans Pricing
  plan_count: 2
  slug: hackle-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Hackle Rate Limits
  slug: hackle-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Hackle API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: hackle-io-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 35.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 34.6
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
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hackle-io/hackle-io-2026-12-08T213722.png
security:
- kind: domain-security
  name: Hackle Domain Security
  slug: hackle-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hackle-io
tags:
- A/B Testing
- Feature Management
- Remote Config
- Data Analytics
- CRM Marketing
- Funnel Analysis
website: https://hackle.io/
---
