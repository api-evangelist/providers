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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Xflow Agentic Access
  operation_count: 71
  slug: xflow-agentic-access
  summary_line: 71 operations · 34 acting
api_count: 1
apis:
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Accounts API from Xflow — 4 operation(s) for accounts.
  name: Xflow Accounts API
  phrasing_intents:
  - id: ListAccounts
    intent: List accounts
    question: Which accounts have been created in the last month?
  - id: CreateAccount
    intent: Create an account
    question: How do I create a new user account?
  - id: RetrieveAccount
    intent: Get an account
    question: What are the details of a specific account?
  - id: UpdateAccount
    intent: Update an account
    question: How do I change the nickname on an existing account?
  - id: ActivateAccount
    intent: Activate an account
    question: How do I activate a deactivated account?
  - id: DeactivateAccount
    intent: Deactivate an account
    question: How do I deactivate an account?
  phrasing_ops: 6
  slug: xflow-accounts-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Addresses API from Xflow — 2 operation(s) for addresses.
  name: Xflow Addresses API
  phrasing_intents:
  - id: ListAddresses
    intent: List payout addresses
    question: Which payout addresses have I created?
  - id: CreateAddress
    intent: Create a payout address
    question: How do I add a bank account as a payout address?
  - id: RetrieveAddress
    intent: Get a payout address
    question: What are the details of one payout address?
  - id: UpdateAddress
    intent: Update a payout address
    question: How do I change the metadata on an address?
  phrasing_ops: 4
  slug: xflow-addresses-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Balance API from Xflow — 2 operation(s) for balance.
  name: Xflow Balance API
  phrasing_intents:
  - id: RetrieveBalance
    intent: Get a single account's balance
    question: What is the current balance of one account?
  - id: RetrieveAggregateBalance
    intent: Get the total balance across accounts
    question: What is the combined balance across all my accounts?
  phrasing_ops: 2
  slug: xflow-balance-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Deposits API from Xflow — 2 operation(s) for deposits.
  name: Xflow Deposits API
  phrasing_intents:
  - id: ListDeposits
    intent: List deposits
    question: Which deposits have been made into my account?
  - id: CreateDeposit
    intent: Record a deposit
    question: How do I record a deposit into an account?
  - id: RetrieveDeposit
    intent: Get a deposit
    question: What are the details of one deposit?
  - id: UpdateDeposit
    intent: Update a deposit
    question: Can I change the metadata on a deposit?
  phrasing_ops: 4
  slug: xflow-deposits-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Events API from Xflow — 2 operation(s) for events.
  name: Xflow Events API
  phrasing_intents:
  - id: ListEvents
    intent: List events
    question: What happened in my account last week?
  - id: RetrieveEvent
    intent: Get an event
    question: What exactly happened in a particular event?
  phrasing_ops: 2
  slug: xflow-events-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Files API from Xflow — 3 operation(s) for files.
  name: Xflow Files API
  phrasing_intents:
  - id: ListFiles
    intent: List uploaded files
    question: Which files have I uploaded to Xflow?
  - id: CreateFile
    intent: Upload a file
    question: How do I upload a document to Xflow?
  - id: RetrieveFile
    intent: Get a file's details
    question: What are the details of a specific file?
  - id: UpdateFile
    intent: Update a file's metadata
    question: Can I add metadata to a file I already uploaded?
  - id: DownloadFile
    intent: Download a file
    question: How do I download an uploaded file?
  phrasing_ops: 5
  slug: xflow-files-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Payments API from Xflow — 2 operation(s) for payments.
  name: Xflow Payments API
  phrasing_intents:
  - id: ListPayments
    intent: List payments
    question: Which payments have been made in a given currency?
  - id: RetrievePayment
    intent: Get a payment
    question: What are the details of one payment?
  phrasing_ops: 2
  slug: xflow-payments-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Payouts API from Xflow — 2 operation(s) for payouts.
  name: Xflow Payouts API
  phrasing_intents:
  - id: ListPayouts
    intent: List payouts
    question: Which payouts have been sent to a particular account?
  - id: RetrievePayout
    intent: Get a payout
    question: What are the details of one payout?
  - id: UpdatePayout
    intent: Update a payout's metadata
    question: Can I add metadata to an existing payout?
  phrasing_ops: 3
  slug: xflow-payouts-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Persons API from Xflow — 2 operation(s) for persons.
  name: Xflow Persons API
  phrasing_intents:
  - id: ListPersons
    intent: List persons on an account
    question: Who are the people on my account?
  - id: CreatePerson
    intent: Add a person to an account
    question: How do I add a director to my account?
  - id: RetrievePerson
    intent: Get a person's details
    question: What are the details of a specific person?
  - id: UpdatePerson
    intent: Update a person's details
    question: Can I change a person's name or relationship?
  - id: DeletePerson
    intent: Delete a person
    question: Is there a way to delete a person record?
  phrasing_ops: 5
  slug: xflow-persons-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Quotes API from Xflow — 1 operation(s) for quotes.
  name: Xflow Quotes API
  phrasing_intents:
  - id: RetrieveQuote
    intent: Get a supporting quote for a transfer
    question: What price does Xflow give me for a currency transfer?
  phrasing_ops: 1
  slug: xflow-quotes-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Receivables API from Xflow — 5 operation(s) for receivables.
  name: Xflow Receivables API
  phrasing_intents:
  - id: ListReceivables
    intent: List receivables
    question: Which receivables are outstanding in my account?
  - id: CreateReceivable
    intent: Create a receivable
    question: How do I create a receivable for a customer?
  - id: RetrieveReceivable
    intent: Get a receivable
    question: What are the details of one receivable?
  - id: UpdateReceivable
    intent: Update a receivable
    question: Can I change the amount or currency of an existing receivable?
  - id: ConfirmReceivable
    intent: Confirm a receivable
    question: How do I confirm the details of a receivable?
  - id: CancelReceivable
    intent: Cancel a receivable
    question: Can I cancel a receivable that hasn't been confirmed yet?
  - id: ReconcileReceivable
    intent: Reconcile a receivable
    question: How do I reconcile a receivable once payment is received?
  phrasing_ops: 7
  slug: xflow-receivables-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Transfers API from Xflow — 2 operation(s) for transfers.
  name: Xflow Transfers API
  phrasing_intents:
  - id: ListTransfers
    intent: List transfers
    question: Which transfers have been made to a particular account?
  - id: CreateTransfer
    intent: Send a transfer
    question: How do I send money from one account to another?
  - id: RetrieveTransfer
    intent: Get a transfer
    question: What are the details of a specific transfer?
  - id: UpdateTransfer
    intent: Update a transfer
    question: Can I change the description of a transfer after creating it?
  phrasing_ops: 4
  slug: xflow-transfers-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Account Settings API from Xflow — 3 operation(s) for account settings.
  name: Xflow Account Settings API
  phrasing_intents:
  - id: ListAccountSettings
    intent: List account settings for a user or platform
    question: Which payout settings are configured for my user account?
  - id: ListAccountSettingsConnected
    intent: List account settings for connected users
    question: What account settings do the connected users of my platform have?
  - id: RetrieveAccountSetting
    intent: Get one account setting
    question: What are the details of a specific account setting?
  - id: UpdateAccountSetting
    intent: Update an account setting
    question: How do I change the payout settings on an account?
  phrasing_ops: 4
  slug: xflow-account-settings-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Balance Transactions API from Xflow — 2 operation(s) for balance transactions.
  name: Xflow Balance Transactions API
  phrasing_intents:
  - id: ListBalanceTransactions
    intent: List balance transactions
    question: How do I see all my balance transactions?
  - id: RetrieveBalanceTransaction
    intent: Get a balance transaction
    question: How do I look up one balance transaction?
  phrasing_ops: 2
  slug: xflow-balance-transactions-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Exchange Rates API from Xflow — 2 operation(s) for exchange rates.
  name: Xflow Exchange Rates API
  phrasing_intents:
  - id: ListExchangeRates
    intent: List currency exchange rates
    question: What is the exchange rate between two currencies?
  - id: RetrieveExchangeRate
    intent: Get one exchange rate
    question: How do I check a single exchange rate?
  phrasing_ops: 2
  slug: xflow-exchange-rates-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Fee Plans API from Xflow — 2 operation(s) for fee plans.
  name: Xflow Fee Plans API
  phrasing_intents:
  - id: ListFeePlans
    intent: List fee plans
    question: Which fee plans apply to a given account?
  - id: CreateFeePlan
    intent: Create a fee plan
    question: How do I set a deposit fee for an account?
  - id: RetrieveFeePlan
    intent: Get a fee plan
    question: What deposit and payout fees are on a specific plan?
  - id: UpdateFeePlan
    intent: Update a fee plan
    question: Can I change the metadata on an existing fee plan?
  phrasing_ops: 4
  slug: xflow-fee-plans-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Payment Links API from Xflow — 6 operation(s) for payment links.
  name: Xflow Payment Links API
  phrasing_intents:
  - id: ListPaymentLinks
    intent: List payment links
    question: Which payment links have I created?
  - id: CreatePaymentLink
    intent: Create a payment link
    question: How do I create a payment link for a receivable?
  - id: RetrievePaymentLink
    intent: Get a payment link
    question: What is the status of a payment link?
  - id: UpdatePaymentLink
    intent: Update a payment link
    question: Can I change the metadata on an existing payment link?
  - id: ActivatePaymentLink
    intent: Activate a payment link
    question: How do I make a payment link active?
  - id: DeactivatePaymentLink
    intent: Deactivate a payment link
    question: Can I deactivate a payment link I no longer need?
  - id: ExpirePaymentLink
    intent: Expire a payment link
    question: How do I make a payment link expire before its date?
  - id: ExtendPaymentLink
    intent: Extend a payment link's expiry
    question: Can I extend the expiry date of a payment link?
  phrasing_ops: 8
  slug: xflow-payment-links-api
- baseURL: https://api.xflowpay.com
  baseurl_source: declared
  description: The Webhook Endpoints API from Xflow — 4 operation(s) for webhook endpoints.
  name: Xflow Webhook Endpoints API
  phrasing_intents:
  - id: ListWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I set up?
  - id: CreateWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I receive payment events at my own URL?
  - id: RetrieveWebhookEndpoint
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook endpoint use?
  - id: UpdateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: ActivateWebhookEndpoint
    intent: Activate a webhook endpoint
    question: How do I turn a deactivated webhook endpoint back on?
  - id: DeactivateWebhookEndpoint
    intent: Deactivate a webhook endpoint
    question: How do I stop a webhook from sending events?
  phrasing_ops: 6
  slug: xflow-webhook-endpoints-api
artifact_total: 47
asyncapis:
- description: ''
  name: Xflow Webhooks
  slug: xflow-webhooks
collections:
- collection_type: open
  name: Xflow Accounts API
  slug: open-xflow-accounts-api
- collection_type: open
  name: Xflow Accounts AccountSettings API
  slug: open-xflow-accountsettings-api
- collection_type: open
  name: Xflow Accounts Addresses API
  slug: open-xflow-addresses-api
- collection_type: open
  name: Xflow Accounts Balance API
  slug: open-xflow-balance-api
- collection_type: open
  name: Xflow Accounts BalanceTransactions API
  slug: open-xflow-balancetransactions-api
- collection_type: open
  name: Xflow Accounts Deposits API
  slug: open-xflow-deposits-api
- collection_type: open
  name: Xflow Accounts Events API
  slug: open-xflow-events-api
- collection_type: open
  name: Xflow Accounts ExchangeRates API
  slug: open-xflow-exchangerates-api
- collection_type: open
  name: Xflow Accounts FeePlans API
  slug: open-xflow-feeplans-api
- collection_type: open
  name: Xflow Accounts Files API
  slug: open-xflow-files-api
- collection_type: open
  name: Xflow Accounts PaymentLinks API
  slug: open-xflow-paymentlinks-api
- collection_type: open
  name: Xflow Accounts Payments API
  slug: open-xflow-payments-api
- collection_type: open
  name: Xflow Accounts Payouts API
  slug: open-xflow-payouts-api
- collection_type: open
  name: Xflow Accounts Persons API
  slug: open-xflow-persons-api
- collection_type: open
  name: Xflow Accounts Quotes API
  slug: open-xflow-quotes-api
- collection_type: open
  name: Xflow Accounts Receivables API
  slug: open-xflow-receivables-api
- collection_type: open
  name: Xflow Accounts Transfers API
  slug: open-xflow-transfers-api
- collection_type: open
  name: Xflow Accounts WebhookEndpoints API
  slug: open-xflow-webhookendpoints-api
common:
- group: commercial
  href: https://artifacts.apis.io/xflow/plans/xflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xflow-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/xflow/capabilities/xflow-capability-edges.yml
  title: Xflow Business Capability Map
  type: CapabilityMap
  url: capabilities/xflow-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/xflow/overlays/xflow-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xflow-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.xflowpay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.xflowpay.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xflowpay.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xflowpay.com/latest/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xflowpay.com/latest/guide
- group: operate
  title: ''
  type: Support
  url: https://www.xflowpay.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.xflowpay.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.xflowpay.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.xflowpay.com/login
- group: start
  title: ''
  type: Login
  url: https://dashboard.xflowpay.com/login
- group: start
  title: ''
  type: Portal
  url: https://dashboard.xflowpay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.xflowpay.com/website-tou
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.xflowpay.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xflowpay
- group: docs
  title: ''
  type: OpenAPI Source
  url: https://github.com/xflowpay/openapi
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/xflow-pay/workspace/xflow-developers/overview
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/xflow-pay/workspace/xflow-developers/overview
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.xflowpay.com/latest/errors
- group: design
  href: https://artifacts.apis.io/xflow/asyncapi/xflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xflow-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/xflow/llms/xflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xflow-llms.txt
- group: build
  href: https://artifacts.apis.io/xflow/packages/xflow-packages.yml
  title: ''
  type: Packages
  url: packages/xflow-packages.yml
- group: build
  href: https://artifacts.apis.io/xflow/packages/xflow-packages.yml
  title: ''
  type: SDKs
  url: packages/xflow-packages.yml
- group: agent
  href: https://artifacts.apis.io/xflow/mcp/xflow-mcp.yml
  title: Xflow MCP candidate manifest
  type: X-MCPServerCandidate
  url: mcp/xflow-mcp.yml
- group: design
  href: https://artifacts.apis.io/xflow/conformance/xflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xflow-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.xflowpay.com/blog/xflow-achieves-soc-2-and-iso-compliance-certification
- group: design
  href: https://artifacts.apis.io/xflow/errors/xflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xflow/lifecycle/xflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xflow-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/xflow/authentication/xflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xflow/security/xflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xflow-domain-security.yml
- group: start
  href: https://artifacts.apis.io/xflow/sandbox/xflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xflow-sandbox.yml
- group: design
  href: https://artifacts.apis.io/xflow/conventions/xflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/xflow/data-model/xflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xflow-data-model.yml
- group: agent
  href: https://artifacts.apis.io/xflow/agentic-access/xflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xflow-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/xflow/skills/_index.yml
  title: Xflow Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/xflow/terms/xflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xflow/privacy/xflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xflow/compliance/xflow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/xflow-compliance.yml
- group: other
  href: https://artifacts.apis.io/xflow/eligibility/xflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xflow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/xflow/data-license/xflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xflow-data-license.yml
created: '2026-07-17'
description: Xflow is a cross-border payments platform for Indian businesses, freelancers, and exporters, enabling them to receive international payments through local collection accounts (ACH in the US, SEPA in the EU) with one-day INR settlement, transparent FX at mid-market rates, and automated FIRA and compliance reporting. The Xflow REST API exposes accounts, receivables, payment links, deposits, payouts, transfers, balances, exchange rates, and webhook endpoints so platforms and payment aggregators can embed compliant India-bound money movement.
finops:
- has_sources: true
  method: derived
  name: Xflow Finops
  primary_unit: invoice
  service_category: ''
  slug: xflow-finops
  template: false
image: https://www.xflowpay.com/ogImage.png
layout: provider
modified: '2026-07-21'
name: Xflow
nav: Providers
network: true
overview: 'Xflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, Addresses API, Balance API, and 15 more. Tagged areas include Payments, Cross-Border Payments, Fintech, India, and Foreign Exchange.


  The Xflow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Xflow''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Xflow Plans Pricing
  plan_count: 3
  slug: xflow-plans-pricing
- name: Xflow Price Estimates
  plan_count: 0
  slug: xflow-price-estimates
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Xflow API Rules
  rule_count: 70
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 5
  slug: xflow-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 19.5
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.85
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 61.4
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xflow/xflow-2026-08-17T083009.png
security:
- kind: authentication
  name: Xflow Authentication
  slug: xflow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Xflow Domain Security
  slug: xflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Collect a cross-border payment with a Xflow receivable
  slug: xflow-collect-cross-border-payment
  url: https://artifacts.apis.io/xflow/skills/xflow-collect-cross-border-payment.md
- name: Invoice a buyer with a Xflow payment link
  slug: xflow-payment-link
  url: https://artifacts.apis.io/xflow/skills/xflow-payment-link.md
- name: Monitor Xflow money movement with webhooks
  slug: xflow-webhook-monitoring
  url: https://artifacts.apis.io/xflow/skills/xflow-webhook-monitoring.md
slug: xflow
tags:
- Payments
- Cross-Border Payments
- Fintech
- India
- Foreign Exchange
- Invoicing
- Payouts
website: https://www.xflowpay.com
---
