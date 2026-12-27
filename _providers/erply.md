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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 232
  human_in_the_loop: 0
  name: Erply Agentic Access
  operation_count: 351
  slug: erply-agentic-access
  summary_line: 351 operations · 232 acting
api_count: 4
apis:
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Assortment API from Erply — 3 operation(s) for assortment.
  name: Erply Assortment API
  phrasing_intents:
  - id: getV1Assortment
    intent: List assortments
    question: Which assortments exist in my PIM?
  - id: postV1Assortment
    intent: Create an assortment
    question: How do I create a new assortment?
  - id: deleteV1AssortmentByIds
    intent: Delete assortments and their product links
    question: How do I delete assortments and the products linked to them?
  - id: putV1AssortmentById
    intent: Update an assortment
    question: How do I rename an existing assortment?
  phrasing_ops: 4
  slug: erply-assortment-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Assortment To Product Linking API from Erply — 9 operation(s) for assortment to product linking.
  name: Erply Assortment To Product Linking API
  phrasing_intents:
  - id: deleteV1AssortmentProductsLinksByProductIDs
    intent: Remove products from all assortments
    question: How do I take a product out of every assortment at once?
  - id: deleteV1AssortmentProductsByIds
    intent: Delete assortment product links by link ID
    question: Can I delete specific assortment product links by their link IDs?
  - id: deleteV1AssortmentProductsByIdsBulk
    intent: Bulk delete assortment product links
    question: Can I delete many assortment product links in one bulk request?
  - id: patchV1AssortmentProductsById
    intent: Update an assortment product link
    question: Can I change the status of a product in an assortment?
  - id: getV1AssortmentByIdProducts
    intent: List active products in an assortment
    question: Which products are currently active in an assortment?
  - id: postV1AssortmentByIdProducts
    intent: Add a product to an assortment
    question: How do I add a single product to an assortment?
  - id: postV1AssortmentByIdProductsBulk
    intent: Add many products to an assortment
    question: Can I add several products to an assortment in one request?
  - id: getV1AssortmentByIdProductsData
    intent: Get full assortment product data
    question: Can I get every product in an assortment with its link status?
  phrasing_ops: 10
  slug: erply-assortment-to-product-linking-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: 'Attributes are attached to entities. The possible entities are: product, recipe, warehouse location, assortment, brand, matrix dimension, matrix dimension value, category, country, family, group, pack'
  name: Erply Attributes API
  phrasing_intents:
  - id: getV1Attribute
    intent: Read attributes on a record
    question: How do I read the attributes stored on a product or customer?
  - id: putV1Attribute
    intent: Attach or update an attribute on a record
    question: How do I add a custom attribute to a product?
  - id: deleteV1AttributeByIds
    intent: Delete attributes by ID
    question: How do I remove attributes from a record?
  phrasing_ops: 3
  slug: erply-attributes-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The auth API from Erply — 1 operation(s) for auth.
  name: Erply Auth API
  phrasing_intents:
  - id: postApiV1Auth
    intent: Get an Erply session token
    question: How do I get a session token to call authenticated Erply endpoints?
  phrasing_ops: 1
  slug: erply-auth-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Brand API from Erply — 5 operation(s) for brand.
  name: Erply Brand API
  phrasing_intents:
  - id: getV1Brand
    intent: List product brands
    question: Which brands are set up in my product information management system?
  - id: postV1Brand
    intent: Create a product brand
    question: How do I add a new brand to my product database?
  - id: postV1BrandBulk
    intent: Create many brands at once
    question: Can I import a batch of new brands in one request?
  - id: postV1BrandBulkGet
    intent: Fetch several brands by ID
    question: Can I look up a list of brands by their IDs in one call?
  - id: deleteV1BrandByIds
    intent: Delete brands
    question: How do I remove brands I no longer sell?
  - id: putV1BrandById
    intent: Update a brand
    question: Can I rename an existing brand?
  phrasing_ops: 6
  slug: erply-brand-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The clsf API from Erply — 7 operation(s) for clsf.
  name: Erply Clsf API
  phrasing_intents:
  - id: getApiV1ClsfPriority
    intent: Look up classification priorities
    question: What priority codes exist for a given entity?
  - id: postApiV1ClsfPriority
    intent: Add a classification priority
    question: How do I add a new priority to classification?
  - id: deleteApiV1ClsfPriorityByPriorityId
    intent: Delete a classification priority
    question: How do I remove a classification priority?
  - id: patchApiV1ClsfPriorityByPriorityId
    intent: Update a classification priority
    question: Can I rename an existing classification priority?
  - id: getApiV1ClsfState
    intent: Look up classification states
    question: What states can a work order or task be in?
  - id: postApiV1ClsfState
    intent: Add a classification state
    question: How do I add a new state to classification?
  - id: deleteApiV1ClsfStateByStateId
    intent: Delete a classification state
    question: How do I remove a classification state?
  - id: patchApiV1ClsfStateByStateId
    intent: Update a classification state
    question: Can I rename an existing classification state?
  phrasing_ops: 13
  slug: erply-clsf-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The clsf-device-properties API from Erply — 6 operation(s) for clsf-device-properties.
  name: Erply Clsf Device Properties API
  phrasing_intents:
  - id: getApiV1ClsfBrand
    intent: Look up device brands
    question: Which device brands are configured in my CLSF setup?
  - id: postApiV1ClsfBrand
    intent: Add a device brand
    question: How do I add a new device brand?
  - id: deleteApiV1ClsfBrandByBrandId
    intent: Delete a device brand
    question: How do I remove a device brand?
  - id: patchApiV1ClsfBrandByBrandId
    intent: Update a device brand
    question: Can I rename an existing device brand?
  - id: getApiV1ClsfModel
    intent: Look up device models
    question: What models exist for a given brand?
  - id: postApiV1ClsfModel
    intent: Add a device model
    question: How do I add a new device model?
  - id: deleteApiV1ClsfModelByModelId
    intent: Delete a device model
    question: How do I remove a device model?
  - id: patchApiV1ClsfModelByModelId
    intent: Update a device model
    question: Can I rename an existing device model?
  phrasing_ops: 12
  slug: erply-clsf-device-properties-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The clsf-events API from Erply — 2 operation(s) for clsf-events.
  name: Erply Clsf Events API
  phrasing_intents:
  - id: getApiV1ClsfEventType
    intent: List classification event types
    question: What event types can be used on work orders?
  - id: postApiV1ClsfEventType
    intent: Add a classification event type
    question: How do I add a new event type for work orders?
  - id: deleteApiV1ClsfEventTypeByTypeId
    intent: Delete a classification event type
    question: Can I delete an event type I no longer use?
  - id: patchApiV1ClsfEventTypeByTypeId
    intent: Update a classification event type
    question: Can I rename an existing event type?
  phrasing_ops: 4
  slug: erply-clsf-events-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The clsf-labels API from Erply — 4 operation(s) for clsf-labels.
  name: Erply Clsf Labels API
  phrasing_intents:
  - id: getApiV1ClsfLabel
    intent: Look up classification labels
    question: What labels are available for work orders?
  - id: postApiV1ClsfLabel
    intent: Add a classification label
    question: How do I add a new label for work orders?
  - id: getApiV1ClsfLabelType
    intent: Look up classification label types
    question: What label types exist for work orders?
  - id: postApiV1ClsfLabelType
    intent: Add a classification label type
    question: How do I add a new label type for classification labels?
  - id: deleteApiV1ClsfLabelTypeByTypeId
    intent: Delete a classification label type
    question: How do I delete a label type?
  - id: patchApiV1ClsfLabelTypeByTypeId
    intent: Update a classification label type
    question: How do I rename an existing label type?
  - id: deleteApiV1ClsfLabelByLabelId
    intent: Delete a classification label
    question: How do I remove a classification label?
  - id: patchApiV1ClsfLabelByLabelId
    intent: Update a classification label
    question: How do I rename an existing classification label?
  phrasing_ops: 8
  slug: erply-clsf-labels-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Country API from Erply — 3 operation(s) for country.
  name: Erply Country API
  phrasing_intents:
  - id: getV1ProductCountry
    intent: List countries
    question: Which countries are set up for product and customer classification?
  - id: postV1ProductCountry
    intent: Create a country
    question: How do I add a new country for products and customers?
  - id: deleteV1ProductCountryByIds
    intent: Delete countries
    question: Can I delete countries that are still attached to products or customers?
  - id: putV1ProductCountryById
    intent: Update a country
    question: How do I rename an existing country?
  phrasing_ops: 4
  slug: erply-country-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The device API from Erply — 4 operation(s) for device.
  name: Erply Device API
  phrasing_intents:
  - id: getApiV1Device
    intent: Look up devices in my tenant
    question: How do I find a vehicle by its registration number in my own tenant?
  - id: postApiV1Device
    intent: Add a new device record
    question: How do I add a new vehicle to my device records?
  - id: getApiV1DeviceGlobal
    intent: Search devices across all tenants
    question: Can I search a vehicle's serial number across every tenant?
  - id: deleteApiV1DeviceByDeviceId
    intent: Delete a device record
    question: How do I remove a vehicle record from my devices?
  - id: patchApiV1DeviceByDeviceId
    intent: Update a device record
    question: How do I change the color of a vehicle I already recorded?
  - id: getApiV1DeviceByDeviceIdLog
    intent: Get logged values for a device
    question: What log entries exist for a vehicle record?
  phrasing_ops: 6
  slug: erply-device-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The event API from Erply — 1 operation(s) for event.
  name: Erply Event API
  phrasing_intents:
  - id: getApiV1WorkorderByWorkorderIdEvent
    intent: List events on a work order
    question: What events have happened on a work order?
  - id: postApiV1WorkorderByWorkorderIdEvent
    intent: Log an event on a work order
    question: How do I record an event against a work order?
  phrasing_ops: 2
  slug: erply-event-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Export API from Erply — 3 operation(s) for export.
  name: Erply Export API
  phrasing_intents:
  - id: getV1ExportAssortments
    intent: Export assortments
    question: Can I export a list of assortments for a PIM feed?
  - id: getV1ExportMatrixProducts
    intent: Export matrix products
    question: Can I export matrix products for a specific brand or category?
  - id: getV1ExportProducts
    intent: Export products
    question: Can I export all products for a PIM data feed?
  phrasing_ops: 3
  slug: erply-export-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The External IDs API from Erply — 4 operation(s) for external ids.
  name: Erply External IDs API
  phrasing_intents:
  - id: getV1ExternalIds
    intent: Look up external IDs for an entity
    question: How do I find the external ID a PIM integration assigned to a category?
  - id: deleteV1ExternalIdsByEntityNameByObjIds
    intent: Remove an external ID from an entity
    question: How do I unlink a category from its PIM external ID?
  - id: patchV1ExternalIdsByEntityNameByObjId
    intent: Update an external ID on an entity
    question: How do I change the external ID a PIM integration uses for a category?
  - id: postV1ExternalIdsByObjId
    intent: Attach an external ID to an entity
    question: How do I attach a PIM external ID to a category?
  phrasing_ops: 4
  slug: erply-external-ids-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The form API from Erply — 1 operation(s) for form.
  name: Erply Form API
  phrasing_intents:
  - id: postApiV1FormRegistration
    intent: Submit a registration form
    question: How do I register a customer for a service by form?
  phrasing_ops: 1
  slug: erply-form-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Franchise Products API from Erply — 2 operation(s) for franchise products.
  name: Erply Franchise Products API
  phrasing_intents:
  - id: postV1FranchiseProductHqToStoreByHqProductId
    intent: Copy a headquarter product to the store
    question: How do I make a headquarter product available in my store?
  - id: getV1FranchiseProductSearch
    intent: Search products with franchise rules
    question: Which products in my store and headquarter match a filter?
  phrasing_ops: 2
  slug: erply-franchise-products-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The item API from Erply — 4 operation(s) for item.
  name: Erply Item API
  phrasing_intents:
  - id: getApiV1WorkorderByWorkorderIdItem
    intent: List items on a work order
    question: What items are on a particular work order?
  - id: postApiV1WorkorderByWorkorderIdItem
    intent: Add an item to a work order
    question: How do I add a new line item to a work order?
  - id: deleteApiV1WorkorderByWorkorderIdItemByItemId
    intent: Delete an item from a work order
    question: Can I remove a single item line from a work order?
  - id: patchApiV1WorkorderByWorkorderIdItemByItemId
    intent: Update an item on a work order
    question: How do I edit an existing item on a work order?
  - id: postApiV1WorkorderByWorkorderIdItemByItemIdLink
    intent: Link items on a work order
    question: Can I group several work order items so they share the same state?
  - id: deleteApiV1WorkorderByWorkorderIdItemByItemIdLinkByRowId
    intent: Unlink an item from a linked group
    question: How do I take one item out of a linked group on a work order?
  phrasing_ops: 6
  slug: erply-item-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The label API from Erply — 1 operation(s) for label.
  name: Erply Label API
  phrasing_intents:
  - id: getApiV1Label
    intent: Look up labels on a task or work order
    question: Which labels are set on a task?
  - id: putApiV1Label
    intent: Set several labels on a task or work order
    question: How do I replace all labels on a task?
  - id: postApiV1Label
    intent: Add a label to a task or work order
    question: How do I add a label to a task?
  - id: deleteApiV1Label
    intent: Remove a label from a task or work order
    question: How do I remove a label from a task?
  phrasing_ops: 4
  slug: erply-label-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: Manage substitute and cross-sell products
  name: Erply Linked Products API
  phrasing_intents:
  - id: postV1ProductLinkedProducts
    intent: Link products for cross-sell or substitute
    question: How do I suggest a substitute item when a product is out of stock?
  - id: postV1ProductLinkedProductsBulk
    intent: Create product links in bulk
    question: Can I create many product links at once?
  - id: postV1ProductLinkedProductsBulkGet
    intent: Read all product links in bulk
    question: Which products are linked to each other and how?
  - id: deleteV1ProductLinkedProductsByIds
    intent: Delete product links
    question: How do I unlink two products?
  - id: putV1ProductLinkedProductsById
    intent: Update a product link
    question: Can I change which product a linked product points to?
  - id: getV1ProductByProductIDLinkedProducts
    intent: List a product's linked products
    question: Which substitute products are linked to a product?
  phrasing_ops: 6
  slug: erply-linked-products-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Locations in warehouse API from Erply — 1 operation(s) for locations in warehouse.
  name: Erply Locations in warehouse API
  phrasing_intents:
  - id: getV1WarehouseLocations
    intent: List warehouse locations
    question: Which warehouse locations are set up in my Erply account?
  phrasing_ops: 1
  slug: erply-locations-in-warehouse-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Matrix Dimension API from Erply — 6 operation(s) for matrix dimension.
  name: Erply Matrix Dimension API
  phrasing_intents:
  - id: getV1MatrixDimension
    intent: List matrix dimensions
    question: What matrix dimensions are set up for product attributes?
  - id: postV1MatrixDimension
    intent: Create a matrix dimension
    question: How do I add a new matrix dimension for product attributes?
  - id: postV1MatrixDimensionBulk
    intent: Create matrix dimensions in bulk
    question: Can I create several matrix dimensions in one request?
  - id: postV1MatrixDimensionBulkGet
    intent: Get matrix dimensions in bulk
    question: Can I fetch several matrix dimensions by ID in one request?
  - id: deleteV1MatrixDimensionByIds
    intent: Delete matrix dimensions
    question: Can I delete a matrix dimension that products still use?
  - id: putV1MatrixDimensionById
    intent: Update a matrix dimension
    question: How do I rename an existing matrix dimension?
  - id: putV1MatrixDimensionByIdMove
    intent: Move a matrix dimension
    question: Can I change the order of matrix dimensions?
  phrasing_ops: 7
  slug: erply-matrix-dimension-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Matrix Dimension Value API from Erply — 6 operation(s) for matrix dimension value.
  name: Erply Matrix Dimension Value API
  phrasing_intents:
  - id: getV1MatrixDimensionValue
    intent: List matrix dimension values
    question: What values exist for a matrix dimension like colour or size?
  - id: postV1MatrixDimensionValue
    intent: Create a matrix dimension value
    question: How do I add a new value to a matrix dimension?
  - id: postV1MatrixDimensionValueBulk
    intent: Create matrix dimension values in bulk
    question: Can I create several matrix dimension values in one request?
  - id: postV1MatrixDimensionValueBulkGet
    intent: Get matrix dimension values in bulk
    question: Can I fetch several matrix dimension values by their IDs at once?
  - id: deleteV1MatrixDimensionValueByIds
    intent: Delete unused matrix dimension values
    question: Can I delete dimension values that are still used on products?
  - id: putV1MatrixDimensionValueById
    intent: Update a matrix dimension value
    question: How do I rename a matrix dimension value?
  - id: putV1MatrixDimensionValueByIdMove
    intent: Move a matrix dimension value
    question: Can I change the order of matrix dimension values?
  phrasing_ops: 7
  slug: erply-matrix-dimension-value-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Matrix Product API from Erply — 7 operation(s) for matrix product.
  name: Erply Matrix Product API
  phrasing_intents:
  - id: getV1MatrixProduct
    intent: List matrix product variations
    question: Which variations exist for a matrix product?
  - id: postV1MatrixProduct
    intent: Create a matrix product
    question: How do I create a product with matrix variations like size and colour?
  - id: postV1MatrixProductBulk
    intent: Create matrix products in bulk
    question: Can I create many matrix products at once?
  - id: postV1MatrixProductBulkGet
    intent: Get matrix variations in bulk
    question: Can I fetch many matrix product variations in one call?
  - id: putV1MatrixProductDimensionsBulk
    intent: Update matrix product dimensions in bulk
    question: Can I update the dimensions of many matrix products in one request?
  - id: postV1MatrixProductDimensionsBulkGet
    intent: Read matrix product dimensions in bulk
    question: Can I read the dimensions of many matrix products at once?
  - id: getV1MatrixProductWithVariations
    intent: List matrix products with their variations
    question: Which matrix products exist along with their variations?
  - id: getV1MatrixProductByIdDimensions
    intent: Read a matrix product's dimensions
    question: What dimensions does a matrix product have?
  phrasing_ops: 9
  slug: erply-matrix-product-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Matrix Product Variation API from Erply — 4 operation(s) for matrix product variation.
  name: Erply Matrix Product Variation API
  phrasing_intents:
  - id: postV1MatrixProductVariationBulk
    intent: Create matrix product variations in bulk
    question: How do I create many color and size variations of a matrix product at once?
  - id: patchV1MatrixProductVariationBulk
    intent: Change matrix variation parents in bulk
    question: How do I move several matrix product variations to a different parent product?
  - id: postV1MatrixProductByIdVariation
    intent: Create a matrix product variation
    question: How do I create a color and size variation of a matrix product?
  - id: patchV1MatrixProductByProductIDVariationByVariationIDDimensionValues
    intent: Update a matrix variation's dimensions
    question: How do I change the color and size dimensions of an existing variation?
  - id: patchV1MatrixProductByProductIDVariationByVariationIDParent
    intent: Move a matrix variation to a different parent
    question: How do I detach a variation from its matrix product?
  phrasing_ops: 5
  slug: erply-matrix-product-variation-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The note API from Erply — 2 operation(s) for note.
  name: Erply Note API
  phrasing_intents:
  - id: getApiV1Note
    intent: Look up notes on work orders, tasks or items
    question: Can I read the notes attached to a work order?
  - id: postApiV1Note
    intent: Add a note to a work order, task or item
    question: How do I add a note to a work order?
  - id: deleteApiV1NoteByNoteId
    intent: Delete a note
    question: How do I delete a note?
  - id: patchApiV1NoteByNoteId
    intent: Update a note
    question: Can I edit the text of an existing note?
  phrasing_ops: 4
  slug: erply-note-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Parameter Set to Group Linking API from Erply — 2 operation(s) for parameter set to group linking.
  name: Erply Parameter Set to Group Linking API
  phrasing_intents:
  - id: deleteV1ProductParameterSetGroupsByIds
    intent: Delete linked parameter set groups
    question: How do I unlink several parameter sets from their groups at once?
  - id: getV1ProductParameterSetByIdGroups
    intent: List groups linked to a parameter set
    question: Which groups are linked to a given parameter set?
  - id: postV1ProductParameterSetByIdGroups
    intent: Link a group to a parameter set
    question: How do I attach a group to a parameter set?
  phrasing_ops: 3
  slug: erply-parameter-set-to-group-linking-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Parameter Set To Product Linking API from Erply — 1 operation(s) for parameter set to product linking.
  name: Erply Parameter Set To Product Linking API
  phrasing_intents:
  - id: getV1ProductParameterSetByIdProducts
    intent: List products using a parameter set
    question: Which products have values defined for a given parameter set?
  phrasing_ops: 1
  slug: erply-parameter-set-to-product-linking-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Permissions API from Erply — 2 operation(s) for permissions.
  name: Erply Permissions API
  phrasing_intents:
  - id: patchV1Permissions
    intent: Set user permissions on product groups or categories
    question: Can I give a user permission to create product groups?
  - id: getV1PermissionsByUserID
    intent: Get a user's product group or category permissions
    question: What permissions does a user have on product groups?
  phrasing_ops: 2
  slug: erply-permissions-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The printout API from Erply — 3 operation(s) for printout.
  name: Erply Printout API
  phrasing_intents:
  - id: getApiV1WorkorderByWorkorderIdPrintoutByTemplateIdData
    intent: Get a printout example for a work order
    question: Can I preview what a work order printout will look like before generating it?
  - id: getApiV1WorkorderByWorkorderIdPrintoutByTemplateIdDownload
    intent: Generate and download a work order printout
    question: How do I generate a PDF of a work order for a customer?
  - id: postApiV1WorkorderByWorkorderIdPrintoutByTemplateIdSend
    intent: Email a work order printout to a customer
    question: Can I email a work order printout to a customer?
  phrasing_ops: 3
  slug: erply-printout-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Category API from Erply — 8 operation(s) for product category.
  name: Erply Product Category API
  phrasing_intents:
  - id: getV1ProductCategory
    intent: List product categories
    question: What product categories are set up in my Erply account?
  - id: postV1ProductCategory
    intent: Create a product category
    question: How do I create a new product category?
  - id: postV1ProductCategoryBulk
    intent: Create product categories in bulk
    question: Can I create many product categories in one request?
  - id: postV1ProductCategoryBulkGet
    intent: Get product categories in bulk
    question: Can I fetch several product categories by ID in one request?
  - id: getV1ProductCategoryIndented
    intent: List categories as an indented tree
    question: Can I see product categories as an indented list with parent-child lines?
  - id: getV1ProductCategoryTree
    intent: Get the product category tree
    question: Can I get the full category tree with its products?
  - id: deleteV1ProductCategoryByIds
    intent: Delete product categories
    question: How do I delete product categories?
  - id: putV1ProductCategoryById
    intent: Update a product category
    question: How do I rename a product category?
  phrasing_ops: 9
  slug: erply-product-category-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Extra Field 1 API from Erply — 6 operation(s) for product extra field 1.
  name: Erply Product Extra Field 1 API
  phrasing_intents:
  - id: getV1ProductExtraField1
    intent: List product extra field 1 values
    question: What values are stored in product extra field 1?
  - id: postV1ProductExtraField1
    intent: Create a product extra field 1
    question: How do I add a new extra field 1 classifier for products?
  - id: postV1ProductExtraField1Bulk
    intent: Create several extra field 1 values at once
    question: Can I bulk-create extra field 1 values for products?
  - id: postV1ProductExtraField1BulkGet
    intent: Get several extra field 1 values at once
    question: Can I fetch several extra field 1 values in one call?
  - id: deleteV1ProductExtraField1ByIds
    intent: Delete product extra field 1 values
    question: How do I remove extra field 1 values I no longer use?
  - id: patchV1ProductExtraField1ById
    intent: Update a product extra field 1
    question: Can I rename or deactivate an existing extra field 1?
  - id: patchV1ProductExtraField1ByIdMove
    intent: Move a product extra field 1
    question: Can I change the position of an extra field 1?
  phrasing_ops: 7
  slug: erply-product-extra-field-1-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Extra Field 2 API from Erply — 6 operation(s) for product extra field 2.
  name: Erply Product Extra Field 2 API
  phrasing_intents:
  - id: getV1ProductExtraField2
    intent: List product extra fields
    question: Which extra fields are defined for product classification?
  - id: postV1ProductExtraField2
    intent: Create a product extra field
    question: How do I add a new extra field for classifying products?
  - id: postV1ProductExtraField2Bulk
    intent: Create extra fields in bulk
    question: Can I create several product extra fields at once?
  - id: postV1ProductExtraField2BulkGet
    intent: Get extra fields in bulk
    question: Can I fetch several extra fields by ID in one request?
  - id: deleteV1ProductExtraField2ByIds
    intent: Delete product extra fields
    question: How do I delete several product extra fields at once?
  - id: patchV1ProductExtraField2ById
    intent: Update a product extra field
    question: Can I rename an existing product extra field?
  - id: patchV1ProductExtraField2ByIdMove
    intent: Move a product extra field
    question: How do I change the order of product extra fields?
  phrasing_ops: 7
  slug: erply-product-extra-field-2-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Extra Field 3 API from Erply — 6 operation(s) for product extra field 3.
  name: Erply Product Extra Field 3 API
  phrasing_intents:
  - id: getV1ProductExtraField3
    intent: List product extra fields
    question: How do I see the third extra field on my products?
  - id: postV1ProductExtraField3
    intent: Create a product extra field
    question: How do I add a new classifier to products?
  - id: postV1ProductExtraField3Bulk
    intent: Create product extra fields in bulk
    question: Can I create several product extra fields at once?
  - id: postV1ProductExtraField3BulkGet
    intent: Get product extra fields in bulk
    question: Can I fetch several product extra fields by ID in one request?
  - id: deleteV1ProductExtraField3ByIds
    intent: Delete product extra fields
    question: How do I remove several product extra fields at once?
  - id: patchV1ProductExtraField3ById
    intent: Update a product extra field
    question: How do I rename an existing product extra field?
  - id: patchV1ProductExtraField3ByIdMove
    intent: Move a product extra field
    question: How do I change the order of product extra fields?
  phrasing_ops: 7
  slug: erply-product-extra-field-3-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Extra Field 4 API from Erply — 6 operation(s) for product extra field 4.
  name: Erply Product Extra Field 4 API
  phrasing_intents:
  - id: getV1ProductExtraField4
    intent: List product extra field 4 values
    question: What values are stored in the fourth product extra field?
  - id: postV1ProductExtraField4
    intent: Create a product extra field 4 value
    question: How do I add a new value to the fourth product extra field?
  - id: postV1ProductExtraField4Bulk
    intent: Create several extra field 4 values at once
    question: Can I create many extra field 4 values in one request?
  - id: postV1ProductExtraField4BulkGet
    intent: Get several extra field 4 values at once
    question: Can I fetch several extra field 4 values by ID in one call?
  - id: deleteV1ProductExtraField4ByIds
    intent: Delete product extra field 4 values
    question: How do I delete several extra field 4 values at once?
  - id: patchV1ProductExtraField4ById
    intent: Update a product extra field 4 value
    question: How do I rename or deactivate an existing extra field 4 value?
  - id: patchV1ProductExtraField4ByIdMove
    intent: Reorder a product extra field 4 value
    question: How do I move an extra field 4 value before or after another?
  phrasing_ops: 7
  slug: erply-product-extra-field-4-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Family API from Erply — 4 operation(s) for product family.
  name: Erply Product Family API
  phrasing_intents:
  - id: getV1ProductFamily
    intent: List product families
    question: Which product families exist in my PIM?
  - id: postV1ProductFamily
    intent: Create a product family
    question: How do I create a new product family?
  - id: postV1ProductFamilyBulk
    intent: Create product families in bulk
    question: Can I create several product families in one request?
  - id: postV1ProductFamilyBulkGet
    intent: Get product families in bulk
    question: Can I fetch several product families by their IDs in one request?
  - id: putV1ProductFamilyById
    intent: Update a product family
    question: How do I rename a product family?
  phrasing_ops: 5
  slug: erply-product-family-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Fields API from Erply — 2 operation(s) for product fields.
  name: Erply Product Fields API
  phrasing_intents:
  - id: getV1ProductFieldsInherited
    intent: Read fields inherited by matrix variations
    question: Which fields do matrix variations inherit from their parent product?
  - id: patchV1ProductFieldsInherited
    intent: Set fields inherited by matrix variations
    question: How do I make matrix variations inherit a field from their parent?
  - id: getV1ProductFieldsPermissions
    intent: Read permissions for product fields
    question: What can a user group see and edit on product fields?
  - id: patchV1ProductFieldsPermissions
    intent: Set permissions for product fields
    question: How do I restrict a user group's access to certain product fields?
  phrasing_ops: 4
  slug: erply-product-fields-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Group API from Erply — 15 operation(s) for product group.
  name: Erply Product Group API
  phrasing_intents:
  - id: getV1ProductGroup
    intent: List product groups
    question: What product groups are set up in Erply?
  - id: postV1ProductGroup
    intent: Create a product group
    question: How do I create a new product group?
  - id: postV1ProductGroupBulk
    intent: Create product groups in bulk
    question: Can I create many product groups at once?
  - id: postV1ProductGroupBulkGet
    intent: Get product groups by IDs in bulk
    question: Can I fetch several product groups by their IDs at once?
  - id: getV1ProductGroupExternalIds
    intent: Read external IDs of product groups
    question: What external IDs are stored for my product groups?
  - id: deleteV1ProductGroupExternalIdsByGroupIds
    intent: Delete external IDs from product groups
    question: How do I remove an external ID from a product group?
  - id: postV1ProductGroupExternalIdsByGroupId
    intent: Attach an external ID to a product group
    question: How do I link a product group to an external system ID?
  - id: patchV1ProductGroupExternalIdsByGroupId
    intent: Update an external ID on a product group
    question: Can I change the external ID stored for a product group?
  phrasing_ops: 17
  slug: erply-product-group-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Package API from Erply — 4 operation(s) for product package.
  name: Erply Product Package API
  phrasing_intents:
  - id: getV1ProductPackage
    intent: List product packages
    question: Which packaged products are in my Erply inventory?
  - id: postV1ProductPackage
    intent: Create a product package
    question: How do I bundle several units of a product into a package?
  - id: getV1ProductPackageCategory
    intent: List product package categories
    question: What package categories are set up for my products?
  - id: deleteV1ProductPackageByIds
    intent: Delete product packages
    question: How do I remove several packaged products at once?
  - id: putV1ProductPackageById
    intent: Update a product package
    question: How do I change the dimensions of an existing package?
  phrasing_ops: 5
  slug: erply-product-package-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Parameter API from Erply — 5 operation(s) for product parameter.
  name: Erply Product Parameter API
  phrasing_intents:
  - id: getV1ProductParameter
    intent: List product parameters
    question: What product parameters are defined in my Erply catalog?
  - id: postV1ProductParameter
    intent: Create a product parameter
    question: How do I add a new product parameter like size or colour?
  - id: deleteV1ProductParameterByIds
    intent: Delete product parameters
    question: Does deleting a product parameter also remove its options and values?
  - id: putV1ProductParameterById
    intent: Rename a product parameter
    question: Can I rename a product parameter after creating it?
  - id: getV1ProductParameterByIdProducts
    intent: List products using a parameter
    question: Which products have values set for a particular parameter?
  - id: getV1ProductByIdParameters
    intent: Get all parameters for a product
    question: What parameters apply to a specific product?
  phrasing_ops: 6
  slug: erply-product-parameter-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Parameter Option API from Erply — 5 operation(s) for product parameter option.
  name: Erply Product Parameter Option API
  phrasing_intents:
  - id: postV1ProductParameterOption
    intent: Create a product parameter option
    question: How do I add a new option to a product parameter?
  - id: deleteV1ProductParameterOptionByIds
    intent: Delete product parameter options
    question: How do I remove several product parameter options at once?
  - id: putV1ProductParameterOptionById
    intent: Update a product parameter option
    question: How do I rename an existing product parameter option?
  - id: getV1ProductParameterOptionByIdProducts
    intent: List products using a parameter option
    question: Which products use a particular parameter option?
  - id: getV1ProductParameterOptionByParameterId
    intent: List options of a product parameter
    question: What options exist for a product parameter?
  phrasing_ops: 5
  slug: erply-product-parameter-option-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Parameter Set API from Erply — 3 operation(s) for product parameter set.
  name: Erply Product Parameter Set API
  phrasing_intents:
  - id: getV1ProductParameterSet
    intent: List product parameter sets
    question: What parameter sets are defined for product attributes?
  - id: postV1ProductParameterSet
    intent: Create a product parameter set
    question: How do I define a new parameter set for product attributes?
  - id: deleteV1ProductParameterSetByIds
    intent: Delete product parameter sets
    question: Does deleting a parameter set also remove its options and values?
  - id: putV1ProductParameterSetById
    intent: Rename a product parameter set
    question: Can I rename an existing parameter set?
  phrasing_ops: 4
  slug: erply-product-parameter-set-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Parameter Validation Rule API from Erply — 4 operation(s) for product parameter validation rule.
  name: Erply Product Parameter Validation Rule API
  phrasing_intents:
  - id: postV1ProductParameterValidationRule
    intent: Create a product parameter validation rule
    question: How do I require a minimum length for a product parameter?
  - id: deleteV1ProductParameterValidationRuleByIds
    intent: Delete product parameter validation rules
    question: How do I remove several product parameter validation rules at once?
  - id: putV1ProductParameterValidationRuleById
    intent: Update a product parameter validation rule
    question: How do I change the value of an existing product parameter validation rule?
  - id: getV1ProductParameterByIdValidationRule
    intent: List validation rules for a product parameter
    question: What validation rules apply to a product parameter?
  phrasing_ops: 4
  slug: erply-product-parameter-validation-rule-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Parameter Value API from Erply — 4 operation(s) for product parameter value.
  name: Erply Product Parameter Value API
  phrasing_intents:
  - id: deleteV1ProductParameterValueByIds
    intent: Delete product parameter values
    question: How do I remove several product parameter values at once?
  - id: putV1ProductParameterValueById
    intent: Update a product parameter value
    question: How do I change an existing product parameter value?
  - id: getV1ProductByIdsParameterValue
    intent: Get parameter values for products
    question: What values are set on a product's parameters?
  - id: postV1ProductByProductIdParameterByParameterIdValue
    intent: Assign a value to a product parameter
    question: How do I set a text, number or list value on a product parameter?
  phrasing_ops: 4
  slug: erply-product-parameter-value-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Priority Groups API from Erply — 6 operation(s) for product priority groups.
  name: Erply Product Priority Groups API
  phrasing_intents:
  - id: getV1ProductPriorityGroup
    intent: List product priority groups
    question: Which priority groups are set up for sorting products?
  - id: postV1ProductPriorityGroup
    intent: Create a product priority group
    question: How do I create a new priority group for products?
  - id: postV1ProductPriorityGroupBulk
    intent: Create many product priority groups at once
    question: Can I create several priority groups in one request?
  - id: postV1ProductPriorityGroupBulkGet
    intent: Get several product priority groups
    question: Can I fetch multiple priority groups by their IDs in one call?
  - id: deleteV1ProductPriorityGroupByIds
    intent: Delete product priority groups
    question: How do I remove priority groups I no longer use?
  - id: putV1ProductPriorityGroupById
    intent: Rename a product priority group
    question: Can I rename an existing priority group?
  - id: putV1ProductPriorityGroupByIdMove
    intent: Move a product priority group
    question: How do I change the order of priority groups?
  phrasing_ops: 7
  slug: erply-product-priority-groups-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Recipes API from Erply — 4 operation(s) for product recipes.
  name: Erply Product Recipes API
  phrasing_intents:
  - id: getV1ProductRecipe
    intent: List product recipes
    question: Which components make up a bundle or assembly product?
  - id: postV1ProductRecipe
    intent: Create a product recipe
    question: How do I add components to an assembly product?
  - id: postV1ProductRecipeBulk
    intent: Create several product recipes at once
    question: Can I create many product recipes in one request?
  - id: postV1ProductRecipeBulkGet
    intent: Get several product recipes at once
    question: Can I fetch several product recipes by ID in one call?
  - id: deleteV1ProductRecipeByIds
    intent: Delete product recipes
    question: How do I remove product recipes?
  phrasing_ops: 5
  slug: erply-product-recipes-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Replacement API from Erply — 2 operation(s) for product replacement.
  name: Erply Product Replacement API
  phrasing_intents:
  - id: getV1ProductReplacementsByIds
    intent: Get replacement information for products
    question: Which products replace a discontinued product?
  - id: postV1ProductByNewProductIdReplaceByOldProductId
    intent: Replace a discontinued product
    question: How do I mark a new product as a complete replacement for an old one?
  - id: deleteV1ProductByNewProductIdReplaceByOldProductId
    intent: Remove a product replacement
    question: How do I stop replacing one product with another?
  phrasing_ops: 3
  slug: erply-product-replacement-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Product Units API from Erply — 6 operation(s) for product units.
  name: Erply Product Units API
  phrasing_intents:
  - id: getV1ProductUnit
    intent: List product units
    question: What units are defined for products?
  - id: postV1ProductUnit
    intent: Create a product unit
    question: How do I add a new unit like 'box' for products?
  - id: postV1ProductUnitBulk
    intent: Create product units in bulk
    question: Can I create several units in one request?
  - id: postV1ProductUnitBulkGet
    intent: Get product units in bulk
    question: Can I fetch several product units by their IDs in one request?
  - id: deleteV1ProductUnitByIds
    intent: Delete product units
    question: How do I remove several units?
  - id: putV1ProductUnitById
    intent: Rename a product unit
    question: How do I rename an existing unit?
  - id: putV1ProductUnitByIdMove
    intent: Move a product unit
    question: How do I change the order of product units?
  phrasing_ops: 7
  slug: erply-product-units-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: 'NB: Product picture management is done with CDN API: https://learn-api.erply.com/new-apis/cdn-api'
  name: Erply Products API
  phrasing_intents:
  - id: getV1Product
    intent: List products
    question: How do I list all products in my Erply account?
  - id: postV1Product
    intent: Create a product
    question: How do I add a new product to my store?
  - id: putV1ProductBulk
    intent: Update many products in bulk
    question: How do I update several products at once?
  - id: postV1ProductBulk
    intent: Create products in bulk
    question: How do I import a batch of new products at once?
  - id: patchV1ProductBulk
    intent: Update product fields in bulk
    question: How do I change just one field on many products without resending the rest?
  - id: postV1ProductBulkGet
    intent: Get products in bulk
    question: How do I fetch several products by ID at once?
  - id: getV1ProductCodes
    intent: List product codes
    question: What product codes are in my account?
  - id: patchV1ProductCodes
    intent: Set or update product codes
    question: How do I set a new product code for an item?
  phrasing_ops: 17
  slug: erply-products-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The report API from Erply — 4 operation(s) for report.
  name: Erply Report API
  phrasing_intents:
  - id: getApiV1ReportDevice
    intent: Report devices by brand, model or year
    question: How many devices of a given brand or model do I have?
  - id: getApiV1ReportProduct
    intent: Report workorders by product or customer
    question: Which workorders were created by a specific employee?
  - id: getApiV1ReportTask
    intent: Report tasks by assignee or resource
    question: Who is assigned to each task?
  - id: getApiV1ReportWorkorder
    intent: Report workorders by device or customer
    question: Which workorders were confirmed within a date range?
  phrasing_ops: 4
  slug: erply-report-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The resource API from Erply — 3 operation(s) for resource.
  name: Erply Resource API
  phrasing_intents:
  - id: getApiV1Resource
    intent: List resources in a warehouse
    question: Which resources are set up in a warehouse?
  - id: postApiV1Resource
    intent: Create a resource
    question: How do I add a new resource to a warehouse?
  - id: deleteApiV1ResourceByResourceId
    intent: Delete a resource
    question: How do I remove a resource?
  - id: patchApiV1ResourceByResourceId
    intent: Update a resource
    question: How do I rename an existing resource?
  - id: postApiV1ResourceByResourceIdOrder
    intent: Reorder a resource
    question: How do I move a resource to the top of the list?
  phrasing_ops: 5
  slug: erply-resource-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The row API from Erply — 4 operation(s) for row.
  name: Erply Row API
  phrasing_intents:
  - id: getApiV1Row
    intent: Look up rows in a workorder
    question: Which lines are on a workorder?
  - id: postApiV1Row
    intent: Add a line to a workorder
    question: How do I add a line to a workorder?
  - id: deleteApiV1RowByRowId
    intent: Delete a row from a workorder
    question: How do I remove a line from a workorder?
  - id: patchApiV1RowByRowId
    intent: Update a row in a workorder
    question: Can I change the price on an existing line?
  - id: postApiV1RowByRowIdOrder
    intent: Reorder a row in a workorder
    question: How do I move a line up or down in a workorder?
  - id: postApiV1WorkorderByWorkorderIdRow
    intent: Add lines to a workorder
    question: How do I add several lines to a workorder at once?
  - id: patchApiV1WorkorderByWorkorderIdRow
    intent: Update lines in a workorder
    question: Can I edit several lines in a workorder together?
  phrasing_ops: 7
  slug: erply-row-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Special Endpoints API from Erply — 3 operation(s) for special endpoints.
  name: Erply Special Endpoints API
  phrasing_intents:
  - id: getV1OfflineDbSyncPricelistPrices
    intent: Get price list prices for offline sync
    question: How do I get the price list prices a mobile device needs for offline sync?
  - id: getV1OfflineDbSyncProduct
    intent: Get products for offline sync
    question: How do I get products a mobile device needs for offline sync?
  - id: getV1UiProduct
    intent: Get products for the web UI
    question: How do I get products for the web store UI?
  phrasing_ops: 3
  slug: erply-special-endpoints-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Supplier API from Erply — 6 operation(s) for supplier.
  name: Erply Supplier API
  phrasing_intents:
  - id: getV1Supplier
    intent: List suppliers
    question: Which suppliers are set up in my Erply account?
  - id: postV1Supplier
    intent: Create a supplier
    question: How do I add a new supplier with a VAT number and bank account?
  - id: postV1SupplierBulk
    intent: Create suppliers in bulk
    question: Can I import many suppliers at once?
  - id: postV1SupplierBulkGet
    intent: Get suppliers in bulk
    question: Can I fetch several suppliers by ID in one request?
  - id: getV1SupplierType
    intent: List supplier types
    question: What supplier types can I assign to a supplier?
  - id: deleteV1SupplierByIds
    intent: Delete suppliers
    question: How do I remove several suppliers at once?
  - id: putV1SupplierById
    intent: Update a supplier
    question: How do I change a supplier's bank details or VAT rate?
  phrasing_ops: 7
  slug: erply-supplier-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The sync API from Erply — 3 operation(s) for sync.
  name: Erply Sync API
  phrasing_intents:
  - id: getApiV1SyncDevice
    intent: Sync device records
    question: How do I sync devices that were changed since a timestamp?
  - id: getApiV1SyncWorkorder
    intent: Sync work orders
    question: How do I sync work orders created or changed since a date?
  - id: getConfigurationsSync
    intent: Sync configurations
    question: How do I sync configurations changed since a timestamp?
  phrasing_ops: 3
  slug: erply-sync-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The task API from Erply — 4 operation(s) for task.
  name: Erply Task API
  phrasing_intents:
  - id: getApiV1Task
    intent: Look up tasks
    question: Which tasks were assigned to a particular employee?
  - id: postApiV1Task
    intent: Add a new task
    question: How do I create a new task for a work order?
  - id: postApiV1TaskReschedule
    intent: Reschedule overdue tasks
    question: How do I reschedule tasks that were left open yesterday?
  - id: deleteApiV1TaskByTaskId
    intent: Delete a task
    question: How do I delete a single task?
  - id: patchApiV1TaskByTaskId
    intent: Update a task
    question: How do I change the due date of an existing task?
  - id: deleteApiV1TaskByTaskIdByRepeatId
    intent: Delete one recurring task instance
    question: How do I delete just one occurrence of a recurring task?
  phrasing_ops: 6
  slug: erply-task-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Tasks API from Erply — 2 operation(s) for tasks.
  name: Erply Tasks API
  phrasing_intents:
  - id: postV1TasksRecurringBillingUpdateTaxRate
    intent: Update the tax rate on recurring bills
    question: How do I change the tax rate on recurring billing lines?
  - id: postV1TasksUpdateTaxRate
    intent: Update tax rates on products
    question: How do I change the tax rate on products in a pricelist?
  phrasing_ops: 2
  slug: erply-tasks-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The template API from Erply — 3 operation(s) for template.
  name: Erply Template API
  phrasing_intents:
  - id: getApiV1Template
    intent: Search workorder templates
    question: Can I find the templates used to fill a workorder with pre-defined items?
  - id: postApiV1Template
    intent: Create a workorder template
    question: How do I save a workorder with its items and tasks as a reusable template?
  - id: deleteApiV1TemplateByTemplateId
    intent: Delete a template
    question: Can I delete a template I no longer use?
  - id: patchApiV1TemplateByTemplateId
    intent: Update a template's name or scopes
    question: Can I rename a template or change its device brand scope?
  - id: postApiV1TemplateByTemplateIdApply
    intent: Apply a template to a workorder
    question: How do I fill a new workorder with the items and tasks from a template?
  phrasing_ops: 5
  slug: erply-template-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Warehouse Locations API from Erply — 3 operation(s) for warehouse locations.
  name: Erply Warehouse Locations API
  phrasing_intents:
  - id: postV1WarehouseLocations
    intent: Create a warehouse location
    question: How do I add a new warehouse location?
  - id: deleteV1WarehouseLocationsByIds
    intent: Delete warehouse locations
    question: How do I remove several warehouse locations at once?
  - id: patchV1WarehouseLocationsById
    intent: Update a warehouse location
    question: How do I rename an existing warehouse location?
  phrasing_ops: 3
  slug: erply-warehouse-locations-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The webhook API from Erply — 2 operation(s) for webhook.
  name: Erply Webhook API
  phrasing_intents:
  - id: getEvents
    intent: List events recorded for a webhook
    question: Which events have been recorded for a table and action?
  - id: getWebhooks
    intent: List recently sent webhooks
    question: Which webhooks has my account sent recently?
  phrasing_ops: 2
  slug: erply-webhook-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The webhook-configuration API from Erply — 2 operation(s) for webhook-configuration.
  name: Erply Webhook Configuration API
  phrasing_intents:
  - id: getWebhookConfigurations
    intent: List webhook configurations
    question: Which database tables am I currently receiving webhooks for?
  - id: addWebhookConfiguration
    intent: Configure a webhook for a table
    question: How do I send a webhook to my server every time a customer record is updated?
  - id: updateWebhookConfiguration
    intent: Change an existing webhook configuration
    question: Can I change the endpoint of a webhook I already set up?
  - id: removeWebhookConfiguration
    intent: Remove a webhook configuration
    question: How do I stop webhooks from being sent for a table?
  phrasing_ops: 4
  slug: erply-webhook-configuration-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The workorder API from Erply — 14 operation(s) for workorder.
  name: Erply Workorder API
  phrasing_intents:
  - id: getApiV1Workorder
    intent: Look up workorders
    question: How do I find a repair workorder by its record number?
  - id: postApiV1Workorder
    intent: Add a new workorder
    question: How do I create a new repair workorder for a customer?
  - id: deleteApiV1WorkorderByWorkorderId
    intent: Delete a workorder
    question: How do I delete a workorder record?
  - id: patchApiV1WorkorderByWorkorderId
    intent: Update a workorder
    question: How do I change the priority or state of an existing workorder?
  - id: getApiV1WorkorderByWorkorderIdBackup
    intent: Look up workorder backups
    question: How do I see the backup history of a workorder?
  - id: postApiV1WorkorderByWorkorderIdCancel
    intent: Cancel a workorder
    question: How do I mark a workorder as cancelled?
  - id: postApiV1WorkorderByWorkorderIdConfirm
    intent: Confirm a workorder
    question: How do I confirm a workorder so it can be worked on?
  - id: postApiV1WorkorderByWorkorderIdCopy
    intent: Copy a workorder
    question: How do I duplicate a workorder to start a similar repair?
  phrasing_ops: 16
  slug: erply-workorder-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Configuration API from Erply — 6 operation(s) for configuration.
  name: Erply Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Get configuration values
    question: How do I read a configuration value for a point of sale?
  - id: putConfiguration
    intent: Update a configuration value
    question: How do I change the value of an existing configuration?
  - id: postConfiguration
    intent: Save a new configuration
    question: How do I save a new configuration for an application?
  - id: deleteConfiguration
    intent: Delete a configuration
    question: How do I delete a configuration by its name?
  - id: getConfigurationApps
    intent: List applications with configurations
    question: Which applications have configurations saved for them?
  - id: getConfigurationByApplicationName
    intent: Get all configurations for an application
    question: How do I fetch every configuration saved for one application?
  - id: putConfigurationByIdMove
    intent: Move a configuration to a new level_id
    question: How do I move a configuration to a different level_id?
  - id: putV3Configuration
    intent: Save or update a configuration (v3)
    question: How do I save a configuration with the v3 endpoint?
  phrasing_ops: 11
  slug: erply-configuration-api
- baseURL: https://api-pim-eu.erply.com
  baseurl_source: declared
  description: The Import And Export API from Erply — 2 operation(s) for import and export.
  name: Erply Import And Export API
  phrasing_intents:
  - id: getConfigurationsExport
    intent: Export configurations to a file
    question: How do I export my CAFA configurations to a file?
  - id: postConfigurationsImport
    intent: Import configurations from a file
    question: How do I import configurations from a JSON file?
  phrasing_ops: 2
  slug: erply-import-and-export-api
artifact_total: 137
asyncapis:
- description: ''
  name: Erply Webhooks
  slug: erply-webhooks
collections:
- collection_type: open
  name: assignments Assortment API
  slug: open-erply-assortment-api
- collection_type: open
  name: assignments Assortment Assortment To Product Linking API
  slug: open-erply-assortment-to-product-linking-api
- collection_type: open
  name: assignments Assortment Attributes API
  slug: open-erply-attributes-api
- collection_type: open
  name: assignments Assortment auth API
  slug: open-erply-auth-api
- collection_type: open
  name: assignments Assortment Brand API
  slug: open-erply-brand-api
- collection_type: open
  name: assignments Assortment clsf API
  slug: open-erply-clsf-api
- collection_type: open
  name: assignments Assortment clsf-device-properties API
  slug: open-erply-clsf-device-properties-api
- collection_type: open
  name: assignments Assortment clsf-events API
  slug: open-erply-clsf-events-api
- collection_type: open
  name: assignments Assortment clsf-labels API
  slug: open-erply-clsf-labels-api
- collection_type: open
  name: assignments Assortment Country API
  slug: open-erply-country-api
- collection_type: open
  name: assignments Assortment device API
  slug: open-erply-device-api
- collection_type: open
  name: assignments Assortment event API
  slug: open-erply-event-api
- collection_type: open
  name: assignments Assortment Export API
  slug: open-erply-export-api
- collection_type: open
  name: assignments Assortment External IDs API
  slug: open-erply-external-ids-api
- collection_type: open
  name: assignments Assortment form API
  slug: open-erply-form-api
- collection_type: open
  name: assignments Assortment Franchise Products API
  slug: open-erply-franchise-products-api
- collection_type: open
  name: assignments Assortment Import & Export API
  slug: open-erply-import-export-api
- collection_type: open
  name: assignments Assortment item API
  slug: open-erply-item-api
- collection_type: open
  name: assignments Assortment label API
  slug: open-erply-label-api
- collection_type: open
  name: assignments Assortment Linked Products API
  slug: open-erply-linked-products-api
- collection_type: open
  name: assignments Assortment Locations in warehouse API
  slug: open-erply-locations-in-warehouse-api
- collection_type: open
  name: assignments Assortment Matrix Dimension API
  slug: open-erply-matrix-dimension-api
- collection_type: open
  name: assignments Assortment Matrix Dimension Value API
  slug: open-erply-matrix-dimension-value-api
- collection_type: open
  name: assignments Assortment Matrix Product API
  slug: open-erply-matrix-product-api
- collection_type: open
  name: assignments Assortment Matrix Product Variation API
  slug: open-erply-matrix-product-variation-api
- collection_type: open
  name: assignments Assortment note API
  slug: open-erply-note-api
- collection_type: open
  name: assignments Assortment Parameter Set to Group Linking API
  slug: open-erply-parameter-set-to-group-linking-api
- collection_type: open
  name: assignments Assortment Parameter Set To Product Linking API
  slug: open-erply-parameter-set-to-product-linking-api
- collection_type: open
  name: assignments Assortment Permissions API
  slug: open-erply-permissions-api
- collection_type: open
  name: assignments Assortment printout API
  slug: open-erply-printout-api
- collection_type: open
  name: assignments Assortment Product Category API
  slug: open-erply-product-category-api
- collection_type: open
  name: assignments Assortment Product Extra Field 1 API
  slug: open-erply-product-extra-field-1-api
- collection_type: open
  name: assignments Assortment Product Extra Field 2 API
  slug: open-erply-product-extra-field-2-api
- collection_type: open
  name: assignments Assortment Product Extra Field 3 API
  slug: open-erply-product-extra-field-3-api
- collection_type: open
  name: assignments Assortment Product Extra Field 4 API
  slug: open-erply-product-extra-field-4-api
- collection_type: open
  name: assignments Assortment Product Family API
  slug: open-erply-product-family-api
- collection_type: open
  name: assignments Assortment Product Fields API
  slug: open-erply-product-fields-api
- collection_type: open
  name: assignments Assortment Product Group API
  slug: open-erply-product-group-api
- collection_type: open
  name: assignments Assortment Product Package API
  slug: open-erply-product-package-api
- collection_type: open
  name: assignments Assortment Product Parameter API
  slug: open-erply-product-parameter-api
- collection_type: open
  name: assignments Assortment Product Parameter Option API
  slug: open-erply-product-parameter-option-api
- collection_type: open
  name: assignments Assortment Product Parameter Set API
  slug: open-erply-product-parameter-set-api
- collection_type: open
  name: assignments Assortment Product Parameter Validation Rule API
  slug: open-erply-product-parameter-validation-rule-api
- collection_type: open
  name: assignments Assortment Product Parameter Value API
  slug: open-erply-product-parameter-value-api
- collection_type: open
  name: assignments Assortment Product Priority Groups API
  slug: open-erply-product-priority-groups-api
- collection_type: open
  name: assignments Assortment Product Recipes API
  slug: open-erply-product-recipes-api
- collection_type: open
  name: assignments Assortment Product Replacement API
  slug: open-erply-product-replacement-api
- collection_type: open
  name: assignments Assortment Product Units API
  slug: open-erply-product-units-api
- collection_type: open
  name: assignments Assortment Products API
  slug: open-erply-products-api
- collection_type: open
  name: assignments Assortment report API
  slug: open-erply-report-api
- collection_type: open
  name: assignments Assortment resource API
  slug: open-erply-resource-api
- collection_type: open
  name: assignments Assortment row API
  slug: open-erply-row-api
- collection_type: open
  name: assignments Assortment Special Endpoints API
  slug: open-erply-special-endpoints-api
- collection_type: open
  name: assignments Assortment Supplier API
  slug: open-erply-supplier-api
- collection_type: open
  name: assignments Assortment sync API
  slug: open-erply-sync-api
- collection_type: open
  name: assignments Assortment task API
  slug: open-erply-task-api
- collection_type: open
  name: assignments Assortment Tasks API
  slug: open-erply-tasks-api
- collection_type: open
  name: assignments Assortment template API
  slug: open-erply-template-api
- collection_type: open
  name: assignments Assortment v1 API
  slug: open-erply-v1-api
- collection_type: open
  name: assignments Assortment v3 API
  slug: open-erply-v3-api
- collection_type: open
  name: assignments Assortment Warehouse Locations API
  slug: open-erply-warehouse-locations-api
- collection_type: open
  name: assignments Assortment webhook API
  slug: open-erply-webhook-api
- collection_type: open
  name: assignments Assortment webhook-configuration API
  slug: open-erply-webhook-configuration-api
- collection_type: open
  name: assignments Assortment workorder API
  slug: open-erply-workorder-api
common:
- group: commercial
  href: https://artifacts.apis.io/erply/plans/erply-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/erply-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/erply/capabilities/erply-capability-edges.yml
  title: Erply Business Capability Map
  type: CapabilityMap
  url: capabilities/erply-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/erply/overlays/erply-assignments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/erply-assignments-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://erply.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn-api.erply.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn-api.erply.com/
- group: docs
  title: ''
  type: APIReference
  url: https://learn-api.erply.com/requests
- group: start
  title: ''
  type: GettingStarted
  url: https://learn-api.erply.com/getting-started
- group: operate
  title: ''
  type: Support
  url: mailto:support@erply.com
- group: company
  title: ''
  type: Blog
  url: https://erply.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://erply.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://erply.com/sign-up/
- group: start
  title: ''
  type: Login
  url: https://go.erply.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://erply.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://erply.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/erply
- group: operate
  title: ''
  type: StatusPage
  url: https://status.erply.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://erply.com/release-notes
- group: operate
  href: https://artifacts.apis.io/erply/changelog/erply-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/erply-changelog.yml
- group: auth
  href: https://artifacts.apis.io/erply/authentication/erply-authentication.yml
  title: ''
  type: Authentication
  url: authentication/erply-authentication.yml
- group: auth
  href: https://artifacts.apis.io/erply/security/erply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erply-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/erply/agentic-access/erply-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/erply-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/erply/packages/erply-packages.yml
  title: ''
  type: Packages
  url: packages/erply-packages.yml
- group: build
  href: https://artifacts.apis.io/erply/packages/erply-packages.yml
  title: ''
  type: SDKs
  url: packages/erply-packages.yml
- group: agent
  href: https://artifacts.apis.io/erply/llms/erply-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/erply-llms.txt
- group: agent
  href: https://artifacts.apis.io/erply/mcp/erply-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/erply-mcp.yml
- group: design
  href: https://artifacts.apis.io/erply/conventions/erply-conventions.yml
  title: ''
  type: Conventions
  url: conventions/erply-conventions.yml
- group: design
  href: https://artifacts.apis.io/erply/errors/erply-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/erply-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/erply/rate-limits/erply-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/erply-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/erply/lifecycle/erply-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/erply-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/erply/conformance/erply-conformance.yml
  title: ''
  type: Conformance
  url: conformance/erply-conformance.yml
- group: design
  href: https://artifacts.apis.io/erply/data-model/erply-data-model.yml
  title: ''
  type: DataModel
  url: data-model/erply-data-model.yml
- group: design
  href: https://artifacts.apis.io/erply/asyncapi/erply-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/erply-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/erply/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/erply/terms/erply-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/erply-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/erply/privacy/erply-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/erply-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/erply/eligibility/erply-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/erply-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/erply/ai-preferences/erply-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/erply-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/erply/data-license/erply-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/erply-data-license.yml
created: '2026-07-17'
description: Erply is a cloud-based retail management platform providing point-of-sale (POS), inventory and warehouse management, product information management (PIM), CRM, sales reporting and ecommerce integrations for retailers running one or more stores, warehouses and online sales channels. Erply exposes a general-purpose classic API plus a growing set of purpose-built JSON REST APIs (PIM, Account/Assignments, CAFA app configuration, Reports, CDN, WMS) documented with Swagger, and a Webhook Manager for real-time POS and sales-order events. Authentication is session-key based (verifyUser -> sessionKey with a per-account clientCode). Surfaced as a portfolio company of 500 Global and Seedcamp and enriched into the API Evangelist network with its real developer surface.
finops:
- has_sources: true
  method: derived
  name: Erply Finops
  primary_unit: store
  service_category: ''
  slug: erply-finops
  template: false
image: https://cdn.erply.com/images/533252/erplyIcon-1.webp
layout: provider
modified: '2026-07-19'
name: Erply
nav: Providers
network: true
overview: 'Erply publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including Assortment API, Assortment To Product Linking API, Attributes API, and 60 more. Tagged areas include Retail, Point-of-Sale, Inventory, Product Information Management, and CRM.


  The Erply catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Erply''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Erply Plans Pricing
  plan_count: 6
  slug: erply-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Erply Rate Limits
  slug: erply-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Erply API Rules
  rule_count: 54
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 15
  slug: erply-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.94
  coverage:
    artifact_dirs: 39
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 54.9
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 63
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/erply/erply-2026-07-25T213611.png
security:
- kind: authentication
  name: Erply Authentication
  slug: erply-authentication
  summary_line: apiKey · 6 schemes
- kind: domain-security
  name: Erply Domain Security
  slug: erply-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Manage Erply webhooks
  slug: erply-manage-webhooks
  url: https://artifacts.apis.io/erply/skills/erply-manage-webhooks.md
- name: Sync products from Erply PIM
  slug: erply-sync-products
  url: https://artifacts.apis.io/erply/skills/erply-sync-products.md
slug: erply
tags:
- Retail
- Point-of-Sale
- Inventory
- Product Information Management
- CRM
- E-Commerce
- Warehouse Management
- Webhook
- Company
website: https://erply.com
---
