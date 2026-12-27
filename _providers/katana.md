---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 137
  human_in_the_loop: 2
  name: Katana Agentic Access
  operation_count: 226
  slug: katana-agentic-access
  summary_line: 226 operations · 137 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The AdditionalCostController API from Katana — 1 operation(s) for additionalcostcontroller.
  name: Katana AdditionalCostController API
  phrasing_intents:
  - id: AdditionalCostController.getAdditionalCosts
    intent: List additional costs
    question: What extra charges have been added to my account?
  phrasing_ops: 1
  slug: katana-additionalcostcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The BatchController API from Katana — 1 operation(s) for batchcontroller.
  name: Katana BatchController API
  phrasing_intents:
  - id: BatchController.createBatch
    intent: Create a batch
    question: How do I create a batch for a variant?
  phrasing_ops: 1
  slug: katana-batchcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The BatchStockController API from Katana — 2 operation(s) for batchstockcontroller.
  name: Katana BatchStockController API
  phrasing_intents:
  - id: BatchStockController.updateBatchStock
    intent: Update a batch stock
    question: Can I change the expiration date of a batch of stock?
  - id: BatchStockController.getBatchStock
    intent: Find stock batches by batch number
    question: Which batches of a variant are still in stock?
  phrasing_ops: 2
  slug: katana-batchstockcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The BinInventoryController API from Katana — 1 operation(s) for bininventorycontroller.
  name: Katana BinInventoryController API
  phrasing_intents:
  - id: BinInventoryController.findAndPaginate
    intent: List bin inventory
    question: Which bins hold a particular batch of stock?
  phrasing_ops: 1
  slug: katana-bininventorycontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The BinLocationController API from Katana — 2 operation(s) for binlocationcontroller.
  name: Katana BinLocationController API
  phrasing_intents:
  - id: BinLocationController.updateBinLocation
    intent: Rename a bin location
    question: How do I rename a bin location?
  - id: BinLocationController.deleteBinLocation
    intent: Delete a bin location
    question: How do I remove a bin location from a warehouse?
  - id: BinLocationController.createBinLocation
    intent: Create a bin location
    question: How do I add a new bin location to a warehouse?
  - id: BinLocationController.findBinLocations
    intent: Find bin locations
    question: Which bins are in a given warehouse?
  phrasing_ops: 4
  slug: katana-binlocationcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The BinTransferController API from Katana — 3 operation(s) for bintransfercontroller.
  name: Katana BinTransferController API
  phrasing_intents:
  - id: BinTransferController.updateStatus
    intent: Update a bin transfer's status
    question: How do I mark a bin transfer as received or lost?
  - id: BinTransferController.updateById
    intent: Update a bin transfer
    question: Can I change the location a bin was transferred to?
  - id: BinTransferController.findById
    intent: Get a bin transfer
    question: What status and location does a bin transfer have?
  - id: BinTransferController.deleteById
    intent: Delete a bin transfer
    question: How do I delete a bin transfer record?
  - id: BinTransferController.create
    intent: Create a bin transfer
    question: How do I create a bin transfer to move bins between locations?
  - id: BinTransferController.findAndPaginate
    intent: List bin transfers
    question: Which bin transfers were created on a certain date?
  phrasing_ops: 6
  slug: katana-bintransfercontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The BinTransferRowController API from Katana — 2 operation(s) for bintransferrowcontroller.
  name: Katana BinTransferRowController API
  phrasing_intents:
  - id: BinTransferRowController.updateById
    intent: Update a bin transfer row
    question: How do I change the quantity of a row in a bin transfer?
  - id: BinTransferRowController.findById
    intent: Get a bin transfer row
    question: How do I look up one row of a bin transfer?
  - id: BinTransferRowController.deleteById
    intent: Delete a bin transfer row
    question: How do I remove a row from a bin transfer?
  - id: BinTransferRowController.create
    intent: Add a row to a bin transfer
    question: How do I add a quantity of a variant to a bin transfer?
  - id: BinTransferRowController.findAndPaginate
    intent: List rows of a bin transfer
    question: Which rows belong to a particular bin transfer?
  phrasing_ops: 5
  slug: katana-bintransferrowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The BomRowController API from Katana — 3 operation(s) for bomrowcontroller.
  name: Katana BomRowController API
  phrasing_intents:
  - id: BomRowController.createBomRowsBatch
    intent: Create several BOM rows at once
    question: How do I add a batch of ingredients to a recipe's BOM in one call?
  - id: BomRowController.updateBomRow
    intent: Update a BOM row
    question: How do I change the quantity of an ingredient in a BOM row?
  - id: BomRowController.deleteBomRow
    intent: Delete a BOM row
    question: How do I remove an ingredient line from a recipe's BOM?
  - id: BomRowController.createBomRow
    intent: Add an ingredient to a BOM row
    question: How do I add one ingredient to a recipe's BOM?
  - id: BomRowController.getBomRows
    intent: List BOM rows
    question: Which ingredients are in a recipe's BOM?
  phrasing_ops: 5
  slug: katana-bomrowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The CustomerAddressController API from Katana — 2 operation(s) for customeraddresscontroller.
  name: Katana CustomerAddressController API
  phrasing_intents:
  - id: CustomerAddressController.updateCustomerAddress
    intent: Update a customer address
    question: Can I change the city on a customer's address?
  - id: CustomerAddressController.deleteCustomerAddress
    intent: Delete a customer address
    question: How do I remove a customer's address record?
  - id: CustomerAddressController.createCustomerAddress
    intent: Add a customer address
    question: How do I add a new address for a customer?
  - id: CustomerAddressController.getAllCustomerAddresses
    intent: List customer addresses
    question: Which addresses belong to a customer?
  phrasing_ops: 4
  slug: katana-customeraddresscontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The CustomFieldDefinitionController API from Katana — 2 operation(s) for customfielddefinitioncontroller.
  name: Katana CustomFieldDefinitionController API
  phrasing_intents:
  - id: CustomFieldDefinitionController.update
    intent: Update a custom field definition
    question: Can I change the label or options of an existing custom field?
  - id: CustomFieldDefinitionController.getById
    intent: Get a custom field definition
    question: What type and options does a custom field definition have?
  - id: CustomFieldDefinitionController.deleteById
    intent: Delete a custom field definition
    question: How do I remove a custom field definition?
  - id: CustomFieldDefinitionController.create
    intent: Create a custom field definition
    question: How do I add a new custom field to an entity?
  - id: CustomFieldDefinitionController.getAll
    intent: List custom field definitions
    question: Which custom fields exist in the app?
  phrasing_ops: 5
  slug: katana-customfielddefinitioncontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The CustomSalesOrderController API from Katana — 1 operation(s) for customsalesordercontroller.
  name: Katana CustomSalesOrderController API
  phrasing_intents:
  - id: CustomSalesOrderController.rerank
    intent: Rerank custom sales orders
    question: How do I change the order in which custom sales orders are displayed?
  phrasing_ops: 1
  slug: katana-customsalesordercontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The DemandForecastController API from Katana — 1 operation(s) for demandforecastcontroller.
  name: Katana DemandForecastController API
  phrasing_intents:
  - id: DemandForecastController.updateDemandForecast
    intent: Set a demand forecast for a variant and location
    question: How do I set a forecast for a product variant at a location?
  - id: DemandForecastController.findDemandForecast
    intent: Get a demand forecast for a location
    question: What is the expected demand for a product variant at one location?
  - id: DemandForecastController.clearDemandForecast
    intent: Clear a demand forecast for a variant and location
    question: How do I clear a forecast for a product variant at a location?
  phrasing_ops: 3
  slug: katana-demandforecastcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The InventoryController API from Katana — 2 operation(s) for inventorycontroller.
  name: Katana InventoryController API
  phrasing_intents:
  - id: InventoryController.getInventories
    intent: List inventory levels
    question: What is the stock level of a product at each location?
  - id: InventoryController.getInventoryMovements
    intent: List inventory movements
    question: Where did a product move from and to over a period?
  phrasing_ops: 2
  slug: katana-inventorycontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The InventorySafetyStockLevelController API from Katana — 2 operation(s) for inventorysafetystocklevelcontroller.
  name: Katana InventorySafetyStockLevelController API
  phrasing_intents:
  - id: InventorySafetyStockLevelController.createInventoryReorderPoint
    intent: Set a reorder point for a variant
    question: How do I set the reorder point for a product variant at a location?
  - id: InventorySafetyStockLevelController.createInventorySafetyStockLevel
    intent: Set a safety stock level for a variant
    question: How do I set a safety stock level so stock never drops below it?
  phrasing_ops: 2
  slug: katana-inventorysafetystocklevelcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The ItemsCustomFieldsCollectionController API from Katana — 1 operation(s) for itemscustomfieldscollectioncontroller.
  name: Katana ItemsCustomFieldsCollectionController API
  phrasing_intents:
  - id: ItemsCustomFieldsCollectionController.getAllCollections
    intent: List custom field collections
    question: Which custom field collections exist for items?
  phrasing_ops: 1
  slug: katana-itemscustomfieldscollectioncontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The MakeToOrderMOController API from Katana — 3 operation(s) for maketoordermocontroller.
  name: Katana MakeToOrderMOController API
  phrasing_intents:
  - id: MakeToOrderMOController.createMTO
    intent: Create a make-to-order manufacturing order
    question: How do I turn a sales order row into a make-to-order manufacturing order?
  - id: MakeToOrderMOController.rerank
    intent: Rerank make-to-order manufacturing orders
    question: How do I change the priority of several make-to-order manufacturing orders?
  - id: MakeToOrderMOController.unlink
    intent: Unlink a make-to-order manufacturing order
    question: How do I detach a make-to-order manufacturing order from its sales order row?
  phrasing_ops: 3
  slug: katana-maketoordermocontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The ManufacturingOrderController API from Katana — 2 operation(s) for manufacturingordercontroller.
  name: Katana ManufacturingOrderController API
  phrasing_intents:
  - id: ManufacturingOrderController.updateManufacturingOrder
    intent: Update a manufacturing order
    question: Can I change the planned quantity of a manufacturing order?
  - id: ManufacturingOrderController.getManufacturingOrder
    intent: Get a manufacturing order
    question: What is the status of a manufacturing order?
  - id: ManufacturingOrderController.deleteManufacturingOrder
    intent: Delete a manufacturing order
    question: How do I cancel a manufacturing order?
  - id: ManufacturingOrderController.createManufacturingOrder
    intent: Create a manufacturing order
    question: How do I create a manufacturing order for a variant?
  - id: ManufacturingOrderController.getManufacturingOrders
    intent: List manufacturing orders
    question: Which manufacturing orders are overdue?
  phrasing_ops: 5
  slug: katana-manufacturingordercontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The ManufacturingOrderOperationRowController API from Katana — 2 operation(s) for manufacturingorderoperationrowcontroller.
  name: Katana ManufacturingOrderOperationRowController API
  phrasing_intents:
  - id: ManufacturingOrderOperationRowController.updateManufacturingOrderOperationRow
    intent: Update a manufacturing operation row
    question: Can I change the planned time per unit on an operation row?
  - id: ManufacturingOrderOperationRowController.retrieveManufacturingOrderOperationRow
    intent: Get a manufacturing operation row
    question: What planned time and cost per hour are set on a manufacturing operation row?
  - id: ManufacturingOrderOperationRowController.deleteManufacturingOrderOperationRow
    intent: Delete a manufacturing operation row
    question: Can I remove an operation row from a manufacturing order?
  - id: ManufacturingOrderOperationRowController.createManufacturingOrderOperationRow
    intent: Add an operation row to a manufacturing order
    question: How do I add a new operation step to a manufacturing order?
  - id: ManufacturingOrderOperationRowController.getManufacturingOrderOperationRows
    intent: List manufacturing operation rows
    question: Which operation rows belong to a manufacturing order?
  phrasing_ops: 5
  slug: katana-manufacturingorderoperationrowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The ManufacturingOrderProductionController API from Katana — 2 operation(s) for manufacturingorderproductioncontroller.
  name: Katana ManufacturingOrderProductionController API
  phrasing_intents:
  - id: ManufacturingOrderProductionController.update
    intent: Change a production run's date
    question: Can I change the production date of a production run?
  - id: ManufacturingOrderProductionController.findById
    intent: Get a production run
    question: What is the status of a production run?
  - id: ManufacturingOrderProductionController.deleteManufacturingOrderProduction
    intent: Delete a production run
    question: How do I delete a production run?
  - id: ManufacturingOrderProductionController.completePartially
    intent: Record partial production completion
    question: How do I record that a partial quantity of a manufacturing order was completed?
  - id: ManufacturingOrderProductionController.find
    intent: List production runs
    question: Which production runs were completed on a given date?
  phrasing_ops: 5
  slug: katana-manufacturingorderproductioncontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The ManufacturingOrderProductionIngredientController API from Katana — 2 operation(s) for manufacturingorderproductioningredientcontroller.
  name: Katana ManufacturingOrderProductionIngredientController API
  phrasing_intents:
  - id: ManufacturingOrderProductionIngredientController.updateManufacturingOrderProductionIngredient
    intent: Update a production ingredient
    question: Can I change the batch transactions on a production ingredient?
  - id: ManufacturingOrderProductionIngredientController.find
    intent: List production ingredients
    question: Which ingredients went into a production run?
  phrasing_ops: 2
  slug: katana-manufacturingorderproductioningredientcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The ManufacturingOrderRecipeRowController API from Katana — 2 operation(s) for manufacturingorderreciperowcontroller.
  name: Katana ManufacturingOrderRecipeRowController API
  phrasing_intents:
  - id: ManufacturingOrderRecipeRowController.updateManufacturingRecipeRow
    intent: Update a recipe row
    question: How do I change the planned quantity on an ingredient row?
  - id: ManufacturingOrderRecipeRowController.findManufacturingOrderRecipeRowById
    intent: Get a recipe row in a manufacturing order
    question: Which meadow, row and quantity does one recipe row hold?
  - id: ManufacturingOrderRecipeRowController.deleteManufacturingOrderRecipeRow
    intent: Remove a recipe row from a manufacturing order
    question: How do I remove a row I added by mistake from a recipe?
  - id: ManufacturingOrderRecipeRowController.createManufacturingOrderRecipeRow
    intent: Add an ingredient to a recipe
    question: How do I add an ingredient to a manufacturing recipe?
  - id: ManufacturingOrderRecipeRowController.findManufacturingOrderRecipeRows
    intent: List recipe rows
    question: Which ingredients are in a manufacturing recipe?
  phrasing_ops: 5
  slug: katana-manufacturingorderreciperowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The MaterialController API from Katana — 2 operation(s) for materialcontroller.
  name: Katana MaterialController API
  phrasing_intents:
  - id: MaterialController.updateMaterial
    intent: Update a material
    question: How do I change a material's unit of measure or category?
  - id: MaterialController.getMaterial
    intent: Get a material
    question: How do I look up one material by ID?
  - id: MaterialController.deleteManufacturingOrder
    intent: Delete a material's manufacturing order
    question: How do I remove a manufacturing order for a material?
  - id: MaterialController.createMaterial
    intent: Create a material
    question: How do I add a new material to my catalog?
  - id: MaterialController.getAllMaterials
    intent: List materials
    question: Which materials are in my catalog?
  phrasing_ops: 5
  slug: katana-materialcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The NegativeStockLatestMovementController API from Katana — 1 operation(s) for negativestocklatestmovementcontroller.
  name: Katana NegativeStockLatestMovementController API
  phrasing_intents:
  - id: NegativeStockLatestMovementController.getAllNegativeStockLatestMovements
    intent: List recent negative stock movements
    question: Which products have the most recent negative stock movements?
  phrasing_ops: 1
  slug: katana-negativestocklatestmovementcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The OperatorsController API from Katana — 1 operation(s) for operatorscontroller.
  name: Katana OperatorsController API
  phrasing_intents:
  - id: OperatorsController.find
    intent: List operators
    question: Which operators are available in a working area?
  phrasing_ops: 1
  slug: katana-operatorscontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The PoAdditionalCostRowController API from Katana — 2 operation(s) for poadditionalcostrowcontroller.
  name: Katana PoAdditionalCostRowController API
  phrasing_intents:
  - id: PoAdditionalCostRowController.updatePoAdditionalCostRow
    intent: Update a purchase order cost row
    question: How do I change the price on an existing PO cost row?
  - id: PoAdditionalCostRowController.getPoAdditionalCostRow
    intent: Get one purchase order cost row
    question: How do I look up a single additional cost line on a purchase order?
  - id: PoAdditionalCostRowController.deletePoAdditionalCostRow
    intent: Delete a purchase order cost row
    question: How do I remove an additional cost line from a purchase order?
  - id: PoAdditionalCostRowController.createPoAdditionalCostRow
    intent: Add a cost line to a purchase order
    question: How do I add an extra cost line to a purchase order?
  - id: PoAdditionalCostRowController.getPoAdditionalCostRows
    intent: List purchase order cost rows
    question: Which additional cost lines are on a purchase order?
  phrasing_ops: 5
  slug: katana-poadditionalcostrowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The PriceListController API from Katana — 2 operation(s) for pricelistcontroller.
  name: Katana PriceListController API
  phrasing_intents:
  - id: PriceListController.updateById
    intent: Rename or deactivate a price list
    question: How do I rename a price list?
  - id: PriceListController.findById
    intent: Get a price list
    question: How do I look up one price list by id?
  - id: PriceListController.deleteById
    intent: Delete a price list
    question: Can I delete a price list I no longer use?
  - id: PriceListController.create
    intent: Create a price list
    question: How do I create a new price list?
  - id: PriceListController.findAndPaginate
    intent: List price lists
    question: Which price lists exist in my account?
  phrasing_ops: 5
  slug: katana-pricelistcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The PriceListCustomerController API from Katana — 2 operation(s) for pricelistcustomercontroller.
  name: Katana PriceListCustomerController API
  phrasing_intents:
  - id: PriceListCustomerController.updateById
    intent: Update a price list customer
    question: How do I change a customer's price list entry?
  - id: PriceListCustomerController.findById
    intent: Get a price list customer
    question: How do I look up one customer's price list entry?
  - id: PriceListCustomerController.deleteById
    intent: Remove a price list customer
    question: How do I remove a customer from a price list?
  - id: PriceListCustomerController.create
    intent: Add customers to a price list
    question: How do I add several customers to a price list at once?
  - id: PriceListCustomerController.findAndPaginate
    intent: List price list customers
    question: Which customers are on a given price list?
  phrasing_ops: 5
  slug: katana-pricelistcustomercontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The PriceListRowController API from Katana — 2 operation(s) for pricelistrowcontroller.
  name: Katana PriceListRowController API
  phrasing_intents:
  - id: PriceListRowController.updateById
    intent: Update a price list row
    question: How do I change the amount on a price list row?
  - id: PriceListRowController.findById
    intent: Get a price list row
    question: How do I look up one row in a price list?
  - id: PriceListRowController.deleteById
    intent: Delete a price list row
    question: How do I remove a row from a price list?
  - id: PriceListRowController.create
    intent: Add rows to a price list
    question: How do I add several rows to a price list at once?
  - id: PriceListRowController.findAndPaginate
    intent: List price list rows
    question: Which rows belong to a given price list?
  phrasing_ops: 5
  slug: katana-pricelistrowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The ProductController API from Katana — 2 operation(s) for productcontroller.
  name: Katana ProductController API
  phrasing_intents:
  - id: ProductController.updateProduct
    intent: Update a product
    question: How do I change a product's name or unit of measure?
  - id: ProductController.getProduct
    intent: Get a product
    question: How do I look up one product by ID?
  - id: ProductController.deleteProduct
    intent: Delete a product
    question: How do I delete a product?
  - id: ProductController.createProduct
    intent: Create a product
    question: How do I add a new product to the catalog?
  - id: ProductController.getAllProducts
    intent: List products
    question: Which products are in my catalog?
  phrasing_ops: 5
  slug: katana-productcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The ProductOperationsController API from Katana — 3 operation(s) for productoperationscontroller.
  name: Katana ProductOperationsController API
  phrasing_intents:
  - id: ProductOperationsController.reRankOperationRow
    intent: Reorder a product operation row
    question: How do I move a product operation row above another one?
  - id: ProductOperationsController.updateProductOperationRow
    intent: Update a product operation row
    question: How do I change the cost or planned time on an operation row?
  - id: ProductOperationsController.deleteProductOperationRow
    intent: Delete a product operation row
    question: How do I remove a single operation row from a product's operations?
  - id: ProductOperationsController.createProductOperationRows
    intent: Create product operation rows
    question: How do I load operation rows into the product operations table?
  - id: ProductOperationsController.getProductOperationRows
    intent: List a product's operation rows
    question: What operations are defined for a product?
  phrasing_ops: 5
  slug: katana-productoperationscontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The PurchaseOrderAccountingMetadataController API from Katana — 1 operation(s) for purchaseorderaccountingmetadatacontroller.
  name: Katana PurchaseOrderAccountingMetadataController API
  phrasing_intents:
  - id: PurchaseOrderAccountingMetadataController.getAllPurchaseOrderAccountingMetadata
    intent: Get accounting metadata for purchase orders
    question: Which accounting accounts are set up for my purchase orders?
  phrasing_ops: 1
  slug: katana-purchaseorderaccountingmetadatacontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The PurchaseOrderController API from Katana — 2 operation(s) for purchaseordercontroller.
  name: Katana PurchaseOrderController API
  phrasing_intents:
  - id: PurchaseOrderController.updatePurchaseOrder
    intent: Update a purchase order
    question: Can I change the status of an existing purchase order?
  - id: PurchaseOrderController.getPurchaseOrder
    intent: Get a purchase order
    question: What are the details of a purchase order?
  - id: PurchaseOrderController.deletePurchaseOrder
    intent: Delete a purchase order
    question: How do I delete a purchase order?
  - id: PurchaseOrderController.createPurchaseOrder
    intent: Create a purchase order
    question: How do I create a purchase order for a supplier?
  - id: PurchaseOrderController.getPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have been raised?
  phrasing_ops: 5
  slug: katana-purchaseordercontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The PurchaseOrderReceiveController API from Katana — 1 operation(s) for purchaseorderreceivecontroller.
  name: Katana PurchaseOrderReceiveController API
  phrasing_intents:
  - id: PurchaseOrderReceiveController.receivePartially
    intent: Receive a partial shipment of a purchase order
    question: How do I record that only part of a purchase order arrived?
  phrasing_ops: 1
  slug: katana-purchaseorderreceivecontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The PurchaseOrderRecipeRowController API from Katana — 2 operation(s) for purchaseorderreciperowcontroller.
  name: Katana PurchaseOrderRecipeRowController API
  phrasing_intents:
  - id: PurchaseOrderRecipeRowController.updatePurchaseOrderRecipeRow
    intent: Update an outsourced purchase order recipe row
    question: How do I change the planned quantity on an outsourced ingredient row?
  - id: PurchaseOrderRecipeRowController.getPurchaseOrderRecipeRow
    intent: Get one outsourced purchase order recipe row
    question: How do I look up a single outsourced ingredient row on a purchase order?
  - id: PurchaseOrderRecipeRowController.deletePurchaseOrderRecipeRow
    intent: Delete an outsourced purchase order recipe row
    question: How do I remove an ingredient row from an outsourced purchase order?
  - id: PurchaseOrderRecipeRowController.createPurchaseOrderRecipeRow
    intent: Add an ingredient to an outsourced purchase order
    question: How do I add an outsourced ingredient to a purchase order row?
  - id: PurchaseOrderRecipeRowController.getPurchaseOrderRecipeRows
    intent: List outsourced purchase order recipe rows
    question: Which outsourced ingredient rows are on a purchase order?
  phrasing_ops: 5
  slug: katana-purchaseorderreciperowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The PurchaseOrderRowController API from Katana — 2 operation(s) for purchaseorderrowcontroller.
  name: Katana PurchaseOrderRowController API
  phrasing_intents:
  - id: PurchaseOrderRowController.updatePurchaseOrderRow
    intent: Update a purchase order line item
    question: How do I change the quantity or tax rate on a purchase order line?
  - id: PurchaseOrderRowController.getPurchaseOrderRow
    intent: Get one purchase order row
    question: How do I read a single line item on a purchase order?
  - id: PurchaseOrderRowController.deletePurchaseOrderRow
    intent: Delete a purchase order row
    question: How do I remove a line item from a purchase order?
  - id: PurchaseOrderRowController.addPurchaseOrderRow
    intent: Add a line item to a purchase order
    question: How do I add a new line item to a purchase order?
  - id: PurchaseOrderRowController.getPurchaseOrderRows
    intent: List purchase order line items
    question: Which line items are on a purchase order?
  phrasing_ops: 5
  slug: katana-purchaseorderrowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The RecipeController API from Katana — 2 operation(s) for recipecontroller.
  name: Katana RecipeController API
  phrasing_intents:
  - id: RecipeController.deleteRecipeById
    intent: Delete a recipe
    question: How do I delete a recipe by its ID?
  - id: RecipeController.createRecipeRow
    intent: Add recipe rows to a recipe
    question: Can I append a batch of rows to an existing recipe?
  - id: RecipeController.getAllRecipes
    intent: List recipes
    question: Which recipes are in the recipe book?
  phrasing_ops: 3
  slug: katana-recipecontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The RecipeRowController API from Katana — 1 operation(s) for reciperowcontroller.
  name: Katana RecipeRowController API
  phrasing_intents:
  - id: RecipeRowController.updateRecipeRow
    intent: Update an ingredient row in a recipe
    question: How do I change the quantity of an ingredient in a recipe?
  - id: RecipeRowController.deleteRecipeRow
    intent: Delete an ingredient row from a recipe
    question: How do I remove an ingredient from a recipe?
  phrasing_ops: 2
  slug: katana-reciperowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SalesOrderAccountingMetadataController API from Katana — 1 operation(s) for salesorderaccountingmetadatacontroller.
  name: Katana SalesOrderAccountingMetadataController API
  phrasing_intents:
  - id: SalesOrderAccountingMetadataController.getAllSalesOrderAccountingMetadata
    intent: List sales order accounting metadata
    question: Which accounts are set up for sales order accounting?
  phrasing_ops: 1
  slug: katana-salesorderaccountingmetadatacontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SalesOrderAddressController API from Katana — 2 operation(s) for salesorderaddresscontroller.
  name: Katana SalesOrderAddressController API
  phrasing_intents:
  - id: SalesOrderAddressController.updateById
    intent: Update a sales order address
    question: Can I change the city on a customer's shipping address?
  - id: SalesOrderAddressController.deleteById
    intent: Delete a sales order address
    question: How do I remove a billing or shipping address from a sales order?
  - id: SalesOrderAddressController.createAddress
    intent: Add an address to a sales order
    question: How do I add a billing address to a sales order?
  - id: SalesOrderAddressController.getAllSalesOrderAddresses
    intent: List sales order addresses
    question: Which addresses are on file for a sales order?
  phrasing_ops: 4
  slug: katana-salesorderaddresscontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SalesOrderController API from Katana — 4 operation(s) for salesordercontroller.
  name: Katana SalesOrderController API
  phrasing_intents:
  - id: SalesOrderController.searchSalesOrders
    intent: Search sales orders
    question: How do I find sales orders matching a filter?
  - id: SalesOrderController.getReturnableItems
    intent: List items a sales order can be returned
    question: Which items on a sales order can still be returned?
  - id: SalesOrderController.updateSalesOrder
    intent: Update a sales order
    question: Can I change the tracking number on a sales order?
  - id: SalesOrderController.getSalesOrder
    intent: Get a sales order
    question: What are the details of a specific sales order?
  - id: SalesOrderController.deleteSalesOrder
    intent: Delete a sales order
    question: How do I delete a sales order?
  - id: SalesOrderController.createSalesOrder
    intent: Create a sales order
    question: How do I create a new sales order for a customer?
  - id: SalesOrderController.getAllSalesOrders
    intent: List sales orders
    question: How do I list all my sales orders?
  phrasing_ops: 7
  slug: katana-salesordercontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SalesOrderFulfillmentController API from Katana — 2 operation(s) for salesorderfulfillmentcontroller.
  name: Katana SalesOrderFulfillmentController API
  phrasing_intents:
  - id: SalesOrderFulfillmentController.updateSalesOrderFulfillment
    intent: Update a sales order fulfillment
    question: How do I change the tracking number on a fulfilled order?
  - id: SalesOrderFulfillmentController.getSalesOrderFulfillment
    intent: Get a sales order fulfillment
    question: What status and tracking details are on a sales order fulfillment?
  - id: SalesOrderFulfillmentController.deleteSalesOrderFulfillment
    intent: Delete a sales order fulfillment
    question: How do I remove a fulfilled order from a sales order?
  - id: SalesOrderFulfillmentController.createSalesOrderFulfillment
    intent: Create a sales order fulfillment
    question: How do I record that a sales order has been packed and shipped?
  - id: SalesOrderFulfillmentController.getAllSalesOrderFulfillments
    intent: List sales order fulfillments
    question: Which fulfilled orders shipped on a given date?
  phrasing_ops: 5
  slug: katana-salesorderfulfillmentcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SalesOrderRowController API from Katana — 3 operation(s) for salesorderrowcontroller.
  name: Katana SalesOrderRowController API
  phrasing_intents:
  - id: SalesOrderRowController.searchSalesOrderRows
    intent: Search sales order rows
    question: How do I find sales order lines matching a filter?
  - id: SalesOrderRowController.updateSalesOrderRow
    intent: Update a sales order row
    question: How do I change the quantity on a sales order line?
  - id: SalesOrderRowController.findById
    intent: Get a sales order row
    question: How do I look up one line item on a sales order?
  - id: SalesOrderRowController.deleteSalesOrderRow
    intent: Delete a sales order row
    question: How do I remove a line item from a sales order?
  - id: SalesOrderRowController.createSalesOrderRow
    intent: Add a line item to a sales order
    question: How do I add a product line to a sales order?
  - id: SalesOrderRowController.findAllSalesOrders
    intent: List sales order rows
    question: What line items are on all my sales orders?
  phrasing_ops: 6
  slug: katana-salesorderrowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SalesOrderShippingFeeController API from Katana — 2 operation(s) for salesordershippingfeecontroller.
  name: Katana SalesOrderShippingFeeController API
  phrasing_intents:
  - id: SalesOrderShippingFeeController.updateShippingFee
    intent: Update a sales order shipping fee
    question: Can I change the amount of an existing shipping fee?
  - id: SalesOrderShippingFeeController.getShippingFee
    intent: Get a sales order shipping fee
    question: What is the amount and tax rate of a shipping fee on a sales order?
  - id: SalesOrderShippingFeeController.deleteShippingFee
    intent: Delete a sales order shipping fee
    question: How do I remove a shipping fee from a sales order?
  - id: SalesOrderShippingFeeController.addShippingFee
    intent: Add a shipping fee to a sales order
    question: How do I add a shipping fee to a sales order?
  - id: SalesOrderShippingFeeController.getAllShippingFees
    intent: List sales order shipping fees
    question: Which shipping fees have been added to a sales order?
  phrasing_ops: 5
  slug: katana-salesordershippingfeecontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SalesReturnRowController API from Katana — 3 operation(s) for salesreturnrowcontroller.
  name: Katana SalesReturnRowController API
  phrasing_intents:
  - id: SalesReturnRowController.getUnassignedBatchTransactions
    intent: List batch transactions not assigned to a return row
    question: Which batch transactions are still unassigned to a sales return row?
  - id: SalesReturnRowController.updateById
    intent: Update a sales return row
    question: Can I change the quantity of a return row?
  - id: SalesReturnRowController.getById
    intent: Get a sales return row
    question: What quantity and restock location does a sales return row have?
  - id: SalesReturnRowController.deleteById
    intent: Delete a sales return row
    question: Can I remove a sales return row?
  - id: SalesReturnRowController.create
    intent: Add a returned item to a sales return
    question: How do I record a returned product on a sales return?
  - id: SalesReturnRowController.findAndPaginate
    intent: List sales return rows
    question: Which products were returned in a given date range?
  phrasing_ops: 6
  slug: katana-salesreturnrowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SalesReturnsController API from Katana — 3 operation(s) for salesreturnscontroller.
  name: Katana SalesReturnsController API
  phrasing_intents:
  - id: SalesReturnsController.getReturnReasons
    intent: List return reasons for sales returns
    question: What reasons can I give when a customer returns an order?
  - id: SalesReturnsController.updateById
    intent: Update a sales return
    question: Can I change the tracking number on an existing return?
  - id: SalesReturnsController.findById
    intent: Get a sales return
    question: How do I look up one sales return by ID?
  - id: SalesReturnsController.deleteById
    intent: Delete a sales return
    question: Can I delete a sales return I created by mistake?
  - id: SalesReturnsController.create
    intent: Create a sales return
    question: How do I record a customer return for a sales order?
  - id: SalesReturnsController.findAndPaginate
    intent: List sales returns
    question: Which returns have been processed for a given order number?
  phrasing_ops: 6
  slug: katana-salesreturnscontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SerialNumberController API from Katana — 2 operation(s) for serialnumbercontroller.
  name: Katana SerialNumberController API
  phrasing_intents:
  - id: SerialNumberController.list
    intent: List serial number stock
    question: Which serial numbers are currently in stock?
  - id: SerialNumberController.addSerialNumbersToEntity
    intent: Add serial numbers to an entity
    question: How do I assign new serial numbers to a product or order?
  - id: SerialNumberController.find
    intent: Find serial numbers on an entity
    question: How do I find the serial numbers assigned to a product or order?
  - id: SerialNumberController.deleteFromEntity
    intent: Remove serial numbers from an entity
    question: How do I remove serial numbers from a product or order?
  phrasing_ops: 4
  slug: katana-serialnumbercontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SerialNumberStockController API from Katana — 1 operation(s) for serialnumberstockcontroller.
  name: Katana SerialNumberStockController API
  phrasing_intents:
  - id: SerialNumberStockController.list
    intent: List serial number stock
    question: What serial number stock is available for my products?
  phrasing_ops: 1
  slug: katana-serialnumberstockcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The ServiceController API from Katana — 2 operation(s) for servicecontroller.
  name: Katana ServiceController API
  phrasing_intents:
  - id: ServiceController.updateService
    intent: Update a service
    question: How do I change the price or category of a service?
  - id: ServiceController.getService
    intent: Get a service
    question: How do I look up one service by id?
  - id: ServiceController.deleteService
    intent: Delete a service
    question: How do I delete a service?
  - id: ServiceController.createService
    intent: Create a service
    question: How do I add a new service with variants?
  - id: ServiceController.getAllServices
    intent: List services
    question: Which services are in my catalog?
  phrasing_ops: 5
  slug: katana-servicecontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The StockAdjustmentController API from Katana — 2 operation(s) for stockadjustmentcontroller.
  name: Katana StockAdjustmentController API
  phrasing_intents:
  - id: StockAdjustmentController.updateStockAdjustment
    intent: Update a stock adjustment
    question: Can I change the reason on a stock adjustment I already posted?
  - id: StockAdjustmentController.deleteStockAdjustment
    intent: Delete a stock adjustment
    question: Can I delete a stock adjustment I recorded by mistake?
  - id: StockAdjustmentController.createStockAdjustment
    intent: Record a stock adjustment
    question: How do I record a stock adjustment for a location?
  - id: StockAdjustmentController.findStockAdjustments
    intent: List stock adjustments
    question: Which stock adjustments exist at a location?
  phrasing_ops: 4
  slug: katana-stockadjustmentcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The StocktakeController API from Katana — 2 operation(s) for stocktakecontroller.
  name: Katana StocktakeController API
  phrasing_intents:
  - id: StocktakeController.updateById
    intent: Update a stocktake
    question: Can I change the status of an existing stocktake?
  - id: StocktakeController.deleteById
    intent: Delete a stocktake
    question: How do I delete a stocktake record?
  - id: StocktakeController.createStocktake
    intent: Create a stocktake
    question: How do I start a new stocktake at a location?
  - id: StocktakeController.findStocktakes
    intent: Find stocktakes
    question: Which stocktakes exist at a location?
  phrasing_ops: 4
  slug: katana-stocktakecontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The StocktakeRowController API from Katana — 2 operation(s) for stocktakerowcontroller.
  name: Katana StocktakeRowController API
  phrasing_intents:
  - id: StocktakeRowController.updateById
    intent: Update a stocktake row
    question: How do I correct the counted quantity on a stocktake row?
  - id: StocktakeRowController.deleteById
    intent: Delete a stocktake row
    question: How do I remove a counted item from a stocktake?
  - id: StocktakeRowController.createStocktakeRows
    intent: Add stocktake rows to a stocktake
    question: How do I add several counted items to a stocktake at once?
  - id: StocktakeRowController.findStocktakeRows
    intent: List stocktake rows
    question: Which items were counted in a stocktake?
  phrasing_ops: 4
  slug: katana-stocktakerowcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The StockTransferController API from Katana — 3 operation(s) for stocktransfercontroller.
  name: Katana StockTransferController API
  phrasing_intents:
  - id: StockTransferController.updateStockTransferStatus
    intent: Change a stock transfer's status
    question: How do I mark a stock transfer as received or cancelled?
  - id: StockTransferController.updateStockTransfer
    intent: Update a stock transfer
    question: How do I set the expected arrival date on a stock transfer?
  - id: StockTransferController.deleteStockTransfer
    intent: Delete a stock transfer
    question: How do I delete a stock transfer I no longer need?
  - id: StockTransferController.createStockTransfer
    intent: Create a stock transfer
    question: How do I move stock from one location to another?
  - id: StockTransferController.findStockTransfers
    intent: List stock transfers
    question: Which stock transfers were sent from a given location?
  phrasing_ops: 5
  slug: katana-stocktransfercontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SupplierAddressController API from Katana — 2 operation(s) for supplieraddresscontroller.
  name: Katana SupplierAddressController API
  phrasing_intents:
  - id: SupplierAddressController.updateSupplierAddress
    intent: Update a supplier address
    question: Can I change the city or zip on a supplier's address?
  - id: SupplierAddressController.deleteSupplierAddress
    intent: Delete a supplier address
    question: How do I remove a supplier's address from the database?
  - id: SupplierAddressController.createSupplierAddress
    intent: Add a supplier address
    question: How do I add a new shipping address for a supplier?
  - id: SupplierAddressController.getAllSupplierAddresses
    intent: List supplier addresses
    question: Which addresses are on file for my suppliers?
  phrasing_ops: 4
  slug: katana-supplieraddresscontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The SupplierController API from Katana — 2 operation(s) for suppliercontroller.
  name: Katana SupplierController API
  phrasing_intents:
  - id: SupplierController.updateSupplier
    intent: Update a supplier
    question: How do I change a supplier's email or phone number?
  - id: SupplierController.deleteSupplier
    intent: Delete a supplier
    question: How do I remove a supplier from my supplier list?
  - id: SupplierController.createSupplier
    intent: Create a supplier
    question: How do I add a new supplier to my list?
  - id: SupplierController.getAllSuppliers
    intent: List suppliers
    question: Which suppliers are in my supplier list?
  phrasing_ops: 4
  slug: katana-suppliercontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The TaxRateController API from Katana — 1 operation(s) for taxratecontroller.
  name: Katana TaxRateController API
  phrasing_intents:
  - id: TaxRateController.createTaxRate
    intent: Create a tax rate
    question: How do I add a new sales tax rate?
  - id: TaxRateController.getAllTaxRates
    intent: List tax rates
    question: What sales tax rates are set up?
  phrasing_ops: 2
  slug: katana-taxratecontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The UnlinkVariantBinLocationController API from Katana — 1 operation(s) for unlinkvariantbinlocationcontroller.
  name: Katana UnlinkVariantBinLocationController API
  phrasing_intents:
  - id: UnlinkVariantBinLocationController.unlinkBinLocations
    intent: Unlink bin locations from a variant
    question: How do I remove bin locations from a product variant?
  phrasing_ops: 1
  slug: katana-unlinkvariantbinlocationcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The VariantBinLocationController API from Katana — 1 operation(s) for variantbinlocationcontroller.
  name: Katana VariantBinLocationController API
  phrasing_intents:
  - id: VariantBinLocationController.bulkUpsertVariantBinLocations
    intent: Set many variant bin locations at once
    question: How do I bulk update the bin locations for several variants?
  phrasing_ops: 1
  slug: katana-variantbinlocationcontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The WebhookLogsController API from Katana — 1 operation(s) for webhooklogscontroller.
  name: Katana WebhookLogsController API
  phrasing_intents:
  - id: WebhookLogsController.exportWebhookLogs
    intent: Export webhook delivery logs
    question: How do I export the logs of webhooks sent to my endpoint?
  phrasing_ops: 1
  slug: katana-webhooklogscontroller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The Customer Controller API from Katana, for customer controller.
  name: Katana Customer Controller API
  phrasing_intents:
  - id: CustomerController.updateVariant
    intent: Update a customer's details
    question: How do I change a customer's name, email or phone?
  - id: CustomerController.deleteCustomer
    intent: Delete a customer
    question: How do I permanently remove a customer from Katana?
  - id: CustomerController.createCustomer
    intent: Create a customer
    question: How do I add a new customer to Katana?
  - id: CustomerController.getAllCustomers
    intent: List customers
    question: Which customers are in my Katana account?
  phrasing_ops: 4
  slug: katana-customer-controller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The Factory Controller API from Katana, for factory controller.
  name: Katana Factory Controller API
  phrasing_intents:
  - id: FactoryController.getFactory
    intent: Get the factory controller
    question: What does the factory controller report about the factory?
  phrasing_ops: 1
  slug: katana-factory-controller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The Location Controller API from Katana, for location controller.
  name: Katana Location Controller API
  phrasing_intents:
  - id: LocationController.getLocation
    intent: Get one location
    question: How do I look up a single location by ID?
  - id: LocationController.getAllLocations
    intent: List locations
    question: Which locations are set up in Katana?
  phrasing_ops: 2
  slug: katana-location-controller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The Users Controller API from Katana, for users controller.
  name: Katana Users Controller API
  phrasing_intents:
  - id: UsersController.getUserInfo
    intent: Get a user's profile
    question: What does the Katana user info endpoint return for a single user?
  - id: UsersController.getAllUsers
    intent: List all users
    question: How do I list every user in the Katana system?
  phrasing_ops: 2
  slug: katana-users-controller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The Variant Controller API from Katana, for variant controller.
  name: Katana Variant Controller API
  phrasing_intents:
  - id: VariantController.updateVariant
    intent: Update a variant
    question: How do I change a variant's sales price?
  - id: VariantController.getVariant
    intent: Get a variant
    question: What sales and purchase prices does a variant have?
  - id: VariantController.deleteManufacturingOrder
    intent: Delete a variant's manufacturing order
    question: How do I remove a manufacturing order from a variant?
  - id: VariantController.createVariant
    intent: Create a variant
    question: How do I add a new variant to a product?
  - id: VariantController.getAllVariants
    intent: List variants
    question: Which variants have a given SKU?
  phrasing_ops: 5
  slug: katana-variant-controller-api
- baseURL: https://api.katanamrp.com/v1
  baseurl_source: declared
  description: The webhook controller API from Katana, for webhook controller.
  name: Katana webhook controller API
  phrasing_intents:
  - id: WebhookController.updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: WebhookController.getWebhook
    intent: Get a webhook
    question: What URL and events does a webhook subscribe to?
  - id: WebhookController.deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: WebhookController.createWebhook
    intent: Create a webhook
    question: How do I start receiving webhooks for new events?
  - id: WebhookController.getAllWebhooks
    intent: List webhooks
    question: Which webhooks are set up on my account?
  phrasing_ops: 5
  slug: katana-webhook-controller-api
artifact_total: 241
asyncapis:
- description: ''
  name: Katana Webhooks
  slug: katana-webhooks
collections:
- collection_type: open
  name: katana-api-gateway AdditionalCostController API
  slug: open-katana-additionalcostcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController BatchController API
  slug: open-katana-batchcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController BatchStockController API
  slug: open-katana-batchstockcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController BinInventoryController API
  slug: open-katana-bininventorycontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController BinLocationController API
  slug: open-katana-binlocationcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController BinTransferController API
  slug: open-katana-bintransfercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController BinTransferRowController API
  slug: open-katana-bintransferrowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController BomRowController API
  slug: open-katana-bomrowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController CustomerAddressController API
  slug: open-katana-customeraddresscontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController CustomerController API
  slug: open-katana-customercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController CustomFieldDefinitionController API
  slug: open-katana-customfielddefinitioncontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController CustomSalesOrderController API
  slug: open-katana-customsalesordercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController DemandForecastController API
  slug: open-katana-demandforecastcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController FactoryController API
  slug: open-katana-factorycontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController InventoryController API
  slug: open-katana-inventorycontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController InventorySafetyStockLevelController API
  slug: open-katana-inventorysafetystocklevelcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController ItemsCustomFieldsCollectionController API
  slug: open-katana-itemscustomfieldscollectioncontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController LocationController API
  slug: open-katana-locationcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController MakeToOrderMOController API
  slug: open-katana-maketoordermocontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController ManufacturingOrderController API
  slug: open-katana-manufacturingordercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController ManufacturingOrderOperationRowController API
  slug: open-katana-manufacturingorderoperationrowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController ManufacturingOrderProductionController API
  slug: open-katana-manufacturingorderproductioncontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController ManufacturingOrderProductionIngredientController API
  slug: open-katana-manufacturingorderproductioningredientcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController ManufacturingOrderRecipeRowController API
  slug: open-katana-manufacturingorderreciperowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController MaterialController API
  slug: open-katana-materialcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController NegativeStockLatestMovementController API
  slug: open-katana-negativestocklatestmovementcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController OperatorsController API
  slug: open-katana-operatorscontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController PoAdditionalCostRowController API
  slug: open-katana-poadditionalcostrowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController PriceListController API
  slug: open-katana-pricelistcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController PriceListCustomerController API
  slug: open-katana-pricelistcustomercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController PriceListRowController API
  slug: open-katana-pricelistrowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController ProductController API
  slug: open-katana-productcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController ProductOperationsController API
  slug: open-katana-productoperationscontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController PurchaseOrderAccountingMetadataController API
  slug: open-katana-purchaseorderaccountingmetadatacontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController PurchaseOrderController API
  slug: open-katana-purchaseordercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController PurchaseOrderReceiveController API
  slug: open-katana-purchaseorderreceivecontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController PurchaseOrderRecipeRowController API
  slug: open-katana-purchaseorderreciperowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController PurchaseOrderRowController API
  slug: open-katana-purchaseorderrowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController RecipeController API
  slug: open-katana-recipecontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController RecipeRowController API
  slug: open-katana-reciperowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SalesOrderAccountingMetadataController API
  slug: open-katana-salesorderaccountingmetadatacontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SalesOrderAddressController API
  slug: open-katana-salesorderaddresscontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SalesOrderController API
  slug: open-katana-salesordercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SalesOrderFulfillmentController API
  slug: open-katana-salesorderfulfillmentcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SalesOrderRowController API
  slug: open-katana-salesorderrowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SalesOrderShippingFeeController API
  slug: open-katana-salesordershippingfeecontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SalesReturnRowController API
  slug: open-katana-salesreturnrowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SalesReturnsController API
  slug: open-katana-salesreturnscontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SerialNumberController API
  slug: open-katana-serialnumbercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SerialNumberStockController API
  slug: open-katana-serialnumberstockcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController ServiceController API
  slug: open-katana-servicecontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController StockAdjustmentController API
  slug: open-katana-stockadjustmentcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController StocktakeController API
  slug: open-katana-stocktakecontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController StocktakeRowController API
  slug: open-katana-stocktakerowcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController StockTransferController API
  slug: open-katana-stocktransfercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SupplierAddressController API
  slug: open-katana-supplieraddresscontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController SupplierController API
  slug: open-katana-suppliercontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController TaxRateController API
  slug: open-katana-taxratecontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController UnlinkVariantBinLocationController API
  slug: open-katana-unlinkvariantbinlocationcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController UsersController API
  slug: open-katana-userscontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController VariantBinLocationController API
  slug: open-katana-variantbinlocationcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController VariantController API
  slug: open-katana-variantcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController WebhookController API
  slug: open-katana-webhookcontroller-api
- collection_type: open
  name: katana-api-gateway AdditionalCostController WebhookLogsController API
  slug: open-katana-webhooklogscontroller-api
common:
- group: commercial
  href: https://artifacts.apis.io/katana/finops/katana-finops.yml
  title: ''
  type: FinOps
  url: finops/katana-finops.yml
- group: design
  href: https://artifacts.apis.io/katana/rules/katana-rules.yml
  title: ''
  type: Spectral
  url: rules/katana-rules.yml
- group: design
  href: https://artifacts.apis.io/katana/json-ld/katana-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/katana-context.jsonld
- group: design
  href: https://artifacts.apis.io/katana/vocabulary/katana-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/katana-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/katana/security/katana-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/katana-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/katana/hosts/katana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/katana-hosts.yml
- group: build
  href: https://artifacts.apis.io/katana/integrations/katana-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/katana-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/katana/vendors/katana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/katana-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://katanamrp.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/katana/security/katana-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/katana-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/katana/plans/katana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/katana-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/katana/capabilities/katana-capability-edges.yml
  title: Katana Business Capability Map
  type: CapabilityMap
  url: capabilities/katana-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.katanamrp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.katanamrp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.katanamrp.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.katanamrp.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.katanamrp.com/en/
- group: company
  title: ''
  type: Blog
  url: https://katanamrp.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://katanamrp.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://katanamrp.com/talk-to-sales/
- group: start
  title: ''
  type: Login
  url: https://factory.katanamrp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://katanamrp.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://katanamrp.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.katanamrp.com
- group: operate
  href: https://artifacts.apis.io/katana/changelog/katana-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/katana-changelog.yml
- group: auth
  href: https://artifacts.apis.io/katana/authentication/katana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/katana-authentication.yml
- group: design
  href: https://artifacts.apis.io/katana/conventions/katana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/katana-conventions.yml
- group: operate
  href: https://artifacts.apis.io/katana/rate-limits/katana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/katana-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/katana/errors/katana-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/katana-error-codes.yml
- group: design
  href: https://artifacts.apis.io/katana/lifecycle/katana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/katana-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/katana/asyncapi/katana-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/katana-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/katana/mcp/katana-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/katana-mcp.yml
- group: agent
  href: https://artifacts.apis.io/katana/llms/katana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/katana-llms.txt
- group: other
  href: https://artifacts.apis.io/katana/overlays/katana-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/katana-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/katana/conformance/katana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/katana-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://katanamrp.com/security/
- group: auth
  href: https://artifacts.apis.io/katana/security/katana-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/katana-trust-center.yml
- group: design
  href: https://artifacts.apis.io/katana/data-model/katana-data-model.yml
  title: ''
  type: DataModel
  url: data-model/katana-data-model.yml
- group: agent
  href: https://artifacts.apis.io/katana/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/katana/agentic-access/katana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/katana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/katana/security/katana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/katana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://katanamrp.com
- group: commercial
  href: https://artifacts.apis.io/katana/terms/katana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/katana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/katana/privacy/katana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/katana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/katana/compliance/katana-compliance.yml
  title: ''
  type: Attestations
  url: compliance/katana-compliance.yml
- group: other
  href: https://artifacts.apis.io/katana/eligibility/katana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/katana-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/katana/ai-preferences/katana-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/katana-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/katana/data-license/katana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/katana-data-license.yml
created: '2026-07-17'
description: Katana is a cloud manufacturing ERP and inventory management platform for product businesses. It gives makers and small-to-midsize manufacturers real-time inventory control across multiple locations and sales channels, production and manufacturing-order planning, purchasing and demand forecasting, warehouse and bin management with barcode workflows, and lot/ serial-number traceability. Katana connects to Shopify, Amazon, QuickBooks Online, Xero, WooCommerce, BigCommerce, HubSpot and 50+ other tools, and exposes a full REST API (documented with OpenAPI 3.0) plus HMAC-signed webhooks so integrators can sync sales orders, purchase orders, manufacturing orders, products, variants, materials and stock programmatically. Added to the API Evangelist network as a portfolio company of Northzone and enriched from its public developer surface.
finops:
- has_sources: true
  method: derived
  name: Katana Finops
  primary_unit: add-on
  service_category: ''
  slug: katana-finops
  template: false
image: https://katanamrp.com
json_schemas:
- name: AddSerialNumbersToEntityDto
  property_count: 3
  slug: katana-add-serial-numbers-to-entity-dto
- name: AddShippingFeeDto
  property_count: 4
  slug: katana-add-shipping-fee-dto
- name: BinLocationCreateDto
  property_count: 2
  slug: katana-bin-location-create-dto
- name: BinLocationUpdateDto
  property_count: 1
  slug: katana-bin-location-update-dto
- name: BomRowCreateDto
  property_count: 5
  slug: katana-bom-row-create-dto
- name: BomRowUpdateDto
  property_count: 3
  slug: katana-bom-row-update-dto
- name: CompletePartiallyMoDto
  property_count: 9
  slug: katana-complete-partially-mo-dto
- name: CreateBatchDto
  property_count: 5
  slug: katana-create-batch-dto
- name: CreateBinTransferDto
  property_count: 5
  slug: katana-create-bin-transfer-dto
- name: CreateBinTransferRowDto
  property_count: 6
  slug: katana-create-bin-transfer-row-dto
- name: CreateBomRowsBatchDto
  property_count: 1
  slug: katana-create-bom-rows-batch-dto
- name: CreateCustomFieldDefinitionDto
  property_count: 6
  slug: katana-create-custom-field-definition-dto
- name: CreateCustomerDto
  property_count: 12
  slug: katana-create-customer-dto
- name: CreateMakeToOrderManufacturingOrderDto
  property_count: 2
  slug: katana-create-make-to-order-manufacturing-order-dto
- name: CreateManufacturingOrderDto
  property_count: 11
  slug: katana-create-manufacturing-order-dto
- name: CreateManufacturingOrderOperationRowDto
  property_count: 12
  slug: katana-create-manufacturing-order-operation-row-dto
- name: CreateManufacturingOrderRecipeRowDto
  property_count: 7
  slug: katana-create-manufacturing-order-recipe-row-dto
- name: CreateMaterialDto
  property_count: 12
  slug: katana-create-material-dto
- name: CreatePoAdditionalCostRowDto
  property_count: 5
  slug: katana-create-po-additional-cost-row-dto
- name: CreatePriceListCustomersDto
  property_count: 2
  slug: katana-create-price-list-customers-dto
- name: CreatePriceListRowsDto
  property_count: 2
  slug: katana-create-price-list-rows-dto
- name: CreateProductDto
  property_count: 17
  slug: katana-create-product-dto
- name: CreatePurchaseOrderDto
  property_count: 11
  slug: katana-create-purchase-order-dto
- name: CreatePurchaseOrderRecipeRowDto
  property_count: 5
  slug: katana-create-purchase-order-recipe-row-dto
- name: CreatePurchaseOrderRowWithPurchaseOrderIdDto
  property_count: 12
  slug: katana-create-purchase-order-row-with-purchase-order-id-dto
- name: CreateSalesOrderAddressDto
  property_count: 12
  slug: katana-create-sales-order-address-dto
- name: CreateSalesOrderDto
  property_count: 17
  slug: katana-create-sales-order-dto
- name: CreateSalesOrderFulfillmentDto
  property_count: 10
  slug: katana-create-sales-order-fulfillment-dto
- name: CreateSalesOrderRowWithSalesOrderIdDto
  property_count: 9
  slug: katana-create-sales-order-row-with-sales-order-id-dto
- name: CreateSalesReturnDto
  property_count: 9
  slug: katana-create-sales-return-dto
- name: CreateServiceDto
  property_count: 7
  slug: katana-create-service-dto
- name: CreateStockAdjustmentDto
  property_count: 6
  slug: katana-create-stock-adjustment-dto
- name: CreateStockTransferDto
  property_count: 8
  slug: katana-create-stock-transfer-dto
- name: CreateStocktakeDto
  property_count: 7
  slug: katana-create-stocktake-dto
- name: CreateStocktakeRowsDto
  property_count: 2
  slug: katana-create-stocktake-rows-dto
- name: CreateTaxRateDto
  property_count: 2
  slug: katana-create-tax-rate-dto
- name: CreateVariantDto
  property_count: 12
  slug: katana-create-variant-dto
- name: CreateWebhookDto
  property_count: 4
  slug: katana-create-webhook-dto
- name: CustomerAddressCreateDto
  property_count: 12
  slug: katana-customer-address-create-dto
- name: CustomerAddressUpdateDto
  property_count: 10
  slug: katana-customer-address-update-dto
- name: CustomerUpdateDto
  property_count: 12
  slug: katana-customer-update-dto
- name: DeleteSerialNumberDto
  property_count: 3
  slug: katana-delete-serial-number-dto
- name: DemandForecastClearDto
  property_count: 3
  slug: katana-demand-forecast-clear-dto
- name: DemandForecastUpdateDto
  property_count: 3
  slug: katana-demand-forecast-update-dto
- name: MaterialUpdateDto
  property_count: 12
  slug: katana-material-update-dto
- name: PatchPriceListRowDto
  property_count: 3
  slug: katana-patch-price-list-row-dto
- name: PriceListCreateDto
  property_count: 1
  slug: katana-price-list-create-dto
- name: PriceListPatchDto
  property_count: 2
  slug: katana-price-list-patch-dto
- name: ProductOperationCreateDto
  property_count: 2
  slug: katana-product-operation-create-dto
- name: ProductOperationRowRankDto
  property_count: 3
  slug: katana-product-operation-row-rank-dto
- name: ProductOperationRowUpdateDto
  property_count: 9
  slug: katana-product-operation-row-update-dto
- name: ProductUpdateDto
  property_count: 17
  slug: katana-product-update-dto
- name: PurchaseOrderRowReceiveDto
  property_count: 5
  slug: katana-purchase-order-row-receive-dto
- name: RecipeRowCreateManyDto
  property_count: 2
  slug: katana-recipe-row-create-many-dto
- name: RecipeRowUpdateDto
  property_count: 3
  slug: katana-recipe-row-update-dto
- name: RerankManufacturingOrderDto
  property_count: 2
  slug: katana-rerank-manufacturing-order-dto
- name: RerankSalesOrderDto
  property_count: 2
  slug: katana-rerank-sales-order-dto
- name: SalesReturnPatchDto
  property_count: 10
  slug: katana-sales-return-patch-dto
- name: SalesReturnRowCreateDto
  property_count: 6
  slug: katana-sales-return-row-create-dto
- name: SalesReturnRowPatchDto
  property_count: 4
  slug: katana-sales-return-row-patch-dto
- name: SearchSalesOrderRowsDto
  property_count: 1
  slug: katana-search-sales-order-rows-dto
- name: SearchSalesOrdersDto
  property_count: 1
  slug: katana-search-sales-orders-dto
- name: SupplierAddressCreateDto
  property_count: 7
  slug: katana-supplier-address-create-dto
- name: SupplierAddressPatchDto
  property_count: 6
  slug: katana-supplier-address-patch-dto
- name: SupplierCreateDto
  property_count: 6
  slug: katana-supplier-create-dto
- name: SupplierUpdateDto
  property_count: 5
  slug: katana-supplier-update-dto
- name: UnlinkBinLocationDto
  property_count: 2
  slug: katana-unlink-bin-location-dto
- name: UnlinkManufacturingOrderDto
  property_count: 1
  slug: katana-unlink-manufacturing-order-dto
- name: UpdateBatchDto
  property_count: 4
  slug: katana-update-batch-dto
- name: UpdateBinTransferDto
  property_count: 6
  slug: katana-update-bin-transfer-dto
- name: UpdateBinTransferRowDto
  property_count: 5
  slug: katana-update-bin-transfer-row-dto
- name: UpdateBinTransferStatusDto
  property_count: 1
  slug: katana-update-bin-transfer-status-dto
- name: UpdateCustomFieldDefinitionDto
  property_count: 3
  slug: katana-update-custom-field-definition-dto
- name: UpdateManufacturingOrderDto
  property_count: 12
  slug: katana-update-manufacturing-order-dto
- name: UpdateManufacturingOrderOperationRowDto
  property_count: 13
  slug: katana-update-manufacturing-order-operation-row-dto
- name: UpdateManufacturingOrderProductionDto
  property_count: 1
  slug: katana-update-manufacturing-order-production-dto
- name: UpdateManufacturingOrderProductionIngredientDto
  property_count: 2
  slug: katana-update-manufacturing-order-production-ingredient-dto
- name: UpdateManufacturingOrderRecipeRowDto
  property_count: 6
  slug: katana-update-manufacturing-order-recipe-row-dto
- name: UpdatePoAdditionalCostRowDto
  property_count: 4
  slug: katana-update-po-additional-cost-row-dto
- name: UpdatePriceListCustomerDto
  property_count: 1
  slug: katana-update-price-list-customer-dto
- name: UpdatePurchaseOrderDto
  property_count: 9
  slug: katana-update-purchase-order-dto
- name: UpdatePurchaseOrderRecipeRowDto
  property_count: 4
  slug: katana-update-purchase-order-recipe-row-dto
- name: UpdatePurchaseOrderRowDto
  property_count: 11
  slug: katana-update-purchase-order-row-dto
- name: UpdateSalesOrderAddressDto
  property_count: 10
  slug: katana-update-sales-order-address-dto
- name: UpdateSalesOrderDto
  property_count: 15
  slug: katana-update-sales-order-dto
- name: UpdateSalesOrderFulfillmentDto
  property_count: 9
  slug: katana-update-sales-order-fulfillment-dto
- name: UpdateSalesOrderRowDto
  property_count: 11
  slug: katana-update-sales-order-row-dto
- name: UpdateServiceDto
  property_count: 11
  slug: katana-update-service-dto
- name: UpdateShippingFeeDto
  property_count: 3
  slug: katana-update-shipping-fee-dto
- name: UpdateStockAdjustmentDto
  property_count: 5
  slug: katana-update-stock-adjustment-dto
- name: UpdateStockTransferDto
  property_count: 5
  slug: katana-update-stock-transfer-dto
- name: UpdateStockTransferStatusDto
  property_count: 1
  slug: katana-update-stock-transfer-status-dto
- name: UpdateStocktakeDto
  property_count: 8
  slug: katana-update-stocktake-dto
- name: UpdateStocktakeRowDto
  property_count: 5
  slug: katana-update-stocktake-row-dto
- name: UpdateWebhookDto
  property_count: 4
  slug: katana-update-webhook-dto
- name: VariantBinLocationUpsertDto
  property_count: 3
  slug: katana-variant-bin-location-upsert-dto
- name: VariantUpdateDto
  property_count: 10
  slug: katana-variant-update-dto
- name: WebhookLogsExportDto
  property_count: 6
  slug: katana-webhook-logs-export-dto
jsonld:
- class_count: 107
  name: Katana Context
  property_count: 199
  slug: katana-context
layout: provider
modified: '2026-07-19'
name: Katana
nav: Providers
network: true
overview: 'Katana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including AdditionalCostController API, BatchController API, BatchStockController API, and 61 more. Tagged areas include Company, Enterprise, Inventory, Manufacturing, and ERP.


  The Katana catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Katana''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Katana Plans Pricing
  plan_count: 7
  slug: katana-plans-pricing
- name: Katana Price Estimates
  plan_count: 0
  slug: katana-price-estimates
random_paper: 24
rate_limits:
- limit_count: 1
  name: Katana Rate Limits
  slug: katana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Katana API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 6
  slug: katana-rules
score:
  band: exemplar
  composite: 72.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.43
  coverage:
    artifact_dirs: 48
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 35.6
    contract_quality: 65.8
    developer_ergonomics: 56.3
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 72.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 64
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/katana/katana-2026-07-25T223530.png
security:
- kind: authentication
  name: Katana Authentication
  slug: katana-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Katana Domain Security
  slug: katana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Katana Vulnerability Disclosure
  slug: katana-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Katana Trust Center
  slug: katana-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: run-a-katana-manufacturing-order
  slug: katana-manufacturing-order
  url: https://artifacts.apis.io/katana/skills/katana-manufacturing-order.md
- name: purchase-from-a-supplier-and-receive-stock-in-katana
  slug: katana-purchase-and-receive
  url: https://artifacts.apis.io/katana/skills/katana-purchase-and-receive.md
- name: create-and-track-a-katana-sales-order
  slug: katana-sales-order
  url: https://artifacts.apis.io/katana/skills/katana-sales-order.md
slug: katana
tags:
- Company
- Enterprise
- Inventory
- Manufacturing
- ERP
- Supply Chain
- Warehouse Management
- Order Management
website: https://katanamrp.com
---
