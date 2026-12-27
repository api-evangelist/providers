---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Server-to-server JSON API (the Secure Trading Payment Platform / STPP) for card processing and management on the TRU Connect gateway. Supports request types including AUTH, ACCOUNTCHECK, REFUND, SUBSC
  name: Trust Payments Webservices API
  slug: webservices-api
- description: Payout / disbursement capability exposed through the Webservices API, used to send funds out (for example refunds beyond original transactions and supported payout flows) via the STPP JSON interface o
  name: Trust Payments Payouts API
  slug: payouts-api
artifact_total: 7
asyncapis:
- description: ''
  name: Trust Payments Webhooks
  slug: trust-payments-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/trust-payments/plans/trust-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trust-payments-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/trust-payments/security/trust-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trust-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trustpayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.trustpayments.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://help.trustpayments.com/hc/en-us/sections/360005821218-Webservices-API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SecureTrading
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trustpayments.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trustpayments.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.trustpayments.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.trustpayments.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://myst.trustpayments.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustpayments.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustpayments.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.trustpayments.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trustpayments.com/get-started/
- group: operate
  title: ''
  type: Support
  url: https://www.trustpayments.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/trust-payments/authentication/trust-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trust-payments-authentication.yml
- group: design
  href: https://artifacts.apis.io/trust-payments/conventions/trust-payments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trust-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/trust-payments/errors/trust-payments-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/trust-payments-error-codes.yml
- group: build
  href: https://artifacts.apis.io/trust-payments/errors/trust-payments-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/trust-payments-decline-codes.yml
- group: start
  href: https://artifacts.apis.io/trust-payments/sandbox/trust-payments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trust-payments-sandbox.yml
- group: design
  href: https://artifacts.apis.io/trust-payments/lifecycle/trust-payments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trust-payments-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trust-payments/conformance/trust-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trust-payments-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.trustpayments.com/security/
- group: design
  href: https://artifacts.apis.io/trust-payments/asyncapi/trust-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trust-payments-webhooks.yml
- group: build
  href: https://artifacts.apis.io/trust-payments/packages/trust-payments-packages.yml
  title: ''
  type: Packages
  url: packages/trust-payments-packages.yml
- group: build
  href: https://artifacts.apis.io/trust-payments/packages/trust-payments-packages.yml
  title: ''
  type: SDKs
  url: packages/trust-payments-packages.yml
- group: design
  href: https://artifacts.apis.io/trust-payments/components/trust-payments-components.yml
  title: ''
  type: Components
  url: components/trust-payments-components.yml
- group: agent
  href: https://artifacts.apis.io/trust-payments/llms/trust-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trust-payments-llms.txt
- group: commercial
  href: https://artifacts.apis.io/trust-payments/terms/trust-payments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trust-payments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trust-payments/privacy/trust-payments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trust-payments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trust-payments/compliance/trust-payments-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trust-payments-compliance.yml
- group: other
  href: https://artifacts.apis.io/trust-payments/eligibility/trust-payments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trust-payments-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trust-payments/ai-preferences/trust-payments-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trust-payments-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trust-payments/data-license/trust-payments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trust-payments-data-license.yml
created: '2026-07-24'
description: Trust Payments is a London-headquartered payment gateway and processor (formerly Secure Trading / SecureTrading) operating across the United Kingdom, Europe, and the United States. It offers online, in-store point-of-sale, unattended, and mobile card acceptance, acquiring, alternative and local payment methods, tokenisation, recurring billing, payouts, and 3-D Secure authentication through its TRU Connect gateway. The developer surface centres on the Secure Trading Payment Platform (STPP) - a server-to-server JSON Webservices API for processing (AUTH, ACCOUNTCHECK, REFUND, SUBSCRIPTION, TRANSACTIONUPDATE, and TRANSACTIONQUERY), a JWT-authenticated client-side JavaScript Library for PCI-reduced hosted card fields, and mobile SDKs, all documented as reference articles in the Trust Payments help centre with Python, PHP, ReactJS, and Swift libraries published under the SecureTrading GitHub organisation. Trust Payments does not publish a downloadable OpenAPI/Swagger definition; production
  Webservices access requires PCI certification, account approval, and credential (key) exchange, so the surface is documentation-and-SDK driven rather than open self-serve.
finops:
- has_sources: true
  method: derived
  name: Trust Payments Finops
  primary_unit: ''
  service_category: ''
  slug: trust-payments-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Trust Payments
nav: Providers
network: true
overview: 'Trust Payments is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United Kingdom, Payment Gateway, Payment Processing, and Acquiring.


  The Trust Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Trust Payments'' developer surface includes documentation, API reference, pricing, engineering blog, getting-started guide, support, authentication, and 28 more developer resources.'
plans:
- name: Trust Payments Plans Pricing
  plan_count: 0
  slug: trust-payments-plans-pricing
random_paper: 24
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    base: 48.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.17
  coverage:
    artifact_dirs: 29
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 51.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trust-payments/trust-payments-2026-08-17T082454.png
security:
- kind: authentication
  name: Trust Payments Authentication
  slug: trust-payments-authentication
  summary_line: credentials/jwt · 2 schemes
- kind: domain-security
  name: Trust Payments Domain Security
  slug: trust-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trust-payments
tags:
- Payments
- United Kingdom
- Payment Gateway
- Payment Processing
- Acquiring
- Card Payments
- Tokenization
- Subscription
- 3D Secure
- Point-of-Sale
- Webhook
- Payouts
website: https://www.trustpayments.com/
---
