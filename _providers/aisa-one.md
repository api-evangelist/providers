---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 617
  human_in_the_loop: 4
  name: aisa-one Agentic Access
  operation_count: 2011
  slug: aisa-one-agentic-access
  summary_line: 2011 operations · 617 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: Programmatic account balance and usage endpoints for cost monitoring and alerting
  name: aisa-one Account & Usage API
  phrasing_intents:
  - id: accountCreditsBalance
    intent: Check my account credit balance
    question: How many credits do I have left on my account?
  - id: accountUsage
    intent: Report my account usage over a time window
    question: How many requests and credits has my account used this week?
  phrasing_ops: 2
  slug: aisa-one-account-usage-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The AgentMail API from aisa-one — 3 operation(s) for agentmail.
  name: aisa-one Agent Mail API
  phrasing_intents:
  - id: get_agentmail_inbox_messages_search
    intent: Search messages in one inbox
    question: How do I find a message in one of my agent mail inboxes by keyword?
  - id: get_agentmail_inbox_threads_search
    intent: Search conversations in one inbox
    question: Can I search the conversations in a single inbox instead of individual messages?
  - id: get_agentmail_threads_search
    intent: Search all conversations across the account
    question: How do I search every conversation across all inboxes in my account?
  phrasing_ops: 3
  slug: aisa-one-agentmail-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The ahrefs API from aisa-one — 2 operation(s) for ahrefs.
  name: aisa-one Ahrefs API
  phrasing_intents:
  - id: get_ahrefs_domain_rating
    intent: Get a domain's authority score
    question: What is the Ahrefs Domain Rating of a website?
  - id: get_ahrefs_site_metrics
    intent: Get a site's traffic and keyword metrics
    question: How many organic and paid keywords does a site have?
  phrasing_ops: 2
  slug: aisa-one-ahrefs-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: Access 50+ LLMs via OpenAI-compatible, Anthropic, and Google Gemini interfaces
  name: aisa-one AI Models API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat response with images and function calling
    question: How do I send a chat message to a Claude model and get a streamed response?
  - id: createMessage
    intent: Send a structured message to a Claude model
    question: How do I send a conversation to a Claude model and get a response back?
  - id: generateContent
    intent: Generate content with a Gemini-compatible model
    question: How do I generate content with a Gemini-compatible AIsa model?
  phrasing_ops: 3
  slug: aisa-one-ai-models-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The Apis API from aisa-one — 13 operation(s) for apis.
  name: aisa-one APIs API
  phrasing_intents:
  - id: get_coingecko_news
    intent: Get crypto news headlines from CoinGecko
    question: What are the latest crypto news headlines from CoinGecko?
  - id: get_exa_apis_v1_exa_agent_runs
    intent: List Exa agent jobs
    question: Which Exa agent jobs have I submitted?
  - id: post_exa_agent_runs
    intent: Submit an Exa agent job
    question: How do I ask an Exa agent to answer a question for me?
  - id: get_exa_agent_run
    intent: Get an Exa agent job
    question: What is the status of one Exa agent job?
  - id: post_exa_apis_v1_exa_agent_runs_jobid_cancel
    intent: Cancel an Exa agent job
    question: Can I cancel an Exa agent job that is still running?
  - id: get_firecrawl_apis_v1_firecrawl_batch_scrape
    intent: List Firecrawl batch scrape jobs
    question: Which Firecrawl batch scrape jobs have I submitted?
  - id: post_firecrawl_batch_scrape
    intent: Submit a batch of Firecrawl web scrapes
    question: How do I scrape many websites in parallel with Firecrawl?
  - id: get_firecrawl_batch_scrape_job
    intent: Get a Firecrawl batch scrape job
    question: What is the status of one Firecrawl batch scrape job?
  phrasing_ops: 17
  slug: aisa-one-apis-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The byteplus API from aisa-one — 8 operation(s) for byteplus.
  name: aisa-one Byteplus API
  phrasing_intents:
  - id: post_byteplus_fetch
    intent: Fetch clean page content from a URL
    question: How do I extract the title and body text from a web page?
  - id: post_byteplus_market_insight_apis_v1_byteplus_mkt_4733a5
    intent: Create a market monitoring task
    question: How do I start monitoring a stock or crypto for price changes?
  - id: post_byteplus_market_insight_apis_v1_byteplus_mkt_66b95c
    intent: Delete a market monitoring task
    question: How do I stop and delete a market monitoring task?
  - id: post_byteplus_market_insight_apis_v1_byteplus_mkt_ccac9b
    intent: Get a market monitoring task
    question: What are the settings of a market monitoring task?
  - id: post_byteplus_market_insight_apis_v1_byteplus_mkt_686783
    intent: Pull articles from a market monitor
    question: How do I pull the articles a market monitor found?
  - id: post_byteplus_market_insight_apis_v1_byteplus_mkt_d69670
    intent: Update a market monitoring task
    question: How do I change the rules of an existing market monitor?
  - id: post_byteplus_market_insight_apis_v1_byteplus_mkt_c66b35
    intent: Enable or pause a market monitor
    question: How do I pause a market monitoring task?
  - id: post_byteplus_web_search
    intent: Search the web for a query
    question: How do I run a real-time web search for a keyword?
  phrasing_ops: 8
  slug: aisa-one-byteplus-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The cnpja API from aisa-one — 1 operation(s) for cnpja.
  name: aisa-one Cnpja API
  phrasing_intents:
  - id: get_cnpja_office_lookup
    intent: Look up a Brazilian company office by CNPJ
    question: How do I find the registered name and address of a Brazilian company office from its CNPJ?
  phrasing_ops: 1
  slug: aisa-one-cnpja-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The company-data API from aisa-one — 1 operation(s) for company-data.
  name: aisa-one Company Data API
  phrasing_intents:
  - id: get_akta_company_enrichment
    intent: Enrich a company profile by section
    question: How do I get firmographics and financial estimates for a company?
  phrasing_ops: 1
  slug: aisa-one-company-data-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The default API from aisa-one — 848 operation(s) for default.
  name: aisa-one Default API
  slug: aisa-one-default-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The duffel API from aisa-one — 15 operation(s) for duffel.
  name: aisa-one Duffel API
  phrasing_intents:
  - id: post_duffel_offer_requests_create
    intent: Search flights
    question: How do I search for flights by slices and passengers?
  - id: get_duffel_offer_requests_list
    intent: List flight searches
    question: Which flight searches have I run?
  - id: get_duffel_offer_request
    intent: Get a flight search
    question: What did a particular flight search return?
  - id: get_duffel_offers_list
    intent: List flight offers
    question: Which flight offers exist across my searches?
  - id: get_duffel_offer
    intent: Refresh a flight offer
    question: What is the authoritative price of a flight offer right now?
  - id: post_duffel_order_cancellations_create
    intent: Get a flight cancellation quote
    question: How much will I get back if I cancel a flight order?
  - id: get_duffel_order_cancellation
    intent: Get a flight cancellation quote
    question: What does a flight cancellation quote look like?
  - id: post_duffel_order_cancellation_confirm
    intent: Confirm a flight cancellation
    question: How do I confirm a flight cancellation quote?
  phrasing_ops: 15
  slug: aisa-one-duffel-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The duffel-stays API from aisa-one — 10 operation(s) for duffel-stays.
  name: aisa-one Duffel Stays API
  phrasing_intents:
  - id: post_duffel_stays_apis_v1_duffel_stays_bookings_create
    intent: Book a hotel stay
    question: How do I book a hotel stay through Duffel Stays?
  - id: get_duffel_stays_apis_v1_duffel_stays_bookings_list
    intent: List stay bookings
    question: Which hotel stays have I booked?
  - id: get_duffel_stays_apis_v1_duffel_stays_bookings_id
    intent: Get a stay booking
    question: What are the details of one hotel stay booking?
  - id: post_duffel_stays_apis_v1_duffel_stays_bookings_i_b0bf64
    intent: Cancel a stay booking
    question: How do I cancel a hotel stay I booked?
  - id: get_duffel_stays_apis_v1_duffel_stays_loyalty_pro_d3855f
    intent: List hotel loyalty programmes
    question: Which hotel loyalty programmes can I join?
  - id: post_duffel_stays_apis_v1_duffel_stays_quotes_create
    intent: Get a stay quote
    question: How do I get a price quote for a hotel stay?
  - id: get_duffel_stays_apis_v1_duffel_stays_quotes_id
    intent: Get a stay quote
    question: What price did a stay quote come back with?
  - id: get_duffel_stays_apis_v1_duffel_stays_search_results_id
    intent: Get a stay search result
    question: What did a hotel stay search return?
  phrasing_ops: 10
  slug: aisa-one-duffel-stays-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The firecrawl API from aisa-one — 4 operation(s) for firecrawl.
  name: aisa-one Firecrawl API
  phrasing_intents:
  - id: post_firecrawl_map
    intent: Map a website's structure
    question: How do I get a map of a website's structure and links?
  - id: post_firecrawl_parse
    intent: Parse a scraped file
    question: How do I turn a scraped file into structured data?
  - id: post_firecrawl_scrape
    intent: Scrape a website
    question: How do I scrape a website through a proxy?
  - id: post_firecrawl_search
    intent: Search scraped data
    question: How do I search scraped data for a query?
  phrasing_ops: 4
  slug: aisa-one-firecrawl-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The foreplay API from aisa-one — 4 operation(s) for foreplay.
  name: aisa-one Foreplay API
  phrasing_intents:
  - id: get_brands_analytics
    intent: Get a brand's ad analytics over time
    question: How has a brand's running ads and creative velocity changed day by day?
  - id: get_ads_by_brand_ids
    intent: Get a brand's ads
    question: What ads does a particular brand run?
  - id: get_brands_by_domain
    intent: Find brands advertising from a domain
    question: Which brands advertise on a given website?
  - id: search_discovery_ads
    intent: Search the ad index for discovery ads
    question: Can I search the ad index with a text query?
  phrasing_ops: 4
  slug: aisa-one-foreplay-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The Four API from aisa-one — 4 operation(s) for four.
  name: aisa-one Four API
  phrasing_intents:
  - id: get_financial_analyst_estimates
    intent: Get analyst estimates for a stock
    question: What are the analyst estimates for a given stock?
  - id: get_financial_financials_balance_sheets
    intent: Get a company's balance sheets
    question: Where can I get a company's balance sheets?
  - id: get_financial_financials_cash_flow_statements
    intent: Get a company's cash flow statements
    question: What cash flow statements are available for a company?
  - id: get_financial_financials_income_statements
    intent: Get a company's income statements
    question: Where can I get a company's income statements?
  phrasing_ops: 4
  slug: aisa-one-four-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The group1000 API from aisa-one — 1 operation(s) for group1000.
  name: aisa-one Group1000 API
  phrasing_intents:
  - id: get_youtube_search
    intent: Search YouTube videos, channels and playlists
    question: How do I find videos on a topic on YouTube?
  phrasing_ops: 1
  slug: aisa-one-group1000-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The group1500 API from aisa-one — 5 operation(s) for group1500.
  name: aisa-one Group1500 API
  phrasing_intents:
  - id: get_twitter_list_tweets_timeline
    intent: Get the tweet feed of an X List
    question: How do I see what's being posted in a hand-curated X List?
  - id: get_twitter_tweet_replies_v2
    intent: Get replies to a tweet
    question: Can I sort a tweet's replies by likes instead of relevance?
  - id: get_twitter_user_last_tweets
    intent: Get a user's most recent tweets
    question: How do I see the latest tweets from a user when I only have their @handle?
  - id: get_twitter_user_mentions
    intent: Get tweets that mention a user
    question: How do I monitor brand mentions of a @handle?
  - id: get_twitter_user_tweet_timeline
    intent: Get a user's own tweets
    question: How do I read the tweets a user posts in their own profile order?
  phrasing_ops: 5
  slug: aisa-one-group1500-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The group15000 API from aisa-one — 2 operation(s) for group15000.
  name: aisa-one Group15000 API
  phrasing_intents:
  - id: get_twitter_user_followers
    intent: List who follows a Twitter user
    question: Who is following a given X user, newest first?
  - id: get_twitter_user_followings
    intent: List who a Twitter user follows
    question: Which accounts does a given X user follow?
  phrasing_ops: 2
  slug: aisa-one-group15000-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The group180 API from aisa-one — 4 operation(s) for group180.
  name: aisa-one Group180 API
  phrasing_intents:
  - id: get_twitter_user_batch_info_by_ids
    intent: Look up several Twitter users by ID
    question: How do I get the profile info of a batch of Twitter users from their IDs?
  - id: get_twitter_user_info
    intent: Look up a Twitter user by handle
    question: How do I find out who a Twitter account belongs to from its @handle?
  - id: get_twitter_user_verified_followers
    intent: List verified followers of a Twitter user
    question: Which verified accounts follow a given X user?
  - id: get_twitter_user_about
    intent: Get extended profile details for a Twitter user
    question: Where can I see a Twitter user's country and username change history?
  phrasing_ops: 4
  slug: aisa-one-group180-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The group2700 API from aisa-one — 1 operation(s) for group2700.
  name: aisa-one Group2700 API
  phrasing_intents:
  - id: get_twitter_tweet_thread_context
    intent: Reconstruct the conversation around a tweet
    question: How do I get the parent thread of a reply so I can understand its context?
  phrasing_ops: 1
  slug: aisa-one-group2700-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The group500 API from aisa-one — 2 operation(s) for group500.
  name: aisa-one Group500 API
  phrasing_intents:
  - id: get_twitter_user_check_follow_relationship
    intent: Check whether two X users follow each other
    question: Does one X user follow another, and vice versa?
  - id: get_twitter_user_search
    intent: Search X user accounts by keyword
    question: How do I find an X account by company name or topic?
  phrasing_ops: 2
  slug: aisa-one-group500-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The group900 API from aisa-one — 14 operation(s) for group900.
  name: aisa-one Group900 API
  phrasing_intents:
  - id: get_twitter_article
    intent: Read the full text of an X Article
    question: How do I get the full text of a long-form post that a tweet links to?
  - id: get_twitter_community_tweets_all
    intent: Search all communities by keyword
    question: How do I find topic-specific discussion across every X Community?
  - id: get_twitter_community_info
    intent: Get an X Community's metadata
    question: What is the name, description and member count of an X Community?
  - id: get_twitter_community_members
    intent: List members of an X Community
    question: Who are the members of a topic-specific X Community?
  - id: get_twitter_community_moderators
    intent: List an X Community's moderators
    question: Who are the moderators of an X Community?
  - id: get_twitter_community_tweets
    intent: Read posts in one X Community
    question: What are members actually discussing in a specific X Community?
  - id: get_twitter_list_followers
    intent: List subscribers of an X List
    question: Who subscribes to a curated X List?
  - id: get_twitter_list_members
    intent: List accounts in an X List
    question: Which accounts are included in a curated X List?
  phrasing_ops: 14
  slug: aisa-one-group900-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: Generate and edit images using AI models
  name: aisa-one Image Generation API
  phrasing_intents:
  - id: createImageGeneration
    intent: Generate an image from a prompt
    question: How do I generate an image with a text prompt?
  phrasing_ops: 1
  slug: aisa-one-image-generation-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The list-generation API from aisa-one — 2 operation(s) for list-generation.
  name: aisa-one List Generation API
  phrasing_intents:
  - id: post_akta_filter_builder
    intent: Convert a company search description into filters
    question: How do I turn a natural-language description of target companies into structured filters?
  - id: post_akta_list_generate
    intent: Generate a targeted company list
    question: How do I build a list of companies matching a natural-language query?
  phrasing_ops: 2
  slug: aisa-one-list-generation-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The One API from aisa-one — 4 operation(s) for one.
  name: aisa-one One API
  phrasing_intents:
  - id: post_financial_financials_search_line_items
    intent: Search financial line items across statements
    question: How do I pull a specific line item like revenue or net income for several stocks?
  - id: post_financial_financials_search_screener
    intent: Screen stocks by financial metrics
    question: How do I find stocks with a high P/E ratio and strong cash flow?
  - id: get_financial_prices
    intent: Get historical stock prices
    question: How do I get end-of-day prices for a stock over a date range?
  - id: get_financial_prices_snapshot
    intent: Get a real-time stock price snapshot
    question: What is the current price and day change for a stock?
  phrasing_ops: 4
  slug: aisa-one-one-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The openmeteo API from aisa-one — 12 operation(s) for openmeteo.
  name: aisa-one Openmeteo API
  phrasing_intents:
  - id: get_openmeteo_air_quality
    intent: Get air quality for a location
    question: What is the current air quality like for a city or address?
  - id: get_openmeteo_archive
    intent: Get historical weather for a location
    question: How do I get past weather for a farm from Open-Meteo?
  - id: get_openmeteo_climate
    intent: Get climate model projections for a location
    question: What does climate model data project for a location in the future?
  - id: get_openmeteo_elevation
    intent: Get terrain elevation for coordinates
    question: How high is a given location above sea level?
  - id: get_openmeteo_ensemble
    intent: Get an ensemble weather forecast
    question: Can I get an ensemble forecast of weather for a location?
  - id: get_openmeteo_flood
    intent: Get river flood forecasts for a location
    question: Is there a flood forecast for a river location?
  - id: get_openmeteo_forecast
    intent: Get a 16-day weather forecast
    question: What does the weather forecast look like for the next 16 days?
  - id: get_openmeteo_geocoding
    intent: Geocode a location name to coordinates
    question: How do I turn a city name into latitude and longitude?
  phrasing_ops: 12
  slug: aisa-one-openmeteo-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The Other API from aisa-one — 2 operation(s) for other.
  name: aisa-one Other API
  phrasing_intents:
  - id: createEmbedding
    intent: Create embedding vectors for text
    question: How do I turn a search query into a vector embedding?
  - id: createRerank
    intent: Rerank documents against a query
    question: How do I rank a list of documents by relevance to a query?
  phrasing_ops: 2
  slug: aisa-one-other-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The oxylabs API from aisa-one — 1 operation(s) for oxylabs.
  name: aisa-one Oxylabs API
  phrasing_intents:
  - id: post_oxylabs_ai_search
    intent: Search the web with AI overviews
    question: Can I get Google AI overviews instead of regular search results?
  phrasing_ops: 1
  slug: aisa-one-oxylabs-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The search API from aisa-one — 2 operation(s) for search.
  name: aisa-one Search API
  phrasing_intents:
  - id: any_search_apis_v1_search_full
    intent: Search the web and return full text
    question: How do I search the web and get the full text of articles?
  - id: any_search_apis_v1_search_smart
    intent: Search the web with smart abstracts
    question: Can I get a smart abstract of a web page instead of the full text?
  phrasing_ops: 2
  slug: aisa-one-search-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The semrush API from aisa-one — 20 operation(s) for semrush.
  name: aisa-one Semrush API
  phrasing_intents:
  - id: get_semrush_backlink_anchors
    intent: Get anchor text for backlinks
    question: What anchor text do backlinks to a site use?
  - id: get_semrush_backlink_competitors
    intent: Find sites linking to a domain
    question: Which sites are linking to a domain?
  - id: get_semrush_backlinks
    intent: List backlinks to a site
    question: What backlinks point to a domain?
  - id: get_semrush_backlinks_overview
    intent: Summarize a site's backlink profile
    question: How many backlinks does a domain have?
  - id: get_semrush_broad_match_keywords
    intent: Find broad-match keywords for a phrase
    question: What broad-match keywords match a phrase?
  - id: get_semrush_organic_competitors
    intent: Find organic competitors for a domain
    question: Which sites rank for the same keywords as a domain?
  - id: get_semrush_domain_organic_keywords
    intent: List a domain's organic keywords
    question: What keywords does a domain rank for organically?
  - id: get_semrush_domain_overview
    intent: Summarize a domain's SEO profile
    question: How strong is a domain's overall SEO profile?
  phrasing_ops: 20
  slug: aisa-one-semrush-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The sonar API from aisa-one — 4 operation(s) for sonar.
  name: aisa-one Sonar API
  phrasing_intents:
  - id: post_perplexity_sonar
    intent: Ask a quick factual question with citations
    question: How do I get a short answer to a single factual question with web citations?
  - id: post_perplexity_sonar_deep_research
    intent: Commission a long research report
    question: How do I get a long report written from many searches?
  - id: post_perplexity_sonar_pro
    intent: Answer a multi-part question with citations
    question: How do I get a written answer to a question that needs several searches?
  - id: post_perplexity_sonar_reasoning_pro
    intent: Work through a reasoning question step by step
    question: How do I get a step-by-step answer to a comparison or causation question?
  phrasing_ops: 4
  slug: aisa-one-sonar-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The supporting API from aisa-one — 3 operation(s) for supporting.
  name: aisa-one Supporting API
  phrasing_intents:
  - id: get_akta_company_search
    intent: Find a company by name or website
    question: How do I look up a company's UUID and website from its name?
  - id: get_akta_industry_search
    intent: Search an industry by keyword
    question: How do I turn a free-text industry description into ranked industry codes?
  - id: get_akta_request_status
    intent: Check an async request's status
    question: How do I check whether a background company addition request finished?
  phrasing_ops: 3
  slug: aisa-one-supporting-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The Ten API from aisa-one — 1 operation(s) for ten.
  name: aisa-one Ten API
  phrasing_intents:
  - id: get_financial_financials
    intent: Get a company's financial statements
    question: Can I pull a company's income statement and balance sheet for a given period?
  phrasing_ops: 1
  slug: aisa-one-ten-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.bilibili API from aisa-one — 83 operation(s) for tikhub.bilibili.
  name: aisa-one Tikhub.bilibili API
  phrasing_intents:
  - id: get_tikhub_bilibili_app_fetch_bangumi_tab
    intent: Get Bilibili's anime recommendations
    question: What anime recommendations does Bilibili show on its app?
  - id: get_tikhub_bilibili_app_fetch_cinema_tab
    intent: Get Bilibili's movie and TV recommendations
    question: What movies and TV shows does Bilibili recommend?
  - id: get_tikhub_bilibili_app_fetch_home_feed
    intent: Get Bilibili's home feed of recommended videos
    question: What recommended videos does Bilibili show on its home feed?
  - id: get_tikhub_bilibili_app_fetch_one_video
    intent: Get data for one Bilibili video
    question: How do I get the data for a single Bilibili video?
  - id: get_tikhub_bilibili_app_fetch_popular_feed
    intent: Get Bilibili's popular videos feed
    question: What are the most popular videos on Bilibili right now?
  - id: get_tikhub_bilibili_app_fetch_reply_detail
    intent: Get replies to a Bilibili comment
    question: How do I read the replies under a Bilibili comment?
  - id: get_tikhub_bilibili_app_fetch_search_all
    intent: Search Bilibili for everything
    question: How do I search Bilibili and get all result types back?
  - id: get_tikhub_bilibili_app_fetch_search_by_type
    intent: Search Bilibili by content type
    question: How do I search Bilibili for videos, anime or live streams separately?
  phrasing_ops: 83
  slug: aisa-one-tikhub-bilibili-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.douyin API from aisa-one — 298 operation(s) for tikhub.douyin.
  name: aisa-one Tikhub.douyin API
  slug: aisa-one-tikhub-douyin-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.hybrid API from aisa-one — 1 operation(s) for tikhub.hybrid.
  name: aisa-one Tikhub.hybrid API
  phrasing_intents:
  - id: get_tikhub_hybrid_video_data
    intent: Parse a Douyin or TikTok video
    question: How do I get the data behind a Douyin or TikTok video from its share link?
  phrasing_ops: 1
  slug: aisa-one-tikhub-hybrid-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.instagram API from aisa-one — 70 operation(s) for tikhub.instagram.
  name: aisa-one Tikhub.instagram API
  phrasing_intents:
  - id: get_tikhub_instagram_v1_fetch_cities
    intent: List Instagram cities in a country
    question: Which Instagram cities are available in a given country?
  - id: get_tikhub_instagram_v1_fetch_explore_sections
    intent: List Instagram Explore sections
    question: What sections make up the Instagram Explore page?
  - id: get_tikhub_instagram_v1_fetch_location_info
    intent: Get Instagram location details
    question: How do I get the address and coordinates of an Instagram location?
  - id: get_tikhub_instagram_v1_fetch_locations
    intent: List Instagram locations in a city
    question: Which Instagram locations are in a particular city?
  - id: get_tikhub_instagram_v1_fetch_post_by_id
    intent: Get an Instagram post by ID
    question: How do I fetch the media, likes and comments of one Instagram post?
  - id: get_tikhub_instagram_v1_fetch_post_by_url
    intent: Get an Instagram post from its URL
    question: Can I fetch an Instagram post's details from its URL?
  - id: get_tikhub_instagram_v1_fetch_related_profiles
    intent: Get Instagram user recommendations
    question: Who are Instagram's recommended similar users for a given profile?
  - id: get_tikhub_instagram_v1_fetch_search
    intent: Search Instagram users, hashtags or places
    question: How do I search Instagram for users, hashtags or places?
  phrasing_ops: 70
  slug: aisa-one-tikhub-instagram-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.kuaishou API from aisa-one — 36 operation(s) for tikhub.kuaishou.
  name: aisa-one Tikhub.kuaishou API
  phrasing_intents:
  - id: get_tikhub_kuaishou_app_fetch_brand_top_list
    intent: Get Kuaishou brand rankings by category
    question: Which Kuaishou brands rank highest in a given category?
  - id: get_tikhub_kuaishou_app_fetch_hot_board_categories
    intent: List Kuaishou's hot content categories
    question: What hot content categories does Kuaishou have?
  - id: get_tikhub_kuaishou_app_fetch_hot_board_detail
    intent: Get a hot board's detail
    question: What is the detail behind a Kuaishou hot board?
  - id: get_tikhub_kuaishou_app_fetch_hot_search_person
    intent: Get Kuaishou's hot search person board
    question: Who is trending in Kuaishou's search results?
  - id: get_tikhub_kuaishou_app_fetch_live_top_list
    intent: Get Kuaishou live-stream rankings by category
    question: Which live streams rank highest on Kuaishou?
  - id: get_tikhub_kuaishou_app_fetch_music_ranking
    intent: Get Kuaishou music rankings
    question: What songs are trending on Kuaishou?
  - id: get_tikhub_kuaishou_app_fetch_one_user_v2
    intent: Fetch a Kuaishou user's profile (V2)
    question: Can I get a Kuaishou user's profile using either their user ID or eid?
  - id: get_tikhub_kuaishou_app_fetch_one_video
    intent: Fetch a Kuaishou video by photo ID
    question: Can I fetch a single Kuaishou video from its photo ID?
  phrasing_ops: 36
  slug: aisa-one-tikhub-kuaishou-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.lemon8 API from aisa-one — 16 operation(s) for tikhub.lemon8.
  name: aisa-one Tikhub.lemon8 API
  phrasing_intents:
  - id: get_tikhub_lemon8_app_fetch_discover_banners
    intent: Get Lemon8 discover page banners
    question: What banners appear on Lemon8's discover page?
  - id: get_tikhub_lemon8_app_fetch_discover_tab
    intent: Get Lemon8 discover page content
    question: What is the main content of Lemon8's discover page?
  - id: get_tikhub_lemon8_app_fetch_discover_tab_information_tabs
    intent: Get Lemon8 Editor's Picks
    question: What Editor's Picks are featured on Lemon8's discover page?
  - id: get_tikhub_lemon8_app_fetch_hot_search_keywords
    intent: Get Lemon8's hot search keywords
    question: What are the trending search keywords on Lemon8 right now?
  - id: get_tikhub_lemon8_app_fetch_post_comment_list
    intent: Get comments on a Lemon8 post
    question: How do I read the comments on a Lemon8 post?
  - id: get_tikhub_lemon8_app_fetch_post_detail
    intent: Get details of a Lemon8 post
    question: How do I get the full details of a Lemon8 post?
  - id: get_tikhub_lemon8_app_fetch_search
    intent: Search Lemon8 content
    question: How do I search Lemon8 for a keyword?
  - id: get_tikhub_lemon8_app_fetch_topic_info
    intent: Get information about a Lemon8 topic
    question: How do I get the details of a Lemon8 topic?
  phrasing_ops: 16
  slug: aisa-one-tikhub-lemon8-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.linkedin API from aisa-one — 8 operation(s) for tikhub.linkedin.
  name: aisa-one Tikhub.linkedin API
  phrasing_intents:
  - id: get_tikhub_linkedin_web_v2_get_company_posts
    intent: Get a company's LinkedIn posts
    question: How do I pull the latest posts from a company's LinkedIn page?
  - id: get_tikhub_linkedin_web_v2_get_company_profile
    intent: Get a company's public profile
    question: What size, industry and headquarters does a company have on LinkedIn?
  - id: get_tikhub_linkedin_web_v2_get_job_detail
    intent: Get a job posting's details
    question: What does a specific LinkedIn job posting say about the role and company?
  - id: get_tikhub_linkedin_web_v2_get_post_comments
    intent: Get comments on a LinkedIn post
    question: How do I read the comments on a LinkedIn post?
  - id: get_tikhub_linkedin_web_v2_get_post_detail
    intent: Get a LinkedIn post or article
    question: What does a particular LinkedIn post or Pulse article say, and who wrote it?
  - id: get_tikhub_linkedin_web_v2_get_user_posts
    intent: Get a member's posts or comments
    question: How do I see what a LinkedIn member has posted, commented or reacted to?
  - id: get_tikhub_linkedin_web_v2_get_user_profile
    intent: Get a LinkedIn member's public profile
    question: What are the current company, location and about summary of a LinkedIn member?
  - id: get_tikhub_linkedin_web_v2_search_jobs
    intent: Search LinkedIn jobs
    question: How do I find jobs matching a keyword and location?
  phrasing_ops: 8
  slug: aisa-one-tikhub-linkedin-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.pipixia API from aisa-one — 17 operation(s) for tikhub.pipixia.
  name: aisa-one Tikhub.pipixia API
  phrasing_intents:
  - id: get_tikhub_pipixia_app_fetch_hashtag_detail
    intent: Get a hashtag's details
    question: What does a particular hashtag on Pipixia cover?
  - id: get_tikhub_pipixia_app_fetch_hashtag_post_list
    intent: List posts under a hashtag
    question: Which videos are trending under a hashtag?
  - id: get_tikhub_pipixia_app_fetch_home_feed
    intent: Get the Pipixia home feed
    question: What's trending on the Pipixia home feed?
  - id: get_tikhub_pipixia_app_fetch_home_short_drama_feed
    intent: Get the short drama feed
    question: Where are the short drama videos on Pipixia?
  - id: get_tikhub_pipixia_app_fetch_hot_search_board_detail
    intent: Get a hot search board's details
    question: What's on a particular hot search board?
  - id: get_tikhub_pipixia_app_fetch_hot_search_board_list
    intent: List trending search boards
    question: What hot search boards are trending right now?
  - id: get_tikhub_pipixia_app_fetch_hot_search_words
    intent: Get trending search words
    question: What are people searching for on Pipixia right now?
  - id: get_tikhub_pipixia_app_fetch_increase_post_view_count
    intent: Increase a post's view count
    question: Can I boost the view count of a video?
  phrasing_ops: 17
  slug: aisa-one-tikhub-pipixia-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.reddit API from aisa-one — 28 operation(s) for tikhub.reddit.
  name: aisa-one Tikhub.reddit API
  phrasing_intents:
  - id: get_tikhub_reddit_app_check_subreddit_muted
    intent: Check whether a subreddit is muted
    question: Is a particular subreddit muted on my Reddit app account?
  - id: get_tikhub_reddit_app_fetch_comment_replies
    intent: Fetch replies under a Reddit comment
    question: How do I read the replies to a comment on the Reddit app?
  - id: get_tikhub_reddit_app_fetch_community_highlights
    intent: Get a subreddit's featured highlights
    question: What are the featured posts and announcements in a subreddit?
  - id: get_tikhub_reddit_app_fetch_dynamic_search
    intent: Search Reddit posts, communities and users
    question: Can I find popular Reddit posts about a given topic in a language I understand?
  - id: get_tikhub_reddit_app_fetch_explore_feed
    intent: Get the Reddit Explore feed
    question: What communities and topics does the Reddit Explore tab recommend?
  - id: get_tikhub_reddit_app_fetch_games_feed
    intent: Get gaming-related content on Reddit
    question: What's trending in gaming communities on Reddit?
  - id: get_tikhub_reddit_app_fetch_generated_comments
    intent: Get lightweight info for generated comments
    question: How do I get the score and author of comments from the Reddit Answers card?
  - id: get_tikhub_reddit_app_fetch_generated_posts
    intent: Get lightweight info for generated posts
    question: What's the title, score and author of posts from the Reddit Answers card?
  phrasing_ops: 28
  slug: aisa-one-tikhub-reddit-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.telegram API from aisa-one — 7 operation(s) for tikhub.telegram.
  name: aisa-one Tikhub.telegram API
  phrasing_intents:
  - id: get_tikhub_telegram_web_batch_channel_info
    intent: Look up info for many channels at once
    question: Can I fetch the title, description and subscriber count of several public Telegram channels in one request?
  - id: get_tikhub_telegram_web_fetch_channel_info
    intent: Get public info for one channel
    question: What is the subscriber count and verified badge of a public Telegram channel?
  - id: get_tikhub_telegram_web_fetch_channel_posts
    intent: Read recent posts from a channel
    question: How do I read the latest posts from a public Telegram channel?
  - id: get_tikhub_telegram_web_fetch_channel_search
    intent: Search a channel's posts by keyword
    question: How do I search a Telegram channel's posts for a keyword?
  - id: get_tikhub_telegram_web_fetch_post_comments
    intent: Read comments on a channel post
    question: How do I read the comments on a Telegram channel post?
  - id: get_tikhub_telegram_web_fetch_post_detail
    intent: Get one channel post
    question: How do I read the full text, media and reactions of a single Telegram post?
  - id: get_tikhub_telegram_web_fetch_similar_channels
    intent: Find similar channels
    question: What similar channels does Telegram recommend for a given channel?
  phrasing_ops: 7
  slug: aisa-one-tikhub-telegram-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.threads API from aisa-one — 8 operation(s) for tikhub.threads.
  name: aisa-one Tikhub.threads API
  phrasing_intents:
  - id: get_tikhub_threads_web_fetch_post_comments
    intent: Get the comments on a Threads post
    question: How do I read every comment on a Threads post in one call?
  - id: get_tikhub_threads_web_fetch_post_detail
    intent: Get the details of a Threads post
    question: What text and author does a Threads post contain?
  - id: get_tikhub_threads_web_fetch_user_info
    intent: Get a Threads user by username
    question: How do I look up a Threads user's profile from their username?
  - id: get_tikhub_threads_web_fetch_user_info_by_id
    intent: Get information for a Threads user
    question: Can I look up a Threads user's profile by their user ID?
  - id: get_tikhub_threads_web_fetch_user_posts
    intent: Get a Threads user's posts
    question: How do I get all the posts a Threads user has published?
  - id: get_tikhub_threads_web_fetch_user_replies
    intent: Get a Threads user's replies
    question: Which replies has a Threads user posted?
  - id: get_tikhub_threads_web_fetch_user_reposts
    intent: Get a Threads user's reposts
    question: What posts has a Threads user reposted?
  - id: get_tikhub_threads_web_search_profiles
    intent: Search Threads user profiles
    question: How do I find Threads users by keyword?
  phrasing_ops: 8
  slug: aisa-one-tikhub-threads-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.tiktok API from aisa-one — 152 operation(s) for tikhub.tiktok.
  name: aisa-one Tikhub.tiktok API
  slug: aisa-one-tikhub-tiktok-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.toutiao API from aisa-one — 7 operation(s) for tikhub.toutiao.
  name: aisa-one Tikhub.toutiao API
  phrasing_intents:
  - id: get_tikhub_toutiao_app_get_article_info
    intent: Get a Toutiao article post
    question: How do I get the title and author of a Toutiao article post?
  - id: get_tikhub_toutiao_app_get_comments
    intent: Get comments on a Toutiao article
    question: How do I read the comments on a Toutiao article?
  - id: get_tikhub_toutiao_app_get_user_id
    intent: Get a user's ID from their profile
    question: How do I get a user's ID from their Toutiao profile URL?
  - id: get_tikhub_toutiao_app_get_user_info
    intent: Get information about a Toutiao user
    question: How do I get the name and bio of a Toutiao user?
  - id: get_tikhub_toutiao_app_get_video_info
    intent: Get a Toutiao video post
    question: How do I get the title and duration of a Toutiao video?
  - id: get_tikhub_toutiao_web_get_article_info
    intent: Get a web article post
    question: How do I get a web article post by its aweme ID?
  - id: get_tikhub_toutiao_web_get_video_info
    intent: Get a web video post
    question: How do I get a web video post by its aweme ID?
  phrasing_ops: 7
  slug: aisa-one-tikhub-toutiao-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.twitter API from aisa-one — 25 operation(s) for tikhub.twitter.
  name: aisa-one Tikhub.twitter API
  phrasing_intents:
  - id: get_tikhub_twitter_web_fetch_check_follow
    intent: Check whether one user follows another
    question: Does Elon Musk follow NASA on X?
  - id: get_tikhub_twitter_web_fetch_check_retweet
    intent: Check whether a user retweeted a tweet
    question: Has Elon Musk retweeted a particular tweet?
  - id: get_tikhub_twitter_web_fetch_community_info
    intent: Get information about a community
    question: What are the rules and member count of a community?
  - id: get_tikhub_twitter_web_fetch_community_members
    intent: List members of a community
    question: Who are the members of a community?
  - id: get_tikhub_twitter_web_fetch_community_timeline
    intent: Get a community's timeline
    question: What is happening in a community right now?
  - id: get_tikhub_twitter_web_fetch_latest_post_comments
    intent: Get comments on a tweet
    question: What are the latest comments on a tweet?
  - id: get_tikhub_twitter_web_fetch_list_followers
    intent: Get the followers of a list
    question: Who follows a particular X list?
  - id: get_tikhub_twitter_web_fetch_list_members
    intent: Get the members of a list
    question: Who is on a particular X list?
  phrasing_ops: 25
  slug: aisa-one-tikhub-twitter-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.wechat_channels API from aisa-one — 12 operation(s) for tikhub.wechat_channels.
  name: aisa-one Tikhub.wechat Channels API
  phrasing_intents:
  - id: post_tikhub_wechat_channels_v2_fetch_channel_id_to_username
    intent: Resolve a WeChat Channels short ID to a username
    question: How do I turn a sph short ID into a v2_...@finder username?
  - id: post_tikhub_wechat_channels_v2_fetch_channel_info
    intent: Get a WeChat Channels account's verification info
    question: What verification documents are required for a WeChat Channels account?
  - id: post_tikhub_wechat_channels_v2_fetch_collection_videos
    intent: List the videos in a WeChat Channels collection
    question: How do I download the videos inside a WeChat Channels collection?
  - id: post_tikhub_wechat_channels_v2_fetch_live_detail
    intent: Get live-room details for a WeChat Channels live
    question: How many viewers are in a WeChat Channels live room right now?
  - id: post_tikhub_wechat_channels_v2_fetch_live_history
    intent: List the live replays of a WeChat Channels account
    question: Where are the replays of a WeChat Channels live?
  - id: post_tikhub_wechat_channels_v2_fetch_search_channel_videos
    intent: Search a WeChat Channels account's videos by keyword
    question: How do I search a WeChat Channels account's videos for a keyword?
  - id: post_tikhub_wechat_channels_v2_fetch_user_collections
    intent: List the collections on a WeChat Channels account
    question: What collections are on a WeChat Channels account's homepage?
  - id: post_tikhub_wechat_channels_v2_fetch_user_profile
    intent: Get a WeChat Channels account's profile and stats
    question: How many followers and likes does a WeChat Channels account have?
  phrasing_ops: 12
  slug: aisa-one-tikhub-wechat-channels-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.wechat_mp API from aisa-one — 11 operation(s) for tikhub.wechat_mp.
  name: aisa-one Tikhub.wechat Mp API
  phrasing_intents:
  - id: post_tikhub_wechat_mp_v2_fetch_account_articles
    intent: List an official account's historical posts
    question: How do I pull the older posts from a WeChat official account?
  - id: post_tikhub_wechat_mp_v2_fetch_account_profile
    intent: Get an official account's profile
    question: What is the nickname, region and verification type of a WeChat official account?
  - id: post_tikhub_wechat_mp_v2_fetch_account_services
    intent: Get an official account's custom menu
    question: What custom menu items does a WeChat official account offer?
  - id: post_tikhub_wechat_mp_v2_fetch_article_ad
    intent: Get ad slots embedded in an article
    question: Does a given WeChat article contain embedded ads?
  - id: post_tikhub_wechat_mp_v2_fetch_article_comments
    intent: Get comments on a WeChat article
    question: How do I read the comments on a WeChat article?
  - id: post_tikhub_wechat_mp_v2_fetch_article_detail
    intent: Get the body of a WeChat article
    question: How do I read the full text of a WeChat article?
  - id: post_tikhub_wechat_mp_v2_fetch_article_detail_h5
    intent: Get a WeChat article via the H5 channel
    question: Is there a more reliable way to fetch a WeChat article body?
  - id: post_tikhub_wechat_mp_v2_fetch_article_stats
    intent: Get interaction metrics for a WeChat article
    question: How many reads, likes and shares did a WeChat article get?
  phrasing_ops: 11
  slug: aisa-one-tikhub-wechat-mp-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.wechat_search API from aisa-one — 2 operation(s) for tikhub.wechat_search.
  name: aisa-one Tikhub.wechat Search API
  phrasing_intents:
  - id: post_tikhub_wechat_search_v2_fetch_search
    intent: Search WeChat accounts, articles and videos
    question: How do I search WeChat for official accounts, articles and videos by keyword?
  - id: post_tikhub_wechat_search_v2_fetch_search_videos
    intent: Search WeChat Channels videos
    question: How do I search only WeChat Channels videos?
  phrasing_ops: 2
  slug: aisa-one-tikhub-wechat-search-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.weibo API from aisa-one — 56 operation(s) for tikhub.weibo.
  name: aisa-one Tikhub.weibo API
  phrasing_intents:
  - id: get_tikhub_weibo_app_fetch_ai_smart_search
    intent: Search Weibo with AI-enhanced results
    question: Can my agent search Weibo and get AI-processed results back?
  - id: get_tikhub_weibo_app_fetch_home_recommend_feed
    intent: Get Weibo's home recommend feed
    question: What does Weibo recommend on the home feed?
  - id: get_tikhub_weibo_app_fetch_hot_search
    intent: Get Weibo's trending hot search
    question: What is trending on Weibo right now?
  - id: get_tikhub_weibo_app_fetch_hot_search_brief
    intent: Get the daily hot search digest
    question: What were the top Weibo trending events today?
  - id: get_tikhub_weibo_app_fetch_hot_search_categories
    intent: List Weibo hot search categories
    question: Which hot search categories does Weibo support?
  - id: get_tikhub_weibo_app_fetch_search_all
    intent: Search Weibo across all content types
    question: Can my agent search Weibo for users, videos, images and topics in one call?
  - id: get_tikhub_weibo_app_fetch_status_comments
    intent: Get comments on a Weibo post
    question: How do I read the comments on a Weibo post?
  - id: get_tikhub_weibo_app_fetch_status_detail
    intent: Get a Weibo post's full details
    question: What does a Weibo post contain, like text, images and likes?
  phrasing_ops: 56
  slug: aisa-one-tikhub-weibo-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.xiaohongshu API from aisa-one — 44 operation(s) for tikhub.xiaohongshu.
  name: aisa-one Tikhub.xiaohongshu API
  phrasing_intents:
  - id: get_tikhub_xiaohongshu_app_v2_get_creator_hot_inspiration_feed
    intent: Get the creator center hot inspiration feed
    question: What's trending right now in the creator center?
  - id: get_tikhub_xiaohongshu_app_v2_get_creator_inspiration_feed
    intent: Get the creator center recommended inspiration feed
    question: What inspiration feed does the creator center recommend?
  - id: get_tikhub_xiaohongshu_app_v2_get_image_note_detail
    intent: Get detail of an image or video note
    question: How do I fetch the full details of an image note on Xiaohongshu?
  - id: get_tikhub_xiaohongshu_app_v2_get_note_comments
    intent: Get the comments on a note
    question: What comments are on a particular note?
  - id: get_tikhub_xiaohongshu_app_v2_get_note_sub_comments
    intent: Get replies to a comment on a note
    question: How do I see replies under a comment on a note?
  - id: get_tikhub_xiaohongshu_app_v2_get_product_detail
    intent: Get a product's detail by SKU
    question: What is the price, stock and description of a product?
  - id: get_tikhub_xiaohongshu_app_v2_get_product_recommendations
    intent: Get products recommended after a product
    question: What products are recommended after a product I'm viewing?
  - id: get_tikhub_xiaohongshu_app_v2_get_product_review_overview
    intent: Get product review statistics
    question: What are the review ratings and tags for a product on Xiaohongshu?
  phrasing_ops: 44
  slug: aisa-one-tikhub-xiaohongshu-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.xigua API from aisa-one — 6 operation(s) for tikhub.xigua.
  name: aisa-one Tikhub.xigua API
  phrasing_intents:
  - id: get_tikhub_xigua_app_v2_fetch_one_video
    intent: Get a short video record with related videos
    question: Can I get a Xigua video's playback URL without its title?
  - id: get_tikhub_xigua_app_v2_fetch_one_video_play_url
    intent: Get a decoded video playback URL
    question: How do I get the plaintext play URL for a Xigua video?
  - id: get_tikhub_xigua_app_v2_fetch_user_info
    intent: Get a Xigua user's profile
    question: What personal information is available for a Xigua user?
  - id: get_tikhub_xigua_app_v2_fetch_user_post_list
    intent: List a Xigua user's posts
    question: How do I list all the posts a Xigua user has made?
  - id: get_tikhub_xigua_app_v2_fetch_video_comment_list
    intent: List comments on a Xigua video
    question: Can I read the comments on a Xigua video?
  - id: get_tikhub_xigua_app_v2_search_video
    intent: Search Xigua videos
    question: How do I search Xigua videos by keyword?
  phrasing_ops: 6
  slug: aisa-one-tikhub-xigua-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.youtube API from aisa-one — 28 operation(s) for tikhub.youtube.
  name: aisa-one Tikhub.youtube API
  phrasing_intents:
  - id: get_tikhub_youtube_web_get_channel_info
    intent: Get YouTube channel information (web)
    question: How do I get a YouTube channel's basic info with the web endpoint?
  - id: get_tikhub_youtube_web_get_channel_short_videos
    intent: List a channel's short videos (web)
    question: How do I list a YouTube channel's short videos with the web endpoint?
  - id: get_tikhub_youtube_web_get_channel_url
    intent: Convert a channel ID to a handle (web)
    question: How do I turn a YouTube channel ID into a @username handle with the web endpoint?
  - id: get_tikhub_youtube_web_get_relate_video
    intent: Get related videos for a video (web)
    question: How do I get the related videos shown on a YouTube video page with the web endpoint?
  - id: get_tikhub_youtube_web_get_trending_videos
    intent: List trending videos (web)
    question: How do I get trending videos for a country with the web endpoint?
  - id: get_tikhub_youtube_web_search_channel
    intent: Search YouTube channels (web)
    question: How do I search YouTube channels by keyword with the web endpoint?
  - id: get_tikhub_youtube_web_search_video
    intent: Search YouTube videos (web)
    question: How do I search YouTube videos by keyword with the web endpoint?
  - id: get_tikhub_youtube_web_v2_get_channel_community_posts
    intent: List a channel's community posts (web_v2)
    question: How do I list a YouTube channel's community posts with the web_v2 endpoint?
  phrasing_ops: 28
  slug: aisa-one-tikhub-youtube-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The tikhub.zhihu API from aisa-one — 41 operation(s) for tikhub.zhihu.
  name: aisa-one Tikhub.zhihu API
  phrasing_intents:
  - id: get_tikhub_zhihu_web_fetch_ai_search_stream
    intent: Search Zhihu with the AI search stream
    question: How do I get AI search results from Zhihu through the new stream endpoint?
  - id: get_tikhub_zhihu_web_fetch_answer_detail
    intent: Get a Zhihu answer's content and stats
    question: How do I read the full text and upvotes of one Zhihu answer?
  - id: get_tikhub_zhihu_web_fetch_article_search_v3
    intent: Search Zhihu articles
    question: How do I search Zhihu for articles on a keyword?
  - id: get_tikhub_zhihu_web_fetch_column_article_detail
    intent: Get a column article's full text
    question: How do I read the full text of one article from a Zhihu column?
  - id: get_tikhub_zhihu_web_fetch_column_articles
    intent: List articles from a Zhihu column
    question: How do I list the articles in a Zhihu column?
  - id: get_tikhub_zhihu_web_fetch_column_comment_config
    intent: Check comment settings for a column article
    question: How do I check whether comments are open on a Zhihu column article?
  - id: get_tikhub_zhihu_web_fetch_column_recommend
    intent: Recommend similar Zhihu columns
    question: How do I find columns similar to one article I'm reading?
  - id: get_tikhub_zhihu_web_fetch_column_relationship
    intent: Get the relationship of a column article
    question: How do I see the relationship of a Zhihu column article?
  phrasing_ops: 41
  slug: aisa-one-tikhub-zhihu-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: Read, search, and interact with Twitter/X — profiles, tweets, communities, trends, and engagement
  name: aisa-one Twitter / X API
  phrasing_intents:
  - id: get_twitter_spaces_detail
    intent: Get details of an X Space
    question: Is a scheduled X Space live yet?
  phrasing_ops: 1
  slug: aisa-one-twitter-x-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The Two API from aisa-one — 6 operation(s) for two.
  name: aisa-one Two API
  phrasing_intents:
  - id: get_financial_filings
    intent: List a company's SEC filings
    question: What has a company filed with the SEC, like 10-Ks and 10-Qs?
  - id: get_financial_filings_items
    intent: Get the text of an SEC filing item
    question: Can I read the text of a specific item from an SEC filing?
  - id: get_financial_financial_metrics
    intent: Get a company's financial metrics
    question: What are a company's valuation, profitability and leverage metrics?
  - id: get_financial_financial_metrics_snapshot
    intent: Get a stock's real-time financial metrics
    question: What are a stock's valuation and profitability metrics right now?
  - id: get_financial_insider_trades
    intent: List insider trades
    question: What have company insiders bought or sold recently?
  - id: get_financial_news
    intent: Get company or market news
    question: What news is there about a company or the stock market?
  phrasing_ops: 6
  slug: aisa-one-two-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The websearch API from aisa-one — 2 operation(s) for websearch.
  name: aisa-one Websearch API
  phrasing_intents:
  - id: post_anthropic_websearch_search
    intent: Ask a question with live web search
    question: Can Claude search the live web to answer my question?
  - id: post_openai_websearch_search
    intent: Ask a question and get a web-search answer
    question: Can an agent answer a question by searching the live web?
  phrasing_ops: 2
  slug: aisa-one-websearch-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The website API from aisa-one — 3 operation(s) for website.
  name: aisa-one Website API
  phrasing_intents:
  - id: get_similarweb_website_top_geographies
    intent: Get a website's top countries
    question: Which countries send the most traffic to a website?
  - id: get_similarweb_website_traffic_snapshot
    intent: Get a website's traffic snapshot
    question: How many visits and pageviews does a site get in a country?
  - id: get_similarweb_website_traffic_trend
    intent: Get a website's traffic trend over time
    question: How has a website's traffic changed over a date range?
  phrasing_ops: 3
  slug: aisa-one-website-api
- baseURL: https://api.aisa.one/apis/v1
  baseurl_source: declared
  description: The Zero API from aisa-one — 3 operation(s) for zero.
  name: aisa-one Zero API
  phrasing_intents:
  - id: any_financial_apis_v1_financial_company_facts_ticker
    intent: Get company facts from a ticker
    question: What facts are available for a public company by its ticker symbol?
  - id: get_financial_macro_interest_rates
    intent: Get a central bank's historical interest rates
    question: What has the Federal Reserve's policy rate been each day over the last five years?
  - id: get_financial_macro_interest_rates_snapshot
    intent: Get the latest interest rate for each central bank
    question: What is the newest policy rate for every central bank we cover?
  phrasing_ops: 3
  slug: aisa-one-zero-api
artifact_total: 117
common:
- group: other
  href: https://artifacts.apis.io/aisa-one/capabilities/aisa-one-capability-edges.yml
  title: aisa-one Business Capability Map
  type: CapabilityMap
  url: capabilities/aisa-one-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aisa-one/agentic-access/aisa-one-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aisa-one-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aisa-one/rate-limits/aisa-one-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aisa-one-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aisa-one/plans/aisa-one-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aisa-one-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aisa-one/rules/aisa-one-rules.yml
  title: ''
  type: Spectral
  url: rules/aisa-one-rules.yml
- group: design
  href: https://artifacts.apis.io/aisa-one/json-ld/aisa-one-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aisa-one-context.jsonld
- group: design
  href: https://artifacts.apis.io/aisa-one/vocabulary/aisa-one-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aisa-one-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aisa-one/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aisa-one/data-model/aisa-one-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aisa-one-data-model.yml
- group: build
  href: https://artifacts.apis.io/aisa-one/cli/aisa-one-cli.yml
  title: ''
  type: CLI
  url: cli/aisa-one-cli.yml
- group: operate
  href: https://artifacts.apis.io/aisa-one/changelog/aisa-one-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aisa-one-changelog.yml
- group: design
  href: https://artifacts.apis.io/aisa-one/conventions/aisa-one-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aisa-one-conventions.yml
- group: design
  href: https://artifacts.apis.io/aisa-one/conventions/aisa-one-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aisa-one-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aisa-one/authentication/aisa-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aisa-one-authentication.yml
- group: design
  href: https://artifacts.apis.io/aisa-one/errors/aisa-one-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aisa-one-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aisa-one/conformance/aisa-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aisa-one-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aisa-one/llms/aisa-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aisa-one-llms.txt
- group: other
  href: https://artifacts.apis.io/aisa-one/a2a/aisa-one-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aisa-one-a2a.yml
- group: agent
  href: https://artifacts.apis.io/aisa-one/mcp/aisa-one-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aisa-one-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aisa-one/well-known/aisa-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aisa-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/aisa-one/hosts/aisa-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aisa-one-hosts.yml
- group: other
  href: https://artifacts.apis.io/aisa-one/vendors/aisa-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aisa-one-vendors.yml
- group: build
  href: https://artifacts.apis.io/aisa-one/packages/aisa-one-packages.yml
  title: ''
  type: SDKs
  url: packages/aisa-one-packages.yml
- group: build
  href: https://artifacts.apis.io/aisa-one/packages/aisa-one-packages.yml
  title: ''
  type: Packages
  url: packages/aisa-one-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://aisa.one/docs/guides/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://aisa.one/docs/agent-quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.aisa.one\
- group: auth
  href: https://artifacts.apis.io/aisa-one/security/aisa-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aisa-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aisa.one/
- group: docs
  title: ''
  type: Documentation
  url: https://aisa.one/docs/api-reference
- group: docs
  title: ''
  type: APIReference
  url: https://aisa.one/docs/api-reference
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aisa.one/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aisa.one/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://aisa.one/pricing
- group: operate
  title: ''
  type: Support
  url: https://aisa.one/contact
- group: company
  title: ''
  type: Blog
  url: https://aisa.one/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AIsa-team
- group: start
  title: ''
  type: SignUp
  url: https://aisa.one/signup
- group: commercial
  href: https://artifacts.apis.io/aisa-one/terms/aisa-one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aisa-one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aisa-one/privacy/aisa-one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aisa-one-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aisa-one/eligibility/aisa-one-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aisa-one-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aisa-one/data-license/aisa-one-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aisa-one-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aisa-team/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aisa-team/agent-foyer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aisa-team/aisa-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aisa.one/.well-known/agent-skills/index.json
created: '2026-10-29'
description: AIsa (legal name AIPAY INC.) provides a resource layer for AI agents, aggregating companies, people, keywords, AI answers, listings and posts into a unified schema. The platform offers a searchable API that delivers structured data about entities and AI-generated answers, enabling developers to integrate comprehensive knowledge graphs into their applications. It aims to simplify AI agent development by centralizing diverse data sources into one accessible endpoint.
finops:
- has_sources: true
  method: derived
  name: aisa-one Finops
  primary_unit: ''
  service_category: ''
  slug: aisa-one-finops
  template: true
image: https://aisa.one/og-image.png
json_schemas:
- name: GenerateContentRequest
  property_count: 7
  slug: aisa-one-generate-content-request
- name: GenerateContentResponse
  property_count: 4
  slug: aisa-one-generate-content-response
- name: PublishedResponses_PreviousResponseDuffel_OfferRequest
  property_count: 6
  slug: aisa-one-published-responses-previous-response-duffel-offer-request
- name: PublishedResponses_PreviousResponseDuffel_OrderCancellation
  property_count: 7
  slug: aisa-one-published-responses-previous-response-duffel-order-cancellation
- name: PublishedResponses_PreviousResponseDuffel_Order
  property_count: 7
  slug: aisa-one-published-responses-previous-response-duffel-order
- name: ResponseA06878E34984_ListTweetsTimelineResponse
  property_count: 5
  slug: aisa-one-response-a06878-e34984-list-tweets-timeline-response
- name: ResponseA06878E34984_TwitterListFollowersResponse
  property_count: 5
  slug: aisa-one-response-a06878-e34984-twitter-list-followers-response
- name: ResponseA06878E34984_TwitterListMembersResponse
  property_count: 5
  slug: aisa-one-response-a06878-e34984-twitter-list-members-response
- name: ResponseAd3D19335Ae4_UserFollowersResponse
  property_count: 6
  slug: aisa-one-response-ad3-d19335-ae4-user-followers-response
- name: ResponseAd3D19335Ae4_UserInfoResponse
  property_count: 3
  slug: aisa-one-response-ad3-d19335-ae4-user-info-response
- name: ResponseAd3D19335Ae4_UserProfileAboutResponse
  property_count: 3
  slug: aisa-one-response-ad3-d19335-ae4-user-profile-about-response
- name: ResponseAd3D19335Ae4_UserTweetsResponse
  property_count: 6
  slug: aisa-one-response-ad3-d19335-ae4-user-tweets-response
- name: ResponseB5Ae154C25F3_BatchUserInfoResponse
  property_count: 3
  slug: aisa-one-response-b5-ae154-c25-f3-batch-user-info-response
- name: ResponseCbc4F8806E32_TweetThreadContextResponse
  property_count: 5
  slug: aisa-one-response-cbc4-f8806-e32-tweet-thread-context-response
- name: ResponseD5E2470Dd28B_ChatCompletionResponse
  property_count: 8
  slug: aisa-one-response-d5-e2470-dd28-b-chat-completion-response
- name: ResponseD8D8F324D259_Tweet
  property_count: 19
  slug: aisa-one-response-d8-d8-f324-d259-tweet
- name: ResponseE9424F954Db0_Tweet
  property_count: 24
  slug: aisa-one-response-e9424-f954-db0-tweet
- name: ResponseE9424F954Db0_User
  property_count: 28
  slug: aisa-one-response-e9424-f954-db0-user
- name: ResponseFc5Af1Fcba22_SearchResponse
  property_count: 16
  slug: aisa-one-response-fc5-af1-fcba22-search-response
- name: Response07E0D32B94E5_CompanySearchResult
  property_count: 5
  slug: aisa-one-response07-e0-d32-b94-e5-company-search-result
- name: Response078307E096De_FollowRelationshipResponse
  property_count: 3
  slug: aisa-one-response078307-e096-de-follow-relationship-response
- name: Response078307E096De_SearchUserResponse
  property_count: 5
  slug: aisa-one-response078307-e096-de-search-user-response
- name: Response078307E096De_UserFollowingsResponse
  property_count: 6
  slug: aisa-one-response078307-e096-de-user-followings-response
- name: Response078307E096De_UserMentionsResponse
  property_count: 6
  slug: aisa-one-response078307-e096-de-user-mentions-response
- name: Response078307E096De_VerifiedFollowersResponse
  property_count: 6
  slug: aisa-one-response078307-e096-de-verified-followers-response
- name: ResponseModel
  property_count: 15
  slug: aisa-one-response1-fc51-b60-a782-response-model
- name: Response10C6522D345B_IndustrySearchResult
  property_count: 3
  slug: aisa-one-response10-c6522-d345-b-industry-search-result
- name: Response26Fec513Ccb9_StatusResponse
  property_count: 6
  slug: aisa-one-response26-fec513-ccb9-status-response
- name: Response7B6Efb3B471D_BalanceSheetResponse
  property_count: 2
  slug: aisa-one-response7-b6-efb3-b471-d-balance-sheet-response
- name: Response7B6Efb3B471D_CashFlowStatementResponse
  property_count: 2
  slug: aisa-one-response7-b6-efb3-b471-d-cash-flow-statement-response
- name: Response7B6Efb3B471D_CompanyFactsResponse
  property_count: 1
  slug: aisa-one-response7-b6-efb3-b471-d-company-facts-response
- name: Response7B6Efb3B471D_FinancialMetricsResponse
  property_count: 49
  slug: aisa-one-response7-b6-efb3-b471-d-financial-metrics-response
- name: Response7B6Efb3B471D_FinancialsResponse
  property_count: 2
  slug: aisa-one-response7-b6-efb3-b471-d-financials-response
- name: Response7B6Efb3B471D_FinancialsSearchResponse
  property_count: 1
  slug: aisa-one-response7-b6-efb3-b471-d-financials-search-response
- name: Response7B6Efb3B471D_IncomeStatementResponse
  property_count: 2
  slug: aisa-one-response7-b6-efb3-b471-d-income-statement-response
- name: Response7B6Efb3B471D_InterestRatesResponse
  property_count: 2
  slug: aisa-one-response7-b6-efb3-b471-d-interest-rates-response
- name: Response7B6Efb3B471D_PriceSnapshotResponse
  property_count: 1
  slug: aisa-one-response7-b6-efb3-b471-d-price-snapshot-response
- name: Response7B6Efb3B471D_PricesResponse
  property_count: 3
  slug: aisa-one-response7-b6-efb3-b471-d-prices-response
- name: Response73D692Ab31Ca_ListGenerationResponse
  property_count: 4
  slug: aisa-one-response73-d692-ab31-ca-list-generation-response
- name: Response73D692Ab31Ca_TranslateQueryResponse
  property_count: 2
  slug: aisa-one-response73-d692-ab31-ca-translate-query-response
- name: Response8D25370A403A_Tweet
  property_count: 24
  slug: aisa-one-response8-d25370-a403-a-tweet
- name: Response8D25370A403A_User
  property_count: 29
  slug: aisa-one-response8-d25370-a403-a-user
- name: Response860C3Ae68Ea5_CoinsContractAddress
  property_count: 30
  slug: aisa-one-response860-c3-ae68-ea5-coins-contract-address
- name: Response860C3Ae68Ea5_CoinsID
  property_count: 31
  slug: aisa-one-response860-c3-ae68-ea5-coins-id
- name: Response860C3Ae68Ea5_ExchangesId
  property_count: 24
  slug: aisa-one-response860-c3-ae68-ea5-exchanges-id
- name: Response860C3Ae68Ea5_TrendingSearch
  property_count: 3
  slug: aisa-one-response860-c3-ae68-ea5-trending-search
- name: Response8689C55A3B97_Market
  property_count: 133
  slug: aisa-one-response8689-c55-a3-b97-market
- name: SpaceDetailResponse
  property_count: 3
  slug: aisa-one-space-detail-response
jsonld:
- class_count: 120
  name: Aisa One Context
  property_count: 373
  slug: aisa-one-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.aisa.one.
  name: aisa-one MCP Server
  slug: aisa-one-mcp-yml
modified: '2026-10-29'
name: aisa-one
nav: Providers
network: true
overview: 'aisa-one publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including Account & Usage API, Agent Mail API, Ahrefs API, and 56 more. Tagged areas include Company, Artificial Intelligence, Data, Platform, and Knowledge Graph.


  The aisa-one catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  aisa-one''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, pricing, and 39 more developer resources.'
plans:
- name: aisa-one Plans Pricing
  plan_count: 3
  slug: aisa-one-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: aisa-one Rate Limits
  slug: aisa-one-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: aisa-one API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 2
  slug: aisa-one-rules
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.93
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 75.7
    developer_ergonomics: 73.7
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 59
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aisa-one/aisa-one-2026-11-03T120543.png
security:
- kind: authentication
  name: aisa-one Authentication
  slug: aisa-one-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: aisa-one Domain Security
  slug: aisa-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: exa-search
  slug: aisa-one-exa-search
  url: https://artifacts.apis.io/aisa-one/skills/aisa-one-exa-search.md
slug: aisa-one
tags:
- Company
- Artificial Intelligence
- Data
- Platform
- Knowledge Graph
website: https://aisa.one/
---
