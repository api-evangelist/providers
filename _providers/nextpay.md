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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.partners.nextpay.world
  baseurl_source: declared
  description: NextPay core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: NextPay core API
  slug: core-api
- baseURL: https://api.partners.nextpay.world
  baseurl_source: declared
  description: NextPay tutorials API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: NextPay tutorials API
  slug: tutorials-api
- baseURL: https://api.partners.nextpay.world
  baseurl_source: declared
  description: NextPay use cases API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: NextPay use cases API
  slug: use-cases-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/nextpay/rules/nextpay-rules.yml
  title: ''
  type: Spectral
  url: rules/nextpay-rules.yml
- group: design
  href: https://artifacts.apis.io/nextpay/json-ld/nextpay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nextpay-context.jsonld
- group: design
  href: https://artifacts.apis.io/nextpay/vocabulary/nextpay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nextpay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nextpay/data-model/nextpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nextpay-data-model.yml
- group: design
  href: https://artifacts.apis.io/nextpay/conformance/nextpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nextpay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nextpay/llms/nextpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextpay-llms.txt
- group: auth
  href: https://artifacts.apis.io/nextpay/well-known/nextpay-help-nextpay-world-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nextpay-help-nextpay-world-security.txt
- group: agent
  href: https://artifacts.apis.io/nextpay/well-known/nextpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nextpay-well-known.yml
- group: other
  href: https://artifacts.apis.io/nextpay/hosts/nextpay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nextpay-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextpay/vendors/nextpay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nextpay-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.nextpay.ph/hc/nextpay-help-center/en/categories/intercom-collection-8074597
- group: docs
  title: ''
  type: APIReference
  url: https://api.partners.nextpay.world/v2/docs
- group: auth
  href: https://artifacts.apis.io/nextpay/security/nextpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nextpay.ph
- group: company
  title: ''
  type: Blog
  url: https://nextpay.ph/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.nextpay.world/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nextpay.world/
- group: start
  title: ''
  type: Login
  url: https://app.nextpay.world/
- group: company
  title: ''
  type: Newsroom
  url: https://nextpay.ph/press
- group: commercial
  title: ''
  type: Pricing
  url: https://nextpay.ph/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nextpay.ph/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nextpay.ph
- group: operate
  title: ''
  type: Support
  url: https://help.nextpay.world
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nextpay.ph/legal/terms-of-use
coverage:
  checked: '2026-12-23'
  detail: Documentation site is Docusaurus rendered HTML with no OpenAPI/Swagger spec discovered.
  evidence:
  - status: 200
    url: https://developers.nextpay.world/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: NextPay is BSP-regulated payment infrastructure for Philippine businesses and platforms, covering payouts, invoicing, collections, and embedded payment workflows. It offers products like NextPayout, NextInvoice, NextCollect, and NextAPI, serving the Philippines market with compliance and integration capabilities.
image: https://nextpay.ph/og-image.png
json_schemas:
- name: GetV2HealthResponse
  property_count: 1
  slug: nextpay-get-v2-health-response
- name: GetV2LedgerAccountsAccountidResponse
  property_count: 2
  slug: nextpay-get-v2-ledger-accounts-accountid-response
- name: GetV2MerchantsResponse
  property_count: 1
  slug: nextpay-get-v2-merchants-response
- name: PostV1PayoutsRequest
  property_count: 6
  slug: nextpay-post-v1-payouts-request
- name: PostV2PaymentIntentsRequest
  property_count: 3
  slug: nextpay-post-v2-payment-intents-request
- name: PostV2PaymentIntentsResponse
  property_count: 2
  slug: nextpay-post-v2-payment-intents-response
- name: PostV2PayoutRequestsRequest
  property_count: 7
  slug: nextpay-post-v2-payout-requests-request
jsonld:
- class_count: 7
  name: Nextpay Context
  property_count: 16
  slug: nextpay-context
layout: provider
modified: '2026-12-23'
name: NextPay
nav: Providers
network: true
overview: 'NextPay is listed with 3 APIs on the [APIs.io](https://apis.io/) network: core API, tutorials API, and use cases API. Tagged areas include Payments, Payroll, Invoicing, Collection, and Dashboards.


  The NextPay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NextPay''s developer surface includes getting-started guide, API reference, engineering blog, documentation, pricing, support, and 18 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: NextPay API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 1
  slug: nextpay-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    base: 37.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.78
  coverage:
    artifact_dirs: 15
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 27.0
    developer_ergonomics: 44.2
    discoverability: 91.1
    operational_transparency: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NextPay Domain Security
  slug: nextpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nextpay
tags:
- Payments
- Payroll
- Invoicing
- Collection
- Dashboards
- Philippines
website: https://nextpay.ph
---
