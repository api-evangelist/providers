---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Tango Agentic Access
  operation_count: 44
  slug: tango-agentic-access
  summary_line: 44 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Manage sub-accounts for customers including balances and funding
  name: Tango Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List all customer accounts
    question: Which customer accounts exist across every customer?
  - id: listCustomerAccounts
    intent: List a customer's accounts
    question: What accounts belong to one customer?
  - id: createAccount
    intent: Create an account for a customer
    question: How do I open a new account for a customer?
  - id: getAccount
    intent: Get a customer account and its balance
    question: What is the current balance of a customer account?
  - id: updateAccount
    intent: Update a customer account
    question: How do I rename an existing account?
  phrasing_ops: 5
  slug: tango-accounts-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Browse the global digital reward catalog
  name: Tango Catalog API
  phrasing_intents:
  - id: getCatalog
    intent: List the full digital reward catalog
    question: What gift cards and prepaid cards are available to my customers?
  - id: listBrandCategories
    intent: List brand categories for filtering the catalog
    question: Which brand categories can I filter the reward catalog by?
  - id: listChoiceProducts
    intent: List Tango Choice products
    question: What Tango Choice products are available?
  - id: getChoiceProduct
    intent: Get a choice gift card product
    question: What are the details of a specific choice gift card?
  phrasing_ops: 4
  slug: tango-catalog-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Manage customer accounts within the Tango platform
  name: Tango Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List all customers
    question: Which customer accounts exist on the platform?
  - id: createCustomer
    intent: Create a customer account
    question: How do I add a new customer to the platform?
  - id: getCustomer
    intent: Get a customer's details
    question: What are the details of a specific customer?
  phrasing_ops: 3
  slug: tango-customers-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Create and manage email delivery templates for rewards
  name: Tango Digital Templates API
  phrasing_intents:
  - id: listDigitalTemplates
    intent: List digital email templates
    question: Which email templates are configured for reward notifications?
  - id: createDigitalTemplate
    intent: Create a digital email template
    question: How do I add a new email template for reward notifications?
  - id: getDigitalTemplate
    intent: Get a digital email template
    question: What subject and message does a particular digital template have?
  - id: updateDigitalTemplate
    intent: Update a digital email template
    question: Can I change the subject of an existing digital template?
  - id: deleteDigitalTemplate
    intent: Delete a digital email template
    question: How do I remove an email template I no longer use?
  phrasing_ops: 5
  slug: tango-digital-templates-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Fund accounts via credit card deposits and fund transfers
  name: Tango Funding API
  phrasing_intents:
  - id: createCreditCardDeposit
    intent: Fund an account with a credit card
    question: How do I fund a customer's account balance with a credit card?
  - id: getCreditCardDeposit
    intent: Get a credit card deposit
    question: What are the details of a credit card deposit?
  - id: listCreditCards
    intent: List registered credit cards
    question: Which credit cards are registered on my account?
  - id: registerCreditCard
    intent: Register a credit card
    question: How do I add a new credit card to my account?
  - id: getCreditCard
    intent: Get a registered credit card
    question: What details are stored for a registered card?
  - id: listFundTransfers
    intent: List fund transfer history
    question: What fund transfers have happened on my account?
  phrasing_ops: 6
  slug: tango-funding-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Manage individual order line items
  name: Tango Line Items API
  phrasing_intents:
  - id: listLineItems
    intent: List order line items
    question: Which rewards or gift cards have been ordered in my account?
  - id: listLineItemReasonCodes
    intent: List line item reason codes
    question: What reason codes can I use when changing a line item's status?
  - id: getLineItem
    intent: Get an order line item
    question: What are the details of one specific line item?
  - id: updateLineItem
    intent: Update a line item's notes
    question: Can I add notes to a line item without changing its status?
  - id: cancelLineItem
    intent: Cancel a pending line item
    question: How do I cancel a reward order before it's fulfilled?
  - id: freezeLineItem
    intent: Freeze a line item
    question: Can I pause delivery of a reward order temporarily?
  - id: unfreezeLineItem
    intent: Unfreeze a frozen line item
    question: How do I resume delivery of a frozen reward order?
  - id: reissueLineItem
    intent: Reissue a failed or expired line item
    question: How do I reissue a reward that failed or expired?
  phrasing_ops: 9
  slug: tango-line-items-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Configure low balance alerts for accounts
  name: Tango Low Balance Alerts API
  phrasing_intents:
  - id: createLowBalanceAlert
    intent: Set a low balance alert threshold
    question: How do I get emailed when an account balance drops below a certain amount?
  - id: listLowBalanceAlerts
    intent: List low balance alerts for an account
    question: Which accounts are running low on balance for my customer?
  - id: getLowBalanceAlert
    intent: Get a low balance alert
    question: What threshold and email does one low balance alert use?
  - id: updateLowBalanceAlert
    intent: Change a low balance alert threshold
    question: Can I raise or lower the threshold on an existing low balance alert?
  - id: deleteLowBalanceAlert
    intent: Remove a low balance alert
    question: How do I stop low balance alerts on an account?
  phrasing_ops: 5
  slug: tango-low-balance-alerts-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Place and manage reward orders
  name: Tango Orders API
  phrasing_intents:
  - id: listOrders
    intent: List reward orders
    question: Which reward orders has my account placed?
  - id: createOrder
    intent: Place a reward order
    question: How do I send a digital gift card to an employee?
  - id: getOrder
    intent: Get a reward order
    question: What are the details of a specific reward order?
  - id: resendOrder
    intent: Resend a fulfilled reward order
    question: How do I resend a reward order that failed to reach the recipient?
  phrasing_ops: 4
  slug: tango-orders-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Exchange rates, reward countries, and credential types
  name: Tango Reference Data API
  phrasing_intents:
  - id: getExchangeRates
    intent: Get current exchange rates
    question: What is the current exchange rate between USD and EUR?
  - id: listRewardCountries
    intent: List countries where rewards can be delivered
    question: In which countries can digital rewards be delivered?
  - id: listCredentialTypes
    intent: List credential types for reward delivery
    question: What credential types are available for delivering rewards?
  phrasing_ops: 3
  slug: tango-reference-data-api
arazzos:
- description: Create a digital email template, then place a reward order that delivers using that template.
  name: Tango Branded Order with Email Template
  slug: tango-branded-order-with-template-workflow
- description: Browse brand categories, list Tango Choice products, and fetch one Choice product's detail.
  name: Tango Explore Catalog and Choice Product
  slug: tango-explore-catalog-choice-product-workflow
- description: Freeze a line item to suspend delivery, then cancel it and confirm the cancellation.
  name: Tango Freeze and Cancel a Line Item
  slug: tango-freeze-and-cancel-line-item-workflow
- description: Register a credit card, deposit funds onto an account with it, and confirm the deposit settled.
  name: Tango Fund Account by Credit Card
  slug: tango-fund-account-credit-card-workflow
- description: Confirm an account exists, set a low balance alert on it, and verify the alert.
  name: Tango Configure Low Balance Alert
  slug: tango-low-balance-alert-workflow
- description: Create a customer, provision a funding account under it, and confirm the account balance.
  name: Tango Onboard Customer and Account
  slug: tango-onboard-customer-account-workflow
- description: Check an account balance, then branch to place a reward order only when funds are sufficient.
  name: Tango Place Order with Balance Check
  slug: tango-place-order-with-balance-check-workflow
- description: Select a brand from the catalog, place a reward order for it, and confirm the order.
  name: Tango Place Reward Order
  slug: tango-place-reward-order-workflow
- description: Look up an order, resend it to the recipient, and confirm the resend.
  name: Tango Resend Order
  slug: tango-resend-order-workflow
- description: Inspect a line item and branch — resend it when fulfilled, otherwise reissue it.
  name: Tango Resolve a Failed Line Item
  slug: tango-resolve-line-item-workflow
artifact_total: 47
collections:
- collection_type: postman
  name: Tango RaaS API
  slug: postman-tango-raas-api
- collection_type: open
  name: Tango RaaS Accounts API
  slug: open-tango-accounts-api
- collection_type: open
  name: Tango RaaS Accounts Catalog API
  slug: open-tango-catalog-api
- collection_type: open
  name: Tango RaaS Accounts Customers API
  slug: open-tango-customers-api
- collection_type: open
  name: Tango RaaS Accounts Digital Templates API
  slug: open-tango-digital-templates-api
- collection_type: open
  name: Tango RaaS Accounts Funding API
  slug: open-tango-funding-api
- collection_type: open
  name: Tango RaaS Accounts Line Items API
  slug: open-tango-line-items-api
- collection_type: open
  name: Tango RaaS Accounts Low Balance Alerts API
  slug: open-tango-low-balance-alerts-api
- collection_type: open
  name: Tango RaaS Accounts Orders API
  slug: open-tango-orders-api
- collection_type: open
  name: Tango RaaS API
  slug: open-tango-raas-api
- collection_type: open
  name: Tango RaaS Accounts Reference Data API
  slug: open-tango-reference-data-api
common:
- group: other
  href: https://artifacts.apis.io/tango/capabilities/tango-capability-edges.yml
  title: Tango Business Capability Map
  type: CapabilityMap
  url: capabilities/tango-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tango/plans/tango-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tango-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tango/rate-limits/tango-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tango-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tango/finops/tango-finops.yml
  title: ''
  type: FinOps
  url: finops/tango-finops.yml
- group: agent
  href: https://artifacts.apis.io/tango/agentic-access/tango-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tango-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tango/security/tango-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tango-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tango/authentication/tango-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tango-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tango/overview
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-branded-order-with-template-workflow.yml
  title: Tango Branded Order with Email Template
  type: Arazzo
  url: arazzo/tango-branded-order-with-template-workflow.yml
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-explore-catalog-choice-product-workflow.yml
  title: Tango Explore Catalog and Choice Product
  type: Arazzo
  url: arazzo/tango-explore-catalog-choice-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-freeze-and-cancel-line-item-workflow.yml
  title: Tango Freeze and Cancel a Line Item
  type: Arazzo
  url: arazzo/tango-freeze-and-cancel-line-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-fund-account-credit-card-workflow.yml
  title: Tango Fund Account by Credit Card
  type: Arazzo
  url: arazzo/tango-fund-account-credit-card-workflow.yml
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-low-balance-alert-workflow.yml
  title: Tango Configure Low Balance Alert
  type: Arazzo
  url: arazzo/tango-low-balance-alert-workflow.yml
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-onboard-customer-account-workflow.yml
  title: Tango Onboard Customer and Account
  type: Arazzo
  url: arazzo/tango-onboard-customer-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-place-order-with-balance-check-workflow.yml
  title: Tango Place Order with Balance Check
  type: Arazzo
  url: arazzo/tango-place-order-with-balance-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-place-reward-order-workflow.yml
  title: Tango Place Reward Order
  type: Arazzo
  url: arazzo/tango-place-reward-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-resend-order-workflow.yml
  title: Tango Resend Order
  type: Arazzo
  url: arazzo/tango-resend-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/tango/arazzo/tango-resolve-line-item-workflow.yml
  title: Tango Resolve a Failed Line Item
  type: Arazzo
  url: arazzo/tango-resolve-line-item-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tango-io
- group: company
  title: ''
  type: Website
  url: https://www.tangocard.com/
- group: start
  title: ''
  type: Portal
  url: https://developers.tangocard.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tangocard.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.tangocard.com/docs/authentication
- group: start
  title: ''
  type: Sandbox
  url: https://portal.sandbox.tangocard.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.tangocard.com/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tangocard.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tangocard.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.tangocard.com/contact/
- group: start
  title: ''
  type: Login
  url: https://portal.tangocard.com
- group: docs
  href: https://artifacts.apis.io/tango/openapi/_original/tango-raas-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/tango-raas-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/tango/json-schema/tango-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tango-order-schema.json
- group: docs
  href: https://artifacts.apis.io/tango/json-schema/tango-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tango-account-schema.json
- group: docs
  href: https://artifacts.apis.io/tango/json-schema/tango-catalog-item-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tango-catalog-item-schema.json
- group: design
  href: https://artifacts.apis.io/tango/json-structure/tango-order-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/tango-order-structure.json
- group: design
  href: https://artifacts.apis.io/tango/json-ld/tango-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tango-context.jsonld
- group: design
  href: https://artifacts.apis.io/tango/rules/tango-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tango-rules.yml
- group: design
  href: https://artifacts.apis.io/tango/vocabulary/tango-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tango-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.tangocard.com/solutions/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.tangocard.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.tangocard.com/blog/
created: '2026-03-16'
description: Tango (formerly Tango Card) is a rewards-as-a-service platform that provides APIs for automating digital reward and incentive delivery. The Tango RaaS API enables companies to integrate a global catalog of 3,100+ digital gift cards, prepaid cards, and charitable donations directly into their products and workflows. Tango serves loyalty programs, research panels, employee recognition platforms, and consumer incentive applications worldwide.
examples:
- key_count: 2
  name: Tango Create Order Example
  slug: tango-create-order-example
- key_count: 2
  name: Tango Get Catalog Example
  slug: tango-get-catalog-example
- key_count: 2
  name: Tango List Customers Example
  slug: tango-list-customers-example
finops:
- has_sources: false
  method: generated
  name: Tango Finops
  primary_unit: request
  service_category: API
  slug: tango-finops
  template: true
image: https://www.tangocard.com/wp-content/uploads/2021/06/tango-logo.png
json_schemas:
- name: Tango Account
  property_count: 8
  slug: tango-account
- name: Tango Catalog Item
  property_count: 6
  slug: tango-catalog-item
- name: Tango Order
  property_count: 9
  slug: tango-order
json_structures:
- name: Tango Order Structure
  property_count: 0
  slug: tango-order-structure
jsonld:
- class_count: 43
  name: Tango Context
  property_count: 0
  slug: tango-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.tangocard.com over HTTP; 5 tools listed.
  name: Tango MCP Server
  slug: tango
modified: '2026-05-19'
name: Tango
nav: Providers
network: true
overview: 'Tango publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Catalog API, Customers API, and 6 more. Tagged areas include Catalog Management, Digital Rewards, Gift Cards, Incentives, and Loyalty.


  The Tango catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tango''s developer surface includes authentication, developer portal, getting-started guide, sandbox, changelog, engineering blog, and 34 more developer resources.'
plans:
- name: Tango Plans Pricing
  plan_count: 3
  slug: tango-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Tango Rate Limits
  slug: tango-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tango — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tango-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Tango API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 8
  slug: tango-rules
score:
  band: developing
  composite: 44.8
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
    base: 45.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 27.3
    contract_quality: 64.2
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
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
screenshot: https://apis.io/screenshots/tango/tango-2026-06-20T194913.png
security:
- kind: authentication
  name: Tango Authentication
  slug: tango-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tango Domain Security
  slug: tango-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tango
tags:
- Catalog Management
- Digital Rewards
- Gift Cards
- Incentives
- Loyalty
- Rewards As A Service
- Loyalty & Incentives
website: https://www.tangocard.com/
---
