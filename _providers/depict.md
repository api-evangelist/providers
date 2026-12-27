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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: Depict Agentic Access
  operation_count: 134
  slug: depict-agentic-access
  summary_line: 134 operations · 56 acting
api_count: 3
apis:
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Ab Test API from Depict — 2 operation(s) for ab test.
  name: Depict Ab Test API
  phrasing_intents:
  - id: get_metrics_ab_test__collection_id__metrics_get
    intent: Get A/B test results for a collection
    question: How did the A/B test on my collection perform between two dates?
  - id: generate_conclusion_ab_test_generate_conclusion_put
    intent: Generate a conclusion for an A/B test
    question: Can I get a conclusion written for an A/B test?
  phrasing_ops: 2
  slug: depict-ab-test-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Analytics API from Depict — 1 operation(s) for analytics.
  name: Depict Analytics API
  phrasing_intents:
  - id: get_analytics_overview_endpoint_api_v1_merchants__merchant_id__analytics_overview_get
    intent: Get a merchant's analytics overview
    question: How many products and collections does my catalog have?
  phrasing_ops: 1
  slug: depict-analytics-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Boost Bury API from Depict — 3 operation(s) for boost bury.
  name: Depict Boost Bury API
  phrasing_intents:
  - id: get_rules_boost_bury_get
    intent: Get boost and bury rules
    question: What products are currently boosted or buried for my store?
  - id: get_available_tags_boost_bury_tags_get
    intent: List tags available for boost and bury
    question: Which tags can I use to boost or bury products?
  - id: update_rules_boost_bury_rules_put
    intent: Update boost and bury rules
    question: How do I change which products are boosted or buried?
  phrasing_ops: 3
  slug: depict-boost-bury-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Brand Features API from Depict — 3 operation(s) for brand features.
  name: Depict Brand Features API
  phrasing_intents:
  - id: update_brand_features__collection_id__put
    intent: Update a brand features collection
    question: How do I update the brand features in a collection?
  - id: get_content_block_clicks_brand_features_content_block_clicks__collection_id__get
    intent: Get content block clicks for a collection
    question: How many clicks did the content blocks in a collection get?
  - id: update_metaobject_brand_features_metaobject__metaobject_id__put
    intent: Update a brand features metaobject
    question: How do I extend an experiment's end date on a metaobject?
  phrasing_ops: 3
  slug: depict-brand-features-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Dashboard API from Depict — 2 operation(s) for dashboard.
  name: Depict Dashboard API
  phrasing_intents:
  - id: get_stats_dashboard_stats_post
    intent: Get dashboard stats for a date range
    question: How do I pull dashboard stats for a merchant between two dates?
  - id: get_changelog_dashboard_changelog_get
    intent: Get the dashboard changelog
    question: What's new in the dashboard?
  phrasing_ops: 2
  slug: depict-dashboard-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Instagram API from Depict — 4 operation(s) for instagram.
  name: Depict Instagram API
  phrasing_intents:
  - id: save_instagram_exchanged_code_instagram__merchant_id__account_connect_post
    intent: Connect an Instagram account
    question: How do I connect my Instagram account to Depict Lite?
  - id: instagram_account_disconnect_instagram__merchant_id__account_disconnect_post
    intent: Disconnect an Instagram account
    question: How do I disconnect my Instagram account?
  - id: get_account_instagram__merchant_id__account_get
    intent: Get the connected Instagram account
    question: Which Instagram account is connected to my store?
  - id: get_instagram_media_instagram__merchant_id__media_get
    intent: List Instagram media
    question: What Instagram media is available for my store?
  phrasing_ops: 4
  slug: depict-instagram-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Listing (v3) API from Depict — 5 operation(s) for listing (v3).
  name: Depict Listing (v3) API
  phrasing_intents:
  - id: Get_Listings_v3_listings_get
    intent: List listings for a merchant
    question: Which listings does a merchant have in a given market?
  - id: Get_Listing_via_External_ID_v3_listings_external_id__external_id__get
    intent: Get a listing by external ID
    question: How do I look up a listing using its external ID?
  - id: Get_Listing_v3_listings__listing_id__get
    intent: Get a listing
    question: How do I get the details of one listing by its id?
  phrasing_ops: 3
  slug: depict-listing-v3-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Media API from Depict — 2 operation(s) for media.
  name: Depict Media API
  phrasing_intents:
  - id: upload_media__merchant_id__upload_post
    intent: Upload media to a shop
    question: How do I upload a product image to a merchant's shop?
  - id: upload_media_from_url_media__merchant_id__upload_media_from_url_post
    intent: Upload media to a shop from a URL
    question: Can I import a product image from a URL into a shop?
  phrasing_ops: 2
  slug: depict-media-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The merchant API from Depict — 6 operation(s) for merchant.
  name: Depict Merchant API
  phrasing_intents:
  - id: read_authorized_merchants_merchants__get
    intent: List merchants I can access
    question: Which Shopify stores can I manage through Depict Lite?
  - id: get_merchant_merchants__merchant_id__get
    intent: Get a merchant's details
    question: What are the details of a specific merchant?
  - id: update_column_settings_merchants__merchant_id__column_settings_put
    intent: Set the column order for a merchant
    question: How do I change which columns show in the merchant's product list?
  - id: update_variant_group_by_name_merchants__merchant_id__variant_group_by_name_put
    intent: Rename a variant group by name
    question: Can I rename a variant group by its name instead of its ID?
  - id: get_shopify_ingestion_status_merchants__merchant_id__ingestion_status_get
    intent: Check Shopify data ingestion status
    question: Has my store's Shopify data finished ingesting?
  - id: get_storefront_password_protected_merchants__merchant_id__storefront_password_protected_get
    intent: Check if a store's storefront is password protected
    question: Is my store's storefront password protected?
  phrasing_ops: 6
  slug: depict-merchant-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The merchant-create API from Depict — 1 operation(s) for merchant-create.
  name: Depict Merchant Create API
  phrasing_intents:
  - id: create_merchant_merchant_create__post
    intent: Create a merchant account
    question: How do I create a merchant account through the Lite app?
  phrasing_ops: 1
  slug: depict-merchant-create-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Merchants API from Depict — 2 operation(s) for merchants.
  name: Depict Merchants API
  phrasing_intents:
  - id: list_merchants_endpoint_api_v1_merchants_get
    intent: List merchants
    question: Which merchants are set up in Depict?
  - id: get_merchant_endpoint_api_v1_merchants__merchant_id__get
    intent: Get a merchant
    question: How do I look up one merchant by ID?
  phrasing_ops: 2
  slug: depict-merchants-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The multi-store API from Depict — 7 operation(s) for multi-store.
  name: Depict Multi Store API
  phrasing_intents:
  - id: get_stores_multi_store_stores__merchant_id__get
    intent: List stores in a merchant group
    question: Which stores belong to my merchant group?
  - id: connect_multi_store_multi_store_connect_store__merchant_id__post
    intent: Connect a store to a merchant group
    question: How do I add a new store to my merchant group?
  - id: disconnect_store_from_group_multi_store_disconnect__merchant_id__post
    intent: Disconnect a store from a merchant group
    question: Can I remove a store from my merchant group?
  - id: get_collection_mappings_multi_store_collection_mappings__group_id__get
    intent: Get collection mappings for a group
    question: Which collections are mapped in my merchant group?
  - id: update_collection_mappings_multi_store_collection_mappings__group_id__post
    intent: Update collection mappings for a group
    question: How do I map collections across stores in a group?
  - id: get_collection_replication_data_multi_store_replication_data__collection_id__get
    intent: Get collection replication data
    question: How do I see which stores a collection is replicated to?
  - id: update_collection_replication_multi_store_collection_replication_post
    intent: Update collection replication across stores
    question: How do I change which stores replicate a collection?
  - id: create_collection_mappings_multi_store_create_collection_mappings__merchant_id__post
    intent: Create collection mappings for a store
    question: How do I set up collection mappings for a new store?
  phrasing_ops: 8
  slug: depict-multi-store-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Onboarding API from Depict — 3 operation(s) for onboarding.
  name: Depict Onboarding API
  phrasing_intents:
  - id: get_themes_onboarding_themes_get
    intent: List onboarding themes
    question: Which onboarding themes are available for my merchant?
  - id: get_main_theme_onboarding__merchant_id__themes_main_get
    intent: Get a merchant's main onboarding theme
    question: What is the main onboarding theme for a merchant?
  - id: get_onboarding_bundles_onboarding__merchant_id__onboardings_get
    intent: List onboarding bundles
    question: What onboarding bundles are available for a merchant?
  phrasing_ops: 3
  slug: depict-onboarding-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Product Funnel Metrics API from Depict — 1 operation(s) for product funnel metrics.
  name: Depict Product Funnel Metrics API
  phrasing_intents:
  - id: get_product_funnel_metrics_product_funnel_metrics_metrics_get
    intent: Get product funnel metrics
    question: How many clicks, add-to-carts and orders did a product funnel get?
  phrasing_ops: 1
  slug: depict-product-funnel-metrics-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Product Images API from Depict — 2 operation(s) for product images.
  name: Depict Product Images API
  phrasing_intents:
  - id: update_product_media_urls_endpoint_api_v1_merchants__merchant_id__products__main_product_id__images_put
    intent: Set a product's main and hover images
    question: How do I replace the main image on a product?
  - id: update_collection_product_images_endpoint_api_v1_merchants__merchant_id__collections__collection_id__products__main_product_id__images_put
    intent: Set images for a product in a collection
    question: Can I set a video for a product inside a collection?
  phrasing_ops: 2
  slug: depict-product-images-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Product Metrics API from Depict — 4 operation(s) for product metrics.
  name: Depict Product Metrics API
  phrasing_intents:
  - id: get_product_basic_metrics_endpoint_api_v1_merchants__merchant_id__products__main_product_id__metrics_basic_get
    intent: Get basic metrics for a product
    question: How many views and clicks has a product had?
  - id: get_product_overview_chart_endpoint_api_v1_merchants__merchant_id__products__main_product_id__metrics_overview_chart_get
    intent: Get a product's overview chart
    question: Can I see a chart of a product's performance over time?
  - id: get_product_weekly_stats_endpoint_api_v1_merchants__merchant_id__products__main_product_id__metrics_weekly_get
    intent: Get a product's weekly stats
    question: How has a product performed week by week?
  - id: get_product_toplist_endpoint_api_v1_merchants__merchant_id__products__main_product_id__metrics_toplist_get
    intent: Get a product's top list
    question: Which products rank highest for a product?
  phrasing_ops: 4
  slug: depict-product-metrics-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Products API from Depict — 6 operation(s) for products.
  name: Depict Products API
  phrasing_intents:
  - id: list_products_post_endpoint_api_v1_merchants__merchant_id__products_post
    intent: List a merchant's products
    question: Which products does my merchant account carry?
  - id: get_products_metrics_endpoint_api_v1_merchants__merchant_id__products_metrics_post
    intent: Get per-product metrics for selected products
    question: How are specific products performing in my merchant account?
  - id: get_dead_stock_products_endpoint_api_v1_merchants__merchant_id__products_dead_stock_get
    intent: List products with stock but no sales
    question: Which products still have stock but haven't sold?
  - id: list_product_filters_endpoint_api_v1_merchants__merchant_id__products_filters_post
    intent: Search a merchant's products with filters
    question: How do I find products in a merchant's catalogue that match certain filters?
  - id: get_product_visibility_endpoint_api_v1_merchants__merchant_id__products_visibility_get
    intent: Check where products are visible
    question: Is a product visible in a particular market?
  - id: patch_product_visibility_endpoint_api_v1_merchants__merchant_id__products_visibility_patch
    intent: Change where products are visible
    question: How do I hide a product from a specific market?
  - id: get_product_endpoint_api_v1_merchants__merchant_id__products__main_product_id__get
    intent: Get a product
    question: What are the details of one product?
  phrasing_ops: 7
  slug: depict-products-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Published Collections API from Depict — 3 operation(s) for published collections.
  name: Depict Published Collections API
  phrasing_intents:
  - id: get_published_collections_published_collections__get
    intent: List published collections
    question: How do I list the published collections for a merchant?
  - id: create_published_collection_published_collections__collection_id__post
    intent: Create a published collection
    question: How do I create a new published collection for a merchant?
  - id: update_likes_published_collection_published_collections_like_put
    intent: Update likes on a published collection
    question: How do I record likes on a published collection?
  phrasing_ops: 3
  slug: depict-published-collections-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Search Metrics API from Depict — 1 operation(s) for search metrics.
  name: Depict Search Metrics API
  phrasing_intents:
  - id: get_search_query_stats_endpoint_api_v1_merchants__merchant_id__search_metrics_queries_get
    intent: Get search query stats for a merchant
    question: Which search queries are most popular for my products?
  phrasing_ops: 1
  slug: depict-search-metrics-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Shopify API from Depict — 3 operation(s) for shopify.
  name: Depict Shopify API
  phrasing_intents:
  - id: get_app_url_shopify_app_url__merchant_id__get
    intent: Get the app URL for a merchant
    question: Where do I send a merchant to install the app?
  - id: get_storefront_api_credentials_shopify_storefront_api_credentials_get
    intent: Get a store's storefront API credentials
    question: What storefront API key and hash does a store have?
  - id: shopify_admin_api_shopify_proxy__merchant_id__admin_api_graphql_json_post
    intent: Send a GraphQL query to a store's admin API
    question: Can I run a GraphQL query against a store's admin API?
  phrasing_ops: 3
  slug: depict-shopify-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Shopify Collection Template API from Depict — 4 operation(s) for shopify collection template.
  name: Depict Shopify Collection Template API
  phrasing_intents:
  - id: get_collection_templates_shopify_collection_template__merchant_id___collection_id__templates_get
    intent: List a collection's template suffixes
    question: Which template suffixes are available for my collection?
  - id: get_active_collection_template_shopify_collection_template_active__collection_id__get
    intent: Get a collection's active template
    question: Which template is currently active on my collection?
  - id: activate_collection_template_shopify_collection_template__collection_id__activate_post
    intent: Activate a collection template
    question: How do I switch a collection to a different template suffix?
  - id: update_columns_settings_shopify_collection_template__merchant_id__columns_settings_put
    intent: Set a merchant's collection column counts
    question: How many columns should my collection grid show on desktop and mobile?
  phrasing_ops: 4
  slug: depict-shopify-collection-template-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The tracking API from Depict — 2 operation(s) for tracking.
  name: Depict Tracking API
  phrasing_intents:
  - id: track_arm_post
    intent: Track an event
    question: How do I send a tracking event from my store?
  - id: get_user_info_arm_launch_post
    intent: Get user info for the ARM launch
    question: What user info is needed to launch ARM?
  phrasing_ops: 2
  slug: depict-tracking-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The translations API from Depict — 1 operation(s) for translations.
  name: Depict Translations API
  phrasing_intents:
  - id: translate_query_translations__merchant_id__translate_get
    intent: Translate a search query
    question: How do I translate a search term into another language?
  phrasing_ops: 1
  slug: depict-translations-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Users API from Depict — 1 operation(s) for users.
  name: Depict Users API
  phrasing_intents:
  - id: read_users_me_users_me_get
    intent: Get the current user
    question: How do I find out which user my access token belongs to?
  phrasing_ops: 1
  slug: depict-users-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Vitals API from Depict — 1 operation(s) for vitals.
  name: Depict Vitals API
  phrasing_intents:
  - id: vitals_vitals_post
    intent: Send app vitals metrics
    question: How do I send usage metrics from my app to Depict Lite?
  phrasing_ops: 1
  slug: depict-vitals-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Events API from Depict — 3 operation(s) for events.
  name: Depict Events API
  phrasing_intents:
  - id: create_events_create_events_post
    intent: Create events through the legacy endpoint
    question: How do I send events to Depict through the original create-events endpoint?
  - id: track_v2_v2_track_post
    intent: Track events through the v2 endpoint
    question: How do I track events with the v2 track endpoint?
  - id: create_events_v2_v2_create_events_post
    intent: Create events through the v2 create-events endpoint
    question: Can I create events through the v2 create-events endpoint?
  phrasing_ops: 3
  slug: depict-events-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Markets API from Depict — 2 operation(s) for markets.
  name: Depict Markets API
  phrasing_intents:
  - id: get_markets_v3_markets_get
    intent: List markets for a merchant
    question: Which markets does a merchant sell in?
  - id: get_locales_v3_locales_get
    intent: List locales for a merchant
    question: Which locales are available for a merchant?
  phrasing_ops: 2
  slug: depict-markets-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Product Listing API from Depict — 3 operation(s) for product listing.
  name: Depict Product Listing API
  phrasing_intents:
  - id: product_listing_endpoint_v2_v2_product_listing_post
    intent: List products for a query ID
    question: How do I list the products behind a query ID like hoodies-and-sweaters?
  - id: Get_Products_in_Listing__via_external_ID_v3_listings_external_id__external_id__products_post
    intent: List products in a listing by external ID
    question: How do I get the products in a listing when I only have its external ID?
  - id: Get_Products_in_Listing_v3_listings__listing_id__products_post
    intent: Get the products in a listing
    question: What products are in a merchant's listing on Depict?
  phrasing_ops: 3
  slug: depict-product-listing-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Recommendations API from Depict — 6 operation(s) for recommendations.
  name: Depict Recommendations API
  phrasing_intents:
  - id: Recommend_for_User_v2_recommend_products_general_post
    intent: Recommend products for a user
    question: How do I recommend products to a shopper based on their profile?
  - id: Recommend_for_Product_and_User_v2_recommend_products_product_post
    intent: Recommend products to a user for one product
    question: How do I recommend products to a shopper who just viewed one item?
  - id: Recommend_for_Category_and_User_v2_recommend_products_category_post
    intent: Recommend products to a user for a category
    question: How do I recommend products to a shopper browsing a category?
  - id: Recommend_for_Products_and_User_v2_recommend_products_products_post
    intent: Recommend products from a product list
    question: How do I get cross-sell recommendations based on a list of products a shopper is looking at?
  - id: Recommendations_v3_recommend_products_post
    intent: Get v3 product recommendations
    question: What does the v3 product recommendation endpoint return for a merchant, market and locale?
  - id: get_displays_endpoint_v3_v3_get_displays_post
    intent: Get product displays for a merchant
    question: How do I fetch the product displays a merchant should show?
  phrasing_ops: 6
  slug: depict-recommendations-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Search API from Depict — 7 operation(s) for search.
  name: Depict Search API
  phrasing_intents:
  - id: Get_results_v2_search_results_post
    intent: Search the product catalog for a market
    question: How do I search the product catalog for a market?
  - id: Get_suggestions_v2_search_suggestions_get
    intent: Get search suggestions v2
    question: What does the v2 search suggestions endpoint return?
  - id: Get_related_recommendations_v2_search_related_post
    intent: Get related recommendations for a tenant
    question: What products are related to a search in a tenant's catalog?
  - id: Search_through_text_content_v2_search_content_get
    intent: Search text content
    question: How do I search through text content across a tenant?
  - id: Get_results_v3_search_results_post
    intent: Search a merchant's catalog
    question: How do I search a merchant's catalog for a product?
  - id: Get_suggestions_v3_search_suggestions_get
    intent: Get search suggestions v3
    question: What does the v3 search suggestions endpoint return?
  - id: Get_related_recommendations_v3_search_related_post
    intent: Get related recommendations for a merchant
    question: What products are related to a search in a merchant's catalog?
  phrasing_ops: 7
  slug: depict-search-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Collections API from Depict, for collections.
  name: Depict Collections API
  phrasing_intents:
  - id: list_collections_collections_get
    intent: List a merchant's collections
    question: What collections has a merchant been sent to Depict Lite?
  - id: get_award_status_collections_award_status_get
    intent: Get a merchant's award status
    question: What is the current award status configuration for a merchant?
  - id: update_award_status_collections_award_status_put
    intent: Update a merchant's award status
    question: How do I dismiss an achievement for a merchant?
  - id: get_nbr_of_active_collections_collections_nbr_of_active_collections_get
    intent: Count a merchant's active collections
    question: How many collections are active for a merchant?
  - id: get_data_sorted_collections_collections_data_sorted_by_post
    intent: Sort a merchant's collections by a field
    question: How do I sort a merchant's collections by a field?
  - id: set_activation_status_collections_activation_put
    intent: Activate or deactivate a collection
    question: How do I turn a collection on or off?
  - id: get_collection_collections__collection_id__get
    intent: Get a collection
    question: What are the settings of one collection?
  - id: update_collection_collections__collection_id__put
    intent: Update a collection
    question: How do I change a collection's sort order and pinned products?
  phrasing_ops: 29
  slug: depict-collections-api
- baseURL: https://api.depict.ai
  baseurl_source: declared
  description: The Settings API from Depict, for settings.
  name: Depict Settings API
  phrasing_intents:
  - id: create_subscription_basic_settings_subscription_basic_post
    intent: Start a Basic subscription
    question: How do I start a Basic subscription for a merchant?
  - id: create_subscription_essentials_settings_subscription_essentials_post
    intent: Start an Essentials subscription
    question: How do I create an Essentials subscription for a merchant?
  - id: create_subscription_pro_settings_subscription_pro_post
    intent: Start a Pro subscription
    question: How do I create a Pro subscription for a merchant?
  - id: cancel_subscription_settings_subscription_delete
    intent: Cancel a subscription
    question: How do I cancel a merchant's subscription?
  - id: subscription_status_settings_subscription_status_get
    intent: Check a merchant's subscription status
    question: Is a merchant's subscription active?
  - id: track_install_settings_track__merchant_id__install_post
    intent: Track an app install
    question: How do I record that a merchant installed the app?
  - id: mark_wizard_as_complete_settings__merchant_id__wizard_complete_post
    intent: Mark the onboarding wizard as complete
    question: How do I mark the onboarding wizard as done?
  - id: insight_widget_seen_settings_track_insight_widget_seen_post
    intent: Record that an insight widget was seen
    question: How do I track when a merchant sees an insight widget?
  phrasing_ops: 14
  slug: depict-settings-api
artifact_total: 164
collections:
- collection_type: open
  name: Depict Lite Ab Test API
  slug: open-depict-ab-test-api
- collection_type: open
  name: Depict Lite Ab Test Analytics API
  slug: open-depict-analytics-api
- collection_type: open
  name: Depict Lite Ab Test Boost Bury API
  slug: open-depict-boost-bury-api
- collection_type: open
  name: Depict Lite Ab Test Brand Features API
  slug: open-depict-brand-features-api
- collection_type: open
  name: Depict Lite Ab Test Catalog Push API (v0) API
  slug: open-depict-catalog-push-api-v0-api
- collection_type: open
  name: Depict Lite Ab Test Collections API
  slug: open-depict-collections-api
- collection_type: open
  name: Depict Lite Ab Test Dashboard API
  slug: open-depict-dashboard-api
- collection_type: open
  name: Depict Lite Ab Test Events (v2) API
  slug: open-depict-events-v2-api
- collection_type: open
  name: Depict Lite Ab Test Instagram API
  slug: open-depict-instagram-api
- collection_type: open
  name: Depict Lite Ab Test Listing (v2) API
  slug: open-depict-listing-v2-api
- collection_type: open
  name: Depict Lite Ab Test Listing (v3) API
  slug: open-depict-listing-v3-api
- collection_type: open
  name: Depict Lite Ab Test Media API
  slug: open-depict-media-api
- collection_type: open
  name: Depict Lite Ab Test merchant API
  slug: open-depict-merchant-api
- collection_type: open
  name: Depict Lite Ab Test merchant-create API
  slug: open-depict-merchant-create-api
- collection_type: open
  name: Depict Lite Ab Test Merchants API
  slug: open-depict-merchants-api
- collection_type: open
  name: Depict Lite Ab Test multi-store API
  slug: open-depict-multi-store-api
- collection_type: open
  name: Depict Lite Ab Test Onboarding API
  slug: open-depict-onboarding-api
- collection_type: open
  name: Depict Lite Ab Test Other (v3) API
  slug: open-depict-other-v3-api
- collection_type: open
  name: Depict Lite Ab Test Product Funnel Metrics API
  slug: open-depict-product-funnel-metrics-api
- collection_type: open
  name: Depict Lite Ab Test Product Images API
  slug: open-depict-product-images-api
- collection_type: open
  name: Depict Lite Ab Test Product Metrics API
  slug: open-depict-product-metrics-api
- collection_type: open
  name: Depict Lite Ab Test Products API
  slug: open-depict-products-api
- collection_type: open
  name: Depict Lite Ab Test Published Collections API
  slug: open-depict-published-collections-api
- collection_type: open
  name: Depict Lite Ab Test Recommendations (v2) API
  slug: open-depict-recommendations-v2-api
- collection_type: open
  name: Depict Lite Ab Test Recommendations (v3) API
  slug: open-depict-recommendations-v3-api
- collection_type: open
  name: Depict Lite Ab Test Search Metrics API
  slug: open-depict-search-metrics-api
- collection_type: open
  name: Depict Lite Ab Test Search (v2) API
  slug: open-depict-search-v2-api
- collection_type: open
  name: Depict Lite Ab Test Search (v3) API
  slug: open-depict-search-v3-api
- collection_type: open
  name: Depict Lite Ab Test Settings API
  slug: open-depict-settings-api
- collection_type: open
  name: Depict Lite Ab Test Shopify API
  slug: open-depict-shopify-api
- collection_type: open
  name: Depict Lite Ab Test Shopify Collection Template API
  slug: open-depict-shopify-collection-template-api
- collection_type: open
  name: Depict Lite Ab Test tracking API
  slug: open-depict-tracking-api
- collection_type: open
  name: Depict Lite Ab Test translations API
  slug: open-depict-translations-api
- collection_type: open
  name: Depict Lite Ab Test Users API
  slug: open-depict-users-api
- collection_type: open
  name: Depict Lite Ab Test Vitals API
  slug: open-depict-vitals-api
common:
- group: commercial
  href: https://artifacts.apis.io/depict/finops/depict-finops.yml
  title: ''
  type: FinOps
  url: finops/depict-finops.yml
- group: design
  href: https://artifacts.apis.io/depict/rules/depict-rules.yml
  title: ''
  type: Spectral
  url: rules/depict-rules.yml
- group: design
  href: https://artifacts.apis.io/depict/json-ld/depict-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/depict-context.jsonld
- group: design
  href: https://artifacts.apis.io/depict/vocabulary/depict-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/depict-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/depict/hosts/depict-hosts.yml
  title: ''
  type: Hosts
  url: hosts/depict-hosts.yml
- group: other
  href: https://artifacts.apis.io/depict/vendors/depict-vendors.yml
  title: ''
  type: Vendors
  url: vendors/depict-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/depict/plans/depict-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/depict-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/depict/capabilities/depict-capability-edges.yml
  title: Depict Business Capability Map
  type: CapabilityMap
  url: capabilities/depict-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://depict.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.depict.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.depict.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.depict.ai/api-reference/headless/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.depict.ai/api-guide/introduction
- group: company
  title: ''
  type: Blog
  url: https://depict.ai/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://depict.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.depict.ai
- group: start
  title: ''
  type: Login
  url: https://app.depict.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://depict.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://depict.ai/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/depict-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.depict.ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://depict.ai/updates
- group: auth
  href: https://artifacts.apis.io/depict/authentication/depict-authentication.yml
  title: ''
  type: Authentication
  url: authentication/depict-authentication.yml
- group: auth
  href: https://artifacts.apis.io/depict/scopes/depict-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/depict-scopes.yml
- group: agent
  href: https://artifacts.apis.io/depict/agentic-access/depict-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/depict-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/depict/security/depict-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/depict-domain-security.yml
- group: build
  href: https://artifacts.apis.io/depict/packages/depict-packages.yml
  title: ''
  type: Packages
  url: packages/depict-packages.yml
- group: build
  href: https://artifacts.apis.io/depict/packages/depict-packages.yml
  title: ''
  type: SDKs
  url: packages/depict-packages.yml
- group: design
  href: https://artifacts.apis.io/depict/components/depict-components.yml
  title: ''
  type: Components
  url: components/depict-components.yml
- group: agent
  href: https://artifacts.apis.io/depict/llms/depict-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/depict-llms.txt
- group: design
  href: https://artifacts.apis.io/depict/conventions/depict-conventions.yml
  title: ''
  type: Conventions
  url: conventions/depict-conventions.yml
- group: design
  href: https://artifacts.apis.io/depict/errors/depict-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/depict-problem-types.yml
- group: design
  href: https://artifacts.apis.io/depict/lifecycle/depict-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/depict-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/depict/changelog/depict-changelog.yml
  title: Depict Changelog (structured)
  type: ChangeLog
  url: changelog/depict-changelog.yml
- group: agent
  href: https://artifacts.apis.io/depict/mcp/depict-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/depict-mcp.yml
- group: other
  href: https://artifacts.apis.io/depict/overlays/depict-storefront-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/depict-storefront-overlay.yaml
- group: design
  href: https://artifacts.apis.io/depict/conformance/depict-conformance.yml
  title: ''
  type: Conformance
  url: conformance/depict-conformance.yml
- group: design
  href: https://artifacts.apis.io/depict/data-model/depict-data-model.yml
  title: ''
  type: DataModel
  url: data-model/depict-data-model.yml
- group: agent
  href: https://artifacts.apis.io/depict/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/depict/terms/depict-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/depict-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/depict/privacy/depict-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/depict-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/depict/eligibility/depict-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/depict-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/depict/data-license/depict-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/depict-data-license.yml
created: '2026-07-17'
description: Depict provides AI‑driven visual merchandising, site search and product recommendation services for e‑commerce brands. Based in Stockholm, Sweden, the platform helps fashion and lifestyle retailers curate visual merchandising, automate routine optimization, and deliver personalized search results across Shopify, Centra, WooCommerce and headless storefronts. Its public Storefront API (api.depict.ai) offers search, query suggestions, product listings and tracking events, while additional APIs power merchant portals and the Depict Lite Shopify app. Depict integrates via Java‑Script, React UI libraries and direct REST endpoints, enabling brands to maintain brand rules while scaling their online merchandising experience.
finops:
- has_sources: true
  method: derived
  name: Depict Finops
  primary_unit: up to 50,000 sessions / month
  service_category: ''
  slug: depict-finops
  template: false
image: https://depict.ai/favicon.ico
json_schemas:
- name: AbTestMetrics
  property_count: 10
  slug: depict-ab-test-metrics
- name: BaseSearchRequestV2
  property_count: 10
  slug: depict-base-search-request-v2
- name: BaseSearchRequestV3
  property_count: 8
  slug: depict-base-search-request-v3
- name: Body_upload_media__merchant_id__upload_post
  property_count: 1
  slug: depict-body-upload-media-merchant-id-upload-post
- name: BoostBuryRuleWithId
  property_count: 3
  slug: depict-boost-bury-rule-with-id
- name: BrandFeatureUpdateRequest
  property_count: 3
  slug: depict-brand-feature-update-request
- name: CategoryRecommendRequest
  property_count: 11
  slug: depict-category-recommend-request
- name: CollectionAnalyticsDetail
  property_count: 12
  slug: depict-collection-analytics-detail
- name: CollectionDetail
  property_count: 21
  slug: depict-collection-detail
- name: CollectionMappingUpdateRequest
  property_count: 2
  slug: depict-collection-mapping-update-request
- name: CollectionSaveRequest
  property_count: 17
  slug: depict-collection-save-request
- name: CollectionTemplate
  property_count: 2
  slug: depict-collection-template
- name: ColumnSettings
  property_count: 2
  slug: depict-column-settings
- name: CreatePublishedCollectionRequest
  property_count: 2
  slug: depict-create-published-collection-request
- name: DynamicListProductsResult
  property_count: 5
  slug: depict-dynamic-list-products-result
- name: DynamicStatusConfig
  property_count: 6
  slug: depict-dynamic-status-config
- name: Event
  property_count: 28
  slug: depict-event
- name: GeneralRecommendRequest
  property_count: 10
  slug: depict-general-recommend-request
- name: GenerateConclusionRequest
  property_count: 2
  slug: depict-generate-conclusion-request
- name: GetAutoHideSettingsResult
  property_count: 2
  slug: depict-get-auto-hide-settings-result
- name: GetCollectionTemplatesResponse
  property_count: 3
  slug: depict-get-collection-templates-response
- name: GetDashboardStatsRequest
  property_count: 2
  slug: depict-get-dashboard-stats-request
- name: GetDashboardStatsResponse
  property_count: 3
  slug: depict-get-dashboard-stats-response
- name: GetDisplaysRequestV3
  property_count: 4
  slug: depict-get-displays-request-v3
- name: GetMediaInfoNodeMediaImage
  property_count: 7
  slug: depict-get-media-info-node-media-image
- name: GetMediaInfoNodeVideo
  property_count: 8
  slug: depict-get-media-info-node-video
- name: GetMerchantResult
  property_count: 10
  slug: depict-get-merchant-result
- name: GetProductResult
  property_count: 14
  slug: depict-get-product-result
- name: IngestionStatusDTO
  property_count: 2
  slug: depict-ingestion-status-dto
- name: InstagramAccount
  property_count: 3
  slug: depict-instagram-account
- name: LikedCollectionRequest
  property_count: 3
  slug: depict-liked-collection-request
- name: ListMerchantsResult
  property_count: 1
  slug: depict-list-merchants-result
- name: ListProductsRequest
  property_count: 10
  slug: depict-list-products-request
- name: LiteCollectionContentBlockClicksRow
  property_count: 3
  slug: depict-lite-collection-content-block-clicks-row
- name: LiteCollectionDto
  property_count: 17
  slug: depict-lite-collection-dto
- name: LiteCollectionListDto
  property_count: 17
  slug: depict-lite-collection-list-dto
- name: LiteCollectionProductDto
  property_count: 18
  slug: depict-lite-collection-product-dto
- name: LiteColumnSettings
  property_count: 2
  slug: depict-lite-column-settings
- name: LiteMerchant
  property_count: 14
  slug: depict-lite-merchant
- name: LiteMultiStoreCollectionResponse
  property_count: 2
  slug: depict-lite-multi-store-collection-response
- name: LiteMultiStoreDataNotFound
  property_count: 4
  slug: depict-lite-multi-store-data-not-found
- name: LiteMultiStoreGroupMerchant
  property_count: 4
  slug: depict-lite-multi-store-group-merchant
- name: LiteMultiStoreMerchantCollectionReplication
  property_count: 3
  slug: depict-lite-multi-store-merchant-collection-replication
- name: LitePublishedCollectionDto
  property_count: 10
  slug: depict-lite-published-collection-dto
- name: LiteUser
  property_count: 5
  slug: depict-lite-user
- name: Media
  property_count: 2
  slug: depict-media
- name: MerchantAnalyticsOverview
  property_count: 5
  slug: depict-merchant-analytics-overview
- name: ProAbTest
  property_count: 7
  slug: depict-pro-ab-test
- name: ProductBasicMetricsResponse
  property_count: 18
  slug: depict-product-basic-metrics-response
- name: ProductFiltersRequest
  property_count: 5
  slug: depict-product-filters-request
- name: ProductFunnelMetricsResponse
  property_count: 17
  slug: depict-product-funnel-metrics-response
- name: ProductListingRequestV2
  property_count: 17
  slug: depict-product-listing-request-v2
- name: ProductListingRequestV3
  property_count: 12
  slug: depict-product-listing-request-v3
- name: ProductListingResponseV2
  property_count: 11
  slug: depict-product-listing-response-v2
- name: ProductListingResponseV3
  property_count: 7
  slug: depict-product-listing-response-v3
- name: ProductMetricsRequest
  property_count: 3
  slug: depict-product-metrics-request
- name: ProductOverviewChartResponse
  property_count: 2
  slug: depict-product-overview-chart-response
- name: ProductToplistResponse
  property_count: 1
  slug: depict-product-toplist-response
- name: ProductVisibilityPatchRequest
  property_count: 4
  slug: depict-product-visibility-patch-request
- name: ProductWeeklyStatsResponse
  property_count: 2
  slug: depict-product-weekly-stats-response
- name: RecommendForManyRequest
  property_count: 11
  slug: depict-recommend-for-many-request
- name: RecommendRequest
  property_count: 11
  slug: depict-recommend-request
- name: RecommendRequestV3
  property_count: 7
  slug: depict-recommend-request-v3
- name: SearchQueryStatsResponse
  property_count: 2
  slug: depict-search-query-stats-response
- name: SearchRequestV2
  property_count: 12
  slug: depict-search-request-v2
- name: SearchRequestV3
  property_count: 12
  slug: depict-search-request-v3
- name: SearchResponse
  property_count: 8
  slug: depict-search-response
- name: SearchResponseV3
  property_count: 11
  slug: depict-search-response-v3
- name: ShopifyStorefrontApiCredentials
  property_count: 2
  slug: depict-shopify-storefront-api-credentials
- name: ShopifyThemeWithDepictInfo
  property_count: 5
  slug: depict-shopify-theme-with-depict-info
- name: SubscriptionDiscount
  property_count: 2
  slug: depict-subscription-discount
- name: SubscriptionStatus
  property_count: 12
  slug: depict-subscription-status
- name: ThemeOnboardingResult
  property_count: 4
  slug: depict-theme-onboarding-result
- name: TrackV2Request
  property_count: 3
  slug: depict-track-v2-request
- name: TrackingRequest
  property_count: 2
  slug: depict-tracking-request
- name: UpdateAutoHideSettingsResult
  property_count: 2
  slug: depict-update-auto-hide-settings-result
- name: UpdateCollectionProductImagesRequest
  property_count: 3
  slug: depict-update-collection-product-images-request
- name: UpdateCollectionProductImagesResult
  property_count: 3
  slug: depict-update-collection-product-images-result
- name: UpdateExcludeProductsRequest
  property_count: 2
  slug: depict-update-exclude-products-request
- name: UpdateProductMediaRequest
  property_count: 2
  slug: depict-update-product-media-request
- name: UpdateProductMediaResult
  property_count: 2
  slug: depict-update-product-media-result
- name: UpdateRulesRequest
  property_count: 1
  slug: depict-update-rules-request
- name: V3GetCollectionListingResult
  property_count: 13
  slug: depict-v3-get-collection-listing-result
- name: V3ListListingsResponseItem
  property_count: 10
  slug: depict-v3-list-listings-response-item
- name: Vitals
  property_count: 7
  slug: depict-vitals
jsonld:
- class_count: 120
  name: Depict Context
  property_count: 312
  slug: depict-context
layout: provider
modified: '2026-07-18'
name: Depict
nav: Providers
network: true
overview: 'Depict publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Ab Test API, Analytics API, Boost Bury API, and 29 more. Tagged areas include Company, E-Commerce, Merchandising, Product Recommendations, and Search.


  The Depict catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Depict''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 36 more developer resources.'
plans:
- name: Depict Plans Pricing
  plan_count: 6
  slug: depict-plans-pricing
- name: Depict Price Estimates
  plan_count: 0
  slug: depict-price-estimates
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Depict API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 6
    warn: 9
  slug: depict-rules
scopes:
- name: Depict Scopes
  scope_count: 3
  slug: depict-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 56.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.31
  coverage:
    artifact_dirs: 45
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 64.2
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 60.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 18.8
      total: 32
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/depict/depict-2026-07-25T211731.png
security:
- kind: authentication
  name: Depict Authentication
  slug: depict-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Depict Domain Security
  slug: depict-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: browse-a-product-listing-page
  slug: depict-browse-listing
  url: https://artifacts.apis.io/depict/skills/depict-browse-listing.md
- name: get-personalized-product-recommendations
  slug: depict-recommend-products
  url: https://artifacts.apis.io/depict/skills/depict-recommend-products.md
- name: search-a-storefront-catalog
  slug: depict-search-products
  url: https://artifacts.apis.io/depict/skills/depict-search-products.md
slug: depict
tags:
- Company
- E-Commerce
- Merchandising
- Product Recommendations
- Search
- Personalization
- Artificial Intelligence
- Retail
- Fashion
- Shopify
website: https://depict.ai
---
