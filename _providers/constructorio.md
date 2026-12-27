---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 17
apis:
- description: Remote, anonymously reachable Model Context Protocol server published by Constructor that exposes documentation search/fetch and OpenAPI endpoint discovery tools to AI coding tools such as Claude, Cur
  name: Constructor Documentation MCP Server
  slug: constructor-documentation-mcp-server
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Autocomplete results API from Constructor.io — 1 operation(s) for autocomplete results.
  name: Constructor.io Autocomplete results API
  phrasing_intents:
  - id: v1-autocomplete-get-autocomplete-results
    intent: Get autocomplete suggestions for a prefix
    question: What product suggestions come up when a shopper types a partial word?
  phrasing_ops: 1
  slug: constructorio-autocomplete-results-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Behavioral actions API from Constructor.io — 1 operation(s) for behavioral actions.
  name: Constructor.io Behavioral actions API
  phrasing_intents:
  - id: v1-offline-behavioral-actions-create-actions
    intent: Record offline behavioral actions
    question: How do I send offline purchase or return actions from my store?
  phrasing_ops: 1
  slug: constructorio-behavioral-actions-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Browse collections API from Constructor.io — 1 operation(s) for browse collections.
  name: Constructor.io Browse collections API
  phrasing_intents:
  - id: v1-browse-get-browse-collections
    intent: List browse collections
    question: What browse collections are available to shoppers?
  phrasing_ops: 1
  slug: constructorio-browse-collections-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Browse facets API from Constructor.io — 3 operation(s) for browse facets.
  name: Constructor.io Browse facets API
  phrasing_intents:
  - id: v1-browse-get-browse-facets
    intent: List browse facets
    question: Which facets can shoppers filter by on the browse page?
  - id: v1-browse-get-browse-facet-options
    intent: List values of one browse facet
    question: What values does a particular browse facet offer?
  - id: v1-browse-get-browse-facets-with-options
    intent: List browse facets with their values
    question: Can I get every browse facet along with its option values?
  phrasing_ops: 3
  slug: constructorio-browse-facets-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Browse groups API from Constructor.io — 1 operation(s) for browse groups.
  name: Constructor.io Browse groups API
  phrasing_intents:
  - id: v1-browse-get-browse-groups
    intent: Get browse groups for end users
    question: How do I get the browse groups for a shopper?
  phrasing_ops: 1
  slug: constructorio-browse-groups-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Browse results API from Constructor.io — 4 operation(s) for browse results.
  name: Constructor.io Browse results API
  phrasing_intents:
  - id: v1-browse-get-browse-results
    intent: Get browse results for a filter
    question: How do I get the browse results for a product filter like color=blue?
  - id: v1-browse-get-browse-results-by-collection-id
    intent: Get browse results for a collection
    question: How do I get browse results for a product collection?
  - id: v1-browse-get-browse-results-by-group-id
    intent: Get browse results for an item group
    question: How do I get browse results for an item group?
  - id: v1-browse-get-browse-items-results
    intent: Get browse results for item IDs
    question: How do I get browse results for specific product IDs?
  phrasing_ops: 4
  slug: constructorio-browse-results-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Catalog API from Constructor.io — 1 operation(s) for catalog.
  name: Constructor.io Catalog API
  phrasing_intents:
  - id: v1-catalog-create-or-replace-catalog
    intent: Replace the full catalog
    question: How do I upload a brand-new catalog to replace everything?
  - id: v1-catalog-update-catalog
    intent: Update the catalog with delta files
    question: How do I send only new or changed items to update the catalog?
  phrasing_ops: 2
  slug: constructorio-catalog-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Collections API from Constructor.io — 4 operation(s) for collections.
  name: Constructor.io Collections API
  phrasing_intents:
  - id: v1-collections-retrieve-collection
    intent: Get one collection
    question: How do I see the filter and items of a single collection?
  - id: v1-collections-replace-collection
    intent: Replace a configuration collection
    question: How do I update an existing collection's filter and display name?
  - id: v1-collections-update-collection
    intent: Update a collection's filter or discoverable setting
    question: How do I make an existing collection discoverable in search?
  - id: v1-collections-delete-collection
    intent: Delete a collection
    question: How do I delete a collection I no longer use?
  - id: v1-collections-retrieve-collections
    intent: List collections
    question: Which collections exist in my site?
  - id: v1-collections-create-collection
    intent: Create a collection
    question: How do I create a new collection of products?
  - id: v1-collections-delete-collection-item
    intent: Remove one item from a collection
    question: How do I take a single product out of a collection?
  - id: v1-collections-retrieve-collection-items
    intent: List a collection's items
    question: What items are in a particular collection?
  phrasing_ops: 10
  slug: constructorio-collections-api
- baseURL: https://display.media-cnstrc.com
  baseurl_source: contract
  description: The Display Ads API from Constructor.io — 2 operation(s) for display ads.
  name: Constructor.io Display Ads API
  phrasing_intents:
  - id: v1-display-ads-retrieve-display-ads
    intent: Get display ads for placement IDs (v1)
    question: Can I still fetch display ads for placement IDs with the older v1 endpoint?
  - id: v2-display-ads-retrieve-display-ads
    intent: Get display ads for placements (v2)
    question: How do I get banner ads for a homepage or carousel placement?
  phrasing_ops: 2
  slug: constructorio-display-ads-api
- baseURL: https://retail.media-cnstrc.com
  baseurl_source: contract
  description: The Engagements API from Constructor.io — 2 operation(s) for engagements.
  name: Constructor.io Engagements API
  phrasing_intents:
  - id: v1-engagements-update
    intent: Suspend or unsuspend an engagement
    question: How do I pause an advertiser's ads by suspending their engagement?
  - id: v1-advertiser-spend-retrieve-advertiser-spend
    intent: Get daily spend for each engagement
    question: How much has each advertiser spent on my index over the last 30 days?
  phrasing_ops: 2
  slug: constructorio-engagements-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Facet campaigns API from Constructor.io — 2 operation(s) for facet campaigns.
  name: Constructor.io Facet campaigns API
  phrasing_intents:
  - id: v1-searchandising-retrieve-facet-rule-campaigns
    intent: List facet campaigns
    question: Which facet campaigns are set up for my search andising section?
  - id: v1-searchandising-create-facet-rule-campaign
    intent: Create a facet campaign
    question: How do I create a facet campaign that refines filters for a section?
  - id: v1-searchandising-get-facet-rule-campaign
    intent: Get a facet campaign
    question: What refined filters and queries does one facet campaign use?
  - id: v1-searchandising-update-facet-rule-campaign
    intent: Update a facet campaign
    question: Can I change the refined filters on an existing facet campaign?
  - id: v1-searchandising-delete-facet-rule-campaign
    intent: Delete a facet campaign
    question: How do I delete a facet campaign I no longer use?
  phrasing_ops: 5
  slug: constructorio-facet-campaigns-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Facets API from Constructor.io — 6 operation(s) for facets.
  name: Constructor.io Facets API
  phrasing_intents:
  - id: v1-facets-retrieve-facets
    intent: List deprecated facet configurations
    question: How do I list all the facet configurations in the deprecated v1 API?
  - id: v1-facets-create-facet
    intent: Create a deprecated facet
    question: How do I add a new facet to the deprecated v1 API?
  - id: v1-facets-create-or-replace-facets
    intent: Replace deprecated facet configurations
    question: How do I overwrite every facet configuration in the deprecated v1 API?
  - id: v1-facets-update-facets
    intent: Update deprecated facet configurations
    question: How do I change several facet configurations at once in the deprecated v1 API?
  - id: v1-facets-retrieve-facet
    intent: Get a deprecated facet
    question: How do I read one facet configuration from the deprecated v1 API?
  - id: v1-facets-replace-facet
    intent: Replace a deprecated facet
    question: How do I overwrite a single facet's configuration in the deprecated v1 API?
  - id: v1-facets-update-facet
    intent: Update a deprecated facet
    question: How do I rename or reposition a facet in the deprecated v1 API?
  - id: v1-facets-delete-facet
    intent: Delete a deprecated facet
    question: How do I remove a facet from the deprecated v1 API?
  phrasing_ops: 23
  slug: constructorio-facets-api
- baseURL: https://image-search.cnstrc.com
  baseurl_source: contract
  description: The Image Search results API from Constructor.io — 2 operation(s) for image search results.
  name: Constructor.io Image Search results API
  phrasing_intents:
  - id: v1-image-search-get-search-results
    intent: Search products by image (deprecated v1)
    question: Can I search products by image with the older v1 image search?
  - id: v2-image-search-retrieve-search-results
    intent: Search products by image
    question: How do I search products by image with multi-item detection?
  phrasing_ops: 2
  slug: constructorio-image-search-results-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Item groups API from Constructor.io — 4 operation(s) for item groups.
  name: Constructor.io Item groups API
  phrasing_intents:
  - id: v2-item-groups-retrieve-item-groups
    intent: List item groups (v2)
    question: Which item groups are in my catalog?
  - id: v2-item-groups-create-or-replace-item-groups
    intent: Create or replace item groups (v2)
    question: How do I bulk load item groups into the catalog?
  - id: v2-item-groups-update-item-groups
    intent: Update item groups (v2)
    question: How do I change the name or parent of existing item groups?
  - id: v2-item-groups-delete-item-groups
    intent: Delete item groups (v2)
    question: How do I remove item groups from the catalog?
  - id: v2-item-groups-retrieve-item-group
    intent: Get an item group (v2)
    question: What are the details of one item group?
  - id: v1-item-groups-retrieve-item-groups
    intent: List item groups (v1, deprecated)
    question: Which item groups does the older v1 API return?
  - id: v1-item-groups-create-item-groups
    intent: Create item groups (v1, deprecated)
    question: How do I add new item groups without touching existing ones?
  - id: v1-item-groups-create-or-replace-item-groups
    intent: Create or replace item groups (v1, deprecated)
    question: How does the v1 API handle item groups that already exist?
  phrasing_ops: 12
  slug: constructorio-item-groups-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Item statistics API from Constructor.io — 2 operation(s) for item statistics.
  name: Constructor.io Item statistics API
  phrasing_intents:
  - id: v1-items-fields-stats-retrieve-items-fields-stats
    intent: List statistics for all item fields
    question: What are the most common brand and size values across my catalog?
  - id: v1-items-fields-stats-retrieve-item-field-stats
    intent: Get statistics for one item field
    question: What values and counts does the brand field have in my catalog?
  phrasing_ops: 2
  slug: constructorio-item-statistics-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Items API from Constructor.io — 2 operation(s) for items.
  name: Constructor.io Items API
  phrasing_intents:
  - id: v2-items-retrieve-items
    intent: List catalog items
    question: How do I pull all the items in my catalog?
  - id: v2-items-create-or-replace-items
    intent: Create or replace catalog items
    question: How do I bulk load new items into the catalog?
  - id: v2-items-update-items
    intent: Update existing catalog items
    question: How do I change the price of existing items?
  - id: v2-items-delete-items
    intent: Delete catalog items
    question: How do I remove items from the catalog?
  - id: v2-items-retrieve-item
    intent: Get one catalog item
    question: What are the details of a single item?
  phrasing_ops: 5
  slug: constructorio-items-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Metadata overrides API from Constructor.io — 2 operation(s) for metadata overrides.
  name: Constructor.io Metadata overrides API
  phrasing_intents:
  - id: metadata-overrides-get-metadata-overrides
    intent: Get metadata overrides for an autocomplete key
    question: What metadata overrides are configured for a given autocomplete key?
  - id: metadata-overrides-post-metadata-override
    intent: Create a metadata override for a field
    question: How do I override a field's value in autocomplete metadata?
  - id: metadata-overrides-patch-metadata-override
    intent: Update a metadata override rule
    question: Can I change the rules of an existing metadata override?
  - id: metadata-overrides-delete-metadata-override
    intent: Delete a metadata override rule
    question: How do I remove an override rule for a field?
  phrasing_ops: 4
  slug: constructorio-metadata-overrides-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Natural language search results API from Constructor.io — 1 operation(s) for natural language search results.
  name: Constructor.io Natural language search results API
  phrasing_intents:
  - id: v1-search-get-natural-language-search-results
    intent: Search products with a spoken query
    question: How do I turn a spoken search phrase into product results?
  phrasing_ops: 1
  slug: constructorio-natural-language-search-results-api
- baseURL: https://offsite-discovery.cnstrc.com
  baseurl_source: contract
  description: Endpoints for retrieving AI-optimized recommendation results for products to use in Offsite Discovery.
  name: Constructor.io Offsite Discovery results API
  phrasing_intents:
  - id: v1-offsite-discovery-recommendations-by-pod-get
    intent: Get offsite discovery results for a pod
    question: How do I get the products recommended in an offsite discovery pod?
  - id: v1-offsite-discovery-browse-results-by-collection-get
    intent: Get offsite discovery results for a collection
    question: How do I get the products recommended for a collection in offsite discovery?
  phrasing_ops: 2
  slug: constructorio-offsite-discovery-results-api
- baseURL: https://product-details.cnstrc.com
  baseurl_source: contract
  description: The Product details API from Constructor.io — 2 operation(s) for product details.
  name: Constructor.io Product details API
  phrasing_intents:
  - id: v1-product-details-get-items
    intent: Get product details for an item
    question: How do I fetch the details of a product item by its ID?
  - id: v1-product-details-get-variations
    intent: Get product details for an item's variations
    question: How do I get the details of a product variation?
  phrasing_ops: 2
  slug: constructorio-product-details-api
- baseURL: https://offsite-discovery.cnstrc.com
  baseurl_source: contract
  description: Endpoints for retrieving individual product resources (e.g., images, URLs) by position.
  name: Constructor.io Product resources API
  phrasing_intents:
  - id: v1-offsite-discovery-recommendation-item-image-url-get
    intent: Get a recommended item's image URL
    question: How do I get the image URL of a product in an offsite discovery recommendation?
  - id: v1-offsite-discovery-recommendation-item-url-get
    intent: Get a recommended item's product link
    question: How do I get the product detail link for a recommended item?
  - id: v1-offsite-discovery-browse-results-by-collection-item-image-url-get
    intent: Get an item's image from a browse collection
    question: How do I get the image URL of a product in a browse collection?
  - id: v1-offsite-discovery-browse-results-by-collection-item-url-get
    intent: Get an item's product link from a browse collection
    question: How do I get the product detail link of a browse collection item?
  phrasing_ops: 4
  slug: constructorio-product-resources-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Quizzes API from Constructor.io — 1 operation(s) for quizzes.
  name: Constructor.io Quizzes API
  phrasing_intents:
  - id: v1-quizzes-retrieve-quiz
    intent: Get a product quiz
    question: How do I see the questions and logic of a product quiz?
  - id: v1-quizzes-create-or-replace-quiz
    intent: Create or replace a product quiz
    question: How do I create a new product quiz?
  - id: v1-quizzes-update-quiz
    intent: Update a product quiz
    question: How do I deactivate a quiz without deleting it?
  - id: v1-quizzes-delete-quiz
    intent: Delete a product quiz
    question: How do I delete a product quiz?
  phrasing_ops: 4
  slug: constructorio-quizzes-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Recommendation results API from Constructor.io — 1 operation(s) for recommendation results.
  name: Constructor.io Recommendation results API
  phrasing_intents:
  - id: v1-recommendations-get-pod-results
    intent: Get AI recommendation results for a pod
    question: How do I get the AI-optimized product recommendations for a recommendation pod?
  phrasing_ops: 1
  slug: constructorio-recommendation-results-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Redirect rules API from Constructor.io — 2 operation(s) for redirect rules.
  name: Constructor.io Redirect rules API
  phrasing_intents:
  - id: v1-redirects-retrieve-redirect-rule
    intent: Get one redirect rule
    question: How do I look up a single redirect rule by ID?
  - id: v1-redirects-replace-redirect-rule
    intent: Replace a redirect rule
    question: How do I overwrite a redirect rule's matches and target URL?
  - id: v1-redirects-update-redirect-rule
    intent: Update a redirect rule
    question: How do I change just the target URL of a redirect rule?
  - id: v1-redirects-delete-redirect-rule
    intent: Delete a redirect rule
    question: How do I permanently remove a redirect rule?
  - id: v1-redirects-retrieve-redirect-rules
    intent: List redirect rules
    question: Which redirect rules are currently active?
  - id: v1-redirects-create-redirect-rule
    intent: Create a redirect rule
    question: How do I create a redirect rule that sends traffic from old URLs to a new page?
  phrasing_ops: 6
  slug: constructorio-redirect-rules-api
- baseURL: https://agent.cnstrc.com
  baseurl_source: contract
  description: The Results API from Constructor.io — 6 operation(s) for results.
  name: Constructor.io Results API
  phrasing_intents:
  - id: v1-asa-retrieve-intent
    intent: Get AI product discovery suggestions from a free-form query
    question: How do I get AI-powered product suggestions from a user's free-form search text?
  - id: v1-asa-retrieve-item-questions
    intent: Get frequently asked questions about an item
    question: What do shoppers most often ask about a particular product?
  - id: v1-asa-retrieve-item-questions-answer
    intent: Get AI answers to questions about an item
    question: Can I get AI answers to a shopper's question about a product?
  - id: v1-quizzes-get-next-question
    intent: Get the next question in a product quiz
    question: What is the next question in a shopper's product quiz?
  - id: v1-quizzes-get-quiz-results
    intent: Get AI quiz results for a shopper
    question: Which products does the AI recommend after a shopper answers a quiz?
  - id: v1-quizzes-get-quiz-results-config
    intent: Get a quiz's results page config
    question: What results page settings does a quiz use?
  phrasing_ops: 6
  slug: constructorio-results-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Search results API from Constructor.io — 1 operation(s) for search results.
  name: Constructor.io Search results API
  phrasing_intents:
  - id: v1-search-get-search-results
    intent: Get AI-optimized search results
    question: How do I get personalized product search results for a keyword?
  phrasing_ops: 1
  slug: constructorio-search-results-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Searchabilities API from Constructor.io — 4 operation(s) for searchabilities.
  name: Constructor.io Searchabilities API
  phrasing_intents:
  - id: v1-searchabilities-retrieve-searchabilities
    intent: List facet searchabilities (v1)
    question: How do I get the searchability settings for a key section with the older v1 API?
  - id: v1-searchabilities-create-or-update-searchabilities
    intent: Upsert facet searchabilities (v1)
    question: How do I set up a section of facet searchabilities through the deprecated v1 endpoint?
  - id: v1-searchabilities-delete-searchabilities
    intent: Delete deprecated searchabilities (v1)
    question: Can I delete several v1 searchabilities at once?
  - id: v1-searchabilities-retrieve-searchability
    intent: Get a deprecated searchability (v1)
    question: What fuzzy and exact settings does one v1 searchability have?
  - id: v1-searchabilities-create-or-update-searchability
    intent: Create or update a deprecated searchability (v1)
    question: How do I make a field fuzzy-searchable in the v1 API?
  - id: v1-searchabilities-delete-searchability
    intent: Delete a deprecated searchability (v1)
    question: Can I delete one v1 searchability without rebuilding the index?
  - id: v2-searchabilities-retrieve-searchabilities
    intent: List searchabilities (v2)
    question: Which fields are searchable in the v2 searchabilities?
  - id: v2-searchabilities-create-or-update-searchabilities
    intent: Bulk upsert facet searchabilities (v2)
    question: How do I update many facet searchability settings in one call with v2?
  phrasing_ops: 12
  slug: constructorio-searchabilities-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Searchandising by User Request Data API from Constructor.io — 2 operation(s) for searchandising by user request data.
  name: Constructor.io Searchandising by User Request Data API
  phrasing_intents:
  - id: v1-searchandising-retrieve-refined-tag
    intent: Get a refined tag
    question: How do I look up the boost and blacklist rules on a refined tag?
  - id: v1-searchandising-create-or-replace-refined-tag
    intent: Create or replace a refined tag
    question: How do I set up boost and blacklist rules on a refined tag?
  - id: v1-searchandising-update-refined-tag
    intent: Update a refined tag
    question: How do I change the boost rules on an existing refined tag?
  - id: v1-searchandising-delete-refined-tag
    intent: Delete a refined tag
    question: How do I remove a refined tag I no longer use?
  - id: v1-searchandising-retreive-refined-tags
    intent: List refined tags
    question: Which refined tags exist in my section?
  phrasing_ops: 5
  slug: constructorio-searchandising-by-user-request-data-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Searchandising campaigns API from Constructor.io — 2 operation(s) for searchandising campaigns.
  name: Constructor.io Searchandising campaigns API
  phrasing_intents:
  - id: v1-searchandising-retrieve-campaigns
    intent: List searchandising campaigns
    question: Which searchandising campaigns are live?
  - id: v1-searchandising-create-campaign
    intent: Create a searchandising campaign
    question: How do I boost certain products in search results?
  - id: v1-searchandising-retrieve-campaign
    intent: Get a searchandising campaign
    question: What queries and filters does a particular campaign use?
  - id: v1-searchandising-update-campaign
    intent: Update a searchandising campaign
    question: Can I change the end date of an existing campaign?
  - id: v1-searchandising-delete-campaign
    intent: Delete a searchandising campaign
    question: How do I remove a searchandising campaign?
  phrasing_ops: 5
  slug: constructorio-searchandising-campaigns-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Searchandising for Browse API from Constructor.io — 3 operation(s) for searchandising for browse.
  name: Constructor.io Searchandising for Browse API
  phrasing_intents:
  - id: v1-searchandising-retrieve-refined-filters
    intent: List refined filters
    question: What refined filters are configured for a browse section?
  - id: v1-searchandising-retrieve-refined-filter
    intent: Get one refined filter
    question: How do I see the rules of a single refined filter?
  - id: v1-searchandising-create-or-replace-refined-filter
    intent: Create or replace a refined filter
    question: How do I set slotting rules for a refined filter?
  - id: v1-searchandising-update-refined-filter
    intent: Update a refined filter
    question: Can I change the slotting rules of an existing refined filter?
  - id: v1-searchandising-delete-refined-filter
    intent: Delete a refined filter
    question: How do I remove a refined filter?
  - id: v1-searchandising-retrieve-refined-filter-rules
    intent: List a refined filter's rules
    question: What slotting and boost rules does a refined filter have?
  - id: v1-searchandising-delete-refined-filter-rules
    intent: Delete all rules of a refined filter
    question: How do I clear every rule from a refined filter?
  phrasing_ops: 7
  slug: constructorio-searchandising-for-browse-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Searchandising for Collections API from Constructor.io — 2 operation(s) for searchandising for collections.
  name: Constructor.io Searchandising for Collections API
  phrasing_intents:
  - id: v1-searchandising-retrieve-refined-collections
    intent: List refined collections
    question: Which refined collections exist for a given key?
  - id: v1-searchandising-retrieve-refined-collection
    intent: Get one refined collection
    question: How do I view the rules of a single refined collection?
  - id: v1-searchandising-create-or-replace-refined-collection
    intent: Create or replace a refined collection
    question: How do I overwrite all rules of a refined collection?
  - id: v1-searchandising-update-refined-collection
    intent: Update a refined collection
    question: How do I change just the boost rules of a refined collection?
  - id: v1-searchandising-delete-refined-collection
    intent: Delete a refined collection
    question: How do I delete a refined collection?
  phrasing_ops: 5
  slug: constructorio-searchandising-for-collections-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Searchandising for Search API from Constructor.io — 2 operation(s) for searchandising for search.
  name: Constructor.io Searchandising for Search API
  phrasing_intents:
  - id: v1-searchandising-retrieve-refined-queries
    intent: List refined queries
    question: Which search terms are being refined for my site?
  - id: v1-searchandising-create-refined-query
    intent: Create a refined query
    question: How do I make a search term get boosted when it matches a product attribute?
  - id: v1-searchandising-retrieve-refined-query
    intent: Get one refined query
    question: What slot rules and boost rules does a specific refined query have?
  - id: v1-searchandising-replace-refined-query
    intent: Replace a refined query
    question: How do I overwrite all rules on a refined query at once?
  - id: v1-searchandising-update-refined-query
    intent: Update a refined query
    question: Can I change just the boost rules on a refined query without touching the rest?
  - id: v1-searchandising-delete-refined-query
    intent: Delete a refined query
    question: How do I remove a refined query I no longer use?
  phrasing_ops: 6
  slug: constructorio-searchandising-for-search-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Sort options API from Constructor.io — 3 operation(s) for sort options.
  name: Constructor.io Sort options API
  phrasing_intents:
  - id: v1-sort-options-retrieve-sort-options
    intent: List sort options
    question: What sort options are configured for my search?
  - id: v1-sort-options-create-or-replace-sort-options
    intent: Replace all sort options
    question: How do I overwrite every sort option in one request?
  - id: v1-sort-options-delete-sort-options
    intent: Delete sort options
    question: How do I remove specific sort options?
  - id: v1-sort-options-create-sort-option
    intent: Add a sort option
    question: How do I add a new sort option?
  - id: v1-sort-options-create-or-replace-sort-option
    intent: Create or replace one sort option
    question: Can I create a sort option that already exists?
  - id: v1-sort-options-update-sort-option
    intent: Update a sort option
    question: How do I change an existing sort option?
  phrasing_ops: 6
  slug: constructorio-sort-options-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Synonym groups API from Constructor.io — 2 operation(s) for synonym groups.
  name: Constructor.io Synonym groups API
  phrasing_intents:
  - id: v1-synonyms-retrieve-synonym
    intent: Get one synonym group
    question: How do I look up a synonym group by its ID?
  - id: v1-synonyms-update-synonym
    intent: Replace a synonym group's synonyms
    question: How do I replace the synonyms in an existing group?
  - id: v1-synonyms-delete-synonym
    intent: Delete a synonym group
    question: How do I remove a synonym group?
  - id: v1-synonyms-list-synonyms
    intent: List synonym groups
    question: Which synonym groups exist for my site?
  - id: v1-synonyms-create-synonym
    intent: Create a synonym group
    question: How do I add a new synonym group?
  - id: v1-synonyms-delete-synonyms
    intent: Delete all synonym groups
    question: How do I clear every synonym group from my site?
  phrasing_ops: 6
  slug: constructorio-synonym-groups-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Synonyms API from Constructor.io — 2 operation(s) for synonyms.
  name: Constructor.io Synonyms API
  phrasing_intents:
  - id: v2-one-way-synonyms-retrieve-one-way-synonym
    intent: Get one one-way synonym
    question: What child phrases does one specific parent synonym have?
  - id: v2-one-way-synonyms-create-one-way-synonym
    intent: Add a one-way synonym
    question: How do I add a parent synonym with its child phrases?
  - id: v2-one-way-synonyms-replace-one-way-synonym
    intent: Replace a one-way synonym's children
    question: How do I overwrite all child phrases of a parent synonym?
  - id: v2-one-way-synonyms-delete-one-way-synonym
    intent: Delete one one-way synonym
    question: How do I remove a parent synonym and its children?
  - id: v2-one-way-synonyms-retrieve-one-way-synonyms
    intent: List one-way synonyms
    question: Which parent synonyms and their children are configured?
  - id: v2-one-way-synonyms-delete-one-way-synonyms
    intent: Bulk delete one-way synonyms by key
    question: How do I clear out one-way synonyms in bulk using the v2 endpoint?
  phrasing_ops: 6
  slug: constructorio-synonyms-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Tasks API from Constructor.io — 2 operation(s) for tasks.
  name: Constructor.io Tasks API
  phrasing_intents:
  - id: v1-tasks-retrieve-tasks
    intent: List catalog tasks
    question: Which catalog tasks are still running?
  - id: v1-tasks-create-task
    intent: Create a catalog task
    question: How do I queue a new catalog task?
  - id: v1-tasks-update-tasks
    intent: Update multiple catalog ingestion tasks
    question: How do I cancel several failed catalog tasks at once?
  - id: v1-tasks-retrieve-task
    intent: Get one catalog task
    question: What is the status of a specific catalog task?
  - id: v1-tasks-update-task
    intent: Cancel or re-run one catalog task
    question: How do I cancel a single queued catalog task?
  phrasing_ops: 5
  slug: constructorio-tasks-api
- baseURL: https://user-profile.cnstrc.com
  baseurl_source: contract
  description: The User preferences API from Constructor.io — 1 operation(s) for user preferences.
  name: Constructor.io User preferences API
  phrasing_intents:
  - id: v1-user-profile-create-preferences
    intent: Create or update user preferences
    question: How do I save a user's preferences for Constructor?
  phrasing_ops: 1
  slug: constructorio-user-preferences-api
- baseURL: https://ac.cnstrc.com
  baseurl_source: declared
  description: The Variations API from Constructor.io — 2 operation(s) for variations.
  name: Constructor.io Variations API
  phrasing_intents:
  - id: v2-variations-retrieve-variations
    intent: List item variations
    question: Which variations are set up for my items?
  - id: v2-variations-create-or-replace-variations
    intent: Create or replace item variations
    question: How do I upload a batch of item variations?
  - id: v2-variations-update-variations
    intent: Update existing item variations
    question: How do I change the price or stock of existing variations?
  - id: v2-variations-delete-variations
    intent: Delete item variations
    question: How do I remove variations I no longer sell?
  - id: v2-variations-retrieve-variation
    intent: Get one item variation
    question: What are the details of a single variation?
  phrasing_ops: 5
  slug: constructorio-variations-api
artifact_total: 67
collections:
- collection_type: open
  name: AI Shopping Agent
  slug: open-constructorio-ai-shopping-agent
- collection_type: open
  name: Autocomplete
  slug: open-constructorio-autocomplete
- collection_type: open
  name: Behavioral actions
  slug: open-constructorio-behavioral-actions
- collection_type: open
  name: Browse
  slug: open-constructorio-browse
- collection_type: open
  name: Catalog Batching Service
  slug: open-constructorio-catalog-batching
- collection_type: open
  name: Catalog management
  slug: open-constructorio-catalog-management
- collection_type: open
  name: Configuration
  slug: open-constructorio-configuration
- collection_type: open
  name: Image Search
  slug: open-constructorio-image-search
- collection_type: open
  name: Offsite Discovery recommendations
  slug: open-constructorio-offsite-discovery-recommendations
- collection_type: open
  name: Product details
  slug: open-constructorio-product-details
- collection_type: open
  name: Quizzes
  slug: open-constructorio-quizzes
- collection_type: open
  name: Recommendations
  slug: open-constructorio-recommendations
- collection_type: open
  name: Retail Media - Display Ads
  slug: open-constructorio-retail-media-display-ads
- collection_type: open
  name: Retail Media
  slug: open-constructorio-retail-media
- collection_type: open
  name: Search
  slug: open-constructorio-search
- collection_type: open
  name: Searchandising
  slug: open-constructorio-searchandising
- collection_type: open
  name: User profile
  slug: open-constructorio-user-profile
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://constructor.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/constructorio/capabilities/constructorio-capability-edges.yml
  title: Constructor.io Business Capability Map
  type: CapabilityMap
  url: capabilities/constructorio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-search-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-autocomplete-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-autocomplete-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-browse-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-browse-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-recommendations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-recommendations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-image-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-image-search-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-ai-shopping-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-ai-shopping-agent-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-catalog-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-catalog-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-catalog-batching-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-catalog-batching-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-configuration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-configuration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-searchandising-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-searchandising-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-quizzes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-quizzes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-offsite-discovery-recommendations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-offsite-discovery-recommendations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-retail-media-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-retail-media-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-retail-media-display-ads-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-retail-media-display-ads-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-product-details-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-product-details-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-behavioral-actions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-behavioral-actions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/constructorio/overlays/constructorio-user-profile-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constructorio-user-profile-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://constructor.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.constructor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.constructor.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.constructor.com/reference/main-readme
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.constructor.com/docs/integrating-with-constructor-retrieving-results-getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.constructor.com/docs/integrating-with-constructor-customer-support-guide
- group: company
  title: ''
  type: Blog
  url: https://constructor.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Constructor-io
- group: start
  title: ''
  type: SignUp
  url: https://info.constructor.com/ecommerce-search-discovery-demo
- group: start
  title: ''
  type: Login
  url: https://app.constructor.io/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://constructor.com/terms-of-service-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://constructor.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://constructor.com/security-and-compliance
- group: operate
  title: ''
  type: StatusPage
  url: https://constructor.status.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://releases.constructor.io/
- group: build
  href: https://artifacts.apis.io/constructorio/packages/constructorio-packages.yml
  title: ''
  type: SDKs
  url: packages/constructorio-packages.yml
- group: build
  href: https://artifacts.apis.io/constructorio/packages/constructorio-packages.yml
  title: ''
  type: Packages
  url: packages/constructorio-packages.yml
- group: build
  href: https://artifacts.apis.io/constructorio/cli/constructorio-cli.yml
  title: ''
  type: CLI
  url: cli/constructorio-cli.yml
- group: design
  href: https://artifacts.apis.io/constructorio/components/constructorio-components.yml
  title: ''
  type: Components
  url: components/constructorio-components.yml
- group: auth
  href: https://artifacts.apis.io/constructorio/authentication/constructorio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/constructorio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/constructorio/scopes/constructorio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/constructorio-scopes.yml
- group: design
  href: https://artifacts.apis.io/constructorio/conventions/constructorio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/constructorio-conventions.yml
- group: design
  href: https://artifacts.apis.io/constructorio/errors/constructorio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/constructorio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/constructorio/lifecycle/constructorio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/constructorio-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.constructor.com/reference/configuration-facets-and-searchabilities-v2-migration-guide
- group: design
  href: https://artifacts.apis.io/constructorio/conformance/constructorio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/constructorio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/constructorio/security/constructorio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/constructorio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/constructorio/security/constructorio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/constructorio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/constructorio/well-known/constructorio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/constructorio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/constructorio/llms/constructorio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/constructorio-llms.txt
- group: design
  href: https://artifacts.apis.io/constructorio/data-model/constructorio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/constructorio-data-model.yml
- group: operate
  href: https://artifacts.apis.io/constructorio/changelog/constructorio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/constructorio-changelog.yml
- group: agent
  href: https://artifacts.apis.io/constructorio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/constructorio/terms/constructorio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/constructorio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/constructorio/privacy/constructorio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/constructorio-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/constructorio/deprecation/constructorio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/constructorio-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/constructorio/compliance/constructorio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/constructorio-compliance.yml
- group: other
  href: https://artifacts.apis.io/constructorio/eligibility/constructorio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/constructorio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/constructorio/ai-preferences/constructorio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/constructorio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/constructorio/data-license/constructorio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/constructorio-data-license.yml
created: '2026-08-01'
description: Constructor (Constructor.io) is an AI-powered ecommerce search and product discovery platform for online retailers. Its APIs cover autocomplete/autosuggest, keyword and natural-language search, image search, category browse, recommendations, quizzes, collections, offsite/email discovery, retail media (sponsored listings and display ads), an AI Shopping Agent and Product Insights Agent, plus a full catalog-management and configuration surface for items, variations, item groups, facets, searchabilities, synonyms, sort options, redirects and searchandising rules. Results are optimized against ecommerce KPIs (conversion, revenue per visit) using natural-language processing, behavioral re-ranking and per-user personalization, and are delivered through a REST API served from the ac.cnstrc.com family of hosts with first-party client libraries for JavaScript, Node.js, Python, Java, .NET, Ruby, Swift and Kotlin.
image: https://constructor.com/hubfs/constructor-featured-image-2026.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.constructor.com over HTTP; 6 tools listed.
  name: Constructor.io MCP Server
  slug: constructor-docs
modified: '2026-10-06'
name: Constructor.io
nav: Providers
network: true
overview: 'Constructor.io publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Autocomplete results API, Behavioral actions API, Browse collections API, and 36 more. Tagged areas include Company, Search, E-Commerce, Product Discovery, and Recommendations.


  The Constructor.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Constructor.io''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 52 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Constructor.io API Rules
  rule_count: 62
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 14
  slug: constructorio-rules
scopes:
- name: Constructor.io Scopes
  scope_count: 37
  slug: constructorio-scopes
  summary_line: 37 scopes
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.94
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 62.7
    developer_ergonomics: 73.8
    discoverability: 76.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/constructorio/constructorio-2026-08-07T163752.png
security:
- kind: authentication
  name: Constructor.io Authentication
  slug: constructorio-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Constructor.io Domain Security
  slug: constructorio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Constructor.io Trust Center
  slug: constructorio-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, CCPA, MACH Certified
skill_count: 5
skills:
- name: constructorio-ai-shopping-agent
  slug: constructorio-ai-shopping-agent
  url: https://artifacts.apis.io/constructorio/skills/constructorio-ai-shopping-agent.md
- name: constructorio-catalog-ingestion
  slug: constructorio-catalog-ingestion
  url: https://artifacts.apis.io/constructorio/skills/constructorio-catalog-ingestion.md
- name: constructorio-merchandising-rules
  slug: constructorio-merchandising-rules
  url: https://artifacts.apis.io/constructorio/skills/constructorio-merchandising-rules.md
- name: constructorio-search-and-browse
  slug: constructorio-search-and-browse
  url: https://artifacts.apis.io/constructorio/skills/constructorio-search-and-browse.md
- name: constructorio-search-configuration
  slug: constructorio-search-configuration
  url: https://artifacts.apis.io/constructorio/skills/constructorio-search-configuration.md
slug: constructorio
tags:
- Company
- Search
- E-Commerce
- Product Discovery
- Recommendations
- Personalization
- Retail
- Retail Media
- Artificial Intelligence
- Merchandising
- Catalog Management
- Agentic Commerce
website: https://constructor.com/
---
