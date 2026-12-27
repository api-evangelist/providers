---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Initiate a payment request, redirect the shopper to Coda's hosted payment page, receive the transaction completion notification, and check transaction status. Available as v1.0 (API key per title/coun
  name: Codapay Hosted Payment Page API
  slug: codapay-hosted-payment-page
- description: 'Server-to-server card acquiring: submit a charge, retrieve charge data, calculate tax, handle 3DS, and create refunds. Authenticated with an Authorization header, X-Api-Key and Partner ID over TLS 1.2'
  name: Codapay Direct Card API
  slug: codapay-direct-card-api
- description: Cross-border payout API for disbursing funds to beneficiaries in local currency across markets including Brazil, Colombia, Egypt, India, Indonesia, Mexico, Morocco, Nigeria, Pakistan, Saudi Arabia and
  name: Coda Payout API
  slug: coda-payout-api
- description: 'The publisher-implemented JSON-RPC fulfillment contract Coda calls to deliver purchases made on Codashop and Coda-powered web stores: a Validation API request (verify the player/user id), a Top-Up API'
  name: Codashop and Coda Webstore Fulfillment API
  slug: codashop-fulfillment-api
artifact_total: 12
asyncapis:
- description: ''
  name: Coda Payments Webhooks
  slug: coda-payments-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/coda-payments/plans/coda-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coda-payments-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/coda-payments/security/coda-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coda-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coda.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coda.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coda.co/explore-our-products-and-services.md
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coda.co/codapay/references.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coda.co/codapay/getting-started.md
- group: operate
  title: ''
  type: Support
  url: https://docs.coda.co/references/contact-us.md
- group: company
  title: ''
  type: Blog
  url: https://www.coda.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codapayments
- group: start
  title: ''
  type: SignUp
  url: https://portal.coda.co/signup
- group: start
  title: ''
  type: Login
  url: https://portal.coda.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coda.co/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coda.co/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.coda.co/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coda.co/changelog/2024-codapay-changelog.md
- group: agent
  href: https://artifacts.apis.io/coda-payments/llms/coda-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coda-payments-llms.txt
- group: auth
  href: https://artifacts.apis.io/coda-payments/authentication/coda-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coda-payments-authentication.yml
- group: design
  href: https://artifacts.apis.io/coda-payments/conventions/coda-payments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coda-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/coda-payments/conventions/coda-payments-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coda-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/coda-payments/errors/coda-payments-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coda-payments-error-codes.yml
- group: build
  href: https://artifacts.apis.io/coda-payments/errors/coda-payments-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/coda-payments-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/coda-payments/lifecycle/coda-payments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coda-payments-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.coda.co/codapay/integration-guides/payment-channel-info/payment-channel-update/channel-status.md
- group: operate
  href: https://artifacts.apis.io/coda-payments/changelog/coda-payments-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coda-payments-changelog.yml
- group: start
  href: https://artifacts.apis.io/coda-payments/sandbox/coda-payments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coda-payments-sandbox.yml
- group: design
  href: https://artifacts.apis.io/coda-payments/conformance/coda-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coda-payments-conformance.yml
- group: build
  href: https://artifacts.apis.io/coda-payments/packages/coda-payments-packages.yml
  title: ''
  type: Packages
  url: packages/coda-payments-packages.yml
- group: build
  href: https://artifacts.apis.io/coda-payments/packages/coda-payments-packages.yml
  title: ''
  type: SDKs
  url: packages/coda-payments-packages.yml
- group: design
  href: https://artifacts.apis.io/coda-payments/components/coda-payments-components.yml
  title: ''
  type: Components
  url: components/coda-payments-components.yml
- group: design
  href: https://artifacts.apis.io/coda-payments/data-model/coda-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coda-payments-data-model.yml
- group: design
  href: https://artifacts.apis.io/coda-payments/asyncapi/coda-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coda-payments-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/coda-payments/security/coda-payments-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coda-payments-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.coda.co/policy/coda-payments-vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/coda-payments/security/coda-payments-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coda-payments-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/coda-payments/terms/coda-payments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coda-payments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coda-payments/privacy/coda-payments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coda-payments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coda-payments/compliance/coda-payments-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coda-payments-compliance.yml
- group: other
  href: https://artifacts.apis.io/coda-payments/eligibility/coda-payments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coda-payments-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coda-payments/ai-preferences/coda-payments-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coda-payments-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coda-payments/data-license/coda-payments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coda-payments-data-license.yml
created: '2026-08-02'
description: Coda Payments (trading as Coda, coda.co) is a Singapore-headquartered global Merchant of Record and monetization platform for digital content publishers, game studios and app developers. Its Codapay API lets partners accept 300+ local and global payment methods — cards, e-wallets, direct carrier billing, bank transfer, over-the-counter and vouchers — across 65+ countries and 60 currencies through a single integration, with Coda taking on Merchant of Record responsibility for tax, regulatory compliance, fraud and chargebacks. The developer surface spans the Codapay Hosted Payment Page API (v1.0/v2.0), a Direct Card API for server-to-server card charges with 3DS, hosted client-side components (CodaCard and CodaComponent JS SDKs), a Unity in-app payments SDK, a Refund API, a Payout API for cross-border disbursement, and the Codashop / Coda Webstore fulfillment APIs (validation, top-up, user sync) that publishers implement so Coda can deliver purchased items into their games.
finops:
- has_sources: true
  method: derived
  name: Coda Payments Finops
  primary_unit: transaction
  service_category: ''
  slug: coda-payments-finops
  template: false
image: https://www.coda.co/wp-content/uploads/2024/11/Landscape.jpg
layout: provider
modified: '2026-08-04'
name: Coda Payments
nav: Providers
network: true
overview: 'Coda Payments is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Merchant of Record, Gaming, and Digital Goods.


  The Coda Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Coda Payments'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 34 more developer resources.'
plans:
- name: Coda Payments Plans Pricing
  plan_count: 4
  slug: coda-payments-plans-pricing
- name: Coda Payments Price Estimates
  plan_count: 0
  slug: coda-payments-price-estimates
random_paper: 13
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 19.5
      score: 37.6
      weight: 0.15
    base: 58.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.27
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.0
    catalog_earned_first_party: 12.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 78.6
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 61.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coda-payments/coda-payments-2026-08-07T163530.png
security:
- kind: authentication
  name: Coda Payments Authentication
  slug: coda-payments-authentication
  summary_line: apiKey/http-bearer-jwt/hmac-signature · 9 schemes
- kind: domain-security
  name: Coda Payments Domain Security
  slug: coda-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coda Payments Vulnerability Disclosure
  slug: coda-payments-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Coda Payments Trust Center
  slug: coda-payments-trust-center
  summary_line: PCI DSS Level 1 (claimed on www.coda.co/security; the docs compliance page states SAQ A-EP self-assessment and no independent PCI certification — see conformance/coda-payments-conformance.yml), ISO/IEC 27001:2022 (claimed on www.coda.co/security; the docs compliance page states Coda is currently not certified with ISO 27001)
slug: coda-payments
tags:
- Company
- Payments
- Merchant of Record
- Gaming
- Digital Goods
- Carrier Billing
- Digital Wallet
- Payouts
- Southeast Asia
- Monetization
website: https://www.coda.co/
---
