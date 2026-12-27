---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'GraphQL API for Business NXT, Visma''s ERP for mid-market Nordic customers. Two endpoints share one schema: /api/graphql for a Visma.net user context (authorization code with PKCE) and /api/graphql-ser'
  name: Visma Business NXT GraphQL API
  slug: visma-business-nxt-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Account API from Visma — 2 operation(s) for account.
  name: Visma Account API
  phrasing_intents:
  - id: Account_GetByaccountCd
    intent: Get a general ledger account
    question: How do I look up one chart of accounts by its account code?
  - id: Account_PutByaccountCd
    intent: Update a general ledger account
    question: How do I change the description or currency of an existing GL account?
  - id: Account_GetAll
    intent: List general ledger accounts
    question: Which general ledger accounts exist in my ERP?
  - id: Account_Post
    intent: Create a general ledger account
    question: How do I add a new chart of accounts entry?
  phrasing_ops: 4
  slug: visma-account-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'The bookkeeping accounts used to categorize financial transactions within your company. Overview of Accounts Functionality: [Accounts](https://support.spiris.se/bokforing-fakturering-plus/en-se/conten'
  name: Visma Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List all accounts in a fiscal year
    question: What accounts exist in my current fiscal year?
  - id: postAccounts
    intent: Create an account in a fiscal year
    question: How do I add a new bank account to a fiscal year?
  - id: getAccountsStandardaccounts
    intent: List the standard chart of accounts
    question: What are the standard account numbers for Dutch companies?
  - id: getAccountsByFiscalyearId
    intent: List accounts in one fiscal year
    question: Which accounts are in a particular fiscal year?
  - id: getAccountsByFiscalyearIdByAccountNumber
    intent: Get one account in a fiscal year
    question: What are the details of a single account in a fiscal year?
  - id: putAccountsByFiscalyearIdByAccountNumber
    intent: Replace an account in a fiscal year
    question: How do I change an existing account's details?
  phrasing_ops: 6
  slug: visma-accounts-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Creating or getting agreements for the company.
  name: Visma Agreements API
  phrasing_intents:
  - id: getV1Agreements
    intent: List agreements (v1)
    question: Which employment agreements are set up in the v1 payroll system?
  - id: getV1AgreementsByAgreementId
    intent: Get an agreement (v1)
    question: What are the details of one agreement in the v1 system?
  - id: getV2Agreements
    intent: List agreements (v2)
    question: Which agreements exist in the v2 payroll system?
  - id: postV2Agreements
    intent: Create an agreement
    question: How do I create a new employment agreement?
  - id: getV2AgreementsByAgreementId
    intent: Get an agreement by ID
    question: Can I look up an agreement from its ID?
  phrasing_ops: 5
  slug: visma-agreements-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: The periods used to distribute or allocate revenues and expenses across specific dates or accounting periods. Allocation periods help ensure accurate financial reporting and matching of income and cos
  name: Visma Allocation Periods API
  phrasing_intents:
  - id: getAllocationperiods
    intent: List allocation periods
    question: What allocation periods exist for allocating supplier invoices?
  - id: postAllocationperiods
    intent: Add allocation periods to vouchers or invoices
    question: How do I create new allocation periods for a supplier invoice?
  - id: putAllocationperiods
    intent: Update allocation periods on vouchers or invoices
    question: How do I change the allocation periods on a supplier invoice?
  - id: getAllocationperiodsByAllocationPeriodId
    intent: Get one allocation period
    question: What are the start, end and active status of a specific allocation period?
  phrasing_ops: 4
  slug: visma-allocationperiods-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Handles approval operations for various document types including supplier invoice drafts and VAT reports. <br><br> ___ Available in any of the following variants: * Pro * Standard * Bookkeeping * Solo'
  name: Visma Approval API
  phrasing_intents:
  - id: putApprovalVatreportById
    intent: Approve or reject a VAT report
    question: How do I approve a VAT report that's ready for review?
  - id: putApprovalSupplierinvoiceById
    intent: Approve or reject a supplier invoice draft
    question: How do I approve a supplier invoice draft?
  phrasing_ops: 2
  slug: visma-approval-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'App store activation status management for third-party integrations. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Bookkeeping * Solo'
  name: Visma App Store Activation Status API
  phrasing_intents:
  - id: getAppstoreStatus
    intent: Check which third-party apps are activated
    question: Is the third-party app store activated for my user?
  - id: putAppstoreStatus
    intent: Activate or deactivate a third-party app
    question: How do I deactivate a third-party app in the app store?
  phrasing_ops: 2
  slug: visma-appstoreactivationstatus-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Article account codings define the accounting rules and VAT settings for articles (products/services) in the system. Overview of Article Account Codings Functionality: [Article Account Codings](https:'
  name: Visma Article Account Codings API
  phrasing_intents:
  - id: getArticleaccountcodings
    intent: List article account codings
    question: Which article account codings exist for my products?
  - id: getArticleaccountcodingsByArticleAccountCodingId
    intent: Get one article account coding
    question: What accounts and VAT settings does a particular article account coding use?
  phrasing_ops: 2
  slug: visma-articleaccountcodings-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Groups used to categorise and organise the articles. Overview of Article Labels Functionality: [Article labels](https://support.spiris.se/bokforing-fakturering-plus/en-se/content/online-help/settings-'
  name: Visma Article Labels API
  phrasing_intents:
  - id: getArticlelabels
    intent: List article labels
    question: What article labels are defined in my eAccounting system?
  - id: postArticlelabels
    intent: Create an article label
    question: How do I create a new article label for categorizing transactions?
  - id: getArticlelabelsByArticlelabelid
    intent: Get an article label
    question: How do I look up one article label by its ID?
  - id: putArticlelabelsByArticleLabelId
    intent: Replace an article label
    question: How do I rename an existing article label?
  - id: deleteArticlelabelsByArticleLabelId
    intent: Delete an article label
    question: How do I delete an article label I no longer use?
  phrasing_ops: 5
  slug: visma-articlelabels-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'A product or service that the company offers to customers, used on quotes and invoices. Overview of Articles Functionality: [Articles](https://support.spiris.se/bokforing-fakturering/en-se/content/onl'
  name: Visma Articles API
  phrasing_intents:
  - id: getArticles
    intent: List articles
    question: How do I list all articles in my eAccounting company?
  - id: postArticles
    intent: Create an article
    question: How do I add a new product article to eAccounting?
  - id: getArticlesByArticleId
    intent: Get an article
    question: How do I look up one article by its ID?
  - id: putArticlesByArticleId
    intent: Replace an article
    question: How do I update an existing article's details?
  phrasing_ops: 4
  slug: visma-articles-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Attachment API from Visma — 1 operation(s) for attachment.
  name: Visma Attachment API
  phrasing_intents:
  - id: Attachment_GetByattachmentId
    intent: Get an attachment's latest revision
    question: How do I download the latest version of an attachment?
  - id: Attachment_PutByattachmentId
    intent: Update an attachment
    question: How do I change the details of an existing attachment?
  phrasing_ops: 2
  slug: visma-attachment-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Links that connect attachments, such as documents or images, to related records like invoices or vouchers. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Bookk'
  name: Visma Attachment Links API
  phrasing_intents:
  - id: postAttachmentlinks
    intent: Link attachments to a document
    question: How do I attach several files to a supplier invoice?
  - id: deleteAttachmentlinksByAttachmentId
    intent: Unlink an attachment from a document
    question: How do I remove an attachment from a document?
  phrasing_ops: 2
  slug: visma-attachmentlinks-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Files or documents that can be linked to records such as supplier invoices and vouchers. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Bookkeeping * Solo'
  name: Visma Attachments API
  phrasing_intents:
  - id: getAttachments
    intent: List attachments on documents
    question: Which attachments are still unmatched on my invoices?
  - id: postAttachments
    intent: Attach a file to a document
    question: How do I attach a scanned receipt to an invoice?
  - id: getAttachmentsByAttachmentId
    intent: Get an attachment
    question: How do I download a specific attachment?
  - id: deleteAttachmentsByAttachmentId
    intent: Delete an attachment
    question: Can I delete an attachment that is already linked to a transaction?
  phrasing_ops: 4
  slug: visma-attachments-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Attribute API from Visma — 2 operation(s) for attribute.
  name: Visma Attribute API
  phrasing_intents:
  - id: Attribute_GetAttributeByattributeId
    intent: Get a custom field attribute
    question: What control type and entry mask does a specific custom field attribute have?
  - id: Attribute_PutByattributeId
    intent: Update a custom field attribute
    question: How do I change the validation regex on an existing custom field?
  - id: Attribute_DeleteByattributeId
    intent: Delete a custom field attribute
    question: How do I remove a custom field attribute I no longer use?
  - id: Attribute_GetAttributes
    intent: List custom field attributes
    question: Which custom fields are internal and what control type do they use?
  - id: Attribute_Post
    intent: Create a custom field attribute
    question: How do I add a new custom field to the ERP?
  phrasing_ops: 5
  slug: visma-attribute-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Background API from Visma — 2 operation(s) for background.
  name: Visma Background API
  phrasing_intents:
  - id: Background_GetBackgroundApiOperationByrequestId
    intent: Check a background operation's state
    question: Has my long-running background operation finished yet?
  - id: Background_GetBackgroundApiOperationContentByrequestId
    intent: Get the response of a background operation
    question: Where do I get the results of a background operation?
  phrasing_ops: 2
  slug: visma-background-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Available banks in the system for banking operations and integrations. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Bookkeeping * Solo'
  name: Visma Bank API
  phrasing_intents:
  - id: getBanks
    intent: List banks available for the company
    question: Which bank identifiers can I use for my company's country?
  phrasing_ops: 1
  slug: visma-bank-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Blob API from Visma — 3 operation(s) for blob.
  name: Visma Blob API
  phrasing_intents:
  - id: Blob_GetByblobId
    intent: Download an attachment by its ID
    question: How do I download a file attachment from the ERP using its blob ID?
  - id: Blob_GetPresignedUrl
    intent: Get a presigned URL to download an attachment
    question: Can I get a presigned URL to download an attachment?
  - id: Blob_GetMetadataByblobId
    intent: Get metadata for an attachment
    question: What metadata is stored for an attachment?
  phrasing_ops: 3
  slug: visma-blob-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Branch API from Visma — 3 operation(s) for branch.
  name: Visma Branch API
  phrasing_intents:
  - id: Branch_GetSpecificBranchBybranchNumber
    intent: Get one branch
    question: Can I look up a single branch by its number?
  - id: Branch_GetAllBranches
    intent: List branches
    question: Which branches exist in my ERP?
  - id: Branch_PutBankSettingsForBranchBybranchNumber
    intent: Update a branch's bank settings
    question: How do I change a branch's bank account details?
  phrasing_ops: 3
  slug: visma-branch-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Creating or getting break rules of the company.
  name: Visma Break Rule API
  phrasing_intents:
  - id: getV1Breakrules
    intent: List break rules (v1)
    question: What break rules are configured in the v1 payroll API?
  - id: getV1BreakrulesByBreakRuleId
    intent: Get a break rule (v1)
    question: How do I read one break rule by ID in the v1 API?
  - id: getV2Breakrules
    intent: List break rules (v2)
    question: Which break rules exist in the v2 payroll API?
  - id: postV2Breakrules
    intent: Create a break rule (v2)
    question: How do I add a new lunch break rule in the v2 payroll API?
  - id: getV2BreakrulesByBreakRuleId
    intent: Get a break rule
    question: Can I look up a single break rule by its ID?
  phrasing_ops: 5
  slug: visma-breakrule-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Budget API from Visma — 1 operation(s) for budget.
  name: Visma Budget API
  phrasing_intents:
  - id: Budget_GetAll
    intent: List budget figures for a ledger
    question: What budget figures exist for a branch and ledger in a financial year?
  - id: Budget_Put
    intent: Update a budget figure
    question: How do I change the amount on a budget figure?
  - id: Budget_CreateBudget
    intent: Create a budget figure
    question: How do I add a new budget figure for a subaccount?
  phrasing_ops: 3
  slug: visma-budget-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing care of sick child shortcuts for employees. Care of sick child shortcuts allow tracking of employee leaves related to caring for sick children.
  name: Visma Care Of Sick Child API
  phrasing_intents:
  - id: postV2ShortcutsCareofsickchild
    intent: Register a care of sick child shortcut
    question: How do I register a parent's sick child care shortcut for payroll?
  - id: getV2ShortcutsCareofsickchildByShortcutId
    intent: Get a care of sick child shortcut
    question: What are the dates and registration method of a specific sick child care shortcut?
  - id: putV2ShortcutsCareofsickchildByShortcutId
    intent: Update a care of sick child shortcut
    question: Can I change the dates on a sick child care shortcut that hasn't been imported yet?
  - id: deleteV2ShortcutsCareofsickchildByShortcutId
    intent: Delete a care of sick child shortcut
    question: Can I delete a sick child care shortcut that a payroll admin hasn't imported yet?
  - id: getV2ShortcutsCareofsickchildByStartDateByEndDate
    intent: List sick child care shortcuts in a date range
    question: Which sick child care shortcuts were registered between two dates?
  phrasing_ops: 5
  slug: visma-careofsickchild-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing care of sick child shortcuts for employees. Care of sick child shortcuts allow tracking of employee leaves related to caring for sick children.
  name: Visma Care Of Sick Children API
  phrasing_intents:
  - id: postV1ShortcutsCareofsickchild
    intent: Register care of sick child time for an employee
    question: How do I register time off for an employee who is caring for a sick child?
  - id: getV1ShortcutsCareofsickchildByCareOfSickChildId
    intent: Get one sick child care shortcut
    question: Can I look up a single sick child care shortcut by its ID?
  - id: getV1ShortcutsCareofsickchildByStartDateByEndDate
    intent: List sick child care shortcuts in a date range
    question: Which sick child care shortcuts were registered between two dates?
  - id: putV1ShortcutsCareofsickchildById
    intent: Update a sick child care shortcut
    question: Can I edit a sick child care shortcut before it is imported?
  phrasing_ops: 4
  slug: visma-careofsickchildren-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Carrier API from Visma — 2 operation(s) for carrier.
  name: Visma Carrier API
  phrasing_intents:
  - id: Carrier_GetCarrierBycarrierName
    intent: Get a carrier by name
    question: How do I look up one carrier's details by its name?
  - id: Carrier_GetAllCarriers
    intent: List carriers
    question: Which carriers are set up in the ERP?
  phrasing_ops: 2
  slug: visma-carrier-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CashAccount API from Visma — 2 operation(s) for cashaccount.
  name: Visma Cash Account API
  phrasing_intents:
  - id: CashAccount_GetByaccountNumber
    intent: Get a cash account
    question: What are the details of a specific cash account?
  - id: CashAccount_GetAll
    intent: List cash accounts
    question: Which cash accounts exist in the ERP?
  phrasing_ops: 2
  slug: visma-cashaccount-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CashSale API from Visma — 2 operation(s) for cashsale.
  name: Visma Cash Sale API
  phrasing_intents:
  - id: CashSale_GetBydocumentNumber
    intent: Get a cash sale by document number
    question: What were the products and totals on cash sale 12345?
  - id: CashSale_PutBydocumentNumber
    intent: Update a cash sale
    question: How do I change the lines or payment method on an existing cash sale?
  - id: CashSale_GetAllCashSales
    intent: List cash sales
    question: Which cash sales were created in a given financial period?
  - id: CashSale_Post
    intent: Create a cash sale
    question: How do I create a cash sale for a customer?
  phrasing_ops: 4
  slug: visma-cashsale-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CashTransaction API from Visma — 5 operation(s) for cashtransaction.
  name: Visma Cash Transaction API
  phrasing_intents:
  - id: CashTransaction_GetByreferenceNbr
    intent: Get one cash transaction
    question: How do I look up a single cash transaction by its reference number?
  - id: CashTransaction_PutByreferenceNbr
    intent: Update a cash transaction
    question: How do I change the date or account on an existing cash transaction?
  - id: CashTransaction_GetAll
    intent: List cash transactions
    question: Can I list all cash transactions posted in a financial period?
  - id: CashTransaction_CreateCashTransaction
    intent: Create a cash transaction
    question: How do I post a new cash transaction into the ledger?
  - id: CashTransaction_ReleaseByreferenceNbr
    intent: Release a cash transaction
    question: How do I release a cash transaction that is on hold?
  - id: CashTransaction_ReverseByreferenceNbr
    intent: Reverse a cash transaction
    question: How do I reverse a cash transaction I posted by mistake?
  - id: CashTransaction_CreateAttachmentByreferenceNbr
    intent: Attach a file to a cash transaction
    question: How do I attach a receipt to a cash transaction?
  phrasing_ops: 7
  slug: visma-cashtransaction-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Contact API from Visma — 2 operation(s) for contact.
  name: Visma Contact API
  phrasing_intents:
  - id: Contact_GetBycontactId
    intent: Get a contact
    question: How do I look up one contact's details by ID?
  - id: Contact_PutBycontactId
    intent: Update a contact
    question: How do I change a contact's email address?
  - id: Contact_GetAllContacts
    intent: List contacts
    question: How do I list all contacts in a customer account?
  - id: Contact_CreateContact
    intent: Create a contact
    question: How do I add a new person as a contact?
  phrasing_ops: 4
  slug: visma-contact-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The ContractTemplate API from Visma — 1 operation(s) for contracttemplate.
  name: Visma Contract Template API
  phrasing_intents:
  - id: ContractTemplate_GetAll
    intent: List contract templates
    question: What contract templates exist in my ERP?
  phrasing_ops: 1
  slug: visma-contracttemplate-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The ContractUsage API from Visma — 2 operation(s) for contractusage.
  name: Visma Contract Usage API
  phrasing_intents:
  - id: ContractUsage_GetSpecificBycontractId
    intent: Get one contract usage record
    question: How do I read a single contract usage record by its ID?
  - id: ContractUsage_PutBycontractId
    intent: Update a contract usage record
    question: How do I update the lines on a contract usage record?
  - id: ContractUsage_GetAll
    intent: List contract usage records
    question: Which contract usage records have been modified since a date?
  phrasing_ops: 3
  slug: visma-contractusage-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Items that belong to cost centers, used for project tracking and cost allocation. Overview of Cost Center Items Functionality: [Cost Centers](https://support.spiris.se/bokforing-fakturering-plus/en-se'
  name: Visma Cost Center Items API
  phrasing_intents:
  - id: getCostcenteritemsByItemId
    intent: Get a cost center item
    question: How do I look up one cost center item by its ID?
  - id: postCostcenteritems
    intent: Create a cost center item
    question: How do I add a new item to a cost center?
  - id: putCostcenteritemsByCostCenterItemId
    intent: Replace a cost center item
    question: How do I change the name or status of an existing cost center item?
  phrasing_ops: 3
  slug: visma-costcenteritems-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'The country information used for customers, suppliers, and addresses in the company. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Solo * Bookkeeping * Payrol'
  name: Visma Countries API
  phrasing_intents:
  - id: getCountries
    intent: List countries
    question: Which countries are available for invoicing?
  - id: getCountriesByCountrycode
    intent: Get a country by its country code
    question: How do I get the name and EU membership status of a country from its two-letter code?
  phrasing_ops: 2
  slug: visma-countries-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Country API from Visma — 2 operation(s) for country.
  name: Visma Country API
  phrasing_intents:
  - id: Country_GetCountryBycountryId
    intent: Get a country by ID
    question: How do I look up a single country's details from its ID?
  - id: Country_GetCountries
    intent: List countries
    question: Which countries are available in the ERP?
  phrasing_ops: 2
  slug: visma-country-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CreditTerm API from Visma — 1 operation(s) for creditterm.
  name: Visma Credit Term API
  phrasing_intents:
  - id: CreditTerm_GetCreditTerms
    intent: List credit terms
    question: What credit terms are set up in Visma.net?
  phrasing_ops: 1
  slug: visma-creditterm-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'The monetary unit for business transactions. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Bookkeeping * InvoicingCollaboration * Solo'
  name: Visma Currencies API
  phrasing_intents:
  - id: getCurrencies
    intent: List currencies available for invoicing
    question: Which currency codes can I use for transactions and invoicing?
  - id: getCurrenciesExchangerate
    intent: Get an exchange rate between currencies
    question: What is the exchange rate between two currencies on a given date?
  phrasing_ops: 2
  slug: visma-currencies-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Currency API from Visma — 2 operation(s) for currency.
  name: Visma Currency API
  phrasing_intents:
  - id: Currency_GetSpecificCurrencyBycuryId
    intent: Get one currency by ID
    question: What exchange rate and settings does a particular currency have?
  - id: Currency_GetAll
    intent: List all currencies
    question: Which currencies are available for exchange rates?
  phrasing_ops: 2
  slug: visma-currency-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CurrencyRate API from Visma — 2 operation(s) for currencyrate.
  name: Visma Currency Rate API
  phrasing_intents:
  - id: CurrencyRate_GetAll
    intent: Get currency exchange rates
    question: What exchange rates are available for a date range?
  - id: CurrencyRate_PostCurrencyRate
    intent: Add a currency exchange rate
    question: How do I add a new exchange rate for a currency pair?
  - id: CurrencyRate_PutCurrencyRateBycurrencyRateId
    intent: Update a currency exchange rate
    question: How do I change an existing exchange rate?
  phrasing_ops: 3
  slug: visma-currencyrate-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CurrencyRateType API from Visma — 1 operation(s) for currencyratetype.
  name: Visma Currency Rate Type API
  phrasing_intents:
  - id: CurrencyRateType_GetAll
    intent: List currency rate types
    question: What currency rate types are available for exchange rates?
  - id: CurrencyRateType_Post
    intent: Create a currency rate type
    question: How do I add a new rate type for a currency?
  phrasing_ops: 2
  slug: visma-currencyratetype-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Customer API from Visma — 18 operation(s) for customer.
  name: Visma Customer API
  phrasing_intents:
  - id: Customer_GetCustomerClasses
    intent: List customer classes
    question: What customer classes are set up for customers?
  - id: Customer_GetSpecificCustomerClassBycustomerClassId
    intent: Get a customer class
    question: How do I look up one customer class by its code?
  - id: Customer_GetCustomerBalanceBycustomerCd
    intent: Get a customer's balance
    question: What is a customer's current balance?
  - id: Customer_GetCustomerDirectDebitBycustomerCd
    intent: Get a customer's direct debit details
    question: What direct debit details are set up for a customer?
  - id: Customer_GetAllOrderForCustomerBycustomerCd
    intent: List a customer's sales orders
    question: Which sales orders have been placed by a customer?
  - id: Customer_GetAllSalesOrderBasicForCustomerBycustomerCd
    intent: List a customer's sales order summaries
    question: Can I get a quick summary of a customer's sales orders?
  - id: Customer_GetAllContactsForCustomerBycustomerCd
    intent: List a customer's contacts
    question: Who are the contacts on a customer record?
  - id: Customer_GetSalesPersonsForCustomerBycustomerCd
    intent: List a customer's sales persons
    question: Which sales persons are assigned to a customer?
  phrasing_ops: 21
  slug: visma-customer-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerCreditNote API from Visma — 7 operation(s) for customercreditnote.
  name: Visma Customer Credit Note API
  phrasing_intents:
  - id: CustomerCreditNote_GetBycreditNoteNumber
    intent: Get a customer credit note
    question: How do I look up one customer credit note by its number?
  - id: CustomerCreditNote_UpdateBycreditNoteNumber
    intent: Update a customer credit note
    question: Can I change the lines or tax details on a customer credit note?
  - id: CustomerCreditNote_DeleteBycreditNoteNumber
    intent: Delete a customer credit note
    question: How do I delete a customer credit note?
  - id: CustomerCreditNote_GetAll
    intent: List customer credit notes
    question: Which customer credit notes have been released?
  - id: CustomerCreditNote_Create
    intent: Create a customer credit note
    question: How do I create a credit note for a customer?
  - id: CustomerCreditNote_PrintBycreditNoteNumber
    intent: Print a customer credit note
    question: How do I get a print version of a customer credit note?
  - id: CustomerCreditNote_ReleaseDocumentBycreditNoteNumber
    intent: Release a customer credit note
    question: How do I release a customer credit note so it can be sent?
  - id: CustomerCreditNote_SendToAutoInvoiceBycreditNoteNumber
    intent: Send a customer credit note to AutoInvoice
    question: How do I send a customer credit note to AutoInvoice?
  phrasing_ops: 10
  slug: visma-customercreditnote-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerCreditNoteV2 API from Visma — 1 operation(s) for customercreditnotev2.
  name: Visma Customer Credit Note V2 API
  phrasing_intents:
  - id: CustomerCreditNoteV2_Create
    intent: Create a customer credit note
    question: How do I issue a credit note to a customer?
  phrasing_ops: 1
  slug: visma-customercreditnotev2-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerCreditWriteOff API from Visma — 2 operation(s) for customercreditwriteoff.
  name: Visma Customer Credit Write Off API
  phrasing_intents:
  - id: CustomerCreditWriteOff_GetBycreditWriteOffNumber
    intent: Get a customer credit write-off
    question: How do I look up one customer credit write-off by its number?
  - id: CustomerCreditWriteOff_GetAll
    intent: List customer credit write-offs
    question: Which customer credit write-offs have been released?
  phrasing_ops: 2
  slug: visma-customercreditwriteoff-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerDebitNote API from Visma — 7 operation(s) for customerdebitnote.
  name: Visma Customer Debit Note API
  phrasing_intents:
  - id: CustomerDebitNote_GetBydebitNoteNumber
    intent: Get a customer debit note
    question: How do I look up one customer debit note by its number?
  - id: CustomerDebitNote_UpdateBydebitNoteNumber
    intent: Update a customer debit note
    question: How do I change the lines or due date on a customer debit note?
  - id: CustomerDebitNote_GetAll
    intent: List customer debit notes
    question: Which customer debit notes are overdue or on a dunning level?
  - id: CustomerDebitNote_Create
    intent: Create a customer debit note
    question: How do I create a new customer debit note?
  - id: CustomerDebitNote_ReleaseDocumentBydebitNoteNumber
    intent: Release a customer debit note
    question: How do I release a customer debit note so it can be invoiced?
  - id: CustomerDebitNote_SendToAutoInvoiceBydebitNoteNumber
    intent: Send a customer debit note to AutoInvoice
    question: How do I send a customer debit note to AutoInvoice?
  - id: CustomerDebitNote_CreateHeaderAttachmentBydebitNoteNumber
    intent: Attach a file to a customer debit note
    question: How do I attach a file to a customer debit note?
  - id: CustomerDebitNote_CreateLineAttachmentBydebitNoteNumberlineNumber
    intent: Attach a file to a line of a customer debit note
    question: How do I attach a file to one line of a customer debit note?
  phrasing_ops: 9
  slug: visma-customerdebitnote-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerDebitNoteV2 API from Visma — 1 operation(s) for customerdebitnotev2.
  name: Visma Customer Debit Note V2 API
  phrasing_intents:
  - id: CustomerDebitNoteV2_Create
    intent: Create a customer debit note
    question: How do I bill a customer for additional charges with a debit note?
  phrasing_ops: 1
  slug: visma-customerdebitnotev2-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerDocument API from Visma — 1 operation(s) for customerdocument.
  name: Visma Customer Document API
  phrasing_intents:
  - id: CustomerDocument_GetAllDocuments
    intent: List customer invoices and credit notes
    question: Can I list all customer invoices released in a financial period?
  phrasing_ops: 1
  slug: visma-customerdocument-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerInvoice API from Visma — 12 operation(s) for customerinvoice.
  name: Visma Customer Invoice API
  phrasing_intents:
  - id: CustomerInvoice_GetWorkTypes
    intent: List customer invoice work types
    question: What work types can I bill on customer invoices?
  - id: CustomerInvoice_GetByinvoiceNumber
    intent: Get a customer invoice
    question: How do I look up one customer invoice by its number?
  - id: CustomerInvoice_UpdateByinvoiceNumber
    intent: Update a customer invoice
    question: Can I change the due date or currency on an existing customer invoice?
  - id: CustomerInvoice_DeleteByinvoiceNumber
    intent: Delete a customer invoice
    question: How do I delete a customer invoice?
  - id: CustomerInvoice_GetRotRutByrefNbr
    intent: Get ROT RUT details for an invoice
    question: What ROT RUT information is stored on a customer invoice?
  - id: CustomerInvoice_PrintInvoiceByrefNbr
    intent: Print a customer invoice
    question: How do I get a print-ready version of a customer invoice?
  - id: CustomerInvoice_GetAll
    intent: List customer invoices
    question: Which customer invoices have been released?
  - id: CustomerInvoice_Create
    intent: Create a customer invoice
    question: How do I create a new customer invoice?
  phrasing_ops: 15
  slug: visma-customerinvoice-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Draft invoices sent to customers before they are finalized and posted to the accounting system. Overview of Customer Invoice Functionality: [Customer Invoices](https://support.spiris.se/bokforing-fakt'
  name: Visma Customer Invoice Drafts API
  phrasing_intents:
  - id: getCustomerinvoicedrafts
    intent: List customer invoice drafts
    question: Which customer invoice drafts have I saved but not sent yet?
  - id: postCustomerinvoicedrafts
    intent: Create a customer invoice draft
    question: How do I save a draft of an invoice to a customer?
  - id: getCustomerinvoicedraftsByInvoiceDraftId
    intent: Get a customer invoice draft
    question: What lines and totals are on a specific customer invoice draft?
  - id: putCustomerinvoicedraftsByCustomerInvoiceDraftId
    intent: Replace a customer invoice draft
    question: How do I overwrite the lines on an existing customer invoice draft?
  - id: deleteCustomerinvoicedraftsByCustomerInvoiceDraftId
    intent: Delete a customer invoice draft
    question: How do I delete a customer invoice draft I no longer need?
  - id: postCustomerinvoicedraftsByCustomerInvoiceDraftIdConvert
    intent: Convert a customer invoice draft to an invoice
    question: How do I turn a customer invoice draft into a sent invoice?
  phrasing_ops: 6
  slug: visma-customerinvoicedrafts-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerInvoiceV2 API from Visma — 1 operation(s) for customerinvoicev2.
  name: Visma Customer Invoice V2 API
  phrasing_intents:
  - id: CustomerInvoiceV2_Create
    intent: Create a customer invoice
    question: How do I create an invoice for a customer in Visma?
  phrasing_ops: 1
  slug: visma-customerinvoicev2-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Groups used to categorise and organise the customers. Overview of Customer Labels Functionality: [Customer Labels](https://support.spiris.se/bokforing-fakturering-plus/en-se/content/online-help/custom'
  name: Visma Customer Labels API
  phrasing_intents:
  - id: getCustomerlabels
    intent: List customer labels
    question: What customer labels are set up in my eAccounting system?
  - id: postCustomerlabels
    intent: Create a customer label
    question: How do I create a new label for customers?
  - id: getCustomerlabelsByCustomerlabelid
    intent: Get a customer label
    question: What name and description does a specific customer label have?
  - id: putCustomerlabelsByCustomerlabelid
    intent: Replace a customer label
    question: How do I rename an existing customer label?
  - id: deleteCustomerlabelsByCustomerlabelid
    intent: Delete a customer label
    question: How do I remove a customer label I no longer use?
  phrasing_ops: 5
  slug: visma-customerlabels-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'A record of a financial transaction affecting a customer account, such as invoices, payments, or credit notes. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * S'
  name: Visma Customer Ledger Items API
  phrasing_intents:
  - id: getCustomerledgeritems
    intent: List customer ledger items
    question: Which customer ledger items are outstanding?
  - id: postCustomerledgeritems
    intent: Register a customer ledger item from a voucher
    question: How do I manually register a customer receivable that already has a voucher?
  - id: getCustomerledgeritemsByCustomerLedgerItemId
    intent: Get a customer ledger item
    question: What is the remaining amount on a specific customer ledger item?
  - id: postCustomerledgeritemsCustomerledgeritemswithvoucher
    intent: Create a ledger item with its voucher
    question: Can I create a customer ledger item and its voucher in one step?
  phrasing_ops: 4
  slug: visma-customerledgeritems-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerOverdueCharge API from Visma — 5 operation(s) for customeroverduecharge.
  name: Visma Customer Overdue Charge API
  phrasing_intents:
  - id: CustomerOverdueCharge_GetByoverdueChargeNumber
    intent: Get a customer overdue charge
    question: How do I look up one overdue charge by its number?
  - id: CustomerOverdueCharge_UpdateByoverdueChargeNumber
    intent: Update a customer overdue charge
    question: Can I change the payment method or credit terms on an overdue charge?
  - id: CustomerOverdueCharge_GetAll
    intent: List customer overdue charges
    question: Which overdue charges are still open?
  - id: CustomerOverdueCharge_ReleaseDocumentByoverdueChargeNumber
    intent: Release an overdue charge
    question: How do I release an overdue charge so it can be paid?
  - id: CustomerOverdueCharge_CreateHeaderAttachmentByoverdueChargeNumber
    intent: Attach a file to an overdue charge
    question: Can I attach a file to an overdue charge?
  - id: CustomerOverdueCharge_CreateLineAttachmentByoverdueChargeNumberlineNumber
    intent: Attach a file to an overdue charge line
    question: Can I attach a file to a specific line on an overdue charge?
  phrasing_ops: 6
  slug: visma-customeroverduecharge-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerPayment API from Visma — 4 operation(s) for customerpayment.
  name: Visma Customer Payment API
  phrasing_intents:
  - id: CustomerPayment_GetBypaymentNumber
    intent: Get a customer payment
    question: How do I look up one customer payment by its number?
  - id: CustomerPayment_PutBypaymentNumber
    intent: Update a customer payment
    question: Can I change the reference number or amount on a customer payment?
  - id: CustomerPayment_GetAllPayments
    intent: List customer payments
    question: Which customer payments were released or voided in a given period?
  - id: CustomerPayment_CreatePayment
    intent: Create a customer payment
    question: How do I record a new payment from a customer?
  - id: CustomerPayment_ReleasePaymentBypaymentNumber
    intent: Release a customer payment
    question: How do I release a customer payment that is on hold?
  - id: CustomerPayment_VoidPaymentBypaymentNumber
    intent: Void a customer payment
    question: How do I cancel a customer payment?
  phrasing_ops: 6
  slug: visma-customerpayment-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerPaymentMethod API from Visma — 3 operation(s) for customerpaymentmethod.
  name: Visma Customer Payment Method API
  phrasing_intents:
  - id: CustomerPaymentMethod_GetCustomerPaymentMethodBycustomerIdcustomerPaymentMethodId
    intent: Get one customer's payment method
    question: How do I fetch a single payment method on a customer?
  - id: CustomerPaymentMethod_UpdateCustomerPaymentMethodBycustomerIdcustomerPaymentMethodId
    intent: Update a customer's payment method
    question: Can I change the details of a customer's payment method?
  - id: CustomerPaymentMethod_GetCustomerPaymentMethodsBycustomerId
    intent: List a customer's payment methods
    question: Which payment methods are on a customer?
  - id: CustomerPaymentMethod_GetCustomerPaymentMethods
    intent: List a customer's saved payment methods
    question: Which saved cards and bank accounts does a customer have?
  - id: CustomerPaymentMethod_CreateCustomerPaymentMethod
    intent: Add a customer payment method
    question: How do I add a new payment method for a customer?
  phrasing_ops: 5
  slug: visma-customerpaymentmethod-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Organizations or individuals that purchase goods or services from your business. Overview of Customer Functionality: [Customers](https://support.spiris.se/bokforing-fakturering-plus/en-se/content/onli'
  name: Visma Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Which customers are set up in my eAccounting system?
  - id: postCustomers
    intent: Create a customer
    question: How do I add a new customer to eAccounting?
  - id: getCustomersByCustomerId
    intent: Get a customer
    question: How do I look up one customer's details by ID?
  - id: putCustomersByCustomerId
    intent: Update a customer
    question: How do I change an existing customer's address or email?
  - id: deleteCustomersByCustomerId
    intent: Delete a customer
    question: How do I delete a customer that has no transactions?
  - id: getCustomersByCustomerIdAutoinvoicerecipients
    intent: List a customer's auto-invoice recipients
    question: Which email addresses can receive electronic invoices for a customer?
  phrasing_ops: 6
  slug: visma-customers-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerSalesPrice API from Visma — 2 operation(s) for customersalesprice.
  name: Visma Customer Sales Price API
  phrasing_intents:
  - id: CustomerSalesPrice_GetCustomerSalesPrices
    intent: List customer sales prices
    question: What customer sales prices are set up for a product?
  - id: CustomerSalesPrice_PostCustomerSalesPrice
    intent: Create a customer sales price
    question: How do I set a customer-specific price for a product?
  - id: CustomerSalesPrice_GetCustomerSalesPriceByrecordId
    intent: Get a customer sales price
    question: What price is set for a customer on a product?
  - id: CustomerSalesPrice_PutCustomerSalesPriceByrecordId
    intent: Update a customer sales price
    question: How do I change an existing customer sales price?
  phrasing_ops: 4
  slug: visma-customersalesprice-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The CustomerV2 API from Visma — 1 operation(s) for customerv2.
  name: Visma Customer V2 API
  phrasing_intents:
  - id: CustomerV2_GetAllCustomerBalance
    intent: Get customer balances for a period
    question: What is the balance of a customer in a given financial period?
  phrasing_ops: 1
  slug: visma-customerv2-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The DeferralCode API from Visma — 2 operation(s) for deferralcode.
  name: Visma Deferral Code API
  phrasing_intents:
  - id: DeferralCode_GetDeferralCodeBydeferralCodeId
    intent: Get one deferral code
    question: How do I look up a single deferral code by its ID?
  - id: DeferralCode_GetDeferralCodes
    intent: List deferral codes
    question: Which deferral codes exist for posting deferrals?
  phrasing_ops: 2
  slug: visma-deferralcode-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Ways or means by which goods are delivered to the customer. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Solo'
  name: Visma Delivery Methods API
  phrasing_intents:
  - id: getDeliverymethods
    intent: List delivery methods
    question: What delivery methods are available for shipping or invoicing?
  - id: postDeliverymethods
    intent: Create a delivery method
    question: How do I add a new delivery method like DHL or FedEx?
  - id: getDeliverymethodsByDeliveryMethodId
    intent: Get a delivery method
    question: What name and code does a particular delivery method have?
  phrasing_ops: 3
  slug: visma-deliverymethods-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Department API from Visma — 2 operation(s) for department.
  name: Visma Department API
  phrasing_intents:
  - id: Department_GetDepartmentBydepartmentId
    intent: Get a department
    question: What expense account and subaccount is a department set up with?
  - id: Department_UpdateDepartmentBydepartmentId
    intent: Update a department's expense account
    question: How do I change the expense account a department posts to?
  - id: Department_GetAllDepartmentDtos
    intent: List departments
    question: Which departments exist in the ERP?
  - id: Department_CreateDepartment
    intent: Create a department
    question: How do I create a new department?
  phrasing_ops: 4
  slug: visma-department-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Dimension API from Visma — 5 operation(s) for dimension.
  name: Visma Dimension API
  phrasing_intents:
  - id: Dimension_GetDimensionList
    intent: List dimension IDs and names
    question: Which dimension IDs and names can I use for filtering customer accounts?
  - id: Dimension_GetDimensionBydimensionId
    intent: Get a dimension by ID
    question: What are the details of one dimension?
  - id: Dimension_GetSegmentBydimensionIdsegmentId
    intent: Get a segment of a dimension
    question: What values can a particular segment of a dimension take?
  - id: Dimension_UpdateSegmentBydimensionIdsegmentId
    intent: Update a segment's values
    question: How do I change the values a dimension segment accepts?
  - id: Dimension_GetSegmentValueBydimensionIdsegmentIdvalueId
    intent: Get a segment value by ID
    question: How do I look up a segment value when I have its Base64 ID?
  - id: Dimension_GetSegmentValueBydimensionIdsegmentIdpublicId
    intent: Get a segment value by public ID
    question: Can I fetch a segment value in an ERP dimension using its public ID?
  phrasing_ops: 6
  slug: visma-dimension-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Discount API from Visma — 4 operation(s) for discount.
  name: Visma Discount API
  phrasing_intents:
  - id: Discount_GetDiscounts
    intent: List price discounts
    question: What discounts are set up in Visma for a given series?
  - id: Discount_Post
    intent: Create a price discount
    question: How do I add a new discount to a series?
  - id: Discount_PutBydiscountCodeseries
    intent: Update a discount
    question: How do I change an existing discount's description?
  - id: Discount_DeleteBydiscountCodeseries
    intent: Delete a discount
    question: How do I remove a discount from a series?
  - id: Discount_UpdateDiscountsBydiscountCodeseriesfilerDate
    intent: Update discounts filtered by date
    question: Can I change discounts that were effective before a certain date?
  - id: Discount_UpdateDiscountsBydiscountCodeseries
    intent: Update all discounts in a series
    question: How do I change every discount in a series at once?
  phrasing_ops: 6
  slug: visma-discount-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Agreements that define specific discount terms and conditions for customers. Overview of Discount Agreement Functionality: [Discount Agreements](https://support.spiris.se/bokforing-fakturering-plus/en'
  name: Visma Discount Agreements API
  phrasing_intents:
  - id: getDiscountagreements
    intent: List discount agreements
    question: Which discount agreements are set up in my eAccounting?
  - id: getDiscountagreementsByDiscountAgreementId
    intent: Get a discount agreement
    question: What are the terms of a specific discount agreement?
  phrasing_ops: 2
  slug: visma-discountagreements-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The DiscountCodeV2 API from Visma — 1 operation(s) for discountcodev2.
  name: Visma Discount Code V2 API
  phrasing_intents:
  - id: DiscountCodeV2_GetDiscountCodes
    intent: List discount codes
    question: Which discount codes exist in my ERP?
  phrasing_ops: 1
  slug: visma-discountcodev2-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The DiscountV2 API from Visma — 1 operation(s) for discountv2.
  name: Visma Discount V2 API
  phrasing_intents:
  - id: DiscountV2_GetDiscounts
    intent: List discounts
    question: Can I get all discounts created since a certain date?
  phrasing_ops: 1
  slug: visma-discountv2-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Documents represent uploaded or generated files, such as VAT reports PDF''s and backgrounds. <br><br> ___ Available in any of the following variants: * Pro * Standard * Bookkeeping * Invoicing * Solo'
  name: Visma Documents API
  phrasing_intents:
  - id: getDocumentsById
    intent: Get a document by its ID
    question: How do I download a VAT report PDF by its document ID?
  - id: getBackgrounds
    intent: List document backgrounds
    question: What background templates are available for invoices and quotes?
  phrasing_ops: 2
  slug: visma-documents-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The EarningType API from Visma — 2 operation(s) for earningtype.
  name: Visma Earning Type API
  phrasing_intents:
  - id: EarningType_GetEarningTypeBytypeCd
    intent: Get one earnings type by code
    question: How do I look up a single earnings type by its code?
  - id: EarningType_GetAllEarningTypeDtos
    intent: List earnings types
    question: Which earnings types are set up in payroll?
  phrasing_ops: 2
  slug: visma-earningtype-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Employee API from Visma — 6 operation(s) for employee.
  name: Visma Employee API
  phrasing_intents:
  - id: Employee_GetEmployeeByemployeeCd
    intent: Get an employee by employee code
    question: How do I look up one employee's record by their employee code?
  - id: Employee_PutByemployeeCd
    intent: Update an employee's record
    question: How do I change an employee's department or status?
  - id: Employee_GetAllEmployees
    intent: List employees
    question: How do I pull every employee record from the payroll system?
  - id: Employee_CreateEmployee
    intent: Create an employee
    question: How do I add a new employee to the system?
  - id: Employee_GetEmployeeTimeCards
    intent: Get an employee's time cards
    question: How do I pull the time cards for one employee?
  - id: Employee_GetEmployeeExpenseClaimsByemployeeCd
    intent: Get an employee's expense claims
    question: How do I pull all expense claims submitted by one employee?
  - id: Employee_GetEmployeeExpenseReceiptsByemployeeCd
    intent: Get an employee's expense receipts
    question: How do I pull the receipts submitted by one employee?
  - id: Employee_ChangeEmployeeNrActionByinternalId
    intent: Change an employee's employee number
    question: How do I change an employee's employee number?
  phrasing_ops: 8
  slug: visma-employee-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Managing employees in your company's payroll system. You can retrieve employee information including personal details, contract status, employment agreements, work schedules, holiday balances, and tim
  name: Visma Employees API
  phrasing_intents:
  - id: getV1Employees
    intent: List all employees (v1)
    question: How do I get the full list of employees in my company?
  - id: getV1EmployeesByEmployeeId
    intent: Get an employee (v1)
    question: How do I fetch one employee's record by id on v1?
  - id: getV2Employees
    intent: List all employees (v2)
    question: What does the v2 API return when listing all employees?
  - id: postV2Employees
    intent: Create an employee
    question: How do I add a new employee to my company?
  - id: getV2EmployeesByEmployeeId
    intent: Get an employee (v2)
    question: How do I read a single employee's details with v2?
  - id: postV2EmployeesByEmployeeIdWorkschedules
    intent: Assign a work schedule to an employee
    question: How do I give an employee a work schedule?
  - id: postV2EmployeesByEmployeeIdAgreements
    intent: Add an agreement to an employee
    question: How do I attach an agreement to an employee?
  phrasing_ops: 7
  slug: visma-employees-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The ExpenseClaim API from Visma — 5 operation(s) for expenseclaim.
  name: Visma Expense Claim API
  phrasing_intents:
  - id: ExpenseClaim_GetExpenseClaimByexpenseClaimNbr
    intent: Get an expense claim
    question: How do I view one employee expense claim?
  - id: ExpenseClaim_PutByexpenseClaimNbr
    intent: Update an expense claim
    question: Can I change the employee or customer on an expense claim?
  - id: ExpenseClaim_DeleteByexpenseClaimNbr
    intent: Delete an expense claim
    question: Can I delete an expense claim I no longer need?
  - id: ExpenseClaim_GetAll
    intent: List expense claims
    question: Which expense claims are still pending approval?
  - id: ExpenseClaim_CreateExpenseClaim
    intent: Create an expense claim
    question: How do I submit an employee's travel expenses as a new claim?
  - id: ExpenseClaim_PutExpenseClaimOnHoldByexpenseClaim
    intent: Put an expense claim on hold
    question: Can I pause an expense claim while waiting for more details?
  - id: ExpenseClaim_SubmitExpenseClaimByexpenseClaim
    intent: Submit an expense claim
    question: How do I submit an expense claim for approval?
  - id: ExpenseClaim_SendExpenseClaimToApprovalByexpenseClaim
    intent: Send an expense claim to approval
    question: Can I route an expense claim straight to the approval workflow?
  phrasing_ops: 8
  slug: visma-expenseclaim-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The ExpenseReceipt API from Visma — 3 operation(s) for expensereceipt.
  name: Visma Expense Receipt API
  phrasing_intents:
  - id: ExpenseReceipt_GetByreceiptNumber
    intent: Get an expense receipt
    question: How do I look up one expense receipt by its number?
  - id: ExpenseReceipt_PutByreceiptNumber
    intent: Update an expense receipt
    question: Can I change the amount or date on an expense receipt?
  - id: ExpenseReceipt_DeleteByreceiptNumber
    intent: Delete an expense receipt
    question: How do I remove an expense receipt from the system?
  - id: ExpenseReceipt_GetAll
    intent: List expense receipts
    question: Which expense receipts were claimed by a particular employee?
  - id: ExpenseReceipt_Post
    intent: Create an expense receipt
    question: How do I add a new expense receipt for an employee?
  - id: ExpenseReceipt_CreateAttachmentByreceiptNumber
    intent: Attach a file to an expense receipt
    question: How do I attach a scanned receipt to an expense receipt?
  phrasing_ops: 6
  slug: visma-expensereceipt-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for reporting per-employee values for a deviation period from an external system. An external period carries a percentage-based project/cost-center distribution for the employee's worked ti
  name: Visma External Periods API
  phrasing_intents:
  - id: getV2Externalperiods
    intent: List external periods
    question: What external periods have been posted for payroll deviation?
  - id: postV2Externalperiods
    intent: Post an external period for deviation
    question: How do I post a deviation period for an employee?
  - id: getV2ExternalperiodsByExternalPeriodId
    intent: Get an external period
    question: What does one external period contain?
  - id: deleteV2ExternalperiodsByExternalPeriodId
    intent: Delete an external period
    question: Can I delete an external period?
  - id: getV2ExternalperiodsByEmployeeIdByDeviationDate
    intent: Get an employee's external period for a date
    question: Did I already post a deviation period for an employee on a given date?
  phrasing_ops: 5
  slug: visma-externalperiods-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The FeaturesSet API from Visma — 1 operation(s) for featuresset.
  name: Visma Features Set API
  phrasing_intents:
  - id: FeaturesSet_Get
    intent: List features configured for the company
    question: Which features are enabled on my company's ERP?
  phrasing_ops: 1
  slug: visma-featuresset-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The FinancialPeriod API from Visma — 2 operation(s) for financialperiod.
  name: Visma Financial Period API
  phrasing_intents:
  - id: FinancialPeriod_GetAll
    intent: List financial periods
    question: Which financial periods are open for posting?
  - id: FinancialPeriod_GetByfinancialPeriodId
    intent: Get a financial period
    question: What are the details of one financial period?
  phrasing_ops: 2
  slug: visma-financialperiod-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The FirstTimeStartup API from Visma — 1 operation(s) for firsttimestartup.
  name: Visma First Time Startup API
  phrasing_intents:
  - id: FirstTimeStartup_Get
    intent: Check the first-time startup status
    question: Has the first-time startup setup finished?
  phrasing_ops: 1
  slug: visma-firsttimestartup-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The FixedAsset API from Visma — 2 operation(s) for fixedasset.
  name: Visma Fixed Asset API
  phrasing_intents:
  - id: FixedAsset_GetByFixedAssetID
    intent: Get one fixed asset
    question: How do I look up a single fixed asset by its ID?
  - id: FixedAsset_GetAll
    intent: List fixed assets
    question: Which fixed assets have been disposed of?
  phrasing_ops: 2
  slug: visma-fixedasset-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The FixedAssetClass API from Visma — 2 operation(s) for fixedassetclass.
  name: Visma Fixed Asset Class API
  phrasing_intents:
  - id: FixedAssetClass_GetByClassID
    intent: Get one fixed asset class
    question: What are the details of a single fixed asset class?
  - id: FixedAssetClass_GetAll
    intent: List fixed asset classes
    question: Which fixed asset classes exist in the ERP?
  phrasing_ops: 2
  slug: visma-fixedassetclass-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The FixedAssetPropertyTaxGroup API from Visma — 2 operation(s) for fixedassetpropertytaxgroup.
  name: Visma Fixed Asset Property Tax Group API
  phrasing_intents:
  - id: FixedAssetPropertyTaxGroup_GetByPropertyTaxID
    intent: Get one fixed asset property tax group
    question: Which fixed asset property tax group covers a given property tax?
  - id: FixedAssetPropertyTaxGroup_GetAll
    intent: List fixed asset property tax groups
    question: What fixed asset property tax groups are defined in the system?
  phrasing_ops: 2
  slug: visma-fixedassetpropertytaxgroup-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The FixedAssetTransaction API from Visma — 2 operation(s) for fixedassettransaction.
  name: Visma Fixed Asset Transaction API
  phrasing_intents:
  - id: FixedAssetTransaction_GetByRefNo
    intent: Get transactions for one fixed asset
    question: Can I pull the transaction history for a single fixed asset by its reference number?
  - id: FixedAssetTransaction_GetAll
    intent: List fixed asset transactions
    question: Which depreciation and purchase transactions have been posted for a fixed asset?
  phrasing_ops: 2
  slug: visma-fixedassettransaction-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Foreign payment codes used for international transactions with suppliers outside the company''s home country. <br><br> ___ Available in any of the following variants: * Pro * Standard * Bookkeeping * S'
  name: Visma Foreign Payment Codes API
  phrasing_intents:
  - id: getForeignpaymentcodes
    intent: List foreign payment codes
    question: Which foreign payment codes can I use for bank payments in my country?
  - id: getForeignpaymentcodesByForeignpaymentcodeId
    intent: Get a foreign payment code
    question: What does a specific foreign payment code mean?
  phrasing_ops: 2
  slug: visma-foreignpaymentcodes-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The GeneralLedgerBalanceV2 API from Visma — 1 operation(s) for generalledgerbalancev2.
  name: Visma General Ledger Balance V2 API
  phrasing_intents:
  - id: GeneralLedgerBalanceV2_GetGeneralLedgerBalances
    intent: Get general ledger balances
    question: What is the balance of a general ledger account for a period?
  phrasing_ops: 1
  slug: visma-generalledgerbalancev2-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The GeneralLedgerTransactions API from Visma — 1 operation(s) for generalledgertransactions.
  name: Visma General Ledger Transactions API
  phrasing_intents:
  - id: GeneralLedgerTransactions_GetAll
    intent: List general ledger transactions
    question: How do I pull the general ledger transactions for a ledger?
  phrasing_ops: 1
  slug: visma-generalledgertransactions-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing holiday shortcuts for employees. Holiday shortcuts allow tracking of employee holiday/vacation periods.
  name: Visma Holiday API
  phrasing_intents:
  - id: postV1ShortcutsHoliday
    intent: Create a holiday shortcut (v1)
    question: How do I register a holiday for an employee using the v1 API?
  - id: getV1ShortcutsHolidayByHolidayId
    intent: Get a holiday shortcut (v1)
    question: How do I look up one holiday shortcut by id in the v1 API?
  - id: getV1ShortcutsHolidayByStartDateByEndDate
    intent: List holiday shortcuts between dates (v1)
    question: Which v1 holiday shortcuts were registered between two dates?
  - id: putV1ShortcutsHolidayById
    intent: Update a holiday shortcut (v1)
    question: Can I edit a holiday shortcut that hasn't been imported yet?
  - id: postV2ShortcutsHoliday
    intent: Create a holiday shortcut for an employee
    question: How do I register a holiday for an employee using the short-cut method?
  - id: getV2ShortcutsHolidayByShortcutId
    intent: Get a v2 holiday shortcut by id
    question: Can I look up one v2 holiday shortcut by its id?
  - id: putV2ShortcutsHolidayByShortcutId
    intent: Update a holiday shortcut
    question: Can I change an existing holiday shortcut?
  - id: deleteV2ShortcutsHolidayByShortcutId
    intent: Delete a holiday shortcut (v2)
    question: Can I delete a holiday shortcut that hasn't been imported yet?
  phrasing_ops: 9
  slug: visma-holiday-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing hours worked shortcuts for employees. Hours worked shortcuts allow tracking of employee worked time.
  name: Visma Hours Worked API
  phrasing_intents:
  - id: postV1ShortcutsHoursworked
    intent: Create a V1 hours worked shortcut
    question: How do I register a fixed number of hours worked for an employee in the V1 hours worked shortcut?
  - id: getV1ShortcutsHoursworkedByHoursWorkedId
    intent: Get a V1 hours worked shortcut
    question: What registration method and hours were set on a V1 hours worked shortcut?
  - id: getV1ShortcutsHoursworkedByStartDateByEndDate
    intent: List V1 hours worked shortcuts in a date range
    question: Which V1 hours worked shortcuts were registered between two dates?
  - id: putV1ShortcutsHoursworkedById
    intent: Update a V1 hours worked shortcut
    question: Can I change the hours on a V1 shortcut that hasn't been imported yet?
  - id: postV2ShortcutsHoursworked
    intent: Create an hours worked shortcut
    question: How do I register a set number of hours worked for an employee?
  - id: getV2ShortcutsHoursworkedByShortcutId
    intent: Get an hours worked shortcut
    question: What registration method and hours were set on an hours worked shortcut?
  - id: putV2ShortcutsHoursworkedByShortcutId
    intent: Update an hours worked shortcut
    question: Can I change an existing hours worked shortcut before it is imported?
  - id: deleteV2ShortcutsHoursworkedByShortcutId
    intent: Delete an hours worked shortcut
    question: Can I delete an hours worked shortcut that hasn't been imported yet?
  phrasing_ops: 9
  slug: visma-hoursworked-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Inventory API from Visma — 16 operation(s) for inventory.
  name: Visma Inventory API
  phrasing_intents:
  - id: Inventory_GetItemClasses
    intent: List item classes
    question: What item classes are defined for inventory items?
  - id: Inventory_GetSpecificItemClassByitemClassNumber
    intent: Get one item class
    question: What settings does a particular item class have?
  - id: Inventory_GetItemPostClasses
    intent: List item posting classes
    question: Which posting classes exist for inventory items?
  - id: Inventory_GetByinventoryId
    intent: Get an inventory item by internal ID
    question: How do I look up an inventory item when I only have its internal ID?
  - id: Inventory_GetByinventoryNumber
    intent: Get an inventory item by its number
    question: What are the details of the stock item with a given inventory number in Visma.net ERP?
  - id: Inventory_PutByinventoryNumber
    intent: Update an inventory item by number
    question: How do I change the price or description of an item I already have?
  - id: Inventory_GetAll
    intent: List inventory items
    question: How do I list all inventory items in the system?
  - id: Inventory_Post
    intent: Create an inventory item
    question: How do I add a new stock item to inventory?
  phrasing_ops: 19
  slug: visma-inventory-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The InventoryAdjustment API from Visma — 3 operation(s) for inventoryadjustment.
  name: Visma Inventory Adjustment API
  phrasing_intents:
  - id: InventoryAdjustment_GetByinventoryAdjustmentNumber
    intent: Get an inventory adjustment
    question: How do I look up one inventory adjustment by its number?
  - id: InventoryAdjustment_PutByinventoryAdjustmentNumber
    intent: Update an inventory adjustment
    question: Can I change the lines or cost on an existing stock adjustment?
  - id: InventoryAdjustment_GetAll
    intent: List inventory adjustments
    question: Can I get inventory adjustments created on a certain date?
  - id: InventoryAdjustment_Post
    intent: Create an inventory adjustment
    question: How do I record a stock adjustment for a branch?
  - id: InventoryAdjustment_ReleaseDocumentByadjRefNumber
    intent: Release an inventory adjustment
    question: How do I release a stock adjustment so it posts to inventory?
  phrasing_ops: 5
  slug: visma-inventoryadjustment-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The InventoryIssue API from Visma — 3 operation(s) for inventoryissue.
  name: Visma Inventory Issue API
  phrasing_intents:
  - id: InventoryIssue_GetByinventoryIssueNumber
    intent: Get an inventory issue document
    question: Can I look up one inventory issue by its number?
  - id: InventoryIssue_PutByinventoryIssueNumber
    intent: Update an inventory issue
    question: Can I change the lines on an inventory issue I already created?
  - id: InventoryIssue_GetAll
    intent: List inventory issues
    question: Which inventory issues exist in the system?
  - id: InventoryIssue_Post
    intent: Create an inventory issue
    question: How do I record an inventory issue for a batch of items?
  - id: InventoryIssue_ReleaseDocumentByinvoiceNumber
    intent: Release an inventory issue
    question: Can I release an inventory issue so it posts to inventory?
  phrasing_ops: 5
  slug: visma-inventoryissue-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The InventorySummary API from Visma — 1 operation(s) for inventorysummary.
  name: Visma Inventory Summary API
  phrasing_intents:
  - id: InventorySummary_GetAllInventorySummaryByinventoryNumber
    intent: Get inventory summary for an item
    question: How many units of a product are in stock at a warehouse?
  phrasing_ops: 1
  slug: visma-inventorysummary-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The InventoryTransfer API from Visma — 3 operation(s) for inventorytransfer.
  name: Visma Inventory Transfer API
  phrasing_intents:
  - id: InventoryTransfer_GetByinventoryTransferNumber
    intent: Get an inventory transfer
    question: Can I look up one inventory transfer by its number?
  - id: InventoryTransfer_PutByinventoryTransferNumber
    intent: Update an inventory transfer
    question: Can I change the lines on an inventory transfer?
  - id: InventoryTransfer_GetAll
    intent: List inventory transfers
    question: Which inventory transfers moved stock between two warehouses?
  - id: InventoryTransfer_Post
    intent: Create an inventory transfer
    question: How do I move stock from one warehouse to another?
  - id: InventoryTransfer_ReleaseDocumentBytransferNumber
    intent: Release an inventory transfer
    question: How do I release a transfer so stock is moved?
  phrasing_ops: 5
  slug: visma-inventorytransfer-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The JournalTransactionV2 API from Visma — 5 operation(s) for journaltransactionv2.
  name: Visma Journal Transaction V2 API
  phrasing_intents:
  - id: JournalTransactionV2_GetSpecificJournalTransactionsByjournalTransactionNumber
    intent: Get a journal transaction by number
    question: Can I look up one journal transaction by its number?
  - id: JournalTransactionV2_PutByjournalTransactionNumber
    intent: Update a journal transaction
    question: Can I change the date or lines on an existing journal transaction?
  - id: JournalTransactionV2_GetAllJournalTransactions
    intent: List journal transactions
    question: Which journal transactions were posted in a given period?
  - id: JournalTransactionV2_Post
    intent: Create a journal transaction
    question: How do I post a new journal entry for a customer?
  - id: JournalTransactionV2_ReleaseJournalTransactionByjournalTransactionNumber
    intent: Release a journal transaction
    question: How do I release a journal transaction so it posts?
  - id: JournalTransactionV2_AddHeaderAttachmentBymodulejournalTransactionNumber
    intent: Attach a file to a journal transaction
    question: Can I attach a supporting document to a journal transaction?
  - id: JournalTransactionV2_AddLineAttachmentBymodulejournalTransactionNumberlineNumber
    intent: Attach a file to a journal transaction line
    question: Can I attach a file to one line of a journal transaction?
  phrasing_ops: 7
  slug: visma-journaltransactionv2-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The KitAssembly API from Visma — 3 operation(s) for kitassembly.
  name: Visma Kit Assembly API
  phrasing_intents:
  - id: KitAssembly_GetKitAssemblies
    intent: List kit assemblies
    question: Which kit assemblies have been released or balanced?
  - id: KitAssembly_Post
    intent: Create a kit assembly
    question: How do I assemble a kit in Visma?
  - id: KitAssembly_GetKitAssemblyBytyperefNo
    intent: Get a kit assembly
    question: What components and quantities are in a specific kit assembly?
  - id: KitAssembly_PutBytyperefNo
    intent: Update a kit assembly
    question: Can I change the quantity or warehouse on an existing kit assembly?
  - id: KitAssembly_DeleteBytyperefNo
    intent: Delete a kit assembly
    question: Can I delete a kit assembly I no longer need?
  - id: KitAssembly_ReleaseKitAssemblyBytyperefNo
    intent: Release a kit assembly
    question: How do I release a kit assembly so it can be posted?
  phrasing_ops: 6
  slug: visma-kitassembly-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The KitSpecifications API from Visma — 3 operation(s) for kitspecifications.
  name: Visma Kit Specifications API
  phrasing_intents:
  - id: KitSpecifications_GetAll
    intent: List kit specifications
    question: Which kit specifications exist in the ERP?
  - id: KitSpecifications_Post
    intent: Create a kit specification
    question: How do I create a new kit specification?
  - id: KitSpecifications_GetBykitInventoryIDrevisionID
    intent: Get a kit specification revision
    question: What components make up a specific kit spec revision?
  - id: KitSpecifications_PutBykitInventoryIDrevisionID
    intent: Update a kit specification revision
    question: How do I change the components of an existing kit spec revision?
  - id: KitSpecifications_GetBykitInventoryID
    intent: List all revisions of a kit specification
    question: What revisions exist for a kit specification?
  phrasing_ops: 5
  slug: visma-kitspecifications-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The LandedCostCode API from Visma — 2 operation(s) for landedcostcode.
  name: Visma Landed Cost Code API
  phrasing_intents:
  - id: LandedCostCode_GetAllLandedCostsBycode
    intent: Get one landed cost code
    question: What does a specific landed cost code cover?
  - id: LandedCostCode_GetAllLandedCosts
    intent: List landed cost codes
    question: Which landed cost codes are set up in the system?
  phrasing_ops: 2
  slug: visma-landedcostcode-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Ledger API from Visma — 1 operation(s) for ledger.
  name: Visma Ledger API
  phrasing_intents:
  - id: Ledger_GetAllLedgers
    intent: List ledgers
    question: Which ledgers exist in my ERP?
  phrasing_ops: 1
  slug: visma-ledger-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Location API from Visma — 3 operation(s) for location.
  name: Visma Location API
  phrasing_intents:
  - id: Location_GetLocationBybAccountIdlocationId
    intent: Get one location of a BAccount
    question: How do I look up a single location for a BAccount?
  - id: Location_UpdateBybAccountIdlocationId
    intent: Update a location of a BAccount
    question: How do I change the address or VAT zone of a location?
  - id: Location_GetLocationsForBaccountBybAccountId
    intent: List a BAccount's locations
    question: Which locations belong to a given BAccount?
  - id: Location_GetLocations
    intent: List all locations across BAccounts
    question: What locations exist across all BAccounts?
  - id: Location_Create
    intent: Create a location
    question: How do I add a new location to a BAccount?
  phrasing_ops: 5
  slug: visma-location-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The LotSerialClass API from Visma — 2 operation(s) for lotserialclass.
  name: Visma Lot Serial Class API
  phrasing_intents:
  - id: LotSerialClass_GetByid
    intent: Get a lot or serial class
    question: How do I look up one lot or serial class by ID?
  - id: LotSerialClass_GetAllLotSerialClass
    intent: List lot and serial classes
    question: Which lot and serial classes track expiration dates?
  phrasing_ops: 2
  slug: visma-lotserialclass-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Comments or observations that can be attached to various documents and entities in the system. Overview of Notes Functionality: [Notes](https://support.spiris.se/bokforing-fakturering-plus/en-se/conte'
  name: Visma Notes API
  phrasing_intents:
  - id: getNotes
    intent: List all notes
    question: Which notes exist in my accounting system?
  - id: postNotes
    intent: Create a note
    question: How do I add a note to an invoice or voucher?
  - id: getNotesByNoteId
    intent: Get a note
    question: How do I read one note by its ID?
  - id: putNotesByNoteId
    intent: Replace a note
    question: How do I overwrite an existing note's text?
  phrasing_ops: 4
  slug: visma-notes-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The NumberSequence API from Visma — 2 operation(s) for numbersequence.
  name: Visma Number Sequence API
  phrasing_intents:
  - id: NumberSequence_GetBynumberingId
    intent: Get a number sequence
    question: How do I look up one number sequence by its id?
  - id: NumberSequence_GetAll
    intent: List number sequences
    question: Which number sequences exist in my ERP?
  phrasing_ops: 2
  slug: visma-numbersequence-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'A confirmed request for products or services to be delivered. Overview of Orders Functionality: [Orders](https://support.spiris.se/bokforing-fakturering-plus/en-se/content/online-help/sales-order.htm)'
  name: Visma Orders API
  phrasing_intents:
  - id: getOrders
    intent: List sales orders
    question: Which sales orders have been created in eAccounting?
  - id: postOrders
    intent: Create a sales order
    question: How do I create a new sales order for a customer?
  - id: getOrdersById
    intent: Get one sales order
    question: What are the details of a specific order?
  - id: putOrdersById
    intent: Replace a sales order
    question: How do I replace the whole record of an existing order?
  - id: deleteOrdersById
    intent: Delete a sales order
    question: Can I delete an order that hasn't been shipped or invoiced?
  - id: postOrdersByIdConverteddrafttoorder
    intent: Convert an order draft to an order
    question: How do I turn an order draft into a real order?
  - id: postOrdersByIdCompleted
    intent: Mark an order as completed
    question: How do I mark an ongoing order as completed?
  - id: postOrdersByIdVoided
    intent: Void a shipped order
    question: How do I void a shipped order and put it back into ongoing status?
  phrasing_ops: 13
  slug: visma-orders-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Organization API from Visma — 3 operation(s) for organization.
  name: Visma Organization API
  phrasing_intents:
  - id: Organization_GetByOrganizationCdByorganizationNumber
    intent: Get an organization by number
    question: How do I look up one organization's details by its number?
  - id: Organization_GetAll
    intent: List organizations
    question: Which organizations exist in my ERP?
  - id: Organization_PutBankSettingsForOrganizationByorganizationNumber
    intent: Update an organization's bank settings
    question: How do I change the bank account details for an organization?
  phrasing_ops: 3
  slug: visma-organization-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing other absence shortcuts for employees. Other absence shortcuts allow tracking of employee other (non-specific) absence/leave periods with configurable registration methods (tim
  name: Visma Other Absence API
  phrasing_intents:
  - id: postV1ShortcutsOtherabsence
    intent: Create an other absence shortcut (v1)
    question: How do I register a non-holiday absence for an employee through the v1 API?
  - id: getV1ShortcutsOtherabsenceByOtherAbsenceId
    intent: Get an other absence shortcut (v1)
    question: What are the details of one other absence shortcut?
  - id: getV1ShortcutsOtherabsenceByStartDateByEndDate
    intent: List other absence shortcuts in a date range (v1)
    question: Which other absence shortcuts were recorded between two dates?
  - id: putV1ShortcutsOtherabsenceById
    intent: Update an other absence shortcut (v1)
    question: How do I change an existing other absence shortcut?
  - id: postV2ShortcutsOtherabsence
    intent: Create an other absence shortcut
    question: How do I record a non-holiday absence for an employee using the other absence shortcut?
  - id: getV2ShortcutsOtherabsenceByShortcutId
    intent: Retrieve a v2 other absence shortcut
    question: What does a single v2 other absence shortcut contain when I look it up by its id?
  - id: putV2ShortcutsOtherabsenceByShortcutId
    intent: Update another absence shortcut
    question: Can I change the duration of an other absence shortcut I haven't submitted yet?
  - id: deleteV2ShortcutsOtherabsenceByShortcutId
    intent: Delete an other absence shortcut
    question: Can I delete an other absence shortcut I created but haven't submitted?
  phrasing_ops: 9
  slug: visma-otherabsence-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing other addition and deduction shortcuts for employees. Other addition and deduction shortcuts allow tracking of employee additions and/or deductions based on supplied pay code n
  name: Visma Other Addition Deduction API
  phrasing_intents:
  - id: postV1ShortcutsOtheradditiondeduction
    intent: Create an other addition deduction shortcut (v1)
    question: How do I add a one-time deduction to an employee's pay in the v1 payroll API?
  - id: getV1ShortcutsOtheradditiondeductionByOtheradditiondeductionId
    intent: Get an other addition deduction shortcut (v1)
    question: What rows and date does a v1 other addition deduction shortcut contain?
  - id: getV1ShortcutsOtheradditiondeductionByStartDateByEndDate
    intent: List other addition deduction shortcuts (v1)
    question: Which other additions and deductions were registered in the v1 payroll API between two dates?
  - id: putV1ShortcutsOtherAdditionDeductionById
    intent: Update an other addition deduction shortcut (v1)
    question: Can I change the rows on a v1 other addition deduction shortcut before it's imported?
  - id: postV2ShortcutsOtheradditiondeduction
    intent: Create an addition or deduction shortcut
    question: How do I add a lump sum addition or deduction to an employee's payroll?
  - id: getV2ShortcutsOtheradditiondeductionByShortcutId
    intent: Get an other addition deduction shortcut (v2)
    question: What rows and date does a v2 other addition deduction shortcut contain?
  - id: putV2ShortcutsOtheradditiondeductionByShortcutId
    intent: Replace a v2 addition/deduction shortcut
    question: Can I edit a v2 addition and deduction shortcut that the payroll admin hasn't imported yet?
  - id: deleteV2ShortcutsOtheradditiondeductionByShortcutId
    intent: Delete an other addition deduction shortcut (v2)
    question: Can I delete an other addition deduction shortcut in the v2 payroll API?
  phrasing_ops: 9
  slug: visma-otheradditiondeduction-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing overtime shortcuts for employees. Overtime shortcuts allow tracking of employee overtime periods with configurable registration methods (time or hours).
  name: Visma Overtime API
  phrasing_intents:
  - id: postV1ShortcutsOvertime
    intent: Create an overtime shortcut (v1)
    question: How do I register overtime hours for an employee with a payroll shortcut?
  - id: getV1ShortcutsOvertimeByOvertimeId
    intent: Get an overtime shortcut (v1)
    question: What hours and comment does a specific overtime shortcut have?
  - id: getV1ShortcutsOvertimeByStartDateByEndDate
    intent: List overtime shortcuts in a date range (v1)
    question: Which overtime shortcuts were registered between two dates?
  - id: putV1ShortcutsOvertimeById
    intent: Update an overtime shortcut (v1)
    question: Can I change an overtime shortcut after creating it?
  - id: postV2ShortcutsOvertime
    intent: Create a v2 overtime shortcut for an employee
    question: How do I record v2 overtime for an employee as hours rather than a start and end time?
  - id: getV2ShortcutsOvertimeByShortcutId
    intent: Get a v2 overtime shortcut by id
    question: How do I fetch a single v2 overtime shortcut using its id?
  - id: putV2ShortcutsOvertimeByShortcutId
    intent: Update an overtime shortcut
    question: Can I correct an overtime shortcut that hasn't been imported by payroll yet?
  - id: deleteV2ShortcutsOvertimeByShortcutId
    intent: Delete an overtime shortcut
    question: Can I delete an overtime shortcut once someone has imported it into payroll?
  phrasing_ops: 9
  slug: visma-overtime-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The PackagingType API from Visma — 2 operation(s) for packagingtype.
  name: Visma Packaging Type API
  phrasing_intents:
  - id: PackagingType_GetByboxId
    intent: Get a packaging type by box ID
    question: How do I look up a packaging type by its box ID?
  - id: PackagingType_GetAllPackagingTypes
    intent: List packaging types
    question: What packaging types are available for sales orders?
  phrasing_ops: 2
  slug: visma-packagingtype-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing parental leave shortcuts for employees. Parental leave shortcuts allow tracking of employee leaves related to parental responsibilities.
  name: Visma Parental Leave API
  phrasing_intents:
  - id: postV1ShortcutsParentalLeave
    intent: Create a parental leave shortcut (v1)
    question: How do I register parental leave for an employee using the v1 API?
  - id: getV1ShortcutsParentalLeaveByParentalLeaveId
    intent: Get a parental leave shortcut (v1)
    question: Can I look up one parental leave shortcut by its ID in v1?
  - id: getV1ShortcutsParentalLeaveByStartDateByEndDate
    intent: List v1 parental leave shortcuts in a date range
    question: Which v1 parental leave shortcuts were registered between two dates?
  - id: putV1ShortcutsParentalLeaveById
    intent: Update a parental leave shortcut (v1)
    question: Can I edit a v1 parental leave shortcut that hasn't been imported yet?
  - id: postV2ShortcutsParentalleave
    intent: Create a parental leave shortcut (v2)
    question: How do I create a parental leave shortcut in the v2 API?
  - id: getV2ShortcutsParentalleaveByShortcutId
    intent: Get a parental leave shortcut (v2)
    question: Can I fetch one parental leave shortcut by ID in v2?
  - id: putV2ShortcutsParentalleaveByShortcutId
    intent: Update a parental leave shortcut
    question: Can I change the end date of a parental leave shortcut that hasn't been imported yet?
  - id: deleteV2ShortcutsParentalleaveByShortcutId
    intent: Delete a parental leave shortcut
    question: Can I delete a parental leave shortcut before the payroll administrator imports it?
  phrasing_ops: 9
  slug: visma-parentalleave-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Links or references related to a partner, such as external resources or connected documents. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Bookkeeping * Solo'
  name: Visma Partner Resource Links API
  phrasing_intents:
  - id: getPartnerresourcelinks
    intent: List a partner's resource links
    question: What resources has my partner linked to their eAccounting?
  - id: postPartnerresourcelinks
    intent: Add a partner resource link
    question: How do I link a customer in my accounting system to a third-party solution page?
  - id: getPartnerresourcelinksByPartnerResourceLinkId
    intent: Get a partner resource link
    question: What resource type and URL does a specific partner link point to?
  - id: putPartnerresourcelinksByPartnerResourceLinkId
    intent: Replace a partner resource link
    question: How do I change the URL of an existing partner resource link?
  - id: deletePartnerresourcelinksByPartnerResourceLinkId
    intent: Delete a partner resource link
    question: How do I unlink a resource a partner added?
  phrasing_ops: 5
  slug: visma-partnerresourcelinks-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Managing paycodes in your company's payroll system. You can retrieve all paycodes, paycode by specified id and specific travel and expense paycodes, other additional deduction paycodes.
  name: Visma Paycodes API
  phrasing_intents:
  - id: getV1Paycodes
    intent: List all paycodes (v1)
    question: Which paycodes are defined in the v1 payroll API?
  - id: getV1PaycodesByPaycodeId
    intent: Get a paycode by id (v1)
    question: How do I look up one paycode by its id in v1?
  - id: getV1PaycodesTravelandexpense
    intent: List travel and expense paycodes (v1)
    question: Which paycodes can I use for travel and expense in v1?
  - id: getV1PaycodesOtheradditiondeduction
    intent: List other addition/deduction paycodes (v1)
    question: What paycodes are for other additions and deductions in v1?
  - id: getV2Paycodes
    intent: List all paycodes (v2)
    question: Which paycodes exist in the v2 payroll API?
  - id: getV2PaycodesByPaycodeId
    intent: Get a paycode by id (v2)
    question: How do I look up one paycode by its id in v2?
  - id: getV2PaycodesTravelandexpense
    intent: List travel and expense paycodes (v2)
    question: Which paycodes can I use for travel and expense in v2?
  - id: getV2PaycodesOtheradditiondeduction
    intent: List other addition/deduction paycodes (v2)
    question: What paycodes are for other additions and deductions in v2?
  phrasing_ops: 8
  slug: visma-paycodes-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Payment API from Visma — 4 operation(s) for payment.
  name: Visma Payment API
  phrasing_intents:
  - id: Payment_GetBypaymentNumber
    intent: Get a payment by number
    question: How do I look up a payment by its payment number?
  - id: Payment_PutBypaymentNumber
    intent: Update a payment
    question: Can I change the reference number on an existing payment?
  - id: Payment_GetAllPayments
    intent: List payments
    question: Which payments have been made to a particular customer?
  - id: Payment_CreatePayment
    intent: Create a payment
    question: How do I record a payment from a customer?
  - id: Payment_ReleasePaymentBypaymentNumber
    intent: Release a payment
    question: How do I release a payment that is on hold?
  - id: Payment_VoidPaymentBypaymentNumber
    intent: Void a payment
    question: How do I cancel a payment that was recorded by mistake?
  phrasing_ops: 6
  slug: visma-payment-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'A record of a payment transaction used to register customer or supplier invoice payments. <br><br> ___ Available in any of the following variants: * Pro * Standard * Bookkeeping * Solo'
  name: Visma Payment Voucher API
  phrasing_intents:
  - id: postPaymentvoucher
    intent: Record a payment against invoices
    question: How do I record a payment against customer or supplier invoices?
  phrasing_ops: 1
  slug: visma-paymentvoucher-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing employee payslips. Use this to retrieve a single payslip or list payslips for a specific employee or wage run in your company's payroll system.
  name: Visma Payslips API
  phrasing_intents:
  - id: getV1PayslipsWagerunByWagerunId
    intent: Get payslips for a wage run (v1)
    question: How do I get the payslips generated in a wage run?
  - id: getV1PayslipsByPayslipId
    intent: Get one payslip by id (v1)
    question: Can I fetch a single payslip by its id with the v1 endpoint?
  - id: getV2PayslipsWagerunByWagerunId
    intent: Get payslips for a wage run (v2)
    question: How do I get all payslips for a wage run in the v2 API?
  - id: getV2PayslipsByPayslipId
    intent: Get one payslip by id (v2)
    question: Can I fetch a single payslip by id with the v2 API?
  - id: getV2PayslipsByEmployeeIdWithdetails
    intent: Get an employee's payslips with details
    question: How do I get every payslip for one employee with net, gross and tax?
  phrasing_ops: 5
  slug: visma-payslips-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Project API from Visma — 7 operation(s) for project.
  name: Visma Project API
  phrasing_intents:
  - id: Project_GetByprojectID
    intent: Get a project by project ID
    question: How do I look up a project using its project ID?
  - id: Project_GetByinternalID
    intent: Get a project by internal ID
    question: Can I fetch a project using its internal ID?
  - id: Project_GetAll
    intent: List projects
    question: Which projects are on hold?
  - id: Project_Post
    intent: Create a project
    question: How do I create a new project?
  - id: Project_GetTasks
    intent: List tasks for a project
    question: What tasks are on a project?
  - id: Project_ChangeProjectIDActionByinternalId
    intent: Change a project's project ID
    question: Can I change the project ID of a project?
  - id: Project_PutByprojectId
    intent: Update a project by project ID
    question: How do I update a project's description or status?
  - id: Project_PutByinternalId
    intent: Update a project by internal ID
    question: Can I update a project using its internal ID?
  phrasing_ops: 8
  slug: visma-project-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The ProjectAccountGroup API from Visma — 2 operation(s) for projectaccountgroup.
  name: Visma Project Account Group API
  phrasing_intents:
  - id: ProjectAccountGroup_GetAll
    intent: List project account groups
    question: Which project account groups exist in Visma.net?
  - id: ProjectAccountGroup_GetByaccountGroupId
    intent: Get a project account group
    question: What are the details of one project account group?
  phrasing_ops: 2
  slug: visma-projectaccountgroup-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The ProjectBasic API from Visma — 1 operation(s) for projectbasic.
  name: Visma Project Basic API
  phrasing_intents:
  - id: ProjectBasic_GetAll
    intent: List projects
    question: Which projects are set up in ProjectBasic?
  phrasing_ops: 1
  slug: visma-projectbasic-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The ProjectBudget API from Visma — 2 operation(s) for projectbudget.
  name: Visma Project Budget API
  phrasing_intents:
  - id: ProjectBudget_GetAll
    intent: List project budgets
    question: What project budgets have been changed since a certain date?
  - id: ProjectBudget_Post
    intent: Create a project budget
    question: How do I set up a budget for a project task?
  - id: ProjectBudget_PutByprojectprojectTaskaccountGroup
    intent: Update a project budget
    question: How do I revise the budget amount for a project task?
  phrasing_ops: 3
  slug: visma-projectbudget-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Projects that track work and expenses for specific customers or initiatives. Overview of Project Functionality: [Projects](https://support.spiris.se/bokforing-fakturering/en-se/content/online-help/acc'
  name: Visma Projects API
  phrasing_intents:
  - id: getProjects
    intent: List accounting projects
    question: Can I get all chart of accounts projects?
  - id: postProjects
    intent: Create a project
    question: How do I create a new project with a start date and customer?
  - id: getProjectsById
    intent: Get a project
    question: What are the details of one project?
  - id: putProjectsById
    intent: Replace a project
    question: How do I update an existing project's details?
  phrasing_ops: 4
  slug: visma-projects-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The ProjectTask API from Visma — 2 operation(s) for projecttask.
  name: Visma Project Task API
  phrasing_intents:
  - id: ProjectTask_GetTaskByinternalId
    intent: Get a project task by internal ID
    question: How do I look up one project task by its internal ID?
  - id: ProjectTask_PutByinternalId
    intent: Update a project task
    question: How do I change the planned end date of a project task?
  - id: ProjectTask_PostByinternalId
    intent: Create a project task
    question: How do I create a new task on a project?
  - id: ProjectTask_GetAllTasks
    intent: List a project's tasks
    question: What tasks are on a particular project?
  phrasing_ops: 4
  slug: visma-projecttask-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The ProjectTransaction API from Visma — 2 operation(s) for projecttransaction.
  name: Visma Project Transaction API
  phrasing_intents:
  - id: ProjectTransaction_GetByrefNbr
    intent: Get a project transaction
    question: How do I look up one project transaction by its reference number?
  - id: ProjectTransaction_PutByrefNbr
    intent: Update a project transaction
    question: How do I change the lines on an existing project transaction?
  - id: ProjectTransaction_GetAll
    intent: List project transactions
    question: Which project transactions were posted in a given period?
  - id: ProjectTransaction_Post
    intent: Create a project transaction
    question: How do I record a new project transaction with its lines?
  phrasing_ops: 4
  slug: visma-projecttransaction-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The PurchaseOrderBasic API from Visma — 2 operation(s) for purchaseorderbasic.
  name: Visma Purchase Order Basic API
  phrasing_intents:
  - id: PurchaseOrderBasic_GetPurchaseOrderBasicBypurchaseOrderNumber
    intent: Get a purchase order
    question: How do I look up one purchase order by its number?
  - id: PurchaseOrderBasic_PutBypurchaseOrderNumber
    intent: Update a purchase order
    question: How do I change the lines or dates on a purchase order?
  - id: PurchaseOrderBasic_GetAllOrderBasic
    intent: List purchase orders
    question: Which purchase orders were created on a certain date?
  - id: PurchaseOrderBasic_Post
    intent: Create a purchase order
    question: How do I create a new purchase order?
  phrasing_ops: 4
  slug: visma-purchaseorderbasic-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The PurchaseReceipt API from Visma — 7 operation(s) for purchasereceipt.
  name: Visma Purchase Receipt API
  phrasing_intents:
  - id: PurchaseReceipt_GetPurchaseReceiptBasicByreceiptNumber
    intent: Get a purchase receipt by number
    question: How do I look up a purchase receipt by its receipt number?
  - id: PurchaseReceipt_PutByreceiptNumber
    intent: Update a purchase receipt
    question: How do I change the lines on a purchase receipt?
  - id: PurchaseReceipt_GetAllReceiptBasic
    intent: List purchase receipts
    question: Which purchase receipts have I received this month?
  - id: PurchaseReceipt_Post
    intent: Create a purchase receipt
    question: How do I record a new purchase receipt from a supplier?
  - id: PurchaseReceipt_PrintPurchaseReceiptByreceiptNumber
    intent: Print a purchase receipt
    question: How do I get a printable version of a purchase receipt?
  - id: PurchaseReceipt_ReleaseReceiptByreceiptNumber
    intent: Release a purchase receipt
    question: How do I release a purchase receipt so it posts to inventory?
  - id: PurchaseReceipt_CancelReceiptByreceiptNumber
    intent: Cancel a purchase receipt
    question: How do I cancel a purchase receipt I received by mistake?
  - id: PurchaseReceipt_AddPurchaseOrdersByreceiptNumber
    intent: Add purchase orders to a receipt
    question: How do I link existing purchase orders to a purchase receipt?
  phrasing_ops: 9
  slug: visma-purchasereceipt-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The PurchaseReceiptBasic API from Visma — 3 operation(s) for purchasereceiptbasic.
  name: Visma Purchase Receipt Basic API
  phrasing_intents:
  - id: PurchaseReceiptBasic_GetPurchaseReceiptBasicByreceiptNumber
    intent: Get a purchase receipt by number
    question: How do I look up a purchase receipt by its receipt number?
  - id: PurchaseReceiptBasic_PutByreceiptNumber
    intent: Update a purchase receipt
    question: How do I change the lines or supplier on a purchase receipt?
  - id: PurchaseReceiptBasic_GetAllReceiptBasic
    intent: List purchase receipts
    question: Which purchase receipts were received in a certain financial period?
  - id: PurchaseReceiptBasic_Post
    intent: Create a purchase receipt
    question: How do I create a purchase receipt for a supplier?
  - id: PurchaseReceiptBasic_ReleaseInvoiceByreceiptNumber
    intent: Release a purchase receipt
    question: How do I release a purchase receipt so it can be posted?
  phrasing_ops: 5
  slug: visma-purchasereceiptbasic-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The PurchaseReceiptV2 API from Visma — 2 operation(s) for purchasereceiptv2.
  name: Visma Purchase Receipt V2 API
  phrasing_intents:
  - id: PurchaseReceiptV2_GetPurchaseReceiptByreceiptNumber
    intent: Get one purchase receipt
    question: Can I look up a single purchase receipt by its number?
  - id: PurchaseReceiptV2_GetAllReceipts
    intent: List purchase receipts
    question: Which purchase receipts have been received for a supplier?
  phrasing_ops: 2
  slug: visma-purchasereceiptv2-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'A preliminary version of a quote that can be edited and finalized before becoming an official quote. Overview of Quotes Functionality: [Quotes](https://support.spiris.se/bokforing-fakturering-plus/en-'
  name: Visma Quote Drafts API
  phrasing_intents:
  - id: getQuotedrafts
    intent: List quote drafts
    question: Which quotes are still drafts before I issue them?
  - id: postQuotedrafts
    intent: Create a quote draft
    question: How do I draft a new quote for a customer?
  - id: getQuotedraftsById
    intent: Get a quote draft
    question: What are the details of one quote draft?
  - id: deleteQuotedraftsById
    intent: Delete a quote draft
    question: Can I delete a quote draft I no longer need?
  - id: putQuotedraftsById
    intent: Update a quote draft
    question: Can I edit the lines or totals on a quote draft?
  - id: putQuotedraftsByIdConvert
    intent: Convert a quote draft to a quote
    question: How do I turn a saved quote draft into a real quote?
  phrasing_ops: 6
  slug: visma-quotedrafts-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'A proposed price for products or services before an order. Overview of Quotes Functionality: [Quotes](https://support.spiris.se/bokforing-fakturering-plus/en-se/content/online-help/sales-quotes.htm) <'
  name: Visma Quotes API
  phrasing_intents:
  - id: getQuotes
    intent: List sales quotes
    question: What quotes have been sent to customers in a V2 eAccounting company?
  - id: postQuotes
    intent: Create a quote
    question: How do I send a quote to a customer?
  - id: getQuotesById
    intent: Get a quote
    question: What are the details of one quote?
  - id: putQuotesById
    intent: Update a quote
    question: Can I change the due date on an existing quote?
  - id: deleteQuotesById
    intent: Delete a quote
    question: Can I delete a quote I sent by mistake?
  - id: putQuotesByIdAccept
    intent: Accept an ongoing quote
    question: How do I mark an ongoing quote as accepted?
  - id: postQuotesByIdConverttoorder
    intent: Convert a quote to an order
    question: Can I turn a quote into a customer order?
  - id: postQuotesByIdPrevieworder
    intent: Preview a quote-to-order conversion
    question: What would a quote look like as an order before I convert it?
  phrasing_ops: 11
  slug: visma-quotes-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SalesCategory API from Visma — 3 operation(s) for salescategory.
  name: Visma Sales Category API
  phrasing_intents:
  - id: SalesCategory_GetCategoryBycategoryId
    intent: Get a sales category
    question: What are the details of one sales category?
  - id: SalesCategory_Get
    intent: List sales categories
    question: Which sales categories exist in my ERP?
  - id: SalesCategory_GetItemsForCategoryBycategoryId
    intent: List inventory items in a sales category
    question: Which inventory items belong to a given sales category?
  phrasing_ops: 3
  slug: visma-salescategory-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Files or documents that can be linked to records such as customer invoices, quotes, and orders. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Solo'
  name: Visma Sales Document Attachments API
  phrasing_intents:
  - id: getSalesdocumentattachments{attachmentId}Pdf
    intent: Download a sales document attachment
    question: How do I download the original file of a sales document attachment?
  - id: getSalesdocumentattachmentsByAttachmentId
    intent: Get a sales document attachment's details
    question: What file name, size and upload date does a sales document attachment have?
  - id: getSalesdocumentattachments
    intent: List sales document attachments
    question: Which attachments are attached to my sales documents?
  - id: postSalesdocumentattachments
    intent: Attach a file to a sales document
    question: How do I attach a scanned invoice to a sales document?
  - id: postSalesdocumentattachmentsCustomerinvoicedraft
    intent: Attach a file to a customer invoice draft
    question: Can I attach a file to a customer invoice draft before it is sent?
  - id: postSalesdocumentattachmentsCustomerinvoice
    intent: Attach a file to a customer invoice
    question: How do I attach an invoice copy or proof of delivery to a customer invoice?
  - id: postSalesdocumentattachmentsOrder
    intent: Attach a file to an order or order draft
    question: Can I attach a file to an order draft before it is converted to an invoice?
  - id: postSalesdocumentattachmentsQuote
    intent: Attach a file to a quote or quote draft
    question: How do I attach a file to a quote draft?
  phrasing_ops: 13
  slug: visma-salesdocumentattachments-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SalesOrderBasic API from Visma — 10 operation(s) for salesorderbasic.
  name: Visma Sales Order Basic API
  phrasing_intents:
  - id: SalesOrderBasic_GetByorderNbr
    intent: Get a sales order by number
    question: How do I look up a sales order by its number?
  - id: SalesOrderBasic_PutByorderNbr
    intent: Update a sales order by number
    question: How do I change the lines or customer on an existing sales order?
  - id: SalesOrderBasic_GetOrderByTypeByorderTypeorderNbr
    intent: Get a sales order
    question: How do I look up a customer order by its type and number?
  - id: SalesOrderBasic_GetAllOrders
    intent: List sales orders
    question: How do I list all my sales orders?
  - id: SalesOrderBasic_Post
    intent: Create a sales order
    question: How do I create a new sales order from my ERP?
  - id: SalesOrderBasic_CreateShipmentActionBysaleOrderNumber
    intent: Ship a sales order
    question: How do I create a shipment from a sales order?
  - id: SalesOrderBasic_CreateHeaderAttachmentByorderNumber
    intent: Attach a file to a sales order
    question: How do I attach a document to a sales order header?
  - id: SalesOrderBasic_CreateHeaderAttachmentByorderNumberorderType
    intent: Attach a file to a sales order
    question: How do I attach a file to a sales order's header?
  phrasing_ops: 12
  slug: visma-salesorderbasic-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SalesOrderBasicV2 API from Visma — 8 operation(s) for salesorderbasicv2.
  name: Visma Sales Order Basic V2 API
  phrasing_intents:
  - id: SalesOrderBasicV2_CreateShipmentActionBysaleOrderNumber
    intent: Create a shipment from a sales order
    question: How do I ship items from a sales order in Visma Sales Order Basic?
  - id: SalesOrderBasicV2_PrepareInvoiceActionByorderTypeorderNumber
    intent: Prepare an invoice from a sales order
    question: Can I generate an invoice from a sales order in a specific order type?
  - id: SalesOrderBasicV2_SendEmailActionByorderTypeorderNumber
    intent: Send a sales order by email
    question: How do I email a customer a copy of their sales order?
  - id: SalesOrderBasicV2_CreateHeaderAttachmentByorderNumber
    intent: Attach a file to a sales order
    question: How do I attach a document to a sales order header?
  - id: SalesOrderBasicV2_CreateHeaderAttachmentByorderNumberorderType
    intent: Attach a file to a sales order
    question: How do I attach an invoice or document to a sales order's header?
  - id: SalesOrderBasicV2_CreateLineAttachmentByorderNumberlineNumber
    intent: Attach a file to a sales order line
    question: How do I attach a document to one line of a sales order?
  - id: SalesOrderBasicV2_CreateLineAttachmentByorderNumberorderTypelineNumber
    intent: Attach a file to a typed sales order line
    question: Can I attach a file to one line of a sales order when I know both its order type and number?
  - id: SalesOrderBasicV2_Post
    intent: Create a sales order
    question: How do I create a new sales order through the API?
  phrasing_ops: 8
  slug: visma-salesorderbasicv2-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SalesOrderType API from Visma — 2 operation(s) for salesordertype.
  name: Visma Sales Order Type API
  phrasing_intents:
  - id: SalesOrderType_GetSalesOrderTypeByorderType
    intent: Get a sales order type
    question: What settings does a particular sales order type have?
  - id: SalesOrderType_GetAllSalesOrderTypes
    intent: List sales order types
    question: Which sales order types are configured in the system?
  phrasing_ops: 2
  slug: visma-salesordertype-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SalesOrderV2 API from Visma — 12 operation(s) for salesorderv2.
  name: Visma Sales Order V2 API
  phrasing_intents:
  - id: SalesOrderV2_GetByorderNbr
    intent: Get a sales order by number
    question: Can I look up one sales order by its order number?
  - id: SalesOrderV2_GetAllOrders_V2
    intent: List sales orders
    question: Which sales orders have been created in the system?
  - id: SalesOrderV2_Post
    intent: Create a sales order
    question: How do I create a new sales order for a customer?
  - id: SalesOrderV2_CreateShipmentActionBysaleOrderNumber
    intent: Create a shipment from a sales order
    question: Can I ship items from a sales order to a warehouse?
  - id: SalesOrderV2_PrepareInvoiceActionByorderTypeorderNumber
    intent: Prepare an invoice from a sales order
    question: Can I generate an invoice from a completed sales order?
  - id: SalesOrderV2_SendEmailActionByorderTypeorderNumber
    intent: Email a sales order to a customer
    question: Can I email a customer a copy of their sales order?
  - id: SalesOrderV2_CreatePurchaseOrdersActionBysaleOrderNumber
    intent: Create purchase orders from a sales order
    question: Can I auto-generate purchase orders for the items on a sales order?
  - id: SalesOrderV2_CancelSalesOrderBysaleOrderNumber
    intent: Cancel a sales order
    question: How do I cancel a sales order that hasn't shipped yet?
  phrasing_ops: 13
  slug: visma-salesorderv2-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SalesPerson API from Visma — 2 operation(s) for salesperson.
  name: Visma Sales Person API
  phrasing_intents:
  - id: SalesPerson_GetSalespersonBysalespersonCd
    intent: Get a salesperson by code
    question: How do I look up one salesperson's details by their code?
  - id: SalesPerson_UpdateSalespersonBysalespersonCd
    intent: Update a salesperson
    question: How do I change a salesperson's commission percentage?
  - id: SalesPerson_GetSalespersons
    intent: List salespeople
    question: Which salespeople are set up in the system?
  - id: SalesPerson_CreateSalesperson
    intent: Create a salesperson
    question: How do I add a new salesperson to the system?
  phrasing_ops: 4
  slug: visma-salesperson-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SalesPersonV2 API from Visma — 2 operation(s) for salespersonv2.
  name: Visma Sales Person V2 API
  phrasing_intents:
  - id: SalesPersonV2_GetSalespersonBysalespersonCd
    intent: Get a salesperson by code
    question: How do I look up one salesperson by their code?
  - id: SalesPersonV2_GetSalespersons
    intent: List salespeople
    question: Which salespeople have a given commission percentage?
  phrasing_ops: 2
  slug: visma-salespersonv2-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'A list of sales prices for products or services. Overview of Sales Price List Functionality: [Sales Price List](https://support.spiris.se/bokforing-fakturering-plus/en-se/content/online-help/settings-'
  name: Visma Sales Price Lists API
  phrasing_intents:
  - id: getSalespricelists
    intent: List sales price lists
    question: What sales price lists exist in my eAccounting company?
  - id: postSalespricelists
    intent: Create a sales price list
    question: How do I create a new price list for my products?
  - id: getSalespricelistsBySalesPriceListId
    intent: Get a sales price list
    question: What currency and status does one sales price list have?
  - id: putSalespricelistsBySalesPriceListId
    intent: Replace a sales price list
    question: How do I overwrite an existing sales price list's data?
  - id: deleteSalespricelistsBySalesPriceListId
    intent: Delete a sales price list
    question: Can I delete a sales price list that is still linked to customers?
  - id: getSalespricelistsPrices
    intent: List all sales prices
    question: What are the net and gross prices for all my articles across every price list?
  - id: getSalespricelistsPricesBySalesPriceListId
    intent: List prices in a sales price list
    question: What price does each article carry in one price list?
  - id: getSalespricelistsPricesBySalesPriceListIdByArticleId
    intent: Get one article's price in a price list
    question: What is the gross price of a specific article in one price list?
  phrasing_ops: 9
  slug: visma-salespricelists-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Shipment API from Visma — 11 operation(s) for shipment.
  name: Visma Shipment API
  phrasing_intents:
  - id: Shipment_GetByshipmentNbr
    intent: Get a shipment
    question: Can I look up one shipment by its number?
  - id: Shipment_PutByshipmentNbr
    intent: Update a shipment
    question: Can I change the ship date or warehouse on a shipment?
  - id: Shipment_GetAllShipments
    intent: List shipments
    question: Which shipments were shipped on a certain date?
  - id: Shipment_Post
    intent: Create a shipment
    question: How do I create a new shipment for a customer?
  - id: Shipment_PrintShipmentConfirmationByshipmentNbr
    intent: Print a shipment confirmation
    question: Can I print the customer-facing confirmation for a shipment?
  - id: Shipment_PrintPickListByshipmentNbr
    intent: Print a pick list
    question: Can I print the pick list for a shipment?
  - id: Shipment_AddSOLineByshipmentNumber
    intent: Add a sales order line to a shipment
    question: Can I add a single line from a sales order to a shipment?
  - id: Shipment_AddSOOrderByshipmentNumber
    intent: Add a sales order to a shipment
    question: Can I attach an entire sales order to a shipment?
  phrasing_ops: 13
  slug: visma-shipment-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing shortcut operations. Allows deleting shortcuts created by third-party integrations.
  name: Visma Shortcuts API
  phrasing_intents:
  - id: deleteV1ShortcutsoperationsByShortcutId
    intent: Delete a shortcut
    question: How do I remove a shortcut I no longer use?
  phrasing_ops: 1
  slug: visma-shortcuts-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing sick leave shortcuts for employees. Sick leave shortcuts allow tracking of employee sick leave periods with configurable registration methods (time, hours, or percentage).
  name: Visma Sick Leave API
  phrasing_intents:
  - id: postV1ShortcutsSickleave
    intent: Create a sick leave shortcut (v1)
    question: How do I register an employee's sick leave as a shortcut in the v1 API?
  - id: getV1ShortcutsSickleaveBySickLeaveId
    intent: Get a sick leave shortcut (v1)
    question: What are the details of one sick leave shortcut in v1?
  - id: getV1ShortcutsSickleaveByStartDateByEndDate
    intent: List sick leave shortcuts in a date range (v1)
    question: Which sick leave shortcuts were registered between two dates in v1?
  - id: putV1ShortcutsSickleaveById
    intent: Update a sick leave shortcut (v1)
    question: How do I correct an employee's sick leave shortcut before payroll imports it in v1?
  - id: postV2ShortcutsSickleave
    intent: Record sick leave as a shortcut
    question: How do I register an employee's sick leave as a shortcut?
  - id: getV2ShortcutsSickleaveByShortcutId
    intent: Get a sick leave shortcut (v2)
    question: What are the details of one sick leave shortcut in v2?
  - id: putV2ShortcutsSickleaveByShortcutId
    intent: Update a sick leave shortcut
    question: How do I change an employee's sick leave shortcut?
  - id: deleteV2ShortcutsSickleaveByShortcutId
    intent: Delete a sick leave shortcut (v2)
    question: How do I remove a sick leave shortcut that hasn't been imported yet in v2?
  phrasing_ops: 9
  slug: visma-sickleave-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: A Swedish standard file format used to import and export accounting data between different financial systems. This implementation supports verifications and documents. <br><br> ___ Available in any of
  name: Visma Sie File Import Export API
  phrasing_intents:
  - id: getSie4exportByFromDateByToDate
    intent: Export a SIE4 file for a date range
    question: Can I export a SIE4 file for a single fiscal year?
  - id: postSie4import
    intent: Import a SIE4 file
    question: How do I import a SIE4 file into my accounting system?
  phrasing_ops: 2
  slug: visma-siefileimportexport-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The StocktakeV2 API from Visma — 2 operation(s) for stocktakev2.
  name: Visma Stocktake V2 API
  phrasing_intents:
  - id: StocktakeV2_GetByreferenceNumber
    intent: Get a stocktake by reference
    question: Can I fetch one stocktake by its reference number?
  - id: StocktakeV2_PutByreferenceNumber
    intent: Update a stocktake
    question: How do I update the lines of an existing stocktake?
  - id: StocktakeV2_GetAllStocktakes
    intent: List stocktakes
    question: Which stocktakes exist for a warehouse or location?
  phrasing_ops: 3
  slug: visma-stocktakev2-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Supplier API from Visma — 12 operation(s) for supplier.
  name: Visma Supplier API
  phrasing_intents:
  - id: Supplier_GetAllSupplierClasses
    intent: List supplier classes
    question: What supplier classes exist in the supplier master?
  - id: Supplier_GetSpecificSupplierClassBysupplierClassId
    intent: Get one supplier class
    question: What are the details of a single supplier class?
  - id: Supplier_GetAllSupplierBalance
    intent: List supplier balances
    question: Which suppliers have a balance above a certain amount?
  - id: Supplier_GetAllSupplierPOBalance
    intent: Get purchase order balances for suppliers
    question: What is the outstanding PO balance across all my suppliers?
  - id: Supplier_GetBysupplierCd
    intent: Get a supplier
    question: How do I look up one supplier by its code?
  - id: Supplier_PutBysupplierCd
    intent: Update a supplier
    question: How do I change a supplier's details?
  - id: Supplier_GetAll
    intent: List suppliers
    question: How do I find suppliers by name or VAT number?
  - id: Supplier_Post
    intent: Create a supplier
    question: How do I add a new supplier to the master?
  phrasing_ops: 14
  slug: visma-supplier-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SupplierAccount API from Visma — 1 operation(s) for supplieraccount.
  name: Visma Supplier Account API
  phrasing_intents:
  - id: SupplierAccount_GetBysupplierId
    intent: Get a supplier's expense accounts
    question: What expense account does a supplier use for their invoices?
  phrasing_ops: 1
  slug: visma-supplieraccount-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SupplierDocument API from Visma — 1 operation(s) for supplierdocument.
  name: Visma Supplier Document API
  phrasing_intents:
  - id: SupplierDocument_GetAllDocumentsForSupplier
    intent: List supplier documents
    question: How do I pull all supplier invoices for a vendor?
  phrasing_ops: 1
  slug: visma-supplierdocument-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SupplierInvoice API from Visma — 16 operation(s) for supplierinvoice.
  name: Visma Supplier Invoice API
  phrasing_intents:
  - id: SupplierInvoice_GetByinvoiceNumber
    intent: Get a supplier invoice by number
    question: How do I fetch one supplier invoice by its invoice number?
  - id: SupplierInvoice_PutByinvoiceNumber
    intent: Update a supplier invoice by number
    question: How do I change the due date or amount on a supplier invoice?
  - id: SupplierInvoice_DeleteByinvoiceNumber
    intent: Delete a supplier invoice by number
    question: How do I delete a supplier invoice I no longer need?
  - id: SupplierInvoice_GetByTypeBydocumentTypeinvoiceNumber
    intent: Get a supplier invoice by type and number
    question: How do I read a debit adjustment or credit adjustment by its type and number?
  - id: SupplierInvoice_PutByTypeBydocumentTypeinvoiceNumber
    intent: Update a supplier invoice by type and number
    question: How do I change the supplier reference on a debit adjustment?
  - id: SupplierInvoice_DeleteBydocumentTypeinvoiceNumber
    intent: Delete a supplier invoice by type and number
    question: How do I delete a debit adjustment by its type and number?
  - id: SupplierInvoice_GetAllInvoices
    intent: List supplier invoices
    question: Which supplier invoices are still on hold?
  - id: SupplierInvoice_Post
    intent: Create a supplier invoice
    question: How do I create a new supplier invoice?
  phrasing_ops: 21
  slug: visma-supplierinvoice-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Draft invoices from suppliers before they are finalized and posted to the accounting system. Overview of Supplier Invoice Draft Functionality: [Supplier Invoices](https://support.spiris.se/bokforing-f'
  name: Visma Supplier Invoice Drafts API
  phrasing_intents:
  - id: getSupplierinvoicedrafts
    intent: List supplier invoice drafts
    question: Which supplier invoices are still drafts waiting for me to review?
  - id: postSupplierinvoicedrafts
    intent: Create a supplier invoice draft
    question: How do I create a draft of a supplier invoice before posting it?
  - id: getSupplierinvoicedraftsById
    intent: Get a supplier invoice draft
    question: What are the details of one supplier invoice draft?
  - id: putSupplierinvoicedraftsById
    intent: Update a supplier invoice draft
    question: How do I correct an error on a supplier invoice draft?
  - id: deleteSupplierinvoicedraftsById
    intent: Delete a supplier invoice draft
    question: How do I delete a supplier invoice draft I no longer need?
  - id: deleteSupplierinvoicedraftsByIdAllocationperiods
    intent: Remove allocation periods from a supplier invoice draft
    question: How do I clear the period allocations on a supplier invoice draft?
  - id: postSupplierinvoicedraftsByIdConvert
    intent: Convert a supplier invoice draft to an invoice
    question: How do I turn a supplier invoice draft into a finalized supplier invoice?
  phrasing_ops: 7
  slug: visma-supplierinvoicedrafts-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SupplierLocation API from Visma — 3 operation(s) for supplierlocation.
  name: Visma Supplier Location API
  phrasing_intents:
  - id: SupplierLocation_GetLocationBybAccountIdlocationId
    intent: Get one supplier location
    question: What address and VAT number is on file for one supplier location?
  - id: SupplierLocation_UpdateBybAccountIdlocationId
    intent: Update a supplier location
    question: How do I change the address on a supplier location?
  - id: SupplierLocation_GetLocationsForBaccountBybAccountId
    intent: List supplier locations for a BAccount
    question: Which supplier locations are set up for one BAccount?
  - id: SupplierLocation_GetLocations
    intent: List all supplier locations
    question: What supplier locations are set up across all BAccounts?
  - id: SupplierLocation_Create
    intent: Create a supplier location
    question: How do I add a new supplier location for a BAccount?
  phrasing_ops: 5
  slug: visma-supplierlocation-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SupplierPayment API from Visma — 5 operation(s) for supplierpayment.
  name: Visma Supplier Payment API
  phrasing_intents:
  - id: SupplierPayment_GetBypaymentNumber
    intent: Get a supplier payment by number
    question: How do I look up one supplier payment by its number?
  - id: SupplierPayment_PutBypaymentNumber
    intent: Update a supplier payment
    question: How do I change the amount or reference on a supplier payment?
  - id: SupplierPayment_GetByTypeBypaymentTypepaymentNumber
    intent: Get a supplier payment by type and number
    question: How do I look up a supplier payment when I know its type and number?
  - id: SupplierPayment_GetAllPayments
    intent: List supplier payments
    question: Which supplier payments are still open or on hold?
  - id: SupplierPayment_CreateSupplierPayment
    intent: Create a supplier payment
    question: How do I record a payment made to a supplier?
  - id: SupplierPayment_ReleasePaymentBypaymentNumber
    intent: Release a supplier payment
    question: How do I release a supplier payment that is on hold?
  - id: SupplierPayment_WriteoffPaymentBypaymentTypepaymentNumber
    intent: Write off a supplier payment
    question: How do I write off a supplier payment?
  phrasing_ops: 7
  slug: visma-supplierpayment-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Organizations or individuals that provide goods or services to your business. Overview of Supplier Functionality: [Suppliers](https://support.spiris.se/bokforing-fakturering-plus/en-se/content/online-'
  name: Visma Suppliers API
  phrasing_intents:
  - id: getSuppliers
    intent: List suppliers
    question: Which suppliers are setup in my eAccounting company?
  - id: postSuppliers
    intent: Create a supplier
    question: How do I add a new supplier to my bookkeeping?
  - id: getSuppliersById
    intent: Get a supplier
    question: What address and contact details are on file for one supplier?
  - id: deleteSuppliersById
    intent: Delete a supplier
    question: How do I delete a supplier that has no transactions?
  - id: putSuppliersById
    intent: Replace a supplier's details
    question: How do I update a supplier's bank account or VAT number?
  phrasing_ops: 5
  slug: visma-suppliers-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The SupplierV2 API from Visma — 1 operation(s) for supplierv2.
  name: Visma Supplier V2 API
  phrasing_intents:
  - id: SupplierV2_GetAllSupplierBalance
    intent: Get supplier balances for a period
    question: What is the balance of my suppliers for a financial period?
  phrasing_ops: 1
  slug: visma-supplierv2-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Agreed conditions for when and how a customer or supplier will pay. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Solo * Bookkeeping'
  name: Visma Terms Of Payment API
  phrasing_intents:
  - id: getTermsofpayments
    intent: List payment terms
    question: What payment terms are available for setting on invoices?
  - id: getTermsofpaymentsById
    intent: Get one payment term
    question: How many days does a specific payment term allow?
  phrasing_ops: 2
  slug: visma-termsofpayment-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing timebank shortcuts for employees. Timebank shortcuts allow tracking of employee accumulated hours expenditure.
  name: Visma Timebank API
  phrasing_intents:
  - id: postV1ShortcutsTimebank
    intent: Create a timebank shortcut (v1)
    question: How do I register a timebank shortcut for an employee in the v1 API?
  - id: getV1ShortcutsTimebankByTimebankId
    intent: Get a timebank shortcut (v1)
    question: Can I look up one timebank shortcut by its id in v1?
  - id: getV1ShortcutsTimebankByStartDateByEndDate
    intent: List timebank shortcuts between dates (v1)
    question: Which timebank shortcuts were recorded between two dates in v1?
  - id: putV1ShortcutsTimebankById
    intent: Update a timebank shortcut (v1)
    question: Can I edit a timebank shortcut that hasn't been imported yet?
  - id: postV2ShortcutsTimebank
    intent: Create a timebank shortcut (v2)
    question: How do I create a timebank shortcut in the v2 API?
  - id: getV2ShortcutsTimebankByShortcutId
    intent: Get a timebank shortcut (v2)
    question: Can I fetch one timebank shortcut by id in v2?
  - id: putV2ShortcutsTimebankByShortcutId
    intent: Update a timebank shortcut (v2)
    question: Can I edit a v2 timebank shortcut that hasn't been imported?
  - id: deleteV2ShortcutsTimebankByShortcutId
    intent: Delete a timebank shortcut (v2)
    question: Can I delete a timebank shortcut that hasn't been imported yet?
  phrasing_ops: 9
  slug: visma-timebank-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing time rule annual dates for company. Time rule annual dates are used to define specific dates that are relevant for time rules, such as holidays or special events.
  name: Visma Time Rule Annual Dates API
  phrasing_intents:
  - id: getV1Timeruleannualdates
    intent: List time rule annual dates (v1)
    question: Which recurring dates are set up for time rules in the v1 payroll API?
  - id: getV1TimeruleannualdatesByTimeRuleAnnualDateId
    intent: Get a time rule annual date (v1)
    question: How do I look up one time rule annual date by its id in v1?
  - id: getV2Timeruleannualdates
    intent: List time rule annual dates
    question: What recurring dates are set up for time rules?
  - id: postV2Timeruleannualdates
    intent: Create a time rule annual date
    question: How do I add a recurring date for a time rule, like a bonus payday?
  - id: getV2TimeruleannualdatesByTimeRuleAnnualDateId
    intent: Get a time rule annual date
    question: How do I look up one recurring date for a time rule?
  phrasing_ops: 5
  slug: visma-timeruleannualdates-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing travel and expense shortcuts for employees. Travel and expense shortcuts allow tracking of employee travel and other expenses based on supplied pay code numbers.
  name: Visma Travel And Expense API
  phrasing_intents:
  - id: postV1ShortcutsTravelandexpense
    intent: Create a travel and expense shortcut (v1)
    question: How do I create a travel and expense shortcut for an employee in the v1 API?
  - id: getV1ShortcutsTravelandexpenseByTravelAndExpenseId
    intent: Get a travel and expense shortcut (v1)
    question: Can I fetch one travel and expense shortcut by its id in v1?
  - id: getV1ShortcutsTravelandexpenseByStartDateByEndDate
    intent: List travel and expense shortcuts between dates (v1)
    question: Which travel and expense shortcuts were created between two dates in v1?
  - id: putV1ShortcutsTravelandexpenseById
    intent: Update a travel and expense shortcut (v1)
    question: How do I edit a travel and expense shortcut I haven't sent to payroll yet (v1)?
  - id: postV2ShortcutsTravelandexpense
    intent: Create a v2 travel and expense shortcut
    question: How do I submit a new travel and expense shortcut for an employee using the v2 API?
  - id: getV2ShortcutsTravelandexpenseByShortcutId
    intent: Get a travel and expense shortcut
    question: How do I look up a travel and expense shortcut by id?
  - id: putV2ShortcutsTravelandexpenseByShortcutId
    intent: Update a travel and expense shortcut
    question: Can I update a travel and expense shortcut that hasn't been imported?
  - id: deleteV2ShortcutsTravelandexpenseByShortcutId
    intent: Delete a travel and expense shortcut
    question: Can I delete a v2 travel and expense shortcut before a payroll administrator has imported it?
  phrasing_ops: 9
  slug: visma-travelandexpense-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The UiExtension API from Visma — 5 operation(s) for uiextension.
  name: Visma UI Extension API
  phrasing_intents:
  - id: UiExtension_GetAllUiExtensions
    intent: List available screens and steps for UI extensions
    question: Which screen IDs and step IDs can I attach UI extensions to?
  - id: UiExtension_GetAllUiExtensionsByownerId
    intent: List UI extensions for an owner
    question: Which UI extensions have I created?
  - id: UiExtension_Post
    intent: Create a UI extension
    question: How do I add a custom button to a form in the ERP?
  - id: UiExtension_DeleteByownerIdinternalId
    intent: Delete a menu UI extension
    question: How do I remove a menu item I added?
  - id: UiExtension_DeleteByownerIdinternalIdscreenIdstepId
    intent: Delete an action UI extension
    question: How do I remove an action button from a step?
  phrasing_ops: 5
  slug: visma-uiextension-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Measurement units for articles and invoicing. <br><br> ___ Available in any of the following variants: * Pro * Standard * Invoicing * Solo'
  name: Visma Units API
  phrasing_intents:
  - id: getUnits
    intent: List measurement units
    question: What measurement units are available for invoicing?
  - id: getUnitsById
    intent: Get a measurement unit
    question: How do I look up one unit by its ID?
  phrasing_ops: 2
  slug: visma-units-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Users of Bookkeeping & Invoicing/eAccounting. <br><br> ___ Available in any of the following variants: * Pro * Invoicing * Standard * Bookkeeping * Solo * Payroll'
  name: Visma Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the eAccounting system
    question: Which users have access to our eAccounting data?
  phrasing_ops: 1
  slug: visma-users-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Vat API from Visma — 4 operation(s) for vat.
  name: Visma Vat API
  phrasing_intents:
  - id: Vat_GetVatByvatId
    intent: Get a VAT return
    question: How do I look up one VAT return by its ID?
  - id: Vat_GetAllVats
    intent: List VAT entries
    question: How do I get the VAT entries from Visma for a report?
  - id: Vat_PutVatHeaderNoteByvendorCdtaxPeriodIdrevisionId
    intent: Add a note to a VAT return header
    question: How do I annotate the header of a VAT return?
  - id: Vat_PutVatLineNoteByvendorCdtaxPeriodIdrevisionIdlineNumber
    intent: Add a note to a VAT return line
    question: Can I annotate a single line on a VAT return?
  phrasing_ops: 4
  slug: visma-vat-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The VatCategory API from Visma — 2 operation(s) for vatcategory.
  name: Visma Vat Category API
  phrasing_intents:
  - id: VatCategory_GetVatCategoryBytaxCategoryId
    intent: Get a VAT category
    question: What is the description of one VAT category?
  - id: VatCategory_GetAllVatCategories
    intent: List VAT categories
    question: Which VAT categories exist in my ERP?
  phrasing_ops: 2
  slug: visma-vatcategory-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'VAT codes define the tax rates and types applicable to different transactions. Overview of VAT Codes Functionality: [Vat Codes](https://support.spiris.se/bokforing-fakturering-plus/en-se/content/onlin'
  name: Visma Vat Code API
  phrasing_intents:
  - id: getVatcodes
    intent: List VAT codes
    question: What VAT codes are available for my VAT rates?
  - id: getVatcodesById
    intent: Get a VAT code
    question: What VAT rate and OSS code type does a VAT code have?
  - id: getVatcodesrates
    intent: List VAT codes with their rates
    question: When did each VAT code's rate change over time?
  phrasing_ops: 3
  slug: visma-vatcode-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'VAT reports for your company, including periodic VAT returns, approval status, and reporting details. Overview of VAT Report Functionality: [VAT Reports](https://support.spiris.se/bokforing-fakturerin'
  name: Visma Vat Report API
  phrasing_intents:
  - id: getVatreports
    intent: List VAT reports
    question: Which VAT reports have been submitted in my eAccounting system?
  - id: getVatreportsById
    intent: Get a VAT report
    question: How do I see the approval history of one VAT report?
  phrasing_ops: 2
  slug: visma-vatreport-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The VatZone API from Visma — 2 operation(s) for vatzone.
  name: Visma Vat Zone API
  phrasing_intents:
  - id: VatZone_GetVatZoneByvatZoneId
    intent: Get a VAT zone
    question: What is the description of a VAT zone?
  - id: VatZone_GetVatZones
    intent: List VAT zones
    question: Which VAT zones are configured in the system?
  phrasing_ops: 2
  slug: visma-vatzone-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'A preliminary version of a voucher that can be edited and reviewed before being finalized. <br><br> ___ Available in any of the following variants: * Pro * Standard * Solo * Bookkeeping'
  name: Visma Voucher Drafts API
  phrasing_intents:
  - id: getVoucherdrafts
    intent: List voucher drafts
    question: Which voucher drafts are waiting for me to approve?
  - id: postVoucherdrafts
    intent: Create a voucher draft
    question: How do I start a new journal entry as a draft?
  - id: getVoucherdraftsByVoucherDraftId
    intent: Get a voucher draft
    question: What date and rows are on a particular voucher draft?
  - id: putVoucherdraftsByVoucherDraftId
    intent: Replace a voucher draft
    question: How do I edit an existing voucher draft?
  - id: deleteVoucherdraftsByVoucherDraftId
    intent: Delete a voucher draft
    question: How do I throw away a voucher draft I no longer need?
  - id: postVoucherdraftsByVoucherDraftIdConvert
    intent: Convert a draft to a voucher
    question: How do I turn a voucher draft into a finished voucher?
  phrasing_ops: 6
  slug: visma-voucherdrafts-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Transactions within your business organized by voucher entries with debit and credit rows. Overview of Voucher Functionality: [Vouchers](https://support.spiris.se/bokforing-fakturering-plus/en-se/cont'
  name: Visma Vouchers API
  phrasing_intents:
  - id: getVouchers
    intent: List vouchers
    question: How do I list all vouchers in my eAccounting books?
  - id: postVouchers
    intent: Create a voucher
    question: How do I post a journal voucher with debits and credits?
  - id: getVouchersByFiscalyearId
    intent: List vouchers for a fiscal year
    question: How do I get all vouchers from one fiscal year?
  - id: getVouchersByFiscalyearIdByVoucherId
    intent: Get a voucher
    question: How do I look up one voucher by its ID?
  phrasing_ops: 4
  slug: visma-vouchers-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Transactions within your business organized by voucher entries with debit and credit rows, for handling customer or supplier payment differences. This endpoint is not available for Swedish companies. '
  name: Visma Voucher With Overunder Payment API
  phrasing_intents:
  - id: getVoucherwithoverunderpaymentByVoucherId
    intent: Get over/under payment voucher relations
    question: Which customer or supplier references are on a voucher with over or under payment?
  - id: postVoucherwithoverunderpayment
    intent: Create an over or under payment voucher
    question: How do I record a customer or supplier payment difference as a voucher?
  phrasing_ops: 2
  slug: visma-voucherwithoverunderpayment-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for fetching wage runs created for Your company's employees.
  name: Visma Wageruns API
  phrasing_intents:
  - id: getV1Wageruns
    intent: List wage runs (v1)
    question: Which wage runs have been processed in the v1 payroll system?
  - id: getV1WagerunsByWagerunId
    intent: Get a v1 wage run by ID
    question: What payment period and payslips belong to one v1 wage run?
  - id: getV2Wageruns
    intent: List wage runs (v2)
    question: Which wage runs exist in the v2 payroll system?
  - id: getV2WagerunsByWagerunId
    intent: Get a v2 wage run by ID
    question: What does one v2 wage run contain, like payslips?
  phrasing_ops: 4
  slug: visma-wageruns-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The Warehouse API from Visma — 4 operation(s) for warehouse.
  name: Visma Warehouse API
  phrasing_intents:
  - id: Warehouse_GetBywarehouseID
    intent: Get a warehouse
    question: What are the details of one warehouse?
  - id: Warehouse_GetAll
    intent: List warehouses
    question: Which warehouses exist in my ERP?
  - id: Warehouse_PostBywarehouseID
    intent: Add a location to a warehouse
    question: How do I add a new location to a warehouse?
  - id: Warehouse_PutBywarehouseIDlocationID
    intent: Update a warehouse location
    question: Can I change the sales and transfers allowed settings on a warehouse location?
  phrasing_ops: 4
  slug: visma-warehouse-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: The Warmup API from Visma — 1 operation(s) for warmup.
  name: Visma Warmup API
  phrasing_intents:
  - id: getWarmupWnkq2yfuzq
    intent: Check the warmup endpoint
    question: Is there a warmup endpoint for the eAccounting API?
  phrasing_ops: 1
  slug: visma-warmup-api
- baseURL: https://api.finance.visma.net
  baseurl_source: declared
  description: The WebhookNotificationFeedback API from Visma — 1 operation(s) for webhooknotificationfeedback.
  name: Visma Webhook Notification Feedback API
  phrasing_intents:
  - id: WebhookNotificationFeedback_Post
    intent: Send feedback on a webhook notification
    question: How do I tell the ERP whether a webhook notification was processed?
  phrasing_ops: 1
  slug: visma-webhooknotificationfeedback-api
- baseURL: https://eaccountingapi.vismaonline.com/v2
  baseurl_source: contract
  description: 'Customer orders placed through Spiris webshop. Overview of Webshop Order Functionality: [Webshop](https://support.spiris.se/webshop/sv-se/content/online-help/minitoc-startpage-online-help.htm) <br><br'
  name: Visma Webshop Orders API
  phrasing_intents:
  - id: getWebshoporders
    intent: List webshop orders
    question: How do I pull all orders from my webshop into eAccounting?
  - id: getWebshopordersByWebshopOrderId
    intent: Get a webshop order
    question: How do I look up one webshop order by its ID?
  - id: postWebshopordersByWebshopOrderIdConvert
    intent: Convert a webshop order to an invoice
    question: How do I turn a webshop order into a paid customer invoice?
  phrasing_ops: 3
  slug: visma-webshoporders-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing work day overrides for employees. Work day override allows to specify different working times/duration for specific days.
  name: Visma Work Day Override API
  phrasing_intents:
  - id: getV1Workdayoverrides
    intent: List work day overrides
    question: Which days have work day overrides set?
  phrasing_ops: 1
  slug: visma-workdayoverride-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing work day overrides for employees. Work day override allows to specify different working times/duration for specific days.
  name: Visma Work Day Overrides API
  phrasing_intents:
  - id: getV2Workdayoverrides
    intent: List work day overrides
    question: Which work day overrides are in place for a date range?
  - id: postV2Workdayoverrides
    intent: Override an employee's work day
    question: How do I mark a day as a free day for an employee?
  - id: getV2WorkdayoverridesByWorkDayOverrideId
    intent: Get a work day override
    question: What were the working times on a specific overridden day?
  phrasing_ops: 3
  slug: visma-workdayoverrides-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing work schedule time adjustments for a company. Work schedule time adjustments are used to define exceptions for specific dates which are repeating every year.
  name: Visma Work Schedule Time Adjustment API
  phrasing_intents:
  - id: getV1Workscheduletimeadjustments
    intent: List work schedule time adjustments
    question: Which work schedule time adjustments have been recorded?
  - id: getV1WorkscheduletimeadjustmentsByWorkScheduleTimeAdjustmentId
    intent: Get a work schedule time adjustment
    question: How do I look up one work schedule time adjustment by ID?
  phrasing_ops: 2
  slug: visma-workscheduletimeadjustment-api
- baseURL: https://vlsapi.vismaonline.com
  baseurl_source: contract
  description: Operations for managing work schedule time adjustments for a company. Work schedule time adjustments are used to define exceptions for specific dates which are repeating every year.
  name: Visma Work Schedule Time Adjustments API
  phrasing_intents:
  - id: getV2Workscheduletimeadjustments
    intent: List work schedule time adjustments
    question: Which work schedule time adjustments exist for my company?
  - id: postV2Workscheduletimeadjustments
    intent: Create a work schedule time adjustment
    question: How do I add a new work schedule time adjustment?
  - id: getV2WorkscheduletimeadjustmentsByWorkScheduleTimeAdjustmentId
    intent: Get a work schedule time adjustment
    question: What days does a specific work schedule adjustment cover?
  phrasing_ops: 3
  slug: visma-workscheduletimeadjustments-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'The current financial balance of an account, showing the difference between its debits and credits. ___ Available in any of the following variants: * Pro * Standard * Bookkeeping * Solo'
  name: Visma Account Balance API
  phrasing_intents:
  - id: getAccountbalancesByDate
    intent: Get all account balances at a date
    question: What were all the account balances on a given date?
  - id: getAccountbalancesByAccountNumberByDate
    intent: Get one account's balance at a date
    question: What was the balance of a single account on a specific date?
  phrasing_ops: 2
  slug: visma-account-balance-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Account types that can be used for categorizing accounts. This is applicable on all countries but most relevant for the Netherlands. ___ Available in any of the following variants: * Pro * Standard * '
  name: Visma Account Types API
  phrasing_intents:
  - id: getAccountTypes
    intent: List default account types
    question: What default account types exist for chart of accounts?
  phrasing_ops: 1
  slug: visma-account-types-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Bank accounts associated with your company for handling financial transactions. Overview of Bank Account Functionality: Bank Accounts ___ Available in any of the following variants: * Pro * Standard *'
  name: Visma Bank Accounts API
  phrasing_intents:
  - id: getBankaccounts
    intent: List bank accounts
    question: Which bank accounts do I have and how much do they hold?
  - id: postBankaccounts
    intent: Create a bank account
    question: How do I add a new bank account for my company?
  - id: getBankaccountsByBankAccountId
    intent: Get a bank account
    question: What type and balance does a specific bank account have?
  - id: putBankaccountsByBankAccountId
    intent: Replace a bank account
    question: How do I change the details of an existing bank account?
  - id: deleteBankaccountsByBankAccountId
    intent: Delete a bank account
    question: Can I delete a bank account that still has transactions?
  phrasing_ops: 5
  slug: visma-bank-accounts-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Bank transactions represent individual financial movements in and out of your company''s bank accounts. Overview of Bank Transaction Functionality: Bank Transactions ___ Available in any of the followi'
  name: Visma Bank Transactions API
  phrasing_intents:
  - id: getBanktransactionsByBankAccountIdMatched
    intent: List matched bank transactions
    question: Which bank transactions have already been reconciled with my accounting entries?
  - id: getBanktransactionsByBankAccountIdUnmatched
    intent: List unmatched bank transactions
    question: What bank transactions haven't been reconciled yet?
  - id: getBanktransactionsByBankAccountIdByBankTransactionId
    intent: Get a bank transaction
    question: How do I look up one bank transaction by its ID?
  phrasing_ops: 3
  slug: visma-bank-transactions-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Configuration options of your company. Overview of Company Settings Functionality: Company settings ___'
  name: Visma Company Settings API
  phrasing_intents:
  - id: getCompanysettings
    intent: Get the company's eAccounting settings
    question: What company settings are configured for my eAccounting company?
  - id: putCompanysettings
    intent: Update the company's eAccounting settings
    question: How do I change my company's name, address and currency?
  - id: putCompanysettingsAccountinglocksettings
    intent: Set the company's accounting lock interval
    question: How do I lock accounting for the whole year?
  - id: putCompanysettingsRotrut
    intent: Update ROT/RUT reduced invoicing settings
    question: How do I set the maximum amount for reduced invoicing under ROT and RUT?
  phrasing_ops: 4
  slug: visma-company-settings-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Cost centers provide a way to organize and track expenses across different departments, projects, or business units within the company. Overview of Cost Center Functionality: Cost Centers ___ Availabl'
  name: Visma Cost Centers API
  phrasing_intents:
  - id: getCostcenters
    intent: List cost centers
    question: What cost centers are set up for my accounting?
  - id: putCostcentersById
    intent: Update a cost center
    question: How do I rename an existing cost center?
  phrasing_ops: 2
  slug: visma-cost-centers-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Credit Note API from Visma — 5 operation(s) for credit note.
  name: Visma Credit Note API
  phrasing_intents:
  - id: CreditNote_GetBycreditNoteNumber
    intent: Get a credit note by number
    question: Can I look up a credit note by its number?
  - id: CreditNote_PutBycreditNoteNumber
    intent: Update a credit note by number
    question: Can I change the lines or date on an existing credit note?
  - id: CreditNote_GetAllCreditNotesDto
    intent: List credit notes
    question: Which credit notes have been released?
  - id: CreditNote_CreateCreditNote
    intent: Create a credit note
    question: How do I create a credit note for a customer?
  - id: CreditNote_CreateHeaderAttachmentBycreditNoteNumber
    intent: Attach a file to a credit note
    question: Can I attach a file to a credit note?
  - id: CreditNote_CreateLineAttachmentBycreditNoteNumberlineNumber
    intent: Attach a file to a credit note line
    question: Can I attach a file to one line of a credit note?
  - id: CreditNote_ReleaseInvoiceBycreditNoteNumber
    intent: Release a credit note
    question: Can I release a credit note so it can be sent?
  phrasing_ops: 7
  slug: visma-credit-note-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Customer Contract API from Visma — 11 operation(s) for customer contract.
  name: Visma Customer Contract API
  phrasing_intents:
  - id: CustomerContract_GetCustomerContractBycontractId
    intent: Get a customer contract
    question: How do I look up one customer contract by its ID?
  - id: CustomerContract_PutBycontractId
    intent: Update a customer contract
    question: Can I change a customer contract's setup or expiration date?
  - id: CustomerContract_GetAll
    intent: List customer contracts
    question: Which customer contracts are still active?
  - id: CustomerContract_CreateCustomerContract
    intent: Create a customer contract
    question: How do I create a new customer contract for a customer?
  - id: CustomerContract_GetCustomerContractSummaryBycontractId
    intent: Get a customer contract summary
    question: Can I get a summary of a customer contract without its details?
  - id: CustomerContract_GetCustomerContractDetailsBycontractId
    intent: Get a customer contract's details
    question: Where do I find the full details of a customer contract?
  - id: CustomerContract_GetCustomerContractRecurringSummaryBycontractId
    intent: Get a contract's recurring summary
    question: How do I see the recurring summary for a customer contract?
  - id: CustomerContract_SetupContractBycontractId
    intent: Set up a customer contract
    question: How do I set up a new customer contract?
  phrasing_ops: 13
  slug: visma-customer-contract-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Invoices sent to customers for goods or services provided by your business. Overview of Customer Invoice Functionality: Customer Invoices ___ Available in any of the following variants: * Pro * Standa'
  name: Visma Customer Invoices API
  phrasing_intents:
  - id: getCustomerinvoices
    intent: List customer invoices
    question: Which customer invoices have been modified since a certain date?
  - id: postCustomerinvoices
    intent: Create a customer invoice
    question: How do I create a customer invoice for a customer?
  - id: getCustomerinvoicesByInvoiceId
    intent: Get a customer invoice
    question: What are the details of one customer invoice?
  - id: getCustomerinvoicesByInvoiceIdPdf
    intent: Get a customer invoice as PDF
    question: Can I download a customer invoice as a PDF?
  - id: postCustomerinvoicesByInvoiceIdPayments
    intent: Record a payment on a customer invoice
    question: How do I record a payment against a customer invoice?
  - id: postCustomerinvoicesByInvoiceIdEmail
    intent: Email a customer invoice
    question: How do I email a customer invoice to the customer?
  - id: postCustomerinvoicesByInvoiceIdEinvoice
    intent: Send a customer invoice electronically
    question: How do I send a customer invoice as an e-invoice?
  - id: postCustomerinvoicesByInvoiceIdPaymentreminders
    intent: Send a payment reminder for an invoice
    question: How do I remind a customer whose invoice is overdue?
  phrasing_ops: 10
  slug: visma-customer-invoices-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Conditions that define risks and responsibilities during delivery. ___ Available in any of the following variants: * Pro * Standard * Invoicing * Solo'
  name: Visma Delivery Terms API
  phrasing_intents:
  - id: getDeliveryterms
    intent: List delivery terms
    question: What delivery terms are available for setting on invoices?
  - id: postDeliveryterms
    intent: Create a delivery term
    question: How do I add a new delivery term like "Net 30"?
  - id: getDeliverytermsByDeliveryTermId
    intent: Get one delivery term
    question: How do I look up a single delivery term by id?
  phrasing_ops: 3
  slug: visma-delivery-terms-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Discount Code API from Visma — 1 operation(s) for discount code.
  name: Visma Discount Code API
  phrasing_intents:
  - id: DiscountCode_GetDiscountCodes
    intent: List discount codes
    question: Which discount codes exist in the ERP?
  phrasing_ops: 1
  slug: visma-discount-code-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The accounting periods that represent a complete financial year for your company. Fiscal years define the start and end dates used for financial reporting, accounting periods, and tax calculations. __
  name: Visma Fiscal Years API
  phrasing_intents:
  - id: getFiscalyears
    intent: List fiscal years
    question: What fiscal years exist in my company?
  - id: postFiscalyears
    intent: Create a fiscal year
    question: How do I add a new fiscal year for the company?
  - id: getFiscalyearsById
    intent: Get a fiscal year
    question: When does a specific fiscal year start and end?
  - id: putFiscalyearsById
    intent: Lock or change a fiscal year's bookkeeping method
    question: Can I lock a fiscal year so accounting data can't be changed?
  - id: getFiscalyearsOpeningbalances
    intent: Get opening balances of the first fiscal year
    question: What were the account balances at the start of the first fiscal year?
  - id: putFiscalyearsOpeningbalances
    intent: Update opening balances of the first fiscal year
    question: How do I set the opening balances for the first fiscal year?
  phrasing_ops: 6
  slug: visma-fiscal-years-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Fixed assets used to track long-term company resources such as equipment, vehicles, or machines. *(Note: Despite the endpoint name, this resource represents fixed assets rather than inventory items.)*'
  name: Visma Inventory Items API
  phrasing_intents:
  - id: getInventoryitems
    intent: List fixed assets
    question: Which fixed assets are in my accounting system?
  - id: getInventoryitemsById
    intent: Get a fixed asset
    question: What are the purchase price and current value of one fixed asset?
  phrasing_ops: 2
  slug: visma-inventory-items-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Inventory Receipt API from Visma — 3 operation(s) for inventory receipt.
  name: Visma Inventory Receipt API
  phrasing_intents:
  - id: InventoryReceipt_GetByinventoryReceiptNumber
    intent: Get an inventory receipt
    question: How do I look up one inventory receipt by its number?
  - id: InventoryReceipt_PutByinventoryReceiptNumber
    intent: Update an inventory receipt
    question: How do I change the lines or cost on an inventory receipt?
  - id: InventoryReceipt_GetAll
    intent: List inventory receipts
    question: Which inventory receipts were created on a certain date?
  - id: InventoryReceipt_Post
    intent: Create an inventory receipt
    question: How do I record goods received into inventory?
  - id: InventoryReceipt_ReleaseDocumentByinvoiceNumber
    intent: Release an inventory receipt
    question: How do I release a goods received receipt so it posts?
  phrasing_ops: 5
  slug: visma-inventory-receipt-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: Message threads allow users to communicate about specific documents or general topics within the system. Each thread can contain multiple messages and can be attached to various document types. Overvi
  name: Visma Message Threads API
  phrasing_intents:
  - id: getMessagethreadsByMessageThreadId
    intent: Get a message thread
    question: What is the subject and document attached to a message thread?
  - id: postMessagethreadsByMessageThreadId
    intent: Reply to a message thread
    question: How do I reply to a message thread with a note?
  - id: putMessagethreadsByMessageThreadId
    intent: Mark a message thread read or closed
    question: How do I mark a message thread as read for everyone?
  - id: getMessagethreadsByMessageThreadIdMessages
    intent: List the messages in a thread
    question: What has been said in a particular message thread?
  - id: postMessagethreads
    intent: Start a message thread on a document
    question: How do I start a discussion thread on an invoice?
  - id: getMessagethreads
    intent: List my message threads
    question: Which message threads do I have open?
  - id: getMessagethreadsMessages
    intent: List all messages across all threads
    question: What are all the messages I've received across every thread?
  phrasing_ops: 7
  slug: visma-message-threads-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Multi language API from Visma — 4 operation(s) for multi language.
  name: Visma Multi language API
  phrasing_intents:
  - id: Multilanguage_GetSpecificInventoryDescrTranslationByinventoryNumberlanguageISO
    intent: Get an item's description translation
    question: How do I get the description of an item in a specific language?
  - id: Multilanguage_PutSpecificInventoryDescrTranslationByinventoryNumberlanguageISO
    intent: Update an item's description translation
    question: How do I change the description of an item in a given language?
  - id: Multilanguage_PostSpecificInventoryDescrTranslationByinventoryNumberlanguageISO
    intent: Create an item's description translation
    question: How do I add a description translation for an item in a language that doesn't have one?
  - id: Multilanguage_DeleteSpecificInventoryDescrTranslationByinventoryNumberlanguageISO
    intent: Delete an item's description translation
    question: How do I remove a language translation from an item's description?
  - id: Multilanguage_GetInventoryTranslationsByinventoryNumber
    intent: Get all translations for an item
    question: What translations exist for an item's description?
  - id: Multilanguage_GetAllActiveLanguages
    intent: List active languages
    question: Which languages are active in the multilanguage setup?
  - id: Multilanguage_AddDefaultLanguage
    intent: Set the default language
    question: How do I set the default language for item descriptions?
  phrasing_ops: 7
  slug: visma-multi-language-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Payment Method API from Visma — 2 operation(s) for payment method.
  name: Visma Payment Method API
  phrasing_intents:
  - id: PaymentMethod_GetBypaymentMethodNumber
    intent: Get a supplier payment method
    question: How do I look up one supplier payment method by its number?
  - id: PaymentMethod_GetAllPaymentMethod
    intent: List supplier payment methods
    question: Which supplier payment methods exist in the ledger?
  phrasing_ops: 2
  slug: visma-payment-method-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: Managing company payroll settings, including configuration of payroll periods, tax settings, and other payroll-related preferences.
  name: Visma Payroll Settings API
  phrasing_intents:
  - id: getV1Payrollsettings
    intent: Get payroll settings (v1)
    question: What are the current payroll settings according to the v1 API?
  - id: getV2Payrollsettings
    intent: Get payroll settings (v2)
    question: What are the current payroll settings according to the v2 API?
  phrasing_ops: 2
  slug: visma-payroll-settings-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Purchase Order API from Visma — 3 operation(s) for purchase order.
  name: Visma Purchase Order API
  phrasing_intents:
  - id: PurchaseOrder_GetOrderBypurchaseOrderNumber
    intent: Get a purchase order
    question: How do I look up one purchase order by its number?
  - id: PurchaseOrder_PutBypurchaseOrderNumber
    intent: Update a purchase order
    question: How do I change the shipping address on an existing purchase order?
  - id: PurchaseOrder_GetAllOrder
    intent: List purchase orders
    question: Which purchase orders were created on a given date?
  - id: PurchaseOrder_Post
    intent: Create a purchase order
    question: How do I create a new purchase order for a supplier?
  - id: PurchaseOrder_CreatePurchaseReceiptFromPurchaseOrderBypurchaseorderNbr
    intent: Create a purchase receipt from a purchase order
    question: How do I turn a purchase order into a purchase receipt?
  phrasing_ops: 5
  slug: visma-purchase-order-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Sales Order API from Visma — 15 operation(s) for sales order.
  name: Visma Sales Order API
  phrasing_intents:
  - id: SalesOrder_GetByorderNbr
    intent: Get a sales order by number
    question: Can I fetch a single sales order by its order number?
  - id: SalesOrder_PutByorderNbr
    intent: Update a sales order
    question: How do I change the shipping address on an existing sales order?
  - id: SalesOrder_GetOrderByTypeByorderTypeorderNbr
    intent: Get a sales order of a type
    question: Can I fetch a sales order when I know its type and number?
  - id: SalesOrder_GetROTRUTByorderTypeorderNbr
    intent: Get ROT/RUT details for an order
    question: Can I see the ROT/RUT details for a sales order?
  - id: SalesOrder_GetAllOrders
    intent: List sales orders
    question: Which sales orders exist in the system?
  - id: SalesOrder_Post
    intent: Create a sales order
    question: How do I create a new sales order for a customer?
  - id: SalesOrder_GetCommissionsByorderTypeorderNbr
    intent: Get commissions on a sales order
    question: What commissions are due on a sales order?
  - id: SalesOrder_PrintOrderByorderNumberorderType
    intent: Print a sales order
    question: Can I get a print-ready version of a sales order?
  phrasing_ops: 17
  slug: visma-sales-order-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Sub Account API from Visma — 2 operation(s) for sub account.
  name: Visma Sub Account API
  phrasing_intents:
  - id: Subaccount_GetSubaccountBysubAccountNumber
    intent: Get a sub-account
    question: How do I look up one sub-account by its number?
  - id: Subaccount_PutBysubAccountNumber
    intent: Update a sub-account
    question: How do I deactivate a sub-account?
  - id: Subaccount_GetAllSubaccounts
    intent: List sub-accounts
    question: Which sub-accounts are still active?
  - id: Subaccount_Post
    intent: Create a sub-account
    question: How do I add a new sub-account for a customer?
  phrasing_ops: 4
  slug: visma-sub-account-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Invoices received from suppliers for goods or services provided to your business. Overview of Supplier Invoice Functionality: Supplier Invoices ___ Available in any of the following variants: * Pro * '
  name: Visma Supplier Invoices API
  phrasing_intents:
  - id: getSupplierinvoices
    intent: List supplier invoices
    question: Which supplier invoices have I received?
  - id: postSupplierinvoices
    intent: Create a supplier invoice
    question: How do I record a supplier invoice in eAccounting?
  - id: getSupplierinvoicesById
    intent: Get a supplier invoice
    question: What are the amounts and dates on one supplier invoice?
  - id: postSupplierinvoicesByInvoiceIdPayments
    intent: Pay a supplier invoice
    question: How do I record a payment against a supplier invoice?
  - id: postSupplierinvoicesTransactionalcosts
    intent: Validate transactional costs for a supplier invoice
    question: Can I check transactional costs before posting a supplier invoice?
  - id: getSupplierinvoicesByCreditInvoiceIdOffsetcandidates
    intent: Find invoices to offset against a credit invoice
    question: Which debit invoices can I offset against a credit invoice?
  - id: postSupplierinvoicesByCreditInvoiceIdOffset
    intent: Offset a credit invoice against debit invoices
    question: How do I clear a supplier credit invoice by offsetting it against debit invoices?
  - id: postSupplierinvoicesByInvoiceIdOffsetUndo
    intent: Undo an offset on a supplier invoice
    question: How do I reverse an offset on a supplier invoice?
  phrasing_ops: 8
  slug: visma-supplier-invoices-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Time Card API from Visma — 5 operation(s) for time card.
  name: Visma Time Card API
  phrasing_intents:
  - id: TimeCard_GetEmployeeTimeCardByreferenceNumber
    intent: Get one employee time card
    question: How do I look up a single employee time card by its reference number?
  - id: TimeCard_UpdateTimeCardByreferenceNumber
    intent: Update an employee time card
    question: How do I edit the materials on an employee time card?
  - id: TimeCard_GetAllEmployeeTimeCards
    intent: List employee time cards
    question: Which employees' time cards were submitted last week?
  - id: TimeCard_CreateTimeCard
    intent: Create an employee time card
    question: How do I create a new time card for an employee?
  - id: TimeCard_SubmitTimeCardBytimeCardCd
    intent: Submit an employee time card
    question: How do I submit an employee time card for payroll processing?
  - id: TimeCard_SendTimeCardToApprovalBytimeCardCd
    intent: Send a time card to approval
    question: How do I send an employee time card to a manager for approval?
  - id: TimeCard_PutTimeCardOnHoldBytimeCardCd
    intent: Put a time card on hold
    question: How do I pause processing of an employee time card?
  phrasing_ops: 7
  slug: visma-time-card-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: The Unit of Measure API from Visma — 1 operation(s) for unit of measure.
  name: Visma Unit of Measure API
  phrasing_intents:
  - id: UnitOfMeasure_GetAllUnitsOfMeasure
    intent: List units of measure
    question: Which units of measure are defined in the ERP?
  phrasing_ops: 1
  slug: visma-unit-of-measure-api
- baseURL: https://business.visma.net/api/graphql
  baseurl_source: declared
  description: 'Operations for managing work schedules for company. Work schedule allows to define working hours for employees, which can work in various schedule types: regular, irregular, full-time, part-time, etc.'
  name: Visma Work Schedules API
  phrasing_intents:
  - id: getV1Workschedules
    intent: List work schedules (v1)
    question: What work schedules exist in the v1 payroll API?
  - id: getV1WorkschedulesByWorkScheduleId
    intent: Get a work schedule (v1)
    question: How do I look up one work schedule by id in the v1 API?
  - id: getV2Workschedules
    intent: List work schedules (v2)
    question: Which work schedules are defined in the v2 payroll API?
  - id: postV2Workschedules
    intent: Create a work schedule (v2)
    question: How do I create a new work schedule for a company?
  - id: getV2WorkschedulesByWorkScheduleId
    intent: Get a work schedule (v2)
    question: How do I fetch one work schedule by id in the v2 API?
  phrasing_ops: 5
  slug: visma-work-schedules-api
artifact_total: 208
asyncapis:
- description: ''
  name: Visma Net Erp Webhooks
  slug: visma-net-erp-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.visma.com/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.visma.com/newsroom/rss.xml
- group: other
  href: https://artifacts.apis.io/visma/capabilities/visma-capability-edges.yml
  title: Visma Business Capability Map
  type: CapabilityMap
  url: capabilities/visma-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/visma/overlays/visma-net-erp-service-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/visma-net-erp-service-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/visma/overlays/visma-eaccounting-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/visma-eaccounting-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/visma/overlays/visma-payroll-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/visma-payroll-api-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.visma.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.visma.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vismasoftware.no/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vismasoftware.no/vismanetapi/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vismasoftware.no/vismanetapi/introduction/getting-started-with-visma-net-api/
- group: start
  title: ''
  type: SignUp
  url: https://oauth.developers.visma.com/service-registry/
- group: operate
  title: ''
  type: Support
  url: https://docs.vismasoftware.no/vismanetapi/support/
- group: company
  title: ''
  type: Blog
  url: https://www.visma.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.visma.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.visma.com/privacy-statement
- group: operate
  title: ''
  type: StatusPage
  url: https://status.visma.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.vismasoftware.no/vismanetapi/end-of-life-notices/
- group: auth
  href: https://artifacts.apis.io/visma/security/visma-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/visma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/visma/security/visma-trust-center.yml
  title: ''
  type: Compliance
  url: security/visma-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/visma/llms/visma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visma-llms.txt
- group: agent
  href: https://artifacts.apis.io/visma/mcp/visma-mcp.yml
  title: Visma remote MCP servers
  type: MCPServer
  url: mcp/visma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/visma/well-known/visma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visma-well-known.yml
- group: auth
  href: https://artifacts.apis.io/visma/well-known/visma-connect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/visma-connect-security.txt
- group: build
  href: https://artifacts.apis.io/visma/packages/visma-packages.yml
  title: ''
  type: Packages
  url: packages/visma-packages.yml
- group: design
  href: https://artifacts.apis.io/visma/components/visma-components.yml
  title: ''
  type: Components
  url: components/visma-components.yml
- group: auth
  href: https://artifacts.apis.io/visma/authentication/visma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/visma-authentication.yml
- group: auth
  href: https://artifacts.apis.io/visma/scopes/visma-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/visma-scopes.yml
- group: design
  href: https://artifacts.apis.io/visma/conventions/visma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/visma-conventions.yml
- group: design
  href: https://artifacts.apis.io/visma/conformance/visma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/visma-conformance.yml
- group: design
  href: https://artifacts.apis.io/visma/errors/visma-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/visma-problem-types.yml
- group: design
  href: https://artifacts.apis.io/visma/lifecycle/visma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/visma-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/visma/changelog/visma-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/visma-changelog.yml
- group: operate
  href: https://artifacts.apis.io/visma/rate-limits/visma-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/visma-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/visma/plans/visma-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/visma-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/visma/sandbox/visma-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/visma-sandbox.yml
- group: design
  href: https://artifacts.apis.io/visma/data-model/visma-data-model.yml
  title: ''
  type: DataModel
  url: data-model/visma-data-model.yml
- group: design
  href: https://artifacts.apis.io/visma/asyncapi/visma-net-erp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/visma-net-erp-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/visma/security/visma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visma-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/visma/security/visma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/visma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/visma/security/visma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/visma-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/visma/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/visma/mcp/visma-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/visma-tool-crosswalk.yml
- group: build
  title: Visma Software AS Product — official API example repositories
  type: GitHubOrganization
  url: https://github.com/Visma-Software-AS-Product
- group: agent
  href: https://artifacts.apis.io/visma/skills/visma-create-customer-and-sales-order.md
  title: Create a customer and raise a sales order
  type: AgentSkill
  url: skills/visma-create-customer-and-sales-order.md
- group: agent
  href: https://artifacts.apis.io/visma/skills/visma-invoice-and-reverse.md
  title: Issue and reverse a customer invoice
  type: AgentSkill
  url: skills/visma-invoice-and-reverse.md
- group: agent
  href: https://artifacts.apis.io/visma/skills/visma-supplier-invoice-approval.md
  title: Supplier invoice intake and approval
  type: AgentSkill
  url: skills/visma-supplier-invoice-approval.md
- group: agent
  href: https://artifacts.apis.io/visma/skills/visma-business-nxt-mcp-session.md
  title: Working a Business NXT MCP session
  type: AgentSkill
  url: skills/visma-business-nxt-mcp-session.md
- group: commercial
  href: https://artifacts.apis.io/visma/terms/visma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/visma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/visma/eligibility/visma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/visma-eligibility.yml
created: '2026-09-13'
description: 'Visma is a Nordic business-software group headquartered in Oslo, Norway, supplying cloud ERP, accounting, invoicing, payroll, HR and public-sector software to more than a million customers across Europe and Latin America. Its developer surface is federated across product lines rather than centralised: Visma.net ERP publishes a 511-operation OpenAPI 3.0 contract at api.finance.visma.net in service (client-credentials) and interactive (authorization-code) flavours; Bookkeeping & Invoicing/eAccounting and Cloud Payroll (Spiris, formerly Visma Spcs) publish OpenAPI 3.0 contracts at eaccountingapi.vismaonline.com and vlsapi.vismaonline.com; and Business NXT exposes a GraphQL API at business.visma.net. Identity is centralised on Visma Connect (connect.visma.com), an OpenID Connect provider advertising 129 scopes, with a second IdentityServer at identity.vismaonline.com for the Spiris product line. Visma ships two first-party remote MCP servers — Business NXT at mcp.business.visma.net
  and Spiris at mcp.spiris.se — both OAuth-protected and discoverable via RFC 9728.'
finops:
- has_sources: true
  method: derived
  name: Visma Finops
  primary_unit: ''
  service_category: ''
  slug: visma-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.business.visma.net requiring OAuth.
  name: Visma MCP Server
  slug: visma-mcp-yml
modified: '2026-10-06'
name: Visma
nav: Providers
network: true
overview: 'Visma publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 193 APIs, including Account API, Accounts API, Agreements API, and 190 more. Tagged areas include Accounting, Business Software, ERP, Enterprise, and Financial Services.


  The Visma catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Visma''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, support, authentication, and 43 more developer resources.'
plans:
- name: Visma Plans Pricing
  plan_count: 1
  slug: visma-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Visma Rate Limits
  slug: visma-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Visma API Rules
  rule_count: 50
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 9
  slug: visma-rules
scopes:
- name: Visma Scopes
  scope_count: 5
  slug: visma-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.9
      facet: regulatory
      mean: 18.8
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.75
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 55.2
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 2.1
      total: 192
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/visma/visma-2026-10-11T133032.png
security:
- kind: authentication
  name: Visma Authentication
  slug: visma-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Visma Domain Security
  slug: visma-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Visma Vulnerability Disclosure
  slug: visma-vulnerability-disclosure
  summary_line: Intigriti · contact published
- kind: trust-center
  name: Visma Trust Center
  slug: visma-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: visma-business-nxt-mcp-session
  slug: visma-business-nxt-mcp-session
  url: https://artifacts.apis.io/visma/skills/visma-business-nxt-mcp-session.md
- name: visma-create-customer-and-sales-order
  slug: visma-create-customer-and-sales-order
  url: https://artifacts.apis.io/visma/skills/visma-create-customer-and-sales-order.md
- name: visma-invoice-and-reverse
  slug: visma-invoice-and-reverse
  url: https://artifacts.apis.io/visma/skills/visma-invoice-and-reverse.md
- name: visma-supplier-invoice-approval
  slug: visma-supplier-invoice-approval
  url: https://artifacts.apis.io/visma/skills/visma-supplier-invoice-approval.md
slug: visma
tags:
- Accounting
- Business Software
- ERP
- Enterprise
- Financial Services
- Human Resources
- Invoicing
- Nordic
- Payroll
- Software-as-a-Service
website: https://www.visma.com/
---
