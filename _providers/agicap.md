---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 129
  human_in_the_loop: 2
  name: Agicap Agentic Access
  operation_count: 235
  slug: agicap-agentic-access
  summary_line: 235 operations · 129 acting · 2 human-in-the-loop
api_count: 19
apis:
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Account reports API from Agicap — 2 operation(s) for account reports.
  name: Agicap Account reports API
  phrasing_intents:
  - id: AccountReports_ListAccountReports
    intent: List bank account reports
    question: Which bank account reports have been imported for a connection?
  - id: AccountReports_DownloadAccountReport
    intent: Download an account report
    question: How do I download the file behind an account report?
  phrasing_ops: 2
  slug: agicap-account-reports-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Accrued interests API from Agicap — 1 operation(s) for accrued interests.
  name: Agicap Accrued interests API
  phrasing_intents:
  - id: AccruedInterestsPublicApi_GetAccruedInterestsByCurrency
    intent: Get accrued interest on an entity
    question: How much interest has accrued on an investment entity?
  phrasing_ops: 1
  slug: agicap-accrued-interests-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Analytical Plan API from Agicap — 4 operation(s) for analytical plan.
  name: Agicap Analytical Plan API
  phrasing_intents:
  - id: AnalyticalPlanPublicApi_GetAnalyticalAxes
    intent: List analytical axes for an entity
    question: What analytical axes and their codes exist for my entity?
  - id: AnalyticalPlanPublicApi_BulkCreate
    intent: Create analytical axes in bulk
    question: How do I add several analytical axes and codes to an entity at once?
  - id: AnalyticalPlanPublicApi_BulkDelete
    intent: Delete analytical axes in bulk
    question: Can I remove several analytical axes from an entity in one call?
  - id: AnalyticalPlanPublicApi_BulkUpdate
    intent: Update analytical axes in bulk
    question: How do I change several analytical axes and their codes in one request?
  phrasing_ops: 4
  slug: agicap-analytical-plan-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Anything API from Agicap — 2 operation(s) for anything.
  name: Agicap Anything API
  phrasing_intents:
  - id: deletePublicHttpbinV1Anything
    intent: Echo back a DELETE request's data
    question: Can I DELETE something and still get the request echoed back?
  - id: getPublicHttpbinV1Anything
    intent: Echo back anything sent in a request
    question: How do I see what my request looked like to the server?
  - id: patchPublicHttpbinV1Anything
    intent: Echo back a PATCH request's data
    question: How do I PATCH data and see it echoed back?
  - id: postPublicHttpbinV1Anything
    intent: Echo back a POST request's data
    question: How do I send a POST body and get it back unchanged?
  - id: putPublicHttpbinV1Anything
    intent: Echo back a PUT request's data
    question: Can I PUT data and get it back exactly as sent?
  - id: deletePublicHttpbinV1AnythingByAnything
    intent: Echo anything back from a DELETE
    question: Can I delete something and have it echoed back?
  - id: getPublicHttpbinV1AnythingByAnything
    intent: Echo back anything sent to a path segment
    question: How do I send a path segment and get it echoed back?
  - id: patchPublicHttpbinV1AnythingByAnything
    intent: Echo anything back from a PATCH
    question: What does the PATCH anything endpoint echo?
  phrasing_ops: 10
  slug: agicap-anything-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Authentication API from Agicap — 7 operation(s) for authentication.
  name: Agicap Authentication API
  phrasing_intents:
  - id: postPublicAuthV1Token
    intent: Generate an access token for the public API
    question: How do I get a bearer token to call the Agicap public API?
  - id: getPublicHttpbinV1BasicAuthByUserByPasswd
    intent: Test HTTP Basic Auth with a username and password
    question: Can I test Basic Auth against the public API by passing credentials in the URL?
  - id: getPublicHttpbinV1Bearer
    intent: Test bearer token authentication
    question: How do I test bearer token authentication against the public API?
  - id: getPublicHttpbinV1DigestAuthByQopByUserByPasswd
    intent: Test Digest Auth with quality of protection
    question: Can I test Digest Auth against the public API with auth or auth-int quality of protection?
  - id: getPublicHttpbinV1DigestAuthByQopByUserByPasswdByAlgorithm
    intent: Request a digest-auth challenge with an algorithm
    question: How do I trigger a digest authentication challenge with a specific quality-of-protection?
  - id: getPublicHttpbinV1DigestAuthByQopByUserByPasswdByAlgorithmByStaleAfter
    intent: Request a digest-auth challenge with stale-after
    question: Can I ask for a digest challenge that becomes stale after a given time?
  - id: getPublicHttpbinV1HiddenBasicAuthByUserByPasswd
    intent: Request a hidden basic-auth challenge
    question: How do I prompt the browser for basic authentication without a challenge dialog?
  phrasing_ops: 7
  slug: agicap-authentication-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Bank accounts API from Agicap — 1 operation(s) for bank accounts.
  name: Agicap Bank accounts API
  phrasing_intents:
  - id: Accounts_ListAccounts
    intent: List bank accounts
    question: Which bank accounts does my organization have in Agicap?
  phrasing_ops: 1
  slug: agicap-bank-accounts-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Bank files API from Agicap — 2 operation(s) for bank files.
  name: Agicap Bank files API
  phrasing_intents:
  - id: BankFiles_ListBankFilesOfConnection
    intent: List bank files for a connection
    question: Which bank files have been imported into a connection?
  - id: BankFiles_PushBankFile
    intent: Import a bank file into a connection
    question: How do I import a bank statement file into a connection?
  - id: BankFiles_DeleteConnection
    intent: Delete a bank file
    question: How do I remove an imported bank file?
  - id: BankFiles_GetNormalizedFile
    intent: Download a bank file
    question: How do I download a bank file that was imported?
  phrasing_ops: 4
  slug: agicap-bank-files-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Beta API from Agicap — 16 operation(s) for beta.
  name: Agicap Beta API
  phrasing_intents:
  - id: Beta_ClientCreditNoteAttachReadable
    intent: Attach a readable to a client credit note
    question: How do I attach a readable file to a client credit note?
  - id: Beta_ClientCreditNoteUnattachReadable
    intent: Remove a readable from a client credit note
    question: How do I detach a readable from a client credit note?
  - id: Beta_ClientInvoiceAttachReadable
    intent: Attach a readable to a client invoice
    question: How do I attach a readable file to a client invoice?
  - id: Beta_ClientInvoiceUnattachReadable
    intent: Remove a readable from a client invoice
    question: How do I detach a readable from a client invoice?
  - id: Beta_SupplierCreditNoteAttachReadable
    intent: Attach a readable to a supplier credit note
    question: How do I attach a readable file to a supplier credit note?
  - id: Beta_SupplierCreditNoteUnattachReadable
    intent: Remove a readable from a supplier credit note
    question: How do I detach a readable from a supplier credit note?
  - id: Beta_SupplierInvoiceAttachReadable
    intent: Attach a readable to a supplier invoice
    question: How do I attach a readable file to a supplier invoice?
  - id: Beta_SupplierInvoiceUnattachReadable
    intent: Remove a readable from a supplier invoice
    question: How do I detach a readable from a supplier invoice?
  phrasing_ops: 16
  slug: agicap-beta-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Card expenses bank journal API from Agicap — 1 operation(s) for card expenses bank journal.
  name: Agicap Card expenses bank journal API
  phrasing_intents:
  - id: GetAccountingTransactionLines
    intent: Export card expense bank journal entries
    question: How do I export the bank journal entries of my card expenses to my accounting software?
  phrasing_ops: 1
  slug: agicap-card-expenses-bank-journal-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Causales API from Agicap — 1 operation(s) for causales.
  name: Agicap Causales API
  phrasing_intents:
  - id: CreateCausales
    intent: Create treasury causales
    question: How do I create treasury causales for an entity?
  phrasing_ops: 1
  slug: agicap-causales-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Client addresses API from Agicap — 1 operation(s) for client addresses.
  name: Agicap Client addresses API
  phrasing_intents:
  - id: DeleteClientAddresses
    intent: Delete client addresses in bulk
    question: How do I bulk delete addresses from clients?
  - id: ListClientAddresses
    intent: List client addresses for an entity
    question: Which addresses are on file for my clients?
  - id: CreateClientAddresses
    intent: Create client addresses in bulk
    question: Can I bulk create addresses for clients by their external ID?
  - id: UpdateClientAddresses
    intent: Update client addresses in bulk
    question: How do I bulk update the addresses on several clients?
  phrasing_ops: 4
  slug: agicap-client-addresses-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Client Credit Notes API from Agicap — 2 operation(s) for client credit notes.
  name: Agicap Client Credit Notes API
  phrasing_intents:
  - id: ClientCreditNote_GetClientCreditNotes
    intent: List client credit notes (v1)
    question: Which client credit notes exist for a connection in the v1 API?
  - id: ClientCreditNote_CreateClientCreditNotes
    intent: Create client credit notes (v1)
    question: How do I create a client credit note in the v1 API?
  - id: ClientCreditNote_UpdateClientCreditNotes
    intent: Update client credit notes (v1)
    question: How do I update client credit notes through the v1 API?
  - id: getPublicBusinessDocumentsV2EntitiesByEntityidConnectionsByConnectionidClientCreditNotes
    intent: List client credit notes (v2)
    question: Which client credit notes exist for a connection in the v2 API?
  - id: ClientCreditNote_CreateClientCreditNotesV2
    intent: Create client credit notes (v2)
    question: How do I create a client credit note in the v2 API?
  - id: ClientCreditNote_UpdateClientCreditNotesV2
    intent: Update client credit notes (v2)
    question: How do I update client credit notes through the v2 API?
  phrasing_ops: 6
  slug: agicap-client-credit-notes-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Client Invoices API from Agicap — 2 operation(s) for client invoices.
  name: Agicap Client Invoices API
  phrasing_intents:
  - id: ClientInvoice_GetClientInvoices
    intent: List client invoices (v1)
    question: Which client invoices are due or paid in my v1 connection?
  - id: ClientInvoice_CreateClientInvoices
    intent: Create client invoices (v1)
    question: How do I create a client invoice in my v1 connection?
  - id: ClientInvoice_UpdateClientInvoices
    intent: Update client invoices (v1)
    question: How do I mark a v1 client invoice as paid?
  - id: ClientInvoice_GetClientInvoicesV2
    intent: List a connection's client invoices
    question: Which client invoices have I created through my accounting connection?
  - id: postPublicBusinessDocumentsV2EntitiesByEntityidConnectionsByConnectionidClientInvoices
    intent: Create client invoices
    question: How do I create a new client invoice?
  - id: putPublicBusinessDocumentsV2EntitiesByEntityidConnectionsByConnectionidClientInvoices
    intent: Update or delete client invoices in bulk
    question: How do I flag a client invoice as paid with the v2 API?
  phrasing_ops: 6
  slug: agicap-client-invoices-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Client Quotes API from Agicap — 2 operation(s) for client quotes.
  name: Agicap Client Quotes API
  phrasing_intents:
  - id: ClientQuote_GetClientQuotes
    intent: List client quotes (v1)
    question: Which client quotes have been sent or accepted on the v1 API?
  - id: ClientQuote_CreateClientQuotes
    intent: Create client quotes (v1)
    question: How do I create a new client quote on the v1 API?
  - id: ClientQuote_UpdateClientQuotes
    intent: Update client quotes (v1)
    question: How do I update client quotes through the v1 API?
  - id: getPublicBusinessDocumentsV2EntitiesByEntityidConnectionsByConnectionidClientQuotes
    intent: List client quotes (v2)
    question: Which client quotes exist in the v2 API?
  - id: ClientQuote_CreateClientQuotesV2
    intent: Send a client quote
    question: How do I send a quote to a client through a connection?
  - id: ClientQuote_UpdateClientQuotesV2
    intent: Update client quotes (v2)
    question: How do I update client quotes through the v2 API?
  phrasing_ops: 6
  slug: agicap-client-quotes-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Clients API from Agicap — 1 operation(s) for clients.
  name: Agicap Clients API
  phrasing_intents:
  - id: DeleteClients
    intent: Delete clients by external ID
    question: Can I delete clients that have linked invoices or credit notes?
  - id: ListClients
    intent: List clients for an entity
    question: Which clients are set up for my AR entity?
  - id: CreateClients
    intent: Create clients in bulk
    question: Can I add new clients to an entity in one request?
  - id: UpdateClients
    intent: Update clients in bulk
    question: Can I update several clients at once by their Agicap ID?
  phrasing_ops: 4
  slug: agicap-clients-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Cookies API from Agicap — 4 operation(s) for cookies.
  name: Agicap Cookies API
  phrasing_intents:
  - id: getPublicHttpbinV1Cookies
    intent: Read the cookies set on the test server
    question: What cookies has the test server set?
  - id: getPublicHttpbinV1CookiesDelete
    intent: Delete cookies on the test server
    question: How do I clear cookies set on the test server?
  - id: getPublicHttpbinV1CookiesSet
    intent: Set cookies and redirect to the cookie list
    question: Can I set a cookie on the browser from a GET request and follow the redirect to see it?
  - id: getPublicHttpbinV1CookiesSetByNameByValue
    intent: Set one cookie on the test server
    question: How do I set a single cookie on the test server?
  phrasing_ops: 4
  slug: agicap-cookies-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Credit limit API from Agicap — 1 operation(s) for credit limit.
  name: Agicap Credit limit API
  phrasing_intents:
  - id: DeleteClientCreditLimits
    intent: Delete client credit limits
    question: How do I remove credit limits from clients?
  - id: ListClientCreditLimits
    intent: List credit limits for clients
    question: What credit limits are set for my clients?
  - id: CreateClientCreditLimits
    intent: Add credit limits for new clients
    question: How do I set a credit limit on a new client?
  - id: UpdateClientCreditLimits
    intent: Update existing client credit limits
    question: How do I raise the credit limit on clients I already have?
  phrasing_ops: 4
  slug: agicap-credit-limit-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Delivery Notes API from Agicap — 1 operation(s) for delivery notes.
  name: Agicap Delivery Notes API
  phrasing_intents:
  - id: DeliveryNote_GetDeliveryNotes
    intent: List delivery notes
    question: What delivery notes have I sent to a customer?
  - id: DeliveryNote_CreateDeliveryNotes
    intent: Create delivery notes
    question: How do I send a new delivery note to a customer?
  - id: DeliveryNote_UpdateDeliveryNotes
    intent: Update delivery notes
    question: Can I update existing delivery notes in bulk?
  phrasing_ops: 3
  slug: agicap-delivery-notes-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Dynamic data API from Agicap — 9 operation(s) for dynamic data.
  name: Agicap Dynamic data API
  phrasing_intents:
  - id: getPublicHttpbinV1Base64ByValue
    intent: Decode a base64url string
    question: How do I decode a base64url-encoded string?
  - id: getPublicHttpbinV1BytesByN
    intent: Get random bytes
    question: Can I get a set of random bytes back from the server?
  - id: deletePublicHttpbinV1DelayByDelay
    intent: Send a DELETE that returns after a delay
    question: Can I send a DELETE request that waits a few seconds before it responds?
  - id: getPublicHttpbinV1DelayByDelay
    intent: Delay a response
    question: Can I make a request wait a few seconds before replying?
  - id: patchPublicHttpbinV1DelayByDelay
    intent: Delay a PATCH response
    question: Can I PATCH a delayed response?
  - id: postPublicHttpbinV1DelayByDelay
    intent: Delay a POST response
    question: Can I POST a delayed response?
  - id: putPublicHttpbinV1DelayByDelay
    intent: Delay a PUT response
    question: Can I PUT a delayed response?
  - id: getPublicHttpbinV1Drip
    intent: Drip data over time
    question: Can I stream data slowly over a set time?
  phrasing_ops: 13
  slug: agicap-dynamic-data-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The E-Reporting API from Agicap — 1 operation(s) for e-reporting.
  name: Agicap E-Reporting API
  phrasing_intents:
  - id: AddB2CTransaction
    intent: Report a B2C transaction for e-reporting
    question: How do I report a B2C sale to the French tax authority for e-reporting?
  phrasing_ops: 1
  slug: agicap-e-reporting-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Entities API from Agicap — 2 operation(s) for entities.
  name: Agicap Entities API
  phrasing_intents:
  - id: Organizations_ListOrganizations
    intent: List organizations
    question: Which organizations can my access token see?
  - id: Organizations_ListEntities
    intent: List an organization's entities
    question: What entities belong to a given organization?
  phrasing_ops: 2
  slug: agicap-entities-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Export API from Agicap — 4 operation(s) for export.
  name: Agicap Export API
  phrasing_intents:
  - id: MarkAsImported
    intent: Report bank journal entries as imported
    question: How do I tell Agicap that some exported bank journal entries were imported into my accounting system?
  - id: MarkAsNotImported
    intent: Report entries that failed to import
    question: Some exported bank journal entries failed to import into our accounting system, how do I report that?
  - id: GetBankJournalExports
    intent: List bank journal exports
    question: Which bank journal exports have been made for my entity?
  - id: GetExport
    intent: Get a bank journal export
    question: How do I download the entries in a bank journal export?
  - id: Export
    intent: Export bank journal entries
    question: How do I export the bank journal entries ready to be exported?
  phrasing_ops: 5
  slug: agicap-export-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The External contacts API from Agicap — 1 operation(s) for external contacts.
  name: Agicap External contacts API
  phrasing_intents:
  - id: DeleteExternalContacts
    intent: Delete external contacts
    question: How do I remove external contacts from an AR client?
  - id: ListExternalContacts
    intent: List external contacts for an entity
    question: Which external contacts are set up for an AR client?
  - id: CreateExternalContacts
    intent: Create external contacts
    question: How do I add new external contacts for an AR client?
  - id: UpdateExternalContacts
    intent: Update external contacts
    question: How do I change an external contact's details?
  phrasing_ops: 4
  slug: agicap-external-contacts-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Financial investments API from Agicap — 2 operation(s) for financial investments.
  name: Agicap Financial investments API
  phrasing_intents:
  - id: FinancialInvestmentsPublicApi_GetInvestments
    intent: List an entity's financial investments
    question: Which financial investments does a company hold?
  - id: FinancialInvestmentsPublicApi_GetInvestmentDetails
    intent: Get a financial investment and its instalments
    question: What are the instalments of a financial investment?
  phrasing_ops: 2
  slug: agicap-financial-investments-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Financings API from Agicap — 2 operation(s) for financings.
  name: Agicap Financings API
  phrasing_intents:
  - id: Financings_GetFinancingsOfEntityAsBorrower
    intent: List financings where an entity is borrower
    question: Which intragroup financings has a particular company borrowed?
  - id: Financings_GetFinancingsOfEntityAsLender
    intent: List financings where an entity is lender
    question: Which intragroup financings has a company lent out?
  phrasing_ops: 2
  slug: agicap-financings-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The HTTP Methods API from Agicap — 5 operation(s) for http methods.
  name: Agicap HTTP Methods API
  phrasing_intents:
  - id: deletePublicHttpbinV1Delete
    intent: Delete a test resource
    question: How do I delete a test resource through the public HTTPBin endpoint?
  - id: getPublicHttpbinV1Get
    intent: Read a test resource
    question: How do I read a test resource through the public HTTPBin endpoint?
  - id: patchPublicHttpbinV1Patch
    intent: Update a test resource
    question: How do I update a test resource through the public HTTPBin endpoint?
  - id: postPublicHttpbinV1Post
    intent: Create a test resource
    question: How do I create a test resource through the public HTTPBin endpoint?
  - id: putPublicHttpbinV1Put
    intent: Replace a test resource
    question: How do I replace a test resource through the public HTTPBin endpoint?
  phrasing_ops: 5
  slug: agicap-http-methods-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Images API from Agicap — 5 operation(s) for images.
  name: Agicap Images API
  phrasing_intents:
  - id: getPublicHttpbinV1Image
    intent: Get a test image matching my Accept header
    question: Can I get a test image that matches the media type I ask for?
  - id: getPublicHttpbinV1ImageJpeg
    intent: Get a test JPEG image
    question: Can I download a test image as JPEG?
  - id: getPublicHttpbinV1ImagePng
    intent: Get a test PNG image
    question: Can I download a test image as PNG?
  - id: getPublicHttpbinV1ImageSvg
    intent: Get a test SVG image
    question: Can I download a test image as SVG?
  - id: getPublicHttpbinV1ImageWebp
    intent: Get a test WEBP image
    question: Can I download a test image as WEBP?
  phrasing_ops: 5
  slug: agicap-images-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Import and delete API from Agicap — 4 operation(s) for import and delete.
  name: Agicap Import and delete API
  phrasing_intents:
  - id: ChartOfAccountsPublicApi_DeleteAccountingAccounts
    intent: Delete accounting accounts by number
    question: How do I remove accounting accounts from an entity by their account number?
  - id: ChartOfAccountsPublicApi_ImportAccountingAccounts
    intent: Import accounting accounts
    question: How do I create new accounting accounts in an entity?
  - id: ChartOfAccountsPublicApi_DeleteThirdParties
    intent: Delete third parties by code
    question: How do I delete third parties from an entity by their code?
  - id: ChartOfAccountsPublicApi_ImportThirdParties
    intent: Import third parties
    question: How do I create third parties for an entity?
  phrasing_ops: 4
  slug: agicap-import-and-delete-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Inbox API from Agicap — 1 operation(s) for inbox.
  name: Agicap Inbox API
  phrasing_intents:
  - id: get_public-api/invoices-management/v1/entities/{entityid}/inbox/documents
    intent: List invoices and credit notes waiting for OCR
    question: Which invoices and credit notes are still in my inbox waiting for OCR verification?
  phrasing_ops: 1
  slug: agicap-inbox-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Interests statements API from Agicap — 1 operation(s) for interests statements.
  name: Agicap Interests statements API
  phrasing_intents:
  - id: InterestsStatement_GetInterestsStatementOfFinancing
    intent: Get the interest statement of a financing
    question: What interest payments were made on a financing?
  phrasing_ops: 1
  slug: agicap-interests-statements-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Internal contacts API from Agicap — 1 operation(s) for internal contacts.
  name: Agicap Internal contacts API
  phrasing_intents:
  - id: DeleteInternalContacts
    intent: Delete internal contacts
    question: How do I remove internal contacts from a client?
  - id: ListInternalContacts
    intent: List a client's internal contacts
    question: Who are the internal contacts for a client?
  - id: CreateInternalContacts
    intent: Create internal contacts for a client
    question: How do I add internal contacts to a client?
  - id: UpdateInternalContacts
    intent: Update a client's internal contacts
    question: How do I update several internal contacts at once?
  phrasing_ops: 4
  slug: agicap-internal-contacts-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Invested cash API from Agicap — 1 operation(s) for invested cash.
  name: Agicap Invested cash API
  phrasing_intents:
  - id: InvestedCashPublicApi_GetInvestedCashByCurrency
    intent: Get invested cash by currency
    question: How much invested cash does an entity hold in each currency?
  phrasing_ops: 1
  slug: agicap-invested-cash-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Invoice Flows API from Agicap — 4 operation(s) for invoice flows.
  name: Agicap Invoice Flows API
  phrasing_intents:
  - id: CreateFlow
    intent: Create an e-invoicing flow
    question: How do I upload an XML or PDF invoice to create a flow?
  - id: ValidateJsonFlow
    intent: Validate a JSON e-invoice
    question: Is my e-invoice JSON valid before I upload it?
  - id: SearchFlow
    intent: Search e-invoicing flows
    question: Which e-invoicing flows match a given criterion?
  - id: GetFlow
    intent: Download an e-invoicing flow
    question: How do I download an invoice file from a flow?
  phrasing_ops: 4
  slug: agicap-invoice-flows-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Invoices API from Agicap — 2 operation(s) for invoices.
  name: Agicap Invoices API
  phrasing_intents:
  - id: post_public-api/invoices-management/v1/entities/{entityid}/invoices
    intent: Get full invoice details for IDs
    question: How do I pull the full supplier invoice details for a list of invoice IDs?
  - id: post_public-api/invoices-management/v1/entities/{entityid}/invoices/mark-as-verified
    intent: Mark invoices as verified
    question: How do I mark several supplier invoices as verified?
  phrasing_ops: 2
  slug: agicap-invoices-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Manage beneficiaries API from Agicap — 4 operation(s) for manage beneficiaries.
  name: Agicap Manage beneficiaries API
  phrasing_intents:
  - id: 5_Beneficiaries_Delete_All
    intent: Delete all beneficiaries
    question: Can I wipe every beneficiary from an entity at once?
  - id: 1_Beneficiaries_Get_All
    intent: List beneficiaries in an entity
    question: Which beneficiaries are set up in my entity?
  - id: 2_Beneficiaries_Add
    intent: Create a beneficiary
    question: How do I add a new beneficiary to an entity?
  - id: 6_Beneficiaries_Sync_Start
    intent: Synchronize beneficiaries from an ERP
    question: How do I bulk sync my ERP's beneficiaries into Agicap?
  - id: 7_Beneficiaries_Sync_Report
    intent: Get a beneficiary sync report
    question: Did my beneficiary sync succeed, and which items failed?
  - id: 4_Beneficiaries_Delete
    intent: Delete a beneficiary
    question: How do I remove one beneficiary by its ID?
  - id: 3_Beneficiaries_edit
    intent: Edit a beneficiary
    question: How do I change a beneficiary's bank account?
  phrasing_ops: 7
  slug: agicap-manage-beneficiaries-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Proforma Invoices API from Agicap — 2 operation(s) for proforma invoices.
  name: Agicap Proforma Invoices API
  phrasing_intents:
  - id: ProformaInvoice_GetProformaInvoices
    intent: List proforma invoices (v1)
    question: Which proforma invoices have been sent or accepted on the v1 API?
  - id: ProformaInvoice_CreateProformaInvoices
    intent: Create proforma invoices (v1)
    question: How do I create proforma invoices on the v1 API?
  - id: ProformaInvoice_UpdateProformaInvoices
    intent: Update proforma invoices (v1)
    question: How do I update proforma invoices through the v1 API?
  - id: getPublicBusinessDocumentsV2EntitiesByEntityidConnectionsByConnectionidProformaInvoices
    intent: List proforma invoices (v2)
    question: Which proforma invoices exist on the v2 API?
  - id: ProformaInvoice_CreateProformaInvoicesV2
    intent: Create proforma invoices (v2)
    question: How do I create proforma invoices on the v2 API?
  - id: ProformaInvoice_UpdateProformaInvoicesV2
    intent: Update proforma invoices on a connection (v2)
    question: Can I update proforma invoices I already synced on a connection using the v2 API?
  phrasing_ops: 6
  slug: agicap-proforma-invoices-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Purchase journal API from Agicap — 2 operation(s) for purchase journal.
  name: Agicap Purchase journal API
  phrasing_intents:
  - id: GetAccountingTransactionLines
    intent: Get purchase journal entries for an entity
    question: How do I pull my purchase journal entries into my accounting system?
  - id: ReportAccountingPurchaseErrors
    intent: Report purchase journal entries not imported
    question: How do I tell Agicap some exported purchase entries were not imported?
  phrasing_ops: 2
  slug: agicap-purchase-journal-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Redirects API from Agicap — 4 operation(s) for redirects.
  name: Agicap Redirects API
  phrasing_intents:
  - id: getPublicHttpbinV1AbsoluteRedirectByN
    intent: Follow an absolute redirect chain
    question: How do I follow a chain of absolute 302 redirects?
  - id: deletePublicHttpbinV1RedirectTo
    intent: Delete the redirect target
    question: How do I clear the redirect target?
  - id: getPublicHttpbinV1RedirectTo
    intent: Redirect to a URL with a 302
    question: How do I trigger a 302 redirect to a given URL?
  - id: patchPublicHttpbinV1RedirectTo
    intent: Set the HTTPBin redirect destination
    question: How do I send requests through HTTPBin to my own URL?
  - id: postPublicHttpbinV1RedirectTo
    intent: Create a redirect to a URL
    question: How do I create a redirect to a specific URL?
  - id: putPublicHttpbinV1RedirectTo
    intent: Update the redirect target URL
    question: How do I change where a redirect points to?
  - id: getPublicHttpbinV1RedirectByN
    intent: Chain HTTP redirects n times
    question: How do I test my client's redirect handling with multiple hops?
  - id: getPublicHttpbinV1RelativeRedirectByN
    intent: Chain relative 302 redirects n times
    question: How do I test relative redirects n times in sequence?
  phrasing_ops: 8
  slug: agicap-redirects-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Request inspection API from Agicap — 3 operation(s) for request inspection.
  name: Agicap Request inspection API
  phrasing_intents:
  - id: getPublicHttpbinV1Headers
    intent: See the headers of the request I just sent
    question: Which HTTP headers did my request carry?
  - id: getPublicHttpbinV1Ip
    intent: Get the IP address of the request I just sent
    question: What IP address did my request come from?
  - id: getPublicHttpbinV1UserAgent
    intent: Get the User-Agent of the request I just sent
    question: Which browser or client sent my request?
  phrasing_ops: 3
  slug: agicap-request-inspection-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Response formats API from Agicap — 9 operation(s) for response formats.
  name: Agicap Response formats API
  phrasing_intents:
  - id: getPublicHttpbinV1Brotli
    intent: Get Brotli-compressed test data
    question: Can I fetch Brotli-compressed data from the public test server?
  - id: getPublicHttpbinV1Deflate
    intent: Get Deflate-compressed test data
    question: Can I fetch Deflate-compressed data from the public test server?
  - id: getPublicHttpbinV1Deny
    intent: Get the page robots.txt denies
    question: Which page does robots.txt deny access to?
  - id: getPublicHttpbinV1EncodingUtf8
    intent: Get UTF-8-encoded test data
    question: Can I fetch UTF-8-encoded data from the public test server?
  - id: getPublicHttpbinV1Gzip
    intent: Get GZip-compressed test data
    question: Can I fetch GZip-compressed data from the public test server?
  - id: getPublicHttpbinV1Html
    intent: Get a simple HTML test document
    question: Can I fetch a simple HTML document from the public test server?
  - id: getPublicHttpbinV1Json
    intent: Get a simple JSON test document
    question: Can I fetch a simple JSON document from the public test server?
  - id: getPublicHttpbinV1RobotsTxt
    intent: Get the robots.txt rules
    question: What robots.txt rules does the public test server return?
  phrasing_ops: 9
  slug: agicap-response-formats-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Response inspection API from Agicap — 4 operation(s) for response inspection.
  name: Agicap Response inspection API
  phrasing_intents:
  - id: getPublicHttpbinV1Cache
    intent: Check whether a cached response is still fresh
    question: How do I get a 304 Not Modified from the cache endpoint?
  - id: getPublicHttpbinV1CacheByValue
    intent: Set a cache timeout for the public cache endpoint
    question: Can I make the public cache endpoint expire after a set number of seconds?
  - id: getPublicHttpbinV1EtagByEtag
    intent: Check an ETag against the public cache
    question: How do I verify a cached resource's ETag with the public endpoint?
  - id: getPublicHttpbinV1ResponseHeaders
    intent: Read response headers from the public endpoint
    question: Can I read the response headers from the public HTTPBin endpoint?
  - id: postPublicHttpbinV1ResponseHeaders
    intent: Send response headers to the public endpoint
    question: Can I send response headers to the public HTTPBin endpoint?
  phrasing_ops: 5
  slug: agicap-response-inspection-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Route payment files API from Agicap — 4 operation(s) for route payment files.
  name: Agicap Route payment files API
  phrasing_intents:
  - id: PaymentsFile_Import_Post
    intent: Route a payment file to the bank
    question: How do I send a payment file to my bank through Agicap?
  - id: PaymentsFile_SecuredImport_Post
    intent: Route a payment file with signed beneficiaries
    question: Can I route a payment file that includes signed beneficiary signatures?
  - id: postPublicPaymentsV2EntitiesByEntityIdRemittancesImport
    intent: Route a payment file (deprecated remittance endpoint)
    question: Is the older remittances import still supported?
  - id: postPublicPaymentsV2EntitiesByEntityIdRemittancesSecuredImport
    intent: Route a signed payment file (deprecated remittance endpoint)
    question: Can I route a signed payment file through the deprecated remittance endpoint?
  phrasing_ops: 4
  slug: agicap-route-payment-files-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Sales Orders API from Agicap — 2 operation(s) for sales orders.
  name: Agicap Sales Orders API
  phrasing_intents:
  - id: SalesOrder_GetSalesOrders
    intent: List sales orders (v1)
    question: Which sales orders have been sent or accepted in the v1 API?
  - id: SalesOrder_CreateSalesOrders
    intent: Create sales orders (v1)
    question: How do I create a new sales order with the v1 API?
  - id: SalesOrder_UpdateSalesOrders
    intent: Update sales orders (v1)
    question: How do I update sales orders through the v1 API?
  - id: getPublicBusinessDocumentsV2EntitiesByEntityidConnectionsByConnectionidSalesOrders
    intent: List sales orders (v2)
    question: Which sales orders exist in the v2 API?
  - id: SalesOrder_CreateSalesOrdersV2
    intent: Create sales orders (v2)
    question: How do I create a new sales order with the v2 API?
  - id: SalesOrder_UpdateSalesOrdersV2
    intent: Update sales orders (v2)
    question: How do I update sales orders through the v2 API?
  phrasing_ops: 6
  slug: agicap-sales-orders-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Statements API from Agicap — 2 operation(s) for statements.
  name: Agicap Statements API
  phrasing_intents:
  - id: Statements_ListStatements
    intent: List bank statements for a connection
    question: Which bank statements have been imported into a connection?
  - id: Statements_DownloadStatement
    intent: Download a bank statement
    question: How do I download a bank statement file?
  phrasing_ops: 2
  slug: agicap-statements-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Status codes API from Agicap — 1 operation(s) for status codes.
  name: Agicap Status codes API
  phrasing_intents:
  - id: deletePublicHttpbinV1StatusByCodes
    intent: Delete a status code test
    question: Can I clear the test status code on an endpoint?
  - id: getPublicHttpbinV1StatusByCodes
    intent: Get a status code for testing
    question: How do I test a client's handling of a 500 error?
  - id: patchPublicHttpbinV1StatusByCodes
    intent: Patch a status code test
    question: How do I change a test status code without replacing it?
  - id: postPublicHttpbinV1StatusByCodes
    intent: Post a status code for testing
    question: How do I trigger a test status code with a POST request?
  - id: putPublicHttpbinV1StatusByCodes
    intent: Set a status code for testing
    question: Can I set a test endpoint to return a specific status code?
  phrasing_ops: 5
  slug: agicap-status-codes-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Supplier Credit Notes API from Agicap — 2 operation(s) for supplier credit notes.
  name: Agicap Supplier Credit Notes API
  phrasing_intents:
  - id: SupplierCreditNote_GetSupplierCreditNotes
    intent: List supplier credit notes (v1)
    question: Which supplier credit notes exist in my v1 connection?
  - id: SupplierCreditNote_CreateSupplierCreditNotes
    intent: Create supplier credit notes (v1)
    question: How do I create a new supplier credit note with the v1 endpoint?
  - id: SupplierCreditNote_UpdateSupplierCreditNotes
    intent: Update supplier credit notes (v1)
    question: How do I update supplier credit notes through the v1 endpoint?
  - id: getPublicBusinessDocumentsV2EntitiesByEntityidConnectionsByConnectionidSupplierCreditNotes
    intent: List supplier credit notes (v2)
    question: Which supplier credit notes exist in my v2 connection?
  - id: SupplierCreditNote_CreateSupplierCreditNotesV2
    intent: Issue a supplier credit note
    question: How do I credit a supplier for a returned delivery?
  - id: SupplierCreditNote_UpdateSupplierCreditNotesV2
    intent: Update supplier credit notes (v2)
    question: How do I update supplier credit notes through the v2 endpoint?
  phrasing_ops: 6
  slug: agicap-supplier-credit-notes-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Supplier Invoices API from Agicap — 2 operation(s) for supplier invoices.
  name: Agicap Supplier Invoices API
  phrasing_intents:
  - id: SupplierInvoice_GetSupplierInvoices
    intent: List supplier invoices (v1)
    question: Which supplier invoices have I received through my v1 connection?
  - id: SupplierInvoice_CreateSupplierInvoices
    intent: Create supplier invoices (v1)
    question: How do I upload a new supplier invoice through the v1 connection?
  - id: SupplierInvoice_UpdateSupplierInvoices
    intent: Update supplier invoices (v1)
    question: How do I mark a supplier invoice as paid with the v1 API?
  - id: SupplierInvoice_GetSupplierInvoicesV2
    intent: List supplier invoices (v2)
    question: Which supplier invoices have I received through my v2 connection?
  - id: SupplierInvoice_CreateSupplierInvoicesV2
    intent: Create supplier invoices
    question: How do I import supplier invoices into an entity?
  - id: SupplierInvoice_UpdateSupplierInvoicesV2
    intent: Mark or delete supplier invoices
    question: How do I record that a supplier invoice has been paid?
  phrasing_ops: 6
  slug: agicap-supplier-invoices-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Suppliers API from Agicap — 3 operation(s) for suppliers.
  name: Agicap Suppliers API
  phrasing_intents:
  - id: 2_Suppliers_List
    intent: List suppliers for an entity
    question: Which suppliers does an entity have in Agicap?
  - id: 1_Suppliers_Sync
    intent: Synchronize suppliers in a batch
    question: How do I push my supplier catalog into Agicap in one call?
  - id: 3_Suppliers_SyncErrors
    intent: Get errors from a supplier sync
    question: Which supplier rows failed in my last batch sync?
  phrasing_ops: 3
  slug: agicap-suppliers-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The User rights API from Agicap — 1 operation(s) for user rights.
  name: Agicap User rights API
  phrasing_intents:
  - id: AssignUsersToClientsByExternalId
    intent: Assign users to clients by external ID
    question: How do I assign several users to a client using the client's external ID?
  phrasing_ops: 1
  slug: agicap-user-rights-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The webhooks API from Agicap — 5 operation(s) for webhooks.
  name: Agicap Webhooks API
  phrasing_intents:
  - id: postPublicEventsV1Webhooks
    intent: Register a webhook for events
    question: How do I register a webhook so my server gets notified of events?
  - id: deletePublicEventsV1WebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events permanently?
  - id: getPublicEventsV1WebhooksById
    intent: Get a webhook's details
    question: What URL and secret does a particular webhook use?
  - id: postPublicEventsV1WebhooksByIdDisable
    intent: Pause a webhook's deliveries
    question: How do I temporarily stop a webhook from receiving events?
  - id: postPublicEventsV1WebhooksByIdEnable
    intent: Re-enable a webhook
    question: How do I turn a disabled webhook back on?
  - id: postPublicEventsV1WebhooksByIdSendExample
    intent: Send a test event to a webhook
    question: How do I test that my webhook endpoint receives events correctly?
  phrasing_ops: 6
  slug: agicap-webhooks-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Connections API from Agicap, for connections.
  name: Agicap Connections API
  phrasing_intents:
  - id: Connections_ListConnections
    intent: List banking document connections
    question: Which connections exist for my entity in the banking documents service?
  - id: Connections_CreateConnection
    intent: Create a banking document connection
    question: How do I add a new connection to import bank files?
  - id: Connections_DisableConnection
    intent: Delete a banking document connection
    question: How do I remove a connection I no longer use?
  - id: Connection_GetConnections
    intent: List connections for v1
    question: What connections to bank files exist under an entity in the v1 API?
  - id: Connection_CreateConnection
    intent: Create a business document connection
    question: How do I create a connection to import business documents?
  - id: Connection_GetConnection
    intent: Get a business document connection
    question: What are the details of one business document connection?
  - id: getPublicBusinessDocumentsV2EntitiesByEntityidConnections
    intent: List connections for v2
    question: Which bank file connections are set up under an entity in the v2 API?
  - id: postPublicBusinessDocumentsV2EntitiesByEntityidConnections
    intent: Create a bank file connection
    question: How do I connect a bank file so I can import it into Agicap?
  phrasing_ops: 9
  slug: agicap-connections-api
- baseURL: https://api.agicap.com
  baseurl_source: declared
  description: The Purchase Orders API from Agicap, for purchase orders.
  name: Agicap Purchase Orders API
  phrasing_intents:
  - id: PurchaseOrder_GetPurchaseOrders
    intent: List purchase orders (v1)
    question: Which purchase orders have been sent or accepted in my v1 connection?
  - id: PurchaseOrder_CreatePurchaseOrders
    intent: Create purchase orders (v1)
    question: How do I create a new purchase order with the v1 endpoint?
  - id: PurchaseOrder_UpdatePurchaseOrders
    intent: Update purchase orders (v1)
    question: How do I update purchase orders through the v1 endpoint?
  - id: PurchaseOrder_GetPurchaseOrdersV2
    intent: List purchase orders (v2)
    question: Which purchase orders exist in my v2 connection?
  - id: PurchaseOrder_CreatePurchaseOrdersV2
    intent: Create purchase orders (v2)
    question: How do I create a new purchase order with the v2 endpoint?
  - id: PurchaseOrder_UpdatePurchaseOrdersV2
    intent: Update purchase orders (v2)
    question: How do I update purchase orders through the v2 endpoint?
  - id: post_public-api/invoices-management/v1/entities/{entityid}/purchase-orders
    intent: Get purchase order details for invoices
    question: What quantities were ordered, delivered and billed on the purchase orders linked to my invoices?
  phrasing_ops: 7
  slug: agicap-purchase-orders-api
artifact_total: 307
asyncapis:
- description: ''
  name: Agicap Events Webhooks
  slug: agicap-events-webhooks
- description: ''
  name: Agicap Webhooks
  slug: agicap-webhooks
collections:
- collection_type: postman
  name: Clients AR Account reports API
  slug: postman-agicap-account-reports-api
- collection_type: postman
  name: Clients AR Account reports Accrued interests API
  slug: postman-agicap-accrued-interests-api
- collection_type: postman
  name: Clients AR Account reports Analytical Plan API
  slug: postman-agicap-analytical-plan-api
- collection_type: postman
  name: Clients AR Account reports Anything API
  slug: postman-agicap-anything-api
- collection_type: postman
  name: Clients AR Account reports Authentication API
  slug: postman-agicap-authentication-api
- collection_type: postman
  name: Clients AR Account reports Bank accounts API
  slug: postman-agicap-bank-accounts-api
- collection_type: postman
  name: Clients AR Account reports Bank files API
  slug: postman-agicap-bank-files-api
- collection_type: postman
  name: Clients AR Account reports Beta API
  slug: postman-agicap-beta-api
- collection_type: postman
  name: Clients AR Account reports Card expenses bank journal API
  slug: postman-agicap-card-expenses-bank-journal-api
- collection_type: postman
  name: Clients AR Account reports Causales API
  slug: postman-agicap-causales-api
- collection_type: postman
  name: Clients AR Account reports Client addresses API
  slug: postman-agicap-client-addresses-api
- collection_type: postman
  name: Clients AR Account reports Client Credit Notes API
  slug: postman-agicap-client-credit-notes-api
- collection_type: postman
  name: Clients AR Account reports Client Invoices API
  slug: postman-agicap-client-invoices-api
- collection_type: postman
  name: Clients AR Account reports Client Quotes API
  slug: postman-agicap-client-quotes-api
- collection_type: postman
  name: AR Account reports Clients API
  slug: postman-agicap-clients-api
- collection_type: postman
  name: Clients AR Account reports Connections API
  slug: postman-agicap-connections-api
- collection_type: postman
  name: Clients AR Account reports Cookies API
  slug: postman-agicap-cookies-api
- collection_type: postman
  name: Clients AR Account reports Credit limit API
  slug: postman-agicap-credit-limit-api
- collection_type: postman
  name: Clients AR Account reports Delivery Notes API
  slug: postman-agicap-delivery-notes-api
- collection_type: postman
  name: Clients AR Account reports Dynamic data API
  slug: postman-agicap-dynamic-data-api
- collection_type: postman
  name: Clients AR Account reports E-Reporting API
  slug: postman-agicap-e-reporting-api
- collection_type: postman
  name: Clients AR Account reports Entities API
  slug: postman-agicap-entities-api
- collection_type: postman
  name: Clients AR Account reports Export API
  slug: postman-agicap-export-api
- collection_type: postman
  name: Clients AR Account reports External contacts API
  slug: postman-agicap-external-contacts-api
- collection_type: postman
  name: Clients AR Account reports Financial investments API
  slug: postman-agicap-financial-investments-api
- collection_type: postman
  name: Clients AR Account reports Financings API
  slug: postman-agicap-financings-api
- collection_type: postman
  name: Clients AR Account reports HTTP Methods API
  slug: postman-agicap-http-methods-api
- collection_type: postman
  name: Clients AR Account reports Images API
  slug: postman-agicap-images-api
- collection_type: postman
  name: Clients AR Account reports Import and delete API
  slug: postman-agicap-import-and-delete-api
- collection_type: postman
  name: Clients AR Account reports Inbox API
  slug: postman-agicap-inbox-api
- collection_type: postman
  name: Clients AR Account reports Interests statements API
  slug: postman-agicap-interests-statements-api
- collection_type: postman
  name: Clients AR Account reports Internal contacts API
  slug: postman-agicap-internal-contacts-api
- collection_type: postman
  name: Clients AR Account reports Invested cash API
  slug: postman-agicap-invested-cash-api
- collection_type: postman
  name: Clients AR Account reports Invoice Flows API
  slug: postman-agicap-invoice-flows-api
- collection_type: postman
  name: Clients AR Account reports Invoices API
  slug: postman-agicap-invoices-api
- collection_type: postman
  name: Clients AR Account reports Manage beneficiaries API
  slug: postman-agicap-manage-beneficiaries-api
- collection_type: postman
  name: Clients AR Account reports Proforma Invoices API
  slug: postman-agicap-proforma-invoices-api
- collection_type: postman
  name: Clients AR Account reports Purchase journal API
  slug: postman-agicap-purchase-journal-api
- collection_type: postman
  name: Clients AR Account reports Purchase Orders API
  slug: postman-agicap-purchase-orders-api
- collection_type: postman
  name: Clients AR Account reports Redirects API
  slug: postman-agicap-redirects-api
- collection_type: postman
  name: Clients AR Account reports Request inspection API
  slug: postman-agicap-request-inspection-api
- collection_type: postman
  name: Clients AR Account reports Response formats API
  slug: postman-agicap-response-formats-api
- collection_type: postman
  name: Clients AR Account reports Response inspection API
  slug: postman-agicap-response-inspection-api
- collection_type: postman
  name: Clients AR Account reports Route payment files API
  slug: postman-agicap-route-payment-files-api
- collection_type: postman
  name: Clients AR Account reports Sales Orders API
  slug: postman-agicap-sales-orders-api
- collection_type: postman
  name: Clients AR Account reports Statements API
  slug: postman-agicap-statements-api
- collection_type: postman
  name: Clients AR Account reports Status codes API
  slug: postman-agicap-status-codes-api
- collection_type: postman
  name: Clients AR Account reports Supplier Credit Notes API
  slug: postman-agicap-supplier-credit-notes-api
- collection_type: postman
  name: Clients AR Account reports Supplier Invoices API
  slug: postman-agicap-supplier-invoices-api
- collection_type: postman
  name: Clients AR Account reports Suppliers API
  slug: postman-agicap-suppliers-api
- collection_type: postman
  name: Clients AR Account reports User rights API
  slug: postman-agicap-user-rights-api
- collection_type: postman
  name: Clients AR Account reports webhooks API
  slug: postman-agicap-webhooks-api
- collection_type: open
  name: Clients AR Account reports API
  slug: open-agicap-account-reports-api
- collection_type: open
  name: Clients AR Account reports Accrued interests API
  slug: open-agicap-accrued-interests-api
- collection_type: open
  name: Clients AR Account reports Analytical Plan API
  slug: open-agicap-analytical-plan-api
- collection_type: open
  name: Clients AR Account reports Anything API
  slug: open-agicap-anything-api
- collection_type: open
  name: Clients AR Account reports Authentication API
  slug: open-agicap-authentication-api
- collection_type: open
  name: Clients AR Account reports Bank accounts API
  slug: open-agicap-bank-accounts-api
- collection_type: open
  name: Clients AR Account reports Bank files API
  slug: open-agicap-bank-files-api
- collection_type: open
  name: Clients AR Account reports Beta API
  slug: open-agicap-beta-api
- collection_type: open
  name: Clients AR Account reports Card expenses bank journal API
  slug: open-agicap-card-expenses-bank-journal-api
- collection_type: open
  name: Clients AR Account reports Causales API
  slug: open-agicap-causales-api
- collection_type: open
  name: Clients AR Account reports Client addresses API
  slug: open-agicap-client-addresses-api
- collection_type: open
  name: Clients AR Account reports Client Credit Notes API
  slug: open-agicap-client-credit-notes-api
- collection_type: open
  name: Clients AR Account reports Client Invoices API
  slug: open-agicap-client-invoices-api
- collection_type: open
  name: Clients AR Account reports Client Quotes API
  slug: open-agicap-client-quotes-api
- collection_type: open
  name: AR Account reports Clients API
  slug: open-agicap-clients-api
- collection_type: open
  name: Clients AR Account reports Connections API
  slug: open-agicap-connections-api
- collection_type: open
  name: Clients AR Account reports Cookies API
  slug: open-agicap-cookies-api
- collection_type: open
  name: Clients AR Account reports Credit limit API
  slug: open-agicap-credit-limit-api
- collection_type: open
  name: Clients AR Account reports Delivery Notes API
  slug: open-agicap-delivery-notes-api
- collection_type: open
  name: Clients AR Account reports Dynamic data API
  slug: open-agicap-dynamic-data-api
- collection_type: open
  name: Clients AR Account reports E-Reporting API
  slug: open-agicap-e-reporting-api
- collection_type: open
  name: Clients AR Account reports Entities API
  slug: open-agicap-entities-api
- collection_type: open
  name: Clients AR Account reports Export API
  slug: open-agicap-export-api
- collection_type: open
  name: Clients AR Account reports External contacts API
  slug: open-agicap-external-contacts-api
- collection_type: open
  name: Clients AR Account reports Financial investments API
  slug: open-agicap-financial-investments-api
- collection_type: open
  name: Clients AR Account reports Financings API
  slug: open-agicap-financings-api
- collection_type: open
  name: Clients AR Account reports HTTP Methods API
  slug: open-agicap-http-methods-api
- collection_type: open
  name: Clients AR Account reports Images API
  slug: open-agicap-images-api
- collection_type: open
  name: Clients AR Account reports Import and delete API
  slug: open-agicap-import-and-delete-api
- collection_type: open
  name: Clients AR Account reports Inbox API
  slug: open-agicap-inbox-api
- collection_type: open
  name: Clients AR Account reports Interests statements API
  slug: open-agicap-interests-statements-api
- collection_type: open
  name: Clients AR Account reports Internal contacts API
  slug: open-agicap-internal-contacts-api
- collection_type: open
  name: Clients AR Account reports Invested cash API
  slug: open-agicap-invested-cash-api
- collection_type: open
  name: Clients AR Account reports Invoice Flows API
  slug: open-agicap-invoice-flows-api
- collection_type: open
  name: Clients AR Account reports Invoices API
  slug: open-agicap-invoices-api
- collection_type: open
  name: Clients AR Account reports Manage beneficiaries API
  slug: open-agicap-manage-beneficiaries-api
- collection_type: open
  name: Clients AR Account reports Proforma Invoices API
  slug: open-agicap-proforma-invoices-api
- collection_type: open
  name: Clients AR Account reports Purchase journal API
  slug: open-agicap-purchase-journal-api
- collection_type: open
  name: Clients AR Account reports Purchase Orders API
  slug: open-agicap-purchase-orders-api
- collection_type: open
  name: Clients AR Account reports Redirects API
  slug: open-agicap-redirects-api
- collection_type: open
  name: Clients AR Account reports Request inspection API
  slug: open-agicap-request-inspection-api
- collection_type: open
  name: Clients AR Account reports Response formats API
  slug: open-agicap-response-formats-api
- collection_type: open
  name: Clients AR Account reports Response inspection API
  slug: open-agicap-response-inspection-api
- collection_type: open
  name: Clients AR Account reports Route payment files API
  slug: open-agicap-route-payment-files-api
- collection_type: open
  name: Clients AR Account reports Sales Orders API
  slug: open-agicap-sales-orders-api
- collection_type: open
  name: Clients AR Account reports Statements API
  slug: open-agicap-statements-api
- collection_type: open
  name: Clients AR Account reports Status codes API
  slug: open-agicap-status-codes-api
- collection_type: open
  name: Clients AR Account reports Supplier Credit Notes API
  slug: open-agicap-supplier-credit-notes-api
- collection_type: open
  name: Clients AR Account reports Supplier Invoices API
  slug: open-agicap-supplier-invoices-api
- collection_type: open
  name: Clients AR Account reports Suppliers API
  slug: open-agicap-suppliers-api
- collection_type: open
  name: Clients AR Account reports User rights API
  slug: open-agicap-user-rights-api
- collection_type: open
  name: Clients AR Account reports webhooks API
  slug: open-agicap-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/agicap/rate-limits/agicap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agicap-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/agicap/asyncapi/agicap-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agicap-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/agicap/changelog/agicap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agicap-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/agicap/finops/agicap-finops.yml
  title: ''
  type: FinOps
  url: finops/agicap-finops.yml
- group: design
  href: https://artifacts.apis.io/agicap/rules/agicap-rules.yml
  title: ''
  type: Spectral
  url: rules/agicap-rules.yml
- group: design
  href: https://artifacts.apis.io/agicap/json-ld/agicap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agicap-context.jsonld
- group: design
  href: https://artifacts.apis.io/agicap/vocabulary/agicap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agicap-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/agicap/hosts/agicap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agicap-hosts.yml
- group: build
  href: https://artifacts.apis.io/agicap/integrations/agicap-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agicap-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agicap/vendors/agicap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agicap-vendors.yml
- group: build
  href: https://artifacts.apis.io/agicap/packages/agicap-packages.yml
  title: ''
  type: SDKs
  url: packages/agicap-packages.yml
- group: build
  href: https://artifacts.apis.io/agicap/packages/agicap-packages.yml
  title: ''
  type: Packages
  url: packages/agicap-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://agicap.com/en-us/support/
- group: company
  title: ''
  type: Newsroom
  url: https://agicap.com/en-us/category/news/
- group: commercial
  href: https://artifacts.apis.io/agicap/plans/agicap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agicap-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/agicap/capabilities/agicap-capability-edges.yml
  title: Agicap Business Capability Map
  type: CapabilityMap
  url: capabilities/agicap-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/agicap/overlays/agicap-ar-clients-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agicap-ar-clients-v1-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/agicap/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.agicap.com/apis
- group: docs
  title: ''
  type: Documentation
  url: https://api.agicap.com/guides/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://api.agicap.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://api.agicap.com/guides/introduction
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/agicap-data-int
- group: company
  title: ''
  type: Blog
  url: https://agicap.com/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://agicap.com/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.agicap.com/
- group: start
  title: ''
  type: Login
  url: https://app.agicap.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agicap.com/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agicap.com/en/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agicap.com/
- group: auth
  title: ''
  type: Security
  url: https://agicap.com/en/bug-bounty/
- group: auth
  href: https://artifacts.apis.io/agicap/security/agicap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agicap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agicap/security/agicap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agicap-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.agicap.com/
- group: auth
  href: https://artifacts.apis.io/agicap/security/agicap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agicap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agicap/authentication/agicap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agicap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agicap/scopes/agicap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agicap-scopes.yml
- group: agent
  href: https://artifacts.apis.io/agicap/well-known/agicap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agicap-well-known.yml
- group: auth
  href: https://artifacts.apis.io/agicap/well-known/agicap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agicap-security.txt
- group: agent
  href: https://artifacts.apis.io/agicap/mcp/agicap-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/agicap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agicap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/agicap/agentic-access/agicap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agicap-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agicap/lifecycle/agicap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agicap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agicap/conventions/agicap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agicap-conventions.yml
- group: design
  href: https://artifacts.apis.io/agicap/errors/agicap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agicap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agicap/conformance/agicap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agicap-conformance.yml
- group: design
  href: https://artifacts.apis.io/agicap/data-model/agicap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agicap-data-model.yml
- group: start
  href: https://artifacts.apis.io/agicap/sandbox/agicap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agicap-sandbox.yml
- group: design
  href: https://artifacts.apis.io/agicap/asyncapi/agicap-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agicap-events-webhooks.yml
- group: company
  title: ''
  type: Website
  url: https://agicap.com/
- group: other
  href: https://artifacts.apis.io/agicap/privacy/agicap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agicap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agicap/compliance/agicap-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agicap-compliance.yml
created: '2026-07-17'
description: 'Agicap is a European cash-flow and liquidity management platform headquartered in Lyon, France, backed by Partech and other investors. Its software helps businesses forecast cash flow, manage accounts payable and receivable, run and secure payments, connect banking data, control spend, and handle e-invoicing. Agicap exposes a substantial Public API at api.agicap.com: 19 REST APIs spanning Treasury bank journals, Business Documents (invoices, credit notes), Payments and beneficiaries, Banking documents, Accounts Receivable clients, Suppliers, Financing & Investments, Pre-accounting, E-Invoicing, and an Events/Webhooks API. Authentication is OAuth2 client-credentials via an IdentityServer authorization server (myaccount.agicap.com), errors follow RFC 9457 problem+json, and the company publishes a trust center (SOC 2, ISO 27001), a bug-bounty program, and a status page.'
finops:
- has_sources: true
  method: derived
  name: Agicap Finops
  primary_unit: ''
  service_category: ''
  slug: agicap-finops
  template: true
image: https://images.ctfassets.net/8dreszsahte7/2yE99dsuxDH1IVNa5HQKXJ/435b73bb5bd5e0a62bba48a6144336a8/Visuel_g%C3%A9n%C3%A9rique.png
json_schemas:
- name: AccessTokenRequest
  property_count: 4
  slug: agicap-access-token-request
- name: AccessTokenResponse
  property_count: 4
  slug: agicap-access-token-response
- name: AccountReportSummaryPagedResult
  property_count: 2
  slug: agicap-account-report-summary-paged-result
- name: AccountSummaryPagedResult
  property_count: 2
  slug: agicap-account-summary-paged-result
- name: AccruedInterestsByCurrency
  property_count: 1
  slug: agicap-accrued-interests-by-currency-response
- name: AcknowledgementResult
  property_count: 2
  slug: agicap-acknowledgement-result
- name: AddClientAddressesRequest
  property_count: 1
  slug: agicap-add-client-addresses-request
- name: AddClientAddressesResponse
  property_count: 2
  slug: agicap-add-client-addresses-response
- name: AnalyticalAxesResponsePublicApiDto
  property_count: 1
  slug: agicap-analytical-axes-response-public-api-dto
- name: AssignUsersToClientsByExternalIdRequest
  property_count: 1
  slug: agicap-assign-users-to-clients-by-external-id-request
- name: AssignUsersToClientsByExternalIdResponse
  property_count: 2
  slug: agicap-assign-users-to-clients-by-external-id-response
- name: BankFileSummaryPagedResult
  property_count: 2
  slug: agicap-bank-file-summary-paged-result
- name: BulkAnalyticalAxesReportPublicApiDto
  property_count: 1
  slug: agicap-bulk-analytical-axes-report-public-api-dto
- name: BulkCreateAnalyticalAxesPublicApiRequest
  property_count: 1
  slug: agicap-bulk-create-analytical-axes-public-api-request
- name: BulkDeleteAnalyticalAxesPublicApiRequest
  property_count: 1
  slug: agicap-bulk-delete-analytical-axes-public-api-request
- name: BulkUpdateAnalyticalAxesPublicApiRequest
  property_count: 1
  slug: agicap-bulk-update-analytical-axes-public-api-request
- name: CausalesRequestDto
  property_count: 1
  slug: agicap-causales-request-dto
- name: Page
  property_count: 2
  slug: agicap-client-credit-note-dto-page-dto
- name: Page
  property_count: 2
  slug: agicap-client-invoice-dto-page-dto
- name: Page
  property_count: 2
  slug: agicap-client-invoice-dto-v2-page-dto
- name: Page
  property_count: 2
  slug: agicap-client-quote-dto-page-dto
- name: Connection
  property_count: 5
  slug: agicap-connection-dto
- name: ConnectionSummaryPagedResult
  property_count: 2
  slug: agicap-connection-summary-paged-result
- name: ConnectionSummary
  property_count: 3
  slug: agicap-connection-summary
- name: ConnectionToCreate
  property_count: 1
  slug: agicap-connection-to-create
- name: CreateClientCreditLimitsRequest
  property_count: 1
  slug: agicap-create-client-credit-limits-request
- name: CreateClientCreditLimitsResponse
  property_count: 2
  slug: agicap-create-client-credit-limits-response
- name: CreateClientCreditNoteDto
  property_count: 13
  slug: agicap-create-client-credit-note-dto
- name: CreateClientCreditNote
  property_count: 13
  slug: agicap-create-client-credit-note-dto-v2
- name: CreateClientInvoice
  property_count: 16
  slug: agicap-create-client-invoice-dto
- name: CreateClientInvoice
  property_count: 16
  slug: agicap-create-client-invoice-dto-v2
- name: CreateClientQuote
  property_count: 11
  slug: agicap-create-client-quote-dto
- name: CreateClientQuote
  property_count: 11
  slug: agicap-create-client-quote-dto-v2
- name: CreateClientsRequest
  property_count: 1
  slug: agicap-create-clients-request
- name: CreateClientsResponse
  property_count: 2
  slug: agicap-create-clients-response
- name: CreateConnection
  property_count: 3
  slug: agicap-create-connection-dto
- name: CreateDeliveryNoteDto
  property_count: 5
  slug: agicap-create-delivery-note-dto
- name: CreateExternalContactsRequest
  property_count: 1
  slug: agicap-create-external-contacts-request
- name: CreateExternalContactsResponse
  property_count: 2
  slug: agicap-create-external-contacts-response
- name: CreateInternalContactsResponse
  property_count: 2
  slug: agicap-create-internal-contacts-response
- name: CreateProformaInvoice
  property_count: 11
  slug: agicap-create-proforma-invoice-dto
- name: CreateProformaInvoice
  property_count: 11
  slug: agicap-create-proforma-invoice-dto-v2
- name: CreatePurchaseOrderDto
  property_count: 12
  slug: agicap-create-purchase-order-dto
- name: CreatePurchaseOrder
  property_count: 13
  slug: agicap-create-purchase-order-dto-v2
- name: CreateSalesOrderDto
  property_count: 11
  slug: agicap-create-sales-order-dto
- name: CreateSalesOrder
  property_count: 11
  slug: agicap-create-sales-order-dto-v2
- name: CreateSupplierCreditNote
  property_count: 13
  slug: agicap-create-supplier-credit-note-dto-v2
- name: CreateSupplierInvoice
  property_count: 15
  slug: agicap-create-supplier-invoice-dto
- name: CreateSupplierInvoice
  property_count: 15
  slug: agicap-create-supplier-invoice-dto-v2
- name: CreateWebhookRequest
  property_count: 5
  slug: agicap-create-webhook-request
- name: CreatedDocument
  property_count: 2
  slug: agicap-created-document-dto
- name: DeleteAccountingAccountsRequestPublicApiDto
  property_count: 1
  slug: agicap-delete-accounting-accounts-request-public-api-dto
- name: DeleteClientAddressesRequest
  property_count: 1
  slug: agicap-delete-client-addresses-request
- name: DeleteClientAddressesResponse
  property_count: 2
  slug: agicap-delete-client-addresses-response
- name: DeleteClientCreditLimitsRequest
  property_count: 1
  slug: agicap-delete-client-credit-limits-request
- name: DeleteClientCreditLimitsResponse
  property_count: 2
  slug: agicap-delete-client-credit-limits-response
- name: DeleteClientsRequest
  property_count: 1
  slug: agicap-delete-clients-request
- name: DeleteClientsResponse
  property_count: 2
  slug: agicap-delete-clients-response
- name: DeleteExternalContactsRequest
  property_count: 1
  slug: agicap-delete-external-contacts-request
- name: DeleteExternalContactsResponse
  property_count: 2
  slug: agicap-delete-external-contacts-response
- name: DeleteInternalContactsRequest
  property_count: 1
  slug: agicap-delete-internal-contacts-request
- name: DeleteInternalContactsResponse
  property_count: 2
  slug: agicap-delete-internal-contacts-response
- name: DeleteThirdPartiesRequestPublicApiDto
  property_count: 1
  slug: agicap-delete-third-parties-request-public-api-dto
- name: Page
  property_count: 2
  slug: agicap-delivery-note-dto-page-dto
- name: FinancingList
  property_count: 2
  slug: agicap-financing-list-resource-public
- name: FullFlowInfo
  property_count: 6
  slug: agicap-full-flow-info
- name: GetClientAddressesResponse
  property_count: 2
  slug: agicap-get-client-addresses-response
- name: GetClientsResponse
  property_count: 2
  slug: agicap-get-clients-response
- name: GetExportResponse
  property_count: 5
  slug: agicap-get-export-response
- name: GetExternalContactsResponse
  property_count: 2
  slug: agicap-get-external-contacts-response
- name: GetInternalContactsResponse
  property_count: 2
  slug: agicap-get-internal-contacts-response
- name: ImportAccountingAccountsRequestDto
  property_count: 1
  slug: agicap-import-accounting-accounts-request-dto
- name: ImportResponse
  property_count: 5
  slug: agicap-import-response
- name: ImportThirdPartiesRequest
  property_count: 1
  slug: agicap-import-third-parties-request
- name: InterestsStatement
  property_count: 2
  slug: agicap-interests-statement-resource-public
- name: InvestedCashByCurrency
  property_count: 1
  slug: agicap-invested-cash-by-currency-response
- name: InvestmentDetails
  property_count: 10
  slug: agicap-investment-detail-response
- name: InvestmentsList
  property_count: 2
  slug: agicap-investments-response
- name: InvoicesManagement.Web.Controllers.PublicApi.Dto.InvoiceQueryDto
  property_count: 1
  slug: agicap-invoices-management-web-controllers-public-api-dto-invoice-query-dto
- name: InvoicesManagement.Web.Controllers.PublicApi.Dto.MarkInvoicesAsVerifiedDto
  property_count: 1
  slug: agicap-invoices-management-web-controllers-public-api-dto-mark-invoices-as-verified-dto
- name: InvoicesManagement.Web.Controllers.PublicApi.Responses.InboxDocumentsResponse
  property_count: 2
  slug: agicap-invoices-management-web-controllers-public-api-responses-inbox-documents-response
- name: InvoicesManagement.Web.Controllers.PublicApi.Responses.InvoicesResponse
  property_count: 1
  slug: agicap-invoices-management-web-controllers-public-api-responses-invoices-response
- name: InvoicesManagement.Web.Controllers.PublicApi.Responses.MarkInvoicesAsVerifiedResponse
  property_count: 1
  slug: agicap-invoices-management-web-controllers-public-api-responses-mark-invoices-as-verified-response
- name: InvoicesManagement.Web.Controllers.PublicApi.Responses.PurchaseOrdersResponse
  property_count: 1
  slug: agicap-invoices-management-web-controllers-public-api-responses-purchase-orders-response
- name: ListSuppliersResponse
  property_count: 2
  slug: agicap-list-suppliers-response
- name: OrganizationEntitiesPresentation
  property_count: 2
  slug: agicap-organization-entities-presentation
- name: OrganizationsPresentation
  property_count: 2
  slug: agicap-organizations-presentation
- name: PagedResult_1_PreAccounting.Queries.BankJournal.AccountingTransactionLine
  property_count: 2
  slug: agicap-paged-result-1-pre-accounting-queries-bank-journal-accounting-transaction-line
- name: PagedResult_1_PurchaseJournal.UseCases.Ports.PublicApiPurchaseJournalPresentation
  property_count: 2
  slug: agicap-paged-result-1-purchase-journal-use-cases-ports-public-api-purchase-journal-presentation
- name: PaymentsPreparation.Web.Models.Dtos.Beneficiaries.AddBeneficiaryDto
  property_count: 3
  slug: agicap-payments-preparation-web-models-dtos-beneficiaries-add-beneficiary-dto
- name: PaymentsPreparation.Web.Models.Dtos.Beneficiaries.EditBeneficiaryDto
  property_count: 3
  slug: agicap-payments-preparation-web-models-dtos-beneficiaries-edit-beneficiary-dto
- name: PaymentsPreparation.Web.Models.Dtos.Beneficiaries.StartBeneficiarySyncDto
  property_count: 1
  slug: agicap-payments-preparation-web-models-dtos-beneficiaries-start-beneficiary-sync-dto
- name: PaymentsPreparation.Web.Models.Presentations.Beneficiary.BeneficiaryPresentation
  property_count: 7
  slug: agicap-payments-preparation-web-models-presentations-beneficiary-beneficiary-presentation
- name: PaymentsPreparation.Web.Models.Presentations.Beneficiary.BeneficiarySyncReportPresentation
  property_count: 5
  slug: agicap-payments-preparation-web-models-presentations-beneficiary-beneficiary-sync-report-presentation
- name: PivotInvoice
  property_count: 41
  slug: agicap-pivot-invoice
- name: Page
  property_count: 2
  slug: agicap-proforma-invoice-dto-page-dto
- name: PublicApiAddB2CTransactionRequest
  property_count: 6
  slug: agicap-public-api-add-b2-ctransaction-request
- name: PublicApiErrorReportDto
  property_count: 1
  slug: agicap-public-api-error-report-dto
- name: Page
  property_count: 2
  slug: agicap-purchase-order-dto-v2-page-dto
- name: Page
  property_count: 2
  slug: agicap-sales-order-dto-page-dto
- name: SearchFlowContent
  property_count: 5
  slug: agicap-search-flow-content
- name: SearchFlowParams
  property_count: 3
  slug: agicap-search-flow-params
- name: SendExampleRequest
  property_count: 1
  slug: agicap-send-example-request
- name: StatementSummaryPagedResult
  property_count: 2
  slug: agicap-statement-summary-paged-result
- name: Page
  property_count: 2
  slug: agicap-supplier-invoice-dto-page-dto
- name: Page
  property_count: 2
  slug: agicap-supplier-invoice-dto-v2-page-dto
- name: SupplierSyncErrorsResponse
  property_count: 5
  slug: agicap-supplier-sync-errors-response
- name: SyncSuppliersRequest
  property_count: 1
  slug: agicap-sync-suppliers-request
- name: SyncSuppliersResponse
  property_count: 1
  slug: agicap-sync-suppliers-response
- name: UpdateClientAddressesResponse
  property_count: 2
  slug: agicap-update-client-addresses-response
- name: UpdateClientCreditLimitsRequest
  property_count: 1
  slug: agicap-update-client-credit-limits-request
- name: UpdateClientCreditLimitsResponse
  property_count: 2
  slug: agicap-update-client-credit-limits-response
- name: UpdateClientCreditNoteDto
  property_count: 14
  slug: agicap-update-client-credit-note-dto
- name: UpdateClientCreditNote
  property_count: 14
  slug: agicap-update-client-credit-note-dto-v2
- name: UpdateClientInvoice
  property_count: 17
  slug: agicap-update-client-invoice-dto
- name: UpdateClientInvoice
  property_count: 17
  slug: agicap-update-client-invoice-dto-v2
- name: UpdateClientQuote
  property_count: 12
  slug: agicap-update-client-quote-dto
- name: UpdateClientQuote
  property_count: 12
  slug: agicap-update-client-quote-dto-v2
- name: UpdateClientsResponse
  property_count: 2
  slug: agicap-update-clients-response
- name: UpdateDeliveryNote
  property_count: 6
  slug: agicap-update-delivery-note-dto
- name: UpdateExternalContactsResponse
  property_count: 2
  slug: agicap-update-external-contacts-response
- name: UpdateInternalContactsRequest
  property_count: 1
  slug: agicap-update-internal-contacts-request
- name: UpdateInternalContactsResponse
  property_count: 2
  slug: agicap-update-internal-contacts-response
- name: UpdateProformaInvoice
  property_count: 12
  slug: agicap-update-proforma-invoice-dto
- name: UpdateProformaInvoice
  property_count: 12
  slug: agicap-update-proforma-invoice-dto-v2
- name: UpdatePurchaseOrder
  property_count: 13
  slug: agicap-update-purchase-order-dto
- name: UpdatePurchaseOrder
  property_count: 14
  slug: agicap-update-purchase-order-dto-v2
- name: UpdateSalesOrder
  property_count: 12
  slug: agicap-update-sales-order-dto
- name: UpdateSalesOrder
  property_count: 12
  slug: agicap-update-sales-order-dto-v2
- name: UpdateSupplierCreditNote
  property_count: 14
  slug: agicap-update-supplier-credit-note-dto
- name: UpdateSupplierCreditNote
  property_count: 14
  slug: agicap-update-supplier-credit-note-dto-v2
- name: UpdateSupplierInvoice
  property_count: 16
  slug: agicap-update-supplier-invoice-dto
- name: UpdateSupplierInvoice
  property_count: 16
  slug: agicap-update-supplier-invoice-dto-v2
- name: WebhookResponse
  property_count: 6
  slug: agicap-webhook-response
jsonld:
- class_count: 120
  name: Agicap Context
  property_count: 123
  slug: agicap-context
layout: provider
modified: '2026-07-17'
name: Agicap
nav: Providers
network: true
overview: 'Agicap publishes 19 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Account reports API, Accrued interests API, Analytical Plan API, and 49 more. Tagged areas include Company, Cash Management, Treasury, Payments, and Banking.


  The Agicap catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Agicap''s developer surface includes changelog, support, documentation, API reference, getting-started guide, engineering blog, pricing, and 45 more developer resources.'
plans:
- name: Agicap Plans Pricing
  plan_count: 0
  slug: agicap-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Agicap Rate Limits
  slug: agicap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Agicap API Rules
  rule_count: 55
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 19
  slug: agicap-rules
scopes:
- name: Agicap Scopes
  scope_count: 5
  slug: agicap-scopes
  summary_line: 5 scopes · clientCredentials/implicit
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 20.4
      score: 40.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.32
  coverage:
    artifact_dirs: 46
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 69.9
    developer_ergonomics: 36.6
    discoverability: 80.4
    operational_transparency: 73.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 52
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/agicap/agicap-2026-07-25T195300.png
security:
- kind: authentication
  name: Agicap Authentication
  slug: agicap-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Agicap Domain Security
  slug: agicap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agicap Vulnerability Disclosure
  slug: agicap-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Agicap Trust Center
  slug: agicap-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: authenticate-to-the-agicap-public-api
  slug: agicap-authenticate
  url: https://artifacts.apis.io/agicap/skills/agicap-authenticate.md
- name: manage-beneficiaries-and-import-payment-files
  slug: agicap-import-payments
  url: https://artifacts.apis.io/agicap/skills/agicap-import-payments.md
- name: subscribe-to-agicap-events-with-webhooks
  slug: agicap-manage-webhooks
  url: https://artifacts.apis.io/agicap/skills/agicap-manage-webhooks.md
- name: synchronize-business-documents-into-agicap
  slug: agicap-sync-business-documents
  url: https://artifacts.apis.io/agicap/skills/agicap-sync-business-documents.md
slug: agicap
tags:
- Company
- Cash Management
- Treasury
- Payments
- Banking
- Accounts Receivable
- E-Invoicing
- Financial Services
- Fintech
- Applicative Saas
website: https://agicap.com/
---
