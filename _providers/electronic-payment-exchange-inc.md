---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EPX card-not-present and card-present payment processing surface — Hosted Checkout, Hosted Pay Page, Browser Post API, and the North EPX Custom Pay REST API — handling sales, authorizations, captures,
  name: EPX Payments API
  slug: epx-payments-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/electronic-payment-exchange-inc/security/electronic-payment-exchange-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electronic-payment-exchange-inc-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.north.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.north.com/products/online/epx-hosted-checkout/integration-guide
- group: docs
  title: ''
  type: APIReference
  url: https://developer.north.com/supplemental-resources/epx-data-dictionary/transaction-request-fields
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.north.com/products/online/epx-hosted-checkout/integration-guide
- group: company
  title: ''
  type: Blog
  url: https://developer.north.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.epx.com/contact
- group: start
  title: ''
  type: Login
  url: https://websuite.epx.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epx.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.paymentshub.com/
- group: design
  href: https://artifacts.apis.io/electronic-payment-exchange-inc/lifecycle/electronic-payment-exchange-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/electronic-payment-exchange-inc-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/electronic-payment-exchange-inc/authentication/electronic-payment-exchange-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/electronic-payment-exchange-inc-authentication.yml
- group: agent
  href: https://artifacts.apis.io/electronic-payment-exchange-inc/llms/electronic-payment-exchange-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electronic-payment-exchange-inc-llms.txt
created: '2026-07-17'
description: Electronic Payment Exchange (EPX) is a full-stack, PCI-compliant payments platform that has processed card, ACH, and alternative payments for merchants and banks across the United States, Canada, Europe, Latin America, and the Caribbean for more than forty years. Now part of North (North American Bancard), EPX combines the roles of ISO, merchant acquirer, gateway, and front-end and back-end processor under one contract. Its BRIC technology issues a unique token for every transaction so cardholder data never touches the merchant environment. Developers integrate through EPX Hosted Checkout, the Hosted Pay Page, the Browser Post API, and the North EPX Custom Pay REST API, all documented on the North Developer portal, supporting sales, authorizations, captures, refunds, voids, recurring billing, and batch settlement with EMV, tokenization, and encryption throughout.
image: https://www.epx.com/app/default/assets/addons/default/epx/epx_theme-theme/resources/853506e8a63744c7bc743bafcdf8072d.gif?v=1784398777
layout: provider
modified: '2026-07-19'
name: Electronic payment Exchange Inc
nav: Providers
network: true
overview: 'Electronic payment Exchange Inc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Payment Processing, Merchant Acquiring, and Payment Gateway.


  Electronic payment Exchange Inc''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 19.5
      score: 10.5
      weight: 0.15
    base: 19.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/electronic-payment-exchange-inc/electronic-payment-exchange-inc-2026-10-11T184459.png
security:
- kind: authentication
  name: Electronic payment Exchange Inc Authentication
  slug: electronic-payment-exchange-inc-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Electronic payment Exchange Inc Domain Security
  slug: electronic-payment-exchange-inc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: electronic-payment-exchange-inc
tags:
- Company
- Payments
- Payment Processing
- Merchant Acquiring
- Payment Gateway
- Tokenization
- Credit Card Processing
- ACH
- Fintech
website: https://developer.north.com/
---
