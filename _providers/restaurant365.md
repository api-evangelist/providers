---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Restaurant365 Agentic Access
  operation_count: 20
  slug: restaurant365-agentic-access
  summary_line: 20 operations · 4 acting
api_count: 2
apis:
- baseURL: https://yourcompany.restaurant365.com
  baseurl_source: declared
  description: Create accounts payable invoices in the customer database
  name: Restaurant365 AP Invoices API
  phrasing_intents:
  - id: createApInvoices
    intent: Create AP invoices from a vendor
    question: How do I push vendor invoices into the customer's accounts payable?
  phrasing_ops: 1
  slug: restaurant365-ap-invoices-api
- baseURL: https://yourcompany.restaurant365.com
  baseurl_source: declared
  description: Deleted entity tracking
  name: Restaurant365 Audit API
  phrasing_intents:
  - id: listEntityDeleted
    intent: List records deleted from the system
    question: Which records were deleted from Restaurant365?
  phrasing_ops: 1
  slug: restaurant365-audit-api
- baseURL: https://yourcompany.restaurant365.com
  baseurl_source: declared
  description: Obtain a bearer token for subsequent requests
  name: Restaurant365 Authentication API
  phrasing_intents:
  - id: authenticate
    intent: Get a bearer token for the R365 API
    question: How do I get a bearer token to call the Restaurant365 API?
  phrasing_ops: 1
  slug: restaurant365-authentication-api
- baseURL: https://yourcompany.restaurant365.com
  baseurl_source: declared
  description: Create AP invoices by GL account and journal entries
  name: Restaurant365 General Ledger API
  phrasing_intents:
  - id: createApInvoicesGl
    intent: Create AP invoices from GL account detail
    question: How do I create an AP invoice coded directly to a general ledger account?
  - id: createJournalEntries
    intent: Create general ledger journal entries
    question: How do I post a general ledger journal entry?
  phrasing_ops: 2
  slug: restaurant365-general-ledger-api
- baseURL: https://yourcompany.restaurant365.com
  baseurl_source: declared
  description: Employees, labor detail, payroll, and POS employees
  name: Restaurant365 Labor API
  phrasing_intents:
  - id: listEmployees
    intent: List employees with basic info
    question: Which employees are set up in Restaurant365?
  - id: listPosEmployees
    intent: Map R365 employees to POS records
    question: How do I find the employee record in Restaurant365 that maps to a given POS employee?
  - id: listLaborDetail
    intent: List employee punch time details
    question: When did each employee clock in and out?
  - id: listPayrollSummary
    intent: Summarize labor for payroll
    question: What labor hours are summarized for payroll?
  phrasing_ops: 4
  slug: restaurant365-labor-api
- baseURL: https://yourcompany.restaurant365.com
  baseurl_source: declared
  description: OData service metadata
  name: Restaurant365 Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get the OData metadata document
    question: What OData views and properties does the Restaurant365 connector expose?
  phrasing_ops: 1
  slug: restaurant365-metadata-api
- baseURL: https://yourcompany.restaurant365.com
  baseurl_source: declared
  description: Companies, locations, GL accounts, items, and job titles
  name: Restaurant365 Reference Data API
  phrasing_intents:
  - id: listCompanies
    intent: List vendors (companies)
    question: Which vendors are in my Restaurant365 database?
  - id: listLocations
    intent: List locations
    question: What locations are set up in my database?
  - id: listGlAccounts
    intent: List general ledger accounts
    question: What GL accounts are configured for my company?
  - id: listItems
    intent: List menu items with categorization
    question: Which menu items are in my database?
  - id: listJobTitles
    intent: List job titles
    question: What job titles are configured for my employees?
  phrasing_ops: 5
  slug: restaurant365-reference-data-api
- baseURL: https://yourcompany.restaurant365.com
  baseurl_source: declared
  description: Sales ticket headers, detail, and payments
  name: Restaurant365 Sales API
  phrasing_intents:
  - id: listSalesEmployee
    intent: List sales tickets by employee
    question: How do I see which tickets were rung up by each server?
  - id: listSalesDetail
    intent: List sales ticket line items
    question: What items were sold on each ticket?
  - id: listSalesPayment
    intent: List payments made on sales tickets
    question: How was each sale paid for?
  phrasing_ops: 3
  slug: restaurant365-sales-api
- baseURL: https://yourcompany.restaurant365.com
  baseurl_source: declared
  description: Financial transactions and transaction detail
  name: Restaurant365 Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List financial transactions
    question: How do I pull the day's sales transactions out of Restaurant365?
  - id: listTransactionDetail
    intent: List item-level transaction details
    question: What items were sold on a particular transaction?
  phrasing_ops: 2
  slug: restaurant365-transactions-api
artifact_total: 61
collections:
- collection_type: open
  name: Restaurant365 OData Connector AP Invoices API
  slug: open-restaurant365-ap-invoices-api
- collection_type: open
  name: Restaurant365 OData Connector AP Invoices Audit API
  slug: open-restaurant365-audit-api
- collection_type: open
  name: Restaurant365 OData Connector AP Invoices Authentication API
  slug: open-restaurant365-authentication-api
- collection_type: open
  name: Restaurant365 OData Connector AP Invoices General Ledger API
  slug: open-restaurant365-general-ledger-api
- collection_type: open
  name: Restaurant365 OData Connector AP Invoices Labor API
  slug: open-restaurant365-labor-api
- collection_type: open
  name: Restaurant365 OData Connector AP Invoices Metadata API
  slug: open-restaurant365-metadata-api
- collection_type: open
  name: Restaurant365 OData Connector
  slug: open-restaurant365-odata-connector
- collection_type: open
  name: R365 API
  slug: open-restaurant365-r365-api
- collection_type: open
  name: Restaurant365 OData Connector AP Invoices Reference Data API
  slug: open-restaurant365-reference-data-api
- collection_type: open
  name: Restaurant365 OData Connector AP Invoices Sales API
  slug: open-restaurant365-sales-api
- collection_type: open
  name: Restaurant365 OData Connector AP Invoices Transactions API
  slug: open-restaurant365-transactions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/restaurant365/overview
- group: commercial
  href: https://artifacts.apis.io/restaurant365/finops/restaurant365-finops.yml
  title: ''
  type: FinOps
  url: finops/restaurant365-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.restaurant365.com/resource-category/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.restaurant365.com/resource-category/blog/feed/
- group: other
  href: https://artifacts.apis.io/restaurant365/capabilities/restaurant365-capability-edges.yml
  title: Restaurant365 Business Capability Map
  type: CapabilityMap
  url: capabilities/restaurant365-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/restaurant365/agentic-access/restaurant365-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/restaurant365-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/restaurant365/security/restaurant365-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restaurant365-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/restaurant365/authentication/restaurant365-authentication.yml
  title: ''
  type: Authentication
  url: authentication/restaurant365-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.restaurant365.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.restaurant365.com/docs/r365-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.restaurant365.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/restaurant365/plans/restaurant365-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restaurant365-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/restaurant365/rate-limits/restaurant365-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/restaurant365-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/restaurant365/rules/restaurant365-rules.yml
  title: ''
  type: SpectralRules
  url: rules/restaurant365-rules.yml
- group: design
  href: https://artifacts.apis.io/restaurant365/vocabulary/restaurant365-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/restaurant365-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://www.restaurant365.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/restaurant365
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/restaurant365-cloud-erp-for-restaurants
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.restaurant365.com/llms.txt
created: '2026-06-02'
description: Restaurant365 is a cloud-based restaurant accounting, inventory, and operations platform serving thousands of restaurant locations across the United States. Its developer offering centers on the R365 API, which lets approved third-party vendors and partners connect to a customer's R365 database to retrieve data and create or push records such as AP invoices and general ledger entries. A complementary OData connector exposes sales, transaction, location, GL account, employee, and labor data for use in external reporting and business-intelligence tools. API access is provisioned per customer through R365 Support, with bearer-token authentication on the R365 API and Domain\Username basic authentication on the OData connector.
examples:
- key_count: 2
  name: Odata Connector List Sales Employee Example
  slug: odata-connector-list-sales-employee-example
- key_count: 2
  name: Odata Connector List Transactions Example
  slug: odata-connector-list-transactions-example
- key_count: 2
  name: R365 Api Authenticate Example
  slug: r365-api-authenticate-example
- key_count: 2
  name: R365 Api Create Ap Invoices Example
  slug: r365-api-create-ap-invoices-example
- key_count: 2
  name: R365 Api Create Ap Invoices Gl Example
  slug: r365-api-create-ap-invoices-gl-example
- key_count: 2
  name: R365 Api Create Journal Entries Example
  slug: r365-api-create-journal-entries-example
features:
- description: Push vendor AP invoices into the customer database with item or GL-account detail.
  name: AP Invoice Automation
- description: Create balanced journal entries and GL-coded AP invoices via the R365 API.
  name: General Ledger Posting
- description: Read-only OData views for transactions, sales, labor, and reference data.
  name: OData Reporting Views
- description: rowVersion property supports pulling only records changed since the last sync.
  name: Incremental Sync
- description: EntityDeleted view exposes records removed from the system for audit reconciliation.
  name: Audit Tracking
finops:
- has_sources: true
  method: generated
  name: Restaurant365 Finops
  primary_unit: Location-Month
  service_category: Restaurant Management Software
  slug: restaurant365-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/restaurant365.png
integrations:
- description: Connect to OData views through the Excel OData feed and R365 Excel plug-in.
  name: Excel
- description: Any OData-compatible BI/reporting tool can consume the OData connector views.
  name: Business Intelligence Tools
- description: POSEmployee and sales views map R365 records to point-of-sale data.
  name: POS Systems
json_schemas:
- name: Employee
  property_count: 22
  slug: odata-connector-employee
- name: GLAccount
  property_count: 17
  slug: odata-connector-gl-account
- name: SalesEmployee
  property_count: 25
  slug: odata-connector-sales-employee
- name: Transaction
  property_count: 15
  slug: odata-connector-transaction
- name: APInvoice
  property_count: 16
  slug: r365-api-ap-invoice
- name: JournalEntry
  property_count: 13
  slug: r365-api-journal-entry
- name: AuthenticationRequest
  property_count: 2
  slug: restaurant365-authentication-request
- name: AuthenticationResponse
  property_count: 4
  slug: restaurant365-authentication-response
- name: EntityDeleted
  property_count: 5
  slug: restaurant365-entity-deleted
json_structures:
- name: Odata Connector Sales Employee Structure
  property_count: 25
  slug: odata-connector-sales-employee-structure
- name: Odata Connector Transaction Structure
  property_count: 15
  slug: odata-connector-transaction-structure
- name: R365 Api Ap Invoice Structure
  property_count: 16
  slug: r365-api-ap-invoice-structure
- name: R365 Api Journal Entry Structure
  property_count: 13
  slug: r365-api-journal-entry-structure
jsonld:
- class_count: 11
  name: Restaurant365 Odata Connector Context
  property_count: 23
  slug: restaurant365-odata-connector-context
- class_count: 3
  name: Restaurant365 R365 Api Context
  property_count: 24
  slug: restaurant365-r365-api-context
layout: provider
modified: '2026-10-06'
name: Restaurant365
nav: Providers
network: true
overview: 'Restaurant365 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including AP Invoices API, Audit API, Authentication API, and 6 more. Tagged areas include Restaurant, Accounting, Inventory, Invoices, and Reporting.


  The Restaurant365 catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Restaurant365''s developer surface includes engineering blog, authentication, documentation, pricing, and 15 more developer resources.'
plans:
- name: Restaurant365 Plans Pricing
  plan_count: 4
  slug: restaurant365-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Restaurant365 Rate Limits
  slug: restaurant365-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Restaurant365 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: restaurant365-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 25
  extends: []
  name: Restaurant365 API Rules
  rule_count: 25
  severity_counts:
    error: 6
    hint: 0
    info: 4
    warn: 15
  slug: restaurant365-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.68
  coverage:
    artifact_dirs: 23
    catalog_earned: 75.0
    catalog_earned_first_party: 0.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 74.7
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/restaurant365/restaurant365-2026-06-20T193014.png
security:
- kind: authentication
  name: Restaurant365 Authentication
  slug: restaurant365-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Restaurant365 Domain Security
  slug: restaurant365-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: restaurant365
tags:
- Restaurant
- Accounting
- Inventory
- Invoices
- Reporting
- OData
use_cases:
- description: Suppliers push electronic invoices directly into a restaurant's R365 ledger.
  name: Vendor Invoice Integration
- description: Pull sales, labor, and financial data into external BI and reporting tools via OData.
  name: BI And Reporting
- description: Extract labor detail and payroll summary data for downstream payroll processing.
  name: Payroll Export
- description: Replicate transactions and sales into a warehouse using date-range chunked pulls.
  name: Data Warehouse Replication
website: https://www.restaurant365.com
---
