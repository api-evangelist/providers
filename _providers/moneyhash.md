---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 1
  name: MoneyHash Agentic Access
  operation_count: 86
  slug: moneyhash-agentic-access
  summary_line: 86 operations · 52 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Accounts API from MoneyHash — 5 operation(s) for accounts.
  name: MoneyHash Accounts API
  phrasing_intents:
  - id: v1.1_accounts_list
    intent: List organization accounts
    question: Which organization accounts exist in MoneyHash?
  - id: v1.1_accounts_create
    intent: Create an organization account
    question: How do I create a new organization account with its own API keys?
  - id: v1.1_accounts_get_from_access_token_retrieve
    intent: Get an account from its access token
    question: What account does a given access token belong to?
  - id: v1.1_accounts_payment_methods_create
    intent: List payment methods for an account
    question: Which payment methods can a customer pay with on my account?
  - id: v1.1_accounts_reset_access_token_create
    intent: Reset an account's access token
    question: How do I invalidate an account's current access token and issue a new one?
  - id: v1.1_accounts_transactions_list
    intent: List transactions for an account
    question: What transactions have been processed on an account?
  phrasing_ops: 6
  slug: moneyhash-accounts-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Customers API from MoneyHash — 8 operation(s) for customers.
  name: MoneyHash Customers API
  phrasing_intents:
  - id: v1.1_customers_list
    intent: List customers
    question: Who are my customers?
  - id: v1.1_customers_create
    intent: Create a customer
    question: How do I add a new customer to MoneyHash?
  - id: v1.1_customers_partial_update
    intent: Update a customer
    question: Can I change a customer's email or phone number?
  - id: v1.1_customers_retrieve
    intent: Get a customer
    question: What are the details of one customer?
  - id: v1.1_customers_destroy
    intent: Delete a customer
    question: How do I remove a customer?
  - id: v1.1_customers_cards_list
    intent: List a customer's cards
    question: Which cards are on file for a customer?
  - id: v1.1_customers_cards_destroy
    intent: Remove a card from a customer
    question: How do I remove a card from a customer?
  - id: v1.1_customers_subscriptions_retrieve
    intent: List a customer's subscriptions
    question: What subscriptions does a customer have?
  phrasing_ops: 11
  slug: moneyhash-customers-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Direct API from MoneyHash — 6 operation(s) for direct.
  name: MoneyHash Direct API
  phrasing_intents:
  - id: v1.1_direct_payments_intent_create
    intent: Create a direct payment intent
    question: How do I create a payment intent that charges a customer a set amount?
  - id: v1.1_direct_payments_intents_retrieve
    intent: Get a direct payment intent
    question: What is the status of a payment intent I created?
  - id: v1.1_direct_payments_intents_card_token_create
    intent: Pay a direct intent with a card token
    question: Can I charge a card token through a payment intent I already created?
  - id: v1.1_direct_payments_intents_receipt_create
    intent: Submit a native pay receipt to a direct intent
    question: How do I submit an Apple Pay receipt to a payment intent?
  - id: v1.1_direct_payments_intents_update_method_create
    intent: Switch the payment method on a direct intent
    question: Can I change the payment method a customer uses on a payment intent?
  - id: v1.1_direct_payments_intents_create
    intent: Pay a direct intent with a selected method
    question: How do I complete a payment intent by choosing a specific payment method?
  phrasing_ops: 6
  slug: moneyhash-direct-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The External API from MoneyHash — 6 operation(s) for external.
  name: MoneyHash External API
  phrasing_intents:
  - id: v1.2_external_payments_intents_get_current_state_create
    intent: Get a payment intent's current state
    question: What is the current status of a payment intent?
  - id: v1.1_external_payments_intent_create
    intent: Create a payment intent
    question: How do I create a payment intent for a customer?
  - id: v1.1_external_payments_intents_retrieve
    intent: Get a payment intent's details
    question: What are the details of a payment intent?
  - id: v1.1_external_payments_intents_card_token_create
    intent: Pay a payment intent with a card token
    question: How do I charge a saved card token against a payment intent?
  - id: v1.1_external_payments_intents_receipt_create
    intent: Submit a native pay receipt
    question: How do I submit an Apple Pay receipt after a customer pays natively?
  - id: v1.1_external_payments_intents_update_method_create
    intent: Change the payment method on a payment intent
    question: How do I let a customer switch payment methods on a payment intent?
  phrasing_ops: 6
  slug: moneyhash-external-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Loyalty API from MoneyHash — 4 operation(s) for loyalty.
  name: MoneyHash Loyalty API
  phrasing_intents:
  - id: v1.1_loyalty_earn_create
    intent: Earn loyalty points for a transaction
    question: How do I earn loyalty points for a customer's purchase?
  - id: v1.1_loyalty_earn_retrieve
    intent: Check a loyalty earn transaction
    question: Has my loyalty earn been processed yet?
  - id: v1.1_loyalty_earn_reverse_create
    intent: Reverse a loyalty earn
    question: Can I reverse a loyalty earn I already processed?
  - id: v1.1_loyalty_eligibility_create
    intent: Check whether a customer is eligible for loyalty
    question: Is this customer eligible to earn loyalty points with a loyalty provider?
  phrasing_ops: 4
  slug: moneyhash-loyalty-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Payment Links API from MoneyHash — 3 operation(s) for payment links.
  name: MoneyHash Payment Links API
  phrasing_intents:
  - id: v1.1_payment_links_create
    intent: Create a payment link
    question: How do I create a payment link so customers can pay me?
  - id: v1.1_payment_links_status_retrieve
    intent: Get a payment link's status
    question: Has a customer paid a payment link I sent them?
  - id: v1.1_payment_links_update_quantities_create
    intent: Change quantities on a payment link
    question: Can I change how many of an item a customer pays for on a payment link?
  phrasing_ops: 3
  slug: moneyhash-payment-links-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Payments API from MoneyHash — 12 operation(s) for payments.
  name: MoneyHash Payments API
  phrasing_intents:
  - id: v1.1_payments_charge_card_token_create
    intent: Charge a card token
    question: How do I charge a card token directly instead of creating a payment intent?
  - id: v1.1_payments_intent_create
    intent: Create a payment intent
    question: How do I create a payment intent for a card token?
  - id: v1.1_payments_intent_retrieve
    intent: Get a payment intent
    question: What is the status of a payment intent I created?
  - id: v1.1_payments_intent_close_create
    intent: Close a payment intent
    question: How do I close a payment intent that is no longer needed?
  - id: v1.1_payments_intents_transactions_list
    intent: List transactions on a payment intent
    question: Which transactions belong to a payment intent?
  - id: v1.1_payments_transactions_retrieve
    intent: Get a payment transaction
    question: What happened with a specific payment transaction?
  - id: v1.1_payments_transactions_anomalies_resolve_create
    intent: Resolve a transaction anomaly
    question: How do I mark a flagged transaction anomaly as resolved?
  - id: v1.1_payments_transactions_capture_create
    intent: Capture a payment transaction
    question: How do I capture the funds from an authorized card transaction?
  phrasing_ops: 12
  slug: moneyhash-payments-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Payout API from MoneyHash — 10 operation(s) for payout.
  name: MoneyHash Payout API
  phrasing_intents:
  - id: v1.1_payout_bulk_requests_list
    intent: List bulk payout requests
    question: Which bulk payout requests have I created?
  - id: v1.1_payout_bulk_requests_create
    intent: Create a bulk payout request
    question: How do I send many payouts in one request?
  - id: v1.1_payout_bulk_requests_retrieve
    intent: Get a bulk payout request
    question: What are the details of one bulk payout request?
  - id: v1.1_payout_bulk_requests_cancel_create
    intent: Cancel a bulk payout request
    question: How do I stop a bulk payout request before it goes out?
  - id: v1.1_payout_bulk_requests_items_list
    intent: List items in a bulk payout request
    question: Which payouts are included in a bulk request?
  - id: v1.1_payout_bulk_requests_items_retrieve
    intent: Get one item of a bulk payout request
    question: How do I look up a single item in a bulk payout request?
  - id: v1.1_payout_bulk_requests_items_cancel_create
    intent: Cancel one item in a bulk payout request
    question: How do I stop just one payout inside a bulk request?
  - id: v1.1_payout_intent_create
    intent: Create a payout intent
    question: How do I start a payout for a customer?
  phrasing_ops: 11
  slug: moneyhash-payout-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Providers API from MoneyHash — 5 operation(s) for providers.
  name: MoneyHash Providers API
  phrasing_intents:
  - id: v1_providers_available_list
    intent: List service providers available to connect
    question: Which payment service providers can I connect my account to?
  - id: v1_providers_connected_list
    intent: List connected service providers
    question: What service providers are already connected to my account?
  - id: v1_providers_countries_retrieve
    intent: List countries where providers operate
    question: In which countries do the supported service providers operate?
  - id: v1_providers_sync_available_list
    intent: List sync service providers
    question: Which service providers can I sync data from?
  - id: v1_providers_sync_available_create
    intent: Create a sync service provider
    question: How do I register a service provider to sync data from?
  - id: v1_providers_sync_connected_list
    intent: List connected sync service providers
    question: Which sync providers have I connected?
  phrasing_ops: 6
  slug: moneyhash-providers-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Reconciliations API from MoneyHash — 3 operation(s) for reconciliations.
  name: MoneyHash Reconciliations API
  phrasing_intents:
  - id: v1.4_reconciliations_settlement_files_create
    intent: Create a settlement file for upload
    question: How do I prepare a settlement file for a payment processor?
  - id: v1.4_reconciliations_settlement_files_confirm_upload_create
    intent: Confirm a settlement file was uploaded
    question: How do I tell MoneyHash the settlement file upload finished?
  - id: v1.4_reconciliations_settlement_operations_list
    intent: List settlement operations
    question: Which settlement operations have I processed?
  phrasing_ops: 3
  slug: moneyhash-reconciliations-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Subscriptions API from MoneyHash — 11 operation(s) for subscriptions.
  name: MoneyHash Subscriptions API
  phrasing_intents:
  - id: v1.1_subscriptions_list
    intent: List subscriptions
    question: Which subscriptions have I created?
  - id: v1.1_subscriptions_create
    intent: Create a subscription
    question: How do I subscribe a customer to a plan?
  - id: v1.1_subscriptions_plan_groups_list
    intent: List subscription plan groups
    question: What plan groups exist for subscriptions?
  - id: v1.1_subscriptions_plan_groups_retrieve
    intent: Get a subscription plan group
    question: What plans are in a particular plan group?
  - id: v1.1_subscriptions_plans_list
    intent: List subscription plans
    question: Which subscription plans have I created?
  - id: v1.1_subscriptions_plans_create
    intent: Create a subscription plan
    question: How do I create a monthly subscription plan?
  - id: v1.1_subscriptions_retrieve
    intent: Get a subscription
    question: What are the details of a subscription?
  - id: v1.1_subscriptions_card_token_create
    intent: Set a card token on a subscription
    question: How do I store a card token on a subscription?
  phrasing_ops: 13
  slug: moneyhash-subscriptions-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Tokens API from MoneyHash — 3 operation(s) for tokens.
  name: MoneyHash Tokens API
  phrasing_intents:
  - id: v1.1_tokens_cards_create
    intent: Create a card token for a customer
    question: How do I tokenize a card for a customer so I can accept payments?
  - id: v1.1_tokens_cards_retrieve
    intent: Get a card token
    question: What are the details of a card token I created?
  - id: v1.1_tokens_intent_details_retrieve
    intent: Get a card token intent by its ID
    question: How do I check whether a card token intent has completed?
  phrasing_ops: 3
  slug: moneyhash-tokens-api
- baseURL: https://web.moneyhash.io
  baseurl_source: declared
  description: The Transactions API from MoneyHash — 1 operation(s) for transactions.
  name: MoneyHash Transactions API
  phrasing_intents:
  - id: v1.1_transactions_transition_create
    intent: Mark a cash on delivery transaction as successful or failed
    question: How do I mark a cash on delivery transaction as successful?
  phrasing_ops: 1
  slug: moneyhash-transactions-api
artifact_total: 22
asyncapis:
- description: ''
  name: Moneyhash Webhooks
  slug: moneyhash-webhooks
common:
- group: other
  href: https://artifacts.apis.io/moneyhash/capabilities/moneyhash-capability-edges.yml
  title: MoneyHash Business Capability Map
  type: CapabilityMap
  url: capabilities/moneyhash-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/moneyhash/agentic-access/moneyhash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moneyhash-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/moneyhash/plans/moneyhash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moneyhash-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moneyhash/rules/moneyhash-rules.yml
  title: ''
  type: Spectral
  url: rules/moneyhash-rules.yml
- group: design
  href: https://artifacts.apis.io/moneyhash/json-ld/moneyhash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moneyhash-context.jsonld
- group: design
  href: https://artifacts.apis.io/moneyhash/vocabulary/moneyhash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moneyhash-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/moneyhash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moneyhash/asyncapi/moneyhash-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moneyhash-webhooks.yml
- group: design
  href: https://artifacts.apis.io/moneyhash/data-model/moneyhash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moneyhash-data-model.yml
- group: start
  href: https://artifacts.apis.io/moneyhash/sandbox/moneyhash-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moneyhash-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/moneyhash/authentication/moneyhash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moneyhash-authentication.yml
- group: design
  href: https://artifacts.apis.io/moneyhash/errors/moneyhash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moneyhash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moneyhash/conformance/moneyhash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moneyhash-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moneyhash/llms/moneyhash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moneyhash-llms.txt
- group: other
  href: https://artifacts.apis.io/moneyhash/hosts/moneyhash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moneyhash-hosts.yml
- group: other
  href: https://artifacts.apis.io/moneyhash/vendors/moneyhash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moneyhash-vendors.yml
- group: build
  href: https://artifacts.apis.io/moneyhash/packages/moneyhash-packages.yml
  title: ''
  type: SDKs
  url: packages/moneyhash-packages.yml
- group: build
  href: https://artifacts.apis.io/moneyhash/packages/moneyhash-packages.yml
  title: ''
  type: Packages
  url: packages/moneyhash-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://moneyhash.io/get-started
- group: company
  title: ''
  type: Blog
  url: https://moneyhash.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.moneyhash.io/reference
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moneyhash.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MoneyHash
- group: auth
  href: https://artifacts.apis.io/moneyhash/security/moneyhash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneyhash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moneyhash.io/
created: '2026-10-26'
description: MoneyHash is a payment orchestration platform targeting emerging and global markets. It offers an all‑in‑one flexible solution for payment processing, revenue operations, and scaling payment infrastructure across growth stages. The service helps businesses build, optimize, and expand their payment capabilities, providing tools for handling transactions, compliance, and financial operations in a unified platform.
image: https://framerusercontent.com/assets/i3qlo7m4yhseSbNPdoVnVXLwVQ.png
jsonld:
- class_count: 120
  name: Moneyhash Context
  property_count: 420
  slug: moneyhash-context
layout: provider
modified: '2026-10-26'
name: MoneyHash
nav: Providers
network: true
overview: 'MoneyHash publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Customers API, Direct API, and 10 more. Tagged areas include Company, Payments, Fintech, and Orchestration.


  The MoneyHash catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MoneyHash''s developer surface includes sandbox, authentication, getting-started guide, engineering blog, API reference, documentation, and 19 more developer resources.'
plans:
- name: MoneyHash Plans Pricing
  plan_count: 1
  slug: moneyhash-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: MoneyHash API Rules
  rule_count: 12
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 5
  slug: moneyhash-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.78
  coverage:
    artifact_dirs: 27
    catalog_earned: 51.8
    catalog_earned_first_party: 8.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 49.4
    discoverability: 55.4
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moneyhash/moneyhash-2026-11-03T135831.png
security:
- kind: authentication
  name: MoneyHash Authentication
  slug: moneyhash-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MoneyHash Domain Security
  slug: moneyhash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: moneyhash-create-and-pay-payment-intent
  slug: moneyhash-create-and-pay-payment-intent
  url: https://artifacts.apis.io/moneyhash/skills/moneyhash-create-and-pay-payment-intent.md
- name: moneyhash-settlement-file-process
  slug: moneyhash-settlement-file-process
  url: https://artifacts.apis.io/moneyhash/skills/moneyhash-settlement-file-process.md
slug: moneyhash
tags:
- Company
- Payments
- Fintech
- Orchestration
website: https://moneyhash.io/
---
