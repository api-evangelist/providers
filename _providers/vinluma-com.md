---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: documented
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
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://vinluma.com/api/v1
  baseurl_source: declared
  description: Order a VinLuma vehicle report for a 17-character VIN (free decode, valuation, essential, complete history or EV insights) in one of seven locales with POST /api/v1/reports, using a bearer API key and
  name: VinLuma Vehicle Reports API
  slug: vinluma-vehicle-reports-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/vinluma-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/vinluma-com/rate-limits/vinluma-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vinluma-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vinluma-com/plans/vinluma-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vinluma-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vinluma-com/rules/vinluma-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vinluma-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vinluma-com/json-ld/vinluma-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vinluma-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vinluma-com/vocabulary/vinluma-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vinluma-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vinluma-com/data-model/vinluma-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vinluma-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vinluma-com/conventions/vinluma-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vinluma-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vinluma-com/conventions/vinluma-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vinluma-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vinluma-com/authentication/vinluma-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vinluma-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vinluma-com/errors/vinluma-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vinluma-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/vinluma-com/conformance/vinluma-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vinluma-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/vinluma-com/hosts/vinluma-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vinluma-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vinluma-com/security/vinluma-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinluma-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vinluma.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vinluma.com/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://vinluma.com/en/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://vinluma.com/en/pricing
- group: operate
  title: ''
  type: Support
  url: https://vinluma.com/en/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vinluma.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vinluma.com/en/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://vinluma.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: VinLuma is an international vehicle-history platform for cars exported from China, operated by Hainan Tianyuan Big Data Technology Co., Ltd. (海南天远大数据科技有限公司). It sells VIN reports covering vehicle specifications, China-market valuation, claims, service, mileage and transfer history, and EV battery health, in seven languages, and exposes a Vehicle Reports API that lets developers order a report for a VIN with a bearer API key and poll it until it is ready.
image: https://vinluma.com/en/social-card?kind=home&v=20261217-brand
json_schemas:
- name: GetApiV1ReportsReportidResponse
  property_count: 4
  slug: vinluma-com-get-api-v1-reports-reportid-response
- name: PostApiV1ReportsRequest
  property_count: 3
  slug: vinluma-com-post-api-v1-reports-request
jsonld:
- class_count: 2
  name: Vinluma Com Context
  property_count: 7
  slug: vinluma-com-context
layout: provider
modified: '2026-12-17'
name: VinLuma
nav: Providers
network: true
overview: 'VinLuma is listed with 1 API on the [APIs.io](https://apis.io/) network: Vehicle Reports API. Tagged areas include Company, Vehicle History, VIN Decoding, Automotive, and Vehicle Valuation.


  The VinLuma catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VinLuma''s developer surface includes authentication, documentation, pricing, support, and 17 more developer resources.'
plans:
- name: VinLuma Plans Pricing
  plan_count: 5
  slug: vinluma-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: VinLuma Rate Limits
  slug: vinluma-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: VinLuma API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: vinluma-com-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 35.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VinLuma Authentication
  slug: vinluma-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VinLuma Domain Security
  slug: vinluma-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: order-vehicle-report
  slug: vinluma-com-order-vehicle-report
  url: https://artifacts.apis.io/vinluma-com/skills/vinluma-com-order-vehicle-report.md
slug: vinluma-com
tags:
- Company
- Vehicle History
- VIN Decoding
- Automotive
- Vehicle Valuation
- Electric Vehicles
- China
website: https://vinluma.com/en
---
