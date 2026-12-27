---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Helcim Agentic Access
  operation_count: 48
  slug: helcim-agentic-access
  summary_line: 48 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.helcim.com/v2
  baseurl_source: declared
  description: The ACH Payment API from Helcim — 8 operation(s) for ach payment.
  name: Helcim ACH Payment API
  phrasing_intents:
  - id: ach-withdraw
    intent: Withdraw funds from a customer's bank account
    question: How do I pull money from a customer's bank account with ACH?
  - id: get-many-ach-transactions
    intent: List ACH transactions
    question: What ACH transactions have been processed?
  - id: get-ach-transaction-by-id
    intent: Get one ACH transaction
    question: What happened on a specific ACH transaction?
  - id: ach-refund
    intent: Refund an ACH transaction
    question: How do I refund money back to a customer after an ACH withdrawal?
  - id: ach-void
    intent: Void an ACH transaction
    question: How do I void an ACH transaction that hasn't settled yet?
  - id: ach-cancel
    intent: Cancel a pending ACH transaction
    question: How do I cancel an ACH transaction that is still pending?
  - id: get-many-ach-batches
    intent: List ACH batches
    question: What ACH batches have been created?
  - id: ach-batch-settle
    intent: Settle an ACH batch
    question: How do I settle an ACH batch so funds move?
  phrasing_ops: 8
  slug: helcim-ach-payment-api
- baseURL: https://api.helcim.com/v2
  baseurl_source: declared
  description: The Card Batch API from Helcim — 3 operation(s) for card batch.
  name: Helcim Card Batch API
  phrasing_intents:
  - id: get-card-batches
    intent: List card batches
    question: Which card batches have I opened?
  - id: get-card-batch
    intent: Get a card batch
    question: How do I see the transactions in one card batch?
  - id: settle-card-batch
    intent: Settle a card batch
    question: How do I close and settle an open card batch?
  phrasing_ops: 3
  slug: helcim-card-batch-api
- baseURL: https://api.helcim.com/v2
  baseurl_source: declared
  description: The Card Terminal API from Helcim — 1 operation(s) for card terminal.
  name: Helcim Card Terminal API
  phrasing_intents:
  - id: card-terminals
    intent: List card terminals
    question: Which card terminals are active on my account?
  phrasing_ops: 1
  slug: helcim-card-terminal-api
- baseURL: https://api.helcim.com/v2
  baseurl_source: declared
  description: The Card Transaction API from Helcim — 2 operation(s) for card transaction.
  name: Helcim Card Transaction API
  phrasing_intents:
  - id: get-card-transactions
    intent: List card transactions
    question: How do I pull all card transactions for a customer?
  - id: get-card-transaction
    intent: Get one card transaction
    question: How do I look up a single card transaction by its ID?
  phrasing_ops: 2
  slug: helcim-card-transaction-api
- baseURL: https://api.helcim.com/v2
  baseurl_source: declared
  description: The Customer API from Helcim — 11 operation(s) for customer.
  name: Helcim Customer API
  phrasing_intents:
  - id: get-customers
    intent: List customers
    question: How do I find a customer by name or email?
  - id: create-customer
    intent: Create a customer
    question: How do I add a new customer to my account?
  - id: get-customer
    intent: Get a customer
    question: What details are stored for one customer?
  - id: update-customer
    intent: Update a customer
    question: How do I change a customer's phone number?
  - id: get-customer-cards
    intent: List a customer's cards
    question: Which credit cards are on file for a customer?
  - id: get-customer-card
    intent: Get one customer card
    question: What details are stored on a specific card on a customer?
  - id: delete-customer-card
    intent: Remove a card from a customer
    question: How do I remove a card from a customer?
  - id: set-customer-card-default
    intent: Make a customer card the default
    question: How do I make a card the default payment card for a customer?
  phrasing_ops: 17
  slug: helcim-customer-api
- baseURL: https://api.helcim.com/v2
  baseurl_source: declared
  description: The Device API from Helcim — 5 operation(s) for device.
  name: Helcim Device API
  phrasing_intents:
  - id: get-devices
    intent: List card readers
    question: Which card readers are registered to my account?
  - id: get-device
    intent: Get a card reader
    question: What is the status of one card reader?
  - id: start-purchase
    intent: Start a payment on a card reader
    question: How do I take a card payment on a reader?
  - id: start-refund
    intent: Refund a payment from a card reader
    question: How do I refund a sale made on a reader?
  - id: ping-device
    intent: Ping a card reader
    question: Can I ping a card reader to check it's online?
  phrasing_ops: 5
  slug: helcim-device-api
- baseURL: https://api.helcim.com/v2
  baseurl_source: declared
  description: The General API from Helcim — 1 operation(s) for general.
  name: Helcim General API
  phrasing_intents:
  - id: connectionTest
    intent: Test connectivity to the Helcim API
    question: Is my API key working and can I reach the Helcim servers?
  phrasing_ops: 1
  slug: helcim-general-api
- baseURL: https://api.helcim.com/v2
  baseurl_source: declared
  description: The Invoice API from Helcim — 2 operation(s) for invoice.
  name: Helcim Invoice API
  phrasing_intents:
  - id: create-invoice
    intent: Create an invoice
    question: How do I send a customer a new invoice for a product or service?
  - id: get-invoices
    intent: List invoices
    question: Which invoices have been sent to a particular customer?
  - id: get-invoice
    intent: Get an invoice
    question: What are the line items and totals on a specific invoice?
  - id: update-invoice
    intent: Update an invoice
    question: How do I change the line items on an invoice after it's created?
  phrasing_ops: 4
  slug: helcim-invoice-api
- baseURL: https://api.helcim.com/v2
  baseurl_source: declared
  description: The Payment API from Helcim — 7 operation(s) for payment.
  name: Helcim Payment API
  phrasing_intents:
  - id: purchase
    intent: Process a card purchase transaction
    question: Can I charge a card in one transaction and capture it later?
  - id: preauth
    intent: Authorize a card payment (preauth)
    question: Can I hold funds on a card without capturing them yet?
  - id: capture
    intent: Capture a pre-authorized amount
    question: How do I capture the amount held by a pre-authorization?
  - id: verify
    intent: Verify a card is valid
    question: How do I check a card is valid before charging it?
  - id: refund
    intent: Refund a purchase
    question: How do I refund a customer's purchase?
  - id: reverse
    intent: Reverse a failed transaction
    question: How do I reverse a transaction that failed?
  - id: withdraw
    intent: Withdraw funds to a bank account
    question: How do I withdraw funds from my account to a bank account?
  phrasing_ops: 7
  slug: helcim-payment-api
artifact_total: 46
asyncapis:
- description: ''
  name: Helcim Webhooks
  slug: helcim-webhooks
collections:
- collection_type: postman
  name: The Helcim API
  slug: postman-helcim-api
- collection_type: open
  name: The Helcim API
  slug: open-helcim-api
common:
- group: design
  href: https://artifacts.apis.io/helcim/rules/helcim-rules.yml
  title: ''
  type: Spectral
  url: rules/helcim-rules.yml
- group: design
  href: https://artifacts.apis.io/helcim/json-ld/helcim-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helcim-context.jsonld
- group: design
  href: https://artifacts.apis.io/helcim/vocabulary/helcim-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helcim-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/helcim/integrations/helcim-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/helcim-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/helcim/vendors/helcim-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helcim-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.helcim.com/blog/
- group: other
  href: https://artifacts.apis.io/helcim/capabilities/helcim-capability-edges.yml
  title: Helcim Business Capability Map
  type: CapabilityMap
  url: capabilities/helcim-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/helcim/overview
- group: agent
  href: https://artifacts.apis.io/helcim/agentic-access/helcim-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helcim-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/helcim/security/helcim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helcim-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/helcim/authentication/helcim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helcim-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.helcim.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devdocs.helcim.com/
- group: docs
  title: ''
  type: Documentation
  url: https://devdocs.helcim.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://devdocs.helcim.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://devdocs.helcim.com/docs/overview-of-helcim-api
- group: auth
  title: ''
  type: Authentication
  url: https://devdocs.helcim.com/docs/authentication-with-the-helcim-api-and-helcimpayjs
- group: design
  title: ''
  type: Webhooks
  url: https://devdocs.helcim.com/docs/connected-account-webhooks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/helcim
- group: operate
  title: ''
  type: StatusPage
  url: https://status.helcim.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn.helcim.com/api-developer-documentation
- group: design
  href: https://artifacts.apis.io/helcim/conventions/helcim-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/helcim-conventions.yml
- group: design
  href: https://artifacts.apis.io/helcim/conventions/helcim-conventions.yml
  title: ''
  type: Conventions
  url: conventions/helcim-conventions.yml
- group: operate
  href: https://artifacts.apis.io/helcim/rate-limits/helcim-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/helcim-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/helcim/errors/helcim-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/helcim-problem-types.yml
- group: build
  href: https://artifacts.apis.io/helcim/errors/helcim-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/helcim-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/helcim/lifecycle/helcim-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/helcim-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://devdocs.helcim.com/docs/api-versions-and-deprecation
- group: start
  href: https://artifacts.apis.io/helcim/sandbox/helcim-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/helcim-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/helcim/changelog/helcim-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/helcim-changelog.yml
- group: design
  href: https://artifacts.apis.io/helcim/components/helcim-components.yml
  title: ''
  type: Components
  url: components/helcim-components.yml
- group: design
  href: https://artifacts.apis.io/helcim/data-model/helcim-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helcim-data-model.yml
- group: design
  href: https://artifacts.apis.io/helcim/conformance/helcim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helcim-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://devdocs.helcim.com/docs/pci-compliance-scope
- group: agent
  href: https://artifacts.apis.io/helcim/mcp/helcim-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/helcim-mcp.yml
- group: agent
  href: https://artifacts.apis.io/helcim/llms/helcim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helcim-llms.txt
- group: other
  href: https://artifacts.apis.io/helcim/overlays/helcim-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/helcim-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/helcim/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/helcim/asyncapi/helcim-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/helcim-webhooks.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.helcim.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://hub.helcim.com/signup/register/
- group: start
  title: ''
  type: Login
  url: https://hsso.helcim.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.helcim.com/ca/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.helcim.com/ca/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://devdocs.helcim.com/docs/get-help
- group: commercial
  href: https://artifacts.apis.io/helcim/terms/helcim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helcim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helcim/privacy/helcim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helcim-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/helcim/deprecation/helcim-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/helcim-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/helcim/eligibility/helcim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helcim-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/helcim/ai-preferences/helcim-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/helcim-ai-preferences.yml
created: '2026-07-24'
description: 'Helcim is a Calgary, Canada based payment processor and merchant services provider serving small and medium-sized businesses across Canada and the United States with interchange-plus pricing and no monthly fees. Beyond its merchant dashboard, Smart Terminal hardware, and online store, Helcim ships a genuine developer surface: the versioned Helcim API (v2) for taking card and ACH payments, managing customers, cards, bank accounts and pre-authorized debits (PADs), issuing invoices, settling card and ACH batches, and driving in-person Card Terminal devices, alongside HelcimPay.js hosted checkout and connected-account webhooks. Authentication is a permissioned API access token passed in an api-token header, and the public developer portal publishes a downloadable OpenAPI 3.0 definition. In Canada''s small, concentrated payments market, Helcim is one of the API-native SMB money-movement fintechs building above the incumbent acquiring and Interac rails.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: ACH Batch
  property_count: 14
  slug: helcim-ach-batch
- name: BankAccount
  property_count: 16
  slug: helcim-bank-account-response
- name: Capture Request
  property_count: 4
  slug: helcim-capture-request
- name: CardBatch
  property_count: 15
  slug: helcim-card-batch
- name: Card
  property_count: 8
  slug: helcim-card-response
- name: Terminal
  property_count: 5
  slug: helcim-card-terminal
- name: Customer Request
  property_count: 6
  slug: helcim-customer-request
- name: Customer
  property_count: 8
  slug: helcim-customer
- name: Device
  property_count: 2
  slug: helcim-device
- name: InvoiceResponse
  property_count: 27
  slug: helcim-invoice-response
- name: InvoiceCreateRequest
  property_count: 14
  slug: helcim-invoice-upsert-request
- name: PaymentRequest
  property_count: 4
  slug: helcim-payment-request-2
- name: PaymentRequest
  property_count: 10
  slug: helcim-payment-request
- name: PreauthRequest
  property_count: 10
  slug: helcim-preauth-request
- name: RefundRequest
  property_count: 2
  slug: helcim-refund-request
- name: Update Pre-Authorized Debit Agreement
  property_count: 4
  slug: helcim-req-2
- name: ACH Withdraw Request Payload
  property_count: 5
  slug: helcim-req-3
- name: ACH Refund Request Payload
  property_count: 1
  slug: helcim-req-4
- name: Create Bank Account Request Payload
  property_count: 14
  slug: helcim-req
- name: ACH Refund Response Payload
  property_count: 1
  slug: helcim-res-5
- name: ACH Void Response Payload
  property_count: 1
  slug: helcim-res-6
- name: Ach Transaction Response
  property_count: 12
  slug: helcim-successful-ach-transaction-response
- name: Payment Response
  property_count: 18
  slug: helcim-successful-payment-response
- name: ACH Transaction
  property_count: 20
  slug: helcim-transaction-eft
- name: Verify Request
  property_count: 9
  slug: helcim-verify-request
jsonld:
- class_count: 50
  name: Helcim Context
  property_count: 147
  slug: helcim-context
layout: provider
modified: '2026-10-06'
name: Helcim
nav: Providers
network: true
overview: 'Helcim publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including ACH Payment API, Card Batch API, Card Terminal API, and 6 more. Tagged areas include Payments, Canada, Payment Gateway, Payment Processing, and Acquiring.


  The Helcim catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Helcim''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, sandbox, changelog, and 43 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 3
  name: Helcim Rate Limits
  slug: helcim-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Helcim API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 9
  slug: helcim-rules
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.6
      facet: regulatory
      mean: 19.5
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.55
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 66.9
    developer_ergonomics: 68.7
    discoverability: 73.2
    operational_transparency: 81.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/helcim/helcim-2026-07-25T220910.png
security:
- kind: authentication
  name: Helcim Authentication
  slug: helcim-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Helcim Domain Security
  slug: helcim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: refund-or-reverse-a-helcim-payment
  slug: helcim-refund-a-payment
  url: https://artifacts.apis.io/helcim/skills/helcim-refund-a-payment.md
- name: save-a-customer-and-charge-a-stored-card
  slug: helcim-save-customer-and-charge
  url: https://artifacts.apis.io/helcim/skills/helcim-save-customer-and-charge.md
- name: take-a-card-payment-with-helcim
  slug: helcim-take-a-card-payment
  url: https://artifacts.apis.io/helcim/skills/helcim-take-a-card-payment.md
slug: helcim
tags:
- Payments
- Canada
- Payment Gateway
- Payment Processing
- Acquiring
- Merchant Services
- ACH
- Invoicing
- Payment Terminals
- Small Business
website: https://www.helcim.com/
---
