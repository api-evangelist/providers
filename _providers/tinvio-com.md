---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: partial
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
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 410
  human_in_the_loop: 1
  name: Tinvio Agentic Access
  operation_count: 607
  slug: tinvio-com-agentic-access
  summary_line: 607 operations · 410 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: List the available account classifications.
  name: Tinvio Account Classifications API
  slug: tinvio-com-account-classifications-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Search and monitor the status of asynchronous background jobs.
  name: Tinvio Background Jobs API
  slug: tinvio-com-background-jobs-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: View the organization's bank accounts.
  name: Tinvio Bank Accounts API
  slug: tinvio-com-bank-accounts-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Manage bank records and import bank statements.
  name: Tinvio Bank Records API
  slug: tinvio-com-bank-records-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage bank rules that automate statement categorization.
  name: Tinvio Bank Rules API
  slug: tinvio-com-bank-rules-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create, update, search, and void bills, record payments, and manage attachments.
  name: Tinvio Bills API
  slug: tinvio-com-bills-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage bookmarks.
  name: Tinvio Bookmarks API
  slug: tinvio-com-bookmarks-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Discover, preview, trigger, and recover IFRS capsule recipes. Trigger a recipe by attaching it to a base transaction (invoice, bill, journal, or cash entry), then poll the resulting job with Search Ba
  name: Tinvio Capsule Recipes API
  slug: tinvio-com-capsule-recipes-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage capsules, groupings of related transactions.
  name: Tinvio Capsules API
  slug: tinvio-com-capsules-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: 'Search across all cash records: cash-in, cash-out, and cash transfers.'
  name: Tinvio Cashflow Transactions API
  slug: tinvio-com-cashflow-transactions-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Search and manage the product and service catalog.
  name: Tinvio Catalog API
  slug: tinvio-com-catalog-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage the organization's chart of accounts.
  name: Tinvio Chart of Accounts API
  slug: tinvio-com-chart-of-accounts-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Convert approved claims into journals and manage employee payouts.
  name: Tinvio Claim Posting & Payouts API
  slug: tinvio-com-claim-posting-payouts-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: 'Manage the organization''s claim profiles: approver, tax mode, and vendor rules.'
  name: Tinvio Claim Profiles API
  slug: tinvio-com-claim-profiles-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Manage the organization's claim types, the expense categories with default posting accounts.
  name: Tinvio Claim Types API
  slug: tinvio-com-claim-types-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create, update, and search employee expense claims, and manage their approval lifecycle, including bulk actions.
  name: Tinvio Claims API
  slug: tinvio-com-claims-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage contact groups.
  name: Tinvio Contact Group API
  slug: tinvio-com-contact-group-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage contacts, both customers and suppliers.
  name: Tinvio Contacts API
  slug: tinvio-com-contacts-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage custom fields across entities.
  name: Tinvio Custom Fields API
  slug: tinvio-com-custom-fields-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage customer credit notes, refunds, and credit applications.
  name: Tinvio Customer Credit API
  slug: tinvio-com-customer-credit-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Generate and export financial reports and data files.
  name: Tinvio Data Exports API
  slug: tinvio-com-data-exports-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Record cash-in, cash-out, and cash transfer entries.
  name: Tinvio Direct Cash Entries API
  slug: tinvio-com-direct-cash-entries-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Validate, activate, and submit draft transactions for approval in bulk, across invoices, bills, and credit notes.
  name: Tinvio Drafts API
  slug: tinvio-com-drafts-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create, update, search, and delete e-commerce profiles, replace their event mappings, and view the event catalogue.
  name: Tinvio E-commerce Profiles API
  slug: tinvio-com-e-commerce-profiles-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage employees, link them to users, import them in bulk, and search balances and payouts.
  name: Tinvio Employees API
  slug: tinvio-com-employees-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Export search results from any entity table as a downloadable XLSX file. Apply the same filters used in table views, preview record counts, and discover available columns per entity type.
  name: Tinvio Export Search Records API
  slug: tinvio-com-export-search-records-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Search tax return filings by period, form type, lifecycle status, and tax payable.
  name: Tinvio Filings API
  slug: tinvio-com-filings-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage fixed assets and their depreciation.
  name: Tinvio Fixed Assets API
  slug: tinvio-com-fixed-assets-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Generate financial reports such as profit and loss, balance sheet, and trial balance.
  name: Tinvio Generate Reports API
  slug: tinvio-com-generate-reports-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create, update, search, and void invoices, record payments, and manage attachments.
  name: Tinvio Invoices API
  slug: tinvio-com-invoices-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage inventory items.
  name: Tinvio Items API
  slug: tinvio-com-items-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Write, search, and review agent judgment records (jots), with per-entry acknowledgments and review dispositions (flag, reject, or endorse).
  name: Tinvio Jots API
  slug: tinvio-com-jots-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage general journals and transfer trial balance journals.
  name: Tinvio Journals API
  slug: tinvio-com-journals-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create a transaction from an uploaded document or import a bank statement from an attachment, using AI extraction.
  name: Tinvio Magic API
  slug: tinvio-com-magic-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: View feature modules.
  name: Tinvio Modules API
  slug: tinvio-com-modules-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage nano classifiers for line item classification.
  name: Tinvio Nano Classifiers API
  slug: tinvio-com-nano-classifiers-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: View organization details and ledger highlights, and use Ledger Find & Fix to find and fix many records at once.
  name: Tinvio Organization API
  slug: tinvio-com-organization-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Manage the organization's currencies and exchange rates.
  name: Tinvio Organization Currencies API
  slug: tinvio-com-organization-currencies-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create, update, search, and delete the organization's report templates, and set the default template for each report type.
  name: Tinvio Organization Report Templates API
  slug: tinvio-com-organization-report-templates-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Manage organization users and invitations.
  name: Tinvio Organization Users API
  slug: tinvio-com-organization-users-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Manage payment records on invoices, bills, and credit notes.
  name: Tinvio Payments API
  slug: tinvio-com-payments-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Manage the rules that control how approved claims group into journals at conversion.
  name: Tinvio Posting Rules API
  slug: tinvio-com-posting-rules-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: List and search purchase items.
  name: Tinvio Purchase Items API
  slug: tinvio-com-purchase-items-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create, update, search, void, and confirm purchase orders, including bulk operations on orders and their line items.
  name: Tinvio Purchase Orders API
  slug: tinvio-com-purchase-orders-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create, update, search, void, and accept purchase requests, including bulk operations.
  name: Tinvio Purchase Requests API
  slug: tinvio-com-purchase-requests-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Reconcile bank statement entries against invoices, bills, cash entries, journals, and payments, and undo reconciliations.
  name: Tinvio Reconciliation API
  slug: tinvio-com-reconciliation-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Read the options behind a classifier or custom field that draws them from a record list of customers, suppliers, contacts, employees, or users, and resolve stored resource IDs to their current names.
  name: Tinvio Record Lists API
  slug: tinvio-com-record-lists-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: The Reports API from Tinvio — 1 operation(s) for reports.
  name: Tinvio Reports API
  slug: tinvio-com-reports-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: List the version history of a sale, purchase, credit note, or journal, get a full snapshot at any version, and restore the record to a prior version.
  name: Tinvio Rollback API
  slug: tinvio-com-rollback-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create, update, search, void, and confirm sale orders, including bulk operations on orders and their line items.
  name: Tinvio Sale Orders API
  slug: tinvio-com-sale-orders-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create, update, search, void, and accept sale quotes, including bulk operations.
  name: Tinvio Sale Quotes API
  slug: tinvio-com-sale-quotes-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage subscription schedules that generate invoices on a billing cadence.
  name: Tinvio Sales Subscriptions API
  slug: tinvio-com-sales-subscriptions-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage recurring bill schedules.
  name: Tinvio Scheduled Bills API
  slug: tinvio-com-scheduled-bills-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage recurring invoice schedules.
  name: Tinvio Scheduled Invoices API
  slug: tinvio-com-scheduled-invoices-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage recurring journal schedules.
  name: Tinvio Scheduled Journals API
  slug: tinvio-com-scheduled-journals-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Run read-only pseudo-SQL queries against a curated reporting schema.
  name: Tinvio SQL Query API
  slug: tinvio-com-sql-query-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Export statement of account reports.
  name: Tinvio Statement of Account API
  slug: tinvio-com-statement-of-account-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage supplier credit notes, refunds, and credit applications.
  name: Tinvio Supplier Credit API
  slug: tinvio-com-supplier-credit-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage tags across entities.
  name: Tinvio Tags API
  slug: tinvio-com-tags-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Create and manage tax profiles and their rates.
  name: Tinvio Tax Profiles API
  slug: tinvio-com-tax-profiles-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: List the available tax types.
  name: Tinvio Tax Types API
  slug: tinvio-com-tax-types-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: Record cash that has arrived before it is attributed to an invoice or bill, then attribute it as the transactions it settles become known. Read them back through Search Batch Payments with origin UNAP
  name: Tinvio Unapplied Payments API
  slug: tinvio-com-unapplied-payments-api
- baseURL: https://api.getjaz.com
  baseurl_source: declared
  description: List the organization's withholding tax codes.
  name: Tinvio Withholding Tax Codes API
  slug: tinvio-com-withholding-tax-codes-api
artifact_total: 68
common:
- group: other
  href: https://artifacts.apis.io/tinvio-com/capabilities/tinvio-com-capability-edges.yml
  title: Tinvio Business Capability Map
  type: CapabilityMap
  url: capabilities/tinvio-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tinvio-com/agentic-access/tinvio-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tinvio-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tinvio-com/plans/tinvio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tinvio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tinvio-com/rules/tinvio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tinvio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tinvio-com/vocabulary/tinvio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tinvio-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tinvio-com/data-model/tinvio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tinvio-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tinvio-com/conventions/tinvio-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tinvio-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tinvio-com/conventions/tinvio-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tinvio-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tinvio-com/errors/tinvio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tinvio-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tinvio-com/conformance/tinvio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tinvio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tinvio-com/llms/tinvio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tinvio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tinvio-com/well-known/tinvio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tinvio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tinvio-com/hosts/tinvio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tinvio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tinvio-com/vendors/tinvio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tinvio-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jaz.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.jaz.ai/blog
- group: auth
  href: https://artifacts.apis.io/tinvio-com/authentication/tinvio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tinvio-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tinvio-com/security/tinvio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tinvio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jaz.ai/tinvio
created: '2026-10-28'
description: Tinvio, now part of Jaz, provides a modern accounting platform that helps businesses manage money, reconcile cashflows, generate reports, and automate financial operations. Integrated within Jaz, it offers tools for invoicing, expense tracking, and real‑time financial insights, targeting SMEs and enterprises seeking streamlined financial workflows.
image: https://cdn.prod.website-files.com/65e97345914e3cb7eb8ea692/6a19ac3198546d4f3a4c76ba_Metatag-dark.svg
layout: provider
modified: '2026-10-28'
name: Tinvio
nav: Providers
network: true
overview: 'Tinvio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including Account Classifications API, Background Jobs API, Bank Accounts API, and 60 more. Tagged areas include Company, Accounting, Finance, Software-as-a-Service, and Payments.


  The Tinvio catalog on APIs.io includes 1 Spectral governance ruleset.


  Tinvio''s developer surface includes pricing, engineering blog, authentication, and 16 more developer resources.'
plans:
- name: Tinvio Plans Pricing
  plan_count: 2
  slug: tinvio-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Tinvio API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: tinvio-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 34.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.93
  coverage:
    artifact_dirs: 22
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 63
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/tinvio-com/tinvio-com-2026-11-03T144804.png
security:
- kind: authentication
  name: Tinvio Authentication
  slug: tinvio-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tinvio Domain Security
  slug: tinvio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tinvio-com
tags:
- Company
- Accounting
- Finance
- Software-as-a-Service
- Payments
website: https://www.jaz.ai/tinvio
---
