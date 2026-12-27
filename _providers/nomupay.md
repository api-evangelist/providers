---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Nomupay Payouts API provides endpoints for managing payouts, including creation, status checks, and refunds.
  name: Payouts API
  slug: payouts-api
- description: Nomupay API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Nomupay API
  slug: nomupay-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/nomupay/rules/nomupay-rules.yml
  title: ''
  type: Spectral
  url: rules/nomupay-rules.yml
- group: design
  href: https://artifacts.apis.io/nomupay/json-ld/nomupay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nomupay-context.jsonld
- group: design
  href: https://artifacts.apis.io/nomupay/vocabulary/nomupay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nomupay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nomupay/data-model/nomupay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nomupay-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nomupay/changelog/nomupay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nomupay-changelog.yml
- group: operate
  href: https://artifacts.apis.io/nomupay/lifecycle/nomupay-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nomupay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nomupay/lifecycle/nomupay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nomupay-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/nomupay/errors/nomupay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/nomupay-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/nomupay/conformance/nomupay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nomupay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nomupay/llms/nomupay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nomupay-llms.txt
- group: agent
  href: https://artifacts.apis.io/nomupay/well-known/nomupay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nomupay-well-known.yml
- group: other
  href: https://artifacts.apis.io/nomupay/hosts/nomupay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nomupay-hosts.yml
- group: other
  href: https://artifacts.apis.io/nomupay/vendors/nomupay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nomupay-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nomupay.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://nomupay.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nomupay.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://nomupay.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://nomupay.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nomupay.com/payouts/integration/api-reference
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nomupay.com/
- group: auth
  href: https://artifacts.apis.io/nomupay/security/nomupay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomupay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nomupay.com
created: '2026-12-17'
description: Nomupay provides a unified payment platform offering global acquiring, online payments, payouts, in‑store payments, and a suite of fraud‑risk tools. Their solutions enable businesses to accept local payment methods, manage transactions, and expand into regulated markets worldwide, supporting over 200 alternative payment methods and multiple currencies.
json_schemas:
- name: PostV1PaymentsRequest
  property_count: 2
  slug: nomupay-post-v1-payments-request
jsonld:
- class_count: 1
  name: Nomupay Context
  property_count: 2
  slug: nomupay-context
layout: provider
modified: '2026-12-17'
name: Nomupay
nav: Providers
network: true
overview: 'Nomupay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fintech, Global, and Software-as-a-Service.


  The Nomupay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nomupay''s developer surface includes changelog, support, pricing, engineering blog, API reference, documentation, and 16 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Nomupay API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: nomupay-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 19.5
      score: 21.6
      weight: 0.15
    base: 27.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.2
    catalog_earned_first_party: 0.0
    catalog_gap: 73.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 18.4
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nomupay Domain Security
  slug: nomupay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nomupay
tags:
- Payments
- Fintech
- Global
- Software-as-a-Service
website: https://nomupay.com
---
