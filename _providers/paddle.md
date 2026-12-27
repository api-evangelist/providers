---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Paddle Agentic Access
  operation_count: 53
  slug: paddle-agentic-access
  summary_line: 53 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Addresses API from Paddle — 2 operation(s) for addresses.
  name: Paddle Addresses API
  phrasing_intents:
  - id: list-addresses
    intent: List a customer's addresses
    question: What billing and shipping addresses are on file for a customer?
  - id: create-address
    intent: Add an address to a customer
    question: How do I add a new billing address for a customer?
  - id: get-address
    intent: Get one of a customer's addresses
    question: How do I look up a single address on a customer's account?
  - id: update-address
    intent: Update a customer's address
    question: How do I change the city or postal code on an existing customer address?
  phrasing_ops: 4
  slug: paddle-addresses-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Adjustments API from Paddle — 2 operation(s) for adjustments.
  name: Paddle Adjustments API
  phrasing_intents:
  - id: list-adjustments
    intent: List billing adjustments
    question: What billing adjustments have been made to my subscriptions?
  - id: create-adjustment
    intent: Adjust a subscription billing amount
    question: How do I credit a customer's subscription balance?
  - id: get-adjustment-credit-note
    intent: Download a credit note for an adjustment
    question: Can I download a PDF credit note for an adjustment?
  phrasing_ops: 3
  slug: paddle-adjustments-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Businesses API from Paddle — 2 operation(s) for businesses.
  name: Paddle Businesses API
  phrasing_intents:
  - id: list-businesses
    intent: List a customer's businesses
    question: Which businesses are registered to a customer?
  - id: create-business
    intent: Add a business to a customer
    question: How do I register a company profile for a customer?
  - id: get-business
    intent: Get a customer's business
    question: What are the details of one business on a customer?
  - id: update-business
    intent: Update a customer's business
    question: How do I change a business name on a customer?
  phrasing_ops: 4
  slug: paddle-businesses-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Customers API from Paddle — 2 operation(s) for customers.
  name: Paddle Customers API
  phrasing_intents:
  - id: list-customers
    intent: List customers
    question: How do I get the list of customers in my Paddle account?
  - id: create-customer
    intent: Create a customer
    question: How do I add a new customer to Paddle?
  - id: get-customer
    intent: Get a customer
    question: How do I look up one customer by ID?
  - id: update-customer
    intent: Update a customer's email
    question: How do I change a customer's email address?
  phrasing_ops: 4
  slug: paddle-customers-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Discounts API from Paddle — 1 operation(s) for discounts.
  name: Paddle Discounts API
  phrasing_intents:
  - id: list-discounts
    intent: List discounts
    question: What discounts are available in Paddle Billing?
  phrasing_ops: 1
  slug: paddle-discounts-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Event Types API from Paddle — 1 operation(s) for event types.
  name: Paddle Event Types API
  phrasing_intents:
  - id: list-event-types
    intent: List Paddle event types
    question: What event types can I subscribe to for billing events?
  phrasing_ops: 1
  slug: paddle-event-types-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Events API from Paddle — 1 operation(s) for events.
  name: Paddle Events API
  phrasing_intents:
  - id: list-events
    intent: List Paddle billing events
    question: What billing events have happened in my Paddle account?
  phrasing_ops: 1
  slug: paddle-events-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Notification Settings API from Paddle — 2 operation(s) for notification settings.
  name: Paddle Notification Settings API
  phrasing_intents:
  - id: list-notification-settings
    intent: List notification destinations
    question: Which webhooks and emails receive Paddle notifications?
  - id: create-notification-setting
    intent: Create a notification destination
    question: How do I get notifications sent to a webhook URL?
  - id: get-notification-setting
    intent: Get a notification setting
    question: What events does a particular notification destination subscribe to?
  - id: update-notification-setting
    intent: Update a notification destination
    question: Can I change the events a notification destination subscribes to?
  - id: delete-notification-setting
    intent: Delete a notification destination
    question: How do I stop notifications going to a webhook?
  phrasing_ops: 5
  slug: paddle-notification-settings-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Notifications API from Paddle — 3 operation(s) for notifications.
  name: Paddle Notifications API
  phrasing_intents:
  - id: list-notifications
    intent: List Paddle notifications
    question: What notifications has Paddle sent me?
  - id: get-notification
    intent: Get one notification
    question: How do I read a single Paddle notification?
  - id: replay-notification
    intent: Replay a notification
    question: Can I resend a notification that failed?
  phrasing_ops: 3
  slug: paddle-notifications-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Prices API from Paddle — 3 operation(s) for prices.
  name: Paddle Prices API
  phrasing_intents:
  - id: list-prices
    intent: List subscription prices
    question: Which subscription prices are set up in Paddle?
  - id: create-price
    intent: Create a subscription price
    question: How do I add a new price for a product?
  - id: get-price
    intent: Get a subscription price
    question: What is the unit price of a particular price?
  - id: update-price
    intent: Update a subscription price
    question: How do I change the unit price of an existing price?
  - id: preview-prices
    intent: Preview prices with tax for a customer
    question: How much would a customer pay in their currency including tax?
  phrasing_ops: 5
  slug: paddle-prices-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Products API from Paddle — 2 operation(s) for products.
  name: Paddle Products API
  phrasing_intents:
  - id: list-products
    intent: List products
    question: Which products are available to sell?
  - id: create-product
    intent: Create a product
    question: How do I add a new product to my store?
  - id: get-product
    intent: Get a product
    question: What are the details of one product?
  - id: update-product
    intent: Update a product
    question: How do I rename an existing product?
  phrasing_ops: 4
  slug: paddle-products-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Reports API from Paddle — 3 operation(s) for reports.
  name: Paddle Reports API
  phrasing_intents:
  - id: list-reports
    intent: List revenue reports
    question: Which revenue reports have been run?
  - id: create-report
    intent: Run a revenue report
    question: How do I generate a report of my revenue?
  - id: get-report
    intent: Get a revenue report
    question: What are the details of one report?
  - id: get-report-csv
    intent: Download a report as CSV
    question: Can I download a report as a CSV file?
  phrasing_ops: 4
  slug: paddle-reports-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Subscriptions API from Paddle — 8 operation(s) for subscriptions.
  name: Paddle Subscriptions API
  phrasing_intents:
  - id: list-subscriptions
    intent: List subscriptions
    question: Which subscriptions are on trial or paused?
  - id: get-subscription
    intent: Get a subscription
    question: What are the plan and status of one subscription?
  - id: update-subscription
    intent: Update a subscription
    question: Can I change the plan a subscription is on?
  - id: activate-subscription
    intent: Activate a trialing subscription
    question: How do I turn a trialing subscription into a paid one?
  - id: pause-subscription
    intent: Pause a subscription
    question: Can I pause a subscription without cancelling it?
  - id: resume-subscription
    intent: Resume a paused subscription
    question: How do I restart a paused subscription?
  - id: cancel-subscription
    intent: Cancel a subscription
    question: Can I cancel a subscription early?
  - id: create-one-time-charge
    intent: Charge a subscription once
    question: Can I bill a subscription for a one-time fee?
  phrasing_ops: 9
  slug: paddle-subscriptions-api
- baseURL: https://api.paddle.com
  baseurl_source: declared
  description: The Transactions API from Paddle — 3 operation(s) for transactions.
  name: Paddle Transactions API
  phrasing_intents:
  - id: list-transactions
    intent: List transactions
    question: Which transactions have I processed?
  - id: create-transaction
    intent: Create a transaction
    question: How do I record a new sale?
  - id: get-transaction
    intent: Get a transaction
    question: What are the details of one transaction?
  - id: update-transaction
    intent: Update a transaction
    question: Can I correct a transaction after it's created?
  - id: get-transaction-invoice
    intent: Download a transaction's invoice
    question: Can I download the PDF invoice for a transaction?
  phrasing_ops: 5
  slug: paddle-transactions-api
artifact_total: 38
collections:
- collection_type: open
  name: Paddle Addresses API
  slug: open-paddle-addresses-api
- collection_type: open
  name: Paddle Addresses Adjustments API
  slug: open-paddle-adjustments-api
- collection_type: open
  name: Paddle Addresses Businesses API
  slug: open-paddle-businesses-api
- collection_type: open
  name: Paddle Addresses Customers API
  slug: open-paddle-customers-api
- collection_type: open
  name: Paddle Addresses Discounts API
  slug: open-paddle-discounts-api
- collection_type: open
  name: Paddle Addresses Event Types API
  slug: open-paddle-event-types-api
- collection_type: open
  name: Paddle Addresses Events API
  slug: open-paddle-events-api
- collection_type: open
  name: Paddle Addresses Notification Settings API
  slug: open-paddle-notification-settings-api
- collection_type: open
  name: Paddle Addresses Notifications API
  slug: open-paddle-notifications-api
- collection_type: open
  name: Paddle Addresses Prices API
  slug: open-paddle-prices-api
- collection_type: open
  name: Paddle Addresses Products API
  slug: open-paddle-products-api
- collection_type: open
  name: Paddle Addresses Reports API
  slug: open-paddle-reports-api
- collection_type: open
  name: Paddle Addresses Subscriptions API
  slug: open-paddle-subscriptions-api
- collection_type: open
  name: Paddle Addresses Transactions API
  slug: open-paddle-transactions-api
- collection_type: open
  name: Paddle API
  slug: open-paddle
common:
- group: other
  href: https://artifacts.apis.io/paddle/capabilities/paddle-capability-edges.yml
  title: Paddle Business Capability Map
  type: CapabilityMap
  url: capabilities/paddle-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/paddle/agentic-access/paddle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paddle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paddle/security/paddle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paddle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paddle/security/paddle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paddle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paddle/authentication/paddle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paddle-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PaddleHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paddle
- group: company
  title: ''
  type: Website
  url: https://www.paddle.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.paddle.com
- group: commercial
  href: https://artifacts.apis.io/paddle/plans/paddle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paddle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paddle/rate-limits/paddle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paddle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paddle/finops/paddle-finops.yml
  title: ''
  type: FinOps
  url: finops/paddle-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.paddle.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paddlehq/paddle-agent-skills
created: '2026-06-21'
description: Paddle is a merchant-of-record billing platform for SaaS and digital products. The Paddle Billing API manages the full revenue lifecycle - products, prices, customers, subscriptions, transactions, invoices, adjustments, and discounts - while Paddle handles global sales tax, payment processing, fraud, and compliance on the seller's behalf.
finops:
- has_sources: true
  method: generated
  name: Paddle Finops
  primary_unit: ''
  service_category: Billing and Payments
  slug: paddle-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paddle.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.paddle.com over HTTP.
  name: Paddle MCP Server
  slug: paddle
modified: '2026-06-21'
name: Paddle
nav: Providers
network: true
overview: 'Paddle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Addresses API, Adjustments API, Businesses API, and 11 more. Tagged areas include Billing, Payments, Subscription, Merchant of Record, and Software-as-a-Service.


  The Paddle catalog on APIs.io includes 1 Spectral governance ruleset.


  Paddle''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Paddle Plans Pricing
  plan_count: 2
  slug: paddle-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: Paddle Rate Limits
  slug: paddle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Paddle API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 2
  slug: paddle-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 19.5
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.09
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 50.9
    developer_ergonomics: 36.5
    discoverability: 68.3
    operational_transparency: 21.4
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paddle/paddle-2026-08-07T191251.png
security:
- kind: authentication
  name: Paddle Authentication
  slug: paddle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paddle Domain Security
  slug: paddle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Paddle Vulnerability Disclosure
  slug: paddle-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: paddle
tags:
- Billing
- Payments
- Subscription
- Merchant of Record
- Software-as-a-Service
website: https://www.paddle.com
---
