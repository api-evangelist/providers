---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for ferry schedules, fares, history and predictions.
  name: Sweet Saver Fare API
  slug: sweet-saver-fare-api
- baseURL: https://sweetsaverfare.com
  baseurl_source: declared
  description: Public integration contract for Sweet Saver Fare. URLs are versioned under /v1. Backward-compatible additions may ship within v1; breaking changes use a new /vN. Deprecated operations are marked in Op
  name: Sweet Saver Fare Public API API
  slug: sweet-saver-fare-public-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/sweetsaverfare-com/rules/sweetsaverfare-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sweetsaverfare-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sweetsaverfare-com/json-ld/sweetsaverfare-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sweetsaverfare-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sweetsaverfare-com/vocabulary/sweetsaverfare-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sweetsaverfare-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sweetsaverfare-com/conformance/sweetsaverfare-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sweetsaverfare-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sweetsaverfare-com/plans/sweetsaverfare-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sweetsaverfare-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sweetsaverfare-com/data-model/sweetsaverfare-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sweetsaverfare-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sweetsaverfare-com/errors/sweetsaverfare-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sweetsaverfare-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/sweetsaverfare-com/llms/sweetsaverfare-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sweetsaverfare-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sweetsaverfare-com/well-known/sweetsaverfare-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sweetsaverfare-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sweetsaverfare-com/hosts/sweetsaverfare-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sweetsaverfare-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sweetsaverfare-com/vendors/sweetsaverfare-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sweetsaverfare-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sweetsaverfare-com/security/sweetsaverfare-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweetsaverfare-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sweetsaverfare.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sweetsaverfare.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://sweetsaverfare.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://sweetsaverfare.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://sweetsaverfare.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://sweetsaverfare.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sweetsaverfare.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sweetsaverfare.com/legal
created: '2026-11-25'
description: Sweet Saver Fare is a BC‑based service that helps travelers compare BC Ferries fares, track price history, and receive alerts when cheaper sailings become available. The platform aggregates schedule and fare data, offering a searchable interface and API for developers to integrate fare‑comparison features into their own applications. It aims to make ferry travel more affordable and transparent for both occasional and frequent passengers.
image: https://sweetsaverfare.com/og-sweet-saver-fare-2026.png
json_schemas:
- name: BestFareResponse
  property_count: 21
  slug: sweetsaverfare-com-best-fare-response
- name: FareHistoryResponse
  property_count: 17
  slug: sweetsaverfare-com-fare-history-response
- name: PredictionSnapshot
  property_count: 34
  slug: sweetsaverfare-com-prediction-snapshot
- name: RouteInsightsResponse
  property_count: 19
  slug: sweetsaverfare-com-route-insights-response
- name: SailingFareResponse
  property_count: 20
  slug: sweetsaverfare-com-sailing-fare-response
- name: SailingSoonResponse
  property_count: 18
  slug: sweetsaverfare-com-sailing-soon-response
jsonld:
- class_count: 21
  name: Sweetsaverfare Com Context
  property_count: 119
  slug: sweetsaverfare-com-context
layout: provider
modified: '2026-11-25'
name: Sweet Saver Fare
nav: Providers
network: true
overview: 'Sweet Saver Fare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API API, and 1 more. Tagged areas include Travel, Transportation, Ferry, Fare Comparison, and BC.


  The Sweet Saver Fare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sweet Saver Fare''s developer surface includes documentation, API reference, pricing, and 17 more developer resources.'
plans:
- name: Sweet Saver Fare Plans Pricing
  plan_count: 5
  slug: sweetsaverfare-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Sweet Saver Fare API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 4
  slug: sweetsaverfare-com-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 42.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.11
  coverage:
    artifact_dirs: 18
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Sweet Saver Fare Domain Security
  slug: sweetsaverfare-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sweetsaverfare-com
tags:
- Travel
- Transportation
- Ferry
- Fare Comparison
- BC
website: https://sweetsaverfare.com/
---
