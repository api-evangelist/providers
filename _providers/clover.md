---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: documented
    idempotency: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Clover Agentic Access
  operation_count: 36
  slug: clover-agentic-access
  summary_line: 36 operations · 18 acting
api_count: 14
apis:
- description: Native SDK for Android apps running on Clover devices, with access to merchant data and device hardware.
  name: Clover Android SDK
  slug: android-sdk
- description: Payment-processing API for Android apps on Clover devices that abstracts device configuration.
  name: Clover Android Payments API
  slug: android-payments-api
- description: Semi-integrated POS API for merchant-facing Pay Display flows on Clover devices.
  name: Clover REST Pay Display API
  slug: rest-pay-display
- description: Remote Pay SDKs for Cloud, Windows, iOS, and Android integrations with Clover devices.
  name: Clover Remote Pay SDKs
  slug: remote-pay-sdks
- description: Mobile SDK (iOS, Android) for accepting card-present payments via Clover Go readers.
  name: Clover Go SDK
  slug: go-sdk
- baseURL: https://scl.clover.com
  baseurl_source: contract
  description: The CHARGES API from Clover — 3 operation(s) for charges.
  name: Clover CHARGES API
  phrasing_intents:
  - id: CreateCharge
    intent: Charge a card
    question: How do I charge a customer's card for an order?
  - id: GetCharges
    intent: List charges
    question: Which charges have been processed on my Clover site?
  - id: CaptureCharge
    intent: Capture an uncaptured charge
    question: How do I capture a charge that was created but not captured?
  - id: GetChargesCharge
    intent: Get a charge
    question: What are the details of a specific charge?
  phrasing_ops: 4
  slug: clover-charges-api
- baseURL: https://scl.clover.com
  baseurl_source: contract
  description: The CHECKOUT API from Clover — 1 operation(s) for checkout.
  name: Clover CHECKOUT API
  phrasing_intents:
  - id: CreateCheckout
    intent: Create a hosted checkout session
    question: How do I start a hosted checkout for a customer?
  phrasing_ops: 1
  slug: clover-checkout-api
- baseURL: https://api.clover.com
  baseurl_source: declared
  description: The CUSTOMERS API from Clover — 2 operation(s) for customers.
  name: Clover CUSTOMERS API
  phrasing_intents:
  - id: customersGetCustomer
    intent: Get one customer
    question: How do I look up a single customer's record?
  - id: customersUpdateCustomer
    intent: Update a customer
    question: How do I change a customer's name or phone number?
  - id: customersDeleteCustomer
    intent: Delete a customer
    question: How do I remove a customer record?
  - id: customersGetCustomers
    intent: List customers
    question: Who are all my customers?
  - id: customersCreateCustomer
    intent: Create a customer
    question: How do I add a new customer to my merchant account?
  phrasing_ops: 5
  slug: clover-customers-api
- baseURL: https://api.clover.com
  baseurl_source: declared
  description: The EMPLOYEES API from Clover — 3 operation(s) for employees.
  name: Clover EMPLOYEES API
  phrasing_intents:
  - id: employeeGetEmployee
    intent: Get one employee
    question: How do I look up a single employee by ID?
  - id: employeeGetEmployees
    intent: List employees
    question: Who are all the employees at my merchant?
  - id: employeeCreateEmployee
    intent: Create an employee
    question: How do I add a new employee to my merchant?
  - id: merchantGetAllShifts
    intent: List all shifts
    question: What shifts have been recorded across my merchant?
  phrasing_ops: 4
  slug: clover-employees-api
- baseURL: https://api.clover.com
  baseurl_source: declared
  description: The INVENTORY API from Clover — 5 operation(s) for inventory.
  name: Clover INVENTORY API
  phrasing_intents:
  - id: inventoryDeleteItem
    intent: Delete an inventory item
    question: How do I remove an item from my inventory?
  - id: inventoryGetItem
    intent: Get one inventory item
    question: How do I look up a single item in my inventory by its ID?
  - id: categoryCreateCategory
    intent: Create an inventory category
    question: How do I add a new category to my inventory?
  - id: categoryGetCategories
    intent: List inventory categories
    question: What categories are set up in my inventory?
  - id: inventoryGetItems
    intent: List inventory items
    question: Which items are in my inventory?
  - id: inventoryCreateItem
    intent: Create an inventory item
    question: How do I add a new item to my inventory?
  - id: categoryGetCategory
    intent: Get one inventory category
    question: How do I look up a single category by its ID?
  - id: inventoryBulkCreateInventoryItems
    intent: Create many inventory items at once
    question: Can I add a batch of items to inventory in one request?
  phrasing_ops: 8
  slug: clover-inventory-api
- baseURL: https://api.clover.com
  baseurl_source: declared
  description: The ORDERS API from Clover — 4 operation(s) for orders.
  name: Clover ORDERS API
  phrasing_intents:
  - id: orderCreateLineItem
    intent: Add an item to an order
    question: How do I add an item to an existing order?
  - id: orderGetOrderLineItems
    intent: List the line items on an order
    question: What items are on a particular order?
  - id: orderCreateOrder
    intent: Create a custom order
    question: How do I create an order for a customer who isn't paying with a Clover inventory item?
  - id: orderGetOrders
    intent: List a merchant's orders
    question: What orders have been placed at my store?
  - id: orderCreatePaymentForOrder
    intent: Record a payment on an order
    question: How do I record a cash payment on an order?
  - id: orderUpdateOrder
    intent: Update an order
    question: How do I change the note on an existing order?
  - id: orderGetOrder
    intent: Get a single order
    question: What is the total and payment state of one order?
  - id: orderDeleteOrder
    intent: Delete an order
    question: How do I delete an order?
  phrasing_ops: 8
  slug: clover-orders-api
- baseURL: https://api.clover.com
  baseurl_source: declared
  description: The PAYMENTS API from Clover — 2 operation(s) for payments.
  name: Clover PAYMENTS API
  phrasing_intents:
  - id: payGetPayment
    intent: Get one payment
    question: How do I see the amount, tip and tax on a single payment?
  - id: payGetPayments
    intent: List a merchant's payments
    question: Which payments were made at my store?
  phrasing_ops: 2
  slug: clover-payments-api
- baseURL: https://scl.clover.com
  baseurl_source: contract
  description: The REFUNDS API from Clover — 2 operation(s) for refunds.
  name: Clover REFUNDS API
  phrasing_intents:
  - id: CreateRefund
    intent: Refund a charge
    question: How do I refund money from a charge?
  - id: ListRefunds
    intent: List refunds
    question: Which refunds have been issued on a charge?
  - id: GetRefund
    intent: Get a refund
    question: What is the status of a refund?
  phrasing_ops: 3
  slug: clover-refunds-api
- baseURL: https://scl.clover.com
  baseurl_source: contract
  description: The TOKENS API from Clover — 1 operation(s) for tokens.
  name: Clover TOKENS API
  phrasing_intents:
  - id: CreateToken
    intent: Create a payment token
    question: How do I tokenize a card to charge it later?
  phrasing_ops: 1
  slug: clover-tokens-api
artifact_total: 74
collections:
- collection_type: open
  name: Clover Ecommerce CHARGES API
  slug: open-clover-charges-api
- collection_type: open
  name: Clover Ecommerce CHARGES CHECKOUT API
  slug: open-clover-checkout-api
- collection_type: open
  name: Clover Ecommerce CHARGES CUSTOMERS API
  slug: open-clover-customers-api
- collection_type: open
  name: Clover Ecommerce API
  slug: open-clover-ecommerce-api
- collection_type: open
  name: Clover Ecommerce CHARGES EMPLOYEES API
  slug: open-clover-employees-api
- collection_type: open
  name: Clover Ecommerce CHARGES INVENTORY API
  slug: open-clover-inventory-api
- collection_type: open
  name: Clover Ecommerce CHARGES ORDERS API
  slug: open-clover-orders-api
- collection_type: open
  name: Clover Ecommerce CHARGES PAYMENTS API
  slug: open-clover-payments-api
- collection_type: open
  name: Clover Platform REST API
  slug: open-clover-platform-rest-api
- collection_type: open
  name: Clover Ecommerce CHARGES REFUNDS API
  slug: open-clover-refunds-api
- collection_type: open
  name: Clover Ecommerce CHARGES TOKENS API
  slug: open-clover-tokens-api
common:
- group: operate
  href: https://artifacts.apis.io/clover/changelog/clover-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clover-changelog.yml
- group: design
  href: https://artifacts.apis.io/clover/conventions/clover-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clover-conventions.yml
- group: design
  href: https://artifacts.apis.io/clover/conventions/clover-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clover-conventions.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.clover.com/
- group: design
  href: https://artifacts.apis.io/clover/rules/clover-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/clover-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/clover/rules/clover-rules.yml
  title: ''
  type: Spectral
  url: rules/clover-rules.yml
- group: design
  href: https://artifacts.apis.io/clover/rules/clover-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/clover-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/clover/json-ld/clover-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clover-context.jsonld
- group: design
  href: https://artifacts.apis.io/clover/vocabulary/clover-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clover-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clover/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clover/data-model/clover-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clover-data-model.yml
- group: build
  href: https://artifacts.apis.io/clover/errors/clover-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/clover-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/clover/errors/clover-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clover-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clover/conformance/clover-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clover-conformance.yml
- group: other
  href: https://artifacts.apis.io/clover/overlays/clover-charges-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clover-charges-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clover/llms/clover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clover-llms.txt
- group: agent
  href: https://artifacts.apis.io/clover/well-known/clover-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clover-well-known.yml
- group: other
  href: https://artifacts.apis.io/clover/hosts/clover-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clover-hosts.yml
- group: build
  href: https://artifacts.apis.io/clover/integrations/clover-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clover-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clover/vendors/clover-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clover-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clover.com/
- group: auth
  title: ''
  type: Security
  url: https://www.clover.com/security
- group: other
  href: https://artifacts.apis.io/clover/capabilities/clover-capability-edges.yml
  title: Clover Business Capability Map
  type: CapabilityMap
  url: capabilities/clover-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://www.clover.com/help
- group: design
  title: ''
  type: Webhooks
  url: https://docs.clover.com/dev/docs/webhooks
- group: operate
  title: ''
  type: DeprecationPolicy
  url: https://docs.clover.com/dev/docs/deprecated-apis
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.dev.clover.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clover.com/reference-link/api-reference-overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.clover.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.clover.com/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clover.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clover.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clover.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clover.com/docs/get-started-with-sandbox-environment
- group: agent
  href: https://artifacts.apis.io/clover/agentic-access/clover-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clover-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clover/security/clover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clover-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clover/authentication/clover-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clover-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clover/scopes/clover-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clover-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clover
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clovernetwork
- group: company
  title: ''
  type: Website
  url: https://www.clover.com/
- group: other
  title: ''
  type: Developer
  url: https://docs.clover.com/
- group: commercial
  href: https://artifacts.apis.io/clover/plans/clover-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clover-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clover/rate-limits/clover-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clover-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clover/finops/clover-finops.yml
  title: ''
  type: FinOps
  url: finops/clover-finops.yml
- group: design
  href: https://artifacts.apis.io/clover/rules/clover-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/clover-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/clover/vocabulary/clover-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/clover-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/clover/json-ld/clover-platform-rest-api-context.jsonld
  title: Platform REST API Context
  type: JSONLD
  url: json-ld/clover-platform-rest-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/clover/json-ld/clover-ecommerce-api-context.jsonld
  title: Ecommerce API Context
  type: JSONLD
  url: json-ld/clover-ecommerce-api-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/clover/terms/clover-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clover-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clover/privacy/clover-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clover-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/clover/deprecation/clover-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/clover-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/clover/eligibility/clover-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clover-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clover/ai-preferences/clover-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clover-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clover/data-license/clover-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clover-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: API spec endpoints return empty responses while the documentation is served via a JavaScript-rendered ReadMe site.
  evidence:
  - status: 204
    url: https://api.clover.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Clover is a Fiserv-owned point-of-sale platform for small and mid-size merchants. The Clover developer platform exposes the Clover REST API for inventory/orders/customers/transactions, the Ecommerce API for online payments, an Android Payments API and Clover Android SDK for native apps on Clover devices, the REST Pay Display API for semi-integrated POS, the Remote Pay SDKs (cloud, Windows, iOS, Android), and the Clover Go SDK.
examples:
- key_count: 46
  name: Ecommerce Api Charge Example
  slug: ecommerce-api-charge-example
- key_count: 4
  name: Ecommerce Api Refund Example
  slug: ecommerce-api-refund-example
- key_count: 8
  name: Platform Rest Api Category Example
  slug: platform-rest-api-category-example
- key_count: 12
  name: Platform Rest Api Customer Example
  slug: platform-rest-api-customer-example
- key_count: 18
  name: Platform Rest Api Employee Example
  slug: platform-rest-api-employee-example
- key_count: 28
  name: Platform Rest Api Item Example
  slug: platform-rest-api-item-example
- key_count: 36
  name: Platform Rest Api Order Example
  slug: platform-rest-api-order-example
- key_count: 44
  name: Platform Rest Api Payment Example
  slug: platform-rest-api-payment-example
finops:
- has_sources: true
  method: generated
  name: Clover Finops
  primary_unit: ''
  service_category: Payments
  slug: clover-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clover.png
json_schemas:
- name: Category
  property_count: 8
  slug: clover-category
- name: Charge
  property_count: 46
  slug: clover-charge
- name: Customer
  property_count: 12
  slug: clover-customer
- name: Employee
  property_count: 18
  slug: clover-employee
- name: Item
  property_count: 28
  slug: clover-item
- name: Order
  property_count: 36
  slug: clover-order
- name: Payment
  property_count: 44
  slug: clover-payment
- name: Refund
  property_count: 4
  slug: clover-refund
- name: Charge
  property_count: 46
  slug: ecommerce-api-charge
- name: Refund
  property_count: 4
  slug: ecommerce-api-refund
- name: Category
  property_count: 8
  slug: platform-rest-api-category
- name: Customer
  property_count: 12
  slug: platform-rest-api-customer
- name: Employee
  property_count: 18
  slug: platform-rest-api-employee
- name: Item
  property_count: 28
  slug: platform-rest-api-item
- name: Order
  property_count: 36
  slug: platform-rest-api-order
- name: Payment
  property_count: 44
  slug: platform-rest-api-payment
json_structures:
- name: Ecommerce Api Charge Structure
  property_count: 46
  slug: ecommerce-api-charge-structure
- name: Ecommerce Api Refund Structure
  property_count: 4
  slug: ecommerce-api-refund-structure
- name: Platform Rest Api Category Structure
  property_count: 8
  slug: platform-rest-api-category-structure
- name: Platform Rest Api Customer Structure
  property_count: 12
  slug: platform-rest-api-customer-structure
- name: Platform Rest Api Employee Structure
  property_count: 18
  slug: platform-rest-api-employee-structure
- name: Platform Rest Api Item Structure
  property_count: 28
  slug: platform-rest-api-item-structure
- name: Platform Rest Api Order Structure
  property_count: 36
  slug: platform-rest-api-order-structure
- name: Platform Rest Api Payment Structure
  property_count: 44
  slug: platform-rest-api-payment-structure
jsonld:
- class_count: 8
  name: Clover Context
  property_count: 160
  slug: clover-context
- class_count: 2
  name: Clover Ecommerce Api Context
  property_count: 47
  slug: clover-ecommerce-api-context
- class_count: 6
  name: Clover Platform Rest Api Context
  property_count: 118
  slug: clover-platform-rest-api-context
layout: provider
modified: '2026-06-02'
name: Clover
nav: Providers
network: true
overview: 'Clover is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including CHARGES API, CHECKOUT API, CUSTOMERS API, and 11 more. Tagged areas include Restaurant, Point-of-Sale, Payments, Retail, and Small Business.


  The Clover catalog on APIs.io includes 3 JSON-LD contexts and 3 Spectral governance rulesets.


  Clover''s developer surface includes changelog, engineering blog, support, sandbox, API reference, pricing, getting-started guide, and 48 more developer resources.'
plans:
- name: Clover Plans Pricing
  plan_count: 2
  slug: clover-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: Clover Rate Limits
  slug: clover-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Clover — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: clover-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Clover API Rules
  rule_count: 70
  severity_counts:
    error: 64
    hint: 0
    info: 3
    warn: 3
  slug: clover-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Clover API Rules
  rule_count: 36
  severity_counts:
    error: 10
    hint: 0
    info: 5
    warn: 21
  slug: clover-spectral-rules
scopes:
- name: Clover Scopes
  scope_count: 13
  slug: clover-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 19.5
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.7
  coverage:
    artifact_dirs: 46
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 29.2
    developer_ergonomics: 62.2
    discoverability: 69.6
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clover/clover-2026-06-20T174623.png
security:
- kind: authentication
  name: Clover Authentication
  slug: clover-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Clover Domain Security
  slug: clover-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 4
skills:
- name: clover-create-and-capture-charge
  slug: clover-create-and-capture-charge
  url: https://artifacts.apis.io/clover/skills/clover-create-and-capture-charge.md
- name: clover-create-and-retrieve-inventory-item
  slug: clover-create-and-retrieve-inventory-item
  url: https://artifacts.apis.io/clover/skills/clover-create-and-retrieve-inventory-item.md
- name: clover-create-order-with-payment
  slug: clover-create-order-with-payment
  url: https://artifacts.apis.io/clover/skills/clover-create-order-with-payment.md
- name: clover-refund-create-and-retrieve
  slug: clover-refund-create-and-retrieve
  url: https://artifacts.apis.io/clover/skills/clover-refund-create-and-retrieve.md
slug: clover
tags:
- Restaurant
- Point-of-Sale
- Payments
- Retail
- Small Business
- Hardware
website: https://www.clover.com/
---
