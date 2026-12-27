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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Sibill Agentic Access
  operation_count: 48
  slug: sibill-agentic-access
  summary_line: 48 operations · 25 acting
api_count: 1
apis:
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Account API from Sibill — 2 operation(s) for account.
  name: Sibill Account API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.AccountsController.index
    intent: List a company's accounts
    question: Which accounts belong to a company?
  - id: SibillWeb.Integration.V1.AccountsController.show
    intent: Get one account
    question: What details are stored for a single account?
  phrasing_ops: 2
  slug: sibill-account-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Category API from Sibill — 2 operation(s) for category.
  name: Sibill Category API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.CategoriesController.index
    intent: List a company's categories
    question: What categories are set up for my company?
  - id: SibillWeb.Integration.V1.CategoriesController.create
    intent: Create a category
    question: How do I add a new category to a company?
  - id: SibillWeb.Integration.V1.CategoriesController.delete
    intent: Delete a category
    question: How do I delete a category and clear it from transactions?
  - id: SibillWeb.Integration.V1.CategoriesController.show
    intent: Get a category
    question: What color and name does a specific category have?
  - id: SibillWeb.Integration.V1.CategoriesController.update
    intent: Update a category
    question: Can I change a category's name or color?
  phrasing_ops: 5
  slug: sibill-category-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Company API from Sibill — 1 operation(s) for company.
  name: Sibill Company API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.CompaniesController.index
    intent: List companies available to the integrator
    question: Which companies can my integration see?
  phrasing_ops: 1
  slug: sibill-company-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Counterpart API from Sibill — 3 operation(s) for counterpart.
  name: Sibill Counterpart API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.CounterpartsController.index
    intent: List counterparties for a company
    question: Which counterparties are registered to my company?
  - id: SibillWeb.Integration.V1.CounterpartsController.create
    intent: Add a new counterparty
    question: How do I add a new vendor or customer as a counterparty?
  - id: SibillWeb.Integration.V1.CounterpartsController.show
    intent: Get one counterparty
    question: What details are stored for a single counterparty?
  - id: SibillWeb.Integration.V1.CounterpartsController.update
    intent: Update a counterparty
    question: Can I change a counterparty's address or postal code?
  - id: SibillWeb.Integration.V1.CounterpartsActionsController.search
    intent: Look up a counterparty by VAT number
    question: Can I find a counterparty's details from its VAT number?
  phrasing_ops: 5
  slug: sibill-counterpart-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Document API from Sibill — 5 operation(s) for document.
  name: Sibill Document API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.DocumentsController.index
    intent: List a company's documents
    question: Which invoices and documents does a company have?
  - id: SibillWeb.Integration.V1.DocumentsActionsController.create_invoice
    intent: Create and issue an invoice
    question: How do I create an Italian electronic invoice for a customer?
  - id: SibillWeb.Integration.V1.DocumentsActionsController.get_invoice
    intent: Get an invoice's XML
    question: Where can I download the XML of an invoice?
  - id: SibillWeb.Integration.V1.DocumentsActionsController.share_invoice
    intent: Email an invoice to a recipient
    question: How do I email a copy of an invoice to a customer?
  - id: SibillWeb.Integration.V1.DocumentsController.delete
    intent: Delete a document
    question: How do I delete a document?
  - id: SibillWeb.Integration.V1.DocumentsController.show
    intent: Get a document
    question: What are the details of one document?
  - id: SibillWeb.Integration.V1.DocumentsController.update
    intent: Update a document
    question: How do I change a document's notes or category?
  phrasing_ops: 7
  slug: sibill-document-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The DocumentSectional API from Sibill — 2 operation(s) for documentsectional.
  name: Sibill DocumentSectional API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.DocumentSectionalsController.index
    intent: List a company's document sectionals
    question: Which document sectionals exist for a company?
  - id: SibillWeb.Integration.V1.DocumentSectionalsController.create
    intent: Create a document sectional
    question: How do I set up a new document sectional for a year?
  - id: SibillWeb.Integration.V1.DocumentSectionalsController.show
    intent: Get a document sectional
    question: What prefix and suffix does a document sectional use?
  - id: SibillWeb.Integration.V1.DocumentSectionalsController.update
    intent: Update a document sectional
    question: Can I change the prefix of an existing document sectional?
  phrasing_ops: 4
  slug: sibill-documentsectional-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Flow API from Sibill — 2 operation(s) for flow.
  name: Sibill Flow API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.FlowsController.index
    intent: List payment flows on a document
    question: What payment flows are set up on a given document?
  - id: SibillWeb.Integration.V1.FlowsController.create
    intent: Create a payment flow on a document
    question: How do I add a new payment flow to a document?
  - id: SibillWeb.Integration.V1.FlowsController.delete
    intent: Delete a payment flow on a document
    question: Can I remove a payment flow from a document?
  - id: SibillWeb.Integration.V1.FlowsController.show
    intent: Get one payment flow on a document
    question: What amount and payment status does one flow on a document have?
  - id: SibillWeb.Integration.V1.FlowsController.update
    intent: Update a payment flow on a document
    question: Can I change the amount or expected payment date of an existing flow?
  phrasing_ops: 5
  slug: sibill-flow-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Payment API from Sibill — 2 operation(s) for payment.
  name: Sibill Payment API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.RequestsController.bulk_payment
    intent: Create a draft bulk payment request
    question: How do I create a draft bulk payment request for a company?
  - id: SibillWeb.Integration.V1.RequestsController.f24_ocr
    intent: Submit an F24 PDF for OCR processing
    question: How do I submit an F24 tax form PDF for OCR?
  phrasing_ops: 2
  slug: sibill-payment-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Product API from Sibill — 2 operation(s) for product.
  name: Sibill Product API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.ProductsController.index
    intent: List a company's products
    question: What products does a company sell?
  - id: SibillWeb.Integration.V1.ProductsController.create
    intent: Create a product
    question: How do I add a new product to a company's catalog?
  - id: SibillWeb.Integration.V1.ProductsController.delete
    intent: Delete a product
    question: How do I remove a product from a company's catalog?
  - id: SibillWeb.Integration.V1.ProductsController.show
    intent: Get a product
    question: What is the price and VAT of a specific product?
  - id: SibillWeb.Integration.V1.ProductsController.update
    intent: Update a product
    question: How do I change the price of an existing product?
  phrasing_ops: 5
  slug: sibill-product-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Reconciliation API from Sibill — 2 operation(s) for reconciliation.
  name: Sibill Reconciliation API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.ReconciliationsController.index
    intent: List reconciliations for a company
    question: Which bank transactions have been reconciled against flows for my company?
  - id: SibillWeb.Integration.V1.ReconciliationsController.create
    intent: Reconcile a flow with a bank transaction
    question: How do I mark a bank transaction as reconciled against a flow?
  - id: SibillWeb.Integration.V1.ReconciliationsController.delete
    intent: Delete a reconciliation
    question: How do I undo a reconciliation between a transaction and a flow?
  - id: SibillWeb.Integration.V1.ReconciliationsController.show
    intent: Get a reconciliation
    question: What flow and transaction does a specific reconciliation connect?
  phrasing_ops: 4
  slug: sibill-reconciliation-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Subcategory API from Sibill — 2 operation(s) for subcategory.
  name: Sibill Subcategory API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.SubcategoriesController.index
    intent: List a company's expense subcategories
    question: Which subcategories belong to a company's expense categories?
  - id: SibillWeb.Integration.V1.SubcategoriesController.create
    intent: Create a subcategory under a category
    question: How do I add a subcategory to an expense category?
  - id: SibillWeb.Integration.V1.SubcategoriesController.delete
    intent: Delete a subcategory
    question: How do I remove a subcategory from a company?
  - id: SibillWeb.Integration.V1.SubcategoriesController.show
    intent: Get a subcategory
    question: What name and category does a subcategory have?
  - id: SibillWeb.Integration.V1.SubcategoriesController.update
    intent: Rename a subcategory
    question: Can I rename an existing subcategory?
  phrasing_ops: 5
  slug: sibill-subcategory-api
- baseURL: https://integration.sibill.com/api/v1
  baseurl_source: declared
  description: The Transaction API from Sibill — 2 operation(s) for transaction.
  name: Sibill Transaction API
  phrasing_intents:
  - id: SibillWeb.Integration.V1.TransactionsController.index
    intent: List a company's transactions
    question: What transactions have been posted for a company?
  - id: SibillWeb.Integration.V1.TransactionsController.show
    intent: Get a transaction
    question: How do I see the details of one transaction?
  - id: SibillWeb.Integration.V1.TransactionsController.update
    intent: Update a transaction's category
    question: How do I correct the category on a transaction?
  phrasing_ops: 3
  slug: sibill-transaction-api
artifact_total: 35
asyncapis:
- description: ''
  name: Sibill Webhooks
  slug: sibill-webhooks
collections:
- collection_type: open
  name: Sibill Integration Account API
  slug: open-sibill-account-api
- collection_type: open
  name: Sibill Integration Account Category API
  slug: open-sibill-category-api
- collection_type: open
  name: Sibill Integration Account Company API
  slug: open-sibill-company-api
- collection_type: open
  name: Sibill Integration Account Counterpart API
  slug: open-sibill-counterpart-api
- collection_type: open
  name: Sibill Integration Account Document API
  slug: open-sibill-document-api
- collection_type: open
  name: Sibill Integration Account DocumentSectional API
  slug: open-sibill-documentsectional-api
- collection_type: open
  name: Sibill Integration Account Flow API
  slug: open-sibill-flow-api
- collection_type: open
  name: Sibill Integration Account Payment API
  slug: open-sibill-payment-api
- collection_type: open
  name: Sibill Integration Account Product API
  slug: open-sibill-product-api
- collection_type: open
  name: Sibill Integration Account Reconciliation API
  slug: open-sibill-reconciliation-api
- collection_type: open
  name: Sibill Integration Account Subcategory API
  slug: open-sibill-subcategory-api
- collection_type: open
  name: Sibill Integration Account Transaction API
  slug: open-sibill-transaction-api
common:
- group: commercial
  href: https://artifacts.apis.io/sibill/plans/sibill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sibill-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sibill/capabilities/sibill-capability-edges.yml
  title: Sibill Business Capability Map
  type: CapabilityMap
  url: capabilities/sibill-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sibill.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sibill.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sibill.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sibill.com/quickstarts/quickstarts-step-by-step
- group: operate
  title: ''
  type: Support
  url: https://docs.sibill.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://sibill.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://sibill.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.sibill.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.sibill.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sibill.com/termini-e-condizioni/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/16454324
- group: auth
  href: https://artifacts.apis.io/sibill/authentication/sibill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sibill-authentication.yml
- group: operate
  href: https://artifacts.apis.io/sibill/changelog/sibill-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sibill-changelog.yml
- group: design
  href: https://artifacts.apis.io/sibill/lifecycle/sibill-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sibill-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sibill/rate-limits/sibill-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sibill-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sibill/conventions/sibill-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sibill-conventions.yml
- group: design
  href: https://artifacts.apis.io/sibill/errors/sibill-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sibill-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sibill/data-model/sibill-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sibill-data-model.yml
- group: design
  href: https://artifacts.apis.io/sibill/conformance/sibill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sibill-conformance.yml
- group: start
  href: https://artifacts.apis.io/sibill/sandbox/sibill-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sibill-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sibill/asyncapi/sibill-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sibill-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sibill/mcp/sibill-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sibill-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sibill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/sibill/packages/sibill-packages.yml
  title: ''
  type: Packages
  url: packages/sibill-packages.yml
- group: other
  href: https://artifacts.apis.io/sibill/overlays/sibill-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sibill-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sibill/well-known/sibill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sibill-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sibill/llms/sibill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sibill-llms.txt
- group: auth
  href: https://artifacts.apis.io/sibill/security/sibill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sibill-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sibill/agentic-access/sibill-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sibill-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://sibill.com/
- group: commercial
  href: https://artifacts.apis.io/sibill/terms/sibill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sibill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sibill/privacy/sibill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sibill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sibill/eligibility/sibill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sibill-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sibill/ai-preferences/sibill-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sibill-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sibill/data-license/sibill-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sibill-data-license.yml
created: '2026-07-17'
description: Sibill is an Italian fintech platform that centralizes financial and administrative management for small and medium-sized businesses (PMI). It unifies electronic invoicing (submitted to the Agenzia delle Entrate SDI), treasury and cash-flow monitoring, payments, business accounts and debit cards, and AI-assisted reconciliation of bank transactions against invoices and deadlines. The Sibill Integration API exposes companies, bank accounts, categories, counterparts, documents, payment flows, reconciliations, products and transactions over a REST interface secured with Bearer API keys, with cursor pagination, field expansion, and Document/Flow webhooks. Backed by Creandum.
finops:
- has_sources: true
  method: derived
  name: Sibill Finops
  primary_unit: subscription
  service_category: ''
  slug: sibill-finops
  template: false
image: https://sibill.com/wp-content/uploads/2025/10/monogramma_purple.jpg
layout: provider
modified: '2026-07-21'
name: Sibill
nav: Providers
network: true
overview: 'Sibill publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Category API, Company API, and 9 more. Tagged areas include Company, Fintech, Invoicing, Payments, and Reconciliation.


  The Sibill catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sibill''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Sibill Plans Pricing
  plan_count: 3
  slug: sibill-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Sibill Rate Limits
  slug: sibill-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Sibill API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 6
  slug: sibill-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.4
      score: 17.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.97
  coverage:
    artifact_dirs: 39
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 59.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sibill/sibill-2026-08-17T081842.png
security:
- kind: authentication
  name: Sibill Authentication
  slug: sibill-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sibill Domain Security
  slug: sibill-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Issue and send an electronic invoice
  slug: sibill-issue-and-send-invoice
  url: https://artifacts.apis.io/sibill/skills/sibill-issue-and-send-invoice.md
- name: Manage counterparts (customers and suppliers)
  slug: sibill-manage-counterparts
  url: https://artifacts.apis.io/sibill/skills/sibill-manage-counterparts.md
- name: Reconcile a bank transaction to a payment flow
  slug: sibill-reconcile-transaction
  url: https://artifacts.apis.io/sibill/skills/sibill-reconcile-transaction.md
slug: sibill
tags:
- Company
- Fintech
- Invoicing
- Payments
- Reconciliation
- Accounting
- Banking
- Small Business
- Open Banking
- E-Invoicing
- Italy
website: https://sibill.com/
---
