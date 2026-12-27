---
access_model:
  confidence: high
  label: Paid — €0.06 per transaction + €18/year; PREPROD sandbox on request (up to 2 weeks), production keys after contract
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.bancontact.com/en/professional/our-solutions/integrated-solution
  - https://docs.bancontactpro.com/guides/general/gettingstarted052025v4
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://merchant.api.bancontact.net
  baseurl_source: declared
  description: The Callback to Merchants API from Bancontact — 1 operation(s) for callback to merchants.
  name: Bancontact Callback to Merchants API
  phrasing_intents:
  - id: callback
    intent: Receive payment status changes
    question: How does Bancontact notify me when a payment succeeds or fails?
  phrasing_ops: 1
  slug: bancontact-callback-to-merchants-api
- baseURL: https://merchant.api.bancontact.net
  baseurl_source: declared
  description: The Merchant Acknowledge API from Bancontact — 1 operation(s) for merchant acknowledge.
  name: Bancontact Merchant Acknowledge API
  phrasing_intents:
  - id: merchant-acknowledge
    intent: Acknowledge a payment callback
    question: How does a merchant confirm a Bancontact payment callback was received?
  phrasing_ops: 1
  slug: bancontact-merchant-acknowledge-api
- baseURL: https://merchant.api.bancontact.net
  baseurl_source: declared
  description: The Merchant Endpoints API from Bancontact — 4 operation(s) for merchant endpoints.
  name: Bancontact Merchant Endpoints API
  phrasing_intents:
  - id: merchant-get-payment
    intent: Get a payment
    question: What are the details of a specific Bancontact payment?
  - id: cancel_payment
    intent: Cancel a payment
    question: How do I cancel a payment that hasn't been identified yet?
  - id: search
    intent: Search payments
    question: Which payments were made to my profile this week?
  - id: create
    intent: Create a payment
    question: How do I create a new payment for a customer?
  - id: create_static_qr_payment
    intent: Create a static QR payment
    question: How do I create a static QR code payment for a point of sale?
  phrasing_ops: 5
  slug: bancontact-merchant-endpoints-api
- baseURL: https://merchant.api.bancontact.net
  baseurl_source: declared
  description: The Payments API from Bancontact — 2 operation(s) for payments.
  name: Bancontact Payments API
  phrasing_intents:
  - id: createRefund
    intent: Refund a Bancontact payment
    question: How do I refund a Bancontact payment back to the debtor?
  - id: getRefundById
    intent: Get a Bancontact refund
    question: What is the status of a refund I already requested?
  phrasing_ops: 2
  slug: bancontact-payments-api
- baseURL: https://merchant.api.bancontact.net
  baseurl_source: declared
  description: The payoutList API from Bancontact — 1 operation(s) for payoutlist.
  name: Bancontact Payout List API
  phrasing_intents:
  - id: getPayoutList
    intent: List payouts for reconciliation
    question: Are there any payouts waiting to be reconciled?
  phrasing_ops: 1
  slug: bancontact-payoutlist-api
- baseURL: https://merchant.api.bancontact.net
  baseurl_source: declared
  description: The payoutPayments API from Bancontact — 1 operation(s) for payoutpayments.
  name: Bancontact Payout Payments API
  phrasing_intents:
  - id: getPayments
    intent: List payments for reconciliation
    question: Which payments were paid out in a given period?
  phrasing_ops: 1
  slug: bancontact-payoutpayments-api
- baseURL: https://merchant.api.bancontact.net
  baseurl_source: declared
  description: The payoutRefunds API from Bancontact — 1 operation(s) for payoutrefunds.
  name: Bancontact Payout Refunds API
  phrasing_intents:
  - id: getRefunds
    intent: List payout refunds
    question: Which refunds were issued on a particular payout?
  phrasing_ops: 1
  slug: bancontact-payoutrefunds-api
- baseURL: https://merchant.api.bancontact.net
  baseurl_source: declared
  description: The Refunds API from Bancontact — 1 operation(s) for refunds.
  name: Bancontact Refunds API
  phrasing_intents:
  - id: create-refund
    intent: Get the debtor's IBAN for a refund
    question: Which IBAN should I transfer a refund to for a successful payment?
  phrasing_ops: 1
  slug: bancontact-refunds-api
artifact_total: 39
asyncapis:
- description: ''
  name: Bancontact Callbacks Webhooks
  slug: bancontact-callbacks-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bancontact/capabilities/bancontact-capability-edges.yml
  title: Bancontact Business Capability Map
  type: CapabilityMap
  url: capabilities/bancontact-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bancontact/overlays/bancontact-payment-v3-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bancontact-payment-v3-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bancontact/overlays/bancontact-payment-refund-service-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bancontact-payment-refund-service-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bancontact/overlays/bancontact-merchant-reconciliation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bancontact-merchant-reconciliation-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bancontact/authentication/bancontact-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bancontact-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bancontact/security/bancontact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bancontact-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bancontactcompany/
- group: company
  title: Bancontact
  type: Website
  url: https://www.bancontact.com/
- group: docs
  title: Bancontact Pro Developer Portal
  type: Documentation
  url: https://docs.bancontactpro.com/
- group: design
  href: https://artifacts.apis.io/bancontact/rules/bancontact-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bancontact-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bancontact/vocabulary/bancontact-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bancontact-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/bancontact/json-ld/bancontact-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bancontact-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.bancontact.com/partners
- group: agent
  title: Provider-published llms.txt
  type: LLMsTxt
  url: https://docs.bancontactpro.com/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bancontactpro.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bancontactpro.com/apis/merchant-payment.openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bancontactpro.com/guides/general/gettingstarted052025v4
- group: operate
  title: Developer FAQ
  type: FAQ
  url: https://docs.bancontactpro.com/guides/general/faq
- group: operate
  title: Professional contact (+32 2 793 01 43); dev support devsupport@bancontact.com
  type: Support
  url: https://www.bancontact.com/en/professional/contact
- group: operate
  title: Merchant FAQ
  type: HelpCenter
  url: https://www.bancontact.com/en/faq?audience=professional
- group: commercial
  title: €0.06 per transaction + €18/year per account, excl. VAT
  type: Pricing
  url: https://www.bancontact.com/en/professional/our-solutions/integrated-solution
- group: start
  title: Bancontact Pro merchant portal (Keycloak SSO)
  type: Login
  url: https://portal.bancontactpro.com/
- group: start
  title: How to set up the Bancontact Pro integrated solution
  type: SignUp
  url: https://www.bancontact.com/en/professional/start/integrated-solution
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bancontact.com/en/privacy-statement-and-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bancontact.com/en/privacy-statement-and-terms-conditions
- group: company
  title: News
  type: Blog
  url: https://www.bancontact.com/en/news
- group: auth
  title: SEPA compliance + interchange/service fee disclosures
  type: Compliance
  url: https://www.bancontact.com/en/professional/legal-and-administrative-specifications
- group: agent
  href: https://artifacts.apis.io/bancontact/llms/bancontact-llms.txt
  title: Saved verbatim copy of docs.bancontactpro.com/llms.txt
  type: LLMsTxt
  url: llms/bancontact-llms.txt
- group: build
  href: https://artifacts.apis.io/bancontact/packages/bancontact-packages.yml
  title: No first-party SDK; community packages + legacy Payconiq JWS utilities recorded, none official
  type: Packages
  url: packages/bancontact-packages.yml
- group: agent
  href: https://artifacts.apis.io/bancontact/well-known/bancontact-well-known.yml
  title: 'Two served documents: Redocly platform OAuth metadata on the docs host (platform-authored, MCP endpoints 404) and the merchant-portal Keycloak OIDC discovery; no security.txt / api-catalog / agent card on any host'
  type: WellKnown
  url: well-known/bancontact-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bancontact/mcp/bancontact-mcp.yml
  title: Derived candidate tool list only — no MCP server exists (deployment.mode none)
  type: X-MCPServerCandidate
  url: mcp/bancontact-mcp.yml
- group: design
  href: https://artifacts.apis.io/bancontact/conformance/bancontact-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bancontact-conformance.yml
- group: design
  href: https://artifacts.apis.io/bancontact/errors/bancontact-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bancontact-problem-types.yml
- group: build
  href: https://artifacts.apis.io/bancontact/errors/bancontact-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/bancontact-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/bancontact/lifecycle/bancontact-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bancontact-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bancontact/lifecycle/bancontact-lifecycle.yml
  title: Dated PREPROD-first migration notices (payconiq.com → pay.bancontact.net from 2026-05-11); no Sunset/Deprecation headers
  type: Deprecation
  url: lifecycle/bancontact-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/bancontact/sandbox/bancontact-sandbox.yml
  title: PREPROD environment + PREPROD Bancontact Pay app + published KBC test cards
  type: Sandbox
  url: sandbox/bancontact-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bancontact/conventions/bancontact-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bancontact-conventions.yml
- group: design
  href: https://artifacts.apis.io/bancontact/conventions/bancontact-conventions.yml
  title: Idempotency-Key required on createRefund only — coverage partial (1 of 6 writes)
  type: Idempotency
  url: conventions/bancontact-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bancontact/changelog/bancontact-changelog.yml
  title: Dated History sections embedded in each OpenAPI bundle
  type: ChangeLog
  url: changelog/bancontact-changelog.yml
- group: design
  href: https://artifacts.apis.io/bancontact/data-model/bancontact-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bancontact-data-model.yml
- group: design
  href: https://artifacts.apis.io/bancontact/asyncapi/bancontact-callbacks-webhooks.yml
  title: JWS-signed payment status callbacks; no AsyncAPI published
  type: Webhooks
  url: asyncapi/bancontact-callbacks-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bancontact/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bancontact/plans/bancontact-plans-pricing.yml
  title: €0.06 per transaction + €18/year, searched from bancontact.com
  type: Plans
  url: plans/bancontact-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bancontact/rate-limits/bancontact-rate-limits.yml
  title: 429 documented, no numeric limits or headers published (limit_count 0)
  type: RateLimits
  url: rate-limits/bancontact-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bancontact/finops/bancontact-finops.yml
  title: ''
  type: FinOps
  url: finops/bancontact-finops.yml
- group: other
  href: https://artifacts.apis.io/bancontact/compliance/bancontact-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bancontact-compliance.yml
created: '2025-01-01'
description: 'Bancontact Company nv/sa (formerly Bancontact Payconiq Company) operates Belgium''s national debit card scheme and the Bancontact Pro merchant acceptance service (the rebranded Payconiq merchant platform). The Bancontact Pro developer portal publishes three OpenAPI 3.1 contracts on merchant.api.bancontact.net: the Payment V3 API (create, search, cancel and acknowledge QR/deeplink/checkout payments, with JWS-signed status callbacks), the Payment Refund Service API (idempotent refunds against SUCCEEDED payments) and the Merchant Reconciliation API (D+1 payouts, payments and refunds). Merchants authenticate with per-product API keys and ES256 detached JWS signatures verified against public JWKS endpoints, test end-to-end in a PREPROD environment with published test cards, and pay €0.06 per transaction plus €18 per year.'
features:
- description: Accept Bancontact debit card payments in e-commerce checkouts.
  name: Online Payments
- description: Generate QR codes for in-store and contactless payment acceptance.
  name: QR Code Payments
- description: Payconiq by Bancontact app integration for mobile checkout.
  name: Mobile App Payments
- description: Real-time payment status notifications via webhook callbacks.
  name: Webhooks
- description: Programmatic refund processing for completed transactions.
  name: Refunds
- description: EUR-denominated payments with Belgian bank account settlement.
  name: Multi-currency
- description: Mobile deep links to open the Payconiq app directly from merchant checkout.
  name: Deep Links
finops:
- has_sources: true
  method: derived
  name: Bancontact Finops
  primary_unit: transaction
  service_category: ''
  slug: bancontact-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bancontact.png
integrations:
- description: Accept Bancontact via Adyen payment gateway.
  name: Adyen
- description: Accept Bancontact via Computop payment platform.
  name: Computop
- description: Access Bancontact via PPRO's local payment method network.
  name: PPRO
- description: Accept Bancontact via Stripe payment infrastructure.
  name: Stripe
- description: Accept Bancontact via Mollie payment service.
  name: Mollie
- description: Accept Bancontact via MultiSafepay payment gateway.
  name: MultiSafepay
jsonld:
- class_count: 0
  name: Bancontact Context
  property_count: 18
  slug: bancontact-context
layout: provider
modified: '2026-09-17'
name: Bancontact
nav: Providers
network: true
overview: 'Bancontact publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Callback to Merchants API, Merchant Acknowledge API, Merchant Endpoints API, and 5 more. Tagged areas include Banking, Belgium, Debit Cards, E-Commerce, and Fintech.


  The Bancontact catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bancontact''s developer surface includes authentication, documentation, API reference, getting-started guide, FAQ, support, pricing, and 40 more developer resources.'
plans:
- name: Bancontact Plans Pricing
  plan_count: 3
  slug: bancontact-plans-pricing
- name: Bancontact Price Estimates
  plan_count: 0
  slug: bancontact-price-estimates
random_paper: 13
rate_limits:
- limit_count: 0
  name: Bancontact Rate Limits
  slug: bancontact-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 12
  extends: []
  name: Bancontact API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 6
  slug: bancontact-spectral-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.0
  coverage:
    artifact_dirs: 35
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 41.7
    contract_quality: 72.2
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 63.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bancontact/bancontact-2026-06-20T172938.png
security:
- kind: authentication
  name: Bancontact Authentication
  slug: bancontact-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Bancontact Domain Security
  slug: bancontact-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Accept a QR / deeplink payment
  slug: bancontact-accept-qr-payment
  url: https://artifacts.apis.io/bancontact/skills/bancontact-accept-qr-payment.md
- name: Reconcile payouts
  slug: bancontact-reconcile-payouts
  url: https://artifacts.apis.io/bancontact/skills/bancontact-reconcile-payouts.md
- name: Refund a payment
  slug: bancontact-refund-payment
  url: https://artifacts.apis.io/bancontact/skills/bancontact-refund-payment.md
- name: Verify and acknowledge a payment callback
  slug: bancontact-verify-callback
  url: https://artifacts.apis.io/bancontact/skills/bancontact-verify-callback.md
slug: bancontact
tags:
- Banking
- Belgium
- Debit Cards
- E-Commerce
- Fintech
- Payments
- QR Codes
- Refunds
- Reconciliation
- Mobile Payments
use_cases:
- description: Accept Bancontact as a local Belgian payment method at checkout.
  name: E-Commerce Checkout
- description: In-store and restaurant QR code payment acceptance.
  name: QR Code POS
- description: Integrate Bancontact into iOS and Android apps.
  name: Mobile In-App Payments
- description: Payment links and QR codes for invoicing and B2C collections.
  name: Invoice Payments
- description: Recurring payment collection from Belgian consumers.
  name: Subscription Billing
website: https://www.bancontact.com/
---
