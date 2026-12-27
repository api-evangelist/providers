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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: API for Billease fintech services, offering BNPL and personal loans.
  name: Billease API
  slug: billease-api-2
- baseURL: https://trx-test.billease.ph
  baseurl_source: declared
  description: The Be Store Admin Api API from Billease — 1 operation(s) for be store admin api.
  name: Billease Be Store Admin API
  slug: billease-be-store-admin-api-api
- baseURL: https://trx-test.billease.ph
  baseurl_source: declared
  description: The Be Transactions Api API from Billease — 1 operation(s) for be transactions api.
  name: Billease Be Transactions API
  slug: billease-be-transactions-api-api
- baseURL: https://trx-test.billease.ph
  baseurl_source: declared
  description: The Categories API from Billease — 1 operation(s) for categories.
  name: Billease Categories API
  slug: billease-categories-api
- baseURL: https://trx-test.billease.ph
  baseurl_source: declared
  description: The Products API from Billease — 2 operation(s) for products.
  name: Billease Products API
  slug: billease-products-api
- baseURL: https://trx-test.billease.ph
  baseurl_source: declared
  description: The Trx API from Billease — 4 operation(s) for trx.
  name: Billease Trx API
  slug: billease-trx-api
artifact_total: 17
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://billease.ph/blog/feed.xml
- group: design
  href: https://artifacts.apis.io/billease/rules/billease-rules.yml
  title: ''
  type: Spectral
  url: rules/billease-rules.yml
- group: design
  href: https://artifacts.apis.io/billease/json-ld/billease-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/billease-context.jsonld
- group: design
  href: https://artifacts.apis.io/billease/vocabulary/billease-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/billease-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/billease/data-model/billease-data-model.yml
  title: ''
  type: DataModel
  url: data-model/billease-data-model.yml
- group: design
  href: https://artifacts.apis.io/billease/conformance/billease-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billease-conformance.yml
- group: other
  href: https://artifacts.apis.io/billease/hosts/billease-hosts.yml
  title: ''
  type: Hosts
  url: hosts/billease-hosts.yml
- group: other
  href: https://artifacts.apis.io/billease/vendors/billease-vendors.yml
  title: ''
  type: Vendors
  url: vendors/billease-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://billease.ph/account/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.billease.ph/
- group: auth
  href: https://artifacts.apis.io/billease/security/billease-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billease-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billease.ph
- group: company
  title: ''
  type: Blog
  url: https://billease.ph/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://billease.ph/api/
- group: operate
  title: ''
  type: Support
  url: https://billease.ph/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://billease.ph/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://billease.ph/privacy
- group: commercial
  href: https://artifacts.apis.io/billease/terms/billease-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/billease-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/billease/privacy/billease-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billease-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/billease/data-license/billease-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/billease-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 200
    url: https://billease.ph/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Billease is a Philippine fintech company offering buy‑now‑pay‑later (BNPL) services and personal loans through its mobile app. Founded in 1969 as a rural bank, it now provides installment financing for online shopping, bill payments, and cash loans, targeting over 10 million users. The platform features zero‑interest credit lines, QR‑code payments, and integrates with thousands of merchants across the Philippines, regulated by the Bangko Sentral ng Pilipinas.
image: https://billease.ph/billease_banner.png
json_schemas:
- name: GetBeTransactionsApiPingResponse
  property_count: 4
  slug: billease-get-be-transactions-api-ping-response
- name: GetCategoriesResponse
  property_count: 1
  slug: billease-get-categories-response
- name: PostBeStoreAdminApiProductsSyncRequest
  property_count: 3
  slug: billease-post-be-store-admin-api-products-sync-request
- name: PostBeStoreAdminApiProductsSyncResponse
  property_count: 5
  slug: billease-post-be-store-admin-api-products-sync-response
- name: PostProductsSyncRequest
  property_count: 3
  slug: billease-post-products-sync-request
- name: PostTrxIdIdRequest
  property_count: 3
  slug: billease-post-trx-id-id-request
- name: PostTrxIdIdResponse
  property_count: 3
  slug: billease-post-trx-id-id-response
- name: PostTrxTransactionRequest
  property_count: 8
  slug: billease-post-trx-transaction-request
jsonld:
- class_count: 11
  name: Billease Context
  property_count: 28
  slug: billease-context
layout: provider
modified: '2026-10-06'
name: Billease
nav: Providers
network: true
overview: 'Billease is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Be Store Admin API, Be Transactions API, Categories API, and 3 more. Tagged areas include Company, Fintech, Buy Now Pay Later, Philippines, and Loans.


  The Billease catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Billease''s developer surface includes documentation, engineering blog, API reference, support, and 16 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Billease API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: billease-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 15.1
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: unknown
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/billease/billease-2026-10-11T102202.png
security:
- kind: domain-security
  name: Billease Domain Security
  slug: billease-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: billease
tags:
- Company
- Fintech
- Buy Now Pay Later
- Philippines
- Loans
website: https://billease.ph
---
