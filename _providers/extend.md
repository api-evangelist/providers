---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: partial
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
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Extend Agentic Access
  operation_count: 43
  slug: extend-agentic-access
  summary_line: 43 operations · 26 acting
api_count: 11
apis:
- description: 'Extend''s REST API for product and shipping protection: manage offers, contracts, orders and line items, refunds, claims, service orders, and leads. Header-based date versioning; OAuth2 client-credenti'
  name: Extend API
  slug: extend-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Claims Management API from Extend — 2 operation(s) for claims management.
  name: Extend Claims Management API
  phrasing_intents:
  - id: claimPhotosList
    intent: Get photos for a claim
    question: What photos are required or uploaded for a claim?
  phrasing_ops: 1
  slug: extend-claims-management-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Contracts API from Extend — 2 operation(s) for contracts.
  name: Extend Contracts API
  phrasing_intents:
  - id: contractsSearch
    intent: Search extended warranty contracts
    question: How do I find the extended warranty contract for a customer's product?
  - id: contractsGet
    intent: Get an extended warranty contract
    question: What coverage and plan details does a specific contract have?
  - id: contractsUpdate
    intent: Update an extended warranty contract
    question: How do I change the status of an extended warranty contract?
  phrasing_ops: 3
  slug: extend-contracts-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Leads API from Extend — 3 operation(s) for leads.
  name: Extend Leads API
  phrasing_intents:
  - id: createLead
    intent: Create a lead for an extended warranty offer
    question: How do I create a lead so I can offer an extended warranty to a customer?
  - id: contractLeadsOffersBatchGet
    intent: Get warranty offers for a store's leads
    question: Which protection plans are available for all leads on a store's transaction?
  - id: contractLeadsOfferGet
    intent: Get offer details for one lead
    question: What plans are available for a single lead?
  phrasing_ops: 3
  slug: extend-leads-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Offers API from Extend — 1 operation(s) for offers.
  name: Extend Offers API
  phrasing_intents:
  - id: getOffer
    intent: Get warranty offers for a product
    question: Which warranty plans and pricing are available for a product?
  phrasing_ops: 1
  slug: extend-offers-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Orders API from Extend — 13 operation(s) for orders.
  name: Extend Orders API
  phrasing_intents:
  - id: ordersCreate
    intent: Create an order
    question: How do I send a new order from my store to Extend?
  - id: ordersUpsert
    intent: Create or update an order
    question: How do I create an order from a transaction ID my store already sent?
  - id: ordersBatchCreate
    intent: Create orders in bulk
    question: Can I create many orders in one request?
  - id: ordersBatchCreateHistorical
    intent: Create historical orders in bulk
    question: How do I import orders a customer placed before I started selling protection plans?
  - id: ordersSearch
    intent: Search orders by transaction ID or customer
    question: How do I find an order by its transaction ID?
  - id: ordersGet
    intent: Get an order
    question: How do I see the status and line items of one order?
  - id: ordersCancel
    intent: Cancel an order
    question: How do I cancel an order that was created by mistake?
  - id: ordersAddLineItem
    intent: Add a line item to an order
    question: How do I add a product to an order after the fact?
  phrasing_ops: 8
  slug: extend-orders-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Products API from Extend — 2 operation(s) for products.
  name: Extend Products API
  phrasing_intents:
  - id: storesProductsCreate
    intent: Create or update a product
    question: How do I sync my store's products with Extend so warranty plans can be matched?
  - id: storesProductsGet
    intent: Get a product
    question: What price and warranty status does Extend have for a particular product?
  - id: storesProductsDelete
    intent: Delete a product
    question: How do I remove a product from Extend entirely?
  phrasing_ops: 3
  slug: extend-products-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Refunds API from Extend — 1 operation(s) for refunds.
  name: Extend Refunds API
  phrasing_intents:
  - id: refundsCreate
    intent: Report a contract refund as paid
    question: How do I tell Extend that I've refunded a customer for their contract?
  phrasing_ops: 1
  slug: extend-refunds-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Service Orders API from Extend — 10 operation(s) for service orders.
  name: Extend Service Orders API
  phrasing_intents:
  - id: getServiceOrdersSearch
    intent: Find service orders by claim or service order ID
    question: How do I find the service order for a claim that was approved?
  - id: postServiceOrdersServiceClaim
    intent: Submit logistics decisions for a claim
    question: How do I tell Extend whether to destroy or return a product after a claim approval?
  - id: getServiceOrdersByServiceOrderId
    intent: Get a service order
    question: What are the details of a specific service order?
  - id: postServiceOrdersByServiceOrderIdAcceptRepair
    intent: Accept or decline a repair service order
    question: How do I accept a repair service order?
  - id: getServiceOrdersByServiceOrderIdExpenses
    intent: List expenses on a service order
    question: What expenses have been recorded on a service order?
  - id: postServiceOrdersByServiceOrderIdExpenses
    intent: Add an expense to a service order
    question: How do I record a repair cost on a service order?
  - id: postServiceOrdersByServiceOrderIdExpensesByExpenseIdVoid
    intent: Void an expense on a service order
    question: How do I delete an expense from a service order?
  - id: postServiceOrdersByServiceOrderIdFulfill
    intent: Fulfill a service order
    question: How do I mark a service order as fulfilled?
  phrasing_ops: 11
  slug: extend-service-orders-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Dynamic Return Policy API from Extend — 1 operation(s) for dynamic return policy.
  name: Extend Dynamic Return Policy API
  phrasing_intents:
  - id: fetchDynamicReturnPolicyContent
    intent: Get a store's personalized return policy
    question: How do I show a shopper the right return policy on checkout?
  phrasing_ops: 1
  slug: extend-dynamic-return-policy-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Line Items API from Extend — 7 operation(s) for line items.
  name: Extend Line Items API
  phrasing_intents:
  - id: lineItemsFulfill
    intent: Mark a line item as fulfilled
    question: How do I mark a line item as fulfilled and trigger a contract?
  - id: lineItemsSearch
    intent: Search order line items
    question: Which line items are on a particular order?
  - id: lineItemsShipmentUpdate
    intent: Update shipment information on a line item
    question: How do I correct a wrong tracking ID on an order line item?
  - id: lineItemsShipmentAdd
    intent: Add shipment info to a line item
    question: How do I add shipping details to a line item?
  - id: lineItemsShipmentDelete
    intent: Delete shipment info from a line item
    question: Can I remove shipment info from a line item?
  - id: ordersGetLineItem
    intent: Get an order line item
    question: What are the details of a specific order line item?
  - id: lineItemsCancel
    intent: Cancel an order line item
    question: How do I cancel an order line item?
  - id: ordersAddLineItem
    intent: Add a line item to an order
    question: How do I add a product to an existing order?
  phrasing_ops: 8
  slug: extend-line-items-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The ShippingOffers API from Extend — 3 operation(s) for shippingoffers.
  name: Extend Shipping Offers API
  phrasing_intents:
  - id: shippingOffersConfigGet
    intent: Get the shipping protection offer config
    question: How is the shipping protection offer modal styled and what text does it show?
  - id: shippingOffersMarketingGet
    intent: Get shipping offer marketing text
    question: What marketing and compliance text shows on shipping protection offer units?
  - id: shippingOffersQuoteCreate
    intent: Quote a shipping protection premium
    question: How much do I charge a customer for shipping protection on their cart?
  phrasing_ops: 3
  slug: extend-shippingoffers-api
- baseURL: https://api.helloextend.com
  baseurl_source: declared
  description: The Webhooks API from Extend — 1 operation(s) for webhooks.
  name: Extend Webhooks API
  phrasing_intents:
  - id: claimWebhookNotification
    intent: Receive a claim status change webhook
    question: How do I handle a claim status change notification from Extend?
  phrasing_ops: 1
  slug: extend-webhooks-api
artifact_total: 18
asyncapis:
- description: ''
  name: Extend Webhooks
  slug: extend-webhooks
common:
- group: other
  href: https://artifacts.apis.io/extend/capabilities/extend-capability-edges.yml
  title: Extend Business Capability Map
  type: CapabilityMap
  url: capabilities/extend-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/extend/agentic-access/extend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/extend-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/extend/rules/extend-rules.yml
  title: ''
  type: Spectral
  url: rules/extend-rules.yml
- group: design
  href: https://artifacts.apis.io/extend/vocabulary/extend-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/extend-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/extend/lifecycle/extend-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/extend-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/extend/errors/extend-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/extend-problem-types.yml
- group: other
  href: https://artifacts.apis.io/extend/hosts/extend-hosts.yml
  title: ''
  type: Hosts
  url: hosts/extend-hosts.yml
- group: other
  href: https://artifacts.apis.io/extend/vendors/extend-vendors.yml
  title: ''
  type: Vendors
  url: vendors/extend-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.extend.com/press
- group: company
  title: ''
  type: Website
  url: https://www.extend.com/
- group: auth
  href: https://artifacts.apis.io/extend/security/extend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extend-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.extend.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.extend.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.extend.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.extend.com/docs/getting-started-with-extends-api
- group: operate
  title: ''
  type: Support
  url: https://www.extend.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.extend.com/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/helloextend
- group: start
  title: ''
  type: Login
  url: https://merchants.extend.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.extend.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.extend.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.extend.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.extend.com/changelog
- group: auth
  href: https://artifacts.apis.io/extend/authentication/extend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/extend-authentication.yml
- group: design
  href: https://artifacts.apis.io/extend/conventions/extend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/extend-conventions.yml
- group: design
  href: https://artifacts.apis.io/extend/conventions/extend-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/extend-conventions.yml
- group: agent
  href: https://artifacts.apis.io/extend/llms/extend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extend-llms.txt
- group: agent
  href: https://artifacts.apis.io/extend/well-known/extend-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/extend-well-known.yml
- group: agent
  href: https://artifacts.apis.io/extend/mcp/extend-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/extend-mcp.yml
- group: design
  href: https://artifacts.apis.io/extend/conformance/extend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/extend-conformance.yml
- group: design
  href: https://artifacts.apis.io/extend/lifecycle/extend-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/extend-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/extend/sandbox/extend-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/extend-sandbox.yml
- group: design
  href: https://artifacts.apis.io/extend/asyncapi/extend-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/extend-webhooks.yml
- group: design
  href: https://artifacts.apis.io/extend/data-model/extend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/extend-data-model.yml
- group: design
  href: https://artifacts.apis.io/extend/components/extend-components.yml
  title: ''
  type: Components
  url: components/extend-components.yml
- group: build
  href: https://artifacts.apis.io/extend/packages/extend-packages.yml
  title: ''
  type: Packages
  url: packages/extend-packages.yml
- group: build
  href: https://artifacts.apis.io/extend/packages/extend-packages.yml
  title: ''
  type: SDKs
  url: packages/extend-packages.yml
- group: commercial
  href: https://artifacts.apis.io/extend/terms/extend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/extend-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/extend/privacy/extend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/extend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/extend/eligibility/extend-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/extend-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/extend/ai-preferences/extend-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/extend-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/extend/data-license/extend-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/extend-data-license.yml
created: '2026-07-17'
description: Extend is a product and shipping protection platform for merchants and ecommerce brands. Its API lets merchants surface extended-warranty and shipping-protection offers at checkout and post-purchase, create and manage protection contracts, process orders and line items, file and track claims, and manage service orders, refunds, and leads. Extend provides separate demo (sandbox) and production environments, header-based date versioning, OAuth2 client-credentials authentication with short-lived access tokens, idempotency keys on writes, and webhooks for claim and service-order status changes, alongside client-side SDKs and prebuilt commerce-platform integrations for Shopify, BigCommerce, Magento, WooCommerce, and Salesforce Commerce Cloud.
image: https://avatars.githubusercontent.com/u/46018312?v=4
layout: provider
modified: '2026-07-19'
name: Extend
nav: Providers
network: true
overview: 'Extend publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Claims Management API, Contracts API, Leads API, and 10 more. Tagged areas include Company, Consumer, Product Protection, Extended Warranty, and Shipping Protection.


  The Extend catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Extend''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 35 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Extend API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: extend-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 16.6
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.4
  coverage:
    artifact_dirs: 37
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 60.9
    developer_ergonomics: 69.8
    discoverability: 80.4
    operational_transparency: 38.1
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/extend/extend-2026-07-25T213943.png
security:
- kind: authentication
  name: Extend Authentication
  slug: extend-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Extend Domain Security
  slug: extend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: extend
tags:
- Company
- Consumer
- Product Protection
- Extended Warranty
- Shipping Protection
- E-Commerce
- Warranty
- Claims
- Contracts
- Retail
- Insurance
website: https://www.extend.com/
---
