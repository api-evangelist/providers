---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: EBANX Agentic Access
  operation_count: 29
  slug: ebanx-agentic-access
  summary_line: 29 operations · 18 acting
api_count: 3
apis:
- baseURL: https://api.ebanxpay.com
  baseurl_source: declared
  description: Tokenize cards on EBANX so PAN never touches merchant servers, and refresh CVVs on stored tokens before high-risk reuse. Reusable tokens power one-click checkout, subscriptions, and stored-card flows.
  name: EBANX Tokenization API
  phrasing_intents:
  - id: createCardToken
    intent: Tokenize a card
    question: How do I tokenize a card to reuse it for future charges?
  - id: setTokenCVV
    intent: Attach a CVV to a card token
    question: How do I add a fresh CVV to a card token before a high-risk charge?
  phrasing_ops: 2
  slug: ebanx-tokenization-api
- baseURL: https://api.ebanxpay.com
  baseurl_source: declared
  description: Quote current FX rates between a merchant pricing currency (typically USD or EUR) and EBANX market currencies, and mint a short-lived FX token to lock a rate so a quoted price is honored when the unde
  name: EBANX FX API
  phrasing_intents:
  - id: getExchangeRate
    intent: Get the current FX rate for a country
    question: What is the current exchange rate between my pricing currency and the local currency of a given country?
  - id: getFxToken
    intent: Lock an FX rate with an FX token
    question: Can I lock an exchange rate so my quoted price isn't hurt by FX swings?
  phrasing_ops: 2
  slug: ebanx-fx-api
- description: 'Signed HTTP POST callbacks delivered to a merchant-configured Notification URL whenever a payment, refund, chargeback, or Pix MED return request changes state. Each callback carries the EBANX hash so '
  name: EBANX Payment Notifications
  slug: ebanx-notifications
- baseURL: https://api.ebanxpay.com
  baseurl_source: declared
  description: The PaymentPage API from EBANX — 1 operation(s) for paymentpage.
  name: EBANX PaymentPage API
  phrasing_intents:
  - id: createPaymentPageRequest
    intent: Create a hosted payment page
    question: How do I send a customer to a hosted checkout to pay?
  phrasing_ops: 1
  slug: ebanx-paymentpage-api
- baseURL: https://api.ebanxpay.com
  baseurl_source: declared
  description: The Payments API from EBANX — 12 operation(s) for payments.
  name: EBANX Payments API
  phrasing_intents:
  - id: createDirectPayment
    intent: Create a direct payment for a local method
    question: How do I accept a Pix, Boleto or OXXO payment from a customer in Latin America?
  - id: capturePayment
    intent: Capture a pre-authorized card payment
    question: How do I capture a card payment that was authorized but not yet settled?
  - id: queryPayment
    intent: Check a payment's status
    question: Has a customer's payment been captured yet?
  - id: cancelPayment
    intent: Cancel an unpaid or authorized payment
    question: How do I cancel a payment before it is captured?
  - id: refundPayment
    intent: Refund a paid transaction
    question: How do I refund a customer's paid transaction?
  - id: refundOrCancelPayment
    intent: Cancel or refund a payment
    question: What happens if I refund a payment that hasn't been captured yet?
  - id: listInstallmentsPlan
    intent: List installment plans for a card
    question: Which installment plans are available for a card in a given country?
  - id: lookupCardBin
    intent: Look up a card BIN
    question: Which bank and country issued a card with a given BIN?
  phrasing_ops: 12
  slug: ebanx-payments-api
- baseURL: https://api.ebanxpay.com
  baseurl_source: declared
  description: The Payouts API from EBANX — 12 operation(s) for payouts.
  name: EBANX Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Create a payout to a payee
    question: How do I send a payout to a payee's bank account or e-wallet?
  - id: commitPayout
    intent: Commit a created payout for settlement
    question: How do I confirm and release a payout I already created?
  - id: cancelPayout
    intent: Cancel an uncommitted payout
    question: Can I cancel a payout before it settles?
  - id: retrievePayout
    intent: Check a payout's status and settlement details
    question: Has my payout been settled yet?
  - id: searchPayouts
    intent: Search payout payouts
    question: Which payouts have gone out to payees in a given date range?
  - id: simulatePayout
    intent: Estimate fees and FX for a payout
    question: What fees and FX rate would apply to a payout?
  - id: attachPayoutInvoice
    intent: Attach an invoice to a payout
    question: Can I attach a tax invoice to a payout?
  - id: getPayoutBalance
    intent: Check the payout balance in each currency
    question: How much money is available for payouts in each currency?
  phrasing_ops: 12
  slug: ebanx-payouts-api
artifact_total: 37
asyncapis:
- description: EBANX sends HTTP POST callbacks to a merchant-configured Notification URL whenever a payment changes state — approved, pending, cancelled, refunded, or chargeback. Each request includes a digital sign
  name: EBANX Payment Notifications
  slug: ebanx-notifications-asyncapi
collections:
- collection_type: open
  name: EBANX FX API
  slug: open-ebanx-fx-api
- collection_type: open
  name: EBANX Pay-in Direct API
  slug: open-ebanx-pay-in-direct-api
- collection_type: open
  name: EBANX Payment Page API
  slug: open-ebanx-payment-page-api
- collection_type: open
  name: EBANX FX PaymentPage API
  slug: open-ebanx-paymentpage-api
- collection_type: open
  name: EBANX FX Payments API
  slug: open-ebanx-payments-api
- collection_type: open
  name: EBANX Payout API
  slug: open-ebanx-payout-api
- collection_type: open
  name: EBANX FX Payouts API
  slug: open-ebanx-payouts-api
- collection_type: open
  name: EBANX FX Tokenization API
  slug: open-ebanx-tokenization-api
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tamojuno
- group: commercial
  href: https://artifacts.apis.io/ebanx/plans/ebanx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ebanx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ebanx/rate-limits/ebanx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ebanx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ebanx/finops/ebanx-finops.yml
  title: ''
  type: FinOps
  url: finops/ebanx-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ebanx.com/en/insights/
- group: other
  href: https://artifacts.apis.io/ebanx/capabilities/ebanx-capability-edges.yml
  title: EBANX Business Capability Map
  type: CapabilityMap
  url: capabilities/ebanx-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://ebanx.com
- group: agent
  href: https://artifacts.apis.io/ebanx/agentic-access/ebanx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ebanx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ebanx/security/ebanx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ebanx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ebanx/security/ebanx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebanx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ebanx/authentication/ebanx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ebanx-authentication.yml
created: '2026-05-24'
description: EBANX is a Brazil-founded payments processor specializing in pay-in, payout, and cross-border payments for Latin America and other emerging markets. The EBANX API ecosystem covers Pay-in (Direct API, Payment Page, Payment Link, Drop-in), Payouts (local and cross-border), Foreign Exchange, Card Tokenization, and signed Payment Notifications across 19+ countries including Brazil, Mexico, Colombia, Chile, Argentina, Peru, Ecuador, Bolivia, Uruguay, Paraguay, Costa Rica, Guatemala, Panama, Dominican Republic, India, the Philippines, Kenya, Nigeria, South Africa, and Egypt. EBANX is best known for connecting global merchants to local payment methods like Pix, Pix Automatico, Boleto, OXXO, SPEI, PSE, Efecty, PagoEfectivo, Nequi, Mercado Pago, NuPay, PicPay, and dozens of others, plus an expanding recurring-payments product on top of alternative payment methods.
examples:
- key_count: 2
  name: EBANX Create Direct Payment Card Example
  slug: ebanx-create-direct-payment-card-example
- key_count: 2
  name: EBANX Create Direct Payment Pix Example
  slug: ebanx-create-direct-payment-pix-example
- key_count: 2
  name: EBANX Create Payout Example
  slug: ebanx-create-payout-example
- key_count: 3
  name: EBANX Payment Notification Example
  slug: ebanx-payment-notification-example
finops:
- has_sources: false
  method: generated
  name: EBANX Finops
  primary_unit: ''
  service_category: ''
  slug: ebanx-finops
  template: true
image: https://www.ebanx.com/static/images/ebanx-symbol-yellow.svg
json_schemas:
- name: EBANX Card Token
  property_count: 5
  slug: ebanx-card-token
- name: EBANX Payment
  property_count: 14
  slug: ebanx-payment
- name: EBANX Payout
  property_count: 13
  slug: ebanx-payout
- name: EBANX Refund
  property_count: 8
  slug: ebanx-refund
json_structures:
- name: EBANX Payment Structure
  property_count: 13
  slug: ebanx-payment-structure
- name: EBANX Payout Structure
  property_count: 13
  slug: ebanx-payout-structure
jsonld:
- class_count: 35
  name: Ebanx Context
  property_count: 0
  slug: ebanx-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ebanx.com over HTTP; 2 tools listed.
  name: EBANX MCP Server
  slug: ebanx
modified: '2026-10-06'
name: EBANX
nav: Providers
network: true
overview: 'EBANX publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Tokenization API, FX API, Payment Notifications, and 3 more. Tagged areas include Payments, Pay-In, Payouts, Foreign Exchange, and Tokenization.


  The EBANX catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  EBANX''s developer surface includes engineering blog, authentication, and 9 more developer resources.'
plans:
- name: EBANX Plans Pricing
  plan_count: 2
  slug: ebanx-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: EBANX Rate Limits
  slug: ebanx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: EBANX — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: ebanx-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: EBANX — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ebanx-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: EBANX API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: ebanx-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 19.5
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.96
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.5
    catalog_earned_first_party: 0.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 67.6
    developer_ergonomics: 30.2
    discoverability: 65.0
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ebanx/ebanx-2026-06-20T180446.png
security:
- kind: authentication
  name: EBANX Authentication
  slug: ebanx-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: EBANX Domain Security
  slug: ebanx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: EBANX Trust Center
  slug: ebanx-trust-center
  summary_line: ISO 27001
slug: ebanx
tags:
- Payments
- Pay-In
- Payouts
- Foreign Exchange
- Tokenization
- Latin America
- Emerging Markets
- Pix
- Boleto
- OXXO
- SPEI
- PSE
- Cross-Border
- Webhook
- Cross-Border Payments
- Billing
- Subscription
- Boleto Pix
- Credit Cards
- Marketplace
- Payment Split
- Banking as a Service
- Digital Account
- Brazil
- Fintech
- EBANX
website: https://ebanx.com
---
