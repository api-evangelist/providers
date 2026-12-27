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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 183
  human_in_the_loop: 3
  name: Facilio Agentic Access
  operation_count: 379
  slug: facilio-agentic-access
  summary_line: 379 operations · 183 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Assets represent the equipment, machines, and devices in your facilities — HVAC units, elevators, generators, fire panels, and more. Track their lifecycle, location, warranty, and maintenance history.
  name: Facilio Assets API
  phrasing_intents:
  - id: listAssets
    intent: List assets
    question: How do I list all assets in a facility?
  - id: createAsset
    intent: Create an asset
    question: How do I add a new asset to a site?
  - id: getAsset
    intent: Get an asset
    question: How do I look up one asset by ID?
  - id: updateAsset
    intent: Update an asset
    question: How do I change an existing asset's details?
  - id: deleteAsset
    intent: Delete an asset
    question: How do I permanently remove an asset?
  - id: getAssetMetadata
    intent: Get the asset field schema
    question: What fields and data types does an asset record have?
  phrasing_ops: 6
  slug: facilio-assets-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Buildings belong to a site and represent individual structures. Track floor count, area, and contacts for each building.
  name: Facilio Buildings API
  phrasing_intents:
  - id: listBuildings
    intent: List buildings
    question: Which buildings are in my portfolio?
  - id: createBuilding
    intent: Create a building
    question: How do I add a new building to a site?
  - id: getBuilding
    intent: Get a building
    question: What are the details of one building?
  - id: updateBuilding
    intent: Update a building
    question: Can I change a building's details?
  - id: deleteBuilding
    intent: Delete a building
    question: How do I remove a building from my portfolio?
  - id: getBuildingMetadata
    intent: Get the building field schema
    question: What fields and data types does the building module use?
  phrasing_ops: 6
  slug: facilio-buildings-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Individual contacts within a client organization. Manage names, emails, and phone numbers.
  name: Facilio Client Contacts API
  phrasing_intents:
  - id: listClientContacts
    intent: List contacts for client accounts
    question: Who are the contacts on file for my client accounts?
  - id: createClientContact
    intent: Add a contact person for a client
    question: How do I add a new contact person for a client account?
  - id: getClientContact
    intent: Get a client contact
    question: What details are stored for one client contact?
  - id: updateClientContact
    intent: Update a client contact
    question: Can I change the details of an existing client contact?
  - id: deleteClientContact
    intent: Delete a client contact
    question: How do I remove a contact person from a client account?
  - id: getClientContactMetadata
    intent: Get the client contact field schema
    question: What fields and data types does the client contact module use?
  phrasing_ops: 6
  slug: facilio-client-contacts-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Client credit notes for refunds and transaction adjustments. Track credit amounts, line items, and approval status for client-related credits.
  name: Facilio Client Credits API
  phrasing_intents:
  - id: listClientCredits
    intent: List client credit notes
    question: Which client credit notes have been issued to my customers?
  - id: createClientCredit
    intent: Issue a client credit note
    question: How do I issue a credit note to a customer?
  - id: getClientCredit
    intent: Get a client credit note
    question: What are the line items on a specific client credit?
  - id: updateClientCredit
    intent: Update a client credit note
    question: How do I change the line items on an existing client credit?
  - id: deleteClientCredit
    intent: Delete a client credit note
    question: How do I remove a client credit note?
  - id: getClientCreditMetadata
    intent: Get the client credit field schema
    question: What fields and allowed values does a client credit note have?
  phrasing_ops: 6
  slug: facilio-client-credits-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Clients are the organizations you provide facility services to. Manage their contact information and associate them with sites and work orders.
  name: Facilio Clients API
  phrasing_intents:
  - id: listClients
    intent: List property clients
    question: Which property clients are set up in Facilio?
  - id: createClient
    intent: Create a client organization
    question: How do I add a new property client?
  - id: getClient
    intent: Get a client
    question: What are the details of one client?
  - id: updateClient
    intent: Update a client
    question: How do I change a client's details?
  - id: deleteClient
    intent: Delete a client
    question: How do I remove a client?
  - id: getClientMetadata
    intent: Get the client field schema
    question: What fields and data types does the client module have?
  phrasing_ops: 6
  slug: facilio-clients-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: User profile and utility endpoints
  name: Facilio Common API
  phrasing_intents:
  - id: getProfile
    intent: Get the current user's profile
    question: Which organization and role does the current user belong to?
  - id: listModules
    intent: List the modules available in the org
    question: Which modules can I call the V5 API against?
  phrasing_ops: 2
  slug: facilio-common-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Manage your organization's custom modules — record types you define for the data and workflows that are specific to your business.
  name: Facilio Custom Modules API
  phrasing_intents:
  - id: listCustomModuleRecords
    intent: List records in a custom module
    question: How do I pull records from a custom module like custom_employees?
  - id: createCustomModuleRecord
    intent: Create a record in a custom module
    question: How do I add a new record to a custom module?
  - id: getCustomModuleRecord
    intent: Get a record in a custom module
    question: How do I fetch one record from a custom module by ID?
  - id: updateCustomModuleRecord
    intent: Update a record in a custom module
    question: How do I change a few fields on a custom module record?
  - id: deleteCustomModuleRecord
    intent: Delete a record from a custom module
    question: How do I permanently delete a record from a custom module?
  - id: getCustomModuleMetadata
    intent: Get the schema of a custom module
    question: What fields and types does a custom module have?
  phrasing_ops: 6
  slug: facilio-custom-modules-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Floors belong to a building and represent individual levels. Track floor level, area, and associated spaces.
  name: Facilio Floors API
  phrasing_intents:
  - id: listFloors
    intent: List floors in a building
    question: Which floors are in a particular building?
  - id: createFloor
    intent: Create a floor
    question: How do I add a new floor to a building?
  - id: getFloor
    intent: Get a floor
    question: What are the details of one floor?
  - id: updateFloor
    intent: Update a floor
    question: Can I rename a floor or change its building?
  - id: deleteFloor
    intent: Delete a floor
    question: How do I remove a floor from a building?
  - id: getFloorMetadata
    intent: Get the floor field schema
    question: What fields and data types does a floor record have?
  phrasing_ops: 6
  slug: facilio-floors-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Material requisitions linked to work orders. Request items or tools from a storeroom.
  name: Facilio Inventory Requests API
  phrasing_intents:
  - id: listInventoryRequests
    intent: List inventory requests
    question: What inventory requests have been raised for stores?
  - id: createInventoryRequest
    intent: Create an inventory request
    question: How do I request a material for replenishment?
  - id: getInventoryRequest
    intent: Get an inventory request
    question: What line items are on a specific inventory request?
  - id: updateInventoryRequest
    intent: Update an inventory request
    question: How do I change the line items on an existing inventory request?
  - id: deleteInventoryRequest
    intent: Delete an inventory request
    question: Can I delete an inventory request I raised?
  - id: getInventoryRequestMetadata
    intent: Get the inventory request field schema
    question: What fields does an inventory request have, and which are required?
  phrasing_ops: 6
  slug: facilio-inventory-requests-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Billing records with line items, typically created from quotes. Track costs, taxes, and approval status.
  name: Facilio Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: How do I pull all invoices from Facilio into my accounting system?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create an invoice with line items from my ERP?
  - id: getInvoice
    intent: Get an invoice
    question: How do I view one invoice with its line items?
  - id: updateInvoice
    intent: Update an invoice's line items
    question: How do I replace the line items on an invoice?
  - id: deleteInvoice
    intent: Delete an invoice
    question: How do I delete an invoice?
  - id: getInvoiceMetadata
    intent: Get the invoice field schema
    question: What fields and data types does the invoice module have?
  phrasing_ops: 6
  slug: facilio-invoices-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Consumable materials in your inventory (filters, bulbs, fasteners). Manage costing, reorder thresholds, and pricing.
  name: Facilio Item Types API
  phrasing_intents:
  - id: listItemTypes
    intent: List item types
    question: What item types are defined for inventory items?
  - id: createItemType
    intent: Create an item type
    question: How do I define a new item type for consumables?
  - id: getItemType
    intent: Get an item type
    question: What fields does a particular item type have?
  - id: updateItemType
    intent: Update an item type
    question: Can I rename an existing item type?
  - id: deleteItemType
    intent: Delete an item type
    question: How do I remove an item type I no longer use?
  - id: getItemTypeMetadata
    intent: Get the field schema for item types
    question: What fields and data types does an item type have?
  phrasing_ops: 6
  slug: facilio-item-types-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Item balances per storeroom (read-only list, detail, and bin list); non-rotating quantity changes use the item adjustment endpoint.
  name: Facilio Items API
  phrasing_intents:
  - id: listStockedItems
    intent: List stocked items and balances
    question: What is in stock across my storerooms?
  - id: getStockedItem
    intent: Get a stocked item
    question: What are the details of one stocked item?
  - id: itemAdjustment
    intent: Adjust stocked item quantities
    question: How do I record a stock adjustment for an item?
  - id: listItemBins
    intent: List bins holding an item
    question: Which bins hold a particular stocked item?
  - id: getStockedItemMetadata
    intent: Get the item field schema
    question: What fields and allowed values does a stocked item have?
  phrasing_ops: 5
  slug: facilio-items-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Retrieve picklist values for enum and system lookup fields. Use these to discover valid values for fields like status, priority, category, and type. Custom picklist fields can also be queried using `G
  name: Facilio Picklists API
  phrasing_intents:
  - id: getWorkPermitTypes
    intent: List work permit types
    question: What work permit types can I assign to a permit?
  - id: getWorkOrderStatuses
    intent: List work order statuses
    question: What statuses can a work order have?
  - id: getWorkOrderPriorities
    intent: List work order priorities
    question: What priority values can I set on a work order?
  - id: getWorkOrderCategories
    intent: List work order categories
    question: What categories can a work order be assigned to?
  - id: getWorkOrderTypes
    intent: List work order types
    question: What types can a work order be created as?
  - id: getServiceRequestStatuses
    intent: List service request statuses
    question: What statuses can a service request have?
  - id: getServiceRequestUrgencyLevels
    intent: List service request urgency levels
    question: What urgency levels can I set on a service request?
  - id: getAssetCategories
    intent: List asset categories
    question: What categories can an asset be assigned to?
  phrasing_ops: 19
  slug: facilio-picklists-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Vendor purchase orders with line items; track ordered and received quantities.
  name: Facilio Purchase Orders API
  phrasing_intents:
  - id: listPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have been created or modified recently?
  - id: createPurchaseOrder
    intent: Create a purchase order
    question: How do I create a purchase order from an external system?
  - id: getPurchaseOrder
    intent: Get a purchase order
    question: What line items and totals are on a specific purchase order?
  - id: updatePurchaseOrder
    intent: Update a purchase order
    question: How do I change the line items on an existing purchase order?
  - id: deletePurchaseOrder
    intent: Delete a purchase order
    question: Can I delete a purchase order that was created by mistake?
  - id: getPurchaseOrderMetadata
    intent: Get the purchase order field schema
    question: What fields and data types does a purchase order have?
  phrasing_ops: 6
  slug: facilio-purchase-orders-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Internal requisitions for materials or services, with line items. Line items on PATCH represent the full desired state.
  name: Facilio Purchase Requests API
  phrasing_intents:
  - id: listPurchaseRequests
    intent: List purchase requests
    question: Which purchase requests have been raised for a property?
  - id: createPurchaseRequest
    intent: Create a purchase request
    question: How do I raise a purchase request for a new item?
  - id: getPurchaseRequest
    intent: Get a purchase request
    question: What line items are on a purchase request?
  - id: updatePurchaseRequest
    intent: Update a purchase request
    question: How do I change the line items on a purchase request?
  - id: deletePurchaseRequest
    intent: Delete a purchase request
    question: Can I delete a purchase request I raised?
  - id: getPurchaseRequestMetadata
    intent: Get the purchase request field schema
    question: What fields does a purchase request have, and which are required?
  phrasing_ops: 6
  slug: facilio-purchase-requests-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Pricing proposals with line items. Line items on PATCH represent the full desired state — omitted items are deleted.
  name: Facilio Quotes API
  phrasing_intents:
  - id: listQuotes
    intent: List quotes
    question: Which quotes have been created or changed since a certain date?
  - id: createQuote
    intent: Create a quote
    question: How do I create a new quote with line items?
  - id: getQuote
    intent: Get a quote
    question: What line items are on a specific quote?
  - id: updateQuote
    intent: Update a quote's line items
    question: How do I replace all line items on a quote?
  - id: deleteQuote
    intent: Delete a quote
    question: How do I delete a quote?
  - id: getQuoteMetadata
    intent: Get the quote field schema
    question: What fields does a quote have, and which are required?
  phrasing_ops: 6
  slug: facilio-quotes-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: One receiving record per purchase order; list, read, and drive receipts through action endpoints.
  name: Facilio Receivables API
  phrasing_intents:
  - id: listReceivables
    intent: List receivables
    question: Which receivables are recorded against a purchase order?
  - id: getReceivable
    intent: Get a receivable
    question: What purchase order and line items does a receivable cover?
  - id: receivableAddReceipt
    intent: Record a receipt against a receivable
    question: How do I record that a portion of a purchase order line has been received?
  - id: receivableStock
    intent: Stock received PO lines into the storeroom
    question: How do I update storeroom inventory for items already received on a receivable?
  - id: getReceivableMetadata
    intent: Get the receivable field schema
    question: What fields does the receivable module have?
  phrasing_ops: 5
  slug: facilio-receivables-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Attach photos and documents to service requests, such as screenshots of issues or supporting evidence from reporters.
  name: Facilio Service Request Attachments API
  phrasing_intents:
  - id: listServiceRequestAttachments
    intent: List attachments on a service request
    question: What files have been attached to a maintenance service request?
  - id: addServiceRequestAttachment
    intent: Attach a file to a service request
    question: How do I upload a photo or document to a maintenance service request?
  - id: deleteServiceRequestAttachment
    intent: Delete an attachment from a service request
    question: Can I remove a file from a service request?
  - id: downloadServiceRequestAttachment
    intent: Download an attachment from a service request
    question: How do I download a file attached to a service request?
  phrasing_ops: 4
  slug: facilio-service-request-attachments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Add notes and status updates to service requests to keep requesters and assignees informed.
  name: Facilio Service Request Comments API
  phrasing_intents:
  - id: listServiceRequestComments
    intent: List comments on a service request
    question: What comments have been left on a maintenance service request?
  - id: addServiceRequestComment
    intent: Comment on a service request
    question: How do I add a note to a service request?
  - id: updateServiceRequestComment
    intent: Edit a comment on a service request
    question: Can I edit an existing comment on a service request?
  - id: deleteServiceRequestComment
    intent: Delete a comment on a service request
    question: Can I remove a comment from a service request?
  phrasing_ops: 4
  slug: facilio-service-request-comments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Service requests capture facility issues reported by occupants, tenants, or staff. They typically flow through triage, assignment, and resolution — and can be converted into work orders when maintenan
  name: Facilio Service Requests API
  phrasing_intents:
  - id: listServiceRequests
    intent: List service requests
    question: What service requests have been logged across my sites?
  - id: createServiceRequest
    intent: Create a service request
    question: How do I log a new maintenance request from my system?
  - id: getServiceRequest
    intent: Get a service request
    question: What details are on a specific service request?
  - id: updateServiceRequest
    intent: Update a service request
    question: How do I change the status of an existing service request?
  - id: deleteServiceRequest
    intent: Delete a service request
    question: Can I permanently delete a service request?
  - id: getServiceRequestMetadata
    intent: Get the service request field schema
    question: What fields and data types does a service request have?
  phrasing_ops: 6
  slug: facilio-service-requests-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Labor and service offerings (cleaning, inspection, calibration). Define buying/selling prices, duration, and payment type.
  name: Facilio Services API
  phrasing_intents:
  - id: listServices
    intent: List labor and service offerings
    question: What labor and service offerings are defined in Facilio?
  - id: createService
    intent: Create a labor or service offering
    question: How do I add a new labor or service offering?
  - id: getService
    intent: Get a service offering
    question: What are the details of one service offering?
  - id: updateService
    intent: Update a service offering
    question: Can I edit an existing service offering?
  - id: deleteService
    intent: Delete a service offering
    question: How do I remove a service offering?
  - id: getServiceMetadata
    intent: Get the service field schema
    question: What fields and data types does the service module use?
  phrasing_ops: 6
  slug: facilio-services-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Sites are the top-level locations in your portfolio — campuses, office buildings, warehouses, or any physical facility you manage. Each site can contain buildings, floors, and spaces.
  name: Facilio Sites API
  phrasing_intents:
  - id: listSites
    intent: List sites
    question: Which sites are in my portfolio?
  - id: createSite
    intent: Create a site
    question: How do I add a new site to Facilio?
  - id: getSite
    intent: Get a site
    question: What are the details of one site?
  - id: updateSite
    intent: Update a site
    question: Can I change a site's name or address?
  - id: deleteSite
    intent: Delete a site
    question: How do I remove a site from my portfolio?
  - id: getSiteMetadata
    intent: Get the site field schema
    question: What fields can I set on a site?
  phrasing_ops: 6
  slug: facilio-sites-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Spaces are the rooms, zones, and areas within your buildings — conference rooms, lobbies, server rooms, parking areas, and more. Track occupancy, area, and category.
  name: Facilio Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: List spaces
    question: What spaces are defined in my facility?
  - id: createSpace
    intent: Create a space
    question: How do I add a new space to a site?
  - id: getSpace
    intent: Get a space
    question: What are the details of a particular space?
  - id: updateSpace
    intent: Update a space
    question: Can I rename or reassign an existing space?
  - id: deleteSpace
    intent: Delete a space
    question: How do I remove a space?
  - id: getSpaceMetadata
    intent: Get the space field schema
    question: What fields and data types does a space have?
  phrasing_ops: 6
  slug: facilio-spaces-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Warehouse locations where inventory is stored. Each storeroom belongs to a site and can serve multiple sites.
  name: Facilio Storerooms API
  phrasing_intents:
  - id: listStorerooms
    intent: List storerooms
    question: Which storerooms exist in my facility?
  - id: createStoreroom
    intent: Create a storeroom
    question: How do I add a new storeroom for a warehouse?
  - id: getStoreroom
    intent: Get a storeroom
    question: What are the details of one storeroom?
  - id: updateStoreroom
    intent: Update a storeroom
    question: How do I rename or move an existing storeroom?
  - id: deleteStoreroom
    intent: Delete a storeroom
    question: Can I remove a storeroom I no longer use?
  - id: getStoreroomMetadata
    intent: Get the storeroom field schema
    question: What fields and data types does a storeroom have?
  phrasing_ops: 6
  slug: facilio-storerooms-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Individual contacts within a tenant organization.
  name: Facilio Tenant Contacts API
  phrasing_intents:
  - id: listTenantContacts
    intent: List tenant contacts
    question: Who are the contacts on my tenants?
  - id: createTenantContact
    intent: Create a tenant contact
    question: How do I add a contact person for a tenant?
  - id: getTenantContact
    intent: Get a tenant contact
    question: What details are stored for one tenant contact?
  - id: updateTenantContact
    intent: Update a tenant contact
    question: How do I change a tenant contact's details?
  - id: deleteTenantContact
    intent: Delete a tenant contact
    question: How do I remove a contact person from a tenant?
  - id: getTenantContactMetadata
    intent: Get the tenant contact field schema
    question: What fields and data types does a tenant contact record have?
  phrasing_ops: 6
  slug: facilio-tenant-contacts-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Manage tenant unit (space) assignments.
  name: Facilio Tenant Units API
  phrasing_intents:
  - id: listTenantUnits
    intent: List tenant units
    question: Which spaces are assigned to tenants?
  - id: createTenantUnit
    intent: Assign a space to a tenant
    question: How do I assign a new space to a tenant?
  - id: getTenantUnit
    intent: Get a tenant unit
    question: What are the details of one tenant unit?
  - id: updateTenantUnit
    intent: Update a tenant unit
    question: Can I change the name or site of an existing tenant unit?
  - id: deleteTenantUnit
    intent: Remove a tenant unit assignment
    question: How do I remove a space from a tenant?
  - id: getTenantUnitMetadata
    intent: Get the tenant unit field schema
    question: What fields and data types does a tenant unit have?
  phrasing_ops: 6
  slug: facilio-tenant-units-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Tenants are the organizations or individuals who occupy space in your facilities. Manage lease-related contacts, tenant types, and unit assignments.
  name: Facilio Tenants API
  phrasing_intents:
  - id: listTenants
    intent: List tenants
    question: Which tenants are in my portfolio?
  - id: createTenant
    intent: Create a tenant
    question: How do I add a new tenant organization?
  - id: getTenant
    intent: Get a tenant
    question: What are the details of one tenant?
  - id: updateTenant
    intent: Update a tenant
    question: Can I change a tenant's details?
  - id: deleteTenant
    intent: Delete a tenant
    question: Can I remove a tenant from my portfolio?
  - id: getTenantMetadata
    intent: Get the tenant field schema
    question: What fields and data types exist for tenants?
  phrasing_ops: 6
  slug: facilio-tenants-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Reusable equipment tracked in your inventory (drills, multimeters, ladders). Manage quantities, pricing, and approvals.
  name: Facilio Tool Types API
  phrasing_intents:
  - id: listToolTypes
    intent: List equipment tool types
    question: What types of reusable tools are tracked in inventory?
  - id: createToolType
    intent: Create a tool type
    question: How do I add a new reusable tool type to inventory?
  - id: getToolType
    intent: Get a tool type
    question: What details are stored for one tool type?
  - id: updateToolType
    intent: Update a tool type
    question: Can I change the name or details of an existing tool type?
  - id: deleteToolType
    intent: Delete a tool type
    question: Can I remove a tool type I no longer track?
  - id: getToolTypeMetadata
    intent: Get the tool type field schema
    question: What fields and data types does a tool type record have?
  phrasing_ops: 6
  slug: facilio-tool-types-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Tool balances per storeroom (read-only list, detail, and bin list); non-rotating quantity changes use the tool adjustment endpoint.
  name: Facilio Tools API
  phrasing_intents:
  - id: listStockedTools
    intent: List stocked tools
    question: Which tools are stocked in the inventory?
  - id: getStockedTool
    intent: Get a stocked tool
    question: What are the details of one stocked tool?
  - id: listToolBins
    intent: List bins holding a tool
    question: Which bins hold a particular tool?
  - id: toolAdjustment
    intent: Adjust stocked tool quantities
    question: How do I add or remove tools from stock?
  - id: getStockedToolMetadata
    intent: Get the stocked tool field schema
    question: What fields and allowed values does a stocked tool have?
  phrasing_ops: 5
  slug: facilio-tools-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Individual contacts within a vendor organization.
  name: Facilio Vendor Contacts API
  phrasing_intents:
  - id: listVendorContacts
    intent: List vendor contacts
    question: Which vendors and their contacts are set up in Facilio?
  - id: createVendorContact
    intent: Add a vendor contact
    question: How do I add a new contact person for a vendor?
  - id: getVendorContact
    intent: Get a vendor contact
    question: Who is a specific vendor contact?
  - id: updateVendorContact
    intent: Update a vendor contact
    question: How do I change a vendor contact's details?
  - id: deleteVendorContact
    intent: Delete a vendor contact
    question: How do I remove a vendor contact?
  - id: getVendorContactMetadata
    intent: Get the vendor contact field schema
    question: What fields and data types does a vendor contact have?
  phrasing_ops: 6
  slug: facilio-vendor-contacts-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Vendor credit notes for refunds and transaction adjustments. Track credit amounts, line items, and approval status for vendor-related credits.
  name: Facilio Vendor Credits API
  phrasing_intents:
  - id: listVendorCredits
    intent: List vendor credit notes
    question: Which vendor credit notes have been issued to suppliers?
  - id: createVendorCredit
    intent: Create a vendor credit note
    question: How do I record a credit a vendor owes me?
  - id: getVendorCredit
    intent: Get a vendor credit note
    question: What line items are on a specific vendor credit?
  - id: updateVendorCredit
    intent: Update a vendor credit note
    question: How do I change the line items on an existing vendor credit?
  - id: deleteVendorCredit
    intent: Delete a vendor credit note
    question: How do I remove a vendor credit note?
  - id: getVendorCreditMetadata
    intent: Get the vendor credit field schema
    question: What fields and allowed values does a vendor credit note have?
  phrasing_ops: 6
  slug: facilio-vendor-credits-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Vendors are the external service providers and contractors who perform work at your facilities. Manage their contact details and associate them with work orders.
  name: Facilio Vendors API
  phrasing_intents:
  - id: listVendors
    intent: List vendors
    question: Which vendors are in my facility portfolio?
  - id: createVendor
    intent: Create a vendor
    question: How do I add a new vendor to the CMMS?
  - id: getVendor
    intent: Get a vendor
    question: How do I look up one vendor's details?
  - id: updateVendor
    intent: Update a vendor
    question: How do I correct a vendor's phone number?
  - id: deleteVendor
    intent: Delete a vendor
    question: How do I remove a vendor from the CMMS?
  - id: getVendorMetadata
    intent: Get the vendor field schema
    question: What fields and data types does the vendors module use?
  phrasing_ops: 6
  slug: facilio-vendors-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Attach photos, documents, invoices, and other files to work orders. Useful for before/after photos, inspection reports, and supporting documentation.
  name: Facilio Work Order Attachments API
  phrasing_intents:
  - id: listWorkOrderAttachments
    intent: List attachments on a work order
    question: What files have been attached to a maintenance work order?
  - id: addWorkOrderAttachment
    intent: Attach a file to a work order
    question: How do I upload a photo or document to a work order?
  - id: deleteWorkOrderAttachment
    intent: Delete an attachment from a work order
    question: Can I remove a file from a work order?
  - id: downloadWorkOrderAttachment
    intent: Download a work order attachment
    question: How do I download a file attached to a work order?
  phrasing_ops: 4
  slug: facilio-work-order-attachments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Add notes and updates to work orders. Comments provide an audit trail of communication between technicians, managers, and requesters.
  name: Facilio Work Order Comments API
  phrasing_intents:
  - id: listWorkOrderComments
    intent: List comments on a work order
    question: What notes have been added to a maintenance work order?
  - id: addWorkOrderComment
    intent: Add a comment to a work order
    question: How do I add a note to a maintenance work order?
  - id: updateWorkOrderComment
    intent: Edit an existing work order comment
    question: Can I correct a typo in a note on a work order?
  - id: deleteWorkOrderComment
    intent: Delete a comment from a work order
    question: Can I remove a note from a work order?
  phrasing_ops: 4
  slug: facilio-work-order-comments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Work orders represent maintenance tasks, repairs, and scheduled jobs across your facilities. Track them from creation through assignment, execution, and closure. Assign to staff or teams, set prioriti
  name: Facilio Work Orders API
  phrasing_intents:
  - id: listWorkOrders
    intent: List work orders
    question: How do I pull all maintenance work orders from Facilio?
  - id: createWorkOrder
    intent: Create a work order
    question: How do I create a new maintenance work order from an external trigger?
  - id: getWorkOrder
    intent: Get a work order
    question: How do I view one work order with its tasks and photos?
  - id: updateWorkOrder
    intent: Update a work order
    question: How do I change the priority or assignee of an existing work order?
  - id: deleteWorkOrder
    intent: Delete a work order
    question: How do I permanently delete a work order?
  - id: listWorkOrderTasks
    intent: List tasks on a work order
    question: What tasks are on a given work order?
  - id: createWorkOrderTask
    intent: Add a task to a work order
    question: How do I add a new checklist task to an existing work order?
  - id: getWorkOrderTask
    intent: Get one task from a work order
    question: Can I see a single checklist task on a work order with its photos?
  phrasing_ops: 12
  slug: facilio-work-orders-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Amenities are the perks a facility offers (projector, catering, whiteboard, ...), referenced from a facility's `amenities` list.
  name: Facilio Amenities API
  phrasing_intents:
  - id: listAmenities
    intent: List amenities
    question: Which amenities are available for tenants to book?
  - id: createAmenity
    intent: Create an amenity
    question: How do I add a new amenity like catering or a projector?
  - id: getAmenity
    intent: Get an amenity
    question: What are the details of a specific amenity?
  - id: updateAmenity
    intent: Update an amenity
    question: Can I rename an existing amenity?
  - id: deleteAmenity
    intent: Delete an amenity
    question: How do I remove an amenity that is no longer offered?
  - id: getAmenityMetadata
    intent: Get the amenity field schema
    question: What fields and allowed values does an amenity have?
  phrasing_ops: 6
  slug: facilio-amenities-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Deliveries track packages received on-site for employees, including carrier, tracking number, and delivery status.
  name: Facilio Deliveries API
  phrasing_intents:
  - id: listDeliveries
    intent: List deliveries received on-site
    question: Which packages have been received on-site for our employees?
  - id: createDelivery
    intent: Record a package received on-site
    question: How do I log a package that was received on-site for an employee?
  - id: getDelivery
    intent: Get a delivery record
    question: What carrier and delivery area were recorded for a specific delivery?
  - id: updateDelivery
    intent: Update a delivery record
    question: Can I correct the carrier or delivery area on an existing delivery?
  - id: deleteDelivery
    intent: Delete a delivery record
    question: Can I remove a delivery record that was logged by mistake?
  - id: getDeliveryMetadata
    intent: Get the delivery field schema
    question: Which fields and data types does the deliveries module use?
  - id: listDeliveryAttachments
    intent: List attachments on a delivery
    question: What photos or signature files are attached to a delivery?
  - id: addDeliveryAttachment
    intent: Upload an attachment to a delivery
    question: How do I upload a photo of a package received on-site?
  phrasing_ops: 14
  slug: facilio-deliveries-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Delivery areas are the drop-off locations packages are received at, referenced by deliveries.
  name: Facilio Delivery Areas API
  phrasing_intents:
  - id: listDeliveryAreas
    intent: List delivery areas
    question: Which drop-off locations are set up for deliveries?
  - id: createDeliveryArea
    intent: Create a delivery area
    question: How do I add a new drop-off location for deliveries?
  - id: getDeliveryArea
    intent: Get a delivery area
    question: What are the details of one delivery area?
  - id: updateDeliveryArea
    intent: Update a delivery area
    question: Can I change the details of an existing delivery area?
  - id: deleteDeliveryArea
    intent: Delete a delivery area
    question: How do I remove a drop-off location?
  - id: getDeliveryAreaMetadata
    intent: Get the delivery area field schema
    question: What fields and data types does a delivery area have?
  phrasing_ops: 6
  slug: facilio-delivery-areas-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Departments are organizational units used to group employees and desks, with rollup counts of each.
  name: Facilio Departments API
  phrasing_intents:
  - id: listDepartments
    intent: List departments
    question: Which departments exist in our organization?
  - id: createDepartment
    intent: Create a department
    question: How do I create a new department for a new team?
  - id: getDepartment
    intent: Get a department
    question: What are the details of one department?
  - id: updateDepartment
    intent: Update a department
    question: Can I rename an existing department?
  - id: deleteDepartment
    intent: Delete a department
    question: How do I remove a department we no longer use?
  - id: getDepartmentMetadata
    intent: Get the department field schema
    question: What fields and data types does a department have?
  phrasing_ops: 6
  slug: facilio-departments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Desks are individual workstations within a space, assignable to employees and departments for hot-desking or fixed seating.
  name: Facilio Desks API
  phrasing_intents:
  - id: listDesks
    intent: List workstations
    question: Which workstations are set up in our offices?
  - id: createDesk
    intent: Create a workstation
    question: How do I add a new workstation to a site?
  - id: getDesk
    intent: Get a workstation
    question: Which site and room is a particular desk in?
  - id: updateDesk
    intent: Update a workstation
    question: Can I change the details of an existing workstation?
  - id: deleteDesk
    intent: Delete a workstation
    question: Can I remove a workstation we no longer use?
  - id: getDeskMetadata
    intent: Get the desk field schema
    question: What fields and data types does the desks module use?
  - id: getDeskBookingDetails
    intent: Get an employee's desk and bookings
    question: Which desk is an employee assigned to and which is booked?
  phrasing_ops: 7
  slug: facilio-desks-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Attach documents and photos to an employee record.
  name: Facilio Employee Attachments API
  phrasing_intents:
  - id: listEmployeeAttachments
    intent: List an employee's attachments
    question: What files are attached to an employee's record?
  - id: addEmployeeAttachment
    intent: Attach a file to an employee
    question: How do I upload a file to an employee's record?
  - id: deleteEmployeeAttachment
    intent: Delete an employee attachment
    question: Can I remove a file from an employee's record?
  - id: downloadEmployeeAttachment
    intent: Download an employee attachment
    question: Can I download a file attached to an employee?
  phrasing_ops: 4
  slug: facilio-employee-attachments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Notes on an employee record.
  name: Facilio Employee Comments API
  phrasing_intents:
  - id: listEmployeeComments
    intent: List comments on an employee
    question: What has an employee written on their record?
  - id: addEmployeeComment
    intent: Add a comment to an employee
    question: How do I leave a note on an employee's record?
  - id: updateEmployeeComment
    intent: Edit an employee comment
    question: How do I correct a note on an employee?
  - id: deleteEmployeeComment
    intent: Delete a comment from an employee
    question: Can I remove a note from an employee's record?
  phrasing_ops: 4
  slug: facilio-employee-comments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Employee records — your internal staff (a People-extended module) with name, contact details, designation, and department — used for assignment and directory lookups.
  name: Facilio Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: How do I find all the maintenance staff in Facilio?
  - id: createEmployee
    intent: Create an employee
    question: How do I add a new maintenance technician to Facilio?
  - id: bulkCreateEmployees
    intent: Create many employees at once
    question: Can I import a whole team of employees in one request?
  - id: getEmployee
    intent: Get an employee
    question: How do I look up one employee's record?
  - id: updateEmployee
    intent: Update an employee
    question: How do I change an employee's email address?
  - id: deleteEmployee
    intent: Delete an employee
    question: How do I remove a former employee from Facilio?
  phrasing_ops: 6
  slug: facilio-employees-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Facilities are bookable resources configured for slot-based booking — conference rooms, hot-desk pools, or parking areas — with pricing, capacity, and availability rules.
  name: Facilio Facilities API
  phrasing_intents:
  - id: listFacilities
    intent: List bookable facilities
    question: Which bookable facilities are set up for slot-based booking?
  - id: createFacility
    intent: Create a bookable facility
    question: How do I add a new bookable facility for slot booking?
  - id: getFacility
    intent: Get a bookable facility
    question: How do I look up one bookable facility?
  - id: updateFacility
    intent: Update a bookable facility
    question: How do I change the name or settings of a bookable facility?
  - id: deleteFacility
    intent: Delete a bookable facility
    question: How do I remove a bookable facility?
  - id: getFacilityMetadata
    intent: Get the facility field schema
    question: What fields and data types does a bookable facility have?
  phrasing_ops: 6
  slug: facilio-facilities-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Facility bookings reserve one or more facility slots, with attendee tracking, cancellation, and an approval/state-flow lifecycle.
  name: Facilio Facility Bookings API
  phrasing_intents:
  - id: listFacilityBookings
    intent: List facility bookings
    question: Which conference rooms are booked across my facilities?
  - id: createFacilityBooking
    intent: Book a facility slot
    question: How do I reserve a conference room for a meeting?
  - id: getFacilityBooking
    intent: Get a facility booking
    question: What are the details of one facility booking?
  - id: updateFacilityBooking
    intent: Update a facility booking
    question: Can I change the date of an existing facility booking?
  - id: deleteFacilityBooking
    intent: Delete a facility booking
    question: Can I delete a facility booking?
  - id: getFacilityBookingMetadata
    intent: Get facility booking field schema
    question: What fields and allowed values does a facility booking have?
  - id: cancelFacilityBooking
    intent: Cancel a facility booking
    question: How do I cancel a facility booking and release its slots?
  phrasing_ops: 7
  slug: facilio-facility-bookings-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Facility slots are the pre-generated, bookable time windows for a facility, produced by a scheduled job. Read-only — browse availability, then reference a slot when creating a facility booking.
  name: Facilio Facility Slots API
  phrasing_intents:
  - id: listSlots
    intent: List bookable facility slots
    question: Which facility slots are available for booking?
  - id: getSlot
    intent: Get a facility slot
    question: What are the details of a specific facility slot?
  - id: getSlotMetadata
    intent: Get facility slot field schema
    question: What fields and allowed values does a facility slot have?
  phrasing_ops: 3
  slug: facilio-facility-slots-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Date-range overrides on a facility's normal availability — an extra window or a blackout, optionally at a special cost.
  name: Facilio Facility Special Availability API
  phrasing_intents:
  - id: listFacilitySpecialAvailability
    intent: List facility special availability overrides
    question: Which days are facilities blocked out of normal availability?
  - id: createFacilitySpecialAvailability
    intent: Override a facility's normal availability
    question: How do I block out a facility for a special event?
  - id: getFacilitySpecialAvailability
    intent: Get a facility special availability override
    question: What dates and remarks does a facility special availability override have?
  - id: updateFacilitySpecialAvailability
    intent: Update a facility special availability override
    question: Can I change the dates or remarks on a facility special availability override?
  - id: deleteFacilitySpecialAvailability
    intent: Delete a facility special availability override
    question: Can I remove a facility special availability override?
  phrasing_ops: 5
  slug: facilio-facility-special-availability-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: A facility's recurring weekly availability windows (e.g. "Mondays 9am-5pm"), used with the nightly slot-generation job to produce bookable slots.
  name: Facilio Facility Weekday Availability API
  phrasing_intents:
  - id: listFacilityWeekdayAvailability
    intent: List facility weekday availability windows
    question: Which days and times is a facility available for work each week?
  - id: createFacilityWeekdayAvailability
    intent: Create a facility weekday availability window
    question: How do I schedule a recurring weekly availability window for a facility?
  - id: getFacilityWeekdayAvailability
    intent: Get a facility weekday availability window
    question: What start and end times are set for one facility availability window?
  - id: updateFacilityWeekdayAvailability
    intent: Update a facility weekday availability window
    question: Can I change the start and end times of an existing facility availability window?
  - id: deleteFacilityWeekdayAvailability
    intent: Delete a facility weekday availability window
    question: Can I remove a facility's weekly availability window?
  phrasing_ops: 5
  slug: facilio-facility-weekday-availability-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Indoor floor plans are the visual maps of a floor, mapping desks, rooms, and other spaces to on-screen coordinates for the floor plan viewer and booking UI.
  name: Facilio Indoor Floor Plans API
  phrasing_intents:
  - id: listIndoorFloorPlans
    intent: List indoor floor plans
    question: Which indoor floor plans exist for a building?
  - id: createIndoorFloorPlan
    intent: Create an indoor floor plan
    question: How do I upload a visual map of a floor?
  - id: getIndoorFloorPlan
    intent: Get an indoor floor plan
    question: What are the details of one indoor floor plan?
  - id: updateIndoorFloorPlan
    intent: Update an indoor floor plan
    question: How do I edit an existing indoor floor plan?
  - id: deleteIndoorFloorPlan
    intent: Delete an indoor floor plan
    question: Can I remove an indoor floor plan?
  - id: getIndoorFloorPlanMetadata
    intent: Get the field schema for indoor floor plans
    question: What fields and data types does an indoor floor plan have?
  - id: getIndoorFloorPlanViewData
    intent: Get markers and zones for a floor plan viewer
    question: What markers and zones are on a floor plan?
  - id: getIndoorFloorPlanPropertiesData
    intent: Get properties for an object on a floor plan
    question: What properties are set on a marker or zone on a floor plan?
  phrasing_ops: 10
  slug: facilio-indoor-floor-plans-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Attach reference documents, SOPs, and diagrams to a job plan.
  name: Facilio Job Plan Attachments API
  phrasing_intents:
  - id: listJobPlanAttachments
    intent: List attachments on a job plan
    question: What files are attached to a job plan?
  - id: addJobPlanAttachment
    intent: Attach a file to a job plan
    question: How do I attach a document to a maintenance plan?
  - id: deleteJobPlanAttachment
    intent: Remove an attachment from a job plan
    question: How do I remove a file from a job plan?
  - id: downloadJobPlanAttachment
    intent: Download a job plan attachment
    question: How do I download a file attached to a job plan?
  phrasing_ops: 4
  slug: facilio-job-plan-attachments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Notes and discussion on a job plan.
  name: Facilio Job Plan Comments API
  phrasing_intents:
  - id: listJobPlanComments
    intent: List comments on a job plan
    question: What comments have been left on a job plan?
  - id: addJobPlanComment
    intent: Add a comment to a job plan
    question: How do I add a note to a job plan?
  - id: updateJobPlanComment
    intent: Edit a comment on a job plan
    question: How do I edit a comment on a job plan?
  - id: deleteJobPlanComment
    intent: Delete a comment from a job plan
    question: Can I remove a comment from a job plan?
  phrasing_ops: 4
  slug: facilio-job-plan-comments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Job plans are reusable task templates — ordered checklists of work — that drive preventive maintenance and inspections. Each plan holds task sections with input-type tasks (readings, text, numeric, op
  name: Facilio Job Plans API
  phrasing_intents:
  - id: listJobPlans
    intent: List job plans
    question: Which maintenance job plans are available to reuse?
  - id: createJobPlan
    intent: Create a job plan
    question: How do I create a reusable maintenance job plan with sections and tasks?
  - id: getJobPlanTaskMetadata
    intent: Get allowed values for job plan tasks
    question: What input types and frequencies can a job plan task use?
  - id: bulkCreateJobPlans
    intent: Create many job plans at once
    question: How do I bulk import a list of job plans with their tasks?
  - id: getJobPlan
    intent: Get a job plan with its sections and tasks
    question: How do I see the sections and tasks inside one job plan?
  - id: updateJobPlan
    intent: Edit a job plan
    question: Can I edit an active job plan directly?
  - id: deleteJobPlan
    intent: Delete a job plan
    question: How do I permanently delete a job plan?
  - id: reviseJobPlan
    intent: Revise an active job plan
    question: How do I edit a published job plan without changing the active version?
  phrasing_ops: 11
  slug: facilio-job-plans-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Lockers are storage units within a space, assignable to employees.
  name: Facilio Lockers API
  phrasing_intents:
  - id: listLockers
    intent: List storage lockers
    question: Which storage lockers are set up in my facility?
  - id: createLocker
    intent: Create a storage locker
    question: How do I add a new locker for an employee?
  - id: getLocker
    intent: Get a locker
    question: What are the details of one locker?
  - id: updateLocker
    intent: Update a locker
    question: Can I change the name or site of an existing locker?
  - id: deleteLocker
    intent: Delete a locker
    question: Can I remove a locker I no longer need?
  - id: getLockerMetadata
    intent: Get locker field schema
    question: What fields and data types does a locker record have?
  phrasing_ops: 6
  slug: facilio-lockers-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Parking stalls are individual parking spaces within a site, categorized by parking type and mode, and optionally assignable to employees.
  name: Facilio Parking Stalls API
  phrasing_intents:
  - id: listParkingStalls
    intent: List parking stalls
    question: Which parking stalls are available at a site?
  - id: createParkingStall
    intent: Create a parking stall
    question: How do I add a new parking stall?
  - id: getParkingStall
    intent: Get a parking stall
    question: What are the details of one parking stall?
  - id: updateParkingStall
    intent: Update a parking stall
    question: How do I change a parking stall's details?
  - id: deleteParkingStall
    intent: Delete a parking stall
    question: How do I remove a parking stall?
  - id: getParkingStallMetadata
    intent: Get parking stall field schema
    question: What fields and data types does a parking stall have?
  phrasing_ops: 6
  slug: facilio-parking-stalls-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Read-only view of item purchase batches — per-batch quantity, remaining stock, unit cost, and serial tracking. Records are produced by the inventory receipt and purchase-order flows, not created direc
  name: Facilio Purchased Items API
  phrasing_intents:
  - id: listPurchasedItems
    intent: List purchased inventory item batches
    question: How do I see every batch of inventory I've purchased in Facilio?
  - id: getPurchasedItem
    intent: Get one purchased item batch
    question: What quantity and cost does one purchase batch have?
  phrasing_ops: 2
  slug: facilio-purchased-items-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Rooms are a specialized space type — meeting rooms, phone rooms, wellness rooms, and more — categorized by room type.
  name: Facilio Rooms API
  phrasing_intents:
  - id: listRooms
    intent: List meeting and phone rooms
    question: Which meeting rooms and phone rooms exist in our facilities?
  - id: createRoom
    intent: Create a meeting or phone room
    question: How do I add a new meeting room to a site?
  - id: getRoom
    intent: Get a room
    question: What are the details of one room?
  - id: updateRoom
    intent: Update a room
    question: Can I change the name or site of an existing room?
  - id: deleteRoom
    intent: Delete a room
    question: How do I remove a meeting room we no longer use?
  - id: getRoomMetadata
    intent: Get the room field schema
    question: What fields and data types does the rooms module use?
  phrasing_ops: 6
  slug: facilio-rooms-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Space bookings reserve a space, desk, or parking stall for a time window, with attendee tracking and a booking lifecycle (pending, booked, checked in, checked out, cancelled).
  name: Facilio Space Bookings API
  phrasing_intents:
  - id: listSpaceBookings
    intent: List space bookings
    question: Which meeting rooms, desks or parking spots are booked across my portfolio?
  - id: createSpaceBooking
    intent: Book a space, desk or parking spot
    question: How do I reserve a conference room for a meeting?
  - id: getSpaceBooking
    intent: Get a space booking
    question: What are the details of one space booking?
  - id: updateSpaceBooking
    intent: Update a space booking
    question: Can I change the time of an existing space booking?
  - id: deleteSpaceBooking
    intent: Delete a space booking
    question: Can I delete a space booking?
  - id: getSpaceBookingMetadata
    intent: Get the space booking field schema
    question: What fields and data types does a space booking have?
  - id: cancelSpaceBooking
    intent: Cancel a space booking
    question: How do I cancel a meeting room booking?
  - id: extendSpaceBooking
    intent: Extend a space booking
    question: Can I extend a meeting room booking?
  phrasing_ops: 9
  slug: facilio-space-bookings-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Attach method statements, risk assessments, photos, and supporting documents to a work permit.
  name: Facilio Work Permit Attachments API
  phrasing_intents:
  - id: listWorkPermitAttachments
    intent: List attachments on a work permit
    question: Which documents are attached to a work permit?
  - id: addWorkPermitAttachment
    intent: Attach a file to a work permit
    question: How do I upload a document to a work permit?
  - id: deleteWorkPermitAttachment
    intent: Remove an attachment from a work permit
    question: How do I remove a file from a work permit?
  - id: downloadWorkPermitAttachment
    intent: Download a work permit attachment
    question: How do I download a document attached to a work permit?
  phrasing_ops: 4
  slug: facilio-work-permit-attachments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: The safety checklist items on a permit — filled and reviewed through its lifecycle — plus the read-only permit-type checklist templates and categories they are generated from.
  name: Facilio Work Permit Checklists API
  phrasing_intents:
  - id: listWorkPermitChecklistItems
    intent: List filled checklist items across permits
    question: Which checklist items have been filled in across my work permits?
  - id: getWorkPermitChecklistItem
    intent: Get a checklist item on a permit
    question: What does one checklist item on a permit say?
  - id: updateWorkPermitChecklistItem
    intent: Fill or review a permit checklist item
    question: How do I record remarks on a permit checklist item?
  - id: listWorkPermitTypeChecklists
    intent: List permit-type checklist templates
    question: What checklist item templates are configured on permit types?
  - id: getWorkPermitTypeChecklist
    intent: Get a permit-type checklist template
    question: What does one permit-type checklist template contain?
  - id: listWorkPermitTypeChecklistCategories
    intent: List permit-type checklist categories
    question: How are permit-type checklist templates grouped?
  - id: getWorkPermitTypeChecklistCategory
    intent: Get a permit-type checklist category
    question: What does one permit-type checklist category contain?
  phrasing_ops: 7
  slug: facilio-work-permit-checklists-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Notes and the communication trail on a work permit between requesters, issuers, and reviewers.
  name: Facilio Work Permit Comments API
  phrasing_intents:
  - id: listWorkPermitComments
    intent: List comments on a work permit
    question: What notes have been added to a work permit?
  - id: addWorkPermitComment
    intent: Add a comment to a work permit
    question: How do I add a note to a work permit?
  - id: updateWorkPermitComment
    intent: Edit an existing comment on a work permit
    question: Can I edit a note I already added to a permit?
  - id: deleteWorkPermitComment
    intent: Delete a comment from a work permit
    question: How do I remove a note from a work permit?
  phrasing_ops: 4
  slug: facilio-work-permit-comments-api
- baseURL: https://us.facilioapis.com/maintenance/api/v5
  baseurl_source: declared
  description: Work permits authorize and control high-risk work (hot work, confined space, working at height, and similar). A permit is raised against a permit type, auto-populated with a safety checklist, and adva
  name: Facilio Work Permits API
  phrasing_intents:
  - id: listWorkPermits
    intent: List work permits
    question: Which work permits are open or in progress across my sites?
  - id: createWorkPermit
    intent: Create a work permit
    question: How do I create a new work permit for a site?
  - id: bulkCreateWorkPermits
    intent: Create many work permits at once
    question: Can I create several work permits in one request?
  - id: getWorkPermit
    intent: Get a work permit
    question: What status and checklist does a specific work permit have?
  - id: updateWorkPermit
    intent: Update a work permit
    question: Can I change the status or notes on an existing work permit?
  - id: deleteWorkPermit
    intent: Delete a work permit
    question: Can I permanently delete a work permit?
  - id: getWorkPermitChecklist
    intent: Get a work permit's checklist
    question: What pre- and post-requisite items does a work permit require?
  - id: submitWorkPermitPreRequisites
    intent: Mark pre-requisites as filled
    question: How do I mark the pre-requisite checklist as filled?
  phrasing_ops: 13
  slug: facilio-work-permits-api
artifact_total: 108
collections:
- collection_type: open
  name: Facilio REST Assets API
  slug: open-facilio-assets-api
- collection_type: open
  name: Facilio REST Assets Buildings API
  slug: open-facilio-buildings-api
- collection_type: open
  name: Facilio REST Assets Client Contacts API
  slug: open-facilio-client-contacts-api
- collection_type: open
  name: Facilio REST Assets Client Credits API
  slug: open-facilio-client-credits-api
- collection_type: open
  name: Facilio REST Assets Clients API
  slug: open-facilio-clients-api
- collection_type: open
  name: Facilio REST Assets Common API
  slug: open-facilio-common-api
- collection_type: open
  name: Facilio REST Assets Custom Modules API
  slug: open-facilio-custom-modules-api
- collection_type: open
  name: Facilio REST Assets Floors API
  slug: open-facilio-floors-api
- collection_type: open
  name: Facilio REST Assets Inventory Requests API
  slug: open-facilio-inventory-requests-api
- collection_type: open
  name: Facilio REST Assets Invoices API
  slug: open-facilio-invoices-api
- collection_type: open
  name: Facilio REST Assets Item Types API
  slug: open-facilio-item-types-api
- collection_type: open
  name: Facilio REST Assets Items API
  slug: open-facilio-items-api
- collection_type: open
  name: Facilio REST Assets Picklists API
  slug: open-facilio-picklists-api
- collection_type: open
  name: Facilio REST Assets Purchase Orders API
  slug: open-facilio-purchase-orders-api
- collection_type: open
  name: Facilio REST Assets Purchase Requests API
  slug: open-facilio-purchase-requests-api
- collection_type: open
  name: Facilio REST Assets Quotes API
  slug: open-facilio-quotes-api
- collection_type: open
  name: Facilio REST Assets Receivables API
  slug: open-facilio-receivables-api
- collection_type: open
  name: Facilio REST Assets Service Request Attachments API
  slug: open-facilio-service-request-attachments-api
- collection_type: open
  name: Facilio REST Assets Service Request Comments API
  slug: open-facilio-service-request-comments-api
- collection_type: open
  name: Facilio REST Assets Service Requests API
  slug: open-facilio-service-requests-api
- collection_type: open
  name: Facilio REST Assets Services API
  slug: open-facilio-services-api
- collection_type: open
  name: Facilio REST Assets Sites API
  slug: open-facilio-sites-api
- collection_type: open
  name: Facilio REST Assets Spaces API
  slug: open-facilio-spaces-api
- collection_type: open
  name: Facilio REST Assets Storerooms API
  slug: open-facilio-storerooms-api
- collection_type: open
  name: Facilio REST Assets Tenant Contacts API
  slug: open-facilio-tenant-contacts-api
- collection_type: open
  name: Facilio REST Assets Tenant Units API
  slug: open-facilio-tenant-units-api
- collection_type: open
  name: Facilio REST Assets Tenants API
  slug: open-facilio-tenants-api
- collection_type: open
  name: Facilio REST Assets Tool Types API
  slug: open-facilio-tool-types-api
- collection_type: open
  name: Facilio REST Assets Tools API
  slug: open-facilio-tools-api
- collection_type: open
  name: Facilio REST Assets Vendor Contacts API
  slug: open-facilio-vendor-contacts-api
- collection_type: open
  name: Facilio REST Assets Vendor Credits API
  slug: open-facilio-vendor-credits-api
- collection_type: open
  name: Facilio REST Assets Vendors API
  slug: open-facilio-vendors-api
- collection_type: open
  name: Facilio REST Assets Work Order Attachments API
  slug: open-facilio-work-order-attachments-api
- collection_type: open
  name: Facilio REST Assets Work Order Comments API
  slug: open-facilio-work-order-comments-api
- collection_type: open
  name: Facilio REST Assets Work Orders API
  slug: open-facilio-work-orders-api
common:
- group: commercial
  href: https://artifacts.apis.io/facilio/plans/facilio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facilio-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://facilio.com/blog/rss/
- group: other
  href: https://artifacts.apis.io/facilio/capabilities/facilio-capability-edges.yml
  title: Facilio Business Capability Map
  type: CapabilityMap
  url: capabilities/facilio-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/facilio/security/facilio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facilio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/facilio/agentic-access/facilio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/facilio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/facilio/scopes/facilio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/facilio-scopes.yml
- group: auth
  href: https://artifacts.apis.io/facilio/authentication/facilio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facilio-authentication.yml
- group: agent
  href: https://artifacts.apis.io/facilio/mcp/facilio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/facilio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/facilio/well-known/facilio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facilio-well-known.yml
- group: other
  href: https://artifacts.apis.io/facilio/well-known/facilio-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/facilio-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/facilio/llms/facilio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facilio-llms.txt
- group: design
  href: https://artifacts.apis.io/facilio/conventions/facilio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/facilio-conventions.yml
- group: design
  href: https://artifacts.apis.io/facilio/errors/facilio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/facilio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/facilio/lifecycle/facilio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/facilio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/facilio/conformance/facilio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facilio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://facilio.com/ai-suite/mcp/
- group: design
  href: https://artifacts.apis.io/facilio/data-model/facilio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/facilio-data-model.yml
- group: build
  href: https://artifacts.apis.io/facilio/packages/facilio-packages.yml
  title: ''
  type: Packages
  url: packages/facilio-packages.yml
- group: build
  href: https://artifacts.apis.io/facilio/packages/facilio-packages.yml
  title: ''
  type: SDKs
  url: packages/facilio-packages.yml
- group: design
  href: https://artifacts.apis.io/facilio/components/facilio-components.yml
  title: ''
  type: Components
  url: components/facilio-components.yml
- group: other
  href: https://artifacts.apis.io/facilio/overlays/facilio-v5-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/facilio-v5-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/facilio/security/facilio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/facilio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://facilio.com/security/
- group: agent
  href: https://artifacts.apis.io/facilio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://facilio.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://facilio.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://facilio.com/developers/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://facilio.com/developers/docs/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://facilio.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://facilio.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://facilio.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://facilio.com/help/
- group: start
  title: ''
  type: SignUp
  url: https://facilio.com/request-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facilio.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facilio.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/facilio/terms/facilio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facilio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facilio/privacy/facilio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facilio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facilio/compliance/facilio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/facilio-compliance.yml
- group: other
  href: https://artifacts.apis.io/facilio/eligibility/facilio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facilio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/facilio/ai-preferences/facilio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/facilio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/facilio/data-license/facilio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/facilio-data-license.yml
created: '2026-07-17'
description: Facilio is a connected operations platform for facility, property, and asset management, built around an AI-powered CMMS (Computerized Maintenance Management System). It unifies maintenance teams, vendors, tenants, and building systems so operators can run work orders, service requests, assets, inventory, purchasing, and portfolio data across multi-site real estate at scale. The platform spans Connected CMMS, the Atom AI suite, Connected Buildings (energy and sustainability), and Connected Refrigeration (IoT monitoring). Facilio exposes a versioned REST API (v5), a FOQL SQL-like query language, embeddable Connected Apps, and a hosted Model Context Protocol (MCP) server so ERP, accounting, BMS, IoT, CRM, and reporting systems — and AI agents — can query and act on operational data using the caller's existing Facilio permissions. Facilio serves retail chains, healthcare, commercial real estate portfolios, FM service providers, and education across US, EU, UK, AU, AE, and SA regions.
finops:
- has_sources: true
  method: derived
  name: Facilio Finops
  primary_unit: ''
  service_category: ''
  slug: facilio-finops
  template: true
image: https://facilio.com/images/homepage-v2/facilio-og.png
layout: provider
mcp_servers:
- description: Connected operations platform for facility, property, and asset management. The Facilio MCP server lets agents query and act on work orders, assets, service requests, tenants, vendors, and portfolio d
  name: Facilio
  slug: facilio
modified: '2026-10-06'
name: Facilio
nav: Providers
network: true
overview: 'Facilio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Assets API, Buildings API, Client Contacts API, and 58 more. Tagged areas include Company, Artificial Intelligence, Facility Management, CMMS, and Property Operations.


  The Facilio catalog on APIs.io includes 1 Spectral governance ruleset.


  Facilio''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, signup flow, and 34 more developer resources.'
plans:
- name: Facilio Plans Pricing
  plan_count: 3
  slug: facilio-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Facilio API Rules
  rule_count: 71
  severity_counts:
    error: 59
    hint: 0
    info: 4
    warn: 8
  slug: facilio-rules
scopes:
- name: Facilio Scopes
  scope_count: 7
  slug: facilio-scopes
  summary_line: 7 scopes · authorizationCode/password
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.25
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 59.7
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 62
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/facilio/facilio-2026-07-25T214135.png
security:
- kind: authentication
  name: Facilio Authentication
  slug: facilio-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Facilio Domain Security
  slug: facilio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Facilio Vulnerability Disclosure
  slug: facilio-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Create and track a maintenance work order
  slug: facilio-create-work-order
  url: https://artifacts.apis.io/facilio/skills/facilio-create-work-order.md
- name: Sync assets with an external system
  slug: facilio-sync-assets
  url: https://artifacts.apis.io/facilio/skills/facilio-sync-assets.md
- name: Triage a tenant service request
  slug: facilio-triage-service-request
  url: https://artifacts.apis.io/facilio/skills/facilio-triage-service-request.md
slug: facilio
tags:
- Company
- Artificial Intelligence
- Facility Management
- CMMS
- Property Operations
- Maintenance
- Asset Management
- Real Estate
- IoT
- Buildings
website: https://facilio.com
---
