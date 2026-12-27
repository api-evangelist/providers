---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Paytm Agentic Access
  operation_count: 3
  slug: paytm-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Core server-to-server payment initiation and status APIs. Generates transaction tokens, processes payments across UPI, cards, netbanking, and wallet, and exposes transaction-status retrieval. Requests
  name: Paytm Payments API
  slug: payments
- description: Initiates full and partial refunds against settled or unsettled Paytm transactions and exposes refund status retrieval. Supports instant refund flows for eligible payment methods.
  name: Paytm Refunds API
  slug: refunds
- description: Returns settlement reports and merchant payout cycles for transactions collected through Paytm, including settlement IDs, UTRs, and per-order breakdowns for reconciliation.
  name: Paytm Settlement API
  slug: settlement
- description: Creates and manages recurring payment subscriptions and mandates across cards, UPI AutoPay, and netbanking e-mandates. Supports plan creation, subscription activation, renewal charging, and cancellati
  name: Paytm Subscriptions API
  slug: subscriptions
- description: Auto-debit mandate APIs for recurring collections, enabling merchants to register, authenticate, and debit customer accounts on a schedule under RBI's e-mandate framework.
  name: Paytm Auto-Debit API
  slug: auto-debit
- description: Authorize and later capture or release card holds. Used for travel, hospitality, and rental flows that need to block funds before final settlement.
  name: Paytm Pre-Auth API
  slug: pre-auth
- description: Generate shareable payment links for collection over email, SMS, WhatsApp, or social channels. Supports expiry, partial payments, and callback notifications on completion.
  name: Paytm Payment Links API
  slug: payment-links
- description: Card tokenization service compliant with RBI guidelines. Exchanges raw card PANs for network or issuer tokens that merchants can store and use for repeat charging and CVV-less flows.
  name: Paytm Token Gateway API
  slug: token-gateway
- description: Returns available bank offers, instant discounts, no-cost EMI plans, and EMI subvention metadata for the customer's card or netbanking option at checkout.
  name: Paytm Bank Offers / EMI API
  slug: bank-offers
- description: Lists, retrieves, and responds to chargebacks and disputes raised against merchant transactions, including evidence upload and status tracking.
  name: Paytm Disputes / Chargeback API
  slug: disputes
- description: Generates per-order dynamic UPI / Bharat QR codes for in-store and contactless collection, with order-linked status callbacks.
  name: Paytm Dynamic QR API
  slug: dynamic-qr
- description: Server-to-server notification posted to a merchant-configured URL when a transaction reaches a terminal state. Includes signed payload with transaction, refund, or subscription event details.
  name: Paytm Status Notification Webhook
  slug: webhook
- description: Native Android SDK that hosts the Paytm payment experience inside the merchant app, supporting UPI, cards, netbanking, wallet, and Paytm Postpaid in a single flow.
  name: Paytm All-in-One SDK (Android)
  slug: all-in-one-sdk-android
- description: Native iOS SDK that hosts the Paytm payment experience inside the merchant app across all supported payment methods.
  name: Paytm All-in-One SDK (iOS)
  slug: all-in-one-sdk-ios
- description: Browser JavaScript checkout that renders the Paytm payment page in two steps - server-side token creation followed by client-side invocation of the hosted checkout overlay.
  name: Paytm JS Checkout
  slug: js-checkout
- baseURL: https://securegw.paytm.in
  baseurl_source: declared
  description: The Payments API from Paytm — 2 operation(s) for payments.
  name: Paytm Payments API
  phrasing_intents:
  - id: initiateTransaction
    intent: Start a payment transaction
    question: How do I start a payment transaction and get a txnToken for the checkout SDK?
  - id: processTransaction
    intent: Process a payment transaction
    question: How do I complete a payment after the customer chooses a payment mode?
  phrasing_ops: 2
  slug: paytm-payments-api
- baseURL: https://securegw.paytm.in
  baseurl_source: declared
  description: The Refunds API from Paytm — 1 operation(s) for refunds.
  name: Paytm Refunds API
  phrasing_intents:
  - id: initiateRefund
    intent: Refund a completed transaction
    question: How do I refund a customer's completed Paytm transaction?
  phrasing_ops: 1
  slug: paytm-refunds-api
artifact_total: 27
collections:
- collection_type: open
  name: Paytm Payment Gateway Payments API
  slug: open-paytm-payments-api
- collection_type: open
  name: Paytm Payment Gateway Payments Refunds API
  slug: open-paytm-refunds-api
- collection_type: open
  name: Paytm Payment Gateway API
  slug: open-paytm
common:
- group: other
  href: https://artifacts.apis.io/paytm/capabilities/paytm-capability-edges.yml
  title: Paytm Business Capability Map
  type: CapabilityMap
  url: capabilities/paytm-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/paytm/plans/paytm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paytm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paytm/rate-limits/paytm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paytm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paytm/finops/paytm-finops.yml
  title: ''
  type: FinOps
  url: finops/paytm-finops.yml
- group: agent
  href: https://artifacts.apis.io/paytm/agentic-access/paytm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paytm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paytm/security/paytm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paytm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paytm/authentication/paytm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paytm-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://business.paytm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://business.paytm.com/docs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paytm
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Paytm-Payments
- group: agent
  title: ''
  type: LlmsText
  url: https://paytm.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://business.paytm.com/blog
created: '2026-05-23'
description: Paytm (One97 Communications) is India's leading digital payments and financial services company. Through Paytm for Business it operates a wide catalogue of payment APIs covering online payment gateway, UPI, payment links, subscriptions, auto-debit, pre-auth, refunds, settlement, payouts, token gateway, bank offers, EMI, disputes, and in-store retail solutions (Dynamic QR, EDC, Point-of-Sale). Backend integrations are exposed via REST APIs at the secure gateway (securegw.paytm.in), with first-party Android, iOS, Flutter, React Native, and Web JS / Custom Checkout / JS Elements SDKs, and server SDKs for S2S checksum-signed flows.
finops:
- has_sources: false
  method: generated
  name: Paytm Finops
  primary_unit: ''
  service_category: API
  slug: paytm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paytm.png
layout: provider
modified: '2026-05-23'
name: Paytm
nav: Providers
network: true
overview: 'Paytm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Payments API, Refunds API, and 15 more. Tagged areas include Payments, Payment Gateway, UPI, Payouts, and Subscription.


  The Paytm catalog on APIs.io includes 1 Spectral governance ruleset.


  Paytm''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 9 more developer resources.'
plans:
- name: Paytm Plans Pricing
  plan_count: 1
  slug: paytm-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Paytm Rate Limits
  slug: paytm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Paytm API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: paytm-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.26
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paytm/paytm-2026-06-20T191508.png
security:
- kind: authentication
  name: Paytm Authentication
  slug: paytm-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Paytm Domain Security
  slug: paytm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: paytm
tags:
- Payments
- Payment Gateway
- UPI
- Payouts
- Subscription
- Refunds
- Settlement
- QR
- EDC
- Fintech
- India
website: https://business.paytm.com/
---
