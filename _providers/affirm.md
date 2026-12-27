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
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: paginated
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
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Affirm Agentic Access
  operation_count: 29
  slug: affirm-agentic-access
  summary_line: 29 operations · 18 acting
api_count: 5
apis:
- description: Initialize and authorize Affirm checkout flows for online merchants.
  name: Affirm Checkout API
  slug: affirm-checkout-api
- description: Capture, void, and refund Affirm charges; read transaction details.
  name: Affirm Charges API
  slug: affirm-charges-api
- baseURL: https://api.affirm.com
  baseurl_source: declared
  description: Read transactions, settlements, and disputes.
  name: Affirm Transactions API
  phrasing_intents:
  - id: captureDirectTransaction
    intent: Capture an authorized transaction
    question: How do I capture a customer's authorized Affirm transaction?
  - id: voidDirectTransaction
    intent: Void an authorized transaction
    question: How do I release the hold on a customer's credit for a cancelled order?
  - id: refundDirectTransaction
    intent: Refund a captured transaction
    question: How do I refund a customer's captured transaction?
  - id: listTransactions
    intent: List a merchant's transactions
    question: Which transactions does Affirm have for my merchant?
  - id: authorizeTransaction
    intent: Authorize a transaction from a checkout token
    question: How do I turn a customer's checkout token into an authorized transaction?
  - id: readTransaction
    intent: Get a transaction's details
    question: What is the current status and amounts of a transaction?
  - id: updateTransaction
    intent: Update a transaction's order ID
    question: How do I change the merchant order ID on an existing transaction?
  phrasing_ops: 7
  slug: affirm-transactions-api
- baseURL: https://api.affirm.com
  baseurl_source: declared
  description: Server-side operations for authorizing Affirm transactions after a customer completes the checkout flow and a checkout token is returned.
  name: Affirm Authorization API
  phrasing_intents:
  - id: authorizeDirectTransaction
    intent: Authorize a checkout token server-side
    question: How does the server side complete the Direct API flow after the browser returns a checkout token?
  - id: uploadFile
    intent: Upload a file for dispute evidence
    question: How do I upload a receipt or photo as dispute evidence?
  - id: downloadFile
    intent: Download a dispute evidence file
    question: How do I retrieve a file I uploaded for a dispute?
  phrasing_ops: 3
  slug: affirm-authorization-api
- baseURL: https://api.affirm.com
  baseurl_source: declared
  description: Operations for managing virtual card numbers (VCN) issued via the Affirm Lite integration pattern.
  name: Affirm Cards API
  phrasing_intents:
  - id: readCard
    intent: Get a virtual card's details
    question: What card number, expiration and CVV does a virtual card have?
  - id: cancelCard
    intent: Cancel a virtual card
    question: How do I stop a virtual card from being charged?
  - id: finalizeCard
    intent: Finalize a virtual card
    question: How do I set the final purchase amount on a virtual card?
  phrasing_ops: 3
  slug: affirm-cards-api
- baseURL: https://api.affirm.com
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and resending Affirm checkout sessions.
  name: Affirm Checkouts API
  phrasing_intents:
  - id: storeCheckout
    intent: Store a checkout for the browser checkout flow
    question: How do I create a checkout token for the browser-based Affirm checkout?
  - id: directCheckout
    intent: Create and authorize a checkout in one call
    question: Can I create a checkout and authorize the transaction in a single server call?
  - id: readCheckout
    intent: Get a checkout's details by token
    question: What are the totals and status of a checkout I already created?
  - id: updateCheckout
    intent: Update an existing checkout
    question: Can I change the shipping amount on a checkout after it's created?
  - id: resendCheckout
    intent: Resend the checkout link to the customer
    question: How do I send the customer a new checkout link by email?
  phrasing_ops: 5
  slug: affirm-checkouts-api
- baseURL: https://api.affirm.com
  baseurl_source: declared
  description: Operations for listing, retrieving, contesting, and closing payment disputes initiated by customers.
  name: Affirm Disputes API
  phrasing_intents:
  - id: listDisputes
    intent: List payment disputes
    question: Which of my customer disputes are still open?
  - id: getDispute
    intent: Get a dispute
    question: What is the reason code and status of one dispute?
  - id: closeDispute
    intent: Concede a dispute
    question: How do I concede a dispute and return the money?
  - id: submitDisputeEvidence
    intent: Submit evidence to contest a dispute
    question: How do I fight a customer's chargeback?
  phrasing_ops: 4
  slug: affirm-disputes-api
- baseURL: https://api.affirm.com
  baseurl_source: declared
  description: Operations for retrieving dynamic promotional messaging and financing term information to display on merchant web pages.
  name: Affirm Promos API
  phrasing_intents:
  - id: getPromo
    intent: Get promotional financing messaging for a price
    question: How do I show "as low as $10 a month" financing text for a $500 item?
  phrasing_ops: 1
  slug: affirm-promos-api
- baseURL: https://api.affirm.com
  baseurl_source: declared
  description: Operations for listing settlement events and summaries that track disbursement activity.
  name: Affirm Settlement Events API
  phrasing_intents:
  - id: listSettlementEvents
    intent: List individual settlement disbursement line items
    question: Which Affirm disbursement line items were paid out to my merchant account?
  - id: listSettlementEventSummaries
    intent: List settlement batches by disbursement date
    question: What batches of Affirm disbursements have been sent to me?
  phrasing_ops: 2
  slug: affirm-settlement-events-api
- baseURL: https://api.affirm.com
  baseurl_source: declared
  description: Operations for listing transaction event records associated with transaction lifecycle changes.
  name: Affirm Transaction Events API
  phrasing_intents:
  - id: listTransactionEvents
    intent: List transaction lifecycle events
    question: What has happened to each of my Affirm transactions over time?
  phrasing_ops: 1
  slug: affirm-transaction-events-api
- baseURL: https://api.affirm.com
  baseurl_source: declared
  description: Post-authorization transaction management operations including capture, void, and refund.
  name: Affirm Transactions API
  phrasing_intents:
  - id: captureDirectTransaction
    intent: Capture an authorized transaction
    question: How do I capture a customer's authorized Affirm transaction?
  - id: voidDirectTransaction
    intent: Void an authorized transaction
    question: How do I release the hold on a customer's credit for a cancelled order?
  - id: refundDirectTransaction
    intent: Refund a captured transaction
    question: How do I refund a customer's captured transaction?
  - id: listTransactions
    intent: List a merchant's transactions
    question: Which transactions does Affirm have for my merchant?
  - id: authorizeTransaction
    intent: Authorize a transaction from a checkout token
    question: How do I turn a customer's checkout token into an authorized transaction?
  - id: readTransaction
    intent: Get a transaction's details
    question: What is the current status and amounts of a transaction?
  - id: updateTransaction
    intent: Update a transaction's order ID
    question: How do I change the merchant order ID on an existing transaction?
  phrasing_ops: 7
  slug: affirm-transactions-api
artifact_total: 122
asyncapis:
- description: Affirm uses webhooks to notify merchant endpoints in real time when events occur during the customer checkout and prequalification flows. Webhooks are available to Key and Enterprise merchants. Affirm
  name: Affirm Webhooks
  slug: affirm-webhooks-asyncapi
collections:
- collection_type: open
  name: Affirm Checkout Authorization API
  slug: open-affirm-authorization-api
- collection_type: open
  name: Affirm Checkout Authorization Cards API
  slug: open-affirm-cards-api
- collection_type: open
  name: Affirm Checkout API
  slug: open-affirm-checkout
- collection_type: open
  name: Affirm Checkout Authorization Checkouts API
  slug: open-affirm-checkouts-api
- collection_type: open
  name: Affirm Direct API
  slug: open-affirm-direct-api
- collection_type: open
  name: Affirm Checkout Authorization Disputes API
  slug: open-affirm-disputes-api
- collection_type: open
  name: Affirm Disputes API
  slug: open-affirm-disputes
- collection_type: open
  name: Affirm Checkout Authorization Promos API
  slug: open-affirm-promos-api
- collection_type: open
  name: Affirm Promos API
  slug: open-affirm-promos
- collection_type: open
  name: Affirm Checkout Authorization Settlement Events API
  slug: open-affirm-settlement-events-api
- collection_type: open
  name: Affirm Checkout Authorization Transaction Events API
  slug: open-affirm-transaction-events-api
- collection_type: open
  name: Affirm Checkout Authorization Transactions API
  slug: open-affirm-transactions-api
- collection_type: open
  name: Affirm Transactions API
  slug: open-affirm-transactions
common:
- group: other
  href: https://artifacts.apis.io/affirm/capabilities/affirm-capability-edges.yml
  title: Affirm Business Capability Map
  type: CapabilityMap
  url: capabilities/affirm-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.affirm.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.affirm.com/affirm-developers/changelog
- group: agent
  href: https://artifacts.apis.io/affirm/agentic-access/affirm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/affirm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/affirm/security/affirm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/affirm-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/affirm/security/affirm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affirm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/affirm/authentication/affirm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/affirm-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Affirm
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/affirm
- group: company
  title: ''
  type: Website
  url: https://www.affirm.com/
- group: commercial
  href: https://artifacts.apis.io/affirm/plans/affirm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/affirm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/affirm/rate-limits/affirm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/affirm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/affirm/finops/affirm-finops.yml
  title: ''
  type: FinOps
  url: finops/affirm-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.affirm.com/llms.txt
created: '2026-05-08'
description: Affirm is a buy-now-pay-later platform offering installment loans at point-of-sale via merchant SDKs and direct APIs. Public Series A through F-funded company.
examples:
- key_count: 22
  name: Affirm Checkout Example
  slug: affirm-checkout-example
- key_count: 12
  name: Affirm Dispute Example
  slug: affirm-dispute-example
- key_count: 13
  name: Affirm Transaction Example
  slug: affirm-transaction-example
- key_count: 6
  name: Checkout Address Object Example
  slug: checkout-address-object-example
- key_count: 18
  name: Checkout Checkout Example
  slug: checkout-checkout-example
- key_count: 15
  name: Checkout Checkout Request Example
  slug: checkout-checkout-request-example
- key_count: 4
  name: Checkout Contact Object Example
  slug: checkout-contact-object-example
- key_count: 2
  name: Checkout Discount Object Example
  slug: checkout-discount-object-example
- key_count: 7
  name: Checkout Item Object Example
  slug: checkout-item-object-example
- key_count: 5
  name: Checkout Merchant Object Example
  slug: checkout-merchant-object-example
- key_count: 3
  name: Checkout Name Object Example
  slug: checkout-name-object-example
- key_count: 2
  name: Checkout Store Object Example
  slug: checkout-store-object-example
- key_count: 10
  name: Direct Api Card Example
  slug: direct-api-card-example
- key_count: 6
  name: Direct Api File Object Example
  slug: direct-api-file-object-example
- key_count: 9
  name: Direct Api Transaction Example
  slug: direct-api-transaction-example
- key_count: 12
  name: Disputes Dispute Example
  slug: disputes-dispute-example
- key_count: 4
  name: Disputes Evidence Item Example
  slug: disputes-evidence-item-example
- key_count: 6
  name: Disputes Evidence Request Example
  slug: disputes-evidence-request-example
- key_count: 7
  name: Promos Financing Term Example
  slug: promos-financing-term-example
- key_count: 3
  name: Promos Offer Content Example
  slug: promos-offer-content-example
- key_count: 7
  name: Promos Promo Config Example
  slug: promos-promo-config-example
- key_count: 8
  name: Promos Promo Content Example
  slug: promos-promo-content-example
- key_count: 2
  name: Promos Promo Response Example
  slug: promos-promo-response-example
- key_count: 7
  name: Transactions Settlement Event Example
  slug: transactions-settlement-event-example
- key_count: 5
  name: Transactions Settlement Event Summary Example
  slug: transactions-settlement-event-summary-example
- key_count: 8
  name: Transactions Transaction Event Example
  slug: transactions-transaction-event-example
- key_count: 13
  name: Transactions Transaction Example
  slug: transactions-transaction-example
finops:
- has_sources: true
  method: generated
  name: Affirm Finops
  primary_unit: ''
  service_category: Fintech
  slug: affirm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/affirm.png
json_schemas:
- name: Affirm Checkout
  property_count: 22
  slug: affirm-checkout
- name: Affirm Dispute
  property_count: 12
  slug: affirm-dispute
- name: Affirm Transaction
  property_count: 13
  slug: affirm-transaction
- name: AddressObject
  property_count: 6
  slug: checkout-address-object
- name: CheckoutRequest
  property_count: 15
  slug: checkout-checkout-request
- name: Checkout
  property_count: 18
  slug: checkout-checkout
- name: ContactObject
  property_count: 4
  slug: checkout-contact-object
- name: DiscountObject
  property_count: 2
  slug: checkout-discount-object
- name: ItemObject
  property_count: 7
  slug: checkout-item-object
- name: MerchantObject
  property_count: 5
  slug: checkout-merchant-object
- name: NameObject
  property_count: 3
  slug: checkout-name-object
- name: StoreObject
  property_count: 2
  slug: checkout-store-object
- name: Card
  property_count: 10
  slug: direct-api-card
- name: FileObject
  property_count: 6
  slug: direct-api-file-object
- name: Transaction
  property_count: 9
  slug: direct-api-transaction
- name: Dispute
  property_count: 12
  slug: disputes-dispute
- name: EvidenceItem
  property_count: 4
  slug: disputes-evidence-item
- name: EvidenceRequest
  property_count: 6
  slug: disputes-evidence-request
- name: FinancingTerm
  property_count: 7
  slug: promos-financing-term
- name: OfferContent
  property_count: 3
  slug: promos-offer-content
- name: PromoConfig
  property_count: 7
  slug: promos-promo-config
- name: PromoContent
  property_count: 8
  slug: promos-promo-content
- name: PromoResponse
  property_count: 2
  slug: promos-promo-response
- name: SettlementEvent
  property_count: 7
  slug: transactions-settlement-event
- name: SettlementEventSummary
  property_count: 5
  slug: transactions-settlement-event-summary
- name: TransactionEvent
  property_count: 8
  slug: transactions-transaction-event
- name: Transaction
  property_count: 13
  slug: transactions-transaction
json_structures:
- name: Affirm Checkout Structure
  property_count: 22
  slug: affirm-checkout-structure
- name: Affirm Dispute Structure
  property_count: 12
  slug: affirm-dispute-structure
- name: Affirm Transaction Structure
  property_count: 13
  slug: affirm-transaction-structure
- name: Checkout Address Object Structure
  property_count: 6
  slug: checkout-address-object-structure
- name: Checkout Checkout Request Structure
  property_count: 15
  slug: checkout-checkout-request-structure
- name: Checkout Checkout Structure
  property_count: 18
  slug: checkout-checkout-structure
- name: Checkout Contact Object Structure
  property_count: 4
  slug: checkout-contact-object-structure
- name: Checkout Discount Object Structure
  property_count: 2
  slug: checkout-discount-object-structure
- name: Checkout Item Object Structure
  property_count: 7
  slug: checkout-item-object-structure
- name: Checkout Merchant Object Structure
  property_count: 5
  slug: checkout-merchant-object-structure
- name: Checkout Name Object Structure
  property_count: 3
  slug: checkout-name-object-structure
- name: Checkout Store Object Structure
  property_count: 2
  slug: checkout-store-object-structure
- name: Direct Api Card Structure
  property_count: 10
  slug: direct-api-card-structure
- name: Direct Api File Object Structure
  property_count: 6
  slug: direct-api-file-object-structure
- name: Direct Api Transaction Structure
  property_count: 9
  slug: direct-api-transaction-structure
- name: Disputes Dispute Structure
  property_count: 12
  slug: disputes-dispute-structure
- name: Disputes Evidence Item Structure
  property_count: 4
  slug: disputes-evidence-item-structure
- name: Disputes Evidence Request Structure
  property_count: 6
  slug: disputes-evidence-request-structure
- name: Promos Financing Term Structure
  property_count: 7
  slug: promos-financing-term-structure
- name: Promos Offer Content Structure
  property_count: 3
  slug: promos-offer-content-structure
- name: Promos Promo Config Structure
  property_count: 7
  slug: promos-promo-config-structure
- name: Promos Promo Content Structure
  property_count: 8
  slug: promos-promo-content-structure
- name: Promos Promo Response Structure
  property_count: 2
  slug: promos-promo-response-structure
- name: Transactions Settlement Event Structure
  property_count: 7
  slug: transactions-settlement-event-structure
- name: Transactions Settlement Event Summary Structure
  property_count: 5
  slug: transactions-settlement-event-summary-structure
- name: Transactions Transaction Event Structure
  property_count: 8
  slug: transactions-transaction-event-structure
- name: Transactions Transaction Structure
  property_count: 13
  slug: transactions-transaction-structure
jsonld:
- class_count: 11
  name: Affirm Checkout Context
  property_count: 50
  slug: affirm-checkout-context
- class_count: 0
  name: Affirm Context
  property_count: 9
  slug: affirm-context
- class_count: 3
  name: Affirm Direct Context
  property_count: 23
  slug: affirm-direct-context
- class_count: 3
  name: Affirm Disputes Context
  property_count: 21
  slug: affirm-disputes-context
- class_count: 6
  name: Affirm Promos Context
  property_count: 30
  slug: affirm-promos-context
- class_count: 4
  name: Affirm Transactions Context
  property_count: 22
  slug: affirm-transactions-context
layout: provider
modified: '2026-05-08'
name: Affirm
nav: Providers
network: true
overview: 'Affirm publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Transactions API, Authorization API, Cards API, and 8 more. Tagged areas include Fintech, Buy Now Pay Later, Lending, Payments, and Consumer.


  The Affirm catalog on APIs.io includes 1 event-driven AsyncAPI specification, 6 JSON-LD contexts, and 3 Spectral governance rulesets.


  Affirm''s developer surface includes documentation, changelog, authentication, and 11 more developer resources.'
plans:
- name: Affirm Plans Pricing
  plan_count: 1
  slug: affirm-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Affirm Rate Limits
  slug: affirm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Affirm — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: affirm-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Affirm — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: affirm-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Affirm API Rules
  rule_count: 42
  severity_counts:
    error: 16
    hint: 0
    info: 2
    warn: 24
  slug: affirm-spectral-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 19.5
      score: 16.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.5
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 70.6
    developer_ergonomics: 20.9
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/affirm/affirm-2026-06-20T165638.png
security:
- kind: authentication
  name: Affirm Authentication
  slug: affirm-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Affirm Domain Security
  slug: affirm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Affirm Trust Center
  slug: affirm-trust-center
  summary_line: SOC 2, PCI DSS
slug: affirm
tags:
- Fintech
- Buy Now Pay Later
- Lending
- Payments
- Consumer
- Agentic Commerce
- Consumer Finance
website: https://www.affirm.com/
---
