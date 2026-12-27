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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 72.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Resolve Agentic Access
  operation_count: 52
  slug: resolve-agentic-access
  summary_line: 52 operations · 30 acting
api_count: 2
apis:
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: OAuth access keys are created in Merchant Dashboard and can be exchanged for bearer tokens. Use the `/access-keys/token` endpoint to mint a bearer token from a valid `client_id` and `client_secret`.
  name: Resolve Access Keys API
  phrasing_intents:
  - id: issueAccessKeyToken
    intent: Exchange an access key for a bearer token
    question: How do I get a bearer token to call the Resolve API using my access key?
  phrasing_ops: 1
  slug: resolve-access-keys-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: A charge represents an agreement by the customer to accept credit terms for a transaction. It consists of a charge amount, term length (i.e. 30, 60, 90), and reference to the merchant's original order
  name: Resolve Charges API
  phrasing_intents:
  - id: listCharges
    intent: List charges
    question: Which charges have been captured in Resolve?
  - id: fetchCharge
    intent: Get a charge
    question: What is the status of a specific charge?
  - id: updateCharge
    intent: Update a charge
    question: Can I change the amount or invoice URL on a charge?
  - id: captureCharge
    intent: Capture an authorized charge
    question: How do I capture a charge that is still authorized?
  - id: cancelCharge
    intent: Cancel a charge
    question: Can I cancel a charge before it is captured?
  phrasing_ops: 5
  slug: resolve-charges-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: Credit Notes are issued to customers to reduce the amount they owe.
  name: Resolve Credit Notes API
  phrasing_intents:
  - id: listCreditNotes
    intent: List credit notes
    question: Which credit notes have I issued?
  - id: createCreditNote
    intent: Issue a credit note
    question: How do I issue a credit note to a customer?
  - id: voidCreditNote
    intent: Void a credit note
    question: Can I cancel a credit note I already issued?
  - id: fetchCreditNote
    intent: Get a credit note
    question: What is the amount and balance of a specific credit note?
  phrasing_ops: 4
  slug: resolve-credit-notes-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: A customer represents a company that you do business with. For larger companies, there may be several users with access to the customer account that can make purchases with their credit line. For smal
  name: Resolve Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Which customers have been enrolled in net terms?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to Resolve?
  - id: fetchCustomer
    intent: Get a customer
    question: What net terms status does a customer have?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's business address?
  - id: enroll-a-customer
    intent: Enroll a customer (legacy)
    question: Is the old customer enrollment endpoint still available?
  - id: requestCustomerCreditCheck
    intent: Request a credit check on a customer
    question: How do I request a credit check on a new customer?
  phrasing_ops: 6
  slug: resolve-customers-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: 'The invoice represents the business transaction between you and your customer. In Resolve, an invoice must be tied to a customer and an advance can be taken on the invoice. For an advance to be taken '
  name: Resolve Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I created?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create a new invoice with terms?
  - id: fetchInvoice
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change the terms of an existing invoice?
  - id: deleteInvoice
    intent: Delete an invoice
    question: Can I delete an invoice I no longer need?
  - id: sendInvoice
    intent: Send an invoice to the customer
    question: How do I email an invoice to a customer?
  - id: voidInvoice
    intent: Void an invoice
    question: Can I void an invoice instead of deleting it?
  - id: cancelInvoice
    intent: Cancel an invoice
    question: How do I cancel an invoice that hasn't been paid?
  phrasing_ops: 8
  slug: resolve-invoices-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: Merchant-scoped operations for managing sub-merchant resources. The merchant document upload endpoint creates a document record and starts transfer into Resolve-managed storage for validation.
  name: Resolve Merchants API
  phrasing_intents:
  - id: listMerchants
    intent: List sub-merchants under a partner
    question: Which sub-merchants does my partner account have?
  - id: createMerchant
    intent: Create a sub-merchant and start underwriting
    question: How do I onboard a new sub-merchant under my partner account?
  - id: getMerchant
    intent: Get a sub-merchant's details
    question: What are the details of one of my sub-merchants?
  - id: updateMerchant
    intent: Update a sub-merchant's details
    question: Can I change a sub-merchant's website or estimated volume after underwriting?
  - id: listMerchantDocuments
    intent: List document status for a sub-merchant
    question: Has a sub-merchant submitted its required documents yet?
  - id: createMerchantDocumentUploadRequest
    intent: Upload a document for a merchant
    question: How do I upload a bank statement for a sub-merchant?
  phrasing_ops: 6
  slug: resolve-merchants-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: An order represents an authorization of credit for a customer transaction. Once authorized, an order can be partially or fully captured as goods or services are fulfilled, or canceled if the transacti
  name: Resolve Orders API
  phrasing_intents:
  - id: listOrders
    intent: List authorized orders
    question: Which orders have I authorized for my customers?
  - id: createOrder
    intent: Authorize a new order
    question: How do I authorize a new order for a customer?
  - id: fetchOrder
    intent: Get an order
    question: What are the details of one order?
  - id: updateOrder
    intent: Update an authorized order
    question: Can I change the amount or PO number on an authorized order?
  - id: captureOrder
    intent: Capture an authorized order
    question: How do I capture an authorized order?
  - id: cancelOrder
    intent: Cancel an authorized order
    question: How do I cancel an authorized order?
  phrasing_ops: 6
  slug: resolve-orders-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: A payment represents a transaction where a customer pays towards their invoices. When a payment is made to Resolve, the customer's available credit balance is increased by the amount of the payment. P
  name: Resolve Payments API
  phrasing_intents:
  - id: listPayments
    intent: List payments
    question: Which payments have been made to my sub-merchants?
  - id: createPayment
    intent: Pay an invoice on behalf of a sub-merchant
    question: How do I pay an invoice for one of my sub-merchants?
  - id: fetchPayment
    intent: Get a payment
    question: What is the status of a specific payment?
  phrasing_ops: 3
  slug: resolve-payments-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: Payout Transactions are the individual transactions like customer payments, Resolve advances, forwarded payments, etc. that are rolled into a Payout. Each Payout is the sum of one or more transactions
  name: Resolve Payout Transactions API
  phrasing_intents:
  - id: listPayoutTransactions
    intent: List payout transactions
    question: Which payouts have gone through for my account?
  - id: getPayoutTransaction
    intent: Get a payout transaction
    question: What is the status of one payout transaction?
  phrasing_ops: 2
  slug: resolve-payout-transactions-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: A Payout is a transfer of money between the Merchant and Resolve.
  name: Resolve Payouts API
  phrasing_intents:
  - id: listPayouts
    intent: List payouts
    question: Which payouts have I sent out?
  - id: getPayout
    intent: Get a payout
    question: What is the status of one payout?
  phrasing_ops: 2
  slug: resolve-payouts-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: A shipment represents the fulfillment of goods or services for an invoice. Track shipments to monitor delivery status and fulfillment progress. Shipments can be fulfilled through various methods inclu
  name: Resolve Shipments API
  phrasing_intents:
  - id: listShipments
    intent: List shipments
    question: Which shipments have been verified?
  - id: createShipment
    intent: Ship an invoice
    question: How do I ship an invoice to a customer?
  - id: getShipment
    intent: Get a shipment
    question: What courier and tracking number does a shipment have?
  - id: updateShipment
    intent: Update a shipment
    question: Can I change the tracking number on an existing shipment?
  - id: deleteShipment
    intent: Delete a shipment
    question: Can I delete a shipment I created by mistake?
  - id: syncShipmentTracking
    intent: Sync a shipment's tracking
    question: Can I fetch the latest courier tracking updates for a shipment?
  phrasing_ops: 6
  slug: resolve-shipments-api
- baseURL: https://app.resolvepay.com/api
  baseurl_source: declared
  description: Webhooks allow you to receive real-time notifications about events in your Resolve account. When an event occurs, Resolve sends an HTTP POST request to your configured webhook endpoint with details ab
  name: Resolve Webhooks API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are configured for my account?
  - id: upsertWebhookEndpoints
    intent: Create or update a webhook endpoint
    question: How do I subscribe my HTTPS URL to webhook events?
  - id: deleteWebhookEndpoints
    intent: Delete a webhook endpoint
    question: How do I stop webhook events going to a URL?
  phrasing_ops: 3
  slug: resolve-webhooks-api
artifact_total: 49
asyncapis:
- description: ''
  name: Resolve Webhooks
  slug: resolve-webhooks
collections:
- collection_type: postman
  name: Resolve API Reference Access Keys API
  slug: postman-resolve-access-keys-api
- collection_type: postman
  name: Resolve API Reference Access Keys Charges API
  slug: postman-resolve-charges-api
- collection_type: postman
  name: Resolve API Reference Access Keys Credit Notes API
  slug: postman-resolve-credit-notes-api
- collection_type: postman
  name: Resolve API Reference Access Keys Customers API
  slug: postman-resolve-customers-api
- collection_type: postman
  name: Resolve API Reference Access Keys Invoices API
  slug: postman-resolve-invoices-api
- collection_type: postman
  name: Resolve API Reference Access Keys Merchants API
  slug: postman-resolve-merchants-api
- collection_type: postman
  name: Resolve API Reference Access Keys Orders API
  slug: postman-resolve-orders-api
- collection_type: postman
  name: Resolve API Reference Access Keys Payments API
  slug: postman-resolve-payments-api
- collection_type: postman
  name: Resolve API Reference Access Keys Payout Transactions API
  slug: postman-resolve-payout-transactions-api
- collection_type: postman
  name: Resolve API Reference Access Keys Payouts API
  slug: postman-resolve-payouts-api
- collection_type: postman
  name: Resolve API Reference Access Keys Shipments API
  slug: postman-resolve-shipments-api
- collection_type: postman
  name: Resolve API Reference Access Keys Webhooks API
  slug: postman-resolve-webhooks-api
- collection_type: open
  name: Resolve API Reference Access Keys API
  slug: open-resolve-access-keys-api
- collection_type: open
  name: Resolve API Reference Access Keys Charges API
  slug: open-resolve-charges-api
- collection_type: open
  name: Resolve API Reference Access Keys Credit Notes API
  slug: open-resolve-credit-notes-api
- collection_type: open
  name: Resolve API Reference Access Keys Customers API
  slug: open-resolve-customers-api
- collection_type: open
  name: Resolve API Reference Access Keys Invoices API
  slug: open-resolve-invoices-api
- collection_type: open
  name: Resolve API Reference Access Keys Merchants API
  slug: open-resolve-merchants-api
- collection_type: open
  name: Resolve API Reference Access Keys Orders API
  slug: open-resolve-orders-api
- collection_type: open
  name: Resolve API Reference Access Keys Payments API
  slug: open-resolve-payments-api
- collection_type: open
  name: Resolve API Reference Access Keys Payout Transactions API
  slug: open-resolve-payout-transactions-api
- collection_type: open
  name: Resolve API Reference Access Keys Payouts API
  slug: open-resolve-payouts-api
- collection_type: open
  name: Resolve API Reference Access Keys Shipments API
  slug: open-resolve-shipments-api
- collection_type: open
  name: Resolve API Reference Access Keys Webhooks API
  slug: open-resolve-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/resolve/agentic-access/resolve-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/resolve-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/resolve/rules/resolve-rules.yml
  title: ''
  type: Spectral
  url: rules/resolve-rules.yml
- group: design
  href: https://artifacts.apis.io/resolve/json-ld/resolve-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/resolve-context.jsonld
- group: design
  href: https://artifacts.apis.io/resolve/vocabulary/resolve-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resolve-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/resolve/well-known/resolve-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resolve-well-known.yml
- group: other
  href: https://artifacts.apis.io/resolve/hosts/resolve-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resolve-hosts.yml
- group: build
  href: https://artifacts.apis.io/resolve/integrations/resolve-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/resolve-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/resolve/vendors/resolve-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resolve-vendors.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://resolvepay.com/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/resolve/plans/resolve-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resolve-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/resolve/capabilities/resolve-capability-edges.yml
  title: Resolve Business Capability Map
  type: CapabilityMap
  url: capabilities/resolve-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/resolve/overlays/resolve-merchant-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/resolve-merchant-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/resolve/overview
- group: company
  title: ''
  type: Website
  url: https://resolvepay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.resolvepay.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.resolvepay.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.resolvepay.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.resolvepay.com/guides
- group: build
  title: ''
  type: Integrations
  url: https://resolvepay.com/integrations/
- group: operate
  title: ''
  type: Support
  url: https://help.resolvepay.com/
- group: company
  title: ''
  type: Blog
  url: https://resolvepay.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/resolvepay
- group: commercial
  title: ''
  type: Pricing
  url: https://resolvepay.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://resolvepay.com/signup/
- group: start
  title: ''
  type: Login
  url: https://app.resolvepay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resolvepay.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resolvepay.com/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.resolvepay.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.resolvepay.com
- group: operate
  title: ''
  type: Deprecation
  url: https://app.resolvepay.com/docs/api/v2
- group: agent
  href: https://artifacts.apis.io/resolve/mcp/resolve-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/resolve-mcp.yml
- group: auth
  href: https://artifacts.apis.io/resolve/authentication/resolve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/resolve-authentication.yml
- group: auth
  href: https://artifacts.apis.io/resolve/scopes/resolve-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/resolve-scopes.yml
- group: design
  href: https://artifacts.apis.io/resolve/conventions/resolve-conventions.yml
  title: ''
  type: Conventions
  url: conventions/resolve-conventions.yml
- group: design
  href: https://artifacts.apis.io/resolve/conventions/resolve-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/resolve-conventions.yml
- group: design
  href: https://artifacts.apis.io/resolve/errors/resolve-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/resolve-problem-types.yml
- group: design
  href: https://artifacts.apis.io/resolve/lifecycle/resolve-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/resolve-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/resolve/rate-limits/resolve-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resolve-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/resolve/asyncapi/resolve-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/resolve-webhooks.yml
- group: design
  href: https://artifacts.apis.io/resolve/conformance/resolve-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resolve-conformance.yml
- group: design
  href: https://artifacts.apis.io/resolve/components/resolve-components.yml
  title: ''
  type: Components
  url: components/resolve-components.yml
- group: design
  href: https://artifacts.apis.io/resolve/data-model/resolve-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resolve-data-model.yml
- group: start
  href: https://artifacts.apis.io/resolve/sandbox/resolve-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/resolve-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/resolve/security/resolve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resolve-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/resolve/llms/resolve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resolve-llms.txt
- group: agent
  href: https://artifacts.apis.io/resolve/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/resolve/privacy/resolve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/resolve-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/resolve/compliance/resolve-compliance.yml
  title: ''
  type: Attestations
  url: compliance/resolve-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/resolvepay/resolve-mcp-plugin
created: '2026-07-17'
description: 'Resolve is a B2B commerce and payments platform that lets businesses offer flexible net terms (typically NET 30-60) to their buyers without carrying the credit risk or waiting on cash. It combines automated credit underwriting, invoicing, agentic collections, and payment processing: sellers are paid upfront while customers pay on terms. Resolve exposes a Merchant API (V5) for direct integrations (customers, credit checks, invoices, orders, charges, shipments, payments, payouts), a Partners API for platform/marketplace sub-merchant management, a browser Checkout SDK, and an official MCP server with full Merchant-API parity for AI assistants. Backed by Insight Partners, QED Investors, and Y Combinator.'
finops:
- has_sources: true
  method: derived
  name: Resolve Finops
  primary_unit: ''
  service_category: ''
  slug: resolve-finops
  template: true
image: https://resolvepay.com/favicon-32x32.png
jsonld:
- class_count: 77
  name: Resolve Context
  property_count: 245
  slug: resolve-context
layout: provider
mcp_servers:
- description: Official Resolve MCP server with full parity to the Merchant API. Manage a Resolve account (customers, credit checks, invoices, orders, charges, shipments, payments, payouts) from AI assistants like C
  name: Resolve MCP Server
  slug: resolve
modified: '2026-10-06'
name: Resolve
nav: Providers
network: true
overview: 'Resolve publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Access Keys API, Charges API, Credit Notes API, and 9 more. Tagged areas include Company, Payments, B2B, Net Terms, and Credit.


  The Resolve catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Resolve''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 42 more developer resources.'
plans:
- name: Resolve Plans Pricing
  plan_count: 1
  slug: resolve-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Resolve Rate Limits
  slug: resolve-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Resolve API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 2
  slug: resolve-rules
scopes:
- name: Resolve Scopes
  scope_count: 2
  slug: resolve-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.28
  coverage:
    artifact_dirs: 42
    catalog_earned: 69.8
    catalog_earned_first_party: 16.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/resolve/resolve-2026-08-17T081532.png
security:
- kind: authentication
  name: Resolve Authentication
  slug: resolve-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Resolve Domain Security
  slug: resolve-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: invoice-and-advance
  slug: resolve-invoice-and-advance
  url: https://artifacts.apis.io/resolve/skills/resolve-invoice-and-advance.md
- name: onboard-customer
  slug: resolve-onboard-customer
  url: https://artifacts.apis.io/resolve/skills/resolve-onboard-customer.md
slug: resolve
tags:
- Company
- Payments
- B2B
- Net Terms
- Credit
- Invoicing
- Financing
- Embedded Finance
website: https://resolvepay.com/
---
