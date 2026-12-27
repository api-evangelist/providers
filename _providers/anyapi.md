---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 77.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The ahrefs API from AnyAPI — 4 operation(s) for ahrefs.
  name: AnyAPI Ahrefs API
  phrasing_intents:
  - id: ahrefs_backlinks
    intent: List backlinks to a domain or URL
    question: Which pages are linking to my website?
  - id: ahrefs_keyword_ideas
    intent: Get keyword suggestions for a seed term
    question: What related keywords can I target for a seed term?
  - id: ahrefs_keywords
    intent: Get keyword difficulty for a search term
    question: How hard is it to rank for a given keyword?
  - id: ahrefs_overview
    intent: Get a domain's SEO authority overview
    question: What is my domain's Domain Rating and referring domains?
  - id: ahrefs_traffic
    intent: Get a domain's organic traffic overview
    question: How much organic traffic does a website get each month?
  phrasing_ops: 5
  slug: anyapi-ahrefs-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The airbnb API from AnyAPI — 1 operation(s) for airbnb.
  name: AnyAPI Airbnb API
  phrasing_intents:
  - id: airbnb_search
    intent: Search Airbnb listings by location and dates
    question: How do I find vacation rentals in Paris for a weekend in July?
  phrasing_ops: 1
  slug: anyapi-airbnb-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The alibaba API from AnyAPI — 1 operation(s) for alibaba.
  name: AnyAPI Alibaba API
  phrasing_intents:
  - id: alibaba_search
    intent: Search Alibaba for wholesale listings
    question: Can I search Alibaba for wholesale products and get prices and MOQ?
  phrasing_ops: 1
  slug: anyapi-alibaba-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The amazon API from AnyAPI — 5 operation(s) for amazon.
  name: AnyAPI Amazon API
  phrasing_intents:
  - id: amazon_asins
    intent: Look up products by ASIN
    question: How do I get the title, price and ratings for a list of ASINs in one call?
  - id: amazon_bestsellers
    intent: List products in a Best Sellers category
    question: What are the top-ranked products in a Best Sellers category?
  - id: amazon_product
    intent: Get full product details from an Amazon URL
    question: Can I get title, brand, price and ratings for an Amazon item from its link?
  - id: amazon_reviews
    intent: Pull customer reviews for a product
    question: How do I pull customer reviews for an Amazon product by ASIN?
  - id: amazon_search
    intent: Search Amazon from a URL and get matching products
    question: Can I search Amazon from a category or keyword link and get up to 20 products back?
  phrasing_ops: 5
  slug: anyapi-amazon-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The apollo API from AnyAPI — 8 operation(s) for apollo.
  name: AnyAPI Apollo API
  phrasing_intents:
  - id: apollo_organization
    intent: Get a company's profile by ID
    question: How do I get the full profile of a company by its ID?
  - id: apollo_organization_enrich
    intent: Enrich a company by domain
    question: How do I get a company's profile from its website domain?
  - id: apollo_organization_jobs
    intent: List a company's current job postings
    question: What jobs are currently open at a company?
  - id: apollo_organization_news
    intent: Search news about a company
    question: What news is happening about a company right now?
  - id: apollo_organizations_bulk_enrich
    intent: Enrich up to ten companies by domain
    question: Can I enrich up to ten company domains in a single request?
  - id: apollo_organizations_search
    intent: Search companies by many criteria
    question: How do I find companies by location, industry and employee range?
  - id: apollo_people_search
    intent: Search people by title, location and employer
    question: How do I find people by title and seniority?
  - id: apollo_person_enrich
    intent: Enrich a person's profile by email or name
    question: How do I get a person's role, location and company from their email?
  phrasing_ops: 8
  slug: anyapi-apollo-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The Balance API from AnyAPI — 1 operation(s) for balance.
  name: AnyAPI Balance API
  phrasing_intents:
  - id: getBalance
    intent: Check my wallet balance
    question: How much USD is left in my wallet?
  phrasing_ops: 1
  slug: anyapi-balance-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The bluesky API from AnyAPI — 3 operation(s) for bluesky.
  name: AnyAPI Bluesky API
  phrasing_intents:
  - id: bluesky_post
    intent: Get a Bluesky post by URL
    question: How many likes, replies and reposts does a Bluesky post have?
  - id: bluesky_profile
    intent: Get a Bluesky user's profile
    question: What is a Bluesky user's display name and bio?
  - id: bluesky_user_posts
    intent: List a Bluesky user's recent posts
    question: What has a Bluesky user posted recently?
  phrasing_ops: 3
  slug: anyapi-bluesky-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The booking API from AnyAPI — 1 operation(s) for booking.
  name: AnyAPI Booking API
  phrasing_intents:
  - id: booking_search
    intent: Search Booking.com hotels by destination and dates
    question: How do I find hotels in Paris for a weekend in July?
  phrasing_ops: 1
  slug: anyapi-booking-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The capterra API from AnyAPI — 1 operation(s) for capterra.
  name: AnyAPI Capterra API
  phrasing_intents:
  - id: capterra_reviews
    intent: Pull Capterra reviews for a product
    question: How do I get the pros, cons and ratings for a software product on Capterra?
  phrasing_ops: 1
  slug: anyapi-capterra-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Catalog API from AnyAPI — 2 operation(s) for catalog.
  name: AnyAPI Catalog API
  phrasing_intents:
  - id: browseCatalog
    intent: Browse the API catalog
    question: Which APIs can I use right now, and what do they cost?
  - id: searchCatalog
    intent: Search the API catalog
    question: Can I find an API by what I need instead of its slug?
  phrasing_ops: 2
  slug: anyapi-catalog-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The coinmarketcap API from AnyAPI — 1 operation(s) for coinmarketcap.
  name: AnyAPI Coinmarketcap API
  phrasing_intents:
  - id: coinmarketcap_listings
    intent: List top cryptocurrencies by rank
    question: What are the top cryptocurrencies right now by rank, price, market cap and 24h change?
  phrasing_ops: 1
  slug: anyapi-coinmarketcap-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The company API from AnyAPI — 1 operation(s) for company.
  name: AnyAPI Company API
  phrasing_intents:
  - id: company_research
    intent: Research a company from its domain, name or email
    question: How do I get a cross-checked dossier on a company from its website?
  phrasing_ops: 1
  slug: anyapi-company-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The company-enrichment API from AnyAPI — 4 operation(s) for company-enrichment.
  name: AnyAPI Company Enrichment API
  phrasing_intents:
  - id: company_enrichment_crustdata
    intent: Enrich a company with Crustdata
    question: How do I get firmographics and industry for a company from Crustdata?
  - id: company_enrichment_crustdata_v3
    intent: Enrich a company with Crustdata v3 (legacy)
    question: Is there an older Crustdata v3 endpoint for company enrichment?
  - id: company_enrichment_lusha
    intent: Enrich a company by domain or name
    question: How do I get firmographics and headcount for a company from its domain?
  - id: company_enrichment_peopledatalabs
    intent: Enrich a company with People Data Labs
    question: How do I get funding history and headcount growth for a company from People Data Labs?
  - id: company_enrichment_prospeo
    intent: Enrich a company with Prospeo
    question: How do I get a company's technology stack and open roles from Prospeo?
  phrasing_ops: 5
  slug: anyapi-company-enrichment-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The company-search API from AnyAPI — 7 operation(s) for company-search.
  name: AnyAPI Company Search API
  phrasing_intents:
  - id: company_search_ai_ark
    intent: Search companies by name or lookalike domains
    question: How do I find companies whose name sounds like a given word?
  - id: company_search_crustdata
    intent: Search companies with structured filters
    question: How do I find companies founded between two years with Crustdata?
  - id: company_search_crustdata_v3
    intent: Search companies with the legacy Crustdata v3 lane
    question: Can I page through legacy Crustdata v3 company results using a cursor?
  - id: company_search_fullenrich
    intent: Build a company account list with full firmographics
    question: How do I build a list of companies by name, domain and industry with every office?
  - id: company_search_peopledatalabs
    intent: Search People Data Labs with SQL or Elasticsearch
    question: How do I run an Elasticsearch query against the People Data Labs company dataset?
  - id: company_search_prospeo
    intent: Build a company list by industry, headcount and revenue
    question: How do I find B2B companies in a given industry with Prospeo?
  - id: company_search_quickenrich
    intent: Find companies by name, domain or location
    question: How do I find companies whose website domain matches a given name?
  - id: company_search_theirstack
    intent: Find companies by technology, keyword or funding
    question: Which companies use React and have funding over $50M?
  phrasing_ops: 8
  slug: anyapi-company-search-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The congress API from AnyAPI — 1 operation(s) for congress.
  name: AnyAPI Congress API
  phrasing_intents:
  - id: congress_trades
    intent: Get US Congress stock trades
    question: Which members of Congress traded NVDA stock last year?
  phrasing_ops: 1
  slug: anyapi-congress-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The dexscreener API from AnyAPI — 1 operation(s) for dexscreener.
  name: AnyAPI Dexscreener API
  phrasing_intents:
  - id: dexscreener_tokens
    intent: List trending tokens on a blockchain
    question: Which tokens are trending on Solana right now?
  phrasing_ops: 1
  slug: anyapi-dexscreener-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The douyin API from AnyAPI — 5 operation(s) for douyin.
  name: AnyAPI Douyin API
  phrasing_intents:
  - id: douyin_profile
    intent: Look up a Douyin profile by sec_user_id
    question: How do I get normalized statistics for a Douyin user by sec_user_id?
  - id: douyin_search_videos
    intent: Search public Douyin videos by keyword
    question: How do I find Douyin videos about a keyword, sorted by most liked?
  - id: douyin_user_posts
    intent: List public posts from a Douyin user
    question: How do I list the public posts of a Douyin user?
  - id: douyin_video
    intent: Fetch a public Douyin video by share URL
    question: How do I fetch a Douyin video's author and engagement data from its share URL?
  - id: douyin_video_comments
    intent: List public comments on a Douyin video
    question: How do I read the public comments on a Douyin video?
  phrasing_ops: 5
  slug: anyapi-douyin-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The ebay API from AnyAPI — 4 operation(s) for ebay.
  name: AnyAPI Ebay API
  phrasing_intents:
  - id: ebay_product
    intent: Get the live price and auction state of one eBay listing
    question: What is the current price and bid count on a live eBay listing?
  - id: ebay_product_full
    intent: Get a listing's full item specifics and description
    question: Where can I see every attribute a seller filled in for an item, like MPN and model?
  - id: ebay_search
    intent: Search active eBay listings by keyword
    question: What active eBay listings match a keyword like iPhone 13?
  - id: ebay_sold_listings
    intent: Get recently sold eBay listings with full details
    question: What did a particular item sell for recently, with the full seller details?
  - id: ebay_sold_listings_thin
    intent: Get recently sold eBay listings without seller details
    question: What is the sold price and number of bids for an item I'm pricing, without the seller's name?
  phrasing_ops: 5
  slug: anyapi-ebay-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The email API from AnyAPI — 2 operation(s) for email.
  name: AnyAPI Email API
  phrasing_intents:
  - id: email_find
    intent: Find a work email address from name and company
    question: How do I get a professional email for someone when I only know their first and last name and company?
  - id: email_verify
    intent: Verify an email address for deliverability
    question: Is this email address deliverable, and what signals does it carry?
  phrasing_ops: 2
  slug: anyapi-email-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The email-finding API from AnyAPI — 7 operation(s) for email-finding.
  name: AnyAPI Email Finding API
  phrasing_intents:
  - id: email_finding_dropleads
    intent: Find a professional email from name and company
    question: How do I find a work email for a person at a company domain?
  - id: email_finding_hunter_count
    intent: Count a company's contacts by mailbox type
    question: How many personal and generic contacts does a company domain have?
  - id: email_finding_hunter_domain
    intent: Find named contacts at a company domain
    question: How do I find the work email of a person at a company domain?
  - id: email_finding_icypeas
    intent: Find a person's work email at a company
    question: How do I find a person's work email at a company through IcePeas?
  - id: email_finding_quickenrich
    intent: Find a work email from a LinkedIn profile
    question: How do I find a person's work email from their LinkedIn profile?
  - id: email_finding_zerobounce
    intent: Find a person's work email at a company
    question: How do I find one person's work email at a company?
  - id: email_finding_zerobounce_domain
    intent: Read a company's email address format
    question: What email format does a company domain use?
  phrasing_ops: 7
  slug: anyapi-email-finding-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The email-verification API from AnyAPI — 5 operation(s) for email-verification.
  name: AnyAPI Email Verification API
  phrasing_intents:
  - id: email_verification_allegrow
    intent: Verify an email address with Allegrow
    question: Is Allegrow's email verification service good for catching disposable addresses?
  - id: email_verification_bounceban
    intent: Verify an email address with BounceBan
    question: Can BounceBan verify catch-all addresses?
  - id: email_verification_icypeas
    intent: Verify an email address with Icypeas
    question: Is Icypeas the cheapest email verification option?
  - id: email_verification_zerobounce
    intent: Verify an email address with ZeroBounce
    question: Can ZeroBounce tell me why an email failed deliverability?
  - id: email_verification_zerobounce_activity
    intent: Check an email's activity with ZeroBounce
    question: Has this email address been active recently across ZeroBounce's network?
  phrasing_ops: 5
  slug: anyapi-email-verification-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The facebook API from AnyAPI — 26 operation(s) for facebook.
  name: AnyAPI Facebook API
  phrasing_intents:
  - id: facebook_ad_details
    intent: Look up an ad by ID or URL
    question: How do I get the advertiser and run dates of a Facebook ad from its URL?
  - id: facebook_ad_details_full
    intent: Pull an ad with its creative variants
    question: Can I get every carousel image and video URL for a Facebook ad?
  - id: facebook_ad_transcript
    intent: Get the spoken transcript of an ad video
    question: How do I get the spoken transcript of a Facebook video ad?
  - id: facebook_ads_search
    intent: Search the Meta Ad Library
    question: How do I search the Meta Ad Library for ads about a keyword?
  - id: facebook_comment_replies
    intent: List replies to a comment
    question: How do I get the replies to a comment on a Facebook post?
  - id: facebook_company_ads
    intent: List a company's running ads
    question: Which ads is a company currently running in the Meta Ad Library?
  - id: facebook_event_details
    intent: Get full details of a Facebook event
    question: How do I get the schedule, venue and hosts of a Facebook event?
  - id: facebook_events
    intent: List public events for a city
    question: What public events are happening in a city this week?
  phrasing_ops: 27
  slug: anyapi-facebook-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The fiverr API from AnyAPI — 1 operation(s) for fiverr.
  name: AnyAPI Fiverr API
  phrasing_intents:
  - id: fiverr_search
    intent: Extract gigs from a Fiverr search
    question: How do I scrape gig titles, sellers and prices from a Fiverr search URL?
  phrasing_ops: 1
  slug: anyapi-fiverr-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The g2 API from AnyAPI — 1 operation(s) for g2.
  name: AnyAPI G2 API
  phrasing_intents:
  - id: g2_reviews
    intent: Pull G2 software reviews
    question: What star rating and pros and cons do G2 reviewers give a product?
  phrasing_ops: 1
  slug: anyapi-g2-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The gemini API from AnyAPI — 1 operation(s) for gemini.
  name: AnyAPI Gemini API
  phrasing_intents:
  - id: gemini_search
    intent: Ask Gemini a web-grounded question with sources
    question: How do I ask Gemini to answer a research question with source citations?
  phrasing_ops: 1
  slug: anyapi-gemini-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The github API from AnyAPI — 10 operation(s) for github.
  name: AnyAPI Github API
  phrasing_intents:
  - id: github_issue_comments
    intent: List comments on a GitHub issue or PR
    question: How do I read every comment on a GitHub pull request?
  - id: github_repository
    intent: Get a GitHub repository's metadata
    question: How many stars and forks does a GitHub repository have?
  - id: github_repository_contributors
    intent: List a GitHub repository's contributors
    question: Who are the top contributors to a GitHub repository?
  - id: github_repository_forks
    intent: List forks of a GitHub repository
    question: Which repositories forked a given GitHub project?
  - id: github_repository_issues
    intent: List issues and pull requests in a repo
    question: How do I list only the open issues in a GitHub repository?
  - id: github_repository_readme
    intent: Get a GitHub repository's README
    question: How do I read the README of a GitHub repository?
  - id: github_search_issues
    intent: Search issues and pull requests across GitHub
    question: How do I find every pull request opened by a specific user?
  - id: github_trending_developers
    intent: List trending GitHub developers
    question: Who are the most active GitHub developers this week?
  phrasing_ops: 16
  slug: anyapi-github-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The glassdoor API from AnyAPI — 1 operation(s) for glassdoor.
  name: AnyAPI Glassdoor API
  phrasing_intents:
  - id: glassdoor_jobs
    intent: Search Glassdoor jobs by keyword or URL
    question: How do I find remote jobs at a company on Glassdoor?
  phrasing_ops: 1
  slug: anyapi-glassdoor-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The google-ads API from AnyAPI — 4 operation(s) for google-ads.
  name: AnyAPI Google Ads API
  phrasing_intents:
  - id: google_ads_ad_details
    intent: Look up a single ad's details by URL
    question: How do I get the format, run dates and regions of one ad from the Transparency Center?
  - id: google_ads_advertiser_search
    intent: Search advertisers by keyword
    question: Which advertisers run ads for a given keyword?
  - id: google_ads_company_ads
    intent: List a company's ads by domain or advertiser ID
    question: What ads is a particular company running?
  - id: google_ads_search
    intent: Pull an advertiser's current ads
    question: How do I pull the ads an advertiser is currently running?
  phrasing_ops: 4
  slug: anyapi-google-ads-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The google API from AnyAPI — 11 operation(s) for google.
  name: AnyAPI Google API
  phrasing_intents:
  - id: google_ai_mode
    intent: Ask Google AI Mode a prompt
    question: Can I ask Google AI Mode a question and get a cited answer composed at search time?
  - id: google_ai_overview
    intent: Get a Google Search AI overview
    question: Can I get an AI-generated overview of Google Search results for a prompt?
  - id: google_ai_overview_preview
    intent: Get the preview of a Google Search AI overview
    question: What does the searcher see before clicking Show more on a Google Search AI overview?
  - id: google_autocomplete
    intent: Get Google autocomplete suggestions
    question: What autocomplete suggestions does Google give for a partial search query?
  - id: google_images
    intent: Search Google Images
    question: Can I search Google Images for a keyword and get image URLs and dimensions?
  - id: google_job
    intent: Fetch one Google Jobs listing
    question: Can I fetch the full details of one job listing by its listing token?
  - id: google_jobs
    intent: Search Google Jobs
    question: Can I search Google Jobs for a job title in a city?
  - id: google_lens
    intent: Reverse image search with Google Lens
    question: Can I find web pages and visual matches for an image URL?
  phrasing_ops: 16
  slug: anyapi-google-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The google-finance API from AnyAPI — 1 operation(s) for google-finance.
  name: AnyAPI Google Finance API
  phrasing_intents:
  - id: google_finance_quote
    intent: Get a live stock or crypto quote
    question: What is the current price and percent change for a stock or crypto symbol?
  phrasing_ops: 1
  slug: anyapi-google-finance-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The google-shopping API from AnyAPI — 1 operation(s) for google-shopping.
  name: AnyAPI Google Shopping API
  phrasing_intents:
  - id: google_shopping_search
    intent: Search Google Shopping for products
    question: How do I find the cheapest running shoes in a given country?
  phrasing_ops: 1
  slug: anyapi-google-shopping-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The indeed API from AnyAPI — 1 operation(s) for indeed.
  name: AnyAPI Indeed API
  phrasing_intents:
  - id: indeed_jobs
    intent: Search Indeed job listings
    question: What jobs are hiring near a given location?
  phrasing_ops: 1
  slug: anyapi-indeed-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The instagram API from AnyAPI — 27 operation(s) for instagram.
  name: AnyAPI Instagram API
  phrasing_intents:
  - id: instagram_audio_reels
    intent: List Reels that use an audio track
    question: Which Instagram Reels use a particular audio track?
  - id: instagram_basic_profile
    intent: Get a public Instagram profile
    question: How many followers does an Instagram account have?
  - id: instagram_comment_replies
    intent: List replies to an Instagram comment
    question: Who replied to a specific Instagram comment?
  - id: instagram_embed
    intent: Get an Instagram profile's embed HTML
    question: How do I embed an Instagram profile on my website?
  - id: instagram_followers
    intent: List the first 50 followers of an account
    question: Who is following a public Instagram account?
  - id: instagram_following
    intent: List the first 50 accounts someone follows
    question: Which accounts does a public Instagram user follow?
  - id: instagram_hashtag_analytics
    intent: Get analytics for a hashtag
    question: How many posts use a given hashtag?
  - id: instagram_hashtag_recent_posts
    intent: Get the newest posts under a hashtag
    question: Can I get the newest posts under a hashtag from Instagram's chronological feed?
  phrasing_ops: 36
  slug: anyapi-instagram-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The job-search API from AnyAPI — 1 operation(s) for job-search.
  name: AnyAPI Job Search API
  phrasing_intents:
  - id: job_search_theirstack
    intent: Search TheirStack's job-post index
    question: Which companies are hiring for a senior Python engineer in San Francisco?
  phrasing_ops: 1
  slug: anyapi-job-search-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The maps API from AnyAPI — 4 operation(s) for maps.
  name: AnyAPI Maps API
  phrasing_intents:
  - id: maps_contacts
    intent: Search Google Maps for businesses with contact details
    question: How do I find businesses matching a search term in a location and get their emails and phones?
  - id: maps_place
    intent: Look up a place by name and get its address and rating
    question: How do I get the address and coordinates for a business by its name?
  - id: maps_reviews
    intent: Get reviews for a place by place ID
    question: How do I fetch customer reviews for a business by its place ID?
  - id: maps_search
    intent: Search Google Maps for places by query
    question: How do I find coffee shops in Austin using Google Maps?
  - id: maps_search_nearby
    intent: Search Google Maps around coordinates
    question: How do I find places near a latitude and longitude?
  phrasing_ops: 5
  slug: anyapi-maps-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The mobile-phone API from AnyAPI — 2 operation(s) for mobile-phone.
  name: AnyAPI Mobile Phone API
  phrasing_intents:
  - id: mobile_phone_ai_ark
    intent: Find a person's mobile phone from a LinkedIn URL or domain
    question: Can I find a person's mobile number from their LinkedIn profile URL?
  - id: mobile_phone_leadmagic
    intent: Find a person's mobile phone from an email or profile
    question: Can I get a person's mobile number from their work email address?
  phrasing_ops: 2
  slug: anyapi-mobile-phone-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The naver API from AnyAPI — 1 operation(s) for naver.
  name: AnyAPI Naver API
  phrasing_intents:
  - id: naver_blog_search
    intent: Search Naver blogs for a keyword
    question: How do I find the most relevant Naver blog posts for a keyword?
  phrasing_ops: 1
  slug: anyapi-naver-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The pandaexpress API from AnyAPI — 3 operation(s) for pandaexpress.
  name: AnyAPI Pandaexpress API
  phrasing_intents:
  - id: pandaexpress_locations
    intent: Find Panda Express restaurants near a location
    question: Which Panda Express locations are open near a given latitude and longitude?
  - id: pandaexpress_menu
    intent: Get the menu for a Panda Express restaurant
    question: What items and prices are on the menu at a specific Panda Express location?
  - id: pandaexpress_nutrition
    intent: Look up nutrition facts for a menu item
    question: How many calories are in a serving of orange chicken?
  phrasing_ops: 3
  slug: anyapi-pandaexpress-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The people-search API from AnyAPI — 8 operation(s) for people-search.
  name: AnyAPI People Search API
  phrasing_intents:
  - id: people_search_ai_ark
    intent: Find people by company or contact filters
    question: How do I find a person at a company in a given industry?
  - id: people_search_crustdata
    intent: Find people profiles by company and title keywords
    question: How do I find people at a company whose title contains certain keywords?
  - id: people_search_crustdata_v3
    intent: Find people profiles by company and title keywords (legacy)
    question: Is there an older Crustdata people search that charges per request regardless of results?
  - id: people_search_fullenrich
    intent: Prospect people by title, seniority and company
    question: Can I prospect people by current job title and seniority level?
  - id: people_search_lusha
    intent: Prospect contacts by department and industry
    question: Can I prospect contacts by department and industry with Lusha?
  - id: people_search_peopledatalabs
    intent: Search people with SQL or Elasticsearch
    question: Can I search people with a SQL query instead of Elasticsearch?
  - id: people_search_prospeo
    intent: Search Prospeo's contact database
    question: Can I prospect people by title, department and seniority in Prospeo?
  - id: people_search_quickenrich
    intent: List people with work email or phone
    question: Can I see which people at a company have a work email on file before paying to reveal it?
  phrasing_ops: 9
  slug: anyapi-people-search-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The perplexity API from AnyAPI — 1 operation(s) for perplexity.
  name: AnyAPI Perplexity API
  phrasing_intents:
  - id: perplexity_search
    intent: Ask Perplexity a web-grounded question with sources
    question: How do I ask Perplexity a research question and get sources?
  phrasing_ops: 1
  slug: anyapi-perplexity-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The person API from AnyAPI — 1 operation(s) for person.
  name: AnyAPI Person API
  phrasing_intents:
  - id: person_skip_trace
    intent: Skip-trace a US person by name, address, phone or email
    question: Can I find a person's address and phone by name in the US?
  phrasing_ops: 1
  slug: anyapi-person-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The person-enrichment API from AnyAPI — 8 operation(s) for person-enrichment.
  name: AnyAPI Person Enrichment API
  phrasing_intents:
  - id: person_enrichment_bettercontact
    intent: Find a person's email from name and company
    question: How do I get a company email for a person from their name and company domain?
  - id: person_enrichment_crustdata_v3
    intent: Enrich a person from a LinkedIn URL or email
    question: How do I get a person's job title, skills and education from their LinkedIn profile?
  - id: person_enrichment_fullenrich_bulk
    intent: Bulk enrich up to 99 people
    question: How do I enrich a batch of people from their names and company domains?
  - id: person_enrichment_fullenrich_reverse_email
    intent: Reverse look up up to 99 emails
    question: How do I find the people behind a batch of email addresses?
  - id: person_enrichment_lusha
    intent: Enrich a person into email and phone
    question: How do I get a person's work email and direct phone number from their LinkedIn profile?
  - id: person_enrichment_peopledatalabs
    intent: Enrich a person from any identifier
    question: How do I find a person's full work history and education from their email address?
  - id: person_enrichment_prospeo
    intent: Enrich a person from a name, email or LinkedIn
    question: Can I get a person's full job history and employer firmographics from a name and company website?
  - id: person_enrichment_quickenrich
    intent: Find a person from a work email
    question: How do I find the name and title behind a work email address?
  phrasing_ops: 9
  slug: anyapi-person-enrichment-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The pinterest API from AnyAPI — 1 operation(s) for pinterest.
  name: AnyAPI Pinterest API
  phrasing_intents:
  - id: pinterest_search
    intent: Search Pinterest for pins, videos, boards or profiles
    question: How do I find pins about a product or brand on Pinterest?
  phrasing_ops: 1
  slug: anyapi-pinterest-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The playstore API from AnyAPI — 1 operation(s) for playstore.
  name: AnyAPI Playstore API
  phrasing_intents:
  - id: playstore_app
    intent: Get a Google Play app listing
    question: How do I get the title, developer and price of an Android app on Google Play?
  - id: playstore_reviews
    intent: Get Google Play reviews for an app
    question: How do I pull the reviews left on an Android app?
  - id: playstore_search
    intent: Search Google Play for apps
    question: How do I find Android apps on Google Play by keyword?
  phrasing_ops: 3
  slug: anyapi-playstore-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The polymarket API from AnyAPI — 1 operation(s) for polymarket.
  name: AnyAPI Polymarket API
  phrasing_intents:
  - id: polymarket_markets
    intent: Search prediction markets
    question: Which prediction markets exist on Polymarket?
  phrasing_ops: 1
  slug: anyapi-polymarket-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The realtor API from AnyAPI — 1 operation(s) for realtor.
  name: AnyAPI Realtor API
  phrasing_intents:
  - id: realtor_search
    intent: Search real estate listings by location
    question: How do I find homes for sale in a city under a certain price?
  phrasing_ops: 1
  slug: anyapi-realtor-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The reddit API from AnyAPI — 11 operation(s) for reddit.
  name: AnyAPI Reddit API
  phrasing_intents:
  - id: reddit_avatar
    intent: Get a Reddit user's avatar, karma and account age
    question: How do I get a Reddit user's profile picture and karma by username?
  - id: reddit_post
    intent: Fetch a Reddit post by URL
    question: How do I get the full text, score and comment count of a Reddit post?
  - id: reddit_post_comments
    intent: List the comments on a Reddit post
    question: How do I read every comment on a Reddit post?
  - id: reddit_post_transcript
    intent: Transcribe the spoken words of a Reddit video post
    question: How do I get a transcript of a video posted on Reddit?
  - id: reddit_profile
    intent: Get a Reddit user's public profile
    question: How do I get a Reddit user's bio, post and comment counts and karma split?
  - id: reddit_search
    intent: Search Reddit posts across all subreddits
    question: How do I search Reddit posts with a free-text query?
  - id: reddit_subreddit_details
    intent: Get a subreddit's metadata
    question: How do I get a subreddit's description and category?
  - id: reddit_subreddit_posts
    intent: List posts from a subreddit
    question: How do I get the hot, new or top posts from a subreddit?
  phrasing_ops: 12
  slug: anyapi-reddit-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The redfin API from AnyAPI — 1 operation(s) for redfin.
  name: AnyAPI Redfin API
  phrasing_intents:
  - id: redfin_property
    intent: Get full details for one home listing
    question: How do I get the full details of a single home listing from its Redfin URL?
  - id: redfin_search
    intent: Search homes matching a map search URL
    question: How do I run a map search for homes in a city or ZIP and get the results?
  phrasing_ops: 2
  slug: anyapi-redfin-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The rednote API from AnyAPI — 6 operation(s) for rednote.
  name: AnyAPI Rednote API
  phrasing_intents:
  - id: rednote_note
    intent: Look up a RedNote note by ID
    question: How do I fetch the full details of one RedNote (Xiaohongshu) note?
  - id: rednote_note_comments
    intent: List comments on a RedNote note
    question: How do I read the comments on a RedNote post?
  - id: rednote_profile
    intent: Look up a RedNote user profile
    question: How do I get the profile details of a RedNote user?
  - id: rednote_search
    intent: Search RedNote notes by keyword
    question: How do I search RedNote notes for a keyword?
  - id: rednote_search_users
    intent: Search RedNote users by keyword
    question: How do I find RedNote users by name?
  - id: rednote_user_notes
    intent: List notes posted by a RedNote user
    question: How do I see all the notes a RedNote user has posted?
  phrasing_ops: 6
  slug: anyapi-rednote-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The Requests API from AnyAPI — 1 operation(s) for requests.
  name: AnyAPI Requests API
  phrasing_intents:
  - id: getRequest
    intent: Inspect a customer-owned request
    question: Has my customer-owned request finished yet?
  phrasing_ops: 1
  slug: anyapi-requests-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The Results API from AnyAPI — 1 operation(s) for results.
  name: AnyAPI Results API
  phrasing_intents:
  - id: getResult
    intent: Read a cached result without paying again
    question: Can I read the full result of a run I already paid for without being billed again?
  phrasing_ops: 1
  slug: anyapi-results-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The sec API from AnyAPI — 1 operation(s) for sec.
  name: AnyAPI Sec API
  phrasing_intents:
  - id: sec_filings
    intent: List a company's SEC filings
    question: What 10-K and 10-Q filings has Tesla filed this year?
  phrasing_ops: 1
  slug: anyapi-sec-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The semrush API from AnyAPI — 2 operation(s) for semrush.
  name: AnyAPI Semrush API
  phrasing_intents:
  - id: semrush_keywords
    intent: Research a keyword's volume and difficulty
    question: How many searches does a keyword get each month and how hard is it to rank for?
  - id: semrush_overview
    intent: Get an SEO overview for a domain
    question: What is a domain's Authority Score and how much organic and paid traffic does it get?
  phrasing_ops: 2
  slug: anyapi-semrush-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The seo API from AnyAPI — 14 operation(s) for seo.
  name: AnyAPI Seo API
  phrasing_intents:
  - id: seo_backlink_anchors
    intent: List anchor texts of backlinks to a URL
    question: What anchor text do the backlinks to my page use?
  - id: seo_backlink_competitors
    intent: Find domains that share backlinks with a URL
    question: Which domains share the most backlinks with my page?
  - id: seo_backlinks
    intent: List backlinks pointing at a URL
    question: Which pages link to my website?
  - id: seo_backlinks_summary
    intent: Summarize a URL's backlink profile
    question: How many backlinks and referring domains does my page have?
  - id: seo_competitors_domain
    intent: Find SEO competitor domains for a domain
    question: Who are the main competitors for my domain in search?
  - id: seo_domain_intersection
    intent: Compare keyword overlap between two domains
    question: Which keywords do two domains rank for in common?
  - id: seo_domain_pages
    intent: List pages of a domain with backlinks and on-page data
    question: Which pages of my domain have the most backlinks?
  - id: seo_domain_rank_overview
    intent: Get a domain's search and paid traffic metrics
    question: How much organic and paid traffic does my domain get?
  phrasing_ops: 25
  slug: anyapi-seo-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The snapchat API from AnyAPI — 1 operation(s) for snapchat.
  name: AnyAPI Snapchat API
  phrasing_intents:
  - id: snapchat_profile
    intent: Look up a Snapchat user's public profile
    question: How do I get the display name, bio and subscriber count of a Snapchat username?
  phrasing_ops: 1
  slug: anyapi-snapchat-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The social API from AnyAPI — 1 operation(s) for social.
  name: AnyAPI Social API
  phrasing_intents:
  - id: social_finder
    intent: Find social profiles for a name
    question: How do I find a person's social profiles across all networks from just a name?
  phrasing_ops: 1
  slug: anyapi-social-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The spotify API from AnyAPI — 7 operation(s) for spotify.
  name: AnyAPI Spotify API
  phrasing_intents:
  - id: spotify_album
    intent: Get a Spotify album's tracklist and play counts
    question: How many plays does each track on a Spotify album have?
  - id: spotify_artist
    intent: Get a Spotify artist's discography and top tracks
    question: What albums and singles has a particular artist released?
  - id: spotify_play_count
    intent: Get stream counts for a track, album or artist
    question: How many times has a Spotify track been streamed?
  - id: spotify_podcast
    intent: Get a Spotify podcast's name and topics
    question: What topics and rating does a Spotify podcast cover?
  - id: spotify_podcast_episodes
    intent: List a podcast's episodes with release dates
    question: What episodes does a Spotify podcast have and when were they released?
  - id: spotify_search
    intent: Search Spotify for tracks, albums, artists and podcasts
    question: How do I find a track by its title on Spotify?
  - id: spotify_track
    intent: Get a Spotify track's play count and duration
    question: How many times has a particular Spotify track been played?
  phrasing_ops: 7
  slug: anyapi-spotify-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The substack API from AnyAPI — 1 operation(s) for substack.
  name: AnyAPI Substack API
  phrasing_intents:
  - id: substack_posts
    intent: Pull posts from a Substack publication
    question: How do I pull the latest posts from a Substack newsletter?
  phrasing_ops: 1
  slug: anyapi-substack-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The technographics API from AnyAPI — 1 operation(s) for technographics.
  name: AnyAPI Technographics API
  phrasing_intents:
  - id: technographics_theirstack
    intent: Read a company's job-post technology stack
    question: How many jobs mention a given technology at a company?
  phrasing_ops: 1
  slug: anyapi-technographics-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The threads API from AnyAPI — 5 operation(s) for threads.
  name: AnyAPI Threads API
  phrasing_intents:
  - id: threads_post
    intent: Fetch a single Threads post by URL
    question: How do I get the text, author and engagement of one Threads post?
  - id: threads_profile
    intent: Fetch a Threads user's public profile
    question: How do I get a Threads user's bio, follower count and profile picture?
  - id: threads_search
    intent: Search public Threads posts by keyword
    question: How do I find public Threads posts about a keyword or hashtag?
  - id: threads_search_users
    intent: Search Threads users by name or username
    question: How do I find Threads users by full name or username?
  - id: threads_user_posts
    intent: List a Threads user's recent public posts
    question: How do I list the recent public posts of a Threads user?
  phrasing_ops: 5
  slug: anyapi-threads-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The tiktok API from AnyAPI — 28 operation(s) for tiktok.
  name: AnyAPI Tiktok API
  phrasing_intents:
  - id: tiktok_ad_library_ad
    intent: Get full details for one ad in the TikTok Ad Library
    question: How do I get the full details of a single ad from the TikTok Ad Library?
  - id: tiktok_ad_library_search
    intent: Search the TikTok Ad Library
    question: How do I find ads in the TikTok Ad Library by keyword?
  - id: tiktok_ad_transparency_search
    intent: Search the EU Commercial Content Library
    question: How do I search the EU Commercial Content Library for ads by keyword?
  - id: tiktok_audience_demographics
    intent: Get a creator's audience country breakdown
    question: How do I see which countries a TikTok creator's followers come from?
  - id: tiktok_comment_replies
    intent: List replies to a TikTok comment
    question: How do I read the replies to a comment on a TikTok video?
  - id: tiktok_followers
    intent: List the followers of a TikTok account
    question: How do I get the followers of a TikTok account by username?
  - id: tiktok_following
    intent: List the accounts a user follows
    question: How do I see which accounts a TikTok user follows?
  - id: tiktok_hashtag_videos
    intent: List videos for a hashtag
    question: How do I get the latest videos for a hashtag?
  phrasing_ops: 34
  slug: anyapi-tiktok-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The tiktok-shop API from AnyAPI — 10 operation(s) for tiktok-shop.
  name: AnyAPI Tiktok Shop API
  phrasing_intents:
  - id: tiktok_shop_categories
    intent: List TikTok Shop categories
    question: What are the top-level categories in the US TikTok Shop?
  - id: tiktok_shop_creator
    intent: Get a TikTok Shop creator's performance
    question: How much GMV has a TikTok Shop creator made?
  - id: tiktok_shop_product
    intent: Get a product's details from its URL
    question: What is the price, sales and ratings of a product on TikTok Shop?
  - id: tiktok_shop_product_reviews
    intent: Get customer reviews for a product
    question: What do customers say about a product on TikTok Shop?
  - id: tiktok_shop_search
    intent: Search TikTok Shop products
    question: Which products on TikTok Shop match a keyword?
  - id: tiktok_shop_search_suggestions
    intent: Get search autocomplete terms
    question: What autocomplete suggestions does TikTok Shop give for a keyword?
  - id: tiktok_shop_shop_products
    intent: List a store's products
    question: What products does a TikTok Shop store sell?
  - id: tiktok_shop_user_showcase
    intent: List products a creator showcases
    question: Which products has a creator featured on TikTok Shop?
  phrasing_ops: 10
  slug: anyapi-tiktok-shop-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The tripadvisor API from AnyAPI — 2 operation(s) for tripadvisor.
  name: AnyAPI Tripadvisor API
  phrasing_intents:
  - id: tripadvisor_reviews
    intent: Scrape Tripadvisor reviews for a place
    question: How do I get the latest reviews for a hotel from its Tripadvisor URL?
  - id: tripadvisor_search
    intent: Search Tripadvisor for hotels, restaurants and attractions
    question: How do I find hotels and restaurants in a destination?
  phrasing_ops: 2
  slug: anyapi-tripadvisor-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The trustpilot API from AnyAPI — 1 operation(s) for trustpilot.
  name: AnyAPI Trustpilot API
  phrasing_intents:
  - id: trustpilot_reviews
    intent: Pull Trustpilot reviews for a company
    question: Can I pull star ratings and review text for a brand from Trustpilot?
  phrasing_ops: 1
  slug: anyapi-trustpilot-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The truthsocial API from AnyAPI — 3 operation(s) for truthsocial.
  name: AnyAPI Truthsocial API
  phrasing_intents:
  - id: truthsocial_post
    intent: Get a Truth Social post by URL
    question: How do I pull the text, author and engagement of a Truth Social post from its URL?
  - id: truthsocial_profile
    intent: Get a Truth Social profile by handle
    question: How do I get the display name, bio and follower count of a Truth Social handle?
  - id: truthsocial_user_posts
    intent: List recent posts by a Truth Social handle
    question: How do I list the recent posts of a Truth Social account?
  phrasing_ops: 3
  slug: anyapi-truthsocial-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The twitter API from AnyAPI — 16 operation(s) for twitter.
  name: AnyAPI Twitter API
  phrasing_intents:
  - id: twitter_article
    intent: Read a long-form X article from its wrapper post
    question: How do I read the full text of an X long-form article from its wrapper post URL?
  - id: twitter_community
    intent: Get a public Twitter community's details
    question: How do I get the name, description and member count of a public Twitter community?
  - id: twitter_community_tweets
    intent: List recent tweets in a Twitter community
    question: How do I list the most recent tweets posted in a Twitter community?
  - id: twitter_followers
    intent: List the followers of a Twitter account
    question: How do I get the follower list of a public Twitter account?
  - id: twitter_following
    intent: List the accounts a Twitter user follows
    question: How do I get the list of accounts a public Twitter user follows?
  - id: twitter_profile
    intent: Get a Twitter profile's public details
    question: How do I get the public profile of a Twitter account, including followers and bio?
  - id: twitter_replies
    intent: Get the replies to a Twitter post
    question: How do I fetch the replies to a Twitter post as structured records?
  - id: twitter_search
    intent: Search Twitter with advanced syntax
    question: 'How do I search Twitter using advanced search operators like from: and since:?'
  phrasing_ops: 16
  slug: anyapi-twitter-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The upwork API from AnyAPI — 1 operation(s) for upwork.
  name: AnyAPI Upwork API
  phrasing_intents:
  - id: upwork_jobs
    intent: Search Upwork jobs by keyword
    question: How do I find freelance jobs on Upwork by keyword?
  phrasing_ops: 1
  slug: anyapi-upwork-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The walmart API from AnyAPI — 1 operation(s) for walmart.
  name: AnyAPI Walmart API
  phrasing_intents:
  - id: walmart_product
    intent: Get full product details from a Walmart URL
    question: How do I pull the title, price and availability of a Walmart product from its URL?
  - id: walmart_reviews
    intent: Get customer reviews for a Walmart product
    question: How do I pull the newest customer reviews for a product by URL?
  - id: walmart_search
    intent: Search Walmart products by keyword
    question: How do I search Walmart for a keyword and sort the results?
  phrasing_ops: 3
  slug: anyapi-walmart-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The web API from AnyAPI — 4 operation(s) for web.
  name: AnyAPI Web API
  phrasing_intents:
  - id: web_crawl
    intent: Crawl a website and extract its pages
    question: How do I pull page titles and text from a website for an LLM?
  - id: web_map
    intent: Map a website's URLs
    question: How do I get a list of every URL on a site?
  - id: web_scrape
    intent: Scrape a web page's content
    question: How do I scrape a page and get its content as Markdown?
  - id: web_screenshot
    intent: Take a screenshot of a web page
    question: How do I capture a real-browser screenshot of a page?
  phrasing_ops: 4
  slug: anyapi-web-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The weibo API from AnyAPI — 6 operation(s) for weibo.
  name: AnyAPI Weibo API
  phrasing_intents:
  - id: weibo_hot_search
    intent: Get the Weibo hot-search ranking
    question: What is trending on Weibo right now?
  - id: weibo_post
    intent: Get a public Weibo post
    question: How do I fetch a public Weibo post by its ID?
  - id: weibo_post_comments
    intent: List comments on a Weibo post
    question: How do I list the first-level comments on a Weibo post?
  - id: weibo_profile
    intent: Get a public Weibo profile
    question: How do I fetch a public Weibo profile by user ID?
  - id: weibo_search
    intent: Search public Weibo posts
    question: How do I search public Weibo posts for a keyword?
  - id: weibo_user_posts
    intent: List public posts from a Weibo user
    question: How do I list the public posts from a Weibo user?
  phrasing_ops: 6
  slug: anyapi-weibo-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The yahoo-finance API from AnyAPI — 1 operation(s) for yahoo-finance.
  name: AnyAPI Yahoo Finance API
  phrasing_intents:
  - id: yahoo_finance_quote
    intent: Get a stock or ETF quote
    question: What is the current price and market cap of a stock?
  phrasing_ops: 1
  slug: anyapi-yahoo-finance-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The yelp API from AnyAPI — 1 operation(s) for yelp.
  name: AnyAPI Yelp API
  phrasing_intents:
  - id: yelp_search
    intent: Search businesses on Yelp
    question: How do I find restaurants by keyword and location?
  phrasing_ops: 1
  slug: anyapi-yelp-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The youtube API from AnyAPI — 19 operation(s) for youtube.
  name: AnyAPI Youtube API
  phrasing_intents:
  - id: youtube_channel
    intent: Get a YouTube channel's stats and links
    question: How many subscribers and views does a YouTube channel have?
  - id: youtube_channel_community_posts
    intent: List a channel's community posts
    question: What has a YouTube creator posted in their community tab recently?
  - id: youtube_channel_contact
    intent: Get a creator's business email
    question: How do I contact a YouTuber for business inquiries?
  - id: youtube_channel_lives
    intent: List a channel's live and past-live streams
    question: How do I get a list of a YouTube channel's live and past live streams?
  - id: youtube_channel_playlists
    intent: List a channel's playlists
    question: What playlists does a YouTube channel have?
  - id: youtube_channel_public_email
    intent: Get a creator's public email
    question: What email address does a YouTuber list in their channel description?
  - id: youtube_channel_shorts
    intent: List a channel's Shorts
    question: Which Shorts has a YouTube channel posted?
  - id: youtube_channel_videos
    intent: List a channel's videos
    question: What videos has a YouTube channel uploaded?
  phrasing_ops: 20
  slug: anyapi-youtube-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The zhihu API from AnyAPI — 5 operation(s) for zhihu.
  name: AnyAPI Zhihu API
  phrasing_intents:
  - id: zhihu_answer
    intent: Fetch a public Zhihu answer
    question: How do I get the full text of a public Zhihu answer?
  - id: zhihu_profile
    intent: Fetch a public Zhihu profile
    question: How do I get public profile data for a Zhihu user?
  - id: zhihu_question
    intent: Fetch a public Zhihu question
    question: How do I get the full text and engagement stats of a public Zhihu question?
  - id: zhihu_question_answers
    intent: List answers to a Zhihu question
    question: How do I get the first page of answers to a public Zhihu question?
  - id: zhihu_search_articles
    intent: Search public Zhihu articles
    question: How do I search public Zhihu articles by keyword?
  phrasing_ops: 5
  slug: anyapi-zhihu-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The zillow API from AnyAPI — 2 operation(s) for zillow.
  name: AnyAPI Zillow API
  phrasing_intents:
  - id: zillow_agent
    intent: Get a Zillow agent's profile
    question: How do I get a real estate agent's phone number and brokerage from their Zillow profile?
  - id: zillow_property
    intent: Get a property listing's details
    question: What are the price, facts and features, photos and tax history for a home listing?
  - id: zillow_search
    intent: Search homes for sale, rent or sold
    question: How do I find homes for sale in a ZIP code under a certain price?
  phrasing_ops: 3
  slug: anyapi-zillow-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The Apis API from AnyAPI — 2 operation(s) for apis.
  name: AnyAPI APIS API
  phrasing_intents:
  - id: listApis
    intent: List the APIs I can run
    question: Which APIs can I run against my wallet?
  - id: getApi
    intent: Get an API's contract and pricing
    question: What does the input and output schema of an API look like?
  phrasing_ops: 2
  slug: anyapi-apis-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The asos API from AnyAPI — 2 operation(s) for asos.
  name: AnyAPI Asos API
  phrasing_intents:
  - id: asos_product
    intent: Get ASOS product details from a URL
    question: How do I pull the title, price and stock for a product from any ASOS country store?
  - id: asos_search
    intent: Search ASOS by keyword
    question: How do I search ASOS for a keyword and sort the results?
  phrasing_ops: 2
  slug: anyapi-asos-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The bestbuy API from AnyAPI — 3 operation(s) for bestbuy.
  name: AnyAPI Bestbuy API
  phrasing_intents:
  - id: bestbuy_product
    intent: Get a product's title, price and rating
    question: How do I pull the price and rating of a product from Best Buy by its URL?
  - id: bestbuy_reviews
    intent: Get customer reviews for a product
    question: What do real customers say about a product I'm thinking of buying?
  - id: bestbuy_search
    intent: Search Best Buy products by keyword
    question: How do I find products on Best Buy by keyword and sort them by price?
  phrasing_ops: 3
  slug: anyapi-bestbuy-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The bing API from AnyAPI — 2 operation(s) for bing.
  name: AnyAPI Bing API
  phrasing_intents:
  - id: bing_copilot
    intent: Ask Copilot a web-grounded question
    question: Can I ask Copilot a question and get its sources cited?
  - id: bing_search
    intent: Run a Bing web search
    question: Can I search the web with Bing and get ranked results?
  phrasing_ops: 2
  slug: anyapi-bing-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The brave API from AnyAPI — 1 operation(s) for brave.
  name: AnyAPI Brave API
  phrasing_intents:
  - id: brave_search
    intent: Run a web search over Brave's index
    question: How do I get ranked web search results from Brave?
  phrasing_ops: 1
  slug: anyapi-brave-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The company-identify API from AnyAPI — 1 operation(s) for company-identify.
  name: AnyAPI Company Identify API
  phrasing_intents:
  - id: company_identify_crustdata_v3
    intent: Identify a company by domain or name
    question: How do I get a company's Crustdata id from its website domain?
  phrasing_ops: 1
  slug: anyapi-company-identify-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The contact-enrichment API from AnyAPI — 1 operation(s) for contact-enrichment.
  name: AnyAPI Contact Enrichment API
  phrasing_intents:
  - id: contact_enrichment_crustdata_v3
    intent: Find emails and phone numbers from a LinkedIn profile
    question: Can I get a person's business and personal emails from their LinkedIn profile?
  phrasing_ops: 1
  slug: anyapi-contact-enrichment-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The duckduckgo API from AnyAPI — 1 operation(s) for duckduckgo.
  name: AnyAPI Duckduckgo API
  phrasing_intents:
  - id: duckduckgo_search
    intent: Search the web with DuckDuckGo
    question: How do I get clean DuckDuckGo results without ads?
  phrasing_ops: 1
  slug: anyapi-duckduckgo-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The google-hotels API from AnyAPI — 2 operation(s) for google-hotels.
  name: AnyAPI Google Hotels API
  phrasing_intents:
  - id: google_hotels_details
    intent: Get one hotel's details by property ID
    question: How do I get the address, phone and nightly price of a single hotel from Google Hotels?
  - id: google_hotels_search
    intent: Search hotels by destination and dates
    question: Which hotels are available in Paris from June 1 to June 5?
  phrasing_ops: 2
  slug: anyapi-google-hotels-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The ikea API from AnyAPI — 1 operation(s) for ikea.
  name: AnyAPI Ikea API
  phrasing_intents:
  - id: ikea_search
    intent: Search IKEA products by keyword
    question: How do I search IKEA's US store for a bookshelf?
  phrasing_ops: 1
  slug: anyapi-ikea-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The levels API from AnyAPI — 1 operation(s) for levels.
  name: AnyAPI Levels API
  phrasing_intents:
  - id: levels_jobs
    intent: Search Levels.fyi jobs by title or keyword
    question: What is the salary range and total compensation for a software engineer role at a company?
  phrasing_ops: 1
  slug: anyapi-levels-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The linktree API from AnyAPI — 1 operation(s) for linktree.
  name: AnyAPI Linktree API
  phrasing_intents:
  - id: linktree_profile
    intent: Get a public Linktree profile
    question: How do I pull the title, bio and links from a Linktree page?
  phrasing_ops: 1
  slug: anyapi-linktree-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The nextdoor API from AnyAPI — 2 operation(s) for nextdoor.
  name: AnyAPI Nextdoor API
  phrasing_intents:
  - id: nextdoor_business
    intent: Look up one Nextdoor business page
    question: How do I get the phone, email and address of a Nextdoor business page?
  - id: nextdoor_search
    intent: Search local Nextdoor businesses by category
    question: How do I find plumbers or electricians in a city on Nextdoor?
  phrasing_ops: 2
  slug: anyapi-nextdoor-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The pexels API from AnyAPI — 1 operation(s) for pexels.
  name: AnyAPI Pexels API
  phrasing_intents:
  - id: pexels_search_photos
    intent: Search Pexels stock photos
    question: How do I find free stock photos of a city skyline on Pexels?
  phrasing_ops: 1
  slug: anyapi-pexels-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The property-records API from AnyAPI — 1 operation(s) for property-records.
  name: AnyAPI Property Records API
  phrasing_intents:
  - id: property_records_enformion
    intent: Look up US property records for an address
    question: Who owns a house in Austin, TX, and when was it last sold?
  phrasing_ops: 1
  slug: anyapi-property-records-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The samsclub API from AnyAPI — 2 operation(s) for samsclub.
  name: AnyAPI Samsclub API
  phrasing_intents:
  - id: samsclub_product
    intent: Get a product's price and stock from its URL
    question: How much does a specific product cost at Sam's Club and is it in stock?
  - id: samsclub_search
    intent: Search Sam's Club products by keyword
    question: What paper towels are available at Sam's Club under $10?
  phrasing_ops: 2
  slug: anyapi-samsclub-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The similarweb API from AnyAPI — 2 operation(s) for similarweb.
  name: AnyAPI Similarweb API
  phrasing_intents:
  - id: similarweb_overview
    intent: Get a website's traffic overview
    question: How many monthly visits does a website get, and how has it trended over three months?
  - id: similarweb_similar_sites
    intent: Find websites similar to a given site
    question: Which websites are most similar to a given site, and how similar are they?
  phrasing_ops: 2
  slug: anyapi-similarweb-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The slickdeals API from AnyAPI — 2 operation(s) for slickdeals.
  name: AnyAPI Slickdeals API
  phrasing_intents:
  - id: slickdeals_deal
    intent: Get a Slickdeals deal's details
    question: How do I pull the title, price and store for one Slickdeals deal?
  - id: slickdeals_search
    intent: Search Slickdeals deals
    question: What's the best deal on airpods under $200?
  phrasing_ops: 2
  slug: anyapi-slickdeals-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The target API from AnyAPI — 3 operation(s) for target.
  name: AnyAPI Target API
  phrasing_intents:
  - id: target_product
    intent: Get a Target product's title, price and images
    question: How do I pull a Target product's title, price and images from its URL?
  - id: target_reviews
    intent: Get customer reviews for a Target product
    question: How do I pull the newest customer reviews for a Target product?
  - id: target_search
    intent: Search Target products by keyword
    question: How do I search Target for a keyword and sort by price?
  phrasing_ops: 3
  slug: anyapi-target-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The telegram API from AnyAPI — 3 operation(s) for telegram.
  name: AnyAPI Telegram API
  phrasing_intents:
  - id: telegram_channel
    intent: Get a public Telegram channel
    question: How many subscribers does a public Telegram channel have?
  - id: telegram_channel_posts
    intent: List a public Telegram channel's posts
    question: How many views and reactions does each post on a Telegram channel have?
  - id: telegram_post
    intent: Get one public Telegram channel post
    question: What text and reactions did a single Telegram post receive?
  phrasing_ops: 3
  slug: anyapi-telegram-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The unsplash API from AnyAPI — 1 operation(s) for unsplash.
  name: AnyAPI Unsplash API
  phrasing_intents:
  - id: unsplash_search_photos
    intent: Search Unsplash stock photos
    question: How do I find free stock photos of a keyword on Unsplash?
  phrasing_ops: 1
  slug: anyapi-unsplash-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The App Store API from AnyAPI — 3 operation(s) for app store.
  name: AnyAPI App Store API
  phrasing_intents:
  - id: appstore_app
    intent: Get an iOS app's App Store listing
    question: How do I get the title, developer and price of an iOS app from the App Store?
  - id: appstore_reviews
    intent: Get App Store reviews for an iOS app
    question: How do I read the App Store reviews for an iOS app?
  - id: appstore_search
    intent: Search the App Store for iOS apps
    question: How do I search the App Store for iOS apps by keyword?
  phrasing_ops: 3
  slug: anyapi-app-store-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The Chat GPT API from AnyAPI — 1 operation(s) for chat gpt.
  name: AnyAPI Chat GPT API
  phrasing_intents:
  - id: chatgpt_search
    intent: Ask ChatGPT a web-grounded question with sources
    question: Can I ask ChatGPT a web search question and get cited sources?
  phrasing_ops: 1
  slug: anyapi-chat-gpt-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The Hacker News API from AnyAPI — 4 operation(s) for hacker news.
  name: AnyAPI Hacker News API
  phrasing_intents:
  - id: hackernews_profile
    intent: Get a Hacker News user's profile
    question: How do I see a Hacker News user's karma and bio?
  - id: hackernews_search
    intent: Search Hacker News stories
    question: What stories mention a keyword like AI on Hacker News?
  - id: hackernews_story
    intent: Get a Hacker News story
    question: How do I read the title, author and points of one Hacker News story?
  - id: hackernews_story_comments
    intent: List comments on a Hacker News story
    question: How do I read the comments on a Hacker News story?
  phrasing_ops: 4
  slug: anyapi-hacker-news-api
- baseURL: https://api.getanyapi.com
  baseurl_source: declared
  description: The Linked In API from AnyAPI — 30 operation(s) for linked in.
  name: AnyAPI Linked In API
  phrasing_intents:
  - id: linkedin_ad
    intent: Look up one ad from the LinkedIn Ad Library
    question: How do I get the headline, creative text and CTA of a single ad from the Ad Library?
  - id: linkedin_ads
    intent: Search the LinkedIn Ad Library
    question: How do I find the ads a specific company has run?
  - id: linkedin_ads_search
    intent: Search the Ad Library by company or keyword
    question: How do I find every ad a company has run on LinkedIn?
  - id: linkedin_article
    intent: Read a public LinkedIn article or newsletter
    question: How do I read the full text of a public LinkedIn article?
  - id: linkedin_company
    intent: Fetch a full company page
    question: How do I get a company's description, industry and employee count?
  - id: linkedin_company_employees
    intent: List a company's employees
    question: How do I get the names of people working at a company?
  - id: linkedin_company_posts
    intent: List a company's recent posts
    question: How do I get the full text and engagement counts of a company's recent posts?
  - id: linkedin_company_posts_thin
    intent: List a company's post text and link only
    question: How do I get just the text and link of a company's posts without engagement counts?
  phrasing_ops: 30
  slug: anyapi-linked-in-api
artifact_total: 114
common:
- group: other
  href: https://artifacts.apis.io/anyapi/capabilities/anyapi-capability-edges.yml
  title: AnyAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/anyapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anyapi/mcp/anyapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anyapi-mcp.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://api.getanyapi.com/mcp
- group: other
  href: https://artifacts.apis.io/anyapi/overlays/anyapi-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anyapi-gateway-overlay.yaml
- group: agent
  title: ''
  type: AgentSkill
  url: https://getanyapi.com/SKILL.md
- group: company
  title: ''
  type: Website
  url: https://www.getanyapi.com/
- group: start
  title: ''
  type: Portal
  url: https://apilayer.com
- group: other
  title: ''
  type: Marketplace
  url: https://apilayer.com/marketplace
- group: start
  title: ''
  type: Signup
  url: https://apilayer.com/signup
- group: auth
  href: https://artifacts.apis.io/anyapi/security/anyapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anyapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anyapi/authentication/anyapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anyapi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anyapi/scopes/anyapi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anyapi-scopes.yml
- group: build
  href: https://artifacts.apis.io/anyapi/packages/anyapi-packages.yml
  title: ''
  type: Packages
  url: packages/anyapi-packages.yml
- group: build
  href: https://artifacts.apis.io/anyapi/packages/anyapi-packages.yml
  title: ''
  type: SDKs
  url: packages/anyapi-packages.yml
- group: build
  href: https://artifacts.apis.io/anyapi/cli/anyapi-cli.yml
  title: ''
  type: CLI
  url: cli/anyapi-cli.yml
- group: agent
  href: https://artifacts.apis.io/anyapi/well-known/anyapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anyapi-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://getanyapi.com/.well-known/api-catalog
- group: design
  href: https://artifacts.apis.io/anyapi/conventions/anyapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anyapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/anyapi/conventions/anyapi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/anyapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/anyapi/errors/anyapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anyapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anyapi/errors/anyapi-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/anyapi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/anyapi/conformance/anyapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anyapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/anyapi/lifecycle/anyapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anyapi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/anyapi/changelog/anyapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anyapi-changelog.yml
- group: design
  href: https://artifacts.apis.io/anyapi/data-model/anyapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anyapi-data-model.yml
- group: start
  href: https://artifacts.apis.io/anyapi/sandbox/anyapi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/anyapi-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/anyapi/plans/anyapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anyapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anyapi/rate-limits/anyapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anyapi-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/anyapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/anyapi/security/anyapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anyapi-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://getanyapi.com/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getanyapi.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://getanyapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://getanyapi.com/docs/api-reference/browse-the-api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://getanyapi.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://getanyapi.com/contact
- group: company
  title: ''
  type: Blog
  url: https://getanyapi.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getanyapi-com
- group: commercial
  title: ''
  type: Pricing
  url: https://getanyapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://getanyapi.com/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getanyapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getanyapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/anyapi/terms/anyapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anyapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anyapi/privacy/anyapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anyapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anyapi/eligibility/anyapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anyapi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anyapi/data-license/anyapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anyapi-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getanyapi-com/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getanyapi-com/cli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.getanyapi.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getanyapi.com/.well-known/agent-skills/index.json
created: '2026-09-04'
description: 'AnyAPI is a unified gateway and marketplace for scraping and data APIs, operated by AnyAPI Labs, Inc. One key and one prepaid USD wallet reach 363 normalized third-party data sources - social profiles and posts, search and SEO, commerce listings and reviews, sales enrichment and email verification, and clean Markdown for any page with no API at all - through a single REST interface, billed pay-per-successful-request with no subscriptions and no seats. Each SKU is one discovered operation with a normalized JSON input and output schema, priced in real dollars and served by several independent sources ordered cheapest-first with automatic failover. It is unusually agent-native: a public OpenAPI 3.1.0 with 370 operations, a hosted MCP server whose tools/list answers anonymously, OAuth 2.1 with device flow, llms.txt, a published Agent Skill, an RFC 9727 api-catalog, agents that mint their own capped trial credential with no human, and inline per-call crypto payment over x402 and
  MPP.'
finops:
- has_sources: true
  method: derived
  name: AnyAPI Finops
  primary_unit: 1k requests
  service_category: ''
  slug: anyapi-finops
  template: false
image: https://getanyapi.com/og-v7.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.getanyapi.com over streamable HTTP requiring OAuth; 10 tools listed.
  name: AnyAPI
  slug: anyapi
modified: '2026-09-04'
name: AnyAPI
nav: Providers
network: true
overview: 'AnyAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 100 APIs, including Ahrefs API, Airbnb API, Alibaba API, and 97 more. Tagged areas include Developer Tools, Data, Search, Web Scraping, and Social Media.


  The AnyAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  AnyAPI''s developer surface includes developer portal, signup flow, authentication, CLI, changelog, sandbox, documentation, and 43 more developer resources.'
plans:
- name: AnyAPI Plans Pricing
  plan_count: 42
  slug: anyapi-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: AnyAPI Rate Limits
  slug: anyapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: AnyAPI API Rules
  rule_count: 68
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 17
  slug: anyapi-rules
scopes:
- name: AnyAPI Scopes
  scope_count: 2
  slug: anyapi-scopes
  summary_line: 2 scopes · authorizationCode/refreshToken/deviceCode
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 19.5
      score: 38.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.8
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 72.8
    developer_ergonomics: 86.0
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 96.0
      total: 100
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anyapi/anyapi-2026-10-11T095810.png
security:
- kind: authentication
  name: AnyAPI Authentication
  slug: anyapi-authentication
  summary_line: apiKey/http/oauth2/inline-payment · 6 schemes
- kind: domain-security
  name: AnyAPI Domain Security
  slug: anyapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AnyAPI Vulnerability Disclosure
  slug: anyapi-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: AnyAPI Trust Center
  slug: anyapi-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: anyapi
  slug: anyapi-SKILL
  url: https://artifacts.apis.io/anyapi/skills/anyapi-SKILL.md
- name: anyapi-agent-self-onboard
  slug: anyapi-agent-self-onboard
  url: https://artifacts.apis.io/anyapi/skills/anyapi-agent-self-onboard.md
- name: anyapi-discover-price-run
  slug: anyapi-discover-price-run
  url: https://artifacts.apis.io/anyapi/skills/anyapi-discover-price-run.md
- name: anyapi-durable-long-running-call
  slug: anyapi-durable-long-running-call
  url: https://artifacts.apis.io/anyapi/skills/anyapi-durable-long-running-call.md
slug: anyapi
tags:
- Developer Tools
- Data
- Search
- Web Scraping
- Social Media
- E-Commerce
- SEO
- Data Enrichment
- MCP
- Agent-Native
- Web Data
- API Marketplace
- Agentic Payments
- x402
website: https://www.getanyapi.com/
---
