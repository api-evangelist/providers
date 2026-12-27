---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: verified
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for managing addresses for customers and organizations
  name: Phasio Addresses API
  phrasing_intents:
  - id: getById_1
    intent: Get an address by ID
    question: How do I look up one address by its ID?
  - id: edit_1
    intent: Edit an existing address
    question: How do I update an address that already exists?
  - id: create_5
    intent: Create a new address
    question: How do I add a new address for my organization?
  - id: setShippingAddress_1
    intent: Set an address as default shipping
    question: How do I make an address the default shipping address?
  - id: setBillingAddress_1
    intent: Set an address as default billing
    question: How do I make an address the default billing address?
  - id: getByCustomerOrganisation_1
    intent: List addresses for an organization
    question: What addresses belong to a customer organization?
  - id: getByCustomer_1
    intent: List addresses for a customer
    question: What addresses are on file for a particular customer?
  phrasing_ops: 7
  slug: phasio-addresses-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Read storefront carts, a single cart, and a cart's pre-order (quote and purchasability).
  name: Phasio Cart Resource API
  phrasing_intents:
  - id: getCarts
    intent: List shopping carts with filtering
    question: Which carts have a payment status of unpaid?
  - id: getById_9
    intent: Get a shopping cart by ID
    question: What is in a specific shopping cart?
  - id: getCartPreOrder
    intent: Get a cart's quote and purchasability
    question: Can I get a quote and check whether a cart is purchasable?
  phrasing_ops: 3
  slug: phasio-cart-resource-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing manufacturer activities and conversations
  name: Phasio Manufacturer Activity Controller API
  phrasing_intents:
  - id: getByThread
    intent: Get activities for a thread
    question: What activities are on a thread?
  phrasing_ops: 1
  slug: phasio-manufacturer-activity-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Programmatic analytics endpoints for retrieving manufacturer dashboard metrics, funnel performance, revenue, production, customer and material insights.
  name: Phasio Manufacturer Analytics Controller API
  phrasing_intents:
  - id: getOperatorMetrics
    intent: Get time-series metrics for the operator
    question: How is the operator's performance trending over time?
  - id: getDashboard
    intent: Get the manufacturer analytics dashboard
    question: How do I see revenue and funnel metrics on the manufacturer dashboard?
  phrasing_ops: 2
  slug: phasio-manufacturer-analytics-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing assemblies
  name: Phasio Manufacturer Assembly Controller API
  phrasing_intents:
  - id: getAssembly
    intent: Get an assembly
    question: What is the price and items of a finished assembly?
  - id: updateAssembly
    intent: Update an assembly
    question: How do I change the price or items of an assembly?
  - id: deleteAssembly
    intent: Delete an assembly
    question: How do I remove an assembly I no longer sell?
  - id: listAssemblies
    intent: List assemblies
    question: Which assemblies do I have in stock?
  - id: createAssembly
    intent: Create an assembly
    question: How do I add a new finished product assembly?
  - id: addAssemblyToCatalog
    intent: Add an assembly to a customer's catalog
    question: How do I make an assembly available to a specific customer?
  phrasing_ops: 6
  slug: phasio-manufacturer-assembly-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for exporting CAMSPEC files and managing manifest mappings
  name: Phasio Manufacturer CAMSPEC Controller API
  phrasing_intents:
  - id: exportCamspec
    intent: Export CAMSPEC for requisitions
    question: How do I export a CAMSPEC archive with manufacturing constraints for my requisitions?
  - id: downloadCamspec
    intent: Download CAMSPEC without a work order
    question: Can I download a CAMSPEC archive without tracking a work order?
  phrasing_ops: 2
  slug: phasio-manufacturer-camspec-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for managing cart items
  name: Phasio Manufacturer Cart Item Controller API
  phrasing_intents:
  - id: getByCart
    intent: List the items in a cart
    question: What products are in a shopper's cart?
  phrasing_ops: 1
  slug: phasio-manufacturer-cart-item-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing manufacturer catalog items
  name: Phasio Manufacturer Catalog Controller API
  phrasing_intents:
  - id: createCatalogItems
    intent: Create catalog items
    question: How do I add a new part to the catalog?
  phrasing_ops: 1
  slug: phasio-manufacturer-catalog-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for retrieving color options for manufactured parts
  name: Phasio Manufacturer Color Controller API
  phrasing_intents:
  - id: getById_8
    intent: Get a color by ID
    question: How do I look up one color by its ID?
  phrasing_ops: 1
  slug: phasio-manufacturer-color-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for managing customer records and operations
  name: Phasio Manufacturer Customer Controller API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to Phasio?
  - id: createCustomerInOrganisation
    intent: Create a customer in an organisation
    question: How do I add a customer to a specific organisation?
  - id: getCustomer
    intent: Get a customer
    question: What are the details of a specific customer?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I permanently remove a customer and their PII?
  - id: getCustomersPaginated
    intent: List customers with filtering
    question: How do I list customers matching a filter?
  phrasing_ops: 5
  slug: phasio-manufacturer-customer-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for managing customer organizations
  name: Phasio Manufacturer Customer Organisation Controller API
  phrasing_intents:
  - id: upsertMetadataByKey
    intent: Set a customer organisation metadata key
    question: How do I set a metadata value on a customer organisation when I don't know the internal metadata ID?
  - id: addMetadata
    intent: Add a metadata entry to a customer organisation
    question: How do I add a new key/value pair to a customer organisation's metadata?
  - id: get_3
    intent: Get a customer organisation
    question: What are the details of a specific customer organisation?
  - id: deleteCustomerOrganisation
    intent: Delete a customer organisation and its customers
    question: How do I delete a customer organisation along with all of its customers?
  - id: update
    intent: Update a customer organisation
    question: How do I change a customer organisation's name or language?
  - id: deleteMetadata
    intent: Delete a customer organisation metadata entry
    question: How do I remove a metadata entry from a customer organisation?
  - id: updateMetadata
    intent: Update a customer organisation metadata entry
    question: How do I change the value of an existing organisation metadata entry?
  - id: getCustomerOrganisationSummaries
    intent: List customer organisation summaries
    question: Which customer organisations exist in my account?
  phrasing_ops: 10
  slug: phasio-manufacturer-customer-organisation-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for generating and downloading various document types
  name: Phasio Manufacturer Document Controller API
  phrasing_intents:
  - id: getTravellerSheetForOperator
    intent: Generate a shipment traveller sheet
    question: Can I get a PDF of the traveller sheet for a shipment?
  - id: generateShipmentInvoiceDocument
    intent: Generate an invoice for a shipment
    question: Can I generate an invoice for the parts on one shipment?
  - id: getOrderTraveller
    intent: Generate an order-level traveller PDF
    question: Can I generate a PDF order traveller for one of my orders?
  - id: getInvoicePdf
    intent: Generate an invoice PDF for an order
    question: Can I get a PDF invoice for an order?
  - id: generateInvoiceDocument
    intent: Generate an invoice from a template
    question: Can I generate an invoice for an order using a specific invoice template?
  - id: getEstimate
    intent: Generate an estimate PDF
    question: Can I get a PDF estimate for an order?
  - id: generateCustomDocument
    intent: Generate a document from a custom template
    question: Can I generate a PDF from a custom template for an order?
  - id: getConsignmentLabelPdf
    intent: Generate a consignment label
    question: Can I get a PDF consignment label for an order?
  phrasing_ops: 10
  slug: phasio-manufacturer-document-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing document templates for invoices, orders, and consignment labels
  name: Phasio Manufacturer Document Template Controller API
  phrasing_intents:
  - id: getByOperator
    intent: List document templates for my operator
    question: Which document templates does my operator have?
  - id: get_10
    intent: Get a document template by language and type
    question: What template does my manufacturer use for a given language and type?
  phrasing_ops: 2
  slug: phasio-manufacturer-document-template-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing 3D printing infill options and configurations
  name: Phasio Manufacturer Infill Controller API
  phrasing_intents:
  - id: getById_7
    intent: Get an infill option
    question: What material and density does a given infill option have?
  phrasing_ops: 1
  slug: phasio-manufacturer-infill-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing Kanban board columns for order processing workflow
  name: Phasio Manufacturer Kanban Column Controller API
  phrasing_intents:
  - id: get_9
    intent: List Kanban columns
    question: What Kanban columns are set up for my shop floor?
  phrasing_ops: 1
  slug: phasio-manufacturer-kanban-column-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing manufacturing materials
  name: Phasio Manufacturer Material Controller API
  phrasing_intents:
  - id: getById_6
    intent: Get a material by ID
    question: How do I look up one material by its ID?
  phrasing_ops: 1
  slug: phasio-manufacturer-material-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing part geometry revisions and 3D file analysis
  name: Phasio Manufacturer Part Revision Controller API
  phrasing_intents:
  - id: updateVersionName
    intent: Set a custom name for a part revision
    question: Can I give a part revision a customer reference name instead of its version number?
  - id: uploadPartRevision
    intent: Upload a 3D model for a new part revision
    question: How do I upload a 3D model file so it gets analyzed and a new part revision is created?
  - id: recognizeByImage
    intent: Recognize a part from a camera image
    question: What part is in this camera image?
  - id: detectAndEmbed
    intent: Detect parts in an image and find similar revisions
    question: Which parts are in this image and which existing revisions are most similar to each?
  - id: getBulk
    intent: Get several part revisions by ID
    question: Can I fetch multiple part revisions in one request?
  - id: get_8
    intent: List part revisions with filtering and search
    question: Which part revisions match a filter or search term?
  - id: getById_4
    intent: Get one part revision by ID
    question: What are the details of a single part revision?
  - id: downloadThumbnail
    intent: Download a thumbnail of a part revision
    question: Can I get a PNG thumbnail of a part revision?
  phrasing_ops: 14
  slug: phasio-manufacturer-part-revision-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing part specifications and customer article references
  name: Phasio Manufacturer Part Specification Controller API
  phrasing_intents:
  - id: get_1
    intent: List part specifications
    question: Which part specifications match a customer reference?
  - id: create_1
    intent: Create a part specification
    question: How do I create a part specification from a part revision and process prices?
  - id: getByIds
    intent: Look up several part specifications
    question: Can I fetch several part specifications by their IDs in one call?
  - id: getById_3
    intent: Get one part specification
    question: How do I read a single part specification by its ID?
  - id: getDerivedRouting
    intent: Preview the derived routing for a part spec
    question: What operations would a new work order snapshot if no default routing exists?
  - id: getByPartRevision
    intent: List part specifications for a revision
    question: Which part specifications exist for a given part revision?
  - id: getCustomerReference
    intent: Find part specifications by customer reference
    question: How do I find part specifications using a customer reference?
  - id: getByCustomerOrganisation
    intent: List part specifications for an organisation
    question: Which part specifications belong to a customer organisation?
  phrasing_ops: 8
  slug: phasio-manufacturer-part-specification-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing post-processing options for manufactured parts
  name: Phasio Manufacturer Post Processing Controller API
  phrasing_intents:
  - id: get_7
    intent: Get a post-processing option
    question: How do I look up one post-processing option by ID?
  phrasing_ops: 1
  slug: phasio-manufacturer-post-processing-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing precision prices for manufacturing operations
  name: Phasio Manufacturer Precision Prices Controller API
  phrasing_intents:
  - id: getById_2
    intent: Get a precision price entry
    question: How do I look up a precision price by its ID?
  phrasing_ops: 1
  slug: phasio-manufacturer-precision-prices-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing manufacturing process pricing configurations
  name: Phasio Manufacturer Process Prices Controller API
  phrasing_intents:
  - id: get_5
    intent: List all process pricing configurations
    question: What process pricing configurations are set up for my manufacturing processes?
  - id: get_6
    intent: Get one process pricing configuration
    question: How do I look up a single process pricing configuration by ID?
  phrasing_ops: 2
  slug: phasio-manufacturer-process-prices-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing production steps in the manufacturing workflow
  name: Phasio Manufacturer Production Step Controller API
  phrasing_intents:
  - id: renameStep
    intent: Rename a production step
    question: How do I change the name of a production step?
  - id: moveBatches
    intent: Move batches between production steps
    question: How do I shift batches from one production step to another?
  - id: getNestingPlacements
    intent: Get nesting placements for a production step
    question: Where are the parts located in a production step's nesting file?
  - id: getStepsPaginated
    intent: List production steps with filtering
    question: Which production steps exist in my shop floor?
  - id: findNestingPlacements
    intent: Find nesting placements across production steps
    question: Where are the parts from a particular work order located across production steps?
  - id: rollbackStep
    intent: Roll back a production group
    question: How do I undo a production group that hasn't released any parts yet?
  phrasing_ops: 6
  slug: phasio-manufacturer-production-step-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for managing part requisitions and production batches
  name: Phasio Manufacturer Requisition Controller API
  phrasing_intents:
  - id: createWorkOrder
    intent: Create work orders for a requisition
    question: How do I turn a requisition into work orders for each part?
  - id: createBatchesLegacy
    intent: Create production batches (legacy)
    question: Is there an older endpoint that creates production batches for a requisition?
  - id: createBatchesLegacy_1
    intent: Create production batches
    question: How do I create production batches for the parts on a requisition?
  - id: get_4
    intent: Get a requisition by ID
    question: Can I look up a single requisition by its ID?
  - id: getByOrder
    intent: List requisitions for an order
    question: Which requisitions belong to a given order?
  phrasing_ops: 5
  slug: phasio-manufacturer-requisition-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Manage routing templates on a part specification
  name: Phasio Manufacturer Routing Template Controller API
  phrasing_intents:
  - id: deprecate
    intent: Deprecate a routing template
    question: How do I retire an old routing template in favour of a newer one?
  - id: setDefault
    intent: Make a routing template the default
    question: How do I set a routing template as the default for a part specification?
  - id: unsetDefault
    intent: Stop a routing template being the default
    question: How do I stop a routing template from being the default?
  - id: approve
    intent: Approve a routing template
    question: How do I approve a routing template so it can be used?
  - id: list
    intent: List routing templates for a part specification
    question: Which routing templates exist for a part specification?
  - id: create
    intent: Create a routing template
    question: How do I create a new routing template for a part specification?
  - id: delete_2
    intent: Delete a routing template
    question: How do I delete a routing template?
  - id: patch
    intent: Update a routing template
    question: How do I change the steps in a routing template?
  phrasing_ops: 8
  slug: phasio-manufacturer-routing-template-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for managing files attached to threads
  name: Phasio Manufacturer Thread File Controller API
  phrasing_intents:
  - id: download
    intent: Download a thread file
    question: How do I download a file attached to a thread?
  phrasing_ops: 1
  slug: phasio-manufacturer-thread-file-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Manage individual work orders, including downstream routing mutations
  name: Phasio Manufacturer Work Order Controller API
  phrasing_intents:
  - id: updateRouting
    intent: Update a work order's routing steps
    question: How do I change the routing steps on a work order?
  - id: updateDates
    intent: Update a work order's start and due dates
    question: How do I set a work order's start date?
  phrasing_ops: 2
  slug: phasio-manufacturer-work-order-controller-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Endpoints for managing webhooks
  name: Phasio Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List account webhooks
    question: Which webhooks are registered on my account?
  - id: createWebhook
    intent: Create a webhook for an event
    question: How do I get order created events pushed to my server?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving deliveries?
  phrasing_ops: 3
  slug: phasio-webhooks-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for managing manufacturer operator addresses
  name: Phasio Operator Addresses API
  phrasing_intents:
  - id: getById
    intent: Get an operator address
    question: What are the details of a ship-from address?
  - id: edit
    intent: Edit an operator address
    question: How do I correct the street or zip on a ship-from address?
  - id: delete_1
    intent: Delete an operator address
    question: Can I remove a ship-from address?
  - id: list_2
    intent: List operator addresses
    question: Which ship-from addresses does my operator have?
  - id: create_4
    intent: Create an operator address
    question: How do I add a new ship-from address?
  - id: setShippingAddress
    intent: Set an address as default shipping
    question: How do I make an address the default shipping address?
  - id: setBillingAddress
    intent: Set an address as default billing
    question: How do I make an address the default billing address?
  phrasing_ops: 7
  slug: phasio-operator-addresses-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for managing orders and their lifecycle
  name: Phasio Orders API
  phrasing_intents:
  - id: get_2
    intent: List orders
    question: Which orders have a payment status of unpaid?
  - id: create_2
    intent: Create an order
    question: How do I create an order from a requisition list?
  - id: updateKanbanColumn
    intent: Move an order to a kanban column
    question: How do I move an order to a different kanban column?
  - id: getById_5
    intent: Retrieve an order
    question: What are the details of a specific order?
  phrasing_ops: 4
  slug: phasio-orders-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Manage payments for orders
  name: Phasio Payments API
  phrasing_intents:
  - id: acceptOfflinePayment
    intent: Confirm an offline payment obligation
    question: How do I confirm an offline payment obligation without marking the order paid?
  - id: updatePaymentStatus
    intent: Update an order's payment status
    question: How do I change the payment status of an order?
  phrasing_ops: 2
  slug: phasio-payments-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: Create, replace, and progress shipments on an order
  name: Phasio Shipments API
  phrasing_intents:
  - id: get
    intent: Get a shipment on an order
    question: How do I look up one shipment on an order by its ID?
  - id: replace
    intent: Replace a prepared shipment
    question: How do I swap out a prepared shipment on an order?
  - id: delete
    intent: Delete an unfulfilled shipment
    question: Can I delete a shipment that hasn't been fulfilled yet?
  - id: updateTracking
    intent: Set or clear courier tracking
    question: How do I add a tracking number to a courier shipment?
  - id: list_1
    intent: List all shipments on an order
    question: Which shipments are attached to an order, including tracking?
  - id: create_3
    intent: Create a courier or collection shipment
    question: How do I create a courier shipment on an order?
  - id: release
    intent: Release a prepared shipment
    question: How do I move a prepared shipment to released?
  - id: fulfil
    intent: Fulfil a released shipment
    question: How do I mark a released shipment as fulfilled?
  phrasing_ops: 11
  slug: phasio-shipments-api
- baseURL: https://m-api.eu.phas.io/api/manufacturer/v1
  baseurl_source: declared
  description: API for retrieving shipping rates for parts
  name: Phasio Shipping Rates API
  phrasing_intents:
  - id: calculateRatesv2
    intent: Calculate shipping rates for a group of parts
    question: How much will it cost to ship a batch of parts to a customer?
  phrasing_ops: 1
  slug: phasio-shipping-rates-api
artifact_total: 74
asyncapis:
- description: ''
  name: Phasio Webhooks
  slug: phasio-webhooks
collections:
- collection_type: open
  name: Phasio Addresses API
  slug: open-phasio-addresses-api
- collection_type: open
  name: Phasio Cart Resource API
  slug: open-phasio-cart-resource-api
- collection_type: open
  name: Phasio Manufacturer Activity Controller API
  slug: open-phasio-manufacturer-activity-controller-api
- collection_type: open
  name: Phasio Manufacturer Analytics Controller API
  slug: open-phasio-manufacturer-analytics-controller-api
- collection_type: open
  name: Phasio Manufacturer Assembly Controller API
  slug: open-phasio-manufacturer-assembly-controller-api
- collection_type: open
  name: Phasio Manufacturer CAMSPEC Controller API
  slug: open-phasio-manufacturer-camspec-controller-api
- collection_type: open
  name: Phasio Manufacturer Cart Item Controller API
  slug: open-phasio-manufacturer-cart-item-controller-api
- collection_type: open
  name: Phasio Manufacturer Catalog Controller API
  slug: open-phasio-manufacturer-catalog-controller-api
- collection_type: open
  name: Phasio Manufacturer Color Controller API
  slug: open-phasio-manufacturer-color-controller-api
- collection_type: open
  name: Phasio Manufacturer Customer Controller API
  slug: open-phasio-manufacturer-customer-controller-api
- collection_type: open
  name: Phasio Manufacturer Customer Organisation Controller API
  slug: open-phasio-manufacturer-customer-organisation-controller-api
- collection_type: open
  name: Phasio Manufacturer Document Controller API
  slug: open-phasio-manufacturer-document-controller-api
- collection_type: open
  name: Phasio Manufacturer Document Template Controller API
  slug: open-phasio-manufacturer-document-template-controller-api
- collection_type: open
  name: Phasio Manufacturer Infill Controller API
  slug: open-phasio-manufacturer-infill-controller-api
- collection_type: open
  name: Phasio Manufacturer Kanban Column Controller API
  slug: open-phasio-manufacturer-kanban-column-controller-api
- collection_type: open
  name: Phasio Manufacturer Material Controller API
  slug: open-phasio-manufacturer-material-controller-api
- collection_type: open
  name: Phasio Manufacturer Part Revision Controller API
  slug: open-phasio-manufacturer-part-revision-controller-api
- collection_type: open
  name: Phasio Manufacturer Part Specification Controller API
  slug: open-phasio-manufacturer-part-specification-controller-api
- collection_type: open
  name: Phasio Manufacturer Post Processing Controller API
  slug: open-phasio-manufacturer-post-processing-controller-api
- collection_type: open
  name: Phasio Manufacturer Precision Prices Controller API
  slug: open-phasio-manufacturer-precision-prices-controller-api
- collection_type: open
  name: Phasio Manufacturer Process Prices Controller API
  slug: open-phasio-manufacturer-process-prices-controller-api
- collection_type: open
  name: Phasio Manufacturer Production Step Controller API
  slug: open-phasio-manufacturer-production-step-controller-api
- collection_type: open
  name: Phasio Manufacturer Requisition Controller API
  slug: open-phasio-manufacturer-requisition-controller-api
- collection_type: open
  name: Phasio Manufacturer Routing Template Controller API
  slug: open-phasio-manufacturer-routing-template-controller-api
- collection_type: open
  name: Phasio Manufacturer Thread File Controller API
  slug: open-phasio-manufacturer-thread-file-controller-api
- collection_type: open
  name: Phasio Manufacturer Work Order Controller API
  slug: open-phasio-manufacturer-work-order-controller-api
- collection_type: open
  name: Phasio Operator Addresses API
  slug: open-phasio-operator-addresses-api
- collection_type: open
  name: Phasio Orders API
  slug: open-phasio-orders-api
- collection_type: open
  name: Phasio Payments API
  slug: open-phasio-payments-api
- collection_type: open
  name: Phasio Shipments API
  slug: open-phasio-shipments-api
- collection_type: open
  name: Phasio Shipping Rates API
  slug: open-phasio-shipping-rates-api
- collection_type: open
  name: Phasio Webhooks API
  slug: open-phasio-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/phasio/mcp/phasio-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/phasio-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/phasio/plans/phasio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phasio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/phasio/capabilities/phasio-capability-edges.yml
  title: Phasio Business Capability Map
  type: CapabilityMap
  url: capabilities/phasio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/phasio/overlays/phasio-manufacturer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/phasio-manufacturer-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://phas.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.phas.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.phas.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.phas.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.phas.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://phas.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://phas.io/post
- group: start
  title: ''
  type: SignUp
  url: https://auth.phas.io/create
- group: start
  title: ''
  type: Login
  url: https://app.phas.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phas.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phas.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://phas.io/contact
- group: auth
  href: https://artifacts.apis.io/phasio/authentication/phasio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phasio-authentication.yml
- group: agent
  href: https://artifacts.apis.io/phasio/well-known/phasio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phasio-well-known.yml
- group: design
  href: https://artifacts.apis.io/phasio/conventions/phasio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phasio-conventions.yml
- group: design
  href: https://artifacts.apis.io/phasio/conventions/phasio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/phasio-conventions.yml
- group: design
  href: https://artifacts.apis.io/phasio/errors/phasio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phasio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phasio/lifecycle/phasio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/phasio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/phasio/data-model/phasio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phasio-data-model.yml
- group: design
  href: https://artifacts.apis.io/phasio/conformance/phasio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phasio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://phas.io/security
- group: auth
  href: https://artifacts.apis.io/phasio/security/phasio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/phasio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/phasio/security/phasio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phasio-domain-security.yml
- group: design
  href: https://artifacts.apis.io/phasio/asyncapi/phasio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/phasio-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/phasio/mcp/phasio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/phasio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/phasio/llms/phasio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phasio-llms.txt
- group: agent
  href: https://artifacts.apis.io/phasio/skills/phasio-create-and-track-order.md
  title: ''
  type: AgentSkill
  url: skills/phasio-create-and-track-order.md
- group: agent
  href: https://artifacts.apis.io/phasio/skills/phasio-subscribe-to-webhooks.md
  title: ''
  type: AgentSkill
  url: skills/phasio-subscribe-to-webhooks.md
- group: commercial
  href: https://artifacts.apis.io/phasio/terms/phasio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phasio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phasio/privacy/phasio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phasio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phasio/compliance/phasio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/phasio-compliance.yml
- group: other
  href: https://artifacts.apis.io/phasio/eligibility/phasio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phasio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/phasio/ai-preferences/phasio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/phasio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/phasio/data-license/phasio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/phasio-data-license.yml
created: '2026-07-17'
description: Phasio is an operating platform for manufacturing service providers that unifies intelligent quoting, production operations, connected back-office/ERP integration, part intelligence, and white-labeled customer storefronts. It serves contract manufacturers across additive manufacturing, CNC machining, and injection molding, generating CAD-based quotes in seconds and managing shop-floor routing and scheduling. The Phasio Manufacturer REST API (v1, base /api/manufacturer/v1) is published as an OpenAPI 3.2 contract of 130 operations across 32 resource groups covering orders, carts, customers and customer organisations, addresses, part revisions and specifications, requisitions and work orders, production steps and routing templates, documents, payments, shipments and shipping rates, and webhooks, authenticated with a Bearer API key created under Settings > API Keys.
finops:
- has_sources: true
  method: derived
  name: Phasio Finops
  primary_unit: subscription
  service_category: ''
  slug: phasio-finops
  template: false
image: https://phas.io/icon.svg
layout: provider
modified: '2026-10-06'
name: Phasio
nav: Providers
network: true
overview: 'Phasio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Addresses API, Cart Resource API, Manufacturer Activity Controller API, and 29 more. Tagged areas include Company, Manufacturing, 3D Printing, CNC Machining, and Quoting.


  The Phasio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Phasio''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, support, and 31 more developer resources.'
plans:
- name: Phasio Plans Pricing
  plan_count: 2
  slug: phasio-plans-pricing
- name: Phasio Price Estimates
  plan_count: 0
  slug: phasio-price-estimates
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Phasio API Rules
  rule_count: 65
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 17
  slug: phasio-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.33
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 65.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 62.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/phasio/phasio-2026-08-17T081204.png
security:
- kind: authentication
  name: Phasio Authentication
  slug: phasio-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Phasio Domain Security
  slug: phasio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Phasio Trust Center
  slug: phasio-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Create and track a Phasio manufacturing order
  slug: phasio-create-and-track-order
  url: https://artifacts.apis.io/phasio/skills/phasio-create-and-track-order.md
- name: Subscribe to Phasio order and quote webhooks
  slug: phasio-subscribe-to-webhooks
  url: https://artifacts.apis.io/phasio/skills/phasio-subscribe-to-webhooks.md
slug: phasio
tags:
- Company
- Manufacturing
- 3D Printing
- CNC Machining
- Quoting
- Production Operations
- Manufacturing Execution
website: https://phas.io
---
