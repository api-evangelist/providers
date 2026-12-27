---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Monocrawl Agentic Access
  operation_count: 622
  slug: monocrawl-agentic-access
  summary_line: 622 operations · 5 acting
api_count: 1
apis:
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Airbnb API from Monocrawl — 7 operation(s) for airbnb.
  name: Monocrawl Airbnb API
  phrasing_intents:
  - id: airbnb_locations
    intent: Find Airbnb places for a location name
    question: Which place id does Airbnb use for a city or address?
  - id: airbnb_search_stays
    intent: Search stays in a place
    question: What stays are available in Paris for my dates?
  - id: airbnb_stay
    intent: Get one stay's listing details
    question: What are the highlights, amenities and house rules of a stay?
  - id: airbnb_stay_availability
    intent: Get a stay's calendar availability
    question: Is a stay available on my dates?
  - id: airbnb_stay_price
    intent: Get a stay's price for dates and guests
    question: How much does a stay cost for my dates?
  - id: airbnb_stay_rating
    intent: Get a stay's overall rating
    question: What is a stay's overall rating and category ratings?
  - id: airbnb_stay_reviews
    intent: Get guest reviews of a stay
    question: What do guests say about a stay?
  phrasing_ops: 7
  slug: monocrawl-airbnb-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The AliExpress API from Monocrawl — 12 operation(s) for aliexpress.
  name: Monocrawl Ali Express API
  phrasing_intents:
  - id: aliexpress_categories
    intent: List AliExpress categories
    question: What are the top-level categories on AliExpress?
  - id: aliexpress_description
    intent: Get an AliExpress product's description
    question: How do I get the full description and images of an AliExpress product?
  - id: aliexpress_product
    intent: Get one AliExpress product
    question: How do I get the title, price, rating and variants of one AliExpress product?
  - id: aliexpress_promos
    intent: List AliExpress promotions
    question: Which AliExpress promotions are running right now?
  - id: aliexpress_reviews
    intent: Get AliExpress product reviews
    question: How do I read the reviews of an AliExpress product?
  - id: aliexpress_search
    intent: Search AliExpress products
    question: How do I search AliExpress for products matching a keyword?
  - id: aliexpress_search_hot
    intent: List hot AliExpress products
    question: What products are trending on AliExpress right now?
  - id: aliexpress_search_promo
    intent: List products in an AliExpress promotion
    question: How do I see which products are in a specific AliExpress promotion?
  phrasing_ops: 12
  slug: monocrawl-aliexpress-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Amazon API from Monocrawl — 11 operation(s) for amazon.
  name: Monocrawl Amazon API
  phrasing_intents:
  - id: amazon_best_sellers
    intent: Get a category's best-sellers chart
    question: Which products are selling best in a given Amazon category?
  - id: amazon_categories
    intent: List Amazon marketplace departments
    question: What department IDs can I search products by?
  - id: amazon_deals
    intent: Get the Amazon deals feed
    question: What deals are currently running on Amazon?
  - id: amazon_product
    intent: Get one Amazon product by ASIN
    question: How do I get the title, price and rating of a single product by its ASIN?
  - id: amazon_reviews
    intent: Get reviews for an Amazon product
    question: What do customers say about a product, sorted by helpful votes?
  - id: amazon_search
    intent: Search Amazon products
    question: How do I find products matching a search term on Amazon?
  - id: amazon_seller
    intent: Get a seller's public profile
    question: What is a seller's rating and positive feedback percentage?
  - id: amazon_seller_products
    intent: List products a seller offers
    question: Which products does a particular seller list?
  phrasing_ops: 11
  slug: monocrawl-amazon-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The App Store API from Monocrawl — 8 operation(s) for app store.
  name: Monocrawl App Store API
  phrasing_intents:
  - id: app_store_app_info
    intent: Get full App Store app details
    question: How do I get an app's description, price and ratings from the App Store?
  - id: app_store_app_list
    intent: Get App Store top charts
    question: What are the top free and top paid apps in a country's App Store?
  - id: app_store_app_reviews
    intent: Get App Store app reviews
    question: How do I read App Store reviews for an app?
  - id: app_store_app_search
    intent: Search the App Store
    question: How do I search the App Store for apps by keyword?
  - id: app_store_categories
    intent: List App Store genre categories
    question: What are the App Store genre IDs and Games sub-genres?
  - id: app_store_languages
    intent: List App Store language codes
    question: Which language codes does the App Store support?
  - id: app_store_locations
    intent: List App Store storefronts
    question: Which country codes does the App Store use for storefronts?
  - id: app_store_search_suggestions
    intent: Get App Store search suggestions
    question: What does the App Store suggest when I type a partial search term?
  phrasing_ops: 8
  slug: monocrawl-app-store-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Apple Music API from Monocrawl — 4 operation(s) for apple music.
  name: Monocrawl Apple Music API
  phrasing_intents:
  - id: apple_music_album
    intent: Look up an Apple Music album
    question: Can I get the full track listing of an Apple Music album by its id?
  - id: apple_music_artist
    intent: Look up an Apple Music artist
    question: Can I find an Apple Music artist by their id?
  - id: apple_music_search
    intent: Search Apple Music
    question: How do I search Apple Music for an artist, album or track?
  - id: apple_music_track
    intent: Look up an Apple Music track
    question: Can I get a preview of a track along with its album context?
  phrasing_ops: 4
  slug: monocrawl-apple-music-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: Run several requests in one HTTP call.
  name: Monocrawl Batch API
  phrasing_intents:
  - id: youtube_batch_channels
    intent: Read YouTube channels in bulk
    question: How do I read many YouTube channel profiles in one batch?
  - id: youtube_batch_videos
    intent: Read YouTube videos in bulk
    question: Can I fetch a batch of YouTube videos by ID or URL?
  - id: batch
    intent: Run up to 20 requests in one call
    question: Can I send several different requests in a single call?
  - id: youtube_batch_transcripts
    intent: Read YouTube transcripts in bulk
    question: How do I read transcripts for many YouTube videos at once?
  phrasing_ops: 4
  slug: monocrawl-batch-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Bluesky API from Monocrawl — 4 operation(s) for bluesky.
  name: Monocrawl Bluesky API
  phrasing_intents:
  - id: bluesky_post
    intent: Read a Bluesky post by URL
    question: How many likes and reposts does a particular Bluesky post have?
  - id: bluesky_profile
    intent: Get a Bluesky profile by handle
    question: What does a Bluesky user's bio and follower count say?
  - id: bluesky_search
    intent: Search public Bluesky posts
    question: Which public Bluesky posts mention a given keyword?
  - id: bluesky_user_posts
    intent: List a Bluesky user's posts
    question: What posts has a Bluesky user made, newest first?
  phrasing_ops: 4
  slug: monocrawl-bluesky-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Booking.com API from Monocrawl — 12 operation(s) for booking.com.
  name: Monocrawl Booking.com API
  phrasing_intents:
  - id: booking_attraction
    intent: Get one attraction's details
    question: What does a specific attraction include and how much does it cost?
  - id: booking_attraction_locations
    intent: Find attraction destinations by name
    question: Which cities have attractions matching a name?
  - id: booking_flight_locations
    intent: Find airports and cities for flights
    question: Which airport codes match a city name for flight search?
  - id: booking_hotel
    intent: Get one hotel's page for a stay
    question: What is the price and facilities of a hotel for my check-in and check-out dates?
  - id: booking_hotel_availability
    intent: Get nightly prices for a hotel
    question: Which nights are available at a hotel between two dates?
  - id: booking_hotel_review_scores
    intent: Break down a hotel's review score
    question: How does a hotel score on cleanliness and staff compared with the area average?
  - id: booking_hotel_reviews
    intent: Get guest reviews of a hotel
    question: What do guests like and dislike about a hotel?
  - id: booking_hotel_rooms
    intent: Get a hotel's rooms and offers
    question: What room types and offers are available at a hotel for my dates?
  phrasing_ops: 12
  slug: monocrawl-booking-com-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Cohort Queries API from Monocrawl — 3 operation(s) for cohort queries.
  name: Monocrawl Cohort Queries API
  phrasing_intents:
  - id: cohort_queries_delete
    intent: Delete a cohort keyword sweep
    question: How do I cancel a cohort query that is still queued?
  - id: cohort_queries_get
    intent: Check a cohort query's status
    question: Has my cohort keyword sweep finished yet?
  - id: cohort_queries_results
    intent: Read a cohort query's keyword matches
    question: Where are the keyword matches from my finished cohort sweep?
  phrasing_ops: 3
  slug: monocrawl-cohort-queries-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Cohorts API from Monocrawl — 5 operation(s) for cohorts.
  name: Monocrawl Cohorts API
  phrasing_intents:
  - id: cohorts_create
    intent: Save a set of members as a cohort
    question: How do I save a list of accounts as a cohort I can sweep with a keyword?
  - id: cohorts_delete
    intent: Delete a cohort and its queries
    question: How do I delete a cohort and every query it ran?
  - id: cohorts_get
    intent: Get a cohort's members and queries
    question: What members are in a cohort and what was the most recent keyword sweep?
  - id: cohorts_members
    intent: Replace a cohort's members
    question: How do I replace the members of an existing cohort?
  - id: cohorts_queries
    intent: Sweep a keyword across a cohort
    question: How do I run one keyword across every member of a cohort?
  phrasing_ops: 5
  slug: monocrawl-cohorts-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Content Analysis API from Monocrawl — 9 operation(s) for content analysis.
  name: Monocrawl Content Analysis API
  phrasing_intents:
  - id: content_analysis_categories
    intent: List content analysis categories and keywords
    question: Which categories and keywords does content analysis use for classification?
  - id: content_analysis_filters
    intent: List the filterable fields for content analysis
    question: Which fields can I filter content analysis results on?
  - id: content_analysis_languages
    intent: List the languages content analysis supports
    question: Which languages can I filter content analysis results on?
  - id: content_analysis_locations
    intent: List the countries content analysis supports
    question: Which countries can I filter content analysis results on?
  - id: content_analysis_phrase_trends
    intent: Trend a keyword's mention volume and sentiment
    question: How has mention volume and sentiment for a keyword changed over time?
  - id: content_analysis_rating_distribution
    intent: Get the 1-5 star rating distribution for an app
    question: What is the real 1-5 star rating distribution for an App Store app?
  - id: content_analysis_search
    intent: Search web citations of a keyword
    question: Where are people mentioning a keyword on news, Hacker News and Reddit?
  - id: content_analysis_sentiment
    intent: Break down a keyword's sentiment
    question: What is the positive, neutral and negative split for a keyword?
  phrasing_ops: 9
  slug: monocrawl-content-analysis-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Credits API from Monocrawl — 2 operation(s) for credits.
  name: Monocrawl Credits API
  phrasing_intents:
  - id: credits_balance
    intent: Check my credit balance
    question: How many credits do I have left?
  - id: credits_transactions
    intent: List my credit transactions
    question: What grants, purchases and spends have used my credits?
  phrasing_ops: 2
  slug: monocrawl-credits-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The eBay API from Monocrawl — 2 operation(s) for ebay.
  name: Monocrawl eBay API
  phrasing_intents:
  - id: ebay_product
    intent: Get a live eBay listing
    question: How do I get the price, condition and seller of a specific eBay item?
  - id: ebay_search
    intent: Search live eBay listings
    question: Can I search eBay listings by keyword and sort them by price?
  phrasing_ops: 2
  slug: monocrawl-ebay-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Etsy API from Monocrawl — 11 operation(s) for etsy.
  name: Monocrawl Etsy API
  phrasing_intents:
  - id: etsy_categories
    intent: Browse Etsy categories
    question: What categories exist on Etsy?
  - id: etsy_category_products
    intent: List listings in an Etsy category
    question: Which items are sold in a given Etsy category?
  - id: etsy_product
    intent: Get one Etsy listing
    question: What does a specific Etsy listing sell, and how many reviews has it got?
  - id: etsy_reviews
    intent: Get reviews of an Etsy listing
    question: What do buyers say about a particular Etsy listing?
  - id: etsy_search
    intent: Search Etsy listings
    question: What is for sale on Etsy for a given keyword?
  - id: etsy_shop
    intent: Get one Etsy shop
    question: What are the sales, rating and sections of a single Etsy shop?
  - id: etsy_shop_products
    intent: List all listings from an Etsy shop
    question: What does a particular Etsy shop sell?
  - id: etsy_shop_reviews
    intent: Get reviews of an Etsy shop
    question: What do buyers say about an Etsy shop overall?
  phrasing_ops: 11
  slug: monocrawl-etsy-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Facebook API from Monocrawl — 23 operation(s) for facebook.
  name: Monocrawl Facebook API
  phrasing_intents:
  - id: facebook_city_events
    intent: List public events on a city's Facebook events page
    question: What events are happening in a city's Facebook events page this week?
  - id: facebook_comment_replies
    intent: Read the reply thread under a comment
    question: How do I read the replies to a comment on a Facebook post?
  - id: facebook_event
    intent: Get full details of one Facebook event
    question: What are the timing, location and hosts of a Facebook event?
  - id: facebook_events
    intent: List events a Facebook page has published
    question: Which events has a Facebook page published?
  - id: facebook_events_search
    intent: Search public Facebook events
    question: How do I find public events matching a keyword?
  - id: facebook_group
    intent: Get details of a public Facebook group
    question: What is the member count of a public Facebook group?
  - id: facebook_group_posts
    intent: List recent posts in a Facebook group
    question: What are the most recent posts in a public Facebook group?
  - id: facebook_marketplace_item
    intent: Get full details of one Marketplace listing
    question: What is the price and availability of a Facebook Marketplace listing?
  phrasing_ops: 23
  slug: monocrawl-facebook-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The G2 API from Monocrawl — 7 operation(s) for g2.
  name: Monocrawl G2 API
  phrasing_intents:
  - id: g2_category
    intent: List products in a G2 category
    question: Which software products are in a particular G2 category?
  - id: g2_category_links
    intent: List all G2 software categories
    question: What software categories does G2 cover?
  - id: g2_product
    intent: Get a software product's G2 profile
    question: What is a software product's rating, review count and pricing plans on G2?
  - id: g2_product_links
    intent: List every product profile on G2
    question: Can I crawl the entire G2 product catalogue?
  - id: g2_reviews
    intent: List reviews of a software product
    question: What do users say about a software product on G2?
  - id: g2_seller
    intent: Get a software vendor's G2 seller profile
    question: What products does a software vendor list on G2?
  - id: g2_seller_products
    intent: List a vendor's products on G2
    question: Which products does a software vendor offer on G2?
  phrasing_ops: 7
  slug: monocrawl-g2-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The GitHub API from Monocrawl — 12 operation(s) for github.
  name: Monocrawl GitHub API
  phrasing_intents:
  - id: github_issue
    intent: Get one GitHub issue or pull request
    question: How do I read the full title, state and body of a single GitHub issue?
  - id: github_issue_comments
    intent: List comments on a GitHub issue
    question: What have people said in the comments on a GitHub issue?
  - id: github_profile
    intent: Get a GitHub user's public profile
    question: How many followers does a GitHub user have?
  - id: github_profile_repos
    intent: List a GitHub user's public repositories
    question: Which repositories has a GitHub user created?
  - id: github_repo
    intent: Get stats for a public GitHub repository
    question: How many stars and forks does a public GitHub repository have?
  - id: github_repo_dossier
    intent: Get a one-call dossier for a GitHub repo
    question: Can I get a single call that returns a repo's stats, README excerpt and top issues?
  - id: github_repo_issues
    intent: List issues and pull requests in a repository
    question: Which issues and pull requests are open in a GitHub repository?
  - id: github_repo_readme
    intent: Get a GitHub repository's README
    question: What does a repository's README say, decoded to markdown?
  phrasing_ops: 12
  slug: monocrawl-github-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Google Ads Transparency API from Monocrawl — 3 operation(s) for google ads transparency.
  name: Monocrawl Google Ads Transparency API
  phrasing_intents:
  - id: google_ads_ad
    intent: Get one Google ad's details
    question: How do I see the headline, description and destination of a specific Google ad?
  - id: google_ads_company_ads
    intent: List a company's ads across Google
    question: What ads is a particular company running on Google?
  - id: google_ads_search_advertisers
    intent: Search Google Ads Transparency advertisers
    question: How do I find the advertiser id for a brand name?
  phrasing_ops: 3
  slug: monocrawl-google-ads-transparency-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Google Finance API from Monocrawl — 4 operation(s) for google finance.
  name: Monocrawl Google Finance API
  phrasing_intents:
  - id: google_finance_explore
    intent: Explore notable stock movers
    question: What are the biggest movers on Google Finance right now?
  - id: google_finance_markets
    intent: 'Get market boards: indexes, gainers, losers'
    question: What are the biggest gainers and losers on Google Finance?
  - id: google_finance_quote
    intent: Get a stock price quote
    question: What is the current price and change for a stock?
  - id: google_finance_ticker_search
    intent: Search for stock tickers
    question: Which ticker matches a company name I type?
  phrasing_ops: 4
  slug: monocrawl-google-finance-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Google News API from Monocrawl — 1 operation(s) for google news.
  name: Monocrawl Google News API
  phrasing_intents:
  - id: google_news_search
    intent: Search Google News
    question: How do I find recent news articles about a keyword in a given country?
  phrasing_ops: 1
  slug: monocrawl-google-news-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Google Places API from Monocrawl — 8 operation(s) for google places.
  name: Monocrawl Google Places API
  phrasing_intents:
  - id: google_places_hotel
    intent: Get one hotel's prices and details
    question: How much does a specific hotel cost per night?
  - id: google_places_hotels_search
    intent: Search hotels
    question: What hotels are available in a city for my dates?
  - id: google_places_listing
    intent: Get a business's Google listing
    question: What are the hours and categories of a business on Google?
  - id: google_places_place
    intent: Get full place details
    question: What are the opening hours, price level and rating of a place?
  - id: google_places_questions
    intent: Get questions asked on a business listing
    question: What do customers ask about a business on Google?
  - id: google_places_reviews
    intent: Get a place's reviews
    question: What do customers say about a place?
  - id: google_places_search
    intent: Search places and businesses by keyword
    question: How do I find restaurants in a city with a free-text search?
  - id: google_places_updates
    intent: Get posts made on a business's Google listing
    question: What has a business posted on its Google listing?
  phrasing_ops: 8
  slug: monocrawl-google-places-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Google Play API from Monocrawl — 8 operation(s) for google play.
  name: Monocrawl Google Play API
  phrasing_intents:
  - id: google_play_app_info
    intent: Get one Google Play app's details
    question: How do I get the title, developer and score of a Google Play app?
  - id: google_play_app_list
    intent: Get Google Play top charts
    question: What are the top free apps in the US?
  - id: google_play_app_reviews
    intent: Get a Google Play app's reviews
    question: How do I read the newest reviews of an app?
  - id: google_play_app_search
    intent: Search Google Play apps
    question: How do I find apps matching a keyword on Google Play?
  - id: google_play_categories
    intent: List Google Play app categories
    question: Which categories are available in the Google Play store?
  - id: google_play_languages
    intent: List Google Play store languages
    question: What languages does the Google Play store exist in?
  - id: google_play_locations
    intent: List regions where the Google Play store is available
    question: In which countries or regions is the Google Play store available?
  - id: google_play_search_suggestions
    intent: Get Google Play search suggestions
    question: What does Google Play suggest when I start typing an app name?
  phrasing_ops: 8
  slug: monocrawl-google-play-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Google Quick Search API from Monocrawl — 1 operation(s) for google quick search.
  name: Monocrawl Google Quick Search API
  phrasing_intents:
  - id: google_search
    intent: Get Google organic search results
    question: What are the top Google results for a search term?
  phrasing_ops: 1
  slug: monocrawl-google-quick-search-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Google Search API from Monocrawl — 4 operation(s) for google search.
  name: Monocrawl Google Search API
  phrasing_intents:
  - id: google_search_images
    intent: Search Google Images
    question: Can I get image results for a search term with the page they appear on?
  - id: google_search_maps
    intent: Search Google Maps for places
    question: Can I find places matching a search on Google Maps?
  - id: google_search_news
    intent: Search Google News
    question: Can I get news articles for a search term?
  - id: google_search_search
    intent: Search Google web results
    question: Can I get organic web search results for a term?
  phrasing_ops: 4
  slug: monocrawl-google-search-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Google Shopping API from Monocrawl — 7 operation(s) for google shopping.
  name: Monocrawl Google Shopping API
  phrasing_intents:
  - id: google_shopping_deals
    intent: Find discounted products on Google Shopping
    question: Which products on Google Shopping are currently on sale for a given query?
  - id: google_shopping_price_history
    intent: Get a product's price history by store
    question: How has the price of a Google Shopping product changed over time at each store?
  - id: google_shopping_product
    intent: Get a Google Shopping product's details
    question: What does Google Shopping say about a specific product, including its description and rating?
  - id: google_shopping_reviews
    intent: Get reviews for a Google Shopping product
    question: What do shoppers say about a product on Google Shopping?
  - id: google_shopping_search
    intent: Search Google Shopping products
    question: What products come up for a search on Google Shopping?
  - id: google_shopping_sellers
    intent: Get merchant offers for a product
    question: Which stores sell a given Google Shopping product and at what price?
  - id: google_shopping_store_reviews
    intent: Get shopper reviews of a store
    question: What do shoppers say about an online store on Google Shopping?
  phrasing_ops: 7
  slug: monocrawl-google-shopping-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Google Trends API from Monocrawl — 3 operation(s) for google trends.
  name: Monocrawl Google Trends API
  phrasing_intents:
  - id: google_trends_interest
    intent: Get Google Trends interest over time
    question: How has interest in a term changed over time on Google Trends?
  - id: google_trends_related
    intent: Get related Google Trends queries
    question: What are people searching for related to a given term on Google Trends?
  - id: google_trends_trending
    intent: Get trending searches
    question: What is trending on Google right now?
  phrasing_ops: 3
  slug: monocrawl-google-trends-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Gumtree API from Monocrawl — 9 operation(s) for gumtree.
  name: Monocrawl Gumtree API
  phrasing_intents:
  - id: gumtree_categories
    intent: Get Gumtree's category tree
    question: What categories and subcategories does Gumtree have?
  - id: gumtree_filters
    intent: Get the filters a category offers
    question: What filters can I apply to a particular Gumtree category?
  - id: gumtree_locations
    intent: Find Gumtree location ids for a place
    question: How do I get location ids for a place name or postcode on Gumtree?
  - id: gumtree_locations_nearest
    intent: Find the location nearest a coordinate
    question: Which Gumtree location is closest to a given latitude and longitude?
  - id: gumtree_product
    intent: Get one Gumtree listing
    question: How do I scrape the full page of a single Gumtree listing?
  - id: gumtree_product_similar
    intent: Find listings similar to one
    question: What other Gumtree listings are similar to a given ad?
  - id: gumtree_search
    intent: Search Gumtree listings
    question: How do I search Gumtree for a keyword and page the results?
  - id: gumtree_search_suggestions
    intent: Get keyword suggestions for a partial search
    question: What are the most popular searches on Gumtree right now?
  phrasing_ops: 9
  slug: monocrawl-gumtree-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The H&M API from Monocrawl — 9 operation(s) for h&m.
  name: Monocrawl H&M API
  phrasing_intents:
  - id: hm_categories
    intent: List H&M categories
    question: What categories does H&M sell in a given country?
  - id: hm_countries
    intent: List H&M storefronts
    question: Which countries and languages does H&M sell in?
  - id: hm_new_arrivals
    intent: List new arrivals on H&M
    question: What's new on H&M in a given country?
  - id: hm_product
    intent: Get one H&M product
    question: What are the title, price and description of an H&M product?
  - id: hm_product_suppliers
    intent: Get a product's suppliers and factories
    question: Which supplier and factory made an H&M product?
  - id: hm_search
    intent: Search H&M products
    question: Which H&M products match a keyword?
  - id: hm_similar
    intent: Find products similar to one
    question: What products are similar to a given H&M item?
  - id: hm_stores
    intent: List H&M stores
    question: Which H&M stores are open in a country?
  phrasing_ops: 9
  slug: monocrawl-h-m-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Hacker News API from Monocrawl — 4 operation(s) for hacker news.
  name: Monocrawl Hacker News API
  phrasing_intents:
  - id: hackernews_profile
    intent: Get a Hacker News profile
    question: What is a Hacker News user's karma and submission count?
  - id: hackernews_search
    intent: Search Hacker News stories and comments
    question: Can I search Hacker News stories and comments with filters?
  - id: hackernews_story
    intent: Get a Hacker News story
    question: How do I get a Hacker News story with its score and comment count?
  - id: hackernews_story_comments
    intent: Get the comment tree of a story
    question: Can I get every comment on a Hacker News story in one call?
  phrasing_ops: 4
  slug: monocrawl-hacker-news-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Home Depot API from Monocrawl — 3 operation(s) for home depot.
  name: Monocrawl Home Depot API
  phrasing_intents:
  - id: home_depot_product
    intent: Get a Home Depot product
    question: What is the price and availability of a Home Depot item?
  - id: home_depot_reviews
    intent: Get a Home Depot product's reviews
    question: What do customers say about a Home Depot product?
  - id: home_depot_search
    intent: Search the Home Depot catalogue
    question: Which Home Depot products match a keyword search?
  phrasing_ops: 3
  slug: monocrawl-home-depot-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Instagram API from Monocrawl — 38 operation(s) for instagram.
  name: Monocrawl Instagram API
  phrasing_intents:
  - id: instagram_about
    intent: Get an Instagram account's transparency panel
    question: Is an Instagram account verified and when did it join?
  - id: instagram_audio_reels
    intent: Find reels using a sound
    question: Which Instagram reels use a particular audio track?
  - id: instagram_basic_profile
    intent: Look up an Instagram profile by id
    question: What does a profile look like when I only have its numeric id?
  - id: instagram_comment
    intent: Find one comment on a post
    question: Can I look up a single comment on an Instagram post by its ID?
  - id: instagram_comment_replies
    intent: Get replies to a comment
    question: What replies have been posted under a comment on an Instagram post?
  - id: instagram_engagement
    intent: Get sampled engagement for a profile
    question: What is the average likes and comments per follower for an account?
  - id: instagram_highlight
    intent: Get the media in a story highlight
    question: What media is inside one Instagram story highlight?
  - id: instagram_highlights
    intent: List an account's story highlights
    question: What story highlights does an Instagram profile have?
  phrasing_ops: 38
  slug: monocrawl-instagram-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Job boards API from Monocrawl — 11 operation(s) for job boards.
  name: Monocrawl Job boards API
  phrasing_intents:
  - id: jobs_bing_job
    intent: Get one Bing job posting
    question: Can I fetch the full description of a single job from Bing?
  - id: jobs_bing_search
    intent: Search Bing job postings
    question: What jobs are available in a location from Bing?
  - id: jobs_indeed_job
    intent: Get one Indeed job posting
    question: Can I pull the full Indeed job description and apply link for one id?
  - id: jobs_indeed_search
    intent: Search Indeed job postings
    question: How do I search Indeed jobs in a country by keywords and radius?
  - id: jobs_linkedin_job
    intent: Get one LinkedIn job posting
    question: Can I fetch a single LinkedIn job with its seniority and applicant count?
  - id: jobs_linkedin_organizations
    intent: Look up LinkedIn employer ids
    question: How do I find the employer ids for a company name to filter LinkedIn jobs?
  - id: jobs_linkedin_search
    intent: Search LinkedIn job postings
    question: How do I search LinkedIn jobs by title, location and experience level?
  - id: jobs_salary_range
    intent: Get salary bands for a job title
    question: What are the yearly and hourly salary bands for a job title in a country?
  phrasing_ops: 11
  slug: monocrawl-job-boards-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Kick API from Monocrawl — 1 operation(s) for kick.
  name: Monocrawl Kick API
  phrasing_intents:
  - id: kick_clip
    intent: Get a social video clip
    question: How many credits does a social video clip cost?
  phrasing_ops: 1
  slug: monocrawl-kick-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Klarna API from Monocrawl — 18 operation(s) for klarna.
  name: Monocrawl Klarna API
  phrasing_intents:
  - id: klarna_categories
    intent: List the top-level Klarna category tree
    question: What are the main department categories in the Klarna catalogue?
  - id: klarna_categories_children
    intent: List the sub-categories of one category
    question: Which sub-categories sit under a given category?
  - id: klarna_category
    intent: List products in a category
    question: What products are sold in a particular category?
  - id: klarna_category_filters
    intent: List the filters a category page offers
    question: What price range and brand filters does a category page have?
  - id: klarna_category_guide
    intent: Get the buying guide for a category
    question: What shopping tips and FAQs does a category's buying guide contain?
  - id: klarna_category_keywords
    intent: Get the popular search keywords for a category
    question: Which search terms are most popular for a given category?
  - id: klarna_compare
    intent: Compare two products side by side
    question: How do the prices, ratings and attribute groups of two products compare?
  - id: klarna_price_history
    intent: Get a product's price history
    question: Has a product's price gone up or down over time?
  phrasing_ops: 18
  slug: monocrawl-klarna-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Kohl's API from Monocrawl — 5 operation(s) for kohl's.
  name: Monocrawl Kohl's API
  phrasing_intents:
  - id: kohls_categories
    intent: Browse the Kohl's category tree
    question: What categories and subcategories does Kohl's sell?
  - id: kohls_questions
    intent: Get customer questions about a product
    question: What do shoppers ask about a particular product?
  - id: kohls_reviews
    intent: Get shopper reviews of a product
    question: What do shoppers actually say about a product?
  - id: kohls_search
    intent: Search Kohl's products
    question: Which Kohl's products match a keyword?
  - id: kohls_stores
    intent: Find Kohl's stores nearby
    question: Which Kohl's stores are near a location?
  phrasing_ops: 5
  slug: monocrawl-kohl-s-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Komi API from Monocrawl — 1 operation(s) for komi.
  name: Monocrawl Komi API
  phrasing_intents:
  - id: komi_page
    intent: Get a Komi page's identity and links
    question: Who owns a Komi page and what does it link to?
  phrasing_ops: 1
  slug: monocrawl-komi-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Kwai API from Monocrawl — 3 operation(s) for kwai.
  name: Monocrawl Kwai API
  phrasing_intents:
  - id: kwai_post
    intent: Get a Kwai post with counts and music
    question: How many views, likes and shares does a Kwai video have?
  - id: kwai_posts
    intent: List a Kwai user's posts
    question: What videos has a Kwai creator posted and how many views did each get?
  - id: kwai_profile
    intent: Get a Kwai user's profile
    question: What is a Kwai user's follower count and bio?
  phrasing_ops: 3
  slug: monocrawl-kwai-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Linkbio API from Monocrawl — 1 operation(s) for linkbio.
  name: Monocrawl Linkbio API
  phrasing_intents:
  - id: linkbio_page
    intent: Get a Linkbio page's links
    question: What outbound links are on a Linkbio page?
  phrasing_ops: 1
  slug: monocrawl-linkbio-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The LinkedIn Ads API from Monocrawl — 2 operation(s) for linkedin ads.
  name: Monocrawl LinkedIn Ads API
  phrasing_intents:
  - id: linkedin_ads_ad
    intent: Get one LinkedIn ad's details
    question: How do I see the creative, advertiser and targeting of a single LinkedIn ad?
  - id: linkedin_ads_search
    intent: Search the LinkedIn Ad Library
    question: Which political ads were run in the US in the last election cycle?
  phrasing_ops: 2
  slug: monocrawl-linkedin-ads-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The LinkMe API from Monocrawl — 1 operation(s) for linkme.
  name: Monocrawl Link Me API
  phrasing_intents:
  - id: linkme_page
    intent: Get a Linkme profile's identity and links
    question: Who owns a public Linkme profile and where does it point?
  phrasing_ops: 1
  slug: monocrawl-linkme-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Linktree API from Monocrawl — 1 operation(s) for linktree.
  name: Monocrawl Linktree API
  phrasing_intents:
  - id: linktree_page
    intent: Get a Linktree page
    question: What links are on a creator's public Linktree page?
  phrasing_ops: 1
  slug: monocrawl-linktree-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Markets API from Monocrawl — 4 operation(s) for markets.
  name: Monocrawl Markets API
  phrasing_intents:
  - id: finance_history
    intent: Get OHLCV bars for a stock
    question: Can I get daily OHLC bars for a stock over the last year?
  - id: finance_news
    intent: Get news about a stock
    question: What recent news is there about a company?
  - id: finance_options
    intent: Get the options chain for a stock
    question: What are the calls and puts for a stock's nearest expiry?
  - id: finance_statements
    intent: Get a company's financial statements
    question: Can I see a company's income statement and balance sheet?
  phrasing_ops: 4
  slug: monocrawl-markets-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Meta Ad Library API from Monocrawl — 5 operation(s) for meta ad library.
  name: Monocrawl Meta Ad Library API
  phrasing_intents:
  - id: meta_ads_ad
    intent: Get a Meta ad's details
    question: How do I see the full creative snapshot and spend of a Meta ad?
  - id: meta_ads_ad_transcript
    intent: Get the spoken transcript of a video ad
    question: What are the spoken words in a Meta video ad?
  - id: meta_ads_company_ads
    intent: List an advertiser's running ads
    question: Which ads is a company currently running on Meta?
  - id: meta_ads_search
    intent: Search the Meta Ad Library
    question: Can I search Meta ads by keyword and language?
  - id: meta_ads_search_companies
    intent: Search Meta Ad Library advertisers
    question: Which advertisers run ads in the Meta Ad Library?
  phrasing_ops: 5
  slug: monocrawl-meta-ad-library-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Monitors API from Monocrawl — 22 operation(s) for monitors.
  name: Monocrawl Monitors API
  phrasing_intents:
  - id: monitors_analytics
    intent: Get monitoring at a glance
    question: How many checks has each of my monitors completed?
  - id: monitors_create
    intent: Create a monitor
    question: How do I set up a monitor that watches a brand across platforms?
  - id: monitors_delete
    intent: Delete a monitor
    question: How do I permanently delete a monitor and its history?
  - id: monitors_drafts
    intent: Manage monitor drafts
    question: What monitor proposals are waiting for review?
  - id: monitors_export
    intent: Export a monitor's findings
    question: Can I export a monitor's findings as CSV?
  - id: monitors_feedback
    intent: Mark findings as known, resolved or useful
    question: How do I mark a finding as resolved so it stops surfacing?
  - id: monitors_findings
    intent: List a monitor's findings
    question: What has a subject monitor found recently?
  - id: monitors_get
    intent: Get a monitor
    question: What target and schedule does a monitor have?
  phrasing_ops: 22
  slug: monocrawl-monitors-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Mosaic API from Monocrawl — 3 operation(s) for mosaic.
  name: Monocrawl Mosaic API
  phrasing_intents:
  - id: search_all
    intent: Search across social, search and commerce sources
    question: Can I search across Reddit, Hacker News and YouTube in one query?
  - id: search_creators
    intent: Discover creators on TikTok, Instagram and Threads
    question: Can I find a TikTok creator by niche or topic?
  - id: search_forums
    intent: Search Reddit and Hacker News forums
    question: How do I find discussions on a topic across Hacker News and Reddit?
  phrasing_ops: 3
  slug: monocrawl-mosaic-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The On-Page API from Monocrawl — 1 operation(s) for on-page.
  name: Monocrawl On Page API
  phrasing_intents:
  - id: on_page_page
    intent: Audit a page's on-page SEO
    question: Is this page's title and meta description good for SEO?
  phrasing_ops: 1
  slug: monocrawl-on-page-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Pillar API from Monocrawl — 1 operation(s) for pillar.
  name: Monocrawl Pillar API
  phrasing_intents:
  - id: pillar_page
    intent: Get a Pillar page's creator and links
    question: Who owns a Pillar page and what does it link to?
  phrasing_ops: 1
  slug: monocrawl-pillar-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Pinterest API from Monocrawl — 4 operation(s) for pinterest.
  name: Monocrawl Pinterest API
  phrasing_intents:
  - id: pinterest_board
    intent: List the pins on a Pinterest board
    question: What pins are on a particular board?
  - id: pinterest_boards
    intent: List a Pinterest user's boards
    question: Which boards does a Pinterest user have?
  - id: pinterest_pin
    intent: Get one Pinterest pin
    question: What does a single pin contain?
  - id: pinterest_search
    intent: Search Pinterest pins
    question: Can I search pins by keyword?
  phrasing_ops: 4
  slug: monocrawl-pinterest-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Polymarket API from Monocrawl — 1 operation(s) for polymarket.
  name: Monocrawl Polymarket API
  phrasing_intents:
  - id: polymarket_research
    intent: Research prediction markets on a topic
    question: Which prediction markets exist on a given topic?
  phrasing_ops: 1
  slug: monocrawl-polymarket-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Quora API from Monocrawl — 7 operation(s) for quora.
  name: Monocrawl Quora API
  phrasing_intents:
  - id: quora_answers
    intent: Get the answers to a Quora question
    question: How many answers does a Quora question have, and who wrote them?
  - id: quora_profile
    intent: Get a Quora profile
    question: What are the follower and following counts of a Quora user?
  - id: quora_question
    intent: Get a Quora question and its answers
    question: What are the details and tags of a Quora question?
  - id: quora_search
    intent: Search Quora for questions, answers and more
    question: What questions and answers does Quora return for a search?
  - id: quora_space
    intent: Get a Quora space
    question: What is the description and follower count of a Quora space?
  - id: quora_topic
    intent: Get a Quora topic
    question: What questions are on a Quora topic page?
  - id: quora_user_posts
    intent: Get a Quora user's answers feed
    question: What answers has a Quora user posted?
  phrasing_ops: 7
  slug: monocrawl-quora-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Reddit API from Monocrawl — 13 operation(s) for reddit.
  name: Monocrawl Reddit API
  phrasing_intents:
  - id: reddit_omni_search
    intent: Sweep a keyword across Reddit
    question: How do I find Reddit threads about a keyword along with their top comments?
  - id: reddit_post
    intent: Get a Reddit post's title and body
    question: How do I read the title, author and body of a single Reddit post?
  - id: reddit_post_transcript
    intent: Transcribe a Reddit-hosted video
    question: How do I get the spoken words of a video posted on Reddit?
  - id: reddit_post_comments
    intent: Get the comment tree of a Reddit post
    question: How do I get every comment on a Reddit post in a flattened tree?
  - id: reddit_search
    intent: Search Reddit posts by keyword
    question: How do I search all of Reddit for a keyword?
  - id: reddit_search_comments
    intent: Search Reddit comments globally
    question: How do I search Reddit comments across the whole platform?
  - id: reddit_search_subreddits
    intent: Find subreddits by keyword
    question: How do I discover subreddits by a keyword?
  - id: reddit_subreddit
    intent: Get a subreddit's hot, new, top or rising posts
    question: How do I get the hottest posts from a subreddit?
  phrasing_ops: 13
  slug: monocrawl-reddit-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Rightmove API from Monocrawl — 9 operation(s) for rightmove.
  name: Monocrawl Rightmove API
  phrasing_intents:
  - id: rightmove_agents
    intent: List estate agents in an area
    question: Which estate agents sell or let homes in a town?
  - id: rightmove_locations
    intent: Look up a place name on Rightmove
    question: What area identifiers does Rightmove know for a town name?
  - id: rightmove_property
    intent: Get one Rightmove listing
    question: What are the key features and price of a specific Rightmove listing?
  - id: rightmove_search_rent
    intent: Search homes to rent on Rightmove
    question: Which flats to rent are under £2,000 a month in Manchester?
  - id: rightmove_search_sale
    intent: Search homes for sale on Rightmove
    question: What detached homes for sale are under £500,000 in Bristol?
  - id: rightmove_similar
    intent: Find homes similar to one listing
    question: Which homes are similar to a property I'm looking at?
  - id: rightmove_sold_locations
    intent: Look up a place name in the sold-prices index
    question: What area identifiers does the sold-prices index know for a town name?
  - id: rightmove_sold_prices
    intent: Get sold prices in an area
    question: What did homes in an area sell for over the last five years?
  phrasing_ops: 9
  slug: monocrawl-rightmove-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Rumble API from Monocrawl — 5 operation(s) for rumble.
  name: Monocrawl Rumble API
  phrasing_intents:
  - id: rumble_channel_videos
    intent: List a Rumble channel's videos
    question: How do I get the newest videos from a Rumble channel?
  - id: rumble_search
    intent: Search Rumble videos and shorts
    question: What videos and shorts match a keyword on Rumble?
  - id: rumble_video
    intent: Get a Rumble video's details
    question: How many views and likes does a Rumble video have?
  - id: rumble_video_comments
    intent: List comments on a Rumble video
    question: What comments have people left on a Rumble video?
  - id: rumble_video_transcript
    intent: Get a Rumble video transcript
    question: Can I get the spoken transcript of a Rumble video?
  phrasing_ops: 5
  slug: monocrawl-rumble-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Sephora API from Monocrawl — 12 operation(s) for sephora.
  name: Monocrawl Sephora API
  phrasing_intents:
  - id: sephora_availability
    intent: Check Sephora store stock for a product near a location
    question: Which Sephora stores near me carry a particular product?
  - id: sephora_brand_products
    intent: List products from one Sephora brand
    question: What products does a specific brand carry on Sephora?
  - id: sephora_brands
    intent: List all Sephora brands
    question: Which beauty brands does Sephora carry?
  - id: sephora_categories
    intent: List Sephora's top-level categories
    question: What are the main categories on the Sephora storefront?
  - id: sephora_category
    intent: List products in a Sephora category
    question: What products are in a particular Sephora category?
  - id: sephora_category_tree
    intent: List child categories of a Sephora category
    question: What subcategories sit under a Sephora category?
  - id: sephora_product
    intent: Get details for one Sephora product
    question: What are the price, rating and description of a Sephora product?
  - id: sephora_reviews
    intent: Get reviews for a Sephora product
    question: What do customers say about a Sephora product?
  phrasing_ops: 12
  slug: monocrawl-sephora-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Snapchat API from Monocrawl — 3 operation(s) for snapchat.
  name: Monocrawl Snapchat API
  phrasing_intents:
  - id: snapchat_profile
    intent: Get a Snapchat profile
    question: What is the bio and subscriber count of a Snapchat profile?
  - id: snapchat_spotlight
    intent: Get a Snapchat Spotlight post
    question: How many views and boosts did a Snapchat Spotlight post get?
  - id: snapchat_spotlight_comments
    intent: Get comments on a Spotlight
    question: Who commented on a Snapchat Spotlight and how many replies does each comment have?
  phrasing_ops: 3
  slug: monocrawl-snapchat-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The SoundCloud API from Monocrawl — 3 operation(s) for soundcloud.
  name: Monocrawl Sound Cloud API
  phrasing_intents:
  - id: soundcloud_artist
    intent: Get a SoundCloud artist profile
    question: How many followers and likes does a SoundCloud artist have?
  - id: soundcloud_artist_tracks
    intent: List a SoundCloud artist's tracks
    question: How do I get the plays, likes and comments for every track by a SoundCloud artist?
  - id: soundcloud_track
    intent: Get a SoundCloud track
    question: What is the duration, genre and ISRC of a SoundCloud track?
  phrasing_ops: 3
  slug: monocrawl-soundcloud-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Spotify API from Monocrawl — 7 operation(s) for spotify.
  name: Monocrawl Spotify API
  phrasing_intents:
  - id: spotify_album
    intent: Look up a Spotify album
    question: How do I get the label, copyrights and first track listing of a Spotify album?
  - id: spotify_artist
    intent: Get a Spotify artist's stats and top tracks
    question: How many monthly listeners does a particular artist have?
  - id: spotify_playlist
    intent: Get a public Spotify playlist
    question: How do I get a public playlist with its owner and follower count?
  - id: spotify_podcast
    intent: Look up a Spotify podcast
    question: How do I get a podcast's publisher, description and episode count?
  - id: spotify_podcast_episodes
    intent: List a podcast's episodes
    question: How do I list a podcast's episodes newest-first?
  - id: spotify_search
    intent: Search the Spotify catalog
    question: How do I find artists, tracks, albums and playlists matching a search term?
  - id: spotify_track
    intent: Look up a Spotify track
    question: How do I get a track's ISRC, duration and artists?
  phrasing_ops: 7
  slug: monocrawl-spotify-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Status API from Monocrawl — 1 operation(s) for status.
  name: Monocrawl Status API
  phrasing_intents:
  - id: status_index
    intent: Check platform health per provider
    question: Is any upstream provider currently degraded or down?
  phrasing_ops: 1
  slug: monocrawl-status-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Target API from Monocrawl — 6 operation(s) for target.
  name: Monocrawl Target API
  phrasing_intents:
  - id: target_categories
    intent: List Target's product categories
    question: What top-level categories can I target for product search?
  - id: target_category
    intent: List products in a Target category
    question: How do I get the products in a Target category at one store?
  - id: target_product
    intent: Get a Target product's details
    question: What is the price, rating and return policy of a Target product?
  - id: target_reviews
    intent: Get reviews of a Target product
    question: What do customers say about a Target product?
  - id: target_search
    intent: Search Target products at a store
    question: How do I search Target products at one store?
  - id: target_stores
    intent: Find Target stores near a place
    question: Which Target stores are near a city or ZIP code?
  phrasing_ops: 6
  slug: monocrawl-target-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Telegram API from Monocrawl — 3 operation(s) for telegram.
  name: Monocrawl Telegram API
  phrasing_intents:
  - id: telegram_channel
    intent: Get a Telegram channel's profile
    question: How many subscribers does a Telegram channel have?
  - id: telegram_channel_posts
    intent: List a Telegram channel's posts
    question: How do I read a Telegram channel's posts page by page?
  - id: telegram_post
    intent: Get one Telegram post
    question: How many views and reactions did a single Telegram post get?
  phrasing_ops: 3
  slug: monocrawl-telegram-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Threads API from Monocrawl — 6 operation(s) for threads.
  name: Monocrawl Threads API
  phrasing_intents:
  - id: threads_post
    intent: Get a Threads post and its replies
    question: What does a particular Threads post say, and how are people reacting to it?
  - id: threads_post_comments
    intent: Get the replies to a Threads post
    question: What are people saying in reply to a Threads post?
  - id: threads_profile
    intent: Get a Threads profile
    question: What does a Threads account's bio and follower count say?
  - id: threads_search
    intent: Search Threads posts by keyword
    question: Which Threads posts mention a given keyword?
  - id: threads_search_users
    intent: Search Threads accounts
    question: Which Threads accounts match a name or handle?
  - id: threads_user_posts
    intent: Get recent posts from a Threads account
    question: What has a particular Threads account posted recently?
  phrasing_ops: 6
  slug: monocrawl-threads-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The TikTok Ads API from Monocrawl — 2 operation(s) for tiktok ads.
  name: Monocrawl TikTok Ads API
  phrasing_intents:
  - id: tiktok_ads_ad
    intent: Get one TikTok ad's details
    question: What objective and landing page does a specific TikTok ad have?
  - id: tiktok_ads_search
    intent: Search the TikTok Ads Library
    question: Which TikTok ads target a given keyword?
  phrasing_ops: 2
  slug: monocrawl-tiktok-ads-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The TikTok API from Monocrawl — 35 operation(s) for tiktok.
  name: Monocrawl Tik Tok API
  phrasing_intents:
  - id: tiktok_ads_top
    intent: List popular TikTok ads
    question: Which TikTok ads are trending right now?
  - id: tiktok_collection_videos
    intent: List a public TikTok collection's videos
    question: Which videos are saved to a public TikTok collection?
  - id: tiktok_comment
    intent: Find a comment on a TikTok post
    question: How do I look up a specific comment on a TikTok video?
  - id: tiktok_comment_replies
    intent: Read replies under one TikTok comment
    question: What replies are on a particular comment on a TikTok video?
  - id: tiktok_effect_videos
    intent: List videos made with a TikTok effect
    question: Which videos were made with a particular TikTok effect?
  - id: tiktok_effects
    intent: Get TikTok effects by id
    question: What are the details of a TikTok effect?
  - id: tiktok_hashtag
    intent: Get metadata for a TikTok hashtag
    question: How many posts use a given hashtag?
  - id: tiktok_hashtags_popular
    intent: List popular TikTok hashtags
    question: What hashtags are trending in a country?
  phrasing_ops: 35
  slug: monocrawl-tiktok-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The TikTok Shop API from Monocrawl — 5 operation(s) for tiktok shop.
  name: Monocrawl TikTok Shop API
  phrasing_intents:
  - id: tiktokshop_creator_showcase
    intent: List a creator's promoted products
    question: Which products does a TikTok creator promote in their showcase?
  - id: tiktokshop_product
    intent: Get a TikTok Shop product
    question: What are the price, rating and sold count of a TikTok Shop product?
  - id: tiktokshop_product_reviews
    intent: Get reviews for a TikTok Shop product
    question: What do customers say about a TikTok Shop product?
  - id: tiktokshop_search
    intent: Search TikTok Shop products
    question: What products are on TikTok Shop matching a keyword?
  - id: tiktokshop_shop_products
    intent: List all products in a TikTok Shop store
    question: Which products does a TikTok Shop store list?
  phrasing_ops: 5
  slug: monocrawl-tiktok-shop-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The TripAdvisor API from Monocrawl — 17 operation(s) for tripadvisor.
  name: Monocrawl Trip Advisor API
  phrasing_intents:
  - id: tripadvisor_attraction
    intent: Get a full attraction page
    question: What is the rating, review count and opening hours of a specific attraction?
  - id: tripadvisor_attraction_reviews
    intent: Get an attraction's reviews
    question: How do I pull the latest reviews of a restaurant or attraction?
  - id: tripadvisor_attractions
    intent: List attractions in a place
    question: Which attractions in a city have the highest ratings and review counts?
  - id: tripadvisor_autocomplete
    intent: Suggest places and properties
    question: What places match a city or hotel name I'm typing?
  - id: tripadvisor_cruise
    intent: Get a cruise ship's page
    question: What is the average rating and review count of a cruise ship?
  - id: tripadvisor_cruise_reviews
    intent: Get a cruise ship's reviews
    question: How do I read the newest reviews of a cruise ship?
  - id: tripadvisor_cruises
    intent: List cruises in a region
    question: Which cruises sail the Caribbean this month?
  - id: tripadvisor_experience_types
    intent: List a destination's experience types
    question: What kinds of experiences does a destination offer, like spas or boat tours?
  phrasing_ops: 17
  slug: monocrawl-tripadvisor-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Trustpilot API from Monocrawl — 8 operation(s) for trustpilot.
  name: Monocrawl Trustpilot API
  phrasing_intents:
  - id: trustpilot_categories
    intent: Search Trustpilot categories by keyword
    question: Which Trustpilot categories match a keyword?
  - id: trustpilot_category
    intent: Get one Trustpilot category
    question: What is the company count and parent of a Trustpilot category?
  - id: trustpilot_category_companies
    intent: List companies in a Trustpilot category
    question: Which companies are in a Trustpilot category?
  - id: trustpilot_company
    intent: Get a company's Trustpilot profile
    question: What is a company's Trustpilot rating and review count?
  - id: trustpilot_consumer
    intent: Get a Trustpilot reviewer's profile
    question: What is a Trustpilot reviewer's country and verification status?
  - id: trustpilot_consumer_reviews
    intent: List a reviewer's Trustpilot reviews
    question: What has a Trustpilot reviewer written?
  - id: trustpilot_reviews
    intent: Get a company's Trustpilot reviews
    question: What do customers say about a company on Trustpilot?
  - id: trustpilot_search
    intent: Search Trustpilot businesses
    question: Which businesses on Trustpilot match a name or keyword?
  phrasing_ops: 8
  slug: monocrawl-trustpilot-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Twitch API from Monocrawl — 4 operation(s) for twitch.
  name: Monocrawl Twitch API
  phrasing_intents:
  - id: twitch_clip
    intent: Get a Twitch clip's details
    question: How many viewers did a particular Twitch clip get?
  - id: twitch_profile
    intent: Get a Twitch channel's profile
    question: Is a streamer currently live and how many viewers are watching?
  - id: twitch_user_schedule
    intent: Get a streamer's schedule
    question: When is a streamer scheduled to go live next?
  - id: twitch_user_videos
    intent: List a streamer's videos
    question: What's the longest highlight video a streamer has uploaded?
  phrasing_ops: 4
  slug: monocrawl-twitch-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Utility API from Monocrawl — 5 operation(s) for utility.
  name: Monocrawl Utility API
  phrasing_intents:
  - id: utility_capabilities
    intent: List accepted parameters for an endpoint
    question: Which parameters does a given endpoint accept, and how much do they cost?
  - id: utility_endpoint
    intent: Get full documentation for one endpoint
    question: What parameters and credit cost does a specific endpoint have?
  - id: utility_endpoints
    intent: List every callable endpoint
    question: What endpoints are currently callable, and how much do they cost?
  - id: utility_llms
    intent: Get an agent-ready context payload
    question: Can I get the compact endpoint catalogue grouped by platform for an agent?
  - id: utility_quickstart
    intent: Get a quickstart example for a platform
    question: What is the cheapest live endpoint for a platform?
  phrasing_ops: 5
  slug: monocrawl-utility-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Vinted API from Monocrawl — 8 operation(s) for vinted.
  name: Monocrawl Vinted API
  phrasing_intents:
  - id: vinted_item
    intent: Get a Vinted item's details
    question: What is the asking price and condition of a Vinted item?
  - id: vinted_price_suggestions
    intent: Get asking-price suggestions for a brand and condition
    question: What price range should I ask for a brand-new item in a given condition?
  - id: vinted_search
    intent: Search Vinted second-hand items
    question: How much do second-hand Levis 501 jeans sell for on Vinted?
  - id: vinted_search_by_image
    intent: Find items matching an image
    question: Can I find similar items to a photo I have of a garment?
  - id: vinted_seller
    intent: Get a Vinted seller's profile
    question: What is a Vinted seller's location, feedback and reputation?
  - id: vinted_seller_feedback
    intent: Get a Vinted seller's feedback
    question: What have past buyers said about a Vinted seller?
  - id: vinted_seller_items
    intent: List items a Vinted seller has listed
    question: What items is a particular Vinted seller currently listing?
  - id: vinted_sold_comparables
    intent: Compare or estimate the sold price of an item
    question: What has a similar item with the same brand and condition sold for?
  phrasing_ops: 8
  slug: monocrawl-vinted-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Walmart API from Monocrawl — 8 operation(s) for walmart.
  name: Monocrawl Walmart API
  phrasing_intents:
  - id: walmart_category
    intent: List products in a Walmart category
    question: What products are in a given Walmart category?
  - id: walmart_offers
    intent: Compare offers for a Walmart product
    question: Which sellers offer a particular Walmart product and at what price?
  - id: walmart_product
    intent: Get a Walmart product's details
    question: What is the title, brand and price of a Walmart product?
  - id: walmart_reviews
    intent: Read reviews of a Walmart product
    question: What do customers say about a Walmart product?
  - id: walmart_rollbacks
    intent: List products on rollback
    question: Which products are currently marked down at Walmart?
  - id: walmart_search
    intent: Search Walmart products
    question: How do I search Walmart for a keyword?
  - id: walmart_seller
    intent: Get a Walmart marketplace seller's details
    question: What are the contact details and address of a Walmart marketplace seller?
  - id: walmart_seller_reviews
    intent: Read reviews of a Walmart seller
    question: What do customers say about a Walmart marketplace seller?
  phrasing_ops: 8
  slug: monocrawl-walmart-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Wayfair API from Monocrawl — 1 operation(s) for wayfair.
  name: Monocrawl Wayfair API
  phrasing_intents:
  - id: wayfair_reviews
    intent: Get Wayfair shopper reviews
    question: What ratings and photos do shoppers give a Wayfair product?
  phrasing_ops: 1
  slug: monocrawl-wayfair-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Web Scraping API from Monocrawl — 16 operation(s) for web scraping.
  name: Monocrawl Web Scraping API
  phrasing_intents:
  - id: web_agent
    intent: Run a browser agent on a page
    question: How do I get a hosted browser to click and type on a page for me?
  - id: web_batch_scrape
    intent: Scrape many URLs in one batch
    question: Can I scrape a list of product pages in one background job?
  - id: web_crawl
    intent: Crawl a site breadth-first
    question: How do I crawl a whole website from one seed URL?
  - id: web_extract
    intent: Extract structured data from a page
    question: Can I get the Open Graph tags and JSON-LD from a page without AI?
  - id: web_jobs
    intent: List async web jobs
    question: Which of my web jobs are still running?
  - id: web_jobs_cancel
    intent: Cancel an async web job
    question: Can I cancel a queued web job and get a refund?
  - id: web_jobs_get
    intent: Get an async web job
    question: What is the result of a web job I started?
  - id: web_map
    intent: Map a site's URLs
    question: Can I discover every URL on a website from its sitemap?
  phrasing_ops: 16
  slug: monocrawl-web-scraping-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The X API from Monocrawl — 16 operation(s) for x.
  name: Monocrawl X API
  phrasing_intents:
  - id: x_community
    intent: Get an X community's details
    question: What are the rules and member count of an X community?
  - id: x_community_tweets
    intent: List recent tweets in an X community
    question: What are the latest tweets inside an X community?
  - id: x_following
    intent: List accounts an X user follows
    question: Which accounts does a given X user follow?
  - id: x_mentions
    intent: List posts mentioning an X account
    question: Which public posts mention a particular X user?
  - id: x_profile
    intent: Get an X account's public profile
    question: What is the bio and follower count of an X user?
  - id: x_profile_full
    intent: Get an X profile with its posts
    question: Can I see an X user's profile along with one page of their posts?
  - id: x_quotes
    intent: List posts that quote a tweet
    question: Which posts quote a given X tweet?
  - id: x_retweeters
    intent: List accounts that reposted a tweet
    question: Who reposted a particular X post?
  phrasing_ops: 16
  slug: monocrawl-x-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Yelp API from Monocrawl — 7 operation(s) for yelp.
  name: Monocrawl Yelp API
  phrasing_intents:
  - id: yelp_business
    intent: Get one Yelp business
    question: How do I look up a single restaurant's details by its Yelp URL?
  - id: yelp_menu
    intent: Get a restaurant's menu
    question: What are the menu items and prices for a restaurant?
  - id: yelp_photos
    intent: Get photos of a restaurant
    question: Can I see pictures of a restaurant's food and drinks?
  - id: yelp_related
    intent: Find businesses recommended alongside one
    question: What other restaurants does the platform recommend next to a given business?
  - id: yelp_reviews
    intent: Get a business's Yelp reviews
    question: What do customers say about a restaurant on Yelp?
  - id: yelp_search
    intent: Search restaurants near a place
    question: How do I find restaurants matching a query near a city?
  - id: yelp_search_suggestions
    intent: Get business suggestions as I type
    question: What restaurants come up as I type a search query near a location?
  phrasing_ops: 7
  slug: monocrawl-yelp-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The YouTube API from Monocrawl — 28 operation(s) for youtube.
  name: Monocrawl YouTube API
  phrasing_intents:
  - id: youtube_channel
    intent: Get a YouTube channel's profile
    question: How many subscribers and videos does a YouTube channel have?
  - id: youtube_channel_playlists
    intent: List a YouTube channel's playlists
    question: What public playlists does a channel own?
  - id: youtube_channel_videos
    intent: List a channel's uploaded videos
    question: What videos has a YouTube channel uploaded?
  - id: youtube_channels
    intent: Look up several YouTube channels at once
    question: Can I fetch profiles for a batch of YouTube channels in one call?
  - id: youtube_community_post
    intent: Get one YouTube community post
    question: How do I read the text and images from a single community post?
  - id: youtube_community_posts
    intent: List a channel's community posts
    question: What has a YouTube channel posted in its community tab?
  - id: youtube_lives
    intent: List a channel's live streams
    question: Which live streams has a YouTube channel had?
  - id: youtube_playlist
    intent: Get a YouTube playlist's metadata
    question: What is the title, description and video count of a playlist?
  phrasing_ops: 28
  slug: monocrawl-youtube-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Zillow API from Monocrawl — 5 operation(s) for zillow.
  name: Monocrawl Zillow API
  phrasing_intents:
  - id: zillow_building
    intent: Get apartment building details and rents
    question: What are the unit rents, beds and area for a Zillow apartment building?
  - id: zillow_locations
    intent: Suggest locations for a property search
    question: Can I get suggested locations when searching for a property?
  - id: zillow_property
    intent: Get a property listing's price and photos
    question: What is the listing price and photos of a Zillow property?
  - id: zillow_search_sale
    intent: Search homes for sale
    question: Which homes are for sale in a city?
  - id: zillow_search_sold
    intent: Search recently sold homes
    question: Which homes sold recently in a city?
  phrasing_ops: 5
  slug: monocrawl-zillow-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Zoopla API from Monocrawl — 12 operation(s) for zoopla.
  name: Monocrawl Zoopla API
  phrasing_intents:
  - id: zoopla_agent
    intent: Get one estate agent branch's details
    question: What does one estate agent branch's page show, like its phone number and website?
  - id: zoopla_agents
    intent: Find letting and sales agents in an area
    question: Which letting agents are busiest in a London borough?
  - id: zoopla_area
    intent: Look up a postcode area's path and kind
    question: What is the house-prices area path for a postcode?
  - id: zoopla_estimates
    intent: Get sale estimates for every address on a street
    question: What is the portal's sale estimate for each house on a street?
  - id: zoopla_locations
    intent: Look up areas by name
    question: Which areas match a town or area name?
  - id: zoopla_property
    intent: Get one property listing's details
    question: What is the price, rooms and tenure of one property listing?
  - id: zoopla_property_history
    intent: Get the sale history of a property
    question: What has a property sold for in the past?
  - id: zoopla_search_rent
    intent: Find homes to rent in an area
    question: What flats to rent are available in a postcode area?
  phrasing_ops: 12
  slug: monocrawl-zoopla-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The Linked In API from Monocrawl — 44 operation(s) for linked in.
  name: Monocrawl Linked In API
  phrasing_intents:
  - id: linkedin_comment_replies
    intent: List replies to a LinkedIn comment
    question: How do I read the replies to a comment on a LinkedIn post?
  - id: linkedin_company
    intent: Get a company's public page
    question: What industry, size and headquarters does a company have on its public page?
  - id: linkedin_company_affiliated_pages
    intent: List a company's affiliated pages
    question: Which showcase and affiliated pages belong to a company?
  - id: linkedin_company_job_count
    intent: Count a company's open jobs
    question: How many open jobs does a company have listed?
  - id: linkedin_company_jobs
    intent: List a company's open jobs
    question: What roles is a company currently hiring for?
  - id: linkedin_company_people
    intent: List a company's employees
    question: Who works at a company, according to its employees' profiles?
  - id: linkedin_company_posts
    intent: List a company's recent posts
    question: What has a company posted on its LinkedIn page recently?
  - id: linkedin_company_profile
    intent: Get a company's enriched record
    question: What is a company's revenue, funding and headcount change over time?
  phrasing_ops: 44
  slug: monocrawl-linked-in-api
- baseURL: https://www.monocrawl.com
  baseurl_source: spec
  description: The truthsocial API from Monocrawl — 3 operation(s) for truthsocial.
  name: Monocrawl Truthsocial API
  phrasing_intents:
  - id: truthsocial_post
    intent: Get a Truth Social post with counts
    question: How many likes and replies did a Truth Social post get?
  - id: truthsocial_posts
    intent: List a Truth Social user's posts
    question: What has a Truth Social user posted recently?
  - id: truthsocial_profile
    intent: Get a Truth Social profile
    question: How many followers does a Truth Social account have?
  phrasing_ops: 3
  slug: monocrawl-truthsocial-api
artifact_total: 91
asyncapis:
- description: ''
  name: Monocrawl Webhooks
  slug: monocrawl-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/monocrawl/mcp/monocrawl-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/monocrawl-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/monocrawl/capabilities/monocrawl-capability-edges.yml
  title: Monocrawl Business Capability Map
  type: CapabilityMap
  url: capabilities/monocrawl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/monocrawl/agentic-access/monocrawl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monocrawl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/monocrawl/plans/monocrawl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monocrawl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/monocrawl/rules/monocrawl-rules.yml
  title: ''
  type: Spectral
  url: rules/monocrawl-rules.yml
- group: design
  href: https://artifacts.apis.io/monocrawl/json-ld/monocrawl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/monocrawl-context.jsonld
- group: design
  href: https://artifacts.apis.io/monocrawl/vocabulary/monocrawl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monocrawl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/monocrawl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/monocrawl/asyncapi/monocrawl-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/monocrawl-webhooks.yml
- group: design
  href: https://artifacts.apis.io/monocrawl/data-model/monocrawl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monocrawl-data-model.yml
- group: design
  href: https://artifacts.apis.io/monocrawl/conventions/monocrawl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monocrawl-conventions.yml
- group: auth
  href: https://artifacts.apis.io/monocrawl/authentication/monocrawl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monocrawl-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.monocrawl.com/docs/versioning.md
- group: design
  href: https://artifacts.apis.io/monocrawl/lifecycle/monocrawl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monocrawl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/monocrawl/errors/monocrawl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monocrawl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/monocrawl/conformance/monocrawl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monocrawl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monocrawl/llms/monocrawl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monocrawl-llms.txt
- group: agent
  href: https://artifacts.apis.io/monocrawl/well-known/monocrawl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monocrawl-well-known.yml
- group: other
  href: https://artifacts.apis.io/monocrawl/hosts/monocrawl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monocrawl-hosts.yml
- group: other
  href: https://artifacts.apis.io/monocrawl/vendors/monocrawl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monocrawl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monocrawl.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.monocrawl.com/dashboard/support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.monocrawl.com/docs/platforms/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monocrawl.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.monocrawl.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.monocrawl.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.monocrawl.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.monocrawl.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.monocrawl.com/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/monocrawl/security/monocrawl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monocrawl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.monocrawl.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.monocrawl.com/docs
- group: commercial
  href: https://artifacts.apis.io/monocrawl/terms/monocrawl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monocrawl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monocrawl/privacy/monocrawl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monocrawl-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/monocrawl/deprecation/monocrawl-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/monocrawl-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/monocrawl/eligibility/monocrawl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monocrawl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/monocrawl/data-license/monocrawl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monocrawl-data-license.yml
created: '2026-10-02'
description: Monocrawl provides a unified REST API that aggregates public social, search and e-commerce data from over 70 platforms, including TikTok, Reddit, YouTube, Instagram, X, LinkedIn, Google, Amazon, eBay, Airbnb and more. It enables developers and AI agents to retrieve posts, products, reviews, profiles, and other public content through a single key and unified schema, supporting use cases like brand monitoring, competitor tracking, review analysis, and AI-driven insights. The service offers free starter credits and tiered pricing for scaling usage.
finops:
- has_sources: true
  method: derived
  name: Monocrawl Finops
  primary_unit: subscription
  service_category: ''
  slug: monocrawl-finops
  template: false
image: https://www.monocrawl.com/images/brand/monocrawl-social-v2.png
json_schemas:
- name: BatchRequest
  property_count: 1
  slug: monocrawl-batch-request
- name: Success
  property_count: 14
  slug: monocrawl-success
jsonld:
- class_count: 4
  name: Monocrawl Context
  property_count: 20
  slug: monocrawl-context
layout: provider
modified: '2026-10-02'
name: Monocrawl
nav: Providers
network: true
overview: 'Monocrawl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 79 APIs, including Airbnb API, Ali Express API, Amazon API, and 76 more. Tagged areas include Company, Data, Social Media, and E-Commerce.


  The Monocrawl catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Monocrawl''s developer surface includes authentication, support, pricing, changelog, getting-started guide, API reference, documentation, and 30 more developer resources.'
plans:
- name: Monocrawl Plans Pricing
  plan_count: 6
  slug: monocrawl-plans-pricing
- name: Monocrawl Price Estimates
  plan_count: 0
  slug: monocrawl-price-estimates
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Monocrawl API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: monocrawl-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.33
  coverage:
    artifact_dirs: 36
    catalog_earned: 61.2
    catalog_earned_first_party: 12.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 13.4
    discoverability: 58.3
    operational_transparency: 11.9
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 79
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monocrawl/monocrawl-2026-10-11T111240.png
security:
- kind: authentication
  name: Monocrawl Authentication
  slug: monocrawl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Monocrawl Domain Security
  slug: monocrawl-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: search-airbnb
  slug: monocrawl-search-airbnb
  url: https://artifacts.apis.io/monocrawl/skills/monocrawl-search-airbnb.md
slug: monocrawl
tags:
- Company
- Data
- Social Media
- E-Commerce
website: https://www.monocrawl.com
---
