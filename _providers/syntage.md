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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: GetAccountsPayableInsight
    intent: Get accounts payable data over time
    question: How much do I owe by supplier over time?
  phrasing_ops: 1
  slug: syntage-accounts-payable-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Accounts Receivable Insight API from Syntage — 1 operation(s) for accounts receivable insight.
  name: Syntage Accounts Receivable Insight API
  phrasing_intents:
  - id: GetAccountsReceivableInsight
    intent: Get accounts receivable data
    question: How much is owed on invoices and how much has been paid over time?
  phrasing_ops: 1
  slug: syntage-accounts-receivable-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Background checks provide comprehensive verification and screening data for entities. These checks gather information from various databases and sources to assess risk, verify identity, and provide in
  name: Syntage Background Checks API
  phrasing_intents:
  - id: GetBackgroundChecks
    intent: List background checks
    question: Which background checks have been run for our organization?
  - id: GetBackgroundCheck
    intent: Get a background check
    question: What is the score and status of a background check?
  - id: GetBackgroundCheckPdf
    intent: Download a background check PDF
    question: Can I download the full PDF report of a background check?
  - id: GetEntityBackgroundChecks
    intent: List an entity's background checks
    question: What background checks are on file for a specific person or company?
  - id: GetBackgroundCheckRecords
    intent: List records found in a background check
    question: What records did a background check find?
  phrasing_ops: 5
  slug: syntage-background-checks-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Balance Sheet Insight API from Syntage — 1 operation(s) for balance sheet insight.
  name: Syntage Balance Sheet Insight API
  phrasing_intents:
  - id: GetMetricsBalanceSheet
    intent: Get an entity's balance sheet metrics
    question: What does an entity's balance sheet look like under the 601 tax regime?
  phrasing_ops: 1
  slug: syntage-balance-sheet-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Cash Flow Insight API from Syntage — 1 operation(s) for cash flow insight.
  name: Syntage Cash Flow Insight API
  phrasing_intents:
  - id: GetCashFlowInsight
    intent: Get cash flow insights for an entity
    question: How much cash is coming in and going out for my entity?
  phrasing_ops: 1
  slug: syntage-cash-flow-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Company Verification Reports provide verification of company details and supporting files extracted from trusted sources. Use these endpoints to retrieve reports for a specific entity, list all report
  name: Syntage Company Verification Reports API
  phrasing_intents:
  - id: GetCompanyVerificationReports
    intent: List company verification reports
    question: Which company verification reports are available to my organization?
  - id: GetCompanyVerificationReport
    intent: Get a company verification report
    question: What verification details and supporting files does a company verification report include?
  - id: GetCompanyVerificationReportPdf
    intent: Download a company verification report as PDF
    question: How do I download the generated PDF of a company verification report?
  - id: GetEntityCompanyVerificationReports
    intent: List an entity's company verification reports
    question: Which company verification reports are linked to a specific entity?
  - id: GetCompanyVerificationReportFoundEntities
    intent: List people and companies found in a report
    question: Who did the Mexican Company Verification report identify as shareholders or officers?
  - id: GetCompanyVerificationReportFoundEntity
    intent: Get one found entity in a report
    question: What cap-table holdings and powers of attorney does a specific found entity have?
  phrasing_ops: 6
  slug: syntage-company-verification-reports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Corporate Structure Insight API from Syntage — 1 operation(s) for corporate structure insight.
  name: Syntage Corporate Structure Insight API
  phrasing_intents:
  - id: GetCorporateStructureCurrentPowersInsight
    intent: List current power holders for an entity
    question: Who holds a power of attorney for this company right now?
  phrasing_ops: 1
  slug: syntage-corporate-structure-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Customer Concentration Insight API from Syntage — 1 operation(s) for customer concentration insight.
  name: Syntage Customer Concentration Insight API
  phrasing_intents:
  - id: GetCustomerConcentrationInsight
    intent: See how concentrated a company's invoices are by customer
    question: Which customers are responsible for most of a company's issued invoices?
  phrasing_ops: 1
  slug: syntage-customer-concentration-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Customer Network Insight API from Syntage — 1 operation(s) for customer network insight.
  name: Syntage Customer Network Insight API
  phrasing_intents:
  - id: GetCustomerNetwork
    intent: Get invoiced totals and cancellation rates per customer
    question: Which customers has my entity sold to, and what have they invoiced?
  phrasing_ops: 1
  slug: syntage-customer-network-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX BIL Reports API from Syntage — 2 operation(s) for ds mx bil reports.
  name: Syntage DS MX BIL Reports API
  phrasing_intents:
  - id: ListEntityBilReports
    intent: List an entity's BIL reports
    question: Which Buró de Investigaciones Legales reports exist for an entity?
  - id: GetBilReport
    intent: Retrieve a BIL report
    question: How do I fetch one Buró de Investigaciones Legales report?
  phrasing_ops: 2
  slug: syntage-ds-mx-bil-reports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Buró de Crédito authorizations store the consent, RFC, address, and identity data required before Syntage can request Buró de Crédito reports for an entity.
  name: Syntage DS MX Buró de Crédito Authorizations API
  phrasing_intents:
  - id: GetMxBuroDeCreditoAuthorizations
    intent: List Buró de Crédito authorizations for the org
    question: Which Buró de Crédito authorizations has my organization granted?
  - id: GetEntityMxBuroDeCreditoAuthorization
    intent: List Buró de Crédito authorizations for an entity
    question: What Buró de Crédito authorizations exist for a specific entity?
  - id: CreateMxBuroDeCreditoAuthorization
    intent: Authorize a person for Buró de Crédito reports
    question: How do I grant Buró de Crédito access to a person's credit data?
  - id: GetMxBuroDeCreditoAuthorization
    intent: Get one Buró de Crédito authorization
    question: What are the details of a single Buró de Crédito authorization?
  - id: DeleteMxBuroDeCreditoAuthorization
    intent: Revoke a Buró de Crédito authorization
    question: How do I withdraw a consumer's consent for a Buró de Crédito credit report?
  phrasing_ops: 5
  slug: syntage-ds-mx-bur-de-cr-dito-authorizations-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Buró de Crédito reports contain credit bureau data generated for an entity by the `buro_de_credito_report` extractor. Reports include the selected product type, provider report ID, parsed provider res
  name: Syntage DS MX Buró de Crédito Reports API
  phrasing_intents:
  - id: GetEntityMxBuroDeCreditoReports
    intent: List an entity's Buró de Crédito reports
    question: What Buró de Crédito credit reports have been generated for an entity?
  - id: GetEntityMxBuroDeCreditoReport
    intent: Get one Buró de Crédito report
    question: How do I fetch a single Buró de Crédito report by its ID?
  phrasing_ops: 2
  slug: syntage-ds-mx-bur-de-cr-dito-reports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RPC actos are commercial registry acts associated with an RPC entidade. They can include extracted act data and file references for registry documents.
  name: Syntage DS MX RPC Actos API
  phrasing_intents:
  - id: GetRpcActo
    intent: Get one RPC registry act
    question: How do I read the registry metadata and parsed data of a single RPC act?
  - id: ListEntityRpcActos
    intent: List RPC acts extracted for an entity
    question: Which RPC registry acts have been extracted for an entity?
  phrasing_ops: 2
  slug: syntage-ds-mx-rpc-actos-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RPC entidades are company records extracted from the Registro Publico de Comercio. They group registration profile data, related registry acts, and shareholder records found for an entity.
  name: Syntage DS MX RPC Entidades API
  phrasing_intents:
  - id: GetRpcEntidades
    intent: Get one RPC company record
    question: How do I look up a single company's RPC record by ID?
  - id: ListRpcEntidades
    intent: List RPC records for an entity
    question: Which RPC company records were found for an entity?
  phrasing_ops: 2
  slug: syntage-ds-mx-rpc-entidades-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RPC socios are shareholder or partner records found in RPC filings.
  name: Syntage DS MX RPC Socios API
  phrasing_intents:
  - id: GetRpcSocio
    intent: Get an RPC shareholder
    question: How do I look up an RPC shareholder by ID?
  phrasing_ops: 1
  slug: syntage-ds-mx-rpc-socios-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RUG guarantees are movable collateral guarantees registered in Mexico's Registro Unico de Garantias Mobiliarias.
  name: Syntage DS MX RUG Garantias API
  phrasing_intents:
  - id: GetRugGarantia
    intent: Get one RUG movable collateral guarantee
    question: What collateral details and creditor are on a RUG guarantee?
  - id: ListRugGarantias
    intent: List an entity's RUG guarantees
    question: Which movable collateral guarantees were found for an entity in a RUG extraction?
  phrasing_ops: 2
  slug: syntage-ds-mx-rug-garantias-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: RUG operations are registry acts associated with a movable collateral guarantee. They include operation metadata, guarantee numbers, grantors, parsed boleta data, and file references when available.
  name: Syntage DS MX RUG Operaciones API
  phrasing_intents:
  - id: GetRugOperacion
    intent: Get one RUG registry operation
    question: What does a single RUG operation contain, like seat and guarantee numbers?
  - id: ListRugOperaciones
    intent: List an entity's RUG operations
    question: Which registry acts were extracted for an entity's guarantees?
  phrasing_ops: 2
  slug: syntage-ds-mx-rug-operaciones-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Certificates API from Syntage — 2 operation(s) for ds mx sat certificates.
  name: Syntage DS MX SAT Certificates API
  phrasing_intents:
  - id: GetEntityMxSatCertificates
    intent: List an entity's SAT certificates
    question: Which digital certificates has my entity been issued for electronic signatures in Mexico?
  - id: GetMxSatCertificate
    intent: Retrieve a SAT certificate
    question: How do I download the certificate file for a SAT certificate?
  phrasing_ops: 2
  slug: syntage-ds-mx-sat-certificates-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Credentials API from Syntage — 3 operation(s) for ds mx sat credentials.
  name: Syntage DS MX SAT Credentials API
  phrasing_intents:
  - id: CreateCredential
    intent: Create a SAT credential
    question: How do I add a new SAT credential for an RFC?
  - id: ListCredential
    intent: List SAT credentials
    question: Which SAT credentials does my organization have access to?
  - id: GetCredential
    intent: Get a SAT credential
    question: What type and status does a specific SAT credential have?
  - id: DeleteCredential
    intent: Delete a SAT credential
    question: How do I stop a credential from being used for new extractions?
  - id: RevalidateCredential
    intent: Revalidate a SAT credential
    question: How do I get a credential that is not valid re-checked?
  phrasing_ops: 5
  slug: syntage-ds-mx-sat-credentials-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Credit Notes API from Syntage — 5 operation(s) for ds mx sat credit notes.
  name: Syntage DS MX SAT Credit Notes API
  phrasing_intents:
  - id: ListInvoiceCreditNotes
    intent: List credit notes across invoices
    question: Which credit notes have been issued across all invoices?
  - id: ListEntityInvoiceCreditNotes
    intent: List an entity's credit notes
    question: What credit notes were extracted for a specific entity?
  - id: GetInvoiceCreditNote
    intent: Retrieve an invoice credit note
    question: What is the amount and cancellation status of a credit note?
  - id: ListInvoiceIssuedCreditNotes
    intent: List credit notes issued by an invoice
    question: Which credit notes did a given invoice issue?
  - id: ListInvoiceAppliedCreditNotes
    intent: List credit notes applied to an invoice
    question: What credit notes were applied to a given invoice?
  phrasing_ops: 5
  slug: syntage-ds-mx-sat-credit-notes-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Electronic Accounting API from Syntage — 2 operation(s) for ds mx sat electronic accounting.
  name: Syntage DS MX SAT Electronic Accounting API
  phrasing_intents:
  - id: GetElectronicAccountingRecord
    intent: Get an electronic accounting record
    question: What fiscal period and status does a given electronic accounting record have?
  - id: ListElectronicAccountingRecords
    intent: List an entity's electronic accounting records
    question: Which electronic accounting records were extracted for my entity?
  phrasing_ops: 2
  slug: syntage-ds-mx-sat-electronic-accounting-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Batch payments are derived from payment receipt CFDIs, also known as type `P` invoices. A batch payment groups one or more invoice payments into the payment transaction reported by SAT. Use batch paym
  name: Syntage DS MX SAT Invoice Batch Payments API
  phrasing_intents:
  - id: ListBatchPayment
    intent: List batch payments from invoice receipts
    question: Which batch payments were derived from my invoice payment receipts?
  - id: GetInvoiceBatchPayment
    intent: Get an invoice batch payment
    question: What payment details are in a batch payment from my invoice receipts?
  - id: ListInvoiceBatchPayments
    intent: List batch payments for an invoice
    question: Which batch payments paid a particular invoice?
  phrasing_ops: 3
  slug: syntage-ds-mx-sat-invoice-batch-payments-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Invoice Line Items API from Syntage — 3 operation(s) for ds mx sat invoice line items.
  name: Syntage DS MX SAT Invoice Line Items API
  phrasing_intents:
  - id: GetInvoiceLineItem
    intent: Get one invoice line item
    question: What product, quantity and tax is on a specific invoice line item?
  - id: ListInvoiceLineItems
    intent: List the line items on an invoice
    question: Which products and quantities are on a given invoice?
  - id: ListEntityInvoiceLineItems
    intent: List invoice line items extracted for an entity
    question: What invoice line items have been extracted for an entity?
  phrasing_ops: 3
  slug: syntage-ds-mx-sat-invoice-line-items-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Invoice payments are derived from payment receipt CFDIs, also known as type `P` invoices. A payment receipt records payment activity for a previously issued deferred invoice. Each payment belongs to a
  name: Syntage DS MX SAT Invoice Payments API
  phrasing_intents:
  - id: ListPayment
    intent: List payments on deferred invoices
    question: Which payments have been applied to deferred invoices?
  - id: GetInvoicePayment
    intent: Retrieve a deferred invoice payment
    question: What amount and balance does a deferred invoice payment have?
  - id: ListInvoicePayment
    intent: List payments on one invoice
    question: Which payments have been applied to a specific invoice?
  - id: ListTaxpayerPayment
    intent: List an entity's extracted invoice payments
    question: Which invoice payments have been extracted for an entity?
  phrasing_ops: 4
  slug: syntage-ds-mx-sat-invoice-payments-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Invoice relations represent CFDI relationships between invoices, such as substitutions, credit notes, or other SAT-defined relation types. Each relation includes the source invoice, related invoice wh
  name: Syntage DS MX SAT Invoice Relations API
  phrasing_intents:
  - id: GetInvoiceRelation
    intent: Get an invoice relation
    question: What relation type connects two invoices?
  - id: ListInvoiceRelations
    intent: List relations of an invoice
    question: Which invoices relate to a given invoice?
  - id: ListEntityInvoiceRelations
    intent: List an entity's invoice relations
    question: What relations link an invoice within a specific entity?
  phrasing_ops: 3
  slug: syntage-ds-mx-sat-invoice-relations-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Invoices represent CFDI documents issued or received by an entity. Invoice records include SAT identifiers, issuer and receiver data, monetary totals, payment status, cancellation status, invoice rela
  name: Syntage DS MX SAT Invoices API
  phrasing_intents:
  - id: GetInvoice
    intent: Get one invoice by ID
    question: How do I look up a single invoice by its ID?
  - id: TagInvoice
    intent: Add a tag to an invoice
    question: Can I add a tag to a single invoice?
  - id: UntagInvoice
    intent: Remove a tag from an invoice
    question: Can I remove one tag from a single invoice?
  - id: TagInvoicesBatch
    intent: Tag many invoices at once
    question: Can I add the same tag to up to 100 invoices in one request?
  - id: UntagInvoicesBatch
    intent: Untag many invoices at once
    question: Can I remove a tag from up to 100 invoices in one request?
  - id: GetInvoiceCFDI
    intent: Get an invoice's CFDI
    question: How do I download the CFDI for an invoice?
  - id: GetMxSatCfdi
    intent: Get parsed SAT CFDI data
    question: How do I retrieve parsed SAT CFDI data by UUID?
  - id: ListTaxpayerInvoice
    intent: List invoices extracted for an entity
    question: Which SAT CFDI invoices has Syntage extracted for a taxpayer?
  phrasing_ops: 8
  slug: syntage-ds-mx-sat-invoices-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: A tax compliance check maps the content of Opinion de Cumplimiento de Obligaciones Fiscales, an official SAT document that states whether an RFC is complying with its tax obligations. Each tax complia
  name: Syntage DS MX SAT Tax Compliance Checks API
  phrasing_intents:
  - id: GetTaxComplianceCheck
    intent: Get a taxpayer's tax compliance check
    question: Did a taxpayer pass their SAT tax compliance check?
  - id: ListTaxpayerTaxComplianceCheck
    intent: List an entity's tax compliance checks
    question: Which tax compliance checks have been run for a taxpayer?
  phrasing_ops: 2
  slug: syntage-ds-mx-sat-tax-compliance-checks-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Tax Retentions API from Syntage — 3 operation(s) for ds mx sat tax retentions.
  name: Syntage DS MX SAT Tax Retentions API
  phrasing_intents:
  - id: GetTaxRetention
    intent: Get one tax retention
    question: Can I look up a single tax retention by ID?
  - id: GetTaxRetentionCFDI
    intent: Download a tax retention CFDI
    question: Can I download the XML or PDF of a tax retention CFDI?
  - id: ListTaxpayerTaxRetention
    intent: List an entity's tax retentions
    question: Which tax retentions has an entity had?
  phrasing_ops: 3
  slug: syntage-ds-mx-sat-tax-retentions-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Tax Returns API from Syntage — 4 operation(s) for ds mx sat tax returns.
  name: Syntage DS MX SAT Tax Returns API
  phrasing_intents:
  - id: GetTaxReturn
    intent: Get a tax return by ID
    question: How do I look up a tax return by its ID?
  - id: DownloadTaxReturnPdf
    intent: Download a tax return's SAT transcript PDF
    question: Can I download the SAT transcript PDF for a tax return?
  - id: GetTaxReturnData
    intent: Extract data from a tax return
    question: Can I extract the financial data from a tax return?
  - id: ListTaxpayerTaxReturn
    intent: List an entity's tax returns
    question: Which tax returns have been extracted for an entity?
  phrasing_ops: 4
  slug: syntage-ds-mx-sat-tax-returns-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The DS MX SAT Tax Status API from Syntage — 3 operation(s) for ds mx sat tax status.
  name: Syntage DS MX SAT Tax Status API
  phrasing_intents:
  - id: ListTaxStatus
    intent: List tax status records
    question: Which tax status records are available to my organization?
  - id: GetTaxStatus
    intent: Get one tax status record
    question: What identity, address and activities are on file for a tax status record?
  - id: ListTaxpayerTaxStatus
    intent: Get an entity's tax status records
    question: What tax status records have been extracted for an entity?
  phrasing_ops: 3
  slug: syntage-ds-mx-sat-tax-status-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Syntage Score calculates an internal score for a company entity from SAT annual tax return data and tax compliance data.
  name: Syntage DS Syntage Score API
  phrasing_intents:
  - id: CalculateSyntageScore
    intent: Start a Syntage Score calculation
    question: How do I kick off a Syntage Score calculation for a company?
  phrasing_ops: 1
  slug: syntage-ds-syntage-score-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Employees Insight API from Syntage — 1 operation(s) for employees insight.
  name: Syntage Employees Insight API
  phrasing_intents:
  - id: GetEmployeesInsight
    intent: Get payroll employee counts per period
    question: How many employees did my payroll cover each period?
  phrasing_ops: 1
  slug: syntage-employees-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: An Entity is a resource that represents a person or company. Entities can be added via Add Entity, or automatically when a credential is validated (when the status becomes "valid"). This resource cont
  name: Syntage Entities API
  phrasing_intents:
  - id: ListEntity
    intent: List entities in my organization
    question: Which taxpayers are registered in my organization?
  - id: AddEntity
    intent: Add a taxpayer entity
    question: How do I add a new taxpayer to my organization?
  - id: GetEntity
    intent: Retrieve a taxpayer entity
    question: What taxpayer information is stored for a given entity?
  - id: UpdateEntity
    intent: Rename or retag an entity
    question: Can I change an entity's name?
  - id: DeleteEntity
    intent: Delete a taxpayer entity
    question: How do I remove a taxpayer entity and its data?
  - id: TagEntitiesBatch
    intent: Tag several entities at once
    question: Can I add the same tag to many entities in one request?
  - id: UntagEntitiesBatch
    intent: Remove a tag from several entities
    question: How do I remove a tag from many entities at once?
  - id: ListEntityTags
    intent: List an entity's tags
    question: Which tags are assigned to a specific entity?
  phrasing_ops: 15
  slug: syntage-entities-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: 'Events record meaningful changes to resources in your organization. When something changes, Syntage creates an Event resource. For example, submitting an entity''s SAT credential can create credential '
  name: Syntage Events API
  phrasing_intents:
  - id: ListEvent
    intent: List recent events across the organization
    question: What events have happened across my whole organization recently?
  - id: GetEvent
    intent: Retrieve a single event
    question: What exactly happened in a particular event?
  - id: DeleteEvent
    intent: Delete an event
    question: How do I delete an event I no longer need?
  - id: ListEntityEvents
    intent: List an entity's recent events
    question: What events have happened to a specific entity?
  phrasing_ops: 4
  slug: syntage-events-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Expenditures Insight API from Syntage — 1 operation(s) for expenditures insight.
  name: Syntage Expenditures Insight API
  phrasing_intents:
  - id: GetExpendituresInsight
    intent: Get expenditures for an entity
    question: How has an entity spent money over time?
  phrasing_ops: 1
  slug: syntage-expenditures-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Export invoices data in csv or xlsx format. Once you requested an export you will receive an email with a link to download the generated file
  name: Syntage Exports API
  phrasing_intents:
  - id: CreateExport
    intent: Export a collection or report
    question: How do I export a collection of entities as CSV or Excel?
  - id: GetExport
    intent: Check an export's status
    question: Has my export finished processing?
  phrasing_ops: 2
  slug: syntage-exports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Extractions are tasks that retrieve data for an entity from a datasource. They are used to collect invoices, tax returns, tax status, tax compliance checks, RPC records, RUG guarantees, Buró de Crédit
  name: Syntage Extractions API
  phrasing_intents:
  - id: CreateExtraction
    intent: Request an extraction
    question: How do I request an extraction for a taxpayer?
  - id: ListExtraction
    intent: List extractions
    question: Which extractions have been run for a taxpayer?
  - id: GetExtraction
    intent: Get an extraction
    question: What is the status and timing of an extraction?
  - id: StopExtraction
    intent: Cancel a pending or running extraction
    question: How do I stop an extraction that is still running?
  phrasing_ops: 4
  slug: syntage-extractions-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Files associated to resources
  name: Syntage Files API
  phrasing_intents:
  - id: GetFile
    intent: Get a file's metadata
    question: What type, filename and size does a file have?
  - id: DownloadFile
    intent: Download a file's content
    question: How do I download the actual content of a file?
  phrasing_ops: 2
  slug: syntage-files-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Financial Institutions Insight API from Syntage — 1 operation(s) for financial institutions insight.
  name: Syntage Financial Institutions Insight API
  phrasing_intents:
  - id: GetFinancialInstitutionsInsight
    intent: List financial institutions an entity transacted with
    question: Which banks and financial institutions has my entity paid?
  phrasing_ops: 1
  slug: syntage-financial-institutions-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Financial Ratios Insight API from Syntage — 1 operation(s) for financial ratios insight.
  name: Syntage Financial Ratios Insight API
  phrasing_intents:
  - id: GetFinancialRatiosInsight
    intent: Get computed financial ratios per year
    question: What liquidity, leverage, profitability and efficiency ratios does Syntage compute for a company?
  phrasing_ops: 1
  slug: syntage-financial-ratios-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Government Customers Insight API from Syntage — 1 operation(s) for government customers insight.
  name: Syntage Government Customers Insight API
  phrasing_intents:
  - id: GetGovernmentCustomersInsight
    intent: See government customers and their revenue share
    question: Which of my customers are Mexican government bodies?
  phrasing_ops: 1
  slug: syntage-government-customers-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Income Statement Insight API from Syntage — 1 operation(s) for income statement insight.
  name: Syntage Income Statement Insight API
  phrasing_intents:
  - id: GetMetricsIncomeStatementInsight
    intent: Get an entity's income statement metrics
    question: What revenue and expenses does an entity report on its income statement?
  phrasing_ops: 1
  slug: syntage-income-statement-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Insight exports return supported entity insights as CSV or XLSX files.
  name: Syntage Insight Exports API
  phrasing_intents:
  - id: ExportInsight
    intent: Export an entity insight as CSV or XLSX
    question: Can I download an entity's insights as a spreadsheet?
  phrasing_ops: 1
  slug: syntage-insight-exports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Invoicing Annual Comparison Insight API from Syntage — 1 operation(s) for invoicing annual comparison insight.
  name: Syntage Invoicing Annual Comparison Insight API
  phrasing_intents:
  - id: GetInvoicingAnnualComparison
    intent: Compare invoicing totals year over year
    question: How has my invoicing activity changed year over year?
  phrasing_ops: 1
  slug: syntage-invoicing-annual-comparison-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Invoicing Blacklist Insight API from Syntage — 1 operation(s) for invoicing blacklist insight.
  name: Syntage Invoicing Blacklist Insight API
  phrasing_intents:
  - id: GetInvoicingBlacklistInsight
    intent: Get invoicing blacklist insight
    question: Which counterparties on the SAT's Artículo 69-B blacklist has my entity transacted with?
  phrasing_ops: 1
  slug: syntage-invoicing-blacklist-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Invoicing Concentration Insight API from Syntage — 1 operation(s) for invoicing concentration insight.
  name: Syntage Invoicing Concentration Insight API
  phrasing_intents:
  - id: GetInvoicingConcentrationInsight
    intent: 'Deprecated: Get invoicing concentration (top 10)'
    question: Which invoices make up the top 10 concentration for an entity?
  phrasing_ops: 1
  slug: syntage-invoicing-concentration-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Mexico Addresses API from Syntage — 1 operation(s) for mexico addresses.
  name: Syntage Mexico Addresses API
  phrasing_intents:
  - id: GetMxAddressesByPostalCode
    intent: Find addresses for a Mexican postal code
    question: Which neighborhoods and addresses match a Mexican postal code?
  phrasing_ops: 1
  slug: syntage-mexico-addresses-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Moratory Interest Insight API from Syntage — 1 operation(s) for moratory interest insight.
  name: Syntage Moratory Interest Insight API
  phrasing_intents:
  - id: GetMoratoryInterestInsight
    intent: Get moratory interest charges
    question: How much moratory interest has my entity been charged over the last year?
  phrasing_ops: 1
  slug: syntage-moratory-interest-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Products and Services Insight API from Syntage — 2 operation(s) for products and services insight.
  name: Syntage Products and Services Insight API
  phrasing_intents:
  - id: GetProductsAndServicesBoughtInsight
    intent: List products and services an entity bought
    question: Which products and services has a customer bought from us?
  - id: GetProductsAndServicesSoldInsight
    intent: List products and services an entity sold
    question: Which products and services has a customer sold to us?
  phrasing_ops: 2
  slug: syntage-products-and-services-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Reports group entity insights into a configurable layout. A report is rendered in the dashboard's Reports section and can be downloaded as a PDF document with the [Exports API](/api-reference/exports/
  name: Syntage Reports API
  phrasing_intents:
  - id: ListReports
    intent: List reports
    question: Which built-in, personal and organizational reports do I have access to?
  - id: CreateReport
    intent: Create a custom report
    question: How do I build a custom report from my own insight entries?
  - id: GetReport
    intent: Get a report
    question: How do I fetch a report by its ID?
  - id: UpdateReport
    intent: Update a custom report
    question: Can I change the insight layout of a report I already created?
  - id: DeleteReport
    intent: Delete a custom report
    question: How do I delete a report I no longer need?
  phrasing_ops: 5
  slug: syntage-reports-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Risks Insight API from Syntage — 1 operation(s) for risks insight.
  name: Syntage Risks Insight API
  phrasing_intents:
  - id: GetRisksInsight
    intent: Get risk calculations for an entity
    question: What concentration and insolvency risks does Syntage see for my entity?
  phrasing_ops: 1
  slug: syntage-risks-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The RPC Shareholders Insight API from Syntage — 1 operation(s) for rpc shareholders insight.
  name: Syntage RPC Shareholders Insight API
  phrasing_intents:
  - id: GetRpcShareholdersInsight
    intent: Get RPC shareholder information (deprecated)
    question: Can I still get RPC shareholder data through the deprecated endpoint?
  phrasing_ops: 1
  slug: syntage-rpc-shareholders-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Sales Revenue Insight API from Syntage — 1 operation(s) for sales revenue insight.
  name: Syntage Sales Revenue Insight API
  phrasing_intents:
  - id: GetSalesRevenueInsight
    intent: Get an entity's sales revenue
    question: How much has my entity earned from issued invoices?
  phrasing_ops: 1
  slug: syntage-sales-revenue-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Scheduler Rules API from Syntage — 2 operation(s) for scheduler rules.
  name: Syntage Scheduler Rules API
  phrasing_intents:
  - id: CreateSchedulerRule
    intent: Schedule an extractor to run on a scheduler
    question: How do I run an extractor on a scheduler?
  - id: GetTSchedulerRule
    intent: Get a scheduler rule
    question: What extractor and cron does a scheduler rule use?
  - id: UpdateSchedulerRule
    intent: Change an extractor's schedule or options
    question: Can I change the cron schedule of an existing scheduler rule?
  - id: DeleteSchedulerRule
    intent: Delete a scheduler rule
    question: How do I stop a scheduled extractor by deleting its rule?
  phrasing_ops: 4
  slug: syntage-scheduler-rules-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Schedulers API from Syntage — 2 operation(s) for schedulers.
  name: Syntage Schedulers API
  phrasing_intents:
  - id: CreateScheduler
    intent: Create a recurring data extraction scheduler
    question: How do I create a scheduler that runs my extraction rules on a recurring basis?
  - id: ListSchedulers
    intent: List data extraction schedulers
    question: Which schedulers are set up to run my data extractions?
  - id: GetTScheduler
    intent: Get a scheduler and its rules
    question: What rules does a particular scheduler run?
  - id: UpdateScheduler
    intent: Rename or enable a scheduler
    question: Can I rename an existing scheduler?
  - id: DeleteScheduler
    intent: Delete a scheduler
    question: How do I remove a scheduler I no longer need?
  phrasing_ops: 5
  slug: syntage-schedulers-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Scores Insight API from Syntage — 4 operation(s) for scores insight.
  name: Syntage Scores Insight API
  phrasing_intents:
  - id: GetScoresInsight
    intent: Get an entity's aggregated scores
    question: What is this entity's overall score across all sources?
  - id: GetSyntageScoreDistribution
    intent: Get the Syntage Score distribution
    question: How are Syntage Scores distributed across score buckets?
  - id: GetBuroDeCreditoSummaryInsight
    intent: Get Buró de Crédito summaries for an entity
    question: What Buró de Crédito scores has this entity received?
  - id: ExportBuroDeCreditoSummaryInsight
    intent: Export Buró de Crédito summaries
    question: Can I export an entity's Buró de Crédito summaries as CSV or XLSX?
  phrasing_ops: 4
  slug: syntage-scores-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Shareholders represent individuals or entities that own shares in a company. This resource provides information about shareholders, their relationships with entities, and the sources of shareholder in
  name: Syntage Shareholders API
  phrasing_intents:
  - id: GetEntityShareholders
    intent: List shareholders of an entity
    question: Who owns shares in a specific company?
  - id: CreateEntityShareholder
    intent: Add a shareholder to an entity
    question: How do I add a person as a shareholder of a company?
  - id: GetShareholders
    intent: List shareholders across all entities
    question: Which shareholders exist across my whole organization?
  - id: GetShareholder
    intent: Get a shareholder
    question: What details are stored for one shareholder?
  - id: UpdateShareholder
    intent: Update a shareholder's name or RFC
    question: Can I correct a shareholder's name or RFC?
  - id: DeleteShareholder
    intent: Delete a shareholder
    question: How do I delete a shareholder record?
  - id: GetShareholderRelations
    intent: List an entity relationships for a shareholder
    question: Which companies is a given shareholder linked to?
  - id: GetShareholderRelation
    intent: Get one shareholder relation
    question: What shares and ownership direction does a specific shareholder relation have?
  phrasing_ops: 14
  slug: syntage-shareholders-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Shareholders Insight API from Syntage — 1 operation(s) for shareholders insight.
  name: Syntage Shareholders Insight API
  phrasing_intents:
  - id: GetShareholdersInsight
    intent: Get shareholder insight for an entity
    question: Who are the shareholders of a company according to Company Verification?
  phrasing_ops: 1
  slug: syntage-shareholders-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Summary Insight API from Syntage — 1 operation(s) for summary insight.
  name: Syntage Summary Insight API
  phrasing_intents:
  - id: GetSummaryInsight
    intent: Get an entity's summary insight
    question: What does the entity profile say about the company's tax regimes and annual return?
  phrasing_ops: 1
  slug: syntage-summary-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Tags API from Syntage — 2 operation(s) for tags.
  name: Syntage Tags API
  phrasing_intents:
  - id: ListTags
    intent: List tags available for resources
    question: Which tags can I assign to my resources?
  - id: CreateTag
    intent: Create a tag for a resource type
    question: How do I create a tag that can be applied to a resource type?
  - id: UpdateTag
    intent: Rename or recolor a tag
    question: Can I change a tag's name or color?
  - id: DeleteTag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  phrasing_ops: 4
  slug: syntage-tags-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Trial Balance Insight API from Syntage — 1 operation(s) for trial balance insight.
  name: Syntage Trial Balance Insight API
  phrasing_intents:
  - id: GetTrialBalanceInsight
    intent: Get trial balance insight for an entity
    question: How do I get trial balance accounts for an entity?
  phrasing_ops: 1
  slug: syntage-trial-balance-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Vendor Concentration Insight API from Syntage — 1 operation(s) for vendor concentration insight.
  name: Syntage Vendor Concentration Insight API
  phrasing_intents:
  - id: GetVendorConcentrationInsight
    intent: See how much one vendor dominates an entity's invoices
    question: Which vendor is responsible for most of my invoices?
  phrasing_ops: 1
  slug: syntage-vendor-concentration-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: The Vendor Network Insight API from Syntage — 1 operation(s) for vendor network insight.
  name: Syntage Vendor Network Insight API
  phrasing_intents:
  - id: GetVendorNetwork
    intent: See vendors an entity buys from and their cancellation rates
    question: Which vendors has my entity purchased from, and what are their cancellation rates?
  phrasing_ops: 1
  slug: syntage-vendor-network-insight-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Webhook endpoints tell Syntage where to deliver events for your organization. Each endpoint includes the HTTPS delivery URL, subscribed event types, enabled state, payload content type, and signing se
  name: Syntage Webhook Endpoints API
  phrasing_intents:
  - id: CreateWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I get Syntage to send matching events to my own HTTPS URL?
  - id: ListWebhookEndpoint
    intent: List webhook endpoints
    question: Which webhook endpoints are configured for my organization?
  - id: GetWebhookEndpoint
    intent: Get a webhook endpoint
    question: What URL and events does a given webhook endpoint subscribe to?
  - id: UpdateWebhookEndpoint
    intent: Replace a webhook endpoint
    question: Can I change which events a webhook endpoint listens for?
  - id: DeleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop Syntage from sending matching events to an endpoint?
  phrasing_ops: 5
  slug: syntage-webhook-endpoints-api
- baseURL: https://api.syntage.com
  baseurl_source: declared
  description: Webhook requests are delivery attempts from Syntage to a webhook endpoint. Use them to monitor delivery status, inspect failed deliveries, and connect an event to the endpoint that received it.
  name: Syntage Webhook Requests API
  phrasing_intents:
  - id: ListWebhookRequest
    intent: List webhook delivery attempts
    question: Which webhook calls did my endpoint miss?
  - id: GetWebhookRequest
    intent: Inspect one webhook delivery attempt
    question: How do I check whether a specific webhook call succeeded?
  phrasing_ops: 2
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
  title: Syntage Business Capability Map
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
random_paper: 3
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
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.86
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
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
  previous_composite: 53.9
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
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  url: https://artifacts.apis.io/syntage/skills/syntage-credit-risk-insights.md
- name: Onboard an entity and extract SAT fiscal data
  slug: syntage-onboard-and-extract
  url: https://artifacts.apis.io/syntage/skills/syntage-onboard-and-extract.md
- name: Subscribe to Syntage events with webhooks
  slug: syntage-webhooks-subscribe
  url: https://artifacts.apis.io/syntage/skills/syntage-webhooks-subscribe.md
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
