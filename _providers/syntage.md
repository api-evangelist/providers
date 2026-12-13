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
  band_gated_from: agent-native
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
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 44
  human_in_the_loop: 1
  name: Syntage Agentic Access
  operation_count: 176
  slug: syntage-agentic-access
  summary_line: 176 operations · 44 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Accounts Payable Insight API from Syntage — 1 operation(s) for accounts payable insight.
  name: Syntage Accounts Payable Insight API
  slug: syntage-accounts-payable-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Accounts Receivable Insight API from Syntage — 1 operation(s) for accounts receivable insight.
  name: Syntage Accounts Receivable Insight API
  slug: syntage-accounts-receivable-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Background checks provide comprehensive verification and screening data for entities. These checks gather information from various databases and sources to assess risk, verify identity, and provide in
  name: Syntage Background Checks API
  slug: syntage-background-checks-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Balance Sheet Insight API from Syntage — 1 operation(s) for balance sheet insight.
  name: Syntage Balance Sheet Insight API
  slug: syntage-balance-sheet-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Cash Flow Insight API from Syntage — 1 operation(s) for cash flow insight.
  name: Syntage Cash Flow Insight API
  slug: syntage-cash-flow-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Company Verification Reports provide verification of company details and supporting files extracted from trusted sources. Use these endpoints to retrieve reports for a specific entity, list all report
  name: Syntage Company Verification Reports API
  slug: syntage-company-verification-reports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Corporate Structure Insight API from Syntage — 1 operation(s) for corporate structure insight.
  name: Syntage Corporate Structure Insight API
  slug: syntage-corporate-structure-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Customer Concentration Insight API from Syntage — 1 operation(s) for customer concentration insight.
  name: Syntage Customer Concentration Insight API
  slug: syntage-customer-concentration-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Customer Network Insight API from Syntage — 1 operation(s) for customer network insight.
  name: Syntage Customer Network Insight API
  slug: syntage-customer-network-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX BIL Reports API from Syntage — 2 operation(s) for ds mx bil reports.
  name: Syntage DS MX BIL Reports API
  slug: syntage-ds-mx-bil-reports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Buró de Crédito authorizations store the consent, RFC, address, and identity data required before Syntage can request Buró de Crédito reports for an entity.
  name: Syntage DS MX Buró de Crédito Authorizations API
  slug: syntage-ds-mx-bur-de-cr-dito-authorizations-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Buró de Crédito reports contain credit bureau data generated for an entity by the `buro_de_credito_report` extractor. Reports include the selected product type, provider report ID, parsed provider res
  name: Syntage DS MX Buró de Crédito Reports API
  slug: syntage-ds-mx-bur-de-cr-dito-reports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RPC actos are commercial registry acts associated with an RPC entidade. They can include extracted act data and file references for registry documents.
  name: Syntage DS MX RPC Actos API
  slug: syntage-ds-mx-rpc-actos-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RPC entidades are company records extracted from the Registro Publico de Comercio. They group registration profile data, related registry acts, and shareholder records found for an entity.
  name: Syntage DS MX RPC Entidades API
  slug: syntage-ds-mx-rpc-entidades-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RPC socios are shareholder or partner records found in RPC filings.
  name: Syntage DS MX RPC Socios API
  slug: syntage-ds-mx-rpc-socios-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RUG guarantees are movable collateral guarantees registered in Mexico's Registro Unico de Garantias Mobiliarias.
  name: Syntage DS MX RUG Garantias API
  slug: syntage-ds-mx-rug-garantias-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RUG operations are registry acts associated with a movable collateral guarantee. They include operation metadata, guarantee numbers, grantors, parsed boleta data, and file references when available.
  name: Syntage DS MX RUG Operaciones API
  slug: syntage-ds-mx-rug-operaciones-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Certificates API from Syntage — 2 operation(s) for ds mx sat certificates.
  name: Syntage DS MX SAT Certificates API
  slug: syntage-ds-mx-sat-certificates-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Credentials API from Syntage — 3 operation(s) for ds mx sat credentials.
  name: Syntage DS MX SAT Credentials API
  slug: syntage-ds-mx-sat-credentials-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Credit Notes API from Syntage — 5 operation(s) for ds mx sat credit notes.
  name: Syntage DS MX SAT Credit Notes API
  slug: syntage-ds-mx-sat-credit-notes-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Electronic Accounting API from Syntage — 2 operation(s) for ds mx sat electronic accounting.
  name: Syntage DS MX SAT Electronic Accounting API
  slug: syntage-ds-mx-sat-electronic-accounting-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Batch payments are derived from payment receipt CFDIs, also known as type `P` invoices. A batch payment groups one or more invoice payments into the payment transaction reported by SAT. Use batch paym
  name: Syntage DS MX SAT Invoice Batch Payments API
  slug: syntage-ds-mx-sat-invoice-batch-payments-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Invoice Line Items API from Syntage — 3 operation(s) for ds mx sat invoice line items.
  name: Syntage DS MX SAT Invoice Line Items API
  slug: syntage-ds-mx-sat-invoice-line-items-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Invoice payments are derived from payment receipt CFDIs, also known as type `P` invoices. A payment receipt records payment activity for a previously issued deferred invoice. Each payment belongs to a
  name: Syntage DS MX SAT Invoice Payments API
  slug: syntage-ds-mx-sat-invoice-payments-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Invoice relations represent CFDI relationships between invoices, such as substitutions, credit notes, or other SAT-defined relation types. Each relation includes the source invoice, related invoice wh
  name: Syntage DS MX SAT Invoice Relations API
  slug: syntage-ds-mx-sat-invoice-relations-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Invoices represent CFDI documents issued or received by an entity. Invoice records include SAT identifiers, issuer and receiver data, monetary totals, payment status, cancellation status, invoice rela
  name: Syntage DS MX SAT Invoices API
  slug: syntage-ds-mx-sat-invoices-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: A tax compliance check maps the content of Opinion de Cumplimiento de Obligaciones Fiscales, an official SAT document that states whether an RFC is complying with its tax obligations. Each tax complia
  name: Syntage DS MX SAT Tax Compliance Checks API
  slug: syntage-ds-mx-sat-tax-compliance-checks-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Tax Retentions API from Syntage — 3 operation(s) for ds mx sat tax retentions.
  name: Syntage DS MX SAT Tax Retentions API
  slug: syntage-ds-mx-sat-tax-retentions-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Tax Returns API from Syntage — 4 operation(s) for ds mx sat tax returns.
  name: Syntage DS MX SAT Tax Returns API
  slug: syntage-ds-mx-sat-tax-returns-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Tax Status API from Syntage — 3 operation(s) for ds mx sat tax status.
  name: Syntage DS MX SAT Tax Status API
  slug: syntage-ds-mx-sat-tax-status-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Syntage Score calculates an internal score for a company entity from SAT annual tax return data and tax compliance data.
  name: Syntage DS Syntage Score API
  slug: syntage-ds-syntage-score-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Employees Insight API from Syntage — 1 operation(s) for employees insight.
  name: Syntage Employees Insight API
  slug: syntage-employees-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: An Entity is a resource that represents a person or company. Entities can be added via Add Entity, or automatically when a credential is validated (when the status becomes "valid"). This resource cont
  name: Syntage Entities API
  slug: syntage-entities-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: 'Events record meaningful changes to resources in your organization. When something changes, Syntage creates an Event resource. For example, submitting an entity''s SAT credential can create credential '
  name: Syntage Events API
  slug: syntage-events-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Expenditures Insight API from Syntage — 1 operation(s) for expenditures insight.
  name: Syntage Expenditures Insight API
  slug: syntage-expenditures-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Export invoices data in csv or xlsx format. Once you requested an export you will receive an email with a link to download the generated file
  name: Syntage Exports API
  slug: syntage-exports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Extractions are tasks that retrieve data for an entity from a datasource. They are used to collect invoices, tax returns, tax status, tax compliance checks, RPC records, RUG guarantees, Buró de Crédit
  name: Syntage Extractions API
  slug: syntage-extractions-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Files associated to resources
  name: Syntage Files API
  slug: syntage-files-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Financial Institutions Insight API from Syntage — 1 operation(s) for financial institutions insight.
  name: Syntage Financial Institutions Insight API
  slug: syntage-financial-institutions-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Financial Ratios Insight API from Syntage — 1 operation(s) for financial ratios insight.
  name: Syntage Financial Ratios Insight API
  slug: syntage-financial-ratios-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Government Customers Insight API from Syntage — 1 operation(s) for government customers insight.
  name: Syntage Government Customers Insight API
  slug: syntage-government-customers-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Income Statement Insight API from Syntage — 1 operation(s) for income statement insight.
  name: Syntage Income Statement Insight API
  slug: syntage-income-statement-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Insight exports return supported entity insights as CSV or XLSX files.
  name: Syntage Insight Exports API
  slug: syntage-insight-exports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Invoicing Annual Comparison Insight API from Syntage — 1 operation(s) for invoicing annual comparison insight.
  name: Syntage Invoicing Annual Comparison Insight API
  slug: syntage-invoicing-annual-comparison-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Invoicing Blacklist Insight API from Syntage — 1 operation(s) for invoicing blacklist insight.
  name: Syntage Invoicing Blacklist Insight API
  slug: syntage-invoicing-blacklist-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Invoicing Concentration Insight API from Syntage — 1 operation(s) for invoicing concentration insight.
  name: Syntage Invoicing Concentration Insight API
  slug: syntage-invoicing-concentration-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Mexico Addresses API from Syntage — 1 operation(s) for mexico addresses.
  name: Syntage Mexico Addresses API
  slug: syntage-mexico-addresses-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Moratory Interest Insight API from Syntage — 1 operation(s) for moratory interest insight.
  name: Syntage Moratory Interest Insight API
  slug: syntage-moratory-interest-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Products and Services Insight API from Syntage — 2 operation(s) for products and services insight.
  name: Syntage Products and Services Insight API
  slug: syntage-products-and-services-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Reports group entity insights into a configurable layout. A report is rendered in the dashboard's Reports section and can be downloaded as a PDF document with the [Exports API](/api-reference/exports/
  name: Syntage Reports API
  slug: syntage-reports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Risks Insight API from Syntage — 1 operation(s) for risks insight.
  name: Syntage Risks Insight API
  slug: syntage-risks-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The RPC Shareholders Insight API from Syntage — 1 operation(s) for rpc shareholders insight.
  name: Syntage RPC Shareholders Insight API
  slug: syntage-rpc-shareholders-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Sales Revenue Insight API from Syntage — 1 operation(s) for sales revenue insight.
  name: Syntage Sales Revenue Insight API
  slug: syntage-sales-revenue-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Scheduler Rules API from Syntage — 2 operation(s) for scheduler rules.
  name: Syntage Scheduler Rules API
  slug: syntage-scheduler-rules-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Schedulers API from Syntage — 2 operation(s) for schedulers.
  name: Syntage Schedulers API
  slug: syntage-schedulers-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Scores Insight API from Syntage — 4 operation(s) for scores insight.
  name: Syntage Scores Insight API
  slug: syntage-scores-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Shareholders represent individuals or entities that own shares in a company. This resource provides information about shareholders, their relationships with entities, and the sources of shareholder in
  name: Syntage Shareholders API
  slug: syntage-shareholders-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Shareholders Insight API from Syntage — 1 operation(s) for shareholders insight.
  name: Syntage Shareholders Insight API
  slug: syntage-shareholders-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Summary Insight API from Syntage — 1 operation(s) for summary insight.
  name: Syntage Summary Insight API
  slug: syntage-summary-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Tags API from Syntage — 2 operation(s) for tags.
  name: Syntage Tags API
  slug: syntage-tags-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Trial Balance Insight API from Syntage — 1 operation(s) for trial balance insight.
  name: Syntage Trial Balance Insight API
  slug: syntage-trial-balance-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Vendor Concentration Insight API from Syntage — 1 operation(s) for vendor concentration insight.
  name: Syntage Vendor Concentration Insight API
  slug: syntage-vendor-concentration-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Vendor Network Insight API from Syntage — 1 operation(s) for vendor network insight.
  name: Syntage Vendor Network Insight API
  slug: syntage-vendor-network-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Webhook endpoints tell Syntage where to deliver events for your organization. Each endpoint includes the HTTPS delivery URL, subscribed event types, enabled state, payload content type, and signing se
  name: Syntage Webhook Endpoints API
  slug: syntage-webhook-endpoints-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Webhook requests are delivery attempts from Syntage to a webhook endpoint. Use them to monitor delivery status, inspect failed deliveries, and connect an event to the endpoint that received it.
  name: Syntage Webhook Requests API
  slug: syntage-webhook-requests-api
artifact_total: 139
asyncapis:
- description: ''
  name: Syntage Webhooks
  slug: syntage-webhooks
collections:
- collection_type: open
  name: Syntage Accounts Payable Insight API
  slug: open-syntage-accounts-payable-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Accounts Receivable Insight API
  slug: open-syntage-accounts-receivable-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Background Checks API
  slug: open-syntage-background-checks-api
- collection_type: open
  name: Syntage Accounts Payable Insight Balance Sheet Insight API
  slug: open-syntage-balance-sheet-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Cash Flow Insight API
  slug: open-syntage-cash-flow-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Company Verification Reports API
  slug: open-syntage-company-verification-reports-api
- collection_type: open
  name: Syntage Accounts Payable Insight Corporate Structure Insight API
  slug: open-syntage-corporate-structure-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Customer Concentration Insight API
  slug: open-syntage-customer-concentration-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Customer Network Insight API
  slug: open-syntage-customer-network-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX BIL Reports API
  slug: open-syntage-ds-mx-bil-reports-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX Buró de Crédito Authorizations API
  slug: open-syntage-ds-mx-bur-de-cr-dito-authorizations-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX Buró de Crédito Reports API
  slug: open-syntage-ds-mx-bur-de-cr-dito-reports-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX RPC Actos API
  slug: open-syntage-ds-mx-rpc-actos-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX RPC Entidades API
  slug: open-syntage-ds-mx-rpc-entidades-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX RPC Socios API
  slug: open-syntage-ds-mx-rpc-socios-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX RUG Garantias API
  slug: open-syntage-ds-mx-rug-garantias-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX RUG Operaciones API
  slug: open-syntage-ds-mx-rug-operaciones-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Certificates API
  slug: open-syntage-ds-mx-sat-certificates-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Credentials API
  slug: open-syntage-ds-mx-sat-credentials-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Credit Notes API
  slug: open-syntage-ds-mx-sat-credit-notes-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Electronic Accounting API
  slug: open-syntage-ds-mx-sat-electronic-accounting-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Invoice Batch Payments API
  slug: open-syntage-ds-mx-sat-invoice-batch-payments-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Invoice Line Items API
  slug: open-syntage-ds-mx-sat-invoice-line-items-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Invoice Payments API
  slug: open-syntage-ds-mx-sat-invoice-payments-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Invoice Relations API
  slug: open-syntage-ds-mx-sat-invoice-relations-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Invoices API
  slug: open-syntage-ds-mx-sat-invoices-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Tax Compliance Checks API
  slug: open-syntage-ds-mx-sat-tax-compliance-checks-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Tax Retentions API
  slug: open-syntage-ds-mx-sat-tax-retentions-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Tax Returns API
  slug: open-syntage-ds-mx-sat-tax-returns-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS MX SAT Tax Status API
  slug: open-syntage-ds-mx-sat-tax-status-api
- collection_type: open
  name: Syntage Accounts Payable Insight DS Syntage Score API
  slug: open-syntage-ds-syntage-score-api
- collection_type: open
  name: Syntage Accounts Payable Insight Employees Insight API
  slug: open-syntage-employees-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Entities API
  slug: open-syntage-entities-api
- collection_type: open
  name: Syntage Accounts Payable Insight Events API
  slug: open-syntage-events-api
- collection_type: open
  name: Syntage Accounts Payable Insight Expenditures Insight API
  slug: open-syntage-expenditures-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Exports API
  slug: open-syntage-exports-api
- collection_type: open
  name: Syntage Accounts Payable Insight Extractions API
  slug: open-syntage-extractions-api
- collection_type: open
  name: Syntage Accounts Payable Insight Files API
  slug: open-syntage-files-api
- collection_type: open
  name: Syntage Accounts Payable Insight Financial Institutions Insight API
  slug: open-syntage-financial-institutions-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Financial Ratios Insight API
  slug: open-syntage-financial-ratios-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Government Customers Insight API
  slug: open-syntage-government-customers-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Income Statement Insight API
  slug: open-syntage-income-statement-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Insight Exports API
  slug: open-syntage-insight-exports-api
- collection_type: open
  name: Syntage Accounts Payable Insight Invoicing Annual Comparison Insight API
  slug: open-syntage-invoicing-annual-comparison-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Invoicing Blacklist Insight API
  slug: open-syntage-invoicing-blacklist-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Invoicing Concentration Insight API
  slug: open-syntage-invoicing-concentration-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Mexico Addresses API
  slug: open-syntage-mexico-addresses-api
- collection_type: open
  name: Syntage Accounts Payable Insight Moratory Interest Insight API
  slug: open-syntage-moratory-interest-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Products and Services Insight API
  slug: open-syntage-products-and-services-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Reports API
  slug: open-syntage-reports-api
- collection_type: open
  name: Syntage Accounts Payable Insight Risks Insight API
  slug: open-syntage-risks-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight RPC Shareholders Insight API
  slug: open-syntage-rpc-shareholders-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Sales Revenue Insight API
  slug: open-syntage-sales-revenue-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Scheduler Rules API
  slug: open-syntage-scheduler-rules-api
- collection_type: open
  name: Syntage Accounts Payable Insight Schedulers API
  slug: open-syntage-schedulers-api
- collection_type: open
  name: Syntage Accounts Payable Insight Scores Insight API
  slug: open-syntage-scores-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Shareholders API
  slug: open-syntage-shareholders-api
- collection_type: open
  name: Syntage Accounts Payable Insight Shareholders Insight API
  slug: open-syntage-shareholders-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Summary Insight API
  slug: open-syntage-summary-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Tags API
  slug: open-syntage-tags-api
- collection_type: open
  name: Syntage Accounts Payable Insight Trial Balance Insight API
  slug: open-syntage-trial-balance-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Vendor Concentration Insight API
  slug: open-syntage-vendor-concentration-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Vendor Network Insight API
  slug: open-syntage-vendor-network-insight-api
- collection_type: open
  name: Syntage Accounts Payable Insight Webhook Endpoints API
  slug: open-syntage-webhook-endpoints-api
- collection_type: open
  name: Syntage Accounts Payable Insight Webhook Requests API
  slug: open-syntage-webhook-requests-api
common:
- group: other
  href: https://artifacts.apis.io/syntage/capabilities/syntage-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/syntage-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.syntage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.syntage.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.syntage.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.syntage.com/using-syntage/get-started/quick-start
- group: docs
  href: https://artifacts.apis.io/syntage/openapi/_original/syntage-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/syntage-openapi-original.yml
- group: auth
  href: https://artifacts.apis.io/syntage/authentication/syntage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syntage-authentication.yml
- group: design
  href: https://artifacts.apis.io/syntage/conventions/syntage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/syntage-conventions.yml
- group: operate
  href: https://artifacts.apis.io/syntage/conventions/syntage-conventions.yml
  title: ''
  type: RateLimits
  url: conventions/syntage-conventions.yml
- group: design
  href: https://artifacts.apis.io/syntage/errors/syntage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/syntage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/syntage/lifecycle/syntage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/syntage-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.syntage.com/
- group: operate
  href: https://artifacts.apis.io/syntage/changelog/syntage-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/syntage-changelog.yml
- group: design
  href: https://artifacts.apis.io/syntage/conformance/syntage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syntage-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.syntage.com/compania/seguridad
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.syntage.com
- group: auth
  href: https://artifacts.apis.io/syntage/security/syntage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syntage-domain-security.yml
- group: start
  href: https://artifacts.apis.io/syntage/sandbox/syntage-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/syntage-sandbox.yml
- group: design
  href: https://artifacts.apis.io/syntage/data-model/syntage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/syntage-data-model.yml
- group: design
  href: https://artifacts.apis.io/syntage/asyncapi/syntage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/syntage-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/syntage/well-known/syntage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syntage-well-known.yml
- group: other
  href: https://artifacts.apis.io/syntage/well-known/syntage-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/syntage-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/syntage/mcp/syntage-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/syntage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/syntage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/syntage/agentic-access/syntage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/syntage-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/syntage/overlays/syntage-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syntage-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/syntage/llms/syntage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syntage-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/syntage
- group: operate
  title: ''
  type: Support
  url: https://support.syntage.com/hc/es
- group: company
  title: ''
  type: Blog
  url: https://www.syntage.com/articulos-y-reportes
- group: start
  title: ''
  type: SignUp
  url: https://app.syntage.com/register
- group: start
  title: ''
  type: Login
  url: https://app.syntage.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syntage.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syntage.com/aviso-de-privacidad
- group: company
  title: ''
  type: Website
  url: https://www.syntage.com
- group: commercial
  href: https://artifacts.apis.io/syntage/terms/syntage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/syntage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/syntage/privacy/syntage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/syntage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/syntage/compliance/syntage-compliance.yml
  title: ''
  type: Attestations
  url: compliance/syntage-compliance.yml
- group: other
  href: https://artifacts.apis.io/syntage/eligibility/syntage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/syntage-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/syntage/data-license/syntage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/syntage-data-license.yml
created: '2026-07-17'
description: Syntage is a Mexican fintech data platform that aggregates business and fiscal data from official Mexican sources (the SAT tax authority, RPC, RUG, credit bureaus / Buro de Credito, and blacklists) into a single API and dashboard. Financial institutions use it to analyze credit risk, verify CFDI invoices for factoring operations, run KYB/KYC/PLD compliance checks, and monitor taxpayer data changes in real time. Data is consumable via a REST API (JSON-LD / Hydra), an app dashboard, PDF reports, and Excel exports. Reported scale includes 300+ financial-institution clients and billions of transactions processed. ISO/IEC 27001:2022 certified.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/syntage.png
layout: provider
modified: '2026-07-21'
name: Syntage
nav: Providers
network: true
overview: 'Syntage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Accounts Payable Insight API, Accounts Receivable Insight API, Background Checks API, and 62 more. Tagged areas include Company, Fintech, Mexico, Credit Risk, and Financial Data.


  The Syntage catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Syntage''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, support, and 33 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Syntage API Rules
  rule_count: 63
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 15
  slug: syntage-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.54
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.3
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 70.2
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 65
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/syntage/syntage-2026-08-17T082234.png
security:
- kind: authentication
  name: Syntage Authentication
  slug: syntage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Syntage Domain Security
  slug: syntage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Syntage Trust Center
  slug: syntage-trust-center
  summary_line: ISO/IEC 27001:2022
skill_count: 3
skills:
- name: Assess credit risk with Syntage insights and score
  slug: syntage-credit-risk-insights
- name: Onboard an entity and extract SAT fiscal data
  slug: syntage-onboard-and-extract
- name: Subscribe to Syntage events with webhooks
  slug: syntage-webhooks-subscribe
slug: syntage
tags:
- Company
- Fintech
- Mexico
- Credit Risk
- Financial Data
- KYC
- Compliance
- Invoices
- Factoring
- SAT
website: https://www.syntage.com
---
