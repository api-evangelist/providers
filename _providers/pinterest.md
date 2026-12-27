---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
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
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 228
  human_in_the_loop: 5
  name: Pinterest Agentic Access
  operation_count: 512
  slug: pinterest-agentic-access
  summary_line: 512 operations · 228 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Board API from Pinterest — 5 operation(s) for board.
  name: Pinterest Board API
  phrasing_intents:
  - id: boards/get
    intent: Get a board
    question: How do I see the details of one of my boards?
  - id: boards/update
    intent: Rename or change a board's privacy
    question: How do I rename a board?
  - id: boards/delete
    intent: Delete a board
    question: How do I delete a board I own?
  - id: boards/list_pins
    intent: List the pins on a board
    question: Which pins are on a particular board?
  - id: board_sections/list
    intent: List the sections of a board
    question: What sections does a board have?
  - id: board_sections/create
    intent: Create a board section
    question: How do I add a new section to a board?
  - id: board_sections/update
    intent: Rename a board section
    question: How do I rename an existing board section?
  - id: board_sections/delete
    intent: Delete a board section
    question: How do I remove a section from a board?
  phrasing_ops: 9
  slug: pinterest-board-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Boards API from Pinterest — 1 operation(s) for boards.
  name: Pinterest Boards API
  phrasing_intents:
  - id: boards/list
    intent: List my boards
    question: Which boards do I own on Pinterest?
  - id: boards/create
    intent: Create a board
    question: How do I create a new board?
  phrasing_ops: 2
  slug: pinterest-boards-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Business API from Pinterest — 13 operation(s) for business.
  name: Pinterest Business API
  phrasing_intents:
  - id: business_asset_members/get
    intent: List members with access to a business asset
    question: Who has been granted access to a particular ad account or profile?
  - id: business_asset_partners/get
    intent: List partners with access to a business asset
    question: Which partners have been given access to a business asset?
  - id: create_asset_invites
    intent: Request or invite access to a business asset
    question: How do I request access to a partner's ad account?
  - id: asset_access_requests/create
    intent: Request access to a partner's assets
    question: How do I request access to a partner's ad accounts or profiles?
  - id: get/business_members
    intent: List members of a business
    question: Who are the members of my Pinterest business?
  - id: update/business_memberships
    intent: Change a member's business role
    question: How do I promote an employee to a business admin?
  - id: delete_business_membership
    intent: Remove members from a business
    question: How do I remove someone from my business?
  - id: business_assets/get
    intent: List assets a business has access to
    question: Which ad accounts and profiles does my business have access to?
  phrasing_ops: 19
  slug: pinterest-business-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Catalogs API from Pinterest — 1 operation(s) for catalogs.
  name: Pinterest Catalogs API
  phrasing_intents:
  - id: catalogs/list
    intent: List product catalogs
    question: Which product catalogs do I own?
  phrasing_ops: 1
  slug: pinterest-catalogs-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Employers API from Pinterest — 1 operation(s) for employers.
  name: Pinterest Employers API
  phrasing_intents:
  - id: get/business_employers
    intent: List my business employers
    question: Which companies am I an employer of on Pinterest?
  phrasing_ops: 1
  slug: pinterest-employers-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Feeds API from Pinterest — 4 operation(s) for feeds.
  name: Pinterest Feeds API
  phrasing_intents:
  - id: feeds/list
    intent: List data feeds
    question: Which data feeds have I created?
  - id: feeds/create
    intent: Create a data feed
    question: How do I create a feed to upload product data?
  - id: feeds/get
    intent: Get a data feed
    question: What are the settings of one data feed?
  - id: feeds/update
    intent: Update a data feed
    question: Can I change the settings of an existing feed?
  - id: feeds/delete
    intent: Delete a data feed
    question: How do I delete a feed I no longer use?
  - id: feeds/ingest
    intent: Ingest items into a feed
    question: How do I upload product items to a feed?
  - id: feed_processing_results/list
    intent: List a feed's processing results
    question: Which items in my feed failed to process?
  phrasing_ops: 7
  slug: pinterest-feeds-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Integrations API from Pinterest — 5 operation(s) for integrations.
  name: Pinterest Integrations API
  phrasing_intents:
  - id: integrations_commerce/post
    intent: Link a partner business to a merchant
    question: How do I connect my external business ID to a Pinterest merchant account?
  - id: integrations_commerce/get
    intent: Get a commerce integration
    question: Which merchant and ad account is a given commerce integration linked to?
  - id: integrations_commerce/patch
    intent: Update a commerce integration
    question: Can I rotate the partner access token on an existing commerce integration?
  - id: integrations_commerce/del
    intent: Delete a commerce integration
    question: How do I unlink a partner business from its merchant account?
  - id: integrations_logs/post
    intent: Send batched logs from a partner platform
    question: How do I send partner platform logs to Pinterest in a batch?
  - id: integrations/get_list
    intent: List commerce integrations
    question: Which commerce integrations have I set up?
  - id: integrations/get_by_id
    intent: Get an integration by ID
    question: What metadata is stored for a specific integration?
  phrasing_ops: 7
  slug: pinterest-integrations-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Invites API from Pinterest — 3 operation(s) for invites.
  name: Pinterest Invites API
  phrasing_intents:
  - id: respond_business_access_invites
    intent: Accept or decline business access invites
    question: How do I accept a request to access a business account?
  phrasing_ops: 1
  slug: pinterest-invites-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Items API from Pinterest — 3 operation(s) for items.
  name: Pinterest Items API
  phrasing_intents:
  - id: items/get
    intent: List catalog items
    question: How do I pull the items in my catalog for a country and language?
  - id: items/post
    intent: Search catalog items with a POST body
    question: Can I send a catalog item search in a POST body instead of query parameters?
  - id: items_batch/post
    intent: Operate on a batch of catalog items
    question: How do I add, update or delete many catalog items in one request?
  - id: items_batch/get
    intent: Check a catalog items batch
    question: Has my batch of catalog items finished processing?
  phrasing_ops: 4
  slug: pinterest-items-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Keywords API from Pinterest — 3 operation(s) for keywords.
  name: Pinterest Keywords API
  phrasing_intents:
  - id: trending_keywords/list
    intent: Get trending search keywords
    question: What are the most searched keywords on Pinterest right now?
  phrasing_ops: 1
  slug: pinterest-keywords-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Media API from Pinterest — 2 operation(s) for media.
  name: Pinterest Media API
  phrasing_intents:
  - id: media/list
    intent: List media uploads
    question: Which media uploads have I registered for video Pins?
  - id: media/create
    intent: Register a media upload
    question: How do I register a video to upload for a video Pin?
  - id: media/get
    intent: Get a media upload's status
    question: Has my uploaded video media finished processing?
  phrasing_ops: 3
  slug: pinterest-media-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Pins API from Pinterest — 11 operation(s) for pins.
  name: Pinterest Pins API
  phrasing_intents:
  - id: pins/list
    intent: List my Pins
    question: Which Pins have I saved to my boards?
  - id: pins/create
    intent: Create a Pin
    question: How do I create a new Pin from a photo URL?
  - id: pins/get
    intent: Get a Pin
    question: How do I look up one Pin by ID?
  - id: pins/delete
    intent: Delete a Pin
    question: How do I delete a Pin I no longer want?
  - id: pins/update
    intent: Update a Pin
    question: How do I change the description or link on an existing Pin?
  - id: pins/analytics
    intent: Get analytics for a Pin
    question: How many saves and clicks did one Pin get?
  - id: multi_pins/analytics
    intent: Get analytics for several Pins
    question: Can I pull analytics for up to 100 Pins in one request?
  - id: pins/save
    intent: Save a Pin to a board
    question: How do I save a Pin I found to one of my boards?
  phrasing_ops: 8
  slug: pinterest-pins-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Processing API from Pinterest — 2 operation(s) for processing.
  name: Pinterest Processing API
  phrasing_intents:
  - id: items_issues/list
    intent: List item validation issues for a feed
    question: Which items in my catalog feed failed validation?
  phrasing_ops: 1
  slug: pinterest-processing-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Product API from Pinterest — 10 operation(s) for product.
  name: Pinterest Product API
  phrasing_intents:
  - id: catalogs_product_groups/delete_many
    intent: Delete several product groups at once
    question: Can I remove many product groups from a catalog in one request?
  - id: catalogs_product_groups/create_many
    intent: Create several product groups at once
    question: How do I create multiple product groups in one request?
  - id: catalogs_product_groups/list
    intent: List product groups
    question: Which product groups exist in my catalog?
  - id: catalogs_product_groups/create
    intent: Create a product group
    question: How do I create one product group?
  - id: catalogs_product_groups/get
    intent: Get one product group
    question: What are the settings of a single product group?
  - id: catalogs_product_groups/delete
    intent: Delete one product group
    question: How do I remove a single product group from a catalog?
  - id: catalogs_product_groups/update
    intent: Update one product group
    question: Can I change the settings of an existing product group?
  - id: catalogs_product_groups/product_counts_get
    intent: Count products in a product group
    question: How many products are in a given product group?
  phrasing_ops: 9
  slug: pinterest-product-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Products API from Pinterest — 2 operation(s) for products.
  name: Pinterest Products API
  phrasing_intents:
  - id: products_by_product_group_filter/list
    intent: List catalog products matching filters
    question: How do I list catalog products that match a product group filter?
  phrasing_ops: 1
  slug: pinterest-products-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Reports API from Pinterest — 5 operation(s) for reports.
  name: Pinterest Reports API
  phrasing_intents:
  - id: reports/create
    intent: Build a catalog report
    question: How do I generate a report of my catalog's performance?
  - id: reports/get
    intent: Download a catalog report
    question: How do I download the CSV of a catalog report I built?
  - id: reports/stats
    intent: Get catalog report issue stats
    question: How many issues are in my catalog report?
  phrasing_ops: 3
  slug: pinterest-reports-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Resources API from Pinterest — 6 operation(s) for resources.
  name: Pinterest Resources API
  phrasing_intents:
  - id: ad_account_countries/get
    intent: List countries available for ad accounts
    question: In which countries can I create ad accounts?
  - id: delivery_metrics/get
    intent: List metrics definitions for reports
    question: What metrics can I include in a report?
  - id: lead_form_questions/get
    intent: List lead form question types
    question: What lead form questions can I use?
  - id: metrics_ready_state/get
    intent: Check whether metrics are finalized for a date
    question: Are conversion metrics finalized for a given day?
  - id: interest_targeting_options/get
    intent: Get details of an interest
    question: What does a given interest ID target?
  - id: targeting_options/get
    intent: List targeting options for a type
    question: What targeting values exist for a targeting type?
  phrasing_ops: 6
  slug: pinterest-resources-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Search API from Pinterest — 3 operation(s) for search.
  name: Pinterest Search API
  phrasing_intents:
  - id: search_user_boards/get
    intent: Search boards owned by an account
    question: How do I find the boards a user owns?
  - id: search_user_pins/list
    intent: Search Pins a user owns
    question: How do I find the Pins a user has saved?
  - id: search_partner_pins
    intent: Search the top Pins for a term
    question: What are the top Pins for a given search term?
  phrasing_ops: 3
  slug: pinterest-search-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Terms API from Pinterest — 3 operation(s) for terms.
  name: Pinterest Terms API
  phrasing_intents:
  - id: terms_related/list
    intent: List terms related to a word
    question: What are related terms for a word like workout?
  - id: terms_suggested/list
    intent: List popular terms starting with a word
    question: What popular search terms start with a given word?
  phrasing_ops: 2
  slug: pinterest-terms-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Token API from Pinterest — 1 operation(s) for token.
  name: Pinterest Token API
  phrasing_intents:
  - id: oauth/token
    intent: Exchange an authorization code for an access token
    question: How do I get an access token after completing the Pinterest OAuth flow?
  phrasing_ops: 1
  slug: pinterest-token-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The User API from Pinterest — 11 operation(s) for user.
  name: Pinterest User API
  phrasing_intents:
  - id: user_account/get
    intent: Get my account details
    question: What account details does the signed-in user have?
  - id: user_account/analytics
    intent: Get account analytics
    question: How are my Pins performing overall?
  - id: user_account/analytics/top_pins
    intent: Get my top Pins
    question: Which of my Pins are performing best?
  - id: user_account/analytics/top_video_pins
    intent: Get a user's top video pins analytics
    question: What video metrics are trending for my top Pins?
  - id: linked_business_accounts/get
    intent: List my linked business accounts
    question: Which business accounts am I linked to?
  - id: followers/list
    intent: List my followers
    question: Who is following me?
  - id: user_following/get
    intent: List who I follow
    question: Who am I following?
  - id: boards_user_follows/list
    intent: List the boards I follow
    question: Which boards am I following?
  phrasing_ops: 13
  slug: pinterest-user-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Users API from Pinterest — 1 operation(s) for users.
  name: Pinterest Users API
  phrasing_intents:
  - id: user_account/followed_interests
    intent: List a user's followed interests
    question: Which interests is a Pinterest user following?
  phrasing_ops: 1
  slug: pinterest-users-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The ab_tests API from Pinterest, for ab_tests.
  name: Pinterest Ab Tests API
  slug: pinterest-ab-tests-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: 'View analytical information about advertising. Note: If the current operation_user_account (defined by the access token) has access to another user''s Ad Accounts via <a href=''/docs/getting-started/usi'
  name: Pinterest Ad Accounts API
  slug: pinterest-ad-accounts-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The Ad API from Pinterest, for ad.
  name: Pinterest Ad API
  phrasing_intents:
  - id: ad_accounts/list
    intent: List ad accounts
    question: Which ad accounts can my user account access?
  - id: ad_accounts/create
    intent: Create an ad account
    question: How do I create a new ad account?
  - id: ad_accounts/get
    intent: Get an ad account
    question: What are the details of one ad account?
  - id: ad_groups/list
    intent: List ad groups
    question: Which ad groups are in an ad account?
  - id: ad_groups/create
    intent: Create ad groups
    question: How do I create new ad groups?
  - id: ad_groups/update
    intent: Update ad groups
    question: Can I edit several ad groups at once?
  - id: ad_groups/analytics
    intent: Get ad group analytics
    question: How are my ad groups performing?
  - id: ad_groups_targeting_analytics/get
    intent: Get ad group targeting analytics
    question: Which audiences are my ad groups reaching?
  phrasing_ops: 85
  slug: pinterest-ad-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create or update ad groups.
  name: Pinterest Ad Groups API
  slug: pinterest-ad-groups-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create or update ads.
  name: Pinterest Ads API
  slug: pinterest-ads-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or update advanced auction item bid options.
  name: Pinterest Advanced Auction API
  slug: pinterest-advanced-auction-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View audience insights.
  name: Pinterest Audience Insights API
  slug: pinterest-audience-insights-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, share, or revoke shared audiences.<br> Audience Sharing endpoints are not available to all apps, if you are interested in using them, reach out to us on our help center page. <a href='/docs/gett
  name: Pinterest Audience Sharing API
  slug: pinterest-audience-sharing-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or update audiences.
  name: Pinterest Audiences API
  slug: pinterest-audiences-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or update information related to billing.
  name: Pinterest Billing API
  slug: pinterest-billing-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: Create, update, or download ads-related entities in bulk.
  name: Pinterest Bulk API
  slug: pinterest-bulk-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The business_access_analytics API from Pinterest, for business_access_analytics.
  name: Pinterest Business Access Analytics API
  slug: pinterest-business-access-analytics-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The business_access_assets API from Pinterest, for business_access_assets.
  name: Pinterest Business Access Assets API
  slug: pinterest-business-access-assets-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The business_access_invite API from Pinterest, for business_access_invite.
  name: Pinterest Business Access Invite API
  slug: pinterest-business-access-invite-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The business_access_misc API from Pinterest, for business_access_misc.
  name: Pinterest Business Access Misc API
  slug: pinterest-business-access-misc-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The business_access_relationships API from Pinterest, for business_access_relationships.
  name: Pinterest Business Access Relationships API
  slug: pinterest-business-access-relationships-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create or update campaigns.
  name: Pinterest Campaigns API
  slug: pinterest-campaigns-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View and manage catalog feeds.
  name: Pinterest Catalog Feeds API
  slug: pinterest-catalog-feeds-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View and manage catalog items directly without a feed.
  name: Pinterest Catalog Items API
  slug: pinterest-catalog-items-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View and manage catalog product groups using filters.
  name: Pinterest Catalog Product Groups API
  slug: pinterest-catalog-product-groups-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View and manage reports about catalogs.
  name: Pinterest Catalog Reports API
  slug: pinterest-catalog-reports-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View and manage catalog supplemental items.
  name: Pinterest Catalog Supplemental API
  slug: pinterest-catalog-supplemental-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or delete conversion data deletion requests.
  name: Pinterest Conversion Deletion Requests API
  slug: pinterest-conversion-deletion-requests-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: Get the Event Quality Score (EQS) of your conversion signals.
  name: Pinterest Conversion Eqs API
  slug: pinterest-conversion-eqs-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: Submit conversion events via the Pinterest API.
  name: Pinterest Conversion Events API
  slug: pinterest-conversion-events-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The conversion_segments API from Pinterest, for conversion_segments.
  name: Pinterest Conversion Segments API
  slug: pinterest-conversion-segments-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or update conversion tags.
  name: Pinterest Conversion Tags API
  slug: pinterest-conversion-tags-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The conversions API from Pinterest, for conversions.
  name: Pinterest Conversions API
  slug: pinterest-conversions-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or manage customer list uploads.
  name: Pinterest Customer List Uploads API
  slug: pinterest-customer-list-uploads-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or update customer lists.
  name: Pinterest Customer Lists API
  slug: pinterest-customer-lists-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or update customer segments.
  name: Pinterest Customer Segment API
  slug: pinterest-customer-segment-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The entity_history API from Pinterest, for entity_history.
  name: Pinterest Entity History API
  slug: pinterest-entity-history-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or update ad account labels.
  name: Pinterest Labels API
  slug: pinterest-labels-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or update lead ads.
  name: Pinterest Lead Ads API
  slug: pinterest-lead-ads-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View lead forms.
  name: Pinterest Lead Forms API
  slug: pinterest-lead-forms-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: Create and export leads information from lead ads.
  name: Pinterest Leads Export API
  slug: pinterest-leads-export-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View and manage media library assets.
  name: Pinterest Media Library API
  slug: pinterest-media-library-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The merchant_status API from Pinterest, for merchant_status.
  name: Pinterest Merchant Status API
  slug: pinterest-merchant-status-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: Submit Measurement Source of Truth attributed conversion events via the Pinterest API.
  name: Pinterest Msot Events API
  slug: pinterest-msot-events-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: Send notifications.
  name: Pinterest Notification API
  slug: pinterest-notification-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: Generate and refresh OAuth access tokens.
  name: Pinterest OAuth API
  slug: pinterest-oauth-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View order lines.
  name: Pinterest Order Lines API
  slug: pinterest-order-lines-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, update, or delete overlay assignment rules. A rule applies one creative overlay to the catalog products that match its filters, in ad groups whose `overlay_application_level` is `ITEM`.
  name: Pinterest Overlay Assignment Rules API
  slug: pinterest-overlay-assignment-rules-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, update, or delete creative overlays. Creative overlays are transparent PNG images, such as a sale badge, that Pinterest draws on product images in shopping ads during a time window you s
  name: Pinterest Overlays API
  slug: pinterest-overlays-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, update, or delete information about promoted product groups.
  name: Pinterest Product Group Promotions API
  slug: pinterest-product-group-promotions-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: Tag products to hero pins.
  name: Pinterest Product Tags API
  slug: pinterest-product-tags-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, update, or delete promotions.
  name: Pinterest Promotions API
  slug: pinterest-promotions-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The publisher_blocklists API from Pinterest, for publisher_blocklists.
  name: Pinterest Publisher Blocklists API
  slug: pinterest-publisher-blocklists-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: The rmn_billing_contract API from Pinterest, for rmn_billing_contract.
  name: Pinterest Rmn Billing Contract API
  slug: pinterest-rmn-billing-contract-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create, or update ad schedules.
  name: Pinterest Schedules API
  slug: pinterest-schedules-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View, create or update targeting templates.
  name: Pinterest Targeting Template API
  slug: pinterest-targeting-template-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View Advertising Terms Of Service.
  name: Pinterest Terms Of Service API
  slug: pinterest-terms-of-service-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View trending terms, topics, and product categories.
  name: Pinterest Trends API
  slug: pinterest-trends-api
- baseURL: https://api.pinterest.com/v5
  baseurl_source: declared
  description: View user accounts associated with a given access token.
  name: Pinterest User Account API
  slug: pinterest-user-account-api
artifact_total: 389
asyncapis:
- description: ''
  name: Pinterest Webhooks
  slug: pinterest-webhooks
collections:
- collection_type: open
  name: Pinterest Access API
  slug: open-pinterest-access-api
- collection_type: open
  name: Pinterest Accounts API
  slug: open-pinterest-accounts-api
- collection_type: open
  name: Pinterest Ad API
  slug: open-pinterest-ad-api
- collection_type: open
  name: Pinterest Ad_groups API
  slug: open-pinterest-ad-groups-api
- collection_type: open
  name: Pinterest Ads API
  slug: open-pinterest-ads-api
- collection_type: open
  name: Pinterest Analytics API
  slug: open-pinterest-analytics-api
- collection_type: open
  name: Pinterest Assets API
  slug: open-pinterest-assets-api
- collection_type: open
  name: Pinterest Webhooks (Lead Ads)
  slug: open-pinterest-asyncapi
- collection_type: open
  name: Pinterest Audience API
  slug: open-pinterest-audience-api
- collection_type: open
  name: Pinterest Audience_insights API
  slug: open-pinterest-audience-insights-api
- collection_type: open
  name: Pinterest Audiences API
  slug: open-pinterest-audiences-api
- collection_type: open
  name: Pinterest Batch API
  slug: open-pinterest-batch-api
- collection_type: open
  name: Pinterest Bid API
  slug: open-pinterest-bid-api
- collection_type: open
  name: Pinterest Billing API
  slug: open-pinterest-billing-api
- collection_type: open
  name: Pinterest Board API
  slug: open-pinterest-board-api
- collection_type: open
  name: Pinterest Boards API
  slug: open-pinterest-boards-api
- collection_type: open
  name: Pinterest Bulk API
  slug: open-pinterest-bulk-api
- collection_type: open
  name: Pinterest Business API
  slug: open-pinterest-business-api
- collection_type: open
  name: Pinterest Campaigns API
  slug: open-pinterest-campaigns-api
- collection_type: open
  name: Pinterest Catalogs API
  slug: open-pinterest-catalogs-api
- collection_type: open
  name: Pinterest Commerce API
  slug: open-pinterest-commerce-api
- collection_type: open
  name: Pinterest Conversion API
  slug: open-pinterest-conversion-api
- collection_type: open
  name: Pinterest Conversions API
  slug: open-pinterest-conversions-api
- collection_type: open
  name: Pinterest Countries API
  slug: open-pinterest-countries-api
- collection_type: open
  name: Pinterest Counts API
  slug: open-pinterest-counts-api
- collection_type: open
  name: Pinterest Credit API
  slug: open-pinterest-credit-api
- collection_type: open
  name: Pinterest Custom API
  slug: open-pinterest-custom-api
- collection_type: open
  name: Pinterest Customer API
  slug: open-pinterest-customer-api
- collection_type: open
  name: Pinterest Customer_lists API
  slug: open-pinterest-customer-lists-api
- collection_type: open
  name: Pinterest Customers API
  slug: open-pinterest-customers-api
- collection_type: open
  name: Pinterest Deliveries API
  slug: open-pinterest-deliveries-api
- collection_type: open
  name: Pinterest Discounts API
  slug: open-pinterest-discounts-api
- collection_type: open
  name: Pinterest Downloads API
  slug: open-pinterest-downloads-api
- collection_type: open
  name: Pinterest Eligible API
  slug: open-pinterest-eligible-api
- collection_type: open
  name: Pinterest Employers API
  slug: open-pinterest-employers-api
- collection_type: open
  name: Pinterest Events API
  slug: open-pinterest-events-api
- collection_type: open
  name: Pinterest External API
  slug: open-pinterest-external-api
- collection_type: open
  name: Pinterest Feed API
  slug: open-pinterest-feed-api
- collection_type: open
  name: Pinterest Feeds API
  slug: open-pinterest-feeds-api
- collection_type: open
  name: Pinterest Filters API
  slug: open-pinterest-filters-api
- collection_type: open
  name: Pinterest Floor API
  slug: open-pinterest-floor-api
- collection_type: open
  name: Pinterest Follow API
  slug: open-pinterest-follow-api
- collection_type: open
  name: Pinterest Followers API
  slug: open-pinterest-followers-api
- collection_type: open
  name: Pinterest Following API
  slug: open-pinterest-following-api
- collection_type: open
  name: Pinterest Forms API
  slug: open-pinterest-forms-api
- collection_type: open
  name: Pinterest Groups API
  slug: open-pinterest-groups-api
- collection_type: open
  name: Pinterest Id API
  slug: open-pinterest-id-api
- collection_type: open
  name: Pinterest Ingest API
  slug: open-pinterest-ingest-api
- collection_type: open
  name: Pinterest Insertion API
  slug: open-pinterest-insertion-api
- collection_type: open
  name: Pinterest Insights API
  slug: open-pinterest-insights-api
- collection_type: open
  name: Pinterest Integrations API
  slug: open-pinterest-integrations-api
- collection_type: open
  name: Pinterest Interest API
  slug: open-pinterest-interest-api
- collection_type: open
  name: Pinterest Interests API
  slug: open-pinterest-interests-api
- collection_type: open
  name: Pinterest Invites API
  slug: open-pinterest-invites-api
- collection_type: open
  name: Pinterest Issues API
  slug: open-pinterest-issues-api
- collection_type: open
  name: Pinterest Item API
  slug: open-pinterest-item-api
- collection_type: open
  name: Pinterest Items API
  slug: open-pinterest-items-api
- collection_type: open
  name: Pinterest Keywords API
  slug: open-pinterest-keywords-api
- collection_type: open
  name: Pinterest Lead API
  slug: open-pinterest-lead-api
- collection_type: open
  name: Pinterest Line API
  slug: open-pinterest-line-api
- collection_type: open
  name: Pinterest Lines API
  slug: open-pinterest-lines-api
- collection_type: open
  name: Pinterest Logs API
  slug: open-pinterest-logs-api
- collection_type: open
  name: Pinterest Media API
  slug: open-pinterest-media-api
- collection_type: open
  name: Pinterest Member API
  slug: open-pinterest-member-api
- collection_type: open
  name: Pinterest Members API
  slug: open-pinterest-members-api
- collection_type: open
  name: Pinterest Metrics API
  slug: open-pinterest-metrics-api
- collection_type: open
  name: Pinterest Multiple API
  slug: open-pinterest-multiple-api
- collection_type: open
  name: Pinterest Order API
  slug: open-pinterest-order-api
- collection_type: open
  name: Pinterest Orders API
  slug: open-pinterest-orders-api
- collection_type: open
  name: Pinterest Page API
  slug: open-pinterest-page-api
- collection_type: open
  name: Pinterest Partners API
  slug: open-pinterest-partners-api
- collection_type: open
  name: Pinterest Pin API
  slug: open-pinterest-pin-api
- collection_type: open
  name: Pinterest Pins API
  slug: open-pinterest-pins-api
- collection_type: open
  name: Pinterest Processing API
  slug: open-pinterest-processing-api
- collection_type: open
  name: Pinterest Product API
  slug: open-pinterest-product-api
- collection_type: open
  name: Pinterest Product_groups API
  slug: open-pinterest-product-groups-api
- collection_type: open
  name: Pinterest Products API
  slug: open-pinterest-products-api
- collection_type: open
  name: Pinterest Profiles API
  slug: open-pinterest-profiles-api
- collection_type: open
  name: Pinterest Promotion API
  slug: open-pinterest-promotion-api
- collection_type: open
  name: Pinterest Promotions API
  slug: open-pinterest-promotions-api
- collection_type: open
  name: Pinterest Questions API
  slug: open-pinterest-questions-api
- collection_type: open
  name: Pinterest Ready API
  slug: open-pinterest-ready-api
- collection_type: open
  name: Pinterest Redeem API
  slug: open-pinterest-redeem-api
- collection_type: open
  name: Pinterest Region API
  slug: open-pinterest-region-api
- collection_type: open
  name: Pinterest Related API
  slug: open-pinterest-related-api
- collection_type: open
  name: Pinterest Reports API
  slug: open-pinterest-reports-api
- collection_type: open
  name: Pinterest Request API
  slug: open-pinterest-request-api
- collection_type: open
  name: Pinterest Resources API
  slug: open-pinterest-resources-api
- collection_type: open
  name: Pinterest Results API
  slug: open-pinterest-results-api
- collection_type: open
  name: Pinterest Sandbox API
  slug: open-pinterest-sandbox-api
- collection_type: open
  name: Pinterest Save API
  slug: open-pinterest-save-api
- collection_type: open
  name: Pinterest Search API
  slug: open-pinterest-search-api
- collection_type: open
  name: Pinterest Section API
  slug: open-pinterest-section-api
- collection_type: open
  name: Pinterest Sections API
  slug: open-pinterest-sections-api
- collection_type: open
  name: Pinterest Service API
  slug: open-pinterest-service-api
- collection_type: open
  name: Pinterest State API
  slug: open-pinterest-state-api
- collection_type: open
  name: Pinterest Statistics API
  slug: open-pinterest-statistics-api
- collection_type: open
  name: Pinterest Status API
  slug: open-pinterest-status-api
- collection_type: open
  name: Pinterest Subscriptions API
  slug: open-pinterest-subscriptions-api
- collection_type: open
  name: Pinterest Suggested API
  slug: open-pinterest-suggested-api
- collection_type: open
  name: Pinterest Tags API
  slug: open-pinterest-tags-api
- collection_type: open
  name: Pinterest Targeting API
  slug: open-pinterest-targeting-api
- collection_type: open
  name: Pinterest Template API
  slug: open-pinterest-template-api
- collection_type: open
  name: Pinterest Templates API
  slug: open-pinterest-templates-api
- collection_type: open
  name: Pinterest Terms API
  slug: open-pinterest-terms-api
- collection_type: open
  name: Pinterest Test API
  slug: open-pinterest-test-api
- collection_type: open
  name: Pinterest Token API
  slug: open-pinterest-token-api
- collection_type: open
  name: Pinterest Top API
  slug: open-pinterest-top-api
- collection_type: open
  name: Pinterest Trend API
  slug: open-pinterest-trend-api
- collection_type: open
  name: Pinterest Type API
  slug: open-pinterest-type-api
- collection_type: open
  name: Pinterest User_account API
  slug: open-pinterest-user-account-api
- collection_type: open
  name: Pinterest User API
  slug: open-pinterest-user-api
- collection_type: open
  name: Pinterest User Names API
  slug: open-pinterest-user-names-api
- collection_type: open
  name: Pinterest Users API
  slug: open-pinterest-users-api
- collection_type: open
  name: Pinterest Verifications API
  slug: open-pinterest-verifications-api
- collection_type: open
  name: Pinterest Videos API
  slug: open-pinterest-videos-api
- collection_type: open
  name: Pinterest Visit API
  slug: open-pinterest-visit-api
common:
- group: agent
  href: https://artifacts.apis.io/pinterest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/pinterest/changelog/pinterest-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pinterest-changelog.yml
- group: design
  href: https://artifacts.apis.io/pinterest/conventions/pinterest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinterest-conventions.yml
- group: start
  href: https://artifacts.apis.io/pinterest/sandbox/pinterest-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pinterest-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/pinterest/agentic-access/pinterest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinterest-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pinterest/rate-limits/pinterest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinterest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pinterest/plans/pinterest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinterest-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinterest/rules/pinterest-rules.yml
  title: ''
  type: Spectral
  url: rules/pinterest-rules.yml
- group: design
  href: https://artifacts.apis.io/pinterest/json-ld/pinterest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pinterest-context.jsonld
- group: design
  href: https://artifacts.apis.io/pinterest/vocabulary/pinterest-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pinterest-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pinterest/asyncapi/pinterest-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pinterest-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pinterest/data-model/pinterest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinterest-data-model.yml
- group: design
  href: https://artifacts.apis.io/pinterest/errors/pinterest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinterest-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pinterest/conformance/pinterest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinterest-conformance.yml
- group: other
  href: https://artifacts.apis.io/pinterest/overlays/pinterest-ad-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pinterest-ad-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pinterest/llms/pinterest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinterest-llms.txt
- group: other
  href: https://artifacts.apis.io/pinterest/hosts/pinterest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinterest-hosts.yml
- group: build
  href: https://artifacts.apis.io/pinterest/integrations/pinterest-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pinterest-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pinterest/vendors/pinterest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinterest-vendors.yml
- group: build
  href: https://artifacts.apis.io/pinterest/packages/pinterest-packages.yml
  title: ''
  type: Packages
  url: packages/pinterest-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.pinterest.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/pinterest/scopes/pinterest-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pinterest-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pinterest/authentication/pinterest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinterest-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/pinterest/finops/pinterest-finops.yml
  title: ''
  type: FinOps
  url: finops/pinterest-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.pinterest.com/
- group: other
  href: https://artifacts.apis.io/pinterest/capabilities/pinterest-capability-edges.yml
  title: Pinterest Business Capability Map
  type: CapabilityMap
  url: capabilities/pinterest-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/pinterest/security/pinterest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinterest-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pinterest
- group: docs
  title: ''
  type: Guidelines
  url: https://www.pinterest.com/_/_/policy/developer-guidelines
- group: company
  title: ''
  type: News
  url: https://www.pinterest.com/_/_/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/pinterest-engineering
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/pinterest-engineering
- group: operate
  title: ''
  type: Support
  url: https://help.pinterest.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.pinterest.com/terms/
- group: docs
  title: ''
  type: OpenAPI
  url: https://github.com/pinterest/api-description
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/pinterest
- group: operate
  title: Status
  type: StatusPage
  url: https://www.pintereststatus.com/
- group: start
  title: Pinterest Developers
  type: Portal
  url: https://developers.pinterest.com/
- group: docs
  title: Pinterest Developers
  type: Documentation
  url: https://developers.pinterest.com/docs/overview/welcome/
- group: operate
  title: Pinterest Developers
  type: ChangeLog
  url: https://developers.pinterest.com/docs/changelog/changelog/
- group: start
  title: Pinterest Developers
  type: GettingStarted
  url: https://developers.pinterest.com/docs/getting-started/connect-app/
- group: build
  title: Pinterest Developers
  type: SDKs
  url: https://developers.pinterest.com/docs/developer-tools/sdk/
- group: start
  title: Pinterest Developers
  type: Sandbox
  url: https://developers.pinterest.com/docs/developer-tools/sandbox/
- group: start
  title: Pinterest Developers
  type: GettingStarted
  url: https://developers.pinterest.com/docs/developer-tools/quickstart-tools/
- group: operate
  title: Pinterest Developers
  type: RateLimits
  url: https://developers.pinterest.com/docs/reference/rate-limits/
- group: design
  title: Pinterest Developers
  type: ErrorCodes
  url: https://developers.pinterest.com/docs/reference/error-codes/
- group: design
  title: Pinterest Developers
  type: Pagination
  url: https://developers.pinterest.com/docs/reference/pagination/
- group: operate
  title: Pinterest Developers
  type: Support
  url: https://developers.pinterest.com/docs/reference/help-and-feedback/
- group: commercial
  title: Pinterest Developers | Terms
  type: TermsOfService
  url: https://developers.pinterest.com/terms/
- group: commercial
  title: Privacy Policy | Pinterest Policy
  type: PrivacyPolicy
  url: https://policy.pinterest.com/en/privacy-policy
- group: company
  title: Work with Approved Pinterest Partners | Pinterest Business
  type: Partners
  url: https://business.pinterest.com/pinterest-business-partners/
- group: commercial
  title: Plans
  type: Plans
  url: https://example.com/plans
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://developers.pinterest.com/docs/reference/rate-limits/
- group: auth
  title: OAuth Scopes
  type: OAuthScopes
  url: https://developers.pinterest.com/docs/getting-started/set-up-authentication-and-authorization/#available-scopes
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.pinterest.com/llms.txt
- group: other
  href: https://artifacts.apis.io/pinterest/privacy/pinterest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pinterest-privacy-policy.yml
created: '2023-11-23'
description: Pinterest is an American image sharing and social media platform that allows users to discover, save, and organize visual content such as images, GIFs, and short videos into collections called pinboards. It serves as a source of inspiration for topics ranging from home décor and fashion to recipes and travel, enabling creators and businesses to reach audiences through visual storytelling and targeted advertising solutions.
features:
- 'Pinterest: hundreds of services across Social Media + Ads'
- 'Detailed pricing: see https://developers.pinterest.com/docs/api/v5/introduction/'
- 'Service: Pinterest API v5 (free for OAuth-authorized apps)'
- 'Service: Marketing API (Ads Manager)'
- 'Service: Catalogs API (commerce)'
- 'Service: Conversions API (server-side events)'
- 'Service: Trial of Pinterest Plus / Premiere'
finops:
- has_sources: true
  method: generated
  name: Pinterest Finops
  primary_unit: ''
  service_category: Social Media + Ads
  slug: pinterest-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pinterest.png
json_schemas:
- name: AbTestBatchUpdate
  property_count: 8
  slug: pinterest-ab-test-batch-update
- name: AbTestCreate
  property_count: 7
  slug: pinterest-ab-test-create
- name: AbTest
  property_count: 14
  slug: pinterest-ab-test
- name: Account
  property_count: 12
  slug: pinterest-account
- name: AdAccountToAdAccountSharedAudience
  property_count: 3
  slug: pinterest-ad-account-to-ad-account-shared-audience
- name: AdAccountToAdAccountSharedAudienceUpdateWithRequiredBody
  property_count: 3
  slug: pinterest-ad-account-to-ad-account-shared-audience-update-with-required-body
- name: AdAccountToBusinessSharedAudience
  property_count: 3
  slug: pinterest-ad-account-to-business-shared-audience
- name: AdAccountsAudienceCreate
  property_count: 5
  slug: pinterest-ad-accounts-audience-create
- name: AdAccountsAudience
  property_count: 18
  slug: pinterest-ad-accounts-audience
- name: AdAccountsAudienceUpdate
  property_count: 11
  slug: pinterest-ad-accounts-audience-update
- name: AdGroupBatchResponseData
  property_count: 46
  slug: pinterest-ad-group-batch-response-data
- name: Ad
  property_count: 42
  slug: pinterest-ad
- name: AdsAnalyticsCreateAsyncRequest
  property_count: 31
  slug: pinterest-ads-analytics-create-async-request
- name: AdsCreditDiscountsResponse
  property_count: 7
  slug: pinterest-ads-credit-discounts-response
- name: AdvancedAuctionItemsGetRequest
  property_count: 2
  slug: pinterest-advanced-auction-items-get-request
- name: AdvancedAuctionItems
  property_count: 2
  slug: pinterest-advanced-auction-items
- name: AdvancedAuctionItemsSubmitRequest
  property_count: 2
  slug: pinterest-advanced-auction-items-submit-request
- name: AdvancedAuctionProcessedItems
  property_count: 2
  slug: pinterest-advanced-auction-processed-items
- name: AdvertiserDefinedEventProcessingRecord
  property_count: 3
  slug: pinterest-advertiser-defined-event-processing-record
- name: AdvertiserDefinedEvent
  property_count: 2
  slug: pinterest-advertiser-defined-event
- name: AdvertiserDefinedEventsCreateRequest
  property_count: 1
  slug: pinterest-advertiser-defined-events-create-request
- name: AgencyOwnedAdAccountRequest
  property_count: 8
  slug: pinterest-agency-owned-ad-account-request
- name: AgencyOwnedPartnerAdAccountRequestCreate
  property_count: 4
  slug: pinterest-agency-owned-partner-ad-account-request-create
- name: AllowedDomains
  property_count: 1
  slug: pinterest-allowed-domains
- name: AssetGroupInputCreate
  property_count: 4
  slug: pinterest-asset-group-input-create
- name: AssetGroupModificationReadOrUpdate
  property_count: 3
  slug: pinterest-asset-group-modification-read-or-update
- name: AssetGroupModification
  property_count: 2
  slug: pinterest-asset-group-modification
- name: AudienceDefinition
  property_count: 3
  slug: pinterest-audience-definition
- name: AudienceInsights
  property_count: 6
  slug: pinterest-audience-insights
- name: Audience
  property_count: 18
  slug: pinterest-audience
- name: AuthRespondInvitesBody
  property_count: 1
  slug: pinterest-auth-respond-invites-body
- name: BaseBusinessAssets
  property_count: 4
  slug: pinterest-base-business-assets
- name: BillingInvoice
  property_count: 15
  slug: pinterest-billing-invoice
- name: BillingProfilesResponse
  property_count: 6
  slug: pinterest-billing-profiles-response
- name: Board
  property_count: 11
  slug: pinterest-board
- name: Board section
  property_count: 2
  slug: pinterest-board-section
- name: BoardUpdate
  property_count: 3
  slug: pinterest-board-update
- name: BookClosed
  property_count: 2
  slug: pinterest-book-closed-response
- name: BrandAccountCreate
  property_count: 6
  slug: pinterest-brand-account-create
- name: BrandAccount
  property_count: 12
  slug: pinterest-brand-account
- name: BrandAccountUpdate
  property_count: 12
  slug: pinterest-brand-account-update
- name: BulkPinAnalyticsResponse
  property_count: 0
  slug: pinterest-bulk-pin-analytics-response
- name: BusinessAggregatedTimelineAnalytics
  property_count: 6
  slug: pinterest-business-aggregated-timeline-analytics
- name: BusinessAnalytics
  property_count: 3
  slug: pinterest-business-analytics
- name: BusinessMemberAssetsGetResponse
  property_count: 4
  slug: pinterest-business-member-assets-get-response
- name: BusinessPartnersGetResponse
  property_count: 2
  slug: pinterest-business-partners-get-response
- name: BusinessToAdAccountSharedAudience
  property_count: 3
  slug: pinterest-business-to-ad-account-shared-audience
- name: BusinessToBusinessSharedAudience
  property_count: 3
  slug: pinterest-business-to-business-shared-audience
- name: Campaign
  property_count: 29
  slug: pinterest-campaign
- name: catalog
  property_count: 5
  slug: pinterest-catalog
- name: CatalogsCreateReportResponse
  property_count: 1
  slug: pinterest-catalogs-create-report-response
- name: CatalogsFeedIngestion
  property_count: 4
  slug: pinterest-catalogs-feed-ingestion
- name: CatalogsFeedProcessingResult
  property_count: 7
  slug: pinterest-catalogs-feed-processing-result
- name: catalogs_feed
  property_count: 0
  slug: pinterest-catalogs-feed
- name: legacy_retail_only
  property_count: 9
  slug: pinterest-catalogs-feeds-create-request
- name: legacy_retail_only
  property_count: 8
  slug: pinterest-catalogs-feeds-update-request
- name: CatalogsItemValidationIssues
  property_count: 4
  slug: pinterest-catalogs-item-validation-issues
- name: CatalogsItemsBatchPostRequest
  property_count: 0
  slug: pinterest-catalogs-items-batch-post-request
- name: legacy_retail_only
  property_count: 0
  slug: pinterest-catalogs-items-batch-request
- name: CatalogsItemsBatch
  property_count: 1
  slug: pinterest-catalogs-items-batch
- name: CatalogsItemsRequest
  property_count: 3
  slug: pinterest-catalogs-items-request
- name: CatalogsItems
  property_count: 1
  slug: pinterest-catalogs-items
- name: CatalogsListProductsByFilterRequest
  property_count: 0
  slug: pinterest-catalogs-list-products-by-filter-request
- name: retail feed based
  property_count: 5
  slug: pinterest-catalogs-product-group-create-request
- name: catalogs_product_group_product_counts
  property_count: 4
  slug: pinterest-catalogs-product-group-product-counts
- name: CatalogsProductGroupProductCountsVertical
  property_count: 0
  slug: pinterest-catalogs-product-group-product-counts-vertical
- name: retail feed based
  property_count: 4
  slug: pinterest-catalogs-product-group-update-request
- name: CatalogsProduct
  property_count: 2
  slug: pinterest-catalogs-product
- name: CatalogsReportParameters
  property_count: 1
  slug: pinterest-catalogs-report-parameters
- name: CatalogsReport
  property_count: 3
  slug: pinterest-catalogs-report
- name: CatalogsReportStats
  property_count: 1
  slug: pinterest-catalogs-report-stats
- name: CatalogsSupplementalFeedCreate
  property_count: 1
  slug: pinterest-catalogs-supplemental-feed-create
- name: CatalogsSupplementalFeed
  property_count: 4
  slug: pinterest-catalogs-supplemental-feed
- name: operate on item batch
  property_count: 0
  slug: pinterest-catalogs-vertical-batch-request
- name: feeds_create_request
  property_count: 0
  slug: pinterest-catalogs-vertical-feeds-create-request
- name: feeds_update_request
  property_count: 0
  slug: pinterest-catalogs-vertical-feeds-update-request
- name: catalog based
  property_count: 0
  slug: pinterest-catalogs-vertical-product-group-create-request
- name: product_group
  property_count: 0
  slug: pinterest-catalogs-vertical-product-group
- name: catalog based
  property_count: 0
  slug: pinterest-catalogs-vertical-product-group-update-request
- name: ConversionDeletionRequestCreate
  property_count: 1
  slug: pinterest-conversion-deletion-request-create
- name: ConversionDeletionRequest
  property_count: 4
  slug: pinterest-conversion-deletion-request
- name: ConversionEventResponse
  property_count: 5
  slug: pinterest-conversion-event-response
- name: ConversionEventsCreate
  property_count: 1
  slug: pinterest-conversion-events-create
- name: ConversionMSOTEventsCreate
  property_count: 16
  slug: pinterest-conversion-msotevents-create
- name: Conversion MSOT Events
  property_count: 0
  slug: pinterest-conversion-msotevents
- name: ConversionSegmentCreate
  property_count: 5
  slug: pinterest-conversion-segment-create
- name: ConversionSegment
  property_count: 11
  slug: pinterest-conversion-segment
- name: ConversionSegmentUpdate
  property_count: 5
  slug: pinterest-conversion-segment-update
- name: ConversionTagCreate
  property_count: 10
  slug: pinterest-conversion-tag-create
- name: ConversionTag
  property_count: 9
  slug: pinterest-conversion-tag
- name: ConversionTagsOcpmEligibleResponse
  property_count: 0
  slug: pinterest-conversion-tags-ocpm-eligible-response
- name: CreateInvitesResultsResponseArray
  property_count: 1
  slug: pinterest-create-invites-results-response-array
- name: CreateMembershipOrPartnershipInvitesBody
  property_count: 4
  slug: pinterest-create-membership-or-partnership-invites-body
- name: CustomerListCreate
  property_count: 5
  slug: pinterest-customer-list-create
- name: CustomerList
  property_count: 12
  slug: pinterest-customer-list
- name: CustomerListUpdateWithRequiredBody
  property_count: 3
  slug: pinterest-customer-list-update-with-required-body
- name: CustomerListUploadCreateRequest
  property_count: 2
  slug: pinterest-customer-list-upload-create-request
- name: CustomerListUploadCreateResponse
  property_count: 2
  slug: pinterest-customer-list-upload-create-response
- name: CustomerListUpload
  property_count: 9
  slug: pinterest-customer-list-upload
- name: CustomerSegmentCreate
  property_count: 2
  slug: pinterest-customer-segment-create
- name: CustomerSegment
  property_count: 7
  slug: pinterest-customer-segment
- name: CustomerSegmentUpdateRequestUpdateWithRequiredBody
  property_count: 3
  slug: pinterest-customer-segment-update-request-update-with-required-body
- name: DeleteBusinessPartnersDelete
  property_count: 2
  slug: pinterest-delete-business-partners-delete
- name: DeleteInvitesResultsResponseArray
  property_count: 1
  slug: pinterest-delete-invites-results-response-array
- name: DeletePartnerAssetAccessBody
  property_count: 1
  slug: pinterest-delete-partner-asset-access-body
- name: DeliveryMetricsResponse
  property_count: 1
  slug: pinterest-delivery-metrics-response
- name: EntityHistory
  property_count: 9
  slug: pinterest-entity-history
- name: EventQualityScore
  property_count: 5
  slug: pinterest-event-quality-score
- name: IntegrationLogsRequest
  property_count: 1
  slug: pinterest-integration-logs-request
- name: integration
  property_count: 14
  slug: pinterest-integration-metadata
- name: Integration record
  property_count: 17
  slug: pinterest-integration-record
- name: IntegrationRequestPatch
  property_count: 12
  slug: pinterest-integration-request-patch
- name: IntegrationRequest
  property_count: 13
  slug: pinterest-integration-request
- name: Interest
  property_count: 4
  slug: pinterest-interest
- name: InviteResponse
  property_count: 9
  slug: pinterest-invite-response
- name: ItemResponse
  property_count: 0
  slug: pinterest-item-response
- name: LabelCreateRequest
  property_count: 1
  slug: pinterest-label-create-request
- name: Label
  property_count: 4
  slug: pinterest-label
- name: LabelUpdateRequest
  property_count: 1
  slug: pinterest-label-update-request
- name: LabeledEntitiesCreate
  property_count: 1
  slug: pinterest-labeled-entities-create
- name: LabeledEntities
  property_count: 2
  slug: pinterest-labeled-entities
- name: LabelsResponse
  property_count: 2
  slug: pinterest-labels-response
- name: LeadForm
  property_count: 12
  slug: pinterest-lead-form
- name: LeadFormTestCreate
  property_count: 1
  slug: pinterest-lead-form-test-create
- name: LeadFormTest
  property_count: 1
  slug: pinterest-lead-form-test
- name: LeadFormsCreateBody
  property_count: 0
  slug: pinterest-lead-forms-create-body
- name: LeadFormsUpdateBody
  property_count: 0
  slug: pinterest-lead-forms-update-body
- name: LeadSubscriptionPostParamsCreate
  property_count: 5
  slug: pinterest-lead-subscription-post-params-create
- name: LeadSubscription
  property_count: 9
  slug: pinterest-lead-subscription
- name: LeadsExportResponseData
  property_count: 2
  slug: pinterest-leads-export-response-data
- name: LeadsExportsCreate
  property_count: 3
  slug: pinterest-leads-exports-create
- name: LeadsExports
  property_count: 1
  slug: pinterest-leads-exports
- name: LinkedBusiness
  property_count: 5
  slug: pinterest-linked-business
- name: LocalInventoryItemsBatch
  property_count: 5
  slug: pinterest-local-inventory-items-batch
- name: LocalInventoryItemsGetCreate
  property_count: 1
  slug: pinterest-local-inventory-items-get-create
- name: LocalStoreBatchUpdate
  property_count: 11
  slug: pinterest-local-store-batch-update
- name: LocalStoreCreate
  property_count: 10
  slug: pinterest-local-store-create
- name: LocalStore
  property_count: 13
  slug: pinterest-local-store
- name: MediaLibraryAsset
  property_count: 0
  slug: pinterest-media-library-asset
- name: MediaLibraryAssetsCreateResult
  property_count: 5
  slug: pinterest-media-library-assets-create-result
- name: MediaLibraryAssetsDeleteResult
  property_count: 5
  slug: pinterest-media-library-assets-delete-result
- name: MediaLibraryAssetsListResponse
  property_count: 2
  slug: pinterest-media-library-assets-list-response
- name: MediaLibraryAssetsUpdateRequest
  property_count: 1
  slug: pinterest-media-library-assets-update-request
- name: MediaLibraryAssetsUpdateResult
  property_count: 4
  slug: pinterest-media-library-assets-update-result
- name: Media upload details
  property_count: 3
  slug: pinterest-media-upload-details
- name: Media upload request
  property_count: 1
  slug: pinterest-media-upload-request
- name: Media upload
  property_count: 4
  slug: pinterest-media-upload
- name: MerchantStatusResponse
  property_count: 2
  slug: pinterest-merchant-status-response
- name: NotificationResponse
  property_count: 3
  slug: pinterest-notification-response
- name: OAuth access token request
  property_count: 1
  slug: pinterest-oauth-access-token-request
- name: OAuth access token response
  property_count: 5
  slug: pinterest-oauth-access-token-response
- name: Paginated
  property_count: 2
  slug: pinterest-paginated
- name: PinAnalyticsResponse
  property_count: 0
  slug: pinterest-pin-analytics-response
- name: PinCreate
  property_count: 14
  slug: pinterest-pin-create
- name: Pin
  property_count: 19
  slug: pinterest-pin
- name: PinUpdate
  property_count: 8
  slug: pinterest-pin-update
- name: Pinterest.Lib.BatchItemException
  property_count: 2
  slug: pinterest-pinterest-lib-batch-item-exception
- name: ProductGroupPromotion
  property_count: 31
  slug: pinterest-product-group-promotion
- name: RelatedTerms
  property_count: 3
  slug: pinterest-related-terms
- name: RespondToInvitesResponseArray
  property_count: 1
  slug: pinterest-respond-to-invites-response-array
- name: RmnBusinessRelationshipInviteActionCreate
  property_count: 4
  slug: pinterest-rmn-business-relationship-invite-action-create
- name: RmnPartnershipInviteCreate
  property_count: 2
  slug: pinterest-rmn-partnership-invite-create
- name: SingleInterestTargetingOptionData
  property_count: 4
  slug: pinterest-single-interest-targeting-option-response
- name: SSIOInsertionOrderCreate
  property_count: 22
  slug: pinterest-ssioinsertion-order-create
- name: SSIOInsertionOrderUpdate
  property_count: 16
  slug: pinterest-ssioinsertion-order-update
- name: SSIOOrderLine
  property_count: 22
  slug: pinterest-ssioorder-line
- name: SummaryPin
  property_count: 5
  slug: pinterest-summary-pin
- name: SupplementalItemsBatchResponse
  property_count: 5
  slug: pinterest-supplemental-items-batch-response
- name: TermsSuggestedResponse
  property_count: 0
  slug: pinterest-terms-suggested-response
- name: TopPinsAnalyticsResponse
  property_count: 3
  slug: pinterest-top-pins-analytics-response
- name: TopVideoPinsAnalyticsResponse
  property_count: 3
  slug: pinterest-top-video-pins-analytics-response
- name: TrendingKeywordsResponse
  property_count: 1
  slug: pinterest-trending-keywords-response
- name: UserBusinessRoleBinding
  property_count: 8
  slug: pinterest-user-business-role-binding
- name: UserSingleAssetBinding
  property_count: 3
  slug: pinterest-user-single-asset-binding
- name: UserWebsiteVerificationCode
  property_count: 5
  slug: pinterest-user-website-verification-code
jsonld:
- class_count: 120
  name: Pinterest Context
  property_count: 238
  slug: pinterest-context
layout: provider
modified: '2026-05-30'
name: Pinterest
nav: Providers
network: true
overview: 'Pinterest publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 76 APIs, including Board API, Boards API, Business API, and 73 more. Tagged areas include Image, Social Media, Video, and Social.


  The Pinterest catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pinterest''s developer surface includes changelog, sandbox, API reference, authentication, product news, engineering blog, support, and 49 more developer resources.'
plans:
- name: Pinterest Plans Pricing
  plan_count: 3
  slug: pinterest-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Pinterest Rate Limits
  slug: pinterest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Pinterest API Rules
  rule_count: 72
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 16
  slug: pinterest-rules
scopes:
- name: Pinterest Scopes
  scope_count: 19
  slug: pinterest-scopes
  summary_line: 19 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.53
  coverage:
    artifact_dirs: 43
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 78.7
    developer_ergonomics: 71.5
    discoverability: 66.1
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 77
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/pinterest/pinterest-2026-06-20T191721.png
security:
- kind: authentication
  name: Pinterest Authentication
  slug: pinterest-authentication
  summary_line: http/oauth2 · 5 schemes
- kind: domain-security
  name: Pinterest Domain Security
  slug: pinterest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: pinterest-ad-accounts-fetch-analytics
  slug: pinterest-ad-accounts-fetch-analytics
  url: https://artifacts.apis.io/pinterest/skills/pinterest-ad-accounts-fetch-analytics.md
- name: pinterest-catalog-create-and-list
  slug: pinterest-catalog-create-and-list
  url: https://artifacts.apis.io/pinterest/skills/pinterest-catalog-create-and-list.md
- name: pinterest-download-billing-invoice
  slug: pinterest-download-billing-invoice
  url: https://artifacts.apis.io/pinterest/skills/pinterest-download-billing-invoice.md
- name: pinterest-manage-member-asset-permissions
  slug: pinterest-manage-member-asset-permissions
  url: https://artifacts.apis.io/pinterest/skills/pinterest-manage-member-asset-permissions.md
slug: pinterest
tags:
- Image
- Social Media
- Video
- Social
website: https://www.pinterest.com/
---
