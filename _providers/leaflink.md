---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 165
  human_in_the_loop: 0
  name: LeafLink Agentic Access
  operation_count: 380
  slug: leaflink-agentic-access
  summary_line: 380 operations · 165 acting
api_count: 2
apis:
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The ActiveEntry API from LeafLink — 2 operation(s) for activeentry.
  name: LeafLink Active Entry API
  phrasing_intents:
  - id: customers_active_entries_list
    intent: List company activity entries
    question: Which company activity entries have been created since a date?
  - id: customers_active_entries_retrieve
    intent: Get a company active entry
    question: What does a single company activity entry contain?
  phrasing_ops: 2
  slug: leaflink-activeentry-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The `CompanyActivityEntry` model represents a CRM action taken by a staff member that relates to a customer, with an optional description.
  name: LeafLink Activity Entries API
  phrasing_intents:
  - id: activity-entries_list
    intent: List company activity entries
    question: What did my team log about a customer in the CRM?
  - id: activity-entries_create
    intent: Log an activity entry
    question: How do I log a note about a customer in the CRM?
  - id: activity-entries_read
    intent: Get an activity entry
    question: What does a specific activity entry say?
  - id: activity-entries_partial_update
    intent: Edit an activity entry
    question: Can I edit the note on an existing activity entry?
  - id: activity-entries_delete
    intent: Mark an activity entry as deleted
    question: How do I delete an activity entry from the CRM?
  phrasing_ops: 5
  slug: leaflink-activity-entries-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The batch API from LeafLink — 2 operation(s) for batch.
  name: LeafLink Batch API
  phrasing_intents:
  - id: batches_list
    intent: List batches
    question: Which batches are in my company's inventory?
  - id: batches_create
    intent: Create a batch
    question: How do I create a new batch from just a batch number?
  - id: batches_retrieve
    intent: Get a batch
    question: What are the details of one batch?
  - id: batches_update
    intent: Update a batch
    question: How do I change a batch's status or expiration date?
  phrasing_ops: 4
  slug: leaflink-batch-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The batch-documents API from LeafLink — 2 operation(s) for batch-documents.
  name: LeafLink Batch Documents API
  phrasing_intents:
  - id: getBatchDocuments
    intent: List batch documents
    question: Which documents have been uploaded to my batches?
  - id: postBatchDocuments
    intent: Upload a batch document
    question: How do I attach a file to a batch?
  - id: batch-documents_read
    intent: Retrieve a batch document
    question: What is in a specific batch document?
  - id: batch-documents_delete
    intent: Delete a batch document
    question: How do I remove a batch document?
  phrasing_ops: 4
  slug: leaflink-batch-documents-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The batches API from LeafLink — 3 operation(s) for batches.
  name: LeafLink Batches API
  phrasing_intents:
  - id: batches_partial_update
    intent: Update a batch's details
    question: Can I change a batch's supplier or harvest date?
  - id: batches_destroy
    intent: Delete a batch (v2)
    question: Can I delete a batch by its v2 id?
  - id: batches_list
    intent: List batches
    question: Which batches were produced on a given date?
  - id: batches_create
    intent: Create a batch
    question: How do I record a new batch with its cannabinoid results?
  - id: batches__read
    intent: Retrieve a batch
    question: What are the details of one batch?
  - id: batches__partial_update
    intent: Update a batch
    question: Can I change a batch's production batch number or date?
  - id: batches__delete
    intent: Delete a batch
    question: How do I delete a batch?
  phrasing_ops: 7
  slug: leaflink-batches-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Brand API from LeafLink — 4 operation(s) for brand.
  name: LeafLink Brand API
  phrasing_intents:
  - id: brands_list
    intent: List cannabis brands
    question: Which cannabis brands are available to sell?
  - id: brands_retrieve
    intent: Get a cannabis brand
    question: What details are stored for one cannabis brand?
  - id: brands_recommended_list
    intent: List recently purchased brands
    question: Which brands has a company recently bought?
  - id: content_brands_listing_list
    intent: List brands for the shop page
    question: Which brands appear on the Shop Brands page?
  phrasing_ops: 4
  slug: leaflink-brand-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The brands API from LeafLink — 3 operation(s) for brands.
  name: LeafLink Brands API
  phrasing_intents:
  - id: brands_recommended_retrieve
    intent: Get a recommended brand
    question: How do I look up a brand that was recommended to me?
  - id: brands_list
    intent: List brands
    question: Which brands are available to list?
  - id: brands_read
    intent: Get a brand
    question: How do I look up one brand by its ID?
  phrasing_ops: 3
  slug: leaflink-brands-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The buyer-orders API from LeafLink — 1 operation(s) for buyer-orders.
  name: LeafLink Buyer Orders API
  phrasing_intents:
  - id: buyer-orders_list
    intent: List my buyer orders
    question: Which orders have I placed as a buyer?
  phrasing_ops: 1
  slug: leaflink-buyer-orders-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Buyer Product Image API from LeafLink — 2 operation(s) for buyer product image.
  name: LeafLink Buyer Product Image API
  phrasing_intents:
  - id: buyers_product_images_list
    intent: List product images
    question: Which product images are available for my company?
  - id: buyers_product_images_retrieve
    intent: Get a product image
    question: How do I fetch one product image by ID?
  phrasing_ops: 2
  slug: leaflink-buyer-product-image-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The chats API from LeafLink — 4 operation(s) for chats.
  name: LeafLink Chats API
  phrasing_intents:
  - id: chats_list
    intent: List marketplace discussions
    question: Which marketplace discussions are still in progress?
  - id: chats_create
    intent: Start a new marketplace discussion
    question: How do I start a new discussion between two companies?
  - id: chats_retrieve
    intent: Get a marketplace discussion
    question: What is in a specific marketplace discussion?
  - id: chats_update
    intent: Replace a marketplace discussion
    question: How do I overwrite a whole marketplace discussion?
  - id: chats_partial_update
    intent: Edit a Marketplace chat
    question: Can I rename a Marketplace chat?
  - id: chats_destroy
    intent: Delete a marketplace discussion
    question: How do I delete a marketplace discussion?
  - id: chats_messages_read_partial_update
    intent: Mark a chat message as read
    question: How do I mark a specific message in a chat as read?
  - id: chats_bulk_update_partial_update
    intent: Complete or reopen several marketplace discussions
    question: How do I mark many marketplace discussions as completed at once?
  phrasing_ops: 8
  slug: leaflink-chats-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The companies API from LeafLink — 2 operation(s) for companies.
  name: LeafLink Companies API
  phrasing_intents:
  - id: companies_list
    intent: List companies I work for
    question: Which companies am I a staff member of?
  - id: companies_read
    intent: Get a company
    question: How do I look up one company by its ID?
  phrasing_ops: 2
  slug: leaflink-companies-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Company API from LeafLink — 1 operation(s) for company.
  name: LeafLink Company API
  phrasing_intents:
  - id: companies_stats_cashback_retrieve
    intent: Get a company's potential cashback earnings
    question: How much cashback could my company earn on the marketplace?
  phrasing_ops: 1
  slug: leaflink-company-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The company_messages API from LeafLink — 2 operation(s) for company_messages.
  name: LeafLink Company Messages API
  phrasing_intents:
  - id: company_messages_find_seller_list
    intent: Find companies to message
    question: How do I find companies to send a message to?
  - id: company_messages_find_seller_retrieve
    intent: Look up a company to message
    question: How do I look up a company by ID?
  phrasing_ops: 2
  slug: leaflink-company-messages-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The company-staff API from LeafLink — 2 operation(s) for company-staff.
  name: LeafLink Company Staff API
  phrasing_intents:
  - id: company-staff_list
    intent: List staff members
    question: Who are the staff members at a company?
  - id: company-staff_read
    intent: Get a staff member
    question: How do I look up one staff member by ID?
  phrasing_ops: 2
  slug: leaflink-company-staff-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The compliance API from LeafLink — 4 operation(s) for compliance.
  name: LeafLink Compliance API
  phrasing_intents:
  - id: compliance_license_types_list
    intent: List compliance license types
    question: What license types does a company need to operate in a state?
  - id: compliance_license_types_retrieve
    intent: Get a compliance license type
    question: What does a specific license type cover?
  - id: compliance_licenses_list
    intent: List a company's compliance licenses
    question: Which compliance licenses does a company hold?
  - id: compliance_licenses_create
    intent: Import seed-to-sale vendor licenses
    question: How do I import licenses from a seed-to-sale vendor?
  - id: compliance_licenses_retrieve
    intent: Get a compliance license
    question: What are the details of one compliance license?
  phrasing_ops: 5
  slug: leaflink-compliance-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Contact API from LeafLink — 2 operation(s) for contact.
  name: LeafLink Contact API
  phrasing_intents:
  - id: contacts_list
    intent: List contacts
    question: How do I find a contact by email?
  - id: contacts_retrieve
    intent: Get a contact
    question: How do I look up one contact by ID?
  phrasing_ops: 2
  slug: leaflink-contact-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The contacts API from LeafLink — 4 operation(s) for contacts.
  name: LeafLink Contacts API
  phrasing_intents:
  - id: contacts_create
    intent: Create a contact for a company
    question: How do I add a new contact to a company's CRM?
  - id: contacts_update
    intent: Replace a contact's details
    question: How do I overwrite a contact's full profile in one call?
  - id: contacts_partial_update
    intent: Update fields of a contact
    question: Can I change just a contact's email without resending the rest of their profile?
  - id: contacts_destroy
    intent: Delete a contact by ID
    question: How do I delete a contact by its ID?
  - id: contacts_list
    intent: List contacts
    question: Which contacts are assigned to a particular company?
  - id: postContacts
    intent: Create a contact (legacy endpoint)
    question: Is there an older create endpoint that returns the contact's ID?
  - id: contacts_read
    intent: Get a contact
    question: What are the details of one contact?
  - id: patchContactsById
    intent: Update a contact (legacy endpoint)
    question: Is there an older update endpoint that returns the contact's modified date?
  phrasing_ops: 9
  slug: leaflink-contacts-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The Credit model represents credits granted by a seller company to a customer for use in future purchases. Read-only.
  name: LeafLink Credits API
  phrasing_intents:
  - id: credits_list
    intent: List credits issued to customers
    question: Which credits have been issued to a customer?
  - id: credits_read
    intent: Get one credit
    question: What are the details of a single credit?
  phrasing_ops: 2
  slug: leaflink-credits-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Customer API from LeafLink — 4 operation(s) for customer.
  name: LeafLink Customer API
  phrasing_intents:
  - id: customer_statuses_list
    intent: List company customer statuses
    question: What customer statuses are available for a company?
  - id: customer_statuses_retrieve
    intent: Get a company customer status
    question: What is the description and color of one customer status?
  - id: customers_list
    intent: List customers
    question: Which customers are delinquent or on a specific payment term?
  - id: customers_retrieve
    intent: Get a customer
    question: How do I look up a customer's details by id?
  phrasing_ops: 4
  slug: leaflink-customer-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Customer Group API from LeafLink — 4 operation(s) for customer group.
  name: LeafLink Customer Group API
  phrasing_intents:
  - id: brand_owner_customer_groups_list
    intent: List customer groups for a brand owner
    question: Which customer groups does a brand owner have set up?
  - id: brand_owner_customer_groups_retrieve
    intent: Get a brand owner customer group
    question: How do I look up one customer group a brand owner owns?
  - id: customer_groups_list
    intent: List customer groups for a company
    question: Which customer groups exist for my company?
  - id: customer_groups_create
    intent: Create a customer group
    question: How do I group a set of customers together?
  - id: customer_groups_retrieve
    intent: Get a customer group
    question: How do I see the customers in one customer group?
  - id: customer_groups_partial_update
    intent: Update a customer group
    question: How do I rename an existing customer group?
  - id: customer_groups_destroy
    intent: Delete a customer group
    question: How do I remove a customer group?
  phrasing_ops: 7
  slug: leaflink-customer-group-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The customer_statuses API from LeafLink — 4 operation(s) for customer_statuses.
  name: LeafLink Customer Statuses API
  phrasing_intents:
  - id: customer_statuses_create
    intent: Create a customer status
    question: How do I add a new status like Pending Review to the customer statuses list?
  - id: customer_statuses_update
    intent: Replace a customer status
    question: Can I overwrite a customer status's state and color in one call?
  - id: customer_statuses_partial_update
    intent: Update a customer status
    question: Can I change just the color of an existing customer status?
  - id: customer_statuses_destroy
    intent: Delete a customer status
    question: How do I delete a customer status I no longer use?
  - id: customer-statuses_list
    intent: List customer statuses
    question: What customer statuses are available for my company?
  - id: customer-statuses_create
    intent: Create a customer status
    question: How do I add a custom status for a customer?
  - id: customer-statuses__read
    intent: Get a customer status
    question: What state and color does a particular customer status have?
  - id: customer-statuses_partial_update
    intent: Update a customer status
    question: How do I change an existing customer status?
  phrasing_ops: 9
  slug: leaflink-customer-statuses-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The `CompanyCustomerTier` represents a set of read only objects depicting a customer's tier in relationship to a company.
  name: LeafLink Customer Tiers API
  phrasing_intents:
  - id: customer-tiers_list
    intent: List customer tiers
    question: What customer tiers can I assign to my company?
  - id: customer-tiers__read
    intent: Get a customer tier
    question: What does a specific customer tier include?
  phrasing_ops: 2
  slug: leaflink-customer-tiers-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The customers API from LeafLink — 7 operation(s) for customers.
  name: LeafLink Customers API
  phrasing_intents:
  - id: customers_create
    intent: Create a company customer
    question: How do I add a new business customer to the marketplace?
  - id: customers_update
    intent: Update a company customer
    question: How do I change an existing customer's phone or email?
  - id: customers_partial_update
    intent: Update fields on a company customer
    question: How do I change just a customer's email or phone number?
  - id: customers_destroy
    intent: Delete a company customer record
    question: How do I delete a company customer record by its ID?
  - id: customers_corporate_address_create
    intent: Add a corporate address to a customer
    question: How do I add a corporate address to a company customer?
  - id: customers_corporate_address_partial_update
    intent: Update a customer's corporate address
    question: How do I change the city on a customer's corporate address?
  - id: customers_corporate_address_destroy
    intent: Remove a customer's corporate address
    question: How do I remove the corporate address from a company customer?
  - id: customers_delivery_address_create
    intent: Add a delivery address to a customer
    question: How do I add a delivery address to a company customer?
  phrasing_ops: 16
  slug: leaflink-customers-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Dashboard API from LeafLink — 1 operation(s) for dashboard.
  name: LeafLink Dashboard API
  phrasing_intents:
  - id: content_sponsored_retrieve
    intent: Get sponsored content for a placement
    question: How do I show the sponsored content for a placement on a company's dashboard?
  phrasing_ops: 1
  slug: leaflink-dashboard-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The deliveries API from LeafLink — 1 operation(s) for deliveries.
  name: LeafLink Deliveries API
  phrasing_intents:
  - id: deliveries_list
    intent: List deliveries
    question: Which deliveries are waiting on pickup?
  - id: deliveries_create
    intent: Create a delivery
    question: How do I create a delivery with a pickup and delivery driver?
  phrasing_ops: 2
  slug: leaflink-deliveries-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The distribution-zones API from LeafLink — 2 operation(s) for distribution-zones.
  name: LeafLink Distribution Zones API
  phrasing_intents:
  - id: distribution_zones_list
    intent: List distribution zones
    question: Which distribution zones does my company have set up?
  - id: distribution_zones_create
    intent: Create a distribution zone
    question: How do I add a new distribution zone for my facilities?
  - id: distribution_zones_retrieve
    intent: Get a distribution zone
    question: What facilities and zip codes are in a specific distribution zone?
  - id: distribution_zones_partial_update
    intent: Update a distribution zone
    question: Can I deactivate a distribution zone without deleting it?
  - id: distribution_zones_destroy
    intent: Delete a distribution zone
    question: How do I remove a distribution zone I no longer ship to?
  phrasing_ops: 5
  slug: leaflink-distribution-zones-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The express_menus API from LeafLink — 2 operation(s) for express_menus.
  name: LeafLink Express Menus API
  phrasing_intents:
  - id: express_menus_create
    intent: Create an Express menu
    question: How do I create an Express menu for my brand?
  - id: express_menus_retrieve
    intent: Get an Express menu
    question: How do I view the products and price schedule of an Express menu?
  - id: express_menus_update
    intent: Replace an Express menu
    question: How do I replace all products and the price schedule of an Express menu?
  - id: express_menus_partial_update
    intent: Change some fields of an Express menu
    question: Can I change just the products in an Express menu without resending everything?
  - id: express_menus_destroy
    intent: Delete an Express menu
    question: How do I delete an Express menu?
  phrasing_ops: 5
  slug: leaflink-express-menus-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The facilities API from LeafLink — 4 operation(s) for facilities.
  name: LeafLink Facilities API
  phrasing_intents:
  - id: facilities_list
    intent: List a company's facilities
    question: Which facilities does my company operate?
  - id: facilities_create
    intent: Create a facility
    question: How do I add a new facility for my company?
  - id: facilities_retrieve
    intent: Get a facility
    question: What are the details of one facility?
  - id: facilities_partial_update
    intent: Update a facility
    question: Can I change a facility's address?
  - id: facilities_destroy
    intent: Archive a facility
    question: How do I archive a facility I no longer use?
  - id: getInventoryFacilities
    intent: List facilities (beta)
    question: Is there a beta endpoint that lists all facilities?
  - id: facilities_read
    intent: Get a facility (beta)
    question: Can I fetch one facility by ID through the beta endpoint?
  phrasing_ops: 7
  slug: leaflink-facilities-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The inventory API from LeafLink — 4 operation(s) for inventory.
  name: LeafLink Inventory API
  phrasing_intents:
  - id: inventory_commands_compare_inventory_create
    intent: Compare V1 and V2 inventory state for drift
    question: How do I check whether V1 and V2 inventory have drifted apart for a seller?
  - id: inventory_commands_initialize_history_create
    intent: Initialize V2 item history for a seller's catalog
    question: How do I start V2 item history for every product a seller carries?
  - id: inventory_commands_initialize_product_streams_create
    intent: Initialize all inventory streams for one product
    question: Can I set up all the inventory streams for a single product?
  - id: inventory_commands_initialize_streams_for_seller_create
    intent: Initialize V2 streams for a seller's whole catalog
    question: How do I queue V2 stream initialization for all of a seller's products?
  phrasing_ops: 4
  slug: leaflink-inventory-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The inventory-command API from LeafLink — 13 operation(s) for inventory-command.
  name: LeafLink Inventory Command API
  phrasing_intents:
  - id: inventory_commands_status_retrieve
    intent: Check an inventory command's status
    question: Has my inventory archive or destroy command finished yet?
  - id: inventory_commands_archive_create
    intent: Archive inventory
    question: How do I remove a batch of inventory from active circulation?
  - id: inventory_commands_destroy_create
    intent: Destroy inventory
    question: How do I permanently remove inventory from a facility?
  - id: inventory_commands_fulfillment_create
    intent: Ship inventory for an order
    question: How do I ship the inventory I sold to a customer?
  - id: inventory_commands_hold_create
    intent: Place inventory on hold
    question: How do I hold inventory so it can't be sold?
  - id: inventory_commands_putaway_create
    intent: Put inventory away
    question: How do I add inventory to a facility's stock?
  - id: inventory_commands_rebuild_projections_create
    intent: Rebuild inventory projections
    question: How do I refresh inventory projections for a batch?
  - id: inventory_commands_reconcile_create
    intent: Set inventory to a quantity
    question: How do I correct inventory by setting a batch to an exact quantity?
  phrasing_ops: 13
  slug: leaflink-inventory-command-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The `InventoryItem` model represents items of a particular inventory batch at a given facility.
  name: LeafLink Inventory Items API
  phrasing_intents:
  - id: inventory-items_list
    intent: List inventory items
    question: Which inventory items are in stock across my facilities?
  - id: inventory-items_create
    intent: Add an inventory item
    question: How do I record a new batch of inventory at a facility?
  - id: inventory-items_read
    intent: Get an inventory item
    question: What quantity and batch does a specific inventory item have?
  - id: inventory-items_partial_update
    intent: Update an inventory item
    question: Can I change the quantity of an existing inventory item?
  phrasing_ops: 4
  slug: leaflink-inventory-items-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The inventory-query API from LeafLink — 10 operation(s) for inventory-query.
  name: LeafLink Inventory Query API
  phrasing_intents:
  - id: inventory_buyers_allocations_list
    intent: List a buyer's inventory allocations
    question: Which inventory allocations are held by a particular buyer?
  - id: inventory_groups_allocations_list
    intent: List a customer group's inventory allocations
    question: What inventory allocations belong to a customer group?
  - id: inventory_measurements_by_batch_retrieve
    intent: List inventory measurements by batch
    question: How much inventory is in each batch?
  - id: inventory_measurements_by_facility_retrieve
    intent: List inventory measurements by facility
    question: How much inventory is held at each facility?
  - id: inventory_measurements_by_facility_and_batch_retrieve
    intent: List inventory measurements by facility and batch
    question: How much inventory is in each batch at each facility?
  - id: inventory_measurements_by_product_retrieve
    intent: List inventory measurements by product
    question: How much of each product is in stock?
  - id: inventory_measurements_by_product_and_batch_retrieve
    intent: List inventory measurements by product and batch
    question: How much of a product is in each batch?
  - id: inventory_measurements_by_product_and_facility_retrieve
    intent: List inventory measurements for products across facilities
    question: How do I see inventory measurements for one product across all facilities?
  phrasing_ops: 10
  slug: leaflink-inventory-query-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The inventory-v2 API from LeafLink — 12 operation(s) for inventory-v2.
  name: LeafLink Inventory V2 API
  phrasing_intents:
  - id: inventory_v2_debug_celery_tasks_retrieve
    intent: Check a Celery task by ID
    question: How do I look up the status of a Celery task by its ID?
  - id: inventory_v2_debug_commands_retrieve
    intent: Check a debug command by ID
    question: How do I check the status of a debug command I ran?
  - id: inventory_v2_debug_compare_retrieve
    intent: Compare inventory against the mirror
    question: How do I compare my inventory against the mirror endpoint?
  - id: inventory_v2_debug_v1_inventory_item_audit_logs_retrieve
    intent: List v1 inventory item audit logs
    question: Where can I see the audit trail of v1 inventory items?
  - id: inventory_v2_debug_v1_inventory_items_retrieve
    intent: List v1 inventory items
    question: What does the v1 inventory item list show?
  - id: inventory_v2_debug_v1_ordered_products_retrieve
    intent: List v1 ordered products
    question: Which products have been ordered according to the v1 ordered products list?
  - id: inventory_v2_debug_v1_product_audit_logs_retrieve
    intent: List v1 product audit logs
    question: Where can I see the audit trail of v1 products?
  - id: inventory_v2_debug_v2_allocations_retrieve
    intent: List v2 allocations
    question: What allocations exist in the v2 inventory system?
  phrasing_ops: 12
  slug: leaflink-inventory-v2-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Invoice Recorded Payment API from LeafLink — 1 operation(s) for invoice recorded payment.
  name: LeafLink Invoice Recorded Payment API
  phrasing_intents:
  - id: invoice_recorded_payments_create
    intent: Record a payment on an invoice
    question: How do I record a payment a customer made on an invoice?
  phrasing_ops: 1
  slug: leaflink-invoice-recorded-payment-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The LicenseType model represents a category of state-issued licenses.
  name: LeafLink License Types API
  phrasing_intents:
  - id: license-types_list
    intent: List license types
    question: What license types are available on LeafLink?
  - id: license-types_read
    intent: Get a license type
    question: What does a particular license type cover?
  phrasing_ops: 2
  slug: leaflink-license-types-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The License model represents a single state-issued license held by a Company.
  name: LeafLink Licenses API
  phrasing_intents:
  - id: licenses_list
    intent: List a user's licenses
    question: Which licenses are tied to my companies?
  - id: licenses_read
    intent: Get a license
    question: How do I look up one license by ID?
  phrasing_ops: 2
  slug: leaflink-licenses-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The LineItem model represents a single entry in an itemized purchase order.
  name: LeafLink Line Items API
  phrasing_intents:
  - id: line-items_list
    intent: List line items across all companies
    question: Which line items have I received across all my companies?
  - id: line-items_create
    intent: Add a line item to an order
    question: How do I add a new product line to an existing order?
  - id: line-items_read
    intent: Retrieve a line item
    question: What product and quantity are on a specific line item?
  - id: line-items_partial_update
    intent: Update a line item
    question: Can I change the quantity or notes on an existing line item?
  - id: line-items_delete
    intent: Delete a line item
    question: How do I remove a line item from an order?
  - id: orders-received-line-items_list
    intent: List line items on an order
    question: What's in a specific order I received?
  phrasing_ops: 6
  slug: leaflink-line-items-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Logistics Transport API from LeafLink — 8 operation(s) for logistics transport.
  name: LeafLink Logistics Transport API
  phrasing_intents:
  - id: deliveries_retrieve
    intent: Get a transport order
    question: What is the status of a specific transport order?
  - id: transportation_companies_list
    intent: List transport companies
    question: Which transport companies are available for shipping?
  - id: transportation_drivers_list
    intent: List drivers for a transport partner
    question: Who are the active drivers for my transport partner?
  - id: transportation_drivers_create
    intent: Create a driver
    question: How do I onboard a new driver with a license number and METRC ID?
  - id: transportation_orders_list
    intent: List transport orders
    question: Which transport orders are waiting for pickup?
  - id: transportation_orders_retrieve
    intent: Get a single transport order by ID
    question: What are the full details of one specific transport order?
  - id: transportation_partners_list
    intent: List transport partners
    question: Which transport partners does my company have?
  - id: transportation_partners_create
    intent: Add a transport partner
    question: How do I add a transport company as a partner?
  phrasing_ops: 11
  slug: leaflink-logistics-transport-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The managed_companies API from LeafLink — 4 operation(s) for managed_companies.
  name: LeafLink Managed Companies API
  phrasing_intents:
  - id: managed_companies_list
    intent: List companies I administer
    question: Which companies am I the admin of?
  - id: managed_companies_retrieve
    intent: Get a managed company
    question: What are the details of one company I administer?
  - id: managed_companies_licenses_list
    intent: List licenses for a managed company
    question: Which licenses does a managed company hold?
  - id: managed_companies_retrieve_2
    intent: Get a managed company by marketplace slug
    question: Can I look up a managed company by its marketplace slug?
  phrasing_ops: 4
  slug: leaflink-managed-companies-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Messages API from LeafLink — 1 operation(s) for messages.
  name: LeafLink Messages API
  phrasing_intents:
  - id: chats_messages_list
    intent: List messages in a chat
    question: What has been said in a grower chat?
  - id: chats_messages_create
    intent: Send a message to a chat
    question: How do I reply in a grower chat?
  phrasing_ops: 2
  slug: leaflink-messages-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The notification API from LeafLink — 1 operation(s) for notification.
  name: LeafLink Notification API
  phrasing_intents:
  - id: notification_preferences_retrieve
    intent: Get a notification preference group
    question: How do I see the notification preferences for one group?
  phrasing_ops: 1
  slug: leaflink-notification-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Notification Preferences API from LeafLink — 2 operation(s) for notification preferences.
  name: LeafLink Notification Preferences API
  phrasing_intents:
  - id: notification_preferences_list
    intent: List notification preference groups
    question: What notification preference groups exist for my account?
  - id: getNotificationPreferencesUserByUserId
    intent: Get a user's notification preferences
    question: What notification preferences are set for a particular user?
  - id: patchNotificationPreferencesUserByUserId
    intent: Update a user's notification preferences
    question: How do I change a user's notification preferences?
  phrasing_ops: 3
  slug: leaflink-notification-preferences-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The order-comments API from LeafLink — 1 operation(s) for order-comments.
  name: LeafLink Order Comments API
  phrasing_intents:
  - id: orders-received-comments_list
    intent: List comments on an order
    question: What comments have been left on an order?
  phrasing_ops: 1
  slug: leaflink-order-comments-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The order-event-logs API from LeafLink — 2 operation(s) for order-event-logs.
  name: LeafLink Order Event Logs API
  phrasing_intents:
  - id: order-event-logs_list
    intent: List order event logs
    question: Who created each event logged on an order?
  - id: order-event-logs_read
    intent: Get an order event log
    question: What details are recorded in one order event log?
  phrasing_ops: 2
  slug: leaflink-order-event-logs-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The order-payments API from LeafLink — 3 operation(s) for order-payments.
  name: LeafLink Order Payments API
  phrasing_intents:
  - id: order-payments_list
    intent: List payments across all companies
    question: Which payments have been recorded across all of my companies?
  - id: order-payments_create
    intent: Record a payment on an order
    question: How do I record a payment a customer made on an order?
  - id: order-payments_read
    intent: Retrieve a payment
    question: What are the details of a specific payment?
  - id: orders-received-payments_list
    intent: List payments on an order
    question: Which payments have been made on a particular order?
  phrasing_ops: 4
  slug: leaflink-order-payments-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The order-sales-reps API from LeafLink — 2 operation(s) for order-sales-reps.
  name: LeafLink Order Sales Reps API
  phrasing_intents:
  - id: order-sales-reps_list
    intent: List order sales reps
    question: Which sales reps are assigned to orders in my company?
  - id: order-sales-reps_create
    intent: Assign a rep to an order
    question: How do I assign a sales rep to an order?
  - id: order-sales-reps_read
    intent: Get an order sales rep
    question: Who is assigned as the sales rep on a specific order?
  - id: order-sales-reps_delete
    intent: Remove an order sales rep assignment
    question: How do I unassign a rep from an order?
  phrasing_ops: 4
  slug: leaflink-order-sales-reps-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: Access the order object
  name: LeafLink Orders Received API
  phrasing_intents:
  - id: orders-received_list
    intent: List received orders
    question: Which orders have I received from a particular seller?
  - id: orders-received_create
    intent: Create a received order
    question: How do I import an order a customer sent into LeafLink?
  - id: orders-received_read
    intent: Retrieve a received order
    question: What are the details of one received order?
  - id: orders-received_partial_update
    intent: Update a received order
    question: How do I mark a received order as paid?
  - id: orders-received_delete
    intent: Delete a draft received order
    question: Can I delete a received order that hasn't been submitted yet?
  - id: orders-received_transition_create
    intent: Perform an order transition action
    question: How do I submit an order received at a distributor?
  - id: orders-received-delivery-information_read
    intent: Get delivery information for an order
    question: What delivery details are recorded for an order?
  phrasing_ops: 7
  slug: leaflink-orders-received-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The package API from LeafLink — 1 operation(s) for package.
  name: LeafLink Package API
  phrasing_intents:
  - id: packages_list
    intent: List traceability packages
    question: Which packages have been assigned to products for a batch?
  - id: packages_create
    intent: Assign traceability packages to products
    question: How do I assign packages to products for traceability?
  phrasing_ops: 2
  slug: leaflink-package-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Payment Contract API from LeafLink — 2 operation(s) for payment contract.
  name: LeafLink Payment Contract API
  phrasing_intents:
  - id: payment_contracts_list
    intent: List payment contracts
    question: Which payment contracts exist between a buyer and seller?
  - id: payment_contracts_create
    intent: Create a payment contract
    question: How do I set up a payment contract between a buyer and seller?
  - id: payment_contracts_retrieve
    intent: Get a payment contract
    question: What are the terms of a specific payment contract?
  - id: payment_contracts_update
    intent: Replace a payment contract
    question: How do I overwrite a payment contract's terms completely?
  - id: payment_contracts_partial_update
    intent: Update a payment contract
    question: Can I change just the payment program on an existing contract?
  - id: payment_contracts_destroy
    intent: Delete a payment contract
    question: Can I delete a payment contract a client signed?
  phrasing_ops: 6
  slug: leaflink-payment-contract-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The payments API from LeafLink — 2 operation(s) for payments.
  name: LeafLink Payments API
  phrasing_intents:
  - id: payments_list
    intent: List order payments
    question: Which payments have been recorded on my orders?
  - id: payments_create
    intent: Record a payment on an order
    question: How do I record a payment made on an order?
  - id: payments_retrieve
    intent: Get an order payment
    question: What amount and date were recorded for a specific order payment?
  phrasing_ops: 3
  slug: leaflink-payments-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The poms API from LeafLink — 1 operation(s) for poms.
  name: LeafLink Poms API
  phrasing_intents:
  - id: poms_orders_approval_create
    intent: Approve or reject a POMS order
    question: How do I approve a POMS order with a purchase order number?
  phrasing_ops: 1
  slug: leaflink-poms-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Pricing API from LeafLink — 2 operation(s) for pricing.
  name: LeafLink Pricing API
  phrasing_intents:
  - id: pricing_custom_menus_list
    intent: List custom price menus
    question: Which custom price menus have I created?
  - id: pricing_custom_menus_retrieve
    intent: Get a custom price menu
    question: What prices are in a custom menu?
  phrasing_ops: 2
  slug: leaflink-pricing-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product API from LeafLink — 7 operation(s) for product.
  name: LeafLink Product API
  phrasing_intents:
  - id: dashboard_product_spotlight_list
    intent: List products featured on the dashboard
    question: What new brands and products with deals are featured on my dashboard?
  - id: express_menus_list
    intent: List Express product menus
    question: Which Express product menus exist for a brand?
  - id: products_list
    intent: List products
    question: Which products does a company have in LeafLink?
  - id: products_retrieve
    intent: Get a product
    question: What are the details of one product?
  - id: products_audit_log_retrieve
    intent: View a product's audit log
    question: Who edited a product and when?
  - id: products_bulk_update
    intent: Update many products at once
    question: Can I update several products in one request?
  - id: products_recommended_list
    intent: List product recommendations
    question: Which products are recommended for a placement?
  phrasing_ops: 7
  slug: leaflink-product-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The product-assigned-to-buyer API from LeafLink — 1 operation(s) for product-assigned-to-buyer.
  name: LeafLink Product Assigned To Buyer API
  phrasing_intents:
  - id: product_assigned_to_buyer_list
    intent: List a seller's product assignments
    question: Which buyers are assigned to my products?
  - id: product_assigned_to_buyer_update
    intent: Assign or unassign buyers to products
    question: How do I assign a buyer to several products at once?
  phrasing_ops: 2
  slug: leaflink-product-assigned-to-buyer-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The product-assignment-products API from LeafLink — 1 operation(s) for product-assignment-products.
  name: LeafLink Product Assignment Products API
  phrasing_intents:
  - id: product_assignments_list
    intent: List products with buyer assignments
    question: Which products have been assigned to buyers or groups?
  phrasing_ops: 1
  slug: leaflink-product-assignment-products-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: Manage assignments.
  name: LeafLink Product Batches API
  phrasing_intents:
  - id: product-batches_list
    intent: List product batch assignments
    question: Which products are assigned to which batches?
  - id: product-batches_create
    intent: Assign a product to a batch
    question: How do I assign a product to a batch?
  - id: product-batches__read
    intent: Get a product batch assignment
    question: What product and batch does an assignment link?
  - id: product-batches__delete
    intent: Remove a product batch assignment
    question: How do I unlink a product from a batch?
  phrasing_ops: 4
  slug: leaflink-product-batches-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The product-categories API from LeafLink — 2 operation(s) for product-categories.
  name: LeafLink Product Categories API
  phrasing_intents:
  - id: product-categories_list
    intent: List product categories
    question: What product categories are available in LeafLink?
  - id: product-categories_read
    intent: Retrieve a product category
    question: How do I look up one product category by id?
  phrasing_ops: 2
  slug: leaflink-product-categories-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Category API from LeafLink — 2 operation(s) for product category.
  name: LeafLink Product Category API
  phrasing_intents:
  - id: product_categories_list
    intent: List product categories
    question: What product categories are available for cannabis products?
  - id: product_categories_retrieve
    intent: Get a product category
    question: How do I look up one product category by ID?
  phrasing_ops: 2
  slug: leaflink-product-category-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Dosage Unit API from LeafLink — 2 operation(s) for product dosage unit.
  name: LeafLink Product Dosage Unit API
  phrasing_intents:
  - id: product_dosage_units_list
    intent: List product dosage units
    question: What dosage units are available for products?
  - id: product_dosage_units_retrieve
    intent: Get a product dosage unit
    question: How do I look up one product dosage unit by ID?
  phrasing_ops: 2
  slug: leaflink-product-dosage-unit-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Grow Operation Type API from LeafLink — 1 operation(s) for product grow operation type.
  name: LeafLink Product Grow Operation Type API
  phrasing_intents:
  - id: product_grow_operation_types_list
    intent: List grow operation types
    question: What kinds of grow operations can I track?
  phrasing_ops: 1
  slug: leaflink-product-grow-operation-type-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Image API from LeafLink — 4 operation(s) for product image.
  name: LeafLink Product Image API
  phrasing_intents:
  - id: product_images_list
    intent: List product images
    question: Which images are attached to a product?
  - id: product_images_create
    intent: Upload a product image
    question: How do I upload a photo for a product listing?
  - id: product_images_retrieve
    intent: Get a product image
    question: What are the details of one product image?
  - id: product_images_destroy
    intent: Delete a product image
    question: How do I remove a photo from a product listing?
  - id: product_images_clone_create
    intent: Clone a product image
    question: Can I duplicate an existing product image?
  - id: product_images_bulk_create_create
    intent: Upload many product images at once
    question: Can I upload several product images in one request?
  phrasing_ops: 6
  slug: leaflink-product-image-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: Product images for display in the marketplace. Each product may have up to 5 images.
  name: LeafLink Product Images API
  phrasing_intents:
  - id: product-images_list
    intent: List a product's images
    question: What images are uploaded for a product?
  - id: product-images_create
    intent: Upload an image to a product
    question: How do I upload a photo to a product listing?
  - id: product-images_read
    intent: Get a product image
    question: What URL is stored for a product image?
  - id: product-images_delete
    intent: Delete a product image
    question: How do I remove an image from a product?
  phrasing_ops: 4
  slug: leaflink-product-images-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Line API from LeafLink — 2 operation(s) for product line.
  name: LeafLink Product Line API
  phrasing_intents:
  - id: product_lines_list
    intent: List product lines
    question: Which product lines does a brand have?
  - id: product_lines_create
    intent: Create a product line
    question: How do I add a new product line for a brand?
  - id: product_lines_retrieve
    intent: Get a product line
    question: What products are in a particular product line?
  - id: product_lines_partial_update
    intent: Update a product line
    question: Can I change the name of an existing product line?
  - id: product_lines_destroy
    intent: Delete a product line
    question: How do I remove a product line?
  phrasing_ops: 5
  slug: leaflink-product-line-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The product-lines API from LeafLink — 2 operation(s) for product-lines.
  name: LeafLink Product Lines API
  phrasing_intents:
  - id: product-lines_list
    intent: List product lines
    question: Which product lines does a brand have?
  - id: product-lines_create
    intent: Create a product line
    question: How do I add a new product line?
  - id: product-lines_read
    intent: Get a product line
    question: What brand and menu position does a product line have?
  - id: product-lines_partial_update
    intent: Update a product line
    question: How do I rename a product line?
  phrasing_ops: 4
  slug: leaflink-product-lines-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Listing State API from LeafLink — 1 operation(s) for product listing state.
  name: LeafLink Product Listing State API
  phrasing_intents:
  - id: product_listing_states_list
    intent: List product listing states
    question: What states can a product listing be in?
  phrasing_ops: 1
  slug: leaflink-product-listing-state-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product MVP API from LeafLink — 4 operation(s) for product mvp.
  name: LeafLink Product MVP API
  phrasing_intents:
  - id: products_mvp_list
    intent: List products
    question: Which cannabis products are listed on LeafLink?
  - id: products_mvp_create
    intent: Create a product
    question: How do I add a new cannabis product to the marketplace?
  - id: products_mvp_retrieve
    intent: Get a product
    question: What are the details of a specific product?
  - id: products_mvp_partial_update
    intent: Update a product
    question: How do I change the price or description of an existing product?
  - id: products_mvp_clone_retrieve
    intent: Preview a product clone
    question: What would a clone of a product look like before I create it?
  - id: products_mvp_clone_create
    intent: Clone a product
    question: How do I duplicate an existing product as a new one?
  - id: products_mvp_add_from_template_retrieve
    intent: Add a product from a template ID
    question: Is there a simple call that adds a product when I only have a template ID?
  - id: products_mvp_add_from_template_create
    intent: Add a product from a template
    question: How do I add a product using a product template?
  phrasing_ops: 8
  slug: leaflink-product-mvp-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Promotion API from LeafLink — 2 operation(s) for product promotion.
  name: LeafLink Product Promotion API
  phrasing_intents:
  - id: product_promotions_list
    intent: List product promotions
    question: Which promotions are active on my product listings?
  - id: product_promotions_create
    intent: Create a product promotion
    question: How do I launch a new product promotion?
  - id: product_promotions_retrieve
    intent: Get a product promotion
    question: What are the details of one product promotion?
  - id: product_promotions_partial_update
    intent: Update a product promotion
    question: Can I change the end date of an existing product promotion?
  phrasing_ops: 4
  slug: leaflink-product-promotion-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The product_promotions API from LeafLink — 1 operation(s) for product_promotions.
  name: LeafLink Product Promotions API
  phrasing_intents:
  - id: product_promotions_update
    intent: Create or edit a product promotion
    question: How do I set up a new product promotion for my brand?
  - id: product_promotions_destroy
    intent: Delete a product promotion
    question: How do I delete a product promotion?
  phrasing_ops: 2
  slug: leaflink-product-promotions-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Specification API from LeafLink — 2 operation(s) for product specification.
  name: LeafLink Product Specification API
  phrasing_intents:
  - id: product_specifications_list
    intent: List product specifications
    question: What product specifications are available?
  - id: product_specifications_retrieve
    intent: Get a product specification
    question: How do I look up one product specification by ID?
  phrasing_ops: 2
  slug: leaflink-product-specification-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The product-subcategories API from LeafLink — 2 operation(s) for product-subcategories.
  name: LeafLink Product Subcategories API
  phrasing_intents:
  - id: product-subcategories_list
    intent: List product subcategories
    question: What subcategories are available for cannabis products?
  - id: product-subcategories_read
    intent: Get a product subcategory
    question: How do I look up one product subcategory by id?
  phrasing_ops: 2
  slug: leaflink-product-subcategories-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Subcategory API from LeafLink — 2 operation(s) for product subcategory.
  name: LeafLink Product Subcategory API
  phrasing_intents:
  - id: product_subcategories_list
    intent: List product subcategories
    question: What product subcategories exist under a given category?
  - id: product_subcategories_retrieve
    intent: Get a product subcategory
    question: How do I look up one product subcategory by ID?
  phrasing_ops: 2
  slug: leaflink-product-subcategory-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Template API from LeafLink — 2 operation(s) for product template.
  name: LeafLink Product Template API
  phrasing_intents:
  - id: product_templates_list
    intent: List product templates
    question: Which product templates exist for my company?
  - id: product_templates_create
    intent: Create a product template
    question: How do I add a new product template for my company?
  - id: product_templates_retrieve
    intent: Get a product template
    question: What are the details of one product template?
  - id: product_templates_partial_update
    intent: Update a product template
    question: How do I change the wholesale price on an existing product template?
  - id: product_templates_destroy
    intent: Delete a product template
    question: How do I delete a product template?
  phrasing_ops: 5
  slug: leaflink-product-template-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The products API from LeafLink — 4 operation(s) for products.
  name: LeafLink Products API
  phrasing_intents:
  - id: products_create
    intent: Create a marketplace product
    question: How do I list a new product in the LeafLink marketplace?
  - id: products_update
    intent: Update a marketplace product
    question: Can I change the price or listing state of a product I already listed?
  - id: products_partial_update
    intent: Update selected product fields
    question: How do I change just a product's price or listing state without resending everything?
  - id: products_destroy
    intent: Archive a product
    question: How do I archive a product so it stops showing in the marketplace?
  - id: products_list
    intent: List products
    question: Which products are available to a specific buyer?
  - id: postProducts
    intent: Create a product via the legacy create endpoint
    question: How do I create a product using the older create endpoint that takes a drop date?
  - id: products_read
    intent: Get a product
    question: How do I look up one product by its ID?
  - id: patchProductsById
    intent: Update a product via the legacy endpoint
    question: How do I update a product's price using the older patch endpoint?
  phrasing_ops: 9
  slug: leaflink-products-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The Report model represents a report download initiated by a User
  name: LeafLink Reports API
  phrasing_intents:
  - id: reports_list
    intent: List generated reports
    question: Which reports have been generated for my company?
  - id: reports_create
    intent: Request an orders export report
    question: How do I export a batch of orders as a report?
  - id: reports__read
    intent: Get a generated report
    question: How do I download a report I already requested?
  phrasing_ops: 3
  slug: leaflink-reports-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: Product information for a retailer company.
  name: LeafLink Retailer Inventory API
  phrasing_intents:
  - id: retailer-inventory_list
    intent: List products in my inventory
    question: What products do I have in stock?
  - id: retailer-inventory_create
    intent: Add a product to inventory
    question: How do I add a new product to my inventory?
  - id: retailer-inventory_read
    intent: Get an inventory product
    question: What quantity and brand does a particular product have?
  - id: retailer-inventory_partial_update
    intent: Update an inventory product
    question: How do I change the quantity of a product in stock?
  - id: retailer-inventory_delete
    intent: Delete an inventory product
    question: How do I remove a product from my inventory?
  phrasing_ops: 5
  slug: leaflink-retailer-inventory-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The sales_invoices API from LeafLink — 2 operation(s) for sales_invoices.
  name: LeafLink Sales Invoices API
  phrasing_intents:
  - id: sales_invoices_list
    intent: List sales invoices
    question: Which sales invoices have I issued?
  - id: sales_invoices_retrieve
    intent: Get a sales invoice
    question: How do I view one sales invoice?
  phrasing_ops: 2
  slug: leaflink-sales-invoices-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The settings API from LeafLink — 2 operation(s) for settings.
  name: LeafLink Settings API
  phrasing_intents:
  - id: settings_companies_buyer_notifications_list
    intent: List buyer notification settings
    question: Which buyer notifications are turned on for my company?
  - id: settings_companies_buyer_notifications_create
    intent: Update buyer notification settings
    question: How do I turn on email notifications when an order ships?
  - id: settings_companies_buyer_notifications_retrieve
    intent: Get one company's buyer notification settings
    question: What buyer notification settings does a specific company have?
  phrasing_ops: 3
  slug: leaflink-settings-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The SplitIO API from LeafLink — 1 operation(s) for splitio.
  name: LeafLink Split IO API
  phrasing_intents:
  - id: splits_retrieve
    intent: Get split treatments for a company
    question: What treatment is a user getting for a given split?
  phrasing_ops: 1
  slug: leaflink-splitio-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The States API from LeafLink — 2 operation(s) for states.
  name: LeafLink States API
  phrasing_intents:
  - id: states_list
    intent: List states
    question: Which states are available in LeafLink?
  - id: states_retrieve
    intent: Get a state
    question: What details are available for one state?
  phrasing_ops: 2
  slug: leaflink-states-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Strain API from LeafLink — 3 operation(s) for strain.
  name: LeafLink Strain API
  phrasing_intents:
  - id: strain_classifications_list
    intent: List strain classifications
    question: What are the strain classifications available?
  - id: strains_list
    intent: List strains
    question: Which strains are available?
  - id: strains_retrieve
    intent: Get a strain
    question: How do I look up one strain by ID?
  phrasing_ops: 3
  slug: leaflink-strain-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The strains API from LeafLink — 2 operation(s) for strains.
  name: LeafLink Strains API
  phrasing_intents:
  - id: strains_list
    intent: List cannabis strains
    question: Which cannabis strains are available?
  - id: strains_create
    intent: Create a cannabis strain
    question: How do I add a new strain to the marketplace?
  - id: strains_read
    intent: Get a cannabis strain
    question: What are the details of one strain?
  phrasing_ops: 3
  slug: leaflink-strains-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The taxes API from LeafLink — 2 operation(s) for taxes.
  name: LeafLink Taxes API
  phrasing_intents:
  - id: taxes_tax_schedules_list
    intent: List tax schedules
    question: Which tax schedules are set up for my company?
  - id: taxes_tax_schedules_create
    intent: Create a tax schedule
    question: How do I add a new tax schedule for a product category?
  - id: taxes_tax_schedules_retrieve
    intent: Get a tax schedule
    question: What rate does a specific tax schedule charge?
  - id: taxes_tax_schedules_partial_update
    intent: Replace a tax schedule with a new one
    question: Can I change the rate on a tax schedule without creating a new one?
  - id: taxes_tax_schedules_destroy
    intent: Archive a tax schedule
    question: How do I retire an old tax schedule?
  phrasing_ops: 5
  slug: leaflink-taxes-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The traceability API from LeafLink — 22 operation(s) for traceability.
  name: LeafLink Traceability API
  phrasing_intents:
  - id: traceability_actions_refresh_products_packages_partial_update
    intent: Reconcile traceability inventory for products
    question: How do I reconcile traceability inventory for specific products?
  - id: traceability_actions_refresh_resources_retrieve
    intent: Refresh traceability resources for a date range
    question: How do I refresh traceability resources for a date range?
  - id: traceability_companies_create
    intent: Create a company in the traceability service
    question: How do I create a company in the traceability service?
  - id: traceability_companies_retrieve
    intent: Get a traceability company
    question: How do I look up a company's traceability settings?
  - id: traceability_companies_partial_update
    intent: Update a traceability company
    question: How do I disable license verification for a traceability company?
  - id: traceability_company_customers_list
    intent: List a company's traceability customers
    question: Who are my traceability customers?
  - id: traceability_company_customers_retrieve
    intent: Get a traceability customer
    question: How do I look up one traceability customer?
  - id: traceability_company_licenses_create
    intent: Get a company's traceability license
    question: How do I get the API key for a traceability license?
  phrasing_ops: 28
  slug: leaflink-traceability-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The transportation API from LeafLink — 5 operation(s) for transportation.
  name: LeafLink Transportation API
  phrasing_intents:
  - id: transportation_companies_retrieve
    intent: Get a transportation company
    question: What details are stored for a transport partner company?
  - id: transportation_drivers_retrieve
    intent: Get a transport partner driver
    question: What are the details of a driver who picks up and delivers orders?
  - id: transportation_drivers_partial_update
    intent: Update a transport partner driver
    question: How do I change a driver's license number or phone?
  - id: transportation_orders_create
    intent: Create a transportation order
    question: How do I book a pickup and delivery for a customer?
  - id: transportation_partners_retrieve
    intent: Get a transport partner
    question: Can I look up a transportation partner by its ID?
  - id: transportation_vehicles_retrieve
    intent: Get a transport partner's vehicle
    question: Which vehicles belong to a particular transport partner?
  - id: transportation_vehicles_partial_update
    intent: Update a transport partner vehicle
    question: How do I change a vehicle's license plate or capacity?
  - id: transportation_vehicles_destroy
    intent: Remove a transport partner vehicle
    question: How do I retire a vehicle from a transport partner?
  phrasing_ops: 8
  slug: leaflink-transportation-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Unit Denomination API from LeafLink — 2 operation(s) for unit denomination.
  name: LeafLink Unit Denomination API
  phrasing_intents:
  - id: unit_denominations_list
    intent: List unit denominations
    question: What unit denominations are available for packaging and pricing?
  - id: unit_denominations_retrieve
    intent: Get a unit denomination
    question: How do I look up one unit denomination by ID?
  phrasing_ops: 2
  slug: leaflink-unit-denomination-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Unit of Measure API from LeafLink — 2 operation(s) for unit of measure.
  name: LeafLink Unit of Measure API
  phrasing_intents:
  - id: units_of_measure_list
    intent: List units of measure
    question: What units of measure are available for weights and volumes?
  - id: units_of_measure_retrieve
    intent: Get a unit of measure
    question: How do I look up one unit of measure by ID?
  phrasing_ops: 2
  slug: leaflink-unit-of-measure-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The vendors API from LeafLink — 3 operation(s) for vendors.
  name: LeafLink Vendors API
  phrasing_intents:
  - id: vendor_retrieve
    intent: Get a vendor company profile
    question: What licenses does a specific vendor hold?
  - id: vendors_recommended_list
    intent: List recommended vendors
    question: Which vendors are recommended for my account?
  - id: vendors_recommended_retrieve
    intent: Get a recommended vendor
    question: What does one recommended vendor offer?
  phrasing_ops: 3
  slug: leaflink-vendors-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The Promocode model represents a promotional discount code for a specific Brand.
  name: LeafLink Promo Codes API
  phrasing_intents:
  - id: promocodes_list
    intent: List promotional codes
    question: Which promotional codes exist for my brands?
  - id: promocodes_create
    intent: Create a promotional code
    question: How do I create a new promo code for a brand?
  - id: promocodes__read
    intent: View a promotional code
    question: What are the details of one promo code?
  - id: promocodes__partial_update
    intent: Change a promotional code's dates
    question: Can I extend the end date of an existing promo code?
  - id: promocodes__delete
    intent: Delete a promotional code
    question: How do I remove a promotional code entirely?
  phrasing_ops: 5
  slug: leaflink-promo-codes-api
artifact_total: 103
asyncapis:
- description: ''
  name: Leaflink Webhooks
  slug: leaflink-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.leaflink.com/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.leaflink.com/press/feed/
- group: commercial
  href: https://artifacts.apis.io/leaflink/plans/leaflink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leaflink-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/leaflink/capabilities/leaflink-capability-edges.yml
  title: LeafLink Business Capability Map
  type: CapabilityMap
  url: capabilities/leaflink-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/leaflink/overlays/leaflink-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leaflink-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/leaflink/overlays/leaflink-marketplace-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leaflink-marketplace-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.leaflink.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.leaflink.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.leaflink.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.leaflink.com/api/ref/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.leaflink.com/api/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://developer.leaflink.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.leaflink.com/
- group: company
  title: ''
  type: Blog
  url: https://www.leaflink.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.leaflink.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeafLink
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leaflink.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.leaflink.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leaflink.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leaflink.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://www.leaflink.com/integrations/
- group: company
  title: ''
  type: About
  url: https://www.leaflink.com/about-us/
- group: auth
  href: https://artifacts.apis.io/leaflink/authentication/leaflink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leaflink-authentication.yml
- group: design
  href: https://artifacts.apis.io/leaflink/conventions/leaflink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leaflink-conventions.yml
- group: design
  href: https://artifacts.apis.io/leaflink/errors/leaflink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leaflink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leaflink/lifecycle/leaflink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leaflink-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/leaflink/changelog/leaflink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leaflink-changelog.yml
- group: start
  href: https://artifacts.apis.io/leaflink/sandbox/leaflink-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/leaflink-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/leaflink/rate-limits/leaflink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leaflink-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/leaflink/conformance/leaflink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leaflink-conformance.yml
- group: design
  href: https://artifacts.apis.io/leaflink/data-model/leaflink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leaflink-data-model.yml
- group: build
  href: https://artifacts.apis.io/leaflink/packages/leaflink-packages.yml
  title: ''
  type: Packages
  url: packages/leaflink-packages.yml
- group: design
  href: https://artifacts.apis.io/leaflink/components/leaflink-components.yml
  title: ''
  type: Components
  url: components/leaflink-components.yml
- group: design
  href: https://artifacts.apis.io/leaflink/asyncapi/leaflink-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leaflink-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/leaflink/mcp/leaflink-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/leaflink-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leaflink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/leaflink/agentic-access/leaflink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leaflink-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/leaflink/llms/leaflink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leaflink-llms.txt
- group: auth
  href: https://artifacts.apis.io/leaflink/security/leaflink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaflink-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.leaflink.com/
- group: commercial
  href: https://artifacts.apis.io/leaflink/terms/leaflink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leaflink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leaflink/privacy/leaflink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leaflink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leaflink/eligibility/leaflink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leaflink-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leaflink/ai-preferences/leaflink-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leaflink-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leaflink/data-license/leaflink-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leaflink-data-license.yml
created: '2026-08-01'
description: LeafLink is the wholesale cannabis marketplace and B2B commerce platform connecting licensed cannabis brands, distributors and retailers across roughly 30 US markets. The platform bundles a wholesale marketplace, order management, payments and net terms (LeafLink Financial), logistics and transportation, inventory management, seed-to-sale traceability integration, compliance and licensing, advertising and market insights into one system of record for regulated cannabis wholesale. LeafLink publishes a public REST API at api.leaflink.com — the current dated version 2022-10-31, authenticated with JWT bearer tokens, spanning 182 paths and 269 operations across products, orders, customers, inventory, payments, logistics, traceability, compliance, taxes and messaging — alongside a legacy Marketplace V2 API at app.leaflink.com/api/v2 with 66 paths and 111 operations. Both are documented with OpenAPI on the LeafLink Developer Hub, and the platform supports HMAC-signed webhooks for order
  and product events.
finops:
- has_sources: true
  method: derived
  name: LeafLink Finops
  primary_unit: ''
  service_category: ''
  slug: leaflink-finops
  template: true
image: https://www.leaflink.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: LeafLink
nav: Providers
network: true
overview: 'LeafLink publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 88 APIs, including Active Entry API, Activity Entries API, Batch API, and 85 more. Tagged areas include Cannabis, Wholesale, B2B Marketplace, Supply Chain, and Payments.


  The LeafLink catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LeafLink''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 38 more developer resources.'
plans:
- name: LeafLink Plans Pricing
  plan_count: 2
  slug: leaflink-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: LeafLink Rate Limits
  slug: leaflink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: LeafLink API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 12
  slug: leaflink-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 59.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.91
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 88
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/leaflink/leaflink-2026-08-07T171512.png
security:
- kind: authentication
  name: LeafLink Authentication
  slug: leaflink-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: LeafLink Domain Security
  slug: leaflink-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: LeafLink Trust Center
  slug: leaflink-trust-center
  summary_line: trust center published
skill_count: 6
skills:
- name: Dispatch a delivery and manage transportation
  slug: leaflink-dispatch-delivery
  url: https://artifacts.apis.io/leaflink/skills/leaflink-dispatch-delivery.md
- name: Onboard and verify a wholesale customer
  slug: leaflink-onboard-customer
  url: https://artifacts.apis.io/leaflink/skills/leaflink-onboard-customer.md
- name: Reconcile payments and invoices
  slug: leaflink-payments-and-invoices
  url: https://artifacts.apis.io/leaflink/skills/leaflink-payments-and-invoices.md
- name: Process orders received
  slug: leaflink-process-received-orders
  url: https://artifacts.apis.io/leaflink/skills/leaflink-process-received-orders.md
- name: Reconcile inventory across facilities
  slug: leaflink-reconcile-inventory
  url: https://artifacts.apis.io/leaflink/skills/leaflink-reconcile-inventory.md
- name: Sync a brand product catalog
  slug: leaflink-sync-product-catalog
  url: https://artifacts.apis.io/leaflink/skills/leaflink-sync-product-catalog.md
slug: leaflink
tags:
- Cannabis
- Wholesale
- B2B Marketplace
- Supply Chain
- Payments
- Logistics
- Inventory
- Compliance
- Traceability
- E-Commerce
- Distribution
- Retail
website: https://www.leaflink.com/
---
