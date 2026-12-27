---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Cellulant Agentic Access
  operation_count: 8
  slug: cellulant-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 3
apis:
- baseURL: https://api.tingg.africa
  baseurl_source: spec
  description: Acknowledge successful or partial payments back to the platform.
  name: Cellulant Acknowledgement API
  phrasing_intents:
  - id: acknowledgePayment
    intent: Acknowledge a checkout transaction
    question: How do I tell Tingg the checkout transaction was delivered?
  phrasing_ops: 1
  slug: cellulant-acknowledgement-api
- baseURL: https://api.tingg.africa
  baseurl_source: spec
  description: OAuth 2.0 access token issuance for Tingg API calls.
  name: Cellulant Authentication API
  phrasing_intents:
  - id: requestAccessToken
    intent: Get an access token for Tingg API calls
    question: How do I get a bearer token to call the Tingg API?
  phrasing_ops: 1
  slug: cellulant-authentication-api
- baseURL: https://api.tingg.africa
  baseurl_source: spec
  description: Host-to-host checkout flow for merchant-controlled UX.
  name: Cellulant Custom Checkout API
  phrasing_intents:
  - id: initiateCustomCheckout
    intent: Start a host-to-host checkout
    question: How do I collect a mobile money payment through my own checkout form?
  - id: initiateChargeRequest
    intent: Push a charge for an initiated checkout
    question: How do I send the USSD prompt for a customer after the checkout form?
  - id: queryRequestStatus
    intent: Check a checkout or charge request
    question: Has the customer paid for the checkout I started?
  phrasing_ops: 3
  slug: cellulant-custom-checkout-api
- baseURL: https://api.tingg.africa
  baseurl_source: spec
  description: Outbound SMS notifications and OTPs.
  name: Cellulant Engagement API
  phrasing_intents:
  - id: sendEngagement
    intent: Send an SMS notification
    question: How do I send a one-time password to a customer by SMS?
  phrasing_ops: 1
  slug: cellulant-engagement-api
- baseURL: https://api.tingg.africa
  baseurl_source: spec
  description: Create hosted checkout sessions returning short and long URLs.
  name: Cellulant Express Checkout API
  phrasing_intents:
  - id: createExpressCheckout
    intent: Create a hosted checkout session
    question: How do I collect a payment from a customer in Kenya through a hosted checkout?
  phrasing_ops: 1
  slug: cellulant-express-checkout-api
- baseURL: https://api.tingg.africa
  baseurl_source: spec
  description: Post payouts, queries, validations, balances, and refunds.
  name: Cellulant Payments API
  phrasing_intents:
  - id: postPayment
    intent: Send a payment to a mobile money wallet or bank account
    question: How do I pay a customer's mobile money wallet with a single global call?
  phrasing_ops: 1
  slug: cellulant-payments-api
arazzos:
- description: Initiate a custom checkout, send the customer an OTP by SMS, then push the charge request.
  name: Cellulant Charge with OTP Notification
  slug: cellulant-charge-with-otp-notification-workflow
- description: Read the float balance, then disburse a payout only when the platform authenticated the balance query.
  name: Cellulant Check Balance and Payout
  slug: cellulant-check-balance-and-payout-workflow
- description: Raise an Express Checkout, poll status until paid, then acknowledge delivery back to the platform.
  name: Cellulant Checkout, Poll, and Acknowledge
  slug: cellulant-checkout-poll-and-acknowledge-workflow
- description: Create an Express Checkout, then text the customer the short payment URL over Tingg Engage.
  name: Cellulant Checkout with SMS Notification
  slug: cellulant-checkout-with-sms-notification-workflow
- description: Host-to-host flow — authenticate, initiate a custom checkout, push the charge prompt, then poll until the payment resolves.
  name: Cellulant Custom Checkout, Charge, and Poll
  slug: cellulant-custom-checkout-charge-and-poll-workflow
- description: Authenticate, raise a Tingg Express Checkout, then poll the request status until the payment settles.
  name: Cellulant Express Checkout and Poll Status
  slug: cellulant-express-checkout-and-poll-status-workflow
- description: Fetch the outstanding bill for an account, then settle it with a Beep payout.
  name: Cellulant Get Bill and Pay
  slug: cellulant-get-bill-and-pay-workflow
- description: Disburse a payout, query its outcome, and reverse it with a refund when the payout did not succeed.
  name: Cellulant Payout, Query, and Refund
  slug: cellulant-payout-query-and-refund-workflow
- description: Disburse a payout, then poll the Beep platform with queryPayment until the payout reaches a terminal state.
  name: Cellulant Post Payout and Query Status
  slug: cellulant-post-payout-and-query-status-workflow
- description: Validate the destination account, then post a mobile money or bank payout through the Beep platform.
  name: Cellulant Validate and Post Payout
  slug: cellulant-validate-and-post-payout-workflow
artifact_total: 42
collections:
- collection_type: postman
  name: Cellulant Tingg Checkout API
  slug: postman-cellulant-checkout-api
- collection_type: postman
  name: Cellulant Tingg Engage API
  slug: postman-cellulant-engage-api
- collection_type: postman
  name: Cellulant Tingg Payouts API
  slug: postman-cellulant-payouts-api
- collection_type: open
  name: Cellulant Tingg Checkout Acknowledgement API
  slug: open-cellulant-acknowledgement-api
- collection_type: open
  name: Cellulant Tingg Checkout Acknowledgement Authentication API
  slug: open-cellulant-authentication-api
- collection_type: open
  name: Cellulant Tingg Checkout API
  slug: open-cellulant-checkout-api
- collection_type: open
  name: Cellulant Tingg Checkout Acknowledgement Custom Checkout API
  slug: open-cellulant-custom-checkout-api
- collection_type: open
  name: Cellulant Tingg Engage API
  slug: open-cellulant-engage-api
- collection_type: open
  name: Cellulant Tingg Checkout Acknowledgement Engagement API
  slug: open-cellulant-engagement-api
- collection_type: open
  name: Cellulant Tingg Checkout Acknowledgement Express Checkout API
  slug: open-cellulant-express-checkout-api
- collection_type: open
  name: Cellulant Tingg Checkout Acknowledgement Payments API
  slug: open-cellulant-payments-api
- collection_type: open
  name: Cellulant Tingg Payouts API
  slug: open-cellulant-payouts-api
common:
- group: design
  href: https://artifacts.apis.io/cellulant/rules/cellulant-rules.yml
  title: ''
  type: Spectral
  url: rules/cellulant-rules.yml
- group: design
  href: https://artifacts.apis.io/cellulant/rules/cellulant-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cellulant-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cellulant/data-model/cellulant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cellulant-data-model.yml
- group: start
  href: https://artifacts.apis.io/cellulant/sandbox/cellulant-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cellulant-sandbox.yml
- group: build
  href: https://artifacts.apis.io/cellulant/errors/cellulant-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/cellulant-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/cellulant/errors/cellulant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cellulant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cellulant/conformance/cellulant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cellulant-conformance.yml
- group: other
  href: https://artifacts.apis.io/cellulant/hosts/cellulant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellulant-hosts.yml
- group: build
  href: https://artifacts.apis.io/cellulant/integrations/cellulant-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cellulant-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cellulant/vendors/cellulant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cellulant-vendors.yml
- group: build
  href: https://artifacts.apis.io/cellulant/packages/cellulant-packages.yml
  title: ''
  type: Packages
  url: packages/cellulant-packages.yml
- group: other
  href: https://artifacts.apis.io/cellulant/capabilities/cellulant-capability-edges.yml
  title: Cellulant Business Capability Map
  type: CapabilityMap
  url: capabilities/cellulant-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cellulant.io/news-room/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cellulant.io/feed/
- group: agent
  href: https://artifacts.apis.io/cellulant/agentic-access/cellulant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cellulant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cellulant/security/cellulant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellulant-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cellulant/authentication/cellulant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cellulant-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cellulant/overview
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-charge-with-otp-notification-workflow.yml
  title: Cellulant Charge with OTP Notification
  type: Arazzo
  url: arazzo/cellulant-charge-with-otp-notification-workflow.yml
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-check-balance-and-payout-workflow.yml
  title: Cellulant Check Balance and Payout
  type: Arazzo
  url: arazzo/cellulant-check-balance-and-payout-workflow.yml
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-checkout-poll-and-acknowledge-workflow.yml
  title: Cellulant Checkout, Poll, and Acknowledge
  type: Arazzo
  url: arazzo/cellulant-checkout-poll-and-acknowledge-workflow.yml
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-checkout-with-sms-notification-workflow.yml
  title: Cellulant Checkout with SMS Notification
  type: Arazzo
  url: arazzo/cellulant-checkout-with-sms-notification-workflow.yml
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-custom-checkout-charge-and-poll-workflow.yml
  title: Cellulant Custom Checkout, Charge, and Poll
  type: Arazzo
  url: arazzo/cellulant-custom-checkout-charge-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-express-checkout-and-poll-status-workflow.yml
  title: Cellulant Express Checkout and Poll Status
  type: Arazzo
  url: arazzo/cellulant-express-checkout-and-poll-status-workflow.yml
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-get-bill-and-pay-workflow.yml
  title: Cellulant Get Bill and Pay
  type: Arazzo
  url: arazzo/cellulant-get-bill-and-pay-workflow.yml
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-payout-query-and-refund-workflow.yml
  title: Cellulant Payout, Query, and Refund
  type: Arazzo
  url: arazzo/cellulant-payout-query-and-refund-workflow.yml
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-post-payout-and-query-status-workflow.yml
  title: Cellulant Post Payout and Query Status
  type: Arazzo
  url: arazzo/cellulant-post-payout-and-query-status-workflow.yml
- group: design
  href: https://artifacts.apis.io/cellulant/arazzo/cellulant-validate-and-post-payout-workflow.yml
  title: Cellulant Validate and Post Payout
  type: Arazzo
  url: arazzo/cellulant-validate-and-post-payout-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.cellulant.io
- group: other
  title: ''
  type: Product
  url: https://tingg.africa
- group: start
  title: ''
  type: Portal
  url: https://developer.tingg.africa
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tingg.africa
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tingg.africa/docs/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tingg.africa/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tingg.africa/docs/checkout-v3-getting-started
- group: start
  title: ''
  type: Sandbox
  url: https://app.sandbox.tingg.africa
- group: start
  title: ''
  type: Signup
  url: https://app.sandbox.tingg.africa
- group: commercial
  title: ''
  type: Pricing
  url: https://tingg.africa/pricing/
- group: other
  title: ''
  type: Checkout
  url: https://tingg.africa/checkout/
- group: other
  title: ''
  type: Payouts
  url: https://tingg.africa/payouts/
- group: other
  title: ''
  type: PaymentGateway
  url: https://tingg.africa/payment-gateway/
- group: other
  title: ''
  type: PaymentPages
  url: https://tingg.africa/payment-pages/
- group: other
  title: ''
  type: PaymentInfrastructure
  url: https://www.cellulant.io/business-offerings/payment-infrastructure/
- group: company
  title: ''
  type: Blog
  url: https://www.cellulant.io/category/blog/
- group: company
  title: ''
  type: Blog
  url: https://tingg.africa/blog/
- group: company
  title: ''
  type: Press
  url: https://www.cellulant.io/category/press-release/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CellulantCorp
- group: build
  title: PHP SDK
  type: SDKs
  url: https://packagist.org/packages/tingg/checkout
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/Tingg/
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://www.npmjs.com/package/@tingg-sdk/checkout
- group: build
  title: .NET SDK
  type: SDKs
  url: https://www.nuget.org/packages/Tingg.Checkout.Net
- group: build
  title: JavaScript Checkout Library
  type: SDKs
  url: https://cdn.cellulant.africa/js/tingg-checkout-library.js
- group: build
  title: Express Checkout PHP Client (source)
  type: SDKs
  url: https://github.com/CellulantCorp/Express-Checkout-PHP-Client
- group: build
  title: Express Checkout Python (source)
  type: SDKs
  url: https://github.com/CellulantCorp/express-checkout-python
- group: build
  title: Express Checkout Node.js (source)
  type: SDKs
  url: https://github.com/CellulantCorp/express-checkout-nodejs
- group: build
  title: Express Checkout C# (source)
  type: SDKs
  url: https://github.com/CellulantCorp/express-checkout-c-sharp
- group: build
  title: Tingg WooCommerce Payment Gateway
  type: Plugin
  url: https://github.com/CellulantCorp/cellulant-tingg-payment-gateway
- group: build
  title: Tingg WordPress Plugin (WordPress.org)
  type: Plugin
  url: https://wordpress.org/plugins/cellulant-tingg-checkout/
- group: build
  title: Mula WordPress Plugin
  type: Plugin
  url: https://github.com/CellulantCorp/mula-wordpress-plugin
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/cellulant
- group: company
  title: ''
  type: Careers
  url: https://www.cellulant.io/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.cellulant.io/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cellulant.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cellulant.io/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/cellulant/plans/cellulant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cellulant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cellulant/rate-limits/cellulant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cellulant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cellulant/finops/cellulant-finops.yml
  title: ''
  type: FinOps
  url: finops/cellulant-finops.yml
- group: design
  href: https://artifacts.apis.io/cellulant/vocabulary/cellulant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cellulant-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cellulant/rules/cellulant-rules.yml
  title: ''
  type: SpectralRules
  url: rules/cellulant-rules.yml
created: '2026-05-24'
description: 'Cellulant is a pan-African payments platform headquartered in Nairobi, Kenya, operating across 35 African countries. Its flagship product Tingg is a single API that lets businesses collect online and offline payments, disburse to mobile money wallets and bank accounts, vend airtime and data, pay bills, and engage customers by SMS — interoperably across 350+ banks, mobile network operators, and card networks. Cellulant processes more than 4.5 million transactions per day for over 2,000 enterprise merchants and powers payments for ~220 million consumers. The Tingg platform exposes three primary developer-facing surfaces: Tingg Checkout 3.0 (Express, Custom and Direct Card), Tingg Payouts (the Beep global JSON endpoint), and Tingg Engage (transactional SMS). Cellulant ships official SDKs for PHP, Python, Node.js, .NET, JavaScript, plus a WooCommerce plugin.'
examples:
- key_count: 2
  name: Cellulant Create Express Checkout Example
  slug: cellulant-create-express-checkout-example
- key_count: 2
  name: Cellulant Post Payment Example
  slug: cellulant-post-payment-example
- key_count: 2
  name: Cellulant Send Engagement Example
  slug: cellulant-send-engagement-example
finops:
- has_sources: true
  method: derived
  name: Cellulant Finops
  primary_unit: ''
  service_category: ''
  slug: cellulant-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cellulant.png
json_schemas:
- name: Tingg Express Checkout Request
  property_count: 17
  slug: cellulant-checkout-request
- name: Tingg Payout Packet
  property_count: 14
  slug: cellulant-payout-packet
jsonld:
- class_count: 0
  name: Cellulant Context
  property_count: 4
  slug: cellulant-context
layout: provider
modified: '2026-10-06'
name: Cellulant
nav: Providers
network: true
overview: 'Cellulant publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Acknowledgement API, Authentication API, Custom Checkout API, and 3 more. Tagged areas include Payments, Mobile Money, Checkout, Payouts, and Disbursements.


  The Cellulant catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Cellulant''s developer surface includes sandbox, engineering blog, authentication, developer portal, documentation, getting-started guide, signup flow, and 62 more developer resources.'
plans:
- name: Cellulant Plans Pricing
  plan_count: 1
  slug: cellulant-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: Cellulant Rate Limits
  slug: cellulant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cellulant — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cellulant-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Cellulant API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 4
  slug: cellulant-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.3
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.0
    catalog_earned_first_party: 8.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 67.4
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 15.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cellulant/cellulant-2026-08-17T083356.png
security:
- kind: authentication
  name: Cellulant Authentication
  slug: cellulant-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Cellulant Domain Security
  slug: cellulant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cellulant
tags:
- Payments
- Mobile Money
- Checkout
- Payouts
- Disbursements
- Africa
- Pan-African
- Fintech
- Bank Transfers
- Cards
- Airtime
- Bill Payments
- SMS
- OTP
- Tingg
website: https://www.cellulant.io
---
