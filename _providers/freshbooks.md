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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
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
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: FreshBooks Agentic Access
  operation_count: 27
  slug: freshbooks-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 1
apis:
- description: REST API for FreshBooks providing CRUD access to clients, invoices, estimates, expenses, projects, time entries, tasks, payments, items, taxes, and accounting reports. Uses OAuth 2.0 Bearer tokens and
  name: FreshBooks REST API
  slug: freshbooks-api
- description: Event delivery surface for the FreshBooks Callbacks API. Subscribers register an HTTPS endpoint, complete a verifier handshake, and then receive HMAC-SHA256 signed POSTs (application/x-www-form-urlenc
  name: FreshBooks Webhooks (Callbacks API)
  slug: freshbooks-webhooks
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Auth API from FreshBooks — 1 operation(s) for auth.
  name: FreshBooks Auth API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the authenticated user
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: freshbooks-auth-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Clients API from FreshBooks — 2 operation(s) for clients.
  name: FreshBooks Clients API
  phrasing_intents:
  - id: listClients
    intent: List clients
    question: Who are the clients in my accounting account?
  - id: createClient
    intent: Add a new client
    question: How do I add a new client to my accounting account?
  - id: getClient
    intent: Get a client
    question: How do I look up one client by ID?
  - id: updateClient
    intent: Update a client
    question: How do I change a client's details?
  phrasing_ops: 4
  slug: freshbooks-clients-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Estimates API from FreshBooks — 1 operation(s) for estimates.
  name: FreshBooks Estimates API
  phrasing_intents:
  - id: listEstimates
    intent: List estimates
    question: What estimates have I sent to clients?
  - id: createEstimate
    intent: Create an estimate
    question: How do I send a quote to a client?
  phrasing_ops: 2
  slug: freshbooks-estimates-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Expenses API from FreshBooks — 2 operation(s) for expenses.
  name: FreshBooks Expenses API
  phrasing_intents:
  - id: listExpenses
    intent: List expenses
    question: What expenses have I recorded?
  - id: createExpense
    intent: Record an expense
    question: How do I record a business expense?
  - id: getExpense
    intent: Get an expense
    question: How do I look up one expense?
  - id: updateExpense
    intent: Update an expense
    question: Can I edit an expense I already recorded?
  phrasing_ops: 4
  slug: freshbooks-expenses-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Invoices API from FreshBooks — 2 operation(s) for invoices.
  name: FreshBooks Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I sent to a client?
  - id: createInvoice
    intent: Create an invoice
    question: How do I send a new invoice to a customer?
  - id: getInvoice
    intent: Get an invoice
    question: What are the line items and totals on one invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change the amount or due date on an invoice?
  phrasing_ops: 4
  slug: freshbooks-invoices-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Items API from FreshBooks — 1 operation(s) for items.
  name: FreshBooks Items API
  phrasing_intents:
  - id: listItems
    intent: List items in the accounting system
    question: What items are set up in my FreshBooks account?
  - id: createItem
    intent: Create an item
    question: How do I add a new item to the accounting system?
  phrasing_ops: 2
  slug: freshbooks-items-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Payments API from FreshBooks — 1 operation(s) for payments.
  name: FreshBooks Payments API
  phrasing_intents:
  - id: listPayments
    intent: List payments received
    question: Which payments have been received on my account?
  - id: createPayment
    intent: Record a payment received
    question: How do I record a payment a customer made?
  phrasing_ops: 2
  slug: freshbooks-payments-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Projects API from FreshBooks — 1 operation(s) for projects.
  name: FreshBooks Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: What projects are set up in my business?
  - id: createProject
    intent: Create a project
    question: How do I add a new project to a business?
  phrasing_ops: 2
  slug: freshbooks-projects-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Tasks API from FreshBooks — 1 operation(s) for tasks.
  name: FreshBooks Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List tasks in a FreshBooks account
    question: Which tasks are set up across my FreshBooks account?
  - id: createTask
    intent: Create a new project task
    question: How do I add a new task to my FreshBooks account?
  phrasing_ops: 2
  slug: freshbooks-tasks-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Taxes API from FreshBooks — 1 operation(s) for taxes.
  name: FreshBooks Taxes API
  phrasing_intents:
  - id: listTaxes
    intent: List tax rates
    question: What tax rates are set up in my accounting?
  - id: createTax
    intent: Create a tax rate
    question: How do I add a new tax rate to FreshBooks?
  phrasing_ops: 2
  slug: freshbooks-taxes-api
- baseURL: https://api.freshbooks.com
  baseurl_source: declared
  description: The Time Entries API from FreshBooks — 1 operation(s) for time entries.
  name: FreshBooks Time Entries API
  phrasing_intents:
  - id: listTimeEntries
    intent: List time entries for a business
    question: How do I see all time entries tracked for a business?
  - id: createTimeEntry
    intent: Record a time entry
    question: How do I log hours worked for a client?
  phrasing_ops: 2
  slug: freshbooks-time-entries-api
artifact_total: 30
asyncapis:
- description: Best-effort AsyncAPI 2.6 description of the FreshBooks Webhooks (Callbacks API) surface. FreshBooks delivers webhook notifications as HTTP POST requests with an `application/x-www-form-urlencoded` bod
  name: FreshBooks Webhooks (Callbacks API)
  slug: freshbooks-webhooks-asyncapi
collections:
- collection_type: open
  name: FreshBooks REST Auth API
  slug: open-freshbooks-auth-api
- collection_type: open
  name: FreshBooks REST Auth Clients API
  slug: open-freshbooks-clients-api
- collection_type: open
  name: FreshBooks REST Auth Estimates API
  slug: open-freshbooks-estimates-api
- collection_type: open
  name: FreshBooks REST Auth Expenses API
  slug: open-freshbooks-expenses-api
- collection_type: open
  name: FreshBooks REST Auth Invoices API
  slug: open-freshbooks-invoices-api
- collection_type: open
  name: FreshBooks REST Auth Items API
  slug: open-freshbooks-items-api
- collection_type: open
  name: FreshBooks REST Auth Payments API
  slug: open-freshbooks-payments-api
- collection_type: open
  name: FreshBooks REST Auth Projects API
  slug: open-freshbooks-projects-api
- collection_type: open
  name: FreshBooks REST Auth Tasks API
  slug: open-freshbooks-tasks-api
- collection_type: open
  name: FreshBooks REST Auth Taxes API
  slug: open-freshbooks-taxes-api
- collection_type: open
  name: FreshBooks REST Auth TimeEntries API
  slug: open-freshbooks-timeentries-api
- collection_type: open
  name: FreshBooks REST API
  slug: open-freshbooks
common:
- group: other
  href: https://artifacts.apis.io/freshbooks/capabilities/freshbooks-capability-edges.yml
  title: FreshBooks Business Capability Map
  type: CapabilityMap
  url: capabilities/freshbooks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freshbooks/agentic-access/freshbooks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freshbooks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freshbooks/security/freshbooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshbooks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freshbooks/authentication/freshbooks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freshbooks-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freshbooks
- group: company
  title: ''
  type: Website
  url: https://www.freshbooks.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.freshbooks.com/api/start
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.freshbooks.com/developers
- group: start
  title: ''
  type: Signup
  url: https://www.freshbooks.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freshbooks.com/pricing
- group: start
  title: ''
  type: Login
  url: https://my.freshbooks.com/
- group: operate
  title: ''
  type: Support
  url: https://support.freshbooks.com/
- group: company
  title: ''
  type: Blog
  url: https://www.freshbooks.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freshbooks
created: '2026-05-11'
description: FreshBooks is a cloud-based accounting and small business management platform offering invoicing, expense tracking, time tracking, project management, payments, estimates, and financial reporting for freelancers, self-employed professionals, and small businesses. The FreshBooks REST API provides access to clients, invoices, expenses, estimates, projects, time entries, payments, and reports using OAuth 2.0 Bearer token authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freshbooks.png
layout: provider
modified: '2026-05-30'
name: FreshBooks
nav: Providers
network: true
overview: 'FreshBooks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including REST API, Webhooks (Callbacks API), Auth API, and 10 more. Tagged areas include Accounting, Invoicing, Expense Tracking, Time Tracking, and Small Business.


  The FreshBooks catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  FreshBooks'' developer surface includes authentication, documentation, signup flow, pricing, support, engineering blog, and 8 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: FreshBooks — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: freshbooks-asyncapi-spectral-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 11.4
    contract_quality: 53.8
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freshbooks/freshbooks-2026-06-20T181538.png
security:
- kind: authentication
  name: FreshBooks Authentication
  slug: freshbooks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FreshBooks Domain Security
  slug: freshbooks-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: freshbooks
tags:
- Accounting
- Invoicing
- Expense Tracking
- Time Tracking
- Small Business
- Bookkeeping
- Canada
website: https://www.freshbooks.com
---
