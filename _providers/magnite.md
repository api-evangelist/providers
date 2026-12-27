---
access_model:
  confidence: high
  label: Enterprise contract
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.magnite.com/contact-us/
  - plans/magnite-plans-pricing.yml
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 349
  human_in_the_loop: 1
  name: Magnite Agentic Access
  operation_count: 668
  slug: magnite-agentic-access
  summary_line: 668 operations · 349 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Account Partner Segments API from Magnite — 3 operation(s) for account partner segments.
  name: Magnite Account Partner Segments API
  phrasing_intents:
  - id: account_partner_segments_post
    intent: Create a partner segment
    question: How do I create a new partner segment for my account?
  - id: account_partner_segments_id_patch
    intent: Update a partner segment
    question: Can I rename or edit an existing partner segment?
  - id: account_partner_segments_bulk_update_same_attributes_post
    intent: Update many partner segments at once
    question: Can I change the same attribute across several partner segments in one call?
  phrasing_ops: 3
  slug: magnite-account-partner-segments-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Accounts API from Magnite — 23 operation(s) for accounts.
  name: Magnite Accounts API
  phrasing_intents:
  - id: accounts_get
    intent: List accounts I can access
    question: Which accounts can I see in my Magnite account list?
  - id: accounts_id_get
    intent: Get one account
    question: What are the details of a specific account?
  - id: accounts_id_put
    intent: Activate or deactivate an account tier
    question: How do I turn on tier flags for an account?
  - id: accounts_current_get
    intent: Get my active account
    question: Which account is my current account right now?
  - id: accounts_id_set_current_post
    intent: Make an account my current account
    question: How do I switch my active account to another one?
  - id: getApiV1Accounts
    intent: List all accounts (v1)
    question: How do I list every account in the system with the v1 API?
  - id: accounts_post
    intent: Create an account (v1)
    question: How do I create a new account with the v1 API?
  - id: getApiV1AccountsById
    intent: Get an account by ID (v1)
    question: How do I fetch an account by its ID using the v1 API?
  phrasing_ops: 26
  slug: magnite-accounts-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Advertiser Domain Lists API from Magnite — 9 operation(s) for advertiser domain lists.
  name: Magnite Advertiser Domain Lists API
  phrasing_intents:
  - id: advertiser_domain_lists_get
    intent: List advertiser domain lists
    question: Which domain lists have I created for advertisers?
  - id: advertiser_domain_lists_post
    intent: Create an advertiser domain list
    question: How do I create a new domain list for advertisers?
  - id: advertiser_domain_lists_id_get
    intent: Get an advertiser domain list
    question: What domains are in a particular advertiser domain list?
  - id: advertiser_domain_lists_id_put
    intent: Update an advertiser domain list
    question: Can I rename an existing advertiser domain list?
  - id: advertiser_domain_lists_id_delete
    intent: Delete an advertiser domain list
    question: How do I delete a domain list I no longer use?
  - id: advertiser_domain_lists_advertiser_domain_list_id_advertiser_domains_get
    intent: List domains in an advertiser domain list
    question: Which domains are in a given advertiser domain list?
  - id: advertiser_domain_lists_advertiser_domain_list_id_advertiser_domains_bulk_create_post
    intent: Add domains to an advertiser domain list
    question: How do I add several domains to an advertiser domain list at once?
  - id: advertiser_domain_lists_advertiser_domain_list_id_advertiser_domains_bulk_delete_delete
    intent: Remove domains from an advertiser domain list
    question: How do I remove several domains from an advertiser domain list?
  phrasing_ops: 12
  slug: magnite-advertiser-domain-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The App Bundle Lists API from Magnite — 20 operation(s) for app bundle lists.
  name: Magnite App Bundle Lists API
  phrasing_intents:
  - id: app_bundle_lists_get
    intent: List app bundle lists (v0)
    question: Which app bundle lists exist in the v0 API?
  - id: app_bundle_lists_post
    intent: Create an app bundle list (v0)
    question: How do I create a new app bundle list?
  - id: app_bundle_lists_id_get
    intent: Get an app bundle list (v0)
    question: What apps are in a particular app bundle list?
  - id: app_bundle_lists_id_put
    intent: Update an app bundle list (v0)
    question: Can I edit an existing app bundle list?
  - id: app_bundle_lists_id_delete
    intent: Delete an app bundle list (v0)
    question: Can I delete an app bundle list?
  - id: app_bundle_lists_app_bundle_list_id_app_bundles_get
    intent: List apps in an app bundle list (v0)
    question: Which app bundles are in a given app bundle list?
  - id: app_bundle_lists_app_bundle_list_id_app_bundles_bulk_create_post
    intent: Add apps to an app bundle list (v0)
    question: Can I add several app bundles to a list at once?
  - id: app_bundle_lists_app_bundle_list_id_app_bundles_bulk_delete_delete
    intent: Remove apps from an app bundle list (v0)
    question: Can I remove several app bundles from a list at once?
  phrasing_ops: 26
  slug: magnite-app-bundle-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The App Name Lists API from Magnite — 21 operation(s) for app name lists.
  name: Magnite App Name Lists API
  phrasing_intents:
  - id: app_name_lists_get
    intent: List app name lists (v0)
    question: Which app name lists exist in the v0 API?
  - id: app_name_lists_post
    intent: Create an app name list (v0)
    question: How do I create a new app name list with the v0 API?
  - id: app_name_lists_id_get
    intent: Get an app name list (v0)
    question: What are the details of one app name list in the v0 API?
  - id: app_name_lists_id_put
    intent: Update an app name list (v0)
    question: How do I rename an existing app name list with the v0 API?
  - id: app_name_lists_id_delete
    intent: Delete an app name list (v0)
    question: How do I delete an app name list in the v0 API?
  - id: app_name_lists_app_name_list_id_app_names_get
    intent: List app names in a list (v0)
    question: Which app names are in a given app name list in the v0 API?
  - id: app_name_lists_app_name_list_id_app_names_bulk_create_post
    intent: Add app names to a list (v0)
    question: How do I add several app names to an existing list with the v0 API?
  - id: app_name_lists_app_name_list_id_app_names_bulk_delete_delete
    intent: Remove app names from a list (v0)
    question: How do I remove several app names from a list with the v0 API?
  phrasing_ops: 27
  slug: magnite-app-name-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Audiences API from Magnite — 1 operation(s) for audiences.
  name: Magnite Audiences API
  phrasing_intents:
  - id: audiences_targeted_get
    intent: List audiences with active targeting
    question: Which audiences are currently targeted by a demand tag?
  phrasing_ops: 1
  slug: magnite-audiences-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Audios API from Magnite — 2 operation(s) for audios.
  name: Magnite Audios API
  phrasing_intents:
  - id: audios_get
    intent: List audio files
    question: Which audio files have been uploaded to SpringServe?
  - id: audios_post
    intent: Upload an audio file
    question: How do I upload a new audio file?
  - id: audios_id_get
    intent: Get an audio file
    question: What are the details of one audio file?
  - id: audios_id_put
    intent: Update an audio file
    question: How do I edit an existing audio file?
  - id: audios_id_delete
    intent: Delete an audio file
    question: How do I remove an audio file?
  phrasing_ops: 5
  slug: magnite-audios-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: Endpoints that provide authentication for the API
  name: Magnite Auth API
  phrasing_intents:
  - id: auth_post
    intent: Get a v0 SpringServe API token
    question: How do I get a SpringServe API token for the v0 API?
  - id: auth0_login_post
    intent: Get v0 user and account info
    question: What accounts can a user access, according to the v0 API?
  - id: auth0_users_email_get
    intent: Look up a v0 user by email
    question: What role does a user have in the v0 system?
  - id: postApiV1Auth
    intent: Get a SpringServe API token
    question: How do I authenticate to the SpringServe API and get an API token?
  - id: postApiV1Auth0Login
    intent: Get user and account info
    question: Which accounts does a user have access to on the v1 API?
  - id: getApiV1Auth0UsersByEmail
    intent: Look up a user by email
    question: What role does a user have on the v1 API?
  phrasing_ops: 6
  slug: magnite-auth-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Bid Maps API from Magnite — 2 operation(s) for bid maps.
  name: Magnite Bid Maps API
  phrasing_intents:
  - id: bid_maps_get
    intent: List bid maps
    question: Which bid maps are configured for header bidding?
  - id: bid_maps_post
    intent: Create a bid map
    question: How do I add a new bid map for a bidder?
  - id: bid_maps_id_get
    intent: Get a bid map
    question: What does one bid map contain?
  - id: bid_maps_id_put
    intent: Replace a bid map
    question: How do I overwrite a bid map's configuration entirely?
  - id: bid_maps_id_patch
    intent: Update a bid map
    question: Can I change just the bidder name on a bid map?
  - id: bid_maps_id_delete
    intent: Delete a bid map
    question: How do I remove a bid map?
  phrasing_ops: 6
  slug: magnite-bid-maps-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Bills API from Magnite — 8 operation(s) for bills.
  name: Magnite Bills API
  phrasing_intents:
  - id: bills_get
    intent: List bills (v0)
    question: What bills have been created in the v0 API?
  - id: bills_post
    intent: Create a bill (v0)
    question: How do I create a new bill with the v0 API?
  - id: bills_id_get
    intent: Get a bill (v0)
    question: What does a particular v0 bill contain?
  - id: bills_id_put
    intent: Replace a bill (v0)
    question: How do I fully replace a v0 bill?
  - id: bills_bill_id_bill_items_get
    intent: List a bill's items (v0)
    question: Which items make up a v0 bill?
  - id: bills_bill_id_bill_items_post
    intent: Add an item to a bill (v0)
    question: How do I add a line item to a v0 bill?
  - id: bills_bill_id_bill_items_id_get
    intent: Get a bill item (v0)
    question: What does one item on a v0 bill look like?
  - id: bills_bill_id_bill_items_id_put
    intent: Replace a bill item (v0)
    question: How do I fully replace a line item on a v0 bill?
  phrasing_ops: 15
  slug: magnite-bills-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Campaigns API from Magnite — 2 operation(s) for campaigns.
  name: Magnite Campaigns API
  phrasing_intents:
  - id: campaigns_get
    intent: List campaigns
    question: Which campaigns are set up in my account?
  - id: campaigns_post
    intent: Create a campaign
    question: How do I create a new campaign?
  - id: campaigns_id_get
    intent: Get a campaign
    question: What are the settings of one campaign?
  - id: campaigns_id_put
    intent: Update a campaign
    question: How do I add demand tags to an existing campaign?
  - id: campaigns_id_delete
    intent: Delete a campaign
    question: How do I delete a campaign?
  phrasing_ops: 5
  slug: magnite-campaigns-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Changelogs API from Magnite — 6 operation(s) for changelogs.
  name: Magnite Changelogs API
  phrasing_intents:
  - id: changelogs_get
    intent: List changelogs
    question: What changes were made in the SpringServe UI recently?
  - id: changelogs_id_get
    intent: Get a changelog
    question: What does a specific changelog entry say?
  - id: changelogs_user_emails_get
    intent: List users who made changelogs
    question: Which user emails can I filter changelogs by?
  - id: changelogs_versioned_types_for_current_account_get
    intent: List changelog types for my account
    question: Which changelog types apply to my account?
  - id: changelogs_versioned_type_versioned_type_get
    intent: List changelogs of one type
    question: What changes were made to a particular changelog type?
  - id: changelogs_versioned_type_versioned_type_versioned_id_get
    intent: Get changelogs for a versioned entity
    question: What changes were made to a publisher or account in a version?
  phrasing_ops: 6
  slug: magnite-changelogs-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The City Lists API from Magnite — 6 operation(s) for city lists.
  name: Magnite City Lists API
  phrasing_intents:
  - id: city_lists_get
    intent: List city lists (v0)
    question: Which city lists are available in the v0 API?
  - id: city_lists_post
    intent: Create a city list (v0)
    question: How do I create a new city list with the v0 API?
  - id: city_lists_id_get
    intent: Get a city list (v0)
    question: Can I fetch one city list by id with the v0 API?
  - id: city_lists_id_put
    intent: Replace a city list (v0)
    question: How do I overwrite a city list with the v0 API?
  - id: city_lists_id_delete
    intent: Delete a city list (v0)
    question: Can I delete a city list with the v0 API?
  - id: getApiV1CityLists
    intent: List city lists (v1)
    question: Which city lists exist in the v1 API?
  - id: postApiV1CityLists
    intent: Create a city list (v1)
    question: How do I create a city list from a CSV file in v1?
  - id: getApiV1CityListsById
    intent: Get a city list (v1)
    question: Can I fetch one city list by id with the v1 API?
  phrasing_ops: 12
  slug: magnite-city-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Connected Demand API from Magnite — 3 operation(s) for connected demand.
  name: Magnite Connected Demand API
  phrasing_intents:
  - id: connected_demand_get
    intent: List connected demand selling strategies
    question: Which connected demand selling strategies are set up?
  - id: connected_demand_id_get
    intent: Get a connected demand selling strategy
    question: How do I view one connected demand selling strategy?
  - id: connected_demand_id_put
    intent: Update a connected demand selling strategy
    question: Can I edit an existing connected demand selling strategy?
  - id: connected_demand_id_delete
    intent: Delete a connected demand selling strategy
    question: How do I delete a connected demand selling strategy?
  - id: connected_demand_id_duplicate_get
    intent: Duplicate a connected demand selling strategy
    question: Can I copy a connected demand selling strategy to start a new one?
  phrasing_ops: 5
  slug: magnite-connected-demand-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Connected Supply API from Magnite — 3 operation(s) for connected supply.
  name: Magnite Connected Supply API
  phrasing_intents:
  - id: connected_supply_get
    intent: List connected supply buying strategies
    question: Which buying strategies are connected to my account?
  - id: connected_supply_post
    intent: Create a connected supply buying strategy
    question: How do I connect a buying strategy to supply?
  - id: connected_supply_id_get
    intent: Get a connected supply buying strategy
    question: What are the settings of one connected supply buying strategy?
  - id: connected_supply_id_put
    intent: Update a connected supply buying strategy
    question: How do I change the settings of a connected supply buying strategy?
  - id: connected_supply_id_duplicate_get
    intent: Duplicate a connected supply buying strategy
    question: Can I copy a buying strategy to start a new one?
  phrasing_ops: 5
  slug: magnite-connected-supply-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Content Categories API from Magnite — 1 operation(s) for content categories.
  name: Magnite Content Categories API
  phrasing_intents:
  - id: content_categories_get
    intent: List content categories for contextual signaling
    question: Which content categories are available for contextual targeting?
  phrasing_ops: 1
  slug: magnite-content-categories-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Country Lists API from Magnite — 6 operation(s) for country lists.
  name: Magnite Country Lists API
  phrasing_intents:
  - id: country_lists_get
    intent: List country lists (v0)
    question: Which country lists are available in the v0 API?
  - id: country_lists_post
    intent: Create a country list (v0)
    question: How do I create a new country list with the v0 API?
  - id: country_lists_id_get
    intent: Get a country list (v0)
    question: How do I read one country list with the v0 API?
  - id: country_lists_id_put
    intent: Replace a country list (v0)
    question: How do I overwrite a country list with the v0 API?
  - id: country_lists_id_delete
    intent: Delete a country list (v0)
    question: How do I delete a country list with the v0 API?
  - id: getApiV1CountryLists
    intent: List country lists (v1)
    question: Which country lists exist in the v1 API?
  - id: postApiV1CountryLists
    intent: Create a country list (v1)
    question: How do I create a country list with the v1 API?
  - id: getApiV1CountryListsById
    intent: Get a country list (v1)
    question: How do I read one country list with the v1 API?
  phrasing_ops: 12
  slug: magnite-country-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Creatives API from Magnite — 6 operation(s) for creatives.
  name: Magnite Creatives API
  phrasing_intents:
  - id: creatives_get
    intent: List creatives (v0)
    question: How do I list all creatives with the v0 API?
  - id: creatives_id_get
    intent: Get a creative (v0)
    question: How do I look up one creative by ID with the v0 API?
  - id: getApiV1Creatives
    intent: List creatives (v1)
    question: How do I list creatives with the v1 API?
  - id: getApiV1CreativesById
    intent: Get a creative (v1)
    question: How do I fetch one creative by ID with the v1 API?
  - id: creatives_id_delete
    intent: Delete a creative
    question: How do I delete a creative?
  - id: creatives_bulk_update_same_attributes_post
    intent: Activate or deactivate many creatives
    question: How do I pause or reactivate several creatives at once?
  - id: creatives_bulk_update_many_post
    intent: Update many creatives independently
    question: How do I update several creatives with different attributes in one request?
  phrasing_ops: 7
  slug: magnite-creatives-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Creatives Audio API from Magnite — 2 operation(s) for creatives audio.
  name: Magnite Creatives Audio API
  phrasing_intents:
  - id: audio_creatives_get
    intent: List audio creatives
    question: Which audio ads are running in my account?
  - id: audio_creatives_post
    intent: Upload an audio creative
    question: How do I add a new audio ad to a demand partner?
  - id: audio_creatives_id_get
    intent: Get an audio creative
    question: What are the settings of one audio creative?
  - id: audio_creatives_id_patch
    intent: Update an audio creative
    question: Can I rename an audio ad or change its active status?
  - id: audio_creatives_id_delete
    intent: Delete an audio creative
    question: How do I remove an audio ad from a demand partner?
  phrasing_ops: 5
  slug: magnite-creatives-audio-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Creatives Filepaths API from Magnite — 2 operation(s) for creatives filepaths.
  name: Magnite Creatives Filepaths API
  phrasing_intents:
  - id: filepath_creatives_get
    intent: List creative file paths
    question: Which file paths are set up for my SpringServe creatives?
  - id: filepath_creatives_post
    intent: Create a creative filepath
    question: How do I add a new creative file path for a demand partner?
  - id: filepath_creatives_id_get
    intent: Get a creative filepath
    question: What file path and settings does a specific creative filepath have?
  - id: filepath_creatives_id_patch
    intent: Update a creative filepath
    question: Can I change the file path or duration of an existing creative file path?
  - id: filepath_creatives_id_delete
    intent: Delete a creative filepath
    question: How do I remove a creative file path?
  phrasing_ops: 5
  slug: magnite-creatives-filepaths-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Creatives Tag API from Magnite — 2 operation(s) for creatives tag.
  name: Magnite Creatives Tag API
  phrasing_intents:
  - id: tag_creatives_get
    intent: List creatives tagged with a tag
    question: Which creatives are tagged with a particular tag?
  - id: tag_creatives_post
    intent: Create a creative tag
    question: How do I create a creative tag for a demand partner?
  - id: tag_creatives_id_get
    intent: Get a creative tag
    question: What is configured on one creative tag?
  - id: tag_creatives_id_patch
    intent: Update a creative tag
    question: Can I change the budget or targeting of a creative tag?
  - id: tag_creatives_id_delete
    intent: Delete a creative tag
    question: How do I delete a creative tag?
  phrasing_ops: 5
  slug: magnite-creatives-tag-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Creatives Tile API from Magnite — 2 operation(s) for creatives tile.
  name: Magnite Creatives Tile API
  phrasing_intents:
  - id: tile_creatives_get
    intent: List tile creatives
    question: Which tile creatives are available for my demand partner?
  - id: tile_creatives_post
    intent: Create a tile creative
    question: How do I create a tile creative for a demand partner?
  - id: tile_creatives_id_get
    intent: Get a tile creative
    question: What template and landing page does a specific tile creative use?
  - id: tile_creatives_id_patch
    intent: Update a tile creative
    question: Can I change the landing page URL of an existing tile creative?
  - id: tile_creatives_id_delete
    intent: Delete a tile creative
    question: How do I delete a tile creative?
  phrasing_ops: 5
  slug: magnite-creatives-tile-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Creatives Video API from Magnite — 2 operation(s) for creatives video.
  name: Magnite Creatives Video API
  phrasing_intents:
  - id: video_creatives_get
    intent: List video creatives
    question: Which video creatives have I uploaded?
  - id: video_creatives_post
    intent: Upload a video creative
    question: How do I upload a video file as a creative?
  - id: video_creatives_id_get
    intent: Get a video creative
    question: What are the details of one video creative?
  - id: video_creatives_id_patch
    intent: Update a video creative
    question: How do I change the targeting of an existing video creative?
  - id: video_creatives_id_delete
    intent: Delete a video creative
    question: How do I delete a video creative?
  phrasing_ops: 5
  slug: magnite-creatives-video-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Curated Marketplaces API from Magnite — 5 operation(s) for curated marketplaces.
  name: Magnite Curated Marketplaces API
  phrasing_intents:
  - id: curated_marketplaces_get
    intent: List curated marketplaces
    question: Which curated marketplaces exist for my account?
  - id: curated_marketplaces_post
    intent: Create a curated marketplace
    question: How do I create a curated marketplace for my account?
  - id: curated_marketplaces_id_get
    intent: Get a curated marketplace
    question: What are the details of one curated marketplace?
  - id: curated_marketplaces_id_patch
    intent: Update a curated marketplace
    question: Can I rename or deactivate a curated marketplace?
  - id: curated_marketplaces_id_delete
    intent: Delete a curated marketplace
    question: How do I delete a curated marketplace?
  - id: curated_marketplaces_global_get
    intent: List curated marketplaces across all accounts
    question: Which curated marketplaces exist across every account?
  - id: curated_marketplaces_permissions_get
    intent: List curated marketplace permissions
    question: Which curated marketplace permissions does my account have?
  - id: curated_marketplaces_id_permissions_get
    intent: Get curated marketplace permissions
    question: What permissions does a specific curated marketplace have?
  phrasing_ops: 8
  slug: magnite-curated-marketplaces-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Currencies API from Magnite — 1 operation(s) for currencies.
  name: Magnite Currencies API
  phrasing_intents:
  - id: currencies_get
    intent: List all supported currencies
    question: Which currencies does the platform support?
  phrasing_ops: 1
  slug: magnite-currencies-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Dashboards API from Magnite — 27 operation(s) for dashboards.
  name: Magnite Dashboards API
  phrasing_intents:
  - id: dashboards_account_summary_get
    intent: Get an account summary Dashboard
    question: Can I get an account summary dashboard for a date range?
  - id: dashboards_bidder_accounts_get
    intent: Rank top bidder accounts
    question: Which bidder accounts are winning the most impressions?
  - id: dashboards_bidder_accounts_open_market_get
    intent: Rank top open-market bidder accounts
    question: Which open-market bidder accounts are winning most impressions?
  - id: dashboards_campaign_performance_get
    intent: Get performance for one campaign
    question: How is a single campaign performing?
  - id: dashboards_campaigns_get
    intent: Rank top campaigns
    question: Which campaigns are winning the most impressions?
  - id: dashboards_comparative_day_performance_get
    intent: Compare day-over-day performance
    question: How does today's performance compare with yesterday?
  - id: dashboards_creative_performance_get
    intent: Get performance for one creative
    question: How is a single creative performing?
  - id: dashboards_day_performance_get
    intent: Get daily performance
    question: What did my account earn each day this week?
  phrasing_ops: 27
  slug: magnite-dashboards-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Deal Id Lists API from Magnite — 9 operation(s) for deal id lists.
  name: Magnite Deal Id Lists API
  phrasing_intents:
  - id: deal_id_lists_get
    intent: List deal ID lists
    question: What deal ID lists exist in my account?
  - id: deal_id_lists_post
    intent: Create a deal ID list
    question: How do I create a new list of deal IDs?
  - id: deal_id_lists_id_get
    intent: Get a deal ID list
    question: What deal IDs are in a particular list?
  - id: deal_id_lists_id_put
    intent: Update a deal ID list
    question: How do I change the deal IDs in an existing list?
  - id: deal_id_lists_id_delete
    intent: Delete a deal ID list
    question: How do I delete a deal ID list?
  - id: deal_id_lists_deal_id_list_id_deal_ids_get
    intent: List deal IDs in a list
    question: Which deal IDs are in a given list?
  - id: deal_id_lists_deal_id_list_id_deal_ids_bulk_create_post
    intent: Add deal IDs to a list in bulk
    question: How do I add many deal IDs to a list at once?
  - id: deal_id_lists_deal_id_list_id_deal_ids_bulk_delete_delete
    intent: Remove deal IDs from a list in bulk
    question: How do I remove several deal IDs from a list at once?
  phrasing_ops: 12
  slug: magnite-deal-id-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Deal Lists API from Magnite — 15 operation(s) for deal lists.
  name: Magnite Deal Lists API
  phrasing_intents:
  - id: deal_lists_get
    intent: List deal lists (v0)
    question: Which deal lists exist in my account?
  - id: deal_lists_post
    intent: Create a deal list (v0)
    question: How do I create a new deal list?
  - id: deal_lists_id_get
    intent: Show a deal list (v0)
    question: What are the details of one deal list?
  - id: deal_lists_id_put
    intent: Update a deal list (v0)
    question: Can I rename or change the status of a deal list?
  - id: deal_lists_id_delete
    intent: Delete a deal list (v0)
    question: Can I permanently delete a deal list?
  - id: deal_lists_id_deals_get
    intent: List deals in a deal list (v0)
    question: Which deals are in a particular deal list?
  - id: deal_lists_id_deals_bulk_create_post
    intent: Add deals to a deal list (v0)
    question: How do I add several deals to a deal list at once?
  - id: deal_lists_id_deals_bulk_delete_delete
    intent: Remove deals from a deal list (v0)
    question: Can I remove several deals from a deal list in one call?
  phrasing_ops: 21
  slug: magnite-deal-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Demand Labels API from Magnite — 6 operation(s) for demand labels.
  name: Magnite Demand Labels API
  phrasing_intents:
  - id: demand_labels_get
    intent: List demand labels (v0)
    question: What demand labels are defined in the v0 API?
  - id: demand_labels_post
    intent: Create a demand label (v0)
    question: How do I create a new demand label with the v0 API?
  - id: demand_labels_id_get
    intent: Get a demand label (v0)
    question: What does a single demand label look like in the v0 API?
  - id: demand_labels_id_put
    intent: Replace a demand label (v0)
    question: How do I overwrite a demand label with the v0 API?
  - id: demand_labels_id_delete
    intent: Delete a demand label (v0)
    question: How do I delete a demand label with the v0 API?
  - id: getApiV1DemandLabels
    intent: List demand labels (v1)
    question: What demand labels exist in the v1 API?
  - id: postApiV1DemandLabels
    intent: Create a demand label (v1)
    question: How do I create a demand label with the v1 API?
  - id: getApiV1DemandLabelsById
    intent: Get a demand label (v1)
    question: What does a single demand label look like in the v1 API?
  phrasing_ops: 12
  slug: magnite-demand-labels-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Demand Partners API from Magnite — 2 operation(s) for demand partners.
  name: Magnite Demand Partners API
  phrasing_intents:
  - id: demand_partners_get
    intent: List demand partners
    question: Which demand partners are set up in my account?
  - id: demand_partners_post
    intent: Create a demand partner
    question: How do I add a new demand partner?
  - id: demand_partners_id_get
    intent: Get a demand partner
    question: What are the details of one demand partner?
  - id: demand_partners_id_put
    intent: Edit a demand partner
    question: How do I update an existing demand partner?
  - id: demand_partners_id_delete
    intent: Delete a demand partner
    question: How do I remove a demand partner?
  phrasing_ops: 5
  slug: magnite-demand-partners-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Demand Tags API from Magnite — 17 operation(s) for demand tags.
  name: Magnite Demand Tags API
  phrasing_intents:
  - id: demand_tags_get
    intent: List demand tags
    question: Which demand tags are available for targeting?
  - id: demand_tags_post
    intent: Create a demand tag
    question: How do I create a new demand tag to target a segment?
  - id: demand_tags_id_get
    intent: Get a demand tag (v0)
    question: How do I read one demand tag by ID with the v0 API?
  - id: demand_tags_id_put
    intent: Edit a demand tag (v0)
    question: How do I edit an existing demand tag with the v0 API?
  - id: demand_tags_id_delete
    intent: Delete a demand tag (v0)
    question: How do I delete a demand tag with the v0 API?
  - id: demand_tags_demand_tag_id_demand_tag_keys_get
    intent: List keys of a demand tag (v0)
    question: How do I list the demand tag keys for a demand tag with the v0 API?
  - id: demand_tags_demand_tag_id_demand_tag_keys_post
    intent: Add a key to a demand tag (v0)
    question: How do I add a new key to a demand tag with the v0 API?
  - id: demand_tags_id_duplicate_get
    intent: Duplicate a demand tag (v0)
    question: How do I duplicate a demand tag with the v0 API?
  phrasing_ops: 26
  slug: magnite-demand-tags-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Direct Connection Clearing Terms API from Magnite — 2 operation(s) for direct connection clearing terms.
  name: Magnite Direct Connection Clearing Terms API
  phrasing_intents:
  - id: direct_connection_clearing_terms_get
    intent: List direct connection clearing terms
    question: What clearing terms apply to direct connections?
  - id: direct_connection_clearing_terms_id_get
    intent: Get a direct connection clearing term
    question: What does one direct connection clearing term say?
  phrasing_ops: 2
  slug: magnite-direct-connection-clearing-terms-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Direct Connections API from Magnite — 2 operation(s) for direct connections.
  name: Magnite Direct Connections API
  phrasing_intents:
  - id: direct_connections_get
    intent: List direct connections
    question: Which direct connections are set up in my account?
  - id: direct_connections_id_get
    intent: Get one direct connection
    question: How do I look up a single direct connection by ID?
  phrasing_ops: 2
  slug: magnite-direct-connections-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Domain Lists API from Magnite — 26 operation(s) for domain lists.
  name: Magnite Domain Lists API
  phrasing_intents:
  - id: domain_lists_get
    intent: List domain lists (v0)
    question: Which domain lists do I have in the v0 API?
  - id: domain_lists_post
    intent: Create a domain list (v0)
    question: How do I create a new domain list with the v0 API?
  - id: domain_lists_id_get
    intent: Get a domain list (v0)
    question: What domains are in a particular domain list via v0?
  - id: domain_lists_id_put
    intent: Replace a domain list (v0)
    question: How do I overwrite a whole domain list with v0?
  - id: domain_lists_id_delete
    intent: Delete a domain list (v0)
    question: How do I delete a domain list with the v0 API?
  - id: domain_lists_domain_list_id_domains_get
    intent: List domains in a list (v0)
    question: Which domains are in a domain list according to v0?
  - id: domain_lists_domain_list_id_domains_bulk_create_post
    intent: Add domains to a list (v0)
    question: How do I bulk add domains to a domain list with v0?
  - id: domain_lists_domain_list_id_domains_bulk_delete_delete
    intent: Remove domains from a list (v0)
    question: How do I bulk remove domains from a domain list with v0?
  phrasing_ops: 34
  slug: magnite-domain-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The First Party Partner Segments API from Magnite — 2 operation(s) for first party partner segments.
  name: Magnite First Party Partner Segments API
  phrasing_intents:
  - id: first_party_partner_segments_id_delete
    intent: Delete a first-party partner segment
    question: How do I delete a custom segment I created for my partner?
  - id: first_party_partner_segments_bulk_create_post
    intent: Create many first-party partner segments at once
    question: Can I create several partner segments in one request?
  phrasing_ops: 2
  slug: magnite-first-party-partner-segments-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Forecast API from Magnite — 1 operation(s) for forecast.
  name: Magnite Forecast API
  phrasing_intents:
  - id: forecast_post
    intent: Create a forecast
    question: How do I create a forecast for my campaigns?
  phrasing_ops: 1
  slug: magnite-forecast-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Geo Lists API from Magnite — 4 operation(s) for geo lists.
  name: Magnite Geo Lists API
  phrasing_intents:
  - id: geo_lists_get
    intent: List geo targeting lists
    question: Which geo targeting lists do I have?
  - id: geo_lists_bulk_update_same_attributes_post
    intent: Activate or deactivate several geo lists
    question: Can I turn a batch of geo targeting lists on or off at once?
  - id: geo_lists_permissions_get
    intent: List permissions on geo lists
    question: Who has access to my geo targeting lists?
  - id: geo_lists_id_permissions_get
    intent: Get permissions on one geo list
    question: What permissions does a single geo targeting list have?
  phrasing_ops: 4
  slug: magnite-geo-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Global Fcap Pixels API from Magnite — 6 operation(s) for global fcap pixels.
  name: Magnite Global Fcap Pixels API
  phrasing_intents:
  - id: global_fcap_pixels_get
    intent: List global frequency cap pixels (v0)
    question: Which global frequency cap pixels exist in the v0 API?
  - id: global_fcap_pixels_post
    intent: Create a global frequency cap pixel (v0)
    question: How do I create a global frequency cap pixel with the v0 API?
  - id: global_fcap_pixels_id_get
    intent: Get a global frequency cap pixel (v0)
    question: How do I read one global frequency cap pixel with the v0 API?
  - id: global_fcap_pixels_id_put
    intent: Replace a global frequency cap pixel (v0)
    question: Can I overwrite a global frequency cap pixel with the v0 API?
  - id: global_fcap_pixels_id_delete
    intent: Delete a global frequency cap pixel (v0)
    question: How do I delete a global frequency cap pixel with the v0 API?
  - id: getApiV1GlobalFcapPixels
    intent: List global frequency cap pixels (v1)
    question: Which global frequency cap pixels exist in the v1 API?
  - id: postApiV1GlobalFcapPixels
    intent: Create a global frequency cap pixel (v1)
    question: How do I create a global frequency cap pixel with the v1 API?
  - id: getApiV1GlobalFcapPixelsById
    intent: Get a global frequency cap pixel (v1)
    question: How do I read one global frequency cap pixel with the v1 API?
  phrasing_ops: 12
  slug: magnite-global-fcap-pixels-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Hb Bid Maps API from Magnite — 6 operation(s) for hb bid maps.
  name: Magnite Hb Bid Maps API
  phrasing_intents:
  - id: hb_bid_maps_get
    intent: List v0 header bid maps
    question: Which header bid maps exist in the v0 API?
  - id: hb_bid_maps_post
    intent: Create a v0 header bid map
    question: How do I create a new header bid map in the v0 API?
  - id: hb_bid_maps_id_get
    intent: Show a v0 header bid map
    question: What does one v0 header bid map contain?
  - id: hb_bid_maps_id_put
    intent: Replace a v0 header bid map
    question: Can I overwrite a v0 header bid map entirely?
  - id: hb_bid_maps_id_patch
    intent: Update a v0 header bid map
    question: Can I partially update a v0 header bid map?
  - id: hb_bid_maps_id_delete
    intent: Delete a v0 header bid map
    question: How do I delete a v0 header bid map?
  - id: getApiV1HbBidMaps
    intent: List v1 header bid maps
    question: Which header bid maps are in the v1 API?
  - id: postApiV1HbBidMaps
    intent: Create a v1 header bid map
    question: How do I create a header bid map in the v1 API?
  phrasing_ops: 13
  slug: magnite-hb-bid-maps-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Header Bidding Platforms API from Magnite — 2 operation(s) for header bidding platforms.
  name: Magnite Header Bidding Platforms API
  phrasing_intents:
  - id: header_bidding_platforms_get
    intent: List header bidding platforms
    question: Which header bidding platforms are available for my account?
  - id: header_bidding_platforms_restricted_get
    intent: List restricted header bidding platforms
    question: Which header bidding platforms are restricted for my account?
  phrasing_ops: 2
  slug: magnite-header-bidding-platforms-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Ip Lists API from Magnite — 9 operation(s) for ip lists.
  name: Magnite Ip Lists API
  phrasing_intents:
  - id: ip_lists_get
    intent: List IP address lists
    question: Which IP address lists do I have?
  - id: ip_lists_post
    intent: Create an IP address list
    question: How do I create a new list of IP addresses?
  - id: ip_lists_id_get
    intent: Get an IP address list
    question: What IPs are in a particular IP list?
  - id: ip_lists_id_put
    intent: Update an IP address list
    question: Can I change the name or description of an existing IP list?
  - id: ip_lists_id_delete
    intent: Delete an IP address list
    question: How do I delete an IP list I no longer need?
  - id: ip_lists_ip_list_id_ips_get
    intent: List IPs in an IP list
    question: Which IP addresses are in a given IP list?
  - id: ip_lists_ip_list_id_ips_bulk_create_post
    intent: Add IPs to an IP list in bulk
    question: Can I add many IP addresses to an IP list at once?
  - id: ip_lists_ip_list_id_ips_bulk_delete_delete
    intent: Remove specific IPs from an IP list
    question: Can I remove certain IP addresses from an IP list without deleting the list?
  phrasing_ops: 12
  slug: magnite-ip-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The ISP Lists API from Magnite — 11 operation(s) for isp lists.
  name: Magnite ISP Lists API
  phrasing_intents:
  - id: isp_lists_get
    intent: List ISP lists
    question: Which ISP lists are available to me?
  - id: isp_lists_post
    intent: Create an ISP list
    question: How do I create a new ISP list?
  - id: isp_lists_id_get
    intent: Get an ISP list
    question: What is in a particular ISP list?
  - id: isp_lists_id_patch
    intent: Update an ISP list
    question: Can I rename an ISP list?
  - id: isp_lists_id_delete
    intent: Delete an ISP list
    question: How do I delete an ISP list?
  - id: isp_lists_permissions_get
    intent: List ISP list permissions
    question: Which users have access to my ISP lists?
  - id: isp_lists_id_isp_names_get
    intent: List ISPs in an ISP list
    question: Which internet service providers are in an ISP list?
  - id: isp_lists_id_permissions_get
    intent: Get ISP list permissions
    question: Who has access to a specific ISP list?
  phrasing_ops: 14
  slug: magnite-isp-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Keys API from Magnite — 4 operation(s) for keys.
  name: Magnite Keys API
  phrasing_intents:
  - id: keys_get
    intent: List key values
    question: What values are stored under each key?
  - id: keys_post
    intent: Create a key
    question: How do I add a new key to the key store?
  - id: keys_id_get
    intent: Get a key
    question: What is stored under a particular key?
  - id: keys_id_put
    intent: Replace a key
    question: How do I overwrite a key's value?
  - id: keys_id_delete
    intent: Delete a key
    question: How do I remove a key from the key store?
  - id: keys_key_id_values_get
    intent: List a key's values
    question: What values are assigned to a given key?
  - id: keys_key_id_values_post
    intent: Add a value to a key
    question: How do I add a new value to an existing key?
  - id: keys_key_id_values_value_id_get
    intent: Get a key value
    question: What is the value of one entry under a key?
  phrasing_ops: 11
  slug: magnite-keys-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Magnite Programmatic API from Magnite — 1 operation(s) for magnite programmatic.
  name: Magnite Programmatic API
  phrasing_intents:
  - id: magnite_programmatic_contentMetadata_search_get
    intent: Search content-targeting values
    question: Can I look up content-targeting values for a field like genre or content type?
  phrasing_ops: 1
  slug: magnite-magnite-programmatic-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Metro Area Lists API from Magnite — 6 operation(s) for metro area lists.
  name: Magnite Metro Area Lists API
  phrasing_intents:
  - id: metro_area_lists_get
    intent: List metro area lists (v0)
    question: What metro area lists exist in the v0 API?
  - id: metro_area_lists_post
    intent: Create a metro area list (v0)
    question: How do I create a new metro area list with the v0 API?
  - id: metro_area_lists_id_get
    intent: Get a metro area list (v0)
    question: What are the metro area codes in a v0 metro area list?
  - id: metro_area_lists_id_put
    intent: Replace a metro area list (v0)
    question: How do I overwrite a v0 metro area list entirely?
  - id: metro_area_lists_id_delete
    intent: Delete a metro area list (v0)
    question: How do I delete a v0 metro area list?
  - id: getApiV1MetroAreaLists
    intent: List metro area lists (v1)
    question: What metro area lists are available in the v1 API?
  - id: postApiV1MetroAreaLists
    intent: Create a metro area list (v1)
    question: How do I create a metro area list from a CSV in v1?
  - id: getApiV1MetroAreaListsById
    intent: Get a metro area list (v1)
    question: What codes are in a v1 metro area list?
  phrasing_ops: 12
  slug: magnite-metro-area-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Notifications API from Magnite — 7 operation(s) for notifications.
  name: Magnite Notifications API
  phrasing_intents:
  - id: notifications_account_get
    intent: List account notifications
    question: What notifications has my account received?
  - id: notifications_user_get
    intent: List my notifications
    question: What notifications have been sent to me?
  - id: notifications_user_mark-read_put
    intent: Mark all my notifications as read
    question: How do I mark every notification I've received as read?
  - id: notifications_user_mark-unread_put
    intent: Mark all my notifications as unread
    question: Can I make all my notifications unread again?
  - id: notifications_user_id_get
    intent: Get one notification
    question: What does a specific notification say?
  - id: notifications_user_id_mark-read_put
    intent: Mark one notification as read
    question: How do I mark a single notification as read?
  - id: notifications_user_id_mark-unread_put
    intent: Mark one notification as unread
    question: Can I make one notification unread again?
  phrasing_ops: 7
  slug: magnite-notifications-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Operative API from Magnite — 2 operation(s) for operative.
  name: Magnite Operative API
  phrasing_intents:
  - id: operative_advertisers_post
    intent: Create an advertiser in Operative
    question: How do I add a new advertiser to the Operative integration?
  - id: operative_orders_post
    intent: Create an order in Operative
    question: How do I create a new order in the Operative integration?
  - id: operative_orders_put
    intent: Update an existing Operative order
    question: Can I edit an order that already exists in Operative?
  phrasing_ops: 3
  slug: magnite-operative-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Parameter Lists API from Magnite — 9 operation(s) for parameter lists.
  name: Magnite Parameter Lists API
  phrasing_intents:
  - id: parameter_lists_get
    intent: List parameter lists
    question: Which parameter lists exist in my account?
  - id: parameter_lists_post
    intent: Create a parameter list
    question: How do I create a new parameter list?
  - id: parameter_lists_id_get
    intent: Get a parameter list
    question: What values does a particular parameter list contain?
  - id: parameter_lists_id_put
    intent: Update a parameter list
    question: How do I change the values of an existing parameter list?
  - id: parameter_lists_id_delete
    intent: Delete a parameter list
    question: How do I delete a parameter list?
  - id: parameter_lists_parameter_list_id_values_get
    intent: List values of a parameter list
    question: Which values are in a given parameter list?
  - id: parameter_lists_parameter_list_id_values_bulk_create_post
    intent: Bulk add values to a parameter list
    question: How do I add many values to a parameter list at once?
  - id: parameter_lists_parameter_list_id_values_bulk_delete_delete
    intent: Bulk remove values from a parameter list
    question: How do I remove several values from a parameter list in one request?
  phrasing_ops: 12
  slug: magnite-parameter-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Partner Segments API from Magnite — 10 operation(s) for partner segments.
  name: Magnite Partner Segments API
  phrasing_intents:
  - id: partner_segments_get
    intent: List partner segments (v0)
    question: Which partner segments exist in the v0 API?
  - id: partner_segments_id_get
    intent: Get a partner segment (v0)
    question: How do I look up one partner segment by ID in the v0 API?
  - id: partner_segments_id_put
    intent: Replace a partner segment (v0)
    question: Can I overwrite a partner segment's definition with the v0 API?
  - id: partner_segments_id_delete
    intent: Delete a partner segment (v0)
    question: How do I delete a partner segment with the v0 API?
  - id: partner_segments_bulk_create_post
    intent: Create partner segments in bulk (v0)
    question: Can I create many partner segments at once with the v0 API?
  - id: getApiV1PartnerSegments
    intent: List partner segments (v1)
    question: Which partner segments exist in the v1 API?
  - id: getApiV1PartnerSegmentsById
    intent: Get a partner segment (v1)
    question: How do I look up one partner segment by ID in the v1 API?
  - id: partner_segments_id_patch
    intent: Activate or deactivate a partner segment (v1)
    question: Can I deactivate a partner segment without deleting it?
  phrasing_ops: 14
  slug: magnite-partner-segments-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Permissions API from Magnite — 2 operation(s) for permissions.
  name: Magnite Permissions API
  phrasing_intents:
  - id: permissions_get
    intent: List system-wide permissions
    question: Which system-wide permissions exist across the platform?
  - id: permissions_apps_get
    intent: List component permissions
    question: Which permissions exist for supply, demand and targeting components?
  phrasing_ops: 2
  slug: magnite-permissions-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Postal Code Lists API from Magnite — 6 operation(s) for postal code lists.
  name: Magnite Postal Code Lists API
  phrasing_intents:
  - id: postal_code_lists_get
    intent: List postal code lists (v0)
    question: Which postal code lists exist in the v0 API?
  - id: postal_code_lists_post
    intent: Create a postal code list (v0)
    question: How do I create a new postal code list with the v0 API?
  - id: postal_code_lists_id_get
    intent: Get a postal code list (v0)
    question: What are the details of one postal code list in the v0 API?
  - id: postal_code_lists_id_put
    intent: Replace a postal code list (v0)
    question: How do I overwrite a postal code list with the v0 API?
  - id: postal_code_lists_id_delete
    intent: Delete a postal code list (v0)
    question: How do I delete a postal code list with the v0 API?
  - id: getApiV1PostalCodeLists
    intent: List postal code lists (v1)
    question: Which postal code lists exist in the v1 API?
  - id: postApiV1PostalCodeLists
    intent: Create a postal code list (v1)
    question: How do I create a postal code list in the v1 API?
  - id: getApiV1PostalCodeListsById
    intent: Get a postal code list (v1)
    question: What are the details of one postal code list in the v1 API?
  phrasing_ops: 12
  slug: magnite-postal-code-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Publisher Id Lists API from Magnite — 9 operation(s) for publisher id lists.
  name: Magnite Publisher Id Lists API
  phrasing_intents:
  - id: publisher_id_lists_get
    intent: List publisher ID lists
    question: Which publisher ID lists do I have?
  - id: publisher_id_lists_post
    intent: Create a publisher ID list
    question: How do I create a new list of publisher IDs?
  - id: publisher_id_lists_id_get
    intent: Show a publisher ID list
    question: What publisher IDs are in a particular list?
  - id: publisher_id_lists_id_put
    intent: Update a publisher ID list
    question: How do I change the publisher IDs in a list?
  - id: publisher_id_lists_id_delete
    intent: Delete a publisher ID list
    question: How do I remove a publisher ID list?
  - id: publisher_id_lists_publisher_id_list_id_publisher_ids_get
    intent: List publisher IDs in a list
    question: Which publisher IDs are in a given list?
  - id: publisher_id_lists_publisher_id_list_id_publisher_ids_bulk_create_post
    intent: Bulk add publisher IDs to a list
    question: How do I add many publisher IDs to a list at once?
  - id: publisher_id_lists_publisher_id_list_id_publisher_ids_bulk_delete_delete
    intent: Bulk remove publisher IDs from a list
    question: How do I remove several publisher IDs from a list?
  phrasing_ops: 12
  slug: magnite-publisher-id-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Report API from Magnite — 2 operation(s) for report.
  name: Magnite Report API
  phrasing_intents:
  - id: report_post
    intent: Create a Delivery report
    question: How do I generate a Delivery report for my account?
  - id: postApiV1Report
    intent: Create a report via the v1 endpoint
    question: Can I create a report using the v1 reports endpoint?
  phrasing_ops: 2
  slug: magnite-report-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Report Templates API from Magnite — 3 operation(s) for report templates.
  name: Magnite Report Templates API
  phrasing_intents:
  - id: reports_templates_get
    intent: List report templates
    question: What report templates are available to me?
  - id: reports_templates_post
    intent: Create a report template
    question: How do I save a new report template?
  - id: reports_templates_id_get
    intent: Show a report template
    question: What name and description does a particular report template have?
  - id: reports_templates_id_patch
    intent: Update a report template
    question: Does updating a report template overwrite parameters I leave out?
  - id: reports_templates_id_delete
    intent: Delete a report template
    question: How do I delete a report template I no longer use?
  - id: reports_templates_id_set_default_post
    intent: Set a report template as default
    question: How do I make one report template my default?
  phrasing_ops: 6
  slug: magnite-report-templates-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Reports API from Magnite — 4 operation(s) for reports.
  name: Magnite Reports API
  phrasing_intents:
  - id: reports_post
    intent: Request a report to be generated
    question: How do I generate a Reach & Frequency report for my ClearLine account?
  - id: postApiV1Reports
    intent: Create a report (v1)
    question: Can I sort the report rows when I create it?
  - id: reports_id_get
    intent: Get a report
    question: Has my report finished building?
  - id: reports_download_id_get
    intent: Download a report
    question: How do I download a report as a file?
  phrasing_ops: 4
  slug: magnite-reports-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Run As API from Magnite — 4 operation(s) for run as.
  name: Magnite Run As API
  phrasing_intents:
  - id: run_as_available_users_get
    intent: List users I can run as
    question: Which users can I run as in SpringServe?
  - id: run_as_permission_get
    intent: Check if I can run as another user
    question: Do I have permission to run as another user?
  - id: run_as_start_post
    intent: Run as another user
    question: How do I switch into another user's account?
  - id: run_as_stop_post
    intent: Stop running as another user
    question: How do I stop running as another user and go back to my own account?
  phrasing_ops: 4
  slug: magnite-run-as-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Scanned Creative Lists API from Magnite — 11 operation(s) for scanned creative lists.
  name: Magnite Scanned Creative Lists API
  phrasing_intents:
  - id: scanned_creative_lists_get
    intent: List scanned creative lists
    question: Which scanned creative lists have I saved?
  - id: scanned_creative_lists_post
    intent: Create a scanned creative list
    question: How do I create a scanned creative list?
  - id: scanned_creative_lists_id_get
    intent: Get a scanned creative list
    question: What are the details of one scanned creative list?
  - id: scanned_creative_lists_id_patch
    intent: Update a scanned creative list
    question: Can I edit the name or settings of a scanned creative list?
  - id: scanned_creative_lists_id_delete
    intent: Delete a scanned creative list
    question: How do I delete a scanned creative list?
  - id: scanned_creative_lists_permissions_get
    intent: List scanned creative list permissions
    question: Who has access to my scanned creative lists?
  - id: scanned_creative_lists_id_creatives_get
    intent: List creatives in a scanned creative list
    question: What ads are in a scanned creative list?
  - id: scanned_creative_lists_id_permissions_get
    intent: Get scanned creative list permissions
    question: What permissions does a scanned creative list have?
  phrasing_ops: 14
  slug: magnite-scanned-creative-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Scheduled Reports API from Magnite — 3 operation(s) for scheduled reports.
  name: Magnite Scheduled Reports API
  phrasing_intents:
  - id: scheduled_reports_get
    intent: List scheduled reports
    question: Which scheduled reports are set up for my account?
  - id: scheduled_reports_post
    intent: Create a scheduled report
    question: How do I schedule a report to run automatically?
  - id: scheduled_reports_id_get
    intent: Get a scheduled report
    question: What are the settings of one scheduled report?
  - id: scheduled_reports_id_patch
    intent: Update a scheduled report
    question: Can I change the recipients of an existing scheduled report?
  - id: scheduled_reports_id_delete
    intent: Delete a scheduled report
    question: How do I stop a scheduled report from running?
  - id: scheduled_reports_bulk_update_same_attributes_put
    intent: Update many scheduled reports at once
    question: Can I change the same setting on several scheduled reports in one call?
  phrasing_ops: 6
  slug: magnite-scheduled-reports-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Search API from Magnite — 14 operation(s) for search.
  name: Magnite Search API
  slug: magnite-search-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Segments API from Magnite — 9 operation(s) for segments.
  name: Magnite Segments API
  phrasing_intents:
  - id: segments_get
    intent: List audience segments
    question: Which audience segments exist in my account?
  - id: segments_post
    intent: Create an audience segment
    question: How do I create a new audience segment?
  - id: segments_id_get
    intent: Get an audience segment
    question: What are the details of one segment?
  - id: segments_id_put
    intent: Update an audience segment
    question: Can I rename an existing segment?
  - id: segments_id_delete
    intent: Delete an audience segment
    question: How do I delete a segment I no longer use?
  - id: segments_segment_id_items_get
    intent: List items in a segment
    question: Which device IDs or cookies are in a segment?
  - id: segments_segment_id_items_bulk_create_post
    intent: Add items to a segment
    question: How do I add device IDs or cookies to a segment?
  - id: segments_segment_id_items_bulk_delete_delete
    intent: Remove specific items from a segment
    question: Can I remove certain device IDs or cookies from a segment?
  phrasing_ops: 12
  slug: magnite-segments-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Session API from Magnite — 1 operation(s) for session.
  name: Magnite Session API
  phrasing_intents:
  - id: session_get
    intent: Get the current user session
    question: Which account and session id is the logged-in user on?
  - id: session_delete
    intent: Log out of the SpringServe UI
    question: How do I log myself out of the SpringServe UI?
  phrasing_ops: 2
  slug: magnite-session-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The State Lists API from Magnite — 6 operation(s) for state lists.
  name: Magnite State Lists API
  phrasing_intents:
  - id: state_lists_get
    intent: List state lists (v0)
    question: What state lists exist in the v0 API?
  - id: state_lists_post
    intent: Create a state list (v0)
    question: How do I create a new state list with the v0 API?
  - id: state_lists_id_get
    intent: Get a state list (v0)
    question: What states are in a particular state list according to the v0 API?
  - id: state_lists_id_put
    intent: Replace a state list (v0)
    question: How do I overwrite a state list entirely with the v0 API?
  - id: state_lists_id_delete
    intent: Delete a state list (v0)
    question: How do I delete a state list with the v0 API?
  - id: getApiV1StateLists
    intent: List state lists (v1)
    question: Which state lists are available in the v1 API?
  - id: postApiV1StateLists
    intent: Create a state list (v1)
    question: How do I create a state list in the v1 API?
  - id: getApiV1StateListsById
    intent: Get a state list (v1)
    question: What states are in a particular state list according to the v1 API?
  phrasing_ops: 12
  slug: magnite-state-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Supply Labels API from Magnite — 6 operation(s) for supply labels.
  name: Magnite Supply Labels API
  phrasing_intents:
  - id: supply_labels_get
    intent: List v0 supply labels
    question: What supply labels exist in the v0 API?
  - id: supply_labels_post
    intent: Create a v0 supply label
    question: How do I create a supply label with the v0 API?
  - id: supply_labels_id_get
    intent: Get a v0 supply label
    question: What are the details of one v0 supply label?
  - id: supply_labels_id_put
    intent: Replace a v0 supply label
    question: How do I overwrite a v0 supply label's details?
  - id: supply_labels_id_delete
    intent: Delete a v0 supply label
    question: How do I delete a supply label with the v0 API?
  - id: getApiV1SupplyLabels
    intent: List v1 supply labels
    question: What supply labels exist in the v1 API?
  - id: postApiV1SupplyLabels
    intent: Create a v1 supply label
    question: How do I create a supply label with the v1 API?
  - id: getApiV1SupplyLabelsById
    intent: Get a v1 supply label
    question: What are the details of one v1 supply label?
  phrasing_ops: 12
  slug: magnite-supply-labels-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Supply Name Lists API from Magnite — 11 operation(s) for supply name lists.
  name: Magnite Supply Name Lists API
  phrasing_intents:
  - id: supply_name_lists_get
    intent: List supply name lists
    question: Which supply name lists do I have?
  - id: supply_name_lists_post
    intent: Create a supply name list
    question: How do I create a new supply name list?
  - id: supply_name_lists_id_get
    intent: Get a supply name list
    question: What publishers are in a particular supply name list?
  - id: supply_name_lists_id_patch
    intent: Update a supply name list
    question: Can I rename a supply name list?
  - id: supply_name_lists_id_delete
    intent: Delete a supply name list
    question: How do I delete a supply name list?
  - id: supply_name_lists_permissions_get
    intent: List supply name list permissions
    question: Who has access to my supply name lists?
  - id: supply_name_lists_id_permissions_get
    intent: Get a supply name list's permissions
    question: What permissions does a single supply name list have?
  - id: supply_name_lists_id_supply_names_get
    intent: List publishers in a supply name list
    question: Which publishers are in a supply name list?
  phrasing_ops: 14
  slug: magnite-supply-name-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Supply Partners API from Magnite — 2 operation(s) for supply partners.
  name: Magnite Supply Partners API
  phrasing_intents:
  - id: supply_partners_get
    intent: List supply partners
    question: Which supply partners are configured in my account?
  - id: supply_partners_post
    intent: Create a supply partner
    question: How do I add a new supply partner?
  - id: supply_partners_id_get
    intent: Get a supply partner
    question: What details are stored for one supply partner?
  - id: supply_partners_id_put
    intent: Update a supply partner
    question: How do I change a supply partner's details?
  - id: supply_partners_id_delete
    intent: Delete a supply partner
    question: How do I remove a supply partner?
  phrasing_ops: 5
  slug: magnite-supply-partners-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Supply Routers API from Magnite — 3 operation(s) for supply routers.
  name: Magnite Supply Routers API
  phrasing_intents:
  - id: supply_routers_get
    intent: List supply routers
    question: Which supply routers are configured in my account?
  - id: supply_routers_post
    intent: Create a supply router
    question: How do I add a new supply router?
  - id: supply_routers_id_get
    intent: Get a supply router
    question: What are the settings of one supply router?
  - id: supply_routers_id_put
    intent: Update a supply router
    question: Can I change the settings of an existing supply router?
  - id: supply_routers_id_delete
    intent: Delete a supply router
    question: How do I remove a supply router?
  - id: supply_routers_download_get
    intent: Download supply router CSV
    question: Can I export supply router data as a CSV?
  phrasing_ops: 6
  slug: magnite-supply-routers-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Supply Tags API from Magnite — 9 operation(s) for supply tags.
  name: Magnite Supply Tags API
  phrasing_intents:
  - id: supply_tags_get
    intent: List v0 supply tags
    question: What supply tags exist in the v0 API?
  - id: supply_tags_post
    intent: Create a v0 supply tag
    question: How do I create a supply tag in the v0 API?
  - id: supply_tags_id_get
    intent: Get a v0 supply tag
    question: What are the details of one v0 supply tag?
  - id: supply_tags_id_put
    intent: Update a v0 supply tag
    question: Can I change the advanced floor rules on a v0 supply tag?
  - id: supply_tags_id_delete
    intent: Delete a v0 supply tag
    question: How do I delete a supply tag in the v0 API?
  - id: supply_tags_id_duplicate_get
    intent: Duplicate a v0 supply tag
    question: Can I copy an existing supply tag into a new one in v0?
  - id: getApiV1SupplyTags
    intent: List v1 supply tags
    question: Which supply tags exist in the v1 API?
  - id: getApiV1SupplyTagsById
    intent: Get a v1 supply tag
    question: What does a single v1 supply tag contain?
  phrasing_ops: 12
  slug: magnite-supply-tags-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The System Settings API from Magnite — 2 operation(s) for system settings.
  name: Magnite System Settings API
  phrasing_intents:
  - id: system_settings_permissions_get
    intent: List system setting permissions
    question: Which permissions can I set on system settings?
  - id: system_settings_id_permissions_get
    intent: Get a system setting permission
    question: How do I look up one system setting permission by id?
  phrasing_ops: 2
  slug: magnite-system-settings-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Tag Creatives API from Magnite — 2 operation(s) for tag creatives.
  name: Magnite Tag Creatives API
  phrasing_intents:
  - id: tag_creatives_get
    intent: List tag creatives
    question: What tag creatives are available for my account?
  - id: tag_creatives_post
    intent: Create a tag creative
    question: How do I create a new creative that can be targeted by tags?
  - id: tag_creatives_id_get
    intent: Get a tag creative
    question: What are the details of one tag creative?
  - id: tag_creatives_id_put
    intent: Update a tag creative
    question: Can I change the details of an existing tag creative?
  - id: tag_creatives_id_delete
    intent: Delete a tag creative
    question: How do I remove a creative from tag targeting?
  phrasing_ops: 5
  slug: magnite-tag-creatives-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Tiles API from Magnite — 2 operation(s) for tiles.
  name: Magnite Tiles API
  phrasing_intents:
  - id: tiles_get
    intent: List tiles
    question: What tiles are available in the SpringServe UI API?
  - id: tiles_post
    intent: Create a tile
    question: How do I create a new tile?
  - id: tiles_id_get
    intent: Get a tile
    question: How do I look up one tile by ID?
  - id: tiles_id_put
    intent: Update a tile
    question: How do I edit an existing tile?
  - id: tiles_id_delete
    intent: Delete a tile
    question: How do I delete a tile?
  phrasing_ops: 5
  slug: magnite-tiles-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Timezones API from Magnite — 1 operation(s) for timezones.
  name: Magnite Timezones API
  phrasing_intents:
  - id: timezones_get
    intent: List all timezones
    question: What timezone names and offsets does the platform support?
  phrasing_ops: 1
  slug: magnite-timezones-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The entity that combines a User and an Account and defines the role the user plays on that account
  name: Magnite User Accounts API
  phrasing_intents:
  - id: user_accounts_get
    intent: List user accounts
    question: Which user accounts exist in the account management system?
  - id: user_accounts_post
    intent: Create a user account
    question: How do I create a new user account?
  - id: user_accounts_id_get
    intent: Get a user account
    question: What are the details of one user account?
  - id: user_accounts_id_patch
    intent: Update a user account
    question: How do I edit an existing user account?
  - id: user_accounts_id_delete
    intent: Delete a user account
    question: How do I delete a user account?
  - id: user_accounts_bulk_update_same_attributes_post
    intent: Bulk update user accounts
    question: Can I update the same attribute on many user accounts at once?
  - id: user_accounts_meta_get
    intent: Get user account metadata
    question: What metadata does the user account collection have?
  - id: user_accounts_permissions_get
    intent: List user account permissions
    question: Which permissions are available for user accounts?
  phrasing_ops: 9
  slug: magnite-user-accounts-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Users API from Magnite — 6 operation(s) for users.
  name: Magnite Users API
  phrasing_intents:
  - id: users_get
    intent: List users
    question: Who are the users in my account?
  - id: users_id_get
    intent: Get a user
    question: Can I look up one user by ID?
  - id: users_account_managers_get
    intent: List account managers
    question: Which users can be account managers?
  - id: users_current_get
    intent: Get the current user
    question: Who am I logged in as?
  - id: users_current_patch
    intent: Update the current user
    question: Can I change my own user profile?
  - id: users_permissions_get
    intent: List my permissions
    question: What permissions do I have?
  - id: users_id_permissions_get
    intent: Get another user's permissions
    question: Can I see the permissions of another user?
  phrasing_ops: 7
  slug: magnite-users-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Value Lists API from Magnite — 2 operation(s) for value lists.
  name: Magnite Value Lists API
  phrasing_intents:
  - id: value_lists_get
    intent: List value lists
    question: What value lists are available in Magnite?
  - id: value_lists_post
    intent: Create a value list
    question: How do I create a new value list for targeting?
  - id: value_lists_id_get
    intent: Get a value list
    question: How do I view one value list?
  - id: value_lists_id_put
    intent: Update a value list
    question: How do I edit an existing value list?
  - id: value_lists_id_delete
    intent: Delete a value list
    question: How do I delete a value list?
  phrasing_ops: 5
  slug: magnite-value-lists-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Vendors API from Magnite — 2 operation(s) for vendors.
  name: Magnite Vendors API
  phrasing_intents:
  - id: vendors_get
    intent: List vendors
    question: Which vendors are set up in SpringServe?
  - id: vendors_id_get
    intent: Get a vendor
    question: How do I look up one vendor by ID?
  phrasing_ops: 2
  slug: magnite-vendors-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The Videos API from Magnite — 2 operation(s) for videos.
  name: Magnite Videos API
  phrasing_intents:
  - id: videos_get
    intent: List video creatives
    question: Which video creatives have I uploaded?
  - id: videos_post
    intent: Create a video creative
    question: How do I upload a new video creative?
  - id: videos_id_get
    intent: Get a video creative
    question: How do I view one video creative?
  - id: videos_id_put
    intent: Update a video creative
    question: How do I edit an existing video creative?
  - id: videos_id_delete
    intent: Delete a video creative
    question: How do I delete a video creative?
  phrasing_ops: 5
  slug: magnite-videos-api
- baseURL: https://console.springserve.com
  baseurl_source: declared
  description: The White Labels API from Magnite — 1 operation(s) for white labels.
  name: Magnite White Labels API
  phrasing_intents:
  - id: accounts_account_id_white_label_get
    intent: Get an account's white label settings
    question: What white label settings are configured for my account?
  phrasing_ops: 1
  slug: magnite-white-labels-api
- description: 'Magnite''s Exchange API (xAPI) protobuf extensions to the IAB OpenRTB 2.x protobuf definitions, published in the open on GitHub. Defines Magnite-specific OpenRTB extension fields (extension IDs in the '
  name: Magnite Exchange API (xAPI) OpenRTB Extensions
  slug: rubicon-project-openrtb-xapi
artifact_total: 93
collections:
- collection_type: open
  name: SpringServe UI API (V0)
  slug: open-magnite-springserve-v0
- collection_type: open
  name: SpringServe UI API
  slug: open-magnite-springserve-v1
common:
- group: other
  href: https://artifacts.apis.io/magnite/capabilities/magnite-capability-edges.yml
  title: Magnite Business Capability Map
  type: CapabilityMap
  url: capabilities/magnite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/magnite/agentic-access/magnite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/magnite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/magnite/authentication/magnite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magnite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/magnite/security/magnite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magnite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.magnite.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.magnite.com/about-us/
- group: other
  title: ''
  type: Sellers
  url: https://www.magnite.com/sellers/
- group: other
  title: ''
  type: Buyers
  url: https://www.magnite.com/buyers/
- group: other
  title: ''
  type: MagniteStreaming
  url: https://www.magnite.com/solutions/magnite-streaming/
- group: other
  title: ''
  type: SpringServe
  url: https://www.springserve.com
- group: other
  title: ''
  type: ClearLine
  url: https://www.magnite.com/solutions/clearline/
- group: other
  title: ''
  type: DVPlus
  url: https://www.magnite.com/solutions/dv/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.magnite.com/help
- group: docs
  title: ''
  type: Documentation
  url: https://help.magnite.com/help/developer-documentation
- group: other
  title: ''
  type: StreamingPublicAPI
  url: https://help.magnite.com/help/api-documentation-test
- group: docs
  title: ''
  type: SpringServeAPIDocs
  url: https://springserve.atlassian.net/wiki/spaces/SSD/pages/1573617663/API+-+Getting+Started
- group: other
  title: ''
  type: SpringServeReportingAPI
  url: https://springserve.atlassian.net/wiki/spaces/SSD/pages/1588035603/Reporting+API
- group: start
  title: ''
  type: SDKQuickStart
  url: https://help.magnite.com/help/sdk-quick-start-guide
- group: build
  title: ''
  type: iOSSDK
  url: https://help.magnite.com/help/in-app-sdk-integration-guide-ios
- group: build
  title: ''
  type: AndroidSDK
  url: https://help.magnite.com/help/in-app-sdk-integration-guide-android
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/SpringServe/springserve-python
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/springserve/
- group: company
  title: ''
  type: Blog
  url: https://www.magnite.com/blog/
- group: company
  title: ''
  type: Press
  url: https://www.magnite.com/press/
- group: other
  title: ''
  type: Glossary
  url: https://www.magnite.com/glossary/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.magnite.com
- group: company
  title: ''
  type: Careers
  url: https://www.magnite.com/careers/
- group: build
  title: ''
  type: SpringServeGitHub
  url: https://github.com/SpringServe
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/magnite
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/magniteinc
- group: other
  title: ''
  type: NASDAQ
  url: https://www.nasdaq.com/market-activity/stocks/mgni
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Magnite_Inc
- group: docs
  href: https://artifacts.apis.io/magnite/openapi/_original/magnite-springserve-v1-openapi.yml
  title: SpringServe UI API v1
  type: OpenAPI
  url: openapi/_original/magnite-springserve-v1-openapi.yml
- group: docs
  href: https://artifacts.apis.io/magnite/openapi/_original/magnite-springserve-v0-openapi.yml
  title: SpringServe UI API v0
  type: OpenAPI
  url: openapi/_original/magnite-springserve-v0-openapi.yml
- group: other
  href: https://artifacts.apis.io/magnite/overlays/magnite-springserve-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/magnite-springserve-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/magnite/overlays/magnite-springserve-v0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/magnite-springserve-v0-overlay.yaml
- group: build
  href: https://artifacts.apis.io/magnite/packages/magnite-packages.yml
  title: ''
  type: Packages
  url: packages/magnite-packages.yml
- group: build
  href: https://artifacts.apis.io/magnite/packages/magnite-packages.yml
  title: 'First-party SDKs: springserve (PyPI), com.magnite.sdk:ads-sdk (Maven), MagniteSDK (CocoaPods)'
  type: SDKs
  url: packages/magnite-packages.yml
- group: design
  href: https://artifacts.apis.io/magnite/conventions/magnite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/magnite-conventions.yml
- group: design
  href: https://artifacts.apis.io/magnite/errors/magnite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/magnite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/magnite/data-model/magnite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magnite-data-model.yml
- group: design
  href: https://artifacts.apis.io/magnite/lifecycle/magnite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/magnite-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/magnite/conformance/magnite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magnite-conformance.yml
- group: auth
  title: SOC 2 Type I, JICDAQ, GDPR/CCPA, IAB TCF 2.0
  type: Compliance
  url: https://www.magnite.com/trust-center/
- group: auth
  href: https://artifacts.apis.io/magnite/security/magnite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/magnite-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/magnite/rate-limits/magnite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/magnite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/magnite/plans/magnite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magnite-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/magnite/mcp/magnite-mcp.yml
  title: 'Candidate tool set DERIVED from the SpringServe OpenAPI. Magnite ships no MCP server (mode: none), so no canonical MCPServer pointer is emitted — the pointer would assert an agent surface that does not exist.'
  type: MCPCandidate
  url: mcp/magnite-mcp.yml
- group: agent
  href: https://artifacts.apis.io/magnite/skills/_index.yml
  title: 5 packaged Agent Skills for the SpringServe UI API
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/magnite/llms/magnite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magnite-llms.txt
- group: agent
  href: https://artifacts.apis.io/magnite/well-known/magnite-well-known.yml
  title: 'Probe record: every /.well-known/ path missed. NOT a WellKnown pointer.'
  type: WellKnownProbe
  url: well-known/magnite-well-known.yml
- group: docs
  title: SpringServe UI API Swagger UI (v0 + v1)
  type: APIReference
  url: https://api.springserve.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://springserve.atlassian.net/wiki/spaces/SSD/pages/1573617663/API+-+Getting+Started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.magnite.com/help/developer-documentation
- group: operate
  title: ''
  type: Support
  url: https://www.magnite.com/contact-us/
- group: commercial
  title: No published pricing; enterprise contract only (plan_count 0)
  type: Pricing
  url: https://www.magnite.com/contact-us/
- group: start
  title: No self-serve sign-up; platform access is contracted
  type: SignUp
  url: https://www.magnite.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://console.springserve.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magnite.com/legal/magnite-website-privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.magnite.com/legal/purchase-requisition-terms-and-conditions/
- group: build
  title: Magnite Inc. (verified organization; 0 public repositories)
  type: GitHubOrganization
  url: https://github.com/magniteinc
- group: build
  title: SpringServe (springserve-python lives here)
  type: GitHubOrganization
  url: https://github.com/SpringServe
- group: build
  title: Legacy Rubicon Project organization; Prebid work
  type: GitHubOrganization
  url: https://github.com/rubicon-project
- group: commercial
  href: https://artifacts.apis.io/magnite/terms/magnite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/magnite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/magnite/privacy/magnite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/magnite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/magnite/compliance/magnite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/magnite-compliance.yml
created: '2026-05-25'
description: 'Magnite, Inc. (NASDAQ: MGNI) is the world''s largest independent sell-side advertising platform, headquartered in New York with major operations in Los Angeles. Formed in 2020 from the merger of Rubicon Project and Telaria, and expanded through the acquisitions of SpotX (2021), SpringServe (2021), and Streamr.ai (2025), Magnite operates an omnichannel SSP spanning Connected TV (CTV), online video, display, audio, and mobile in-app. Its flagship offering is the Magnite Streaming platform — a next-generation CTV/OTT solution that unifies the SpringServe ad server with Magnite''s Streaming SSP — alongside DV+ for display/video web and mobile, ClearLine for agency self-service direct buying of premium video, and Magnite Access for first- and third-party data activation. Magnite connects publishers including Disney Advertising, Paramount, Roku, Samsung, LG Ad Solutions, and Warner Bros. Discovery to virtually all major DSPs, and Jounce Media''s March 2025 Supply Path Benchmarking
  Report verified Magnite reaches 99% of US streaming supply on a dollar-weighted basis. The company exposes developer surfaces through the SpringServe REST API, the Magnite Streaming Public API, the Magnite Seller Platform / CTV Platform Public APIs, an OpenRTB v2.5 bidder integration, and iOS/Android in-app SDKs. The SpringServe UI API publishes a real, anonymously reachable OpenAPI 3.1.2 contract in two concurrent versions (v0, 289 operations; v1, 379 operations) from the Swagger UI at https://api.springserve.com/api-docs, with the callable base at https://console.springserve.com. The Magnite Streaming and Seller Platform reference material on help.magnite.com remains gated behind an authenticated partner login. In Q1 2026 Magnite reported $164.4M revenue with CTV crossing 51% of contribution ex-TAC for the first time.'
finops:
- has_sources: true
  method: derived
  name: Magnite Finops
  primary_unit: ''
  service_category: ''
  slug: magnite-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/magnite.png
layout: provider
modified: '2026-09-16'
name: Magnite
nav: Providers
network: true
overview: 'Magnite publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Account Partner Segments API, Accounts API, Advertiser Domain Lists API, and 75 more. Tagged areas include Advertising, Programmatic Advertising, Sell-Side Platform, Supply Side Platform, and Connected TV.


  The Magnite catalog on APIs.io includes 1 Spectral governance ruleset.


  Magnite''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, pricing, and 59 more developer resources.'
plans:
- name: Magnite Plans Pricing
  plan_count: 0
  slug: magnite-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Magnite Rate Limits
  slug: magnite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Magnite API Rules
  rule_count: 41
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 9
  slug: magnite-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.87
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 55.8
    developer_ergonomics: 55.2
    discoverability: 80.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 67.1
      total: 79
    mcp: derived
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/magnite/magnite-2026-07-25T225900.png
security:
- kind: authentication
  name: Magnite Authentication
  slug: magnite-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Magnite Domain Security
  slug: magnite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Magnite Trust Center
  slug: magnite-trust-center
  summary_line: SOC 2 Type I, JICDAQ, ISO 27001
skill_count: 5
skills:
- name: Audit who changed what in SpringServe
  slug: magnite-audit-springserve-changes
  url: https://artifacts.apis.io/magnite/skills/magnite-audit-springserve-changes.md
- name: Authenticate to SpringServe and select the working account
  slug: magnite-authenticate-and-set-account
  url: https://artifacts.apis.io/magnite/skills/magnite-authenticate-and-set-account.md
- name: Curate SpringServe deal lists and marketplaces
  slug: magnite-curate-deal-lists
  url: https://artifacts.apis.io/magnite/skills/magnite-curate-deal-lists.md
- name: Create and maintain SpringServe demand tags
  slug: magnite-manage-demand-tags
  url: https://artifacts.apis.io/magnite/skills/magnite-manage-demand-tags.md
- name: Run a SpringServe performance report
  slug: magnite-run-a-performance-report
  url: https://artifacts.apis.io/magnite/skills/magnite-run-a-performance-report.md
slug: magnite
tags:
- Advertising
- Programmatic Advertising
- Sell-Side Platform
- Supply Side Platform
- Connected TV
- CTV
- OTT
- Streaming
- Display Advertising
- Video Advertising
- OpenRTB
- Header Bidding
- AdTech
- Publisher Monetization
- Demand-Side Integration
- Ad Server
- Deal Curation
- Reporting API
- Agent Readiness
- OpenAPI
website: https://www.magnite.com
---
