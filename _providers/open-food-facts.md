---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: Open Food Facts Agentic Access
  operation_count: 136
  slug: open-food-facts-agentic-access
  summary_line: 136 operations · 46 acting
api_count: 8
apis:
- baseURL: https://world.openfoodfacts.org
  baseurl_source: spec
  description: The Cgi API from Open Food Facts — 1 operation(s) for cgi.
  name: Open Food Facts Cgi API
  phrasing_intents:
  - id: legacySuggest
    intent: Suggest taxonomy terms
    question: Can I get suggested tags for a term in a taxonomy?
  phrasing_ops: 1
  slug: open-food-facts-cgi-api
- baseURL: https://world.openfoodfacts.org
  baseurl_source: spec
  description: The Product API from Open Food Facts — 3 operation(s) for product.
  name: Open Food Facts Product API
  phrasing_intents:
  - id: getProductByBarcode
    intent: Get a product by barcode
    question: How do I look up a product's details from its barcode?
  - id: getProductByBarcodeJson
    intent: Get a product by barcode as JSON
    question: Is there a JSON extension for retrieving a product by barcode?
  - id: getProductV3
    intent: Get a product via the v3 API
    question: Is there a v3 endpoint for retrieving a product by barcode?
  phrasing_ops: 3
  slug: open-food-facts-product-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: spec
  conformant_ops: 0
  description: The Search API from Open Food Facts — 1 operation(s) for search.
  name: Open Food Facts Search API
  phrasing_intents:
  - id: get-search
    intent: Search products by category, brand or country
    question: Which products are sold in a given country?
  - id: search_search_post
    intent: Search products with a POST body query
    question: Can I send a long search query in a POST body?
  - id: search_get_search_get
    intent: Search products with a Lucene query
    question: Can I search products with a Lucene query?
  phrasing_ops: 3
  slug: open-food-facts-search-api
- baseURL: https://world.openfoodfacts.org
  baseurl_source: spec
  conformant_ops: 3
  description: The Taxonomy API from Open Food Facts — 1 operation(s) for taxonomy.
  name: Open Food Facts Taxonomy API
  phrasing_intents:
  - id: get-api-v3-taxonomy-canonicalize-tags
    intent: Convert local tags to canonical tags
    question: Which canonical tag matches a French ingredient label like sucre?
  - id: get-api-v3-taxonomy-display-tags
    intent: Get localized display names for canonical tags
    question: How do I show a product's ingredients in the shopper's language?
  - id: get-api-v3-taxonomy_suggestions-taxonomy
    intent: Suggest taxonomy entries for autocomplete
    question: What ingredient suggestions should I show when a user types sugar in a product edit form?
  - id: getTaxonomy
    intent: Look up canonical taxonomy entries
    question: What are the canonical categories, labels and ingredients in the Open Food Facts taxonomy?
  phrasing_ops: 4
  slug: open-food-facts-taxonomy-api
- baseURL: https://world.openfoodfacts.org
  baseurl_source: spec
  description: The Taxonomy Suggestions API from Open Food Facts — 1 operation(s) for taxonomy suggestions.
  name: Open Food Facts Taxonomy Suggestions API
  phrasing_intents:
  - id: taxonomySuggestions
    intent: Suggest taxonomy terms for a tag type
    question: Can I autocomplete a new tag for a product, like brand or ingredients?
  phrasing_ops: 1
  slug: open-food-facts-taxonomy-suggestions-api
- baseURL: https://api.folksonomy.openfoodfacts.org
  baseurl_source: declared
  description: The Admin - Property Management API from Open Food Facts — 3 operation(s) for admin - property management.
  name: Open Food Facts Admin - Property Management API
  phrasing_intents:
  - id: check_property_clash_admin_property_check_clash_post
    intent: Check whether renaming a property would clash
    question: Would renaming a property affect products that already have the new property?
  - id: rename_property_admin_property_rename_post
    intent: Rename a property across all products
    question: How do I rename a property like brand to manufacturer across every product?
  - id: delete_property_admin_property_delete
    intent: Delete a property from all products
    question: How do I remove a property like ingredients from every product?
  phrasing_ops: 3
  slug: open-food-facts-admin-property-management-api
- baseURL: https://api.folksonomy.openfoodfacts.org
  baseurl_source: declared
  description: The Admin - Value Management API from Open Food Facts — 2 operation(s) for admin - value management.
  name: Open Food Facts Admin - Value Management API
  phrasing_intents:
  - id: replace_value_admin_value_replace_post
    intent: Replace a folksonomy value across products
    question: How do I correct a wrong tag value across every product that has it?
  - id: delete_value_admin_value_delete
    intent: Delete a folksonomy value from all products
    question: How do I remove a tag value from every product that carries it?
  phrasing_ops: 2
  slug: open-food-facts-admin-value-management-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The auth API from Open Food Facts — 2 operation(s) for auth.
  name: Open Food Facts Auth API
  phrasing_intents:
  - id: auth_create
    intent: Get an API bearer token
    question: How do I get a bearer token to authenticate my API requests?
  - id: session_retrieve
    intent: Check my current session
    question: Is my API session still valid?
  - id: session_destroy
    intent: Log out and destroy my session
    question: How do I log out of the API?
  phrasing_ops: 3
  slug: open-food-facts-auth-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: Endpoints for user authentication and session management.
  name: Open Food Facts Authentication API
  phrasing_intents:
  - id: get-cgi-session.pl
    intent: Get a session cookie for writing
    question: How do I get a session cookie to write to Open Food Facts?
  - id: authentication_auth_post
    intent: Get a bearer token from username and password
    question: How do I exchange my username and password for a bearer token?
  - id: authentication_by_cookie_auth_by_cookie_post
    intent: Get a bearer token from a session cookie
    question: How do I turn my Open Food Facts session cookie into a bearer token?
  phrasing_ops: 3
  slug: open-food-facts-authentication-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Autocomplete API from Open Food Facts — 1 operation(s) for autocomplete.
  name: Open Food Facts Autocomplete API
  phrasing_intents:
  - id: taxonomy_autocomplete_autocomplete_get
    intent: Autocomplete a product search term
    question: How do I suggest product names as a user types?
  phrasing_ops: 1
  slug: open-food-facts-autocomplete-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The badges API from Open Food Facts — 3 operation(s) for badges.
  name: Open Food Facts Badges API
  phrasing_intents:
  - id: badges_list
    intent: List price badges
    question: Which price badges are available for products?
  - id: badges_retrieve
    intent: Get a price badge
    question: What does a specific price badge show?
  - id: badges_users_list
    intent: List users of a price badge
    question: Which users have added a given price badge?
  phrasing_ops: 3
  slug: open-food-facts-badges-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The challenges API from Open Food Facts — 2 operation(s) for challenges.
  name: Open Food Facts Challenges API
  phrasing_intents:
  - id: challenges_list
    intent: List price challenges
    question: What price challenges are currently underway?
  - id: challenges_retrieve
    intent: Get a price challenge
    question: How do I look up one price challenge by id?
  phrasing_ops: 2
  slug: open-food-facts-challenges-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Document API from Open Food Facts — 1 operation(s) for document.
  name: Open Food Facts Document API
  phrasing_intents:
  - id: get_document_document__identifier__get
    intent: Get an Open Food Facts document
    question: How do I fetch a product document by its ID?
  phrasing_ops: 1
  slug: open-food-facts-document-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Flags API from Open Food Facts — 3 operation(s) for flags.
  name: Open Food Facts Flags API
  phrasing_intents:
  - id: get_flags_api_v1_flags_get
    intent: List all flags
    question: What flags have been raised across Open Food Facts?
  - id: create_flag_api_v1_flags_post
    intent: Flag a product or image
    question: How do I report a problem with a product or its image?
  - id: get_flag_api_v1_flags__flag_id__get
    intent: Get a flag
    question: What are the details of one flag?
  - id: get_flags_by_ticket_batch_api_v1_flags_batch_post
    intent: List flags for tickets
    question: How do I see all flags for a set of tickets?
  phrasing_ops: 4
  slug: open-food-facts-flags-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Health API from Open Food Facts — 1 operation(s) for health.
  name: Open Food Facts Health API
  phrasing_intents:
  - id: healthcheck_health_get
    intent: Check the API health
    question: Is the API up and responding?
  phrasing_ops: 1
  slug: open-food-facts-health-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for uploading, cropping, rotating, and managing product images.
  name: Open Food Facts Images API
  phrasing_intents:
  - id: get-cgi-product_image_upload.pl
    intent: Upload a product image via CGI
    question: How do I upload a photo of a product's front label through the CGI endpoint?
  - id: post-cgi-product_image_crop.pl
    intent: Crop and rotate an existing product image
    question: How do I crop an existing product photo to focus on the ingredients label?
  - id: get-cgi-product_image_crop.pl
    intent: Rotate an existing product image
    question: Can I rotate a product photo by 90 degrees clockwise through the CGI endpoint?
  - id: post-cgi-product_image_unselect.pl
    intent: Unselect a product photo
    question: How do I unselect a photo that was chosen for a product?
  - id: post-api-v3-product-code-images
    intent: Upload a product image (v3 API)
    question: How do I upload a product image as base64 on the v3 API?
  - id: delete-api-v3-product-code-images-uploaded-imgid
    intent: Delete an uploaded product image
    question: How do I delete an image I uploaded for a product?
  phrasing_ops: 6
  slug: open-food-facts-images-api
- baseURL: https://api.folksonomy.openfoodfacts.org
  baseurl_source: declared
  conformant_ops: 1
  description: Browse available keys and their possible values
  name: Open Food Facts Keys & Values API
  phrasing_intents:
  - id: keys_list_keys_get
    intent: List folksonomy keys
    question: What folksonomy keys exist in Open Food Facts?
  - id: get_unique_values_values__k__get
    intent: List unique values of a folksonomy key
    question: Which values are used for a given folksonomy key?
  phrasing_ops: 2
  slug: open-food-facts-keys-values-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: Return different knowledge panels based on the facet provided.
  name: Open Food Facts Knowledge Panel API
  phrasing_intents:
  - id: knowledge_panel_knowledge_panel_get
    intent: Get a knowledge panel for a product facet
    question: What does a category or brand look like on a product page?
  phrasing_ops: 1
  slug: open-food-facts-knowledge-panel-api
- baseURL: https://world.openfoodfacts.org
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for retrieving knowledge panels for tags and categories.
  name: Open Food Facts Knowledge Panels API
  phrasing_intents:
  - id: get-api-v3-tag-tagtype-tag_or_tagid
    intent: Get knowledge panels for a tag
    question: What does the knowledge panel show for a food category tag?
  - id: get-api-v3-external-sources
    intent: List external knowledge panel sources
    question: Which external knowledge panel sources are configured on the server?
  phrasing_ops: 2
  slug: open-food-facts-knowledge-panels-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The locations API from Open Food Facts — 7 operation(s) for locations.
  name: Open Food Facts Locations API
  phrasing_intents:
  - id: locations_list
    intent: List price locations
    question: Which places sell a product at the lowest price?
  - id: locations_create
    intent: Add a price location
    question: How do I add a store location where I sell products?
  - id: locations_retrieve
    intent: Get a price location
    question: What details are stored for one price location?
  - id: locations_compare_retrieve
    intent: Compare prices at two locations
    question: Which of two stores sells a product cheapest?
  - id: locations_nearby_list
    intent: Find price locations nearby
    question: Which stores sell a product near my location?
  - id: locations_osm_retrieve
    intent: Get an OSM location
    question: What OSM location corresponds to a given ID and type?
  - id: locations_osm_countries_list
    intent: List OSM countries with price locations
    question: Which countries have price locations in OpenStreetMap?
  - id: locations_osm_countries_cities_list
    intent: List OSM cities in a country
    question: Which cities in a country have price locations mapped in OSM?
  phrasing_ops: 8
  slug: open-food-facts-locations-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Metrics API from Open Food Facts — 1 operation(s) for metrics.
  name: Open Food Facts Metrics API
  phrasing_intents:
  - id: metrics_metrics_get
    intent: Get Prometheus metrics
    question: Where do I get the Prometheus metrics for Open Food Facts?
  phrasing_ops: 1
  slug: open-food-facts-metrics-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The moderation API from Open Food Facts — 4 operation(s) for moderation.
  name: Open Food Facts Moderation API
  phrasing_intents:
  - id: flags_list
    intent: List price and proof flags
    question: Which price flags are open on a product?
  - id: flags_partial_update
    intent: Close a price or proof flag
    question: How do I close a flag on a price?
  - id: prices_flag_create
    intent: Flag a price as wrong
    question: How do I report a wrong price on a product?
  - id: proofs_flag_create
    intent: Flag a price proof as wrong
    question: How do I report a fake price proof?
  phrasing_ops: 4
  slug: open-food-facts-moderation-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for retrieving nutrition-related data and facts.
  name: Open Food Facts Nutrients API
  phrasing_intents:
  - id: get-cgi-nutrients.pl
    intent: Get a product's nutrition facts table
    question: How do I show the nutrition facts table for a product?
  phrasing_ops: 1
  slug: open-food-facts-nutrients-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Nutripatrol API from Open Food Facts — 1 operation(s) for nutripatrol.
  name: Open Food Facts Nutripatrol API
  phrasing_intents:
  - id: main_page__get
    intent: Open the Nutripatrol home page
    question: What does the Nutripatrol page look like?
  phrasing_ops: 1
  slug: open-food-facts-nutripatrol-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: Endpoints for optical character recognition on product labels.
  name: Open Food Facts OCR API
  phrasing_intents:
  - id: get-cgi-ingredients.pl
    intent: Recognize ingredients from a product label
    question: Can I read the ingredients list from a product's label with OCR?
  phrasing_ops: 1
  slug: open-food-facts-ocr-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Off Test API from Open Food Facts — 1 operation(s) for off test.
  name: Open Food Facts Off Test API
  phrasing_intents:
  - id: html_search_off_test_get
    intent: Search the Open Food Facts test index
    question: How do I search the Open Food Facts test index for a product?
  phrasing_ops: 1
  slug: open-food-facts-off-test-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Open Food Facts Knowledge Panels API API from Open Food Facts — 1 operation(s) for open food facts knowledge panels api.
  name: Open Food Facts Open Food Facts Knowledge Panels API
  phrasing_intents:
  - id: hello__get
    intent: Say hello to the knowledge panels API
    question: Is the knowledge panels API up and running?
  phrasing_ops: 1
  slug: open-food-facts-open-food-facts-knowledge-panels-api-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints for personalized search and recommendations.
  name: Open Food Facts Personal Search API
  phrasing_intents:
  - id: get-attribute-groups
    intent: List personal search attributes
    question: Which attributes can I use to personalize product search?
  - id: get-preferences
    intent: Get personal search preference weights
    question: How are my personal search preferences weighted?
  phrasing_ops: 2
  slug: open-food-facts-personal-search-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The price-tags API from Open Food Facts — 2 operation(s) for price-tags.
  name: Open Food Facts Price Tags API
  phrasing_intents:
  - id: price_tags_list
    intent: List price tags
    question: Which price tags have been added to Open Food Facts recently?
  - id: price_tags_create
    intent: Add a price tag annotation
    question: How do I add a price tag for a product image?
  - id: price_tags_retrieve
    intent: Get a price tag
    question: What price and bounding box does a specific price tag have?
  - id: price_tags_partial_update
    intent: Update a price tag
    question: Can I change the status of a price tag?
  - id: price_tags_destroy
    intent: Delete a price tag
    question: How do I remove a price tag annotation?
  phrasing_ops: 5
  slug: open-food-facts-price-tags-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The prices API from Open Food Facts — 4 operation(s) for prices.
  name: Open Food Facts Prices API
  phrasing_intents:
  - id: prices_list
    intent: List product prices
    question: What is the price of a product in a given store?
  - id: prices_create
    intent: Add a price for a product
    question: How do I add a store price for a product?
  - id: prices_retrieve
    intent: Get a price record
    question: What price and date are recorded for a price record?
  - id: prices_partial_update
    intent: Edit a price record
    question: Can I correct a price I already added?
  - id: prices_destroy
    intent: Delete a price record
    question: How do I remove a price I added by mistake?
  - id: prices_history_list
    intent: List a price's history
    question: What has changed on a price record over time?
  - id: prices_stats_retrieve
    intent: Get price statistics
    question: What is the average price of a product?
  phrasing_ops: 7
  slug: open-food-facts-prices-api
- baseURL: https://world.openfoodfacts.org
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for retrieving product attribute groups and user preference importance values.
  name: Open Food Facts Product Attributes API
  phrasing_intents:
  - id: get-api-v3-preferences
    intent: List preference importance values
    question: What importance values are used to score products?
  - id: get-api-v3-4-attribute-groups
    intent: List attribute groups and attributes
    question: What attribute groups and attributes exist?
  phrasing_ops: 2
  slug: open-food-facts-product-attributes-api
- baseURL: https://api.folksonomy.openfoodfacts.org
  baseurl_source: declared
  description: CRUD operations for product tags and properties
  name: Open Food Facts Product Tags API
  phrasing_intents:
  - id: product_tags_list_product__product__get
    intent: List tags on a product
    question: What tags are already on a product?
  - id: product_tag_product__product___k__get
    intent: Get one tag on a product
    question: What value is set for a specific tag on a product?
  - id: product_tag_delete_product__product___k__delete
    intent: Delete a product tag
    question: How do I remove a tag from a product?
  - id: product_tag_list_versions_product__product___k__versions_get
    intent: List versions of a tag
    question: Which versions exist for a tag on a product?
  - id: product_tag_update_product_put
    intent: Update a product tag
    question: How do I change the value of an existing tag?
  - id: product_tag_add_product_post
    intent: Add a tag to a product
    question: How do I add a new tag to a product?
  phrasing_ops: 6
  slug: open-food-facts-product-tags-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for managing product data and information.
  name: Open Food Facts Products API
  phrasing_intents:
  - id: get-product-by-code
    intent: Get a product by barcode (legacy CGI)
    question: How do I fetch a product's details by barcode using the older CGI endpoint?
  - id: post-cgi-product_jqm2.pl
    intent: Edit or create a product via CGI
    question: How do I add a new product or edit an existing one with the CGI form endpoint?
  - id: get-api-v3-product-code
    intent: Get a product by barcode (v3 API)
    question: What does the v3 API return for a product when I pass its barcode?
  - id: patch-api-v3-product-code
    intent: Create or update a product (v3 API)
    question: How do I create a product with the v3 API by sending structured JSON?
  - id: post-api-v3-product_revert
    intent: Revert a product to a previous revision
    question: How do I roll back a product to an earlier revision?
  - id: product_stats_products_stats_get
    intent: Get product tag statistics
    question: How many products carry a given tag, like vegan or gluten-free?
  - id: product_list_products_get
    intent: List products matching tags
    question: Which products carry a particular tag?
  - id: products_list
    intent: List products (v1 API)
    question: How do I list products with a given brand or nutriscore grade?
  phrasing_ops: 12
  slug: open-food-facts-products-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The proofs API from Open Food Facts — 9 operation(s) for proofs.
  name: Open Food Facts Proofs API
  phrasing_intents:
  - id: proofs_list
    intent: List price proof images
    question: Which price proof images were uploaded in a given month?
  - id: proofs_retrieve
    intent: Get a price proof image
    question: What price and date are recorded on a specific proof image?
  - id: proofs_partial_update
    intent: Edit a price proof image
    question: Can I change the currency or date on a price proof?
  - id: proofs_destroy
    intent: Delete a price proof image
    question: How do I remove a price proof image from Open Food Facts?
  - id: proofs_history_list
    intent: List edits to a price proof
    question: Who changed a price proof and when?
  - id: proofs_drafts_list
    intent: List my draft price proofs
    question: What price proof drafts have I saved but not submitted?
  - id: proofs_drafts_retrieve
    intent: Get a draft price proof
    question: What is stored in one of my unsent price proof drafts?
  - id: proofs_drafts_partial_update
    intent: Finalize a draft price proof
    question: How do I submit a saved price proof draft with its full metadata?
  phrasing_ops: 13
  slug: open-food-facts-proofs-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The receipt-items API from Open Food Facts — 2 operation(s) for receipt-items.
  name: Open Food Facts Receipt Items API
  phrasing_intents:
  - id: receipt_items_list
    intent: List receipt items
    question: Which items are on a receipt proof?
  - id: receipt_items_create
    intent: Add an item to a receipt
    question: How do I add a product price to a receipt?
  - id: receipt_items_retrieve
    intent: Get a receipt item
    question: What price and order does one receipt item have?
  - id: receipt_items_partial_update
    intent: Update a receipt item
    question: Can I change the price on a receipt item?
  - id: receipt_items_destroy
    intent: Delete a receipt item
    question: How do I remove an item from a receipt?
  phrasing_ops: 5
  slug: open-food-facts-receipt-items-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: Render html based on knowledge panels.
  name: Open Food Facts Render to HTML API
  phrasing_intents:
  - id: render_html_render_to_html_get
    intent: Render a knowledge panel for a product facet
    question: Can I get a knowledge panel for a product category rendered as HTML?
  phrasing_ops: 1
  slug: open-food-facts-render-to-html-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Robots.txt API from Open Food Facts — 1 operation(s) for robots.txt.
  name: Open Food Facts Robots.txt API
  phrasing_intents:
  - id: robots_txt_robots_txt_get
    intent: Get the site's robots.txt
    question: Which URLs does the Open Food Facts web crawler respect?
  phrasing_ops: 1
  slug: open-food-facts-robots-txt-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Schema API from Open Food Facts — 1 operation(s) for schema.
  name: Open Food Facts Schema API
  phrasing_intents:
  - id: api_schema_retrieve
    intent: Get the Open Prices API schema
    question: What OpenAPI schema does the Open Prices API use?
  phrasing_ops: 1
  slug: open-food-facts-schema-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Search A Licious API API from Open Food Facts — 1 operation(s) for search a licious api.
  name: Open Food Facts Search A Licious API
  phrasing_intents:
  - id: off_demo__get
    intent: Open the Search-a-licious demo
    question: Where is the Search-a-licious demo?
  phrasing_ops: 1
  slug: open-food-facts-search-a-licious-api-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Stats API from Open Food Facts — 1 operation(s) for stats.
  name: Open Food Facts Stats API
  phrasing_intents:
  - id: get_stats_api_v1_stats_get
    intent: Get ticket status counts for recent days
    question: How many tickets have been opened each day over the last 31 days?
  phrasing_ops: 1
  slug: open-food-facts-stats-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Status API from Open Food Facts — 1 operation(s) for status.
  name: Open Food Facts Status API
  phrasing_intents:
  - id: status_api_v1_status_get
    intent: Check the service health
    question: Is the Open Food Facts service up right now?
  phrasing_ops: 1
  slug: open-food-facts-status-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for getting suggestions to aid in product editing.
  name: Open Food Facts Suggestions API
  phrasing_intents:
  - id: get-cgi-suggest.pl
    intent: Suggest values for a product field
    question: What packaging shapes contain a given term?
  phrasing_ops: 1
  slug: open-food-facts-suggestions-api
- baseURL: https://api.folksonomy.openfoodfacts.org
  baseurl_source: declared
  conformant_ops: 2
  description: System health and general API information
  name: Open Food Facts System API
  phrasing_intents:
  - id: hello__get
    intent: Say hello to the folksonomy server
    question: Is the folksonomy server up?
  - id: pong_ping_get
    intent: Check the server is up
    question: Is the Open Food Facts server responding?
  phrasing_ops: 2
  slug: open-food-facts-system-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The Tickets API from Open Food Facts — 3 operation(s) for tickets.
  name: Open Food Facts Tickets API
  phrasing_intents:
  - id: get_tickets_api_v1_tickets_get
    intent: List open tickets
    question: What tickets are open on Open Food Facts?
  - id: get_ticket_api_v1_tickets__ticket_id__get
    intent: Get a ticket
    question: How do I look up a single ticket by ID?
  - id: update_ticket_status_api_v1_tickets__ticket_id__status_put
    intent: Change a ticket's status
    question: How do I close or reopen a ticket?
  phrasing_ops: 3
  slug: open-food-facts-tickets-api
- baseURL: https://api.folksonomy.openfoodfacts.org
  baseurl_source: declared
  description: The User API from Open Food Facts — 1 operation(s) for user.
  name: Open Food Facts User API
  phrasing_intents:
  - id: get_user_info_user_me_get
    intent: Get my user roles
    question: Am I an admin or moderator on Open Food Facts?
  phrasing_ops: 1
  slug: open-food-facts-user-api
- baseURL: https://world.openfoodfacts.net
  baseurl_source: declared
  description: The users API from Open Food Facts — 3 operation(s) for users.
  name: Open Food Facts Users API
  phrasing_intents:
  - id: users_list
    intent: List users who have added prices
    question: Which Open Food Facts users have added the most prices?
  - id: users_retrieve
    intent: Get a user profile
    question: What profile information is stored for a user?
  - id: users_badges_list
    intent: List a user's badges
    question: Which badges has a user earned?
  phrasing_ops: 3
  slug: open-food-facts-users-api
artifact_total: 64
collections:
- collection_type: open
  name: Open Food Facts Cgi API
  slug: open-open-food-facts-cgi-api
- collection_type: open
  name: Open Food Facts Cgi Product API
  slug: open-open-food-facts-product-api
- collection_type: open
  name: Open Food Facts Cgi Search API
  slug: open-open-food-facts-search-api
- collection_type: open
  name: Open Food Facts Cgi Taxonomy API
  slug: open-open-food-facts-taxonomy-api
- collection_type: open
  name: Open Food Facts Cgi Taxonomy Suggestions API
  slug: open-open-food-facts-taxonomy-suggestions-api
- collection_type: open
  name: Open Food Facts API
  slug: open-open-food-facts
common:
- group: other
  href: https://artifacts.apis.io/open-food-facts/capabilities/open-food-facts-capability-edges.yml
  title: Open Food Facts Business Capability Map
  type: CapabilityMap
  url: capabilities/open-food-facts-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/open-food-facts/overlays/open-food-facts-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-food-facts-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/open-food-facts/overlays/open-food-facts-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-food-facts-api-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/open-food-facts/overlays/open-food-facts-open-prices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-food-facts-open-prices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/open-food-facts/overlays/open-food-facts-search-a-licious-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-food-facts-search-a-licious-overlay.yaml
- group: other
  href: https://artifacts.apis.io/open-food-facts/overlays/open-food-facts-folksonomy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-food-facts-folksonomy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/open-food-facts/overlays/open-food-facts-facets-knowledge-panels-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-food-facts-facets-knowledge-panels-overlay.yaml
- group: other
  href: https://artifacts.apis.io/open-food-facts/overlays/open-food-facts-nutripatrol-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-food-facts-nutripatrol-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/open-food-facts/scopes/open-food-facts-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/open-food-facts-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://world.openfoodfacts.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openfoodfacts.github.io/openfoodfacts-server/api/
- group: docs
  title: ''
  type: Documentation
  url: https://openfoodfacts.github.io/openfoodfacts-server/
- group: docs
  title: ''
  type: APIReference
  url: https://openfoodfacts.github.io/openfoodfacts-server/api/ref-v2/
- group: start
  title: ''
  type: GettingStarted
  url: https://openfoodfacts.github.io/openfoodfacts-server/api/tutorial-off-api/
- group: operate
  title: ''
  type: Support
  url: https://forum.openfoodfacts.org/
- group: operate
  title: ''
  type: Roadmap
  url: https://wiki.openfoodfacts.org/Roadmap
- group: start
  title: ''
  type: SignUp
  url: https://world.openfoodfacts.org/cgi/user.pl
- group: commercial
  title: ''
  type: TermsOfService
  url: https://world.openfoodfacts.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://world.openfoodfacts.org/privacy
- group: agent
  href: https://artifacts.apis.io/open-food-facts/agentic-access/open-food-facts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-food-facts-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-food-facts/security/open-food-facts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/open-food-facts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/open-food-facts/security/open-food-facts-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/open-food-facts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/open-food-facts/security/open-food-facts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-food-facts-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openfoodfacts
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/open-food-facts
- group: company
  title: ''
  type: Blog
  url: https://blog.openfoodfacts.org/en/feed/
- group: build
  href: https://artifacts.apis.io/open-food-facts/packages/open-food-facts-packages.yml
  title: ''
  type: Packages
  url: packages/open-food-facts-packages.yml
- group: build
  href: https://artifacts.apis.io/open-food-facts/packages/open-food-facts-packages.yml
  title: ''
  type: SDKs
  url: packages/open-food-facts-packages.yml
- group: design
  href: https://artifacts.apis.io/open-food-facts/components/open-food-facts-components.yml
  title: ''
  type: Components
  url: components/open-food-facts-components.yml
- group: agent
  href: https://artifacts.apis.io/open-food-facts/well-known/open-food-facts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/open-food-facts-well-known.yml
- group: auth
  href: https://artifacts.apis.io/open-food-facts/well-known/open-food-facts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/open-food-facts-security.txt
- group: auth
  href: https://artifacts.apis.io/open-food-facts/authentication/open-food-facts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-food-facts-authentication.yml
- group: design
  href: https://artifacts.apis.io/open-food-facts/errors/open-food-facts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-food-facts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-food-facts/conventions/open-food-facts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/open-food-facts-conventions.yml
- group: design
  href: https://artifacts.apis.io/open-food-facts/conformance/open-food-facts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-food-facts-conformance.yml
- group: design
  href: https://artifacts.apis.io/open-food-facts/lifecycle/open-food-facts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/open-food-facts-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openfoodfacts.org/
- group: operate
  href: https://artifacts.apis.io/open-food-facts/lifecycle/open-food-facts-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/open-food-facts-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/open-food-facts/changelog/open-food-facts-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/open-food-facts-changelog.yml
- group: operate
  href: https://artifacts.apis.io/open-food-facts/rate-limits/open-food-facts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-food-facts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-food-facts/plans/open-food-facts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-food-facts-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/open-food-facts/sandbox/open-food-facts-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/open-food-facts-sandbox.yml
- group: design
  href: https://artifacts.apis.io/open-food-facts/vocabulary/open-food-facts-taxonomies.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-food-facts-taxonomies.yml
- group: design
  href: https://artifacts.apis.io/open-food-facts/data-model/open-food-facts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-food-facts-data-model.yml
- group: agent
  href: https://artifacts.apis.io/open-food-facts/llms/open-food-facts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-food-facts-llms.txt
- group: agent
  href: https://artifacts.apis.io/open-food-facts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/open-food-facts/finops/open-food-facts-finops.yml
  title: ''
  type: FinOps
  url: finops/open-food-facts-finops.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/openfoodfacts/robotoff/blob/4019f07251fb12191c445c852009cd8135b848de/.spectral.yml
- group: commercial
  href: https://artifacts.apis.io/open-food-facts/terms/open-food-facts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/open-food-facts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/open-food-facts/privacy/open-food-facts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/open-food-facts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/open-food-facts/eligibility/open-food-facts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/open-food-facts-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/open-food-facts/data-license/open-food-facts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/open-food-facts-data-license.yml
created: '2025-03-01'
description: Open Food Facts is a collaborative, free and open database of food products from around the world, built by everyone for everyone. Anyone can scan a barcode and contribute product data, and the whole database is published under the Open Database License so it can be re-used for any purpose. The project publishes a documented public HTTP API for reading and writing product data, plus a family of companion services — Open Prices, Search-a-licious full-text search, the Folksonomy engine, facet knowledge panels and the NutriPatrol moderation API — alongside official SDKs in Python, JavaScript, Dart, Ruby, PHP and Go.
finops:
- has_sources: true
  method: derived
  name: Open Food Facts Finops
  primary_unit: ''
  service_category: ''
  slug: open-food-facts-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-food-facts.png
layout: provider
modified: '2026-09-17'
name: Open Food Facts
nav: Providers
network: true
overview: 'Open Food Facts publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 46 APIs, including Cgi API, Product API, Search API, and 43 more. Tagged areas include Food, Nutrition, Open Data, Product Data, and Barcodes.


  The Open Food Facts catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Food Facts'' developer surface includes documentation, API reference, getting-started guide, support, signup flow, engineering blog, authentication, and 45 more developer resources.'
plans:
- name: Open Food Facts Plans Pricing
  plan_count: 0
  slug: open-food-facts-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Open Food Facts Rate Limits
  slug: open-food-facts-rate-limits
rules:
- authorship: provider
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Open Food Facts — robotoff rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: open-food-facts-robotoff-spectral-rules
scopes:
- name: Open Food Facts Scopes
  scope_count: 0
  slug: open-food-facts-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 67.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.04
      facet: regulatory
      mean: 13.3
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 60.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.19
  coverage:
    artifact_dirs: 41
    catalog_earned: 67.0
    catalog_earned_first_party: 32.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 65.2
    contract_quality: 53.0
    developer_ergonomics: 71.5
    discoverability: 62.5
    operational_transparency: 83.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 67.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 43.5
      derived: 0
      marker_coverage: 58.7
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/open-food-facts/open-food-facts-2026-06-20T190753.png
security:
- kind: authentication
  name: Open Food Facts Authentication
  slug: open-food-facts-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Open Food Facts Domain Security
  slug: open-food-facts-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Open Food Facts Vulnerability Disclosure
  slug: open-food-facts-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: open-food-facts-contribute-product-edit
  slug: open-food-facts-contribute-product-edit
  url: https://artifacts.apis.io/open-food-facts/skills/open-food-facts-contribute-product-edit.md
- name: open-food-facts-lookup-product-by-barcode
  slug: open-food-facts-lookup-product-by-barcode
  url: https://artifacts.apis.io/open-food-facts/skills/open-food-facts-lookup-product-by-barcode.md
- name: open-food-facts-search-products
  slug: open-food-facts-search-products
  url: https://artifacts.apis.io/open-food-facts/skills/open-food-facts-search-products.md
slug: open-food-facts
tags:
- Food
- Nutrition
- Open Data
- Product Data
- Barcodes
- Taxonomy
- Prices
- Search
- Food and Beverage
website: https://world.openfoodfacts.org/
---
