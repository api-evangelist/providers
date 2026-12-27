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
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Defacto Agentic Access
  operation_count: 77
  slug: defacto-agentic-access
  summary_line: 77 operations · 41 acting
api_count: 1
apis:
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Accounting API from Defacto — 1 operation(s) for accounting.
  name: Defacto Accounting API
  phrasing_intents:
  - id: get_events
    intent: Search business events
    question: What happened to a business account between two dates?
  phrasing_ops: 1
  slug: defacto-accounting-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Billing API from Defacto — 4 operation(s) for billing.
  name: Defacto Billing API
  phrasing_intents:
  - id: get_bills
    intent: List my fees invoices
    question: Which fees invoices have I issued to my borrowers?
  - id: get_referrer-referrer-id
    intent: Get a referrer's details
    question: What details are stored for a referrer?
  - id: post_bill-bill-id-sent
    intent: Mark a bill as sent
    question: How do I tell Defacto I sent a borrower's fees bill?
  - id: post_referrer-referrer-id-upload-invoice-revenue-share-id
    intent: Upload a revenue share invoice for a referrer
    question: How do I upload a revenue share invoice for a referrer?
  phrasing_ops: 4
  slug: defacto-billing-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Business and accounts API from Defacto — 1 operation(s) for business and accounts.
  name: Defacto Business and accounts API
  phrasing_intents:
  - id: get_business-business-id-segment
    intent: Get a business's segment
    question: Which segment is a business in, like B2B or B2C?
  phrasing_ops: 1
  slug: defacto-business-and-accounts-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Counterparty API from Defacto — 2 operation(s) for counterparty.
  name: Defacto Counterparty API
  phrasing_intents:
  - id: get_counterparties
    intent: List counterparties
    question: Which companies have I traded with?
  - id: post_counterparties
    intent: Create a counterparty
    question: How do I add a new company to my counterparties?
  - id: get_counterparty-counterparty-id
    intent: Get a counterparty
    question: What details are stored for one counterparty?
  phrasing_ops: 3
  slug: defacto-counterparty-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Credit card API from Defacto — 6 operation(s) for credit card.
  name: Defacto Credit card API
  phrasing_intents:
  - id: get_cards-card-id-entries-export
    intent: Export a card's transactions as CSV
    question: How do I download a card's transactions as a Pennylane-compatible CSV?
  - id: get_cards-card-id-entries
    intent: List a card's transactions
    question: What transactions have been made on a specific card?
  - id: get_cards-card-id
    intent: Retrieve a credit card
    question: How do I look up a single credit card by its ID?
  - id: get_cards
    intent: List a borrower's credit cards
    question: Which credit cards does the authenticated borrower have?
  - id: patch_cards-card-id-status
    intent: Activate, deactivate or cancel a card
    question: How do I cancel a card that was lost?
  - id: post_cards-card-id-ephemeral-key
    intent: Create a key to reveal a card's PAN and CVV
    question: How do I get a temporary key to show a card's PAN and CVV in the card display SDK?
  phrasing_ops: 6
  slug: defacto-credit-card-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Eligibility and credit limit API from Defacto — 6 operation(s) for eligibility and credit limit.
  name: Defacto Eligibility and credit limit API
  phrasing_intents:
  - id: get_credit-line-credit-line-id
    intent: Get a deprecated credit line by id
    question: Is there still a way to fetch a credit line by its id?
  - id: get_credit-line
    intent: Get the credit line for my account
    question: Which credit line is associated with my account?
  - id: get_credit-lines
    intent: List credit lines for my company
    question: Which credit lines have been opened for my company?
  - id: get_eligibility-reasons
    intent: List reasons a borrower is not eligible
    question: What are the reasons a borrower might not qualify for a loan?
  - id: post_eligibility-beneficiary
    intent: Check if a supplier can receive loan money
    question: Can a supplier's bank account receive money from a loan?
  - id: post_eligibility-borrower
    intent: Check a borrower's pre-eligibility
    question: Is this business a potential loan borrower?
  phrasing_ops: 6
  slug: defacto-eligibility-and-credit-limit-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Financial product API from Defacto — 1 operation(s) for financial product.
  name: Defacto Financial product API
  phrasing_intents:
  - id: get_borrower-borrower-id-financial-products
    intent: List financial products available to a borrower
    question: Which financing products can a borrower apply for?
  phrasing_ops: 1
  slug: defacto-financial-product-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Invoice API from Defacto — 4 operation(s) for invoice.
  name: Defacto Invoice API
  phrasing_intents:
  - id: delete_invoice-invoice-id
    intent: Delete an invoice
    question: Can I delete an invoice I no longer need?
  - id: get_invoice-invoice-id
    intent: Get an invoice
    question: How do I look up one invoice by id?
  - id: patch_invoice-invoice-id
    intent: Edit an invoice
    question: How do I correct a draft invoice before submitting it?
  - id: get_invoices
    intent: List invoices
    question: Which invoices have I created?
  - id: post_invoices
    intent: Create an invoice from a PDF
    question: How do I create an invoice from the PDF of a bill?
  - id: post_invoice-invoice-id-submit
    intent: Submit an invoice for validation
    question: How do I submit an invoice for Defacto to validate?
  - id: post_invoices-upload
    intent: Upload an invoice PDF and extract its data
    question: Can I upload an invoice PDF and have the data extracted automatically?
  phrasing_ops: 7
  slug: defacto-invoice-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Loan API from Defacto — 7 operation(s) for loan.
  name: Defacto Loan API
  phrasing_intents:
  - id: get_loan-loan-id-events
    intent: List a loan's activity events
    question: What activity has happened on a loan so far?
  - id: get_loan-loan-id
    intent: Retrieve a loan
    question: What are the full details of a loan, including its status and repayment schedule?
  - id: patch_loan-loan-id
    intent: Update a loan
    question: Can I change the lender or disbursement date of a loan?
  - id: get_loans
    intent: List loans
    question: Which loans are scheduled to be repaid within the next 30 days?
  - id: post_loans
    intent: Request a new loan
    question: How do I request a new loan for a customer?
  - id: post_loan-documents-document-type
    intent: Generate a link to loan documents
    question: Can I get a link to an archive of a customer's loan documents?
  - id: post_loan-loan-id-cancel
    intent: Cancel a loan proposal
    question: Can I cancel a loan proposal that is still in TO_VALIDATE?
  - id: post_loan-loan-id-validate
    intent: Accept a loan proposal
    question: How do I accept a loan proposal that is waiting for validation?
  phrasing_ops: 9
  slug: defacto-loan-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Onboarding API from Defacto — 9 operation(s) for onboarding.
  name: Defacto Onboarding API
  phrasing_intents:
  - id: get_borrower-borrower-id-repayment-methods
    intent: List a borrower's repayment methods
    question: Which bank accounts can a borrower repay loans from?
  - id: post_borrower-borrower-id-repayment-methods
    intent: Set a borrower's repayment method
    question: How do I add a direct debit account for a borrower?
  - id: get_borrower-borrower-id
    intent: Get a borrower's profile
    question: What is the status and business info of a borrower?
  - id: get_borrowers
    intent: List borrowers on my account
    question: Which companies are enrolled on Defacto for my account?
  - id: post_borrowers
    intent: Enroll a new borrower
    question: How do I enroll a new company as a borrower?
  - id: get_business-public-data
    intent: Search a business by name or identifier
    question: How do I find the right business identifier for onboarding?
  - id: get_onboarding-onboarding-id
    intent: Check a borrower's onboarding progress
    question: Has a borrower shared their financial data yet?
  - id: post_borrower-borrower-id-deactivate
    intent: Deactivate a borrower
    question: How do I deactivate a borrower?
  phrasing_ops: 11
  slug: defacto-onboarding-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Payment API from Defacto — 3 operation(s) for payment.
  name: Defacto Payment API
  phrasing_intents:
  - id: get_installments
    intent: List a borrower's installment payments
    question: Which installments has a borrower paid on a loan?
  - id: get_payments
    intent: List payments related to loans
    question: What payments have been made on a loan?
  - id: post_installment-plans-1
    intent: Create an installment plan
    question: How do I replace scheduled payments with a new installment plan?
  phrasing_ops: 3
  slug: defacto-payment-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Recollection API from Defacto — 5 operation(s) for recollection.
  name: Defacto Recollection API
  phrasing_intents:
  - id: get_installment-plan-installment-plan-id
    intent: Track an installment plan
    question: Has the borrower repaid every installment in their plan?
  - id: get_recollection-case-recollection-case-id
    intent: Get a recollection case
    question: What is the status of a debt recollection case?
  - id: put_recollection-case-recollection-case-id
    intent: Add notes to a recollection case
    question: Can I add notes to a recollection case for follow-up?
  - id: get_recollection-cases
    intent: Find recollection cases for a business
    question: Which recollection cases exist for a business?
  - id: post_recollection-cases
    intent: Open a recollection case
    question: How do I open a recollection case for a late-paying business?
  - id: post_recollection-case-recollection-case-id-installment-plans-compute
    intent: Simulate an installment plan
    question: Can I simulate installment payments before creating a plan?
  - id: post_recollection-case-recollection-case-id-installment-plans
    intent: Create an installment plan
    question: How do I create an installment plan for a recollection case?
  phrasing_ops: 7
  slug: defacto-recollection-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Repay API from Defacto — 1 operation(s) for repay.
  name: Defacto Repay API
  phrasing_intents:
  - id: post_repay-now
    intent: Pay off a loan early
    question: How do I pay off my Defacto loan before the due date?
  phrasing_ops: 1
  slug: defacto-repay-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Sharing business data API from Defacto — 5 operation(s) for sharing business data.
  name: Defacto Sharing business data API
  phrasing_intents:
  - id: post_business-data-account-transactions
    intent: Upload bank account transactions
    question: How do I send a business's bank account transactions to refine its credit line?
  - id: post_business-data-accounts
    intent: Upload bank account balances
    question: How do I share a business's bank account balances with Defacto?
  - id: post_business-data-batch-upload-batch-id-close
    intent: Close a data upload batch
    question: How do I finalize a batch of business data I uploaded?
  - id: post_business-data-batch-upload
    intent: Start a batch upload for a business
    question: How do I start a batch upload of a business's data?
  - id: post_business-data-invoices
    intent: Upload business invoices
    question: How do I upload a business's invoices to improve its credit line?
  phrasing_ops: 5
  slug: defacto-sharing-business-data-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Subscription API from Defacto — 1 operation(s) for subscription.
  name: Defacto Subscription API
  phrasing_intents:
  - id: post_subscription-subscription-id-activate
    intent: Activate a subscription
    question: How do I turn on a subscription that is on hold?
  phrasing_ops: 1
  slug: defacto-subscription-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Testing API from Defacto — 5 operation(s) for testing.
  name: Defacto Testing API
  slug: defacto-testing-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Translation API from Defacto — 2 operation(s) for translation.
  name: Defacto Translation API
  phrasing_intents:
  - id: get_business-data-request-data-type-data-type
    intent: Get a data request type's translations
    question: What does a given data request type mean in another language?
  - id: get_translation-denial-code-code
    intent: Get a denial code's translation
    question: What does a specific denial code mean in another language?
  phrasing_ops: 2
  slug: defacto-translation-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Webhook API from Defacto — 2 operation(s) for webhook.
  name: Defacto Webhook API
  phrasing_intents:
  - id: delete_webhook-webhook-id
    intent: Delete a webhook subscription
    question: How do I stop Defacto from sending webhooks to a URL?
  - id: patch_webhook-webhook-id
    intent: Update a webhook subscription
    question: Can I change the URL or events of an existing webhook?
  - id: get_webhooks
    intent: List webhook subscriptions
    question: Which webhooks have I subscribed to?
  - id: post_webhooks
    intent: Create a webhook subscription
    question: How do I get Defacto to send a webhook when a payment is paid?
  phrasing_ops: 4
  slug: defacto-webhook-api
artifact_total: 45
asyncapis:
- description: Event surface for the Defacto API. Defacto POSTs a JSON notification to the URL registered on a webhook subscription (POST /webhooks). Generated by API Evangelist from Defacto's documented webhook eve
  name: Defacto Webhooks
  slug: defacto-webhooks-asyncapi
- description: ''
  name: Defacto Webhooks
  slug: defacto-webhooks
collections:
- collection_type: open
  name: Defacto Accounting API
  slug: open-defacto-accounting-api
- collection_type: open
  name: Defacto Accounting Billing API
  slug: open-defacto-billing-api
- collection_type: open
  name: Defacto Accounting Business and accounts API
  slug: open-defacto-business-and-accounts-api
- collection_type: open
  name: Defacto Accounting Counterparty API
  slug: open-defacto-counterparty-api
- collection_type: open
  name: Defacto Accounting Credit card API
  slug: open-defacto-credit-card-api
- collection_type: open
  name: Defacto Accounting Eligibility and credit limit API
  slug: open-defacto-eligibility-and-credit-limit-api
- collection_type: open
  name: Defacto Accounting Financial product API
  slug: open-defacto-financial-product-api
- collection_type: open
  name: Defacto Accounting Invoice API
  slug: open-defacto-invoice-api
- collection_type: open
  name: Defacto Accounting Loan API
  slug: open-defacto-loan-api
- collection_type: open
  name: Defacto Accounting Onboarding API
  slug: open-defacto-onboarding-api
- collection_type: open
  name: Defacto Accounting Payment API
  slug: open-defacto-payment-api
- collection_type: open
  name: Defacto Accounting Recollection API
  slug: open-defacto-recollection-api
- collection_type: open
  name: Defacto Accounting Repay API
  slug: open-defacto-repay-api
- collection_type: open
  name: Defacto Accounting Sharing business data API
  slug: open-defacto-sharing-business-data-api
- collection_type: open
  name: Defacto Accounting Subscription API
  slug: open-defacto-subscription-api
- collection_type: open
  name: Defacto Accounting Testing API
  slug: open-defacto-testing-api
- collection_type: open
  name: Defacto Accounting Translation API
  slug: open-defacto-translation-api
- collection_type: open
  name: Defacto Accounting Webhook API
  slug: open-defacto-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/defacto/capabilities/defacto-capability-edges.yml
  title: Defacto Business Capability Map
  type: CapabilityMap
  url: capabilities/defacto-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getdefacto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getdefacto.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.getdefacto.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.getdefacto.com/reference/make-your-first-loan
- group: operate
  title: ''
  type: Support
  url: https://help.getdefacto.com/fr/
- group: company
  title: ''
  type: Blog
  url: https://www.getdefacto.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.getdefacto.com/onboarding/select-country
- group: start
  title: ''
  type: Login
  url: https://app.getdefacto.com/authentication
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getdefacto.com/legal-mentions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getdefacto.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getdefacto.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/d3facto
- group: auth
  title: ''
  type: Compliance
  url: https://www.getdefacto.com/security
- group: agent
  href: https://artifacts.apis.io/defacto/llms/defacto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defacto-llms.txt
- group: auth
  href: https://artifacts.apis.io/defacto/authentication/defacto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/defacto-authentication.yml
- group: design
  href: https://artifacts.apis.io/defacto/conventions/defacto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/defacto-conventions.yml
- group: design
  href: https://artifacts.apis.io/defacto/conventions/defacto-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/defacto-conventions.yml
- group: design
  href: https://artifacts.apis.io/defacto/errors/defacto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/defacto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/defacto/lifecycle/defacto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/defacto-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/defacto/sandbox/defacto-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/defacto-sandbox.yml
- group: design
  href: https://artifacts.apis.io/defacto/conformance/defacto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/defacto-conformance.yml
- group: design
  href: https://artifacts.apis.io/defacto/data-model/defacto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/defacto-data-model.yml
- group: agent
  href: https://artifacts.apis.io/defacto/mcp/defacto-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/defacto-mcp.yml
- group: other
  href: https://artifacts.apis.io/defacto/overlays/defacto-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/defacto-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/defacto/asyncapi/defacto-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/defacto-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/defacto/asyncapi/defacto-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/defacto-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/defacto/skills/defacto-finance-an-invoice.md
  title: ''
  type: AgentSkill
  url: skills/defacto-finance-an-invoice.md
- group: agent
  href: https://artifacts.apis.io/defacto/skills/defacto-subscribe-to-webhooks.md
  title: ''
  type: AgentSkill
  url: skills/defacto-subscribe-to-webhooks.md
- group: agent
  href: https://artifacts.apis.io/defacto/agentic-access/defacto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/defacto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/defacto/security/defacto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/defacto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/defacto/security/defacto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defacto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getdefacto.com
- group: other
  href: https://artifacts.apis.io/defacto/compliance/defacto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/defacto-compliance.yml
created: '2026-07-17'
description: Defacto is an ACPR-authorized French fintech providing instant, embedded financing for small and medium-sized businesses across Europe. Through a single REST API, partners (marketplaces, neobanks, B2B SaaS, e-invoicing platforms) can onboard borrowers, test eligibility and credit limits, share business and bank-transaction data, create invoices, request and manage loans, handle repayments and recollection, issue credit cards, bill fees, and subscribe to webhooks. Defacto has powered over EUR 1B in financing for 12K+ SMBs through 15+ partners, with products spanning receivables, payables, pay-later, cash-in-now, and wallet financing. This profile was enriched by the API Evangelist pipeline from Defacto's public developer portal (developers.getdefacto.com).
image: https://cdn.prod.website-files.com/65186d27d0dcf0d8e7a48388/667d3748056d46d4dca39dfc_defacto-opengraph-en.jpg
layout: provider
modified: '2026-07-18'
name: Defacto
nav: Providers
network: true
overview: 'Defacto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounting API, Billing API, Business and accounts API, and 15 more. Tagged areas include Company, Fintech, Embedded Finance, Lending, and Working Capital.


  The Defacto catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Defacto''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 27 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Defacto API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 10
  slug: defacto-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.73
      facet: regulatory
      mean: 19.5
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.12
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 39.4
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/defacto/defacto-2026-07-25T211617.png
security:
- kind: authentication
  name: Defacto Authentication
  slug: defacto-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Defacto Domain Security
  slug: defacto-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Defacto Trust Center
  slug: defacto-trust-center
  summary_line: ISO 27001:2022, GDPR, PSD2, ACPR authorization
skill_count: 2
skills:
- name: Finance an invoice with Defacto
  slug: defacto-finance-an-invoice
  url: https://artifacts.apis.io/defacto/skills/defacto-finance-an-invoice.md
- name: Subscribe to Defacto webhooks
  slug: defacto-subscribe-to-webhooks
  url: https://artifacts.apis.io/defacto/skills/defacto-subscribe-to-webhooks.md
slug: defacto
tags:
- Company
- Fintech
- Embedded Finance
- Lending
- Working Capital
- Invoice Financing
- Credit
- B2B Payments
- Small Business
- France
- Europe
website: https://www.getdefacto.com
---
