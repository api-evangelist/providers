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
  band: agent-aware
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
    error_semantics: documented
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Oracle Financials Agentic Access
  operation_count: 32
  slug: oracle-financials-agentic-access
  summary_line: 32 operations · 11 acting · 1 human-in-the-loop
api_count: 13
apis:
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: Create and manage chart of accounts filters and filter criteria
  name: Oracle Financials Chart of Accounts API
  slug: oracle-financials-chart-of-accounts-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: Retrieve currency conversion rates used for multi-currency accounting
  name: Oracle Financials Currency Rates API
  slug: oracle-financials-currency-rates-api
- description: APIs for managing supplier invoices, payments, expense reports, and procurement transactions.
  name: Oracle Accounts Payable REST API
  slug: accounts-payable
- description: APIs for managing customer invoices, receipts, credit memos, and revenue recognition.
  name: Oracle Accounts Receivable REST API
  slug: accounts-receivable
- description: REST APIs for Oracle Enterprise Performance Management Cloud including Planning, Financial Consolidation and Close, Tax Reporting, and Account Reconciliation.
  name: Oracle EPM Cloud REST API
  slug: epm-cloud
- description: APIs for creating, managing, and executing financial reports, including Smart View integration.
  name: Oracle Financial Reporting REST API
  slug: reporting
- description: APIs for Financial Consolidation and Close Cloud Service for consolidations, eliminations, currency translation, and intercompany management.
  name: Oracle FCCS REST API
  slug: fccs
- description: APIs for Account Reconciliation Cloud Service for managing reconciliations, certifications, and compliance workflows.
  name: Oracle ARCS REST API
  slug: arcs
- description: APIs for Planning and Budgeting Cloud Service including data management, business rules, and planning operations.
  name: Oracle Planning REST API
  slug: planning
- description: REST API for viewing accounting period statuses in Oracle Fusion Cloud General Ledger. The accounting period status list of values resource provides period details in a calendar, including ledger iden
  name: Oracle Financials Accounting Period Status REST API
  slug: accounting-period-status
- description: REST API for managing chart of accounts filter configurations in Oracle Fusion Cloud General Ledger. The chart of accounts filters resource returns filter ID values for chart of accounts filter criter
  name: Oracle Financials Chart of Accounts Filters REST API
  slug: chart-of-accounts-filters
- description: REST API for managing intercompany transactions in Oracle Fusion Cloud Financials. The intercompany resources support agreement-based intercompany transactions, intercompany transaction source documen
  name: Oracle Intercompany Transactions REST API
  slug: intercompany-transactions
- description: REST API for managing joint venture general ledger transactions in Oracle Fusion Cloud Financials. The joint venture GL transactions and joint venture subledger transactions resources enable viewing a
  name: Oracle Joint Venture General Ledger Transactions REST API
  slug: joint-venture-transactions
- description: API for managing purchase orders, requisitions, and procurement operations.
  name: Oracle Purchasing API
  slug: purchasing
- description: API for managing employee expenses, expense reports, and reimbursements.
  name: Oracle Expenses API
  slug: expenses
- description: API for managing projects, project costs, and project billing.
  name: Oracle Projects API
  slug: projects
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: The Accounting Periods API from Oracle Financials — 1 operation(s) for accounting periods.
  name: Oracle Financials Accounting Periods API
  slug: oracle-financials-accounting-periods-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: Bank accounts and statements.
  name: Oracle Financials Cash Management API
  slug: oracle-financials-cash-management-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: The ERP Integrations API from Oracle Financials — 1 operation(s) for erp integrations.
  name: Oracle Financials ERP Integrations API
  slug: oracle-financials-erp-integrations-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: Asset lifecycle resources.
  name: Oracle Financials Fixed Assets API
  slug: oracle-financials-fixed-assets-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: General Ledger journal batches and currency rates.
  name: Oracle Financials General Ledger API
  slug: oracle-financials-general-ledger-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: The Intercompany API from Oracle Financials — 1 operation(s) for intercompany.
  name: Oracle Financials Intercompany API
  slug: oracle-financials-intercompany-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: The Ledger Options API from Oracle Financials — 1 operation(s) for ledger options.
  name: Oracle Financials Ledger Options API
  slug: oracle-financials-ledger-options-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: Accounts Payable invoices.
  name: Oracle Financials Payables API
  slug: oracle-financials-payables-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: Customer transactions.
  name: Oracle Financials Receivables API
  slug: oracle-financials-receivables-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: Manage budget transactions and view budgetary control validation results
  name: Oracle Financials Budgetary Control API
  slug: oracle-financials-budgetary-control-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: Manage journal batches including headers, lines, action logs, and attachments
  name: Oracle Financials Journal Batches API
  slug: oracle-financials-journal-batches-api
- baseURL: https://your-instance.fa.us2.oraclecloud.com/fscmRestApi/resources/11.13.18.05
  baseurl_source: declared
  description: View balance amounts for account combinations or accounts defined as part of an account group
  name: Oracle Financials Ledger Balances API
  slug: oracle-financials-ledger-balances-api
artifact_total: 65
collections:
- collection_type: open
  name: Oracle Financials General Ledger Budgetary Control API
  slug: open-oracle-financials-budgetary-control-api
- collection_type: open
  name: Oracle Financials General Ledger Budgetary Control Chart of Accounts API
  slug: open-oracle-financials-chart-of-accounts-api
- collection_type: open
  name: Oracle Financials General Ledger Budgetary Control Currency Rates API
  slug: open-oracle-financials-currency-rates-api
- collection_type: open
  name: Oracle Financials General Ledger API
  slug: open-oracle-financials-general-ledger
- collection_type: open
  name: Oracle Financials General Ledger Budgetary Control Journal Batches API
  slug: open-oracle-financials-journal-batches-api
- collection_type: open
  name: Oracle Financials General Ledger Budgetary Control Ledger Balances API
  slug: open-oracle-financials-ledger-balances-api
common:
- group: operate
  href: https://artifacts.apis.io/oracle-financials/rate-limits/oracle-financials-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-financials-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/oracle-financials/rules/oracle-financials-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-financials-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-financials/rules/oracle-financials-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-financials-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-financials/json-ld/oracle-financials-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-financials-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-financials/vocabulary/oracle-financials-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-financials-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oracle-financials/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oracle-financials/data-model/oracle-financials-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-financials-data-model.yml
- group: design
  href: https://artifacts.apis.io/oracle-financials/conventions/oracle-financials-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-financials-conventions.yml
- group: design
  href: https://artifacts.apis.io/oracle-financials/errors/oracle-financials-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-financials-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-financials/conformance/oracle-financials-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-financials-conformance.yml
- group: other
  href: https://artifacts.apis.io/oracle-financials/hosts/oracle-financials-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-financials-hosts.yml
- group: build
  href: https://artifacts.apis.io/oracle-financials/integrations/oracle-financials-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/oracle-financials-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oracle-financials/vendors/oracle-financials-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-financials-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-financials/plans/oracle-financials-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-financials-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-financials/finops/oracle-financials-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-financials-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/erp/financial-management/
- group: other
  href: https://artifacts.apis.io/oracle-financials/capabilities/oracle-financials-capability-edges.yml
  title: Oracle Financials Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-financials-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oracle-financials/agentic-access/oracle-financials-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-financials-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-financials/security/oracle-financials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-financials-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-financials/authentication/oracle-financials-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-financials-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/cloud/saas/financials/23r3/farfa/getting-started.html
- group: docs
  title: ''
  type: Authentication Guide
  url: https://docs.oracle.com/en/cloud/saas/financials/23r3/farfa/Authentication.html
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.oracle.com/en/cloud/saas/financials/23r3/farfa/rate-limits.html
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/corporate/contracts/cloud-services/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: other
  href: https://artifacts.apis.io/oracle-financials/privacy/oracle-financials-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-financials-privacy-policy.yml
coverage:
  checked: '2026-12-10'
  detail: Docs page redirects to a lookup without exposing a spec, and no OpenAPI/GraphQL files are publicly available.
  evidence:
  - status: 302
    url: https://docs.oracle.com/en/cloud/saas/financials/openapi.json
  - status: 302
    url: https://docs.oracle.com/en/cloud/saas/financials/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-15'
description: Oracle Financials provides a comprehensive suite of cloud-based APIs that enable developers to integrate financial management, accounting, budgeting, procurement, and reporting capabilities into their applications. These APIs cover general ledger, accounts payable and receivable, expense management, intercompany transactions, and more, supporting automation, data extraction, and real-time financial insights across Oracle Fusion Cloud environments.
finops:
- has_sources: true
  method: generated
  name: Oracle Financials Finops
  primary_unit: ''
  service_category: ERP / Financials
  slug: oracle-financials-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-financials.png
json_schemas:
- name: BudgetTransaction
  property_count: 6
  slug: oracle-financials-budget-transaction
- name: BudgetaryControlResult
  property_count: 5
  slug: oracle-financials-budgetary-control-result
- name: BudgetaryControlResult
  property_count: 5
  slug: oracle-financials-budgetarycontrolresult
- name: BudgetTransaction
  property_count: 6
  slug: oracle-financials-budgettransaction
- name: ChartOfAccountsFilter
  property_count: 4
  slug: oracle-financials-chart-of-accounts-filter
- name: ChartOfAccountsFilter
  property_count: 4
  slug: oracle-financials-chartofaccountsfilter
- name: CurrencyRate
  property_count: 5
  slug: oracle-financials-currency-rate
- name: CurrencyRate
  property_count: 5
  slug: oracle-financials-currencyrate
- name: JournalBatch
  property_count: 13
  slug: oracle-financials-journal-batch
- name: JournalBatchUpdate
  property_count: 3
  slug: oracle-financials-journal-batch-update
- name: JournalBatch
  property_count: 13
  slug: oracle-financials-journalbatch
- name: JournalBatchUpdate
  property_count: 3
  slug: oracle-financials-journalbatchupdate
- name: LedgerBalance
  property_count: 10
  slug: oracle-financials-ledger-balance
- name: LedgerBalance
  property_count: 10
  slug: oracle-financials-ledgerbalance
- name: PaymentRequestMonitoringResponse
  property_count: 7
  slug: oracle-financials-payment-request-monitoring-response
- name: ResourceCollection
  property_count: 6
  slug: oracle-financials-resource-collection
- name: SupplierInvoiceMonitoringResponse
  property_count: 7
  slug: oracle-financials-supplier-invoice-monitoring-response
json_structures:
- name: Oracle Financials Structure
  property_count: 0
  slug: oracle-financials-structure
jsonld:
- class_count: 120
  name: Oracle Financials Context
  property_count: 221
  slug: oracle-financials-context
layout: provider
modified: '2026-09-16'
name: Oracle Financials
nav: Providers
network: true
overview: 'Oracle Financials publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Chart of Accounts API, Currency Rates API, Accounting Periods API, and 25 more. Tagged areas include Accounting, Accounts Payable, Accounts Receivable, Cash Management, and ERP.


  The Oracle Financials catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Oracle Financials'' developer surface includes authentication, getting-started guide, support, and 26 more developer resources.'
plans:
- name: Oracle Financials Plans Pricing
  plan_count: 2
  slug: oracle-financials-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Oracle Financials Rate Limits
  slug: oracle-financials-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oracle Financials — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: oracle-financials-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Oracle Financials API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: oracle-financials-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.56
  coverage:
    artifact_dirs: 34
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 73.1
    developer_ergonomics: 52.9
    discoverability: 53.6
    operational_transparency: 40.5
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oracle-financials/oracle-financials-2026-06-20T191131.png
security:
- kind: authentication
  name: Oracle Financials Authentication
  slug: oracle-financials-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Oracle Financials Domain Security
  slug: oracle-financials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: oracle-financials-budgetary-control-create-and-list
  slug: oracle-financials-budgetary-control-create-and-list
  url: https://artifacts.apis.io/oracle-financials/skills/oracle-financials-budgetary-control-create-and-list.md
- name: oracle-financials-create-get-list-invoices
  slug: oracle-financials-create-get-list-invoices
  url: https://artifacts.apis.io/oracle-financials/skills/oracle-financials-create-get-list-invoices.md
- name: oracle-financials-create-journal-batch
  slug: oracle-financials-create-journal-batch
  url: https://artifacts.apis.io/oracle-financials/skills/oracle-financials-create-journal-batch.md
- name: oracle-financials-intercompany-create-and-list
  slug: oracle-financials-intercompany-create-and-list
  url: https://artifacts.apis.io/oracle-financials/skills/oracle-financials-intercompany-create-and-list.md
slug: oracle-financials
tags:
- Accounting
- Accounts Payable
- Accounts Receivable
- Cash Management
- ERP
- Expense Management
- Financial Management
- General Ledger
website: https://www.oracle.com/erp/financial-management/
---
