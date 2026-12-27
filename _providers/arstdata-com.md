---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: ARST Data Agentic Access
  operation_count: 18
  slug: arstdata-com-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- baseURL: https://rv.arstdata.com
  baseurl_source: declared
  description: The catalog API from ARST Data, for catalog.
  name: ARST Data Catalog API
  slug: arstdata-com-catalog-api
- baseURL: https://rv.arstdata.com
  baseurl_source: declared
  description: The certificates API from ARST Data, for certificates.
  name: ARST Data Certificates API
  slug: arstdata-com-certificates-api
- baseURL: https://rv.arstdata.com
  baseurl_source: declared
  description: The meta API from ARST Data, for meta.
  name: ARST Data Meta API
  slug: arstdata-com-meta-api
- baseURL: https://rv.arstdata.com
  baseurl_source: declared
  description: The valuation API from ARST Data, for valuation.
  name: ARST Data Valuation API
  slug: arstdata-com-valuation-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/arstdata-com/agentic-access/arstdata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arstdata-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arstdata-com/plans/arstdata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arstdata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arstdata-com/rules/arstdata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/arstdata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/arstdata-com/json-ld/arstdata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arstdata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/arstdata-com/vocabulary/arstdata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arstdata-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arstdata-com/data-model/arstdata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arstdata-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/arstdata-com/changelog/arstdata-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arstdata-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/arstdata-com/conventions/arstdata-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/arstdata-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/arstdata-com/conventions/arstdata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arstdata-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/arstdata-com/lifecycle/arstdata-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/arstdata-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arstdata-com/lifecycle/arstdata-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arstdata-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arstdata-com/errors/arstdata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arstdata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arstdata-com/conformance/arstdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arstdata-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/arstdata-com/well-known/arstdata-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arstdata-com-security.txt
- group: agent
  href: https://artifacts.apis.io/arstdata-com/well-known/arstdata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arstdata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/arstdata-com/hosts/arstdata-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arstdata-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.arstdata.com/en/press
- group: start
  title: ''
  type: Login
  url: https://www.arstdata.com/en/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.arstdata.com/en/changelog
- group: auth
  href: https://artifacts.apis.io/arstdata-com/authentication/arstdata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arstdata-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arstdata-com/security/arstdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arstdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arstdata.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.arstdata.com/en/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.arstdata.com/en/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arstdata.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arstdata.com/en/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arstdata.com/en/privacidad
created: '2026-12-19'
description: ARST Data provides residual value and used‑car valuation services across 13 European countries plus Luxembourg. It offers on‑demand credit‑based valuations with price ranges (P10, P50, P90) and multi‑year projections, targeting automotive manufacturers, leasing companies, insurers and other stakeholders. The platform supplies reports, data products and APIs for integration, with a pay‑per‑valuation model and free trial credits.
image: https://www.arstdata.com/api/og?title=ARST+Data+%C2%B7+Residual+Values+and+Used+Car+Valuation+in+13+European+Countries&subtitle=Today%27s+market+value+and+the+residual+value+from+6+to+72+months+of+used+cars+in+13+European+countries%2C+with+a+P10%E2%80%93P90+band.&lang=en
json_schemas:
- name: BatchItemResult
  property_count: 25
  slug: arstdata-com-batch-item-result
- name: BuybackResponse
  property_count: 15
  slug: arstdata-com-buyback-response
- name: LeaseCheckRequest
  property_count: 22
  slug: arstdata-com-lease-check-request
- name: LeaseCheckResponse
  property_count: 34
  slug: arstdata-com-lease-check-response
- name: ValuationRequest
  property_count: 12
  slug: arstdata-com-valuation-request
- name: ValuationResponse
  property_count: 27
  slug: arstdata-com-valuation-response
jsonld:
- class_count: 42
  name: Arstdata Com Context
  property_count: 173
  slug: arstdata-com-context
layout: provider
modified: '2026-12-19'
name: ARST Data
nav: Providers
network: true
overview: 'ARST Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, Certificates API, Meta API, and 1 more. Tagged areas include Company, Automotive, Valuation, and Data.


  The ARST Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ARST Data''s developer surface includes changelog, authentication, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: ARST Data Plans Pricing
  plan_count: 1
  slug: arstdata-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: ARST Data API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 2
  slug: arstdata-com-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ARST Data Authentication
  slug: arstdata-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ARST Data Domain Security
  slug: arstdata-com-domain-security
  summary_line: DMARC
slug: arstdata-com
tags:
- Company
- Automotive
- Valuation
- Data
website: https://www.arstdata.com
---
