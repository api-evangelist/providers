---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Paperless Parts includes Customer Relationship Management (CRM) functionality to make it easy to send quotes to new and existing customers, while keeping data consistent with third-party CRM and ERP s
  name: Paperless Parts Contacts API
  phrasing_intents:
  - id: ListContacts
    intent: List contacts
    question: How do I find a customer contact by email or phone?
  - id: CreateContact
    intent: Create a contact
    question: How do I add a new customer contact with an email and phone?
  - id: ContactDetails
    intent: Get a contact
    question: What are the details of a specific contact?
  - id: UpdateCustomer
    intent: Update a contact
    question: How do I change a contact's phone number or notes?
  - id: DeleteContact
    intent: Delete a contact
    question: How do I remove a customer contact?
  - id: ListAccounts
    intent: List accounts
    question: Which accounts are set up in Paperless Parts?
  - id: CreateAccoumt
    intent: Create an account
    question: How do I create a new customer account?
  - id: AccountDetails
    intent: Get an account
    question: What are the details of a specific account?
  phrasing_ops: 26
  slug: paperless-parts-contacts-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for managing custom tables used by Operations to compute pricing.
  name: Paperless Parts Custom Tables API
  phrasing_intents:
  - id: GetCustomTablesList
    intent: List custom tables
    question: Which custom tables have I defined for my account?
  - id: CreateNewCustomTable
    intent: Create a custom table
    question: How do I create a new custom table to store my own data?
  - id: GetCustomTableDetails
    intent: Get a custom table's definition
    question: What configuration does a particular custom table have?
  - id: UpdateCustomTableDetails
    intent: Rename or reconfigure a custom table
    question: Can I rename a custom table or change its configuration?
  - id: BulkUpsertCustomTable
    intent: Upsert many rows into a custom table
    question: How do I add or update many rows in a custom table at once?
  phrasing_ops: 5
  slug: paperless-parts-custom-tables-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Paperless Parts includes Customer Relationship Management (CRM) functionality to make it easy to send quotes to new and existing customers, while keeping data consistent with third-party CRM and ERP s
  name: Paperless Parts Customers API
  phrasing_intents:
  - id: ListContacts
    intent: List contacts
    question: How do I find a contact by email or phone?
  - id: CreateContact
    intent: Create a contact
    question: How do I add a new contact to an account?
  - id: ContactDetails
    intent: Get a contact's details
    question: What are the phone and notes on a contact?
  - id: UpdateCustomer
    intent: Update a contact
    question: Can I change a contact's phone number?
  - id: ListAccounts
    intent: List accounts
    question: How do I find accounts by ERP code?
  - id: CreateAccoumt
    intent: Create an account
    question: How do I create a new customer account?
  - id: AccountDetails
    intent: Get an account's details
    question: What billing addresses and payment terms does an account have?
  - id: UpdateCompany
    intent: Update an account
    question: Can I change an account's phone number?
  phrasing_ops: 17
  slug: paperless-parts-customers-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for viewing communications between Paperless Parts and ERP integrations
  name: Paperless Parts Events API
  phrasing_intents:
  - id: ListEvents
    intent: List events
    question: What events have happened in Paperless Parts?
  - id: PollEvents
    intent: Poll for new events
    question: How do I get events that haven't been dispatched yet?
  phrasing_ops: 2
  slug: paperless-parts-events-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for interacting with ERP integrations
  name: Paperless Parts Integration Actions API
  phrasing_intents:
  - id: ListManagedIntegrations
    intent: List managed integrations
    question: Which integrations are managed by Paperless Parts?
  - id: CreateManagedIntegration
    intent: Create a managed integration
    question: How do I register a new integration so I can create actions for it?
  - id: GetManagedIntegration
    intent: Get a managed integration
    question: What are the details of one managed integration?
  - id: UpdateManagedIntegration
    intent: Update a managed integration
    question: Can I deactivate a managed integration without deleting it?
  - id: PostManagedIntegrationHeartbeat
    intent: Send a heartbeat for a managed integration
    question: How do I confirm a managed integration is still active?
  - id: ListIntegrationActions
    intent: List an integration's actions
    question: What actions are waiting to be processed for a managed integration?
  - id: CreateIntegrationAction
    intent: Create an integration action
    question: How do I send a new order to an ERP through a managed integration?
  - id: GetIntegrationActionDetails
    intent: Get an integration action
    question: What status is a specific integration action in?
  phrasing_ops: 9
  slug: paperless-parts-integration-actions-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for managing Jobs
  name: Paperless Parts Jobs API
  phrasing_intents:
  - id: ListJobs
    intent: List machining jobs
    question: Which machining jobs belong to a given part number?
  - id: CreateJob
    intent: Create a machining job
    question: How do I create a new machining job from a quote item?
  - id: JobDetails
    intent: Get a machining job
    question: What lead time and cost does a machining job have?
  - id: UpdateJob
    intent: Update a machining job
    question: How do I change the price or cost of an existing job?
  - id: DeleteJob
    intent: Delete a machining job
    question: How do I delete a machining job?
  - id: JobsOperationsList
    intent: List the operations on a job
    question: What operations have been run on a job in Paperless Parts?
  - id: CreateJobOp
    intent: Add an operation to a job
    question: How do I add a new operation to a machining job?
  - id: JobOpDetails
    intent: Get an operation on a job
    question: What notes and actuals does a job operation have?
  phrasing_ops: 15
  slug: paperless-parts-jobs-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for identifying newly placed orders and pulling all information related to a particular order. Also, a new order can be created via open API to turn an existing quote into order.
  name: Paperless Parts Orders API
  phrasing_intents:
  - id: NewOrderNumbers
    intent: List new order numbers
    question: Which order numbers were created since my last sync?
  - id: OrderDetails
    intent: Get an order's details
    question: What are the details of a specific order?
  - id: UpdateOrder
    intent: Update an order's fields
    question: Can I update the ERP code on an order?
  - id: postOrdersPublicFacilitateOrder
    intent: Create an order from a quote
    question: Can I turn a quote into an order?
  phrasing_ops: 4
  slug: paperless-parts-orders-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for managing Parts
  name: Paperless Parts API
  phrasing_intents:
  - id: ListParts
    intent: List parts
    question: Which parts are in my library?
  - id: CreateGeometricPart
    intent: Upload a geometric part file
    question: How do I upload a CAD file so it gets interrogated?
  - id: getPartsPublicGetRootPartByPartUuid
    intent: Get a part's details
    question: What are the details of a part?
  - id: patchPartsPublicGetRootPartByPartUuid
    intent: Update a part's details
    question: How do I change the units on a part?
  - id: CreateManualPart
    intent: Create a manual part
    question: How do I add a part I made myself?
  - id: CreateManualAssembly
    intent: Create a manual assembly
    question: Can I create an assembly that is built by hand rather than with a CNC machine?
  - id: GetPartStatus
    intent: Get a part's status
    question: Is a part ready to build?
  - id: GetFlatPatternDXFDownload
    intent: Get a flat pattern DXF download link
    question: How do I download the flat pattern DXF for a part?
  phrasing_ops: 8
  slug: paperless-parts-parts-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for managing Processes, Operation Definitions, and Add on Definitions
  name: Paperless Parts Processes API
  phrasing_intents:
  - id: ProcessesList
    intent: List processes
    question: What processes are available for quoting and quoting?
  - id: OperationDefintionList
    intent: List operation definitions
    question: What operation definitions exist for processes?
  - id: DiscountDefinitionList
    intent: List discount definitions
    question: What discount definitions are available?
  - id: AddOnDefinitionList
    intent: List add-on definitions
    question: What add-on definitions exist?
  - id: ListMaterials
    intent: List supplier materials
    question: Which supplier materials are available?
  phrasing_ops: 5
  slug: paperless-parts-processes-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for managing purchased components and purchased components columns.
  name: Paperless Parts Purchased Components API
  phrasing_intents:
  - id: ListPurchasedComponents
    intent: List purchased components
    question: Which components have I purchased from suppliers?
  - id: CreatePurchasedComponent
    intent: Create a purchased component
    question: How do I add a new purchased component with its piece price?
  - id: UpdatePurchasedComponent
    intent: Update a purchased component
    question: Can I change the piece price of a purchased component?
  - id: DeletePurchasedComponent
    intent: Delete a purchased component
    question: How do I remove a purchased component?
  - id: BulkUpdatePurchasedComponent
    intent: Upsert purchased components in bulk
    question: Can I replace all my purchased components from a CSV file?
  - id: ListPurchasedComponentsColumns
    intent: List custom purchased components columns
    question: What custom columns exist on my purchased components?
  - id: CreatePurchasedComponentsColumn
    intent: Create a custom purchased components column
    question: How do I add a custom column to purchased components?
  - id: UpdatePurchasedComponentsColumn
    intent: Update a custom purchased components column
    question: Can I change the position of a custom purchased components column?
  phrasing_ops: 11
  slug: paperless-parts-purchased-components-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for creating and managing line items on a quote.
  name: Paperless Parts Quote Items API
  phrasing_intents:
  - id: CreateQuoteItem
    intent: Add a part to a quote
    question: How do I add a part from my library to a quote?
  phrasing_ops: 1
  slug: paperless-parts-quote-items-api
- baseURL: https://api.paperlessparts.com/v2
  baseurl_source: declared
  description: Endpoints for identifying newly sent quotes, pulling all information related to a particular quote, and updating a quote's status.
  name: Paperless Parts Quotes API
  phrasing_intents:
  - id: NewQuoteNumbers
    intent: List new quote numbers and revisions
    question: What quote numbers were sent after a given quote?
  - id: QuoteDetails
    intent: Get a quote's details
    question: What are the details of a specific quote?
  - id: UpdateQuote
    intent: Update fields on a quote
    question: Can I change fields on an existing quote?
  - id: SetQuoteStatus
    intent: Change a quote's status
    question: How do I mark a quote as lost or cancelled?
  - id: GetQuoteFiles
    intent: List a quote's supporting files
    question: What supporting files are attached to a quote?
  - id: CreateQuote
    intent: Create a new quote
    question: How do I create a new quote for a customer?
  - id: ListQuoteHeaders
    intent: List quote headers
    question: Which quote headers exist in the system?
  - id: GetQuoteHeaderDetails
    intent: Get a quote header by UUID
    question: What are the details of a quote header using its UUID?
  phrasing_ops: 30
  slug: paperless-parts-quotes-api
artifact_total: 24
asyncapis:
- description: ''
  name: Paperless Parts Events
  slug: paperless-parts-events
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.paperlessparts.com/feed/
- group: commercial
  title: LGPL-3.0
  type: License
  url: https://github.com/part-os/core-python/blob/master/LICENSE
- group: other
  href: https://artifacts.apis.io/paperless-parts/capabilities/paperless-parts-capability-edges.yml
  title: Paperless Parts Business Capability Map
  type: CapabilityMap
  url: capabilities/paperless-parts-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/paperless-parts/overlays/paperless-parts-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paperless-parts-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/paperless-parts/overlays/paperless-parts-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paperless-parts-v1-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/paperless-parts/security/paperless-parts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paperless-parts-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.paperlessparts.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.paperlessparts.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paperlessparts.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paperlessparts.com/v2
- group: start
  title: ''
  type: GettingStarted
  url: https://help.paperlessparts.com/s/article/integration-development-guide
- group: operate
  title: ''
  type: Support
  url: https://help.paperlessparts.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.paperlessparts.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/part-os
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paperlessparts.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.paperlessparts.com/demo/
- group: start
  title: ''
  type: Login
  url: https://app.paperlessparts.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.paperlessparts.com/s/article/general-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paperlessparts.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.paperlessparts.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.paperlessparts.com/product-updates/
- group: build
  title: ''
  type: Integrations
  url: https://www.paperlessparts.com/integrations/
- group: agent
  href: https://artifacts.apis.io/paperless-parts/llms/paperless-parts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paperless-parts-llms.txt
- group: build
  href: https://artifacts.apis.io/paperless-parts/packages/paperless-parts-packages.yml
  title: ''
  type: Packages
  url: packages/paperless-parts-packages.yml
- group: build
  href: https://artifacts.apis.io/paperless-parts/packages/paperless-parts-packages.yml
  title: ''
  type: SDKs
  url: packages/paperless-parts-packages.yml
- group: agent
  href: https://artifacts.apis.io/paperless-parts/well-known/paperless-parts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paperless-parts-well-known.yml
- group: auth
  href: https://artifacts.apis.io/paperless-parts/authentication/paperless-parts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paperless-parts-authentication.yml
- group: design
  href: https://artifacts.apis.io/paperless-parts/conventions/paperless-parts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paperless-parts-conventions.yml
- group: design
  href: https://artifacts.apis.io/paperless-parts/errors/paperless-parts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paperless-parts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paperless-parts/lifecycle/paperless-parts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paperless-parts-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paperless-parts/conformance/paperless-parts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paperless-parts-conformance.yml
- group: design
  href: https://artifacts.apis.io/paperless-parts/data-model/paperless-parts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paperless-parts-data-model.yml
- group: auth
  href: https://artifacts.apis.io/paperless-parts/security/paperless-parts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperless-parts-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/paperless-parts/plans/paperless-parts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paperless-parts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paperless-parts/rate-limits/paperless-parts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paperless-parts-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/paperless-parts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.paperlessparts.com/vulnerability-disclosure-policy/
- group: other
  href: https://artifacts.apis.io/paperless-parts/asyncapi/paperless-parts-events.yml
  title: ''
  type: Events
  url: asyncapi/paperless-parts-events.yml
- group: agent
  href: https://artifacts.apis.io/paperless-parts/mcp/paperless-parts-mcp.yml
  title: ''
  type: MCP
  url: mcp/paperless-parts-mcp.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/part-os/core-python
- group: commercial
  href: https://artifacts.apis.io/paperless-parts/terms/paperless-parts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paperless-parts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paperless-parts/privacy/paperless-parts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paperless-parts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paperless-parts/eligibility/paperless-parts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paperless-parts-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paperless-parts/ai-preferences/paperless-parts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paperless-parts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paperless-parts/data-license/paperless-parts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paperless-parts-data-license.yml
created: '2026-08-26'
description: Paperless Parts, Inc. is a Boston-based manufacturing software company founded in 2017 that builds a secure, ITAR-compliant cloud quoting and sales platform for custom part manufacturers — job shops, contract manufacturers and rapid-prototype businesses working in CNC machining, sheet metal fabrication, Swiss screw machining, wire EDM, waterjet and additive manufacturing. A patented geometry engine analyses uploaded CAD to automate costing, and the P3L pricing language lets a shop encode its own pricing logic. The company publishes a public REST API in two live versions (v1 and v2) at api.paperlessparts.com, covering quotes, quote items, orders, jobs, parts, processes, contacts and accounts, custom pricing tables, purchased components, and a managed integrations framework with a poll-based Streaming API for reacting to platform events. A first-party Python SDK is published on GitHub under the part-os organization.
finops:
- has_sources: true
  method: derived
  name: Paperless Parts Finops
  primary_unit: ''
  service_category: ''
  slug: paperless-parts-finops
  template: true
image: https://paperlessparts.com/wp-content/uploads/paperless-parts-full-logo-2022.svg
layout: provider
modified: '2026-10-06'
name: Paperless Parts
nav: Providers
network: true
overview: 'Paperless Parts publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Contacts API, Custom Tables API, Customers API, and 9 more. Tagged areas include Company, Manufacturing, Quoting, CNC Machining, and Sheet Metal.


  The Paperless Parts catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Paperless Parts'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Paperless Parts Plans Pricing
  plan_count: 0
  slug: paperless-parts-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Paperless Parts Rate Limits
  slug: paperless-parts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Paperless Parts API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 11
  slug: paperless-parts-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 52.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.36
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 66.0
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 58.3
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/paperless-parts/paperless-parts-2026-09-02T150907.png
security:
- kind: authentication
  name: Paperless Parts Authentication
  slug: paperless-parts-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Paperless Parts Domain Security
  slug: paperless-parts-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Paperless Parts Vulnerability Disclosure
  slug: paperless-parts-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: paperless-parts-build-a-quote
  slug: paperless-parts-build-a-quote
  url: https://artifacts.apis.io/paperless-parts/skills/paperless-parts-build-a-quote.md
- name: paperless-parts-poll-streaming-api-events
  slug: paperless-parts-poll-streaming-api-events
  url: https://artifacts.apis.io/paperless-parts/skills/paperless-parts-poll-streaming-api-events.md
- name: paperless-parts-sync-customers-and-pricing-tables
  slug: paperless-parts-sync-customers-and-pricing-tables
  url: https://artifacts.apis.io/paperless-parts/skills/paperless-parts-sync-customers-and-pricing-tables.md
- name: paperless-parts-sync-new-orders-to-erp
  slug: paperless-parts-sync-new-orders-to-erp
  url: https://artifacts.apis.io/paperless-parts/skills/paperless-parts-sync-new-orders-to-erp.md
slug: paperless-parts
tags:
- Company
- Manufacturing
- Quoting
- CNC Machining
- Sheet Metal
- ERP
- CRM
- Job Shops
- Aerospace and Defense
- Pricing
- Estimating
- Industrial
website: https://www.paperlessparts.com/
---
