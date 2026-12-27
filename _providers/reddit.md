---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 0
  name: Reddit Agentic Access
  operation_count: 166
  slug: reddit-agentic-access
  summary_line: 166 operations · 60 acting
api_count: 3
apis:
- description: Reddit's OAuth 2.0 authorization system provides authentication for all Reddit API access. Developers register applications at reddit.com/prefs/apps to obtain client credentials. Supported grant types
  name: Reddit OAuth 2.0 Authorization
  slug: oauth
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints related to the authenticated user account, including identity, preferences, karma, trophies, and friend management.
  name: Reddit Account API
  phrasing_intents:
  - id: getMe
    intent: Get my own Reddit identity
    question: Who am I logged in as on Reddit?
  - id: getMyPrefs
    intent: Get my user preferences
    question: What preferences are set on my Reddit account?
  - id: updateMyPrefs
    intent: Update my user preferences
    question: How do I change my own Reddit preferences?
  - id: getMyKarma
    intent: Break down my karma by subreddit
    question: How much karma do I have in each subreddit?
  - id: getMyTrophies
    intent: List my trophies
    question: Which trophies have I earned on Reddit?
  - id: getMyFriends
    intent: List my friends
    question: Who are my friends on Reddit?
  - id: getMyBlocked
    intent: List users I have blocked
    question: Which users have I blocked?
  - id: getScopes
    intent: List available OAuth scopes
    question: What OAuth scopes does the Reddit API support?
  phrasing_ops: 8
  slug: reddit-account-api
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints for managing user and link flair within subreddits, including flair templates, assignments, and configuration.
  name: Reddit Flair API
  phrasing_intents:
  - id: setFlair
    intent: Set a user's flair in a subreddit
    question: How do I give a user a flair in a subreddit?
  - id: getFlairSelector
    intent: List a user's flair options
    question: What flair options are available for a user in a subreddit?
  phrasing_ops: 2
  slug: reddit-flair-api
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints for interacting with submissions (links) and comments, including voting, saving, hiding, reporting, and submitting content.
  name: Reddit Links & Comments API
  phrasing_intents:
  - id: getComments
    intent: Get comments on a submission
    question: How do I read the comments on a Reddit post?
  - id: getMoreChildren
    intent: Load omitted comments from a stub
    question: How do I load the comments that were left out of a comment tree?
  - id: submit
    intent: Submit a new post to a subreddit
    question: How do I post a link to a subreddit?
  - id: comment
    intent: Comment on a submission or reply to a comment
    question: How do I reply to a comment on Reddit?
  - id: vote
    intent: Upvote, downvote or unvote a post or comment
    question: How do I upvote a post or downvote a comment?
  - id: save
    intent: Save a post or comment
    question: How do I save a post to my saved items?
  - id: unsave
    intent: Unsave a post or comment
    question: How do I remove a saved post from my saved items?
  - id: hide
    intent: Hide a post from my view
    question: How do I hide a post so it stops showing up?
  phrasing_ops: 12
  slug: reddit-links-comments-api
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints for retrieving sorted listings of content from subreddits, including hot, new, rising, top, and controversial posts.
  name: Reddit Listings API
  phrasing_intents:
  - id: getHotListings
    intent: List hot posts in a subreddit
    question: What's trending right now in a subreddit?
  - id: getNewListings
    intent: List new posts in a subreddit
    question: What's the newest post in a subreddit?
  - id: getRisingListings
    intent: List rising posts in a subreddit
    question: Which posts are gaining upvotes fastest in a subreddit?
  - id: getTopListings
    intent: List top posts in a subreddit
    question: What are the top-scoring posts in a subreddit?
  - id: getControversialListings
    intent: List controversial posts in a subreddit
    question: Which posts have nearly equal upvotes and downvotes?
  phrasing_ops: 5
  slug: reddit-listings-api
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints for managing private messages, including inbox, sent, unread messages, composing, and message actions.
  name: Reddit Messages API
  phrasing_intents:
  - id: getInbox
    intent: List all inbox messages
    question: What private messages and comment replies do I have in my inbox?
  - id: getUnreadMessages
    intent: List unread messages
    question: Which of my private messages haven't been read yet?
  - id: getSentMessages
    intent: List sent private messages
    question: What private messages have I sent?
  - id: composeMessage
    intent: Send a private message
    question: How do I send a private message to another Reddit user?
  - id: readMessage
    intent: Mark specific messages as read
    question: How do I mark one private message as read?
  - id: readAllMessages
    intent: Mark all messages as read
    question: How do I mark every one of my messages as read at once?
  phrasing_ops: 6
  slug: reddit-messages-api
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints for subreddit moderation tasks, including approving and removing content, managing bans, moderation logs, and modqueue.
  name: Reddit Moderation API
  phrasing_intents:
  - id: getSubredditModerators
    intent: List a subreddit's moderators
    question: Who are the moderators of a subreddit?
  - id: getModqueue
    intent: List items in a subreddit's moderation queue
    question: What submissions and comments are sitting in my subreddit's moderation queue?
  - id: getReports
    intent: List reported items in a subreddit
    question: Which posts and comments have been reported in my subreddit?
  - id: getSpam
    intent: List items marked as spam in a subreddit
    question: Which items has the spam filter caught in my subreddit?
  - id: getModLog
    intent: List moderation actions taken in a subreddit
    question: What moderation actions have been taken in my subreddit?
  - id: approve
    intent: Approve a removed submission or comment
    question: How do I un-remove a post or comment that was taken down?
  - id: remove
    intent: Remove a post or comment from a subreddit
    question: How do I take down a post or comment that breaks the rules?
  - id: getBannedUsers
    intent: List users banned from a subreddit
    question: Who has been banned from my subreddit?
  phrasing_ops: 8
  slug: reddit-moderation-api
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints for searching Reddit content including submissions, subreddits, and users across the platform.
  name: Reddit Search API
  phrasing_intents:
  - id: searchSubreddits
    intent: Search subreddits by name or description
    question: How do I find subreddits about a given topic?
  - id: search
    intent: Search posts in a subreddit
    question: How do I search for posts in a subreddit?
  phrasing_ops: 2
  slug: reddit-search-api
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints for managing and retrieving information about subreddits, including subscription, creation, rules, and settings.
  name: Reddit Subreddits API
  phrasing_intents:
  - id: getSubredditAbout
    intent: Get a subreddit's description and rules
    question: How many subscribers does a subreddit have and what does its description say?
  - id: getSubredditRules
    intent: List a subreddit's rules
    question: What rules does a subreddit have?
  - id: getMySubreddits
    intent: List subreddits I subscribe to
    question: Which subreddits am I subscribed to?
  - id: subscribe
    intent: Subscribe or unsubscribe from a subreddit
    question: How do I subscribe to a subreddit?
  phrasing_ops: 4
  slug: reddit-subreddits-api
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints for retrieving information about Reddit users, including profiles, post history, comment history, and trophies.
  name: Reddit Users API
  phrasing_intents:
  - id: getUserAbout
    intent: Get a user's profile and karma
    question: How much karma does a Reddit user have?
  - id: getUserSubmitted
    intent: List a user's posts
    question: What posts has a particular user submitted?
  - id: getUserComments
    intent: List a user's comments
    question: What comments has a user posted?
  - id: getUserTrophies
    intent: List a user's trophies
    question: Which trophies has a user earned?
  phrasing_ops: 4
  slug: reddit-users-api
- baseURL: https://oauth.reddit.com
  baseurl_source: declared
  description: Endpoints for managing subreddit wikis, including reading and editing wiki pages, revision history, and permissions.
  name: Reddit Wiki API
  phrasing_intents:
  - id: getWikiPage
    intent: Read a subreddit wiki page
    question: How do I read the content of a wiki page on a subreddit?
  - id: getWikiPages
    intent: List a subreddit's wiki pages
    question: Which wiki pages exist on a subreddit?
  - id: editWikiPage
    intent: Edit a subreddit wiki page
    question: How do I change the content of a wiki page?
  - id: getWikiPageRevisions
    intent: View a wiki page's edit history
    question: Who edited a wiki page and when?
  phrasing_ops: 4
  slug: reddit-wiki-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: The Reddit Advertising API (v3) lets advertisers and partners programmatically manage ad accounts, businesses, campaigns, ad groups, ads, creative assets, custom and saved audiences, pixels, product c
  name: Reddit Ads API
  phrasing_intents:
  - id: list_user_ads
    intent: List ads in an ad account
    question: Which ads are running in my ad account?
  - id: create_ad
    intent: Create an ad
    question: How do I create a new ad in an ad account?
  - id: get_ad
    intent: Get an ad
    question: What are the details of a specific ad?
  - id: update_ad
    intent: Update an ad
    question: How do I pause or edit an existing ad?
  - id: get_third_party_trackers
    intent: List third-party tracking domains
    question: Which domains are recognized for click and impression tracking?
  phrasing_ops: 5
  slug: reddit-ads-api
- description: 'Protocol Buffer service definitions for the Reddit API as exposed to Devvit apps (Reddit''s Developer Platform): Flair, GraphQL, LinksAndComments, Listings, Moderation, ModNote, NewModmail, PrivateMess'
  name: Reddit Devvit Reddit API Plugin (gRPC)
  slug: devvit-reddit-api-plugin
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about ad account history.
  name: Reddit Ad Account History API
  phrasing_intents:
  - id: get_ad_account_history
    intent: Get the change history of an ad account
    question: What changes have been made to my ad account over time?
  phrasing_ops: 1
  slug: reddit-ad-account-history-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about ad accounts.
  name: Reddit Ad Accounts API
  phrasing_intents:
  - id: get_ad_account
    intent: Get an ad account
    question: How do I look up one ad account by ID?
  - id: update_ad_account
    intent: Update an ad account
    question: Can I change the settings of an ad account?
  - id: list_ad_accounts_in_business
    intent: List ad accounts in a business
    question: Which ad accounts belong to a business?
  - id: query_ad_accounts
    intent: Find ad accounts in a business
    question: Can I search a business's ad accounts with a query?
  phrasing_ops: 4
  slug: reddit-ad-accounts-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about ad groups.
  name: Reddit Ad Groups API
  phrasing_intents:
  - id: list_user_ad_groups
    intent: List ad groups in an ad account
    question: Which ad groups are running in my ad account?
  - id: create_ad_group
    intent: Create an ad group
    question: How do I create a new ad group for my campaign?
  - id: get_ad_group
    intent: Get an ad group
    question: What are the settings of a specific ad group?
  - id: update_ad_group
    intent: Update an ad group
    question: How do I pause or edit an existing ad group?
  phrasing_ops: 4
  slug: reddit-ad-groups-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about apps.
  name: Reddit App API
  phrasing_intents:
  - id: list_apps_by_ad_account
    intent: List apps used in install campaigns
    question: Which mobile apps have I previously targeted in app install campaigns?
  - id: get_app_last_fired_at
    intent: Get when an app install event last fired
    question: When did the last app install event fire for a given app?
  phrasing_ops: 2
  slug: reddit-app-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Suggest bids.
  name: Reddit Bid Suggestions API
  phrasing_intents:
  - id: suggest_bid
    intent: Get a competitive bid suggestion
    question: What bid should I suggest for a campaign given my targeting and budget?
  phrasing_ops: 1
  slug: reddit-bid-suggestions-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about businesses.
  name: Reddit Businesses API
  phrasing_intents:
  - id: get_business
    intent: Get a business by ID
    question: How do I look up a business manager account by its ID?
  - id: update_business
    intent: Update a business
    question: Can I change the details of a business manager account?
  - id: list_industries
    intent: List supported industries
    question: Which industries can I target in ads?
  - id: list_my_businesses
    intent: List businesses I manage
    question: Which ad accounts and businesses am I a member of?
  phrasing_ops: 4
  slug: reddit-businesses-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about campaigns.
  name: Reddit Campaigns API
  phrasing_intents:
  - id: list_user_campaigns
    intent: List campaigns in an ad account
    question: What campaigns are running in my ad account?
  - id: create_campaign
    intent: Create a campaign
    question: How do I create a new campaign?
  - id: get_campaign
    intent: Get a campaign
    question: How do I look up one campaign by ID?
  - id: update_campaign
    intent: Update a campaign
    question: Can I change a campaign's settings?
  phrasing_ops: 4
  slug: reddit-campaigns-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about creative assets stored in the asset library.
  name: Reddit Creative Assets API
  phrasing_intents:
  - id: get_creative_asset_upload
    intent: Check a creative asset upload
    question: Has my creative asset finished processing?
  - id: get_creative_asset
    intent: Get a creative asset's metadata
    question: What metadata is stored for one of my creative assets?
  - id: update_creative_asset
    intent: Rename a creative asset
    question: Can I rename an existing creative asset?
  - id: delete_creative_asset
    intent: Delete a creative asset
    question: How do I remove an ad creative from the asset library?
  - id: list_creative_assets
    intent: List creative assets in a profile
    question: Which creative assets are in my profile?
  - id: list_creative_asset_uploads
    intent: Poll creative asset uploads
    question: How do I check whether several creative asset uploads have finished?
  - id: create_creative_asset_uploads
    intent: Upload creative assets to the library
    question: How do I upload creative assets so they can be stored in the asset library?
  phrasing_ops: 7
  slug: reddit-creative-assets-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about creative generator.
  name: Reddit Creative Generator API
  phrasing_intents:
  - id: create_generated_posters_job
    intent: Generate posters from a video URL
    question: How do I generate social posters from a video I host elsewhere?
  - id: get_generated_posters_job
    intent: Check a generated posters job
    question: Did my generated posters job finish?
  phrasing_ops: 2
  slug: reddit-creative-generator-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about custom audiences. > **Note:** We're updating custom audience estimates during the week of October 14, 2026. Advertisers may see lower estimates after these updates roll out. [Learn m
  name: Reddit Custom Audiences API
  phrasing_intents:
  - id: list_user_custom_audiences
    intent: List custom audiences on an ad account
    question: Which custom audiences exist for my ad account?
  - id: create_custom_audience
    intent: Create a custom audience
    question: How do I build a custom audience from a list of users?
  - id: get_custom_audience
    intent: Get a custom audience
    question: What's the status of a custom audience?
  - id: delete_custom_audience
    intent: Delete a custom audience
    question: How do I remove a custom audience?
  - id: update_custom_audience_users
    intent: Add or remove users in a custom audience
    question: How do I add users to an existing custom audience?
  phrasing_ops: 5
  slug: reddit-custom-audiences-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about data deletion jobs.
  name: Reddit Data Deletion API
  phrasing_intents:
  - id: create_data_deletion_job
    intent: Delete a user's ad data
    question: How do I erase a user's data from my ad account?
  - id: get_data_deletion_job_status
    intent: Check a data deletion job
    question: Has my data deletion job finished?
  - id: create_pixel_data_deletion_job
    intent: Delete data tied to a Pixel
    question: How do I delete data collected by a Pixel?
  phrasing_ops: 3
  slug: reddit-data-deletion-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about forecasting.
  name: Reddit Forecasting API
  phrasing_intents:
  - id: campaign_planning_forecast
    intent: Forecast a campaign plan's audience and delivery
    question: How many people will see my campaign plan before I launch it?
  - id: audience_and_delivery_estimates
    intent: Estimate audience and delivery for ad groups
    question: How many people will my ad group reach and how often will it deliver?
  - id: get_channel_planning_reach
    intent: Get a reach curve for a targeting set
    question: How many people would see my ad at different impression levels?
  phrasing_ops: 3
  slug: reddit-forecasting-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about funding instruments.
  name: Reddit Funding Instruments API
  phrasing_intents:
  - id: list_account_funding_instruments
    intent: List an ad account's funding instruments
    question: Which credit cards and bank accounts can I pay ads from?
  - id: query_business_funding_instruments
    intent: Find funding instruments in a business
    question: How do I find a funding instrument by name across a whole business?
  - id: get_child_funding_instruments
    intent: List allocations of a funding instrument
    question: Which sub-accounts or campaigns use a given funding instrument?
  phrasing_ops: 3
  slug: reddit-funding-instruments-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about lead generation forms.
  name: Reddit Lead Generation Forms API
  phrasing_intents:
  - id: list_lead_gen_forms
    intent: List lead gen forms in an ad account
    question: Which lead generation forms exist in my ad account?
  - id: create_lead_gen_form
    intent: Create a lead gen form
    question: How do I collect leads with a lead gen form?
  - id: get_lead_gen_form
    intent: Get a lead gen form
    question: What questions and settings does a lead gen form have?
  phrasing_ops: 3
  slug: reddit-lead-generation-forms-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about members.
  name: Reddit Members API
  phrasing_intents:
  - id: get_me
    intent: Get the authenticated actor
    question: Which actor am I authenticated as on the Ads API?
  phrasing_ops: 1
  slug: reddit-members-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about Pixels.
  name: Reddit Pixels API
  phrasing_intents:
  - id: list_pixels_by_ad_account
    intent: List conversion pixels on an ad account
    question: Which conversion pixels are attached to my ad account?
  - id: list_pixels_by_business
    intent: List conversion pixels on a business
    question: Which pixels belong to my business?
  - id: post_conversion_events
    intent: Send a conversion event from a pixel
    question: How do I send a conversion event from my pixel?
  - id: get_last_fired_at
    intent: Get when a pixel last fired
    question: When did my pixel last fire a conversion event?
  phrasing_ops: 4
  slug: reddit-pixels-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about posts. > **Note:** This is a legacy API. Use [Structured Posts API](/docs/v3/api/structured-posts) instead.
  name: Reddit Posts API
  phrasing_intents:
  - id: get_post
    intent: Get a deprecated post
    question: How do I fetch a single ad post with the deprecated endpoint?
  - id: update_post
    intent: Update a deprecated post
    question: Can I edit an ad post with the deprecated endpoint?
  - id: get_post_creative_assets
    intent: List creative assets on a post
    question: Which creative assets are attached to a deprecated post?
  - id: list_posts
    intent: List deprecated posts
    question: How do I list all ad posts for a profile with the deprecated endpoint?
  - id: create_post
    intent: Create a deprecated post
    question: Can I still create an ad post with the deprecated endpoint?
  phrasing_ops: 5
  slug: reddit-posts-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about product catalogs.
  name: Reddit Product Catalogs API
  phrasing_intents:
  - id: list_catalogs
    intent: List product catalogs for a business
    question: Which product catalogs does my business have set up?
  - id: create_catalog
    intent: Create a product catalog
    question: How do I create a new product catalog for my business?
  - id: list_catalog_import_issues
    intent: List issues with a catalog import
    question: Why did my catalog import fail, and how do I see the issues?
  - id: get_catalog_import_report
    intent: Get a catalog import's report
    question: Where do I download the processing report for a catalog import?
  - id: get_catalog
    intent: Get a product catalog
    question: What are the details of a specific product catalog?
  - id: update_catalog
    intent: Rename a product catalog or change its Pixel ID
    question: Can I rename a product catalog?
  - id: delete_catalog
    intent: Delete a product catalog
    question: How do I delete a product catalog I no longer use?
  - id: list_catalog_imports
    intent: List imports into a product catalog
    question: Which imports have been run against a product catalog?
  phrasing_ops: 22
  slug: reddit-product-catalogs-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about profiles.
  name: Reddit Profiles API
  phrasing_intents:
  - id: list_profiles_by_ad_account
    intent: List profiles on an ad account
    question: Which ad profiles belong to a given ad account?
  - id: list_profiles
    intent: List profiles on a business
    question: What ad profiles are associated with a business?
  - id: get_profile
    intent: Get an ad profile
    question: How do I look up one ad profile by ID?
  phrasing_ops: 3
  slug: reddit-profiles-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about reports.
  name: Reddit Reports API
  phrasing_intents:
  - id: get_report
    intent: Generate an ad performance report
    question: How do I get a performance report for my ads account?
  phrasing_ops: 1
  slug: reddit-reports-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about saved audiences.
  name: Reddit Saved Audiences API
  phrasing_intents:
  - id: list_saved_audiences
    intent: List saved audiences
    question: Which saved audiences have I built in my ad account?
  - id: create_saved_audience
    intent: Create a saved audience
    question: How do I save a custom audience for targeting?
  - id: get_saved_audience
    intent: Get a saved audience
    question: What are the details of a saved audience?
  - id: update_saved_audience
    intent: Update a saved audience
    question: Can I change the targeting of a saved audience I already made?
  phrasing_ops: 4
  slug: reddit-saved-audiences-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about SKAdNetwork.
  name: Reddit SK Ad Network API
  phrasing_intents:
  - id: get_skan_availability
    intent: Check SKAdNetwork ID availability for an app
    question: How many SKAdNetwork IDs are left for my iOS app?
  phrasing_ops: 1
  slug: reddit-skadnetwork-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about structured posts.
  name: Reddit Structured Posts API
  phrasing_intents:
  - id: list_structured_posts
    intent: List a profile's structured posts
    question: What structured posts have I created for a profile?
  - id: create_structured_post_creation_job
    intent: Create structured posts in bulk
    question: How do I upload many structured posts at once?
  - id: get_structured_post_creation_job
    intent: Check a structured post creation job
    question: Has my batch structured post job finished?
  - id: get_structured_post
    intent: Get a structured post
    question: How do I read one structured post?
  - id: update_structured_post
    intent: Turn comments on or off on a structured post
    question: Can I stop comments on an existing structured post?
  phrasing_ops: 5
  slug: reddit-structured-posts-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  conformant_ops: 0
  description: Information about targeting.
  name: Reddit Targeting API
  phrasing_intents:
  - id: list_carriers
    intent: List targetable carriers
    question: Which mobile carriers can I target in a campaign?
  - id: list_communities
    intent: List targetable communities
    question: Which subreddits can I target in a campaign?
  - id: search_communities
    intent: Search targetable communities
    question: How do I find subreddits by name or topic?
  - id: list_communities_suggestions
    intent: Suggest communities from keywords or a website
    question: Can I get suggested communities based on a website?
  - id: list_devices
    intent: List targetable devices
    question: Which devices can I target in an ad campaign?
  - id: list_geolocations
    intent: List targetable geolocations
    question: Which countries and cities can I target geographically?
  - id: geolocations_validations
    intent: Validate targetable geolocations
    question: Is a given list of geolocations actually targetable?
  - id: list_interests
    intent: List targetable interests
    question: Which interests can I target in a campaign?
  phrasing_ops: 12
  slug: reddit-targeting-api
- baseURL: https://www.reddit.com
  baseurl_source: declared
  description: Endpoints implementing the oEmbed protocol for embedding Reddit content in external websites and applications.
  name: Reddit o Embed API
  phrasing_intents:
  - id: getOembed
    intent: Get embed data for a Reddit URL
    question: How do I get the embed code for a Reddit post or comment?
  phrasing_ops: 1
  slug: reddit-o-embed-api
- baseURL: https://ads-api.reddit.com/api/v3
  baseurl_source: declared
  description: Information about time zones.
  name: Reddit Timezones API
  phrasing_intents:
  - id: list_time_zones
    intent: List supported time zones
    question: Which time zones can I target ads in?
  phrasing_ops: 1
  slug: reddit-timezones-api
artifact_total: 155
asyncapis:
- description: ''
  name: Reddit Webhooks
  slug: reddit-webhooks
collections:
- collection_type: open
  name: Reddit Ads Account API
  slug: open-reddit-account-api
- collection_type: open
  name: Reddit Ads Account Accounts API
  slug: open-reddit-accounts-api
- collection_type: open
  name: Reddit Ads Account Ad Groups API
  slug: open-reddit-ad-groups-api
- collection_type: open
  name: Reddit Account Ads API
  slug: open-reddit-ads-api
- collection_type: open
  name: Reddit Ads Account Campaigns API
  slug: open-reddit-campaigns-api
- collection_type: open
  name: Reddit Ads Account Conversions API
  slug: open-reddit-conversions-api
- collection_type: open
  name: Reddit Ads Account Custom Audiences API
  slug: open-reddit-custom-audiences-api
- collection_type: open
  name: Reddit Data API
  slug: open-reddit-data-api
- collection_type: open
  name: Reddit Embeds
  slug: open-reddit-embeds
- collection_type: open
  name: Reddit Ads Account Flair API
  slug: open-reddit-flair-api
- collection_type: open
  name: Reddit Ads Account Funding API
  slug: open-reddit-funding-api
- collection_type: open
  name: Reddit Ads Account Links & Comments API
  slug: open-reddit-links-comments-api
- collection_type: open
  name: Reddit Ads Account Listings API
  slug: open-reddit-listings-api
- collection_type: open
  name: Reddit Ads Account Messages API
  slug: open-reddit-messages-api
- collection_type: open
  name: Reddit Ads Account Moderation API
  slug: open-reddit-moderation-api
- collection_type: open
  name: Reddit Ads Account oEmbed API
  slug: open-reddit-oembed-api
- collection_type: open
  name: Reddit Ads Account Reporting API
  slug: open-reddit-reporting-api
- collection_type: open
  name: Reddit Ads Account Search API
  slug: open-reddit-search-api
- collection_type: open
  name: Reddit Ads Account Subreddits API
  slug: open-reddit-subreddits-api
- collection_type: open
  name: Reddit Ads Account Targeting API
  slug: open-reddit-targeting-api
- collection_type: open
  name: Reddit Ads Account Users API
  slug: open-reddit-users-api
- collection_type: open
  name: Reddit Ads Account Wiki API
  slug: open-reddit-wiki-api
common:
- group: operate
  href: https://artifacts.apis.io/reddit/rate-limits/reddit-ads-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reddit-ads-api-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/reddit/rules/reddit-rules.yml
  title: ''
  type: Spectral
  url: rules/reddit-rules.yml
- group: design
  href: https://artifacts.apis.io/reddit/rules/reddit-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/reddit-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/reddit/json-ld/reddit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reddit-context.jsonld
- group: agent
  href: https://artifacts.apis.io/reddit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reddit/asyncapi/reddit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reddit-webhooks.yml
- group: design
  href: https://artifacts.apis.io/reddit/data-model/reddit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reddit-data-model.yml
- group: build
  href: https://artifacts.apis.io/reddit/cli/reddit-cli.yml
  title: ''
  type: CLI
  url: cli/reddit-cli.yml
- group: operate
  href: https://artifacts.apis.io/reddit/changelog/reddit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reddit-changelog.yml
- group: design
  href: https://artifacts.apis.io/reddit/conventions/reddit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reddit-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/reddit?type=team
- group: operate
  href: https://artifacts.apis.io/reddit/lifecycle/reddit-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/reddit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reddit/lifecycle/reddit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reddit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reddit/errors/reddit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reddit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reddit/conformance/reddit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reddit-conformance.yml
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-wiki_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-wiki_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-widgets_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-widgets_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-users_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-users_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-subreddits_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-subreddits_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-privatemessages_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-privatemessages_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-newmodmail_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-newmodmail_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-modnote_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-modnote_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-moderation_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-moderation_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-listings_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-listings_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-linksandcomments_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-linksandcomments_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-graphql_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-graphql_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-flair_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-flair_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/grpc/reddit-devvit-common_msg.proto
  title: ''
  type: Protobuf
  url: grpc/reddit-devvit-common_msg.proto
- group: other
  href: https://artifacts.apis.io/reddit/overlays/reddit-account-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reddit-account-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/reddit/mcp/reddit-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/reddit-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/reddit/mcp/reddit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reddit-mcp.yml
- group: auth
  href: https://artifacts.apis.io/reddit/well-known/reddit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reddit-security.txt
- group: auth
  href: https://artifacts.apis.io/reddit/well-known/reddit-oauth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reddit-oauth-security.txt
- group: auth
  href: https://artifacts.apis.io/reddit/well-known/reddit-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reddit-api-security.txt
- group: agent
  href: https://artifacts.apis.io/reddit/well-known/reddit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reddit-well-known.yml
- group: other
  href: https://artifacts.apis.io/reddit/hosts/reddit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reddit-hosts.yml
- group: build
  href: https://artifacts.apis.io/reddit/integrations/reddit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/reddit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reddit/vendors/reddit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reddit-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/reddit/plans/reddit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reddit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reddit/rate-limits/reddit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reddit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reddit/finops/reddit-finops.yml
  title: ''
  type: FinOps
  url: finops/reddit-finops.yml
- group: other
  href: https://artifacts.apis.io/reddit/vendor-facets/reddit-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/reddit-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/reddit/capabilities/reddit-capability-edges.yml
  title: Reddit Business Capability Map
  type: CapabilityMap
  url: capabilities/reddit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reddit/agentic-access/reddit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reddit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reddit/security/reddit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reddit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reddit/security/reddit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reddit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reddit/authentication/reddit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reddit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reddit/scopes/reddit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/reddit-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reddit-com
- group: company
  title: ''
  type: Website
  url: https://www.reddit.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.reddit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.reddit.com/dev/api
- group: docs
  title: Devvit Developer Platform Docs
  type: Documentation
  url: https://developers.reddit.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.reddit.com/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.reddit.com/docs/changelog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developers.reddit.com/docs/llms.txt
- group: docs
  title: Reddit Ads API Documentation
  type: Documentation
  url: https://ads-api.reddit.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reddit
- group: build
  title: The Reddit Archives
  type: GitHubOrganization
  url: https://github.com/reddit-archive
- group: commercial
  title: Developer Terms
  type: TermsOfService
  url: https://www.redditinc.com/policies/developer-terms
- group: company
  title: ''
  type: Blog
  url: https://www.redditinc.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reddit.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redditinc.com/policies/user-agreement
- group: operate
  title: ''
  type: StatusPage
  url: https://www.redditstatus.com/
- group: operate
  title: ''
  type: Support
  url: https://support.reddithelp.com/hc/en-us
- group: start
  title: ''
  type: Signup
  url: https://www.reddit.com/register
- group: docs
  href: https://artifacts.apis.io/reddit/openapi/_original/reddit-data-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/reddit-data-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/reddit/openapi/_original/reddit-embeds-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/reddit-embeds-openapi.yml
- group: docs
  href: https://artifacts.apis.io/reddit/json-schema/reddit-post-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/reddit-post-schema.json
- group: docs
  href: https://artifacts.apis.io/reddit/json-schema/reddit-comment-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/reddit-comment-schema.json
- group: docs
  href: https://artifacts.apis.io/reddit/json-schema/reddit-subreddit-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/reddit-subreddit-schema.json
- group: design
  href: https://artifacts.apis.io/reddit/json-ld/reddit-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/reddit-context.jsonld
- group: design
  href: https://artifacts.apis.io/reddit/json-structure/reddit-post-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/reddit-post-structure.json
- group: design
  href: https://artifacts.apis.io/reddit/rules/reddit-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/reddit-rules.yml
- group: design
  href: https://artifacts.apis.io/reddit/vocabulary/reddit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reddit-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/reddit/terms/reddit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reddit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reddit/privacy/reddit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reddit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reddit/eligibility/reddit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reddit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reddit/ai-preferences/reddit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reddit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reddit/data-license/reddit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reddit-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/reddit/devvit-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/reddit/suitereact-mcp
created: '2026-01-01'
description: Reddit is a social news aggregation, discussion, and community platform where users submit, vote, and comment on content organized into topic-based communities called subreddits. Reddit provides developer APIs for accessing platform data, managing communities, running advertising campaigns, and embedding content. The Reddit Data API provides access to posts, comments, subreddits, user profiles, and moderation tools via OAuth 2.0. The Reddit Ads API enables programmatic management of advertising campaigns, audiences, and conversion tracking. All API access requires OAuth 2.0 authentication via the oauth.reddit.com server at 60 requests per minute.
examples:
- key_count: 2
  name: Reddit Ads Api Create Campaign Example
  slug: reddit-ads-api-create-campaign-example
- key_count: 2
  name: Reddit Data Api Get Subreddit Hot Example
  slug: reddit-data-api-get-subreddit-hot-example
finops:
- has_sources: true
  method: derived
  name: Reddit Finops
  primary_unit: ''
  service_category: ''
  slug: reddit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reddit.png
json_schemas:
- name: Account
  property_count: 11
  slug: reddit-account
- name: bid_strategy
  property_count: 0
  slug: reddit-bid-strategy
- name: Reddit Comment
  property_count: 29
  slug: reddit-comment
- name: components_enums_currency
  property_count: 0
  slug: reddit-components-enums-currency
- name: components_enums_custom_audience_supported_schemas
  property_count: 0
  slug: reddit-components-enums-custom-audience-supported-schemas
- name: components_enums_custom_audience_update_action
  property_count: 0
  slug: reddit-components-enums-custom-audience-update-action
- name: components_enums_optimization_goal_without_custom_event
  property_count: 0
  slug: reddit-components-enums-optimization-goal-without-custom-event
- name: components_enums_report_field
  property_count: 0
  slug: reddit-components-enums-report-field
- name: components_enums_time_zones
  property_count: 0
  slug: reddit-components-enums-time-zones
- name: components_enums_view_through_conversion_type
  property_count: 0
  slug: reddit-components-enums-view-through-conversion-type
- name: components_schema_actor
  property_count: 2
  slug: reddit-components-schema-actor
- name: components_schema_ad_account_history_filter
  property_count: 7
  slug: reddit-components-schema-ad-account-history-filter
- name: AdAccountHistory
  property_count: 2
  slug: reddit-components-schema-ad-account-history
- name: Ad Account
  property_count: 21
  slug: reddit-components-schema-ad-account
- name: Ad Account Update Request
  property_count: 22
  slug: reddit-components-schema-ad-account-update-request
- name: Ad Account With Spend Caps
  property_count: 22
  slug: reddit-components-schema-ad-account-with-spend-caps
- name: Ad Group Create
  property_count: 0
  slug: reddit-components-schema-ad-group-create
- name: Ad Group Patch
  property_count: 23
  slug: reddit-components-schema-ad-group-patch
- name: Ad Group
  property_count: 0
  slug: reddit-components-schema-ad-group
- name: AppLastFiredAt
  property_count: 24
  slug: reddit-components-schema-app-last-fired-at-report
- name: App
  property_count: 1
  slug: reddit-components-schema-app
- name: AssetResponse
  property_count: 1
  slug: reddit-components-schema-asset-library-asset-response
- name: AssetResult
  property_count: 0
  slug: reddit-components-schema-asset-library-asset-result
- name: NewCreativeAsset
  property_count: 0
  slug: reddit-components-schema-asset-library-new-creative-asset
- name: components_schema_asset
  property_count: 2
  slug: reddit-components-schema-asset
- name: components_schema_audience_range
  property_count: 2
  slug: reddit-components-schema-audience-range
- name: Bid Suggestion
  property_count: 4
  slug: reddit-components-schema-bid-suggestion
- name: Business
  property_count: 11
  slug: reddit-components-schema-business
- name: Campaign Create
  property_count: 0
  slug: reddit-components-schema-campaign-create
- name: Campaign Patch
  property_count: 14
  slug: reddit-components-schema-campaign-patch
- name: Campaign
  property_count: 30
  slug: reddit-components-schema-campaign
- name: Catalog Import Issue
  property_count: 9
  slug: reddit-components-schema-catalog-import-issue
- name: Catalog Import
  property_count: 8
  slug: reddit-components-schema-catalog-import
- name: CreativeAssetUploadCreateResponse
  property_count: 2
  slug: reddit-components-schema-creative-asset-upload-create-response
- name: CreativeAssetUpload
  property_count: 0
  slug: reddit-components-schema-creative-asset-upload
- name: Custom Audience Base
  property_count: 16
  slug: reddit-components-schema-custom-audience-base
- name: Custom Audience Create
  property_count: 0
  slug: reddit-components-schema-custom-audience-create
- name: Custom Audience
  property_count: 0
  slug: reddit-components-schema-custom-audience
- name: Data Deletion Job Status
  property_count: 2
  slug: reddit-components-schema-data-deletion-job-status
- name: With Ad Group Goal Values
  property_count: 3
  slug: reddit-components-schema-forecasting-estimates-ad-group-goal-value
- name: With Campaign Goal Values
  property_count: 4
  slug: reddit-components-schema-forecasting-estimates-campaign-goal-value
- name: Funding Instrument
  property_count: 11
  slug: reddit-components-schema-funding-instrument
- name: Generated Posters Job
  property_count: 0
  slug: reddit-components-schema-generated-posters-job
- name: GetMeResponseBody
  property_count: 8
  slug: reddit-components-schema-get-me-response-body
- name: components_schema_industry
  property_count: 2
  slug: reddit-components-schema-industry
- name: LastFiredAt
  property_count: 11
  slug: reddit-components-schema-last-fired-at-report
- name: Lead Gen Form
  property_count: 8
  slug: reddit-components-schema-lead-gen-form
- name: ListStructuredPostCreativeAssetsResponse
  property_count: 2
  slug: reddit-components-schema-list-structured-post-creative-assets-response
- name: components_schema_pagination
  property_count: 2
  slug: reddit-components-schema-pagination
- name: components_schema_pagination_with_details
  property_count: 4
  slug: reddit-components-schema-pagination-with-details
- name: ConversionEvent
  property_count: 8
  slug: reddit-components-schema-pixel-conversion-event
- name: Pixel
  property_count: 9
  slug: reddit-components-schema-pixel
- name: Plan Configurations
  property_count: 14
  slug: reddit-components-schema-planning-configs
- name: components_schema_planning_metrics_projections
  property_count: 10
  slug: reddit-components-schema-planning-metrics-projections
- name: Post
  property_count: 11
  slug: reddit-components-schema-post
- name: UpdatePostMetadata
  property_count: 1
  slug: reddit-components-schema-post-update
- name: Poster Job Source URL Input
  property_count: 1
  slug: reddit-components-schema-poster-job-source-url-input
- name: Product Catalog
  property_count: 10
  slug: reddit-components-schema-product-catalog
- name: Product Feed
  property_count: 10
  slug: reddit-components-schema-product-feed
- name: Product
  property_count: 48
  slug: reddit-components-schema-product
- name: Product Set
  property_count: 7
  slug: reddit-components-schema-product-set
- name: Submit Data Deletion Job Request Data
  property_count: 1
  slug: reddit-components-schema-submit-data-deletion-job-request-data
- name: components_schema_targeting
  property_count: 19
  slug: reddit-components-schema-targeting
- name: KarmaBreakdown
  property_count: 3
  slug: reddit-karma-breakdown
- name: Listing
  property_count: 2
  slug: reddit-listing
- name: OEmbedResponse
  property_count: 14
  slug: reddit-oembed-response
- name: Reddit Post (Submission)
  property_count: 37
  slug: reddit-post
- name: SubredditRule
  property_count: 6
  slug: reddit-subreddit-rule
- name: Reddit Subreddit
  property_count: 30
  slug: reddit-subreddit
- name: UpdateBusinessRequest
  property_count: 1
  slug: reddit-update-business-request
- name: WikiPage
  property_count: 2
  slug: reddit-wiki-page
json_structures:
- name: Reddit Post Structure
  property_count: 0
  slug: reddit-post-structure
jsonld:
- class_count: 0
  name: Reddit Context
  property_count: 7
  slug: reddit-context
layout: provider
mcp_servers:
- description: Reddit's Devvit developer platform ships an official MCP server, published on npm as @devvit/mcp ("MCP for Devvit things", latest 0.0.27, 2026-06-12), to assist with agent-driven development of Devvit
  name: Reddit Devvit MCP server
  slug: devvit
modified: '2026-11-05'
name: Reddit
nav: Providers
network: true
overview: 'Reddit publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Account API, Flair API, Links & Comments API, and 36 more. Tagged areas include Reddit, Advertising, Community, Content, and Social Media.


  The Reddit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Reddit''s developer surface includes CLI, changelog, authentication, API reference, documentation, getting-started guide, engineering blog, and 76 more developer resources.'
plans:
- name: Reddit Plans Pricing
  plan_count: 2
  slug: reddit-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 21
  name: Reddit Ads Api Rate Limits
  slug: reddit-ads-api-rate-limits
- limit_count: 4
  name: Reddit Rate Limits
  slug: reddit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Reddit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: reddit-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Reddit API Rules
  rule_count: 12
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 8
  slug: reddit-rules
scopes:
- name: Reddit Scopes
  scope_count: 23
  slug: reddit-scopes
  summary_line: 23 scopes · authorizationCode
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.53
  coverage:
    artifact_dirs: 50
    catalog_earned: 74.8
    catalog_earned_first_party: 20.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 66.9
    discoverability: 78.3
    operational_transparency: 85.7
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reddit/reddit-2026-08-17T081506.png
security:
- kind: authentication
  name: Reddit Authentication
  slug: reddit-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Reddit Domain Security
  slug: reddit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reddit Vulnerability Disclosure
  slug: reddit-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 6
skills:
- name: reddit-ads-campaign-reporting
  slug: reddit-ads-campaign-reporting
  url: https://artifacts.apis.io/reddit/skills/reddit-ads-campaign-reporting.md
- name: reddit-ads-launch-a-campaign
  slug: reddit-ads-launch-a-campaign
  url: https://artifacts.apis.io/reddit/skills/reddit-ads-launch-a-campaign.md
- name: reddit-browse-a-subreddit
  slug: reddit-browse-a-subreddit
  url: https://artifacts.apis.io/reddit/skills/reddit-browse-a-subreddit.md
- name: reddit-post-and-comment
  slug: reddit-post-and-comment
  url: https://artifacts.apis.io/reddit/skills/reddit-post-and-comment.md
- name: reddit-search-reddit
  slug: reddit-search-reddit
  url: https://artifacts.apis.io/reddit/skills/reddit-search-reddit.md
- name: reddit-work-the-modqueue
  slug: reddit-work-the-modqueue
  url: https://artifacts.apis.io/reddit/skills/reddit-work-the-modqueue.md
slug: reddit
tags:
- Reddit
- Advertising
- Community
- Content
- Social Media
- Social News
- Social
website: https://www.reddit.com
---
