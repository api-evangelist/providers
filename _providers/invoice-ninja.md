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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Invoice Ninja Agentic Access
  operation_count: 44
  slug: invoice-ninja-agentic-access
  summary_line: 44 operations · 23 acting
api_count: 1
apis:
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Activities API from Invoice Ninja — 3 operation(s) for activities.
  name: Invoice Ninja Activities API
  phrasing_intents:
  - id: listActivities
    intent: List user activity
    question: What has my team done in Invoice Ninja recently?
  - id: downloadActivityEntity
    intent: Download an activity's PDF
    question: Can I download the PDF of an activity?
  - id: getEntityActivity
    intent: List activities for an entity
    question: Can I see the activity for a specific client or invoice?
  phrasing_ops: 3
  slug: invoice-ninja-activities-api
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Authentication API from Invoice Ninja — 2 operation(s) for authentication.
  name: Invoice Ninja Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to Invoice Ninja
    question: How do I get an API token to access my Invoice Ninja account?
  - id: refresh
    intent: Refresh my API data
    question: How do I fetch updated data from Invoice Ninja after a timestamp?
  phrasing_ops: 2
  slug: invoice-ninja-authentication-api
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Bank Integrations API from Invoice Ninja — 3 operation(s) for bank integrations.
  name: Invoice Ninja Bank Integrations API
  phrasing_intents:
  - id: listBankIntegrations
    intent: List bank integrations
    question: Which bank accounts are connected to my bank integrations?
  - id: createBankIntegration
    intent: Connect a bank account
    question: How do I connect my bank account so it syncs with my invoices?
  - id: getBankIntegration
    intent: Get a bank integration
    question: What account number and balance does a bank integration hold?
  - id: updateBankIntegration
    intent: Update a bank integration
    question: Can I change the nickname on an existing bank integration?
  - id: deleteBankIntegration
    intent: Disconnect a bank integration
    question: How do I disconnect a bank account from my integrations?
  - id: refreshBankAccounts
    intent: Refresh bank account balances
    question: How do I pull the latest balances from my connected bank accounts?
  phrasing_ops: 6
  slug: invoice-ninja-bank-integrations-api
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Bank Transaction Rules API from Invoice Ninja — 2 operation(s) for bank transaction rules.
  name: Invoice Ninja Bank Transaction Rules API
  phrasing_intents:
  - id: listBankTransactionRules
    intent: List bank transaction rules
    question: Which bank transaction rules are set up for auto-categorizing payments?
  - id: createBankTransactionRule
    intent: Create a bank transaction rule
    question: How do I auto-categorize incoming bank transactions from a specific vendor?
  - id: getBankTransactionRule
    intent: Get a bank transaction rule
    question: What rules does a specific bank transaction rule contain?
  - id: updateBankTransactionRule
    intent: Update a bank transaction rule
    question: Can I change the category a bank transaction rule applies to?
  - id: deleteBankTransactionRule
    intent: Delete a bank transaction rule
    question: How do I remove a bank transaction rule I no longer use?
  phrasing_ops: 5
  slug: invoice-ninja-bank-transaction-rules-api
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Bank Transactions API from Invoice Ninja — 3 operation(s) for bank transactions.
  name: Invoice Ninja Bank Transactions API
  phrasing_intents:
  - id: listBankTransactions
    intent: List bank transactions
    question: What bank transactions have been imported into Invoice Ninja?
  - id: createBankTransaction
    intent: Record a bank transaction
    question: How do I import a bank transaction from my bank integration?
  - id: getBankTransaction
    intent: Get a bank transaction
    question: Can I look up one bank transaction by ID?
  - id: updateBankTransaction
    intent: Update a bank transaction
    question: Can I correct the amount or date of a bank transaction?
  - id: deleteBankTransaction
    intent: Delete a bank transaction
    question: Can I remove a bank transaction I imported by mistake?
  - id: matchBankTransactions
    intent: Match bank transactions to invoices or payments
    question: How do I match imported bank transactions to the invoices or payments they paid?
  phrasing_ops: 6
  slug: invoice-ninja-bank-transactions-api
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Charts API from Invoice Ninja — 4 operation(s) for charts.
  name: Invoice Ninja Charts API
  phrasing_intents:
  - id: getChartTotals
    intent: Get chart totals
    question: How do I get the totals chart for my invoices?
  - id: getChartTotalsV2
    intent: Get chart totals (v2)
    question: Is there a v2 totals chart endpoint?
  - id: getChartSummaryV2
    intent: Get chart summary (v2)
    question: How do I get a chart summary of my invoices?
  - id: getChartCalculatedFields
    intent: Get chart calculated fields
    question: Which calculated fields can I get for charts?
  phrasing_ops: 4
  slug: invoice-ninja-charts-api
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Client Gateway Tokens API from Invoice Ninja — 2 operation(s) for client gateway tokens.
  name: Invoice Ninja Client Gateway Tokens API
  phrasing_intents:
  - id: listClientGatewayTokens
    intent: List a client's saved payment tokens
    question: Which saved payment tokens does a client have on file?
  - id: createClientGatewayToken
    intent: Save a payment token for a client
    question: How do I save a customer's card token so I can charge them later?
  - id: getClientGatewayToken
    intent: Get one client gateway token
    question: What is stored on a specific saved payment token?
  - id: updateClientGatewayToken
    intent: Update a client gateway token
    question: Can I change the default status of a saved payment token?
  - id: deleteClientGatewayToken
    intent: Delete a client gateway token
    question: How do I remove a saved payment token from a client?
  phrasing_ops: 5
  slug: invoice-ninja-client-gateway-tokens-api
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Companies API from Invoice Ninja — 4 operation(s) for companies.
  name: Invoice Ninja Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies are set up in my account?
  - id: createCompany
    intent: Create a company
    question: How do I add a new company to my account?
  - id: getCompany
    intent: Get a company
    question: What are the details of one company?
  - id: updateCompany
    intent: Update a company
    question: How do I change a company's name or industry?
  - id: deleteCompany
    intent: Delete a company
    question: How do I remove a company from my account?
  - id: uploadCompanyDocuments
    intent: Upload documents to a company
    question: How do I upload documents to a company?
  - id: getCurrentCompany
    intent: Get the current company
    question: Which company is my current company?
  phrasing_ops: 7
  slug: invoice-ninja-companies-api
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Company Gateways API from Invoice Ninja — 2 operation(s) for company gateways.
  name: Invoice Ninja Company Gateways API
  phrasing_intents:
  - id: listCompanyGateways
    intent: List the company's payment gateways
    question: Which payment gateways are connected to my company?
  - id: createCompanyGateway
    intent: Connect a payment gateway
    question: How do I add a new payment gateway to my company?
  - id: getCompanyGateway
    intent: Get a company gateway
    question: What are the settings of one company gateway?
  - id: updateCompanyGateway
    intent: Update a company gateway
    question: How do I change the settings of an existing payment gateway?
  phrasing_ops: 4
  slug: invoice-ninja-company-gateways-api
- baseURL: https://invoicing.co
  baseurl_source: declared
  description: The Settings API from Invoice Ninja — 1 operation(s) for settings.
  name: Invoice Ninja Settings API
  phrasing_intents:
  - id: listPasskeys
    intent: List passkeys registered for the account
    question: Which passkeys are registered for my account?
  - id: createPasskey
    intent: Register a passkey for the account
    question: How do I register a passkey for my account?
  phrasing_ops: 2
  slug: invoice-ninja-settings-api
artifact_total: 25
collections:
- collection_type: open
  name: Invoice Ninja v5 Activities API
  slug: open-invoice-ninja-activities-api
- collection_type: open
  name: Invoice Ninja v5 Activities Authentication API
  slug: open-invoice-ninja-authentication-api
- collection_type: open
  name: Invoice Ninja v5 Activities Bank Integrations API
  slug: open-invoice-ninja-bank-integrations-api
- collection_type: open
  name: Invoice Ninja v5 Activities Bank Transaction Rules API
  slug: open-invoice-ninja-bank-transaction-rules-api
- collection_type: open
  name: Invoice Ninja v5 Activities Bank Transactions API
  slug: open-invoice-ninja-bank-transactions-api
- collection_type: open
  name: Invoice Ninja v5 Activities Charts API
  slug: open-invoice-ninja-charts-api
- collection_type: open
  name: Invoice Ninja v5 Activities Client Gateway Tokens API
  slug: open-invoice-ninja-client-gateway-tokens-api
- collection_type: open
  name: Invoice Ninja v5 Activities Companies API
  slug: open-invoice-ninja-companies-api
- collection_type: open
  name: Invoice Ninja v5 Activities Company Gateways API
  slug: open-invoice-ninja-company-gateways-api
- collection_type: open
  name: Invoice Ninja v5 Activities Settings API
  slug: open-invoice-ninja-settings-api
- collection_type: open
  name: Invoice Ninja v5 API
  slug: open-invoice-ninja
common:
- group: other
  href: https://artifacts.apis.io/invoice-ninja/capabilities/invoice-ninja-capability-edges.yml
  title: Invoice Ninja Business Capability Map
  type: CapabilityMap
  url: capabilities/invoice-ninja-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/invoice-ninja/agentic-access/invoice-ninja-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invoice-ninja-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/invoice-ninja/security/invoice-ninja-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoice-ninja-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/invoice-ninja/authentication/invoice-ninja-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invoice-ninja-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.invoiceninja.com/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/invoice-ninja
- group: company
  title: ''
  type: Website
  url: https://www.invoiceninja.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.invoicing.co
- group: commercial
  title: ''
  type: Pricing
  url: https://www.invoiceninja.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://app.invoicing.co/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invoiceninja
- group: build
  title: ''
  type: Source Code
  url: https://github.com/invoiceninja/invoiceninja
created: '2026-05-11'
description: Invoice Ninja is an open-source invoicing, billing, payments, and expense tracking platform for freelancers and small businesses, available both as a self-hosted application and a managed SaaS at invoicing.co. The Invoice Ninja v5 REST API exposes full CRUD access to clients, invoices, quotes, payments, products, recurring invoices, expenses, projects, and tasks, authenticated with an API token (plus an optional secret) passed via HTTP headers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/invoice-ninja.png
layout: provider
modified: '2026-05-11'
name: Invoice Ninja
nav: Providers
network: true
overview: 'Invoice Ninja publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Activities API, Authentication API, Bank Integrations API, and 7 more. Tagged areas include Invoicing, Billing, Payments, Accounting, and Open Source.


  The Invoice Ninja catalog on APIs.io includes 1 Spectral governance ruleset.


  Invoice Ninja''s developer surface includes authentication, engineering blog, documentation, pricing, signup flow, and 7 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Invoice Ninja API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: invoice-ninja-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/invoice-ninja/invoice-ninja-2026-06-20T183523.png
security:
- kind: authentication
  name: Invoice Ninja Authentication
  slug: invoice-ninja-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Invoice Ninja Domain Security
  slug: invoice-ninja-domain-security
  summary_line: TLSv1.3 · DMARC
slug: invoice-ninja
tags:
- Invoicing
- Billing
- Payments
- Accounting
- Open Source
- Freelancers
- Small Business
website: https://www.invoiceninja.com
---
