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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Live, anonymous, remote MCP endpoint served on Treez's own developer-documentation host. The ReadMe-generated documentation server - initialize returns serverInfo "Treez API Documentation" 3.1.0 and t
  name: Treez Documentation MCP Server
  slug: treez-documentation-mcp-server
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Attachment API from Treez — 1 operation(s) for attachment.
  name: Treez Attachment API
  phrasing_intents:
  - id: invoice-apply-payment-1
    intent: Attach a file to an invoice
    question: How do I attach a scanned receipt to an invoice?
  phrasing_ops: 1
  slug: treez-attachment-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Attribute API from Treez — 1 operation(s) for attribute.
  name: Treez Attribute API
  phrasing_intents:
  - id: catalog-attribute-create
    intent: Add a product attribute
    question: How do I add a new attribute like Sleepy to a category?
  - id: catalog-attribute-update
    intent: Update a product attribute
    question: Can I rename an existing attribute or move it to another category?
  - id: catalog-attributes-read
    intent: List product attributes
    question: Which product attributes exist in my catalog?
  phrasing_ops: 3
  slug: treez-attribute-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Attributecategory API from Treez — 1 operation(s) for attributecategory.
  name: Treez Attributecategory API
  phrasing_intents:
  - id: catalog-attribute-categories-read
    intent: List attribute categories
    question: What attribute categories are available in the catalog?
  phrasing_ops: 1
  slug: treez-attributecategory-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Brand API from Treez — 1 operation(s) for brand.
  name: Treez Brand API
  phrasing_intents:
  - id: catalog-brands-read
    intent: List brands
    question: Which brands are in the catalog?
  - id: catalog-brand-create
    intent: Create a brand
    question: How do I add a new brand to the catalog?
  - id: catalog-brand-update
    intent: Update a brand
    question: Can I change an existing brand's details?
  phrasing_ops: 3
  slug: treez-brand-api
- baseURL: https://api-prod.treez.io/service/collection
  baseurl_source: contract
  description: The Collections API from Treez — 2 operation(s) for collections.
  name: Treez Collections API
  phrasing_intents:
  - id: get_ver
    intent: Get a collection version
    question: What does a given collection version return?
  - id: post_ver
    intent: Create a collection version
    question: How do I create a new collection version?
  - id: get_ver-id
    intent: Get a collection version item
    question: What does a specific item in a collection version contain?
  - id: put_ver-id
    intent: Update a collection version item
    question: How do I rename an item in a collection version?
  phrasing_ops: 4
  slug: treez-collections-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Custom Subcategory API from Treez — 1 operation(s) for custom subcategory.
  name: Treez Custom Subcategory API
  phrasing_intents:
  - id: catalog-categories-read-1-1-1
    intent: List custom subcategories
    question: Which custom subcategories has my organization created?
  - id: catalog-categories-read-1-1-1-2
    intent: Create custom subcategories
    question: How do I add a custom subcategory to a category?
  - id: catalog-categories-read-1-1-1-2-1
    intent: Rename custom subcategories
    question: Can I rename a custom subcategory?
  - id: catalog-categories-read-1-1-1-2-1-1
    intent: Delete custom subcategories
    question: How do I remove a custom subcategory?
  phrasing_ops: 4
  slug: treez-custom-subcategory-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Customer API from Treez — 14 operation(s) for customer.
  name: Treez Customer API
  phrasing_intents:
  - id: dispensary-customer-get-by-id
    intent: Get a customer by ID
    question: How do I look up a dispensary customer's record by their customer ID?
  - id: dispensary-customer-get-by-email
    intent: Find a customer by email
    question: How do I find a dispensary customer using their email address?
  - id: dispensary-customer-get-by-name
    intent: Find a customer by first and last name
    question: How do I find a dispensary customer by their first and last name?
  - id: dispensary-customer-get-by-license
    intent: Find a customer by driver's license
    question: Which dispensary customer holds this driver's license?
  - id: dispensary-customer-get-by-phone
    intent: Find a customer by phone number
    question: Which store customer matches a phone number I have?
  - id: dispensary-customer-get-by-signup-range
    intent: List customers who signed up in a date range
    question: How do I get all dispensary customers who signed up between two dates?
  - id: dispensary-customer-get-by-last-modified
    intent: List customers updated since a date
    question: How do I get every dispensary customer record changed since a certain time?
  - id: dispensary-customer-get-caregivers
    intent: List a dispensary's caregivers
    question: Which customers at a dispensary are registered as caregivers?
  phrasing_ops: 14
  slug: treez-customer-api
- baseURL: https://api-prod.treez.io/service/discount
  baseurl_source: contract
  description: The Discount API from Treez — 3 operation(s) for discount.
  name: Treez Discount API
  phrasing_intents:
  - id: put_ver-discount
    intent: Update a versioned discount
    question: How do I change the amount of a discount on a versioned endpoint?
  - id: get_ver-discount
    intent: Get the versioned discount
    question: What discount code is configured for a given API version?
  - id: post_ver-discount
    intent: Create a versioned discount
    question: How do I create a new discount code for a versioned endpoint?
  - id: get_ver-discount-id
    intent: Get a versioned discount
    question: What are the settings of one discount on a versioned endpoint?
  - id: delete_ver-discount-id
    intent: Delete a versioned discount
    question: How do I remove a discount from a versioned endpoint?
  - id: dispensary-discounts-get-all
    intent: List a dispensary's discounts
    question: Which discounts are active at a dispensary?
  phrasing_ops: 6
  slug: treez-discount-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Distributor API from Treez — 3 operation(s) for distributor.
  name: Treez Distributor API
  phrasing_intents:
  - id: dispensary-distributor-get-all
    intent: List distributors for a dispensary
    question: Which distributors does a dispensary buy from?
  - id: dispensary-distributor-get-by-id
    intent: Get a distributor
    question: What company and lead time does a distributor have?
  - id: distributor-create
    intent: Add a distributor
    question: How do I add a new supplier distributor?
  - id: distributor-update
    intent: Update a distributor
    question: How do I change a distributor's lead time or delivery days?
  phrasing_ops: 4
  slug: treez-distributor-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Entity Price API from Treez — 1 operation(s) for entity price.
  name: Treez Entity Price API
  phrasing_intents:
  - id: catalog-store-price-read
    intent: Read a store price
    question: What is the price of a product variant at a store?
  - id: catalog-store-price-create
    intent: Set a base price for a variant at a store
    question: How do I set a base price for a product variant at a store?
  - id: catalog-store-price-update
    intent: Update a store price
    question: How do I change the price of a variant at a store?
  - id: catalog-store-price-delete
    intent: Delete store price records
    question: Can I delete several entity price records at once?
  phrasing_ops: 4
  slug: treez-entity-price-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Group API from Treez — 2 operation(s) for group.
  name: Treez Group API
  phrasing_intents:
  - id: dispensary-product-groups-get-all
    intent: List a dispensary's product groups
    question: What product groups are available at a dispensary?
  - id: get_ver-group
    intent: Get a version group
    question: What does a particular version group contain?
  phrasing_ops: 2
  slug: treez-group-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The ImageDetail API from Treez — 1 operation(s) for imagedetail.
  name: Treez Image Detail API
  phrasing_intents:
  - id: catalog-image-link
    intent: Link an uploaded image to a variant
    question: How do I attach an uploaded image to a variant or SKU?
  phrasing_ops: 1
  slug: treez-imagedetail-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Inventory API from Treez — 9 operation(s) for inventory.
  name: Treez Inventory API
  phrasing_intents:
  - id: put_dispensary-inventory-adjustment
    intent: Adjust inventory
    question: How do I correct inventory counts for a dispensary?
  - id: get_dispensary-inventory-reasons
    intent: List inventory adjustment reasons
    question: What reasons can I give when adjusting inventory?
  - id: put_dispensary-inventory-move
    intent: Move inventory between locations
    question: How do I move inventory from one location to another?
  - id: post_dispensary-inventory-merge
    intent: Merge inventory batches
    question: How do I combine several batches into one?
  - id: get_ver-dispensary-inventory-labs-package-1-1
    intent: List lab test types for a dispensary
    question: Which lab test types does a dispensary have?
  - id: get_ver-dispensary-inventory-labs-package-1-1-1
    intent: Create lab results by package
    question: How do I add lab results for a package?
  - id: get_ver-dispensary-inventory-labs-package-1-1-1-1
    intent: Update lab results by package
    question: How do I update lab results for a package?
  - id: get_dispensary-inventory-labs-package-id
    intent: Look up lab results by package ID
    question: How do I find lab results for a package using its package ID?
  phrasing_ops: 11
  slug: treez-inventory-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Invoice API from Treez — 10 operation(s) for invoice.
  name: Treez Invoice API
  phrasing_intents:
  - id: invoice-apply-credit-1
    intent: Create a vendor credit
    question: How do I create a credit from a distributor to apply to a future invoice?
  - id: invoice-apply-credit
    intent: Apply a vendor credit to an invoice
    question: How do I pay an invoice using a credit I have from a distributor?
  - id: payment-terms-get-all-1
    intent: Create payment terms for an invoice
    question: How do I set up net-30 payment terms for an invoice?
  - id: invoice-get-by-id
    intent: Get an invoice by id
    question: How do I look up one invoice by its id?
  - id: invoice-get-by-number
    intent: Look up an invoice by its invoice number
    question: What are the details of an invoice if I only know its invoice number?
  - id: invoice-get-by-date-range
    intent: List invoices updated in a date range
    question: Which invoices were updated between two dates?
  - id: invoice-create
    intent: Create an invoice
    question: How do I create a new invoice from a distributor?
  - id: invoice-modify
    intent: Replace an invoice's details
    question: How do I overwrite an invoice's line items and discounts?
  phrasing_ops: 12
  slug: treez-invoice-api
- baseURL: https://api-prod.treez.io/service
  baseurl_source: contract
  description: The Jwt Validation API from Treez — 1 operation(s) for jwt validation.
  name: Treez Jwt Validation API
  phrasing_intents:
  - id: post_jwt-validation
    intent: Check a JWT and its permissions
    question: Is my signed JWT still valid?
  phrasing_ops: 1
  slug: treez-jwt-validation-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Location API from Treez — 1 operation(s) for location.
  name: Treez Location API
  phrasing_intents:
  - id: location-get-all
    intent: List product locations in a dispensary
    question: Where are all the products stocked in a dispensary?
  phrasing_ops: 1
  slug: treez-location-api
- baseURL: https://api-prod.treez.io/service/discount
  baseurl_source: contract
  description: The New Endpoint API from Treez — 1 operation(s) for new endpoint.
  name: Treez New Endpoint API
  phrasing_intents:
  - id: get_new-endpoint
    intent: Open the new endpoint
    question: What is the new endpoint for?
  phrasing_ops: 1
  slug: treez-new-endpoint-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Organization Entity API from Treez — 1 operation(s) for organization entity.
  name: Treez Organization Entity API
  phrasing_intents:
  - id: catalog-stores-read
    intent: List the organization's stores
    question: Which stores belong to my organization?
  phrasing_ops: 1
  slug: treez-organization-entity-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Packages API from Treez — 1 operation(s) for packages.
  name: Treez Packages API
  phrasing_intents:
  - id: dispensary-inventory-get
    intent: List a dispensary's packages
    question: Which packages are in stock at a dispensary?
  - id: get-by-package-copy
    intent: Search a dispensary's packages
    question: How do I search a dispensary's packages by product name?
  phrasing_ops: 2
  slug: treez-packages-api
- baseURL: https://api.treez.io/v2.0/dispensary
  baseurl_source: contract
  description: The Product_API API from Treez — 7 operation(s) for product_api.
  name: Treez Product API
  phrasing_intents:
  - id: ProductListGet
    intent: List a dispensary's products
    question: What products are in stock at my dispensary?
  - id: UpdatedProductListGet
    intent: List products updated after a date
    question: Which products changed metadata after a certain date?
  - id: ByProductIdGet
    intent: Get a product by ID
    question: What are the details of one product?
  - id: ProductFieldsGet
    intent: Get configurable fields for a product category
    question: What fields can I set when creating a product?
  - id: UploadImage
    intent: Upload an image to a product
    question: How do I add a photo to an existing product?
  - id: CreateProduct
    intent: Create a new product
    question: How do I add a new product to the POS?
  - id: UpdateProductById
    intent: Update a product's metadata
    question: How do I change a product's metadata?
  phrasing_ops: 7
  slug: treez-product-api-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Product API from Treez — 9 operation(s) for product.
  name: Treez Product API
  phrasing_intents:
  - id: catalog-product-create
    intent: Create a product in the catalog
    question: How do I add a new cannabis product to the Treez catalog?
  - id: catalog-product-update
    intent: Update a product in the catalog
    question: Can I change a product's price tier or status after it's created?
  - id: catalog-image-create
    intent: Get a pre-signed URL to upload a product image
    question: How do I upload a product image to Treez?
  - id: catalog-product-read
    intent: Look up product versions by ID
    question: Can I fetch several product versions by their IDs with one request?
  - id: get_ver-product-id
    intent: Get one product version by ID
    question: How do I look up a single product using its versioned path?
  - id: dispensary-product-get-all
    intent: List a dispensary's products
    question: What products does a dispensary carry?
  - id: dispensary-product-get-by-id
    intent: Get one dispensary product
    question: How do I see a single product at a dispensary?
  - id: dispensary-product-get-by-updated-date
    intent: List dispensary products updated after a date
    question: Which products at a dispensary were updated after a certain date?
  phrasing_ops: 9
  slug: treez-product-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Product Category API from Treez — 1 operation(s) for product category.
  name: Treez Product Category API
  phrasing_intents:
  - id: catalog-categories-read
    intent: List or look up product categories
    question: What product categories exist in the catalog?
  phrasing_ops: 1
  slug: treez-product-category-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Product Subcategory API from Treez — 1 operation(s) for product subcategory.
  name: Treez Product Subcategory API
  phrasing_intents:
  - id: catalog-categories-read-1
    intent: List product subcategories
    question: What product subcategories exist in the catalog?
  phrasing_ops: 1
  slug: treez-product-subcategory-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Resolved Subcategory API from Treez — 1 operation(s) for resolved subcategory.
  name: Treez Resolved Subcategory API
  phrasing_intents:
  - id: catalog-categories-read-1-1
    intent: List resolved subcategories
    question: Which subcategories appear in the product picker?
  phrasing_ops: 1
  slug: treez-resolved-subcategory-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Search API from Treez — 1 operation(s) for search.
  name: Treez Search API
  phrasing_intents:
  - id: catalog-product-search
    intent: Search products in the catalog
    question: How do I find products matching a keyword?
  phrasing_ops: 1
  slug: treez-search-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Sku API from Treez — 1 operation(s) for sku.
  name: Treez Sku API
  phrasing_intents:
  - id: catalog-sku-read
    intent: Get SKUs by ID
    question: How do I look up a product's SKUs by their IDs?
  - id: catalog-sku-create
    intent: Create a SKU for a product
    question: How do I add a new SKU to a product?
  - id: catalog-sku-update
    intent: Update an existing SKU
    question: How do I change the price or status of an existing SKU?
  phrasing_ops: 3
  slug: treez-sku-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Stock API from Treez — 1 operation(s) for stock.
  name: Treez Stock API
  phrasing_intents:
  - id: dispensary-inventory-get-stock
    intent: Get a dispensary's product stock
    question: How much of each product does a dispensary have in stock?
  phrasing_ops: 1
  slug: treez-stock-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Subcategory Exclusion 1 1 API from Treez — 1 operation(s) for subcategory exclusion 1 1.
  name: Treez Subcategory Exclusion 1 1 API
  phrasing_intents:
  - id: catalog-categories-read-1-1-2-1-1
    intent: Reinstate a global subcategory in the picker
    question: How do I get a global subcategory back in the product picker?
  phrasing_ops: 1
  slug: treez-subcategory-exclusion-1-1-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Subcategory Exclusion 1 API from Treez — 1 operation(s) for subcategory exclusion 1.
  name: Treez Subcategory Exclusion 1 API
  phrasing_intents:
  - id: catalog-categories-read-1-1-2-1
    intent: Exclude global subcategories
    question: How do I stop our store showing certain global subcategories?
  phrasing_ops: 1
  slug: treez-subcategory-exclusion-1-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Subcategory Exclusion API from Treez — 1 operation(s) for subcategory exclusion.
  name: Treez Subcategory Exclusion API
  phrasing_intents:
  - id: catalog-categories-read-1-1-2
    intent: Read subcategory exclusions
    question: Which global subcategories are excluded from my product picker?
  phrasing_ops: 1
  slug: treez-subcategory-exclusion-api
- baseURL: https://api-prod.treez.io/service/tag-group
  baseurl_source: contract
  description: The Tag API from Treez — 2 operation(s) for tag.
  name: Treez Tag API
  phrasing_intents:
  - id: get_ver-id
    intent: Get a tag group
    question: How do I look up a tag group by its ID?
  - id: put_ver-id
    intent: Replace a tag group
    question: How do I overwrite an existing tag group?
  - id: post_ver
    intent: Create a tag group
    question: How do I create a new tag group?
  phrasing_ops: 3
  slug: treez-tag-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Ticket API from Treez — 11 operation(s) for ticket.
  name: Treez Ticket API
  phrasing_intents:
  - id: ticket-get-by-order-number
    intent: Look up a ticket by its order number
    question: How do I find a dispensary ticket using the customer-facing order number?
  - id: ticket-get-by-id
    intent: Look up a ticket by its ID
    question: How do I fetch a ticket when I only have its GUID ticket ID?
  - id: ticket-get-by-status
    intent: List tickets by status
    question: Which tickets at my dispensary are still open or closed?
  - id: ticket-get-history-by-id
    intent: Get a ticket's history
    question: How do I see the change history of a dispensary ticket?
  - id: ticket-get-by-customer-id
    intent: List a customer's ticket history
    question: How do I see every ticket a customer has placed at my dispensary?
  - id: ticket-get-by-open-date
    intent: List tickets opened on a date
    question: Which dispensary tickets were opened on a specific day?
  - id: ticket-get-by-close-date
    intent: List tickets closed on a date
    question: Which tickets were closed on a given day?
  - id: ticket-get-by-last-updated-date
    intent: List tickets last updated on a date
    question: Which tickets were last updated on a specific date?
  phrasing_ops: 11
  slug: treez-ticket-api
- baseURL: https://api-prod.treez.io/service/catalog
  baseurl_source: contract
  description: The Tier API from Treez — 1 operation(s) for tier.
  name: Treez Tier API
  phrasing_intents:
  - id: catalog-price-tiers-read
    intent: Read price tiers
    question: What price tiers are defined for my catalog?
  phrasing_ops: 1
  slug: treez-tier-api
- baseURL: https://api-prod.treez.io/dispensary/v3
  baseurl_source: declared
  description: The Trace API from Treez — 1 operation(s) for trace.
  name: Treez Trace API
  phrasing_intents:
  - id: sync-metrc-packages
    intent: Sync METRC packages for an invoice
    question: Which METRC packages are available to create an invoice?
  phrasing_ops: 1
  slug: treez-trace-api
- baseURL: https://code.treez.io/mcp
  baseurl_source: declared
  description: The Payment Term API from Treez — 1 operation(s) for payment term.
  name: Treez Payment Term API
  phrasing_intents:
  - id: payment-terms-get-all
    intent: List payment terms for a dispensary
    question: What payment terms are set up for a dispensary?
  phrasing_ops: 1
  slug: treez-payment-term-api
- baseURL: https://code.treez.io/mcp
  baseurl_source: declared
  description: The product attribute API from Treez — 1 operation(s) for product attribute.
  name: Treez product attribute API
  phrasing_intents:
  - id: catalog-attributes-assign
    intent: Add existing attributes to a product
    question: How do I attach attributes that already exist to a product?
  phrasing_ops: 1
  slug: treez-product-attribute-api
- baseURL: https://code.treez.io/mcp
  baseurl_source: declared
  description: The Product Attributes API from Treez — 1 operation(s) for product attributes.
  name: Treez Product Attributes API
  phrasing_intents:
  - id: catalog-assigned-attributes-read
    intent: List attributes assigned to products
    question: Which attributes are assigned to a given product?
  phrasing_ops: 1
  slug: treez-product-attributes-api
artifact_total: 50
common:
- group: other
  href: https://artifacts.apis.io/treez/capabilities/treez-capability-edges.yml
  title: Treez Business Capability Map
  type: CapabilityMap
  url: capabilities/treez-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/treez/overlays/treez-dispensary-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/treez-dispensary-overlay.yaml
- group: other
  href: https://artifacts.apis.io/treez/overlays/treez-catalog-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/treez-catalog-overlay.yaml
- group: other
  href: https://artifacts.apis.io/treez/overlays/treez-discount-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/treez-discount-overlay.yaml
- group: other
  href: https://artifacts.apis.io/treez/overlays/treez-collections-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/treez-collections-overlay.yaml
- group: other
  href: https://artifacts.apis.io/treez/overlays/treez-tag-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/treez-tag-overlay.yaml
- group: other
  href: https://artifacts.apis.io/treez/overlays/treez-jwt-check-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/treez-jwt-check-overlay.yaml
- group: other
  href: https://artifacts.apis.io/treez/overlays/treez-product-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/treez-product-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.treez.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://code.treez.io/
- group: docs
  title: ''
  type: Documentation
  url: https://code.treez.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://code.treez.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://code.treez.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.treez.io/
- group: company
  title: ''
  type: Blog
  url: https://www.treez.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.treez.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.treez.io/partner-application
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.treez.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.treez.io/privacy-policy
- group: agent
  href: https://artifacts.apis.io/treez/llms/treez-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/treez-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://code.treez.io/llms.txt
- group: agent
  href: https://artifacts.apis.io/treez/well-known/treez-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/treez-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://code.treez.io/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/treez/mcp/treez-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/treez-mcp.yml
- group: build
  href: https://artifacts.apis.io/treez/mcp/treez-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/treez-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/treez/authentication/treez-authentication.yml
  title: ''
  type: Authentication
  url: authentication/treez-authentication.yml
- group: design
  href: https://artifacts.apis.io/treez/conventions/treez-conventions.yml
  title: ''
  type: Conventions
  url: conventions/treez-conventions.yml
- group: design
  href: https://artifacts.apis.io/treez/errors/treez-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/treez-problem-types.yml
- group: design
  href: https://artifacts.apis.io/treez/data-model/treez-data-model.yml
  title: ''
  type: DataModel
  url: data-model/treez-data-model.yml
- group: design
  href: https://artifacts.apis.io/treez/lifecycle/treez-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/treez-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/treez/conformance/treez-conformance.yml
  title: ''
  type: Conformance
  url: conformance/treez-conformance.yml
- group: auth
  href: https://artifacts.apis.io/treez/conformance/treez-conformance.yml
  title: ''
  type: Compliance
  url: conformance/treez-conformance.yml
- group: auth
  href: https://artifacts.apis.io/treez/security/treez-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treez-domain-security.yml
- group: start
  href: https://artifacts.apis.io/treez/sandbox/treez-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/treez-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/treez/plans/treez-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/treez-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/treez/rate-limits/treez-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/treez-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/treez/packages/treez-packages.yml
  title: ''
  type: Packages
  url: packages/treez-packages.yml
- group: agent
  href: https://artifacts.apis.io/treez/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/treez/terms/treez-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/treez-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/treez/privacy/treez-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/treez-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/treez/eligibility/treez-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/treez-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/treez/ai-preferences/treez-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/treez-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/treez/data-license/treez-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/treez-data-license.yml
created: '2026-08-30'
description: 'Treez is an enterprise cloud commerce platform for US cannabis retail, providing dispensary point-of-sale, retail analytics, cashless payments, ecommerce and loyalty to high-volume operators across the largest legal state markets. Its public API surface is a partner-gated REST programme documented at code.treez.io and split into two families: per-dispensary Dispensary APIs at api-prod.treez.io/dispensary/v3 covering customers, tickets/orders, inventory packages, lab results, invoices, distributors and METRC state track-and-trace package sync; and organization-level Service APIs at api-prod.treez.io/service covering the central product catalog, collections, discounts, tags and JWT validation. A legacy SellTreez v2.0 Product API remains published at api.treez.io. Treez serves an RFC 9727 API Catalog naming all seven of its OpenAPI definitions, an llms.txt documentation index, and a live anonymous MCP endpoint over those definitions. Authentication is a self-signed RSA JWT with
  a 30-second TTL; access requires a partner application, an MNDA and API Usage Agreement, sandbox development and certification before a mutual customer can request a production key.'
finops:
- has_sources: true
  method: derived
  name: Treez Finops
  primary_unit: ''
  service_category: ''
  slug: treez-finops
  template: true
image: https://images.prismic.io/treez/95e82f5a-f0d3-46e9-a4f0-a1fc774a1e79_Treez_Solful_DSC02615+1.jpg?auto=compress,format
layout: provider
mcp_servers:
- description: Remote MCP server at code.treez.io over streamable HTTP; 5 tools listed.
  name: Treez API Documentation
  slug: treez-api-documentation
modified: '2026-08-30'
name: Treez
nav: Providers
network: true
overview: 'Treez publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Attachment API, Attribute API, Attributecategory API, and 35 more. Tagged areas include Cannabis, Point-of-Sale, Retail, Dispensary, and Inventory.


  The Treez catalog on APIs.io includes 1 Spectral governance ruleset.


  Treez''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Treez Plans Pricing
  plan_count: 1
  slug: treez-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Treez Rate Limits
  slug: treez-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Treez API Rules
  rule_count: 46
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 12
  slug: treez-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.0
  coverage:
    artifact_dirs: 35
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 53.4
    developer_ergonomics: 64.5
    discoverability: 90.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/treez/treez-2026-09-02T164204.png
security:
- kind: authentication
  name: Treez Authentication
  slug: treez-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Treez Domain Security
  slug: treez-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: treez-authenticate
  slug: treez-authenticate
  url: https://artifacts.apis.io/treez/skills/treez-authenticate.md
- name: treez-catalog-product-onboarding
  slug: treez-catalog-product-onboarding
  url: https://artifacts.apis.io/treez/skills/treez-catalog-product-onboarding.md
- name: treez-ecommerce-order-intake
  slug: treez-ecommerce-order-intake
  url: https://artifacts.apis.io/treez/skills/treez-ecommerce-order-intake.md
- name: treez-inbound-invoice-receiving
  slug: treez-inbound-invoice-receiving
  url: https://artifacts.apis.io/treez/skills/treez-inbound-invoice-receiving.md
- name: treez-menu-sync
  slug: treez-menu-sync
  url: https://artifacts.apis.io/treez/skills/treez-menu-sync.md
slug: treez
tags:
- Cannabis
- Point-of-Sale
- Retail
- Dispensary
- Inventory
- E-Commerce
- Payments
- Compliance
- Track and Trace
- Metrc
- Product Catalog
- Customer Data
website: https://www.treez.io/
---
