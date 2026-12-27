---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Codat Agentic Access
  operation_count: 240
  slug: codat-agentic-access
  summary_line: 240 operations · 70 acting
api_count: 4
apis:
- description: The primary Codat API providing access to accounting, banking, and commerce data.
  name: Codat Main API
  slug: main-api
- description: 'The Codat Sync for Expenses API enables corporate card and expense management platforms to provide high-quality integrations with multiple accounting platforms, synchronizing categorized expense data '
  name: Codat Sync for Expenses API
  slug: sync-for-expenses-api
- description: The Codat Bill Pay API (Sync for Payables) enables neobanks, expense management providers, and B2B payment platforms to automate customers' accounts payable workflows, providing a standardized data mo
  name: Codat Bill Pay API
  slug: sync-for-payables-api
- description: The Codat Spend Insights API enables banks and commercial card issuers to access clients' accounts payable data from their ERP or accounting software within minutes, providing insights on spend and su
  name: Codat Spend Insights API
  slug: spend-insights-api
- description: The Codat Sync for Commerce API automatically replicates and reconciles sales data from merchant point-of-sale, payments, and eCommerce systems into their accounting software, transforming raw sales a
  name: Codat Sync for Commerce API
  slug: sync-for-commerce-api
- description: The Codat Sync for Payroll API enables HR, payroll, and vertical SaaS platforms to integrate their customers' payroll data into accounting software and support its reconciliation, providing a standard
  name: Codat Sync for Payroll API
  slug: sync-for-payroll-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Extra functionality for building an account management UI.
  name: Codat Account mapping API
  slug: codat-account-mapping-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Access bank transactions from an accounting software.
  name: Codat Accounting bank data API
  slug: codat-accounting-bank-data-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Data from a linked accounting software representing money the business owes money to its suppliers.
  name: Codat Accounts payable API
  slug: codat-accounts-payable-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Data from a linked accounting software representing money owed to the business for sold goods or services.
  name: Codat Accounts receivable API
  slug: codat-accounts-receivable-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Access bank accounts in an SMBs accounting software.
  name: Codat Bank accounts API
  slug: codat-bank-accounts-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Retrieve banking data from linked bank accounts.
  name: Codat Bank statements API
  slug: codat-bank-statements-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Create and manage your SMB users' companies.
  name: Codat Companies API
  slug: codat-companies-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: View company information fetched from the source platform.
  name: Codat Company info API
  slug: codat-company-info-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Get detailed information about a company from the underlying accounting software.
  name: Codat Company information API
  slug: codat-company-information-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Configure UI and retrieve access tokens for authentication used by **Connections SDK**.
  name: Codat Connection management API
  slug: codat-connection-management-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Configure and pull additional data types that are not included in Codat's standardized data model.
  name: Codat Custom data type API
  slug: codat-custom-data-type-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Match mutable accounting data with immutable banking data to increase confidence in financial data.
  name: Codat Data integrity API
  slug: codat-data-integrity-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Download reports in Excel format.
  name: Codat Excel reports API
  slug: codat-excel-reports-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Endpoints to manage uploaded files.
  name: Codat File upload API
  slug: codat-file-upload-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Financial data and reports from a linked accounting software.
  name: Codat Financial statements API
  slug: codat-financial-statements-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: View financial summary information for a company, including credit model reports and accounting score.
  name: Codat Financial summary API
  slug: codat-financial-summary-api
- description: Get a list of integrations supported by Codat and their logos.
  name: Codat Integrations API
  slug: codat-integrations-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Debt and other liabilities.
  name: Codat Liabilities API
  slug: codat-liabilities-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: 'Implement the [loan writeback](https://docs.codat.io/lending/guides/loan-writeback/introduction) procedure in your lending process to maintain an accurate position of a loan during the entire lending '
  name: Codat Loan writeback API
  slug: codat-loan-writeback-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Control how data is retrieved from an integration.
  name: Codat Manage data API
  slug: codat-manage-data-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Generate and review generated reports for a company.
  name: Codat Manage reports API
  slug: codat-manage-reports-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Manage bank feed syncs for source accounts.
  name: Codat Managed bank feeds API
  slug: codat-managed-bank-feeds-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Initiate and monitor Create, Update, and Delete operations.
  name: Codat Push data API
  slug: codat-push-data-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: View validation outcomes for completed read data operations.
  name: Codat Read data API
  slug: codat-read-data-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Initiate data refreshes, view pull status and history.
  name: Codat Refresh data API
  slug: codat-refresh-data-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Retrieve standardized sales data from a linked commerce software.
  name: Codat Sales API
  slug: codat-sales-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Manage company profile configuration, sync settings, and API keys.
  name: Codat Settings API
  slug: codat-settings-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Provide and manage lists of source bank accounts.
  name: Codat Source accounts API
  slug: codat-source-accounts-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Configure and pull additional data you can include in Codat's standard data types.
  name: Codat Supplemental data API
  slug: codat-supplemental-data-api
- baseURL: https://api.codat.io
  baseurl_source: spec
  description: Create and manage webhooks that listen to Codat's events.
  name: Codat Webhooks API
  slug: codat-webhooks-api
- description: The Accounts API from Codat, for accounts.
  name: Codat Accounts API
  slug: codat-accounts-api
- description: The AccountTransactions API from Codat, for accounttransactions.
  name: Codat Account Transactions API
  slug: codat-accounttransactions-api
- description: The Assess API from Codat, for assess.
  name: Codat Assess API
  slug: codat-assess-api
- description: The BankingAccountBalances API from Codat, for bankingaccountbalances.
  name: Codat Banking Account Balances API
  slug: codat-bankingaccountbalances-api
- description: The BankingAccounts API from Codat, for bankingaccounts.
  name: Codat Banking Accounts API
  slug: codat-bankingaccounts-api
- description: The BankingTransactionCategories API from Codat, for bankingtransactioncategories.
  name: Codat Banking Transaction Categories API
  slug: codat-bankingtransactioncategories-api
- description: The BankingTransactions API from Codat, for bankingtransactions.
  name: Codat Banking Transactions API
  slug: codat-bankingtransactions-api
- description: The BillCreditNotes API from Codat, for billcreditnotes.
  name: Codat Bill Credit Notes API
  slug: codat-billcreditnotes-api
- description: The BillPayments API from Codat, for billpayments.
  name: Codat Bill Payments API
  slug: codat-billpayments-api
- description: The Bills API from Codat, for bills.
  name: Codat Bills API
  slug: codat-bills-api
- description: The CommerceCustomers API from Codat, for commercecustomers.
  name: Codat Commerce Customers API
  slug: codat-commercecustomers-api
- description: The CommerceDisputes API from Codat, for commercedisputes.
  name: Codat Commerce Disputes API
  slug: codat-commercedisputes-api
- description: The CommerceInfo API from Codat, for commerceinfo.
  name: Codat Commerce Info API
  slug: codat-commerceinfo-api
- description: The CommerceLocations API from Codat, for commercelocations.
  name: Codat Commerce Locations API
  slug: codat-commercelocations-api
- description: The CommerceOrders API from Codat, for commerceorders.
  name: Codat Commerce Orders API
  slug: codat-commerceorders-api
- description: The CommercePaymentMethods API from Codat, for commercepaymentmethods.
  name: Codat Commerce Payment Methods API
  slug: codat-commercepaymentmethods-api
- description: The CommercePayments API from Codat, for commercepayments.
  name: Codat Commerce Payments API
  slug: codat-commercepayments-api
- description: The CommerceProductCategories API from Codat, for commerceproductcategories.
  name: Codat Commerce Product Categories API
  slug: codat-commerceproductcategories-api
- description: The CommerceProducts API from Codat, for commerceproducts.
  name: Codat Commerce Products API
  slug: codat-commerceproducts-api
- description: The CommerceTransactions API from Codat, for commercetransactions.
  name: Codat Commerce Transactions API
  slug: codat-commercetransactions-api
- description: The Connection API from Codat, for connection.
  name: Codat Connection API
  slug: codat-connection-api
- description: The CreditNotes API from Codat, for creditnotes.
  name: Codat Credit Notes API
  slug: codat-creditnotes-api
- description: The Customers API from Codat, for customers.
  name: Codat Customers API
  slug: codat-customers-api
- description: The Data API from Codat, for data.
  name: Codat Data API
  slug: codat-data-api
- description: The DatasetLogs API from Codat, for datasetlogs.
  name: Codat Dataset Logs API
  slug: codat-datasetlogs-api
- description: The DataStatus API from Codat, for datastatus.
  name: Codat Data Status API
  slug: codat-datastatus-api
- description: The DirectCosts API from Codat, for directcosts.
  name: Codat Direct Costs API
  slug: codat-directcosts-api
- description: The DirectIncomes API from Codat, for directincomes.
  name: Codat Direct Incomes API
  slug: codat-directincomes-api
- description: The DownstreamServicesStatus API from Codat, for downstreamservicesstatus.
  name: Codat Downstream Services Status API
  slug: codat-downstreamservicesstatus-api
- description: The Employees API from Codat, for employees.
  name: Codat Employees API
  slug: codat-employees-api
- description: The Files API from Codat, for files.
  name: Codat Files API
  slug: codat-files-api
- description: The Financials API from Codat, for financials.
  name: Codat Financials API
  slug: codat-financials-api
- description: The Info API from Codat, for info.
  name: Codat Info API
  slug: codat-info-api
- description: The Invoices API from Codat, for invoices.
  name: Codat Invoices API
  slug: codat-invoices-api
- description: The ItemReceipts API from Codat, for itemreceipts.
  name: Codat Item Receipts API
  slug: codat-itemreceipts-api
- description: The Items API from Codat, for items.
  name: Codat Items API
  slug: codat-items-api
- description: The Journals API from Codat, for journals.
  name: Codat Journals API
  slug: codat-journals-api
- description: The Payments API from Codat, for payments.
  name: Codat Payments API
  slug: codat-payments-api
- description: The Products API from Codat, for products.
  name: Codat Products API
  slug: codat-products-api
- description: The Profile API from Codat, for profile.
  name: Codat Profile API
  slug: codat-profile-api
- description: The Push API from Codat, for push.
  name: Codat Push API
  slug: codat-push-api
- description: The Reports API from Codat, for reports.
  name: Codat Reports API
  slug: codat-reports-api
- description: The Rules API from Codat, for rules.
  name: Codat Rules API
  slug: codat-rules-api
- description: The Suppliers API from Codat, for suppliers.
  name: Codat Suppliers API
  slug: codat-suppliers-api
- description: The TaxRates API from Codat, for taxrates.
  name: Codat Tax Rates API
  slug: codat-taxrates-api
- description: The TrackingCategories API from Codat, for trackingcategories.
  name: Codat Tracking Categories API
  slug: codat-trackingcategories-api
- description: The Transfers API from Codat, for transfers.
  name: Codat Transfers API
  slug: codat-transfers-api
- description: The WebJobsStatus API from Codat, for webjobsstatus.
  name: Codat Web Jobs Status API
  slug: codat-webjobsstatus-api
- baseURL: https://api.codat.io
  baseurl_source: declared
  description: Create new and manage existing data connections for a company.
  name: Codat Connections API
  slug: codat-connections-api
- baseURL: https://api.codat.io
  baseurl_source: declared
  description: The Data Types API from Codat — 3 operation(s) for data types.
  name: Codat Data Types API
  slug: codat-data-types-api
- baseURL: https://api.codat.io
  baseurl_source: declared
  description: The Journal Entries API from Codat — 3 operation(s) for journal entries.
  name: Codat Journal Entries API
  slug: codat-journal-entries-api
- baseURL: https://api.codat.io
  baseurl_source: declared
  description: The Payment Methods API from Codat — 2 operation(s) for payment methods.
  name: Codat Payment Methods API
  slug: codat-payment-methods-api
- baseURL: https://api.codat.io
  baseurl_source: declared
  description: The Purchase Orders API from Codat — 8 operation(s) for purchase orders.
  name: Codat Purchase Orders API
  slug: codat-purchase-orders-api
- baseURL: https://api.codat.io
  baseurl_source: declared
  description: The Sales Orders API from Codat — 2 operation(s) for sales orders.
  name: Codat Sales Orders API
  slug: codat-sales-orders-api
- baseURL: https://api.codat.io
  baseurl_source: declared
  description: Create new bank account transactions for a company's connections, and see previous operations.
  name: Codat Transactions API
  slug: codat-transactions-api
artifact_total: 643
asyncapis:
- description: ''
  name: Codat Webhooks
  slug: codat-webhooks
collections:
- collection_type: open
  name: Bank Feeds Account mapping API
  slug: open-codat-account-mapping-api
- collection_type: open
  name: Bank Feeds Account mapping Accounting bank data API
  slug: open-codat-accounting-bank-data-api
- collection_type: open
  name: Bank Feeds Account mapping Accounts payable API
  slug: open-codat-accounts-payable-api
- collection_type: open
  name: Bank Feeds Account mapping Accounts receivable API
  slug: open-codat-accounts-receivable-api
- collection_type: open
  name: Bank Feeds Account mapping Bank accounts API
  slug: open-codat-bank-accounts-api
- collection_type: open
  name: Bank Feeds
  slug: open-codat-bank-feeds
- collection_type: open
  name: Bank Feeds Account mapping Bank statements API
  slug: open-codat-bank-statements-api
- collection_type: open
  name: Bank Feeds Account mapping Companies API
  slug: open-codat-companies-api
- collection_type: open
  name: Bank Feeds Account mapping Company info API
  slug: open-codat-company-info-api
- collection_type: open
  name: Bank Feeds Account mapping Company information API
  slug: open-codat-company-information-api
- collection_type: open
  name: Bank Feeds Account mapping Connection management API
  slug: open-codat-connection-management-api
- collection_type: open
  name: Bank Feeds Account mapping Connections API
  slug: open-codat-connections-api
- collection_type: open
  name: Bank Feeds Account mapping Custom data type API
  slug: open-codat-custom-data-type-api
- collection_type: open
  name: Bank Feeds Account mapping Data integrity API
  slug: open-codat-data-integrity-api
- collection_type: open
  name: Bank Feeds Account mapping Excel reports API
  slug: open-codat-excel-reports-api
- collection_type: open
  name: Bank Feeds Account mapping File upload API
  slug: open-codat-file-upload-api
- collection_type: open
  name: Bank Feeds Account mapping Financial statements API
  slug: open-codat-financial-statements-api
- collection_type: open
  name: Bank Feeds Account mapping Financial summary API
  slug: open-codat-financial-summary-api
- collection_type: open
  name: Bank Feeds Account mapping Integrations API
  slug: open-codat-integrations-api
- collection_type: open
  name: Lending
  slug: open-codat-lending
- collection_type: open
  name: Bank Feeds Account mapping Liabilities API
  slug: open-codat-liabilities-api
- collection_type: open
  name: Bank Feeds Account mapping Loan writeback API
  slug: open-codat-loan-writeback-api
- collection_type: open
  name: Bank Feeds Account mapping Manage data API
  slug: open-codat-manage-data-api
- collection_type: open
  name: Bank Feeds Account mapping Manage reports API
  slug: open-codat-manage-reports-api
- collection_type: open
  name: Bank Feeds Account mapping Managed bank feeds API
  slug: open-codat-managed-bank-feeds-api
- collection_type: open
  name: Platform API
  slug: open-codat-platform
- collection_type: open
  name: Bank Feeds Account mapping Push data API
  slug: open-codat-push-data-api
- collection_type: open
  name: Bank Feeds Account mapping Read data API
  slug: open-codat-read-data-api
- collection_type: open
  name: Bank Feeds Account mapping Refresh data API
  slug: open-codat-refresh-data-api
- collection_type: open
  name: Bank Feeds Account mapping Sales API
  slug: open-codat-sales-api
- collection_type: open
  name: Bank Feeds Account mapping Settings API
  slug: open-codat-settings-api
- collection_type: open
  name: Bank Feeds Account mapping Source accounts API
  slug: open-codat-source-accounts-api
- collection_type: open
  name: Bank Feeds Account mapping Supplemental data API
  slug: open-codat-supplemental-data-api
- collection_type: open
  name: Bank Feeds Account mapping Transactions API
  slug: open-codat-transactions-api
- collection_type: open
  name: Bank Feeds Account mapping Webhooks API
  slug: open-codat-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/codat/rules/codat-rules.yml
  title: ''
  type: Spectral
  url: rules/codat-rules.yml
- group: design
  href: https://artifacts.apis.io/codat/rules/codat-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/codat-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/codat/json-ld/codat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codat-context.jsonld
- group: design
  href: https://artifacts.apis.io/codat/vocabulary/codat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codat/asyncapi/codat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/codat-webhooks.yml
- group: design
  href: https://artifacts.apis.io/codat/data-model/codat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codat-data-model.yml
- group: operate
  href: https://artifacts.apis.io/codat/changelog/codat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codat-changelog.yml
- group: design
  href: https://artifacts.apis.io/codat/errors/codat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codat-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/codat/llms/codat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codat-llms.txt
- group: agent
  href: https://artifacts.apis.io/codat/well-known/codat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codat-well-known.yml
- group: other
  href: https://artifacts.apis.io/codat/hosts/codat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codat-hosts.yml
- group: build
  href: https://artifacts.apis.io/codat/integrations/codat-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codat-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codat/vendors/codat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codat-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.codat.io/
- group: operate
  title: ''
  type: Support
  url: https://help.codat.io/
- group: auth
  title: ''
  type: Security
  url: https://codat.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codat.io/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/codat/scopes/codat-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/codat-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/codat/plans/codat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/codat/rate-limits/codat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codat/finops/codat-finops.yml
  title: ''
  type: FinOps
  url: finops/codat-finops.yml
- group: company
  title: ''
  type: Website
  url: https://codat.io/
- group: other
  href: https://artifacts.apis.io/codat/capabilities/codat-capability-edges.yml
  title: Codat Business Capability Map
  type: CapabilityMap
  url: capabilities/codat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codat/agentic-access/codat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/codat/security/codat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/codat/authentication/codat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codat-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codat-limited
- group: start
  title: ''
  type: Portal
  url: https://app.codat.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codat.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codat.io/get-started/first-steps
- group: build
  title: ''
  type: SDKs
  url: https://docs.codat.io/get-started/libraries
- group: docs
  title: ''
  type: OpenAPI Source
  url: https://github.com/codatio/oas
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codatio
- group: company
  title: ''
  type: Blog
  url: https://codat.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.codat.io/updates
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codat.io
- group: start
  title: ''
  type: Signup
  url: https://codat.io/start-building/
- group: company
  title: ''
  type: About
  url: https://codat.io/about/
- group: commercial
  title: ''
  type: Legal
  url: https://legal.codat.io/
- group: build
  title: ''
  type: TypeScript SDK
  url: https://github.com/codatio/client-sdk-typescript
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/codatio/client-sdk-python
- group: build
  title: ''
  type: C# SDK
  url: https://github.com/codatio/client-sdk-csharp
- group: build
  title: ''
  type: Go SDK
  url: https://github.com/codatio/client-sdk-go
- group: build
  title: ''
  type: Java SDK
  url: https://github.com/codatio/client-sdk-java
- group: agent
  title: ''
  type: LlmsText
  url: https://codat.io/llms.txt
created: '2026-03-03'
description: Codat provides a unified API platform that enables businesses to access and integrate financial data from accounting, ERP, banking, and payment systems. It powers fintech applications, commercial banking advisory services, and offers data aggregation, analytics, and automation for SMBs and enterprises alike, supporting a wide range of use cases across spend insights, bill pay, and cash flow management.
examples:
- key_count: 6
  name: Codat Configure Custom Data Type Example
  slug: codat-configure-custom-data-type-example
- key_count: 6
  name: Codat Configure Supplemental Data Example
  slug: codat-configure-supplemental-data-example
- key_count: 6
  name: Codat Create Api Key Example
  slug: codat-create-api-key-example
- key_count: 6
  name: Codat Create Bank Account Mapping Example
  slug: codat-create-bank-account-mapping-example
- key_count: 6
  name: Codat Create Bank Transactions Example
  slug: codat-create-bank-transactions-example
- key_count: 6
  name: Codat Create Company Example
  slug: codat-create-company-example
- key_count: 6
  name: Codat Create Connection Example
  slug: codat-create-connection-example
- key_count: 6
  name: Codat Create Direct Cost Example
  slug: codat-create-direct-cost-example
- key_count: 6
  name: Codat Create Payment Example
  slug: codat-create-payment-example
- key_count: 6
  name: Codat Create Source Account Example
  slug: codat-create-source-account-example
- key_count: 6
  name: Codat Create Supplier Example
  slug: codat-create-supplier-example
- key_count: 6
  name: Codat Create Transfer Example
  slug: codat-create-transfer-example
- key_count: 6
  name: Codat Create Webhook Consumer Example
  slug: codat-create-webhook-consumer-example
- key_count: 6
  name: Codat Get Accounting Account Example
  slug: codat-get-accounting-account-example
- key_count: 6
  name: Codat Get Accounting Account Transaction Example
  slug: codat-get-accounting-account-transaction-example
- key_count: 6
  name: Codat Get Accounting Aged Creditors Report Example
  slug: codat-get-accounting-aged-creditors-report-example
- key_count: 6
  name: Codat Get Accounting Aged Debtors Report Example
  slug: codat-get-accounting-aged-debtors-report-example
- key_count: 6
  name: Codat Get Accounting Balance Sheet Example
  slug: codat-get-accounting-balance-sheet-example
- key_count: 6
  name: Codat Get Accounting Bank Account Example
  slug: codat-get-accounting-bank-account-example
- key_count: 6
  name: Codat Get Accounting Bill Credit Note Example
  slug: codat-get-accounting-bill-credit-note-example
- key_count: 6
  name: Codat Get Accounting Bill Example
  slug: codat-get-accounting-bill-example
- key_count: 6
  name: Codat Get Accounting Bill Payment Example
  slug: codat-get-accounting-bill-payment-example
- key_count: 6
  name: Codat Get Accounting Cash Flow Statement Example
  slug: codat-get-accounting-cash-flow-statement-example
- key_count: 6
  name: Codat Get Accounting Credit Note Example
  slug: codat-get-accounting-credit-note-example
- key_count: 6
  name: Codat Get Accounting Customer Example
  slug: codat-get-accounting-customer-example
- key_count: 6
  name: Codat Get Accounting Direct Cost Example
  slug: codat-get-accounting-direct-cost-example
- key_count: 6
  name: Codat Get Accounting Direct Income Example
  slug: codat-get-accounting-direct-income-example
- key_count: 6
  name: Codat Get Accounting Invoice Example
  slug: codat-get-accounting-invoice-example
- key_count: 6
  name: Codat Get Accounting Journal Entry Example
  slug: codat-get-accounting-journal-entry-example
- key_count: 6
  name: Codat Get Accounting Journal Example
  slug: codat-get-accounting-journal-example
- key_count: 6
  name: Codat Get Accounting Payment Example
  slug: codat-get-accounting-payment-example
- key_count: 6
  name: Codat Get Accounting Profile Example
  slug: codat-get-accounting-profile-example
- key_count: 6
  name: Codat Get Accounting Profit And Loss Example
  slug: codat-get-accounting-profit-and-loss-example
- key_count: 6
  name: Codat Get Accounting Supplier Example
  slug: codat-get-accounting-supplier-example
- key_count: 6
  name: Codat Get Accounting Transfer Example
  slug: codat-get-accounting-transfer-example
- key_count: 6
  name: Codat Get Bank Account Mapping Example
  slug: codat-get-bank-account-mapping-example
- key_count: 6
  name: Codat Get Banking Account Example
  slug: codat-get-banking-account-example
- key_count: 6
  name: Codat Get Banking Transaction Category Example
  slug: codat-get-banking-transaction-category-example
- key_count: 6
  name: Codat Get Banking Transaction Example
  slug: codat-get-banking-transaction-example
- key_count: 6
  name: Codat Get Categorized Balance Sheet Statement Example
  slug: codat-get-categorized-balance-sheet-statement-example
- key_count: 6
  name: Codat Get Categorized Bank Statement Transactions Example
  slug: codat-get-categorized-bank-statement-transactions-example
- key_count: 6
  name: Codat Get Categorized Profit And Loss Statement Example
  slug: codat-get-categorized-profit-and-loss-statement-example
- key_count: 6
  name: Codat Get Commerce Customer Example
  slug: codat-get-commerce-customer-example
- key_count: 6
  name: Codat Get Commerce Customer Retention Metrics Example
  slug: codat-get-commerce-customer-retention-metrics-example
- key_count: 6
  name: Codat Get Commerce Dispute Example
  slug: codat-get-commerce-dispute-example
- key_count: 6
  name: Codat Get Commerce Lifetime Value Metrics Example
  slug: codat-get-commerce-lifetime-value-metrics-example
- key_count: 6
  name: Codat Get Commerce Location Example
  slug: codat-get-commerce-location-example
- key_count: 6
  name: Codat Get Commerce Order Example
  slug: codat-get-commerce-order-example
- key_count: 6
  name: Codat Get Commerce Orders Report Example
  slug: codat-get-commerce-orders-report-example
- key_count: 6
  name: Codat Get Commerce Payment Example
  slug: codat-get-commerce-payment-example
- key_count: 6
  name: Codat Get Commerce Payment Method Example
  slug: codat-get-commerce-payment-method-example
- key_count: 6
  name: Codat Get Commerce Product Category Example
  slug: codat-get-commerce-product-category-example
- key_count: 6
  name: Codat Get Commerce Product Example
  slug: codat-get-commerce-product-example
- key_count: 6
  name: Codat Get Commerce Profile Example
  slug: codat-get-commerce-profile-example
- key_count: 6
  name: Codat Get Commerce Refunds Report Example
  slug: codat-get-commerce-refunds-report-example
- key_count: 6
  name: Codat Get Commerce Revenue Metrics Example
  slug: codat-get-commerce-revenue-metrics-example
- key_count: 6
  name: Codat Get Commerce Transaction Example
  slug: codat-get-commerce-transaction-example
- key_count: 6
  name: Codat Get Company Access Token Example
  slug: codat-get-company-access-token-example
- key_count: 6
  name: Codat Get Company Data Status Example
  slug: codat-get-company-data-status-example
- key_count: 6
  name: Codat Get Company Example
  slug: codat-get-company-example
- key_count: 6
  name: Codat Get Company Syncsettings Example
  slug: codat-get-company-syncsettings-example
- key_count: 6
  name: Codat Get Connection Example
  slug: codat-get-connection-example
- key_count: 6
  name: Codat Get Connection Management Access Token Example
  slug: codat-get-connection-management-access-token-example
- key_count: 6
  name: Codat Get Create Bankaccounts Model Example
  slug: codat-get-create-bankaccounts-model-example
- key_count: 6
  name: Codat Get Create Chartofaccounts Model Example
  slug: codat-get-create-chartofaccounts-model-example
- key_count: 6
  name: Codat Get Create Directcosts Model Example
  slug: codat-get-create-directcosts-model-example
- key_count: 6
  name: Codat Get Create Payment Model Example
  slug: codat-get-create-payment-model-example
- key_count: 6
  name: Codat Get Create Transfers Model Example
  slug: codat-get-create-transfers-model-example
- key_count: 6
  name: Codat Get Create Update Bankaccounts Model Example
  slug: codat-get-create-update-bankaccounts-model-example
- key_count: 6
  name: Codat Get Create Update Suppliers Model Example
  slug: codat-get-create-update-suppliers-model-example
- key_count: 6
  name: Codat Get Data Status Example
  slug: codat-get-data-status-example
- key_count: 6
  name: Codat Get Financial Summary Example
  slug: codat-get-financial-summary-example
- key_count: 6
  name: Codat Get Profile Syncsettings Example
  slug: codat-get-profile-syncsettings-example
- key_count: 6
  name: Codat Get Read Validation Results Example
  slug: codat-get-read-validation-results-example
- key_count: 6
  name: Codat List Accounting Account Transactions Example
  slug: codat-list-accounting-account-transactions-example
- key_count: 6
  name: Codat List Accounting Accounts Example
  slug: codat-list-accounting-accounts-example
- key_count: 6
  name: Codat List Accounting Bank Account Transactions Example
  slug: codat-list-accounting-bank-account-transactions-example
- key_count: 6
  name: Codat List Accounting Bank Accounts Example
  slug: codat-list-accounting-bank-accounts-example
- key_count: 6
  name: Codat List Accounting Bill Credit Notes Example
  slug: codat-list-accounting-bill-credit-notes-example
- key_count: 6
  name: Codat List Accounting Bill Payments Example
  slug: codat-list-accounting-bill-payments-example
- key_count: 6
  name: Codat List Accounting Bills Example
  slug: codat-list-accounting-bills-example
- key_count: 6
  name: Codat List Accounting Credit Notes Example
  slug: codat-list-accounting-credit-notes-example
- key_count: 6
  name: Codat List Accounting Customers Example
  slug: codat-list-accounting-customers-example
- key_count: 6
  name: Codat List Accounting Direct Costs Example
  slug: codat-list-accounting-direct-costs-example
- key_count: 6
  name: Codat List Accounting Direct Incomes Example
  slug: codat-list-accounting-direct-incomes-example
- key_count: 6
  name: Codat List Accounting Invoices Example
  slug: codat-list-accounting-invoices-example
- key_count: 6
  name: Codat List Accounting Journal Entries Example
  slug: codat-list-accounting-journal-entries-example
- key_count: 6
  name: Codat List Accounting Journals Example
  slug: codat-list-accounting-journals-example
- key_count: 6
  name: Codat List Accounting Payments Example
  slug: codat-list-accounting-payments-example
- key_count: 6
  name: Codat List Accounting Suppliers Example
  slug: codat-list-accounting-suppliers-example
- key_count: 6
  name: Codat List Accounting Transfers Example
  slug: codat-list-accounting-transfers-example
- key_count: 6
  name: Codat List Api Keys Example
  slug: codat-list-api-keys-example
- key_count: 6
  name: Codat List Bank Accounts Example
  slug: codat-list-bank-accounts-example
- key_count: 6
  name: Codat List Banking Account Balances Example
  slug: codat-list-banking-account-balances-example
- key_count: 6
  name: Codat List Banking Accounts Example
  slug: codat-list-banking-accounts-example
- key_count: 6
  name: Codat List Banking Transaction Categories Example
  slug: codat-list-banking-transaction-categories-example
- key_count: 6
  name: Codat List Banking Transactions Example
  slug: codat-list-banking-transactions-example
- key_count: 6
  name: Codat List Categorized Bank Statement Accounts Example
  slug: codat-list-categorized-bank-statement-accounts-example
- key_count: 6
  name: Codat List Commerce Customers Example
  slug: codat-list-commerce-customers-example
- key_count: 6
  name: Codat List Commerce Disputes Example
  slug: codat-list-commerce-disputes-example
- key_count: 6
  name: Codat List Commerce Locations Example
  slug: codat-list-commerce-locations-example
- key_count: 6
  name: Codat List Commerce Orders Example
  slug: codat-list-commerce-orders-example
- key_count: 6
  name: Codat List Commerce Payment Methods Example
  slug: codat-list-commerce-payment-methods-example
- key_count: 6
  name: Codat List Commerce Payments Example
  slug: codat-list-commerce-payments-example
- key_count: 6
  name: Codat List Commerce Product Categories Example
  slug: codat-list-commerce-product-categories-example
- key_count: 6
  name: Codat List Commerce Products Example
  slug: codat-list-commerce-products-example
- key_count: 6
  name: Codat List Commerce Transactions Example
  slug: codat-list-commerce-transactions-example
- key_count: 6
  name: Codat List Companies Example
  slug: codat-list-companies-example
- key_count: 6
  name: Codat List Connections Example
  slug: codat-list-connections-example
- key_count: 6
  name: Codat List Pull Operations Example
  slug: codat-list-pull-operations-example
- key_count: 6
  name: Codat List Reconciled Invoices Example
  slug: codat-list-reconciled-invoices-example
- key_count: 6
  name: Codat List Reports Example
  slug: codat-list-reports-example
- key_count: 6
  name: Codat List Webhook Consumers Example
  slug: codat-list-webhook-consumers-example
- key_count: 6
  name: Codat Refresh Product Data Example
  slug: codat-refresh-product-data-example
- key_count: 6
  name: Codat Replace Company Example
  slug: codat-replace-company-example
- key_count: 6
  name: Codat Rotate Zapier Key Example
  slug: codat-rotate-zapier-key-example
- key_count: 6
  name: Codat Unlink Connection Example
  slug: codat-unlink-connection-example
- key_count: 6
  name: Codat Update Company Example
  slug: codat-update-company-example
finops:
- has_sources: true
  method: generated
  name: Codat Finops
  primary_unit: connected-company-month
  service_category: Unified API
  slug: codat-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/codat.png
json_schemas:
- name: Account categories updated webhook
  property_count: 9
  slug: codat-accountcategoriesupdatedwebhook
- name: 'Accounting: Account'
  property_count: 2
  slug: codat-accounting-account
- name: 'Accounting: Account transaction'
  property_count: 11
  slug: codat-accounting-account-transaction
- name: 'Accounting: Accounts'
  property_count: 5
  slug: codat-accounting-accounts
- name: 'Accounting: Aged creditors report'
  property_count: 3
  slug: codat-accounting-aged-creditor-report
- name: 'Accounting: Aged debtors report'
  property_count: 3
  slug: codat-accounting-aged-debtor-report
- name: 'Accounting: Attachment'
  property_count: 6
  slug: codat-accounting-attachment
- name: 'Accounting: Balance sheet'
  property_count: 4
  slug: codat-accounting-balance-sheet
- name: 'Accounting: Bank account'
  property_count: 3
  slug: codat-accounting-bank-account
- name: 'Accounting: Bank accounts'
  property_count: 5
  slug: codat-accounting-bank-accounts
- name: 'Accounting: Accounting bank transactions'
  property_count: 5
  slug: codat-accounting-bank-transactions
- name: 'Accounting: Bill credit note'
  property_count: 21
  slug: codat-accounting-bill-credit-note
- name: 'Accounting: Bill payment'
  property_count: 13
  slug: codat-accounting-bill-payment
- name: 'Accounting: Bill'
  property_count: 19
  slug: codat-accounting-bill
- name: 'Accounting: Cash flow statement'
  property_count: 6
  slug: codat-accounting-cash-flow-statement
- name: 'Accounting: Company information'
  property_count: 14
  slug: codat-accounting-company-info
- name: 'Accounting: Credit note'
  property_count: 22
  slug: codat-accounting-credit-note
- name: 'Accounting: Direct cost'
  property_count: 2
  slug: codat-accounting-direct-cost
- name: 'Accounting: Direct income'
  property_count: 14
  slug: codat-accounting-direct-income
- name: 'Accounting: Invoice'
  property_count: 24
  slug: codat-accounting-invoice
- name: 'Accounting: Journal entry'
  property_count: 10
  slug: codat-accounting-journal-entry
- name: 'Accounting: Journal'
  property_count: 2
  slug: codat-accounting-journal
- name: 'Accounting: Payment'
  property_count: 13
  slug: codat-accounting-payment
- name: 'Accounting: Profit and loss report'
  property_count: 5
  slug: codat-accounting-profit-and-loss-report
- name: 'Accounting: Supplier'
  property_count: 12
  slug: codat-accounting-supplier
- name: 'Accounting: Account'
  property_count: 2
  slug: codat-accountingaccount
- name: 'Accounting: Accounts'
  property_count: 1
  slug: codat-accountingaccounts
- name: 'Accounting: Account transaction'
  property_count: 11
  slug: codat-accountingaccounttransaction
- name: 'Accounting: Account transactions'
  property_count: 1
  slug: codat-accountingaccounttransactions
- name: 'Accounting: Address'
  property_count: 7
  slug: codat-accountingaddress
- name: 'Accounting: Aged creditors report'
  property_count: 3
  slug: codat-accountingagedcreditorreport
- name: 'Accounting: Aged debtors report'
  property_count: 3
  slug: codat-accountingageddebtorreport
- name: 'Accounting: Attachment'
  property_count: 6
  slug: codat-accountingattachment
- name: 'Accounting: Balance sheet'
  property_count: 4
  slug: codat-accountingbalancesheet
- name: 'Accounting: Bank account'
  property_count: 3
  slug: codat-accountingbankaccount
- name: 'Accounting: Bank accounts'
  property_count: 1
  slug: codat-accountingbankaccounts
- name: Bank Account Type
  property_count: 0
  slug: codat-accountingbankaccounttype
- name: 'Accounting: Bank account transaction'
  property_count: 8
  slug: codat-accountingbanktransaction
- name: 'Accounting: Accounting bank transactions'
  property_count: 1
  slug: codat-accountingbanktransactions
- name: 'Accounting: Bill'
  property_count: 19
  slug: codat-accountingbill
- name: 'Accounting: Bill credit note'
  property_count: 21
  slug: codat-accountingbillcreditnote
- name: 'Accounting: Bill credit notes'
  property_count: 1
  slug: codat-accountingbillcreditnotes
- name: 'Accounting: Bill payment'
  property_count: 13
  slug: codat-accountingbillpayment
- name: 'Accounting: Bill payments'
  property_count: 1
  slug: codat-accountingbillpayments
- name: 'Accounting: Bills'
  property_count: 1
  slug: codat-accountingbills
- name: 'Accounting: Cash flow statement'
  property_count: 6
  slug: codat-accountingcashflowstatement
- name: 'Accounting: Company information'
  property_count: 14
  slug: codat-accountingcompanyinfo
- name: 'Accounting: Create account response'
  property_count: 1
  slug: codat-accountingcreateaccountresponse
- name: 'Accounting: Create bank account response'
  property_count: 1
  slug: codat-accountingcreatebankaccountresponse
- name: 'Accounting: Create bank account transactions'
  property_count: 2
  slug: codat-accountingcreatebanktransactions
- name: 'Accounting: Create/update bank transaction response'
  property_count: 1
  slug: codat-accountingcreatebanktransactionsresponse
- name: 'Accounting: Create direct cost response'
  property_count: 1
  slug: codat-accountingcreatedirectcostresponse
- name: 'Accounting: Create payment response'
  property_count: 1
  slug: codat-accountingcreatepaymentresponse
- name: 'Accounting: Create supplier response'
  property_count: 1
  slug: codat-accountingcreatesupplierresponse
- name: 'Accounting: Create transfer response'
  property_count: 1
  slug: codat-accountingcreatetransferresponse
- name: 'Accounting: Credit note'
  property_count: 22
  slug: codat-accountingcreditnote
- name: 'Accounting: Credit notes'
  property_count: 1
  slug: codat-accountingcreditnotes
- name: 'Accounting: Customer'
  property_count: 13
  slug: codat-accountingcustomer
- name: 'Accounting: Customers'
  property_count: 1
  slug: codat-accountingcustomers
- name: 'Accounting: Direct cost'
  property_count: 2
  slug: codat-accountingdirectcost
- name: 'Accounting: Direct costs'
  property_count: 1
  slug: codat-accountingdirectcosts
- name: 'Accounting: Direct income'
  property_count: 14
  slug: codat-accountingdirectincome
- name: 'Accounting: Direct incomes'
  property_count: 1
  slug: codat-accountingdirectincomes
- name: 'Accounting: Invoice'
  property_count: 24
  slug: codat-accountinginvoice
- name: 'Accounting: Invoices'
  property_count: 1
  slug: codat-accountinginvoices
- name: 'Accounting: Journal'
  property_count: 2
  slug: codat-accountingjournal
- name: 'Accounting: Journal entries'
  property_count: 1
  slug: codat-accountingjournalentries
- name: 'Accounting: Journal entry'
  property_count: 10
  slug: codat-accountingjournalentry
- name: 'Accounting: Journals'
  property_count: 1
  slug: codat-accountingjournals
- name: 'Accounting: Payment'
  property_count: 13
  slug: codat-accountingpayment
- name: 'Accounting: Payment allocation'
  property_count: 2
  slug: codat-accountingpaymentallocation
- name: 'Accounting: Payment method'
  property_count: 5
  slug: codat-accountingpaymentmethod
- name: 'Accounting: Payments'
  property_count: 1
  slug: codat-accountingpayments
- name: 'Accounting: Profit and loss report'
  property_count: 5
  slug: codat-accountingprofitandlossreport
- name: Record reference
  property_count: 2
  slug: codat-accountingrecordref
- name: 'Accounting: Supplier'
  property_count: 12
  slug: codat-accountingsupplier
- name: Suppliers
  property_count: 1
  slug: codat-accountingsuppliers
- name: 'Accounting: Tracking category'
  property_count: 6
  slug: codat-accountingtrackingcategory
- name: 'Accounting: Transfer'
  property_count: 11
  slug: codat-accountingtransfer
- name: 'Accounting: Transfers'
  property_count: 1
  slug: codat-accountingtransfers
- name: Tracking
  property_count: 5
  slug: codat-accountspayabletracking
- name: Tracking
  property_count: 6
  slug: codat-accountsreceivabletracking
- name: 'Accounting: Aged currency outstanding'
  property_count: 2
  slug: codat-agedcurrencyoutstanding
- name: API key details
  property_count: 4
  slug: codat-api-key-details
- name: API key details
  property_count: 4
  slug: codat-apikeydetails
- name: API keys
  property_count: 1
  slug: codat-apikeys
- name: Attachments
  property_count: 1
  slug: codat-attachments
- name: Bank Account Credentials
  property_count: 2
  slug: codat-bank-account-credentials
- name: 'Accounting: Bank accounts'
  property_count: 1
  slug: codat-bank-accounts
- name: Bank feed account mapping response
  property_count: 4
  slug: codat-bank-feed-account-mapping-response
- name: Bank feed account mapping
  property_count: 3
  slug: codat-bank-feed-account-mapping
- name: Bank Account Credentials
  property_count: 2
  slug: codat-bankaccountcredentials
- name: 'Accounting: Bank accounts'
  property_count: 1
  slug: codat-bankaccounts
- name: Bank feed account mapping
  property_count: 3
  slug: codat-bankfeedaccountmapping
- name: Bank feed account mapping response
  property_count: 4
  slug: codat-bankfeedaccountmappingresponse
- name: Bank feed account mapping
  property_count: 3
  slug: codat-bankfeedbankaccountmapping
- name: Bank feed account mapping response
  property_count: 4
  slug: codat-bankfeedbankaccountmappingresponse
- name: Bank feed mapping
  property_count: 10
  slug: codat-bankfeedmapping
- name: 'Banking: Bank account'
  property_count: 9
  slug: codat-banking-account
- name: 'Banking: Transaction'
  property_count: 10
  slug: codat-banking-transaction
- name: 'Banking: Bank account'
  property_count: 9
  slug: codat-bankingaccount
- name: 'Banking: Account balance'
  property_count: 3
  slug: codat-bankingaccountbalance
- name: 'Banking: Account balances'
  property_count: 1
  slug: codat-bankingaccountbalances
- name: 'Banking: Bank accounts'
  property_count: 1
  slug: codat-bankingaccounts
- name: 'Banking: Transaction'
  property_count: 10
  slug: codat-bankingtransaction
- name: 'Banking: Transaction categories'
  property_count: 1
  slug: codat-bankingtransactioncategories
- name: 'Banking: Transaction category'
  property_count: 5
  slug: codat-bankingtransactioncategory
- name: 'Banking: Transactions'
  property_count: 1
  slug: codat-bankingtransactions
- name: Banking data upload settings
  property_count: 3
  slug: codat-bankstatementuploadconfiguration
- name: Bank transactions
  property_count: 0
  slug: codat-banktransactions
- name: Branding
  property_count: 3
  slug: codat-branding
- name: Categorized bank statement accounts
  property_count: 5
  slug: codat-categorized-bank-statement-accounts
- name: Categorized bank statement transactions
  property_count: 5
  slug: codat-categorized-bank-statement-transactions
- name: Categorized bank statement accounts
  property_count: 1
  slug: codat-categorizedbankstatementaccounts
- name: Categorized bank statement transactions
  property_count: 1
  slug: codat-categorizedbankstatementtransactions
- name: Client ID
  property_count: 0
  slug: codat-clientid
- name: Client rate limit webhook
  property_count: 4
  slug: codat-clientratelimitwebhook
- name: Codat.Assess.DataContracts.Financials.Statements.EnhancedFinancialStatement
  property_count: 2
  slug: codat-codat-assess-data-contracts-financials-statements-enhanced-financial-statement
- name: Codat.Assess.DataContracts.Loans.LoanTransactionsReport
  property_count: 2
  slug: codat-codat-assess-data-contracts-loans-loan-transactions-report
- name: Codat.Clients.Api.Client.Contract.ClientProduct
  property_count: 8
  slug: codat-codat-clients-api-client-contract-client-product
- name: Codat.Clients.Api.Client.Contract.ClientSyncSettings
  property_count: 3
  slug: codat-codat-clients-api-client-contract-client-sync-settings
- name: Codat.Clients.Api.Client.Contract.Parameters.UpdateClientProduct
  property_count: 2
  slug: codat-codat-clients-api-client-contract-parameters-update-client-product
- name: Codat.Clients.Api.Client.Contract.ProductIntegrationSupport
  property_count: 3
  slug: codat-codat-clients-api-client-contract-product-integration-support
- name: Codat.Clients.Api.Client.Contract.ProductSettingWithValue
  property_count: 12
  slug: codat-codat-clients-api-client-contract-product-setting-with-value
- name: Codat.DataContracts.Datasets.AccountPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-account-paged-response
- name: Codat.DataContracts.Datasets.AccountPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-account-push-operation
- name: Codat.DataContracts.Datasets.Account
  property_count: 16
  slug: codat-codat-data-contracts-datasets-account
- name: Codat.DataContracts.Datasets.AccountTransactionPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-account-transaction-paged-response
- name: Codat.DataContracts.Datasets.AccountTransaction
  property_count: 13
  slug: codat-codat-data-contracts-datasets-account-transaction
- name: Codat.DataContracts.Datasets.AgedCreditorOutstandingICollectionReport
  property_count: 3
  slug: codat-codat-data-contracts-datasets-aged-creditor-outstanding-icollection-report
- name: Codat.DataContracts.Datasets.AgedDebtorOutstandingICollectionReport
  property_count: 3
  slug: codat-codat-data-contracts-datasets-aged-debtor-outstanding-icollection-report
- name: Codat.DataContracts.Datasets.AttachmentsDataset_Attachment
  property_count: 8
  slug: codat-codat-data-contracts-datasets-attachments-dataset-attachment
- name: Codat.DataContracts.Datasets.AttachmentsDataset
  property_count: 1
  slug: codat-codat-data-contracts-datasets-attachments-dataset
- name: Codat.DataContracts.Datasets.Banking.AccountBalancePagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-banking-account-balance-paged-response
- name: Codat.DataContracts.Datasets.Banking.AccountPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-banking-account-paged-response
- name: Codat.DataContracts.Datasets.Banking.Account
  property_count: 11
  slug: codat-codat-data-contracts-datasets-banking-account
- name: Codat.DataContracts.Datasets.Banking.TransactionCategoryPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-banking-transaction-category-paged-response
- name: Codat.DataContracts.Datasets.Banking.TransactionCategory
  property_count: 7
  slug: codat-codat-data-contracts-datasets-banking-transaction-category
- name: Codat.DataContracts.Datasets.Banking.TransactionPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-banking-transaction-paged-response
- name: Codat.DataContracts.Datasets.Banking.Transaction
  property_count: 12
  slug: codat-codat-data-contracts-datasets-banking-transaction
- name: Codat.DataContracts.Datasets.BillCreditNotePagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-bill-credit-note-paged-response
- name: Codat.DataContracts.Datasets.BillCreditNotePushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-bill-credit-note-push-operation
- name: Codat.DataContracts.Datasets.BillCreditNote
  property_count: 23
  slug: codat-codat-data-contracts-datasets-bill-credit-note
- name: Codat.DataContracts.Datasets.BillPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-bill-paged-response
- name: Codat.DataContracts.Datasets.BillPaymentPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-bill-payment-paged-response
- name: Codat.DataContracts.Datasets.BillPaymentPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-bill-payment-push-operation
- name: Codat.DataContracts.Datasets.BillPayment
  property_count: 15
  slug: codat-codat-data-contracts-datasets-bill-payment
- name: Codat.DataContracts.Datasets.BillPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-bill-push-operation
- name: Codat.DataContracts.Datasets.Bill
  property_count: 21
  slug: codat-codat-data-contracts-datasets-bill
- name: Codat.DataContracts.Datasets.Commerce.CompanyInfo
  property_count: 13
  slug: codat-codat-data-contracts-datasets-commerce-company-info
- name: Codat.DataContracts.Datasets.Commerce.CustomerPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-customer-paged-response
- name: Codat.DataContracts.Datasets.Commerce.Customer
  property_count: 10
  slug: codat-codat-data-contracts-datasets-commerce-customer
- name: Codat.DataContracts.Datasets.Commerce.DisputePagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-dispute-paged-response
- name: Codat.DataContracts.Datasets.Commerce.Dispute
  property_count: 10
  slug: codat-codat-data-contracts-datasets-commerce-dispute
- name: Codat.DataContracts.Datasets.Commerce.LocationPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-location-paged-response
- name: Codat.DataContracts.Datasets.Commerce.Location
  property_count: 6
  slug: codat-codat-data-contracts-datasets-commerce-location
- name: Codat.DataContracts.Datasets.Commerce.OrderPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-order-paged-response
- name: Codat.DataContracts.Datasets.Commerce.Order
  property_count: 19
  slug: codat-codat-data-contracts-datasets-commerce-order
- name: Codat.DataContracts.Datasets.Commerce.PaymentMethodPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-payment-method-paged-response
- name: Codat.DataContracts.Datasets.Commerce.PaymentMethod
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-payment-method
- name: Codat.DataContracts.Datasets.Commerce.PaymentPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-payment-paged-response
- name: Codat.DataContracts.Datasets.Commerce.ProductCategoryPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-product-category-paged-response
- name: Codat.DataContracts.Datasets.Commerce.ProductCategory
  property_count: 6
  slug: codat-codat-data-contracts-datasets-commerce-product-category
- name: Codat.DataContracts.Datasets.Commerce.ProductPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-product-paged-response
- name: Codat.DataContracts.Datasets.Commerce.Product
  property_count: 12
  slug: codat-codat-data-contracts-datasets-commerce-product
- name: Codat.DataContracts.Datasets.Commerce.TransactionPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-commerce-transaction-paged-response
- name: Codat.DataContracts.Datasets.Commerce.Transaction
  property_count: 10
  slug: codat-codat-data-contracts-datasets-commerce-transaction
- name: Codat.DataContracts.Datasets.CompanyDataset
  property_count: 15
  slug: codat-codat-data-contracts-datasets-company-dataset
- name: Codat.DataContracts.Datasets.CreditNotePagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-credit-note-paged-response
- name: Codat.DataContracts.Datasets.CreditNotePushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-credit-note-push-operation
- name: Codat.DataContracts.Datasets.CreditNote
  property_count: 24
  slug: codat-codat-data-contracts-datasets-credit-note
- name: Codat.DataContracts.Datasets.CustomerPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-customer-paged-response
- name: Codat.DataContracts.Datasets.CustomerPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-customer-push-operation
- name: Codat.DataContracts.Datasets.Customer
  property_count: 15
  slug: codat-codat-data-contracts-datasets-customer
- name: Codat.DataContracts.Datasets.DirectCostPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-direct-cost-paged-response
- name: Codat.DataContracts.Datasets.DirectCostPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-direct-cost-push-operation
- name: Codat.DataContracts.Datasets.DirectCost
  property_count: 16
  slug: codat-codat-data-contracts-datasets-direct-cost
- name: Codat.DataContracts.Datasets.DirectIncomePagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-direct-income-paged-response
- name: Codat.DataContracts.Datasets.DirectIncomePushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-direct-income-push-operation
- name: Codat.DataContracts.Datasets.DirectIncome
  property_count: 16
  slug: codat-codat-data-contracts-datasets-direct-income
- name: Codat.DataContracts.Datasets.EmployeePagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-employee-paged-response
- name: Codat.DataContracts.Datasets.Employee
  property_count: 9
  slug: codat-codat-data-contracts-datasets-employee
- name: Codat.DataContracts.Datasets.InvoicePagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-invoice-paged-response
- name: Codat.DataContracts.Datasets.InvoicePushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-invoice-push-operation
- name: Codat.DataContracts.Datasets.Invoice
  property_count: 26
  slug: codat-codat-data-contracts-datasets-invoice
- name: Codat.DataContracts.Datasets.ItemPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-item-paged-response
- name: Codat.DataContracts.Datasets.ItemPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-item-push-operation
- name: Codat.DataContracts.Datasets.ItemReceiptPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-item-receipt-paged-response
- name: Codat.DataContracts.Datasets.ItemReceipt
  property_count: 16
  slug: codat-codat-data-contracts-datasets-item-receipt
- name: Codat.DataContracts.Datasets.Item
  property_count: 13
  slug: codat-codat-data-contracts-datasets-item
- name: Codat.DataContracts.Datasets.JournalPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-journal-paged-response
- name: Codat.DataContracts.Datasets.JournalPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-journal-push-operation
- name: Codat.DataContracts.Datasets.Journal
  property_count: 11
  slug: codat-codat-data-contracts-datasets-journal
- name: Codat.DataContracts.Datasets.PaymentPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-payment-paged-response
- name: Codat.DataContracts.Datasets.PaymentPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-payment-push-operation
- name: Codat.DataContracts.Datasets.Payment
  property_count: 15
  slug: codat-codat-data-contracts-datasets-payment
- name: Codat.DataContracts.Datasets.SupplierPagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-supplier-paged-response
- name: Codat.DataContracts.Datasets.SupplierPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-supplier-push-operation
- name: Codat.DataContracts.Datasets.Supplier
  property_count: 14
  slug: codat-codat-data-contracts-datasets-supplier
- name: Codat.DataContracts.Datasets.TaxRatePagedResponse
  property_count: 5
  slug: codat-codat-data-contracts-datasets-tax-rate-paged-response
- name: Codat.DataContracts.Datasets.TaxRate
  property_count: 12
  slug: codat-codat-data-contracts-datasets-tax-rate
- name: Codat.DataContracts.Datasets.TransferPushOperation
  property_count: 15
  slug: codat-codat-data-contracts-datasets-transfer-push-operation
- name: Codat.DataContracts.Push.PushOption
  property_count: 8
  slug: codat-codat-data-contracts-push-push-option
- name: Codat.DataIntegrity.Contracts.Details.TransactionDetailsPagedResponse
  property_count: 5
  slug: codat-codat-data-integrity-contracts-details-transaction-details-paged-response
- name: Codat.DataIntegrity.Contracts.Reports.InvoicesReport
  property_count: 2
  slug: codat-codat-data-integrity-contracts-reports-invoices-report
- name: Codat.Http.StatusEndpoint.ServiceStatus
  property_count: 4
  slug: codat-codat-http-status-endpoint-service-status
- name: Codat.Public.Api.Models.Assess.AssessExcelMeta
  property_count: 8
  slug: codat-codat-public-api-models-assess-assess-excel-meta
- name: Codat.Public.Api.Models.Clients.ClientSyncSettingsModel
  property_count: 3
  slug: codat-codat-public-api-models-clients-client-sync-settings-model
- name: Codat.Public.Api.Models.Clients.ClientSyncSettingsSinglePutModel
  property_count: 5
  slug: codat-codat-public-api-models-clients-client-sync-settings-single-put-model
- name: Codat.Public.Api.Models.Company.CompanyEventStream
  property_count: 4
  slug: codat-codat-public-api-models-company-company-event-stream
- name: Codat.Public.Api.Models.Company.DataConnectionPagedResponse
  property_count: 5
  slug: codat-codat-public-api-models-company-data-connection-paged-response
- name: Codat.Public.Api.Models.Company.DataConnection
  property_count: 12
  slug: codat-codat-public-api-models-company-data-connection
- name: Codat.Public.Api.Models.Company.ProfileModel
  property_count: 7
  slug: codat-codat-public-api-models-company-profile-model
- name: Codat.Public.Api.Models.Data.AccountResponse
  property_count: 16
  slug: codat-codat-public-api-models-data-account-response
- name: Codat.Public.Api.Models.Data.BalanceSheetResponse
  property_count: 4
  slug: codat-codat-public-api-models-data-balance-sheet-response
- name: Codat.Public.Api.Models.Data.CashFlowStatementResponse
  property_count: 6
  slug: codat-codat-public-api-models-data-cash-flow-statement-response
- name: Codat.Public.Api.Models.Data.DataSetPagedResponse
  property_count: 5
  slug: codat-codat-public-api-models-data-data-set-paged-response
- name: Codat.Public.Api.Models.Data.DataSet
  property_count: 17
  slug: codat-codat-public-api-models-data-data-set
- name: Codat.Public.Api.Models.Data.DataStatus
  property_count: 5
  slug: codat-codat-public-api-models-data-data-status
- name: Codat.Public.Api.Models.Data.ProfitAndLossResponse
  property_count: 5
  slug: codat-codat-public-api-models-data-profit-and-loss-response
- name: Codat.Public.Api.Models.Data.TrackingCategoryPagedResponse
  property_count: 5
  slug: codat-codat-public-api-models-data-tracking-category-paged-response
- name: Codat.Public.Api.Models.Data.TrackingCategoryTree
  property_count: 10
  slug: codat-codat-public-api-models-data-tracking-category-tree
- name: Codat.Public.Api.Models.FileMetadataModel
  property_count: 7
  slug: codat-codat-public-api-models-file-metadata-model
- name: Codat.Public.Api.Models.Rules.AddRuleModel
  property_count: 3
  slug: codat-codat-public-api-models-rules-add-rule-model
- name: Codat.Public.Api.Models.Rules.AlertModelPagedResponse
  property_count: 5
  slug: codat-codat-public-api-models-rules-alert-model-paged-response
- name: Codat.Public.Api.Models.Rules.AlertModel
  property_count: 12
  slug: codat-codat-public-api-models-rules-alert-model
- name: Codat.Public.Api.Models.Rules.RulePagedResponse
  property_count: 5
  slug: codat-codat-public-api-models-rules-rule-paged-response
- name: Codat.Public.Api.Models.Rules.Rule
  property_count: 4
  slug: codat-codat-public-api-models-rules-rule
- name: Codat.Public.Api.Models.SyncSettings.SyncSettingModel
  property_count: 8
  slug: codat-codat-public-api-models-sync-settings-sync-setting-model
- name: Codat.StandardReporting.Contracts.Report
  property_count: 5
  slug: codat-codat-standard-reporting-contracts-report
- name: Codat.Standardization.BankFeeds.Accounts.Contract.BankFeedBankAccountMapping
  property_count: 3
  slug: codat-codat-standardization-bank-feeds-accounts-contract-bank-feed-bank-account-mapping
- name: Codat.Standardization.BankFeeds.Accounts.Contract.BankFeedBankAccount
  property_count: 12
  slug: codat-codat-standardization-bank-feeds-accounts-contract-bank-feed-bank-account
- name: 'Commerce: Company profile'
  property_count: 10
  slug: codat-commerce-company-info
- name: 'Commerce: Customer'
  property_count: 6
  slug: codat-commerce-customer
- name: 'Commerce: Order'
  property_count: 19
  slug: codat-commerce-order
- name: 'Commerce: Payment'
  property_count: 7
  slug: codat-commerce-payment
- name: 'Commerce: Product'
  property_count: 6
  slug: codat-commerce-product
- name: Commerce report
  property_count: 5
  slug: codat-commerce-report
- name: 'Commerce: Transaction'
  property_count: 7
  slug: codat-commerce-transaction
- name: 'Commerce: Address'
  property_count: 7
  slug: codat-commerceaddress
- name: 'Commerce: Company profile'
  property_count: 10
  slug: codat-commercecompanyinfo
- name: 'Commerce: Customer'
  property_count: 6
  slug: codat-commercecustomer
- name: 'Commerce: Customers'
  property_count: 1
  slug: codat-commercecustomers
- name: 'Commerce: Dispute'
  property_count: 6
  slug: codat-commercedispute
- name: 'Commerce: Disputes'
  property_count: 1
  slug: codat-commercedisputes
- name: 'Commerce: Location'
  property_count: 2
  slug: codat-commercelocation
- name: 'Commerce: Locations'
  property_count: 1
  slug: codat-commercelocations
- name: 'Commerce: Order'
  property_count: 19
  slug: codat-commerceorder
- name: 'Commerce: Orders'
  property_count: 1
  slug: codat-commerceorders
- name: 'Commerce: Payment'
  property_count: 7
  slug: codat-commercepayment
- name: 'Commerce: Payment method'
  property_count: 2
  slug: codat-commercepaymentmethod
- name: 'Commerce: Payment methods'
  property_count: 1
  slug: codat-commercepaymentmethods
- name: 'Commerce: Payments'
  property_count: 1
  slug: codat-commercepayments
- name: 'Commerce: Product'
  property_count: 6
  slug: codat-commerceproduct
- name: 'Commerce: Product categories'
  property_count: 1
  slug: codat-commerceproductcategories
- name: 'Commerce: Product category'
  property_count: 4
  slug: codat-commerceproductcategory
- name: 'Commerce: Products'
  property_count: 1
  slug: codat-commerceproducts
- name: Record Ref
  property_count: 2
  slug: codat-commercerecordref
- name: Commerce report
  property_count: 5
  slug: codat-commercereport
- name: 'Commerce: Tax component'
  property_count: 3
  slug: codat-commercetaxcomponent
- name: 'Commerce: Transaction'
  property_count: 7
  slug: codat-commercetransaction
- name: 'Commerce: Transactions'
  property_count: 1
  slug: codat-commercetransactions
- name: Companies
  property_count: 5
  slug: codat-companies
- name: Company access token
  property_count: 0
  slug: codat-company-access-token
- name: Company information
  property_count: 5
  slug: codat-company-information
- name: Create company request
  property_count: 3
  slug: codat-company-request-body
- name: Company
  property_count: 1
  slug: codat-company
- name: Company sync settings
  property_count: 3
  slug: codat-company-sync-settings
- name: Company access token
  property_count: 0
  slug: codat-companyaccesstoken
- name: Company information
  property_count: 5
  slug: codat-companyinformation
- name: Create company request
  property_count: 3
  slug: codat-companyrequestbody
- name: Company sync settings
  property_count: 3
  slug: codat-companysyncsettings
- name: Update company request
  property_count: 3
  slug: codat-companyupdaterequest
- name: Company webhook
  property_count: 4
  slug: codat-companywebhook
- name: Connection
  property_count: 12
  slug: codat-connection-3
- name: Access token
  property_count: 1
  slug: codat-connection-management-access-token
- name: Allowed origins
  property_count: 1
  slug: codat-connection-management-allowed-origins
- name: Connection
  property_count: 12
  slug: codat-connection
- name: Access token
  property_count: 1
  slug: codat-connectionmanagementaccesstoken
- name: Allowed origins
  property_count: 1
  slug: codat-connectionmanagementallowedorigins
- name: Connections
  property_count: 1
  slug: codat-connections
- name: Connection webhook
  property_count: 4
  slug: codat-connectionwebhook
- name: Create API key
  property_count: 1
  slug: codat-create-api-key
- name: Create API key
  property_count: 1
  slug: codat-createapikey
- name: Create bank transactions
  property_count: 2
  slug: codat-createbanktransactions
- name: Create bank transaction response
  property_count: 1
  slug: codat-createbanktransactionsresponse
- name: Custom data type configuration
  property_count: 4
  slug: codat-custom-data-type-configuration
- name: Custom data type records
  property_count: 4
  slug: codat-custom-data-type-records
- name: Custom data type configuration
  property_count: 4
  slug: codat-customdatatypeconfiguration
- name: Custom data type records
  property_count: 4
  slug: codat-customdatatyperecords
- name: Data integrity details
  property_count: 5
  slug: codat-data-integrity-details
- name: Data integrity statuses
  property_count: 1
  slug: codat-data-integrity-statuses
- name: Data integrity summaries
  property_count: 1
  slug: codat-data-integrity-summaries
- name: Data status
  property_count: 5
  slug: codat-data-status
- name: Data statuses
  property_count: 43
  slug: codat-data-statuses
- name: Data integrity detail
  property_count: 8
  slug: codat-dataintegritydetail
- name: Data integrity details
  property_count: 1
  slug: codat-dataintegritydetails
- name: Data integrity status
  property_count: 4
  slug: codat-dataintegritystatus
- name: Data integrity statuses
  property_count: 1
  slug: codat-dataintegritystatuses
- name: Data integrity summaries
  property_count: 1
  slug: codat-dataintegritysummaries
- name: Data integrity summary
  property_count: 2
  slug: codat-dataintegritysummary
- name: Data status
  property_count: 5
  slug: codat-datastatus
- name: Data statuses
  property_count: 43
  slug: codat-datastatuses
- name: Data status response
  property_count: 0
  slug: codat-datastatusresponse
- name: Data types
  property_count: 0
  slug: codat-datatype
- name: Write data type webhook
  property_count: 4
  slug: codat-datatypewritewebhook
- name: Date time
  property_count: 0
  slug: codat-datetime
- name: End upload session request
  property_count: 1
  slug: codat-enduploadsessionrequest
- name: Enhanced cash flow transactions
  property_count: 3
  slug: codat-enhanced-cash-flow-transactions
- name: Enhanced report
  property_count: 2
  slug: codat-enhanced-financial-report
- name: Enhanced invoices report
  property_count: 2
  slug: codat-enhanced-invoices-report
- name: Enhanced cash flow transactions
  property_count: 3
  slug: codat-enhancedcashflowtransactions
- name: Enhanced report
  property_count: 2
  slug: codat-enhancedfinancialreport
- name: Enhanced invoices report
  property_count: 2
  slug: codat-enhancedinvoicesreport
- name: Error message
  property_count: 7
  slug: codat-errormessage
- name: Excel status
  property_count: 8
  slug: codat-excel-status
- name: Excel status
  property_count: 8
  slug: codat-excelstatus
- name: File
  property_count: 4
  slug: codat-file
- name: Attachment upload
  property_count: 1
  slug: codat-file-upload
- name: Files
  property_count: 0
  slug: codat-files
- name: Attachment upload
  property_count: 1
  slug: codat-fileupload
- name: Closed Books Indicator
  property_count: 2
  slug: codat-financial-summary
- name: Closed Books Indicator
  property_count: 2
  slug: codat-financialsummary
- name: Integration
  property_count: 11
  slug: codat-integration
- name: Integrations
  property_count: 1
  slug: codat-integrations
- name: Loan summary
  property_count: 2
  slug: codat-loan-summary
- name: Loan transactions
  property_count: 2
  slug: codat-loan-transactions
- name: Loan summary
  property_count: 2
  slug: codat-loansummary
- name: Loan transactions
  property_count: 2
  slug: codat-loantransactions
- name: Metadata
  property_count: 1
  slug: codat-metadata
- name: Pagination information
  property_count: 4
  slug: codat-paginginfo
- name: Payment method reference
  property_count: 2
  slug: codat-paymentmethodref
- name: Phone
  property_count: 2
  slug: codat-phonenumber
- name: Profile
  property_count: 7
  slug: codat-profile
- name: 'Accounting: Project reference'
  property_count: 2
  slug: codat-projectref
- name: Pull operation
  property_count: 12
  slug: codat-pull-operation
- name: Pull operations
  property_count: 5
  slug: codat-pull-operations
- name: Pull operation
  property_count: 12
  slug: codat-pulloperation
- name: Pull operations
  property_count: 1
  slug: codat-pulloperations
- name: Push operation
  property_count: 13
  slug: codat-push-operation
- name: Push operations
  property_count: 5
  slug: codat-push-operations
- name: Push option
  property_count: 7
  slug: codat-push-option
- name: Push operation
  property_count: 13
  slug: codat-pushoperation
- name: Push operations
  property_count: 1
  slug: codat-pushoperations
- name: Push option
  property_count: 7
  slug: codat-pushoption
- name: Read completed webhook
  property_count: 4
  slug: codat-readcompletedwebhook
- name: Report
  property_count: 6
  slug: codat-report-operation
- name: 'Accounting: Report line'
  property_count: 4
  slug: codat-reportline
- name: Report
  property_count: 6
  slug: codat-reportoperation
- name: Batch source account request creation response
  property_count: 2
  slug: codat-source-account-batch-create-response
- name: Batch source account creation error
  property_count: 2
  slug: codat-source-account-batch-error-response
- name: Source account (v1)
  property_count: 10
  slug: codat-source-account
- name: Batch source account (v2) creation response
  property_count: 2
  slug: codat-source-account-v2-batch-create-response
- name: Source account (v2)
  property_count: 12
  slug: codat-source-account-v2
- name: Source account (v1)
  property_count: 10
  slug: codat-sourceaccount
- name: Batch source account request creation response
  property_count: 2
  slug: codat-sourceaccountbatchcreateresponse
- name: Batch source account creation error
  property_count: 2
  slug: codat-sourceaccountbatcherrorresponse
- name: Source account (v2)
  property_count: 12
  slug: codat-sourceaccountv2
- name: Batch source account (v2) creation response
  property_count: 2
  slug: codat-sourceaccountv2batchcreateresponse
- name: Source account status changed webhook
  property_count: 4
  slug: codat-sourceaccountwebhook
- name: Start scheduled sync result
  property_count: 1
  slug: codat-start-scheduled-sync-result
- name: Start scheduled sync result
  property_count: 1
  slug: codat-startscheduledsyncresult
- name: Upload session start request
  property_count: 1
  slug: codat-startuploadsessionrequest
- name: Supplemental data configuration
  property_count: 1
  slug: codat-supplemental-data-configuration
- name: Supplemental data
  property_count: 1
  slug: codat-supplementaldata
- name: Supplemental data configuration
  property_count: 1
  slug: codat-supplementaldataconfiguration
- name: SyncSetting
  property_count: 8
  slug: codat-sync-setting
- name: Sync settings
  property_count: 3
  slug: codat-sync-settings
- name: Sync status
  property_count: 14
  slug: codat-sync-status-result
- name: SyncSetting
  property_count: 8
  slug: codat-syncsetting
- name: Sync settings
  property_count: 3
  slug: codat-syncsettings
- name: Sync status
  property_count: 14
  slug: codat-syncstatusresult
- name: System.ObjectPushOperationPagedResponse
  property_count: 5
  slug: codat-system-object-push-operation-paged-response
- name: System.ObjectPushOperation
  property_count: 15
  slug: codat-system-object-push-operation
- name: Third-party schema
  property_count: 0
  slug: codat-thirdpartyschema
- name: Update connection
  property_count: 1
  slug: codat-updateconnectionstatus
- name: Validation result
  property_count: 2
  slug: codat-validation-result
- name: Validation result
  property_count: 2
  slug: codat-validationresult
- name: Webhook consumer
  property_count: 5
  slug: codat-webhook-consumer
- name: Zapier integration key
  property_count: 1
  slug: codat-webhook-zapier-key
- name: Webhook consumer
  property_count: 5
  slug: codat-webhookconsumer
- name: Zapier integration key
  property_count: 1
  slug: codat-webhookzapierkey
- name: Weblink
  property_count: 2
  slug: codat-weblink
json_structures:
- name: Codat Structure
  property_count: 0
  slug: codat-structure
jsonld:
- class_count: 120
  name: Codat Context
  property_count: 241
  slug: codat-context
layout: provider
modified: '2026-05-19'
name: Codat
nav: Providers
network: true
overview: 'Codat publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 91 APIs, including Account mapping API, Accounting bank data API, Accounts payable API, and 88 more. Tagged areas include Unified API, Accounting, Integration, Financial Data, and Banking.


  The Codat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Codat''s developer surface includes changelog, support, authentication, developer portal, documentation, getting-started guide, engineering blog, and 39 more developer resources.'
plans:
- name: Codat Plans Pricing
  plan_count: 1
  slug: codat-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Codat Rate Limits
  slug: codat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Codat — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: codat-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Codat API Rules
  rule_count: 54
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 12
  slug: codat-rules
scopes:
- name: Codat Scopes
  scope_count: 2
  slug: codat-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 20.4
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.04
  coverage:
    artifact_dirs: 40
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 27.3
    contract_quality: 74.7
    developer_ergonomics: 73.8
    discoverability: 69.6
    operational_transparency: 57.1
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 36.5
      derived: 0
      marker_coverage: 85.9
      total: 85
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/codat/codat-2026-06-20T174652.png
security:
- kind: authentication
  name: Codat Authentication
  slug: codat-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Codat Domain Security
  slug: codat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: codat-company-lifecycle
  slug: codat-company-lifecycle
  url: https://artifacts.apis.io/codat/skills/codat-company-lifecycle.md
- name: codat-create-bank-transactions
  slug: codat-create-bank-transactions
  url: https://artifacts.apis.io/codat/skills/codat-create-bank-transactions.md
- name: codat-manage-connections
  slug: codat-manage-connections
  url: https://artifacts.apis.io/codat/skills/codat-manage-connections.md
- name: codat-webhook-setup
  slug: codat-webhook-setup
  url: https://artifacts.apis.io/codat/skills/codat-webhook-setup.md
slug: codat
tags:
- Unified API
- Accounting
- Integration
- Financial Data
- Banking
- Payments
website: https://codat.io/
---
