---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: The core REST API to process payments from customers across multiple payment methods including credit and debit cards, bank transfers (BLIK, EPS, iDEAL, Interac e-Transfer, ACH, SEPA), cash vouchers (
  name: Paysafe Payments API
  slug: paysafe-payments-api
- description: The 3D Secure v2 API provides strong customer authentication (SCA) for card transactions in line with PSD2 mandates. Merchants can initiate device fingerprinting and authentication flows, look up auth
  name: Paysafe 3D Secure API
  slug: paysafe-3ds-api
- description: A REST API for creating and managing recurring payment plans and customer subscriptions. Merchants define billing plans (interval, amount, currency) and subscribe customers to them. Supports full CRUD
  name: Paysafe Payment Scheduler API
  slug: paysafe-payment-scheduler-api
- description: A REST API that allows platforms and payment facilitators to create white-labelled merchant onboarding experiences. Supports creating, updating, and submitting merchant applications, uploading support
  name: Paysafe Applications API
  slug: paysafe-applications-api
- description: A REST API enabling platforms to embed digital wallet functionality directly into their products. Customers can add funds, spend, withdraw, and manage virtual and physical prepaid cards. Supports card
  name: Paysafe Embedded Wallets API
  slug: paysafe-embedded-wallets-api
- description: The PaysafeCard REST API enables online merchants to accept PaysafeCard prepaid voucher payments, payouts, and refunds. PaysafeCard is a global prepaid payment method available in 43+ countries, using
  name: PaysafeCard REST API
  slug: paysafe-paysafecard-api
- description: A REST API for payment facilitators to onboard sub-merchants for payment processing capabilities. Enables platforms acting as PayFacs to manage sub-merchant accounts under their master merchant accoun
  name: Paysafe PayFac Sub-merchant API
  slug: paysafe-payfac-submerchant-api
- description: A compliance API that screens prospective sub-merchants against the Mastercard MATCH Pro and Visa terminated merchant databases before onboarding. Helps payment facilitators identify high-risk merchan
  name: Paysafe Merchant Termination Inquiry API
  slug: paysafe-merchant-termination-inquiry-api
- description: A value-added REST API providing foreign exchange rate data to support multi-currency payment processing and dynamic currency conversion. Used in conjunction with the Payments API to present pricing t
  name: Paysafe FX Rates API
  slug: paysafe-fx-rates-api
artifact_total: 39
common:
- group: company
  title: ''
  type: Blog
  url: https://www.paysafe.com/us-en/paysafegroup/news/
- group: auth
  href: https://artifacts.apis.io/paysafe/security/paysafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paysafe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paysafe.com
- group: start
  title: ''
  type: Portal
  url: https://developer.paysafe.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.paysafe.com/en/api-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paysafe.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.paysafe.com/en/support/reference-information/documentation-changelog/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.paysafe.com/en/support/reference-information/rest-api-architecture/
- group: other
  title: ''
  type: Dashboard
  url: https://merchant.paysafe.com/portal
- group: start
  title: ''
  type: Sandbox
  url: https://merchant.test.paysafe.com/portal/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paysafe.com/en/paysafegroup/comprehensive-privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.paysafe.com/en/information/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paysafegroup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paysafecard
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/paysafecard/api-documentation
- group: commercial
  href: https://artifacts.apis.io/paysafe/plans/paysafe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paysafe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paysafe/rate-limits/paysafe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paysafe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paysafe/finops/paysafe-finops.yml
  title: ''
  type: FinOps
  url: finops/paysafe-finops.yml
- group: other
  href: https://artifacts.apis.io/paysafe/privacy/paysafe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paysafe-privacy-policy.yml
created: '2026-06-13'
description: Paysafe is an integrated payment platform providing businesses with REST APIs for online payments, digital wallets, prepaid cards, pay-by-cash processing, and merchant account management. The platform supports a broad range of payment methods including credit and debit cards, ACH/SEPA direct debit, alternative payment methods, PaysafeCash, PaysafeCard vouchers, and embedded digital wallet solutions. Paysafe specializes in high-risk and regulated industries and offers white-label merchant onboarding, 3D Secure authentication, recurring payment scheduling, and FX rates for global commerce.
features:
- Single REST API integration for 100+ payment methods globally
- Supports cards, ACH, SEPA, BACS, EFT, iDEAL, BLIK, and more bank transfers
- PaysafeCash and PaysafeCard prepaid/cash-based payment methods
- Digital wallets including Apple Pay, Google Pay, PayPal, Skrill, Neteller, Venmo
- Crypto on-ramp for purchasing cryptocurrencies with fiat via Skrill
- 3D Secure v2 (PSD2 SCA compliant) authentication
- Recurring payment scheduling and subscription management
- White-label merchant onboarding via Applications API
- PayFac sub-merchant management and MATCH Pro screening
- Embedded digital wallet with prepaid card issuance (virtual and physical)
- Mobile wallet tokenization (Google Pay, Apple Pay, Samsung Pay)
- FX rates and multi-currency support
- Webhook notifications for transaction events
- Basic Access Authorization using Base64-encoded API key
- Test environment at api.test.paysafe.com
- Shopify and WooCommerce integrations available
- React Native, iOS, and Android mobile SDKs
- Server-side SDKs for Java and PHP
finops:
- has_sources: true
  method: generated
  name: Paysafe Finops
  primary_unit: transaction
  service_category: Payments
  slug: paysafe-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paysafe.png
layout: provider
modified: '2026-10-06'
name: Paysafe
nav: Providers
network: true
overview: 'Paysafe is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Digital Wallet, Prepaid Cards, Financial Services, and Fintech.


  Paysafe''s developer surface includes engineering blog, developer portal, documentation, changelog, authentication, sandbox, and 13 more developer resources.'
plans:
- name: Paysafe Plans Pricing
  plan_count: 5
  slug: paysafe-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Paysafe Rate Limits
  slug: paysafe-rate-limits
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 19.5
      score: 11.5
      weight: 0.15
    base: 27.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 78.6
    operational_transparency: 26.2
  previous_composite: 26.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paysafe/paysafe-2026-06-20T191509.png
security:
- kind: domain-security
  name: Paysafe Domain Security
  slug: paysafe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paysafe
tags:
- Payments
- Digital Wallet
- Prepaid Cards
- Financial Services
- Fintech
- High-Risk Payments
use_cases:
- description: Accept payments across credit cards, debit cards, bank transfers, vouchers, and digital wallets through a single Payments API integration on web or mobile.
  name: Online Payment Acceptance
- description: Enable customers without bank accounts or cards to pay with PaysafeCash at retail locations or with PaysafeCard prepaid vouchers purchased at convenience stores.
  name: Pay-by-Cash and Vouchers
- description: Create subscription plans and manage customer billing cycles with the Payment Scheduler API for SaaS, media, and membership businesses.
  name: Recurring Billing and Subscriptions
- description: Build white-label merchant onboarding flows using the Applications API for PayFac and ISO platforms managing hundreds or thousands of sub-merchants.
  name: Platform Merchant Onboarding
- description: Embed digital wallets with stored value, prepaid card issuance, and crypto on-ramp into consumer apps and fintech platforms via the Embedded Wallets API.
  name: Embedded Wallet as a Service
- description: Process payments for high-risk and regulated industries (gaming, crypto, adult) with Paysafe's specialized risk and compliance infrastructure.
  name: High-Risk Merchant Processing
- description: Accept payments in 43+ countries using local payment methods and the FX Rates API for dynamic currency conversion and transparent pricing.
  name: International and Multi-Currency Commerce
- description: Add PSD2-compliant strong customer authentication to card transactions with the 3DS API, reducing fraud liability for EU and UK merchants.
  name: 3D Secure Authentication
website: https://www.paysafe.com
---
