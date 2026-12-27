---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 18.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public REST API for property feeds, trustee sales, sheriff sales, tax sales, tax delinquency and early filings.
  name: Foreclosure Data Hub API
  slug: foreclosure-data-hub-api
- description: 'Foreclosure Data Hub API API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Foreclosure Data Hub API API
  slug: foreclosuredatahub-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/foreclosuredatahub/capabilities/foreclosuredatahub-capability-edges.yml
  title: Foreclosure Data Hub API Business Capability Map
  type: CapabilityMap
  url: capabilities/foreclosuredatahub-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/foreclosuredatahub/rate-limits/foreclosuredatahub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foreclosuredatahub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/foreclosuredatahub/plans/foreclosuredatahub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foreclosuredatahub-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foreclosuredatahub/rules/foreclosuredatahub-rules.yml
  title: ''
  type: Spectral
  url: rules/foreclosuredatahub-rules.yml
- group: design
  href: https://artifacts.apis.io/foreclosuredatahub/json-ld/foreclosuredatahub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foreclosuredatahub-context.jsonld
- group: design
  href: https://artifacts.apis.io/foreclosuredatahub/vocabulary/foreclosuredatahub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foreclosuredatahub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foreclosuredatahub/data-model/foreclosuredatahub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foreclosuredatahub-data-model.yml
- group: design
  href: https://artifacts.apis.io/foreclosuredatahub/conventions/foreclosuredatahub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/foreclosuredatahub-conventions.yml
- group: auth
  href: https://artifacts.apis.io/foreclosuredatahub/authentication/foreclosuredatahub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foreclosuredatahub-authentication.yml
- group: design
  href: https://artifacts.apis.io/foreclosuredatahub/conformance/foreclosuredatahub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foreclosuredatahub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foreclosuredatahub/llms/foreclosuredatahub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foreclosuredatahub-llms.txt
- group: other
  href: https://artifacts.apis.io/foreclosuredatahub/hosts/foreclosuredatahub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foreclosuredatahub-hosts.yml
- group: other
  href: https://artifacts.apis.io/foreclosuredatahub/vendors/foreclosuredatahub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foreclosuredatahub-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foreclosuredatahub.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.foreclosuredatahub.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foreclosuredatahub.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.foreclosuredatahub.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.foreclosuredatahub.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.foreclosuredatahub.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.foreclosuredatahub.com/docs/api-reference/list-sources
- group: start
  title: ''
  type: GettingStarted
  url: https://www.foreclosuredatahub.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/foreclosuredatahub/security/foreclosuredatahub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foreclosuredatahub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foreclosuredatahub.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.foreclosuredatahub.com/api-docs
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.foreclosuredatahub.com/api/mcp
  - status: 200
    url: https://www.foreclosuredatahub.com
  reason: partner-login
  state: gated
created: '2026-11-08'
description: Foreclosure Data Hub provides daily U.S. foreclosure and REO property data across all 50 states, including owner names, auction dates, market valuations, and property details. The service offers a limited 3‑day trial for eligible first‑time subscribers and operates on paid plans with API‑key authentication, delivering normalized paginated JSON responses for real‑estate investors, wholesalers, agents, and analysts.
image: https://www.foreclosuredatahub.com/images/og/default.png
json_schemas:
- name: GetApiV1FilingsCountsResponse
  property_count: 2
  slug: foreclosuredatahub-get-api-v1-filings-counts-response
- name: GetApiV1PropertiesCountsResponse
  property_count: 2
  slug: foreclosuredatahub-get-api-v1-properties-counts-response
- name: GetApiV1TaxSalesCountsResponse
  property_count: 2
  slug: foreclosuredatahub-get-api-v1-tax-sales-counts-response
jsonld:
- class_count: 3
  name: Foreclosuredatahub Context
  property_count: 2
  slug: foreclosuredatahub-context
layout: provider
modified: '2026-11-08'
name: Foreclosure Data Hub API
nav: Providers
network: true
overview: 'Foreclosure Data Hub API is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Data, Property, and Finance.


  The Foreclosure Data Hub API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Foreclosure Data Hub API''s developer surface includes authentication, support, changelog, engineering blog, API reference, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Foreclosure Data Hub API Plans Pricing
  plan_count: 1
  slug: foreclosuredatahub-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 8
  name: Foreclosure Data Hub API Rate Limits
  slug: foreclosuredatahub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Foreclosure Data Hub API API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: foreclosuredatahub-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 37.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.3
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.8
    catalog_earned_first_party: 20.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foreclosuredatahub/foreclosuredatahub-2026-12-08T210421.png
security:
- kind: authentication
  name: Foreclosure Data Hub API Authentication
  slug: foreclosuredatahub-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Foreclosure Data Hub API Domain Security
  slug: foreclosuredatahub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foreclosuredatahub
tags:
- Real Estate
- Data
- Property
- Finance
website: https://www.foreclosuredatahub.com
---
