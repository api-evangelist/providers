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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Swish API provides payment request, refunds, payouts, QR codes, merchant simulator, and recurring payments.
  name: Swish API
  slug: swish-api
- baseURL: https://mss.cpc.getswish.net
  baseurl_source: declared
  description: 'Swish API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Swish API
  slug: swish-payments-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/swish-payments/capabilities/swish-payments-capability-edges.yml
  title: Swish Business Capability Map
  type: CapabilityMap
  url: capabilities/swish-payments-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/swish-payments/rules/swish-payments-rules.yml
  title: ''
  type: Spectral
  url: rules/swish-payments-rules.yml
- group: design
  href: https://artifacts.apis.io/swish-payments/json-ld/swish-payments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swish-payments-context.jsonld
- group: design
  href: https://artifacts.apis.io/swish-payments/vocabulary/swish-payments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swish-payments-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/swish-payments/data-model/swish-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swish-payments-data-model.yml
- group: operate
  href: https://artifacts.apis.io/swish-payments/changelog/swish-payments-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swish-payments-changelog.yml
- group: design
  href: https://artifacts.apis.io/swish-payments/conformance/swish-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swish-payments-conformance.yml
- group: other
  href: https://artifacts.apis.io/swish-payments/hosts/swish-payments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swish-payments-hosts.yml
- group: other
  href: https://artifacts.apis.io/swish-payments/vendors/swish-payments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swish-payments-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.swish.nu/
- group: auth
  href: https://artifacts.apis.io/swish-payments/security/swish-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swish-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swish.nu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.swish.nu/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.swish.nu/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developer.swish.nu/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.swish.nu/documentation/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.swish.nu/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swish.nu/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swish.nu/privacy
coverage:
  checked: '2026-11-16'
  detail: The API reference page is rendered JavaScript with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://developer.swish.nu/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Swish is a Swedish mobile payment service operated by Getswish AB. It enables instant person‑to‑person and business payments using a phone number linked to a bank account, with authentication via Mobile BankID. Since 2012, over 8.9 million Swedes use Swish for everyday transactions, recurring payments, QR‑code scans, and charity donations. The service is free for private users and offers paid plans for merchants.
image: https://images.ctfassets.net/zrqoyh8r449h/33N8GraMj56ferebJm77PJ/0879fc43eba958df4ebb7bc389130920/mobilerpabord__1_.jpg?w=1200&h=675&fit=thumb
json_schemas:
- name: GetApiV1RefundsIdResponse
  property_count: 16
  slug: swish-payments-get-api-v1-refunds-id-response
- name: GetSwishResponse
  property_count: 17
  slug: swish-payments-get-swish-response
- name: PostApiV1PayoutsRequest
  property_count: 15
  slug: swish-payments-post-api-v1-payouts-request
- name: PostRecurringMerchantV1PaymentsSinglePaymentidRequest
  property_count: 7
  slug: swish-payments-post-recurring-merchant-v1-payments-single-paymentid-request
- name: PostSwishCpcapiApiV1PayoutsRequest2
  property_count: 11
  slug: swish-payments-post-swish-cpcapi-api-v1-payouts-request2
- name: PostV1PrefilledRequest
  property_count: 13
  slug: swish-payments-post-v1-prefilled-request
jsonld:
- class_count: 41
  name: Swish Payments Context
  property_count: 64
  slug: swish-payments-context
layout: provider
modified: '2026-11-16'
name: Swish
nav: Providers
network: true
overview: 'Swish is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Mobile, Fintech, Sweden, and Person-to-Person.


  The Swish catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Swish''s developer surface includes changelog, documentation, API reference, getting-started guide, support, and 14 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Swish API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 4
  slug: swish-payments-rules
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 19.5
      score: 8.3
      weight: 0.15
    base: 19.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.91
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swish Domain Security
  slug: swish-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: swish-payments
tags:
- Payments
- Mobile
- Fintech
- Sweden
- Person-to-Person
website: https://swish.nu/
---
