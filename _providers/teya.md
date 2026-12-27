---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Teya Agentic Access
  operation_count: 42
  slug: teya-agentic-access
  summary_line: 42 operations · 29 acting
api_count: 4
apis:
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: Operations related to capturing pre-authorised transactions.
  name: Teya Captures API
  phrasing_intents:
  - id: captureTransaction
    intent: Capture a pre-authorised transaction
    question: How do I capture a pre-authorised card transaction?
  phrasing_ops: 1
  slug: teya-captures-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: Operations related to dynamic currency conversion
  name: Teya DCC API
  phrasing_intents:
  - id: dccOffer
    intent: Create a Dynamic Currency Conversion offer
    question: Can I get a DCC quote for a cardholder's transaction?
  phrasing_ops: 1
  slug: teya-dcc-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: The ePOS Registration API from Teya — 1 operation(s) for epos registration.
  name: Teya ePOS Registration API
  phrasing_intents:
  - id: register
    intent: Register an ePOS app and get M2M credentials
    question: How do I register my ePOS client so it can get its own machine-to-machine credentials?
  phrasing_ops: 1
  slug: teya-epos-registration-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: APIs exposed for session management
  name: Teya Hosted Checkout API
  phrasing_intents:
  - id: createSessionV2
    intent: Create a hosted checkout session
    question: How do I send a customer to a hosted checkout page to pay?
  - id: getSessionInfoV2
    intent: Get a hosted checkout session
    question: Has the customer finished the hosted checkout session?
  phrasing_ops: 2
  slug: teya-hosted-checkout-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: The '@internal' API from Teya — 2 operation(s) for '@internal'.
  name: Teya '@internal' API
  phrasing_intents:
  - id: getSessionInfoV2
    intent: Get a checkout session's details
    question: What are the details of a checkout session?
  - id: cardTransactions
    intent: Refund a card transaction
    question: How do I refund a card transaction?
  phrasing_ops: 2
  slug: teya-internal-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: The Pay at Table API from Teya — 9 operation(s) for pay at table.
  name: Teya Pay at Table API
  phrasing_intents:
  - id: listTabs
    intent: List tabs at a store
    question: Which tabs are open at a store?
  - id: createTab
    intent: Open a new tab
    question: How do I open a new tab for a group?
  - id: createShowBillIntent
    intent: Show the bill on a terminal
    question: How does the terminal ask to show the bill?
  - id: createPaymentIntent
    intent: Pay a tab
    question: How do I pay a tab?
  - id: pauseTab
    intent: Pause a tab
    question: Can I pause a tab during a split payment?
  - id: createHideBillIntent
    intent: Hide the bill on a terminal
    question: How does the terminal stop showing the bill?
  - id: reportError
    intent: Report an error on a tab
    question: How does the ePOS report a table not found error?
  - id: getBill
    intent: Get the current bill for a tab
    question: What items and totals are on a tab's bill?
  phrasing_ops: 13
  slug: teya-pay-at-table-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: The Payment Requests API from Teya — 4 operation(s) for payment requests.
  name: Teya Payment Requests API
  phrasing_intents:
  - id: createPaymentV3
    intent: Create a payment or refund request
    question: How do I send a card payment from my ePOS to a terminal?
  - id: getPaymentsV2
    intent: List a store's payments and refunds
    question: What payments and refunds has a store processed?
  - id: updatePayment
    intent: Request cancellation of a payment
    question: How do I cancel a payment request that is still pending?
  - id: getPaymentByIdV3
    intent: Follow a payment or refund live
    question: How do I show a customer the live progress of their payment?
  phrasing_ops: 4
  slug: teya-payment-requests-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: Create a receipt print job and fetch its status/events
  name: Teya Print Receipts (ePOS) API
  phrasing_intents:
  - id: createPrintJob
    intent: Print a receipt on the ePOS terminal
    question: How do I send a printed receipt to a store's terminal?
  - id: streamEvents
    intent: Watch a receipt print job's status
    question: Has my receipt been printed yet?
  phrasing_ops: 2
  slug: teya-print-receipts-epos-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: The '@public' API from Teya — 4 operation(s) for '@public'.
  name: Teya '@public' API
  phrasing_intents:
  - id: captureRequest
    intent: Capture a pre-authorized amount
    question: How do I capture a pre-auth once the goods or service are delivered?
  - id: motoTransactions
    intent: Process a mail order or telephone order transaction
    question: How do I take a card payment over the phone or by mail?
  - id: cardTransactions_2
    intent: Process a card-present transaction
    question: How do I process a swipe, dip or tap card transaction?
  - id: cardTransactions_3
    intent: Reverse a transaction
    question: How do I reverse a transaction I already processed?
  phrasing_ops: 4
  slug: teya-public-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: The Refunds API from Teya — 2 operation(s) for refunds.
  name: Teya Refunds API
  phrasing_intents:
  - id: createRefundV2
    intent: Refund a transaction over POSLink V2
    question: How do I refund a card transaction through the POSLink V2 endpoint?
  phrasing_ops: 1
  slug: teya-refunds-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: The Stores API from Teya — 3 operation(s) for stores.
  name: Teya Stores API
  phrasing_intents:
  - id: updateTerminalConfig
    intent: Set a store-wide terminal config
    question: How do I turn on the pin pad on every terminal in a store?
  - id: getStores
    intent: List stores for a merchant
    question: Which stores does a merchant have?
  - id: getTerminalConfigs
    intent: Get a terminal's store configs
    question: What store configurations does a specific terminal have?
  phrasing_ops: 3
  slug: teya-stores-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: The Terminals API from Teya — 1 operation(s) for terminals.
  name: Teya Terminals API
  phrasing_intents:
  - id: getTerminals
    intent: List terminals at a store
    question: Which terminals are connected to my store?
  phrasing_ops: 1
  slug: teya-terminals-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: Token management for saved payment methods
  name: Teya Tokens API
  phrasing_intents:
  - id: deleteToken
    intent: Delete a saved payment token
    question: How do I remove a saved card token so it can't be charged again?
  phrasing_ops: 1
  slug: teya-tokens-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: Transactions
  name: Teya Transactions API
  phrasing_intents:
  - id: processOnlineTransactionV3
    intent: Process an online card transaction
    question: How do I charge a customer's card for a sale online?
  - id: getOnlineTransactionV2
    intent: Get an online transaction
    question: What are the details of a card transaction I processed online?
  - id: refunds
    intent: Refund a transaction
    question: How do I refund a customer's purchase?
  - id: createReceipt
    intent: Generate a digital receipt for a transaction
    question: How do I email a receipt for a sale to the customer?
  phrasing_ops: 4
  slug: teya-transactions-api
- baseURL: https://api.teya.com
  baseurl_source: declared
  description: APIs exposed for pay by link customers
  name: Teya Pay by Link API
  phrasing_intents:
  - id: createPaymentLinkV2
    intent: Create a payment link
    question: How do I send a customer a link to pay me?
  - id: getPaymentLink
    intent: Get a payment link
    question: What are the details of a payment link?
  - id: updatePaymentLink
    intent: Change a payment link's expiry
    question: Can I extend the expiry of a payment link?
  phrasing_ops: 3
  slug: teya-pay-by-link-api
artifact_total: 42
collections:
- collection_type: open
  name: Teya FX Captures API
  slug: open-teya-captures-api
- collection_type: open
  name: Teya FX Captures DCC API
  slug: open-teya-dcc-api
- collection_type: open
  name: Teya FX Captures ePOS Registration API
  slug: open-teya-epos-registration-api
- collection_type: open
  name: Teya FX Captures Hosted Checkout API
  slug: open-teya-hosted-checkout-api
- collection_type: open
  name: Teya FX Captures '@internal' API
  slug: open-teya-internal-api
- collection_type: open
  name: Teya FX Captures Pay at Table API
  slug: open-teya-pay-at-table-api
- collection_type: open
  name: Teya FX Captures PayByLink API
  slug: open-teya-paybylink-api
- collection_type: open
  name: Teya FX Captures Payment Requests API
  slug: open-teya-payment-requests-api
- collection_type: open
  name: Teya FX Captures Print Receipts (ePOS) API
  slug: open-teya-print-receipts-epos-api
- collection_type: open
  name: Teya FX Captures '@public' API
  slug: open-teya-public-api
- collection_type: open
  name: Teya FX Captures Refunds API
  slug: open-teya-refunds-api
- collection_type: open
  name: Teya FX Captures Reversals API
  slug: open-teya-reversals-api
- collection_type: open
  name: Teya FX Captures Stores API
  slug: open-teya-stores-api
- collection_type: open
  name: Teya FX Captures Terminals API
  slug: open-teya-terminals-api
- collection_type: open
  name: Teya FX Captures Tokens API
  slug: open-teya-tokens-api
- collection_type: open
  name: Teya FX Captures Transactions API
  slug: open-teya-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/teya/capabilities/teya-capability-edges.yml
  title: Teya Business Capability Map
  type: CapabilityMap
  url: capabilities/teya-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/teya/plans/teya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teya-plans-pricing.yml
- group: other
  title: ''
  type: Successor
  url: https://www.teya.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/saltpay_stock/
- group: other
  href: https://artifacts.apis.io/teya/overlays/teya-fx-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/teya-fx-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.teya.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.teya.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teya.com/apis/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.teya.com/apis/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.teya.com/apis/developer-portal/configure-application
- group: operate
  title: ''
  type: Support
  url: https://help.teya.com/
- group: company
  title: ''
  type: Blog
  url: https://www.teya.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saltpay
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teya.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.teya.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teya.com/legal/general-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teya.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/teya/authentication/teya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teya-authentication.yml
- group: auth
  href: https://artifacts.apis.io/teya/scopes/teya-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/teya-scopes.yml
- group: design
  href: https://artifacts.apis.io/teya/conventions/teya-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/teya-conventions.yml
- group: design
  href: https://artifacts.apis.io/teya/conventions/teya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teya-conventions.yml
- group: build
  href: https://artifacts.apis.io/teya/packages/teya-packages.yml
  title: ''
  type: SDKs
  url: packages/teya-packages.yml
- group: build
  href: https://artifacts.apis.io/teya/packages/teya-packages.yml
  title: ''
  type: Packages
  url: packages/teya-packages.yml
- group: design
  href: https://artifacts.apis.io/teya/components/teya-components.yml
  title: ''
  type: Components
  url: components/teya-components.yml
- group: start
  href: https://artifacts.apis.io/teya/sandbox/teya-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/teya-sandbox.yml
- group: design
  href: https://artifacts.apis.io/teya/errors/teya-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teya-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teya/lifecycle/teya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teya-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/teya/conformance/teya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teya-conformance.yml
- group: design
  href: https://artifacts.apis.io/teya/data-model/teya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teya-data-model.yml
- group: agent
  href: https://artifacts.apis.io/teya/mcp/teya-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/teya-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teya/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/teya/well-known/teya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teya-well-known.yml
- group: agent
  href: https://artifacts.apis.io/teya/llms/teya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teya-llms.txt
- group: agent
  href: https://artifacts.apis.io/teya/agentic-access/teya-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teya-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/teya/security/teya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teya-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/teya/terms/teya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/teya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/teya/privacy/teya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/teya/eligibility/teya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/teya-eligibility.yml
created: '2026-07-17'
description: 'Teya (formerly SaltPay) is a European payments and business-services provider serving local businesses with card machines, online and in-person card acquiring, a business account, and flexible business funding. Its developer platform exposes REST APIs for the full card-payment lifecycle: Online Payments (Hosted Checkout, PayByLink, e-commerce transactions, captures, refunds, digital receipts, tokens), a Payments Gateway (card-present, MOTO, refunds, captures, reversals), POSLink for cloud terminal control (payment requests, tabs, stores, terminals, ePOS registration, receipt printing), and a Teya FX API for Dynamic Currency Conversion, plus a SOAP-based Settlement API for payout reporting. Authentication is OAuth 2.0 (authorization code and client credentials) against id.teya.com, write operations support Idempotency-Key, and first-party SDKs cover web (Teya Blocks) and Android/iOS point-of-sale.'
finops:
- has_sources: true
  method: derived
  name: Teya Finops
  primary_unit: ''
  service_category: ''
  slug: teya-finops
  template: true
image: https://www.teya.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Teya
nav: Providers
network: true
overview: 'Teya publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Captures API, DCC API, ePOS Registration API, and 12 more. Tagged areas include Company, Payments, Payment Processing, Card Acquiring, and Online Payments.


  The Teya catalog on APIs.io includes 1 Spectral governance ruleset.


  Teya''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Teya Plans Pricing
  plan_count: 1
  slug: teya-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Teya API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 11
  slug: teya-rules
scopes:
- name: Teya Scopes
  scope_count: 2
  slug: teya-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 19.5
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.28
  coverage:
    artifact_dirs: 37
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 56.7
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 66.7
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/teya/teya-2026-08-17T082330.png
security:
- kind: authentication
  name: Teya Authentication
  slug: teya-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Teya Domain Security
  slug: teya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Take a card-present pre-authorization and capture it
  slug: teya-card-present-preauth-capture
  url: https://artifacts.apis.io/teya/skills/teya-card-present-preauth-capture.md
- name: Offer Dynamic Currency Conversion at checkout
  slug: teya-dcc-offer
  url: https://artifacts.apis.io/teya/skills/teya-dcc-offer.md
- name: Accept an online payment with Teya Hosted Checkout
  slug: teya-hosted-checkout
  url: https://artifacts.apis.io/teya/skills/teya-hosted-checkout.md
- name: Create and manage a Teya PayByLink payment link
  slug: teya-pay-by-link
  url: https://artifacts.apis.io/teya/skills/teya-pay-by-link.md
slug: teya
tags:
- Company
- Payments
- Payment Processing
- Card Acquiring
- Online Payments
- Point-of-Sale
- E-Commerce
- Fintech
- Merchant Services
- Europe
- Card Machines
- Business Accounts
website: https://www.teya.com/
---
