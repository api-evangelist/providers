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
  - scopes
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
    error_semantics: verified
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Payt Agentic Access
  operation_count: 54
  slug: payt-agentic-access
  summary_line: 54 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about administrations
  name: Payt Administrations API
  phrasing_intents:
  - id: getV1AdministrationsAdministrationId
    intent: Get an administration
    question: How do I look up one administration by id?
  - id: postV1Administrations
    intent: Create an administration
    question: How do I create a new administration?
  - id: getV1Administrations
    intent: List administrations
    question: Which administrations exist in my account?
  phrasing_ops: 3
  slug: payt-administrations-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about companies
  name: Payt Companies API
  phrasing_intents:
  - id: getV1Companies
    intent: List companies connected to my app
    question: Which companies have an active connection to my application?
  - id: getV1CompaniesId
    intent: Get one company by id
    question: How do I look up a single company's details by id?
  phrasing_ops: 2
  slug: payt-companies-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about contacts
  name: Payt Contacts API
  phrasing_intents:
  - id: postV1Contacts
    intent: Create or update administration contacts
    question: How do I add or update contacts for an administration?
  - id: getV1Contacts
    intent: List administration contacts
    question: Who are the debtors in my administration?
  phrasing_ops: 2
  slug: payt-contacts-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about credit_cases
  name: Payt Credit Cases API
  phrasing_intents:
  - id: getV1CreditCasesDeleted
    intent: List credit cases deleted in the last 90 days
    question: Which credit cases were deleted from an administration in the last 90 days?
  - id: getV1CreditCases
    intent: List credit cases in an administration
    question: What credit cases exist in an administration?
  - id: getV1CreditCasesId
    intent: Get one credit case
    question: How do I look up a single credit case by its id?
  phrasing_ops: 3
  slug: payt-credit-cases-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about debtors
  name: Payt Debtors API
  phrasing_intents:
  - id: postV1Debtors
    intent: Create or update debtors in an administration
    question: How do I add or update debtor records in an administration?
  - id: getV1Debtors
    intent: List debtors in an administration
    question: Which debtors are registered in a given administration?
  - id: getV1DebtorsId
    intent: Get a debtor in an administration
    question: What are the details of one debtor in an administration?
  phrasing_ops: 3
  slug: payt-debtors-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about files
  name: Payt Files API
  phrasing_intents:
  - id: postV1Files
    intent: Create files to upload
    question: How do I start uploading files for a debt administration?
  phrasing_ops: 1
  slug: payt-files-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about invoices
  name: Payt Invoices API
  phrasing_intents:
  - id: patchV1InvoicesBlock
    intent: Block specific invoices
    question: How do I stop payments on a batch of invoices?
  - id: postV1Invoices
    intent: Upsert invoices in bulk
    question: How do I import a batch of invoices into an administration?
  - id: patchV1Invoices
    intent: Update administration invoices
    question: How do I update existing invoices in an administration?
  - id: getV1Invoices
    intent: List administration invoices
    question: Which invoices are outstanding in my administration?
  - id: getV1InvoicesDeleted
    intent: List invoices deleted in the last 90 days
    question: Which invoices were deleted in my administration recently?
  - id: patchV1InvoicesResume
    intent: Resume blocked invoices
    question: How do I unblock invoices that were blocked through the API?
  - id: getV1InvoicesId
    intent: Get an administration invoice
    question: How do I fetch one invoice by its ID?
  phrasing_ops: 7
  slug: payt-invoices-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about messages
  name: Payt Messages API
  phrasing_intents:
  - id: postV1Messages
    intent: Send a message to a debtor
    question: How do I send a reminder to a debtor?
  - id: patchV1Messages
    intent: Update several messages at once
    question: Can I update many messages in one request?
  - id: getV1Messages
    intent: List administration messages
    question: What messages have been sent to a debtor in an administration?
  - id: getV1MessagesId
    intent: Get one administration message
    question: What does a single administration message contain?
  phrasing_ops: 4
  slug: payt-messages-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about notes
  name: Payt Notes API
  phrasing_intents:
  - id: getV1Notes
    intent: List administration notes
    question: What notes have been added to a debt administration?
  phrasing_ops: 1
  slug: payt-notes-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about notifications
  name: Payt Notifications API
  phrasing_intents:
  - id: getV1Notifications
    intent: List administration notifications
    question: What notifications have been sent to an administration?
  - id: getV1NotificationsId
    intent: Get an administration notification
    question: Can I fetch one administration notification by id?
  phrasing_ops: 2
  slug: payt-notifications-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about order_lines
  name: Payt Order Lines API
  phrasing_intents:
  - id: getV1OrderLines
    intent: List administration order lines
    question: Which order lines belong to a given administration?
  phrasing_ops: 1
  slug: payt-order-lines-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about orders
  name: Payt Orders API
  phrasing_intents:
  - id: postV1Orders
    intent: Create an order from a file
    question: How do I create an order from a file of order details?
  phrasing_ops: 1
  slug: payt-orders-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about payment_conditions
  name: Payt Payment Conditions API
  phrasing_intents:
  - id: postV1PaymentConditions
    intent: Create payment conditions for an administration
    question: How do I set up payment conditions for a debtor administration?
  phrasing_ops: 1
  slug: payt-payment-conditions-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about payment_plans
  name: Payt Payment Plans API
  phrasing_intents:
  - id: patchV1PaymentPlansIdApprove
    intent: Approve a proposed payment plan
    question: How do I approve a proposed debt management payment plan?
  - id: patchV1PaymentPlansIdDeactivate
    intent: Deactivate an active payment plan
    question: How do I stop an active payment plan from collecting?
  - id: patchV1PaymentPlansIdReject
    intent: Reject a proposed payment plan
    question: How do I turn down a payment plan a debtor proposed?
  - id: getV1PaymentPlansId
    intent: Get a payment plan
    question: What terms and status does a specific payment plan have?
  - id: postV1PaymentPlans
    intent: Create an approved payment plan
    question: How do I create a payment plan that starts approved?
  - id: getV1PaymentPlans
    intent: List payment plans
    question: Which payment plans exist for a debtor?
  - id: getV1PaymentPlansDeleted
    intent: List recently deleted payment plans
    question: Which payment plans were deleted in the last 90 days?
  phrasing_ops: 7
  slug: payt-payment-plans-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about payments
  name: Payt Payments API
  phrasing_intents:
  - id: getV1PaymentsDeleted
    intent: List payments deleted in the last 90 days
    question: Which payments were deleted from my administration in the last 90 days?
  - id: getV1Payments
    intent: List payments for an administration
    question: What payments have been made to my administration?
  phrasing_ops: 2
  slug: payt-payments-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about psp_mandates
  name: Payt Psp Mandates API
  phrasing_intents:
  - id: deleteV1PspMandates
    intent: Revoke PSP mandates
    question: How do I revoke a payment service provider mandate?
  - id: postV1PspMandates
    intent: Create signed PSP mandates
    question: How do I create a signed mandate for a payment service provider?
  - id: getV1PspMandates
    intent: List PSP mandates
    question: Which payment service provider mandates are set up for an administration?
  - id: getV1PspMandatesDeleted
    intent: List recently revoked PSP mandates
    question: Which PSP mandates were revoked in the last 90 days?
  phrasing_ops: 4
  slug: payt-psp-mandates-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about psp_transactions
  name: Payt Psp Transactions API
  phrasing_intents:
  - id: getV1PspTransactions
    intent: List PSP transactions
    question: Which payments went through the payment service provider for an administration?
  - id: getV1PspTransactionsId
    intent: Get one PSP transaction
    question: How do I look up a single PSP transaction by id?
  phrasing_ops: 2
  slug: payt-psp-transactions-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about tasks
  name: Payt Tasks API
  phrasing_intents:
  - id: postV1TasksIdComment
    intent: Comment on an administration task
    question: How do I leave a comment on a debt collection task?
  - id: patchV1TasksIdMarkCompleted
    intent: Mark an administration task as completed
    question: How do I close a debt collection task as done?
  - id: patchV1TasksIdUnmarkCompleted
    intent: Unmark an administration task as completed
    question: How do I reopen a task I already marked as completed?
  - id: getV1TasksId
    intent: Get an administration task
    question: What is the status of a specific debt collection task?
  - id: getV1Tasks
    intent: List administration tasks
    question: Which debt collection tasks were updated recently?
  phrasing_ops: 5
  slug: payt-tasks-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about vat_rates
  name: Payt Vat Rates API
  phrasing_intents:
  - id: postV1VatRates
    intent: Set or update VAT rates for an administration
    question: How do I set the VAT rates for an administration?
  - id: getV1VatRates
    intent: List VAT rates for an administration
    question: What VAT rates apply to a tax administration?
  phrasing_ops: 2
  slug: payt-vat-rates-api
- baseURL: https://api.paytsoftware.com
  baseurl_source: declared
  description: Operations about sign_ups
  name: Payt Signup API
  phrasing_intents:
  - id: postV1SignUp
    intent: Sign up a new Payt account
    question: How do I create a Payt account with a user, company and administration?
  phrasing_ops: 1
  slug: payt-signup-api
artifact_total: 49
collections:
- collection_type: open
  name: API Endpoints administrations API
  slug: open-payt-administrations-api
- collection_type: open
  name: API Endpoints administrations companies API
  slug: open-payt-companies-api
- collection_type: open
  name: API Endpoints administrations contacts API
  slug: open-payt-contacts-api
- collection_type: open
  name: API Endpoints administrations credit_cases API
  slug: open-payt-credit-cases-api
- collection_type: open
  name: API Endpoints administrations debtors API
  slug: open-payt-debtors-api
- collection_type: open
  name: API Endpoints administrations files API
  slug: open-payt-files-api
- collection_type: open
  name: API Endpoints administrations invoices API
  slug: open-payt-invoices-api
- collection_type: open
  name: API Endpoints administrations messages API
  slug: open-payt-messages-api
- collection_type: open
  name: API Endpoints administrations notes API
  slug: open-payt-notes-api
- collection_type: open
  name: API Endpoints administrations notifications API
  slug: open-payt-notifications-api
- collection_type: open
  name: API Endpoints administrations order_lines API
  slug: open-payt-order-lines-api
- collection_type: open
  name: API Endpoints administrations orders API
  slug: open-payt-orders-api
- collection_type: open
  name: API Endpoints administrations payment_conditions API
  slug: open-payt-payment-conditions-api
- collection_type: open
  name: API Endpoints administrations payment_plans API
  slug: open-payt-payment-plans-api
- collection_type: open
  name: API Endpoints administrations payments API
  slug: open-payt-payments-api
- collection_type: open
  name: API Endpoints administrations psp_mandates API
  slug: open-payt-psp-mandates-api
- collection_type: open
  name: API Endpoints administrations psp_transactions API
  slug: open-payt-psp-transactions-api
- collection_type: open
  name: API Endpoints administrations sign_up API
  slug: open-payt-sign-up-api
- collection_type: open
  name: API Endpoints administrations tasks API
  slug: open-payt-tasks-api
- collection_type: open
  name: API Endpoints administrations vat_rates API
  slug: open-payt-vat-rates-api
common:
- group: commercial
  href: https://artifacts.apis.io/payt/plans/payt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payt-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/payt/capabilities/payt-capability-edges.yml
  title: Payt Business Capability Map
  type: CapabilityMap
  url: capabilities/payt-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/payt/overlays/payt-openapi-original-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/payt-openapi-original-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/payt/agentic-access/payt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/payt/security/payt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/payt/authentication/payt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/payt/scopes/payt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/payt-scopes.yml
- group: design
  href: https://artifacts.apis.io/payt/conventions/payt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payt-conventions.yml
- group: design
  href: https://artifacts.apis.io/payt/conventions/payt-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payt-conventions.yml
- group: design
  href: https://artifacts.apis.io/payt/errors/payt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payt/lifecycle/payt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payt-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paytsoftware.com
- group: operate
  href: https://artifacts.apis.io/payt/lifecycle/payt-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/payt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/payt/changelog/payt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/payt-changelog.yml
- group: design
  href: https://artifacts.apis.io/payt/conformance/payt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payt-conformance.yml
- group: design
  href: https://artifacts.apis.io/payt/data-model/payt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payt-data-model.yml
- group: design
  href: https://artifacts.apis.io/payt/webhooks/payt-webhooks.yml
  title: ''
  type: Webhooks
  url: webhooks/payt-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/payt/mcp/payt-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/payt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/payt/llms/payt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payt-llms.txt
- group: start
  href: https://artifacts.apis.io/payt/sandbox/payt-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payt-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/payt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paytsoftware.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paytsoftware.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paytsoftware.com/api-reference/administrations/get-administrations
- group: operate
  title: ''
  type: Support
  url: https://support.paytsoftware.com
- group: company
  title: ''
  type: Blog
  url: https://paytsoftware.com/blogs/
- group: commercial
  title: ''
  type: Pricing
  url: https://paytsoftware.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.paytsoftware.com
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/3632280-9fea4bff-cf10-4b58-ab7f-fcf38bfb7576?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D3632280-9fea4bff-cf10-4b58-ab7f-fcf38bfb7576%26entityType%3Dcollection%26workspaceId%3D8830f8ca-b754-4c55-b91f-c082749d1809
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paytsoftware.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paytsoftware.com/privacy-and-cookies/
- group: company
  title: ''
  type: Website
  url: https://www.paytsoftware.com/
- group: commercial
  href: https://artifacts.apis.io/payt/terms/payt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payt/privacy/payt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payt/eligibility/payt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payt-eligibility.yml
created: '2026-07-17'
description: 'Payt (Payt B.V.) is a Netherlands-based accounts receivable management platform that automates invoice follow-up and payment collection while keeping personal contact with customers. It syncs invoices and debtor data from accounting and ERP systems, then runs the collections workflow: automated reminders, flexible payment plans, debt-collection cases, creditworthiness checks, electronic (UBL/Peppol) invoicing, a self-service debtor portal, and payment reconciliation. Payt exposes a REST Customer API (api.paytsoftware.com, v1) with OAuth 2.0 authorization, cursor pagination and incremental sync, a rich signed-webhook event surface, and bulk CSV/XML/JSON imports. Surfaced as a portfolio company of Partech and enriched into the API Evangelist network.'
finops:
- has_sources: true
  method: derived
  name: Payt Finops
  primary_unit: invoice
  service_category: ''
  slug: payt-finops
  template: false
image: https://paytsoftware.nl/wp-content/uploads/2024/06/Logo-background-white-1.png
layout: provider
modified: '2026-07-20'
name: Payt
nav: Providers
network: true
overview: 'Payt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Administrations API, Companies API, Contacts API, and 17 more. Tagged areas include Company, Applicative Saas, Accounts Receivable, Order-to-Cash, and Invoicing.


  The Payt catalog on APIs.io includes 1 Spectral governance ruleset.


  Payt''s developer surface includes authentication, changelog, sandbox, documentation, API reference, support, engineering blog, and 28 more developer resources.'
plans:
- name: Payt Plans Pricing
  plan_count: 9
  slug: payt-plans-pricing
- name: Payt Price Estimates
  plan_count: 0
  slug: payt-price-estimates
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Payt API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 5
  slug: payt-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 19.5
      score: 28.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.76
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 50.6
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/payt/payt-2026-08-07T191658.png
security:
- kind: authentication
  name: Payt Authentication
  slug: payt-authentication
  summary_line: oauth2/http · 4 schemes
- kind: domain-security
  name: Payt Domain Security
  slug: payt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: manage-collections
  slug: payt-manage-collections
  url: https://artifacts.apis.io/payt/skills/payt-manage-collections.md
- name: sync-receivables
  slug: payt-sync-receivables
  url: https://artifacts.apis.io/payt/skills/payt-sync-receivables.md
slug: payt
tags:
- Company
- Applicative Saas
- Accounts Receivable
- Order-to-Cash
- Invoicing
- Debt Collection
- Payments
- Fintech
- Credit Management
- Netherlands
website: https://www.paytsoftware.com/
---
