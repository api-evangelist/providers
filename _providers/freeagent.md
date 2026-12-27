---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: na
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
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: FreeAgent Agentic Access
  operation_count: 23
  slug: freeagent-agentic-access
  summary_line: 23 operations · 15 acting
api_count: 1
apis:
- description: RESTful API for the FreeAgent cloud accounting platform. Provides full access to invoices, estimates, contacts, bills, expenses, projects, timeslips, bank accounts, transactions, and accountancy-pract
  name: FreeAgent REST API
  slug: rest-api
- baseURL: https://api.freeagent.com/v2
  baseurl_source: declared
  description: The Contacts API from FreeAgent — 2 operation(s) for contacts.
  name: FreeAgent Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Which customers and suppliers do I have in FreeAgent?
  - id: createContact
    intent: Create a contact
    question: How do I add a new customer or supplier?
  - id: getContact
    intent: Get a contact
    question: What details are stored for one contact?
  - id: updateContact
    intent: Update a contact
    question: How do I change a customer's email address?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a customer or supplier?
  phrasing_ops: 5
  slug: freeagent-contacts-api
- baseURL: https://api.freeagent.com/v2
  baseurl_source: declared
  description: The Invoices API from FreeAgent — 10 operation(s) for invoices.
  name: FreeAgent Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I sent to a particular client?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create a new invoice for a customer?
  - id: getInvoice
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change the items or totals on an existing invoice?
  - id: deleteInvoice
    intent: Delete an invoice
    question: Can I delete an invoice I no longer need?
  - id: getInvoicePdf
    intent: Download an invoice as PDF
    question: Can I download an invoice as a PDF to send to a client?
  - id: invoiceMarkAsSent
    intent: Mark an invoice as sent
    question: How do I mark an invoice as sent to a client?
  - id: invoiceMarkAsScheduled
    intent: Schedule an invoice for sending
    question: Can I schedule an invoice to be sent on a future date?
  phrasing_ops: 13
  slug: freeagent-invoices-api
- baseURL: https://api.freeagent.com/v2
  baseurl_source: declared
  description: The Bank Accounts API from FreeAgent — 2 operation(s) for bank accounts.
  name: FreeAgent Bank Accounts API
  phrasing_intents:
  - id: listBankAccounts
    intent: List bank accounts
    question: Which bank accounts are set up in my FreeAgent account?
  - id: createBankAccount
    intent: Add a bank account
    question: How do I add a new bank account to FreeAgent?
  - id: getBankAccount
    intent: Get a bank account
    question: What are the details of one bank account?
  - id: updateBankAccount
    intent: Update a bank account
    question: How do I change the details of an existing bank account?
  - id: deleteBankAccount
    intent: Delete a bank account
    question: How do I remove a bank account from FreeAgent?
  phrasing_ops: 5
  slug: freeagent-bank-accounts-api
artifact_total: 14
collections:
- collection_type: open
  name: FreeAgent BankAccounts API
  slug: open-freeagent-bankaccounts-api
- collection_type: open
  name: FreeAgent BankAccounts Contacts API
  slug: open-freeagent-contacts-api
- collection_type: open
  name: FreeAgent BankAccounts Invoices API
  slug: open-freeagent-invoices-api
- collection_type: open
  name: FreeAgent API
  slug: open-freeagent
common:
- group: other
  href: https://artifacts.apis.io/freeagent/capabilities/freeagent-capability-edges.yml
  title: FreeAgent Business Capability Map
  type: CapabilityMap
  url: capabilities/freeagent-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freeagent/agentic-access/freeagent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freeagent-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freeagent/security/freeagent-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freeagent-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freeagent/security/freeagent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeagent-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freeagent/authentication/freeagent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freeagent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/freeagent/scopes/freeagent-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/freeagent-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freeagent
- group: company
  title: ''
  type: Website
  url: https://www.freeagent.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.freeagent.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.freeagent.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freeagent.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://signup.freeagent.com/
- group: operate
  title: ''
  type: Support
  url: https://support.freeagent.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.freeagent.com
- group: company
  title: ''
  type: Blog
  url: https://www.freeagent.com/feed.rss
created: '2026-05-11'
description: FreeAgent is UK-focused cloud accounting software for small businesses, freelancers, and accountants, providing invoicing, expense tracking, time tracking, project management, banking, payroll, and Self Assessment / VAT filing through HMRC's Making Tax Digital. The FreeAgent API is a RESTful service that exposes contacts, invoices, estimates, expenses, bills, timeslips, projects, bank accounts, bank transactions, transaction explanations, and tax timeline events for company accounts and accountancy practices. Authentication uses OAuth 2.0 (authorization code flow) and responses are available in JSON or XML.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freeagent.png
layout: provider
modified: '2026-05-11'
name: FreeAgent
nav: Providers
network: true
overview: 'FreeAgent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including REST API, Contacts API, Invoices API, and 1 more. Tagged areas include Accounting, Small Business, Invoicing, Bookkeeping, and Expenses.


  The FreeAgent catalog on APIs.io includes 1 Spectral governance ruleset.


  FreeAgent''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: FreeAgent API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: freeagent-rules
scopes:
- name: FreeAgent Scopes
  scope_count: 0
  slug: freeagent-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 18.8
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 52.4
    developer_ergonomics: 60.5
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freeagent/freeagent-2026-06-20T181523.png
security:
- kind: authentication
  name: FreeAgent Authentication
  slug: freeagent-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: FreeAgent Domain Security
  slug: freeagent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FreeAgent Vulnerability Disclosure
  slug: freeagent-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: freeagent
tags:
- Accounting
- Small Business
- Invoicing
- Bookkeeping
- Expenses
- Payroll
- VAT
- HMRC
- Making Tax Digital
website: https://www.freeagent.com
---
