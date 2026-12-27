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
  - rate-limits
  - security
  trial: false
  try_now: false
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
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 128
  human_in_the_loop: 0
  name: Accruent Agentic Access
  operation_count: 255
  slug: accruent-agentic-access
  summary_line: 255 operations · 128 acting
api_count: 1
apis:
- description: REST API for Accruent Siterra, the wireless/telecom site and project lifecycle management product, fronted by the Accruent Developer Network on Azure API Management. Subscription-key auth via the accr
  name: Siterra API
  slug: siterra-api
- description: REST APIs for Accruent Meridian Cloud engineering document management — asset APIs, relationship APIs and contractor package APIs used by PowerWeb, Meridian Portal, Meridian Explorer and Meridian Mobi
  name: Meridian Cloud API
  slug: meridian-cloud-api
- description: RESTful API layer for Accruent EMS space and event scheduling, documented as a Platform as a Service surface with JWT authentication. The Swagger UI ships with the deployment rather than on a public h
  name: EMS Platform Services
  slug: ems-platform-services
- description: RESTful API for Accruent Lucernex IWMS / lease accounting. Documented on the public customer help site, but the schema browser and console are served from the customer's own tenancy at {tenant-url}/en
  name: Lucernex REST API
  slug: lucernex-rest-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The AssetDocuments API from Accruent — 4 operation(s) for assetdocuments.
  name: Accruent Asset Documents API
  phrasing_intents:
  - id: AssetDocuments_Get
    intent: List documents attached to an asset
    question: What documents are attached to a particular asset?
  - id: AssetDocuments_Post
    intent: Attach a document to an asset
    question: How do I attach a new document to an asset?
  - id: getAssetsByAssetPKDocumentsByPK
    intent: Get one document on an asset
    question: Can I fetch a single document attached to an asset?
  - id: getAssetDocuments
    intent: List all asset document records
    question: Which documents are recorded across all assets?
  - id: getAssetDocumentsByAssetPK
    intent: List documents for an asset by its primary key
    question: Which files are linked to the asset with a given assetPK in Maintenance Connection?
  - id: postAssetDocumentsByAssetPK
    intent: Attach a document to an asset
    question: How do I attach a document to an asset by its asset ID?
  phrasing_ops: 6
  slug: accruent-assetdocuments-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The AssetImages API from Accruent — 4 operation(s) for assetimages.
  name: Accruent Asset Images API
  phrasing_intents:
  - id: AssetImages_Get
    intent: List images attached to an asset
    question: What photos are already attached to an asset?
  - id: AssetImages_Post
    intent: Attach a new image to an asset
    question: How do I add a photo to an asset?
  - id: getAssetsByAssetPKImagesByImagePK
    intent: Get one image on an asset
    question: Can I fetch a single photo from an asset?
  - id: getAssetImages
    intent: List images for assets in an account
    question: What images have I uploaded for my assets?
  - id: getAssetImagesByAssetPK
    intent: List images for an asset by its ID
    question: Can I list only the images for one asset by its ID?
  - id: postAssetImagesByAssetPK
    intent: Upload an image to an asset by its ID
    question: Can I upload a photo to an asset using only its asset ID?
  phrasing_ops: 6
  slug: accruent-assetimages-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The AssetMeterHistory API from Accruent — 6 operation(s) for assetmeterhistory.
  name: Accruent Asset Meter History API
  phrasing_intents:
  - id: AssetMeterHistory_GetMeterHistoryForAsset
    intent: List meter readings for an asset
    question: What meter readings have been recorded for a piece of equipment?
  - id: AssetMeterHistory_Post
    intent: Record a new meter reading for an asset
    question: How do I log a new meter reading for an asset?
  - id: AssetMeterHistory_GetMeterHistoryRecord
    intent: Get one meter history record for an asset
    question: What were the meter readings on a specific meter history record?
  - id: AssetMeterHistory_Put
    intent: Update a meter history record for an asset
    question: How do I correct a meter reading on an asset's history?
  - id: getAssetsByAssetPKMeternumberhistory
    intent: List a meter reading history for an asset
    question: How do I see the meter reading history for an asset?
  - id: putAssetsByAssetPKMeternumberhistory
    intent: Update an asset's meter history record
    question: How do I correct an existing meter reading for an asset?
  - id: postAssetsByAssetPKMeternumberhistory
    intent: Record a meter number history entry
    question: How do I log a new meter number for an asset?
  - id: AssetMeterHistory_GetMeterNumberHistory
    intent: Get meter number history for an asset
    question: What meter number history exists for a given meter number?
  phrasing_ops: 13
  slug: accruent-assetmeterhistory-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Assets API from Accruent — 2 operation(s) for assets.
  name: Accruent Assets API
  phrasing_intents:
  - id: Assets_Get
    intent: List all assets
    question: What assets are tracked in Maintenance Connection?
  - id: Assets_Put
    intent: Replace all assets
    question: How do I overwrite every asset record at once?
  - id: Assets_Post
    intent: Create assets in bulk
    question: Can I create many assets in one request?
  - id: getAssetsByAssetPK
    intent: Get an asset
    question: How do I look up one asset by its primary key?
  - id: putAssetsByAssetPK
    intent: Update an asset
    question: How do I update an existing asset's details?
  - id: postAssetsByAssetPK
    intent: Create an asset
    question: How do I create a new asset?
  phrasing_ops: 6
  slug: accruent-assets-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The AssetSpecifications API from Accruent — 4 operation(s) for assetspecifications.
  name: Accruent Asset Specifications API
  phrasing_intents:
  - id: AssetSpecifications_Get
    intent: Get one specification of an asset
    question: How do I read a single specification on an asset?
  - id: AssetSpecifications_Put
    intent: Update an asset specification
    question: How do I change the value of an existing asset specification?
  - id: AssetSpecifications_GetSpecificationsForAsset
    intent: List specifications of an asset
    question: What specifications are recorded for a given asset?
  - id: AssetSpecifications_Post
    intent: Attach asset specifications
    question: How do I add a specification to an asset?
  - id: getAssetSpecifications
    intent: List all asset specifications
    question: Which specifications are defined across all assets?
  - id: putAssetSpecifications
    intent: Save asset specifications
    question: How do I save a set of asset specifications?
  - id: getAssetSpecificationsByAssetPK
    intent: Get an asset's specifications
    question: What specifications are on an asset?
  - id: putAssetSpecificationsByAssetPK
    intent: Update an asset specification by PK on an asset
    question: How do I change an asset specification when I know both the asset and the specification PK?
  phrasing_ops: 9
  slug: accruent-assetspecifications-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Classifications API from Accruent — 2 operation(s) for classifications.
  name: Accruent Classifications API
  phrasing_intents:
  - id: Classifications_Get
    intent: List equipment classifications
    question: What equipment classifications are configured in Maintenance Connection?
  - id: Classifications_Put
    intent: Replace all equipment classifications
    question: How do I overwrite every equipment classification at once?
  - id: Classifications_Post
    intent: Create an equipment classification
    question: How do I add a new equipment classification?
  - id: getClassificationsByClassificationPK
    intent: Get an equipment classification
    question: How do I look up one equipment classification by its ID?
  - id: putClassificationsByClassificationPK
    intent: Update an equipment classification
    question: How do I edit an existing equipment classification?
  phrasing_ops: 5
  slug: accruent-classifications-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Companies API from Accruent — 2 operation(s) for companies.
  name: Accruent Companies API
  phrasing_intents:
  - id: Companies_Get
    intent: List companies
    question: Which companies are set up in Maintenance Connection?
  - id: Companies_Put
    intent: Replace the company list
    question: How do I overwrite the entire company list at once?
  - id: Companies_Post
    intent: Create a company
    question: How do I add a new company?
  - id: getCompaniesByCompanyPK
    intent: Get a company
    question: What are the details of one company?
  - id: putCompaniesByCompanyPK
    intent: Update a company
    question: How do I change a company's details?
  phrasing_ops: 5
  slug: accruent-companies-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The ExternalInterface API from Accruent — 2 operation(s) for externalinterface.
  name: Accruent External Interface API
  phrasing_intents:
  - id: ExternalInterface_Get
    intent: Get the external interface
    question: What does the external interface endpoint return?
  - id: ExternalInterface_Post
    intent: Create an external interface
    question: How do I create an external interface?
  - id: getExternalInterfaceByExternalInterfacePK
    intent: Get an external interface
    question: How do I look up one external interface by its primary key?
  - id: ExternalInterface_Put
    intent: Update an external interface
    question: How do I rename an existing external interface?
  phrasing_ops: 4
  slug: accruent-externalinterface-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Invoices API from Accruent — 4 operation(s) for invoices.
  name: Accruent Invoices API
  phrasing_intents:
  - id: Invoices_Get
    intent: List invoices
    question: What invoices have been issued?
  - id: Invoices_Put
    intent: Replace all invoices
    question: Can I overwrite every invoice in one call?
  - id: Invoices_Post
    intent: Create an invoice from a purchase order
    question: How do I create an invoice for a purchase order?
  - id: getInvoicesByInvoicePK
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: putInvoicesByInvoicePK
    intent: Update an invoice
    question: How do I change the subtotal or tax on an invoice?
  - id: getPurchaseOrdersByPurchaseOrderPKInvoicesByInvoicePK
    intent: Get an invoice on a purchase order
    question: What does a particular invoice on a purchase order look like?
  - id: putPurchaseOrdersByPurchaseOrderPKInvoicesByInvoicePK
    intent: Update an invoice on a purchase order
    question: How do I edit an invoice that belongs to a purchase order?
  - id: Invoices_GetInvoicesForPurchaseOrder
    intent: List invoices for a purchase order
    question: Which invoices are attached to a purchase order?
  phrasing_ops: 9
  slug: accruent-invoices-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Labors API from Accruent — 2 operation(s) for labors.
  name: Accruent Labors API
  phrasing_intents:
  - id: Labors_Get
    intent: List laborers
    question: Which laborers are set up in Maintenance Connection?
  - id: Labors_Put
    intent: Replace all laborers
    question: How do I replace the entire laborer list with a new set?
  - id: Labors_Post
    intent: Create a laborer
    question: How do I add a new laborer?
  - id: getLaborsByLaborPK
    intent: Get a laborer
    question: What are the details of one laborer?
  - id: putLaborsByLaborPK
    intent: Update a laborer
    question: How do I change a laborer's name or craft?
  - id: postLaborsByLaborPK
    intent: Track a labor hour against a labor code
    question: How do I record a labor hour for a specific labor code?
  phrasing_ops: 6
  slug: accruent-labors-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Log API from Accruent — 2 operation(s) for log.
  name: Accruent Log API
  phrasing_intents:
  - id: Log_Get
    intent: List log entries
    question: How do I see the log entries from the maintenance connection?
  - id: Log_Post
    intent: Send a log entry
    question: How do I post a new log entry to the maintenance connection?
  - id: getLogsByLogPK
    intent: Get one log entry
    question: How do I fetch a single log entry by its primary key?
  phrasing_ops: 3
  slug: accruent-log-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The LookupTableValues API from Accruent — 4 operation(s) for lookuptablevalues.
  name: Accruent Lookup Table Values API
  phrasing_intents:
  - id: LookupTableValues_Get
    intent: List values of a lookup table
    question: What values are in a lookup table?
  - id: LookupTableValues_Post
    intent: Add a value to a lookup table
    question: How do I add a new entry to a lookup table?
  - id: getLookupTablesByLookupTableIDValuesByCodeName
    intent: Get one value of a lookup table
    question: How do I fetch a single lookup table entry by its code name?
  - id: LookupTableValues_Put
    intent: Update a lookup table value
    question: How do I change an existing lookup table entry?
  - id: getLookupTableValues
    intent: List all lookup tables
    question: Which lookup tables exist in the system?
  - id: putLookupTableValues
    intent: Update all lookup tables
    question: Can I update every lookup table in one call?
  - id: getLookupTableValuesByLookupTableID
    intent: Get one lookup table
    question: How do I fetch a single lookup table by its ID?
  - id: putLookupTableValuesByLookupTableID
    intent: Update a lookup table value by code name
    question: How do I change the description of a choice in a lookup table?
  phrasing_ops: 9
  slug: accruent-lookuptablevalues-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The PartDocuments API from Accruent — 4 operation(s) for partdocuments.
  name: Accruent Part Documents API
  phrasing_intents:
  - id: PartDocuments_Get
    intent: List documents attached to a part
    question: What documents are attached to a part?
  - id: PartDocuments_Post
    intent: Attach a document to a part
    question: How do I attach a document to a part?
  - id: getPartsByPartPKDocumentsByPK
    intent: Get one document on a part
    question: Can I fetch a single document attached to a part?
  - id: getPartDocuments
    intent: List all part documents
    question: Which parts have documents attached?
  - id: getPartDocumentsByPartPK
    intent: Get the documents attached to one part
    question: Which documents are linked to a particular part key in Maintenance Connection?
  - id: postPartDocumentsByPartPK
    intent: Attach a document to a part
    question: How do I attach a document to a part using the /PartDocuments endpoint?
  phrasing_ops: 6
  slug: accruent-partdocuments-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The PartLocations API from Accruent — 4 operation(s) for partlocations.
  name: Accruent Part Locations API
  phrasing_intents:
  - id: PartLocations_Get
    intent: List storage locations for a part
    question: Which bins and lots hold a particular part?
  - id: PartLocations_Post
    intent: Add a storage location for a part
    question: How do I record a new bin or lot for a part?
  - id: getPartsByPartPKLocationsByPartLocationPK
    intent: Get one location of a part
    question: How many units of a part are in one specific bin?
  - id: PartLocations_Put
    intent: Update a part's location
    question: How do I change the bin or lot of a part location?
  - id: getPartLocations
    intent: List all part locations
    question: Which parts have storage locations recorded?
  - id: putPartLocations
    intent: Update all part locations
    question: How do I bulk update every part location at once?
  - id: postPartLocations
    intent: Record a location for a part
    question: How do I store the location where a part is kept?
  - id: getPartLocationsByPartLocationPK
    intent: Get a part location by its ID
    question: How do I look up a part location by its location ID?
  phrasing_ops: 9
  slug: accruent-partlocations-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Parts API from Accruent — 2 operation(s) for parts.
  name: Accruent Parts API
  phrasing_intents:
  - id: Parts_Get
    intent: List parts
    question: Which parts are stocked in my maintenance parts database?
  - id: Parts_Put
    intent: Replace all parts
    question: How do I overwrite the entire parts database with a new list?
  - id: Parts_Post
    intent: Create parts
    question: How do I add new parts to the parts database?
  - id: getPartsByPartPK
    intent: Get a part
    question: What are the details of one part?
  - id: putPartsByPartPK
    intent: Update a part
    question: How do I change the cost or description of a part?
  - id: postPartsByPartPK
    intent: Add a new part record
    question: How do I add a new part to Maintenance Connection?
  phrasing_ops: 6
  slug: accruent-parts-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The PartTransactions API from Accruent — 4 operation(s) for parttransactions.
  name: Accruent Part Transactions API
  phrasing_intents:
  - id: PartTransactions_Get
    intent: List transactions for a part
    question: What transactions have been recorded for a particular part?
  - id: PartTransactions_Post
    intent: Record a transaction for a part
    question: How do I record a new transaction against a part?
  - id: getPartsByPartPKTransactionsByPartTransactionPK
    intent: Get one transaction on a part
    question: Can I fetch a single transaction on a part by its transaction ID?
  - id: getPartTransactions
    intent: List all part transactions
    question: Can I list every transaction recorded across all parts?
  - id: postPartTransactions
    intent: Record a transaction for a part by part ID
    question: How do I record a transaction on a part using only the part's ID?
  - id: getPartTransactionsByPartTransactionPK
    intent: Get a part transaction by transaction ID
    question: Can I fetch a part transaction by its transaction ID?
  phrasing_ops: 6
  slug: accruent-parttransactions-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The PartVendors API from Accruent — 6 operation(s) for partvendors.
  name: Accruent Part Vendors API
  phrasing_intents:
  - id: PartVendors_Get
    intent: List vendors for a part
    question: Which vendors supply a given part?
  - id: PartVendors_Post
    intent: Add a vendor to a part by part key
    question: How do I attach a new vendor to one specific part's vendor list?
  - id: getPartsByPartPKVendorsByPartVendorPK
    intent: Get a vendor on a part
    question: What vendor part number and price does a specific vendor on a part have?
  - id: PartVendors_Put
    intent: Update a vendor on a part
    question: How do I change the vendor part number on a part?
  - id: getPartVendors
    intent: List all part vendors
    question: Which parts have vendors assigned to them across the system?
  - id: putPartVendors
    intent: Replace the part vendors list
    question: How do I replace the whole part vendors list in one request?
  - id: postPartVendors
    intent: Create a part vendor record for a part
    question: Can I create a part vendor record by passing the part key as a query parameter?
  - id: getPartVendorsByPartVendorPK
    intent: Get a part vendor record
    question: Where do I find the details of one part vendor record?
  phrasing_ops: 9
  slug: accruent-partvendors-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The PurchaseOrderNote API from Accruent — 3 operation(s) for purchaseordernote.
  name: Accruent Purchase Order Note API
  phrasing_intents:
  - id: PurchaseOrderNote_Get
    intent: List purchase order notes
    question: What notes have been added to purchase orders?
  - id: PurchaseOrderNote_Post
    intent: Add a note to a purchase order
    question: How do I add a note to a purchase order?
  - id: getPurchaseOrderNoteByPurchaseOrderNotePK
    intent: Get a purchase order note
    question: What does a specific purchase order note say?
  - id: PurchaseOrderNote_GetNotesForPurchaseOrder
    intent: List notes on a purchase order
    question: What notes are on a purchase order?
  phrasing_ops: 4
  slug: accruent-purchaseordernote-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The PurchaseOrderStatusUpdates API from Accruent — 1 operation(s) for purchaseorderstatusupdates.
  name: Accruent Purchase Order Status Updates API
  phrasing_intents:
  - id: PurchaseOrderStatusUpdates_GetStatusUpdatesForPurchaseOrder
    intent: Get status updates for a purchase order
    question: What status changes has a purchase order gone through?
  phrasing_ops: 1
  slug: accruent-purchaseorderstatusupdates-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The ReceiptLineItems API from Accruent — 4 operation(s) for receiptlineitems.
  name: Accruent Receipt Line Items API
  phrasing_intents:
  - id: ReceiptLineItems_Get
    intent: List all receipt line items
    question: Which line items have been received on a purchase order receipt?
  - id: ReceiptLineItems_Put
    intent: Replace all receipt line items
    question: Can I overwrite every receipt line item at once?
  - id: ReceiptLineItems_Post
    intent: Record a receipt line item
    question: How do I record that a quantity of an item was received on a receipt?
  - id: getReceiptLineItemsByLineItemPK
    intent: Get one receipt line item
    question: What quantity was received on a specific line item of a receipt?
  - id: putReceiptLineItemsByLineItemPK
    intent: Update one receipt line item
    question: How do I record that a back-ordered or canceled quantity changed on a receipt line item?
  - id: getPurchaseOrdersByPurchaseOrderPKReceiptsByReceiptPKLineItemsByLineItemPK
    intent: Get a receipt line item on a purchase order
    question: How can I pull up a single line item from a purchase order's receipt?
  - id: putPurchaseOrdersByPurchaseOrderPKReceiptsByReceiptPKLineItemsByLineItemPK
    intent: Update a receipt line item
    question: How do I record the quantity received on a PO receipt line?
  - id: ReceiptLineItems_GetLineItemsForPurchaseOrderReceipt
    intent: List line items on a receipt
    question: Which line items were received on a particular receipt?
  phrasing_ops: 9
  slug: accruent-receiptlineitems-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Receipts API from Accruent — 4 operation(s) for receipts.
  name: Accruent Receipts API
  phrasing_intents:
  - id: Receipts_Get
    intent: List all receipts
    question: What receipts have been recorded across the system?
  - id: Receipts_Put
    intent: Replace all receipts
    question: Can I overwrite every receipt in one call?
  - id: Receipts_Post
    intent: Create a receipt for a purchase order
    question: How do I record a receipt against a purchase order?
  - id: getReceiptsByReceiptPK
    intent: Get one receipt
    question: What is the date and number of a specific receipt?
  - id: putReceiptsByReceiptPK
    intent: Update a receipt
    question: Can I change the receipt number on a receipt?
  - id: getPurchaseOrdersByPurchaseOrderPKReceiptsByReceiptPK
    intent: Get a receipt on a purchase order
    question: What does a specific receipt look like on a purchase order?
  - id: putPurchaseOrdersByPurchaseOrderPKReceiptsByReceiptPK
    intent: Update a receipt on a purchase order
    question: Can I change a receipt that belongs to a purchase order?
  - id: Receipts_GetReceiptsForPurchaseOrder
    intent: List receipts for a purchase order
    question: Which receipts have been recorded against a purchase order?
  phrasing_ops: 9
  slug: accruent-receipts-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Schema API from Accruent — 1 operation(s) for schema.
  name: Accruent Schema API
  phrasing_intents:
  - id: Schema_Get
    intent: Get the schema for a model
    question: What fields does a particular model have?
  phrasing_ops: 1
  slug: accruent-schema-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The SpecificationAssetSpecifications API from Accruent — 2 operation(s) for specificationassetspecifications.
  name: Accruent Specification Asset Specifications API
  phrasing_intents:
  - id: SpecificationAssetSpecifications_GetAssetSpecificationsForSpecification
    intent: List asset specifications for a specification
    question: What asset specifications are defined for a given specification?
  - id: SpecificationAssetSpecifications_Get
    intent: Get one asset specification
    question: How do I fetch a single asset specification by its ID?
  phrasing_ops: 2
  slug: accruent-specificationassetspecifications-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The Specifications API from Accruent — 2 operation(s) for specifications.
  name: Accruent Specifications API
  phrasing_intents:
  - id: Specifications_Get
    intent: List specifications
    question: What specifications are available in Maintenance Connection?
  - id: getSpecificationsBySpecificationPK
    intent: Get a specification
    question: How do I look up one specification by its primary key?
  phrasing_ops: 2
  slug: accruent-specifications-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderAssignments API from Accruent — 4 operation(s) for workorderassignments.
  name: Accruent Work Order Assignments API
  phrasing_intents:
  - id: WorkOrderAssignments_Get
    intent: Get one labor assignment on a work order
    question: How do I see who is assigned to a specific labor task on a work order?
  - id: WorkOrderAssignments_Put
    intent: Update a labor assignment on a work order
    question: How do I record hours worked on a labor task for a work order?
  - id: WorkOrderAssignments_GetAssignmentsForWorkOrder
    intent: List labor assignments on a work order
    question: Which workers are assigned to a work order?
  - id: WorkOrderAssignments_Post
    intent: Assign workers to a work order
    question: How do I assign a technician to a maintenance work order?
  - id: getWorkOrderAssignments
    intent: List all work order assignments
    question: What work order assignments exist across the whole system?
  - id: putWorkOrderAssignments
    intent: Update work order assignments in bulk
    question: Can I change several work order assignments in one call?
  - id: postWorkOrderAssignments
    intent: Create an assignment on a work order
    question: How do I assign a specific worker to a maintenance request?
  - id: getWorkOrderAssignmentsByAssignmentPK
    intent: Get a labor assignment by its primary key
    question: How do I look up a labor assignment when I only have its primary key?
  phrasing_ops: 9
  slug: accruent-workorderassignments-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderDocuments API from Accruent — 4 operation(s) for workorderdocuments.
  name: Accruent Work Order Documents API
  phrasing_intents:
  - id: WorkOrderDocuments_Get
    intent: List documents attached to a work order
    question: What documents are attached to a work order?
  - id: WorkOrderDocuments_Post
    intent: Upload a document to a work order
    question: How do I attach a document to a maintenance work order?
  - id: getWorkOrdersByWorkOrderPKDocumentsByPK
    intent: Get one document on a work order
    question: Can I fetch a single document attached to a work order?
  - id: getWorkOrderDocuments
    intent: List all work order documents
    question: Which documents are attached to any work order?
  - id: getWorkOrderDocumentsByWorkOrderPK
    intent: List documents attached to a work order
    question: Which files are already linked to a particular work order in Maintenance Connection?
  - id: postWorkOrderDocumentsByWorkOrderPK
    intent: Attach a document to a work order
    question: How do I attach a file to a work order?
  phrasing_ops: 6
  slug: accruent-workorderdocuments-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderImages API from Accruent — 4 operation(s) for workorderimages.
  name: Accruent Work Order Images API
  phrasing_intents:
  - id: WorkOrderImages_Get
    intent: List images attached to a work order
    question: What pictures are attached to a maintenance work order?
  - id: WorkOrderImages_Post
    intent: Add an image to a work order
    question: How do I attach a photo of a repair to a work order?
  - id: getWorkOrdersByWorkOrderPKImagesByImagePK
    intent: Get one image on a work order
    question: How do I retrieve a single photo attached to a work order?
  - id: getWorkOrderImages
    intent: List all work order images
    question: Which photos have been uploaded to any maintenance work order?
  - id: getWorkOrderImagesByWorkOrderPK
    intent: List images on one work order
    question: What photos have been uploaded for one work order?
  - id: postWorkOrderImagesByWorkOrderPK
    intent: Upload an image to a work order
    question: How do I attach a photo to a maintenance work order?
  phrasing_ops: 6
  slug: accruent-workorderimages-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderLaborCostActuals API from Accruent — 4 operation(s) for workorderlaborcostactuals.
  name: Accruent Work Order Labor Cost Actuals API
  phrasing_intents:
  - id: WorkOrderLaborCostActuals_Get
    intent: Get one labor cost actual for a work order
    question: How do I pull a single labor cost actual from a work order?
  - id: WorkOrderLaborCostActuals_Put
    intent: Update a labor cost actual for a work order
    question: Can I edit the hours or cost on a labor cost actual?
  - id: WorkOrderLaborCostActuals_GetLaborActualsForWorkOrder
    intent: List labor cost actuals for a work order
    question: What labor hours and costs have been recorded against a work order?
  - id: WorkOrderLaborCostActuals_Post
    intent: Record labor cost actuals on a work order
    question: How do I record actual hours and costs worked on a maintenance job?
  - id: getWorkOrderLaborActuals
    intent: List all work order labor cost actuals
    question: Can I see every labor cost actual across all work orders?
  - id: putWorkOrderLaborActuals
    intent: Update labor cost actuals on a work order
    question: How do I correct labor actuals already on a work order?
  - id: postWorkOrderLaborActuals
    intent: Record labor actuals for a work order by its PK
    question: How do I log labor hours on a work order when I only know the work order's primary key?
  - id: getWorkOrderLaborActualsByCostPK
    intent: Get labor actuals by cost record
    question: How do I look up labor cost actuals by their cost record primary key?
  phrasing_ops: 9
  slug: accruent-workorderlaborcostactuals-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderLaborCostEstimates API from Accruent — 4 operation(s) for workorderlaborcostestimates.
  name: Accruent Work Order Labor Cost Estimates API
  phrasing_intents:
  - id: WorkOrderLaborCostEstimates_Get
    intent: Get one labor cost estimate for a work order
    question: How much is a specific labor cost estimate on a work order?
  - id: WorkOrderLaborCostEstimates_Put
    intent: Update a labor cost estimate for a work order
    question: Can I change the estimated hours on a labor cost estimate?
  - id: WorkOrderLaborCostEstimates_GetLaborEstimatesForWorkOrder
    intent: List labor cost estimates for a work order
    question: What labor cost estimates are planned for a work order?
  - id: WorkOrderLaborCostEstimates_Post
    intent: Estimate labor cost for a work order
    question: How do I estimate labor cost on an existing work order?
  - id: getWorkOrderLaborEstimates
    intent: List all work order labor cost estimates
    question: Which labor cost estimates exist across all work orders?
  - id: putWorkOrderLaborEstimates
    intent: Save labor cost estimates (no costPK)
    question: Is there a bulk-style endpoint for saving labor cost estimates without specifying a costPK?
  - id: postWorkOrderLaborEstimates
    intent: Create a labor cost estimate on a work order
    question: How do I create a new labor cost estimate on a work order?
  - id: getWorkOrderLaborEstimatesByCostPK
    intent: Retrieve one labor cost estimate
    question: How do I read back a single labor cost estimate by its costPK?
  phrasing_ops: 9
  slug: accruent-workorderlaborcostestimates-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderMiscCostActuals API from Accruent — 4 operation(s) for workordermisccostactuals.
  name: Accruent Work Order Misc Cost Actuals API
  phrasing_intents:
  - id: WorkOrderMiscCostActuals_Get
    intent: Get a miscellaneous cost actual on a work order
    question: What actual cost was charged for a specific misc item on a work order?
  - id: WorkOrderMiscCostActuals_Put
    intent: Update a miscellaneous cost actual on a work order
    question: How do I change the actual cost recorded for a misc item on a work order?
  - id: WorkOrderMiscCostActuals_GetMiscActualsForWorkOrder
    intent: List miscellaneous cost actuals for a work order
    question: Which miscellaneous costs have been charged against a work order?
  - id: WorkOrderMiscCostActuals_Post
    intent: Record misc cost actuals on a work order
    question: How do I record actual miscellaneous charges on a maintenance work order?
  - id: getWorkOrderMiscActuals
    intent: List all miscellaneous cost actuals
    question: Can I see every miscellaneous cost actual across all work orders?
  - id: putWorkOrderMiscActuals
    intent: Update misc cost actuals via the collection endpoint
    question: Can I update a misc cost actual without putting its cost key in the URL?
  - id: postWorkOrderMiscActuals
    intent: Record misc cost actuals on a work order (by query)
    question: How do I record misc cost actuals on a work order I pass by query?
  - id: getWorkOrderMiscActualsByCostPK
    intent: Get a miscellaneous cost actual by its cost key
    question: Can I fetch one misc actual record when I only know its cost key?
  phrasing_ops: 9
  slug: accruent-workordermisccostactuals-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderMiscCostEstimates API from Accruent — 4 operation(s) for workordermisccostestimates.
  name: Accruent Work Order Misc Cost Estimates API
  phrasing_intents:
  - id: WorkOrderMiscCostEstimates_Get
    intent: Get a work order's misc cost estimate
    question: How do I see the estimated cost for a specific item on a work order?
  - id: WorkOrderMiscCostEstimates_Put
    intent: Update a work order's misc cost estimate
    question: How do I change the estimated cost on a work order item?
  - id: WorkOrderMiscCostEstimates_GetMiscEstimatesForWorkOrder
    intent: List misc cost estimates for a work order
    question: What misc cost estimates have been added to a work order?
  - id: WorkOrderMiscCostEstimates_Post
    intent: Add a misc cost estimate to a work order
    question: How do I add an extra cost item to a work order?
  - id: getWorkOrderMiscEstimates
    intent: List all work order misc cost estimates
    question: Which misc cost estimates exist across all work orders?
  - id: putWorkOrderMiscEstimates
    intent: Replace a work order's misc cost estimates
    question: How do I replace the estimated miscellaneous costs on a work order?
  - id: postWorkOrderMiscEstimates
    intent: Add misc cost estimates to a work order
    question: How do I add a new itemized cost estimate to a work order?
  - id: getWorkOrderMiscEstimatesByCostPK
    intent: Retrieve one misc cost estimate by its key
    question: What are the details of a single misc cost estimate record on a work order?
  phrasing_ops: 9
  slug: accruent-workordermisccostestimates-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderPartActuals API from Accruent — 4 operation(s) for workorderpartactuals.
  name: Accruent Work Order Part Actuals API
  phrasing_intents:
  - id: WorkOrderPartActuals_Get
    intent: Get one part usage on a work order
    question: How do I see how many parts were actually used on a specific work order?
  - id: WorkOrderPartActuals_Put
    intent: Update one part usage on a work order
    question: How do I record the actual quantity of parts used on a work order?
  - id: WorkOrderPartActuals_GetPartActualsForWorkOrder
    intent: List part usages on a work order
    question: Which parts were actually used on a work order?
  - id: WorkOrderPartActuals_Post
    intent: Record part usage on a work order
    question: How do I log the parts used on a work order after the job?
  - id: getWorkOrderPartActuals
    intent: List part actuals across work orders
    question: What parts have been used on all my work orders?
  - id: putWorkOrderPartActuals
    intent: Replace part actuals for a work order
    question: Can I overwrite all part actuals on a work order at once?
  - id: postWorkOrderPartActuals
    intent: Record part usage on a work order (by work order ID)
    question: How do I log parts used on a work order by its work order ID?
  - id: getWorkOrderPartActualsByPK
    intent: Get a work order part actual by ID
    question: How do I look up one work order part actual record by its ID?
  phrasing_ops: 9
  slug: accruent-workorderpartactuals-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderPartEstimates API from Accruent — 4 operation(s) for workorderpartestimates.
  name: Accruent Work Order Part Estimates API
  phrasing_intents:
  - id: WorkOrderPartEstimates_Get
    intent: Get one part estimate on a work order
    question: How much is a specific part estimated to cost on a work order?
  - id: WorkOrderPartEstimates_Put
    intent: Update a part estimate on a work order
    question: Can I change the estimated quantity or cost of a part on a work order?
  - id: WorkOrderPartEstimates_GetPartEstimatesForWorkOrder
    intent: List part estimates on a work order
    question: What parts are estimated for a work order?
  - id: WorkOrderPartEstimates_Post
    intent: Add a part estimate to a work order
    question: How do I estimate a part cost on a work order?
  - id: getWorkOrderPartEstimates
    intent: List all work order part estimates
    question: Which parts are estimated across all work orders?
  - id: putWorkOrderPartEstimates
    intent: Save changes to work order part estimates in bulk
    question: How do I save part estimate changes to the WorkOrderPartEstimates collection with a single PUT?
  - id: postWorkOrderPartEstimates
    intent: Add a part estimate to a work order by ID
    question: How do I attach a part estimate to a work order by its ID?
  - id: getWorkOrderPartEstimatesByPK
    intent: Get a work order part estimate by ID
    question: Can I fetch a work order part estimate by its ID?
  phrasing_ops: 9
  slug: accruent-workorderpartestimates-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderStatusUpdates API from Accruent — 1 operation(s) for workorderstatusupdates.
  name: Accruent Work Order Status Updates API
  phrasing_intents:
  - id: WorkOrderStatusUpdates_GetStatusUpdatesForWorkOrder
    intent: Get status updates for a work order
    question: What status changes has a work order gone through?
  phrasing_ops: 1
  slug: accruent-workorderstatusupdates-api
- baseURL: https://api.maintenanceconnection.com/v8
  baseurl_source: declared
  description: The WorkOrderTasks API from Accruent — 4 operation(s) for workordertasks.
  name: Accruent Work Order Tasks API
  phrasing_intents:
  - id: WorkOrderTasks_Get
    intent: Get one task on a work order
    question: How do I read a single task on a work order?
  - id: WorkOrderTasks_Put
    intent: Update a task on a work order
    question: How do I mark a work order task as complete?
  - id: WorkOrderTasks_GetTasksForWorkOrder
    intent: List tasks on a work order
    question: What tasks are on a given work order?
  - id: WorkOrderTasks_Post
    intent: Add a task to a work order
    question: How do I add a new task line item to a work order?
  - id: getWorkOrderTasks
    intent: List all work order tasks
    question: Which tasks exist across all work orders?
  - id: putWorkOrderTasks
    intent: Update several work order tasks
    question: Can I update many work order tasks in one request?
  - id: postWorkOrderTasks
    intent: Create a work order task
    question: Can I create a work order task by posting it directly to the tasks endpoint?
  - id: getWorkOrderTasksByTaskPK
    intent: Retrieve a single work order task
    question: Can I look up the details of one specific task using its task key and work order key?
  phrasing_ops: 10
  slug: accruent-workordertasks-api
- baseURL: https://api.accruent.com/siterra/us/
  baseurl_source: declared
  description: The Lookup Tables API from Accruent — 2 operation(s) for lookup tables.
  name: Accruent Lookup Tables API
  phrasing_intents:
  - id: LookupTables_Get
    intent: List lookup tables
    question: Which lookup tables are available for reference codes?
  - id: LookupTables_Put
    intent: Replace all lookup tables
    question: Can I overwrite every lookup table at once?
  - id: LookupTables_Post
    intent: Create a lookup table
    question: How do I add a new lookup table for reference codes?
  - id: getLookupTablesByLookupTableID
    intent: Get a lookup table
    question: What are the settings of one lookup table?
  - id: putLookupTablesByLookupTableID
    intent: Update a lookup table
    question: Can I change the description or width of an existing lookup table?
  phrasing_ops: 5
  slug: accruent-lookup-tables-api
- baseURL: https://api.accruent.com/siterra/us/
  baseurl_source: declared
  description: The Purchase Order Line Items API from Accruent — 4 operation(s) for purchase order line items.
  name: Accruent Purchase Order Line Items API
  phrasing_intents:
  - id: PurchaseOrderLineItems_Get
    intent: List all purchase order line items
    question: What line items are on every purchase order?
  - id: PurchaseOrderLineItems_Put
    intent: Replace all purchase order line items
    question: Can I overwrite every PO line item at once?
  - id: PurchaseOrderLineItems_Post
    intent: Add line items to a purchase order
    question: How do I add new line items to a purchase order?
  - id: getPurchaseOrderLineItemsByLineItemPK
    intent: Get one purchase order line item
    question: What is the price and quantity of a single PO line item?
  - id: putPurchaseOrderLineItemsByLineItemPK
    intent: Update a purchase order line item
    question: How do I change the quantity on a purchase order line item?
  - id: getPurchaseOrdersByPurchaseOrderPKLineItemsByLineItemPK
    intent: Get a PO line item via the purchase order path
    question: Can I fetch a purchase order line item using the purchase order path?
  - id: putPurchaseOrdersByPurchaseOrderPKLineItemsByLineItemPK
    intent: Update a PO line item via the purchase order path
    question: Can I update a purchase order line item through the purchase order path?
  - id: PurchaseOrderLineItems_GetLineItemsForPurchaseOrder
    intent: List line items on a purchase order
    question: Which line items belong to a given purchase order?
  phrasing_ops: 9
  slug: accruent-purchase-order-line-items-api
- baseURL: https://api.accruent.com/siterra/us/
  baseurl_source: declared
  description: The Purchase Orders API from Accruent — 2 operation(s) for purchase orders.
  name: Accruent Purchase Orders API
  phrasing_intents:
  - id: PurchaseOrders_Get
    intent: List purchase orders
    question: Which purchase orders have been placed in Maintenance Connection?
  - id: PurchaseOrders_Put
    intent: Replace all purchase orders
    question: Can I overwrite every purchase order with a new list?
  - id: PurchaseOrders_Post
    intent: Create a purchase order
    question: How do I create a new purchase order?
  - id: getPurchaseordersByPurchaseOrderPK
    intent: Get a purchase order
    question: What are the details of one purchase order?
  - id: putPurchaseordersByPurchaseOrderPK
    intent: Update a purchase order
    question: How do I change the status of an existing purchase order?
  phrasing_ops: 5
  slug: accruent-purchase-orders-api
- baseURL: https://api.accruent.com/siterra/us/
  baseurl_source: declared
  description: The Work Orders API from Accruent — 2 operation(s) for work orders.
  name: Accruent Work Orders API
  phrasing_intents:
  - id: WorkOrders_Get
    intent: List work orders
    question: What work orders have been issued in Maintenance Connection?
  - id: WorkOrders_Put
    intent: Replace the work orders collection
    question: How do I overwrite the entire work orders collection at once?
  - id: WorkOrders_Post
    intent: Create a work order
    question: How do I create a new work order?
  - id: getWorkordersByWorkOrderPK
    intent: Get a work order
    question: What is the status of a specific work order?
  - id: putWorkordersByWorkOrderPK
    intent: Update a work order
    question: How do I update the status or priority of a work order?
  phrasing_ops: 5
  slug: accruent-work-orders-api
artifact_total: 56
common:
- group: other
  href: https://artifacts.apis.io/accruent/capabilities/accruent-capability-edges.yml
  title: Accruent Business Capability Map
  type: CapabilityMap
  url: capabilities/accruent-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/accruent/security/accruent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accruent-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/accruent/agentic-access/accruent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/accruent-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.accruent.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.accruent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.accruent.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.maintenanceconnection.com/v8/help/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.accruent.com/wiki/siterra/gettingstarted
- group: operate
  title: ''
  type: Support
  url: https://www.accruent.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.accruent.com/resources/blog-posts
- group: company
  title: ''
  type: BlogRSS
  url: https://www.accruent.com/resources/blog-posts/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Accruent
- group: commercial
  title: ''
  type: Pricing
  url: https://www.accruent.com/product-pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.accruent.com/products/maintenance-connection/free-trial
- group: start
  title: ''
  type: Login
  url: https://developer.accruent.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.accruent.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accruent.com/privacy-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.accruent.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.accruent.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.accruent.com/security-compliance-certifications
- group: operate
  href: https://artifacts.apis.io/accruent/changelog/accruent-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/accruent-changelog.yml
- group: design
  href: https://artifacts.apis.io/accruent/lifecycle/accruent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/accruent-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/accruent/authentication/accruent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accruent-authentication.yml
- group: design
  href: https://artifacts.apis.io/accruent/conventions/accruent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/accruent-conventions.yml
- group: design
  href: https://artifacts.apis.io/accruent/conformance/accruent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accruent-conformance.yml
- group: design
  href: https://artifacts.apis.io/accruent/errors/accruent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/accruent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/accruent/data-model/accruent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/accruent-data-model.yml
- group: operate
  href: https://artifacts.apis.io/accruent/rate-limits/accruent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accruent-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/accruent/plans/accruent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accruent-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/accruent/packages/accruent-packages.yml
  title: ''
  type: Packages
  url: packages/accruent-packages.yml
- group: agent
  href: https://artifacts.apis.io/accruent/mcp/accruent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/accruent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/accruent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/accruent/llms/accruent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accruent-llms.txt
- group: other
  href: https://artifacts.apis.io/accruent/overlays/accruent-maintenance-connection-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accruent-maintenance-connection-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/accruent/terms/accruent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accruent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accruent/privacy/accruent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accruent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accruent/compliance/accruent-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accruent-compliance.yml
- group: other
  href: https://artifacts.apis.io/accruent/eligibility/accruent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accruent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/accruent/ai-preferences/accruent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/accruent-ai-preferences.yml
created: '2026-09-06'
description: Accruent is a workplace, facilities and asset management software company serving more than 10,000 customers in over 150 countries, with a portfolio spanning CMMS/EAM (Maintenance Connection), engineering document management (Meridian), IWMS and lease accounting (Lucernex), space and event scheduling (EMS), telecom and wireless site management (Siterra), and IoT condition monitoring (Observe). Its public API surface is an Azure API Management developer network at developer.accruent.com plus per-product REST APIs; the Maintenance Connection Web API is the only contract published without a login — a Swagger 2.0 document describing 255 operations across assets, work orders, parts, purchasing, labor and lookup tables. Every other product API (Siterra, Meridian Cloud, EMS Platform Services, Lucernex) is documented publicly but its machine-readable definition sits behind developer-program approval or a customer tenancy.
finops:
- has_sources: true
  method: derived
  name: Accruent Finops
  primary_unit: user
  service_category: ''
  slug: accruent-finops
  template: false
image: https://www.accruent.com/hubfs/accruent-social-share.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 172 tools listed. A candidate, not confirmed as published by the provider.
  name: Accruent MCP Server
  slug: accruent-maintenance-connection
modified: '2026-09-06'
name: Accruent
nav: Providers
network: true
overview: 'Accruent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Asset Documents API, Asset Images API, Asset Meter History API, and 40 more. Tagged areas include Facilities Management, Asset Management, CMMS, EAM, and Maintenance.


  The Accruent catalog on APIs.io includes 1 Spectral governance ruleset.


  Accruent''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Accruent Plans Pricing
  plan_count: 8
  slug: accruent-plans-pricing
- name: Accruent Price Estimates
  plan_count: 0
  slug: accruent-price-estimates
random_paper: 13
rate_limits:
- limit_count: 1
  name: Accruent Rate Limits
  slug: accruent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Accruent API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 3
  slug: accruent-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.3
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 42.9
    developer_ergonomics: 64.5
    discoverability: 57.1
    operational_transparency: 45.2
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 39
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/accruent/accruent-2026-10-11T092543.png
security:
- kind: authentication
  name: Accruent Authentication
  slug: accruent-authentication
  summary_line: http/apiKey · 4 schemes
- kind: domain-security
  name: Accruent Domain Security
  slug: accruent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Accruent Trust Center
  slug: accruent-trust-center
  summary_line: ISO/IEC 27001, SOC 2, SOC 1
skill_count: 3
skills:
- name: Read the asset register and post meter readings
  slug: accruent-asset-register-and-meters
  url: https://artifacts.apis.io/accruent/skills/accruent-asset-register-and-meters.md
- name: Create and dispatch a Maintenance Connection work order
  slug: accruent-create-and-dispatch-work-order
  url: https://artifacts.apis.io/accruent/skills/accruent-create-and-dispatch-work-order.md
- name: Run purchasing from order to receipt to invoice
  slug: accruent-procure-to-receipt
  url: https://artifacts.apis.io/accruent/skills/accruent-procure-to-receipt.md
slug: accruent
tags:
- Facilities Management
- Asset Management
- CMMS
- EAM
- Maintenance
- Work Orders
- IWMS
- Space Management
- Engineering Document Management
- Built Environment
- Enterprise Software
- Real Estate
website: https://www.accruent.com/
---
