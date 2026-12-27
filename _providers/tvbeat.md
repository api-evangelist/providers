---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://tvbeat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tvbeat.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tvbeat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tvbeat-legal.snazzydocs.com/1.0/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tvbeat-legal.snazzydocs.com/1.0/privacy-policy
- group: auth
  href: https://artifacts.apis.io/tvbeat/security/tvbeat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvbeat-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/tvbeat/public/blob/master/docs/api.md
- group: company
  title: ''
  type: Blog
  url: https://blog.tvbeat.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.tvbeat.com/rss
- group: operate
  title: ''
  type: Support
  url: mailto:support@tvbeat.com
- group: auth
  href: https://artifacts.apis.io/tvbeat/authentication/tvbeat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tvbeat-authentication.yml
- group: design
  href: https://artifacts.apis.io/tvbeat/errors/tvbeat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tvbeat-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/tvbeat/rate-limits/tvbeat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tvbeat-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tvbeat/conventions/tvbeat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tvbeat-conventions.yml
- group: design
  href: https://artifacts.apis.io/tvbeat/data-model/tvbeat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tvbeat-data-model.yml
- group: docs
  href: https://artifacts.apis.io/tvbeat/json-schema/tvbeat-json-schema.yml
  title: ''
  type: JSONSchema
  url: json-schema/tvbeat-json-schema.yml
- group: build
  href: https://artifacts.apis.io/tvbeat/examples/tvbeat-examples.yml
  title: ''
  type: Examples
  url: examples/tvbeat-examples.yml
- group: operate
  href: https://artifacts.apis.io/tvbeat/changelog/tvbeat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tvbeat-changelog.yml
- group: design
  href: https://artifacts.apis.io/tvbeat/lifecycle/tvbeat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tvbeat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tvbeat/conformance/tvbeat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tvbeat-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/tvbeat/plans/tvbeat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tvbeat-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tvbeat/llms/tvbeat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tvbeat-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tvbeat/terms/tvbeat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tvbeat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tvbeat/privacy/tvbeat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tvbeat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tvbeat/eligibility/tvbeat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tvbeat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tvbeat/ai-preferences/tvbeat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tvbeat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tvbeat/data-license/tvbeat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tvbeat-data-license.yml
created: '2026-07-17'
description: TVbeat is a London-based, Techstars-backed advertising technology company whose platform unifies linear television and streaming (CTV) advertising operations into a single system. It lets media owners and buyers forecast, plan, transact, optimize, and measure campaigns across audiences, yield, and operations, supporting multi-currency transacting (ratings, spots, impressions, and outcomes) and modern buying models — Direct, Programmatic, Self-Serve, and AI-driven — across both traditional linear spots and streaming inventory. TVbeat publishes a complete first-party API reference for its analytics API — three query endpoints signed with a custom TVBEAT-HMAC-SHA256 scheme, with two draft-04 JSON Schemas and example responses — in its own GitHub organization at github.com/tvbeat/public, but the API root it names (api.tvbeat.com) no longer resolves in public DNS and the document has not been modified since 2017. TVbeat ships no OpenAPI, SDK, CLI, MCP server or agent card, and its
  current documentation portal at docs.tvbeat.com is credential-gated.
examples:
- key_count: 2
  name: TVbeat Breakdown Response Example
  slug: tvbeat-breakdown-response-example
- key_count: 3
  name: TVbeat Dimensions Response Example
  slug: tvbeat-dimensions-response-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tvbeat.png
json_schemas:
- name: DataTypes.Query
  property_count: 5
  slug: tvbeat-breakdown-query
- name: DataTypes.Query
  property_count: 5
  slug: tvbeat-dimensions-search-query
layout: provider
modified: '2026-08-12'
name: TVbeat
nav: Providers
network: true
overview: 'TVbeat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Television, and Streaming.


  TVbeat''s developer surface includes documentation, API reference, engineering blog, support, authentication, code examples, changelog, and 20 more developer resources.'
plans:
- name: TVbeat Plans Pricing
  plan_count: 0
  slug: tvbeat-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: TVbeat Rate Limits
  slug: tvbeat-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 20.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 23
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.0
  provenance:
    conformance: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tvbeat/tvbeat-2026-09-02T164602.png
security:
- kind: authentication
  name: TVbeat Authentication
  slug: tvbeat-authentication
  summary_line: custom-hmac-signature · 1 scheme
- kind: domain-security
  name: TVbeat Domain Security
  slug: tvbeat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tvbeat
tags:
- Company
- Advertising
- AdTech
- Television
- Streaming
- CTV
- Audience Measurement
- Analytics
- Media
website: https://tvbeat.com/
---
