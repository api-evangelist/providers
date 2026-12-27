---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 208
  human_in_the_loop: 8
  name: Avalara Agentic Access
  operation_count: 468
  slug: avalara-agentic-access
  summary_line: 468 operations · 208 acting · 8 human-in-the-loop
api_count: 17
apis:
- description: Automate compliance with Avalara MCP servers for AI-driven tax workflows and APIs. Have your agent call our agent.
  name: Avalara
  slug: avalara
- description: The AvaTax SOAP API exposes the most commonly used features for interacting with the AvaTax service, allowing calculation of tax, modification of documents, and validation of addresses.
  name: AvaTax SOAP API
  slug: avatax-soap-api
- description: The Avalara Tax Content for Retail Configuration API automates tax content delivery for brick-and-mortar businesses, enabling management of configurations, communications, jobs, onboarding, and user r
  name: Avalara Tax Content for Retail Configuration API
  slug: tax-content-for-retail-api
- description: The Avalara Cross Border Tariff Content API classifies products based on provided product information for the specified country of destination, supporting interactive classification dialogues, trade d
  name: Self-Serve Tariff Classification API
  slug: self-serve-tariff-classification-api
- description: The Avalara License Guidance Order API enables placing Avalara License Guidance orders and populating questionnaire responses with known business information, returning order confirmation details incl
  name: License Guidance Order API
  slug: license-guidance-order-api
- baseURL: https://api.avalara.com/1099/v1
  baseurl_source: spec
  description: Create and manage 1099 information returns
  name: Avalara 1099 Forms API
  phrasing_intents:
  - id: create1099Form
    intent: Create a 1099 form for a payee
    question: Can I create a new 1099 form with a payee's payment amounts?
  - id: list1099Forms
    intent: List 1099 information returns
    question: Which 1099 forms have I prepared for the 2025 tax year?
  - id: get1099Form
    intent: Get a single 1099 form
    question: Where can I see the payee and amounts on one specific 1099 form?
  - id: update1099Form
    intent: Update an existing 1099 form
    question: Can I correct the payment amounts on a 1099 form I already created?
  - id: delete1099Form
    intent: Delete a 1099 form
    question: Can I remove a 1099 form I created by mistake?
  phrasing_ops: 5
  slug: avalara-1099-forms-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Validate and resolve addresses for tax jurisdiction determination
  name: Avalara Addresses API
  phrasing_intents:
  - id: resolveAddress
    intent: Validate and standardize an address
    question: How do I check that a customer's shipping address is valid before calculating tax?
  - id: getApiV2AddressesResolve
    intent: Resolve an address with a GET request
    question: Can I resolve an address with a simple GET instead of posting a body?
  phrasing_ops: 2
  slug: avalara-addresses-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The AdvancedRules API from Avalara — 2 operation(s) for advancedrules.
  name: Avalara AdvancedRules API
  phrasing_intents:
  - id: postApiV2AdvancedrulesAccountsByAccountIdCompaniesByCompanyIdLookupFiles
    intent: Create an advanced rules lookup file
    question: How do I add a new lookup file for advanced rules?
  - id: getApiV2AdvancedrulesAccountsByAccountIdCompaniesByCompanyIdLookupFiles
    intent: List a company's advanced rules lookup files
    question: Which lookup files does a company use for advanced rules?
  - id: deleteApiV2AdvancedrulesAccountsByAccountIdLookupFilesById
    intent: Delete an advanced rules lookup file
    question: How do I remove a lookup file I no longer need?
  - id: getApiV2AdvancedrulesAccountsByAccountIdLookupFilesById
    intent: Get one advanced rules lookup file
    question: Can I view a single lookup file by its ID?
  - id: putApiV2AdvancedrulesAccountsByAccountIdLookupFilesById
    intent: Update an advanced rules lookup file
    question: How do I change the rows in an existing lookup file?
  phrasing_ops: 5
  slug: avalara-advancedrules-api
- baseURL: https://api.certcapture.com/v2
  baseurl_source: spec
  description: Manage certificate attributes and custom fields
  name: Avalara Attributes API
  phrasing_intents:
  - id: listAttributes
    intent: List exemption certificate attributes
    question: Which attributes can I tag an exemption certificate with?
  phrasing_ops: 1
  slug: avalara-attributes-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The AvaFileForms API from Avalara — 2 operation(s) for avafileforms.
  name: Avalara AvaFileForms API
  phrasing_intents:
  - id: postApiV2Avafileforms
    intent: Create AvaFile return forms
    question: How do I add a new form to the supported returns forms list?
  - id: getApiV2Avafileforms
    intent: Search AvaFile return forms
    question: Which tax return forms does the returns team support?
  - id: deleteApiV2AvafileformsById
    intent: Delete an AvaFile form
    question: Can I remove a return form from the supported list?
  - id: getApiV2AvafileformsById
    intent: Get one AvaFile form
    question: Can I look up a single return form by its ID?
  - id: putApiV2AvafileformsById
    intent: Update an AvaFile form
    question: How do I change the details of an existing return form?
  phrasing_ops: 5
  slug: avalara-avafileforms-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Submit and manage batch transaction processing
  name: Avalara Batches API
  phrasing_intents:
  - id: listBatches
    intent: List import batches for a company
    question: Which batch imports have been run for my company?
  - id: createBatch
    intent: Create a new batch for a company
    question: Can I create a batch to process records in bulk for my company?
  - id: postApiV2CompaniesByCompanyIdBatchesByIdCancel
    intent: Cancel an in-progress batch
    question: How do I stop a JSON batch that is still waiting or processing?
  - id: postApiV2CompaniesByCompanyIdBatchesTransactions
    intent: Queue a batch of transactions
    question: How do I submit a large set of transactions to be processed in the background?
  - id: deleteApiV2CompaniesByCompanyIdBatchesById
    intent: Delete a batch
    question: Does deleting a batch also delete the transactions it imported?
  - id: getApiV2CompaniesByCompanyIdBatchesById
    intent: Check a batch's status and results
    question: Has my batch finished processing yet?
  - id: getApiV2CompaniesByCompanyIdBatchesByBatchIdFilesByIdAttachment
    intent: Download a batch file
    question: How do I download the file attached to a batch?
  - id: getApiV2Batches
    intent: Search batches across all companies
    question: Which batches have run across every company in my account?
  phrasing_ops: 8
  slug: avalara-batches-api
- baseURL: https://exciseapi.avalara.com/api/v1
  baseurl_source: spec
  description: Manage business entity records
  name: Avalara Business Entities API
  phrasing_intents:
  - id: listBusinessEntities
    intent: List excise business entities
    question: Which business entities are set up in my excise account?
  - id: createBusinessEntity
    intent: Create an excise business entity
    question: Can I add a new business entity with its federal ID number?
  - id: getBusinessEntity
    intent: Get a business entity by ID
    question: Can I look up one business entity's address and federal ID?
  - id: updateBusinessEntity
    intent: Update a business entity
    question: Can I change the address on an existing business entity?
  - id: deleteBusinessEntity
    intent: Delete a business entity
    question: Can I permanently remove a business entity I no longer trade with?
  phrasing_ops: 5
  slug: avalara-business-entities-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The CertExpressInvites API from Avalara — 3 operation(s) for certexpressinvites.
  name: Avalara CertExpressInvites API
  phrasing_intents:
  - id: postApiV2CompaniesByCompanyIdCustomersByCustomerCodeCertexpressinvites
    intent: Invite a customer to upload exemption certificates
    question: How do I invite a customer to self-report their exemption certificate?
  - id: getApiV2CompaniesByCompanyIdCustomersByCustomerCodeCertexpressinvitesById
    intent: Get a customer's CertExpress invitation
    question: Can I check on an invitation I already sent to one customer?
  - id: getApiV2CompaniesByCompanyIdCertexpressinvites
    intent: List a company's CertExpress invitations
    question: Which certificate invitations has my company sent to customers?
  phrasing_ops: 3
  slug: avalara-certexpressinvites-api
- baseURL: https://api.avalara.com/classification/v1
  baseurl_source: spec
  description: Classify products into HS Codes and tax codes
  name: Avalara Classification API
  phrasing_intents:
  - id: classifyProduct
    intent: Classify a product into HS and tax codes
    question: What HS code and tax code should I use for a product shipping to Canada?
  - id: classifyBatch
    intent: Classify many products in one request
    question: Can I classify a whole product list at once instead of one by one?
  - id: getHSCode
    intent: Look up an HS code
    question: What does HS code 6109.10 cover?
  - id: getHSCodeHierarchy
    intent: Get the chapter-to-tariff hierarchy of an HS code
    question: Which chapter and heading does an HS code sit under?
  phrasing_ops: 4
  slug: avalara-classification-api
- baseURL: https://api.avalara.com/classification/v2
  baseurl_source: spec
  description: Submit and manage product classification requests
  name: Avalara Classification Requests API
  phrasing_intents:
  - id: createClassificationRequest
    intent: Submit products for HS code classification
    question: How do I send a set of products off to be classified with HS codes?
  - id: listClassificationRequests
    intent: List classification requests
    question: Which of my product classification requests are still pending?
  - id: getClassificationRequest
    intent: Check a classification request status
    question: Has my classification request finished yet?
  phrasing_ops: 3
  slug: avalara-classification-requests-api
- baseURL: https://communicationsua.avalara.net
  baseurl_source: spec
  description: Manage tax profiles, exemptions, and overrides
  name: Avalara Customization API
  phrasing_intents:
  - id: getProfiles
    intent: List communications tax profiles
    question: Which custom tax profiles are configured for my communications tax account?
  - id: createProfile
    intent: Create a communications tax profile
    question: Can I create a tax profile with custom bundles and overrides?
  - id: getExclusions
    intent: List tax exclusions
    question: Which tax exclusions have I configured?
  - id: createExclusion
    intent: Create a tax exclusion
    question: Can I exclude a jurisdiction's tax from my communications tax calculations?
  phrasing_ops: 4
  slug: avalara-customization-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Query tax content definitions, rates, and jurisdictions
  name: Avalara Definitions API
  phrasing_intents:
  - id: listTaxCodes
    intent: List tax codes
    question: What tax code should I assign to digital goods?
  - id: listNexusByCountry
    intent: List nexus options for a country
    question: Which jurisdictions can I declare nexus in for a given country?
  - id: listJurisdictions
    intent: List tax jurisdictions
    question: What tax jurisdictions does the system know about?
  - id: listCountries
    intent: List supported countries
    question: Which countries does AvaTax support?
  - id: listEntityUseCodes
    intent: List entity use codes for exemptions
    question: Which entity use code marks a buyer as a nonprofit or government?
  - id: getApiV2DefinitionsCrossborderByCountryByHsCodeHierarchy
    intent: Trace an HS code up its tariff hierarchy
    question: What section, chapter and heading does a given HS code sit under?
  - id: getApiV2DefinitionsFilingcalendarsLoginverifiersByForm
    intent: Check if one tax form supports login verification
    question: Does a specific tax form let me verify my state portal login automatically?
  - id: getApiV2DefinitionsListallmarketplacelocations
    intent: List every marketplace location
    question: What is the complete set of marketplace locations on record?
  phrasing_ops: 73
  slug: avalara-definitions-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The DistanceThresholds API from Avalara — 3 operation(s) for distancethresholds.
  name: Avalara DistanceThresholds API
  phrasing_intents:
  - id: postApiV2CompaniesByCompanyIdDistancethresholds
    intent: Create distance thresholds
    question: How do I record that my company is distance selling into another country?
  - id: getApiV2CompaniesByCompanyIdDistancethresholds
    intent: List a company's distance thresholds
    question: Which distance thresholds are set up for my company?
  - id: deleteApiV2CompaniesByCompanyIdDistancethresholdsById
    intent: Delete a distance threshold
    question: How do I remove a distance threshold that no longer applies?
  - id: getApiV2CompaniesByCompanyIdDistancethresholdsById
    intent: Get one distance threshold
    question: Can I look up a single distance threshold by ID?
  - id: putApiV2CompaniesByCompanyIdDistancethresholdsById
    intent: Update a distance threshold
    question: How do I change an existing distance threshold?
  - id: getApiV2Distancethresholds
    intent: Query distance thresholds across my account
    question: Can I search distance thresholds across all my companies?
  phrasing_ops: 6
  slug: avalara-distancethresholds-api
- baseURL: https://api.avalara.com/einvoicing/v1
  baseurl_source: spec
  description: Submit and manage e-invoice documents
  name: Avalara Documents API
  phrasing_intents:
  - id: submitDocument
    intent: Submit an e-invoice document
    question: How do I send an electronic invoice to the tax authority?
  - id: listDocuments
    intent: List submitted e-invoice documents
    question: Which e-invoices did I submit last month?
  - id: getDocument
    intent: Retrieve a submitted e-invoice document
    question: Can I see the full details of an e-invoice I submitted?
  - id: getDocumentStatus
    intent: Check an e-invoice processing status
    question: Was my e-invoice accepted or is it still processing?
  phrasing_ops: 4
  slug: avalara-documents-api
- baseURL: https://api.certcapture.com/v2
  baseurl_source: spec
  description: eCommerce token generation for certificate collection
  name: Avalara eCommerce API
  phrasing_intents:
  - id: generateEcommerceToken
    intent: Generate a checkout certificate widget token
    question: How do I embed the certificate collection widget in my checkout?
  phrasing_ops: 1
  slug: avalara-ecommerce-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The ECommerceToken API from Avalara — 1 operation(s) for ecommercetoken.
  name: Avalara ECommerceToken API
  phrasing_intents:
  - id: postApiV2CompaniesByCompanyIdEcommercetokens
    intent: Create a CertCapture eCommerce token
    question: What do I need to launch the CertCapture eCommerce plugin for a customer?
  - id: putApiV2CompaniesByCompanyIdEcommercetokens
    intent: Refresh an expiring eCommerce token
    question: How do I extend a CertCapture eCommerce token before it expires?
  phrasing_ops: 2
  slug: avalara-ecommercetoken-api
- baseURL: https://avataxbr-sandbox.avalarabrasil.com.br/v3
  baseurl_source: spec
  description: Issue and manage electronic fiscal documents
  name: Avalara Electronic Invoices API
  phrasing_intents:
  - id: createInvoice
    intent: Issue a Brazilian electronic invoice
    question: How do I issue an NF-e to SEFAZ?
  - id: listInvoices
    intent: List Brazilian electronic invoices
    question: Which NF-e invoices did I issue this month?
  - id: getInvoice
    intent: Get an electronic invoice
    question: Can I check whether a specific NF-e was authorized?
  - id: cancelInvoice
    intent: Cancel an authorized electronic invoice
    question: Can I cancel an NF-e that was already authorized?
  phrasing_ops: 4
  slug: avalara-electronic-invoices-api
- baseURL: https://api.avalara.com/1099/v1
  baseurl_source: spec
  description: E-file forms with the IRS
  name: Avalara Filing API
  phrasing_intents:
  - id: submitFiling
    intent: E-file forms with the IRS
    question: How do I e-file my completed 1099s with the IRS?
  - id: getFilingStatus
    intent: Check an IRS e-filing status
    question: Has the IRS accepted my e-filing yet?
  phrasing_ops: 2
  slug: avalara-filing-api
- baseURL: https://api.avalara.com/vat-reporting/v1
  baseurl_source: spec
  description: Manage VAT filing obligations and calendars
  name: Avalara Filing Calendar API
  phrasing_intents:
  - id: listFilingCalendars
    intent: List filing due dates and obligations
    question: When are my VAT returns due in each jurisdiction?
  phrasing_ops: 1
  slug: avalara-filing-calendar-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The FirmClientLinkages API from Avalara — 7 operation(s) for firmclientlinkages.
  name: Avalara FirmClientLinkages API
  phrasing_intents:
  - id: postApiV2FirmclientlinkagesByIdApprove
    intent: Approve a firm's link request
    question: How does a client account accept a firm's request to link?
  - id: postApiV2FirmclientlinkagesCreateandlinkclient
    intent: Create and link a new firm client account
    question: Can a firm create an account for a client it manages returns for?
  - id: postApiV2Firmclientlinkages
    intent: Request a link to an existing client
    question: How does a firm ask to link with an existing client account?
  - id: getApiV2Firmclientlinkages
    intent: List firm-client linkages
    question: Which firms or clients is my account linked to?
  - id: deleteApiV2FirmclientlinkagesById
    intent: Delete a firm-client linkage
    question: How does a firm remove a link to a client entirely?
  - id: getApiV2FirmclientlinkagesById
    intent: Get one firm-client linkage
    question: What is the status of a specific firm-client linkage?
  - id: postApiV2FirmclientlinkagesByIdReject
    intent: Reject a firm's link request
    question: How does a client decline a firm's link request?
  - id: postApiV2FirmclientlinkagesByIdReset
    intent: Reset a firm's link request
    question: Can a firm admin restart a linkage request it created earlier?
  phrasing_ops: 9
  slug: avalara-firmclientlinkages-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Free tax rate lookup endpoints
  name: Avalara Free API
  phrasing_intents:
  - id: taxRatesByAddress
    intent: Look up free tax rates by street address
    question: What is the combined sales tax rate at a specific street address?
  - id: taxRatesByPostalCode
    intent: Look up free tax rates by postal code
    question: What is the estimated sales tax rate for a ZIP code?
  - id: postApiV2AccountsFreetrialsRequest
    intent: Request a free AvaTax trial account
    question: How do I sign up for a free AvaTax trial account?
  phrasing_ops: 3
  slug: avalara-free-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The FundingRequests API from Avalara — 2 operation(s) for fundingrequests.
  name: Avalara FundingRequests API
  phrasing_intents:
  - id: getApiV2FundingrequestsByIdWidget
    intent: Get the funding setup widget
    question: How do I embed the funding setup form in my application?
  - id: getApiV2FundingrequestsById
    intent: Check a funding request's status
    question: Has my funding setup request been approved yet?
  phrasing_ops: 2
  slug: avalara-fundingrequests-api
- baseURL: https://communicationsua.avalara.net
  baseurl_source: spec
  description: Determine tax jurisdictions from addresses
  name: Avalara Geocoding API
  phrasing_intents:
  - id: geocode
    intent: Geocode an address to a tax jurisdiction
    question: What PCode and FIPS code apply to a service address?
  phrasing_ops: 1
  slug: avalara-geocoding-api
- baseURL: https://api.avalara.com/classification/v2
  baseurl_source: spec
  description: Retrieve HS Code classification results
  name: Avalara HS Codes API
  phrasing_intents:
  - id: getClassificationResults
    intent: Get results of a classification request
    question: Which HS codes were assigned in my completed classification request?
  - id: getHSCodeDetails
    intent: Get details of an HS code
    question: What does a particular HS code describe?
  phrasing_ops: 2
  slug: avalara-hs-codes-api
- baseURL: https://api.avalara.com/einvoicing/v1
  baseurl_source: spec
  description: Interoperability and network exchange
  name: Avalara Interop API
  phrasing_intents:
  - id: submitInteropDocument
    intent: Send a document over the Peppol network
    question: How do I deliver an invoice to a recipient over Peppol?
  phrasing_ops: 1
  slug: avalara-interop-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Manage product items and their tax classification
  name: Avalara Items API
  phrasing_intents:
  - id: queryItems
    intent: List a company's items
    question: Which products and items are catalogued under my company?
  - id: createItems
    intent: Add items to a company catalog
    question: Can I add products to my company's item catalog?
  - id: deleteApiV2CompaniesByCompanyIdItemsByItemIdClassifications
    intent: Remove all classifications from an item
    question: Can I wipe every classification off an item in one call?
  - id: postApiV2CompaniesByCompanyIdItemsByItemIdClassifications
    intent: Add tax system classifications to an item
    question: How do I give an item a product code for another tax system?
  - id: getApiV2CompaniesByCompanyIdItemsByItemIdClassifications
    intent: List an item's tax system classifications
    question: Which tax system classifications are attached to one of my items?
  - id: deleteApiV2CompaniesByCompanyIdItemsByItemIdParameters
    intent: Remove all parameters from an item
    question: Can I strip every tax-affecting parameter off an item at once?
  - id: postApiV2CompaniesByCompanyIdItemsByItemIdParameters
    intent: Add tax-affecting parameters to an item
    question: How do I record an item's grade or size so it changes the tax it gets?
  - id: getApiV2CompaniesByCompanyIdItemsByItemIdParameters
    intent: List an item's tax-affecting parameters
    question: Which tax-affecting properties like grade or measurement are set on an item?
  phrasing_ops: 32
  slug: avalara-items-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The JurisdictionOverrides API from Avalara — 3 operation(s) for jurisdictionoverrides.
  name: Avalara JurisdictionOverrides API
  phrasing_intents:
  - id: postApiV2AccountsByAccountIdJurisdictionoverrides
    intent: Create jurisdiction overrides
    question: How do I force an address on a boundary into a specific taxing jurisdiction?
  - id: getApiV2AccountsByAccountIdJurisdictionoverrides
    intent: List an account's jurisdiction overrides
    question: Which addresses have a jurisdiction override on my account?
  - id: deleteApiV2AccountsByAccountIdJurisdictionoverridesById
    intent: Delete a jurisdiction override
    question: How do I remove a jurisdiction override so normal boundaries apply again?
  - id: getApiV2AccountsByAccountIdJurisdictionoverridesById
    intent: Get one jurisdiction override
    question: Can I look up a single jurisdiction override by ID?
  - id: putApiV2AccountsByAccountIdJurisdictionoverridesById
    intent: Update a jurisdiction override
    question: How do I change the jurisdiction an existing override points to?
  - id: getApiV2Jurisdictionoverrides
    intent: Query jurisdiction overrides across companies
    question: Can I search jurisdiction overrides across all my companies?
  phrasing_ops: 6
  slug: avalara-jurisdictionoverrides-api
- baseURL: https://exciseapi.avalara.com/api/v1
  baseurl_source: spec
  description: Manage excise licenses
  name: Avalara Licenses API
  phrasing_intents:
  - id: listLicenses
    intent: List excise licenses
    question: Which excise licenses do I hold on file?
  phrasing_ops: 1
  slug: avalara-licenses-api
- baseURL: https://communicationsua.avalara.net
  baseurl_source: spec
  description: Look up service and transaction type information
  name: Avalara Lookup API
  phrasing_intents:
  - id: getPCodeInfo
    intent: Look up a PCode jurisdiction
    question: Which jurisdiction does a given PCode represent?
  - id: getTransactionServicePairs
    intent: List valid transaction/service type pairs
    question: Which transaction type and service type combinations are valid for tax calculation?
  - id: getTaxTypeInfo
    intent: Get details of a tax type
    question: What does a specific communications tax type ID mean?
  - id: getServiceInfo
    intent: Get Communications API version and status
    question: What version of the Communications tax API am I calling?
  phrasing_ops: 4
  slug: avalara-lookup-api
- baseURL: https://api.avalara.com/einvoicing/v1
  baseurl_source: spec
  description: Query e-invoicing mandate definitions
  name: Avalara Mandates API
  phrasing_intents:
  - id: listMandates
    intent: List e-invoicing mandates
    question: Which countries have e-invoicing mandates I must comply with?
  phrasing_ops: 1
  slug: avalara-mandates-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Multi-document transaction management
  name: Avalara MultiDocument API
  phrasing_intents:
  - id: createMultiDocumentTransaction
    intent: Create a multi-company transaction
    question: How do I calculate tax on a sale that spans several companies?
  - id: postApiV2TransactionsMultidocumentByCodeTypeByTypeAdjust
    intent: Adjust a MultiDocument transaction
    question: How do I change a MultiDocument transaction after it was recorded?
  - id: getApiV2TransactionsMultidocumentByCodeTypeByTypeAudit
    intent: Audit a MultiDocument transaction
    question: Can I see the original API request and response behind a MultiDocument transaction?
  - id: postApiV2TransactionsMultidocumentCommit
    intent: Commit a MultiDocument transaction
    question: How do I mark a MultiDocument transaction as committed so it gets reported?
  - id: postApiV2TransactionsMultidocument
    intent: Record a marketplace MultiDocument transaction
    question: How do I record one sale where several marketplace vendors each sell part of the order?
  - id: getApiV2TransactionsMultidocument
    intent: List MultiDocument transactions in the account
    question: Which MultiDocument transactions have been recorded in my account?
  - id: getApiV2TransactionsMultidocumentByCodeTypeByType
    intent: Retrieve a MultiDocument transaction by code
    question: Can I look up the current version of a MultiDocument transaction by its code and type?
  - id: getApiV2TransactionsMultidocumentById
    intent: Retrieve a MultiDocument transaction by ID
    question: Can I fetch one exact MultiDocument transaction by its unique numeric ID?
  phrasing_ops: 11
  slug: avalara-multidocument-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Manage tax nexus declarations for companies
  name: Avalara Nexus API
  phrasing_intents:
  - id: listNexusByCompany
    intent: List a company's nexus declarations
    question: Which states have I declared nexus in?
  - id: createNexus
    intent: Declare nexus for a company
    question: How do I declare that my company has nexus in a new state?
  - id: postApiV2CompaniesByCompanyIdNexusByNexusIdParameters
    intent: Add parameters to a nexus
    question: How do I flag a nexus as a remote seller with a parameter?
  - id: deleteApiV2CompaniesByCompanyIdNexusByNexusIdParameters
    intent: Remove every parameter from a nexus
    question: How do I clear all the parameters off a nexus in one call?
  - id: getApiV2CompaniesByCompanyIdNexusByNexusIdParameters
    intent: List the parameters set on a nexus
    question: Which tax-affecting parameters, like remote seller status, are attached to my nexus?
  - id: postApiV2CompaniesByCompanyIdNexusByaddress
    intent: Declare nexus for the jurisdictions at an address
    question: Can AvaTax work out and declare every nexus that applies to a street address?
  - id: deleteApiV2CompaniesByCompanyIdNexusById
    intent: Delete a nexus declaration
    question: How do I remove a nexus I declared by mistake?
  - id: getApiV2CompaniesByCompanyIdNexusById
    intent: Retrieve a single nexus declaration
    question: What are the details of one specific nexus declaration?
  phrasing_ops: 15
  slug: avalara-nexus-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The Notices API from Avalara — 4 operation(s) for notices.
  name: Avalara Notices API
  phrasing_intents:
  - id: postApiV2NoticesResponsibilities
    intent: Create a notice responsibility type
    question: How do I add a new responsibility category for tax notices?
  - id: postApiV2NoticesRootcauses
    intent: Create a notice root cause type
    question: How do I add a new root cause category for tax notices?
  - id: deleteApiV2NoticesResponsibilitiesByResponsibilityId
    intent: Delete a notice responsibility type
    question: Can I remove a notice responsibility category I no longer use?
  - id: deleteApiV2NoticesRootcausesByRootCauseId
    intent: Delete a notice root cause type
    question: Can I remove a notice root cause category?
  phrasing_ops: 4
  slug: avalara-notices-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The Notifications API from Avalara — 3 operation(s) for notifications.
  name: Avalara Notifications API
  phrasing_intents:
  - id: putApiV2NotificationsByIdDismiss
    intent: Dismiss a notification
    question: How do I dismiss a notification once I've dealt with it?
  - id: getApiV2NotificationsById
    intent: Get one notification
    question: Can I read the full details of a single notification?
  - id: getApiV2Notifications
    intent: List my notifications
    question: What notifications has Avalara sent me?
  phrasing_ops: 3
  slug: avalara-notifications-api
- baseURL: https://api.avalara.com/mylodgetax/v1
  baseurl_source: spec
  description: View filing obligations and tax responsibilities
  name: Avalara Obligations API
  phrasing_intents:
  - id: getPropertyObligations
    intent: Get tax filing obligations for a rental property
    question: Which lodging taxes do I have to file for my short-term rental?
  phrasing_ops: 1
  slug: avalara-obligations-api
- baseURL: https://api.avalara.com/vat-reporting/v1
  baseurl_source: spec
  description: Onboard companies for VAT reporting
  name: Avalara Onboarding API
  phrasing_intents:
  - id: onboardCompany
    intent: Onboard a company for VAT reporting
    question: How do I start VAT reporting for my company in new countries?
  phrasing_ops: 1
  slug: avalara-onboarding-api
- baseURL: https://api.avalara.com/business/v1
  baseurl_source: spec
  description: Create and manage sales orders for Avalara services
  name: Avalara Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place a sales order for Avalara products
    question: Can I place an order for Avalara services on behalf of a customer account?
  - id: getOrder
    intent: Get a sales order
    question: Can I check the details of a sales order I placed?
  phrasing_ops: 2
  slug: avalara-orders-api
- baseURL: https://exciseapi.avalara.com/api/v1
  baseurl_source: spec
  description: Manage product registrations
  name: Avalara Products API
  phrasing_intents:
  - id: listProducts
    intent: List registered excise products
    question: Which products are registered in my excise tax setup?
  phrasing_ops: 1
  slug: avalara-products-api
- baseURL: https://api.avalara.com/mylodgetax/v1
  baseurl_source: spec
  description: Manage rental property registrations
  name: Avalara Properties API
  phrasing_intents:
  - id: listProperties
    intent: List registered rental properties
    question: Which short-term rental properties have I registered?
  - id: registerProperty
    intent: Register a short-term rental property
    question: How do I register a vacation rental for lodging tax compliance?
  phrasing_ops: 2
  slug: avalara-properties-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The Provisioning API from Avalara — 2 operation(s) for provisioning.
  name: Avalara Provisioning API
  phrasing_intents:
  - id: postApiV2AccountsRequest
    intent: Provision a new customer account as a partner
    question: As a referral partner, how do I create an account for a new customer?
  - id: postApiV2AccountsByIdEntitlementsByOffer
    intent: Add an entitlement to a customer account
    question: Can a partner add a new offer to an existing customer's account?
  phrasing_ops: 2
  slug: avalara-provisioning-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The Registrar API from Avalara — 8 operation(s) for registrar.
  name: Avalara Registrar API
  phrasing_intents:
  - id: deleteApiV2AccountsById
    intent: Delete an account and everything in it
    question: What gets removed when a whole account is deleted?
  - id: putApiV2AccountsById
    intent: Update an account as registrar
    question: How does a registrar admin replace an account's details?
  - id: postApiV2Accounts
    intent: Create an account as registrar
    question: How does a registrar admin create a new account?
  - id: deleteApiV2NotificationsById
    intent: Delete a notification
    question: How do I permanently remove a notification?
  - id: putApiV2NotificationsById
    intent: Replace a notification
    question: Can an admin rewrite a notification that was already posted?
  - id: postApiV2Notifications
    intent: Create a notification
    question: How do I post a new notification to users?
  - id: postApiV2AccountsByAccountIdSubscriptions
    intent: Add subscriptions to an account
    question: How does a registrar attach a licensed service to an account?
  - id: deleteApiV2AccountsByAccountIdSubscriptionsById
    intent: Delete an account subscription
    question: How do I remove a service subscription from an account?
  phrasing_ops: 11
  slug: avalara-registrar-api
- baseURL: https://api.avalara.com/activation/v1
  baseurl_source: spec
  description: Manage partner registrations
  name: Avalara Registrations API
  phrasing_intents:
  - id: listRegistrations
    intent: List partner registrations
    question: Which registrations have I created as a partner?
  - id: getRegistration
    intent: Get a registration
    question: Can I check the details of a single registration?
  phrasing_ops: 2
  slug: avalara-registrations-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Generate and retrieve tax reports
  name: Avalara Reports API
  phrasing_intents:
  - id: listReports
    intent: List a company's reports
    question: Which reports have been generated for my company?
  - id: getReport
    intent: Retrieve a report
    question: Can I fetch one report by its ID?
  - id: getApiV2ReportsByIdAttachment
    intent: Download a finished report file
    question: How do I download the file for a report that has finished running?
  - id: postApiV2CompaniesByCompanyIdReportsExportdocumentlineInitiate
    intent: Start a document line export report
    question: Can I export every transaction line for a company as a report?
  - id: getApiV2Reports
    intent: List all report tasks on my account
    question: Which report tasks are running or finished across my whole account?
  phrasing_ops: 5
  slug: avalara-reports-api
- baseURL: https://api.avalara.com/vat-reporting/v1
  baseurl_source: spec
  description: Manage and file VAT returns
  name: Avalara Returns API
  phrasing_intents:
  - id: listReturns
    intent: List VAT returns
    question: Which VAT returns are still waiting to be filed?
  - id: getReturn
    intent: Get a VAT return
    question: Can I review a VAT return before it is filed?
  - id: submitReturn
    intent: File a VAT return with the tax authority
    question: How do I file a finalized VAT return with the tax authority?
  phrasing_ops: 3
  slug: avalara-returns-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Manage company settings
  name: Avalara Settings API
  phrasing_intents:
  - id: listSettings
    intent: List a company's settings
    question: Which custom settings are stored on my company?
  - id: postApiV2CompaniesByCompanyIdSettings
    intent: Create company settings
    question: How do I store preference data for my integration on a company?
  - id: deleteApiV2CompaniesByCompanyIdSettingsById
    intent: Delete a company setting
    question: How do I remove a setting my connector no longer needs?
  - id: getApiV2CompaniesByCompanyIdSettingsById
    intent: Retrieve a single company setting
    question: Can I fetch one stored setting by its ID?
  - id: putApiV2CompaniesByCompanyIdSettingsById
    intent: Update a company setting
    question: How do I change the value of a stored company setting?
  - id: getApiV2Settings
    intent: Search settings across all companies
    question: Which settings are stored across every company in my account?
  phrasing_ops: 6
  slug: avalara-settings-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Query account subscriptions
  name: Avalara Subscriptions API
  phrasing_intents:
  - id: listSubscriptionsByAccount
    intent: List an account's subscriptions
    question: Which services is a given account subscribed to?
  - id: getApiV2AccountsByAccountIdSubscriptions
    intent: List an account's licensed Avalara services
    question: What licensed services are attached to an account by its accountId?
  - id: getApiV2AccountsByAccountIdSubscriptionsById
    intent: Get one subscription on an account
    question: Can I look up a single subscription on an account?
  - id: getApiV2Subscriptions
    intent: Query subscriptions across all accounts
    question: Can I search subscriptions across every account I can see?
  phrasing_ops: 4
  slug: avalara-subscriptions-api
- baseURL: https://exciseapi.avalara.com/api/v1
  baseurl_source: spec
  description: Calculate excise taxes on transactions
  name: Avalara Tax Determination API
  phrasing_intents:
  - id: calculateExciseTax
    intent: Calculate excise taxes on a transaction
    question: How much fuel excise tax applies to a shipment between two states?
  phrasing_ops: 1
  slug: avalara-tax-determination-api
- baseURL: https://api.avalara.com/mylodgetax/v1
  baseurl_source: spec
  description: Look up lodging tax rates by location
  name: Avalara Tax Rates API
  phrasing_intents:
  - id: getLodgingTaxRates
    intent: Get lodging tax rates for a property
    question: What occupancy tax rate applies to my short-term rental?
  phrasing_ops: 1
  slug: avalara-tax-rates-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The TaxContent API from Avalara — 5 operation(s) for taxcontent.
  name: Avalara TaxContent API
  phrasing_intents:
  - id: postApiV2PointofsaledataBuild
    intent: Build a point-of-sale tax content file
    question: How do I generate a tax content file for my retail point-of-sale system?
  - id: getApiV2CompaniesByCompanyIdLocationsByIdPointofsaledata
    intent: Build a tax content file for one store location
    question: Can I download point-of-sale tax data for just one store location?
  - id: getApiV2TaxratesbyzipcodeDownloadByDate
    intent: Download US ZIP code tax rates as CSV
    question: Where can I get a CSV of sales tax rates for every US five-digit ZIP code?
  - id: getApiV2TaxratesByaddress
    intent: Look up free tax rates by street address
    question: What is the combined sales tax rate at a specific street address?
  - id: getApiV2TaxratesBypostalcode
    intent: Look up free tax rates by postal code
    question: What is the estimated sales tax rate for a ZIP code?
  phrasing_ops: 5
  slug: avalara-taxcontent-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The Upcs API from Avalara — 3 operation(s) for upcs.
  name: Avalara Upcs API
  phrasing_intents:
  - id: postApiV2CompaniesByCompanyIdUpcs
    intent: Add UPC codes to a company
    question: How do I map a product's UPC to a tax code?
  - id: getApiV2CompaniesByCompanyIdUpcs
    intent: List a company's UPC codes
    question: Which UPC codes are mapped to tax codes for my company?
  - id: deleteApiV2CompaniesByCompanyIdUpcsById
    intent: Delete a UPC record
    question: How do I remove a UPC from my company's catalog?
  - id: getApiV2CompaniesByCompanyIdUpcsById
    intent: Get one UPC record
    question: Can I look up a single UPC record by ID?
  - id: putApiV2CompaniesByCompanyIdUpcsById
    intent: Update a UPC record
    question: How do I change the tax code a UPC maps to?
  - id: getApiV2Upcs
    intent: Query UPCs across all companies
    question: Can I search UPC codes across every company?
  phrasing_ops: 6
  slug: avalara-upcs-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The UserDefinedFields API from Avalara — 2 operation(s) for userdefinedfields.
  name: Avalara UserDefinedFields API
  phrasing_intents:
  - id: deleteApiV2CompaniesByCompanyIdUserdefinedfieldsById
    intent: Delete a user defined field
    question: How do I remove a custom user defined field from a company?
  - id: getApiV2CompaniesByCompanyIdUserdefinedfields
    intent: List a company's user defined fields
    question: Which custom user defined fields does my company have?
  - id: postApiV2CompaniesByCompanyIdUserdefinedfields
    intent: Update a company's user defined field
    question: How do I change a user defined field on a company?
  phrasing_ops: 3
  slug: avalara-userdefinedfields-api
- baseURL_template: http://{{baseurl}}
  baseurl_source: spec_template
  description: The Users API from Avalara — 5 operation(s) for users.
  name: Avalara Users API
  phrasing_intents:
  - id: putApiV2Passwords
    intent: Change my own password
    question: How do I change my password through the API?
  - id: postApiV2AccountsByAccountIdUsers
    intent: Invite new users to an account
    question: How do I add a team member to my account?
  - id: getApiV2AccountsByAccountIdUsers
    intent: List users on an account
    question: Who has access to a given account?
  - id: deleteApiV2AccountsByAccountIdUsersById
    intent: Delete a user
    question: How do I remove someone's access to my account?
  - id: getApiV2AccountsByAccountIdUsersById
    intent: Get one user
    question: Can I look up a single user's details?
  - id: putApiV2AccountsByAccountIdUsersById
    intent: Update a user
    question: How do I change a user's role or contact details?
  - id: getApiV2AccountsByAccountIdUsersByIdEntitlements
    intent: Get a user's entitlements
    question: Which API calls and companies is a user allowed to use?
  - id: getApiV2Users
    intent: Query users across all accounts
    question: Can I search users across every account I can see?
  phrasing_ops: 8
  slug: avalara-users-api
- baseURL: https://rest.avatax.com
  baseurl_source: spec
  description: Utility endpoints including ping and health checks
  name: Avalara Utilities API
  phrasing_intents:
  - id: ping
    intent: Test connectivity and credentials
    question: Are my AvaTax credentials working?
  - id: listMySubscriptions
    intent: List my account's subscriptions
    question: Which services does my own account subscribe to?
  - id: getApiV2UtilitiesSubscriptionsByServiceTypeId
    intent: Check if my account has one service
    question: Is a specific service enabled for my own account?
  phrasing_ops: 3
  slug: avalara-utilities-api
- baseURL: https://api.avalara.com/1099/v1
  baseurl_source: spec
  description: Collect and manage W-9 forms
  name: Avalara W-9 Forms API
  phrasing_intents:
  - id: createW9Request
    intent: Request a W-9 from a payee
    question: How do I ask a contractor to fill out a W-9 electronically?
  - id: listW9Requests
    intent: List W-9 collection requests
    question: Which vendors haven't returned their W-9 yet?
  - id: getW9
    intent: Get a completed W-9
    question: Can I view the taxpayer information on a completed W-9?
  phrasing_ops: 3
  slug: avalara-w-9-forms-api
- baseURL: /
  baseurl_source: spec
  description: The Age Verification API from Avalara — 1 operation(s) for age verification.
  name: Avalara Age Verification API
  phrasing_intents:
  - id: verifyAge
    intent: Verify a buyer meets the legal drinking age
    question: Can I confirm a customer is over the legal drinking age before shipping alcohol?
  phrasing_ops: 1
  slug: avalara-age-verification-api
- baseURL: /
  baseurl_source: spec
  description: The Shipping Verification API from Avalara — 3 operation(s) for shipping verification.
  name: Avalara Shipping Verification API
  phrasing_intents:
  - id: deregisterShipment
    intent: Deregister a shipment
    question: Can I remove a transaction from shipping regulation volume tracking?
  - id: registerShipment
    intent: Register a shipment for multi-transaction rules
    question: How do I make a transaction count toward shipping limits that span multiple orders?
  - id: registerShipmentIfCompliant
    intent: Register a shipment only if compliant
    question: Can I check compliance and register a shipment in one step?
  - id: verifyShipment
    intent: Check a shipment against DTC shipping rules
    question: Can I ship this wine order direct to the consumer in their state?
  phrasing_ops: 4
  slug: avalara-shipping-verification-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: Manage AvaTax accounts and license keys
  name: Avalara Accounts API
  phrasing_intents:
  - id: getAccount
    intent: Retrieve an AvaTax account by ID
    question: Can I look up an AvaTax account by its numeric account ID?
  - id: queryAccounts
    intent: List all AvaTax accounts
    question: Which AvaTax accounts can my credentials see?
  - id: postApiV2AccountsByIdResetlicensekey
    intent: Reset an account's license key
    question: How do I generate a fresh license key if my old one leaked?
  - id: postApiV2AccountsByIdActivate
    intent: Activate an account
    question: How do I activate a new AvaTax account after signing up?
  - id: getApiV2AccountsByIdAudit
    intent: Review an account's error audit trail
    question: Can I see which API calls against my account returned errors?
  - id: postApiV2AccountsByIdLicensekey
    intent: Create a named license key
    question: Can I create a separate license key for each of my integrations?
  - id: deleteApiV2AccountsByIdLicensekeyByLicensekeyname
    intent: Delete a named license key
    question: How do I revoke a license key an old integration was using?
  - id: getApiV2AccountsByIdLicensekeyByLicensekeyname
    intent: Retrieve a license key by name
    question: Can I look up the details of one license key by its name?
  phrasing_ops: 13
  slug: avalara-accounts-api
- baseURL: https://api.certcapture.com/v2
  baseurl_source: declared
  description: Token management and authentication
  name: Avalara Authentication API
  phrasing_intents:
  - id: getAuthToken
    intent: Get an API token with username and password
    question: Can I get an API token using just my username and password?
  - id: getToken
    intent: Obtain an OAuth 2.0 access token
    question: How do I get an OAuth access token with client credentials?
  - id: authorize
    intent: Start the OAuth authorization code login
    question: What URL do I send users to so they can log in and authorize my app?
  - id: revokeToken
    intent: Revoke an access or refresh token
    question: Can I invalidate a refresh token that may have leaked?
  phrasing_ops: 4
  slug: avalara-authentication-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: Manage exemption certificates and CertExpress invitations
  name: Avalara Certificates API
  phrasing_intents:
  - id: queryCertificates
    intent: List a company's exemption certificates
    question: Which exemption certificates are stored under my AvaTax company?
  - id: createCertificate
    intent: Create a certificate under an AvaTax company
    question: Can I add an exemption certificate directly to a specific AvaTax company?
  - id: deleteApiV2CompaniesByCompanyIdCertificatesById
    intent: Revoke and delete a company's certificate
    question: Can I revoke an exemption certificate in an AvaTax company and delete it?
  - id: getApiV2CompaniesByCompanyIdCertificatesById
    intent: Get a certificate stored under an AvaTax company
    question: Can I retrieve one exemption certificate by ID within a specific AvaTax company?
  - id: putApiV2CompaniesByCompanyIdCertificatesById
    intent: Replace a certificate in an AvaTax company
    question: How do I replace a company-scoped exemption certificate with a corrected version?
  - id: getApiV2CompaniesByCompanyIdCertificatesByIdAttachment
    intent: Download a company certificate image or PDF
    question: Can I get a one-page JPEG preview of a certificate stored in my AvaTax company?
  - id: postApiV2CompaniesByCompanyIdCertificatesByIdAttachment
    intent: Upload an image to a company's certificate
    question: Which file formats can I upload as a certificate image in an AvaTax company?
  - id: getApiV2CompaniesByCompanyIdCertificatesSetup
    intent: Check if certificate storage is set up
    question: Is my company configured to use the exemption certificate store?
  phrasing_ops: 22
  slug: avalara-certificates-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: Manage payer company records
  name: Avalara Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List 1099 payer companies
    question: Which payer companies have I set up for issuing 1099s?
  - id: createCompany
    intent: Create a 1099 payer company
    question: Can I add a new payer company with its EIN for 1099 filing?
  - id: queryCompanies
    intent: List AvaTax companies in my account
    question: Which AvaTax companies exist under my account?
  - id: createCompany
    intent: Create an AvaTax company
    question: Can I create a new legal entity in AvaTax to calculate tax for?
  - id: getCompany
    intent: Retrieve an AvaTax company by ID
    question: Can I fetch an AvaTax company by its numeric ID along with its settings?
  - id: updateCompany
    intent: Update an AvaTax company
    question: Can I change the taxpayer ID on an AvaTax company?
  - id: deleteCompany
    intent: Delete an AvaTax company
    question: Can I delete an AvaTax company I set up for testing?
  - id: initializeCompany
    intent: Set up a company with recommended defaults
    question: How do I quickly set up a new company with default nexus and tax settings?
  phrasing_ops: 27
  slug: avalara-companies-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: Manage company contacts
  name: Avalara Contacts API
  phrasing_intents:
  - id: postApiV2CompaniesByCompanyIdContacts
    intent: Create one or more AvaTax v2 contacts
    question: Can I add several tax filing contacts to a company in a single AvaTax call?
  - id: getApiV2CompaniesByCompanyIdContacts
    intent: List a company's AvaTax v2 contacts
    question: Which tax filing contacts are assigned to a company in the AvaTax v2 API?
  - id: deleteApiV2CompaniesByCompanyIdContactsById
    intent: Delete a contact
    question: How do I remove a person who no longer handles our tax filings?
  - id: getApiV2CompaniesByCompanyIdContactsById
    intent: Retrieve a single contact
    question: Can I look up one company contact by ID?
  - id: putApiV2CompaniesByCompanyIdContactsById
    intent: Update a contact
    question: How do I change a contact's email or phone number?
  - id: getApiV2Contacts
    intent: Search contacts across all companies
    question: Which contacts exist across every company in my account?
  - id: listContacts
    intent: List a company's contacts
    question: Who are the contacts on file for my company?
  - id: createContact
    intent: Add a contact to a company
    question: Can I add a new person as a contact for my company?
  phrasing_ops: 8
  slug: avalara-contacts-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: Manage customer records and their certificate associations
  name: Avalara Customers API
  phrasing_intents:
  - id: queryCustomers
    intent: List an AvaTax company's customers
    question: Which customers are recorded under my AvaTax company?
  - id: createCustomer
    intent: Create a customer under an AvaTax company
    question: Can I add a customer record directly under a specific AvaTax company?
  - id: deleteApiV2CompaniesByCompanyIdCustomersByCustomerCode
    intent: Delete a company customer by customer code
    question: How do I remove a customer from my AvaTax company?
  - id: getApiV2CompaniesByCompanyIdCustomersByCustomerCode
    intent: Retrieve a company customer by customer code
    question: Can I look up a customer in an AvaTax company by their customer code?
  - id: putApiV2CompaniesByCompanyIdCustomersByCustomerCode
    intent: Replace a company customer by customer code
    question: How do I update a customer record I reference by customer code on transactions?
  - id: putApiV2CompaniesByCompanyIdCustomersByCustomerCodeAttributesLink
    intent: Link attributes to a customer
    question: How do I attach behavior-controlling attributes to a customer?
  - id: postApiV2CompaniesByCompanyIdCustomersByCustomerCodeCertificatesLink
    intent: Link exemption certificates to a customer
    question: How do I associate an existing exemption certificate with a customer?
  - id: postApiV2CompaniesByCompanyIdCustomersBilltoByCodeShiptoLink
    intent: Link ship-to customers to a bill-to customer
    question: How do I group ship-to customer records under one billing customer?
  phrasing_ops: 18
  slug: avalara-customers-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: The Data Sources API from Avalara, for data sources.
  name: Avalara Data Sources API
  phrasing_intents:
  - id: postApiV2CompaniesByCompanyIdDatasources
    intent: Create data sources for a company
    question: How do I register a new data source for a company?
  - id: getApiV2CompaniesByCompanyIdDatasources
    intent: List a company's data sources
    question: Which data sources are connected to my company?
  - id: deleteApiV2CompaniesByCompanyIdDatasourcesById
    intent: Delete a company data source
    question: How do I remove a data source from a company?
  - id: getApiV2CompaniesByCompanyIdDatasourcesById
    intent: Get one data source
    question: Can I look up a single data source by its ID?
  - id: putApiV2CompaniesByCompanyIdDatasourcesById
    intent: Update a company data source
    question: How do I change an existing data source's configuration?
  - id: getApiV2Datasources
    intent: Query data sources across all companies
    question: Can I search data sources across every company in my account?
  phrasing_ops: 6
  slug: avalara-data-sources-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: Manage company locations and jurisdictions
  name: Avalara Locations API
  phrasing_intents:
  - id: queryLocations
    intent: List an AvaTax company's locations
    question: Which business locations are set up under my AvaTax company?
  - id: createLocations
    intent: Add locations to an AvaTax company
    question: Can I add a new store location to my AvaTax company?
  - id: postApiV2CompaniesByCompanyIdLocationsByLocationIdParameters
    intent: Add parameters to a location
    question: How do I add a property that changes how a location is taxed?
  - id: getApiV2CompaniesByCompanyIdLocationsByLocationIdParameters
    intent: List the parameters set on a location
    question: Which tax-affecting parameters are attached to one of my locations?
  - id: deleteApiV2CompaniesByCompanyIdLocationsById
    intent: Delete a company location
    question: How do I remove a store location I no longer operate?
  - id: getApiV2CompaniesByCompanyIdLocationsById
    intent: Retrieve a single company location
    question: What address and settings are stored for one of my company's locations?
  - id: putApiV2CompaniesByCompanyIdLocationsById
    intent: Update a company location
    question: How do I change the address of a business location I set up?
  - id: deleteApiV2CompaniesByCompanyIdLocationsByLocationIdParametersById
    intent: Delete one location parameter
    question: How do I remove a single parameter from a location?
  phrasing_ops: 14
  slug: avalara-locations-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: Calculate Brazilian taxes on transactions
  name: Avalara Tax Calculation API
  phrasing_intents:
  - id: calculateTax
    intent: Calculate Brazilian taxes on a transaction
    question: How much ICMS, IPI, PIS and COFINS applies to a sale in Brazil?
  - id: calcTaxes
    intent: Calculate communications taxes
    question: What telecom taxes apply to a VoIP invoice?
  - id: commitTransaction
    intent: Commit a communications tax transaction
    question: How do I finalize a communications tax calculation for reporting?
  - id: calcAdjustment
    intent: Calculate taxes on a credit or refund
    question: How much communications tax do I reverse on a customer credit?
  phrasing_ops: 4
  slug: avalara-tax-calculation-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: The Tax Codes API from Avalara, for tax codes.
  name: Avalara Tax Codes API
  phrasing_intents:
  - id: postApiV2CompaniesByCompanyIdTaxcodes
    intent: Create custom tax codes
    question: How do I add my own tax code for a product type?
  - id: getApiV2CompaniesByCompanyIdTaxcodes
    intent: List a company's custom tax codes
    question: Which custom tax codes has my company defined?
  - id: deleteApiV2CompaniesByCompanyIdTaxcodesById
    intent: Delete a custom tax code
    question: How do I remove a custom tax code I no longer use?
  - id: getApiV2CompaniesByCompanyIdTaxcodesById
    intent: Get one tax code
    question: Can I look up a single custom tax code by ID?
  - id: putApiV2CompaniesByCompanyIdTaxcodesById
    intent: Update a custom tax code
    question: How do I change the description of a custom tax code?
  - id: getApiV2Taxcodes
    intent: Query tax codes across all companies
    question: Can I search custom tax codes across every company?
  phrasing_ops: 6
  slug: avalara-tax-codes-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: Manage tax rules and overrides for companies
  name: Avalara Tax Rules API
  phrasing_intents:
  - id: listTaxRules
    intent: List a company's custom tax rules
    question: Which custom tax rules have I set up for my company?
  - id: createTaxRules
    intent: Create custom tax rules for a company
    question: Can I add a custom tax rule to override a rate for my company?
  - id: putApiV2CountryCoefficients
    intent: Create cross-border country coefficients
    question: How do I nudge cross-border tax calculations up or down for a destination country?
  - id: deleteApiV2CompaniesByCompanyIdTaxrulesById
    intent: Delete a custom tax rule
    question: How do I remove a tax rule override so default behavior applies again?
  - id: getApiV2CompaniesByCompanyIdTaxrulesById
    intent: Retrieve a single custom tax rule
    question: What does one specific custom tax rule override?
  - id: putApiV2CompaniesByCompanyIdTaxrulesById
    intent: Update a custom tax rule
    question: How do I change the rate or taxability in an existing tax rule?
  - id: getApiV2ByCountryCountryCoefficients
    intent: List country coefficients for a country
    question: Which cross-border coefficients are set for a given country?
  - id: getApiV2Taxrules
    intent: Search tax rules across all companies
    question: Which custom tax rules exist across every company in my account?
  phrasing_ops: 8
  slug: avalara-tax-rules-api
- baseURL: https://rest.avatax.com
  baseurl_source: declared
  description: Manage tax transactions
  name: Avalara Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List VAT reporting transactions
    question: Which VAT transactions have I submitted for reporting?
  - id: submitTransactions
    intent: Submit transactions for VAT reporting
    question: How do I send a batch of sales to be included in my VAT returns?
  - id: createTransaction
    intent: Calculate tax by creating a sales transaction
    question: How do I calculate sales tax on an order in AvaTax?
  - id: getTransactionByCode
    intent: Retrieve a sales transaction by code
    question: Can I look up a sales transaction by its document code?
  - id: adjustTransaction
    intent: Adjust a committed transaction
    question: Can I change a transaction that has already been committed?
  - id: commitTransaction
    intent: Commit a sales transaction for reporting
    question: How do I finalize a sales invoice so it is reported to tax authorities?
  - id: voidTransaction
    intent: Void a sales transaction
    question: Can I void a transaction so it drops out of tax reporting?
  - id: refundTransaction
    intent: Refund a committed transaction
    question: How do I issue a partial refund on a committed sale?
  phrasing_ops: 30
  slug: avalara-transactions-api
arazzos:
- description: Retrieve a committed transaction and adjust it with a corrected, documented replacement.
  name: Avalara Adjust a Committed Transaction
  slug: avalara-adjust-committed-transaction-workflow
- description: Validate the ship-to address, calculate tax on a sale, commit it, then read it back.
  name: Avalara Calculate and Commit a Transaction
  slug: avalara-calculate-and-commit-transaction-workflow
- description: Look up tax codes, register a product item with a tax code, then quote tax for that item.
  name: Avalara Classify an Item and Test Its Tax
  slug: avalara-classify-item-and-test-tax-workflow
- description: Create a new company and declare its first tax nexus, then confirm the nexus list.
  name: Avalara Create Company With Nexus
  slug: avalara-create-company-with-nexus-workflow
- description: Get a free estimated rate for an address, then create a full transaction quote there.
  name: Avalara Estimate Rate Then Quote
  slug: avalara-estimate-then-quote-workflow
- description: Initialize a company with recommended defaults, then add an extra nexus declaration.
  name: Avalara Initialize Company With Defaults
  slug: avalara-initialize-company-workflow
- description: Create a customer, attach an exemption certificate, then confirm the certificate list.
  name: Avalara Onboard an Exempt Customer
  slug: avalara-onboard-exempt-customer-workflow
- description: Create an uncommitted sales order to quote tax, then branch on whether tax was charged.
  name: Avalara Quick Tax Quote
  slug: avalara-quick-tax-quote-workflow
- description: Look up a committed sale, then issue a refund transaction against it.
  name: Avalara Refund a Transaction
  slug: avalara-refund-transaction-workflow
- description: List a company's available reports, then retrieve the details of the first one.
  name: Avalara Retrieve a Company Report
  slug: avalara-retrieve-company-report-workflow
- description: Create a transaction-import batch for a company, then confirm it in the batch list.
  name: Avalara Submit a Transaction Batch
  slug: avalara-submit-transaction-batch-workflow
- description: Look up an existing transaction, void it, then recreate a corrected version.
  name: Avalara Void and Recreate a Transaction
  slug: avalara-void-and-recreate-transaction-workflow
artifact_total: 863
asyncapis:
- description: AsyncAPI description of the Avalara CertCapture event surface. CertCapture does not publish HTTP webhooks; instead, Avalara provisions a unique per-client AWS SQS queue and publishes change-notificati
  name: Avalara CertCapture AWS SQS Notifications
  slug: avalara-certcapture-sqs-asyncapi
collections:
- collection_type: postman
  name: Avalara 1099 & W-9 API
  slug: postman-avalara-1099-w9
- collection_type: postman
  name: Avalara Activation Service API
  slug: postman-avalara-activation-service
- collection_type: postman
  name: Avalara AvaTax Brazil API
  slug: postman-avalara-avatax-brazil
- collection_type: postman
  name: Avalara AvaTax REST API
  slug: postman-avalara-avatax-rest
- collection_type: postman
  name: Avalara Business API
  slug: postman-avalara-business
- collection_type: postman
  name: Avalara CertCapture API
  slug: postman-avalara-certcapture
- collection_type: postman
  name: Avalara Communications Tax API
  slug: postman-avalara-communications
- collection_type: postman
  name: Avalara E-Invoicing REST API
  slug: postman-avalara-e-invoicing
- collection_type: postman
  name: Avalara Excise Platform API
  slug: postman-avalara-excise
- collection_type: postman
  name: Avalara Automated Tariff Code Classification API
  slug: postman-avalara-hs-code-classification
- collection_type: postman
  name: Avalara Item Classification API
  slug: postman-avalara-item-classification
- collection_type: postman
  name: Avalara MyLodgeTax API
  slug: postman-avalara-mylodgetax
- collection_type: postman
  name: Avalara Portal OAuth API
  slug: postman-avalara-portal-oauth
- collection_type: postman
  name: Avalara Shared Company Service API
  slug: postman-avalara-shared-company-service
- collection_type: postman
  name: Avalara VAT Reporting API
  slug: postman-avalara-vat-reporting
- collection_type: open
  name: Avalara 1099 & W-9 1099 Forms API
  slug: open-avalara-1099-forms-api
- collection_type: open
  name: Avalara 1099 & W-9 API
  slug: open-avalara-1099-w9
- collection_type: open
  name: Avalara Accounts API
  slug: open-avalara-accounts-api
- collection_type: open
  name: Avalara Activation Service API
  slug: open-avalara-activation-service
- collection_type: open
  name: Avalara Addresses API
  slug: open-avalara-addresses-api
- collection_type: open
  name: Avalara AvaTax AdvancedRules API
  slug: open-avalara-advancedrules-api
- collection_type: open
  name: Avalara Shipping Verification Age Verification API
  slug: open-avalara-age-verification-api
- collection_type: open
  name: Avalara CertCapture Attributes API
  slug: open-avalara-attributes-api
- collection_type: open
  name: Avalara Authentication API
  slug: open-avalara-authentication-api
- collection_type: open
  name: Avalara AvaTax AvaFileForms API
  slug: open-avalara-avafileforms-api
- collection_type: open
  name: Avalara AvaTax Brazil API
  slug: open-avalara-avatax-brazil
- collection_type: open
  name: Avalara AvaTax REST API
  slug: open-avalara-avatax-rest
- collection_type: open
  name: Avalara Batches API
  slug: open-avalara-batches-api
- collection_type: open
  name: Avalara Excise Platform Business Entities API
  slug: open-avalara-business-entities-api
- collection_type: open
  name: Avalara Business API
  slug: open-avalara-business
- collection_type: open
  name: Avalara CertCapture API
  slug: open-avalara-certcapture
- collection_type: open
  name: Avalara AvaTax CertExpressInvites API
  slug: open-avalara-certexpressinvites-api
- collection_type: open
  name: Avalara Certificates API
  slug: open-avalara-certificates-api
- collection_type: open
  name: Avalara Automated Tariff Code Classification API
  slug: open-avalara-classification-api
- collection_type: open
  name: Avalara Item Classification Classification Requests API
  slug: open-avalara-classification-requests-api
- collection_type: open
  name: Avalara Communications Tax API
  slug: open-avalara-communications
- collection_type: open
  name: Avalara Companies API
  slug: open-avalara-companies-api
- collection_type: open
  name: Avalara Contacts API
  slug: open-avalara-contacts-api
- collection_type: open
  name: Avalara Customers API
  slug: open-avalara-customers-api
- collection_type: open
  name: Avalara Communications Tax Customization API
  slug: open-avalara-customization-api
- collection_type: open
  name: Avalara AvaTax DataSources API
  slug: open-avalara-datasources-api
- collection_type: open
  name: Avalara Definitions API
  slug: open-avalara-definitions-api
- collection_type: open
  name: Avalara AvaTax DistanceThresholds API
  slug: open-avalara-distancethresholds-api
- collection_type: open
  name: Avalara E-Invoicing REST Documents API
  slug: open-avalara-documents-api
- collection_type: open
  name: Avalara E-Invoicing REST API
  slug: open-avalara-e-invoicing
- collection_type: open
  name: Avalara CertCapture eCommerce API
  slug: open-avalara-ecommerce-api
- collection_type: open
  name: Avalara AvaTax ECommerceToken API
  slug: open-avalara-ecommercetoken-api
- collection_type: open
  name: Avalara AvaTax Brazil Electronic Invoices API
  slug: open-avalara-electronic-invoices-api
- collection_type: open
  name: Avalara Excise Platform API
  slug: open-avalara-excise
- collection_type: open
  name: Avalara 1099 & W-9 Filing API
  slug: open-avalara-filing-api
- collection_type: open
  name: Avalara VAT Reporting Filing Calendar API
  slug: open-avalara-filing-calendar-api
- collection_type: open
  name: Avalara AvaTax FirmClientLinkages API
  slug: open-avalara-firmclientlinkages-api
- collection_type: open
  name: Avalara Free API
  slug: open-avalara-free-api
- collection_type: open
  name: Avalara AvaTax FundingRequests API
  slug: open-avalara-fundingrequests-api
- collection_type: open
  name: Avalara Communications Tax Geocoding API
  slug: open-avalara-geocoding-api
- collection_type: open
  name: Avalara Automated Tariff Code Classification API
  slug: open-avalara-hs-code-classification
- collection_type: open
  name: Avalara Item Classification HS Codes API
  slug: open-avalara-hs-codes-api
- collection_type: open
  name: Avalara E-Invoicing REST Interop API
  slug: open-avalara-interop-api
- collection_type: open
  name: Avalara Item Classification API
  slug: open-avalara-item-classification
- collection_type: open
  name: Avalara Items API
  slug: open-avalara-items-api
- collection_type: open
  name: Avalara AvaTax JurisdictionOverrides API
  slug: open-avalara-jurisdictionoverrides-api
- collection_type: open
  name: Avalara Excise Platform Licenses API
  slug: open-avalara-licenses-api
- collection_type: open
  name: Avalara Locations API
  slug: open-avalara-locations-api
- collection_type: open
  name: Avalara Communications Tax Lookup API
  slug: open-avalara-lookup-api
- collection_type: open
  name: Avalara E-Invoicing REST Mandates API
  slug: open-avalara-mandates-api
- collection_type: open
  name: Avalara MultiDocument API
  slug: open-avalara-multidocument-api
- collection_type: open
  name: Avalara MyLodgeTax API
  slug: open-avalara-mylodgetax
- collection_type: open
  name: Avalara Nexus API
  slug: open-avalara-nexus-api
- collection_type: open
  name: Avalara AvaTax Notices API
  slug: open-avalara-notices-api
- collection_type: open
  name: Avalara AvaTax Notifications API
  slug: open-avalara-notifications-api
- collection_type: open
  name: Avalara MyLodgeTax Obligations API
  slug: open-avalara-obligations-api
- collection_type: open
  name: Avalara VAT Reporting Onboarding API
  slug: open-avalara-onboarding-api
- collection_type: open
  name: Avalara Business Orders API
  slug: open-avalara-orders-api
- collection_type: open
  name: Avalara Portal OAuth API
  slug: open-avalara-portal-oauth
- collection_type: open
  name: Avalara Excise Platform Products API
  slug: open-avalara-products-api
- collection_type: open
  name: Avalara MyLodgeTax Properties API
  slug: open-avalara-properties-api
- collection_type: open
  name: Avalara AvaTax Provisioning API
  slug: open-avalara-provisioning-api
- collection_type: open
  name: Avalara AvaTax Registrar API
  slug: open-avalara-registrar-api
- collection_type: open
  name: Avalara Activation Service Registrations API
  slug: open-avalara-registrations-api
- collection_type: open
  name: Avalara Reports API
  slug: open-avalara-reports-api
- collection_type: open
  name: Avalara VAT Reporting Returns API
  slug: open-avalara-returns-api
- collection_type: open
  name: Avalara Settings API
  slug: open-avalara-settings-api
- collection_type: open
  name: Avalara Shared Company Service API
  slug: open-avalara-shared-company-service
- collection_type: open
  name: Avalara Shipping Verification API
  slug: open-avalara-shipping-verification-api
- collection_type: open
  name: Avalara Subscriptions API
  slug: open-avalara-subscriptions-api
- collection_type: open
  name: Avalara Tax Calculation API
  slug: open-avalara-tax-calculation-api
- collection_type: open
  name: Avalara Excise Platform Tax Determination API
  slug: open-avalara-tax-determination-api
- collection_type: open
  name: Avalara MyLodgeTax Tax Rates API
  slug: open-avalara-tax-rates-api
- collection_type: open
  name: Avalara AvaTax TaxCodes API
  slug: open-avalara-taxcodes-api
- collection_type: open
  name: Avalara AvaTax TaxContent API
  slug: open-avalara-taxcontent-api
- collection_type: open
  name: Avalara TaxRules API
  slug: open-avalara-taxrules-api
- collection_type: open
  name: Avalara Transactions API
  slug: open-avalara-transactions-api
- collection_type: open
  name: Avalara AvaTax Upcs API
  slug: open-avalara-upcs-api
- collection_type: open
  name: Avalara AvaTax UserDefinedFields API
  slug: open-avalara-userdefinedfields-api
- collection_type: open
  name: Avalara AvaTax Users API
  slug: open-avalara-users-api
- collection_type: open
  name: Avalara Utilities API
  slug: open-avalara-utilities-api
- collection_type: open
  name: Avalara VAT Reporting API
  slug: open-avalara-vat-reporting
- collection_type: open
  name: Avalara 1099 & W-9 W-9 Forms API
  slug: open-avalara-w-9-forms-api
- collection_type: open
  name: Avalara AvaTax APIs
  slug: open-avatax-apis
common:
- group: design
  href: https://artifacts.apis.io/avalara/rules/avalara-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/avalara-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/avalara/rules/avalara-rules.yml
  title: ''
  type: Spectral
  url: rules/avalara-rules.yml
- group: design
  href: https://artifacts.apis.io/avalara/rules/avalara-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/avalara-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/avalara/rules/avalara-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/avalara-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/avalara/vocabulary/avalara-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/avalara-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/avalara/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/avalara/lifecycle/avalara-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/avalara-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avalara/errors/avalara-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avalara-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/avalara/mcp/avalara-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/avalara-mcp.yml
- group: other
  href: https://artifacts.apis.io/avalara/hosts/avalara-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avalara-hosts.yml
- group: build
  href: https://artifacts.apis.io/avalara/integrations/avalara-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/avalara-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/avalara/vendors/avalara-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avalara-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.avalara.com/api-reference/
- group: operate
  href: https://artifacts.apis.io/avalara/rate-limits/avalara-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avalara-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/avalara/finops/avalara-finops.yml
  title: ''
  type: FinOps
  url: finops/avalara-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.avalara.com/us/en/products/pricing.html
- group: commercial
  href: https://artifacts.apis.io/avalara/plans/avalara-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avalara-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.avalara.com/
- group: other
  href: https://artifacts.apis.io/avalara/capabilities/avalara-capability-edges.yml
  title: Avalara Business Capability Map
  type: CapabilityMap
  url: capabilities/avalara-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/avalara/agentic-access/avalara-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avalara-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/avalara/security/avalara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avalara-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/avalara/authentication/avalara-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avalara-authentication.yml
- group: build
  href: https://artifacts.apis.io/avalara/packages/avalara-packages.yml
  title: ''
  type: Packages
  url: packages/avalara-packages.yml
- group: agent
  href: https://artifacts.apis.io/avalara/well-known/avalara-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avalara-well-known.yml
- group: agent
  href: https://artifacts.apis.io/avalara/mcp/avalara-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/avalara-mcp.yml
- group: agent
  href: https://artifacts.apis.io/avalara/llms/avalara-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avalara-llms.txt
- group: auth
  href: https://artifacts.apis.io/avalara/scopes/avalara-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/avalara-scopes.yml
- group: design
  href: https://artifacts.apis.io/avalara/conformance/avalara-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avalara-conformance.yml
- group: design
  href: https://artifacts.apis.io/avalara/errors/avalara-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/avalara-error-codes.yml
- group: design
  href: https://artifacts.apis.io/avalara/lifecycle/avalara-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avalara-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/avalara/sandbox/avalara-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/avalara-sandbox.yml
- group: design
  href: https://artifacts.apis.io/avalara/conventions/avalara-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avalara-conventions.yml
- group: operate
  href: https://artifacts.apis.io/avalara/changelog/avalara-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avalara-changelog.yml
- group: design
  href: https://artifacts.apis.io/avalara/data-model/avalara-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avalara-data-model.yml
- group: auth
  href: https://artifacts.apis.io/avalara/security/avalara-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/avalara-trust-center.yml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-avatax-rest-overlay.yaml
  title: AvaTax REST enhancements
  type: Overlay
  url: overlays/avalara-avatax-rest-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-avatax-apis-overlay.yaml
  title: AvaTax APIs enhancements
  type: Overlay
  url: overlays/avalara-avatax-apis-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-avatax-brazil-overlay.yaml
  title: AvaTax Brazil enhancements
  type: Overlay
  url: overlays/avalara-avatax-brazil-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-communications-overlay.yaml
  title: Communications Tax enhancements
  type: Overlay
  url: overlays/avalara-communications-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-excise-overlay.yaml
  title: Excise Platform enhancements
  type: Overlay
  url: overlays/avalara-excise-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-item-classification-overlay.yaml
  title: Item Classification enhancements
  type: Overlay
  url: overlays/avalara-item-classification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-hs-code-classification-overlay.yaml
  title: HS Code Classification enhancements
  type: Overlay
  url: overlays/avalara-hs-code-classification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-vat-reporting-overlay.yaml
  title: VAT Reporting enhancements
  type: Overlay
  url: overlays/avalara-vat-reporting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-mylodgetax-overlay.yaml
  title: MyLodgeTax enhancements
  type: Overlay
  url: overlays/avalara-mylodgetax-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-certcapture-overlay.yaml
  title: CertCapture enhancements
  type: Overlay
  url: overlays/avalara-certcapture-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-e-invoicing-overlay.yaml
  title: E-Invoicing enhancements
  type: Overlay
  url: overlays/avalara-e-invoicing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-activation-service-overlay.yaml
  title: Activation Service enhancements
  type: Overlay
  url: overlays/avalara-activation-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-business-overlay.yaml
  title: Business API enhancements
  type: Overlay
  url: overlays/avalara-business-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-portal-oauth-overlay.yaml
  title: Portal OAuth enhancements
  type: Overlay
  url: overlays/avalara-portal-oauth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-shared-company-service-overlay.yaml
  title: Shared Company Service enhancements
  type: Overlay
  url: overlays/avalara-shared-company-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avalara/overlays/avalara-1099-w9-overlay.yaml
  title: 1099 & W-9 enhancements
  type: Overlay
  url: overlays/avalara-1099-w9-overlay.yaml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-adjust-committed-transaction-workflow.yml
  title: Avalara Adjust a Committed Transaction
  type: Arazzo
  url: arazzo/avalara-adjust-committed-transaction-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-calculate-and-commit-transaction-workflow.yml
  title: Avalara Calculate and Commit a Transaction
  type: Arazzo
  url: arazzo/avalara-calculate-and-commit-transaction-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-classify-item-and-test-tax-workflow.yml
  title: Avalara Classify an Item and Test Its Tax
  type: Arazzo
  url: arazzo/avalara-classify-item-and-test-tax-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-create-company-with-nexus-workflow.yml
  title: Avalara Create Company With Nexus
  type: Arazzo
  url: arazzo/avalara-create-company-with-nexus-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-estimate-then-quote-workflow.yml
  title: Avalara Estimate Rate Then Quote
  type: Arazzo
  url: arazzo/avalara-estimate-then-quote-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-initialize-company-workflow.yml
  title: Avalara Initialize Company With Defaults
  type: Arazzo
  url: arazzo/avalara-initialize-company-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-onboard-exempt-customer-workflow.yml
  title: Avalara Onboard an Exempt Customer
  type: Arazzo
  url: arazzo/avalara-onboard-exempt-customer-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-quick-tax-quote-workflow.yml
  title: Avalara Quick Tax Quote
  type: Arazzo
  url: arazzo/avalara-quick-tax-quote-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-refund-transaction-workflow.yml
  title: Avalara Refund a Transaction
  type: Arazzo
  url: arazzo/avalara-refund-transaction-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-retrieve-company-report-workflow.yml
  title: Avalara Retrieve a Company Report
  type: Arazzo
  url: arazzo/avalara-retrieve-company-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-submit-transaction-batch-workflow.yml
  title: Avalara Submit a Transaction Batch
  type: Arazzo
  url: arazzo/avalara-submit-transaction-batch-workflow.yml
- group: design
  href: https://artifacts.apis.io/avalara/arazzo/avalara-void-and-recreate-transaction-workflow.yml
  title: Avalara Void and Recreate a Transaction
  type: Arazzo
  url: arazzo/avalara-void-and-recreate-transaction-workflow.yml
- group: build
  title: AvaTax Software Development Kit | Avalara Developer
  type: SDKs
  url: https://developer.avalara.com/sdk/
- group: operate
  title: Avalara Developer Communities | Avalara Developer
  type: Community
  url: https://developer.avalara.com/developer-community/
- group: company
  title: Avalara Blog
  type: Blog
  url: https://www.avalara.com/blog/en/north-america.html
- group: operate
  title: Avalara Help Center
  type: Support
  url: https://help.avalara.com
- group: operate
  title: Contact Avalara Support
  type: Contact
  url: https://knowledge.avalara.com/bundle/xti1670300535545/page/contact_avalara_support.html
- group: other
  title: Avalara Developer Community
  type: AskQuestions
  url: https://developercommunity.avalara.com/s/
- group: auth
  title: Avalara Certification | Avalara Developer
  type: Certifications
  url: https://developer.avalara.com/certification/avatax/
- group: learn
  title: Sales & Use Tax Compliance Webinars - Avalara
  type: Webinars
  url: https://www.avalara.com/us/en/learn/webinars.html#developerwebinars
- group: learn
  title: Avalara University
  type: Learning
  url: https://training.avalara.com/pages/product-training
- group: docs
  title: E-Invoicing Mandate Definitions | Avalara Developer
  type: Schema
  url: https://developer.avalara.com/elr-usecases/
- group: start
  title: Avalara Developer
  type: Portal
  url: https://developer.avalara.com/
- group: other
  title: Avalara APIs | Avalara Developer
  type: Explorer
  url: https://developer.avalara.com/api-reference/
- group: agent
  title: MCP Servers | Avalara Developer
  type: MCPServers
  url: https://developer.avalara.com/mcp-servers/
- group: start
  title: Start Your 90-Day AvaTax Free Trial | Avalara Developer
  type: Trial
  url: https://developer.avalara.com/freeTrial/
- group: docs
  title: Tax API Integration Guide | Avalara Developer
  type: Guide
  url: https://developer.avalara.com/documentation/
- group: build
  title: Search or Browse all Avalara Partner Integrations
  type: Integrations
  url: https://www.avalara.com/us/en/products/integrations-browse-all.html
- group: commercial
  title: Avalara Legal Center
  type: TermsOfService
  url: https://legal.avalara.com/#siteterms
- group: commercial
  title: Avalara Legal Center
  type: PrivacyPolicy
  url: https://legal.avalara.com/dpa#privacynotice
- group: other
  title: Customer Stories & Testimonials - Avalara
  type: Customers
  url: https://www.avalara.com/us/en/about/customer-stories.html
- group: company
  title: Avalara North America
  type: Careers
  url: https://careers.avalara.com/north-america
- group: company
  title: Partners
  type: Partners
  url: https://www.avalara.com/us/en/partners/partner-programs.html
- group: company
  title: Avalara - Newsroom
  type: Newsroom
  url: https://newsroom.avalara.com/
- group: other
  title: Sales & Use Tax Whitepapers - Avalara
  type: WhitePapers
  url: https://www.avalara.com/us/en/learn/whitepapers.html
- group: other
  title: Learning and Training Events - Avalara
  type: Events
  url: https://www.avalara.com/us/en/learn/events.html
- group: learn
  title: Avalara University
  type: Training
  url: https://training.avalara.com/pages/product-training
- group: start
  title: Avalara Login - Product Login for Free & Paid Services
  type: Login
  url: https://www.avalara.com/us/en/signin.html
- group: docs
  title: Avalara APIs | Avalara Developer
  type: Documentation
  url: https://developer.avalara.com/api-reference/
- group: operate
  title: Patch Notes | Avalara Developer
  type: ChangeLog
  url: https://developer.avalara.com/patch-notes/
- group: design
  title: Avalara API Versioning | Avalara Developer
  type: Versioning
  url: https://developer.avalara.com/api-versioning/
- group: start
  title: Buy | Avalara
  type: Signup
  url: https://buy.avalara.com/
- group: auth
  title: Avalara Legal Center
  type: Compliance
  url: https://legal.avalara.com/compliance
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/avalara/
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/c/Avalara
- group: build
  title: Postman Workspace
  type: PostmanWorkspace
  url: https://www.postman.com/api-evangelist/avalara/overview
- group: build
  title: GitHub Organization (avadev)
  type: GitHubOrganization
  url: https://github.com/avadev
- group: build
  title: GitHub Organization (Avalara)
  type: GitHubOrganization
  url: https://github.com/Avalara
- group: start
  title: AvaTax Developer Implementation Guide
  type: GettingStarted
  url: https://developer.avalara.com/avatax/dev-guide/
- group: operate
  title: Avalara Status
  type: StatusPage
  url: https://status.avalara.com/
- group: auth
  title: Authentication in AvaTax REST v2 | Avalara Developer
  type: Authentication
  url: https://developer.avalara.com/avatax/authentication-in-rest/
- group: design
  title: REST Error Codes | Avalara Developer
  type: ErrorCodes
  url: https://developer.avalara.com/avatax/errors/
- group: start
  title: Sandbox vs Production Environments | Avalara Developer
  type: Sandbox
  url: https://developer.avalara.com/ecommerce-integration-guide/sales-tax-badge/authentication-in-avatax/sandbox-vs-production/
- group: operate
  title: API FAQ - Avalara Help Center
  type: FAQ
  url: https://help.avalara.com/Frequently_Asked_Questions/API_FAQ
- group: design
  title: Errors and Outages | Avalara Developer
  type: ErrorsAndOutages
  url: https://developer.avalara.com/avatax/errors-and-outages/
- group: operate
  title: Avalara Release Notes
  type: ReleaseNotes
  url: https://knowledge.avalara.com/category/release_notes
- group: other
  title: X (Twitter)
  type: X
  url: https://twitter.com/avalara
- group: design
  href: https://artifacts.apis.io/avalara/json-ld/avalara-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/avalara-context.jsonld
- group: docs
  href: https://artifacts.apis.io/avalara/json-schema/avalara-transaction-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/avalara-transaction-schema.json
- group: docs
  href: https://artifacts.apis.io/avalara/json-schema/avalara-company-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/avalara-company-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.avalara.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/avalara/terms/avalara-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avalara-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avalara/privacy/avalara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avalara-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avalara/compliance/avalara-compliance.yml
  title: ''
  type: Attestations
  url: compliance/avalara-compliance.yml
- group: other
  href: https://artifacts.apis.io/avalara/eligibility/avalara-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avalara-eligibility.yml
coverage:
  checked: '2026-12-08'
  detail: API spec endpoints require authentication and return 401
  evidence:
  - status: 401
    url: https://api.avalara.com/openapi.json
  reason: auth-required
  state: gated
created: '2025-11-19'
description: Avalara helps businesses of all sizes get tax compliance right. We deliver cloud-based solutions that work with existing business applications to calculate tax accurately and file returns automatically.
examples:
- key_count: 4
  name: 1099 W9 Filing Response Example
  slug: 1099-w9-filing-response-example
- key_count: 5
  name: 1099 W9 Filing Status Example
  slug: 1099-w9-filing-status-example
- key_count: 3
  name: 1099 W9 Filing Submission Example
  slug: 1099-w9-filing-submission-example
- key_count: 11
  name: 1099 W9 Form1099 Example
  slug: 1099-w9-form1099-example
- key_count: 7
  name: 1099 W9 Payer Company Example
  slug: 1099-w9-payer-company-example
- key_count: 9
  name: 1099 W9 W9 Form Example
  slug: 1099-w9-w9-form-example
- key_count: 5
  name: 1099 W9 W9 Request Example
  slug: 1099-w9-w9-request-example
- key_count: 5
  name: 1099 W9 W9 Request Response Example
  slug: 1099-w9-w9-request-response-example
- key_count: 9
  name: Activation Service Registration Example
  slug: activation-service-registration-example
- key_count: 2
  name: Activation Service Registration List Example
  slug: activation-service-registration-list-example
- key_count: 17
  name: Avalara Company Example
  slug: avalara-company-example
- key_count: 20
  name: Avalara Transaction Example
  slug: avalara-transaction-example
- key_count: 7
  name: Avatax Brazil Brazil Company Example
  slug: avatax-brazil-brazil-company-example
- key_count: 6
  name: Avatax Brazil Brazil Party Example
  slug: avatax-brazil-brazil-party-example
- key_count: 6
  name: Avatax Brazil Brazil Tax Detail Example
  slug: avatax-brazil-brazil-tax-detail-example
- key_count: 10
  name: Avatax Brazil Calculation Line Example
  slug: avatax-brazil-calculation-line-example
- key_count: 2
  name: Avatax Brazil Calculation Request Example
  slug: avatax-brazil-calculation-request-example
- key_count: 2
  name: Avatax Brazil Calculation Response Example
  slug: avatax-brazil-calculation-response-example
- key_count: 3
  name: Avatax Brazil Calculation Result Line Example
  slug: avatax-brazil-calculation-result-line-example
- key_count: 7
  name: Avatax Brazil Invoice Line Example
  slug: avatax-brazil-invoice-line-example
- key_count: 4
  name: Avatax Brazil Invoice Request Example
  slug: avatax-brazil-invoice-request-example
- key_count: 7
  name: Avatax Brazil Invoice Response Example
  slug: avatax-brazil-invoice-response-example
- key_count: 7
  name: Avatax Rest Account Model Example
  slug: avatax-rest-account-model-example
- key_count: 9
  name: Avatax Rest Address Info Example
  slug: avatax-rest-address-info-example
- key_count: 4
  name: Avatax Rest Address Resolution Model Example
  slug: avatax-rest-address-resolution-model-example
- key_count: 8
  name: Avatax Rest Address Validation Info Example
  slug: avatax-rest-address-validation-info-example
- key_count: 2
  name: Avatax Rest Adjust Transaction Model Example
  slug: avatax-rest-adjust-transaction-model-example
- key_count: 8
  name: Avatax Rest Batch Model Example
  slug: avatax-rest-batch-model-example
- key_count: 10
  name: Avatax Rest Certificate Model Example
  slug: avatax-rest-certificate-model-example
- key_count: 1
  name: Avatax Rest Commit Transaction Model Example
  slug: avatax-rest-commit-transaction-model-example
- key_count: 16
  name: Avatax Rest Company Initialization Model Example
  slug: avatax-rest-company-initialization-model-example
- key_count: 15
  name: Avatax Rest Company Model Example
  slug: avatax-rest-company-model-example
- key_count: 2
  name: Avatax Rest Create Multi Document Model Example
  slug: avatax-rest-create-multi-document-model-example
- key_count: 8
  name: Avatax Rest Create Transaction Model Example
  slug: avatax-rest-create-transaction-model-example
- key_count: 11
  name: Avatax Rest Customer Model Example
  slug: avatax-rest-customer-model-example
- key_count: 1
  name: Avatax Rest Error Result Example
  slug: avatax-rest-error-result-example
- key_count: 2
  name: Avatax Rest Fetch Result_ Certificate Model Example
  slug: avatax-rest-fetch-result_-certificate-model-example
- key_count: 2
  name: Avatax Rest Fetch Result_ Company Model Example
  slug: avatax-rest-fetch-result_-company-model-example
- key_count: 2
  name: Avatax Rest Fetch Result_ Customer Model Example
  slug: avatax-rest-fetch-result_-customer-model-example
- key_count: 2
  name: Avatax Rest Fetch Result_ Item Model Example
  slug: avatax-rest-fetch-result_-item-model-example
- key_count: 2
  name: Avatax Rest Fetch Result_ Location Model Example
  slug: avatax-rest-fetch-result_-location-model-example
- key_count: 2
  name: Avatax Rest Fetch Result_ Nexus Model Example
  slug: avatax-rest-fetch-result_-nexus-model-example
- key_count: 2
  name: Avatax Rest Fetch Result_ Tax Code Model Example
  slug: avatax-rest-fetch-result_-tax-code-model-example
- key_count: 6
  name: Avatax Rest Item Model Example
  slug: avatax-rest-item-model-example
- key_count: 8
  name: Avatax Rest Line Item Model Example
  slug: avatax-rest-line-item-model-example
- key_count: 11
  name: Avatax Rest Location Model Example
  slug: avatax-rest-location-model-example
- key_count: 7
  name: Avatax Rest Multi Document Line Item Model Example
  slug: avatax-rest-multi-document-line-item-model-example
- key_count: 12
  name: Avatax Rest Nexus Model Example
  slug: avatax-rest-nexus-model-example
- key_count: 7
  name: Avatax Rest Ping Result Model Example
  slug: avatax-rest-ping-result-model-example
- key_count: 5
  name: Avatax Rest Refund Transaction Model Example
  slug: avatax-rest-refund-transaction-model-example
- key_count: 4
  name: Avatax Rest Tax Authority Info Example
  slug: avatax-rest-tax-authority-info-example
- key_count: 7
  name: Avatax Rest Tax Code Model Example
  slug: avatax-rest-tax-code-model-example
- key_count: 2
  name: Avatax Rest Tax Rate Model Example
  slug: avatax-rest-tax-rate-model-example
- key_count: 11
  name: Avatax Rest Tax Rule Model Example
  slug: avatax-rest-tax-rule-model-example
- key_count: 8
  name: Avatax Rest Transaction Address Model Example
  slug: avatax-rest-transaction-address-model-example
- key_count: 8
  name: Avatax Rest Transaction Line Model Example
  slug: avatax-rest-transaction-line-model-example
- key_count: 13
  name: Avatax Rest Transaction Model Example
  slug: avatax-rest-transaction-model-example
- key_count: 10
  name: Avatax Rest Transaction Summary Example
  slug: avatax-rest-transaction-summary-example
- key_count: 1
  name: Avatax Rest Void Transaction Model Example
  slug: avatax-rest-void-transaction-model-example
- key_count: 7
  name: Business Account Registration Example
  slug: business-account-registration-example
- key_count: 5
  name: Business Account Response Example
  slug: business-account-response-example
- key_count: 4
  name: Business Order Response Example
  slug: business-order-response-example
- key_count: 3
  name: Business Sales Order Example
  slug: business-sales-order-example
- key_count: 4
  name: Certcapture Cert Attribute Example
  slug: certcapture-cert-attribute-example
- key_count: 10
  name: Certcapture Cert Capture Customer Example
  slug: certcapture-cert-capture-customer-example
- key_count: 8
  name: Certcapture Certificate Create Request Example
  slug: certcapture-certificate-create-request-example
- key_count: 11
  name: Certcapture Certificate Example
  slug: certcapture-certificate-example
- key_count: 2
  name: Certcapture Certificate List Response Example
  slug: certcapture-certificate-list-response-example
- key_count: 2
  name: Certcapture Customer List Response Example
  slug: certcapture-customer-list-response-example
- key_count: 2
  name: Communications Calc Adj Request Example
  slug: communications-calc-adj-request-example
- key_count: 1
  name: Communications Calc Taxes Request Example
  slug: communications-calc-taxes-request-example
- key_count: 1
  name: Communications Calc Taxes Response Example
  slug: communications-calc-taxes-response-example
- key_count: 2
  name: Communications Commit Request Example
  slug: communications-commit-request-example
- key_count: 1
  name: Communications Commit Response Example
  slug: communications-commit-response-example
- key_count: 5
  name: Communications Company Data Example
  slug: communications-company-data-example
- key_count: 4
  name: Communications Exclusion Example
  slug: communications-exclusion-example
- key_count: 6
  name: Communications Geocode Request Example
  slug: communications-geocode-request-example
- key_count: 10
  name: Communications Geocode Result Example
  slug: communications-geocode-result-example
- key_count: 5
  name: Communications Invoice Example
  slug: communications-invoice-example
- key_count: 2
  name: Communications Invoice Result Example
  slug: communications-invoice-result-example
- key_count: 8
  name: Communications Line Item Example
  slug: communications-line-item-example
- key_count: 2
  name: Communications Line Item Result Example
  slug: communications-line-item-result-example
- key_count: 7
  name: Communications Location Example
  slug: communications-location-example
- key_count: 2
  name: Communications Service Info Example
  slug: communications-service-info-example
- key_count: 4
  name: Communications Tax Profile Example
  slug: communications-tax-profile-example
- key_count: 16
  name: Communications Tax Result Example
  slug: communications-tax-result-example
- key_count: 4
  name: Communications Ts Pair Model Example
  slug: communications-ts-pair-model-example
- key_count: 11
  name: E Invoicing Document Detail Example
  slug: e-invoicing-document-detail-example
- key_count: 3
  name: E Invoicing Document Event Example
  slug: e-invoicing-document-event-example
- key_count: 2
  name: E Invoicing Document List Example
  slug: e-invoicing-document-list-example
- key_count: 4
  name: E Invoicing Document Status Example
  slug: e-invoicing-document-status-example
- key_count: 3
  name: E Invoicing Document Submission Response Example
  slug: e-invoicing-document-submission-response-example
- key_count: 8
  name: E Invoicing Document Summary Example
  slug: e-invoicing-document-summary-example
- key_count: 4
  name: E Invoicing Interop Document Request Example
  slug: e-invoicing-interop-document-request-example
- key_count: 7
  name: E Invoicing Mandate Example
  slug: e-invoicing-mandate-example
- key_count: 2
  name: E Invoicing Mandate List Example
  slug: e-invoicing-mandate-list-example
- key_count: 4
  name: E Invoicing Party Example
  slug: e-invoicing-party-example
- key_count: 4
  name: E Invoicing Submit Document Request Example
  slug: e-invoicing-submit-document-request-example
- key_count: 5
  name: Excise Business Entity Example
  slug: excise-business-entity-example
- key_count: 6
  name: Excise Excise Address Example
  slug: excise-excise-address-example
- key_count: 7
  name: Excise Excise License Example
  slug: excise-excise-license-example
- key_count: 4
  name: Excise Excise Location Example
  slug: excise-excise-location-example
- key_count: 4
  name: Excise Excise Product Example
  slug: excise-excise-product-example
- key_count: 7
  name: Excise Excise Tax Detail Example
  slug: excise-excise-tax-detail-example
- key_count: 7
  name: Excise Excise Transaction Example
  slug: excise-excise-transaction-example
- key_count: 4
  name: Excise Tax Determination Line Example
  slug: excise-tax-determination-line-example
- key_count: 6
  name: Excise Tax Determination Request Example
  slug: excise-tax-determination-request-example
- key_count: 3
  name: Excise Tax Determination Response Example
  slug: excise-tax-determination-response-example
- key_count: 8
  name: Excise Transaction Line Example
  slug: excise-transaction-line-example
- key_count: 4
  name: Excise Transaction Party Example
  slug: excise-transaction-party-example
- key_count: 4
  name: Hs Code Classification Classification Prediction Example
  slug: hs-code-classification-classification-prediction-example
- key_count: 5
  name: Hs Code Classification Classify Request Example
  slug: hs-code-classification-classify-request-example
- key_count: 4
  name: Hs Code Classification Classify Response Example
  slug: hs-code-classification-classify-response-example
- key_count: 6
  name: Hs Code Classification Hs Code Info Example
  slug: hs-code-classification-hs-code-info-example
- key_count: 4
  name: Item Classification Classification Item Example
  slug: item-classification-classification-item-example
- key_count: 6
  name: Item Classification Classification Request Detail Example
  slug: item-classification-classification-request-detail-example
- key_count: 2
  name: Item Classification Classification Request Example
  slug: item-classification-classification-request-example
- key_count: 2
  name: Item Classification Classification Request List Example
  slug: item-classification-classification-request-list-example
- key_count: 4
  name: Item Classification Classification Request Response Example
  slug: item-classification-classification-request-response-example
- key_count: 5
  name: Item Classification Classification Request Summary Example
  slug: item-classification-classification-request-summary-example
- key_count: 6
  name: Item Classification Classification Result Example
  slug: item-classification-classification-result-example
- key_count: 1
  name: Item Classification Classification Result List Example
  slug: item-classification-classification-result-list-example
- key_count: 7
  name: Item Classification Hs Code Detail Example
  slug: item-classification-hs-code-detail-example
- key_count: 6
  name: Mylodgetax Filing Obligation Example
  slug: mylodgetax-filing-obligation-example
- key_count: 2
  name: Mylodgetax Lodging Tax Rate Response Example
  slug: mylodgetax-lodging-tax-rate-response-example
- key_count: 5
  name: Mylodgetax Rental Property Example
  slug: mylodgetax-rental-property-example
- key_count: 2
  name: Portal Oauth O Auth Error Example
  slug: portal-oauth-o-auth-error-example
- key_count: 5
  name: Portal Oauth Token Response Example
  slug: portal-oauth-token-response-example
- key_count: 2
  name: Shared Company Service Company List Example
  slug: shared-company-service-company-list-example
- key_count: 10
  name: Shared Company Service Shared Company Example
  slug: shared-company-service-shared-company-example
- key_count: 7
  name: Shared Company Service Shared Contact Example
  slug: shared-company-service-shared-contact-example
- key_count: 7
  name: Vat Reporting Filing Calendar Entry Example
  slug: vat-reporting-filing-calendar-entry-example
- key_count: 3
  name: Vat Reporting Onboarding Request Example
  slug: vat-reporting-onboarding-request-example
- key_count: 2
  name: Vat Reporting Return List Example
  slug: vat-reporting-return-list-example
- key_count: 2
  name: Vat Reporting Transaction Batch Example
  slug: vat-reporting-transaction-batch-example
- key_count: 13
  name: Vat Reporting Vat Return Example
  slug: vat-reporting-vat-return-example
- key_count: 11
  name: Vat Reporting Vat Transaction Example
  slug: vat-reporting-vat-transaction-example
features:
- description: Instant sales tax, VAT, and GST calculations for every transaction across all jurisdictions globally.
  name: Real-Time Tax Calculation
- description: Automated collection, validation, and storage of tax exemption certificates through CertCapture.
  name: Exemption Certificate Management
- description: Country-specific e-invoicing mandate support for cross-border and domestic compliance workflows.
  name: E-Invoicing Compliance
- description: Postal address validation and tax jurisdiction determination for US and international addresses.
  name: Address Validation
- description: AI-powered Harmonized System Code and Avalara Tax Code classification for products.
  name: HS Code Classification
- description: Model Context Protocol servers connecting AI applications with Avalara tax compliance systems.
  name: MCP Server Support
- description: AvaTax REST API supports OData query parameters including filter, top, skip, and orderBy.
  name: OData Query Support
- description: Dedicated sandbox environment at sandbox-rest.avatax.com for testing without production impact.
  name: Sandbox Environment
finops:
- has_sources: true
  method: derived
  name: Avalara Finops
  primary_unit: location
  service_category: ''
  slug: avalara-finops
  template: false
image: https://www.avalara.com/us/en/about/newsroom/media-kit/_jcr_content/root/responsivegrid/responsivegrid/columncontrol/par2/image.coreimg.svg/1614712826993/avalara-logo.svg
integrations:
- description: Native Salesforce integration for tax calculation in CPQ, billing, and order management.
  name: Salesforce
- description: SAP ERP integration for automated tax calculation in S/4HANA and Business One.
  name: SAP
- description: NetSuite SuiteApp integration for sales tax automation within the ERP.
  name: NetSuite
- description: Shopify integration for automated sales tax calculation and exemption management.
  name: Shopify
- description: WooCommerce plugin for WordPress e-commerce sales tax automation.
  name: WooCommerce
- description: QuickBooks integration for small business sales tax calculation and filing.
  name: QuickBooks
- description: Adobe Commerce (Magento) integration for tax calculation in e-commerce.
  name: Magento
- description: Microsoft Dynamics 365 integration for enterprise tax automation.
  name: Microsoft Dynamics
json_schemas:
- name: FilingResponse
  property_count: 4
  slug: 1099-w9-filing-response
- name: FilingStatus
  property_count: 5
  slug: 1099-w9-filing-status
- name: FilingSubmission
  property_count: 3
  slug: 1099-w9-filing-submission
- name: Form1099
  property_count: 11
  slug: 1099-w9-form1099
- name: PayerCompany
  property_count: 7
  slug: 1099-w9-payer-company
- name: W9Form
  property_count: 9
  slug: 1099-w9-w9-form
- name: W9RequestResponse
  property_count: 5
  slug: 1099-w9-w9-request-response
- name: W9Request
  property_count: 5
  slug: 1099-w9-w9-request
- name: RegistrationList
  property_count: 2
  slug: activation-service-registration-list
- name: Registration
  property_count: 9
  slug: activation-service-registration
- name: AccountModel
  property_count: 7
  slug: avalara-account-model
- name: AccountRegistration
  property_count: 7
  slug: avalara-account-registration
- name: AccountResponse
  property_count: 5
  slug: avalara-account-response
- name: AccountModel
  property_count: 7
  slug: avalara-accountmodel
- name: AccountRegistration
  property_count: 7
  slug: avalara-accountregistration
- name: AccountResponse
  property_count: 5
  slug: avalara-accountresponse
- name: AddressResolutionModel
  property_count: 5
  slug: avalara-address-resolution-model
- name: AddressValidationInfo
  property_count: 8
  slug: avalara-address-validation-info
- name: AddressInfo
  property_count: 9
  slug: avalara-addressinfo
- name: AddressResolutionModel
  property_count: 5
  slug: avalara-addressresolutionmodel
- name: AddressValidationInfo
  property_count: 8
  slug: avalara-addressvalidationinfo
- name: AdjustTransactionModel
  property_count: 3
  slug: avalara-adjust-transaction-model
- name: AdjustTransactionModel
  property_count: 3
  slug: avalara-adjusttransactionmodel
- name: AgeVerifyRequest
  property_count: 4
  slug: avalara-age-verify-request
- name: AgeVerifyResult
  property_count: 2
  slug: avalara-age-verify-result
- name: BatchModel
  property_count: 8
  slug: avalara-batch-model
- name: BatchModel
  property_count: 8
  slug: avalara-batchmodel
- name: BrazilCompany
  property_count: 7
  slug: avalara-brazilcompany
- name: BrazilParty
  property_count: 6
  slug: avalara-brazilparty
- name: BrazilTaxDetail
  property_count: 6
  slug: avalara-braziltaxdetail
- name: BusinessEntity
  property_count: 6
  slug: avalara-business-entity
- name: BusinessEntity
  property_count: 6
  slug: avalara-businessentity
- name: CalcAdjRequest
  property_count: 3
  slug: avalara-calc-adj-request
- name: CalcTaxesRequest
  property_count: 2
  slug: avalara-calc-taxes-request
- name: CalcTaxesResponse
  property_count: 1
  slug: avalara-calc-taxes-response
- name: CalcAdjRequest
  property_count: 3
  slug: avalara-calcadjrequest
- name: CalcTaxesRequest
  property_count: 2
  slug: avalara-calctaxesrequest
- name: CalcTaxesResponse
  property_count: 1
  slug: avalara-calctaxesresponse
- name: CalculationRequest
  property_count: 2
  slug: avalara-calculation-request
- name: CalculationResponse
  property_count: 2
  slug: avalara-calculation-response
- name: CalculationLine
  property_count: 10
  slug: avalara-calculationline
- name: CalculationRequest
  property_count: 2
  slug: avalara-calculationrequest
- name: CalculationResponse
  property_count: 2
  slug: avalara-calculationresponse
- name: CalculationResultLine
  property_count: 3
  slug: avalara-calculationresultline
- name: CertAttribute
  property_count: 4
  slug: avalara-cert-attribute
- name: CertCaptureCustomer
  property_count: 10
  slug: avalara-cert-capture-customer
- name: CertAttribute
  property_count: 4
  slug: avalara-certattribute
- name: CertCaptureCustomer
  property_count: 10
  slug: avalara-certcapturecustomer
- name: CertificateCreateRequest
  property_count: 8
  slug: avalara-certificate-create-request
- name: CertificateListResponse
  property_count: 2
  slug: avalara-certificate-list-response
- name: CertificateModel
  property_count: 10
  slug: avalara-certificate-model
- name: Certificate
  property_count: 12
  slug: avalara-certificate
- name: CertificateCreateRequest
  property_count: 8
  slug: avalara-certificatecreaterequest
- name: CertificateListResponse
  property_count: 2
  slug: avalara-certificatelistresponse
- name: CertificateModel
  property_count: 10
  slug: avalara-certificatemodel
- name: ClassificationRequestDetail
  property_count: 6
  slug: avalara-classification-request-detail
- name: ClassificationRequestList
  property_count: 2
  slug: avalara-classification-request-list
- name: ClassificationRequestResponse
  property_count: 4
  slug: avalara-classification-request-response
- name: ClassificationRequest
  property_count: 2
  slug: avalara-classification-request
- name: ClassificationResultList
  property_count: 1
  slug: avalara-classification-result-list
- name: ClassificationItem
  property_count: 4
  slug: avalara-classificationitem
- name: ClassificationPrediction
  property_count: 4
  slug: avalara-classificationprediction
- name: ClassificationRequest
  property_count: 2
  slug: avalara-classificationrequest
- name: ClassificationRequestDetail
  property_count: 6
  slug: avalara-classificationrequestdetail
- name: ClassificationRequestList
  property_count: 2
  slug: avalara-classificationrequestlist
- name: ClassificationRequestResponse
  property_count: 4
  slug: avalara-classificationrequestresponse
- name: ClassificationRequestSummary
  property_count: 5
  slug: avalara-classificationrequestsummary
- name: ClassificationResult
  property_count: 6
  slug: avalara-classificationresult
- name: ClassificationResultList
  property_count: 1
  slug: avalara-classificationresultlist
- name: ClassifyRequest
  property_count: 5
  slug: avalara-classify-request
- name: ClassifyResponse
  property_count: 4
  slug: avalara-classify-response
- name: ClassifyRequest
  property_count: 5
  slug: avalara-classifyrequest
- name: ClassifyResponse
  property_count: 4
  slug: avalara-classifyresponse
- name: CommitRequest
  property_count: 2
  slug: avalara-commit-request
- name: CommitRequest
  property_count: 2
  slug: avalara-commitrequest
- name: CommitResponse
  property_count: 1
  slug: avalara-commitresponse
- name: CommitTransactionModel
  property_count: 1
  slug: avalara-committransactionmodel
- name: CompanyInitializationModel
  property_count: 16
  slug: avalara-company-initialization-model
- name: CompanyModel
  property_count: 15
  slug: avalara-company-model
- name: Avalara Company
  property_count: 18
  slug: avalara-company
- name: CompanyData
  property_count: 5
  slug: avalara-companydata
- name: CompanyInitializationModel
  property_count: 16
  slug: avalara-companyinitializationmodel
- name: CompanyList
  property_count: 2
  slug: avalara-companylist
- name: CompanyModel
  property_count: 15
  slug: avalara-companymodel
- name: CreateMultiDocumentModel
  property_count: 2
  slug: avalara-create-multi-document-model
- name: CreateTransactionModel
  property_count: 8
  slug: avalara-create-transaction-model
- name: CreateMultiDocumentModel
  property_count: 2
  slug: avalara-createmultidocumentmodel
- name: CreateTransactionModel
  property_count: 8
  slug: avalara-createtransactionmodel
- name: CustomerListResponse
  property_count: 2
  slug: avalara-customer-list-response
- name: CustomerModel
  property_count: 11
  slug: avalara-customer-model
- name: CustomerListResponse
  property_count: 2
  slug: avalara-customerlistresponse
- name: CustomerModel
  property_count: 11
  slug: avalara-customermodel
- name: DocumentDetail
  property_count: 13
  slug: avalara-document-detail
- name: DocumentList
  property_count: 2
  slug: avalara-document-list
- name: DocumentStatus
  property_count: 4
  slug: avalara-document-status
- name: DocumentSubmissionResponse
  property_count: 3
  slug: avalara-document-submission-response
- name: DocumentDetail
  property_count: 13
  slug: avalara-documentdetail
- name: DocumentEvent
  property_count: 3
  slug: avalara-documentevent
- name: DocumentList
  property_count: 2
  slug: avalara-documentlist
- name: DocumentStatus
  property_count: 4
  slug: avalara-documentstatus
- name: DocumentSubmissionResponse
  property_count: 3
  slug: avalara-documentsubmissionresponse
- name: DocumentSummary
  property_count: 8
  slug: avalara-documentsummary
- name: ErrorResponse
  property_count: 1
  slug: avalara-errorresponse
- name: ErrorResult
  property_count: 1
  slug: avalara-errorresult
- name: ExciseLicense
  property_count: 7
  slug: avalara-excise-license
- name: ExciseLocation
  property_count: 5
  slug: avalara-excise-location
- name: ExciseProduct
  property_count: 4
  slug: avalara-excise-product
- name: ExciseTransaction
  property_count: 7
  slug: avalara-excise-transaction
- name: ExciseAddress
  property_count: 6
  slug: avalara-exciseaddress
- name: ExciseLicense
  property_count: 7
  slug: avalara-exciselicense
- name: ExciseLocation
  property_count: 5
  slug: avalara-exciselocation
- name: ExciseProduct
  property_count: 4
  slug: avalara-exciseproduct
- name: ExciseTaxDetail
  property_count: 7
  slug: avalara-excisetaxdetail
- name: ExciseTransaction
  property_count: 7
  slug: avalara-excisetransaction
- name: Exclusion
  property_count: 4
  slug: avalara-exclusion
- name: FetchResult_CertificateModel
  property_count: 2
  slug: avalara-fetch-result-certificate-model
- name: FetchResult_CompanyModel
  property_count: 2
  slug: avalara-fetch-result-company-model
- name: FetchResult_CustomerModel
  property_count: 2
  slug: avalara-fetch-result-customer-model
- name: FetchResult_ItemModel
  property_count: 2
  slug: avalara-fetch-result-item-model
- name: FetchResult_LocationModel
  property_count: 2
  slug: avalara-fetch-result-location-model
- name: FetchResult_NexusModel
  property_count: 2
  slug: avalara-fetch-result-nexus-model
- name: FetchResult_TaxCodeModel
  property_count: 2
  slug: avalara-fetch-result-tax-code-model
- name: FetchResult_CertificateModel
  property_count: 2
  slug: avalara-fetchresult-certificatemodel
- name: FetchResult_CompanyModel
  property_count: 2
  slug: avalara-fetchresult-companymodel
- name: FetchResult_CustomerModel
  property_count: 2
  slug: avalara-fetchresult-customermodel
- name: FetchResult_ItemModel
  property_count: 2
  slug: avalara-fetchresult-itemmodel
- name: FetchResult_LocationModel
  property_count: 2
  slug: avalara-fetchresult-locationmodel
- name: FetchResult_NexusModel
  property_count: 2
  slug: avalara-fetchresult-nexusmodel
- name: FetchResult_TaxCodeModel
  property_count: 2
  slug: avalara-fetchresult-taxcodemodel
- name: FilingCalendarEntry
  property_count: 7
  slug: avalara-filing-calendar-entry
- name: FilingObligation
  property_count: 6
  slug: avalara-filing-obligation
- name: FilingResponse
  property_count: 4
  slug: avalara-filing-response
- name: FilingStatus
  property_count: 5
  slug: avalara-filing-status
- name: FilingSubmission
  property_count: 3
  slug: avalara-filing-submission
- name: FilingCalendarEntry
  property_count: 7
  slug: avalara-filingcalendarentry
- name: FilingObligation
  property_count: 6
  slug: avalara-filingobligation
- name: FilingResponse
  property_count: 4
  slug: avalara-filingresponse
- name: FilingStatus
  property_count: 5
  slug: avalara-filingstatus
- name: FilingSubmission
  property_count: 3
  slug: avalara-filingsubmission
- name: Form1099
  property_count: 11
  slug: avalara-form1099
- name: GeocodeRequest
  property_count: 6
  slug: avalara-geocode-request
- name: GeocodeResult
  property_count: 10
  slug: avalara-geocode-result
- name: GeocodeRequest
  property_count: 6
  slug: avalara-geocoderequest
- name: GeocodeResult
  property_count: 10
  slug: avalara-geocoderesult
- name: HSCodeDetail
  property_count: 7
  slug: avalara-hscode-detail
- name: HSCodeInfo
  property_count: 6
  slug: avalara-hscode-info
- name: HSCodeDetail
  property_count: 7
  slug: avalara-hscodedetail
- name: HSCodeInfo
  property_count: 6
  slug: avalara-hscodeinfo
- name: InteropDocumentRequest
  property_count: 4
  slug: avalara-interop-document-request
- name: InteropDocumentRequest
  property_count: 4
  slug: avalara-interopdocumentrequest
- name: InvoiceRequest
  property_count: 5
  slug: avalara-invoice-request
- name: InvoiceResponse
  property_count: 7
  slug: avalara-invoice-response
- name: Invoice
  property_count: 6
  slug: avalara-invoice
- name: InvoiceLine
  property_count: 7
  slug: avalara-invoiceline
- name: InvoiceRequest
  property_count: 5
  slug: avalara-invoicerequest
- name: InvoiceResponse
  property_count: 7
  slug: avalara-invoiceresponse
- name: InvoiceResult
  property_count: 2
  slug: avalara-invoiceresult
- name: ItemModel
  property_count: 6
  slug: avalara-item-model
- name: ItemModel
  property_count: 6
  slug: avalara-itemmodel
- name: LineItem
  property_count: 10
  slug: avalara-lineitem
- name: LineItemModel
  property_count: 8
  slug: avalara-lineitemmodel
- name: LineItemResult
  property_count: 2
  slug: avalara-lineitemresult
- name: LocationModel
  property_count: 11
  slug: avalara-location-model
- name: Location
  property_count: 7
  slug: avalara-location
- name: LocationModel
  property_count: 11
  slug: avalara-locationmodel
- name: LodgingTaxRateResponse
  property_count: 2
  slug: avalara-lodging-tax-rate-response
- name: LodgingTaxRateResponse
  property_count: 2
  slug: avalara-lodgingtaxrateresponse
- name: MandateList
  property_count: 2
  slug: avalara-mandate-list
- name: Mandate
  property_count: 7
  slug: avalara-mandate
- name: MandateList
  property_count: 2
  slug: avalara-mandatelist
- name: MultiDocumentLineItemModel
  property_count: 7
  slug: avalara-multidocumentlineitemmodel
- name: NexusModel
  property_count: 12
  slug: avalara-nexus-model
- name: NexusModel
  property_count: 12
  slug: avalara-nexusmodel
- name: OAuthError
  property_count: 2
  slug: avalara-oautherror
- name: OnboardingRequest
  property_count: 3
  slug: avalara-onboarding-request
- name: OnboardingRequest
  property_count: 3
  slug: avalara-onboardingrequest
- name: OrderResponse
  property_count: 4
  slug: avalara-order-response
- name: OrderResponse
  property_count: 4
  slug: avalara-orderresponse
- name: Party
  property_count: 4
  slug: avalara-party
- name: PayerCompany
  property_count: 7
  slug: avalara-payer-company
- name: PayerCompany
  property_count: 7
  slug: avalara-payercompany
- name: PingResultModel
  property_count: 7
  slug: avalara-ping-result-model
- name: PingResultModel
  property_count: 7
  slug: avalara-pingresultmodel
- name: RefundTransactionModel
  property_count: 5
  slug: avalara-refund-transaction-model
- name: RefundTransactionModel
  property_count: 5
  slug: avalara-refundtransactionmodel
- name: RegistrationList
  property_count: 2
  slug: avalara-registration-list
- name: Registration
  property_count: 9
  slug: avalara-registration
- name: RegistrationList
  property_count: 2
  slug: avalara-registrationlist
- name: RentalProperty
  property_count: 5
  slug: avalara-rental-property
- name: RentalProperty
  property_count: 5
  slug: avalara-rentalproperty
- name: ReturnList
  property_count: 2
  slug: avalara-return-list
- name: ReturnList
  property_count: 2
  slug: avalara-returnlist
- name: SalesOrder
  property_count: 3
  slug: avalara-sales-order
- name: SalesOrder
  property_count: 3
  slug: avalara-salesorder
- name: ServiceInfo
  property_count: 2
  slug: avalara-service-info
- name: ServiceInfo
  property_count: 2
  slug: avalara-serviceinfo
- name: SharedCompany
  property_count: 10
  slug: avalara-shared-company
- name: SharedContact
  property_count: 7
  slug: avalara-shared-contact
- name: SharedCompany
  property_count: 10
  slug: avalara-sharedcompany
- name: SharedContact
  property_count: 7
  slug: avalara-sharedcontact
- name: ShippingVerifyResult
  property_count: 7
  slug: avalara-shipping-verify-result
- name: SubmitDocumentRequest
  property_count: 4
  slug: avalara-submit-document-request
- name: SubmitDocumentRequest
  property_count: 4
  slug: avalara-submitdocumentrequest
- name: TaxDeterminationRequest
  property_count: 8
  slug: avalara-tax-determination-request
- name: TaxDeterminationResponse
  property_count: 3
  slug: avalara-tax-determination-response
- name: TaxProfile
  property_count: 4
  slug: avalara-tax-profile
- name: TaxRateModel
  property_count: 2
  slug: avalara-tax-rate-model
- name: TaxRuleModel
  property_count: 11
  slug: avalara-tax-rule-model
- name: TaxAuthorityInfo
  property_count: 4
  slug: avalara-taxauthorityinfo
- name: TaxCodeModel
  property_count: 7
  slug: avalara-taxcodemodel
- name: TaxDeterminationLine
  property_count: 4
  slug: avalara-taxdeterminationline
- name: TaxDeterminationRequest
  property_count: 8
  slug: avalara-taxdeterminationrequest
- name: TaxDeterminationResponse
  property_count: 3
  slug: avalara-taxdeterminationresponse
- name: TaxProfile
  property_count: 4
  slug: avalara-taxprofile
- name: TaxRateModel
  property_count: 2
  slug: avalara-taxratemodel
- name: TaxResult
  property_count: 16
  slug: avalara-taxresult
- name: TaxRuleModel
  property_count: 11
  slug: avalara-taxrulemodel
- name: TokenResponse
  property_count: 5
  slug: avalara-token-response
- name: TokenResponse
  property_count: 5
  slug: avalara-tokenresponse
- name: TransactionModel
  property_count: 13
  slug: avalara-transaction-model
- name: Avalara Tax Transaction
  property_count: 20
  slug: avalara-transaction
- name: TransactionAddressModel
  property_count: 8
  slug: avalara-transactionaddressmodel
- name: TransactionBatch
  property_count: 2
  slug: avalara-transactionbatch
- name: TransactionLine
  property_count: 10
  slug: avalara-transactionline
- name: TransactionLineModel
  property_count: 8
  slug: avalara-transactionlinemodel
- name: TransactionModel
  property_count: 13
  slug: avalara-transactionmodel
- name: TransactionParty
  property_count: 5
  slug: avalara-transactionparty
- name: TransactionSummary
  property_count: 10
  slug: avalara-transactionsummary
- name: TSPairModel
  property_count: 4
  slug: avalara-tspair-model
- name: TSPairModel
  property_count: 4
  slug: avalara-tspairmodel
- name: VATReturn
  property_count: 13
  slug: avalara-vatreturn
- name: VATTransaction
  property_count: 11
  slug: avalara-vattransaction
- name: VoidTransactionModel
  property_count: 1
  slug: avalara-void-transaction-model
- name: VoidTransactionModel
  property_count: 1
  slug: avalara-voidtransactionmodel
- name: W9Form
  property_count: 9
  slug: avalara-w9-form
- name: W9RequestResponse
  property_count: 5
  slug: avalara-w9-request-response
- name: W9Request
  property_count: 5
  slug: avalara-w9-request
- name: W9Form
  property_count: 9
  slug: avalara-w9form
- name: W9Request
  property_count: 5
  slug: avalara-w9request
- name: W9RequestResponse
  property_count: 5
  slug: avalara-w9requestresponse
- name: BrazilCompany
  property_count: 7
  slug: avatax-brazil-brazil-company
- name: BrazilParty
  property_count: 6
  slug: avatax-brazil-brazil-party
- name: BrazilTaxDetail
  property_count: 6
  slug: avatax-brazil-brazil-tax-detail
- name: CalculationLine
  property_count: 10
  slug: avatax-brazil-calculation-line
- name: CalculationRequest
  property_count: 2
  slug: avatax-brazil-calculation-request
- name: CalculationResponse
  property_count: 2
  slug: avatax-brazil-calculation-response
- name: CalculationResultLine
  property_count: 3
  slug: avatax-brazil-calculation-result-line
- name: InvoiceLine
  property_count: 7
  slug: avatax-brazil-invoice-line
- name: InvoiceRequest
  property_count: 5
  slug: avatax-brazil-invoice-request
- name: InvoiceResponse
  property_count: 7
  slug: avatax-brazil-invoice-response
- name: AccountModel
  property_count: 7
  slug: avatax-rest-account-model
- name: AddressInfo
  property_count: 9
  slug: avatax-rest-address-info
- name: AddressResolutionModel
  property_count: 5
  slug: avatax-rest-address-resolution-model
- name: AddressValidationInfo
  property_count: 8
  slug: avatax-rest-address-validation-info
- name: AdjustTransactionModel
  property_count: 3
  slug: avatax-rest-adjust-transaction-model
- name: BatchModel
  property_count: 8
  slug: avatax-rest-batch-model
- name: CertificateModel
  property_count: 10
  slug: avatax-rest-certificate-model
- name: CommitTransactionModel
  property_count: 1
  slug: avatax-rest-commit-transaction-model
- name: CompanyInitializationModel
  property_count: 16
  slug: avatax-rest-company-initialization-model
- name: CompanyModel
  property_count: 15
  slug: avatax-rest-company-model
- name: CreateMultiDocumentModel
  property_count: 2
  slug: avatax-rest-create-multi-document-model
- name: CreateTransactionModel
  property_count: 8
  slug: avatax-rest-create-transaction-model
- name: CustomerModel
  property_count: 11
  slug: avatax-rest-customer-model
- name: ErrorResult
  property_count: 1
  slug: avatax-rest-error-result
- name: FetchResult_CertificateModel
  property_count: 2
  slug: avatax-rest-fetch-result_-certificate-model
- name: FetchResult_CompanyModel
  property_count: 2
  slug: avatax-rest-fetch-result_-company-model
- name: FetchResult_CustomerModel
  property_count: 2
  slug: avatax-rest-fetch-result_-customer-model
- name: FetchResult_ItemModel
  property_count: 2
  slug: avatax-rest-fetch-result_-item-model
- name: FetchResult_LocationModel
  property_count: 2
  slug: avatax-rest-fetch-result_-location-model
- name: FetchResult_NexusModel
  property_count: 2
  slug: avatax-rest-fetch-result_-nexus-model
- name: FetchResult_TaxCodeModel
  property_count: 2
  slug: avatax-rest-fetch-result_-tax-code-model
- name: ItemModel
  property_count: 6
  slug: avatax-rest-item-model
- name: LineItemModel
  property_count: 8
  slug: avatax-rest-line-item-model
- name: LocationModel
  property_count: 11
  slug: avatax-rest-location-model
- name: MultiDocumentLineItemModel
  property_count: 7
  slug: avatax-rest-multi-document-line-item-model
- name: NexusModel
  property_count: 12
  slug: avatax-rest-nexus-model
- name: PingResultModel
  property_count: 7
  slug: avatax-rest-ping-result-model
- name: RefundTransactionModel
  property_count: 5
  slug: avatax-rest-refund-transaction-model
- name: TaxAuthorityInfo
  property_count: 4
  slug: avatax-rest-tax-authority-info
- name: TaxCodeModel
  property_count: 7
  slug: avatax-rest-tax-code-model
- name: TaxRateModel
  property_count: 2
  slug: avatax-rest-tax-rate-model
- name: TaxRuleModel
  property_count: 11
  slug: avatax-rest-tax-rule-model
- name: TransactionAddressModel
  property_count: 8
  slug: avatax-rest-transaction-address-model
- name: TransactionLineModel
  property_count: 8
  slug: avatax-rest-transaction-line-model
- name: TransactionModel
  property_count: 13
  slug: avatax-rest-transaction-model
- name: TransactionSummary
  property_count: 10
  slug: avatax-rest-transaction-summary
- name: VoidTransactionModel
  property_count: 1
  slug: avatax-rest-void-transaction-model
- name: AccountRegistration
  property_count: 7
  slug: business-account-registration
- name: AccountResponse
  property_count: 5
  slug: business-account-response
- name: OrderResponse
  property_count: 4
  slug: business-order-response
- name: SalesOrder
  property_count: 3
  slug: business-sales-order
- name: CertAttribute
  property_count: 4
  slug: certcapture-cert-attribute
- name: CertCaptureCustomer
  property_count: 10
  slug: certcapture-cert-capture-customer
- name: CertificateCreateRequest
  property_count: 8
  slug: certcapture-certificate-create-request
- name: CertificateListResponse
  property_count: 2
  slug: certcapture-certificate-list-response
- name: Certificate
  property_count: 12
  slug: certcapture-certificate
- name: CustomerListResponse
  property_count: 2
  slug: certcapture-customer-list-response
- name: CalcAdjRequest
  property_count: 3
  slug: communications-calc-adj-request
- name: CalcTaxesRequest
  property_count: 2
  slug: communications-calc-taxes-request
- name: CalcTaxesResponse
  property_count: 1
  slug: communications-calc-taxes-response
- name: CommitRequest
  property_count: 2
  slug: communications-commit-request
- name: CommitResponse
  property_count: 1
  slug: communications-commit-response
- name: CompanyData
  property_count: 5
  slug: communications-company-data
- name: Exclusion
  property_count: 4
  slug: communications-exclusion
- name: GeocodeRequest
  property_count: 6
  slug: communications-geocode-request
- name: GeocodeResult
  property_count: 10
  slug: communications-geocode-result
- name: InvoiceResult
  property_count: 2
  slug: communications-invoice-result
- name: Invoice
  property_count: 6
  slug: communications-invoice
- name: LineItemResult
  property_count: 2
  slug: communications-line-item-result
- name: LineItem
  property_count: 10
  slug: communications-line-item
- name: Location
  property_count: 7
  slug: communications-location
- name: ServiceInfo
  property_count: 2
  slug: communications-service-info
- name: TaxProfile
  property_count: 4
  slug: communications-tax-profile
- name: TaxResult
  property_count: 16
  slug: communications-tax-result
- name: TSPairModel
  property_count: 4
  slug: communications-ts-pair-model
- name: DocumentDetail
  property_count: 13
  slug: e-invoicing-document-detail
- name: DocumentEvent
  property_count: 3
  slug: e-invoicing-document-event
- name: DocumentList
  property_count: 2
  slug: e-invoicing-document-list
- name: DocumentStatus
  property_count: 4
  slug: e-invoicing-document-status
- name: DocumentSubmissionResponse
  property_count: 3
  slug: e-invoicing-document-submission-response
- name: DocumentSummary
  property_count: 8
  slug: e-invoicing-document-summary
- name: InteropDocumentRequest
  property_count: 4
  slug: e-invoicing-interop-document-request
- name: MandateList
  property_count: 2
  slug: e-invoicing-mandate-list
- name: Mandate
  property_count: 7
  slug: e-invoicing-mandate
- name: Party
  property_count: 4
  slug: e-invoicing-party
- name: SubmitDocumentRequest
  property_count: 4
  slug: e-invoicing-submit-document-request
- name: BusinessEntity
  property_count: 6
  slug: excise-business-entity
- name: ExciseAddress
  property_count: 6
  slug: excise-excise-address
- name: ExciseLicense
  property_count: 7
  slug: excise-excise-license
- name: ExciseLocation
  property_count: 5
  slug: excise-excise-location
- name: ExciseProduct
  property_count: 4
  slug: excise-excise-product
- name: ExciseTaxDetail
  property_count: 7
  slug: excise-excise-tax-detail
- name: ExciseTransaction
  property_count: 7
  slug: excise-excise-transaction
- name: TaxDeterminationLine
  property_count: 4
  slug: excise-tax-determination-line
- name: TaxDeterminationRequest
  property_count: 8
  slug: excise-tax-determination-request
- name: TaxDeterminationResponse
  property_count: 3
  slug: excise-tax-determination-response
- name: TransactionLine
  property_count: 10
  slug: excise-transaction-line
- name: TransactionParty
  property_count: 5
  slug: excise-transaction-party
- name: ClassificationPrediction
  property_count: 4
  slug: hs-code-classification-classification-prediction
- name: ClassifyRequest
  property_count: 5
  slug: hs-code-classification-classify-request
- name: ClassifyResponse
  property_count: 4
  slug: hs-code-classification-classify-response
- name: HSCodeInfo
  property_count: 6
  slug: hs-code-classification-hs-code-info
- name: ClassificationItem
  property_count: 4
  slug: item-classification-classification-item
- name: ClassificationRequestDetail
  property_count: 6
  slug: item-classification-classification-request-detail
- name: ClassificationRequestList
  property_count: 2
  slug: item-classification-classification-request-list
- name: ClassificationRequestResponse
  property_count: 4
  slug: item-classification-classification-request-response
- name: ClassificationRequest
  property_count: 2
  slug: item-classification-classification-request
- name: ClassificationRequestSummary
  property_count: 5
  slug: item-classification-classification-request-summary
- name: ClassificationResultList
  property_count: 1
  slug: item-classification-classification-result-list
- name: ClassificationResult
  property_count: 6
  slug: item-classification-classification-result
- name: HSCodeDetail
  property_count: 7
  slug: item-classification-hs-code-detail
- name: FilingObligation
  property_count: 6
  slug: mylodgetax-filing-obligation
- name: LodgingTaxRateResponse
  property_count: 2
  slug: mylodgetax-lodging-tax-rate-response
- name: RentalProperty
  property_count: 5
  slug: mylodgetax-rental-property
- name: OAuthError
  property_count: 2
  slug: portal-oauth-o-auth-error
- name: TokenResponse
  property_count: 5
  slug: portal-oauth-token-response
- name: CompanyList
  property_count: 2
  slug: shared-company-service-company-list
- name: SharedCompany
  property_count: 10
  slug: shared-company-service-shared-company
- name: SharedContact
  property_count: 7
  slug: shared-company-service-shared-contact
- name: FilingCalendarEntry
  property_count: 7
  slug: vat-reporting-filing-calendar-entry
- name: OnboardingRequest
  property_count: 3
  slug: vat-reporting-onboarding-request
- name: ReturnList
  property_count: 2
  slug: vat-reporting-return-list
- name: TransactionBatch
  property_count: 2
  slug: vat-reporting-transaction-batch
- name: VATReturn
  property_count: 13
  slug: vat-reporting-vat-return
- name: VATTransaction
  property_count: 11
  slug: vat-reporting-vat-transaction
json_structures:
- name: 1099 W9 Filing Response Structure
  property_count: 4
  slug: 1099-w9-filing-response-structure
- name: 1099 W9 Filing Status Structure
  property_count: 5
  slug: 1099-w9-filing-status-structure
- name: 1099 W9 Filing Submission Structure
  property_count: 3
  slug: 1099-w9-filing-submission-structure
- name: 1099 W9 Form1099 Structure
  property_count: 11
  slug: 1099-w9-form1099-structure
- name: 1099 W9 Payer Company Structure
  property_count: 7
  slug: 1099-w9-payer-company-structure
- name: 1099 W9 W9 Form Structure
  property_count: 9
  slug: 1099-w9-w9-form-structure
- name: 1099 W9 W9 Request Response Structure
  property_count: 5
  slug: 1099-w9-w9-request-response-structure
- name: 1099 W9 W9 Request Structure
  property_count: 5
  slug: 1099-w9-w9-request-structure
- name: Activation Service Registration List Structure
  property_count: 2
  slug: activation-service-registration-list-structure
- name: Activation Service Registration Structure
  property_count: 9
  slug: activation-service-registration-structure
- name: Avalara Company Structure
  property_count: 18
  slug: avalara-company-structure
- name: Avalara Structure
  property_count: 0
  slug: avalara-structure
- name: Avatax Brazil Brazil Company Structure
  property_count: 7
  slug: avatax-brazil-brazil-company-structure
- name: Avatax Brazil Brazil Party Structure
  property_count: 6
  slug: avatax-brazil-brazil-party-structure
- name: Avatax Brazil Brazil Tax Detail Structure
  property_count: 6
  slug: avatax-brazil-brazil-tax-detail-structure
- name: Avatax Brazil Calculation Line Structure
  property_count: 10
  slug: avatax-brazil-calculation-line-structure
- name: Avatax Brazil Calculation Request Structure
  property_count: 2
  slug: avatax-brazil-calculation-request-structure
- name: Avatax Brazil Calculation Response Structure
  property_count: 2
  slug: avatax-brazil-calculation-response-structure
- name: Avatax Brazil Calculation Result Line Structure
  property_count: 3
  slug: avatax-brazil-calculation-result-line-structure
- name: Avatax Brazil Invoice Line Structure
  property_count: 7
  slug: avatax-brazil-invoice-line-structure
- name: Avatax Brazil Invoice Request Structure
  property_count: 5
  slug: avatax-brazil-invoice-request-structure
- name: Avatax Brazil Invoice Response Structure
  property_count: 7
  slug: avatax-brazil-invoice-response-structure
- name: Avatax Rest Account Model Structure
  property_count: 7
  slug: avatax-rest-account-model-structure
- name: Avatax Rest Address Info Structure
  property_count: 9
  slug: avatax-rest-address-info-structure
- name: Avatax Rest Address Resolution Model Structure
  property_count: 5
  slug: avatax-rest-address-resolution-model-structure
- name: Avatax Rest Address Validation Info Structure
  property_count: 8
  slug: avatax-rest-address-validation-info-structure
- name: Avatax Rest Adjust Transaction Model Structure
  property_count: 3
  slug: avatax-rest-adjust-transaction-model-structure
- name: Avatax Rest Certificate Model Structure
  property_count: 10
  slug: avatax-rest-certificate-model-structure
- name: Avatax Rest Commit Transaction Model Structure
  property_count: 1
  slug: avatax-rest-commit-transaction-model-structure
- name: Avatax Rest Company Initialization Model Structure
  property_count: 15
  slug: avatax-rest-company-initialization-model-structure
- name: Avatax Rest Company Model Structure
  property_count: 15
  slug: avatax-rest-company-model-structure
- name: Avatax Rest Create Multi Document Model Structure
  property_count: 2
  slug: avatax-rest-create-multi-document-model-structure
- name: Avatax Rest Customer Model Structure
  property_count: 11
  slug: avatax-rest-customer-model-structure
- name: Avatax Rest Error Result Structure
  property_count: 1
  slug: avatax-rest-error-result-structure
- name: Avatax Rest Fetch Result_ Certificate Model Structure
  property_count: 2
  slug: avatax-rest-fetch-result_-certificate-model-structure
- name: Avatax Rest Fetch Result_ Company Model Structure
  property_count: 2
  slug: avatax-rest-fetch-result_-company-model-structure
- name: Avatax Rest Fetch Result_ Customer Model Structure
  property_count: 2
  slug: avatax-rest-fetch-result_-customer-model-structure
- name: Avatax Rest Fetch Result_ Item Model Structure
  property_count: 2
  slug: avatax-rest-fetch-result_-item-model-structure
- name: Avatax Rest Fetch Result_ Location Model Structure
  property_count: 2
  slug: avatax-rest-fetch-result_-location-model-structure
- name: Avatax Rest Fetch Result_ Nexus Model Structure
  property_count: 2
  slug: avatax-rest-fetch-result_-nexus-model-structure
- name: Avatax Rest Fetch Result_ Tax Code Model Structure
  property_count: 2
  slug: avatax-rest-fetch-result_-tax-code-model-structure
- name: Avatax Rest Item Model Structure
  property_count: 6
  slug: avatax-rest-item-model-structure
- name: Avatax Rest Line Item Model Structure
  property_count: 8
  slug: avatax-rest-line-item-model-structure
- name: Avatax Rest Location Model Structure
  property_count: 11
  slug: avatax-rest-location-model-structure
- name: Avatax Rest Multi Document Line Item Model Structure
  property_count: 7
  slug: avatax-rest-multi-document-line-item-model-structure
- name: Avatax Rest Nexus Model Structure
  property_count: 12
  slug: avatax-rest-nexus-model-structure
- name: Avatax Rest Ping Result Model Structure
  property_count: 7
  slug: avatax-rest-ping-result-model-structure
- name: Avatax Rest Refund Transaction Model Structure
  property_count: 5
  slug: avatax-rest-refund-transaction-model-structure
- name: Avatax Rest Tax Authority Info Structure
  property_count: 4
  slug: avatax-rest-tax-authority-info-structure
- name: Avatax Rest Tax Code Model Structure
  property_count: 7
  slug: avatax-rest-tax-code-model-structure
- name: Avatax Rest Tax Rule Model Structure
  property_count: 11
  slug: avatax-rest-tax-rule-model-structure
- name: Avatax Rest Transaction Address Model Structure
  property_count: 8
  slug: avatax-rest-transaction-address-model-structure
- name: Avatax Rest Transaction Line Model Structure
  property_count: 8
  slug: avatax-rest-transaction-line-model-structure
- name: Avatax Rest Transaction Summary Structure
  property_count: 10
  slug: avatax-rest-transaction-summary-structure
- name: Avatax Rest Void Transaction Model Structure
  property_count: 1
  slug: avatax-rest-void-transaction-model-structure
- name: Business Account Registration Structure
  property_count: 7
  slug: business-account-registration-structure
- name: Business Account Response Structure
  property_count: 5
  slug: business-account-response-structure
- name: Business Order Response Structure
  property_count: 4
  slug: business-order-response-structure
- name: Business Sales Order Structure
  property_count: 3
  slug: business-sales-order-structure
- name: Certcapture Cert Attribute Structure
  property_count: 4
  slug: certcapture-cert-attribute-structure
- name: Certcapture Cert Capture Customer Structure
  property_count: 10
  slug: certcapture-cert-capture-customer-structure
- name: Certcapture Certificate Create Request Structure
  property_count: 8
  slug: certcapture-certificate-create-request-structure
- name: Certcapture Certificate List Response Structure
  property_count: 2
  slug: certcapture-certificate-list-response-structure
- name: Certcapture Certificate Structure
  property_count: 12
  slug: certcapture-certificate-structure
- name: Certcapture Customer List Response Structure
  property_count: 2
  slug: certcapture-customer-list-response-structure
- name: Communications Calc Adj Request Structure
  property_count: 3
  slug: communications-calc-adj-request-structure
- name: Communications Calc Taxes Request Structure
  property_count: 2
  slug: communications-calc-taxes-request-structure
- name: Communications Calc Taxes Response Structure
  property_count: 1
  slug: communications-calc-taxes-response-structure
- name: Communications Commit Request Structure
  property_count: 2
  slug: communications-commit-request-structure
- name: Communications Commit Response Structure
  property_count: 1
  slug: communications-commit-response-structure
- name: Communications Company Data Structure
  property_count: 5
  slug: communications-company-data-structure
- name: Communications Exclusion Structure
  property_count: 4
  slug: communications-exclusion-structure
- name: Communications Geocode Request Structure
  property_count: 6
  slug: communications-geocode-request-structure
- name: Communications Geocode Result Structure
  property_count: 10
  slug: communications-geocode-result-structure
- name: Communications Invoice Result Structure
  property_count: 2
  slug: communications-invoice-result-structure
- name: Communications Invoice Structure
  property_count: 6
  slug: communications-invoice-structure
- name: Communications Line Item Result Structure
  property_count: 2
  slug: communications-line-item-result-structure
- name: Communications Line Item Structure
  property_count: 10
  slug: communications-line-item-structure
- name: Communications Location Structure
  property_count: 7
  slug: communications-location-structure
- name: Communications Service Info Structure
  property_count: 2
  slug: communications-service-info-structure
- name: Communications Tax Profile Structure
  property_count: 4
  slug: communications-tax-profile-structure
- name: Communications Tax Result Structure
  property_count: 16
  slug: communications-tax-result-structure
- name: Communications Ts Pair Model Structure
  property_count: 4
  slug: communications-ts-pair-model-structure
- name: E Invoicing Document Detail Structure
  property_count: 13
  slug: e-invoicing-document-detail-structure
- name: E Invoicing Document Event Structure
  property_count: 3
  slug: e-invoicing-document-event-structure
- name: E Invoicing Document List Structure
  property_count: 2
  slug: e-invoicing-document-list-structure
- name: E Invoicing Document Status Structure
  property_count: 4
  slug: e-invoicing-document-status-structure
- name: E Invoicing Document Submission Response Structure
  property_count: 3
  slug: e-invoicing-document-submission-response-structure
- name: E Invoicing Document Summary Structure
  property_count: 8
  slug: e-invoicing-document-summary-structure
- name: E Invoicing Interop Document Request Structure
  property_count: 4
  slug: e-invoicing-interop-document-request-structure
- name: E Invoicing Mandate List Structure
  property_count: 2
  slug: e-invoicing-mandate-list-structure
- name: E Invoicing Mandate Structure
  property_count: 7
  slug: e-invoicing-mandate-structure
- name: E Invoicing Party Structure
  property_count: 4
  slug: e-invoicing-party-structure
- name: E Invoicing Submit Document Request Structure
  property_count: 4
  slug: e-invoicing-submit-document-request-structure
- name: Excise Business Entity Structure
  property_count: 6
  slug: excise-business-entity-structure
- name: Excise Excise Address Structure
  property_count: 6
  slug: excise-excise-address-structure
- name: Excise Excise License Structure
  property_count: 7
  slug: excise-excise-license-structure
- name: Excise Excise Location Structure
  property_count: 5
  slug: excise-excise-location-structure
- name: Excise Excise Product Structure
  property_count: 4
  slug: excise-excise-product-structure
- name: Excise Excise Tax Detail Structure
  property_count: 7
  slug: excise-excise-tax-detail-structure
- name: Excise Excise Transaction Structure
  property_count: 7
  slug: excise-excise-transaction-structure
- name: Excise Tax Determination Line Structure
  property_count: 4
  slug: excise-tax-determination-line-structure
- name: Excise Tax Determination Request Structure
  property_count: 8
  slug: excise-tax-determination-request-structure
- name: Excise Tax Determination Response Structure
  property_count: 3
  slug: excise-tax-determination-response-structure
- name: Excise Transaction Line Structure
  property_count: 10
  slug: excise-transaction-line-structure
- name: Excise Transaction Party Structure
  property_count: 5
  slug: excise-transaction-party-structure
- name: Hs Code Classification Classification Prediction Structure
  property_count: 4
  slug: hs-code-classification-classification-prediction-structure
- name: Hs Code Classification Classify Request Structure
  property_count: 5
  slug: hs-code-classification-classify-request-structure
- name: Hs Code Classification Classify Response Structure
  property_count: 4
  slug: hs-code-classification-classify-response-structure
- name: Hs Code Classification Hs Code Info Structure
  property_count: 6
  slug: hs-code-classification-hs-code-info-structure
- name: Item Classification Classification Item Structure
  property_count: 4
  slug: item-classification-classification-item-structure
- name: Item Classification Classification Request Detail Structure
  property_count: 6
  slug: item-classification-classification-request-detail-structure
- name: Item Classification Classification Request List Structure
  property_count: 2
  slug: item-classification-classification-request-list-structure
- name: Item Classification Classification Request Response Structure
  property_count: 4
  slug: item-classification-classification-request-response-structure
- name: Item Classification Classification Request Structure
  property_count: 2
  slug: item-classification-classification-request-structure
- name: Item Classification Classification Request Summary Structure
  property_count: 5
  slug: item-classification-classification-request-summary-structure
- name: Item Classification Classification Result List Structure
  property_count: 1
  slug: item-classification-classification-result-list-structure
- name: Item Classification Classification Result Structure
  property_count: 6
  slug: item-classification-classification-result-structure
- name: Item Classification Hs Code Detail Structure
  property_count: 7
  slug: item-classification-hs-code-detail-structure
- name: Mylodgetax Filing Obligation Structure
  property_count: 6
  slug: mylodgetax-filing-obligation-structure
- name: Mylodgetax Lodging Tax Rate Response Structure
  property_count: 2
  slug: mylodgetax-lodging-tax-rate-response-structure
- name: Mylodgetax Rental Property Structure
  property_count: 5
  slug: mylodgetax-rental-property-structure
- name: Portal Oauth O Auth Error Structure
  property_count: 2
  slug: portal-oauth-o-auth-error-structure
- name: Portal Oauth Token Response Structure
  property_count: 5
  slug: portal-oauth-token-response-structure
- name: Shared Company Service Company List Structure
  property_count: 2
  slug: shared-company-service-company-list-structure
- name: Shared Company Service Shared Company Structure
  property_count: 10
  slug: shared-company-service-shared-company-structure
- name: Shared Company Service Shared Contact Structure
  property_count: 7
  slug: shared-company-service-shared-contact-structure
- name: Vat Reporting Filing Calendar Entry Structure
  property_count: 7
  slug: vat-reporting-filing-calendar-entry-structure
- name: Vat Reporting Onboarding Request Structure
  property_count: 3
  slug: vat-reporting-onboarding-request-structure
- name: Vat Reporting Return List Structure
  property_count: 2
  slug: vat-reporting-return-list-structure
- name: Vat Reporting Transaction Batch Structure
  property_count: 2
  slug: vat-reporting-transaction-batch-structure
- name: Vat Reporting Vat Return Structure
  property_count: 13
  slug: vat-reporting-vat-return-structure
- name: Vat Reporting Vat Transaction Structure
  property_count: 11
  slug: vat-reporting-vat-transaction-structure
jsonld:
- class_count: 0
  name: Avalara Context
  property_count: 11
  slug: avalara-context
layout: provider
modified: '2026-06-20'
name: Avalara
nav: Providers
network: true
overview: 'Avalara publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 73 APIs, including 1099 Forms API, Addresses API, AdvancedRules API, and 70 more. Tagged areas include Tax, Avalara, Accounting, Tax Compliance, and Sales Tax.


  The Avalara catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Avalara''s developer surface includes API reference, pricing, authentication, sandbox, changelog, engineering blog, support, and 109 more developer resources.'
plans:
- name: Avalara Plans Pricing
  plan_count: 4
  slug: avalara-plans-pricing
- name: Avalara Price Estimates
  plan_count: 0
  slug: avalara-price-estimates
random_paper: 8
rate_limits:
- limit_count: 2
  name: Avalara Rate Limits
  slug: avalara-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Avalara — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 3
  slug: avalara-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Avalara — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: avalara-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Avalara API Rules
  rule_count: 59
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 15
  slug: avalara-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Avalara API Rules
  rule_count: 26
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 13
  slug: avalara-spectral-rules
scopes:
- name: Avalara Scopes
  scope_count: 24
  slug: avalara-scopes
  summary_line: 24 scopes
score:
  band: exemplar
  composite: 73.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 70.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.38
  coverage:
    artifact_dirs: 50
    catalog_earned: 73.5
    catalog_earned_first_party: 12.0
    catalog_gap: 41.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 72.2
    developer_ergonomics: 80.7
    discoverability: 73.3
    operational_transparency: 45.2
  previous_composite: 73.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 79.6
      derived: 0
      marker_coverage: 2.9
      total: 68
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/avalara/avalara-2026-06-20T172715.png
security:
- kind: authentication
  name: Avalara Authentication
  slug: avalara-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Avalara Domain Security
  slug: avalara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Avalara Trust Center
  slug: avalara-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: avalara-create-and-commit-transaction
  slug: avalara-create-and-commit-transaction
  url: https://artifacts.apis.io/avalara/skills/avalara-create-and-commit-transaction.md
- name: avalara-create-and-get-order
  slug: avalara-create-and-get-order
  url: https://artifacts.apis.io/avalara/skills/avalara-create-and-get-order.md
- name: avalara-create-and-retrieve-account
  slug: avalara-create-and-retrieve-account
  url: https://artifacts.apis.io/avalara/skills/avalara-create-and-retrieve-account.md
- name: avalara-create-and-retrieve-customer
  slug: avalara-create-and-retrieve-customer
  url: https://artifacts.apis.io/avalara/skills/avalara-create-and-retrieve-customer.md
- name: avalara-process-batch
  slug: avalara-process-batch
  url: https://artifacts.apis.io/avalara/skills/avalara-process-batch.md
slug: avalara
tags:
- Tax
- Avalara
- Accounting
- Tax Compliance
- Sales Tax
- VAT
- E-Invoicing
- Accounting Software
- Enterprise Software
- Business Licensing
use_cases:
- description: Automatically calculate and collect sales tax on every transaction across all US jurisdictions.
  name: E-Commerce Tax Compliance
- description: Digitally collect and validate tax exemption certificates from B2B customers at checkout.
  name: Exemption Certificate Automation
- description: Calculate import duties, customs fees, and VAT for international shipments.
  name: Cross-Border Import Duties
- description: Comply with country-specific e-invoicing requirements for EU, LATAM, and APAC markets.
  name: E-Invoicing Mandates
- description: Automate collection and e-filing of 1099, W-9, W-2, and 1042-S forms with the IRS.
  name: 1099 Form Filing
- description: Calculate telecom and communications taxes for voice, data, VoIP, and streaming services.
  name: Communications Tax
- description: Manage short-term rental lodging taxes across all US jurisdictions for marketplaces.
  name: Lodging Tax Management
- description: Automate VAT return preparation and filing across European and global jurisdictions.
  name: VAT Return Filing
website: https://www.avalara.com/
---
