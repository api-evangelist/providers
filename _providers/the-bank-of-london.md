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
    agentic_access: false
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
    pagination_ratio: paginated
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
  score: 43.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The dedicated PSD2 Third Party Provider (TPP) interface for The Bank of London, implementing the UK Open Banking Read/Write API v3.1 (AIS, PIS, PIIS, plus dynamic client registration and OpenID Connec
  name: Bank of London PSD2 / Open Banking UK API
  slug: bank-of-london-psd2-open-banking-uk-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Accounts API from The Bank of London — 3 operation(s) for accounts.
  name: The Bank of London Accounts API
  phrasing_intents:
  - id: CreateAccount
    intent: Open a new bank account
    question: How do I open a new bank account for a customer?
  - id: GetAccounts
    intent: List the consumer's bank accounts
    question: Which bank accounts belong to my application?
  - id: GetAccount
    intent: Get a bank account's details
    question: What are the details of a specific bank account?
  - id: UpdateAccount
    intent: Rename or reprice a bank account
    question: Can I change the nickname on an existing account?
  - id: CloseAccount
    intent: Close a bank account
    question: How do I close a customer's bank account?
  phrasing_ops: 5
  slug: the-bank-of-london-accounts-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Confirmation of Payee API from The Bank of London — 1 operation(s) for confirmation of payee.
  name: The Bank of London Confirmation of Payee API
  phrasing_intents:
  - id: ConfirmPayee
    intent: Check a payee name against an account
    question: Is the name on a payee's account a match for the one I'm sending money to?
  phrasing_ops: 1
  slug: the-bank-of-london-confirmation-of-payee-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Customer Management API from The Bank of London — 4 operation(s) for customer management.
  name: The Bank of London Customer Management API
  phrasing_intents:
  - id: CreateIndividual
    intent: Create an individual customer
    question: How do I set up a new individual customer through the API?
  - id: GetIndividuals
    intent: List individual customers
    question: Which individual customers have we set up through the API?
  - id: GetIndividual
    intent: Get an individual customer
    question: What are the details of a specific individual customer?
  - id: PatchIndividual
    intent: Update an individual customer
    question: How do I change an individual customer's address after they moved?
  - id: CreateOrganisationV3
    intent: Create an organisation
    question: How do I set up a new organisation through the API?
  - id: GetOrganisationsV3
    intent: List organisations
    question: Which organisations have we set up through the API?
  - id: GetOrganisationV3
    intent: Get an organisation
    question: What are the details of a specific organisation?
  - id: PatchOrganisationV3
    intent: Update an organisation
    question: How do I change an organisation's address?
  phrasing_ops: 8
  slug: the-bank-of-london-customer-management-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Mandates (Direct Debits) API from The Bank of London — 3 operation(s) for mandates (direct debits).
  name: The Bank of London Mandates (Direct Debits) API
  phrasing_intents:
  - id: GetMandates
    intent: List a customer's direct debit mandates
    question: Which direct debit mandates does a customer have set up?
  - id: GetMandate
    intent: Get a direct debit mandate
    question: How do I look up one direct debit mandate by its ID?
  - id: CancelMandate
    intent: Cancel a direct debit mandate
    question: How do I cancel a direct debit mandate?
  phrasing_ops: 3
  slug: the-bank-of-london-mandates-direct-debits-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Payments V2 API from The Bank of London — 9 operation(s) for payments v2.
  name: The Bank of London Payments V2 API
  phrasing_intents:
  - id: CreateAnFXQuoteV2
    intent: Request a guaranteed FX rate for a time period
    question: Can I lock in a foreign exchange rate for a transaction over the next few days?
  - id: GetAnFXQuoteV2
    intent: Get a foreign exchange quote
    question: What exchange rate and amounts does a saved FX quote include?
  - id: CreateAnInternalPayment
    intent: Pay another account of mine
    question: Can my app move money between two of my own accounts?
  - id: CreateAFasterPayment
    intent: Pay someone in another bank using Faster Payments
    question: How do I send money to a recipient at another bank?
  - id: CreateABacsPayment
    intent: Pay someone by Bacs
    question: How do I pay a vendor by Bacs?
  - id: CreateACHAPSPayment
    intent: Pay someone by CHAPS
    question: How do I move money for same-day clearance?
  - id: CreateAgencyPayment
    intent: Pay on behalf of a customer as an agent
    question: Can my agency pay money for a customer without taking it from my account?
  - id: CreatePaymentV2
    intent: Create a cross-border payment
    question: Can I send money to another country through the API?
  phrasing_ops: 10
  slug: the-bank-of-london-payments-v2-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Standing Orders API from The Bank of London — 5 operation(s) for standing orders.
  name: The Bank of London Standing Orders API
  phrasing_intents:
  - id: CreateAFasterPaymentStandingOrder
    intent: Set up a Faster Payment standing order
    question: How do I set up a standing order that pays out over Faster Payments?
  - id: CreateAnInternalStandingOrder
    intent: Set up an internal standing order
    question: How do I move money between my own accounts on a schedule?
  - id: GetStandingOrders
    intent: List my standing orders
    question: Which standing orders do I have set up?
  - id: GetStandingOrder
    intent: Get one standing order
    question: What are the details of a specific standing order?
  - id: UpdateStandingOrder
    intent: Change a standing order's amount
    question: Can I change how much a standing order pays?
  - id: CancelStandingOrder
    intent: Cancel a standing order
    question: How do I stop a standing order from going out?
  phrasing_ops: 6
  slug: the-bank-of-london-standing-orders-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Statements API from The Bank of London — 2 operation(s) for statements.
  name: The Bank of London Statements API
  phrasing_intents:
  - id: GetStatements
    intent: List account statements
    question: Which statements have been issued on my account?
  - id: DownloadStatements
    intent: Download a statement as PDF
    question: How do I download a statement as a PDF?
  phrasing_ops: 2
  slug: the-bank-of-london-statements-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Transactions API from The Bank of London — 4 operation(s) for transactions.
  name: The Bank of London Transactions API
  phrasing_intents:
  - id: GetTransactionsV3
    intent: List an account's transactions
    question: How do I pull all transactions from a Bank of London account?
  - id: GetTransactionV3
    intent: Get a single transaction
    question: How do I look up one transaction by its ID?
  - id: GetTransactionExportV3
    intent: Get a transaction export record
    question: How do I check the status of a transaction export I requested?
  - id: GetTransactionExportsByAccountIdV3
    intent: List transaction exports for an account
    question: Which transaction exports have been requested for an account?
  - id: InitiateTransactionExportV3
    intent: Export an account's transactions
    question: How do I export all my transactions for an accounting package?
  phrasing_ops: 5
  slug: the-bank-of-london-transactions-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Virtual Account Management API from The Bank of London — 7 operation(s) for virtual account management.
  name: The Bank of London Virtual Account Management API
  phrasing_intents:
  - id: GetVirtualAccounts
    intent: List virtual bank accounts
    question: Which virtual bank accounts have been created for my organisation?
  - id: CreateVirtualAccount
    intent: Create a virtual bank account
    question: How do I create a virtual bank account for a customer?
  - id: GetAVirtualAccount
    intent: Get a virtual bank account
    question: What are the details of one virtual bank account?
  - id: UpdateAVirtualAccount
    intent: Rename or move a virtual bank account
    question: How do I rename a virtual bank account?
  - id: CloseVirtualAccount
    intent: Close a virtual bank account
    question: How do I close a virtual bank account?
  - id: GetVirtualAccountTransactionsV3
    intent: List transactions for a virtual account
    question: What transactions have been made to a virtual bank account?
  - id: GetVirtualAggregatorNodes
    intent: List virtual aggregator nodes
    question: Which virtual aggregator nodes exist under a header account?
  - id: CreateVirtualAggregatorNode
    intent: Create a virtual aggregator node
    question: How do I group virtual accounts under a virtual aggregator node?
  phrasing_ops: 12
  slug: the-bank-of-london-virtual-account-management-api
- baseURL: https://api.bankoflondon.com/
  baseurl_source: declared
  description: The Webhook Management API from The Bank of London — 4 operation(s) for webhook management.
  name: The Bank of London Webhook Management API
  phrasing_intents:
  - id: CreateWebhook
    intent: Create a webhook endpoint
    question: How do I start receiving payment notifications by email or HTTP?
  - id: GetWebhooks
    intent: List my webhook endpoints
    question: Which webhook endpoints have I configured for payment notifications?
  - id: PatchWebhook
    intent: Update a webhook endpoint
    question: Can I change the URL or events of an existing webhook?
  - id: DeleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving notifications?
  - id: CreateTestEvent
    intent: Send a test event to a webhook
    question: Can I test that my webhook URL actually receives events?
  - id: RegenerateWebhookKey
    intent: Regenerate a webhook's signing key
    question: How do I rotate the signing key on a webhook?
  phrasing_ops: 6
  slug: the-bank-of-london-webhook-management-api
artifact_total: 23
asyncapis:
- description: ''
  name: The Bank Of London Webhooks
  slug: the-bank-of-london-webhooks
common:
- group: other
  href: https://artifacts.apis.io/the-bank-of-london/capabilities/the-bank-of-london-capability-edges.yml
  title: The Bank of London Business Capability Map
  type: CapabilityMap
  url: capabilities/the-bank-of-london-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/the-bank-of-london/overlays/the-bank-of-london-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/the-bank-of-london-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.bankoflondon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bankoflondon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bankoflondon.com/docs/guides/getting-started-guide
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bankoflondon.com/apis/the-bank-of-london-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.bankoflondon.com/docs/guides/getting-started-guide
- group: start
  title: ''
  type: SignUp
  url: https://developer.bankoflondon.com/register
- group: start
  title: ''
  type: Login
  url: https://developer.bankoflondon.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.bankoflondon.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.bankoflondon.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.bankoflondon.com/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bankoflondon.com/regulated-financial-services
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankoflondon.com/legals/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankoflondon.com/legals/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bankoflondon.com/
- group: commercial
  href: https://artifacts.apis.io/the-bank-of-london/plans/the-bank-of-london-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-bank-of-london-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-bank-of-london/rate-limits/the-bank-of-london-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-bank-of-london-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/the-bank-of-london/authentication/the-bank-of-london-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-bank-of-london-authentication.yml
- group: design
  href: https://artifacts.apis.io/the-bank-of-london/conventions/the-bank-of-london-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-bank-of-london-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-bank-of-london/conventions/the-bank-of-london-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/the-bank-of-london-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-bank-of-london/lifecycle/the-bank-of-london-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-bank-of-london-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/the-bank-of-london/lifecycle/the-bank-of-london-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/the-bank-of-london-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/the-bank-of-london/errors/the-bank-of-london-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-bank-of-london-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-bank-of-london/conformance/the-bank-of-london-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-bank-of-london-conformance.yml
- group: auth
  href: https://artifacts.apis.io/the-bank-of-london/conformance/the-bank-of-london-conformance.yml
  title: ''
  type: Compliance
  url: conformance/the-bank-of-london-conformance.yml
- group: design
  href: https://artifacts.apis.io/the-bank-of-london/data-model/the-bank-of-london-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-bank-of-london-data-model.yml
- group: start
  href: https://artifacts.apis.io/the-bank-of-london/sandbox/the-bank-of-london-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/the-bank-of-london-sandbox.yml
- group: design
  href: https://artifacts.apis.io/the-bank-of-london/asyncapi/the-bank-of-london-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/the-bank-of-london-webhooks.yml
- group: build
  href: https://artifacts.apis.io/the-bank-of-london/packages/the-bank-of-london-packages.yml
  title: ''
  type: Packages
  url: packages/the-bank-of-london-packages.yml
- group: agent
  href: https://artifacts.apis.io/the-bank-of-london/llms/the-bank-of-london-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-bank-of-london-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-bank-of-london/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/the-bank-of-london/security/the-bank-of-london-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-bank-of-london-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/the-bank-of-london/terms/the-bank-of-london-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-bank-of-london-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-bank-of-london/privacy/the-bank-of-london-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-bank-of-london-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-bank-of-london/eligibility/the-bank-of-london-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-bank-of-london-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/the-bank-of-london/data-license/the-bank-of-london-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-bank-of-london-data-license.yml
created: '2026-08-30'
description: The Bank of London (TBOL) is a UK principal clearing bank and Banking-as-a-Service provider, authorised by the Bank of England's Prudential Regulation Authority and regulated by the FCA and PRA (FRN 930379). Operating a "safer by design" model in which client deposits are never loaned, invested or leveraged, it offers clearing, payments and settlement, agency banking, embedded banking (BaaS) and commercial and corporate banking to banks, non-bank financial institutions, virtual-asset service providers, digital platforms, financial intermediaries and corporates. Its Developer Studio at developer.bankoflondon.com publishes a public OpenAPI 3.0.3 contract for the Bank of London API v2 covering accounts, customer onboarding, virtual account management, Confirmation of Payee, Faster Payments, Bacs, CHAPS, agency and cross-border payments, standing orders, direct-debit mandates, transactions, statements and webhooks, backed by a free open sandbox that requires no NDA. A separate PSD2
  / Open Banking UK v3.1 TPP interface is operated on the bank's behalf by Salt Edge Priora under provider code `tbol`.
finops:
- has_sources: true
  method: derived
  name: The Bank of London Finops
  primary_unit: payment
  service_category: ''
  slug: the-bank-of-london-finops
  template: false
image: https://cdn.prod.website-files.com/67ac63e504ea6d324d5e5a44/67ac8464295e3d604352cb63_256x256%20Webclip%20image.png
layout: provider
modified: '2026-08-30'
name: The Bank of London
nav: Providers
network: true
overview: 'The Bank of London publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Confirmation of Payee API, Customer Management API, and 8 more. Tagged areas include Company, Banking, Clearing Bank, Payments, and Banking as a Service.


  The The Bank of London catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  The Bank of London''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: The Bank of London Plans Pricing
  plan_count: 11
  slug: the-bank-of-london-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: The Bank of London Rate Limits
  slug: the-bank-of-london-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: The Bank of London API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 6
  slug: the-bank-of-london-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 20.4
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.47
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 60.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: uk-open-banking
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/the-bank-of-london/the-bank-of-london-2026-09-02T163320.png
security:
- kind: authentication
  name: The Bank of London Authentication
  slug: the-bank-of-london-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: The Bank of London Domain Security
  slug: the-bank-of-london-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: the-bank-of-london-onboard-customer-and-open-account
  slug: the-bank-of-london-onboard-customer-and-open-account
  url: https://artifacts.apis.io/the-bank-of-london/skills/the-bank-of-london-onboard-customer-and-open-account.md
- name: the-bank-of-london-receive-webhooks
  slug: the-bank-of-london-receive-webhooks
  url: https://artifacts.apis.io/the-bank-of-london/skills/the-bank-of-london-receive-webhooks.md
- name: the-bank-of-london-reconcile-transactions
  slug: the-bank-of-london-reconcile-transactions
  url: https://artifacts.apis.io/the-bank-of-london/skills/the-bank-of-london-reconcile-transactions.md
- name: the-bank-of-london-send-faster-payment
  slug: the-bank-of-london-send-faster-payment
  url: https://artifacts.apis.io/the-bank-of-london/skills/the-bank-of-london-send-faster-payment.md
- name: the-bank-of-london-virtual-account-hierarchy
  slug: the-bank-of-london-virtual-account-hierarchy
  url: https://artifacts.apis.io/the-bank-of-london/skills/the-bank-of-london-virtual-account-hierarchy.md
slug: the-bank-of-london
tags:
- Company
- Banking
- Clearing Bank
- Payments
- Banking as a Service
- Embedded Finance
- Open Banking
- PSD2
- Faster Payments
- Financial Services
- United Kingdom
- Virtual Accounts
website: https://www.bankoflondon.com/
---
