---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: EUMETSAT Agentic Access
  operation_count: 135
  slug: eumetsat-agentic-access
  summary_line: 135 operations · 35 acting
api_count: 14
apis:
- description: EUMETView GeoServer OGC services (WMS 1.3.0, WFS 2.0.0, WCS 2.0) publishing EUMETSAT satellite imagery and products as map layers, features and coverages.
  name: EUMETSAT EUMETView OGC Web Services
  slug: eumetsat-eumetview-ogc-web-services
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Aggregation Analyse API from EUMETSAT — 1 operation(s) for aggregation analyse.
  name: EUMETSAT Aggregation Analyse API
  phrasing_intents:
  - id: POST_aggregation_analyse
    intent: Run an aggregation analysis on files
    question: How do I get the result of an aggregation analysis for a product and input files?
  phrasing_ops: 1
  slug: eumetsat-aggregation-analyse-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Aggregations API from EUMETSAT — 1 operation(s) for aggregations.
  name: EUMETSAT Aggregations API
  phrasing_intents:
  - id: GET_aggregations
    intent: List aggregation types for a product
    question: Which aggregations can I create for a certain satellite product?
  phrasing_ops: 1
  slug: eumetsat-aggregations-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Backends API from EUMETSAT — 2 operation(s) for backends.
  name: EUMETSAT Backends API
  phrasing_intents:
  - id: GET_backends
    intent: List data backends
    question: Which backends are available for a given product?
  - id: GET_backends-backendId
    intent: Get a backend
    question: What does a specific backend do and how do I look it up?
  phrasing_ops: 2
  slug: eumetsat-backends-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Body Selections API from EUMETSAT — 2 operation(s) for body selections.
  name: EUMETSAT Body Selections API
  phrasing_intents:
  - id: GET_body_selections
    intent: List body selection configurations
    question: Which custom body selections have I saved for a product and format?
  - id: POST_body_selections
    intent: Create a body selection configuration
    question: How do I save a custom body selection for a product and format?
  - id: GET_body_selections-body_selectionId
    intent: Get a body selection configuration
    question: What does a specific body selection configuration contain?
  - id: PUT_body_selections-body_selectionId
    intent: Update a body selection configuration
    question: How do I change the body selection in an existing configuration?
  - id: DELETE_body_selections-body_selectionId
    intent: Delete a body selection configuration
    question: How do I delete a saved body selection configuration?
  phrasing_ops: 5
  slug: eumetsat-body-selections-api
- baseURL: https://api.eumetsat.int/data/browse/1.0.0
  baseurl_source: contract
  description: The Callback API from EUMETSAT — 1 operation(s) for callback.
  name: EUMETSAT Callback API
  phrasing_intents:
  - id: getCallback
    intent: Get the callback URL
    question: Where is my callback URL set?
  phrasing_ops: 1
  slug: eumetsat-callback-api
- baseURL: https://api.eumetsat.int/cart-api/0.0.1
  baseurl_source: contract
  description: Cart Controller
  name: EUMETSAT Cart Controller API
  phrasing_intents:
  - id: retrieveCartAsMetalinkUsingGET
    intent: Download a user's cart as a metalink
    question: How do I download the files in my cart as a metalink?
  - id: retrieveCartItemsUsingGET
    intent: List the items in a user's cart
    question: What products are in my cart?
  - id: addCartItemUsingPOST
    intent: Add a single product to a user's cart
    question: How do I add a satellite product to my cart?
  - id: emptyCartUsingDELETE_1
    intent: Empty a user's cart
    question: How do I clear everything out of my cart?
  - id: addCartItemsUsingPATCH
    intent: Add several products to a user's cart
    question: Can I add many products to my cart at once?
  - id: deleteCartItemsUsingPATCH
    intent: Delete items from a user's cart by ID
    question: Can I remove specific items from my data store cart by their IDs?
  - id: getItemsByDownloadUrlUsingPOST
    intent: Check which products by URL are in a user's cart
    question: Which of these download URLs are already in my cart?
  - id: retrieveCartItemUsingGET
    intent: Get one item from a user's cart
    question: What are the details of a specific cart item?
  phrasing_ops: 10
  slug: eumetsat-cart-controller-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Chains API from EUMETSAT — 2 operation(s) for chains.
  name: EUMETSAT Chains API
  phrasing_intents:
  - id: GET_chains
    intent: List customisation chains
    question: Which customisation chains exist for a given product and format?
  - id: POST_chains
    intent: Create a customisation chain
    question: How do I create a customisation chain for a product and format?
  - id: GET_chains-chainId
    intent: Get a customisation chain
    question: What filters and aggregation does a specific chain use?
  - id: PUT_chains-chainId
    intent: Update a customisation chain
    question: How do I change the filters on an existing chain?
  - id: DELETE_chains-chainId
    intent: Delete a customisation chain
    question: How do I delete a customisation chain?
  phrasing_ops: 5
  slug: eumetsat-chains-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Compressions API from EUMETSAT — 1 operation(s) for compressions.
  name: EUMETSAT Compressions API
  phrasing_intents:
  - id: GET_compressions
    intent: List compressed output formats for a product
    question: Which compressed formats can I choose for a product's output files?
  phrasing_ops: 1
  slug: eumetsat-compressions-api
- baseURL: https://api.eumetsat.int/product-navigator/0.0.1
  baseurl_source: contract
  conformant_ops: 0
  description: The Csw API from EUMETSAT — 2 operation(s) for csw.
  name: EUMETSAT Csw API
  phrasing_intents:
  - id: getCswSearch
    intent: Search CSW records with a GET
    question: Can I search CSW records with a simple GET request?
  - id: postCswSearch
    intent: Search CSW records with a POST body
    question: Can I send a complex CSW search in a POST body?
  - id: getCsw*
    intent: Query the Catalog Service Web (CSW) catalog
    question: How do I search a discovery catalog of EUMETSAT data?
  phrasing_ops: 3
  slug: eumetsat-csw-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Customisations API from EUMETSAT — 4 operation(s) for customisations.
  name: EUMETSAT Customisations API
  phrasing_intents:
  - id: GET_customisations
    intent: List data customisation jobs
    question: Which data customisation jobs have I run?
  - id: POST_customisations
    intent: Launch a data customisation job
    question: How do I run a customisation on a shapefile and product paths?
  - id: DELETE_customisations
    intent: Delete data tailored for my customisations
    question: How do I wipe all the tailored data for a set of customisation IDs?
  - id: PATCH_customisations_delete
    intent: Delete customisation output and logs
    question: Can I remove only the output products and logs of customisations?
  - id: GET_customisations-customisationId
    intent: Get a customisation job
    question: What is the status of one customisation job?
  - id: PUT_customisations-customisationId
    intent: Update a customisation job
    question: Can I change the status of an existing customisation job?
  - id: DELETE_customisations-customisationId
    intent: Delete one customisation job
    question: Can I delete a single customisation job?
  - id: GET_customisations-customisationId-log
    intent: Get a customisation job's log
    question: Where can I read the processing log of a customisation?
  phrasing_ops: 8
  slug: eumetsat-customisations-api
- baseURL: https://api.eumetsat.int/data/search-products/1.0.0
  baseurl_source: contract
  description: The Description Document API from EUMETSAT — 1 operation(s) for description document.
  name: EUMETSAT Description Document API
  phrasing_intents:
  - id: descriptionDocument
    intent: Get an OpenSearch description document
    question: Where is the OpenSearch description document for the catalogue?
  phrasing_ops: 1
  slug: eumetsat-description-document-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Dir Entries API from EUMETSAT — 1 operation(s) for dir entries.
  name: EUMETSAT Dir Entries API
  phrasing_intents:
  - id: GET_dir_entries
    intent: List files and sizes in a directory
    question: What files are in a directory and how big are they?
  phrasing_ops: 1
  slug: eumetsat-dir-entries-api
- baseURL: https://api.eumetsat.int/data/browse/1.0.0
  baseurl_source: contract
  conformant_ops: 1
  description: Search and discover EUMETSAT Data.
  name: EUMETSAT Discovery API
  phrasing_intents:
  - id: getOverview
    intent: Get the Data Store overview
    question: What collections are available in the EUMETSAT Data Store?
  - id: getFootprint
    intent: Get a GEO product footprint
    question: Can I get the footprint for a GEO product at a given longitude?
  - id: getFootprintFeatures
    intent: Get footprint features for a GEO product
    question: Can I get the footprint features for a GEO product at a longitude?
  - id: getCollections
    intent: List Data Store collections
    question: Which collections are available in the Data Store?
  - id: getCollectionByID
    intent: Get a Data Store collection
    question: What metadata does a specific Data Store collection have?
  - id: getProductByID
    intent: Get a product's metadata
    question: What metadata does a specific product have?
  - id: getCollectionByIDDates
    intent: List available years for a collection
    question: Which years are available for a collection?
  - id: getCollectionByIDDatesYear
    intent: List available months for a year in a collection
    question: Which months are available for a given year in a collection?
  phrasing_ops: 25
  slug: eumetsat-discovery-api
- baseURL: https://api.eumetsat.int/data/download/1.0.0
  baseurl_source: contract
  description: Download EUMETSAT Online EO Data.
  name: EUMETSAT Download API
  phrasing_intents:
  - id: downloadProductByID
    intent: Download a product as a compressed SIP
    question: How do I download a product as a compressed SIP file?
  - id: downloadProductsBrowseGraphicByID
    intent: Download a product's browse graphic
    question: Can I download the browse image of a product by its ID?
  - id: downloadProductsMetadataByID
    intent: Download a product's metadata
    question: How do I download the metadata of a product by its ID?
  - id: downloadProductFileByID
    intent: Download a specific file from a product
    question: Can I download one specific file inside a product?
  - id: downloadProductByPlatform
    intent: Download a product by satellite and time
    question: How do I download a product from a specific satellite at a given time?
  - id: downloadProductByMinute
    intent: Download a product at a minute
    question: Can I download the product that was available at a given minute?
  - id: downloadBrowseByPlatform
    intent: Download a product's browse image by satellite and time
    question: How do I download a browse image for a satellite at a given time?
  - id: downloadBrowseByMinute
    intent: Download a product's browse image at a minute
    question: Can I download a browse image for the product available at a given minute?
  phrasing_ops: 14
  slug: eumetsat-download-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Features API from EUMETSAT — 1 operation(s) for features.
  name: EUMETSAT Features API
  phrasing_intents:
  - id: GET_features
    intent: List supported customisation functions
    question: Which customisation functions are available for a product and format?
  phrasing_ops: 1
  slug: eumetsat-features-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Filters API from EUMETSAT — 2 operation(s) for filters.
  name: EUMETSAT Filters API
  phrasing_intents:
  - id: GET_filters
    intent: List band filters
    question: Which band filters are available for a product?
  - id: POST_filters
    intent: Add a custom filter
    question: How do I add a custom filter for a product?
  - id: GET_filters-filterId
    intent: Get a band filter
    question: What bands does a given filter cover?
  - id: PUT_filters-filterId
    intent: Update a band filter
    question: How do I change the bands of an existing filter?
  - id: DELETE_filters-filterId
    intent: Delete a band filter
    question: Can I remove a filter I no longer use?
  phrasing_ops: 5
  slug: eumetsat-filters-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Formats API from EUMETSAT — 2 operation(s) for formats.
  name: EUMETSAT Formats API
  phrasing_intents:
  - id: GET_formats
    intent: List supported output formats
    question: Which output formats can I convert my data to?
  - id: GET_formats-formatId
    intent: Get one output format
    question: What does a specific output format support?
  phrasing_ops: 2
  slug: eumetsat-formats-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Info API from EUMETSAT — 1 operation(s) for info.
  name: EUMETSAT Info API
  phrasing_intents:
  - id: GET_info
    intent: Get Data Tailor configuration info
    question: What version of Data Tailor is installed?
  phrasing_ops: 1
  slug: eumetsat-info-api
- baseURL: https://api.eumetsat.int/data/browse/1.0.0
  baseurl_source: contract
  description: The Login API from EUMETSAT — 1 operation(s) for login.
  name: EUMETSAT Login API
  phrasing_intents:
  - id: getLogin
    intent: Check the login status
    question: Am I currently logged in to the EUMETSAT Data Store?
  phrasing_ops: 1
  slug: eumetsat-login-api
- baseURL: https://api.eumetsat.int/data/browse/1.0.0
  baseurl_source: contract
  description: The Logout API from EUMETSAT — 1 operation(s) for logout.
  name: EUMETSAT Logout API
  phrasing_intents:
  - id: getLogout
    intent: Log out of the EUMETSAT Data Store
    question: How do I log out of the EUMETSAT Data Store?
  phrasing_ops: 1
  slug: eumetsat-logout-api
- baseURL: https://api.eumetsat.int/userPreferences/0.0.2
  baseurl_source: contract
  description: The Preferences API from EUMETSAT — 4 operation(s) for preferences.
  name: EUMETSAT Preferences API
  phrasing_intents:
  - id: postPreferences
    intent: Save a user preference
    question: How do I save a user preference for my account?
  - id: patchPreferencesById
    intent: Update a user preference
    question: How do I change an existing user preference?
  - id: getPreferencesSearchFindByType
    intent: Find user preferences by type
    question: Which user preferences of a given type exist?
  - id: getPreferencesSharedById
    intent: Get a shared preference
    question: How do I retrieve a preference that was shared with me?
  phrasing_ops: 4
  slug: eumetsat-preferences-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Products API from EUMETSAT — 3 operation(s) for products.
  name: EUMETSAT Products API
  phrasing_intents:
  - id: GET_products
    intent: List supported input product types
    question: Which input product types does Data Tailor currently support?
  - id: POST_products
    intent: Add a supported input product type
    question: How do I add a new input product type to Data Tailor?
  - id: GET_products-productId
    intent: Get information about one product type
    question: What information is available for a single supported product type?
  - id: GET_products-productId-bands
    intent: List the bands of a product type
    question: Which bands or channels does a product type have?
  phrasing_ops: 4
  slug: eumetsat-products-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Projections API from EUMETSAT — 2 operation(s) for projections.
  name: EUMETSAT Projections API
  phrasing_intents:
  - id: GET_projections
    intent: List reprojection options
    question: Which map projections can I reproject a satellite product into?
  - id: GET_projections-projectionId
    intent: Get a reprojection option
    question: What does a specific projection option support?
  phrasing_ops: 2
  slug: eumetsat-projections-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Quicklook Formats API from EUMETSAT — 2 operation(s) for quicklook formats.
  name: EUMETSAT Quicklook Formats API
  phrasing_intents:
  - id: GET_quicklook_formats
    intent: List quicklook formats for a product and format
    question: Which quicklook formats can I generate for a given satellite product?
  - id: GET_quicklook_formats-formatId
    intent: Get a quicklook format
    question: What does a specific quicklook format produce?
  phrasing_ops: 2
  slug: eumetsat-quicklook-formats-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Quicklook Nodatacolors API from EUMETSAT — 2 operation(s) for quicklook nodatacolors.
  name: EUMETSAT Quicklook Nodatacolors API
  phrasing_intents:
  - id: GET_quicklook_nodatacolors
    intent: List colours for no-data in quicklooks
    question: Which colours can I use to show no-data in a quicklook for a product and format?
  - id: GET_quicklook_nodatacolors-nodatacolorId
    intent: Get one no-data colour
    question: What does a specific no-data colour look like in a quicklook?
  phrasing_ops: 2
  slug: eumetsat-quicklook-nodatacolors-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Quicklook Resample Methods API from EUMETSAT — 2 operation(s) for quicklook resample methods.
  name: EUMETSAT Quicklook Resample Methods API
  phrasing_intents:
  - id: GET_quicklook_resample_methods
    intent: List resampling methods for quicklooks
    question: Which resampling methods can I use when generating quicklook images?
  - id: GET_quicklook_resample_methods-resample_methodId
    intent: Get one quicklook resample method
    question: What are the details of a specific quicklook resampling method?
  phrasing_ops: 2
  slug: eumetsat-quicklook-resample-methods-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Quicklook Stretch Methods API from EUMETSAT — 2 operation(s) for quicklook stretch methods.
  name: EUMETSAT Quicklook Stretch Methods API
  phrasing_intents:
  - id: GET_quicklook_stretch_methods
    intent: List quicklook stretch methods for a product
    question: Which stretch methods can I apply to quicklook images of a product?
  - id: GET_quicklook_stretch_methods-stretch_methodId
    intent: Get one quicklook stretch method
    question: What does a specific quicklook stretch method do?
  phrasing_ops: 2
  slug: eumetsat-quicklook-stretch-methods-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Quicklooks API from EUMETSAT — 2 operation(s) for quicklooks.
  name: EUMETSAT Quicklooks API
  phrasing_intents:
  - id: GET_quicklooks
    intent: List available quicklook configurations
    question: Which quicklook configurations exist for a given product and format?
  - id: POST_quicklooks
    intent: Create a custom quicklook configuration
    question: How do I save a custom quicklook with a resampling and stretching method?
  - id: GET_quicklooks-quicklookId
    intent: Get a quicklook configuration
    question: What resampling and stretching settings does a saved quicklook use?
  - id: PUT_quicklooks-quicklookId
    intent: Update a quicklook configuration
    question: Can I change the resampling method on an existing quicklook?
  - id: DELETE_quicklooks-quicklookId
    intent: Delete a quicklook configuration
    question: How do I remove a saved quicklook configuration?
  phrasing_ops: 5
  slug: eumetsat-quicklooks-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Report Quota API from EUMETSAT — 1 operation(s) for report quota.
  name: EUMETSAT Report Quota API
  phrasing_intents:
  - id: GET_report_quota
    intent: Report user space quota and usage
    question: How much of my user quota am I using?
  phrasing_ops: 1
  slug: eumetsat-report-quota-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Resample Methods API from EUMETSAT — 1 operation(s) for resample methods.
  name: EUMETSAT Resample Methods API
  phrasing_intents:
  - id: GET_resample_methods
    intent: List resampling methods for a product and format
    question: Which resampling methods can I use to customise a product into a given output format?
  phrasing_ops: 1
  slug: eumetsat-resample-methods-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Rois API from EUMETSAT — 2 operation(s) for rois.
  name: EUMETSAT Rois API
  phrasing_intents:
  - id: GET_rois
    intent: List pre-configured regions of interest
    question: Which predefined ROIs can I use for a given satellite product?
  - id: POST_rois
    intent: Create a custom region of interest
    question: How do I define my own custom ROI box for a region?
  - id: GET_rois-roiId
    intent: Get a pre-configured ROI
    question: What coordinates does a predefined ROI cover?
  - id: PUT_rois-roiId
    intent: Update a pre-configured ROI
    question: Can I change the coordinates of an existing ROI?
  - id: DELETE_rois-roiId
    intent: Delete a pre-configured ROI
    question: How do I remove a predefined ROI I no longer need?
  phrasing_ops: 5
  slug: eumetsat-rois-api
- baseURL: https://api.eumetsat.int/data/search-products/1.0.0
  baseurl_source: contract
  description: Search EUMETSAT Online EO Data
  name: EUMETSAT Search API
  phrasing_intents:
  - id: searchProducts
    intent: Search satellite products
    question: Can I search EUMETSAT satellite products by title?
  phrasing_ops: 1
  slug: eumetsat-search-api
- baseURL: https://api.eumetsat.int/elastic-csw/1.0.0
  baseurl_source: contract
  description: The Service API from EUMETSAT — 1 operation(s) for service.
  name: EUMETSAT Service API
  phrasing_intents:
  - id: getService
    intent: Send an OGC API request
    question: How do I send a KVP request to the OGC API endpoint?
  - id: postService
    intent: Send an XML/POX OGC request
    question: How do I send an XML request to the OGC API endpoint?
  phrasing_ops: 2
  slug: eumetsat-service-api
- baseURL: https://api.eumetsat.int/health/1.0.0
  baseurl_source: contract
  conformant_ops: 1
  description: The Status API from EUMETSAT — 1 operation(s) for status.
  name: EUMETSAT Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the gateway health status
    question: Is the gateway up and responding to health checks?
  phrasing_ops: 1
  slug: eumetsat-status-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The Stretch Methods API from EUMETSAT — 1 operation(s) for stretch methods.
  name: EUMETSAT Stretch Methods API
  phrasing_intents:
  - id: GET_stretch_methods
    intent: List image stretch methods
    question: Which stretch methods are available for a product?
  phrasing_ops: 1
  slug: eumetsat-stretch-methods-api
- baseURL: https://api.eumetsat.int/data/subscribe/0.0.1
  baseurl_source: contract
  description: Subscription Controller
  name: EUMETSAT Subscription Controller API
  phrasing_intents:
  - id: retrieveSubscriptionsUsingGET
    intent: List my data store subscriptions
    question: Which subscriptions am I currently subscribed to?
  - id: createNewSubscriptionUsingPOST
    intent: Subscribe to a data store collection
    question: How do I subscribe to a collection in the data store?
  - id: retrieveSubscriptionUsingGET
    intent: Get one subscription
    question: What are the details of a single subscription?
  - id: deleteSubscriptionUsingDELETE
    intent: Delete a subscription
    question: How do I cancel a subscription?
  phrasing_ops: 4
  slug: eumetsat-subscription-controller-api
- baseURL: https://api.eumetsat.int/data/browse/1.0.0
  baseurl_source: contract
  conformant_ops: 0
  description: The Swagger.json API from EUMETSAT — 1 operation(s) for swagger.json.
  name: EUMETSAT Swagger.json API
  phrasing_intents:
  - id: getSwaggerJson
    intent: Get the API's OpenAPI document
    question: Where can I download the OpenAPI JSON for the EUMETSAT Data Store?
  phrasing_ops: 1
  slug: eumetsat-swagger-json-api
- baseURL: https://api.eumetsat.int/userInfo/0.0.2
  baseurl_source: contract
  description: User Info Api Controller
  name: EUMETSAT User Info API Controller API
  phrasing_intents:
  - id: userInfoUsingGET
    intent: Get my user account info
    question: What user account is my API key signed in as?
  phrasing_ops: 1
  slug: eumetsat-user-info-api-controller-api
- baseURL: https://api.eumetsat.int/epcs/0.1.0
  baseurl_source: declared
  description: The User Info API from EUMETSAT — 1 operation(s) for user info.
  name: EUMETSAT User Info API
  phrasing_intents:
  - id: GET_user_info
    intent: Get my user configuration
    question: What user configuration is stored for my user ID?
  phrasing_ops: 1
  slug: eumetsat-user-info-api
- baseURL: https://api.eumetsat.int/userPreferences/0.0.2
  baseurl_source: contract
  description: $ Proxy 121
  name: EUMETSAT UserPreference Entity API
  phrasing_intents:
  - id: findAllUserPreferenceUsingGET_1
    intent: List user preferences
    question: Which preferences have I saved across my user account?
  - id: findOneUserPreferenceUsingGET
    intent: Get one user preference
    question: What is the value of a single preference I saved?
  - id: saveUserPreferenceUsingPUT
    intent: Save a user preference
    question: How do I save a user preference as a logged-in user?
  - id: deleteUserPreferenceUsingDELETE
    intent: Delete a user preference
    question: How do I remove a preference I no longer need?
  phrasing_ops: 4
  slug: eumetsat-userpreference-entity-api
artifact_total: 91
common:
- group: other
  href: https://artifacts.apis.io/eumetsat/capabilities/eumetsat-capability-edges.yml
  title: EUMETSAT Business Capability Map
  type: CapabilityMap
  url: capabilities/eumetsat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eumetsat/agentic-access/eumetsat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eumetsat-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/eumetsat/rate-limits/eumetsat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eumetsat-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/eumetsat/rules/eumetsat-rules.yml
  title: ''
  type: Spectral
  url: rules/eumetsat-rules.yml
- group: design
  href: https://artifacts.apis.io/eumetsat/json-ld/eumetsat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eumetsat-context.jsonld
- group: design
  href: https://artifacts.apis.io/eumetsat/vocabulary/eumetsat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eumetsat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eumetsat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eumetsat/data-model/eumetsat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eumetsat-data-model.yml
- group: operate
  href: https://artifacts.apis.io/eumetsat/changelog/eumetsat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eumetsat-changelog.yml
- group: design
  href: https://artifacts.apis.io/eumetsat/lifecycle/eumetsat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eumetsat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eumetsat/errors/eumetsat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eumetsat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eumetsat/conformance/eumetsat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eumetsat-conformance.yml
- group: other
  href: https://artifacts.apis.io/eumetsat/overlays/eumetsat-data-store-browse-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eumetsat-data-store-browse-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/eumetsat/llms/eumetsat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eumetsat-llms.txt
- group: agent
  href: https://artifacts.apis.io/eumetsat/well-known/eumetsat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eumetsat-well-known.yml
- group: other
  href: https://artifacts.apis.io/eumetsat/hosts/eumetsat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eumetsat-hosts.yml
- group: build
  href: https://artifacts.apis.io/eumetsat/packages/eumetsat-packages.yml
  title: ''
  type: SDKs
  url: packages/eumetsat-packages.yml
- group: build
  href: https://artifacts.apis.io/eumetsat/packages/eumetsat-packages.yml
  title: ''
  type: Packages
  url: packages/eumetsat-packages.yml
- group: auth
  href: https://artifacts.apis.io/eumetsat/authentication/eumetsat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eumetsat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eumetsat/security/eumetsat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eumetsat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eumetsat.int
- group: start
  title: ''
  type: DeveloperPortal
  url: https://user.eumetsat.int/data-access
- group: docs
  title: ''
  type: Documentation
  url: https://user.eumetsat.int/resources/user-guides/data-store-detailed-guide
- group: start
  title: ''
  type: GettingStarted
  url: https://user.eumetsat.int/resources/user-guides/getting-started-using-data
- group: operate
  title: ''
  type: FAQ
  url: https://user.eumetsat.int/resources/user-guides/frequently-asked-questions-for-data-store
- group: operate
  title: ''
  type: ChangeLog
  url: https://user.eumetsat.int/resources/user-guides/data-store-release-changelog
- group: start
  title: ''
  type: Login
  url: https://api.eumetsat.int/api-key/
- group: operate
  title: ''
  type: Support
  url: https://www.eumetsat.int/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.eumetsat.int/news/latest-news
- group: company
  title: ''
  type: Newsroom
  url: https://www.eumetsat.int/news/features
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eumetsat
- group: build
  title: ''
  type: GitLab
  url: https://gitlab.eumetsat.int/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/eumetsat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eumetsat.int/about-us/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eumetsat.int/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/eumetsat/terms/eumetsat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eumetsat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eumetsat/privacy/eumetsat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eumetsat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eumetsat/eligibility/eumetsat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eumetsat-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eumetsat/data-license/eumetsat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eumetsat-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eumetsat/skills
created: '2026-10-18'
description: EUMETSAT, the European Organisation for the Exploitation of Meteorological Satellites, is an intergovernmental organisation that operates Europe's meteorological satellites (Meteosat, Metop, MTG, Metop-SG) and Copernicus missions. Through its User Portal and Data Store it provides satellite data to users via web interfaces and REST APIs on api.eumetsat.int (browse, search, download, Data Tailor customisation, API key and token management), plus the EUMDAC Python data access client.
image: https://www-cdn.eumetsat.int/files/2026-01/EUM40_40%20-%20logo%20White%20Long.png
json_schemas:
- name: Aggregation
  property_count: 3
  slug: eumetsat-aggregation
- name: Backend
  property_count: 12
  slug: eumetsat-backend
- name: Body_Selection
  property_count: 5
  slug: eumetsat-body-selection
- name: CartItemDto
  property_count: 8
  slug: eumetsat-cart-item-dto
- name: CartItemResource
  property_count: 2
  slug: eumetsat-cart-item-resource
- name: CartSummaryResource
  property_count: 2
  slug: eumetsat-cart-summary-resource
- name: Chain
  property_count: 9
  slug: eumetsat-chain
- name: CollectionPlusProducts
  property_count: 3
  slug: eumetsat-collection-plus-products
- name: Collection
  property_count: 2
  slug: eumetsat-collection
- name: Collections
  property_count: 2
  slug: eumetsat-collections
- name: Compression
  property_count: 5
  slug: eumetsat-compression
- name: Customisation
  property_count: 8
  slug: eumetsat-customisation
- name: DirEntry
  property_count: 4
  slug: eumetsat-dir-entry
- name: EarthObservation
  property_count: 5
  slug: eumetsat-earth-observation
- name: Feature
  property_count: 1
  slug: eumetsat-feature
- name: Filter
  property_count: 4
  slug: eumetsat-filter
- name: Format
  property_count: 4
  slug: eumetsat-format
- name: Info
  property_count: 3
  slug: eumetsat-info
- name: Metalink
  property_count: 1
  slug: eumetsat-metalink
- name: PagedResources«CartItemResource»
  property_count: 3
  slug: eumetsat-paged-resources-cart-item-resource
- name: Polygon
  property_count: 2
  slug: eumetsat-polygon
- name: Product
  property_count: 5
  slug: eumetsat-product
- name: Products
  property_count: 3
  slug: eumetsat-products
- name: Projection
  property_count: 4
  slug: eumetsat-projection
- name: QuicklookFormat
  property_count: 4
  slug: eumetsat-quicklook-format
- name: QuicklookNodatacolor
  property_count: 4
  slug: eumetsat-quicklook-nodatacolor
- name: QuicklookResampleMethod
  property_count: 2
  slug: eumetsat-quicklook-resample-method
- name: Quicklook
  property_count: 8
  slug: eumetsat-quicklook
- name: QuicklookStretchMethod
  property_count: 3
  slug: eumetsat-quicklook-stretch-method
- name: ReportQuota
  property_count: 7
  slug: eumetsat-report-quota
- name: ResampleMethod
  property_count: 2
  slug: eumetsat-resample-method
- name: Resource_UserPreference
  property_count: 10
  slug: eumetsat-resource-user-preference
- name: Resources«CartItemResource»
  property_count: 2
  slug: eumetsat-resources-cart-item-resource
- name: Resources_UserPreference
  property_count: 2
  slug: eumetsat-resources-user-preference
- name: Roi
  property_count: 4
  slug: eumetsat-roi
- name: Status
  property_count: 1
  slug: eumetsat-status
- name: StretchMethod
  property_count: 3
  slug: eumetsat-stretch-method
- name: SubscriptionFilterDto
  property_count: 8
  slug: eumetsat-subscription-filter-dto
- name: User_info
  property_count: 3
  slug: eumetsat-user-info
- name: UserPreference
  property_count: 9
  slug: eumetsat-user-preference
jsonld:
- class_count: 56
  name: Eumetsat Context
  property_count: 156
  slug: eumetsat-context
layout: provider
modified: '2026-10-18'
name: EUMETSAT
nav: Providers
network: true
overview: 'EUMETSAT publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Aggregation Analyse API, Aggregations API, Backends API, and 38 more. Tagged areas include Company, Earth Observation, Satellite, Meteorology, and Weather.


  The EUMETSAT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EUMETSAT''s developer surface includes changelog, authentication, documentation, getting-started guide, FAQ, support, engineering blog, and 33 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 5
  name: EUMETSAT Rate Limits
  slug: eumetsat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: EUMETSAT API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 3
    warn: 1
  slug: eumetsat-rules
scopes:
- name: EUMETSAT Scopes
  scope_count: 0
  slug: eumetsat-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 13.3
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.91
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 63.6
    developer_ergonomics: 27.3
    discoverability: 80.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eumetsat/eumetsat-2026-11-03T131734.png
security:
- kind: authentication
  name: EUMETSAT Authentication
  slug: eumetsat-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: EUMETSAT Domain Security
  slug: eumetsat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: eumetsat-customise-products-with-data-tailor
  slug: eumetsat-customise-products-with-data-tailor
  url: https://artifacts.apis.io/eumetsat/skills/eumetsat-customise-products-with-data-tailor.md
- name: eumetsat-manage-data-subscriptions
  slug: eumetsat-manage-data-subscriptions
  url: https://artifacts.apis.io/eumetsat/skills/eumetsat-manage-data-subscriptions.md
- name: eumetsat-search-and-download-products
  slug: eumetsat-search-and-download-products
  url: https://artifacts.apis.io/eumetsat/skills/eumetsat-search-and-download-products.md
slug: eumetsat
tags:
- Company
- Earth Observation
- Satellite
- Meteorology
- Weather
- Climate
- Open Data
- Government
website: https://www.eumetsat.int
---
